# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## APA\_Software\_Design\_Outline.docx

[Open the file](inputs/APA_Software_Design_Outline.docx) · Word document, 39 KB

**Software design: house outline**

For any cell with a PLC and a robot. June 2025. S. Torres

The design comes before the code. Whoever programs the job should be able to work from these two files without guessing, and the customer's lead should be able to follow the first half of the Word document. Ten to fifteen pages is normal. Add a section if the job needs one.

#### File 1. Design document (Word)

1.  **Scope and references.** What the software covers, what it does not, and the documents and revisions it was designed from.

2.  **Structure.** PLC tasks, programs and main routines with scan rates. Who owns what between PLC, robot, safety task and HMI. A block diagram.

3.  **Modes.** What each mode allows, and what it takes to get in and out.

4.  **Sequence.** State diagram, drawn. Then each state in words: what it does, what it waits for, where it goes. Include the loop logic.

5.  **Robot interface.** How the PLC selects, starts, holds, aborts and resumes a robot program, signal by signal. Who sets and who clears each one.

6.  **Stops, faults and recovery.** How each stop works, how the operator gets running again from each, and what happens after a power loss.

7.  **Data.** Recipe, job status, job record, counters. Types and units. Mark what is retained.

8.  **HMI.** The screens needed, what each shows and which commands it sends. No artwork.

9.  **Assumptions and open points.** Anything you decided that somebody else should know about.

#### File 2. Tables (Excel)

| **Sheet**     | **Contents**                                                                                                                             |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Sequence      | One row for each way out of each state: state number, name, entry actions, condition to leave, next state, time limit, alarm on time-out |
| Outputs       | Every PLC output and every PLC-to-robot signal down the side, every state across the top, and what each one is in each state             |
| Alarms        | Number, text the operator sees, cause, reaction class, what clears it                                                                    |
| Parameters    | Every timer limit and set value with its units, default, and who may change it                                                           |
| Check numbers | Worked results the programmer tests the code against                                                                                     |

#### How we do things

- The PLC owns the sequence. The robot owns its motion. The HMI only asks. The safety task is designed separately, and the standard program never stands in for a safety function.

- One state at a time. Number states in tens so there is room to add. Keep 900 and up for stopped and recovery states.

- Times in the PLC are whole seconds in a DINT. Timers are milliseconds.

- Time limit on any step that waits for a device: twice the typical time, rounded up to the next 5 seconds. A robot process move that depends on the recipe gets 125% of its planned time. Steps that wait for a person have no time limit.

- Use tag names from the electrical drawings as they stand. New tags: Seq\_ for sequence, Par\_ parameters, Rcp\_ recipe, Job\_ job data, Alm\_ alarms, Hmi\_ HMI requests.

Alarm numbers:

| **Range** | **Group**                |
|-----------|--------------------------|
| 100s      | Safety                   |
| 200s      | Robot                    |
| 300s      | Table, arbor, hydraulics |
| 400s      | Spindle and discs        |
| 500s      | Air and dust             |
| 600s      | Job, recipe, HMI         |

Reaction classes:

| **Class** | **Meaning**                                                                                      |
|-----------|--------------------------------------------------------------------------------------------------|
| S         | Safety stop. The safety task has already stopped the machine; the sequence follows               |
| R         | Retract and hold. Off the work now, process stopped, wait                                        |
| F         | Finish and hold. Finish what is in hand, then wait. Say what "in hand" means: blade, side or job |
| W         | Warn. Carry on                                                                                   |

## FW\_PG-1\_how\_the\_guys\_want\_it\_to\_run.eml

[Open the file](inputs/FW_PG-1_how_the_guys_want_it_to_run.eml) · email, 2 KB

```
From: Heather Hoffman <heather@algierspointautomation.com>
To: Abigail Tanaka <abigail@algierspointautomation.com>
Cc: Silvia Torres <silvia@algierspointautomation.com>
Date: Fri, 06 Mar 2026 10:12:44 -0600
Subject: FW: PG-1, how the guys want it to run

Abigail,

Liam's note after he sat down with Guadalupe. I told him yes to all six. They add to Rev B, nothing in it changes, so I haven't reissued the document.

Heather


-----Original Message-----
From: Liam Burke <lburke@petersroadpropeller.com>
Sent: Thursday, March 5, 2026 3:47 PM
To: Heather Hoffman <heather@algierspointautomation.com>
Cc: Guadalupe Anderson <ganderson@petersroadpropeller.com>
Subject: PG-1, how the guys want it to run

Heather,

Guadalupe and I went over the write-up. It reads right to us. Here is what she wants on top of it.

1. Gate request button. Don't stop in the middle of a blade when somebody hits it. Finish the blade, send the robot home, stop the spindle, then let us in. When we come back out, shut it, reset, hit Start and it goes on to the next blade.

2. If it does get stopped part way through a blade (E-stop, Stop button, dust, whatever), it should ask what to do with that blade: do it over, skip it and go to the next one, or end the job. It's her call every time because she has to go look at the metal. Don't let it decide.

3. Entergy drops us about once a month in the summer. When the power comes back it needs to know what job it was on, which side, grit and blade, which blades are done, and how much is used on the disc. Same question as number 2 if it was on a blade.

4. A lot of what comes in has one or two dinged blades and the rest are fine. Let her tick which blades to do when she sets up the job. All of them ticked to start with. Same blades on both sides. Example, last week we had a 42 five-blade right hand, R-05, that only needed 2 and 4.

5. Minutes left on the screen, for the side it's on and for the whole job. Doesn't have to be perfect. She wants to know if she can go to lunch.

6. Put the side on the screen in big letters, and when it's waiting on a flip say so. Nobody wants to grind the same side twice.

Thanks,
Liam

Liam Burke
Shop Manager
Peters Road Propeller Works
Harvey, Louisiana
```

## PG-1\_Cell\_Layout.pdf

[Open the file](inputs/PG-1_Cell_Layout.pdf) · PDF, 23 KB

```
Gate GS-1, 5 ft, locking
Turntable
Arbor
60 in max
propeller
0 deg, blade 1 mark
Robot M-20iD/25
Reach 72 in
Disc magazine,
drawer filled from outside
Emptied from outside
Check stand PE-401
Hydraulic
unit
Service
position
Pendant
Dust collector
DC-1
Duct to table hood
PLC panel
R-30iB Plus
Operator station
HMI, Start, Stop, Gate request,
Reset, E-stop, key, stack light
Jib crane, 12 ft arm
16'-0"
14'-0"
60
120
240
Used-disc bin
Algiers Point Automation LLC
New Orleans, LA
PG-1 propeller grinding cell, plan view
Peters Road Propeller Works, Harvey, LA
Dwg 2607-M-001  Rev 1  2/24/2026
Drawn D. Bryant   Scale: none, dims in feet
```

## PG-1\_Functional\_Description\_RevB.docx

[Open the file](inputs/PG-1_Functional_Description_RevB.docx) · Word document, 41 KB

**PG-1 Propeller Grinding Cell**

Functional description, job 2607, Rev B, March 2, 2026

| **Item**             | **Detail**                                                                                           |
|----------------------|------------------------------------------------------------------------------------------------------|
| Customer             | Peters Road Propeller Works, Harvey, LA. Liam Burke, shop manager; Guadalupe Anderson, lead finisher |
| Prepared by          | Heather Hoffman, Algiers Point Automation                                                            |
| Agreed with customer | Walked through with L. Burke and G. Anderson at the shop, Feb 26, 2026                               |
| Rev A, Feb 19        | First issue                                                                                          |
| Rev B, Mar 2         | Added disc life rule (4.3) and the fault table (section 6) after the shop visit                      |

#### 1. What the cell is for

Peters Road reconditions workboat propellers. After weld repair and pitching, two finishers grind and polish every blade by hand, which takes most of a shift on a 48 inch wheel. PG-1 does the grinding and polishing of both faces of each blade. One finisher loads, flips and unloads with the jib crane and otherwise gets on with other work. Weld repair, pitching, edges and balancing stay manual and are outside this job.

Propellers run from 24 to 60 inches diameter, three to five blades, right or left hand. The list is in PG-1_Recipes.xlsx. The shop does one propeller at a time and five to eight a week.

#### 2. Equipment

| **Equipment**    | **Notes**                                                                                                                                                                                                                                                   |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Robot            | FANUC M-20iD/25 with R-30iB Plus controller. Carries the grinding spindle on an active force flange. The robot controller runs the force flange; the PLC only sends it a force setpoint.                                                                    |
| Grinding spindle | Electric, 7 inch fiber discs, quick-change disc holder. PowerFlex 525 drive under the PLC.                                                                                                                                                                  |
| Turntable        | Single servo axis, Kinetix 5300, absolute encoder, spring-set brake. Blade 1 goes on the mark, pointing at the robot with the table at 0 degrees, whichever side is up. Blade numbers are paint-marked on the propeller and stay the same through the flip. |
| Arbor            | Hydraulic expanding arbor up through the hub bore. Double-solenoid detented valve, so it stays where it was put if the power goes.                                                                                                                          |
| Disc magazine    | Three stacks, one per grit (60, 120, 240), 20 discs each. Filled from outside the fence through a shuttered drawer. Robot shows the tool to a photo-eye at the check stand after each pick.                                                                 |
| Used-disc bin    | Robot strips the old disc here. Emptied from outside the fence.                                                                                                                                                                                             |
| Dust collector   | Cartridge unit with airflow proving switch and filter pressure switch.                                                                                                                                                                                      |
| Controls         | Compact GuardLogix 5069-L306ERMS2, PanelView HMI, all on EtherNet/IP. Operator station with Start, Stop, Gate request, Reset, E-stop and an Auto/Manual key. Small pendant at the turntable with Clamp, Unclamp and Load OK.                                |

#### 3. Modes

- Auto. Runs a job. Key in Auto, gate shut and locked, robot controller in Remote with the teach pendant off.

- Manual. Key in Manual, gate shut and locked. From the HMI, one thing at a time: turn the table to a blade, run the spindle, change a disc, send the robot home or to the service position, run the dust collector. Arbor clamp and unclamp are from the pendant with the gate open.

- Teach. Robot pendant on, T1. The PLC must leave the robot alone and only show status.

#### 4. A normal job

##### 4.1 Load

1.  Finisher picks the recipe on the HMI and types in the shop job number.

2.  With the gate open, sets the propeller on the arbor, blade 1 on the table mark, side A up. Presses Clamp. When the HMI shows clamped, takes the crane away and presses Load OK.

3.  Shuts the gate, presses Reset, then Start.

##### 4.2 Grind

The cell sounds the horn for 3 seconds before anything moves on every Start. It then starts the dust collector, proves airflow, and works through side A. It does one grit at a time, every blade, before going to the next grit: 60, then 120, then 240. A recipe with zero contact time for a grit skips that grit. For each blade the table turns to the blade and the brake sets before the robot comes in.

When side A is finished the robot goes home, the spindle stops, the table returns to 0 and the blue light comes on. The finisher opens the gate with the Gate request button, unclamps, flips the propeller, puts blade 1 back on the mark, clamps, presses Load OK, shuts the gate, resets and starts side B. Side B runs the same way with its own paths and times. After side B the cell parks the same way and shows the job complete for unloading.

The dust collector runs on for 60 seconds after the spindle stops, then shuts off.

##### 4.3 Discs

- Disc life is in minutes of contact, by grit, in the recipe workbook. The robot tells the PLC when the disc is on the metal. A disc may be used right up to its life.

- A disc is never changed part way through a blade. If the disc on the tool does not have enough life left for the whole of the next blade, change it first.

- Every grit on every side starts with a new disc. A part-used disc goes in the bin; it cannot go back in the stack. At the end of a side the robot strips the last disc, so the tool is empty for the flip.

- The spindle must be at a standstill for a disc change.

- The PLC keeps a count for each stack. The finisher sets the count on the HMI when he refills. Before a job starts, the cell works out how many discs of each grit the whole job needs, both sides, and will not start if any stack is short. It says which grit and how many more.

#### 5. Stopping

- Stop button. The robot comes off the blade, the spindle stops, and the cell holds where it is.

- Stop after this blade, on the HMI. Finishes the blade in hand, then holds.

- Gate request button. See Liam Burke's email of March 5 for how the shop wants this one.

- E-stop. See PG-1_Safety_Functions.pdf.

Nothing restarts by itself after any stop. It always takes Start, and after a safety stop it takes Reset and then Start.

#### 6. When something goes wrong

This is what the customer agreed to. The HMI names the trouble in plain words each time.

| **No.** | **What happens**                                              | **What the cell should do**                                                   |
|---------|---------------------------------------------------------------|-------------------------------------------------------------------------------|
| 1       | E-stop pressed, or gate forced                                | Safety stop. Dust collector keeps running for its 60 seconds.                 |
| 2       | Plant air lost                                                | Come off the blade, stop the spindle, hold                                    |
| 3       | Dust airflow lost while grinding                              | Come off the blade, stop the spindle, hold                                    |
| 4       | Spindle drive trips, or spindle drops out of speed on a blade | Come off the blade, stop the spindle, hold                                    |
| 5       | Robot cannot hold force for 2 seconds                         | Robot comes off by itself and reports it. Stop the spindle, hold              |
| 6       | Arbor pressure lost                                           | Come off the blade, stop the spindle, hold. The table must not turn           |
| 7       | Table out of position or brake not set while grinding         | Come off the blade, stop the spindle, hold                                    |
| 8       | No disc seen at the check stand after a pick                  | Strip and pick again, three tries in all, then hold                           |
| 9       | Used-disc bin full                                            | Carry on to the next disc change and hold there until it is emptied           |
| 10      | Stack empty, or drawer open, when a disc is due               | Hold at the disc change. Refill or shut the drawer, press Start, carry on     |
| 11      | Stack low (about 4 left)                                      | Warn only                                                                     |
| 12      | Dust filter dirty                                             | Warn. Finish this side, then do not start another side until it is dealt with |
| 13      | Hydraulic oil low                                             | Warn. Finish the job, then do not start another job                           |
| 14      | Robot fault, or robot link lost                               | Stop the spindle, hold. The robot stops itself                                |
| 15      | HMI lost                                                      | Carry on. Yellow light                                                        |
| 16      | Any step takes longer than its limit                          | Hold, and say what the cell was waiting for                                   |

#### 7. Lights and horn

| **Light** | **On when**                                                                                                 |
|-----------|-------------------------------------------------------------------------------------------------------------|
| Green     | Job running                                                                                                 |
| Yellow    | Any warning                                                                                                 |
| Red       | Safety stop, or held on a fault                                                                             |
| Blue      | Waiting for the finisher: load, flip, unload, or a held cell ready for Start                                |
| Horn      | 3 seconds before motion on every Start, and one 2 second blast when the cell first stops and needs somebody |

#### 8. Job record

Keep the last 100 jobs on the controller and show them on the HMI: shop job number, recipe, start and finish, discs used by grit, and any blade that was redone or skipped.

#### 9. Acceptance

Factory test at our shop in Algiers the week of May 11, 2026, on a customer-supplied 48 inch four-blade NAB wheel, recipe R-07, both sides. The cell ships to Harvey after that.

## PG-1\_IO\_List\_Rev3.xlsx

[Open the file](inputs/PG-1_IO_List_Rev3.xlsx) · Excel workbook, 16 KB

**Sheet: PLC IO**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Controller 5069-L306ERMS2. Standard outputs go off if the controller faults or goes to Program. |   |   |   |   |   |   |
| Slot | Module | Point | Type | Tag | Description | Notes |
| 1 | 5069-IB16 | 0 | DI | PB\_Start | Start button, operator station | 1 = pressed |
| 1 | 5069-IB16 | 1 | DI | PB\_Stop | Stop button, operator station | NC contact. 0 = pressed |
| 1 | 5069-IB16 | 2 | DI | PB\_GateReq | Gate request button | 1 = pressed |
| 1 | 5069-IB16 | 3 | DI | PB\_Reset | Reset button, also wired to safety input | 1 = pressed |
| 1 | 5069-IB16 | 4 | DI | SS\_Auto | Key switch, Auto | Both 0 = between positions |
| 1 | 5069-IB16 | 5 | DI | SS\_Manual | Key switch, Manual |   |
| 1 | 5069-IB16 | 6 | DI | PB\_Clamp | Clamp, table pendant | 1 = pressed |
| 1 | 5069-IB16 | 7 | DI | PB\_Unclamp | Unclamp, table pendant | 1 = pressed |
| 1 | 5069-IB16 | 8 | DI | PB\_LoadOK | Load OK, table pendant | 1 = pressed |
| 1 | 5069-IB16 | 9 | DI | spare |   |   |
| 1 | 5069-IB16 | 10 | DI | PS101\_AirOK | Plant air pressure switch, 80 psi | 1 = OK |
| 1 | 5069-IB16 | 11 | DI | DC1\_Running | Dust collector starter aux | 1 = running |
| 1 | 5069-IB16 | 12 | DI | DC1\_FlowOK | Dust collector airflow switch | 1 = flow proven |
| 1 | 5069-IB16 | 13 | DI | DC1\_FilterHi | Filter differential pressure high | 1 = dirty |
| 1 | 5069-IB16 | 14 | DI | spare |   |   |
| 1 | 5069-IB16 | 15 | DI | spare |   |   |
| 2 | 5069-IB16 | 0 | DI | ARB\_Clamped | PS-201 arbor clamp pressure | 1 = clamped |
| 2 | 5069-IB16 | 1 | DI | ARB\_Unclamped | LS-202 arbor retracted | 1 = retracted |
| 2 | 5069-IB16 | 2 | DI | HPU\_Running | Hydraulic unit starter aux | 1 = running |
| 2 | 5069-IB16 | 3 | DI | HPU\_LevelLow | Hydraulic oil level | 1 = low |
| 2 | 5069-IB16 | 4 | DI | TBL\_BrakeReleased | PX-203 turntable brake open | 1 = open |
| 2 | 5069-IB16 | 5 | DI | TBL\_BrakeSet | PX-204 turntable brake closed | 1 = set |
| 2 | 5069-IB16 | 6 | DI | TBL\_HomeProx | PX-205 table zero flag | On within 1 deg of zero. Cross-check for the absolute encoder only |
| 2 | 5069-IB16 | 7 | DI | MAG60\_Low | 60 grit stack low | 1 = 4 or fewer |
| 2 | 5069-IB16 | 8 | DI | MAG60\_Empty | 60 grit stack empty | 1 = empty |
| 2 | 5069-IB16 | 9 | DI | MAG120\_Low | 120 grit stack low | 1 = 4 or fewer |
| 2 | 5069-IB16 | 10 | DI | MAG120\_Empty | 120 grit stack empty | 1 = empty |
| 2 | 5069-IB16 | 11 | DI | MAG240\_Low | 240 grit stack low | 1 = 4 or fewer |
| 2 | 5069-IB16 | 12 | DI | MAG240\_Empty | 240 grit stack empty | 1 = empty |
| 2 | 5069-IB16 | 13 | DI | BIN\_Full | Used-disc bin full | 1 = full |
| 2 | 5069-IB16 | 14 | DI | DISC\_Present | PE-401 disc on tool, at check stand | Only means anything while the robot is at the check stand |
| 2 | 5069-IB16 | 15 | DI | MAG\_DrawerClosed | Magazine drawer shut | 1 = shut |
| 3 | 5069-OB16 | 0 | DO | LT\_Green | Stack light green |   |
| 3 | 5069-OB16 | 1 | DO | LT\_Yellow | Stack light yellow |   |
| 3 | 5069-OB16 | 2 | DO | LT\_Red | Stack light red |   |
| 3 | 5069-OB16 | 3 | DO | LT\_Blue | Stack light blue |   |
| 3 | 5069-OB16 | 4 | DO | HORN | Stack horn |   |
| 3 | 5069-OB16 | 5 | DO | LT\_StartPB | Start button lamp |   |
| 3 | 5069-OB16 | 6 | DO | LT\_GateReq | Gate request button lamp | Flash while waiting, steady when unlocked |
| 3 | 5069-OB16 | 7 | DO | spare |   |   |
| 3 | 5069-OB16 | 8 | DO | DC1\_Run | Dust collector starter | Maintained |
| 3 | 5069-OB16 | 9 | DO | HPU\_Run | Hydraulic unit starter | Maintained. Needed with the gate open for clamping |
| 3 | 5069-OB16 | 10 | DO | SOL\_Clamp | Arbor clamp solenoid | Detented valve. Pulse until switch makes, then off. Never both |
| 3 | 5069-OB16 | 11 | DO | SOL\_Unclamp | Arbor unclamp solenoid | As above |
| 3 | 5069-OB16 | 12 | DO | SOL\_BrakeRelease | Turntable brake release | Spring-set. 1 = release |
| 3 | 5069-OB16 | 13 | DO | spare |   |   |
| 3 | 5069-OB16 | 14 | DO | spare |   |   |
| 3 | 5069-OB16 | 15 | DO | spare |   |   |
| 4 | 5069-IB8S | 0-1 | Safety DI | (safety task) | E-stop, operator station, ch 1 and 2 |   |
| 4 | 5069-IB8S | 2-3 | Safety DI | (safety task) | E-stop, table pendant, ch 1 and 2 |   |
| 4 | 5069-IB8S | 4-5 | Safety DI | (safety task) | Gate switch, ch 1 and 2 |   |
| 4 | 5069-IB8S | 6-7 | Safety DI | (safety task) | Spindle standstill relay, ch 1 and 2 |   |
| 5 | 5069-OBV8S | 0-3 | Safety DO | (safety task) | Robot E-stop and fence inputs |   |
| 5 | 5069-OBV8S | 4-5 | Safety DO | (safety task) | Spindle and table drive STO |   |
| 5 | 5069-OBV8S | 6 | Safety DO | (safety task) | Gate lock solenoid |   |
| 5 | 5069-OBV8S | 7 | Safety DO | (safety task) | spare |   |

**Sheet: Drives**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant |   |   |   |
|---|---|---|---|
| On EtherNet/IP. |   |   |   |
| Device | Tag / signal | Direction | Meaning |
| Spindle, PowerFlex 525 | SPN\_Start | PLC to drive | Run. Maintained |
|   | SPN\_SpeedRef\_rpm | PLC to drive | DINT, rpm. Scaled to Hz in the add-on block |
|   | SPN\_AtSpeed | Drive to PLC | Within 5% of reference |
|   | SPN\_Faulted | Drive to PLC | Drive tripped, or link to drive lost |
|   | SPN\_FaultReset | PLC to drive | Pulse 500 ms |
| Turntable, Kinetix 5300 | TBL axis | Motion group | Scaled in degrees. Position 0 = blade 1 on the mark. Absolute, no homing run needed. Use the normal motion instructions |
|   | TBL direction | Note | 0 to 360 degrees, turns either way. Blades are numbered clockwise from above with side A up. Plus is counterclockwise from above, so with side A up it brings 2, 3, 4 to the robot in order. With side B up the numbers run the other way round the hub |
|   | TBL\_InPos | Built in PLC | Axis at target within 0.05 deg and standing still |
| HMI, PanelView | HMI\_Heartbeat | HMI to PLC | Toggles once a second |

**Sheet: From safety task**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant |   |
|---|---|
| Status the safety task hands to the standard program. Read only, except the last one. |   |
| Tag | Meaning |
| S\_EStopOK | All E-stops released and circuit healthy |
| S\_GateClosed | Gate shut |
| S\_GateLocked | Gate shut and lock proven |
| S\_SpindleZero | Spindle proven at standstill |
| S\_ResetNeeded | Stop cause is cleared, waiting for Reset |
| S\_CellSafe | E-stops OK, gate locked, reset done. Robot and drives are enabled |
| GateUnlockReq | Written by the standard program. Asks the safety task to unlock. The safety task decides. Drop it to let the gate lock again once shut |

**Sheet: Robot map**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant; robot side P. Castillo |   |   |   |   |
|---|---|---|---|---|
| Robot is an EtherNet/IP adapter. 16-bit words, word.bit. \* = normally on. |   |   |   |   |
| Robot setup: program select PNS, base number 0. START for continue only = TRUE. CSTOPI for abort = TRUE. PROD\_START depends on PNSTROBE = TRUE. Remote master = UOP. |   |   |   |   |
| Direction | Word.bit | Robot signal | Name | Use |
| PLC to robot | 0.0 | UI\[1\] | \*IMSTP | Immediate stop. Keep on |
| PLC to robot | 0.1 | UI\[2\] | \*HOLD | Off = controlled pause |
| PLC to robot | 0.2 | UI\[3\] | \*SFSPD | Safe speed. Keep on |
| PLC to robot | 0.3 | UI\[4\] | CSTOPI | Abort the running program |
| PLC to robot | 0.4 | UI\[5\] | FAULT RESET | Reset robot fault |
| PLC to robot | 0.5 | UI\[6\] | START | Continue a paused program. Falling edge |
| PLC to robot | 0.6 | UI\[7\] | HOME | Not used, leave off |
| PLC to robot | 0.7 | UI\[8\] | ENBL | Keep on to allow motion and starts |
| PLC to robot | 0.8 | UI\[9\] | PNS1 | Program select, value 1 |
| PLC to robot | 0.9 | UI\[10\] | PNS2 | Program select, value 2 |
| PLC to robot | 0.10 | UI\[11\] | PNS3 | Program select, value 4 |
| PLC to robot | 0.11 | UI\[12\] | PNS4 | Program select, value 8 |
| PLC to robot | 0.12 | UI\[13\] | PNS5 | Program select, value 16 |
| PLC to robot | 0.13 | UI\[14\] | PNS6 | Program select, value 32 |
| PLC to robot | 0.14 | UI\[15\] | PNS7 | Program select, value 64 |
| PLC to robot | 0.15 | UI\[16\] | PNS8 | Program select, value 128 |
| PLC to robot | 1.0 | UI\[17\] | PNSTROBE | Read the program select bits |
| PLC to robot | 1.1 | UI\[18\] | PROD\_START | Start the selected program. Falling edge |
| PLC to robot | 1.8 | DI\[101\] | RetractReq | Come off the blade and go to CLEAR. Robot looks at it all through GRIND\_BLADE |
| PLC to robot | 1.9 | DI\[102\] | SpindleAtSpeed | GRIND\_BLADE will not touch the blade without it |
| PLC to robot | 1.10 | DI\[103\] | TableLocked | In position and brake set. GRIND\_BLADE will not come in without it |
| PLC to robot | 1.11 | DI\[104\] | SpindleStopped | DISC\_DROP and DISC\_PICK will not run without it |
| PLC to robot | 1.15 | DI\[108\] | PLC\_Heartbeat | Toggle once a second |
| PLC to robot | 2.0 - 2.7 | GI\[1\] | PathID | From the recipe, by side |
| PLC to robot | 2.8 - 2.11 | GI\[2\] | BladeNo | 1 to 5. For the robot screen and log |
| PLC to robot | 2.12 - 2.13 | GI\[3\] | GritCode | 1 = 60, 2 = 120, 3 = 240 |
| PLC to robot | 3.0 - 3.7 | GI\[4\] | Force\_N | Newtons |
| Robot to PLC | 0.0 | UO\[1\] | CMDENBL | Remote, enabled, no fault. Ready to be started from the PLC |
| Robot to PLC | 0.1 | UO\[2\] | SYSRDY | Servo power on |
| Robot to PLC | 0.2 | UO\[3\] | PROGRUN | Program running |
| Robot to PLC | 0.3 | UO\[4\] | PAUSED | Program paused |
| Robot to PLC | 0.4 | UO\[5\] | HELD | Hold is in effect |
| Robot to PLC | 0.5 | UO\[6\] | FAULT | Robot in fault |
| Robot to PLC | 0.6 | UO\[7\] | ATPERCH | Robot at HOME |
| Robot to PLC | 0.7 | UO\[8\] | TPENBL | Teach pendant is on |
| Robot to PLC | 0.8 | UO\[9\] | BATALM | Controller or encoder battery low |
| Robot to PLC | 0.9 | UO\[10\] | BUSY | Controller busy |
| Robot to PLC | 0.10 - 1.1 | UO\[11\]-UO\[18\] | SNO1 - SNO8 | Program number read back |
| Robot to PLC | 1.2 | UO\[19\] | SNACK | Pulse. Number has been read and SNO is good |
| Robot to PLC | 1.3 | UO\[20\] | RESERVED |   |
| Robot to PLC | 1.8 | DO\[101\] | InContact | Disc is on the metal |
| Robot to PLC | 1.9 | DO\[102\] | RetractDone | Off the blade and at CLEAR after a RetractReq. Goes off when RetractReq goes off |
| Robot to PLC | 1.10 | DO\[103\] | ProgDone | Last program ran to its normal end. Goes off when the next one starts. Stays off after a retract or abort |
| Robot to PLC | 1.11 | DO\[104\] | ClearOfTable | Tool is outside the table swing. On at HOME, CLEAR, magazine, bin, check stand and service |
| Robot to PLC | 1.12 | DO\[105\] | AtCheckStand | Disc is in front of the photo-eye |
| Robot to PLC | 1.13 | DO\[106\] | ForceFault | Could not hold force for 2 s. Robot has come off to CLEAR and ended. Goes off at the next program start |
| Robot to PLC | 1.14 | DO\[107\] | AtService | At service position |
| Robot to PLC | 1.15 | DO\[108\] | Rbt\_Heartbeat | Toggles once a second |
| Robot to PLC | 2.0 - 2.7 | GO\[1\] | PathID\_Echo | Path the robot has loaded. Good from PROGRUN on |

**Sheet: Robot programs**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant; from P. Castillo 3/5 |   |   |   |   |   |
|---|---|---|---|---|---|
| All run from Auto and Manual. HOME, CLEAR and the rest are taught points. All ends are outside the table swing. |   |   |   |   |   |
| No. | Name | Can start from | What it does | Ends at | Typical time, s |
| 1 | GO\_HOME | Any of the taught points | Straight home | HOME | 8 |
| 2 | RECOVER | Anywhere | Slow. Backs off 150 mm along the tool axis first, then home. The one to use after an abort, or when nobody knows where the robot is | HOME | 20 |
| 11 | DISC\_DROP | HOME, CLEAR or check stand | Strips the disc in the bin. Fine to run with no disc on | Bin | 12 |
| 12 | DISC\_PICK | HOME or bin | Picks from the GritCode stack and shows the tool to the photo-eye | Check stand | 18 |
| 20 | GRIND\_BLADE | HOME, CLEAR or check stand | One blade, one face, one grit. Uses PathID, GritCode and Force\_N. With RetractReq it comes off, goes to CLEAR and ends | CLEAR | Contact time from recipe + 24 |
| 30 | GO\_SERVICE | HOME | Tool at waist height beside the table for maintenance. Start GO\_HOME to come back | Service | 10 |

**Sheet: Device times**

| PG-1 I/O list, job 2607, Rev 3, 3/6/2026, D. Bryant |   |   |
|---|---|---|
| Typical, from the vendor sheets or measured on the bench. Robot program times are on the sheet before this one. |   |   |
| Step | Waiting for | Typical time, s |
| Hydraulic unit start | HPU\_Running | 2 |
| Clamp | ARB\_Clamped | 4 |
| Unclamp | ARB\_Unclamped | 3 |
| Dust collector start | DC1\_Running and DC1\_FlowOK | 10 |
| Spindle to speed, any grit | SPN\_AtSpeed | 5 |
| Spindle to standstill, any speed | S\_SpindleZero | 8 |
| Brake release | TBL\_BrakeReleased | 0.5 |
| Turn the table, any move | TBL\_InPos | 8 |
| Brake set | TBL\_BrakeSet | 0.5 |
| Robot come off blade | RetractDone | 3 |
| Robot program select | SNACK with matching SNO | 0.5 |
| Robot program start | PROGRUN | 0.5 |
| Gate unlock, once conditions are met | S\_GateLocked off | 1 |

## PG-1\_Recipes.xlsx

[Open the file](inputs/PG-1_Recipes.xlsx) · Excel workbook, 8 KB

**Sheet: Recipes**

| PG-1 recipes, job 2607, 3/9/2026, P. Castillo |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contact time is minutes per blade, from the offline path runs. 0 = grit not used. Side A is the pressure face, side B the suction face. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recipe | Dia, in | Blades | Hand | Material | Path ID side A | Path ID side B | Side A 60 grit, min | Side A 120 grit, min | Side A 240 grit, min | Side B 60 grit, min | Side B 120 grit, min | Side B 240 grit, min | Notes |
| R-01 | 24 | 3 | RH | Mn bronze | 11 | 12 | 1.6 | 1.3 | 1.5 | 1.4 | 1.1 | 1.3 | Skiff / small crewboat |
| R-02 | 28 | 4 | RH | NAB | 21 | 22 | 2.1 | 1.7 | 1.9 | 1.8 | 1.5 | 1.7 |   |
| R-03 | 32 | 3 | LH | Mn bronze | 31 | 32 | 2.7 | 2.1 | 2.4 | 2.4 | 1.9 | 2.2 |   |
| R-04 | 36 | 4 | RH | NAB | 41 | 42 | 3.2 | 2.6 | 3 | 2.8 | 2.3 | 2.6 |   |
| R-05 | 42 | 5 | RH | NAB | 51 | 52 | 3.9 | 3.1 | 3.6 | 3.4 | 2.8 | 3.2 | Crewboat, pairs with R-06 |
| R-06 | 42 | 5 | LH | NAB | 53 | 54 | 3.9 | 3.1 | 3.6 | 3.4 | 2.8 | 3.2 | Mirror of R-05 |
| R-07 | 48 | 4 | RH | NAB | 61 | 62 | 5.2 | 4.2 | 4.8 | 4.6 | 3.7 | 4.3 | Acceptance test propeller |
| R-08 | 48 | 4 | LH | NAB | 63 | 64 | 5.2 | 4.2 | 4.8 | 4.6 | 3.7 | 4.3 | Mirror of R-07 |
| R-09 |   |   |   |   |   |   |   |   |   |   |   |   | Reserved, 52 in push boat wheel. No paths yet, leave the slot |
| R-10 | 54 | 4 | RH | 316L stainless | 71 | 72 | 6.4 | 5.1 | 5.9 | 5.7 | 4.6 | 5.2 |   |
| R-11 | 60 | 4 | RH | NAB | 81 | 82 | 8.1 | 6.4 | 7.3 | 7.2 | 5.7 | 6.5 | Largest the table takes |
| R-12 | 36 | 4 | RH | NAB | 41 | 42 | 0 | 0 | 3 | 0 | 0 | 2.6 | R-04, polish only |
| R-13 | 60 | 5 | RH | NAB | 83 | 84 | 6.6 | 5.2 | 5.9 | 5.9 | 4.6 | 5.3 | Dredge tender |

**Sheet: Discs**

| Discs by grit |   |   |   |   |   |
|---|---|---|---|---|---|
| 7 inch fiber discs. Same for every recipe. |   |   |   |   |   |
| Grit | GritCode | Life, contact min | Spindle speed, rpm | Force, N | Stack holds |
| 60 | 1 | 12 | 4500 | 90 | 20 |
| 120 | 2 | 15 | 4000 | 70 | 20 |
| 240 | 3 | 20 | 3000 | 45 | 20 |

**Sheet: Time display**

| For the minutes-remaining display |   |   |
|---|---|---|
| Use these on top of contact time. They already have the overlaps in them. Load, flip and unload are not counted. |   |   |
| Item | Seconds | Count it |
| Side start-up | 60 | Once per side |
| Robot in and out | 24 | Every blade, every grit |
| Table turn with brake | 12 | Every blade, every grit, including the first |
| Disc change | 45 | Every disc fitted, including the first of each grit. Covers spindle down, strip, pick, check and spindle up |

## PG-1\_Safety\_Functions.pdf

[Open the file](inputs/PG-1_Safety_Functions.pdf) · PDF, 4 KB

```
Algiers Point Automation LLC   Job 2607   PG-1 safety functions, issue 2, March 4, 2026
Page 1
PG-1 safety functions
Job 2607. Issue 2, March 4, 2026. D. Bryant. Taken from the risk assessment, ANSI/A3 R15.06 and ISO 13849-1.
These run in the safety task of the GuardLogix and are built and validated separately from the standard program. This
sheet is here so the standard program fits around them.
Safety functions
No.
Function
Trips on
What the safety task does
Level
SF1
Emergency
stop
Operator station or table
pendant E-stop
Robot controlled stop, then servo power off (category 1).
Spindle and table drives lose torque (STO). Table brake
sets as its release output is dropped. Spindle coasts, 8 s
typical
PL d, Cat 3
SF2
Gate interlock
Gate opened, or lock lost,
while S_CellSafe is on
As SF1
PL d, Cat 3
SF3
Gate lock
GateUnlockReq from the
standard program
Unlocks only when the spindle is proven at standstill and
the robot is at HOME or its servo power is off. Once
unlocked, takes away torque from the spindle and table and
holds the robot by its fence input
PL d, Cat 3
SF4
Reset
Reset button
Accepted only with the gate shut and all E-stops released,
on button release. Locks the gate and gives S_CellSafe.
Does not start anything
PL d, Cat 3
SF5
Teach
Robot pendant on, T1
Fence input is bypassed by the robot controller for T1 with
the enabling switch held. Spindle and table stay without
torque
By robot
controller
What the standard program has to respect
• S_CellSafe goes off every time the gate is unlocked, including a planned opening for load, flip or unload. A
planned opening is not a fault and should not raise an alarm.
• The standard program drops all its own run and motion commands when S_CellSafe goes off and does not put
them back when it returns. Start has to be pressed.
• SOL_BrakeRelease is a standard output. It must be off whenever S_CellSafe is off.
• The arbor may only be clamped or unclamped with the gate open and S_SpindleZero on. The hydraulic unit may
run with the gate open.
• After an SF1 or SF2 trip during a grind the disc may be resting on the blade. The robot will have a fault to reset
and a paused program. Do not carry on with that program. Abort it and recover the robot.
• The dust collector is not stopped by any safety function.
• The magazine drawer has a shutter that closes the fence opening when it is pulled out, and the bin has a fixed
chute. Filling and emptying them does not need the gate.
```
