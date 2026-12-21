# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PST120\_Unit4\_Lesson\_Plan\_2026.docx

[Open the file](output/PST120_Unit4_Lesson_Plan_2026.docx) · Word document, 160 KB

#### Part A. Unit information

| **Course**                                    | PST 120 Powersports Electrical Systems                                                                                                                                                                                                               |
|-----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Unit no. and title**                        | Unit 4, Batteries and Charging Systems                                                                                                                                                                                                               |
| **Cohort and dates**                          | 26-2, July 13 to 16, 2026, Monday to Thursday, 8:00 AM to 12:15 PM (10 students, 5 teams of 2)                                                                                                                                                       |
| **Instructor**                                | Mr. Payne. Mr. Papadakis is the second staff member and second examiner July 14 to 16. On Monday, July 13, Mr. Payne is alone, so no engine is run that day.                                                                                         |
| **Plan written by / date**                    | Mr. Dubois, June 15, 2026                                                                                                                                                                                                                            |
| **Clock hours: theory / lab / total**         | 6 / 10 / 16. In minutes, theory / lab: Mon 95 / 145, Tue 95 / 145, Wed 95 / 145, Thu 75 / 165. Total 360 / 600.                                                                                                                                      |
| **What students already know**                | PST 110: shop safety. Units 1 to 3: electrical fundamentals, multimeter use, reading schematics, switches, relays and lighting. In 2025, voltage drop was introduced in Unit 3 on a headlight circuit. Ask on Monday whether this group has done it. |
| **Unit competencies (numbers from syllabus)** | 4.1 to 4.9 (syllabus 2026.1). New this year: 4.3 lithium iron phosphate (LiFePO4) batteries; 4.8 parasitic draw.                                                                                                                                     |
| **Reading**                                   | Harmon & Tull, 4th ed. For Monday: Ch. 9, pp. 201-234 (set it on Thursday, July 9). For Tuesday: pp. 237-254 and 281-289. For Wednesday: pp. 255-274. For Thursday: review.                                                                          |
| **Unit assessment and weights**               | Written test 40% (Form 4-A, 20 questions, 40 minutes). Practical exam 40%; at least 75 is needed to pass the unit; one retest, outside class time, within one week. Lab sheets 4-1 to 4-7, 20%, marked complete or incomplete and initialed.         |

##### Where to find things

| **Part**                                    | **Page**                                                                                                                                                                                                                |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Test sequence and good readings             | [2](#test-sequence-and-good-readings)                                                                                                                                                                                   |
| Set-up list for Friday, July 10             | [3](#set-up-list-for-friday-july-10-mr.-papadakis)                                                                                                                                                                      |
| Daily plans with teaching notes             | Mon [4](#part-b.-daily-plan-day-1), Tue [6](#part-b.-daily-plan-day-2), Wed [8](#part-b.-daily-plan-day-3), Thu [10](#part-b.-daily-plan-day-4)                                                                         |
| Lab rotations, to post on the wall          | Mon [12](#part-c.-lab-rotation), Tue [13](#part-c.-lab-rotation.-day-2-tuesday-july-14), Wed [13](#day-3-wednesday-july-15), Thu [14](#part-c.-lab-rotation.-day-4-thursday-july-16.-break-1005-to-1020-after-round-2.) |
| Practical exam: student page, scoring sheet | [15](#part-d.-practical-exam), [16](#scoring-sheet)                                                                                                                                                                     |
| Examiner's key (do not give to students)    | [17](#examiners-key)                                                                                                                                                                                                    |

Team names are on page [12](#part-c.-lab-rotation). EM-12 has no space for teaching notes, so they follow each daily plan on their own page.

#### Test sequence and good readings

Teach this order all week, show it in every demonstration, and expect it in the exam. Steps 1 to 4 come first because C1 stays connected and the engine is already running. Step 3 and step 4 are the ones that students skipped in 2025.

(picture: Charging circuit with the six test points numbered in the order of the test sequence)

|     | **Step**                    | **Engine**                                                       | **Meter and leads**                                                | **Good**                                                                   | **If not good**                                                                      |
|-----|-----------------------------|------------------------------------------------------------------|--------------------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| 1   | Battery at rest             | Off, key off                                                     | DC volts, battery posts                                            | AGM 12.6 V or more. LiFePO4 13.2 V or more                                 | Charge and test the battery first. A flat or bad battery spoils every later reading. |
| 2   | Regulated voltage           | Test rpm, headlight on                                           | DC volts, battery posts                                            | Inside the range on the data sheet                                         | Low: go on to step 3. Do not blame the R/R yet. High: R/R or its connections.        |
| 3   | Voltage drop, positive side | Test rpm, headlight on                                           | DC volts. Red on the R/R side of C2, black on battery +            | 0.30 V or less                                                             | Resistance in the charge lead, C2 or the main fuse.                                  |
| 4   | Voltage drop, ground side   | Test rpm, headlight on                                           | DC volts. Red on battery -, black on the R/R ground                | 0.20 V or less                                                             | Resistance in the R/R ground.                                                        |
| 5   | Static stator tests         | Off, C1 unplugged                                                | Ohms, stator side of C1. Three lead pairs, then each lead to frame | Pairs: data sheet range after subtracting the meter leads. To frame: OL    | OL on a pair: open lead or winding. Any low reading to frame: grounded stator.       |
| 6   | AC output, no load          | Data sheet AC rpm, C1 still unplugged                            | AC volts, stator side of C1, three pairs                           | At or above the data sheet figure, lowest pair at least 90% of the highest | Low or zero: stator side fault.                                                      |
| 7   | By elimination              | Step 2 is low and steps 3 to 6 are all good: the R/R has failed. |                                                                    |                                                                            |                                                                                      |

##### Good readings by unit

| **Unit**                 | **R/R type** | **Regulated, rpm**   | **AC minimum, rpm** | **Stator pairs, ohm** | **Draw, wait** | **Charger**            |
|--------------------------|--------------|----------------------|---------------------|-----------------------|----------------|------------------------|
| T1, T2 Ridgeback 450     | Shunt        | 13.9-14.7 V at 5,000 | 48 V at 3,000       | 0.30-0.50             | 2 mA, 1 min    | CH-01 or CH-02         |
| T3, T4 Corvane 800       | Series       | 14.0-14.8 V at 4,000 | 42 V at 3,000       | 0.12-0.22             | 15 mA, 10 min  | CH-01 or CH-02         |
| T5 Halden 600            | Shunt        | Do not run           | Do not run          | 0.20-0.35             | 2 mA, 1 min    | CH-01 or CH-02         |
| T6 Marisco 650 (LiFePO4) | Shunt        | 14.0-14.6 V at 5,000 | 60 V at 4,000       | 0.25-0.45             | 2 mA, 1 min    | CH-04 on LiFePO4 only  |
| T7 Marisco 300           | Shunt        | 13.9-14.7 V at 5,000 | 60 V at 4,000       | 0.50-0.90             | 2 mA, 1 min    | CH-03 only (2.4 A max) |

For all units: positive drop 0.30 V or less, ground drop 0.20 V or less, stator to frame OL. T4 does not run before August. T5 is not run in warm weather. Both are fine for engine-off work. CH-04 (5 A) is too strong for a 14 Ah AGM battery.

#### Set-up list for Friday, July 10 (Mr. Papadakis)

| **Item**        | **What to do**                                                                                                                                                                                                                                                                          | **Done** |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| Walk-through    | With Mr. Payne, if he can come in: run the three demonstrations (pages for Days 1 to 3) once on the real units, and one exam fault from start to finish.                                                                                                                                |          |
| Bench batteries | Set the states of charge in the table below. Let each battery rest at least one hour, read it, and tape the reading underneath.                                                                                                                                                         |          |
| Exhaust drops   | T7 at EX-1 and T3 at EX-2, fueled, hoses ready. They stay there for Tuesday, because you are away on Monday.                                                                                                                                                                            |          |
| Unit batteries  | Charge T1, T2, T3, T6 and T7 with the charger named on page [2](#test-sequence-and-good-readings). There are only four chargers for these and the bench batteries, so start on Thursday evening. T1, T4 and T6 are used on Monday with the engine off.                                  |          |
| Fault boxes     | Check every position that is used. **Then leave every box at 0 over the weekend.** The draw on T1 position 4 (185 mA) would flatten its 14 Ah battery in about three days. Take the spare key out of the office for Mr. Payne.                                                          |          |
| Exam readings   | Do this before T7 goes to EX-1. Run the six exam positions on T1 and T3 and write the full readings in the table in the examiner's key (page [18](#check-table.-fill-in-on-friday-july-10.)).                                                                                           |          |
| Meters          | Label EM-01, EM-02, EM-03, EM-04 and EM-06 for Teams 1 to 5. Check the 10 A fuse in each. Put a tag on EM-05, "volts and ohms only", and keep it with EM-07 for staff. EM-08 is out for repair.                                                                                         |          |
| Trainer boards  | CB-01 and CB-02: run each board, try all six switches, and give Mr. Payne the list of switch faults and normal readings. Keep the list away from students.                                                                                                                              |          |
| Papers          | Take lab sheets 4-1 to 4-7 and Form 4-A from the Unit 4 binder and count them: 10 of each are needed. Copy: data sheets, 5 sets plus page 1 and page 2 for the exam. Form RO-7, 45 copies. Student exam page and scoring sheet, 10 of each, plus 3 for retests. Exam pages locked away. |          |

##### Bench batteries for lab sheet 4-1

| **Tag** | **Type**              | **Set to, at rest**      | **Condition, and what students should find**                                                  |
|---------|-----------------------|--------------------------|-----------------------------------------------------------------------------------------------|
| BB-01   | AGM 14 Ah, 200 CCA    | Full, 12.8 V or more     | Good. Passes the conductance test and the 100 A load test.                                    |
| BB-02   | AGM 14 Ah, 200 CCA    | 50%, 12.3 V              | Good but low. Must be charged.                                                                |
| BB-03   | AGM 14 Ah, 200 CCA    | Full, 12.8 V or more     | Weak: voltage is fine, but only about 95 CCA. Expect it to fail the 100 A load test. Replace. |
| BB-04   | AGM 30 Ah, 385 CCA    | 75% or more, 12.6 V      | Good. Passes the 190 A load test.                                                             |
| BB-05   | AGM 30 Ah, 385 CCA    | As it is, 10.6 V or less | One dead cell. **No load test and no charger.** Replace.                                      |
| BB-06   | AGM 18 Ah, 270 CCA    | 25%, 12.0 V              | Good but low. Must be charged.                                                                |
| BB-07   | LiFePO4 5 Ah, 270 CCA | About 50%, 13.1 V        | Good. Voltage and label only. **No BT-01, BT-02 or LT-01.**                                   |

##### Units and fault boxes by day. Staff only.

| **Day**  | **EX-1**           | **EX-2**           | **Off the drops** | **Fault boxes**                                                                                     |
|----------|--------------------|--------------------|-------------------|-----------------------------------------------------------------------------------------------------|
| Mon 7/13 | T7 parked, not run | T3 parked, not run | T1, T4, T6        | All at 0                                                                                            |
| Tue 7/14 | T7                 | T3                 | T1, T2            | T1 at 4 and T2 at 4, set at 7:45 AM. T3 at 0, then 4 for the demonstration, then 0.                 |
| Wed 7/15 | T2                 | T6                 | T4, T5            | T2 at 0, then 2 for the demonstration, then 0, then 1 at half-round. T6 at 0, then 3 at half-round. |
| Thu 7/16 | T1                 | T3                 | T2                | T2 at 4. T1 and T3: see the examiner's key.                                                         |

A unit is moved after class the day before. Mr. Papadakis has the box key.

#### Part B. Daily plan, Day 1

[TABLE]

| **Time**    | **Min** | **T / L** | **Instructor**                                                                          | **Students**                                                       | **Equipment (tag nos.)** |
|-------------|---------|-----------|-----------------------------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------|
| 8:00-8:10   | 10      | T         | Roll, unit overview, shop rules. Form teams; give out meters and lab sheets.            | Write names on the team list. Check meter and leads.               | EM-01 to EM-04, EM-06    |
| 8:10-8:30   | 20      | T         | Talk: the AGM battery. Notes 1.                                                         | Take notes; find the state of charge table, data sheets p. 6       | BB-01                    |
| 8:30-8:40   | 10      | T         | Run Exercise 1 (notes 2). Go from pair to pair.                                         | In pairs: state of charge, current and charger for three batteries | Data sheets p. 6         |
| 8:40-8:50   | 10      | T         | Talk: lithium is different. Notes 3.                                                    | Handle BB-07 and BB-01; write three differences                    | BB-07, BB-01             |
| 8:50-9:15   | 25      | T         | Draw the circuit on the board one part at a time. Pass the cutaway round. Notes 4.      | Draw each part as it goes up; handle the cutaway                   | CUT-1, whiteboard        |
| 9:15-9:30   |         |           | **BREAK**                                                                               |                                                                    |                          |
| 9:30-9:45   | 15      | T         | Demonstrate one good stator and two bad ones. Notes 5.                                  | One reads the meter; all write the readings and decide good or bad | ST-1, ST-3, ST-4, EM-05  |
| 9:45-10:30  | 45      | L         | Round 1. Stay near the battery bench. Call the meter change at 22 minutes, every round. | See rotation. Partners trade meter and clipboard half way.         | See Part C               |
| 10:30-11:15 | 45      | L         | Round 2. Move ST-1 to ST-4 and BB-01 to BB-05 to the next teams.                        | See rotation                                                       | See Part C               |
| 11:15-12:00 | 45      | L         | Round 3. Return CH-04 to LiFePO4 for Team 3 and check it yourself.                      | See rotation                                                       | See Part C               |
| 12:00-12:10 | 10      | L         | Initial sheets. Check the three AGM chargers. Unplug CH-04 from BB-07.                  | Clean up, return tools, hand in sheets                             | CH-01 to CH-04           |
| 12:10-12:15 | 5       | T         | Exit question: "BB-03 reads 12.8 V. Why is it still a bad battery?"                     | Answer on a slip, hand it in                                       |                          |

| **How learning is checked**      | Exercise 1; exit question; lab sheets 4-1, 4-2, 4-3. **For 4.3:** each student also writes on the back of sheet 4-1 the BB-07 label data, its resting voltage, and two ways that testing or charging it differs from AGM.                    |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reading / homework**           | Ch. 10, pp. 237-254, and Ch. 11, pp. 281-289.                                                                                                                                                                                                |
| **If time runs short or long**   | Short: 4-1 must be finished today because of the overnight charge. 4-2 and 4-3 need only 30 minutes each; an unfinished one can be done on Wednesday at station P. Long: repeat the static test on the stator that the team has not yet had. |
| **Instructor notes after class** |                                                                                                                                                                                                                                              |

##### Teaching notes, Day 1

###### 1. The AGM battery (20 min)

- Six cells of about 2.1 V. The acid is held in glass mat: sealed, no water to add, mounted at any angle. Too high a charge voltage drives out gas that cannot be put back, so use the AGM setting and 14.8 V at most.

- Resting voltage shows state of charge, not condition: 12.8 V full, 12.6 V 75%, 12.3 V 50%, 12.0 V 25%, 11.8 V flat. The battery must rest at least one hour.

- CCA is the current it can give for starting. Two tests find condition: the conductance tester (AGM mode, rated CCA entered) and the carbon-pile load test (half the CCA for 15 seconds, 9.6 V or more, only if the battery is at 75% or more).

- Charge current: 0.3 x Ah at most, unless the label allows more. A 14 Ah battery takes 4.2 A, so a 4 A charger is right.

###### 2. Exercise 1 and answers (10 min). Write the first column on the board.

| **Battery**       | **State of charge** | **Highest current** | **Charger**                       |
|-------------------|---------------------|---------------------|-----------------------------------|
| AGM 14 Ah, 12.3 V | 50%                 | 4.2 A               | CH-01, CH-02 (4 A) or CH-03 (2 A) |
| AGM 8 Ah, 12.0 V  | 25%                 | 2.4 A               | CH-03 only. 4 A is too much.      |
| AGM 30 Ah, 12.6 V | 75%                 | 9 A                 | Any of the four; CH-04 on AGM     |

###### 3. Lithium iron phosphate (10 min)

- Let them lift BB-07 (5 Ah) and BB-01 (14 Ah). BB-07 has more CCA (270 against 200) with about a third of the capacity.

- Four rules: LiFePO4 charger setting, 14.6 V at most. Never desulfate or equalize. No conductance test here, because BT-01 and BT-02 have no lithium mode, and no carbon pile. Charge current from the label: 5 A for T6 and BB-07.

- Voltage hardly moves from 25% to 100% (13.0 to 13.3 V), so it is only a rough guide. A protection board inside can switch the battery off: 0 V at the posts may mean "protected", not "dead".

###### 4. Drawing the circuit (25 min). Order on the board:

- Battery, with + and -. Then the loads and key switch. "What fills the battery again?"

- Flywheel magnets turning round three windings. Pass CUT-1. Three windings make three AC waves. More rpm gives more volts, and nothing on the engine can turn the magnets down.

- C1, then the R/R. The rectifier (diodes) turns AC into DC. The regulator limits the voltage to about 14 to 14.8 V. Shunt and series types come tomorrow.

- C2, the charge lead, the main fuse, battery +. Last, the ground from the R/R to battery -. "Current has to come home. If either road is bad, the battery goes hungry." Keep the drawing on the board all week.

###### 5. Stator demonstration (15 min)

- Short the meter leads together first and write down the reading, for example 0.2 ohm. Subtract it every time. Two groups condemned good stators last year because they did not.

- ST-1: each pair about 0.4 ohm after subtracting; each lead to core OL. Good. ST-3: one winding open; expect OL on the pairs that use it. Bad. ST-4: low ohms from lead to core. Bad, even if the pairs look normal.

- Many meters read only in steps of 0.1 ohm, so one digit does not condemn a stator. Look for OL, for a short to core, and for three pairs that match.

###### 6. What the teams should find in the lab

- 4-1: the results are in the table on page [3](#set-up-list-for-friday-july-10-mr.-papadakis). BB-05 is never load-tested or charged. Wait five minutes between load tests on the same battery.

- 4-1 chargers: Team 1 CH-01 to BB-02. Team 2 CH-02 to BB-06. Team 5 CH-03 to BB-03. Team 4 CH-04 on AGM to BB-04, when Team 5 has finished with it. Team 3 CH-04 on LiFePO4 to BB-07. The three AGM chargers stay on overnight, as in 2025. BB-07 is charged only while you are in the room.

- 4-2 connectors: T1, C1 behind the left side panel, grey. T4, C1 above the left rear wheel, black; battery under the passenger seat. T6, C1 under the tank, left side, grey.

#### Part B. Daily plan, Day 2

[TABLE]

| **Time**    | **Min** | **T / L** | **Instructor**                                                                                                            | **Students**                                                          | **Equipment (tag nos.)** |
|-------------|---------|-----------|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|--------------------------|
| 8:00-8:10   | 10      | T         | Review: students redraw the circuit from memory; go over the exit slips.                                                  | Redraw the circuit, check with partner                                | Whiteboard               |
| 8:10-8:30   | 20      | T         | Talk: shunt and series regulators. Notes 1.                                                                               | Mark on the drawing where the extra current goes in each type         | Data sheets pp. 1-5      |
| 8:30-8:50   | 20      | T         | Teach test steps 1 to 6 from page [2](#test-sequence-and-good-readings) (10 min). Then the target card, notes 2 (10 min). | In pairs: copy the target readings for T7 and T3 from the data sheets | Data sheets pp. 2 and 5  |
| 8:50-9:05   | 15      | T         | Demonstrate on T7, engine running. Mr. Papadakis at the controls. Notes 3.                                                | Call out each target; two students read the meters                    | T7, EX-1, EM-07, IT-01   |
| 9:05-9:20   |         |           | **BREAK. T3: key off now and out, so that the display is asleep at 9:35.**                                                |                                                                       |                          |
| 9:20-9:35   | 15      | T         | Talk: parasitic draw. Notes 4.                                                                                            | Work out how many days each battery lasts                             | Whiteboard               |
| 9:35-9:45   | 10      | T         | Demonstrate on T3 with the clamp. Mr. Papadakis at the fault box. Notes 4.                                                | Read the clamp; say which fuse to pull next                           | T3, LC-01                |
| 9:45-9:50   | 5       | T         | Battery results at the bench.                                                                                             | Read the battery your team charged; compare with Monday               | BB-02, 03, 04, 06, 07    |
| 9:50-10:35  | 45      | L         | Round 1. Mr. Payne stands at T7, Mr. Papadakis at T3. T3 box back at 0 first.                                             | See rotation. Trade meter and clipboard half way.                     | See Part C               |
| 10:35-11:20 | 45      | L         | Round 2. Same places.                                                                                                     | See rotation                                                          | See Part C               |
| 11:20-12:05 | 45      | L         | Round 3. Mr. Papadakis at T7. Mr. Payne helps at T1, T2 and the boards.                                                   | See rotation                                                          | See Part C               |
| 12:05-12:15 | 10      | L         | Initial the lab sheets. Ask each team for its AC readings.                                                                | Clean up, hand in sheets                                              |                          |

| **How learning is checked**      | Target card; readings on lab sheets 4-4 and 4-6. Each student must say aloud, with the engine off, where the leads go for AC output.                                            |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reading / homework**           | Ch. 10, pp. 255-274.                                                                                                                                                            |
| **If time runs short or long**   | Short: drop station P first. 4-4 can be finished in the free running place, Round 3 at EX-2, today or Wednesday. Long: a team that had T7 repeats 4-4 on T3 (series regulator). |
| **Instructor notes after class** |                                                                                                                                                                                 |

##### Teaching notes, Day 2

###### 1. Shunt and series (20 min)

- The magnets always give full output for the rpm. The battery does not always need it. The regulator must deal with the rest.

- **Shunt:** when the battery has enough, it connects the stator leads together. The extra current goes round through the stator and the R/R and becomes heat. The stator works hard all the time. Hot fins are normal. T1, T2, T5, T6, T7.

- **Series:** when the battery has enough, it opens the circuit. The stator carries only what is needed and runs cooler. T3 and T4.

- They can look the same. Tell them apart by the data sheet or the part number, and never swap one type for the other without the maker's approval.

- Ask: "Headlight off, 5,000 rpm, full battery. Which stator runs hotter?" (Shunt.)

###### 2. Target card (10 of the 20 min). Answers:

| **Unit**       | **Regulated voltage**                | **AC output, C1 unplugged** | **Tachometer** |
|----------------|--------------------------------------|-----------------------------|----------------|
| T7 Marisco 300 | 13.9-14.7 V, 5,000 rpm, headlight on | 60 VAC or more, 4,000 rpm   | Dash and IT-01 |
| T3 Corvane 800 | 14.0-14.8 V, 4,000 rpm, headlight on | 42 VAC or more, 3,000 rpm   | IT-02          |

###### 3. Running demonstration on T7 (15 min)

- Battery at rest: 12.6 V or more. Hose on. Clip on IT-01 and compare it with the dash tachometer. Students need IT-01 on T1 in the exam.

- Meter on DC volts at the battery posts. Start. Read at idle, then at 5,000 rpm with the headlight on: 13.9 to 14.7 V. Return to idle and stop.

- Engine off. Unplug C1. Meter on AC volts, leads on the first pair at the stator side. Start, 4,000 rpm, read, stop. Repeat for the other two pairs. All 60 V or more. Lowest divided by highest must be 0.90 or more.

- Keep each run with C1 unplugged under one minute. The battery is not being charged, and this one is only 8 Ah. Reconnect C1.

- In the round, check T7 before each team: if it rests below 12.4 V, stop and charge it with CH-03.

###### 4. Parasitic draw (15 + 10 min)

- Small current that flows with the key off. A clock or a computer memory needs a little; a stuck relay or a bad accessory takes too much. Limit: 2 mA on most units, 15 mA on the Corvane after its display sleeps.

- Days to flat = Ah x 1000 / mA / 24. With 185 mA, a 14 Ah battery is flat in about 3 days. With 2 mA, about 290 days.

- Method: zero the clamp, put it round the battery negative cable with nothing else in the jaws, key off and in a pocket, wait, read. Then pull one fuse at a time. When the reading falls, that circuit has the fault.

- T3: asleep at box position 0, 15 mA or less. At position 4, about 210 mA. Pull fuses until it falls. Turn the key on for one second: the display wakes and the ten minutes start again. **Box back to 0 before Round 1.**

- No meter in series today. Two fuses were blown in 2025 when someone turned the key on. If sheet 4-6 asks for a series reading, it is done only with a staff member at that unit: key out, 10 A jack, and a JL-1 jumper across the gap until the unit is asleep. EM-05 cannot be used; its 10 A jack is dead.

###### 5. What the teams should find in the lab

- Battery results: BB-02 and BB-06 at 12.8 V or more. BB-04 a little higher than Monday. BB-03 at 12.8 V but still about 95 CCA: charging does not cure it. BB-07 about 13.3 V.

- 4-4: T7 and T3 as on the target card. 4-6: T1 about 185 mA, T2 about 140 mA, both 2 mA or less when the right fuse is out.

- Station P (trainer board, no faults): find each part, run the board, and write down normal DC and AC readings. They need these tomorrow for sheet 4-7.

- **After class, Mr. Papadakis:** all boxes to 0. T2 to EX-1 and T6 to EX-2. Charge BB-01 with CH-01 and BB-04 with CH-02; they are the spare batteries for the exam.

#### Part B. Daily plan, Day 3

[TABLE]

| **Time**    | **Min** | **T / L** | **Instructor**                                                                                           | **Students**                                                     | **Equipment (tag nos.)**                                   |
|-------------|---------|-----------|----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------|
| 8:00-8:10   | 10      | T         | Review: "Battery 13.2 V at 5,000 rpm. Name three things that could be wrong."                            | Write three answers, then compare                                | Whiteboard                                                 |
| 8:10-8:35   | 25      | T         | Talk: voltage drop. Notes 1. Stop after 10 minutes for the drawing task.                                 | Mark on their own drawing where red and black go for each side   | Circuit figure, page [2](#test-sequence-and-good-readings) |
| 8:35-8:50   | 15      | T         | Demonstrate on T2: good, then with a bad ground. Notes 2. Mr. Papadakis at the fault box.                | Write both sets of readings; add up the voltages                 | T2, EX-1, EM-07, IT-01, BP-1                               |
| 8:50-9:05   | 15      | T         | Talk: the full sequence, steps 1 to 7, and the repair order. Notes 3.                                    | Write the seven steps in order from memory, then check           | Page [2](#test-sequence-and-good-readings), RO-7           |
| 9:05-9:20   |         |           | **BREAK**                                                                                                |                                                                  |                                                            |
| 9:20-9:45   | 25      | T         | Case cards. Give one case at a time, then ask for the proof. Notes 4.                                    | In pairs: find the fault in four cases; write an RO-7 for Case 1 | RO-7, data sheets                                          |
| 9:45-9:50   | 5       | T         | Tell them how tomorrow works, using the student exam page. Say nothing about the faults.                 | Ask questions                                                    | Student exam page                                          |
| 9:50-10:35  | 45      | L         | Round 1. Mr. Payne stands at T2, Mr. Papadakis at T6. Switch in the fault at half-round, engine stopped. | 4-5, 4-7 or P, see rotation. Trade meter and clipboard half way. | See Part C                                                 |
| 10:35-11:20 | 45      | L         | Round 2. Same places. Boxes back to 0 first.                                                             | See rotation                                                     | See Part C                                                 |
| 11:20-12:05 | 45      | L         | Round 3. Mr. Papadakis at T2. Mr. Payne at the trainer boards.                                           | See rotation                                                     | See Part C                                                 |
| 12:05-12:15 | 10      | L         | Initial the lab sheets. List every open sheet by name for tomorrow.                                      | Clean up, hand in sheets                                         |                                                            |

| **How learning is checked**      | Case cards; RO-7 for Case 1; lab sheets 4-5 and 4-7. **Before a student leaves today, he or she must show you, engine off, where the leads go for both voltage drop tests.**                                                          |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reading / homework**           | Review pp. 201-289 and all lab sheets for the written test.                                                                                                                                                                           |
| **If time runs short or long**   | Short: cut Case 3 and Case 4, and drop station P. **Never cut 4-5.** The free running place is Round 3, EX-2 (T6). 4-4 and 4-5 cannot be done tomorrow, because the exam uses both drops. Long: a second fault on the trainer boards. |
| **Instructor notes after class** |                                                                                                                                                                                                                                       |

##### Teaching notes, Day 3

###### 1. Voltage drop (25 min)

- "A wire should be a wide road. Voltage drop is the toll." A good charge lead costs almost nothing. Corrosion or a loose pin costs a volt or more, but only when current flows. So we test with the engine at test rpm and the headlight on. An ohmmeter can miss it.

- Positive side: red on the R/R side of C2, black on the battery + post. 0.30 V or less. Ground side: red on the battery - post, black on the R/R ground. 0.20 V or less. A minus sign only means that the leads are reversed.

- Touch the battery post itself, not the cable clamp. That way a bad clamp is included in the test.

- Last year three students failed the practical because they saw low voltage and wrote "bad regulator" with no voltage drop test.

###### 2. Demonstration on T2 (15 min). Readings to expect:

| **Box** | **Battery** | **Positive side** | **Ground side** | **What to say**                                                                                                  |
|---------|-------------|-------------------|-----------------|------------------------------------------------------------------------------------------------------------------|
| 0       | 13.9-14.7 V | 0.30 V or less    | 0.20 V or less  | Everything is good.                                                                                              |

… (the rest is in the original file)
