# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PG-1\_Software\_Design.docx

[Open the file](output/PG-1_Software_Design.docx) · Word document, 806 KB

**PG-1 Propeller Grinding Cell**

Control software design, job 2607, Rev A, March 2026

| **Item**       | **Detail**                                                                                                               |
|----------------|--------------------------------------------------------------------------------------------------------------------------|
| What this is   | How the PLC runs the cell. The PLC code is written from this document and its tables workbook, PG-1_Software_Tables.xlsx |
| Who reads what | Sections 1 to 4 are for anybody who works with the cell. Sections 5 to 9 are for the programmer                          |
| Customer       | Peters Road Propeller Works, Harvey, LA                                                                                  |
| Rev A          | First issue                                                                                                              |

#### 1. Scope and references

This covers the standard PLC program: the cell sequence for both sides of a propeller, the robot handshake, disc changes, every stop and how to get going again, the job data, and what each HMI screen shows.

It does not cover the safety task (D. Bryant), the robot path programs (P. Castillo) or HMI artwork.

| **Designed from**                                                                     | **Issue**                |
|---------------------------------------------------------------------------------------|--------------------------|
| PG-1 Functional description                                                           | Rev B, March 2, 2026     |
| PG-1 how the guys want it to run, L. Burke email, all six points agreed by H. Hoffman | March 5 and 6, 2026      |
| PG-1 I/O list, with robot map, robot programs and device times                        | Rev 3, March 6, 2026     |
| PG-1 Recipes                                                                          | March 9, 2026            |
| PG-1 Safety functions                                                                 | Issue 2, March 4, 2026   |
| PG-1 Cell layout, 2607-M-001                                                          | Rev 1, February 24, 2026 |
| Software design: house outline                                                        | June 2025                |

**Where Liam’s six points are**

|     | **What the shop asked for**                                                            | **Where it is**                           |
|-----|----------------------------------------------------------------------------------------|-------------------------------------------|
| 1   | Gate button finishes the blade first, then lets you in, then goes on to the next blade | 4.5 and 6.4                               |
| 2   | Blade stopped part way: ask. Do it over, skip it, or end the job                       | 6.2                                       |
| 3   | Power cut: remember the job, side, grit, blade, blades done and disc use               | 6.3 and 7.2                               |
| 4   | Tick which blades to do. All ticked to start with, same on both sides                  | 4.3 and the Job setup screen, 8           |
| 5   | Minutes left, this side and whole job                                                  | 7.4 and the Run screen, 8                 |
| 6   | Side in big letters, and say so when it is waiting on a flip                           | States 260 and 320, and the Run screen, 8 |

#### 2. Structure

(picture: Block diagram: HMI, PLC standard program, PLC safety task, robot controller, drives and field devices)

*Figure 1. Who talks to whom*

| **Who**               | **Owns**                                                                                                              | **Never does**                 |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------|--------------------------------|
| PLC, standard program | The sequence. Which blade, which grit, when to change a disc. Table, spindle, arbor, dust collector, lights, job data | Stand in for a safety function |
| Robot                 | How it moves, the grinding force, its taught points. It backs off by itself if it cannot hold force                   | Decide what comes next         |
| PLC, safety task      | E-stops, gate and lock, Reset, drive torque. It tells the standard program what is safe with the S\_ tags             | Start anything                 |
| HMI                   | Screens. It asks, the PLC decides. If it goes dead the cell carries on                                                | Hold the only copy of any data |

[TABLE]

Robot and drives are on EtherNet/IP at a 20 ms packet interval. While the robot link is lost, P_Inputs holds every robot input at 0 so nothing is done on stale data. Only T_Cell writes the Seq\_ tags and the job status in 7.2. T_Slow hands it the HMI requests and writes the job record.

#### 3. Modes

| **Mode** | **To get in**                                                                                | **What it allows**                                                                                                                                                                                                             | **To get out**                                                                                              |
|----------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Auto     | Key in Auto, gate shut and locked, Reset done, robot controller in Remote, robot pendant off | Runs a job from the Start button                                                                                                                                                                                               | Turn the key. With a job running the cell comes off the blade, stops and holds (alarm 606). The job is kept |
| Manual   | Key in Manual, gate shut and locked, Reset done. No job running (a held job is fine)         | One thing at a time from the HMI: turn the table to a blade, run the spindle, change a disc, robot home, robot to service, dust collector. Clamp and Unclamp from the table pendant with the gate open and the spindle stopped | Turn the key to Auto. Stop ends whatever is moving                                                          |
| Teach    | Robot pendant on, T1                                                                         | The PLC leaves the robot alone and shows status only. It sends no start, abort or reset. \*IMSTP, \*HOLD, \*SFSPD and ENBL stay on. Spindle and table have no torque                                                           | Pendant off, Remote, gate shut, Reset                                                                       |

- Key between positions (both inputs 0) counts as neither: nothing starts.

- Manual uses the same robot handshake, interlocks and time limits as Auto, and sounds the horn for 3 seconds before anything turns or moves.

- A disc changed in Manual is booked the same way as in Auto. If a job is held, the new disc counts for it.

- GO_SERVICE only starts from HOME, so the PLC sends the robot home first if it has to. GO_HOME brings it back. Opening the gate with the robot at service needs an E-stop first. See open point 1 in section 9.

- After Teach the PLC does not trust where the robot is unless it is at HOME. The next Start brings it home slowly first.

#### 4. Sequence

##### 4.1 The job in one picture

Figure 2 shows it. The cell is always in exactly one numbered state. Blue boxes wait for the finisher. Everything else runs by itself. A normal job is: set up, load, side A, flip, side B, unload. Each side does all its blades in 60 grit, then all in 120, then all in 240.

##### 4.2 Every Start goes the same way

Start never jumps back into the middle of something. After a load, a flip, a gate visit or a fault, it always goes check, horn, robot ready, then “what is next?”. In the check (state 030) the cell wants all of these. If one is missing it stays put and says which.

- **Every time:** key in Auto, Reset done, robot pendant off, plant air on, propeller clamped and Load OK pressed, the trouble that stopped it put right, and the blade question answered if there is one. The question does not block Start while the robot still has to be brought home. It comes after that.

- **New side:** dust filter not dirty.

- **New job:** recipe good, job number typed, at least one blade ticked, hydraulic oil not low, and enough discs on hand of every grit for both sides. If not, the screen says which grit and how many more.

Discs on hand is the count the finisher typed in, less what the robot has picked since. If the stack’s low switch is on, it counts as 4 at most. If the empty switch is on, it counts as 0.

(picture: State diagram of the normal job: set-up and load, start chain, what-is-next decision, blade loop, disc change, end of side, flip and unload)

*Figure 2. A normal job*

##### 4.3 What is next?

This is the loop. After every Start, every disc change and every blade the cell comes back to state 070 and asks these questions in this order. The first yes wins.

1\. Did somebody press “Stop after this blade”? Stop and hold.

2\. Is there nothing left to do on this side, or was the job ended? Go to the end of the side.

3\. Did somebody ask for the gate? Go home and let them in.

4\. Is the dust collector not running with good airflow? Start it.

5\. Is the tool empty, is the disc from another grit or side, or is there not enough life left on it for the **whole** of the next blade? Change the disc.

6\. Otherwise turn to the next blade and grind it.

The next blade is the lowest numbered ticked blade not yet done, in the lowest grit not yet finished. A grit with zero time in the recipe is passed over. Because the answer comes from the list of blades done, it comes out right after a skip, a do-over or a power cut.

**Discs.** A disc may be used right up to its life, never past it. Example, R-07 side A in 60 grit: each blade takes 5.2 minutes and a disc lasts 12. Two blades are 10.4 minutes. A third would make 15.6, so blade 3 gets a new disc. A blade finished normally adds its recipe time to the disc. A blade stopped part way adds the time the disc was really on the metal.

##### 4.4 Which way the table turns

Blade numbers are painted on and do not change when the propeller is flipped. Blade 1 is always at 0 degrees. Side A up, the table turns plus to bring 2, 3, 4. Side B up, the numbers run the other way round the hub, so the same blades are at different angles:

|                           | **Blade 1** | **Blade 2** | **Blade 3** | **Blade 4** | **Blade 5** |
|---------------------------|-------------|-------------|-------------|-------------|-------------|
| 3 blades, side A / side B | 0 / 0       | 120 / 240   | 240 / 120   |             |             |
| 4 blades, side A / side B | 0 / 0       | 90 / 270    | 180 / 180   | 270 / 90    |             |
| 5 blades, side A / side B | 0 / 0       | 72 / 288    | 144 / 216   | 216 / 144   | 288 / 72    |

Side A: angle = (blade - 1) x 360 / blades. Side B: angle = (blades + 1 - blade) x 360 / blades, and 360 is written as 0. The table goes the short way round. Right and left hand propellers are the same here; the hand is in the robot path.

##### 4.5 When it stops

However the cell stops, it ends up in one of two places: Held (920) or Gate open (320). From both, Start takes it through the same check, horn and “what is next?”. Nothing restarts by itself.

If the robot is already home, or its servo power is off, Gate request goes straight from 920 or 930 to 320. “Stop after this blade” goes from 070 to 910. A disc change that cannot go on (bin full, stack empty, drawer open, no disc after three tries) goes straight to 920, because the spindle is already stopped.

(picture: State diagram of stops and recovery: come off the blade, stop and hold, held, safety stop, gate open, bring robot home, power back)

*Figure 3. Stopping and getting going again*

##### 4.6 Every state in words

| **State** | **Name**                   | **What it does**                                                                                                                                 | **What it waits for**                                                           | **Where it goes**                                                                                                    |
|-----------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| **010**   | No job                     | Nothing moves. The HMI offers Job setup.                                                                                                         | The finisher to pick a recipe, type the job number and tick the blades.         | 020                                                                                                                  |
| **020**   | Load side A                | Screen says SIDE A UP. The gate opens on the Gate request button. Clamp, Unclamp and Load OK work from the table pendant.                        | Clamped, Load OK, gate shut, Reset, then Start.                                 | 030\. Job cancelled: 010, or 270 if a propeller is clamped                                                           |
| **030**   | Check before start         | Looks at everything that has to be right before the cell may move. Every Start comes through here.                                               | Nothing. It is one quick look.                                                  | 040 if all is well. If not, back to where it was, with the reason on the screen                                      |
| **040**   | Horn                       | Sounds the horn. Nothing moves yet.                                                                                                              | 3 seconds.                                                                      | 050                                                                                                                  |
| **050**   | Robot ready                | Clears a robot or drive fault left over from the stop.                                                                                           | The robot to say it is ready.                                                   | 070\. If the robot was paused by the Stop button it finishes that move first. If nobody can be sure where it is: 940 |
| **060**   | Dust collector on          | Starts the dust collector.                                                                                                                       | Running, and airflow proven.                                                    | 070                                                                                                                  |
| **070**   | What is next?              | Works out the next thing to do (see 4.3).                                                                                                        | Nothing. It is one quick look.                                                  | 060, 080, 120, 200, 300 or 910                                                                                       |
| **080**   | Stop spindle for disc      | Stops the spindle.                                                                                                                               | Spindle proven at standstill.                                                   | 090, or 100 if the tool is empty                                                                                     |
| **090**   | Strip disc                 | Robot strips the old disc in the bin. If the bin is full the cell holds here first.                                                              | Robot done.                                                                     | 100                                                                                                                  |
| **100**   | Pick disc                  | Robot picks a new disc of the right grit and shows it at the check stand. If the stack is empty or the drawer is open the cell holds here first. | Robot done.                                                                     | 110                                                                                                                  |
| **110**   | Check disc                 | Looks at the photo-eye.                                                                                                                          | Disc seen.                                                                      | 070\. Not seen: 090 to strip and pick again, three tries in all, then hold                                           |
| **120**   | Table brake off            | Table drive on, brake opens. Skipped if the table is already there.                                                                              | Brake open.                                                                     | 130                                                                                                                  |
| **130**   | Turn to blade              | Turns the table to the next blade, the short way round.                                                                                          | Table on position.                                                              | 140                                                                                                                  |
| **140**   | Table brake on             | Brake sets. Table drive off.                                                                                                                     | Brake set.                                                                      | 150                                                                                                                  |
| **150**   | Spindle up to speed        | Runs the spindle at the speed for this grit. If it is already running it goes straight on.                                                       | At speed, airflow good.                                                         | 160                                                                                                                  |
| **160**   | Grind blade                | Robot grinds one blade, one face, one grit, and backs off. The cell counts the time the disc is on the metal.                                    | Robot done.                                                                     | 170                                                                                                                  |
| **170**   | Blade done                 | Marks the blade done and adds its time to the disc.                                                                                              | Nothing.                                                                        | 070                                                                                                                  |
| **200**   | End of side: stop spindle  | Stops the spindle.                                                                                                                               | Spindle at standstill.                                                          | 210                                                                                                                  |
| **210**   | End of side: strip disc    | Strips the last disc so the tool is empty.                                                                                                       | Robot done.                                                                     | 220                                                                                                                  |
| **220**   | End of side: robot home    | Robot goes home.                                                                                                                                 | Robot at home.                                                                  | 230                                                                                                                  |
| **230**   | End of side: brake off     | Brake opens. Skipped if the table is already at 0.                                                                                               | Brake open.                                                                     | 240                                                                                                                  |
| **240**   | End of side: table to 0    | Turns the table back to 0, blade 1 at the robot.                                                                                                 | Table on position.                                                              | 250                                                                                                                  |
| **250**   | End of side: brake on      | Brake sets.                                                                                                                                      | Brake set.                                                                      | 260 after side A, 270 after side B or when the job was ended                                                         |
| **260**   | Flip                       | Screen says FLIP NOW, SIDE B UP. The gate opens on the Gate request button. Unclamp, Clamp and Load OK work.                                     | Unclamped, flipped, clamped, Load OK, gate shut, Reset, then Start.             | 030                                                                                                                  |
| **270**   | Unload                     | Screen says JOB COMPLETE (or JOB ENDED EARLY). The gate opens on the Gate request button. Unclamp works.                                         | Arbor let go, then "Propeller off" on the HMI.                                  | 010                                                                                                                  |
| **300**   | Pause: stop spindle        | Somebody asked for the gate. Stops the spindle. From a held cell it sounds the horn for 3 seconds first.                                         | Spindle at standstill.                                                          | 310                                                                                                                  |
| **310**   | Pause: robot home          | Robot goes home.                                                                                                                                 | Robot at home.                                                                  | 320                                                                                                                  |
| **320**   | Gate open, job paused      | Unlocks the gate. The screen shows the next blade.                                                                                               | Gate shut, Reset, then Start.                                                   | 030                                                                                                                  |
| **900**   | Come off the blade         | Tells the robot to come off. The spindle keeps turning until the disc is clear.                                                                  | Robot says it is off and clear.                                                 | 910                                                                                                                  |
| **910**   | Stop and hold              | Stops the spindle and the table. Pauses the robot if it was on its way somewhere.                                                                | Spindle at standstill.                                                          | 920                                                                                                                  |
| **920**   | Held                       | The screen says why it stopped. If a blade was in work it asks what to do with it.                                                               | The trouble put right, the blade question answered if there is one, then Start. | 030\. Gate request: 300 or 320                                                                                       |
| **930**   | Safety stop                | E-stop, or the gate was forced. The safety system has already taken the power away. All run commands are dropped.                                | E-stops out, gate shut, Reset.                                                  | 920\. Gate request: 320                                                                                              |
| **940**   | Drop the old robot program | Cancels what the robot was doing and clears its fault. It is never carried on after a safety stop.                                               | Robot ready with nothing loaded.                                                | 950                                                                                                                  |
| **950**   | Bring robot home           | Robot backs slowly away along the tool, then goes home.                                                                                          | Robot at home.                                                                  | 920 to ask about the blade, 320 if the gate was asked for, or 070                                                    |
| **990**   | Power back                 | Runs once after the power comes back. Finds the job it was on. Nothing moves.                                                                    | Robot, drives and safety system talking again.                                  | 920 if a job was running, or back to 010, 020, 260, 270 or 320                                                       |

The gaps in the numbers are left for states we may need to add. Exact conditions, time limits and alarms for every way out are on the Sequence sheet.

#### 5. Robot interface

##### 5.1 Programs, and where each may start

The PLC keeps Seq_RobotAt so that it never starts a program from the wrong place.

| **No.** | **Program** | **May start from**       | **Ends at**     | **Used in**      |
|---------|-------------|--------------------------|-----------------|------------------|
| 1       | GO_HOME     | Any taught point         | HOME (1)        | 220, 310, Manual |
| 2       | RECOVER     | Anywhere                 | HOME (1)        | 950, Manual      |
| 11      | DISC_DROP   | HOME, CLEAR, check stand | Bin (3)         | 090, 210, Manual |
| 12      | DISC_PICK   | HOME, bin                | Check stand (4) | 100, Manual      |
| 20      | GRIND_BLADE | HOME, CLEAR, check stand | CLEAR (2)       | 160              |
| 30      | GO_SERVICE  | HOME                     | Service (5)     | Manual           |

- Seq_RobotAt = 0 (not known) from the scan PROD_START comes on, and for as long as PROGRUN or PAUSED is on. Also after an abort, a power cut or TPENBL.

- It gets the end point in brackets when the program ends normally, and 2 after RetractDone or ForceFault.

- ATPERCH on with PROGRUN and PAUSED both off sets it to 1 at any time.

- From 0 or 5 only RECOVER is allowed in Auto (states 940, 950).

##### 5.2 Selecting and starting a program

R_Handshake, the same for all six programs. Seq_RbtStep gives the step.

1\. Wait for CMDENBL on, PROGRUN, PAUSED and HELD off, RetractReq off, \*HOLD on.

2\. Write the PNS bits (program number, base 0) and, for program 20, PathID, BladeNo, GritCode and Force_N. Program 12 needs GritCode. Wait Par_RbtData_ms.

3\. PNSTROBE on. Latch SNACK (it is only a pulse) and compare SNO with the number sent. 5 s limit, alarm 204.

4\. PROD_START on for Par_RbtPulse_ms, then off. **The robot starts on the falling edge**, and only while PNSTROBE is still on. For program 20 set Job_BladeInWork in the scan PROD_START comes on. For 11 and 12 set Job_ToolDisc to 2.

5\. Wait for PROGRUN. 5 s limit, alarm 205. Then PNSTROBE and the PNS bits off.

6\. Program 20: compare PathID_Echo with PathID. Different: alarm 214, come off at once. The robot is still seconds away from the blade.

7\. Done when PROGRUN is off and ProgDone is on. Do not look at ProgDone before PROGRUN has come on: until then it still shows the program before.

A Stop or class R alarm before step 4 drops the handshake and nothing has moved. After PROD_START is on, wait for PROGRUN first, then act on it. A safety stop, robot fault or lost link acts at once in every step.

(picture: Timing diagram of the robot start handshake, normal end and retract)")

*Figure 4. Start of a blade, a normal end, and a blade stopped part way (not to scale)*

##### 5.3 Come off, pause, carry on, abort

| **To do this**           | **When**                                                                 | **How**                                                                                                                          | **Done when**                                                           |
|--------------------------|--------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Come off the blade       | Stop or class R alarm with GRIND_BLADE running (900)                     | RetractReq on. Keep the spindle turning, table held, \*HOLD on. Pausing it with \*HOLD instead would leave the disc on the metal | RetractDone on and PROGRUN off. Then RetractReq off. ProgDone stays off |
| Robot came off by itself | ForceFault on                                                            | Nothing to send. Do not wait for RetractDone                                                                                     | ForceFault on, PROGRUN off                                              |
| Pause                    | Stop or class R alarm with any other program running (910)               | \*HOLD off. Note the state in Seq_HeldIn, Seq_CanContinue = 1. RetractReq would do nothing here                                  | PROGRUN off                                                             |
| Carry on                 | Next Start, if Seq_CanContinue is on and PAUSED is on (050)              | \*HOLD on, then START on for 200 ms. Falling edge. START only continues a paused program, it never starts a new one              | PROGRUN on. Back to the state in Seq_HeldIn                             |
| Abort                    | After a safety stop, robot fault, lost link, time-out or power cut (940) | \*HOLD on, CSTOPI 200 ms, then FAULT RESET 500 ms                                                                                | PROGRUN, PAUSED and FAULT off, CMDENBL on                               |
| Recover                  | Always after an abort (950)                                              | Start program 2 by 5.2. Table stays still and spindle stays stopped                                                              | ProgDone and ATPERCH on                                                 |

The robot will also show a fault after every planned gate opening, because the fence input drops. That is normal. State 050 clears it on the next Start and no alarm is raised while S_CellSafe is off.

##### 5.4 Booking what the robot did

R_RobotBook runs every scan, whatever the state. A program that finishes in the same moment somebody presses Stop is then still booked. On ProgDone coming on it looks at the program number:

- 11: Job_ToolDisc = 0, Seq_RobotAt = 3.

- 12: take 1 off Job_StackCount for the grit (not below 0), add 1 to Job_DiscsUsed, Seq_RobotAt = 4. Job_ToolDisc stays 2 until state 110 has seen the disc.

- 20: Seq_RobotAt = 2. If the state is no longer 160, mark the blade done as state 170 does.

- 1 and 2: Seq_RobotAt = 1. 30: Seq_RobotAt = 5.

##### 5.5 Signal by signal

What each output is in each state is on the Outputs sheet. This is who sets it and who clears it.

| **Signal**                                      | **Set by** | **Set when**                                                                  | **Cleared**                                                                                      |
|-------------------------------------------------|------------|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| \*IMSTP, \*SFSPD, ENBL                          | PLC        | Always on                                                                     | Never by the standard program                                                                    |
| \*HOLD                                          | PLC        | On. Equals NOT Seq_HoldRobot                                                  | By 910 to pause (and 900 on time-out). Back on in 050, when S_CellSafe goes off, and with TPENBL |
| CSTOPI, FAULT RESET, START                      | PLC        | As 5.3                                                                        | By PLC after the pulse time                                                                      |
| HOME (UI\[7\])                                  | PLC        | Never used                                                                    | \-                                                                                               |
| PNS1 to PNS8, PNSTROBE                          | PLC        | Step 2 and 3 of 5.2                                                           | By PLC once PROGRUN is on, on time-out, or S_CellSafe off                                        |
| PROD_START                                      | PLC        | Step 4 of 5.2                                                                 | By PLC after 200 ms                                                                              |
| RetractReq                                      | PLC        | State 900                                                                     | By PLC leaving 900. Must be off before the next GRIND_BLADE                                      |
| SpindleAtSpeed                                  | PLC        | SPN_Start and SPN_AtSpeed                                                     | Follows                                                                                          |
| TableLocked                                     | PLC        | TBL_InPos and TBL_BrakeSet, SOL_BrakeRelease off                              | Follows                                                                                          |
| SpindleStopped                                  | PLC        | S_SpindleZero and SPN_Start off                                               | Follows                                                                                          |
| PathID, BladeNo, GritCode, Force_N              | PLC        | Entry to 160 (GritCode also 100)                                              | By PLC leaving 160 or 900. GritCode is kept through a pause                                      |
| PLC_Heartbeat, Rbt_Heartbeat                    | Each side  | Change once a second                                                          | Link lost if no change for 3 s                                                                   |
| CMDENBL, SYSRDY, FAULT, TPENBL, ATPERCH, BATALM | Robot      | Live status                                                                   | By robot                                                                                         |
| PROGRUN, PAUSED, HELD                           | Robot      | Program running, paused, hold in effect                                       | By robot                                                                                         |
| SNACK, SNO1 to SNO8                             | Robot      | Number read back. SNO = bits 0.10 to 0.15 (1 to 32), then 1.0 (64), 1.1 (128) | SNACK by robot, a pulse                                                                          |
| ProgDone                                        | Robot      | Normal end only                                                               | By robot at the next program start                                                               |
| InContact                                       | Robot      | Disc on the metal                                                             | By robot                                                                                         |
| RetractDone                                     | Robot      | Off and at CLEAR after RetractReq                                             | By robot when RetractReq goes off                                                                |
| ForceFault                                      | Robot      | 2 s without force, robot has come off and ended                               | By robot at the next program start                                                               |
| ClearOfTable                                    | Robot      | Outside the table swing                                                       | By robot. Table may not turn without it                                                          |
| AtCheckStand, AtService                         | Robot      | At that point                                                                 | By robot. DISC_Present counts only with AtCheckStand                                             |
| PathID_Echo                                     | Robot      | Good from PROGRUN on                                                          | By robot                                                                                         |

#### 6. Stops, faults and recovery

##### 6.1 Each stop, and how to get going again

| **What happened**                                    | **What the cell does**                                                                                                                                                                                                                                 | **How the finisher gets going again**                                                                                                          |

… (the rest is in the original file)

## PG-1\_Software\_Tables.xlsx

[Open the file](output/PG-1_Software_Tables.xlsx) · Excel workbook, 56 KB

**Sheet: Sequence**

| PG-1 sequence, job 2607 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row for each way out of each state. Within a state, test the rows top to bottom and take the first true one. Section numbers (4.2, 5.2 ...) point to PG-1\_Software\_Design.docx. |   |   |   |   |   |   |   |   |   |
| "stays" = the cell does not change state, it only raises the alarm. Class R alarms: the Alarms sheet says which states watch each one. Time limits: values are on the Parameters sheet, rows marked \* run from the per-blade time. |   |   |   |   |   |   |   |   |   |
| State | Name | Entry actions | Row | Condition to leave | Next state | Time limit | Limit, s | Alarm | On the way out / notes |
| 010 | No job | All run commands off. Clear Job\_Active, Seq\_StopAfterBlade, Hmi\_ requests | 1 | Hmi\_JobAccept on, recipe valid, job number not blank, at least one blade ticked | 020 | None (person) | - | - | Copy the recipe to Job\_Rcp. Job\_BladeMask = ticks |
| 010 | No job |   | 2 | Hmi\_JobAccept on and any of those missing | stays | - | - | 601 or 602 | Shown for 10 s |
| 010 | No job |   | 3 | Seq\_GateWanted on, S\_SpindleZero on, TBL\_BrakeSet on, ATPERCH on or SYSRDY off: gate unlocks | stays | Par\_LimGateUnlock\_ms | 5 | 104 | See gate routine, 6.4 |
| 020 | Load side A | Job\_Active = 1, Job\_Side = 1. Clear Job\_LoadOK, Job\_FlipSeen, Job\_Done, Job\_Redo, Job\_Skip, Job\_DiscSide, Job\_DiscsUsed, Job\_SideStarted, Job\_EndReq, Job\_BladeInWork, Job\_BladeContact\_s, Job\_Choice. HPU\_Run on | 1 | PB\_Start pressed, S\_CellSafe on, SS\_Auto on | 030 | None (person) | - | - | Seq\_CameFrom = 020 |
| 020 | Load side A |   | 2 | Load OK pressed, table away from 0 | stays | - | - | 611 |   |
| 020 | Load side A |   | 3 | Hmi\_CancelJob on, ARB\_Unclamped on | 010 | - | - | - |   |
| 020 | Load side A |   | 4 | Hmi\_CancelJob on, ARB\_Unclamped off | 270 | - | - | - | Job\_Result = ended early |
| 020 | Load side A |   | 5 | Seq\_GateWanted on, S\_SpindleZero on, TBL\_BrakeSet on, ATPERCH on or SYSRDY off: gate unlocks | stays | Par\_LimGateUnlock\_ms | 5 | 104 | See gate routine, 6.4 |
| 020 | Load side A |   | 6 | Pendant pressed: HPU\_Running not on in time | stays | Par\_LimHpuStart\_ms | 5 | 305 |   |
| 020 | Load side A |   | 7 | Clamp pressed: SOL\_Clamp on until ARB\_Clamped. Not made in time: solenoid off | stays | Par\_LimClamp\_ms | 10 | 301 |   |
| 020 | Load side A |   | 8 | Unclamp pressed: SOL\_Unclamp on until ARB\_Unclamped. Not made in time: solenoid off | stays | Par\_LimUnclamp\_ms | 10 | 302 |   |
| 030 | Check before start | One scan. Run the start checks (4.2) | 1 | All checks pass | 040 | One scan | - | - | From 020: write the start time, open the job record. From 260: Job\_Side = 2. If Job\_Choice is set, carry it out (6.2). Clear class R alarms whose cause has gone, and Seq\_StopAfterBlade |
| 030 | Check before start |   | 2 | Any check fails | back to Seq\_CameFrom | - | - | 601 to 604, 608 or 610 | Entry actions of that state are not run again (they would wipe Load OK and the job) |
| 040 | Horn | HORN on. Seq\_HornArmed = 1 | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 040 | Horn |   | 2 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop |   |
| 040 | Horn |   | 3 | Par\_HornStart\_ms has passed | 050 | - | - | - | HORN off |
| 050 | Robot ready | Seq\_HoldRobot off (\*HOLD back on). If FAULT: pulse FAULT RESET. If SPN\_Faulted: pulse SPN\_FaultReset. If axis fault: reset it | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 050 | Robot ready |   | 2 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop |   |
| 050 | Robot ready |   | 3 | CMDENBL on, PAUSED on, Seq\_CanContinue on: pulse START, then PROGRUN on | back to Seq\_HeldIn | - | - | - | Seq\_Resumed = 1, so that state skips its entry actions and picks up at "program running". Once START is on, wait for PROGRUN before acting on Stop |
| 050 | Robot ready |   | 4 | FAULT off, SYSRDY on, and any of: PAUSED on with Seq\_CanContinue off, Seq\_RobotAt = 0 (not known), Seq\_RobotAt = 5 (service) | 940 | - | - | - |   |
| 050 | Robot ready |   | 5 | CMDENBL on, SYSRDY on, PAUSED off, Seq\_RobotAt = 1 to 4 | 070 | - | - | - |   |
| 050 | Robot ready |   | 6 | None of the above in time | 910 | Par\_LimRbtReady\_ms | 10 | 203 | 401 instead if SPN\_Faulted is still on |
| 060 | Dust collector on | DC1\_Run on | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 060 | Dust collector on |   | 2 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop |   |
| 060 | Dust collector on |   | 3 | DC1\_Running and DC1\_FlowOK on | 070 | - | - | - |   |
| 060 | Dust collector on |   | 4 | Not proven in time | 910 | Par\_LimDustStart\_ms | 20 | 503 |   |
| 070 | What is next? | One scan. Find the next blade and grit (4.3). Rows are tested top to bottom, first true row wins | 1 | 1. Seq\_StopAfterBlade on, or alarm 304 on | 910 | One scan | - | 304 if it was that | Clear Seq\_StopAfterBlade |
| 070 | What is next? |   | 2 | 2. Job\_EndReq on, or no blade left to do on this side | 200 | - | - | - |   |
| 070 | What is next? |   | 3 | 3. Seq\_GateWanted on | 300 | - | - | - |   |
| 070 | What is next? |   | 4 | 4. DC1\_Running or DC1\_FlowOK off | 060 | - | - | - |   |
| 070 | What is next? |   | 5 | 5. Job\_ToolDisc not 1 (fitted), or Job\_DiscSide or Job\_DiscGrit not this side and grit, or Job\_DiscUsed\_s + blade time &gt; Par\_DiscLife\_s | 080 | - | - | - | Seq\_PickTry = 0 |
| 070 | What is next? |   | 6 | 6. None of the above | 120 | - | - | - | Write Job\_Blade, Job\_Grit |
| 080 | Stop spindle for disc | SPN\_Start off | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 080 | Stop spindle for disc |   | 2 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop |   |
| 080 | Stop spindle for disc |   | 3 | S\_SpindleZero on, Job\_ToolDisc = 0 (none) | 100 | - | - | - |   |
| 080 | Stop spindle for disc |   | 4 | S\_SpindleZero on, Job\_ToolDisc = 1 or 2 | 090 | - | - | - |   |
| 080 | Stop spindle for disc |   | 5 | Not stopped in time | 910 | Par\_LimSpinDown\_ms | 20 | 404 |   |
| 090 | Strip disc | Look at BIN\_Full first. Then start robot program 11. In the scan PROD\_START comes on: Job\_ToolDisc = 2 (not known) | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 090 | Strip disc |   | 2 | BIN\_Full on before the program starts | 920 | - | - | 406 |   |
| 090 | Strip disc |   | 3 | ProgDone on, PROGRUN off | 100 | - | - | - | R\_RobotBook (5.4): Job\_ToolDisc = 0, Seq\_RobotAt = 3 (bin) |
| 090 | Strip disc |   | 4 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop | Once PROD\_START is on, wait for PROGRUN before acting on this (5.2), unless it is 201 or 202 |
| 090 | Strip disc |   | 5 | SNACK with matching SNO not seen in time | 910 | Par\_LimRbtSelect\_ms | 5 | 204 |   |
| 090 | Strip disc |   | 6 | PROGRUN not on in time after PROD\_START drops | 910 | Par\_LimRbtStart\_ms | 5 | 205 |   |
| 090 | Strip disc |   | 7 | Program not done in time, counted from PROGRUN on | 910 | Par\_LimDiscDrop\_ms | 25 | 209 |   |
| 100 | Pick disc | Look at the stack and drawer first. Then write GritCode, start robot program 12. In the scan PROD\_START comes on: add 1 to Seq\_PickTry, Job\_ToolDisc = 2 (not known) | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 100 | Pick disc |   | 2 | MAGxx\_Empty on for this grit before the program starts | 920 | - | - | 407 |   |
| 100 | Pick disc |   | 3 | MAG\_DrawerClosed off before the program starts | 920 | - | - | 408 |   |
| 100 | Pick disc |   | 4 | ProgDone on, PROGRUN off, AtCheckStand on | 110 | - | - | - | R\_RobotBook (5.4): Seq\_RobotAt = 4 (check stand), take 1 off Job\_StackCount (not below 0), add 1 to Job\_DiscsUsed for this grit |
| 100 | Pick disc |   | 5 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop | Once PROD\_START is on, wait for PROGRUN before acting on this (5.2), unless it is 201 or 202 |
| 100 | Pick disc |   | 6 | SNACK with matching SNO not seen in time | 910 | Par\_LimRbtSelect\_ms | 5 | 204 |   |
| 100 | Pick disc |   | 7 | PROGRUN not on in time after PROD\_START drops | 910 | Par\_LimRbtStart\_ms | 5 | 205 |   |
| 100 | Pick disc |   | 8 | Program not done in time, counted from PROGRUN on | 910 | Par\_LimDiscPick\_ms | 40 | 210 |   |
| 110 | Check disc | Robot stands at the check stand | 1 | S\_CellSafe off | 930 | - | - | 101, 102 or 103 | Beats every other row. A robot program that was running or paused is never carried on: Seq\_CanContinue = 0 |
| 110 | Check disc |   | 2 | Seq\_StopReq on (Stop was pressed), or any class R alarm watched in this state (see Alarms) is on | 910 | - | - | the alarm, or none for Stop |   |
| 110 | Check disc |   | 3 | AtCheckStand on and DISC\_Present on for Par\_FiltDisc\_ms | 070 | - | - | - | Job\_ToolDisc = 1, Job\_DiscUsed\_s = 0, Job\_DiscGrit and Job\_DiscSide = this grit and side, Seq\_PickTry = 0 |
| 110 | Check disc |   | 4 | Not seen in time, Seq\_PickTry less than Par\_PickTries | 090 | Par\_LimDiscSeen\_ms | 5 | - |   |

… (125 more rows in the original file)

**Sheet: Outputs**

| PG-1 outputs by state, job 2607 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every standard PLC output and every PLC-to-robot signal, in every state. The robot rows carry word.bit from I/O list Rev 3. Spare points stay off. The safety outputs in slot 5 belong to the safety task and are not here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key:  1 = on   0 = off   P = one pulse   F = flashes   H = on during the start handshake   C = only if, see notes   K = keeps what it was   V = value written   L = live, follows its condition in every state   T = timed run-on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Signal | 010  No job | 020  Load side A | 030  Check before start | 040  Horn | 050  Robot ready | 060  Dust collector on | 070  What is next? | 080  Stop spindle for disc | 090  Strip disc | 100  Pick disc | 110  Check disc | 120  Table brake off | 130  Turn to blade | 140  Table brake on |
| Stack light, horn, lamps | LT\_Green | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Stack light, horn, lamps | LT\_Yellow | C | C | C | C | C | C | C | C | C | C | C | C | C | C |
| Stack light, horn, lamps | LT\_Red | C | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stack light, horn, lamps | LT\_Blue | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stack light, horn, lamps | HORN | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stack light, horn, lamps | LT\_StartPB | 0 | F | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Stack light, horn, lamps | LT\_GateReq | C | C | C | C | C | C | C | C | C | C | C | C | C | C |
| Motors and valves | DC1\_Run | T | T | T | T | T | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Motors and valves | HPU\_Run | C | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Motors and valves | SOL\_Clamp | 0 | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Motors and valves | SOL\_Unclamp | 0 | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Motors and valves | SOL\_BrakeRelease | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| Spindle drive | SPN\_Start | 0 | 0 | 0 | 0 | 0 | K | K | 0 | 0 | 0 | 0 | K | K | K |
| Spindle drive | SPN\_SpeedRef\_rpm | 0 | 0 | 0 | 0 | 0 | K | K | 0 | 0 | 0 | 0 | K | K | K |
| Spindle drive | SPN\_FaultReset | 0 | 0 | 0 | 0 | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turntable axis | TBL servo on | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| Turntable axis | TBL move | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | P | 0 |
| Turntable axis | TBL stop | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Safety task | GateUnlockReq | C | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.0 \*IMSTP | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| PLC to robot, UOP | 0.1 \*HOLD | 1 | 1 | C | C | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| PLC to robot, UOP | 0.2 \*SFSPD | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| PLC to robot, UOP | 0.3 CSTOPI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.4 FAULT RESET | 0 | 0 | 0 | 0 | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.5 START | 0 | 0 | 0 | 0 | C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.6 HOME | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.7 ENBL | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| PLC to robot, UOP | 0.8 PNS1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | H | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.9 PNS2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | H | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.10 PNS3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | H | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.11 PNS4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | H | H | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.12 PNS5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.13 PNS6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.14 PNS7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 0.15 PNS8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 1.0 PNSTROBE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | H | H | 0 | 0 | 0 | 0 |
| PLC to robot, UOP | 1.1 PROD\_START | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | P | P | 0 | 0 | 0 | 0 |
| PLC to robot, our signals | 1.8 RetractReq | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, our signals | 1.9 SpindleAtSpeed | L | L | L | L | L | L | L | L | L | L | L | L | L | L |
| PLC to robot, our signals | 1.10 TableLocked | L | L | L | L | L | L | L | L | L | L | L | L | L | L |
| PLC to robot, our signals | 1.11 SpindleStopped | L | L | L | L | L | L | L | L | L | L | L | L | L | L |
| PLC to robot, our signals | 1.15 PLC\_Heartbeat | L | L | L | L | L | L | L | L | L | L | L | L | L | L |
| PLC to robot, our signals | 2.0-2.7 PathID | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, our signals | 2.8-2.11 BladeNo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLC to robot, our signals | 2.12-2.13 GritCode | 0 | 0 | K | K | K | 0 | 0 | 0 | 0 | V | 0 | 0 | 0 | 0 |
| PLC to robot, our signals | 3.0-3.7 Force\_N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Last thing before the outputs are written, whatever the state says: SPN\_Start, SOL\_BrakeRelease, TBL servo and move, PROD\_START and START are all held off unless S\_CellSafe is on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SOL\_BrakeRelease also needs ARB\_Clamped and ClearOfTable. SOL\_Clamp and SOL\_Unclamp need S\_GateClosed off, S\_SpindleZero on and HPU\_Running on, and are never on together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Manual mode: the sequence sits in a waiting state. C and P there mean "by the Manual screen or the table pendant, one thing at a time" (section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Alarms**

| PG-1 alarms, job 2607 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| S = safety stop. R = retract and hold. F = finish what is in hand, then hold. W = warn and carry on. What is "in hand" is given with each F. Tag = Alm\_ and the number, for example Alm\_101. {curly} = filled in by the PLC. |   |   |   |   |   |   |
| An R alarm stays on the screen until its cause has gone and Start is pressed. W and F alarms go off by themselves when the cause goes. "FD row" = row of the fault table in the functional description, section 6. |   |   |   |   |   |   |
| No. | What the operator sees | Cause | Class | What clears it | States that watch it | FD row |
| 100s  Safety |   |   |   |   |   |   |
| 101 | E-stop is pressed. Pull it out, shut the gate, press Reset. | S\_EStopOK off | S | E-stops out, gate shut, Reset (S\_CellSafe on) | All states | 1 |
| 102 | The gate was opened or its lock let go while the cell was live. Shut it and press Reset. | S\_CellSafe went off with S\_EStopOK on, S\_GateLocked off and no planned opening (Seq\_GatePlanned off) | S | Gate shut, Reset (S\_CellSafe on) | All states | 1 |
| 103 | The safety system stopped the cell. Check both E-stops and the gate, then press Reset. | S\_CellSafe went off with S\_EStopOK and S\_GateLocked both on | S | Reset (S\_CellSafe on) | All states | 1 |
| 104 | Gate did not unlock. Press Gate request again. | GateUnlockReq on and S\_GateLocked still on after Par\_LimGateUnlock\_ms | R | Gate unlocks, or Gate request pressed again | 010, 020, 260, 270, 320, Manual | 16 |
| 200s  Robot |   |   |   |   |   |   |
| 201 | Robot fault. Read the code on the robot pendant, then press Start. | Robot FAULT on. Not raised while S\_CellSafe is off or while 050 and 940 are clearing it | R | Fault gone, then Start | 060 to 310 except the one-scan states, 900, 950 | 14 |
| 202 | The robot is not answering. Check the robot controller is on. | Rbt\_Heartbeat has not changed for Par\_RbtLink\_ms | R | Heartbeat back, then Start | All states | 14 |
| 203 | Robot is not ready. Waiting for: controller in Remote, robot pendant off, no fault. | CMDENBL not on within Par\_LimRbtReady\_ms | R | Start | 050 | 16 |
| 204 | Robot did not accept program {no.}. | No SNACK, or SNO not equal to the number sent, within Par\_LimRbtSelect\_ms | R | Start | 090, 100, 160, 210, 220, 310, 950, Manual | 16 |
| 205 | Robot did not start program {no.}. | PROGRUN not on within Par\_LimRbtStart\_ms | R | Start | 090, 100, 160, 210, 220, 310, 950, Manual | 16 |
| 206 | Blade {n} is taking too long. Waiting for the robot to finish the blade. | ProgDone not on within 125% of planned time | R | Start | 160 | 16 |
| 207 | Robot did not come off the blade in time. Look before you press Start. | RetractDone not on within Par\_LimRetract\_ms | R | Start | 900 | 16 |
| 208 | Robot could not hold force on blade {n} and came off. | ForceFault on | R | Start (robot drops the signal at the next program start) | 160, 900 | 5 |
| 209 | Waiting for the robot to strip the disc. It took too long. | Program 11 not done in time | R | Start | 090, 210, Manual | 16 |
| 210 | Waiting for the robot to pick a disc. It took too long. | Program 12 not done in time | R | Start | 100, Manual | 16 |
| 211 | Waiting for the robot to get home. It took too long. | Program 1 not done in time, or ATPERCH off at the end of it | R | Start | 220, 310, Manual | 16 |
| 212 | Waiting for the robot to back off and get home. It took too long. | Program 2 not done in time, or ATPERCH off at the end of it | R | Start | 950, Manual | 16 |
| 213 | Robot program {no.} stopped before its end. | PROGRUN and PAUSED both off with ProgDone, ForceFault and FAULT off | R | Start | 090, 100, 160, 210, 220, 310, 950, Manual | 14 |
| 214 | Robot loaded path {x}, the recipe says {y}. Do not run this job. Call Algiers Point. | PathID\_Echo not equal to PathID once PROGRUN is on | R | Start | 160 |   |
| 215 | Robot battery is low. Change it soon. | BATALM on | W | Battery changed | All states |   |
| 216 | Robot will not let go of its old program. Check Remote, and that the robot pendant is off. | Program not dropped, fault not clear or CMDENBL not on within Par\_LimRbtAbort\_ms | R | Start | 940 | 16 |
| 217 | The robot pendant is on. Turn it off and set the controller to Remote. | TPENBL on with a job running | R | Pendant off, then Start | every running state (040 to 310, 940, 950) |   |
| 218 | Waiting for the robot to get to the service position. It took too long. | Program 30 not done in time, or AtService off at the end of it | R | Next manual command | Manual | 16 |
| 219 | Robot did not stop when told to. Look before you press Start. | PROGRUN still on Par\_LimRbtHold\_ms after \*HOLD went off | R | Start | 910 | 16 |
| 300s  Table, arbor, hydraulics |   |   |   |   |   |   |
| 301 | Arbor did not clamp. Check the propeller is seated, press Clamp again. | ARB\_Clamped not on within Par\_LimClamp\_ms | R | Clamp made, or Clamp pressed again | 020, 260, 320, 920, Manual | 16 |
| 302 | Arbor did not let go. Press Unclamp again. | ARB\_Unclamped not on within Par\_LimUnclamp\_ms | R | Arbor retracted, or Unclamp pressed again | 020, 260, 270, 320, 920, Manual | 16 |
| 303 | Arbor pressure lost. Open the gate, check blade 1 is on the mark, press Clamp, then Load OK. | ARB\_Clamped off for Par\_FiltArbor\_ms. Also found off at power-up with a job in progress. Clears Job\_LoadOK | R | ARB\_Clamped on and Load OK pressed, then Start | 030 to 310, 900 to 950, and 320 outside a commanded unclamp | 6 |
| 304 | Hydraulic unit stopped. Cell will hold after this blade. | HPU\_Running off with HPU\_Run on, after it had started | F (blade) | HPU\_Running on, then Start | 030 to 310 |   |
| 305 | Hydraulic unit did not start. | HPU\_Running not on within Par\_LimHpuStart\_ms | R | HPU\_Running on | 020, 260, 270, 320, 920, 990, Manual | 16 |
| 306 | Hydraulic oil is low. This job will finish. Top up before the next one. | HPU\_LevelLow on | F (job) | Oil topped up | All states | 13 |
| 307 | Table brake did not open. | TBL\_BrakeReleased not on within Par\_LimBrakeOff\_ms | R | Start | 120, 230, Manual | 16 |
| 308 | Table brake did not set. | TBL\_BrakeSet not on within Par\_LimBrakeOn\_ms | R | Start | 140, 250, 910, Manual | 16 |
| 309 | Table did not get to position. | TBL\_InPos not on within Par\_LimTableTurn\_ms | R | Start | 130, 240, Manual | 16 |
| 310 | Table moved, or its brake let go, while grinding blade {n}. | TBL\_InPos or TBL\_BrakeSet off for Par\_FiltTable\_ms | R | Start | 160 | 7 |
| 311 | Table position does not agree with its zero flag. Call Algiers Point. | Brake set and TBL\_HomeProx on away from 0, or off at 0 | R | Agreement, then Start | 140, 250 |   |
| 312 | Table drive fault. | TBL axis fault | R | Fault gone, then Start | 120 to 140, 230 to 250, Manual |   |
| 400s  Spindle and discs |   |   |   |   |   |   |
| 401 | Spindle drive tripped. | SPN\_Faulted on. Not raised while S\_CellSafe is off or while 050 is clearing it | R | Fault reset by Start in 050 | 060 to 170, 900, Manual | 4 |
| 402 | Spindle slowed down on blade {n}. | SPN\_AtSpeed off for Par\_FiltSpeed\_ms | R | Start | 160 | 4 |
| 403 | Waiting for the spindle to reach speed. It took too long. | SPN\_AtSpeed not on within Par\_LimSpinUp\_ms | R | Start | 150, Manual | 16 |
| 404 | Waiting for the spindle to stop. It took too long. | S\_SpindleZero not on within Par\_LimSpinDown\_ms | R | S\_SpindleZero on, then Start | 080, 200, 300, 910, Manual | 16 |
| 405 | No disc seen after three tries on the {grit} stack. Check the stack and the photo-eye, then press Start. | DISC\_Present not on at the check stand, Par\_PickTries times running | R | Start | 110, Manual | 8 |
| 406 | Used-disc bin is full. Cell will hold at the next disc change until it is emptied. | BIN\_Full on. Cell holds (920) when a strip is due | F (disc on the tool) | Bin emptied, and Start if it was holding | All states. Holds at 090, 210 | 9 |
| 407 | {grit} stack is empty. Refill it, set the count, press Start. | MAGxx\_Empty on for the grit due | R | Stack refilled, then Start | 100 | 10 |
| 408 | Disc drawer is open. Shut it and press Start. | MAG\_DrawerClosed off when a pick is due or under way | R | Drawer shut, then Start | 100 | 10 |
| 409 | 60 grit stack is low. | MAG60\_Low on | W | Refilled | All states | 11 |
| 410 | 120 grit stack is low. | MAG120\_Low on | W | Refilled | All states | 11 |
| 411 | 240 grit stack is low. | MAG240\_Low on | W | Refilled | All states | 11 |
| 500s  Air and dust |   |   |   |   |   |   |
| 501 | Plant air lost. | PS101\_AirOK off for Par\_FiltAir\_ms | R | Air back, then Start | every running state (040 to 310, 940, 950) | 2 |
| 502 | Dust collector airflow lost. | DC1\_FlowOK or DC1\_Running off for Par\_FiltFlow\_ms | R | Start (060 proves airflow again) | 070 to 170 | 3 |
| 503 | Waiting for dust collector airflow. It took too long. | DC1\_Running and DC1\_FlowOK not both on within Par\_LimDustStart\_ms | R | Start | 060, Manual | 16 |
| 504 | Dust filter is dirty. This side will finish. Clean it before the next side. | DC1\_FilterHi on | F (side) | Filter cleaned | All states | 12 |
| 600s  Job, recipe, HMI |   |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: Parameters**

| PG-1 parameters, job 2607 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every timer limit and set value. Step time limits = twice the typical time, rounded up to the next 5 seconds (house outline). They work out from the Typical column here. |   |   |   |   |   |   |   |
| Who may change it: Shop manager = on the HMI behind his password. Algiers Point only = our password. The finisher changes nothing here; her entries (recipe, job number, ticks, stack counts) are in section 7 of the design document. |   |   |   |   |   |   |   |
| Tag | What it is | Units | Default | Typical, s | Where it comes from | Who may change it | Group |
| Par\_LimHpuStart\_ms | Hydraulic unit start | ms | 5000 | 2 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimClamp\_ms | Arbor clamp | ms | 10000 | 4 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimUnclamp\_ms | Arbor unclamp | ms | 10000 | 3 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimDustStart\_ms | 060: dust collector running and airflow proven | ms | 20000 | 10 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimSpinUp\_ms | 150: spindle to speed | ms | 10000 | 5 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimSpinDown\_ms | 080, 200, 300, 910: spindle to standstill | ms | 20000 | 8 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimBrakeOff\_ms | 120, 230: table brake release | ms | 5000 | 0.5 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimTableTurn\_ms | 130, 240: table turn, any move | ms | 20000 | 8 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimBrakeOn\_ms | 140, 250: table brake set | ms | 5000 | 0.5 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimRetract\_ms | 900: robot comes off the blade (RetractDone) | ms | 10000 | 3 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimRbtSelect\_ms | Robot program select (SNACK with matching SNO) | ms | 5000 | 0.5 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimRbtStart\_ms | Robot program start (PROGRUN) | ms | 5000 | 0.5 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimGateUnlock\_ms | Gate unlock, once conditions are met | ms | 5000 | 1 | I/O list, Device times | Algiers Point only | Step time limits |
| Par\_LimGoHome\_ms | 220, 310: GO\_HOME | ms | 20000 | 8 | I/O list, Robot programs | Algiers Point only | Step time limits |
| Par\_LimRecover\_ms | 950: RECOVER | ms | 40000 | 20 | I/O list, Robot programs | Algiers Point only | Step time limits |
| Par\_LimDiscDrop\_ms | 090, 210: DISC\_DROP | ms | 25000 | 12 | I/O list, Robot programs | Algiers Point only | Step time limits |
| Par\_LimDiscPick\_ms | 100: DISC\_PICK | ms | 40000 | 18 | I/O list, Robot programs | Algiers Point only | Step time limits |
| Par\_LimGoService\_ms | Manual: GO\_SERVICE | ms | 20000 | 10 | I/O list, Robot programs | Algiers Point only | Step time limits |
| Par\_LimRbtReady\_ms | 050: robot ready (CMDENBL) after a fault reset | ms | 10000 | 5 | Assumed. No figure on the I/O list | Algiers Point only | Step time limits |
| Par\_LimRbtAbort\_ms | 940: robot program dropped and fault cleared | ms | 10000 | 5 | Assumed. No figure on the I/O list | Algiers Point only | Step time limits |
| Par\_LimPowerUp\_ms | 990: robot, drives and safety talking after power-up | ms | 180000 | 90 | Assumed. No figure on the I/O list | Algiers Point only | Step time limits |
| Par\_GrindLimit\_pct | 160: time limit as a percentage of planned blade time (contact + Par\_GrindInOut\_s) | % | 125 | - | House outline | Algiers Point only | Step time limits |
| Par\_LimDiscSeen\_ms | 110: disc seen at the photo-eye | ms | 5000 | 0.5 | Assumed. No figure on the I/O list | Algiers Point only | Step time limits |
| Par\_LimRbtHold\_ms | 910: robot standing still after \*HOLD goes off | ms | 5000 | 1 | Assumed. No figure on the I/O list | Algiers Point only | Step time limits |
| Par\_FiltAir\_ms | Plant air must be lost this long to count | ms | 500 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltFlow\_ms | Dust airflow must be lost this long to count | ms | 2000 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltSpeed\_ms | Spindle must be at speed, or out of speed, this long to count | ms | 500 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltArbor\_ms | Arbor pressure must be lost this long to count | ms | 500 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltTable\_ms | Table out of position or brake not set this long to count | ms | 200 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltDisc\_ms | Photo-eye must see the disc this long to count | ms | 300 | - | Our choice | Algiers Point only | Signal filters and link watch |
| Par\_FiltLevel\_ms | Warning switches (filter, oil, bin, stack low) on this long to count | ms | 5000 | - | Our choice. Stack empty and drawer are not filtered | Algiers Point only | Signal filters and link watch |
| Par\_RbtLink\_ms | Robot heartbeat not changing for this long = link lost | ms | 3000 | - | Our choice, 3 missed toggles | Algiers Point only | Signal filters and link watch |
| Par\_HmiLink\_ms | HMI heartbeat not changing for this long = HMI lost | ms | 5000 | - | Our choice, 5 missed toggles | Algiers Point only | Signal filters and link watch |
| Par\_HornStart\_ms | Horn before motion on every Start | ms | 3000 | - | Functional description 4.2 | Algiers Point only | Pulses, horn and run-on |
| Par\_HornCall\_ms | One blast when the cell first stops and needs somebody | ms | 2000 | - | Functional description 7 | Algiers Point only | Pulses, horn and run-on |
| Par\_DustRunOn\_s | Dust collector runs on after the spindle is at standstill | s | 60 | - | Functional description 4.2 | Shop manager | Pulses, horn and run-on |
| Par\_HpuIdleOff\_s | Hydraulic unit stops this long after last use when there is no job | s | 600 | - | Our choice | Shop manager | Pulses, horn and run-on |
| Par\_RbtData\_ms | PathID, BladeNo, GritCode, Force and PNS bits steady before PNSTROBE | ms | 100 | - | Our choice, 5 robot updates | Algiers Point only | Pulses, horn and run-on |
| Par\_RbtPulse\_ms | PROD\_START, START and CSTOPI pulse length | ms | 200 | - | Our choice, 10 robot updates | Algiers Point only | Pulses, horn and run-on |
| Par\_ResetPulse\_ms | FAULT RESET and SPN\_FaultReset pulse length | ms | 500 | - | I/O list for the drive, same used for the robot | Algiers Point only | Pulses, horn and run-on |
| Par\_TblSpeed\_dps | Table turn speed. Set at commissioning so any move takes 8 s or less | deg/s | 30 | - | Our choice. 180 deg in about 7 s | Algiers Point only | Table |
| Par\_TblAccel\_dps2 | Table acceleration and deceleration | deg/s2 | 30 | - | Our choice | Algiers Point only | Table |
| Par\_TblInPos\_deg | In-position window behind TBL\_InPos | deg | 0.05 | - | I/O list, Drives | Algiers Point only | Table |
| Par\_TblHomeWindow\_deg | Load OK is accepted at load and flip only with the table this close to 0 | deg | 1 | - | I/O list, zero flag width | Algiers Point only | Table |
| Par\_DiscLife\_s\[1\] | 60 grit disc life, contact time (12 min) | s | 720 | - | Recipes, Discs | Shop manager | Discs |
| Par\_SpindleSpeed\_rpm\[1\] | 60 grit spindle speed | rpm | 4500 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_Force\_N\[1\] | 60 grit force setpoint | N | 90 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_DiscLife\_s\[2\] | 120 grit disc life, contact time (15 min) | s | 900 | - | Recipes, Discs | Shop manager | Discs |
| Par\_SpindleSpeed\_rpm\[2\] | 120 grit spindle speed | rpm | 4000 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_Force\_N\[2\] | 120 grit force setpoint | N | 70 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_DiscLife\_s\[3\] | 240 grit disc life, contact time (20 min) | s | 1200 | - | Recipes, Discs | Shop manager | Discs |
| Par\_SpindleSpeed\_rpm\[3\] | 240 grit spindle speed | rpm | 3000 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_Force\_N\[3\] | 240 grit force setpoint | N | 45 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_StackMax | Most discs a stack holds. Counts above this are refused | discs | 20 | - | Recipes, Discs | Algiers Point only | Discs |
| Par\_StackLow | Count used when the low switch is on and the count says more | discs | 4 | - | I/O list, low switch | Algiers Point only | Discs |
| Par\_PickTries | Pick tries in all before the cell holds | tries | 3 | - | Functional description 6, row 8 | Algiers Point only | Discs |

… (8 more rows in the original file)

**Sheet: Check numbers**

| PG-1 check numbers, job 2607 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| What the code has to come up with. Tables 1, 2 and 3 are live formulas on Table 4 and the Parameters sheet, so they follow if a recipe or a parameter changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes: start-up + contact + robot in and out + table turns + disc changes. Load, flip and unload are not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 1. Discs and minutes for the whole job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discs: a new disc for every grit on every side. A disc does as many whole blades as fit in its life, right up to the limit. Minutes are exact here; the HMI rounds up to whole minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job |   |   | Side A discs |   |   | Side B discs |   |   | Discs for the job |   |   |   | Minutes |   |   |
| Recipe | Blades ticked | How many | 60 | 120 | 240 | 60 | 120 | 240 | 60 | 120 | 240 | All grits | Side A | Side B | Total |
| R-01 | all | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 6 | 21.85 | 20.05 | 41.9 |
| R-02 | all | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 6 | 33.25 | 30.45 | 63.7 |
| R-03 | all | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 6 | 30.25 | 28.15 | 58.4 |
| R-04 | all | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 3 | 2 | 2 | 7 | 46.4 | 41.25 | 87.65 |
| R-05 | all | 5 | 2 | 2 | 1 | 2 | 1 | 1 | 4 | 3 | 2 | 9 | 66.75 | 60 | 126.75 |
| R-06 | all | 5 | 2 | 2 | 1 | 2 | 1 | 1 | 4 | 3 | 2 | 9 | 66.75 | 60 | 126.75 |
| R-07 | all | 4 | 2 | 2 | 1 | 2 | 1 | 1 | 4 | 3 | 2 | 9 | 68.75 | 61.6 | 130.35 |
| R-08 | all | 4 | 2 | 2 | 1 | 2 | 1 | 1 | 4 | 3 | 2 | 9 | 68.75 | 61.6 | 130.35 |
| R-09 | Empty slot. The HMI must refuse it (alarm 601) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R-10 | all | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 6 | 4 | 4 | 14 | 83.8 | 74.7 | 158.5 |
| R-11 | all | 4 | 4 | 2 | 2 | 4 | 2 | 2 | 8 | 4 | 4 | 16 | 101.4 | 91.8 | 193.2 |
| R-12 | all | 4 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 | 2 | 16.15 | 14.55 | 30.7 |
| R-13 | all | 5 | 5 | 3 | 2 | 3 | 2 | 2 | 8 | 5 | 4 | 17 | 106 | 94.25 | 200.25 |
| R-05, 2 and 4 | 2, 4 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 6 | 28.05 | 25.65 | 53.7 |
| Table 2. Time limit for state 160, seconds per blade |   |   |   |   |   |   |   |   |   | Table 3. Table angle for each blade, degrees |   |   |   |   |   |
| 125% of contact + 24 s. In the PLC, in ms: (contact\_s + 24) x 1250. 0 = not used. |   |   |   |   |   |   |   |   |   | Same for right and left hand. Blade 1 is always 0. |   |   |   |   |   |
| Recipe | A 60 | A 120 | A 240 | B 60 | B 120 | B 240 |   |   |   | Blades | Side | 1 | 2 | 3 | 4 |
| R-01 | 150 | 127.5 | 142.5 | 135 | 112.5 | 127.5 |   |   |   | 3 | A | 0 | 120 | 240 | - |
| R-02 | 187.5 | 157.5 | 172.5 | 165 | 142.5 | 157.5 |   |   |   | 3 | B | 0 | 240 | 120 | - |
| R-03 | 232.5 | 187.5 | 210 | 210 | 172.5 | 195 |   |   |   | 4 | A | 0 | 90 | 180 | 270 |
| R-04 | 270 | 225 | 255 | 240 | 202.5 | 225 |   |   |   | 4 | B | 0 | 270 | 180 | 90 |
| R-05 | 322.5 | 262.5 | 300 | 285 | 240 | 270 |   |   |   | 5 | A | 0 | 72 | 144 | 216 |
| R-06 | 322.5 | 262.5 | 300 | 285 | 240 | 270 |   |   |   | 5 | B | 0 | 288 | 216 | 144 |
| R-07 | 420 | 345 | 390 | 375 | 307.5 | 352.5 |   |   |   |   |   |   |   |   |   |
| R-08 | 420 | 345 | 390 | 375 | 307.5 | 352.5 |   |   |   |   |   |   |   |   |   |
| R-10 | 510 | 412.5 | 472.5 | 457.5 | 375 | 420 |   |   |   |   |   |   |   |   |   |
| R-11 | 637.5 | 510 | 577.5 | 570 | 457.5 | 517.5 |   |   |   |   |   |   |   |   |   |
| R-12 | 0 | 0 | 255 | 0 | 0 | 225 |   |   |   |   |   |   |   |   |   |
| R-13 | 525 | 420 | 472.5 | 472.5 | 375 | 427.5 |   |   |   |   |   |   |   |   |   |
| Table 4. Recipes as the PLC holds them |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns G to L are the minutes from PG-1\_Recipes.xlsx (3/9/2026). M to R are the whole seconds to load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recipe | Dia, in | Blades | Hand | Path A | Path B | A 60, min | A 120, min | A 240, min | B 60, min | B 120, min | B 240, min | A 60, s | A 120, s | A 240, s | B 60, s |
| R-01 | 24 | 3 | RH | 11 | 12 | 1.6 | 1.3 | 1.5 | 1.4 | 1.1 | 1.3 | 96 | 78 | 90 | 84 |
| R-02 | 28 | 4 | RH | 21 | 22 | 2.1 | 1.7 | 1.9 | 1.8 | 1.5 | 1.7 | 126 | 102 | 114 | 108 |
| R-03 | 32 | 3 | LH | 31 | 32 | 2.7 | 2.1 | 2.4 | 2.4 | 1.9 | 2.2 | 162 | 126 | 144 | 144 |
| R-04 | 36 | 4 | RH | 41 | 42 | 3.2 | 2.6 | 3 | 2.8 | 2.3 | 2.6 | 192 | 156 | 180 | 168 |
| R-05 | 42 | 5 | RH | 51 | 52 | 3.9 | 3.1 | 3.6 | 3.4 | 2.8 | 3.2 | 234 | 186 | 216 | 204 |
| R-06 | 42 | 5 | LH | 53 | 54 | 3.9 | 3.1 | 3.6 | 3.4 | 2.8 | 3.2 | 234 | 186 | 216 | 204 |
| R-07 | 48 | 4 | RH | 61 | 62 | 5.2 | 4.2 | 4.8 | 4.6 | 3.7 | 4.3 | 312 | 252 | 288 | 276 |
| R-08 | 48 | 4 | LH | 63 | 64 | 5.2 | 4.2 | 4.8 | 4.6 | 3.7 | 4.3 | 312 | 252 | 288 | 276 |
| R-09 | Reserved, leave the slot empty |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R-10 | 54 | 4 | RH | 71 | 72 | 6.4 | 5.1 | 5.9 | 5.7 | 4.6 | 5.2 | 384 | 306 | 354 | 342 |
| R-11 | 60 | 4 | RH | 81 | 82 | 8.1 | 6.4 | 7.3 | 7.2 | 5.7 | 6.5 | 486 | 384 | 438 | 432 |
| R-12 | 36 | 4 | RH | 41 | 42 | 0 | 0 | 3 | 0 | 0 | 2.6 | 0 | 0 | 180 | 0 |
| R-13 | 60 | 5 | RH | 83 | 84 | 6.6 | 5.2 | 5.9 | 5.9 | 4.6 | 5.3 | 396 | 312 | 354 | 354 |
| Table 5. R-07, all blades, in running order |   |   |   |   |   |   |   |   |   | Table 6. R-05, blades 2 and 4, in running order |   |   |   |   |   |
| Acceptance test job. Disc life 720, 900, 1200 s. |   |   |   |   |   |   |   |   |   | Guadalupe's job. |   |   |   |   |   |
| Pass | Side | Grit | Blade | Table, deg | Path ID | Disc | Disc used before, s | Disc used after, s |   | Pass | Side | Grit | Blade | Table, deg | Path ID |
| 1 | A | 60 | 1 | 0 | 61 | new disc | 0 | 312 |   | 1 | A | 60 | 2 | 72 | 51 |
| 2 | A | 60 | 2 | 90 | 61 | - | 312 | 624 |   | 2 | A | 60 | 4 | 216 | 51 |
| 3 | A | 60 | 3 | 180 | 61 | new disc | 0 | 312 |   | 3 | A | 120 | 2 | 72 | 51 |
| 4 | A | 60 | 4 | 270 | 61 | - | 312 | 624 |   | 4 | A | 120 | 4 | 216 | 51 |
| 5 | A | 120 | 1 | 0 | 61 | new disc | 0 | 252 |   | 5 | A | 240 | 2 | 72 | 51 |

… (31 more rows and more columns in the original file)
