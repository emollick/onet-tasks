# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GLD-AR-0231\_RevD\_cover\_note.docx

[Open the file](output/GLD-AR-0231_RevD_cover_note.docx) · Word document, 39 KB

**Cover note: GLD-AR-0231 Rev D, RW2-R1 application record**

**To:** Richard Wheeler, Automation Engineering Manager **From:** Robotics Engineering **Date:** September 22, 2026

**Rev D is ready to sign as a description. The cell it describes should not be running in automatic, and that decision should not wait for Thursday.** The stack-side curtain is at least 319 mm too close for the way R1 runs, and the fix from the March 2025 near miss is no longer in the robot.

**What I need from you**

| **Action**                                                                                                                                                   | **With**         | **By**             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|--------------------|
| **Hold R1 out of automatic** and place heads by hand (OI-01). The fallback is the April trial setup: stacks loaded first, LC-1 side barricaded, no S4 heads. | Laura Peters     | Today              |
| Have a full image taken of the cell as found, before anyone corrects anything (OI-02). No saved image matches the cell.                                      | Christian Bowman | This week          |
| Reopen corrective action CA-25-009. CMMS shows it closed and effective. It is not in force.                                                                  | Laura Peters     | Before you sign    |
| Rule on whether putting approved values back needs a new ECR, then release one outage for the corrections (OI-05 to OI-13).                                  | Laura, Christian | Before October 6   |
| Book a stop test (OI-14). Nothing puts the validation line back to CURRENT without it.                                                                       | Laura Peters     | Now, for lead time |

**Why**

- **Distance.** The curtain has to be 1,184 mm from the gripper for R1 to stop in time. It is 865 at best. Three changes add up: 100% override since May 19, a 30 mm curtain fitted as “like for like” for the 14 mm one in January, and a DCS model of the old gripper. Going back to 80% still leaves it 95 mm short. 100% cannot be supported with the curtain where it is, even after everything else is fixed, so Brandon Taylor should not plan on it.

- **Near miss.** The November 2025 controller repair loaded a nine-month-old image. The check on vacuum circuit B and the slow carry for large heads did not come back. If that hose comes off again, a 1,780 mm head can leave the gripper at full speed.

- **Ten settings are away from approved values.** Six went in that same repair, which the work order closed as “returned to production as before”. One of them, a tool length 9 mm short, is why S3 creases heads. Nobody should touch up S3 or fix the tool length alone; the order in Section 14 matters.

- **Authority.** Six changes since November 2025 have no ECR. On the override, Julia Castillo wrote on May 28 that she had not approved 100%, and Brandon replied the next day to leave it.

**Before you put your name on it**

- Your signature approves the description, not the changes (ES-417, section 9). The status line reads NOT CURRENT. The author line is blank for you to fill.

- Open-item owners are my proposals. Julia’s items need new owners, and I have put Christian and Laura against them.

- The audit will also find that ES-417’s 30-day rule was missed after every class S and F change since June 2024. R1 held, the corrections made and a stop test booked is the best position to be in on October 6.

- Kestrel Bay should quote from Section 1.2 and the “approved” column only. Several found values are faults.

- What I could not establish is in Section 12. Two points rest on my judgment: the 128 mm for the 30 mm curtain uses the ISO 13855 formula, which is not in the folder, and what the old image contained is inferred from its date and from what came back.

## GLD-AR-0231\_RevD\_RW2-R1\_application\_record.docx

[Open the file](output/GLD-AR-0231_RevD_RW2-R1_application_record.docx) · Word document, 320 KB

**Robot Application Record**

RW2-R1, head placing robot, Roll Wrap Line 2

| **Document**          | GLD-AR-0231                                                                                                                                                                                                                                                                                                      |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Revision**          | D, 22 September 2026, issued for approval. Replaces Rev C of 22 March 2024 completely.                                                                                                                                                                                                                           |
| **Survey date**       | 10 September 2026. Robot down 09:20 to 10:30. Survey by T. Jones.                                                                                                                                                                                                                                                |
| **Cell**              | RW2-R1, head station, Roll Wrap Line 2, Gladstone Mill                                                                                                                                                                                                                                                           |
| **Safety validation** | **NOT CURRENT.** Basis: STR-24-017, 18 March 2024. Reason if not current: the test was made with the VG-3 gripper at 44.5 kg, 80% override and a 14 mm light curtain, and the cell now runs the VG-4 gripper at 67.5 kg, 100% override, a 30 mm light curtain and a DCS model of the gripper that was taken off. |
| **Goes with**         | Change register, GLD-AR-0231_RevD_RW2-R1_change_register.xlsx                                                                                                                                                                                                                                                    |

**Approval**

| **Role**               | **Name and title**                         | **Signature** | **Date** |
|------------------------|--------------------------------------------|---------------|----------|
| Author                 | To be entered before signature             |               |          |
| Automation engineering | R. Wheeler, Automation Engineering Manager |               |          |
| Machine safety         | L. Peters, Machine Safety Lead             |               |          |

*Approval of this record approves the description. It is not approval of a change that the record describes (ES-417, section 9).*

**Read this before you work on the cell**

| **LC-1**            | **The light curtain is too close for the way R1 runs today.** It does not give R1 time to stop before a person reaches the gripper. Take R1 out of automatic and lock out to LP-RW2-07 before anyone goes to the stacks. Section 8.3. |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S4 heads**        | **R1 checks only half of the vacuum.** If circuit B is lost, a 1,780 mm head can come off at full speed toward the stack side. It did on 27 March 2025. The program fix for that is not in the robot. Section 8.4.                    |
| **Override**        | Turning the override down on the pendant does not last. MAIN_RW2 puts it back to 100% every time it starts.                                                                                                                           |
| **Picks**           | Do not touch up S3, and do not correct the tool frame on its own. The tool frame is 9 mm short, and the points at S1, S2, S4, the roll end and the reject spur are taught around it. Section 6.2.                                     |
| **Restart**         | If R1 stopped with a head on, get the head clear first. INIT_R1 shuts off both vacuum circuits as soon as MAIN_RW2 starts, and the head drops where it is.                                                                            |
| **Lost controller** | No saved image matches the cell. Use Section 11. Do not use Rev C section 9.                                                                                                                                                          |

#### 1 Scope and use of this record

This record covers the robot, its controller, gripper, programs, settings and safeguarding inside the fence at the head station of Roll Wrap Line 2, as they stood on 10 September 2026. The line PLC program, wrap dispenser (RW2-WD2), crimper (RW2-CR1), hot platens (RW2-HP1) and conveyors are in GLD-AR-0198. The lift tables (RW2-HT) are covered only where they set a position or a signal for R1.

**Table 1. Where to look**

| **If you are**                | **Go to**                                                                             |
|-------------------------------|---------------------------------------------------------------------------------------|
| Running or repairing the cell | Section 10 for a stop, Section 6 for settings, Section 11 if the controller is lost   |
| Checking the safeguarding     | Section 2 for what has drifted, Section 8, and the open items in Section 14           |
| Auditing                      | Section 2, the change register, and Table 16, where the sources and the cell disagree |
| Quoting a second robot        | Section 1.2 first. Several settings in this cell are faults, not design.              |

##### 1.1 Evidence grades and references

Every value carries one grade from ES-417. **A**: read from the controller, nameplate or device, or measured, at the survey. **B**: written at the time by the person who did the work. **C**: inferred; the reasoning is given. **NE**: not established, meaning the files for this record do not say.

Short references: **CAP-26** is the controller capture of 10 September 2026 and **CAP-24** the handover capture of 19 March 2024. **WD** is the walkdown sheet, **STR** is STR-24-017, **DS** is the VG-4 data sheet issue C, **WO** a CMMS work order, **LOG** a shift log entry number, **REG** a row of the change register, **OI** an open item in Section 14. “Approved” means the value last set under an approved ECR or, where nothing has changed it since, the value in Rev C.

##### 1.2 Using this record to quote

Take from this record: the robot and gripper (Table 3), the layout (Figure 1), the sequence, the signals, the head range of 1,000 to 1,830 mm and 6.5 kg, and the approved column of Table 2. Do not copy the found column. A stack-side curtain for the VG-4 has to be placed for the stopping time, the curtain resolution and the true plate size together; Section 8.3 shows the method.

Not in the files, so ask before quoting: cycle time and heads per hour, roll weight and size range, floor loading, air and power supply, fence height, and how long a pallet change takes. One figure exists on rate: a four-hour attended trial at 90% override in April 2026 gave 4.1% more rolls (ECR-26-011, grade B).

#### 2 Where the cell stands

Ten settings are away from their approved values. Six of them went back when the main board was changed on 9 and 10 November 2025, because the newest full image was nine months old. The work order says the robot was returned to production as before. It was not.

**Table 2. Settings away from approved value**

[TABLE]

These approved changes are in place as approved: the S4 change to 1,780 mm heads, the via point over the cable tray, the reject spur, the VG-4 gripper itself, the J3 motor, the hose clamps on both vacuum circuits, and the press dwell of 0.8 s.

#### 3 Layout and equipment

A wrapped roll arrives at the roll station and is clamped. R1 picks one coated-board head from one of four lift tables, presses it on the roll end and lets go. The same robot does both roll ends; the turntable presents the second end. A rejected roll has its head dropped on a spur table inside the cell.

(picture: Plan of the RW2-R1 cell showing stacks S1 to S4, reject spur, restricted space, light curtain and roll station)

*Figure 1. Cell plan at 10 September 2026, mm. Drawn for this record from E-4417 rev 1, the walkdown measurements and CAP-26. It does not replace the drawing. E-4417 rev 1 still shows S4 at its old place with 1,500 mm heads, the 14 mm curtain and the VG-3 plate, and does not show the reject spur (OI-18).*

**Table 3. Equipment**

| **Item**             | **Make and model**                                                                                                                                                        | **Serial or part no.**   | **Gr.** |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|---------|
| Robot                | FANUC R-2000iC/125L, 125 kg, 3,100 mm reach                                                                                                                               | R24A11862                | A       |
| Controller           | R-30iB Plus, software V9.30, DCS position and speed check                                                                                                                 | E24B30417                | A       |
| Main board           | Exchange unit, fitted 9 Nov 2025                                                                                                                                          | MB-70932                 | A       |
| J3 motor             | Fitted 19 Aug 2025                                                                                                                                                        | C238F1190                | A       |
| Gripper              | Brandvik VG-4 plate, 1,650 x 1,100 mm, 61.0 kg with adaptor and hoses, 40 cups of 60 mm in two vacuum circuits, A centre field, B outer field (cups and circuits from DS) | 4-1162                   | A       |
| Light curtain LC-1   | Sentrel SL4-1650-30, Type 4, 30 mm detection capability, 10 ms response, made 2025 week 41                                                                                | Serial not recorded      | A       |
| Safety controller    | Sentrel SCP-40, label 30 ms input to output                                                                                                                               | 240277                   | A       |
| Vacuum pump          | RW2-VP1, 22 inHg dead head at survey                                                                                                                                      | Stores 118-51004 (Rev C) | A       |
| Gates G1, G2         | Coded interlocks with guard locking (Rev C)                                                                                                                               | Not recorded             | B       |
| Reject spur table    | Mill fab shop, 2026                                                                                                                                                       | None                     | B       |
| Lift tables S1 to S4 | RW2-HT                                                                                                                                                                    | Make not recorded        | NE      |

**Table 4. Layout dimensions, from robot base centre**

| **Dimension**                               | **mm**                                                  | **Gr.** |
|---------------------------------------------|---------------------------------------------------------|---------|
| LC-1 plane                                  | 2,300 toward the loading side, both posts               | A       |
| LC-1 lowest beam above floor                | 295                                                     | A       |
| Fence, left and right                       | 3,900 each                                              | A       |
| Stack centres S1 / S2 / S3 / S4             | 2,350 left / 1,250 right / 1,150 left / 2,900 right     | A       |
| Reject spur table                           | 2,640 left, 880 toward the roll station                 | A       |
| Fence behind the roll station; LC-1 opening | 3,100; 6,800 (E-4417 rev 1, not measured at the survey) | B       |

#### 4 Sequence of operation

From the programs in CAP-26, grade A.

1.  MAIN_RW2 starts, calls INIT_R1, sets general override to 100% and sends R1 home. It then turns on “R1 ready”.

2.  The line PLC sends a head request and a head code, 1 to 4. The code picks the stack: 1 is S1, 2 is S2 and so on. R1 reads the head diameter for that stack into R\[2\]. No program uses the diameter at present.

3.  R1 waits for the stack’s “at height” signal, moves over the stack, goes down to the taught height and turns on both vacuum circuits.

4.  When vacuum switch A makes, R1 changes to payload 1 and lifts 350 mm. If A does not make inside the time in R\[22\], R1 stops with user alarm 3. Circuit B is not looked at.

5.  After the lift R1 looks at switch A once more. If A is off for the time in R\[22\], R1 stops with user alarm 4. Nothing watches the vacuum after this point.

6.  R1 carries the head past the base at 2,000 mm/s, left side for S1 and S3, right side and over the cable tray for S2 and S4, to the present position in front of the roll.

7.  At the present position R1 reads “roll reject”. If it is off, R1 waits for “roll clamped”, moves square to the roll end, presses for the dwell in R\[21\], drops vacuum, blows off, waits for both vacuum switches to clear and backs off.

8.  If “roll reject” is on, R1 waits for “spur clear”, drops the head on the spur table, backs up and sends “reject dropped”.

9.  R1 changes to payload 2, adds one to R\[30\], sends “head done” and goes home. A rejected head also counts in R\[30\] and also sends “head done”.

10. If “cycle stop” is off R1 waits for the next request. If it is on, the program ends at home.

#### 5 Programs

Listings are kept with the controller images and are not copied here. MAIN_RW2 is the only program that is started; it calls the others. Dates are true dates: the controller clock is 31 days slow (Section 6.5).

**Table 5. Programs**

| **Program**     | **Called by**            | **What it does today**                                                                                                                                              | **Last changed** |
|-----------------|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| MAIN_RW2        | Operator or line start   | Runs the cycle. Sets override to 100%. Checks the head code, calls pick and carry, then place or reject.                                                            | 19 May 2026      |
| INIT_R1         | MAIN_RW2, at start only  | All vacuum, blow-off and “head done” outputs off. Payload 2. Collision detection on at 70. Copies R\[22\] into the system wait time. Sets the 350 mm pick approach. | 4 Jan 2026       |
| HOME_R1         | MAIN_RW2                 | Joint move at 60% to home, clear of stacks and roll.                                                                                                                | 11 Mar 2024      |
| PICK_HD         | MAIN_RW2                 | One branch for each stack. Vacuum on, proves circuit A, payload 1, lift, proves circuit A again.                                                                    | 10 Nov 2025      |
| CARRY_HD        | MAIN_RW2                 | Stack side to roll side. All heads at 2,000 mm/s.                                                                                                                   | 3 Oct 2024       |
| PLACE_HD        | MAIN_RW2                 | Adds roll radius to the place height. Press, dwell, release, back off.                                                                                              | 10 Nov 2025      |
| REJ_HD          | MAIN_RW2, on roll reject | Drops the head on the spur table.                                                                                                                                   | 11 Mar 2026      |
| VAC_ON, VAC_OFF | Pick, place and reject   | Both circuits on. Both circuits off with a 0.3 s blow-off.                                                                                                          | 11 Mar 2024      |

CARRY_HD still has its October 2024 date. That is the proof that the slow carry put in under ECR-25-012 in April 2025 is gone.

#### 6 Settings

##### 6.1 Frames, payload and collision guard

**Table 6. Frames, payload and collision guard**

[TABLE]

R1 believes it carries 23 kg less than it does. All seven collision alarms in the controller log are on J3. The shift log says nothing was touching. All of them fall between 19 November 2025 and 4 January 2026, after the old payload came back. The wrong payload is the likely cause (grade C). Turning the guard down hid the alarms. It also means R1 has to hit something harder before it stops.

##### 6.2 Taught positions

**Table 7. Taught positions, mm, in world with tool frame 1**

| **Point**            | **Program**      | **Found X / Y / Z**                    | **W / P / R, deg** | **Last good value with Z 298.0**                |
|----------------------|------------------|----------------------------------------|--------------------|-------------------------------------------------|
| S1, code 1, 1,250 mm | PICK_HD P\[1\]   | -2,350.1 / -399.6 / 461.2              | 180 / 0 / 90       | -2,350.0 / -400.0 / 452.0                       |
| S2, code 2, 1,370 mm | PICK_HD P\[2\]   | 1,250.3 / -400.2 / 458.4               | 180 / 0 / 90       | 1,250.0 / -400.0 / 449.5                        |
| S3, code 3, 1,000 mm | PICK_HD P\[3\]   | -1,150.0 / -400.0 / 455.0              | 180 / 0 / 90       | Same as found                                   |
| S4, code 4, 1,780 mm | PICK_HD P\[4\]   | 2,900.2 / -401.8 / 455.1               | 180 / 0 / 90       | 2,900.0 / -402.0 / 446.0                        |
| Roll end             | PLACE_HD P\[1\]  | 0.4 / 1,609.5 / 620.0 plus roll radius | -90 / 0 / 0        | 0.0 / 1,618.4 / 620.0 plus roll radius          |
| Spur drop            | REJ_HD P\[1\]    | -2,640.0 / 880.0 / 598.0               | 180 / 0 / 90       | Never taught at 298.0. Expect Z about 589.0 (C) |
| Spur approach        | REJ_HD P\[2\]    | -2,640.0 / 880.0 / 1,050.0             | 180 / 0 / 90       | Not critical                                    |
| Home                 | HOME_R1 P\[1\]   | 1,500.0 / 300.0 / 1,700.0              | 180 / 0 / 90       | Same as found                                   |
| Carry right          | CARRY_HD P\[5\]  | 1,780.0 / 120.0 / 1,420.0              | 180 / 0 / 90       | Same as found                                   |
| Over tray (S2, S4)   | CARRY_HD P\[12\] | 1,320.0 / 690.0 / 1,765.0              | -135 / 0 / 42      | Same as found                                   |
| Carry left           | CARRY_HD P\[6\]  | -1,780.0 / 120.0 / 1,420.0             | 180 / 0 / 90       | Same as found                                   |
| Present              | CARRY_HD P\[7\]  | 0.0 / 1,180.0 / 1,480.0                | -90 / 0 / 0        | Same as found                                   |

Found values are grade A. Last good values are grade B: Rev C for S1 to S3 and the roll end, WO 40119910 for S4. They were confirmed within 0.5 mm, without touch-up, when the VG-4 went on and again after the J3 motor change (WO 40120531, 40120970).

**Why S3 is different.** The tool frame is 9.0 mm shorter than the gripper, so R1 goes 9 mm too far along the tool. In November 2025 S1, S2, S4 and the roll end were touched up with the short frame in place. Their shifts of 9.2, 8.9, 9.1 and 8.9 mm are that 9 mm taught around. S3 had no heads on the schedule, was not run and was never touched up, so its cups still go 9 mm too far. The cups have 14 mm of stroke. That is why S3 creases heads and wears out the centre cups (21 Nov 2025, 3 March and 15 July 2026), and why the survey found S3 cups going right down and the top head dished. The reject spur was taught in March 2026 with the same short frame.

So S3 is the only pick point that is right. Correct the frame and the other points together (OI-07).

##### 6.3 Registers, alarms and system settings

**Table 8. Registers, alarms and system settings**

| **Item**               | **Meaning**                                                        | **Found**                     | **Gr.** | **Approved**   |
|------------------------|--------------------------------------------------------------------|-------------------------------|---------|----------------|
| R\[21\]                | Press dwell, seconds                                               | 0.8                           | A       | 0.8            |
| R\[22\]                | Vacuum timeout, units of 10 ms. Used at pick and after lift.       | 150 (1.5 s)                   | A       | 50 (0.5 s)     |
| R\[30\]                | Heads placed, running count                                        | 311,846                       | A       | None. See note |
| R\[41\] to R\[44\]     | Head diameter at S1 to S4, mm                                      | 1,250 / 1,370 / 1,000 / 1,780 | A       | Same           |
| R\[1\], R\[2\], R\[4\] | Head code, head diameter, pointer. Working values, set each cycle. | 2 / 1,370 / 42                | A       | None           |
| PR\[5\]                | Pick approach, set by INIT_R1                                      | 350 mm up                     | A       | Same           |
| PR\[8\]                | Back-off from roll end. No program sets it.                        | NE. Rev C text says 250 mm    | NE      | NE             |
| General override       | Set by MAIN_RW2 at each start                                      | 100%                          | A       | 80% maximum    |
| User alarms 1, 3, 4    | Head code out of range; no vacuum at pick; vacuum lost after lift  | Text present                  | A       | Same           |

R\[30\] is low. The image loaded in November 2025 carried the February 2025 count, so heads placed between 14 February and 8 November 2025 are missing from it (grade C: the count is held in the image).

##### 6.4 Mastering

**Table 9. Master counts**

| **Axis**                | **J1** | **J2**  | **J3**   | **J4** | **J5**  | **J6** |
|-------------------------|--------|---------|----------|--------|---------|--------|
| Found, grade A          | -8241  | 1120774 | -1997311 | 88412  | -514903 | 31277  |
| Last dial-fixture value | -8241  | 1120774 | -1998204 | 88412  | -514903 | 31277  |

J3 was mastered with the dial fixture on 19 August 2025 after its motor was changed. On 9 November 2025 it was set by eye on the witness mark, 893 counts away. The survey found the J3 mark about half a line off and the other marks on. What 893 counts means as an angle is NE: the gear ratio is not in the files. With the 9 mm taken out, the points touched up that night agree with the old ones within about 0.2 mm in the cup direction, so there is no sign of a large error, but that is not proof. DCS uses the same mastering to place the robot against its limits.

J1, J2 and J4 to J6 were mastered by Kestrel Bay with the dial fixture on 11 March 2024 and have not changed since.

##### 6.5 Controller clock

The clock was set 31 days slow when the board was changed, and it does not follow daylight saving time. To get true local time from a controller stamp made after 9 November 2025, add 31 days, and one more hour when daylight saving time is in force. Fourteen controller stamps match shift log entries on this rule to within 12 minutes, and the capture itself is stamped 10 August 2026, one month before the survey (register workbook, sheet Clock check). One trap: MAIN_RW2 is stamped 18 April 2026, the day of the approved 90% trial, but the true time is 19 May 2026, 22:41, which is when the override went to 100%.

#### 7 Signals

**Table 10. Robot signals**

| **Signal**         | **Meaning**                                                                      | **Signal** | **Meaning**                       |
|--------------------|----------------------------------------------------------------------------------|------------|-----------------------------------|
| DI\[1\]            | Head request                                                                     | DO\[21\]   | Vacuum A on                       |
| DI\[2\]            | Roll clamped                                                                     | DO\[22\]   | Vacuum B on                       |
| DI\[3\]            | Cycle stop                                                                       | DO\[23\]   | Blow off                          |
| DI\[5\] to DI\[8\] | S1 to S4 at height                                                               | DO\[31\]   | R1 ready                          |
| DI\[14\]           | Roll reject (added March 2026)                                                   | DO\[32\]   | Head done                         |
| DI\[15\]           | Spur clear (added March 2026)                                                    | DO\[33\]   | At home                           |
| DI\[21\]           | Vacuum A OK                                                                      | DO\[34\]   | Reject dropped (added March 2026) |
| DI\[22\]           | Vacuum B OK. Read only on release, not at pick.                                  | GI\[1\]    | Head code                         |
| Safe inputs        | SIR\[1\] is LC-1. SIR\[2\] is gates G1 and G2. Either one opens the fence input. | GI\[2\]    | Roll radius, mm                   |

Grade A, from the signal names and programs in CAP-26. The unit of GI\[2\] is from Rev C (grade B).

#### 8 Safeguarding

##### 8.1 Guards and stops

The cell is fenced on three sides. The stack side is open for pallets and is guarded by LC-1. Rev C says loaders go in through LC-1 eight to fifteen times a shift. Breaking LC-1 or opening a gate in automatic gives a controlled stop (category 1). Reset is from outside the cell.

At the survey LC-1 stopped R1 when broken from outside, and G1 and G2 stopped R1 (grade A). The stop was not timed: there was no meter on site. The test rod for this curtain is the 30 mm rod that came with it. The old 14 mm rod is the wrong one.

The yellow line on the floor in front of LC-1 at S4 is worn off. It marked where operators were told to stand when S4 was running, from 27 March 2025 until the program was changed (LOG 20599). That program change is no longer in the robot (OI-19).

##### 8.2 DCS

**Table 11. DCS settings**

| **Item**                               | **Found 10 Sept 2026 (A)**                                              | **Approved, June 2025 (B)**                                                                              |
|----------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Signature, total                       | 3180442917                                                              | 2946071355                                                                                               |
| Signature, Pos./Speed                  | 2217385108                                                              | 1883907462                                                                                               |
| Signature, base                        | 1405526633                                                              | No later value recorded                                                                                  |
| Signature, I/O connect                 | 0774190325                                                              | No later value recorded                                                                                  |
| Restricted space (position check No.1) | X -3,550 to 3,550; Y -1,250 to 2,200; Z -150 to 3,300. Controlled stop. | Same                                                                                                     |
| Gripper model (user model 1)           | VG-3 box: X ±640, Y ±550, Z 0 to 214, from the flange                   | VG-4 outline. Data sheet size: X ±825, Y ±550, Z 0 to 298. The exact points entered in June 2025 are NE. |
| Speed check                            | No.1, teach, 250 mm/s. Off in automatic.                                | Same                                                                                                     |

**The signature matching Rev C is the fault, not a sign that nothing changed.** The walkdown sheet notes that the Pos./Speed signature is the same as in Rev C and concludes that the safety configuration was not changed. It was changed for the VG-4 in June 2025 and should read 1883907462. The old number means the VG-3 model has come back.

The gripper’s long side runs along world Y over the stacks. DCS stops a box whose edge is 640 mm from the tool centre at Y -1,250. The real plate reaches 825 mm, so its edge can be at Y **-1,435**, 185 mm past the limit.

##### 8.3 Separation distance at LC-1

Method as in STR section 2 (ISO 13855, approach at right angles): S = 1,600 mm/s x T + C. T adds the light curtain, the safety controller (0.030 s) and the robot. C is 8 x (d - 14), where d is the detection capability in mm. It is 0 for the 14 mm curtain and **128 mm** for the 30 mm one. The C formula is from ISO 13855, not from the report. Robot times are from STR table 3. The 70 kg row is used for the VG-4 because 67.5 kg is above the 45 kg row; the ballast CG was held within 150 mm of the flange and the VG-4 with a head is at 147 mm.

(picture: Bar chart of required and installed separation distance in four configurations)

*Figure 2. Distance needed and distance there, LC-1 to gripper plate.*

**Table 12. Separation distance, mm (calculated, grade C; case 1 is the report, grade B)**

| **Case**                                                | **T, s** | **K x T** | **C** | **Needed** | **There** | **Margin** |
|---------------------------------------------------------|----------|-----------|-------|------------|-----------|------------|
| 1\. As tested, March 2024: VG-3, 80%, 14 mm             | 0.464    | 742       | 0     | 742        | 1,050     | +308       |
| 2\. As approved, June 2025: VG-4, 80%, 14 mm            | 0.524    | 838       | 0     | 838        | 1,050     | +212       |
| 3\. From 9 Nov 2025: as 2, VG-3 model back in DCS       | 0.524    | 838       | 0     | 838        | 865       | +27        |
| 4\. From 14 Jan 2026: as 3, 30 mm curtain               | 0.520    | 832       | 128   | 960        | 865       | **-95**    |
| 5\. **As found: from 19 May 2026, 100%**                | 0.660    | 1,056     | 128   | **1,184**  | **865**   | **-319**   |
| 6\. If DCS, payload and speed are put right, 80%, 30 mm | 0.520    | 832       | 128   | 960        | 1,050     | +90        |
| 7\. Same as 6 but at 100%                               | 0.660    | 1,056     | 128   | 1,184      | 1,050     | **-134**   |
| 8\. Same as 7 with a 14 mm curtain                      | 0.664    | 1,062     | 0     | 1,062      | 1,050     | **-12**    |

- Turning R1 down to 80% is necessary but not enough. It is still 95 mm short until the DCS model is put right.

- 100% cannot be supported with LC-1 where it is, even with the 14 mm curtain back.

- In cases 3 to 5 the needed distance is the least it could be and the distance there is the most it could be. R1 has the wrong payload, and nobody has tested how far it runs past the DCS limit at 67.5 kg or at 100%. Real stopping time and overrun in the as-found state are NE.

- A normal pick is short too. At the programmed S4 point the plate edge is 1,073 mm from LC-1 and the head edge 1,008 mm, against 1,184 mm needed.

- This is not theory. Since the override went to 100%, LC-1 was tripped by a loader at S1 on 8 July and by a forklift mast on 27 August 2026 (LOG 20872, 20893).

##### 8.4 Corrective action CA-25-009

On 27 March 2025 R1 let go of a 1,780 mm head in the carry and it struck the LC-1 post (NM-25-014). The circuit B hose had come off; the program looked only at A and carried on at 2,000 mm/s. CMMS shows the corrective action as “Closed - effective”. At the survey it was not:

**Table 13. CA-25-009 at the survey**

| **Action**                                                                    | **Found**                                                                                 | **In force** |
|-------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|--------------|
| 1\. Prove both vacuum circuits at pick and after lift, stop if either is lost | Circuit A only, at pick and after lift. Put back from memory in November 2025, without B. | In part      |
| 2\. Carry heads of 1,500 mm and over at 1,000 mm/s at most                    | All heads at 2,000 mm/s                                                                   | No           |
| 3\. Hose clamps on both circuits                                              | There                                                                                     | Yes          |

The same failure can happen again today. The VG-4 data sheet says heads over 1,370 mm are not held at speed if circuit B is lost. Of the heads now loaded, only S4 is over that size. The one thing left that makes it less likely is the hose clamps.

##### 8.5 Risk assessment

RA-24-0088 of 14 March 2024 is the only risk assessment referred to in the files, and no revision of it was found. Its summary in Rev C rated all six hazards Low. These points have moved since then:

**Table 14. RA-24-0088 hazards that need review**

| **No.** | **Hazard and measures in 2024**                                                                  | **What has changed**                                                                                                                                               |
|---------|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Struck by robot or gripper, stack side. LC-1, DCS restricted space, reset outside.               | Both measures have changed: curtain, gripper, model, speed. Not proven, Section 8.3.                                                                               |
| 2       | Struck by robot, roll side. Fence, gates with guard locking.                                     | R1 now also works at the spur, toward G1. ECR-26-004 was reviewed by L. Peters: no change to guarding.                                                             |
| 3       | Crushed between gripper and stack in teach. T1 under 250 mm/s, enabling switch.                  | Heavier, longer gripper. T1 limit unchanged.                                                                                                                       |
| 4       | Head dropped in carry. Vacuum switch, two circuits, fence.                                       | It happened. The action that followed is not in force. LC-1 is on the open side, where there is no fence.                                                          |
| 5       | Stored energy in maintenance. LP-RW2-07, brake release procedure.                                | Gripper is 23 kg heavier. Neither procedure was in the files.                                                                                                      |
| 6       | Contact with the edge of a carried head past the plate. Board, 6.5 kg at most, not in DCS model. | Heads at S4 went from 1,500 to 1,780 mm. At the pick the head edge is 42 mm past the stack-side limit, 240 mm past the right-hand limit and 110 mm from the fence. |

#### 9 Maintenance history that affects configuration

Full before and after values are in the change register. Quarterly service was done on schedule, the last on 18 August 2026.

**Table 15. Work that changed the configuration, or should have been caught by it**

| **Date**                            | **Work**                                             | **Reference**                   | **What it did**                                                                                                        |
|-------------------------------------|------------------------------------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------|
| 10 Dec 2024                         | S4 changed to 1,780 mm heads                         | WO 40119910, ECR-24-038         | Table moved out 140 mm, pick retaught                                                                                  |
| 14 Feb 2025                         | Full image taken, IMG-2502-B                         | WO 40120169                     | Last full image on file. The weekly backup job has failed since the server move that month.                            |
| 16 Apr 2025                         | CA-25-009 program changes                            | WO 40120335, ECR-25-012         | Lost on 9 Nov 2025                                                                                                     |
| 11 June 2025                        | VG-4 gripper fitted                                  | WO 40120531, ECR-25-020         | Gripper still there. Frame, payload and DCS model lost on 9 Nov 2025                                                   |
| 19 Aug 2025                         | J3 motor changed, dial mastered                      | WO 40120970                     | Motor still there. Mastering lost on 9 Nov 2025                                                                        |
| 9 to 10 Nov 2025                    | Main board changed, IMG-2502-B loaded                | WO 40121321, LOG 20723 to 20726 | Everything set after 14 Feb 2025 went back, except what was re-entered that night                                      |
| 21 Nov 2025, 3 Mar and 15 July 2026 | S3 heads creased; 2, 4 and 4 centre-row cups changed | WO 40121446, 40121818, 40122347 | Treated as worn cups. The cause is the 9 mm in the tool frame. Part rows were changed; the data sheet says whole rows. |
| 14 Jan 2026                         | LC-1 emitter and receiver changed                    | WO 40121598                     | 14 mm curtain replaced by 30 mm                                                                                        |

… (the rest is in the original file)

## GLD-AR-0231\_RevD\_RW2-R1\_change\_register.xlsx

[Open the file](output/GLD-AR-0231_RevD_RW2-R1_change_register.xlsx) · Excel workbook, 27 KB

**Sheet: Change register**

| GLD-AR-0231 Rev D. Change register, RW2-R1 head placing robot, Roll Wrap Line 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Changes since handover on 19 March 2024, in force or not at the survey of 10 September 2026. To ES-417 section 7. Short references are explained on sheet Notes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Effective date | Class | What changed | Value before | Value after | Reason | Authority (ECR and approver) | Who did the work | Evidence | Evidence grade | Effect on the rest of the cell | In force 10 Sept 2026 | Came out, or replaced by | Open item |
| 001 | 2024-06-12 | F | Press dwell, R\[21\] | 0.8 s | 1.1 s | Heads letting go of roll ends after the press. Temporary until platen temperature was understood. | ECR-24-019, R. Wheeler, 2024-06-07. Safety review: no | J. Castillo | WO 40119114; LOG 20456, 20460 | B | Cost about one roll an hour (LOG 20460). | No | 2024-08-21, row 002 |   |
| 002 | 2024-08-21 | F | Press dwell, R\[21\], put back | 1.1 s | 0.8 s | Platen HP-1 thermocouple was the real cause; replaced 2024-08-14. | ECR-24-019 (closed), R. Wheeler | J. Castillo | WO 40119436; LOG 20488, 20490. Value read at survey: CAP-26, WD | B | None. Cell back to Rev C dwell. The value was also in the image loaded in November 2025, so it survived the restore. | Yes |   |   |
| 003 | Not recorded.<br>Earliest 2024-03-20<br>Latest 2024-10-01 | F | Cable tray put up over the roll station, in the path of the R1 hose pack | No tray | Tray over the roll station. Height and route not recorded | Not recorded | None found | Not recorded | LOG 20508 and WO 40119517 both call it new. Present at survey: WD section E | C | Hose pack rubbed the tray on S2 and S4 carries. Led to row 004.<br>Reasoning for dates: not in Rev C or E-4417 of March 2024; first reported on the night of 2024-10-01. | Yes |   | OI-18 |
| 004 | 2024-10-03 | F | Via point P\[12\] OVER TRAY added to CARRY\_HD, right side (S2, S4) | Carry right to present, no point between | P\[12\] X 1,320.0 Y 690.0 Z 1,765.0, W -135 R 42, at 2,000 mm/s CNT80 | Clear the new cable tray | ECR-24-031, R. Wheeler, 2024-10-02. Safety review: no | J. Evans | WO 40119517; LOG 20509. In CAP-26; clearance 4 in at survey (WD) | B | Right-side carry goes up and over. Inside the restricted space. | Yes |   |   |
| 005 | 2024-11-06 | M | Teach pendant cable | Original cable, cut | New cable, stores 118-40310 | Cable cut | None found (WO only) | J. Evans | WO 40119689 | B | None recorded. The cable carries the pendant E-stop and enabling switch; no test of them is recorded on the WO. | Yes |   |   |
| 006 | 2024-12-10 | S | S4 lift table and head size, R\[44\] | Table centre 2,760 mm right; 1,500 mm heads; R\[44\] 1500 | Table moved out 140 mm to 2,900 mm right; 1,780 mm heads; R\[44\] 1780 | Wide rolls. No more 1,500 mm heads | ECR-24-038, R. Wheeler, 2024-11-20. Safety review: yes, L. Peters | J. Castillo | WO 40119910; LOG 20545. At survey: WD section B, CAP-26 | B | Class S because the head reaches further. At the pick the 1,780 mm head edge is 42 mm past the DCS stack-side limit, 240 mm past the right-hand limit and 110 mm from the fence (calculated). The head is not in the DCS model. ECR note says no change to the stopping basis. E-4417 not updated. | Yes |   | OI-15, OI-18 |
| 007 | 2024-12-10 | F | S4 pick point, PICK\_HD P\[4\] | X 2,760.0 Y -400.0 Z 448.5 | X 2,900.0 Y -402.0 Z 446.0 | Follows the table move, row 006 | ECR-24-038, R. Wheeler, 2024-11-20. Safety review: yes, L. Peters | J. Castillo | WO 40119910; LOG 20545 | B | Last good S4 value with a correct tool frame. | No | 2025-11-10, row 027 | OI-07 |
| 008 | 2025-03-27 | S | Hold on S4: operators to stay behind the yellow line in front of LC-1 while S4 runs | No such rule | Rule in force from 13:10 | Near miss NM-25-014: 1,780 mm head released in the carry, struck the LC-1 post. Circuit B hose had come off | None found. Release logged by C. Bowman | C. Bowman (log entry) | LOG 20597 to 20599; CA-25-009 | B | Interim measure only, to last "until JC changes the program". The program changed on 2025-04-16; no written end to the rule was found. That program change has since been lost (rows 022, 026) and the line is worn off (WD). | No | 2025-04-16, rows 009 and 010 (by its own terms) | OI-19 |
| 009 | 2025-04-16 | S | Vacuum proof in PICK\_HD, user alarm 4 | Circuit A (DI\[21\]) at pick only. No check after lift | Circuits A and B (DI\[21\] and DI\[22\]) at pick and again after lift. User alarm 4 if lost | Action 1 of CA-25-009 | ECR-25-012, R. Wheeler, 2025-04-04. Safety review: yes, L. Peters | J. Castillo | WO 40120335; LOG 20612; CA-25-009 | B | Closed the fault behind NM-25-014. Proved by pulling a cup line on A three times and on B three times. | In part | 2025-11-09, lost in the restore. An A-only check was put back, row 026 | OI-11 |
| 010 | 2025-04-16 | S | Carry speed for heads of 1,500 mm and over, CARRY\_HD | 2,000 mm/s, all heads | 1,000 mm/s for 1,500 mm and over; 2,000 mm/s below that | Action 2 of CA-25-009 | ECR-25-012, R. Wheeler, 2025-04-04. Safety review: yes, L. Peters | J. Castillo | WO 40120335; LOG 20612; CA-25-009 | B | Only S4 was affected. 30 heads run off S4. | No | 2025-11-09, row 022 | OI-11 |
| 011 | Not recorded.<br>Earliest 2025-03-27<br>Latest 2025-04-30 | S | Hose clamps on both vacuum circuits | Not recorded. Circuit B hose came off on 2025-03-27 | Clamps on circuits A and B | Action 3 of CA-25-009 | CA-25-009, closed 2025-04-30, verified by L. Peters. ECR: none found | Not recorded | CMMS corrective action CA-25-009. Present at survey: WD section E | C | Today this is the only part of CA-25-009 fully in force.<br>Reasoning for dates: after the near miss, and before the action was verified and closed. | Yes |   | OI-11 |
| 012 | 2025-06-11 | S | Gripper | Brandvik VG-3, s/n 3-0417, plate 1,280 x 1,100 mm, 38.0 kg, cup face 214.0 mm | Brandvik VG-4, s/n 4-1162, plate 1,650 x 1,100 mm, 61.0 kg, cup face 298.0 mm, 40 cups | Reason not stated in the files. ECR note: "Heavier and longer" | ECR-25-020, R. Wheeler, 2025-05-15. Safety review: yes, L. Peters. Conditions: stay at 80% override; payload schedules and DCS model updated with the tool | J. Castillo | WO 40120531; LOG 20641, 20643; data sheet VG4-1650x1100-2C. Nameplate at survey: WD | B | Load with head 44.5 to 67.5 kg. Stopping time at 80% goes from 0.420 to 0.480 s (STR table 3, 70 kg row), distance needed from 742 to 838 mm. No stop test was made. All three conditions of the ECR were broken later: rows 020, 021, 033. | Yes |   | OI-14 |
| 013 | 2025-06-11 | S | Tool frame 1, Z | 214.0 mm | 298.0 mm | New gripper length | ECR-25-020, R. Wheeler, 2025-05-15. Safety review: yes, L. Peters | J. Castillo | WO 40120531 (pointer check within 0.5 mm) | B | No reteach needed. Reach of the tool changes, so class S. | No | 2025-11-09, rows 019 and 025 | OI-07 |
| 014 | 2025-06-11 | S | Payload schedules 1 and 2 | 1: 44.5 kg, CG Z 11.2 cm<br>2: 38.0 kg, CG Z 9.6 cm | 1: 67.5 kg, CG Z 14.7 cm<br>2: 61.0 kg, CG Z 13.1 cm<br>(CG from data sheet; the keyed CG and inertia were not written down) | New gripper mass. Condition of ECR-25-020 | ECR-25-020, R. Wheeler, 2025-05-15. Safety review: yes, L. Peters | J. Castillo | WO 40120531; data sheet | B | Motion, braking and collision detection work from these values. | No | 2025-11-09, row 021 | OI-09 |
| 015 | 2025-06-11 | S | DCS user model 1 (gripper box) | VG-3 box, X ±640 Y ±550 Z 0 to 214<br>Pos./Speed signature 2217385108, total 3180442917 | VG-4 outline (exact points not recorded)<br>Pos./Speed signature 1883907462, total 2946071355 | New gripper size. Condition of ECR-25-020 | ECR-25-020, R. Wheeler, 2025-05-15. Safety review: yes, L. Peters | J. Castillo | WO 40120531 (run at 80% against the stack-side limit, plate edge stays inside) | B | Kept the true plate edge at Y -1,250, so 1,050 mm from LC-1. Restricted space itself not changed. | No | 2025-11-09, row 020 | OI-10 |
| 016 | 2025-08-19 | M | J3 motor | Original motor, serial not recorded | Motor s/n C238F1190, stores 118-40772 | Noisy. J3 growling at the elbow | None found (WO only) | J. Evans | WO 40120970; LOG 20678, 20680. Nameplate at survey: WD | B | Needed J3 mastered again, row 017. | Yes |   |   |
| 017 | 2025-08-19 | S | J3 master count, dial fixture, applied in DCS | -2036518 | -1998204 | Follows the motor change | None found (WO only) | J. Evans | WO 40120970 (four stacks and roll end within 0.5 mm of pointer marks, no touch-up) | B | Class S because DCS places the robot from this mastering. Last mastering done with a fixture. | No | 2025-11-09, rows 019 and 024 | OI-06 |
| 018 | 2025-11-09 | M | Controller main board | Original board, serial not recorded | Exchange unit MB-70932 | Controller dead since 2025-11-08, 21:50. Main board failed | None found (WO only) | C. Bowman | WO 40121321; LOG 20723 to 20725; WO 40121384. Sticker at survey: WD | B | All controller memory had to be loaded again, row 019. | Yes |   |   |
| 019 | 2025-11-09 | S | Controller memory loaded from image IMG-2502-B of 2025-02-14 | Programs and settings as of 2025-11-08, including rows 009, 010, 013, 014, 015 and 017 | Programs and settings as of 2025-02-14. Some re-entered the same night, rows 023 to 027 | Newest full image on the server. The weekly backup job had failed since the server move in February 2025 | None found | C. Bowman | WO 40121321; mail C. Bowman to J. Castillo 2025-11-10; LOG 20725 | B | WO says "Returned to production as before". It was not. Rows 020, 021 and 022 went back and nobody recorded it. R\[30\] went back to its February count. J. Castillo planned to go through her 2025 changes after Thanksgiving 2025; no record that this was done. | In part | Re-entered that night: rows 023 to 027 | OI-02, OI-05, OI-16 |
| 020 | 2025-11-09 | S | DCS user model 1 went back to the VG-3 box | VG-4 outline<br>Pos./Speed signature 1883907462, total 2946071355 | VG-3 box, X ±640 Y ±550 Z 0 to 214<br>Pos./Speed signature 2217385108, total 3180442917 | Effect of the image load, row 019 | None found | C. Bowman (not aware, nothing recorded) | CAP-26 DCS report and WD, against WO 40120531 | C | VG-4 plate edge can pass the stack-side limit by 185 mm, to Y -1,435. Distance there falls from 1,050 to 865 mm. WD reads the old signature as "not changed"; it is the sign of the loss.<br>Reasoning: values at survey are grade A. Date taken from the image load, the only event that explains it. | Yes |   | OI-10 |
| 021 | 2025-11-09 | S | Payload schedules 1 and 2 went back to VG-3 | 1: 67.5 kg<br>2: 61.0 kg | 1: 44.5 kg, CG Z 11.2 cm<br>2: 38.0 kg, CG Z 9.6 cm | Effect of the image load, row 019 | None found | C. Bowman (not aware, nothing recorded) | CAP-26; WD section C, against WO 40120531 | C | R1 plans motion and braking for 23 kg less than it carries. Seven false J3 collision alarms followed from 2025-11-19, which led to row 028. Stop times in STR table 3 cannot be relied on.<br>Reasoning: as row 020. | Yes |   | OI-09 |
| 022 | 2025-11-09 | S | Carry speed for heads of 1,500 mm and over went back | 1,000 mm/s | 2,000 mm/s | Effect of the image load, row 019 | None found | C. Bowman (not aware, nothing recorded) | CAP-26: CARRY\_HD has no slow branch and is dated 2024-10-03, before row 010 | C | 1,780 mm heads travel at the speed of the near miss. Undoes action 2 of CA-25-009, which CMMS still shows as closed and effective.<br>Reasoning: as row 020. | Yes |   | OI-11 |
| 023 | 2025-11-09 | F | Controller clock set by hand | Clock lost with the board | 31 days slow. Does not follow daylight saving time | Needed after the board change | None found | C. Bowman | LOG 20725; mail 2025-11-10. Error: CAP-26 stamped 2026-08-10 08:44 against WD 2026-09-10 09:44 | B | Every controller stamp after this is 31 days early, plus one hour in daylight saving time. See sheet Clock check. | Yes |   | OI-04 |
| 024 | 2025-11-09 | S | J3 master count, set by eye on the witness mark, applied in DCS | -1998204 (-2036518 as loaded from the image) | -1997311 | J3 "way out" after the image load, because the image had the count for the old motor | None found | C. Bowman | Mail 2025-11-10; WO 40121321. CAP-26: count, and DCS mastering applied 2025-11-09 23:38 true time | B | 893 counts from the dial-fixture value. Witness mark about half a line off at survey. DCS position rests on it. | Yes |   | OI-06 |
| 025 | 2025-11-10 | S | Tool frame 1, Z, entered by hand | 298.0 mm (214.0 as loaded from the image) | 289.0 mm | VG-4 length had gone with the image load. Read from the gripper sticker | None found | C. Bowman | Mail 2025-11-10; CAP-26; WD (sticker 298.0, "last digits hard to read") | B | R1 goes 9 mm too far along the tool. Taught around at S1, S2, S4, roll end (row 027) and later the spur (row 031). Not at S3, which was not run that night for want of 1,000 mm heads (LOG 20726): there the cups go 9 mm too low, bottom out and crease heads, and centre cups wear out (LOG 20731, 20792, … | Yes |   | OI-07, OI-08 |
| 026 | 2025-11-10 | S | Vacuum check put back in PICK\_HD, with user alarm 4 | A and B at pick and after lift (A at pick only as loaded from the image) | A at pick, A after lift. B is not checked | T. Jones noticed the check after the lift was gone | None found | C. Bowman | Mail 2025-11-10; WO 40121321; CAP-26 (PICK\_HD dated 2025-11-10 01:52 true time) | B | Looks like CA-25-009 but misses circuit B, the one that failed in the near miss. A lost B circuit raises no alarm. | Yes |   | OI-11 |
| 027 | 2025-11-10 | F | Touch-up of S1, S2, S4 picks and the roll end | S1 Z 452.0; S2 Z 449.5; S4 X 2,900.0 Y -402.0 Z 446.0; roll end Y 1,618.4 | S1 -2,350.1 / -399.6 / 461.2<br>S2 1,250.3 / -400.2 / 458.4<br>S4 2,900.2 / -401.8 / 455.1<br>Roll end 0.4 / 1,609.5 / 620.0 | Points "a bit off" after the restore | None found | C. Bowman | Mail 2025-11-10; LOG 20726; CAP-26 (PICK\_HD 01:52, PLACE\_HD 02:14 true time) | B | Shifts of 9.2, 8.9, 9.1 and 8.9 mm cancel the 9.0 mm error in row 025. These points are wrong as soon as the frame is put right. | Yes |   | OI-07 |
| 028 | 2026-01-04 | F | Collision guard, INIT\_R1 | 100 | 70 | Three J3 collision trips in one night "for nothing" | None found | J. Evans | LOG 20758. CAP-26 (INIT\_R1 dated 2026-01-04 03:22 true time) | B | No J3 collision alarm since. Hides row 021. R1 has to push harder before it stops on a real touch. Class to be reviewed by machine safety. | Yes |   | OI-05, OI-09 |
| 029 | 2026-01-14 | S | Light curtain LC-1, emitter and receiver | SL4-1650-14: 14 mm detection, 14 ms response | SL4-1650-30: 30 mm detection, 10 ms response, made 2025 week 41 | Emitter failed 2026-01-13. None in stores; 11 weeks on the 14 mm one | None found. WO says "like for like" | C. Bowman | WO 40121598; LOG 20764, 20766. Nameplate at survey: WD | B | Not like for like. C term goes from 0 to 128 mm; needed distance at 80% from 838 to 960 mm against 865 mm there. The cell has been short since this day even at 80%. Needs a 30 mm test rod. | Yes |   | OI-13, OI-14 |
| 030 | 2026-02-06 | S | Gate G2 latch adjusted | Not recorded | Not recorded | Fence trip on R1 from the G2 latch | None found (log only) | D. Koski | LOG 20778. G2 stopped R1 at survey: WD section E | B | Class S because G2 is a protective device. No check after the adjustment is recorded. | Yes |   | OI-05 |
| 031 | 2026-03-11 | F | Reject spur: spur table, REJ\_HD, call in MAIN\_RW2, signals DI\[14\], DI\[15\], DO\[34\] | Every head goes to the roll end | On DI\[14\] R1 drops the head on the spur table at X -2,640 Y 880 Z 598, approach Z 1,050 | Take the head off rejected rolls | ECR-26-004, R. Wheeler, 2026-02-02. Safety review: yes, L. Peters | J. Castillo | WO 40121660; LOG 20800. CAP-26 (REJ\_HD stamped 2026-02-08, true date 2026-03-11) | B | Inside the restricted space. Taught with the short tool frame, so the drop height has the 9 mm in it. Rejected heads also count in R\[30\]. Not on E-4417. RA-24-0088 not revised. | Yes |   | OI-07, OI-15, OI-18 |
| 032 | 2026-04-18 | S | General override, attended trial | 80% | 90% from 10:05 to 14:10, then back to 80% | See how much rate there was to gain | ECR-26-011, R. Wheeler, 2026-04-16. Safety review: yes, L. Peters | J. Castillo | LOG 20822, 20824; ECR-26-011; mail J. Castillo 2026-05-28 | B | 4.1% more rolls. Stacks loaded first and LC-1 side barricaded. No stop time exists for 90%. No permanent change was asked for. | No | 2026-04-18, 14:10, same day |   |
| 033 | 2026-05-19 | S | General override, MAIN\_RW2 | 80% | 100% | 140 rolls on the floor after the No. 4 machine outage | None found. J. Castillo wrote on 2026-05-28 that she had not approved it; B. Taylor replied on 2026-05-29 to leave it | Night shift, logged by E. Chavez | LOG 20850; mail 2026-05-28 and 29. CAP-26 (MAIN\_RW2 stamped 2026-04-18 21:41, true time 2026-05-19 22:41) | B | Breaks the 80% condition of ECR-25-020. Stopping time 0.480 to 0.620 s (70 kg row). Needed distance 1,184 mm against 865 there, 319 short. Backlog was clear on 2026-05-24 (LOG 20854). The controller stamp falls on the date of the approved trial; it is not the trial. | Yes |   | OI-01, OI-03 |
| 034 | 2026-06-30 | S | Vacuum timeout, R\[22\] | 50 (0.5 s) | 150 (1.5 s) | No vacuum three times on S1, warped heads | None found | Night shift, logged by E. Chavez | LOG 20868. Value: CAP-26, WD; WO 40122068 read 50 on 2026-05-12, WO 40122542 read 150 on 2026-08-18 | B | More time for a poor seal at pick. The same time runs on the check after the lift, so R1 stops up to 1 s later if a head is lost there. Class S because that check is part of CA-25-009. | Yes |   | OI-12 |

**Sheet: Separation check**

| Separation distance at LC-1, mm |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S = 1,600 x T + 8 x (d - 14), method of ISO 13855 as used in STR-24-017 section 2. Robot times: STR-24-017 table 3, 45 kg row for the VG-3, 70 kg row for the VG-4 (67.5 kg). LC-1 plane at Y -2,300 (WD). Grey cells are inputs; the rest are formulas. All cases are calculations (grade C) except 1, … |   |   |   |   |   |   |   |   |   |   |   |
| Case | Detection capability d | Curtain response, ms | Safety controller, ms | Robot stop, ms | T, s | K x T | C | Needed | Nearest plate edge, Y | There | Margin |
| 1. As tested, March 2024: VG-3, 80%, 14 mm | 14 | 14 | 30 | 420 | 0.464 | 742.4 | 0 | 742 | -1250 | 1050 | 308 |
| 2. As approved, June 2025: VG-4, 80%, 14 mm | 14 | 14 | 30 | 480 | 0.524 | 838.4 | 0 | 838 | -1250 | 1050 | 212 |
| 3. From 9 Nov 2025: as 2, VG-3 model back in DCS | 14 | 14 | 30 | 480 | 0.524 | 838.4 | 0 | 838 | -1435 | 865 | 27 |
| 4. From 14 Jan 2026: as 3, 30 mm curtain | 30 | 10 | 30 | 480 | 0.52 | 832 | 128 | 960 | -1435 | 865 | -95 |
| 5. AS FOUND. From 19 May 2026: as 4, 100% | 30 | 10 | 30 | 620 | 0.66 | 1056 | 128 | 1184 | -1435 | 865 | -319 |
| 6. DCS, payload and speed put right: VG-4, 80%, 30 mm | 30 | 10 | 30 | 480 | 0.52 | 832 | 128 | 960 | -1250 | 1050 | 90 |
| 7. Same as 6 but 100% | 30 | 10 | 30 | 620 | 0.66 | 1056 | 128 | 1184 | -1250 | 1050 | -134 |
| 8. Same as 7 with a 14 mm curtain | 14 | 14 | 30 | 620 | 0.664 | 1062.4 | 0 | 1062 | -1250 | 1050 | -12 |
| 9. As found but turned down to 60% | 30 | 10 | 30 | 385 | 0.425 | 680 | 128 | 808 | -1435 | 865 | 57 |
| Case 9: 60% leaves 57 mm to the plate edge but not to a 1,780 mm head, whose edge can be at Y -1,500, 800 mm from LC-1. It is not a way round OI-01. |   |   |   |   |   |   |   |   |   |   |   |
| Plate edge Y -1,435: DCS stops the VG-3 box (half-length 640) at Y -1,250; the VG-4 plate half-length is 825. |   |   |   |   |   |   |   |   |   |   |   |
| At the programmed S4 pick (Y -401.8) the plate edge is 1,073 mm and the 1,780 mm head edge 1,008 mm from LC-1. Both are less than case 5 needs. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Clock check**

| Controller clock against the shift log, after 9 November 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rule: true time = controller stamp + 31 days, + 1 hour when daylight saving time is in force. The last column shows how many minutes later the log entry was written. All are under 12 minutes, so the rule holds for the whole period. |   |   |   |   |   |   |
| Controller stamp | Controller event | Log or sheet time | Log entry | Daylight saving | True time of controller event | Log entry later by, min |
| 2025-10-19 05:36 | SRVO-050 J3 | 2025-11-19 05:40 | LOG 20730, collision alarm on the swing | No | 2025-11-19 05:36 | 4 |
| 2025-11-01 04:11 | SRVO-050 J3 | 2025-12-02 04:15 | LOG 20737, collision alarm, S4 head on | No | 2025-12-02 04:11 | 3 |
| 2025-11-14 23:47 | SRVO-050 J3 | 2025-12-15 23:50 | LOG 20743, collision alarm J3 | No | 2025-12-15 23:47 | 2 |
| 2025-11-27 01:33 | SRVO-050 J3 | 2025-12-28 01:35 | LOG 20753, collision alarm J3 | No | 2025-12-28 01:33 | 1 |
| 2025-12-04 03:26 | SYST-026 power up | 2026-01-04 03:30 | LOG 20758, guard backed off | No | 2026-01-04 03:26 | 3 |
| 2025-12-13 21:34 | SRVO-004 fence open | 2026-01-13 21:40 | LOG 20764, LC-1 emitter dark | No | 2026-01-13 21:34 | 5 |
| 2026-01-06 11:52 | SRVO-004 fence open | 2026-02-06 11:55 | LOG 20778, G2 latch | No | 2026-02-06 11:52 | 2 |
| 2026-03-07 07:12 | SRVO-004 fence open | 2026-04-07 08:15 | LOG 20817, pallet jack handle at S4 | Yes | 2026-04-07 08:12 | 3 |
| 2026-04-18 21:19 | SRVO-004 fence open | 2026-05-19 22:20 | LOG 20849, loader broke LC-1 at S2 | Yes | 2026-05-19 22:19 | 1 |
| 2026-04-18 21:41 | MAIN\_RW2 modified | 2026-05-19 22:50 | LOG 20850, R1 up to 100 | Yes | 2026-05-19 22:41 | 9 |
| 2026-05-30 00:09 | User alarm 3 | 2026-06-30 01:20 | LOG 20868, no vacuum 3x on S1 | Yes | 2026-06-30 01:09 | 10 |
| 2026-06-07 18:44 | SRVO-004 fence open | 2026-07-08 19:50 | LOG 20872, loader at S1 | Yes | 2026-07-08 19:44 | 6 |
| 2026-06-21 03:27 | SRVO-001 panel E-stop | 2026-07-22 04:30 | LOG 20880, panel E-stop, strap | Yes | 2026-07-22 04:27 | 3 |
| 2026-07-27 09:38 | SRVO-004 fence open | 2026-08-27 10:40 | LOG 20893, forklift mast in LC-1 | Yes | 2026-08-27 10:38 | 2 |
| 2026-08-10 08:44 | Alarm log written to USB | 2026-09-10 09:44 | WD, files to USB started 09:44 | Yes | 2026-09-10 09:44 | 0 |

**Sheet: Considered, not entered**

| Considered and left out of the register |   |   |   |
|---|---|---|---|
| So that nobody has to look for them twice. ES-417 section 7: routine lubrication, consumables and inspections are not entered. |   |   |   |
| Date | Item | Reference | Why it is not a register row |
| 2025-02-14 | Full image IMG-2502-B taken | WO 40120169, LOG 20582 | Changed nothing in the cell. It is what was loaded in row 019 |
| 2025-11-21, 2026-03-03, 2026-07-15 | Centre-row cups changed at the gripper: 2, 4 and 4 | WO 40121446, 40121818, 40122347 | Consumables. They are a symptom of row 025 |
| 2024-05-14 to 2026-08-18 | Ten quarterly services, PM-R1-Q | WO 40119025 and nine later | Inspection and lubrication. Readings are used as evidence for rows 033 and 034 |
| 2025-07-22 | Vacuum pump filters | WO 40120897 | Consumables |
| 2024 to 2026 | Lift table hoses, check valves and height eyes (RW2-HT) | 16 work orders | Like-for-like repair. No changed height or position is recorded. The S4 move is row 006 |
| 2026-06-04, open | Pallet guides at S1 and S2 | ECR-26-015, CA-26-018 | Approved, not fitted at the survey. Open item OI-20 |
| 2025-02-17 | R1 restarted after the weekend power outage | LOG 20583 | Homed first time, nothing changed |
| Not recorded | Yellow line at S4 worn away | WD section E | Wear, not a change. See row 008 and OI-19 |
| 2024-03-19 to 2026-09-10 | Other Roll Wrap 2 assets (WD2, CR1, HP1, SC2, CV21, UE2) | CMMS | Outside the boundary of this record |

**Sheet: Notes**

| Notes to the register |   |
|---|---|
| Read with GLD-AR-0231 Rev D, sections 1.1 and 14. |   |
| Item | Meaning |
| Class | S: can alter stopping performance, reach, a protective device, the safety configuration or a corrective action. F: function, rate, range, motion or logic. M: parts, no change of function or setting. The higher class governs. |
| Evidence grade | A: read or measured at the survey. B: written at the time by the person who did the work. C: inferred, reasoning given in the row. The grade is for the change itself. Where the value was also read at the survey, the evidence column says so. |
| In force | At the survey on 10 September 2026. "In part" means some of the change is still there. |
| Dates | Work order completion date, or the log entry where it is closer to the event. Controller stamps after 9 November 2025 have been converted, see Clock check. |
| Order | By effective date. A row with no known date is placed at its latest possible date. |
| Two rows for one event | Where a value went back because of the image load (row 019), it has its own row, because its state today is different from the others. |
| Short references | CAP-26: controller capture 2026-09-10. WD: walkdown sheet 2026-09-10. WO: CMMS work order. LOG: shift log entry number. STR: STR-24-017. OI: open item in section 14 of the record. |
| Initials in the shift log | EC E. Chavez, CB C. Bowman, JE J. Evans, TJ T. Jones, JC J. Castillo, DK D. Koski. Read from the CMMS names; the log itself has only initials. |
| None found | No ECR and no approval for the change is in the CMMS export, the logs or the mail supplied. It does not prove that none was ever given. |
