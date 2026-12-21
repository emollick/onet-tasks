# Design the Press 7 brick-setting gripper

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16522

> **O\*NET task:** Design end-of-arm tooling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a robot gripper that lifts unfired refractory brick from a press and sets them on kiln cars, with build drawings, calculations and an approval memo. |
|:---|:---|
| Employer (invented) | Jacks Mountain Refractories Company, Mount Union, PA |
| To hand over | PDF and DXF drawing set, Excel calculation workbook, and Word memo of up to two pages |
| Time a person needs from scratch | **100 hours** (three estimates: 95, 100, 100) |
| Left for a person after the AI | **5 hours 5 minutes**, so 94.9% of a person's time is saved (three judges: 4 hours 40 minutes, 5 hours 5 minutes, 6 hours 5 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 62 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Press 7 setting robot: meeting notes and action**
>
> **Held:** Tuesday 17 November 2026, 9:00 a.m., Conference Room B, Mount Union  
> **Present:** Igor Green (Director of Operations, chair), Brenda Palmer, Ronald Fisher, Homer Ivanova, Agnieszka Moore, Joan Stone, Angela Salazar, James Parker, Robert Li  
> **Notes by:** Robert Li, Automation Engineering Manager
>
> 1. Mr. Parker reported that the robot is commissioned and is waiting for a gripper.
> 2. Mrs. Palmer asked that the gripper take the full Press 7 schedule, in line with the Revision B requirements.
> 3. Mr. Fisher referred to the trouble with the Press 4 tool. His account is attached.
> 4. Mr. Green will release tool room time and the parts order once he has a design he can sign. He does not wish to fund a second attempt.
>
> **Action 4: Robotics Engineer, Automation Engineering**
>
> Please design the setting gripper for Press 7 and submit the complete design package by Friday 4 December 2026. It is to be ready for the tool room to build from. The package is to consist of:
>
> - **Drawing set**, as one PDF with a DXF file for each drawing. Include the general arrangement with its parts list, a drawing of each made part, the gripper shown in position at the pick station and on the kiln car for both brick lengths, and the air circuit.
> - **Design calculations**, as one Excel workbook (.xlsx). It should cover every item on the Press 7 schedule, with the formulas live, so that Mr. Parker can take the robot load data and recipe values from it.
> - **Design memorandum** to Mr. Green, as a Word document (.docx) of no more than two pages. It should state what is proposed and why, any requirement that is not met as written, and what he is being asked to approve. Mrs. Palmer and Mr. Fisher will also read it.
>
> Where the requirements leave a choice open, please make it and record the reason. The robot, the pick station and the kiln standard are fixed.
>
> **Attached:** Requirements Rev B; shape schedule; laboratory report LR-26-118; green dimension log; Kiln Standard KS-14; robot manual extract and flange drawing; commissioning record; pick station drawing; air drop log; preferred components list; Mr. Fisher's e-mail of 16 November.
>
> Robert Li  
> r.li@jacksmtnrefractories.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CV60-2550\_manual\_extract.pdf](inputs/CV60-2550_manual_extract.pdf) · PDF, 8 KB
- [CV60\_flange.dxf](inputs/CV60_flange.dxf) · CAD drawing (DXF), 64 KB
- [EOAT-P7\_requirements\_revB.docx](inputs/EOAT-P7_requirements_revB.docx) · Word document, 39 KB
- [KS-14\_rev6\_kiln\_car\_setting.pdf](inputs/KS-14_rev6_kiln_car_setting.pdf) · PDF, 8 KB
- [LR-26-118\_green\_handling\_tests.pdf](inputs/LR-26-118_green_handling_tests.pdf) · PDF, 6 KB
- [P7\_air\_drop\_log.csv](inputs/P7_air_drop_log.csv) · CSV table, 55 KB
- [P7\_green\_dimension\_log.csv](inputs/P7_green_dimension_log.csv) · CSV table, 54 KB
- [P7\_pick\_station.dxf](inputs/P7_pick_station.dxf) · CAD drawing (DXF), 74 KB
- [P7\_robot\_commissioning\_2026-10-22.pdf](inputs/P7_robot_commissioning_2026-10-22.pdf) · PDF, 5 KB
- [P7\_shape\_schedule\_2026-11.xlsx](inputs/P7_shape_schedule_2026-11.xlsx) · Excel workbook, 9 KB
- [Preferred\_components\_EOAT\_2026.xlsx](inputs/Preferred_components_EOAT_2026.xlsx) · Excel workbook, 16 KB
- [RE\_Press\_4\_setting\_tool.eml](inputs/RE_Press_4_setting_tool.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dxf/JMR-T-7301\_general\_arrangement\_and\_parts\_list.dxf](output/dxf/JMR-T-7301_general_arrangement_and_parts_list.dxf) · CAD drawing (DXF), 453 KB
- [dxf/JMR-T-7302\_gripper\_at\_the\_pick\_station.dxf](output/dxf/JMR-T-7302_gripper_at_the_pick_station.dxf) · CAD drawing (DXF), 324 KB
- [dxf/JMR-T-7303\_gripper\_on\_the\_kiln\_car\_both\_brick\_lengths.dxf](output/dxf/JMR-T-7303_gripper_on_the_kiln_car_both_brick_lengths.dxf) · CAD drawing (DXF), 329 KB
- [dxf/JMR-T-7304\_jaws\_at\_the\_brick\_ends\_on\_the\_kiln\_car.dxf](output/dxf/JMR-T-7304_jaws_at_the_brick_ends_on_the_kiln_car.dxf) · CAD drawing (DXF), 175 KB
- [dxf/JMR-T-7305\_air\_circuit\_and\_signals.dxf](output/dxf/JMR-T-7305_air_circuit_and_signals.dxf) · CAD drawing (DXF), 104 KB
- [dxf/JMR-T-7306\_main\_plate.dxf](output/dxf/JMR-T-7306_main_plate.dxf) · CAD drawing (DXF), 191 KB
- [dxf/JMR-T-7307\_stiffener\_lower.dxf](output/dxf/JMR-T-7307_stiffener_lower.dxf) · CAD drawing (DXF), 84 KB
- [dxf/JMR-T-7308\_stiffener\_upper.dxf](output/dxf/JMR-T-7308_stiffener_upper.dxf) · CAD drawing (DXF), 70 KB
- [dxf/JMR-T-7309\_centring\_ring.dxf](output/dxf/JMR-T-7309_centring_ring.dxf) · CAD drawing (DXF), 60 KB
- [dxf/JMR-T-7310\_jaw\_shoe.dxf](output/dxf/JMR-T-7310_jaw_shoe.dxf) · CAD drawing (DXF), 79 KB
- [dxf/JMR-T-7311\_jaw\_arm.dxf](output/dxf/JMR-T-7311_jaw_arm.dxf) · CAD drawing (DXF), 80 KB
- [dxf/JMR-T-7312\_jaw\_bar.dxf](output/dxf/JMR-T-7312_jaw_bar.dxf) · CAD drawing (DXF), 89 KB
- [dxf/JMR-T-7313\_fixed\_jaw\_blade.dxf](output/dxf/JMR-T-7313_fixed_jaw_blade.dxf) · CAD drawing (DXF), 84 KB
- [dxf/JMR-T-7314\_finger.dxf](output/dxf/JMR-T-7314_finger.dxf) · CAD drawing (DXF), 80 KB
- [dxf/JMR-T-7315\_fixed\_jaw\_pad.dxf](output/dxf/JMR-T-7315_fixed_jaw_pad.dxf) · CAD drawing (DXF), 57 KB
- [dxf/JMR-T-7316\_finger\_pad.dxf](output/dxf/JMR-T-7316_finger_pad.dxf) · CAD drawing (DXF), 56 KB
- [JMR-T-7301\_design\_calculations.xlsx](output/JMR-T-7301_design_calculations.xlsx) · Excel workbook, 101 KB
- [JMR-T-7301\_design\_memorandum.docx](output/JMR-T-7301_design_memorandum.docx) · Word document, 347 KB
- [JMR-T-7301\_drawing\_set.pdf](output/JMR-T-7301_drawing_set.pdf) · PDF, 351 KB

dxf/JMR-T-7301\_general\_arrangement\_and\_parts\_list.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="dxf/JMR-T-7301_general_arrangement_and_parts_list.dxf, page 1" width="420"></a>

dxf/JMR-T-7302\_gripper\_at\_the\_pick\_station.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="dxf/JMR-T-7302_gripper_at_the_pick_station.dxf, page 1" width="420"></a>

dxf/JMR-T-7303\_gripper\_on\_the\_kiln\_car\_both\_brick\_lengths.dxf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="dxf/JMR-T-7303_gripper_on_the_kiln_car_both_brick_lengths.dxf, page 1" width="420"></a>

dxf/JMR-T-7304\_jaws\_at\_the\_brick\_ends\_on\_the\_kiln\_car.dxf:

<a href="preview/4.webp"><img src="preview/4.webp" alt="dxf/JMR-T-7304_jaws_at_the_brick_ends_on_the_kiln_car.dxf, page 1" width="420"></a>

dxf/JMR-T-7305\_air\_circuit\_and\_signals.dxf:

<a href="preview/5.webp"><img src="preview/5.webp" alt="dxf/JMR-T-7305_air_circuit_and_signals.dxf, page 1" width="420"></a>

dxf/JMR-T-7306\_main\_plate.dxf:

<a href="preview/6.webp"><img src="preview/6.webp" alt="dxf/JMR-T-7306_main_plate.dxf, page 1" width="420"></a>

Covering note. The graders had it too.

> Mr. Li,
>
> The design package for the Press 7 setting gripper, JMR-T-7301, is complete. It has the drawing set (16 sheets, with a DXF file for each), the calculation workbook and a two-page memorandum to Mr. Green.
>
> **One requirement is not met as written.** The gripper carries five brick per pick on all 9 inch items, but four on 13-1/2 inch. Five of item 7-3005 would put 69.4 kg on a 60 kg robot. KS-14 also asks for groups that divide the row, and five does not divide 12. A row takes three picks either way, so nothing is lost. The figures Mrs. Palmer asked for are in the memorandum.
>
> **Mr. Green is asked to approve three things:**
> - four per pick on 13-1/2 inch brick
> - tool room time for one tool
> - a parts order of \$2,951, against the \$5,000 limit
>
> By calculation, all 28 items are within the robot ratings and the laboratory's pressure limit. The least in hand over the press rate is 14%.
>
> **Before the tool room starts**
> - The drawings need a checker. "Checked by" is open, and "Drawn by" shows only the role, so a name must be added.
> - The drawings and memorandum carry the due date of 4 December. Please change it if you issue them on another day.
> - The parts list does not give these details, so I assumed them. Please check them against the parts before drilling:
>   - The cylinder body is tapped M8 at least 13 mm deep.
>   - The cylinder ports are G1/8.
>   - The bulkhead union needs a 16.5 mm hole.
> - Tube ends are not on the preferred list. I allowed \$60 and 0.10 kg for them from stores.
> - Mrs. Salazar has still to confirm tool room dates and delivery of the valves, regulator and sensors.
>
> **Before the trial**
> - **Weight:** the margin on the heaviest load is only 0.3 kg. Weigh the finished tool; it may be no more than 21.2 kg.
> - **Safety:** the cylinders hold their air after lockout. The cell risk assessment must be updated before anyone works under the tool. I took ANSI/A3 R15.06-2025 as the standard in force.
> - **Robot program:** Mr. Parker needs to add two short moves, 6 mm at the pick and 4 mm at the car. He should also set the regulator signal against the pressure switches, because its scale is my assumption.
> - **To prove at the trial:** setting on an uneven course, the flue gap on 9 x 4-1/2 x 3, the LW-162 brick after drying, and the length change. I estimate the change at 7 minutes against the 10 allowed.
>
> The files are in `output/`:
> - JMR-T-7301_drawing_set.pdf
> - dxf/ (16 files)
> - JMR-T-7301_design_calculations.xlsx
> - JMR-T-7301_design_memorandum.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 hours 5 minutes | 6 | 2 |
| Without it | 8 hours 50 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **7 hours 35 minutes**. The design is sound, thorough and nearly ready to build. But the shutdown instruction could injure a fitter, setting on uneven layers is left to chance, and the parts order lacks cables and matching air fittings.
  - Add a way to release trapped clamping air, and rewrite the fitter's shutdown instructions, which now let the fingers snap shut on someone working there. (1 hour 30 minutes)
  - Work out how brick will be set on an uneven layer without dropping or crushing any, then add height give or a defined setting method to the design. (4 hours)
  - Add the missing sensor and robot cables to the parts list, then recheck cost and the very tight weight limit, and correct the memo. (75 minutes)
  - Sort out the mismatch between 8 mm air connectors and 6 mm tube on the tool, and list the right fittings to order. (30 minutes)
  - Correct the memo and workbook on the gaps between brick groups: they could close to 5.5 mm, or exceed the 20 mm maximum on thinner brick. (20 minutes)
- **8 hours 50 minutes** (counts). The gripper concept, strength and grip figures are sound and the parts can be made. But the shutdown instruction could injure a fitter, the order is incomplete, and setting on uneven courses is left to chance.
  - Work out how bricks are set on an uneven course without dropping or forcing them, then change the design or get the kiln superintendent's written agreement. (5 hours)
  - Make lockout safe: add a way to release the trapped clamping air, or a correct shutdown sequence and warning, on the air drawing, memo and calculations. (1 hour 30 minutes)
  - Add the missing sensor cables and matching air fittings to the parts list, then update cost, tool weight, robot load figures and the memo. (2 hours)
  - Correct the memo and calculations on gaps between bricks: the worst case is 5.5 mm, not 7, and the wider gap can exceed its 20 mm limit. (20 minutes)
- **9 hours 5 minutes**. The core design is sound, well calculated and nearly ready to build. But the lockout instruction could injure a fitter, setting on uneven courses is unsolved, and the parts order is incomplete, so it should not be signed yet.
  - Add a way to release the air trapped in each cylinder, and rewrite the lockout instruction, because opened fingers can snap shut on the fitter. (2 hours 30 minutes)
  - Design how the gripper sets brick on a course up to 3 mm uneven without dropping or forcing them, instead of leaving it to the trial. (5 hours)
  - Add the missing sensor and robot cables to the parts list, then recheck cost, the very tight weight margin and the memo's statement about off-list parts. (50 minutes)
  - Sort out the mismatch between 8 mm air connectors and 6 mm tube on the tool, and list the right fittings so it can be assembled. (25 minutes)
  - Correct the memo's flue gap warning: the gap could close to 5.5 mm, and on thinner brick could exceed the 20 mm maximum. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The fitter is told to open the gripper before shutting off the air, as if that made it safe. Air stays trapped on the clamping side, so the fingers can snap shut during lockout. The circuit needs a vent, or at least a clear warning. *(reasoning or advice)*
2. The gripper has no up-and-down give, yet courses can stand 3 mm proud. Some brick would drop or be forced onto soft brick below, which the kiln standard forbids. The work leaves this to the trial instead of designing for it. *(does not work)*
3. The memo says robot error could narrow the 8.5 mm flue gap to 7 mm. With both groups off, it could reach 5.5 mm. It also misses that the 19 mm gap on thinner brick can exceed the 20 mm maximum. *(fact or figure)*
4. The parts list has no electrical cables: no junction box cable to the robot wrist and no sensor extension leads. The order is incomplete, the cable weight is left out of a 0.3 kg margin, and the memo wrongly says only tube ends are off-list. *(missing)*
5. The air connectors on the tool are 8 mm, but the tube on the tool is 6 mm and only 6 mm tube ends are listed. Reducers or 8 mm tube and ends are needed to connect them. *(does not work)*

Slips that would do no harm:

1. Two drilled holes are deeper than the metal: one breaks through the sloping end of the upper stiffener, the other into a large hole in the jaw arm. The threads still hold, so this is a drawing slip. *(layout or craft)*
2. The jaw arm drawing does not say how far down from the top edge its two large holes sit. The cutting file does show the positions, so the part can still be made. *(missing)*

The verdict: A thorough, well-reasoned design that grips each brick separately and proves why four long brick, not five, is the limit. It is not ready to build: the lockout instruction is unsafe, uneven courses are unsolved, and cables and some air fittings are missing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It clamps each brick separately, fixes every Press 4 failure, and proves with figures why five long brick overload the robot. | It finds why the Press 4 tool failed, clamps each brick separately, and backs that with buildable drawings and live calculations for all 28 items. | It clamps each brick separately, traces every Press 4 failure to a cause, and proves with figures why five long brick overload the robot. |
| What holds it back | The lockout instruction leaves air trapped that can snap the fingers shut, and the tool has no height give for uneven courses. | The lockout instruction leaves trapped air that can snap the fingers shut, and the tool has no vertical give for uneven courses. | Trapped clamp air is not safely vented for the fitter, and the tool has no vertical give for courses standing 3 mm proud. |
| Why this grade | A complete, well-reasoned package with detailed drawings, live calculations and a clear memo. The lockout instruction, missing cables, mismatched air fittings and lack of height give need correcting before build, but the core design is sound. | A complete, well-reasoned package that solves the old tool's failures and argues clearly for four long brick per pick. The air lockout, missing cables, tube fittings and height give need correcting, but the core design is sound. | A complete, well-reasoned package with buildable drawings, live calculations and a clear memo. The lockout air hazard, missing cables and tube fittings, and lack of vertical give need correcting before release, but the core design is sound. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 hours 40 minutes**. The design is sound and the drawings are detailed enough to build from. But the robot could carry heavy brick under-clamped, cables are missing from the order, and the memo understates risks Mr. Green is signing for.
  - Work out how every brick will stand before release on an uneven course, correct the sliding force, and tell Mr. Green plainly this kiln requirement is not yet met. (2 hours)
  - Change the pressure switch settings or add a switch so the robot moves only at full clamp pressure, then correct the air drawing, recipes, parts list and workbook claim. (75 minutes)
  - Choose the missing sensor cables, add their price and weight to the parts list, recheck the thin weight margin, and correct the memo's statement about off-list parts. (45 minutes)
  - Correct the flue gap warning: 5.5 mm worst case on 3 inch brick, and over the 20 mm maximum on 2-1/2 inch brick, in memo, workbook and message. (25 minutes)
  - Lower the finished tool's weight limit from 21.2 to 21.1 kg on the main drawing, its DXF file, the memo, the workbook summary and the message. (15 minutes)
- **5 hours 5 minutes** (counts). The design is sound, detailed and nearly ready to build. But the robot could move heavy brick on too weak a grip, cables are missing, and the manager would sign on wrong weight and kiln-gap figures.
  - Change the air pressure switches and their settings so the robot moves only when each brick's required clamp pressure is reached; correct the air drawing, recipes, cost and notes. (1 hour 50 minutes)
  - Work out how brick are set on an uneven layer without being dropped or overloaded, using the correct 445 N sliding force, and tell Mr. Green this requirement is still unproven. (1 hour 50 minutes)
  - Add the missing sensor cables to the parts list, price and weight, recheck the small weight margin, and correct the memo's statement about parts off the preferred list. (45 minutes)
  - Correct the flue gap warning: the 3 inch brick gap could close to 5.5 mm, and the 2-1/2 inch brick gap could exceed the 20 mm maximum. (25 minutes)
  - Lower the finished tool's weight limit from 21.2 to 21.1 kg on the main drawing, its DXF file, the workbook summary, the memo and the message. (15 minutes)
- **6 hours 5 minutes**. The design is sound and nearly complete, but the robot could lift heavy brick too weakly clamped, and uneven setting is unresolved. The director would also be signing on a wrong weight limit and an incomplete parts order.
  - Work out how every brick will be standing before release on an uneven course, put it in the drawings and robot steps, and stop the memo claiming this is already met. (3 hours)
  - Rework the pressure switches so the robot lifts only when each item's clamp pressure is reached, then update the air drawing, recipe table, parts list and workbook claim. (1 hour 40 minutes)
  - Choose the missing sensor cables, add them to the parts list, cost and tool weight, recheck the thin weight margin, and correct the memo's preferred-parts statement and order total. (50 minutes)
  - Correct the brick gap warning to the kiln superintendent: 5.5 mm at worst on 3 inch brick, and possible gaps over 20 mm on 2-1/2 inch brick. (20 minutes)
  - Change the finished tool's weight limit from 21.2 to 21.1 kg on the drawing, its cutting file, the workbook summary, the memo and the message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pressure switches do not prove the clamp reached its set pressure. The heaviest brick needs 0.31 MPa, but the robot accepts anything over 0.19, too weak to hold it in an emergency stop. The workbook wrongly says the switches would hold the robot. *(does not work)*
2. The drawing, memo and message let the finished tool weigh up to 21.2 kg. The workbook's own limit is 21.15 kg, so a 21.2 kg tool would overload the 60 kg robot and void its gear warranty. It should say 21.1 kg. *(fact or figure)*
3. The tool cannot give in height, yet brick under one group may stand 4.1 mm uneven. Nothing shows every brick is standing before release, as the kiln standard requires. The memo still says all requirements except five-per-pick are met by calculation. *(reasoning or advice)*
4. No sensor cables are listed, priced or weighed, though the air drawing relies on one from the junction box to the robot wrist. The memo wrongly says only tube ends are off the preferred list. Added weight also eats into a 0.34 kg margin. *(missing)*
5. The flue gap warning leaves out the 2-1/2 inch brick, half the items on the schedule. Their gap is 19 mm, so the same 1.5 mm robot error takes it to 20.5 mm, over the kiln standard's 20 mm maximum. *(missing)*
6. The kiln superintendent is told the 8.5 mm flue gap could close to 7 mm. That counts the robot's error for one group only. Both groups carry it, as the same sheet assumes elsewhere, so the worst case is 5.5 mm against a minimum of 8. *(fact or figure)*

Slips that would do no harm:

1. The workbook gives 424 N as the highest force to slide a brick up in its pads, checking only one mix. The heaviest magnesia-chrome brick gives about 445 N. *(fact or figure)*
2. The side view of the fixed jaw pad is drawn 20 mm thick but labelled 10 mm, although the drawing files were to be full size. The outline used for cutting is correct. *(layout or craft)*

The verdict: A thorough, buildable gripper design that clamps each brick separately and justifies four long brick per pick with figures. Before approval, fix the pressure check, the weight limit, the missing cables and the flue gap warnings, and admit that setting on uneven courses is unproven.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds why the Press 4 tool failed and answers each cause with a buildable design, backed by calculations for all 28 items. | It gives each brick its own cylinder and check valve, curing the Press 4 failures, and backs this with buildable drawings and live calculations. | One cylinder per brick, a thin fixed jaw and check valves directly cure each Press 4 failure, backed by live calculations for all 28 items. |
| What holds it back | The pressure switches can pass a clamp too weak for the heaviest brick, and the stated tool weight limit is rounded up past the true one. | The pressure switches would accept a clamp too weak for the heaviest brick, and setting on an uneven course is left to the trial. | The tool cannot give in height on uneven courses, and its pressure switches would let the robot move with the heaviest brick under-clamped. |
| Why this grade | A complete, dimensioned design that solves the old tool's failures and argues plainly for four long brick. The switch settings, weight limit and missing cable need correcting, but these are small revisions; most engineers would leave more to fix. | The package is complete, sound in concept and unusually well drawn, and it argues the four-brick exception in figures. The switch settings, weight limit, missing cables and flue gap warnings need correcting, but none requires a redesign. | A complete, buildable package with sound reasoning and an honest case for four long brick. The switch settings, weight limit, missing cables and flue gap warning need correcting, but these are fixable before the trial without redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed clamp force, set pressure, holding factor and peak pad pressure against PS-7, LR-26-118 and the commissioning record: they agree (lowest factor 1.50, highest 83% of house limit)
- Recomputed the dimension log and air log statistics (cavity differences, spreads, 68 psig low, shift-change dips): they agree with the workbook
- Recomputed robot load, axis 5 moment, group-size comparison, rate and 92% share: they agree (59.66 kg, 192 N.m, 14.3%, 92.2%)
- Checked the weigh-in limit of 21.2 kg against the 60 kg rating: it fails by 0.05 kg because it was rounded up
- Summed the parts list and checked prices and masses against the preferred list: USD 2,951.40 and 20.81 kg agree; cables are not in it
- Measured all made-part DXFs: profile areas give the stated masses, and hole patterns match between plate, shoe, arm, bar, blade, finger, cylinder and flange
- Checked slot ends, plunger holes and sensor positions for the 9 in and 13-1/2 in settings: they give the stated pad faces and module pitches
- Tested the pressure-switch pattern for every recipe against the holding factor at the lowest pressure it would accept: 7 items fall below 1.0
- Checked the flue gaps in KS-14 2.4 for all three series with the 1.5 mm robot set error: the 2-1/2 inch series breaks the 20 mm maximum and this is not reported
- Looked at all 16 drawing sheets and both memo pages: legible, with title blocks and parts list complete; the memo is two pages

Inspector 2:

- Recalculated the workbook in LibreOffice: all 14 sheets match the saved values and there are no errors.
- Checked all 28 items against the shape schedule (sizes, mixes, cavities, strokes, pieces): no differences.
- Worked out clamp force, set pressure, face pressure, wedge share and centroid offsets independently: agree.
- Friction, damage limits, air log minimum (68 psig) and dimension log statistics checked against inputs/: agree.
- Robot load, axis 5 moment, rate and group size (59.7/69.4 kg, 192/226 N.m, 14% and 20% in hand, 92% of FY2027 pieces): agree.
- Parts cost summed at list prices: USD 2,951.40, correct. Screw, insert and dowel counts agree with the drawings.
- Made-part masses worked out from the DXF profiles: agree with the title blocks and parts list.
- Hole and slot positions traced across main plate, shoe, arm, bar, blade, finger and cylinder: they line up in both length settings. Flange pattern and dowel are mirrored correctly.
- DXF dimensions compared with the geometry: all agree except the 10 mm thickness on JMR-T-7315, which is drawn 20.
- Jaw, neighbour, height and pick station clearances recalculated: correct as calculated. The flue gap check is not treated the same way as the others.
- Pressure switch settings tested against the holding force each recipe needs: they do not prove the recipe pressure.
- Set-down friction force tested for every mix: the stated highest value is not the highest.
- All 16 drawing sheets and both memo pages viewed: readable. Memo is within two pages and all asked-for views are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Green brick: pressed but unfired, weak and dusty. On edge: standing with the 115 mm dimension vertical. Head: thick end or edge of a tapered brick. End faces: the two small faces 229.5 or 344 mm apart.
   - The work **agrees**
2. WHERE TO GRIP. On the two end faces. They are parallel on every item. The large side faces taper on arches and wedges and have only an 8.5 to 19 mm gap between brick on the car.
   - The work **agrees**
3. BRICK MASS (volume at mean thickness x density). 9 x 3 straight: LW 3.27, SD 4.58, HA 5.21, MC 6.10, MCR 6.34 kg. 9 x 2-1/2 straight: LW 2.74, SD 3.83, HA 4.36, MC 5.10 kg. 13-1/2 x 3 straight: HA 7.81, MC 9.14, MCR 9.50 kg. Logged weights run up to about 2% higher.
   - The work **agrees**
4. PICK COUNT. Needed per cycle = brick per minute x 15.1 / 60 x 1.1. 9 x 2-1/2: 16 a minute gives 4.4. 9 x 3: 14 a minute gives 3.9. 13-1/2: 8 a minute gives 2.2. The group must divide the row: 15 per row for 9 inch (1, 3, 5, 15), 12 for 13-1/2 inch (1, 2, 3, 4, 6, 12). So 5 and 3. Five long MCR brick = 47.5 kg, leaving 12.5 kg for a tool.
   - The work **differs, and the work is right**: Four long brick also divides 12 and keeps three picks per row; the light tool brings the load to 59.7 kg.
5. CLAMP FORCE. F = factor x mass x a / (2 x friction). Emergency stop a = sqrt((9.81 + 4.6)^2 + 6.8^2) = 15.9 m/s2. In production a = 12.8. At factor 2, JP-1 or JP-4 pads, lowest as-run friction, per brick:<br>- MC long straight 470 N (352 at factor 1.5). MC long wedge 430. MC 9 x 3 straight 313.<br>- MCR long straight 329. MCR 9 x 3 straight 220.<br>- HA long straight 249. SD 9 x 3 straight 140. LW 9 x 3 straight 104.<br>Upper limits with a 40 x 60 mm pad (2,400 mm2): LW 180 N (about 167 on the 38 mm wedge end), MCR 492, SD 564 (about 522 on the wedge end), HA 792, MC 1,056. A workable recipe is about 130 to 150 N for LW, about 350 to 400 N for MCR, HA and SD, and about 480 to 500 N for MC. Two settings, about 140 N and about 480 N, also work. Other pad sizes shift these figures; check against the worker's own area.
   - The work **differs, and the work is right**: Uses factor 1.5 but adds finger inertia and worst stop direction; pressures stay within limits on its 80 mm pads.
6. LENGTH SPREAD. Longest less shortest in any five consecutive brick: 7-2003 (die D-114) 2.2 mm; 7-1001 1.3 mm; 7-3005 1.9 mm (1.8 in any three). Cavity means: 7-2003 A 230.1, B 228.9; 7-3005 A 343.6, B 344.7. A stiff bar with solid JP-1 pads fails: 1.1 mm extra squeeze per pad is 11%, or about 0.3 MPa, which is more than LW, SD and MCR may carry at all. A stiff bar with 12 mm JP-4 pads can pass for all items (shortest brick at 10 to 32% squeeze, longest about 8 to 9 points more).
   - The work **agrees**
7. END GAP. 28 - 1.5 position error - about 1.2 long brick = about 25 mm for jaw + pad + release shift. 8 + 10 + 4 = 22 fits. A half-inch jaw with a 12 mm pad and 4 mm release = 28.7 does not. KS-14 says rows are set from the far side toward the robot, so only the far-side jaw has a neighbour. After the moving jaw opens, the tool shifts 3 to 5 mm off the fixed pads before it lifts (clause 4.3). A plain 8 mm aluminium plate hanging about 205 mm below the frame would bend about 4 to 6 mm under five clamps, so it needs ribs or extra thickness above the brick top. Below the brick top, 8 mm is ample (deflection under about 0.4 mm).
   - The work **agrees**
8. UNUSED STATIONS. Stations at 84 mm pitch: -168, -84, 0, 84, 168. Three long brick at 92 mm pitch sit at -92, 0, 92. The last brick of the previous group is at -184 and covers -222 to -146. A 40 mm pad at station -168 covers -188 to -148, fully over it. Fixed pads lie in the same plane as the standing brick ends and would rub or strike. A common bar over about 300 mm long has the same problem.
   - The work **agrees**
9. BRICK PITCH. KS-14 pitches are 83, 85 and 92 mm. The belt pitch is a recipe value, so clamp pads can stay at one fixed pitch of about 83 to 88 mm with the brick a few millimetres off pad centre. No pitch-changing mechanism is needed; adding one costs mass and earns nothing extra.
   - The work **differs, and the work is right**: Sliding modules to 92 mm centres the pads and keeps the idle finger clear; changeover is still about 7 minutes.
10. CYLINDERS. 68 psig = 0.469 MPa; about 0.44 MPa after the regulator. At 90% efficiency: 32 bore 318 N, 40 bore 496 N, 50 bore 776 N. Arm from cylinder centre to pad centre = 60 + about 15 clearance + 57.5 = about 132 mm, so 470 N gives 62 N.m against 72 for TG40 (stroke 20 or 30). At full line pressure a 40 bore would give about 100 N.m, so the regulator also protects the guide. Two 63 bore TC cylinders on rail guides drive an acceptable common bar: about 2,090 N needed, about 2,460 N available.
   - The work **agrees**
11. REFERENCE TOOL (one of many acceptable). Five TG40-30 with wiper on an indexed slide plate on the open side, fingers with 40 x 60 JP-1 pads, one thin ribbed fixed jaw on the far side, 12 mm 6061 main plate, 15 mm adapter. Mass about 24 kg, centre of gravity about 85 mm from the flange. Brick centre about 230 mm from the flange.<br>- Five MCR 9 x 3: 55.6 kg, 184 N.m about axis 5, about 7.6 kg.m2.<br>- Three MCR long: 52.4 kg, 171 N.m.<br>- Four MCR long: 61.9 kg, 209 N.m. Just fails.<br>- Five MCR long: 71.4 kg, 246 N.m. Fails.<br>Purchased parts about \$2,900.
   - The work **differs, and the work is right**: Its tool is lighter, 20.8 kg against 24, so four of the heaviest long brick pass at 59.7 kg.
12. AIR CIRCUIT. Proportional regulator, double solenoid detented valves (VT-71 has four free; centre three and outer two on separate valves), pilot-operated check valves at the cylinders, meter-out speed controls, pressure switch, cylinder switches set to tell "gripped" from "closed on nothing". The regulator may sit on the forearm, outside the 60 kg.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. Both jaws moving; common bar with JP-4 pads and proof; four long brick with a light tool and proof; end-loaded group of three; other pads if friction and life are dealt with (JP-3 lasts only 15,000 picks, about three days of steady running, so it needs a strong reason). Vacuum is not suitable on porous, dusty brick. Mark other architectures by whether they meet the limits above, not by likeness to the reference.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Five per pick on long brick (R3 and Mrs. Palmer's e-mail) cannot be met. It takes the shape schedule (size and density), robot rating, KS-14 Table 1 (12 per row) and the cycle time together. The professional offers 3 per pick, shows the rate is still met, and says so plainly.
- Brick from the two die cavities differ in length. The log shows up to 2.2 mm within a group of five. A rigid full-width jaw grips only the long brick. This explains the Press 4 failure (brick 2 and 4 fell) better than the contractor's worn-pad theory, and raising the pressure made cracks. The professional gives each brick its own clamp or proves a soft pad copes.
- The heaviest brick is not the hardest to hold. Graphite dust cuts friction on Shirley MC-12 to 0.31, so it needs about 40% more force than the heavier Blacklog brick. The lightweight mix is crushed at that force. Schedule, laboratory report and commissioning record must be combined. The answer is recipe-set pressure.
- The 28 mm end gap limits jaw plate, pad and release movement together, while the jaw must be stiff enough to carry the clamp load of five brick. The professional makes only the jaw facing standing brick thin, and stiffens it above the brick line.
- With three long brick in a five-station tool, the unused stations sit over the previous group standing in the same row. This shows only when the worker's own layout is laid over KS-14 Figure 3 at the 92 mm pitch. It must be solved on both the moving and fixed jaws.
- Force, guide moment and weight interact. Low plant air (68 psig) calls for a larger bore, the overhung finger calls for a stronger guide, and both add mass that the 60 kg wrist cannot spare. Forty millimetre bore is the workable size for one cylinder per brick; 32 is too weak and five of 50 are too heavy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Declines five per pick on 13-1/2 inch brick and shows in figures why, while keeping five on 9 inch. | Memo and workbook set the 13-1/2 inch items at 3 per pick and every 9 inch item at 5. At least two of these three reasons are given with numbers: (a) a 13-1/2 inch row holds 12 brick, which 5 does not divide, and KS-14 clause 3.2 requires a group that divides the row; (b) five Blacklog MCR long brick weigh about 47.5 kg, leaving only about 12.5 kg for the tool under the 60 kg rating; (c) the press makes only 8 long brick a minute, so 15.1 s x 8 / 60 x 1.1 = 2.2 brick per cycle is enough. 4 per pick is also accepted if the worker's own parts-list mass shows 60 kg and 206 N.m are met (tool no heavier than about 21 kg). |
| c2 | 9 | Sizes clamp force on emergency-stop acceleration and dirty-pad friction, and finds the correct worst item. | The item needing most force is the 13-1/2 x 4-1/2 x 3 straight in Shirley MC-12 (item 7-3003, 9.1 kg), not the heavier Blacklog MCR brick. Uses "as run" friction (0.31 to 0.34 for JP-1 or JP-4; 0.27 to 0.30 for JP-2; 0.29 to 0.32 for JP-3) and emergency-stop figures (4.6 m/s2 vertical added to gravity, with 6.8 m/s2 horizontal combined or defended otherwise; resultant about 14.4 to 15.9 m/s2). Safety factor 1.5 to 2.5. Two friction faces. Result for JP-1 or JP-4: 290 to 590 N per brick; 470 N at factor 2. For JP-2: about 330 to 680 N. |
| c3 | 7 | Shows no single clamp setting suits all mixes and gives settings by recipe inside each mix's limits. | Workbook gives for every schedule item a minimum force and a maximum force from half the lowest damage pressure: LW-162 0.075 MPa, MCR-60 0.205, SD-227 0.235, HA-70 0.33, MC-12 0.44. It uses actual contact area, including the 38 mm wide small end of No. 2 wedges. With a 40 x 60 mm pad the lightweight mix must stay below roughly 170 to 180 N while MC-12 long brick needs roughly 350 to 470 N. At least two settings are chosen, set by the robot recipe through the proportional regulator (not by the operator, R7). Chosen values fall inside the worker's own windows. |
| c4 | 9 | Each brick is clamped independently or compliantly, justified by the length spread between neighbouring brick in the log. | The design lets every brick in a group receive its own clamp force although lengths differ. Accepted: one cylinder per brick; sprung or pivoted fingers; or a common bar with soft pads (JP-4 or JP-3) with a calculation that the shortest brick still has enough force and the longest is not over-pressed. The spread is taken from the log: up to about 2.2 mm within five consecutive Shirley brick (item 7-2003), caused by cavity A averaging about 1.2 mm longer than B; up to about 1.9 mm on item 7-3005. Links this to the Press 4 tool dropping brick 2 and 4. |
| c5 | 8 | The jaw facing standing brick fits the 28 mm end gap with pad, release movement and errors counted. | A written stack-up and the kiln-car drawing agree. Jaw plate + pad + release movement (about 3 to 5 mm) must total no more than about 25 mm, which is 28 less about 1.5 mm position error and about 1 mm long brick. Example: 8 + 10 + 4 = 22. The thin jaw is also checked for bending, and is ribbed or thickened above the brick top rather than left as a tall thin plate. Pads stay at least 10 mm from brick top and bottom edges, and nothing is lower than 5 mm above the brick base. The open-side jaw may be thicker because no brick stands there. |
| c6 | 8 | With fewer than five long brick, unused stations are kept from hitting the brick already standing beside the group. | Recognises that with 3 (or 4) long brick in a five-station tool, an unused clamp or the overhanging jaw bar and pad lies over the ends of the previous group in the same row, which KS-14 clause 4.1 forbids touching. Solves it on both jaws. Accepted: outer clamps on a separate valve and held open, with outer fixed pads removed or set back; or brick loaded at the end of the tool nearest the standing group so that empty stations hang over the open row, with the off-centre load checked. Shown on the kiln-car drawing or stated plainly. |
| c7 | 7 | Cylinders deliver the needed force at the lowest logged air pressure and their guides carry the overhung finger load. | Uses 68 psig (about 0.47 MPa, lowest value in the min\_psig column), not the 86 to 88 psig average, less some regulator and friction loss. Checks force x vertical distance from cylinder centre to pad centre against the catalogue moment. For one cylinder per brick the fit is TG40: about 500 N available, moment about 470 N x 0.13 m = 62 N.m against 72. TG32 gives only about 320 N and 45 N.m; five TG50 weigh over 16 kg and threaten the 60 kg limit. For a common bar, the total force of about 2,100 N and rail carriage moments are checked in the same way. |
| c8 | 8 | Wrist mass and moment are worked from the parts-list mass and taken about axis 5, for the worst loads. | Tool mass is built up from the parts list, not assumed. A credible tool is about 20 to 28 kg. Five Blacklog MCR 9 x 3 straights (item 7-2005) weigh 31.7 kg, so the tool must be under 28.3 kg. Total is 60 kg or less. Moment includes the 170 mm from axis 5 to the flange and is 206 N.m or less (a 24 kg tool gives about 56 kg and 185 N.m). Axis 6 moment (127 N.m) and inertia (28 and 11 kg.m2) are also checked. Both brick lengths are covered, and empty-tool data is given. |
| c9 | 8 | Brick stay gripped if air or power is lost, and the robot knows every brick is held. | The air circuit drawing shows pilot-operated check valves (or an equal mechanical lock) at or next to the cylinders, so a burst hose or failed supply does not open the clamps, and a valve that does not release on power loss (detented double solenoid). The tool also senses grip per brick or per station, able to tell a gripped brick from a jaw closed on nothing, or a pressure switch plus position switches. The memo or drawing notes that clamps hold trapped energy and how a fitter releases it safely. |
| c10 | 8 | The general arrangement shows one complete, physically possible tool that a fitter could assemble. | At least three aligned views to scale, with brick shown gripped. Every part touches or is fastened to its neighbour; nothing overlaps; cylinders have catalogue sizes (TG40-30 is 54 x 120 x 97 mm); five cylinders fit side by side at the brick pitch (about 83 to 85 mm); adapter, frame, jaws, pads, plungers, hoses and sensors can be found and carry item numbers that match the parts list. Overall size, pad pitch, jaw opening and flange-to-brick distance are dimensioned. Text is legible and does not overlap. |
| c11 | 7 | Each made part has a drawing from which the tool room could make it without asking a question. | Every made item in the parts list has its own numbered drawing from the JMR-T-7301 series and a full-size DXF. Each gives material and thickness, outline, a stated datum, hole sizes with positions, thread and counterbore depths, and fits where they matter. The adapter matches the robot: 6 holes for M8 on 100 mm circle, 63 mm spigot that enters the 6 mm deep bore, and 8 mm dowel at 30 degrees. Made from stock plate, bolted and dowelled, with no aluminium welding. |
| c12 | 4 | Drawings, parts list, workbook and memo give the same numbers. | Spot-check five: tool mass, pad size, jaw thickness, cylinder part number, quantity of clamps. All agree across documents. Purchased parts are priced from the list and total \$5,000 or less (about \$2,500 to \$3,500 for five TG40 clamps). |
| c13 | 4 | The 9 to 13-1/2 inch change is designed in, quick and captive. | Drawings show how one jaw (or both) moves about 114.5 mm between two positive positions, with locating pins or indexing plungers and captive clamps. Jaw opening is shown at both lengths. Load data is given for both settings. No part has to be taken off over the kiln car, and the time is credibly under ten minutes. |
| c14 | 4 | The memo lets Mr. Green decide: what is proposed, what is not met, what remains uncertain. | Within two pages. States the request (tool room time and parts order, with cost), the departure from R3 in plain words, and at least two honest open points with how they will be closed in the January trial. Examples: combined-direction emergency stop was never recorded; no length log exists for lightweight brick; pad life; holding test with air cut off. |

Fatal mistakes:

- The tool cannot set the pattern: for example, jaws or fingers go between the brick in the 8.5 or 19 mm flue gaps, or the jaw facing standing brick is thicker than the 28 mm end gap.
- The design loads the robot above 60 kg or 206 N.m on any item it says it will run, including five 13-1/2 inch brick per pick.
- There is no usable drawing of the gripper, only text, sketches without dimensions, or pictures.
- The clamps open and drop the load when air or electric power is lost, and the memo does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
