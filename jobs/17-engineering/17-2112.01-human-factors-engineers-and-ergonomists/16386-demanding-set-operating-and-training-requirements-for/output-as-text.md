# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Remote\_crane\_operating\_and\_training\_requirements.docx

[Open the file](output/Remote_crane_operating_and_training_requirements.docx) · Word document, 298 KB

Operating and training requirements. Issue 1 for approval, January 2026.

**Bay 8 can go to the consoles on March 2 and Bay 7 on April 20. The crane crews then need 20 people, not 12.**

##### What this does to the pickle line plan (Christine Boudreaux)

|                                          | **Plan of January 9** | **These requirements**                                                              |
|------------------------------------------|-----------------------|-------------------------------------------------------------------------------------|
| **People per crew**                      | 3                     | **5:** three console operators, one relief, one spare                               |
| **Crane operators in all, 24 today**     | 12                    | **20**                                                                              |
| **Free for the pickle line on March 2**  | 12                    | **None**                                                                            |
| **Free for the pickle line on April 20** |                       | **3**, with notice by March 20. A fourth post is freed by a retirement on April 30. |

**Why not 12.** On weekday mornings trucks keep both Bay 7 cranes busy. One person on both would be occupied for 94% of the busiest hour, and one person on all four for 125%. The supplier’s 58% is an average over nights and weekends too. Our rule is to judge the busy hour, and the labor agreement sizes each crew for its busiest turn. That turn needs two consoles for Bay 7 and one for Bay 8.

**Why nobody on March 2.** Bay 7 is still run from the cabs until April 20, and training takes up to two people a week off each crew. Crew D starts with nobody signed off.

##### The decisions

| **Question**           | **Decision**                                                                                                                                                                                    | **Section** |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **How many cranes**    | One for anyone loading trucks by hand. Otherwise two at most. Never three or four.                                                                                                              | 3           |
| **How fast by hand**   | 200 fpm in Bay 7 and 225 fpm in Bay 8, not 250. At 250 the load cannot be sure of stopping in the floor the operator can see.                                                                   | 2           |
| **Consoles**           | The stick follows the picture on the screen. The crane selector locks while a coil is on the hook. The two nuisance alarms are fixed. This needs release 3.2.1, due February 16.                | 2           |
| **During the turn**    | Limit switch tried on every crane at every start of turn. Land the coil before answering another crane. If the link drops, a pendant holder goes to the load. Two hours at the console at most. | 3           |
| **Signed off**         | Pass the check ride three sessions running, two coached live shifts, and a pendant card. Plan 36 simulator hours each, not 24.                                                                  | 4           |
| **Staying signed off** | Hand-backs and loss of link every 4 weeks, pendant every 8, hand driving every 12.                                                                                                              | 4           |
| **Going live**         | **March 2:** cranes 81 and 82, if the February 26 review finds Table 6 met. **April 20:** cranes 71 and 72, if the April 16 review finds Table 7 met. Until then the cabs stay.                 | 6           |

#### 1. Find your part

| **Reader**                                  | **Go to**                                                                    | **First thing to do**                                                                                                      | **Page**                                         |
|---------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| **Harmsen**                                 | Section 2 and Table 1. Section 7 for what changed from your recommendations. | Jan 30: confirm the gong control (SET-23) and the alarm priorities (SET-26), and quote the screen change (SET-27, SET-28). | [3](#the-consoles-settings-and-acceptance-tests) |
| **Svetlana Ferguson, Controls**             | Section 2, settings                                                          | Jan 26: set the simulator as SET-12.                                                                                       | [3](#the-consoles-settings-and-acceptance-tests) |
| **Lars Padilla, Maintenance**               | Section 2: SET-9, SET-16, SET-24                                             | Once this is approved, SET-9 is the signature you were waiting for.                                                        | [3](#the-consoles-settings-and-acceptance-tests) |
| **Tamika Howell and the shift supervisors** | Section 3 (the turn) and section 5 (crews)                                   | Jan 26: cover for crew D (CRW-8). Feb 13: console procedure (LIV-6).                                                       | [7](#running-the-turn)                           |
| **Daniel Butler, Training**                 | Section 4 and Appendix B                                                     | Jan 26: start badges 40394 and 40440. Jan 30: pendant class for six pilots.                                                | [11](#training-and-sign-off)                     |
| **Christine Boudreaux**                     | Page 1 and section 5                                                         | Mar 20: 30 days’ notice to three people (CRW-7).                                                                           | [13](#crews)                                     |
| **Maxine Roberts, Safety**                  | Section 3 (link loss) and section 6 (gates)                                  | Feb 26: drill with the rail gang (LIV-7). Confirm the Michigan rule that matches the OSHA clauses quoted here.             | [15](#going-live)                                |
| **Brenda Romero**                           | Section 6, section 8 and the approval block after it                         | Approve this issue. Jan 30: order the screen change.                                                                       | [15](#going-live)                                |

##### How to read a requirement

Each one has a number, says “shall” and covers one thing, as HFS-07 asks. The table beside it says who has to meet it, where it comes from, how it is checked and when it has to be in place. SET is the consoles, RUN is the turn, TRN is training, CRW is crews, LIV is going live and GAP is what we do not know yet. The wording before each table is explanation, not a requirement.

**In place “Feb 18”** means from the first live use of a console, which is the first coached shift. Coached shifts follow these rules too.

##### Words used here

| **Hand-back**       | An automatic crane meets something it cannot resolve and asks for the operator. The screen says TAKEOVER REQUEST. |
|---------------------|-------------------------------------------------------------------------------------------------------------------|
| **HELD**            | Brakes set, load stays on the hook.                                                                               |
| **95th percentile** | The value that 95 of 100 tries stay within. HFS-07 section 2 sets limits here, not on averages.                   |
| **Pressured**       | A stick movement straight after a hand-back or a stop call.                                                       |
| **Pendant holder**  | A crew member with a current radio pendant card who is not at a console or in a cab.                              |
| **FD**              | Harmsen’s Functional Description HLA-4471-FD-01, revision 3.                                                      |

#### 2. The consoles: settings and acceptance tests

For Controls, Maintenance and Harmsen. The shipped settings are still in everywhere, so every line below is a change unless it says “stay”.

##### Settings

| **No.**    | **Requirement**                                                                                      | **Who meets it** | **Where it comes from**                                                                                                                                                       | **How it is checked**               | **In place**                               |
|------------|------------------------------------------------------------------------------------------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|--------------------------------------------|
| **SET-1**  | AL-01, cranes allowed per console, shall be set to 2.                                                | Controls         | Trials: with three cranes, the 95th percentile hand-back took 13.0 s against a 10 s countdown. Four was never tested.                                                         | Inspection of the parameter list    | Feb 16                                     |
| **SET-2**  | SP-03, the hand speed limit, shall be set to 200 fpm on cranes 71 and 72.                            | Controls         | HFS-07 sections 2 and 3. At 200 fpm with one crane the load stops in 13.7 ft. The shortest clear view is 17.7 ft. At 225 fpm it needs 16.3 ft and the 3 ft to spare is gone.  | Inspection                          | Feb 16                                     |
| **SET-3**  | SP-03 shall be set to 225 fpm on cranes 81 and 82.                                                   | Controls         | Same rule with two cranes on the console: 18.2 ft to stop, 23.2 ft clear view. At 250 fpm it needs 21.2 ft.                                                                   | Inspection                          | Feb 16                                     |
| **SET-4**  | CM-07, stick reference, shall be set to VIEW on every crane.                                         | Controls         | Simulator trials: on south-looking cameras (72 and 82) people under pressure moved the load the wrong way first 21% of the time, and 20% after six sessions. North views: 2%. | Inspection                          | Simulator Jan 26. Live Feb 16, after SET-5 |
| **SET-5**  | CM-08, view change with stick deflected, shall be set to 1 on every crane.                           | Controls         | Functional Description section 5. At 0, touching the other picture reverses a moving load. Needs release 3.2.1.                                                               | Inspection                          | Simulator Feb 2. Live Feb 16               |
| **SET-6**  | A live crane shall not be driven with CM-07 at VIEW while CM-08 is at 0.                             | Controls         | Same. The two settings are safe only together.                                                                                                                                | Inspection                          | Always                                     |
| **SET-7**  | SL-02, the SELECT lock, shall be set to 1.                                                           | Controls         | Trials: when a crane handed back while a coil was on the other hook, people left the coil hanging 23 times in 40.                                                             | Inspection                          | Feb 16                                     |
| **SET-8**  | TK-01, the takeover countdown, shall stay at 10 s.                                                   | Controls         | Trials: with two cranes in automatic the 95th percentile is 7.7 s. If nobody answers, the crane stops and holds inside the fence, which is safe.                              | Inspection                          | Feb 16                                     |
| **SET-9**  | LC-11, the load cell drift deadband, shall be set to 1.5 percent.                                    | Maintenance      | Alarm log: drift is 560 of 1,476 alarms. The Functional Description, section 9, says overload protection is not affected.                                                     | Inspection                          | Feb 13                                     |
| **SET-10** | VD-02, video quality, shall stay at 4 whenever a crane is driven by hand.                            | Shift supervisor | Picture delay was measured at 4. Another value would undo SET-2 and SET-3.                                                                                                    | Inspection at the start of the turn | Feb 16                                     |
| **SET-11** | All other parameters shall stay as shipped.                                                          | Controls         | Functional Description section 11. The trials were run on these values. The 05:00 automatic limit check (UL-05) stays as an extra and does not replace RUN-7.                 | Inspection                          | Feb 16                                     |
| **SET-12** | The simulator shall carry the same settings as the live consoles.                                    | Controls         | Training record: a change people can feel costs a repeat check ride, 4 h a head.                                                                                              | Inspection                          | Jan 26. CM-08 on Feb 2                     |
| **SET-13** | No setting in this table shall be changed without written agreement from Human Factors and Training. | Controls         | The speed limits, crew numbers and sign-offs all depend on these values.                                                                                                      | Inspection of the change log        | Feb 16                                     |

##### Acceptance tests

A crane is accepted for remote operation when its tests are passed on release 3.2.1. Earlier results on 3.2.0 do not count, because the stick and the selector now behave differently.

[TABLE]

Table 1. Alarm priorities (SET-26)

| **Priority**                            | **Alarms**                                                                                                                                                                                                             | **What the operator does**                                                                                                                            |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **High, with a tone**                   | TK-001 Takeover request. NW-300 Link lost. HO-076 Hoist overspeed check. HO-079 Upper limit check failed. SW-044 Load swing above limit. AC-030 Anti-collision stop. LC-118 Overload. ZS-210 Person in automatic zone. | As the FD, with two changes. TK-001: land any coil first, then take over. HO-079: do not hoist, call maintenance. The FD says “maintenance log only”. |
| **Medium**                              | BR-090 Brake wear. DR-118 Bridge drive temperature. PW-022 Bus voltage low. TG-052 Tong not centered. NW-310 Video stream degraded. WM-400 WMS order mismatch.                                                         | As the FD                                                                                                                                             |
| **Low**                                 | ZS-207 Zone scanner lens dirty. LT-009 Bay lighting low.                                                                                                                                                               | As the FD                                                                                                                                             |
| **Log only, not shown to the operator** | LC-114 Load cell drift. NW-301 Link watchdog retry. AC-031 Anti-collision slow zone entered. HO-071 Hoist slow-down zone. EN-022 Encoder position re-zeroed.                                                           | Nothing. Maintenance reviews the log weekly.                                                                                                          |

#### 3. Running the turn

For shift supervisors and operators.

##### How many cranes

One operator could handle the night work on both Bay 7 cranes (41% of the busiest night hour). It is still not allowed. It would not save a person, because the labor agreement sizes the crew on the day turn. It would also cost speed on every turn: SP-03 holds one value per crane, and with two cranes on the console Bay 7 could run at only 175 fpm.

| **No.**   | **Requirement**                                                                                         | **Who meets it** | **Where it comes from**                                                                                                                                                                      | **How it is checked**             | **In place**                     |
|-----------|---------------------------------------------------------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|----------------------------------|
| **RUN-1** | An operator shall have no more than two cranes at a time.                                               | Shift supervisor | Trials, as SET-1.                                                                                                                                                                            | Inspection of the overview screen | Feb 18                           |
| **RUN-2** | An operator loading trucks by hand shall have that crane only.                                          | Shift supervisor | Busy hour: one operator on both Bay 7 cranes would be occupied 94% of it. Drivers and checkers are on foot in the lanes every hour (M. Roberts). The 200 fpm limit holds for one crane only. | Inspection of the overview screen | Apr 3, first coached truck loads |
| **RUN-3** | Cranes shall be allocated to consoles as in Table 2.                                                    | Shift supervisor | Workload on the busy hour, HFS-07 section 6.                                                                                                                                                 | Inspection of the overview screen | Mar 2                            |
| **RUN-4** | A crane shall not be moved to another console while there is a load on its hook.                        | Shift supervisor | Functional Description section 6 allows it in any mode. It would leave a hanging load with nobody at its controls.                                                                           | Inspection of the event log       | Feb 18                           |
| **RUN-5** | On night turns, the second crane shall be parked with its hook empty while the other is driven by hand. | Operator         | No trial was run at night. Stays in force until GAP-1 is closed.                                                                                                                             | Inspection of the event log       | Feb 18                           |
| **RUN-6** | A coil over 38 tons shall not be driven by hand from a console.                                         | Operator         | Stopping was measured at 38 tons. The heaviest coil in the November move file is 38 tons.                                                                                                    | Inspection of the move record     | Feb 18                           |

Table 2. Which crane on which console (RUN-3), every turn

| **Console** | **Cranes** | **Hand work**                                       | **From** |
|-------------|------------|-----------------------------------------------------|----------|
| **1**       | 71         | Truck lanes                                         | April 20 |
| **2**       | 72         | Truck lanes                                         | April 20 |
| **3**       | 81 and 82  | Rail, one crane at a time                           | March 2  |
| **4**       | None       | Spare console. Use it if another is out of service. | March 2  |

71 and 72 may share a console only while neither is loading trucks, for example when a console fails. Move one away before truck loading starts again.

##### Start of the turn

| **No.**    | **Requirement**                                                                                                                                       | **Who meets it**                   | **Where it comes from**                                                                                                                                                   | **How it is checked**             | **In place** |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|--------------|
| **RUN-7**  | At the start of every turn the operator shall try the upper limit switch of each crane on the console, hook empty, inching up, before the first lift. | Operator                           | 29 CFR 1910.179(n)(4)(i), start of each operator’s shift, and CR-14 step 3. The automatic check runs once a day at 05:00 and its result goes only to the maintenance log. | Inspection of the signed check    | Feb 18       |
| **RUN-8**  | A crane whose upper limit switch does not trip shall stay out of use until maintenance clears it.                                                     | Operator                           | Same.                                                                                                                                                                     | Inspection of the maintenance log | Feb 18       |
| **RUN-9**  | The start-of-turn check in Table 3 shall be completed and signed before the first move is accepted.                                                   | Operator, relief, shift supervisor | CR-14 steps 1 to 5. The Functional Description, section 10, says the operator has nothing to do. That is not accepted.                                                    | Inspection of the signed check    | Feb 18       |
| **RUN-10** | A pendant holder shall be named for the turn before the first move.                                                                                   | Shift supervisor                   | Functional Description section 8: the load can only be lowered from the floor.                                                                                            | Inspection of the turn log        | Feb 18       |

Table 3. Start-of-turn check (RUN-9), 06:00 and 18:00

| **Who**                  | **Step**                                                                                  | **Good when**                                             |
|--------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| **Operator**             | Read the last crew’s log and the sign-off list.                                           | You are on it, and inside every gap in Table 5.           |
| **Operator, each crane** | Try each motion both ways at low speed, hook empty, on each view you will use.            | Stick forward moves the load away from you on every view. |
| **Operator, each crane** | Inch the empty hook up into the upper limit (RUN-7).                                      | It trips. If not, stop and call maintenance.              |
| **Operator, each crane** | Open and close the empty tong. Compare the latch lamp with the tong pointer.              | They agree.                                               |
| **Operator, each crane** | Sound the gong.                                                                           | The relief hears it in the bay.                           |
| **Operator**             | Read the alarm list.                                                                      | No High alarm is open.                                    |
| **Relief**               | Walk the runway side of both bays. Look at lights, cameras and scanners.                  | Runway clear, lenses clean.                               |
| **Relief**               | Switch on each bay’s pendant and call the console on the radio.                           | Battery good, radio answered.                             |
| **Shift supervisor**     | Check VD-02 is at 4 and each crane is on the console in Table 2. Name the pendant holder. | Written in the turn log.                                  |
| **All**                  | Sign.                                                                                     |                                                           |

##### Driving by hand

| **No.**    | **Requirement**                                                                                  | **Who meets it** | **Where it comes from**                                     | **How it is checked**           | **In place** |
|------------|--------------------------------------------------------------------------------------------------|------------------|-------------------------------------------------------------|---------------------------------|--------------|
| **RUN-11** | CR-14 steps 6 to 14 shall apply at the console. Where CR-14 says “see”, it means on the monitor. | Operator         | CR-14 Rev 6. The hazards on the floor are the same.         | Demonstration on the check ride | Feb 18       |
| **RUN-12** | Before every lift by hand the operator shall check the tong pointer on the tong camera.          | Operator         | CR-14 step 6. It does not depend on telling red from green. | Demonstration on the check ride | Feb 18       |

##### When a crane hands back

| **No.**    | **Requirement**                                                                                                        | **Who meets it** | **Where it comes from**                                                                                                                                                              | **How it is checked**           | **In place** |
|------------|------------------------------------------------------------------------------------------------------------------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|--------------|
| **RUN-13** | An operator with a coil on the hook shall land it before taking over another crane.                                    | Operator         | 29 CFR 1910.179(n)(3)(x) and CR-14 step 10: do not leave the controls with a load hanging. In the trials, landing first took up to 59 s. The waiting crane is safe inside the fence. | Demonstration on the check ride | Feb 18       |
| **RUN-14** | A request that times out while the operator is landing a coil shall not be counted as an error.                        | Shift supervisor | The trials scored landing first as FAIL and leaving the coil hanging as PASS.                                                                                                        | Inspection of the turn log      | Feb 18       |
| **RUN-15** | An operator with no coil on the hook shall take over within the 10 s countdown.                                        | Operator         | Trials: 95th percentile 7.7 s with two cranes.                                                                                                                                       | Test on the check ride          | Feb 18       |
| **RUN-16** | After taking over, the operator shall read out the crane number, the active view and the load before moving the stick. | Operator         | The stick sense and the crane have both just changed.                                                                                                                                | Demonstration on the check ride | Feb 18       |
| **RUN-17** | A crane holding a coil in HELD shall be the operator’s next job.                                                       | Operator         | Functional Description section 6: no time limit on HELD.                                                                                                                             | Inspection of the event log     | Feb 18       |

##### When the link drops

The load can only be lowered from the floor, with the pendant. The order is: floor, pendant holder, stay, hand over.

| **No.**    | **Requirement**                                                                                                                                     | **Who meets it** | **Where it comes from**                                                                              | **How it is checked**      | **In place** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------|----------------------------|--------------|
| **RUN-18** | The operator shall at once tell the floor by radio to clear the area around the load.                                                               | Operator         | Four link losses since September 22, at any hour. A coil or hook hung for 26 to 70 minutes.          | Demonstration in the drill | Feb 18       |
| **RUN-19** | The operator shall then call the named pendant holder by radio.                                                                                     | Operator         | Functional Description sections 8 and 9.                                                             | Demonstration in the drill | Feb 18       |
| **RUN-20** | The operator shall stay at the console until the pendant holder confirms control of the load.                                                       | Operator         | 29 CFR 1910.179(n)(3)(x).                                                                            | Demonstration in the drill | Feb 18       |
| **RUN-21** | The operator shall start no new lift by hand on the other crane until the load is landed.                                                           | Operator         | Keeps the operator free for the radio.                                                               | Demonstration in the drill | Feb 18       |
| **RUN-22** | The pendant holder shall be at the load within 10 minutes of the call.                                                                              | Pendant holder   | Human Factors judgment, no data. The three pendant recoveries took 41, 54 and 70 minutes. See GAP-6. | Test: timed in every drill | Mar 2        |
| **RUN-23** | The floor around the load shall stay clear until the load is landed.                                                                                | Shift supervisor | CR-14 step 8.                                                                                        | Demonstration in the drill | Feb 18       |
| **RUN-24** | If the link comes back before the load is landed, the crane shall stay in HELD until operator and pendant holder have agreed by radio who lands it. | Operator         | Two people could otherwise believe they have the crane.                                              | Demonstration in the drill | Feb 18       |
| **RUN-25** | Every loss of link shall be logged with the times of the call, arrival at the load and landing.                                                     | Shift supervisor | Needed for GAP-6.                                                                                    | Inspection of the turn log | Feb 18       |

##### Time at the console

With five breaks the average spell is 1 h 45 min. The relief covers 4.5 hours of a 12-hour turn across three consoles.

| **No.**    | **Requirement**                                                                               | **Who meets it** | **Where it comes from**                                                                                                                 | **How it is checked**      | **In place** |
|------------|-----------------------------------------------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------|----------------------------|--------------|
| **RUN-26** | Nobody shall sit at a console for more than 2 hours without a break.                          | Shift supervisor | Three-hour watch trials: the 95th percentile hand-back stays under 10 s up to 2 hours (8.5 s), then goes over it (11.3 s, then 13.3 s). | Inspection of the turn log | Feb 18       |
| **RUN-27** | Each break shall be at least 15 minutes away from the console.                                | Shift supervisor | Labor agreement 17.1. Break length was not tested. See GAP-5.                                                                           | Inspection of the turn log | Feb 18       |
| **RUN-28** | Each console post shall have five breaks a turn: one meal of 30 minutes and four of 15.       | Shift supervisor | Labor agreement 17.1 gives three breaks, which leaves spells of about 2 h 45 min. It allows more.                                       | Inspection of the turn log | Mar 2        |
| **RUN-29** | The operator shall hand over in person, with no coil on the hook, before leaving the console. | Operator         | CR-14 steps 10 and 14.                                                                                                                  | Inspection of the turn log | Feb 18       |

#### 4. Training and sign-off

For Crane Training. Names and weeks are in Appendix B.

##### To be signed off

| **No.**   | **Requirement**                                                                                                           | **Who meets it** | **Where it comes from**                                                                                                                               | **How it is checked**             | **In place** |
|-----------|---------------------------------------------------------------------------------------------------------------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|--------------|
| **TRN-1** | Nobody shall run a console alone until signed off.                                                                        | Shift supervisor | 29 CFR 1910.179(b)(8), designated persons only.                                                                                                       | Inspection of the sign-off list   | Feb 18       |
| **TRN-2** | To be signed off, a person shall pass the full check ride in Table 4 three sessions running, without help.                | Training         | HFS-07 section 4 and the pilot standard. This replaces the 24-hour course and the 40-question test.                                                   | Test on the simulator             | Feb 2        |
| **TRN-3** | The person shall then work two 12-hour shifts on a live console with a coach alongside.                                   | Training         | Pilot training record.                                                                                                                                | Inspection of the training record | Feb 18       |
| **TRN-4** | The person shall hold a current radio pendant card.                                                                       | Training         | Labor agreement 14.5. With everybody carded, whoever is off the console can go to the load.                                                           | Inspection of the card            | Feb 18       |
| **TRN-5** | The coach shall be signed off and inside every limit in Table 5.                                                          | Training         | A coach has to be able to take the stick.                                                                                                             | Inspection of the training record | Feb 18       |
| **TRN-6** | Before loading trucks alone, a person shall have loaded ten coils onto trucks from a live console with a coach alongside. | Training         | Human Factors judgment. Bay 8 coaching shows nobody a truck lane. Truck loads made live in the December trials count if recorded.                     | Inspection of the training record | Apr 17       |
| **TRN-7** | Red/green color deficiency alone shall not be a reason to refuse sign-off.                                                | Training         | Roster: two operators, both cleared for the cab, both use the tong pointer. Each shows latch and link state on the check ride without naming a color. | Test on the check ride            | Feb 2        |

Table 4. The check ride (TRN-2)

| **Part**                                  | **Passed when**                                                                                                                     |
|-------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **One truck load and one rail load**      | Pointer checked before the lift, gong sounded before travel, coil landed where the load sheet says.                                 |
| **Four hand-backs**                       | Two with no coil on the hook: taken over within 10 s. Two with a coil on the hook: the coil is landed first, however long it takes. |

… (the rest is in the original file)

## Remote\_crane\_requirements\_working.xlsx

[Open the file](output/Remote_crane_requirements_working.xlsx) · Excel workbook, 1.7 MB

**Sheet: Read me**

| Remote cranes, Bays 7 and 8: working behind the requirements |   |
|---|---|
| What this is | The calculations behind the requirements document. Every result is a live formula on the data sheets at the back. |
| To rerun it | Change a yellow cell, or paste new data over a data sheet (keep the columns). Then open Results. Any line marked "check" no longer matches the document. The Hourly sheet counts 21,792 moves into 504 hours, so allow a few seconds. |
| New move file | Put the first midnight of the new file in Inputs B32. The Hourly sheet covers 21 days. Copy the key formula in Data Moves column I down if the file is longer. |
| Colors | Yellow = input you can change. Blue = result used in the document. Green and orange = pass and fail. |
| Results | Each number in the document next to its recalculated value |
| Inputs | Rules, crane data and assumptions, with sources |
| Speed | Stopping distance and the hand speed limit |
| Hand-back | Takeover times, what operators did with the coil, time at the console, breaks |
| Direction | Wrong-way movements and the test of the new stick setting |
| Workload | Operator time per move and share of the busy hour, by arrangement |
| Crew | People needed, and what it does to the pickle line plan |
| Training | Hours to the standard and how long each skill lasts |
| People | Roster and what each person has |
| Schedule | Week-by-week booking plan with checks |
| Alarms | Alarm counts, effect of the fixes, new priorities |
| Hourly | Moves and load for each of the 504 hours |
| Data ... | The source files, unchanged except for the added columns named at the top of the sheet |
| Assumptions to know | 70% of the busy hour as the most one operator may be occupied (Inputs B9). HFS-07 gives no figure. |
|   | Percentiles use the Excel PERCENTILE function (interpolated). |
|   | Reaction and delay are each taken at the 95th percentile and added, which errs on the safe side. |
|   | Hand travel time grows in proportion as the speed limit comes down from 250 fpm. In the trials people drove at about 246 fpm on average. |
|   | Monday February 2 is counted as lost on the simulator while release 3.2.1 is loaded. |

**Sheet: Results**

| Numbers in the requirements document, recalculated |   |   |   |   |
|---|---|---|---|---|
| If you change an input, look here first. "check" means the document needs updating. |   |   |   |   |
| Number | Workbook | Document | Same? | Requirement |
| Cranes per operator, most | 2 | 2 | yes | RUN-1, SET-1 |
| Bay 7 cranes per operator when trucks are loaded | 1 | 1 | yes | RUN-2 |
| Hand speed limit, cranes 71 and 72 (fpm) | 200 | 200 | yes | SET-2 |
| Hand speed limit, cranes 81 and 82 (fpm) | 225 | 225 | yes | SET-3 |
| Hand-back, two cranes in automatic, 95th percentile (s) | 7.715 | 7.7 | yes | RUN-15 |
| Hand-back, coil on the other hook, 95th percentile (s) | 46.7 | 46.7 | yes | RUN-13 |
| Hand-back, three cranes, 95th percentile (s) | 12.96 | 13 | yes | SET-1 |
| Longest spell at a console (min) | 120 | 120 | yes | RUN-26 |
| One operator on both Bay 7 cranes, busiest hour | 0.9369 | 0.94 | yes | CRW-1 |
| One operator on both Bay 8 cranes, busiest hour | 0.4592 | 0.46 | yes | CRW-1 |
| One operator on one Bay 7 crane, busiest hour | 0.4526 | 0.45 | yes | CRW-1 |
| One operator on all four, busiest hour | 1.2514 | 1.25 | yes | CRW-1 |
| People per crew from April 20 | 5 | 5 | yes | CRW-1 |
| People needed from April 20 | 20 | 20 | yes | CRW-1 |
| People who can move to the pickle line | 3 | 3 | yes | CRW-1 |
| Simulator hours to plan per person | 36 | 36 | yes | TRN-8 |
| Refresher: hand driving (weeks) | 12 | 12 | yes | TRN-17 |
| Refresher: hand-back (weeks) | 4 | 4 | yes | TRN-17 |
| Refresher: loss of link (weeks) | 4 | 4 | yes | TRN-17 |
| Refresher: pendant (weeks) | 8 | 8 | yes | TRN-17 |
| Alarms an hour after the fixes, Bay 8 console | 5.3 | 5.3 | yes | SET-25 |
| Every simulator week fits and no crew has more than two away | yes | yes | yes | Booking list |
| Three signed off on every crew by March 2 | yes | yes | yes | CRW-3 |
| Five signed off on every crew by April 3 | yes | yes | yes | CRW-4 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells can be changed. Everything else recalculates. Column E says where each value comes from. |   |   |   |
| Item | Value |   | Where it comes from |
| RULES |   |   |   |
| Percentile for limits that depend on how fast people act | 0.95 |   | HFS-07 section 2 |
| Clear distance to spare when stopping (ft) | 3 |   | HFS-07 section 3 |
| Share of trainees used for planning hours | 0.9 |   | HFS-07 section 4 |
| Share passing first try that sets the refresher interval | 0.9 |   | HFS-07 section 5 |
| Most of the busy hour one operator may be occupied | 0.7 |   | ASSUMPTION. HFS-07 section 6 says to judge the busy hour but gives no figure. 70% is a common human factors planning figure. See Workload for what changes if it moves. |
| Share of weekday day-turn hours allowed above that | 0.05 |   | ASSUMPTION. One hour in twenty. |
| Takeover countdown TK-01 (s) | 10 |   | Functional Description section 11 |
| Alarms per console per hour, long-run average | 6 |   | ISA-18.2 / EEMUA 191 guidance, about one every ten minutes. Not in the project folder. |
| CRANES AND CAMERAS |   |   |   |
| Clear floor view, crane 71 (ft) | 17.9 |   | Crane\_and\_camera\_data, survey Nov 24, 2025, worst direction |
| Clear floor view, crane 72 (ft) | 17.7 |   | same |
| Clear floor view, crane 81 (ft) | 23.6 |   | same |
| Clear floor view, crane 82 (ft) | 23.2 |   | same |
| Cranes on the console when Bay 7 is driven by hand | 1 |   | DECISION, requirement RUN-2 |
| Cranes on the console when Bay 8 is driven by hand | 2 |   | DECISION, requirement RUN-1 |
| Speed limit set during the trials (fpm) | 250 |   | SAT workbook, Read me |
| AUTOMATIC MOVES |   |   |   |
| Automatic moves run in the trials | 816 |   | SAT workbook, sheet E note |
| Of those, handed back to the operator | 49 |   | SAT workbook, sheet E note |
| CREWS |   |   |   |
| Crews | 4 |   | Labor agreement 14.1 |
| Relief operators per crew | 1 |   | Labor agreement 14.4 |
| Spares per crew | 1 |   | Labor agreement 14.4 |
| Coil crane operators today | 24 |   | Coil crane roster, Jan 5, 2026 |
| People Christine has counted on from the crane crews | 12 |   | C. Boudreaux, Jan 9, 2026 |
| Of the posts freed, filled by someone retiring | 1 |   | Roster: badge 40389, crew C, Apr 30, 2026 |
| MOVE FILE |   |   |   |
| First midnight in the move file | 2025-11-03 |   | WMS pull, Nov 3 to 23, 2025, 21 days |
| SIMULATOR |   |   |   |
| Simulator hours in a full week | 56 |   | Mon-Fri 06:00-18:00 less Wed 14:00-18:00 |
| Simulator hours, week of Feb 2 | 44 |   | ASSUMPTION. Monday lost to loading release 3.2.1 |
| Most simulator hours one person can do in a day | 6 |   | Pilot training record, Read me |
| Most people off one crew for training in a week | 2 |   | Labor agreement 17.2 |
| Check ride repeat after a change people can feel (h) | 4 |   | Pilot training record, Read me |
| Longest spell at a console used in the rules (min) | 120 |   | DECISION from sheet Hand-back |
| Service stop, 38-ton coil, worst of five stops on each crane (Crane\_and\_camera\_data, sheet Stopping) |   |   |   |
| Travel speed (fpm) | Brake to hook stopped (ft) | Forward swing (ft) |   |
| 100 | 1.7 | 0.7 |   |
| 125 | 2.5 | 0.9 |   |
| 150 | 3.5 | 1.2 |   |
| 175 | 4.6 | 1.5 |   |
| 200 | 5.8 | 1.9 |   |
| 225 | 7.2 | 2.3 |   |
| 250 | 8.7 | 2.8 |   |
| 275 | 10.4 | 3.2 |   |
| 300 | 12.2 | 3.7 |   |

**Sheet: Speed**

| How fast a crane may be driven by hand |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Distance = speed x (reaction + picture delay + stick delay) + braking + forward swing. It must be at least 3 ft shorter than the clear floor view. |   |   |   |   |   |   |   |   |   |
| 1. Reaction and delay |   |   |   |   |   |   |   |   |   |
|   | 1 crane | 2 cranes | 3 cranes | 4 cranes |   |   |   |   |   |
| Stop trials, unannounced (block A2): runs | 40 | 40 | 40 | not tested |   |   |   |   |   |
| Reaction, average (s) | 1.0995 | 1.35 | 2.0953 | not tested |   |   |   |   |   |
| Reaction, 95th percentile (s) | 1.5145 | 1.9565 | 3.3945 | not tested |   |   |   |   |   |
| Reaction, slowest recorded (s) | 1.77 | 2.35 | 4.32 | not tested |   |   |   |   |   |
| Picture delay, 95th percentile (ms) | 218.1 | 298.65 | 555.95 | 778.2 |   |   |   |   |   |
| Picture + stick delay, 95th percentile (ms) | 294.55 | 375.75 | 639.3 | 887 |   |   |   |   |   |
| Time before the brakes start (s) | 1.8091 | 2.3323 | 4.0338 | not tested |   |   |   |   |   |
| Block A1 (operator told a dummy was coming, nothing else to do) is not used. People on the floor are not announced. Its average is: |   |   |   |   |   |   | 0.62 |   |   |
| 2. Distance to a full stop, including swing (ft) |   |   |   |   |   |   |   |   |   |
| Speed (fpm) | 1 crane | 2 cranes | 3 cranes | Bay 7, 1 crane | Bay 7, 2 cranes | Bay 7, 3 cranes | Bay 8, 1 crane | Bay 8, 2 cranes | Bay 8, 3 cranes |
| 100 | 5.4151 | 6.2871 | 9.123 | OK | OK | OK | OK | OK | OK |
| 125 | 7.1689 | 8.2589 | 11.8038 | OK | OK | OK | OK | OK | OK |
| 150 | 9.2226 | 10.5306 | 14.7845 | OK | OK | too long | OK | OK | OK |
| 175 | 11.3764 | 12.9024 | 17.8652 | OK | OK | too long | OK | OK | OK |
| 200 | 13.7302 | 15.4742 | 21.146 | OK | too long | too long | OK | OK | too long |
| 225 | 16.2839 | 18.2459 | 24.6268 | too long | too long | too long | OK | OK | too long |
| 250 | 19.0377 | 21.2177 | 28.3075 | too long | too long | too long | OK | too long | too long |
| 275 | 21.8915 | 24.2895 | 32.0883 | too long | too long | too long | too long | too long | too long |
| 300 | 24.9453 | 27.5613 | 36.069 | too long | too long | too long | too long | too long | too long |
| Highest setting that passes (fpm) |   |   |   | 200 | 175 | 125 | 250 | 225 | 175 |
| 3. Setting for SP-03 (one value per crane, so it must suit the most cranes ever on the console when driving by hand) |   |   |   |   |   |   |   |   |   |
|   | Cranes on console | SP-03 (fpm) | Distance to stop (ft) | Shortest clear view (ft) | Clear distance left (ft) | Left if the slowest recorded reaction happens (ft) | Slowest 95th percentile reaction the setting can stand (s) |   |   |
| Cranes 71 and 72 | 1 | 200 | 13.7302 | 17.7 | 3.9698 | 3.1182 | 1.8054 |   |   |
| Cranes 81 and 82 | 2 | 225 | 18.2459 | 23.2 | 4.9541 | 3.4784 | 2.4776 |   |   |
| 4. Harmsen's figure for 250 fpm |   |   |   |   |   |   |   |   |   |
| Harmsen: 0.6 s reaction, 160 ms picture delay, no stick delay, no spare distance (ft) | 14.6667 |   |   |   |   |   |   |   |   |
| Same stop on measured 95th percentiles, 1 crane (ft) | 19.0377 |   |   |   |   |   |   |   |   |
| Same stop on measured 95th percentiles, 2 cranes (ft) | 21.2177 |   |   |   |   |   |   |   |   |
| The shortest clear view is 17.7 ft in Bay 7 and 23.2 ft in Bay 8. |   |   |   |   |   |   |   |   |   |

**Sheet: Hand-back**

| Taking over when a crane hands back, and how long people can sit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Data: sheets B and D of the trial workbook. |   |   |   |   |   |   |   |
| 1. Time from the request to the first valid input |   |   |   |   |   |   |   |
| Condition | Cranes | Trials | Average (s) | 95th percentile (s) | Slowest (s) | Over the countdown |   |
| One crane | 1 | 30 | 4.5933 | 6.675 | 7.9 | 0 |   |
| Two cranes, other in automatic | 2 | 60 | 5.3983 | 7.715 | 9.5 | 0 |   |
| Two cranes, other by hand with a coil on the hook | 2 | 40 | 19.525 | 46.7 | 58.8 | 17 |   |
| Three cranes, others in automatic | 3 | 40 | 8.0775 | 12.96 | 16.3 | 8 |   |
| 2. What operators did with the coil already on the hook (two cranes, other by hand) |   |   |   |   |   |   |   |
| Observer note |   | Times | Average (s) | What it means |   |   |   |
| Left first crane with coil hanging, went to second |   | 4 | 7.65 | hanging |   |   |   |
| Switched at once, coil left hanging |   | 6 | 7.3333 | hanging |   |   |   |
| Switched straight over, coil still up |   | 7 | 7.3286 | hanging |   |   |   |
| Switched, first load hanging over trailer |   | 3 | 8.0667 | hanging |   |   |   |
| Switched, load 4-5 ft up, some swing |   | 3 | 6.6667 | hanging |   |   |   |
| Finished landing first |   | 4 | 40.025 | landed |   |   |   |
| Landed on nearest saddle, then switched |   | 4 | 31.875 | landed |   |   |   |
| Set first coil down, then took request |   | 4 | 35.175 | landed |   |   |   |
| Request timed out, crane holding; took it after landing |   | 5 | 36.52 | landed |   |   |   |
| Left a coil hanging to answer the request |   | 23 |   |   |   |   |   |
| Landed the coil first |   | 17 |   |   |   |   |   |
| Of those scored FAIL by Harmsen |   | 17 |   |   |   |   |   |
| Every PASS in this condition left a coil hanging and every FAIL landed it first. The scoring rewards the unsafe choice. |   |   |   |   |   |   |   |
| 3. Long watch: two cranes, no break, other crane in automatic |   |   |   |   |   |   |   |
| Minutes on the console | From | To | Trials | Average (s) | 95th percentile (s) | Slowest (s) | Over the countdown |
| 0 to 30 | 0 | 30 | 20 | 5.19 | 7.2 | 7.2 | 0 |
| 30 to 60 | 30 | 60 | 20 | 5.335 | 7.505 | 7.6 | 0 |
| 60 to 90 | 60 | 90 | 20 | 5.635 | 7.91 | 8.1 | 0 |
| 90 to 120 | 90 | 120 | 20 | 6.09 | 8.52 | 8.9 | 0 |
| 120 to 150 | 120 | 150 | 20 | 7.36 | 11.33 | 11.9 | 2 |
| 150 to 180 | 150 | 180 | 20 | 8.5 | 13.255 | 14.3 | 5 |
| Longest spell with the 95th percentile inside the countdown (min) |   |   |   |   | 120 |   |   |
| 4. Breaks in a 12-hour turn |   |   |   |   |   |   |   |
| Breaks: one 30-minute meal and this many 15-minute breaks |   |   |   |   | 4 |   |   |
| Average spell at the console (min) |   |   |   |   | 105 |   |   |
| Average spell with only the labor agreement breaks (one meal, two breaks) |   |   |   |   | 165 |   |   |
| Relief hours per turn for three consoles |   |   |   |   | 4.5 |   |   |

**Sheet: Direction**

| Does the load go the way the operator meant? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Wrong-way first movements, simulator, shipped setting (stick forward = north on every crane). |   |   |   |   |   |   |   |   |   |
| 1. Rate by session (each session is 2 hours) |   |   |   |   |   |   |   |   |   |
| Travel camera and condition | View | Condition | Session 1 | Session 2 | Session 3 | Session 4 | Session 5 | Session 6 | All |
| Looking north, routine | north | routine | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| Looking north, pressured | north | pressured | 0.0167 | 0.0167 | 0.0167 | 0.0167 | 0.0167 | 0.0167 | 0.0167 |
| Looking south, routine | south | routine | 0.17 | 0.12 | 0.08 | 0.05 | 0.04 | 0.02 | 0.08 |
| Looking south, pressured | south | pressured | 0.2333 | 0.2333 | 0.2167 | 0.2 | 0.2 | 0.2 | 0.2139 |
| Practice cured the routine moves on south views. It did not cure the moves under pressure, which are the ones that matter. More hours on the same setting are not the fix. |   |   |   |   |   |   |   |   |   |
| 2. Test of the new setting (CM-07 at VIEW, CM-08 at 1), requirement SET-19 |   |   |   |   |   |   |   |   |   |
| Pressured south-view movements to run | 120 |   |   |   |   |   |   |   |   |
| Wrong-way movements allowed | 5 |   |   |   |   |   |   |   |   |
| Chance of passing if the new setting is as good as a north view | 0.9843 |   |   |   |   |   |   |   |   |
| Chance of passing if nothing has changed | 0 |   |   |   |   |   |   |   |   |

**Sheet: Workload**

| How much of the busy hour is one operator occupied? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Occupied means hands or eyes needed on a crane. Radio, alarms and paperwork are not counted, so true loads are higher. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Operator time per move (s), trial average |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Average | Parts that depend on speed | Parts that do not |   |   |   |   |   |   |   |   |   |   |   |   |
| Truck load at 250 fpm | 176.458 | 58.4604 | 117.998 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rail load at 250 fpm | 164.989 | 72.9972 | 91.9917 |   |   |   |   |   |   |   |   |   |   |   |   |
| Automatic move, accept and watch | 11.9767 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Automatic move, handed back | 94.998 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of automatic moves handed back | 0.06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Automatic move, all | 16.962 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All 49 hand-backs were timed but only 60 of the other 767, so a straight average of the timed moves would be far too high. The 49 in 816 share is used instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Arrangements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cranes on one operator | 71 | 72 | 81 | 82 | Bay 7 speed (fpm) | Bay 8 speed (fpm) | Truck load (s) | Rail load (s) | Whole week average | Busiest weekday clock hour | Busiest clock hour, night turn | 1 weekday day hour in 20 is above | Weekday day hours over the limit |   |   |
| One operator, all four cranes, 250 fpm (Harmsen) | 1 | 1 | 1 | 1 | 250 | 250 | 176.458 | 164.989 | 0.6316 | 1.2514 | 0.5789 | 1.3473 | 0.8833 |   |   |
| Crane 71 alone | 1 | 0 | 0 | 0 | 200 | 225 | 191.073 | 173.1 | 0.2094 | 0.4526 | 0.2076 | 0.5637 | 0 |   |   |
| Crane 72 alone | 0 | 1 | 0 | 0 | 200 | 225 | 191.073 | 173.1 | 0.2024 | 0.4471 | 0.1812 | 0.5546 | 0.0056 |   |   |
| Both Bay 7 cranes | 1 | 1 | 0 | 0 | 175 | 225 | 201.513 | 173.1 | 0.4315 | 0.9369 | 0.4075 | 1.0084 | 0.6 |   |   |
| Both Bay 8 cranes | 0 | 0 | 1 | 1 | 200 | 225 | 191.073 | 173.1 | 0.2543 | 0.4592 | 0.2524 | 0.4977 | 0 |   |   |
| 71 and 81 | 1 | 0 | 1 | 0 | 175 | 225 | 201.513 | 173.1 | 0.3445 | 0.6952 | 0.3476 | 0.8102 | 0.2 |   |   |
| 72 and 82 | 0 | 1 | 0 | 1 | 175 | 225 | 201.513 | 173.1 | 0.3413 | 0.68 | 0.3053 | 0.826 | 0.1778 |   |   |
| Result | Within the limit? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One operator, all four cranes, 250 fpm (Harmsen) | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crane 71 alone | yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crane 72 alone | yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both Bay 7 cranes | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both Bay 8 cranes | yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 71 and 81 | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 72 and 82 | no |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weekday average by clock hour | Truck 71 | Truck 72 | Rail 81 | Rail 82 | Auto 71 | Auto 72 | Auto 81 | Auto 82 | One operator, all four cranes, 250 fpm | Crane 71 alone | Crane 72 alone | Both Bay 7 cranes | Both Bay 8 cranes | 71 and 81 | 72 and 82 |
| 0 | 1.9333 | 1.8 | 1.2667 | 1 | 5.8667 | 4.5333 | 11.4 | 10.8 | 0.4405 | 0.1303 | 0.1169 | 0.258 | 0.2136 | 0.2505 | 0.2211 |
| 1 | 2.5333 | 1.8 | 1 | 1.0667 | 5 | 5.4667 | 10.7333 | 10.8 | 0.4579 | 0.158 | 0.1213 | 0.2919 | 0.2008 | 0.264 | 0.2287 |
| 2 | 1.8 | 1.2667 | 0.8 | 0.8667 | 4.8 | 4.9333 | 10.4667 | 10.6 | 0.3718 | 0.1182 | 0.0905 | 0.2175 | 0.1794 | 0.2112 | 0.1858 |
| 3 | 1.4 | 1.3333 | 1 | 1.4 | 5.4 | 5.1333 | 10.2 | 11.1333 | 0.3941 | 0.0997 | 0.095 | 0.2026 | 0.2159 | 0.2 | 0.2186 |
| 4 | 2.0667 | 1.6667 | 0.4667 | 1.0667 | 5.2 | 4.9333 | 10.9333 | 11.2667 | 0.4056 | 0.1342 | 0.1117 | 0.2567 | 0.1783 | 0.2141 | 0.2209 |
| 5 | 2.6667 | 2.6 | 1.2667 | 0.8667 | 5.2 | 4.8667 | 10.4667 | 10.6667 | 0.5029 | 0.166 | 0.1609 | 0.3422 | 0.2022 | 0.284 | 0.2604 |
| 6 | 4.7333 | 5.5333 | 2.2667 | 1.8667 | 6.0667 | 5.9333 | 11.4667 | 10 | 0.8503 | 0.2798 | 0.3216 | 0.6312 | 0.2999 | 0.4566 | 0.4746 |
| 7 | 6.8667 | 7.0667 | 2.2 | 2.9333 | 6.4 | 5.5333 | 11.1333 | 11.6667 | 1.0819 | 0.3946 | 0.4011 | 0.8362 | 0.3543 | 0.5728 | 0.6176 |
| 8 | 7.8667 | 7.0667 | 3.1333 | 3 | 5.4 | 6.6667 | 10.2 | 12 | 1.1745 | 0.443 | 0.4065 | 0.8928 | 0.3995 | 0.6645 | 0.6278 |
| 9 | 7.8667 | 7.9333 | 3.2 | 3.1333 | 5.6 | 5.5333 | 11.7333 | 11.5333 | 1.2268 | 0.4439 | 0.4471 | 0.9369 | 0.4142 | 0.6759 | 0.6751 |
| 10 | 8 | 7.4 | 3.4667 | 3.9333 | 5.9333 | 5.5333 | 11.2 | 10.7333 | 1.2514 | 0.4526 | 0.4188 | 0.9161 | 0.4592 | 0.6952 | 0.68 |
| 11 | 7.2 | 6.1333 | 2.8667 | 3.0667 | 5.8667 | 6 | 11.3333 | 10.5333 | 1.0844 | 0.4098 | 0.3538 | 0.8023 | 0.3883 | 0.6219 | 0.5687 |
| 12 | 6.0667 | 5.3333 | 2.3333 | 2.0667 | 6.2 | 5.4 | 10.5333 | 12.2667 | 0.9225 | 0.3512 | 0.3085 | 0.6928 | 0.319 | 0.5306 | 0.4811 |
| 13 | 6.2667 | 7.3333 | 2.4 | 3.4667 | 5.4667 | 5.7333 | 11.4 | 11.1333 | 1.0944 | 0.3584 | 0.4162 | 0.814 | 0.3883 | 0.5457 | 0.6566 |
| 14 | 5.6667 | 5.7333 | 2.0667 | 2.8667 | 5.8667 | 5.6667 | 11.4 | 10.8667 | 0.9441 | 0.3284 | 0.331 | 0.6925 | 0.3421 | 0.4979 | 0.5367 |
| 15 | 5.2 | 5.1333 | 2.8 | 2.4 | 5.6 | 6.4 | 11.8 | 10.4667 | 0.9063 | 0.3024 | 0.3026 | 0.635 | 0.3549 | 0.5077 | 0.4822 |
| 16 | 3.6 | 4.4 | 1.6 | 2.0667 | 6.2667 | 5.1333 | 10.5333 | 11.5333 | 0.7179 | 0.2206 | 0.2577 | 0.5015 | 0.2803 | 0.3576 | 0.4242 |
| 17 | 3.2 | 3.6 | 1.4667 | 1.2667 | 6.2 | 5.5333 | 9.6667 | 13.2 | 0.6216 | 0.1991 | 0.2171 | 0.4359 | 0.2392 | 0.3244 | 0.3507 |
| 18 | 3.4667 | 3 | 1.3333 | 1.1333 | 5 | 4.6667 | 9 | 12.9333 | 0.5789 | 0.2076 | 0.1812 | 0.4075 | 0.2219 | 0.3241 | 0.3053 |
| 19 | 3.2667 | 2.2667 | 1.8 | 1.2667 | 4.6 | 5.1333 | 12 | 10.2667 | 0.5625 | 0.1951 | 0.1445 | 0.3556 | 0.2524 | 0.3476 | 0.2603 |
| 20 | 2.8 | 2.4667 | 0.8 | 1.0667 | 4.5333 | 5.3333 | 10.1333 | 10.8667 | 0.4891 | 0.17 | 0.156 | 0.3413 | 0.1887 | 0.2643 | 0.2657 |
| 21 | 2.7333 | 2.2667 | 1.2 | 0.8 | 5.8 | 5.1333 | 11.4667 | 11.0667 | 0.4944 | 0.1724 | 0.1445 | 0.3314 | 0.2023 | 0.2921 | 0.2417 |
| 22 | 2.4 | 1.7333 | 1.2 | 1.1333 | 4.7333 | 6.0667 | 12.6 | 9.8 | 0.466 | 0.1497 | 0.1206 | 0.2823 | 0.2177 | 0.2737 | 0.2263 |
| 23 | 1.9333 | 2.3333 | 1 | 0.9333 | 6.0667 | 5.2 | 10.7333 | 11.1333 | 0.4539 | 0.1312 | 0.1483 | 0.2919 | 0.196 | 0.2355 | 0.2524 |
| 3. How firm is the answer? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both Bay 7 cranes on one operator fails at any limit below the figures in row 18. Three consoles pass at any limit down to the higher figures in rows 16, 17 and 19. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pairing a Bay 7 crane with a Bay 8 crane (two consoles, 16 people) is the close one. Its average busy hour is just under 70% but about one weekday day hour in five is over it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It is also ruled out on other grounds: nobody was tested with two hand-driven areas on one console, and it would put a second crane on the operator who has drivers on foot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Crew**

| How many people? |   |   |   |   |
|---|---|---|---|---|
| Labor agreement 14.2 to 14.4: every console in use is a post, each crew covers its busiest regular turn, plus one relief and one spare. |   |   |   |   |
|   | Today, all cabs | Christine's plan | From March 2 (Bay 8 remote) | From April 20 (both bays) |
| Crane cabs posted | 4 | 0 | 2 | 0 |
| Consoles posted, Bay 7 | 0 |   | 0 | 2 |
| Consoles posted, Bay 8 | 0 |   | 1 | 1 |
| Consoles posted, all four cranes | 0 | 1 | 0 | 0 |
| Relief | 1 | 1 | 1 | 1 |
| Spare | 1 | 1 | 1 | 1 |
| People per crew | 6 | 3 | 5 | 5 |
| Crews | 4 | 4 | 4 | 4 |
| People needed | 24 | 12 | 20 | 20 |
| Operators on the roster |   |   |   | 24 |
| Posts freed |   |   |   | 4 |
| Filled by a retirement on April 30 |   |   |   | 1 |
| People who can move to the pickle line |   |   |   | 3 |
| Christine counted on |   |   |   | 12 |
| Short of her plan |   |   |   | 9 |
| On March 2 the rules need five per crew, but all 24 stay until April 20: up to two people a week are off each crew for training and crew D is already one short until March 16 (medical leave). |   |   |   |   |
| Signed-off people each crew needs to run Bay 8 (console, relief, spare) |   |   | 3 |   |
| Signed-off people each crew needs to run both bays |   |   |   | 5 |
| Signed-off people each crew would need if Bay 7 went first |   |   | 4 |   |
| Could Bay 7 go first, on March 2? |   |   |   |   |
| Simulator hours to train the extra people and re-check nine pilots |   |   | 288 |   |
| Simulator hours available, January 26 to February 27 |   |   | 268 |   |
| Answer |   |   | no, not enough hours |   |
| Crew D would also need four people through in five weeks, two at a time (labor agreement 17.2), starting with nobody signed off and no pendant card. |   |   |   |   |

**Sheet: Training**

| Hours to the standard and how long skills last |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: Pilot\_training\_record.xlsx |   |   |   |   |   |   |
| Operator | Years in cab | Simulator hours | Reached standard |   |   |   |
| P01 | 22 | 33 | Yes |   |   |   |
| P02 | 17 | 30 | Yes |   |   |   |
| P03 | 9 | 21 | Yes |   |   |   |
| P04 | 4 | 19 | Yes |   |   |   |
| P05 | 13 | 28 | Yes |   |   |   |
| P06 | 26 | 36 | Yes |   |   |   |
| P07 | 6 | 22 | Yes |   |   |   |
| P08 | 11 | 26 | Yes |   |   |   |
| P09 | 2 | 24 | Yes |   |   |   |
| P10 | 19 | 40 | No |   |   |   |
| Average of those who reached it (the figure Harmsen quotes) | 26.5556 |   |   |   |   |   |
| Trainees, including the one stopped at the 40-hour cap | 10 |   |   |   |   |   |
| Hours by which nine in ten met it | 36 |   |   |   |   |   |
| Link between years in the cab and hours (correlation, nine who passed) | 0.93 |   |   |   |   |   |
| People with long cab service took longer, not less. Use 36 h for everyone in planning and book the first gates with the shorter-service people. |   |   |   |   | Extra signed-off needed | If Bay 7 first |
|   |   |   |   |   | A | 0 |
|   |   |   |   |   | B | 1 |
|   |   |   |   |   | C | 2 |
|   |   |   |   |   | D | 4 |
| How long each skill lasts (20 unannounced tests at each interval) |   |   |   |   |   |   |
| Task | Weeks since last done | Tests | Passed first try | Rate |   |   |
| Pick, carry and set down by hand | 2 | 20 | 20 | 1 |   |   |
| Pick, carry and set down by hand | 4 | 20 | 20 | 1 |   |   |
| Pick, carry and set down by hand | 6 | 20 | 20 | 1 |   |   |
| Pick, carry and set down by hand | 8 | 20 | 19 | 0.95 |   |   |
| Pick, carry and set down by hand | 12 | 20 | 19 | 0.95 |   |   |
| Taking over after a hand-back | 2 | 20 | 20 | 1 |   |   |
| Taking over after a hand-back | 4 | 20 | 18 | 0.9 |   |   |
| Taking over after a hand-back | 6 | 20 | 15 | 0.75 |   |   |
| Taking over after a hand-back | 8 | 20 | 13 | 0.65 |   |   |
| Taking over after a hand-back | 12 | 20 | 9 | 0.45 |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 2 | 20 | 19 | 0.95 |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 4 | 20 | 18 | 0.9 |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 6 | 20 | 14 | 0.7 |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 8 | 20 | 11 | 0.55 |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 12 | 20 | 6 | 0.3 |   |   |
| Lowering a held load on the radio pendant | 2 | 20 | 20 | 1 |   |   |
| Lowering a held load on the radio pendant | 4 | 20 | 20 | 1 |   |   |
| Lowering a held load on the radio pendant | 6 | 20 | 19 | 0.95 |   |   |
| Lowering a held load on the radio pendant | 8 | 20 | 18 | 0.9 |   |   |
| Lowering a held load on the radio pendant | 12 | 20 | 13 | 0.65 |   |   |
| Longest gap allowed | Weeks |   |   |   |   |   |
| Pick, carry and set down by hand | 12 |   |   |   |   |   |
| Taking over after a hand-back | 4 |   |   |   |   |   |
| Loss-of-link drill: hold, clear the floor, call pendant, hand over | 4 |   |   |   |   |   |
| Lowering a held load on the radio pendant | 8 |   |   |   |   |   |
| 12 weeks is the longest gap tested for hand driving. Nothing is known beyond it. |   |   |   |   |   |   |
| How often does the link really drop? |   |   |   |   |   |   |
| Loss-of-link stops, Sep 22 to Dec 19, 2025, four cranes | 4 |   |   |   |   |   |
| Days in that period | 88 |   |   |   |   |   |
| Weeks between events, whole system | 3.1429 |   |   |   |   |   |
| Weeks between events for one crew of four | 12.5714 |   |   |   |   |   |
| Real events are too rare to keep anyone current on a 4-week interval, so the drill has to be scheduled. |   |   |   |   |   |   |
| Longest time a coil or hook was held before pendant recovery (min) | 70 |   |   |   |   |   |

**Sheet: People**

| Operators: what each person has today |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: Coil\_crane\_roster\_2026-01-05.xlsx. Badge numbers only. Column H is added. |   |   |   |   |   |   |   |   |
| Badge | Crew | Years in cab | Pilot ID | Remote standard reached | Radio pendant card valid to | Color vision (medical) | Notes | Note |
| 40112 | A | 22 | P01 | Yes | 2027-03 | Normal |   |   |
| 40127 | A | 9 | P03 | Yes |   | Normal |   |   |
| 40188 | A | 26 | P06 | Yes | 2026-11 | Normal |   |   |
| 40203 | A | 12 |   |   | 2027-06 | Normal |   |   |
| 40219 | A | 11 | P08 | Yes |   | R/G deficient - cleared for cab 2023, uses tong pointer |   | May run a console. Uses the tong pointer. |
| 40231 | A | 15 |   |   |   | Normal |   |   |
| 40244 | B | 17 | P02 | Yes |   | Normal |   |   |
| 40260 | B | 4 | P04 | Yes | 2027-03 | Normal |   |   |
| 40275 | B | 8 |   |   |   | Normal | Wants remote job |   |
| 40291 | B | 6 | P07 | Yes |   | Normal |   |   |
| 40306 | B | 20 |   |   | 2026-09 | Normal |   |   |
| 40318 | B | 3 |   |   |   | Normal | New to cab Oct 2025 | Roster says 3 years in cab and also new to cab in October 2025. Check with the supervisor. |
| 40333 | C | 13 | P05 | Yes |   | Normal |   |   |
| 40347 | C | 7 |   |   | 2027-01 | R/G deficient - cleared for cab 2021, uses tong pointer |   | May run a console. Uses the tong pointer. |
| 40352 | C | 2 | P09 | Yes |   | Normal |   |   |
| 40366 | C | 16 |   |   |   | Normal | Vacation 9-13 Feb |   |
| 40371 | C | 10 |   |   |   | Normal |   |   |
| 40389 | C | 31 |   |   |   | Normal | Retiring 30 Apr 2026 | Not booked for training |
| 40394 | D | 5 |   |   |   | Normal |   | Crew D: no pendant card |
| 40402 | D | 19 | P10 | No |   | Normal | Pilot, not signed off | Nothing in the plan for March 2 depends on P10 |
| 40417 | D | 14 |   |   | lapsed 2025-08 | Normal |   | Card lapsed, needs the class again |
| 40425 | D | 1 |   |   |   | Normal | On medical leave, back 16 Mar 2026 | Reserve if P10 does not reach the standard |
| 40438 | D | 9 |   |   |   | Normal |   |   |
| 40440 | D | 6 |   |   |   | Normal |   |   |
| Crew |   | Signed off in 2025 | Current pendant card |   |   |   |   |   |
| A |   | 4 | 3 |   |   |   |   |   |
| B |   | 3 | 2 |   |   |   |   |   |
| C |   | 2 | 1 |   |   |   |   |   |
| D |   | 0 | 0 |   |   |   |   |   |
| The nine signed-off pilots have been back in the cabs since December 12. By March 2 they are past the 4-week limit on hand-backs and loss of link. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Booking plan: who, which week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow: simulator hours, pendant class (1) and coached live shifts (1 = two 12-hour shifts). Change them and watch the checks underneath. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Simulator hours, week starting |   |   |   |   |   |   |   |   |   |   |   |
| Badge | Crew | Pilot | Booking | 2026-01-26 | 2026-02-02 | 2026-02-09 | 2026-02-16 | 2026-02-23 | 2026-03-02 | 2026-03-09 | 2026-03-16 | 2026-03-23 | 2026-03-30 | 2026-04-06 | 2026-04-13 |
|   |   |   | Week no. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 40112 | A | P01 | Re-check |   | 4 |   |   |   |   |   |   |   |   |   |   |
| 40127 | A | P03 | Re-check |   |   |   | 4 |   |   |   |   |   |   |   |   |
| 40188 | A | P06 | Re-check |   |   |   |   | 4 |   |   |   |   |   |   |   |
| 40219 | A | P08 | Re-check |   |   |   | 4 |   |   |   |   |   |   |   |   |
| 40203 | A |   | New |   |   |   |   | 30 | 6 |   |   |   |   |   |   |
| 40244 | B | P02 | Re-check |   |   | 4 |   |   |   |   |   |   |   |   |   |
| 40260 | B | P04 | Re-check |   |   | 4 |   |   |   |   |   |   |   |   |   |
| 40291 | B | P07 | Re-check |   |   |   | 4 |   |   |   |   |   |   |   |   |
| 40275 | B |   | New |   |   |   | 30 | 6 |   |   |   |   |   |   |   |
| 40306 | B |   | New |   |   |   |   |   | 26 | 10 |   |   |   |   |   |
| 40333 | C | P05 | Re-check |   |   |   | 4 |   |   |   |   |   |   |   |   |
| 40352 | C | P09 | Re-check |   |   | 4 |   |   |   |   |   |   |   |   |   |
| 40347 | C |   | New |   | 24 | 12 |   |   |   |   |   |   |   |   |   |
| 40366 | C |   | New |   |   |   |   | 16 | 20 |   |   |   |   |   |   |
| 40371 | C |   | New |   |   |   |   |   |   | 12 | 24 |   |   |   |   |
| 40394 | D |   | New | 30 | 6 |   |   |   |   |   |   |   |   |   |   |
| 40440 | D |   | New | 26 | 10 |   |   |   |   |   |   |   |   |   |   |
| 40438 | D |   | New |   |   | 30 | 6 |   |   |   |   |   |   |   |   |
| 40417 | D |   | New |   |   |   |   |   |   | 30 | 6 |   |   |   |   |
| 40402 | D | P10 | Finish |   |   |   |   |   |   |   | 22 | 14 |   |   |   |
| 40425 | D |   | Reserve |   |   |   |   |   |   |   |   |   | 30 | 6 |   |
| 4-week refreshers from March 2 |   |   |   |   |   |   |   |   | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Simulator hours booked |   |   |   | 56 | 44 | 54 | 52 | 56 | 56 | 56 | 56 | 18 | 34 | 10 | 4 |
| Simulator hours available |   |   |   | 56 | 44 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 |
| Enough? |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| People away from each crew (limit 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A |   |   |   | 2 | 1 | 0 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| B |   |   |   | 2 | 0 | 2 | 2 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| C |   |   |   | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| D |   |   |   | 2 | 2 | 1 | 2 | 2 | 0 | 1 | 2 | 2 | 2 | 1 | 1 |
| Enough? |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Most hours for one person in the week |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Crane crew cover: people short of posts plus relief on the worst day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A |   |   |   | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B |   |   |   | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C |   |   |   | 1 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D |   |   |   | 2 | 2 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Posts plus relief: four cabs + relief = 5 before March 2; two cabs, one console + relief = 4 after. People on the roster: 6 a crew; crew C 5 in the week of Feb 9 (vacation); crew D 5 until March 16 (medical leave). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Signed off with a pendant card, by crew |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A |   |   | by Mar 2 | 4 | OK |   | by Apr 3 | 5 | OK |   |   |   |   |   |   |
| B |   |   | by Mar 2 | 3 | OK |   | by Apr 3 | 5 | OK |   |   |   |   |   |   |
| C |   |   | by Mar 2 | 3 | OK |   | by Apr 3 | 5 | OK |   |   |   |   |   |   |
| D |   |   | by Mar 2 | 3 | OK |   | by Apr 3 | 5 | OK |   |   |   |   |   |   |
| Badges 40112, 40188, 40203, 40260, 40306 and 40347 already hold a current pendant card, so they have no class booked. 40306 runs out in September 2026 and 40188 in November 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P10 is booked for 36 more hours. That is the planning figure, not a forecast: there is no evidence on how long P10 still needs. If P10 is not there by March 27, 40425 starts on March 30 and crew D is complete by April 17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Alarms**

| Alarms at the console |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Log: four cranes, December 1 to 5, 08:00 to 16:00 each day, 40 hours. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Message | Priority now | Count | 71 | 72 | 81 | 82 | Left after the two fixes | Operator has something to do? | New priority | Operator action |
| TK-001 | TAKEOVER REQUEST | High | 62 | 17 | 12 | 12 | 21 | 62 | yes | High | Land any coil on the hook, then take over |
| NW-300 | Link lost | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | High | Clear the floor, call the pendant holder |
| NW-301 | Link watchdog retry | High | 3 | 1 | 1 | 0 | 1 | 3 | no | Log only | None |
| HO-076 | Hoist overspeed check | High | 4 | 2 | 0 | 1 | 1 | 4 | yes | High | Stop, call maintenance |
| HO-079 | Upper limit check failed | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | High | Do not hoist. Call maintenance |
| BR-090 | Brake wear | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | Medium | Call maintenance |
| SW-044 | Load swing above limit | High | 41 | 10 | 16 | 9 | 6 | 41 | yes | High | Slow down |
| AC-030 | Anti-collision stop | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | High | Check other crane |
| LC-114 | Load cell drift | High | 560 | 137 | 146 | 133 | 144 | 0 | no | Log only | None (maintenance reviews weekly) |
| LC-118 | Overload | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | High | Set load down |
| ZS-207 | Zone scanner lens dirty | High | 487 | 144 | 160 | 99 | 84 | 0 | yes | Low | Clean at next access |
| ZS-210 | Person in automatic zone | High | 0 | 0 | 0 | 0 | 0 | 0 | yes | High | Both cranes stopped. Find out who and where |
| DR-118 | Bridge drive temperature | High | 30 | 9 | 5 | 7 | 9 | 30 | yes | Medium | Call maintenance |
| AC-031 | Anti-collision slow zone entered | Medium | 96 | 33 | 15 | 21 | 27 | 96 | no | Log only | None |
| TG-052 | Tong not centered | Medium | 61 | 17 | 13 | 20 | 11 | 61 | yes | Medium | Re-center |
| NW-310 | Video stream degraded | Medium | 48 | 11 | 15 | 8 | 14 | 48 | yes | Medium | Slow down |
| WM-400 | WMS order mismatch | Medium | 26 | 5 | 6 | 7 | 8 | 26 | yes | Medium | Check order |
| PW-022 | Bus voltage low | Medium | 0 | 0 | 0 | 0 | 0 | 0 | yes | Medium | Call maintenance |
| HO-071 | Hoist slow-down zone | Low | 28 | 7 | 7 | 6 | 8 | 28 | no | Log only | None |
| EN-022 | Encoder position re-zeroed | Low | 18 | 5 | 5 | 4 | 4 | 18 | no | Log only | None |
| LT-009 | Bay lighting low | Low | 12 | 3 | 2 | 2 | 5 | 12 | yes | Low | Report |
|   | All |   | 1476 | 401 | 403 | 329 | 343 | 429 |   |   |   |
|   | Hours logged |   | 40 |   |   |   |   |   |   |   |   |
|   | Share from drift and dirty lens |   | 0.7093 |   |   |   |   |   |   |   |   |
|   | Share marked High |   | 0.8042 |   |   |   |   |   |   |   |   |
|   | Alarms per console per hour |   | Now | After the two fixes | Also without log-only | Within the guide? |   |   |   |   |   |
|   | Bay 7, one crane (71) |   | 10.025 | 3 | 1.85 | yes |   |   |   |   |   |
|   | Bay 7, one crane (72) |   | 10.075 | 2.425 | 1.725 | yes |   |   |   |   |   |
|   | Bay 8, both cranes |   | 16.8 | 5.3 | 3.525 | yes |   |   |   |   |   |
|   | All four on one console |   | 36.9 | 10.725 | 7.1 | no |   |   |   |   |   |
| The two fixes: LC-11 from 0.5 to 1.5 percent (does not touch overload protection) and heated scanner covers in the week of February 9. This assumes they clear every drift and dirty-lens alarm; the log after the fixes will tell. |   |   |   |   |   |   |   |   |   |   |   |

… (9 more sheets in the original file: Hourly, Data A Stop, Data B Hand-back, Data C Direction, Data D Watch, Data E Handling, Data F Delay, Data Alarms, Data Moves)
