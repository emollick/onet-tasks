# Design control software for an anodizing robot

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16528

> **O\*NET task:** Design software to control robotic systems for applications, such as military defense or manufacturing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the software that runs a robot on an anodizing line, including its repeating move cycle, its stop and recovery behavior, and a replay of a real stoppage. |
|:---|:---|
| Employer (invented) | Kestner-Voss Industrial Systems, Watertown, NY |
| To hand over | Word software design description and Excel design workbook |
| Time a person needs from scratch | **80 hours** (three estimates: 76, 80, 88) |
| Left for a person after the AI | **4 hours 50 minutes**, so 94% of a person's time is saved (three judges: 3 hours 35 minutes, 4 hours 50 minutes, 5 hours 25 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 50 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Olivia Banks, Plant Engineering, Jefferson Air Brake Company, Watertown, NY  
> **To:** Dakota Spencer, Robotics Software, Kestner-Voss Industrial Systems <dspencer@kestnervoss.com>  
> **Cc:** Gary Kelley <gkelley@kestnervoss.com>  
> **Date:** Monday, July 13, 2026  
> **Subject:** Line 4 robot: control software design
>
> Dakota,
>
> PO is through. I need the design for the software that replaces the interim sequence on the Line 4 anodize robot. Kwame Ramirez's PLC group will code straight from it, so it has to stand on its own. Assume nobody gets to ring you.
>
> Two files by Friday, July 24.
>
> **1. Software design description (Word).** How the robot gets dispatched, the modes and states, the handshakes with the robot and rectifiers, interlocks, what happens on every kind of stop, loss of comms and loss of power, how it recovers, and what sits in the safety program and what sits in the standard one. Answer our spec clause by clause. Where you do something different from what we wrote, say what and why.
>
> **2. Design workbook (Excel).**
> - One full repeating cycle at the rate and mix in the spec, every robot move, with start time, from, to and drip. Show each tank's time against its process sheet limits.
> - State and transition table, and the interlock and stop response table.
> - The June 19 stop, replayed with your software running the line. Take the robot and racks as the log has them at 14:20:10 and the reset at 14:24:40. Rack by rack: what moves, in what order, at what time, where it goes, and what we would have lost.
>
> The robot, tanks, rectifiers and guarding are in and paid for. If you need something changed there, tell me on page one, because it goes to a different budget.
>
> Vincent Ward owns the process sheet and Tammy Lee signs for safety. Both will read this, and neither is shy. Put the decisions you need from us in a short list at the front.
>
> Attached: our spec, process sheet, I/O list, cell layout, robot and rectifier interface notes, robot move times, the June 19 log and the NCR.
>
> Olivia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [JAB-URS-0417\_RevC\_Line4\_robot\_control.docx](inputs/JAB-URS-0417_RevC_Line4_robot_control.docx) · Word document, 39 KB
- [L4-201\_RevB\_cell\_layout.pdf](inputs/L4-201_RevB_cell_layout.pdf) · PDF, 31 KB
- [L4-IO-001\_Rev4\_IO\_list.xlsx](inputs/L4-IO-001_Rev4_IO_list.xlsx) · Excel workbook, 12 KB
- [L4\_event\_log\_2026-06-19.csv](inputs/L4_event_log_2026-06-19.csv) · CSV table, 17 KB
- [L4\_robot\_move\_times\_r3.csv](inputs/L4_robot_move_times_r3.csv) · CSV table, 7 KB
- [NCR-26-0233\_Line4\_stop\_19-Jun.docx](inputs/NCR-26-0233_Line4_stop_19-Jun.docx) · Word document, 37 KB
- [PS-4410\_RevH\_anodize\_process\_sheet.xlsx](inputs/PS-4410_RevH_anodize_process_sheet.xlsx) · Excel workbook, 13 KB
- [RX-210\_PLC\_interface\_Line4.pdf](inputs/RX-210_PLC_interface_Line4.pdf) · PDF, 5 KB
- [Rectifier\_control\_interface\_DVR-series.pdf](inputs/Rectifier_control_interface_DVR-series.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L4\_Control\_Design\_Workbook\_RevA.xlsx](output/L4_Control_Design_Workbook_RevA.xlsx) · Excel workbook, 239 KB
- [L4\_Software\_Design\_Description\_RevA.docx](output/L4_Software_Design_Description_RevA.docx) · Word document, 680 KB

L4\_Software\_Design\_Description\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="L4_Software_Design_Description_RevA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="L4_Software_Design_Description_RevA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olivia,
>
> The design description (Word) and the design workbook (Excel) are done, both Rev A for review. I tested the dispatch rules only in a desk simulation built from your move times and process sheet, not on a PLC.
>
> **Two changes to installed equipment (page one)**
> 1. **Gripper valve:** the jaws open whenever their 24 V supply drops. An E-stop, a power cut or a PLC stop with a rack in the jaws drops the rack. **The interim program has the same fault today.** The April E-stop test was done with the robot empty, so it did not show. Keep people clear of a loaded robot, and don't run the new software with racks until the valve is changed.
> 2. **Reset button at the load opening:** there isn't one.
>
> Please also measure the distance from each light curtain to the robot. It is not dimensioned on the drawing and looks short. If it is, that becomes a third change.
>
> **Main results**
> - **Rate:** 105.0 racks a day at two VB to one PB, with every PS-4410 limit held. The two hard-coat cells cap the line at about 105.5 a day.
> - **Gate visits:** none lost a rack in the simulation, but each costs about 10 minutes of production at the best moments, and up to a full cycle at others. Six a day at the best moments takes about four racks off the 105.
> - **19 June:** we would have lost \$6,240 instead of \$9,180. VB-2211 passed its etch scrap limit 65 seconds into the stop, so nothing could save it. The other five racks are saved if START comes within 15 seconds of the robot being ready.
> - **E-stops:** with both hard cells running, an E-stop always costs one VB rack, because the two rectifiers share a feeder.
>
> **Where I did not follow your spec**
> - **30 s drip over every tank:** it breaks Vincent's limits at etch and deoxidize, and holds the line to 103.7 racks a day.
> - **Tank timers that hold during a stop:** the clocks keep running, because the bath keeps working.
> - **Self-restart, booth reset for E-stops and the gate bypass:** none is included. Reset takes two presses, one on each side of the dryer.
>
> **What I need from you**
> - The seven decisions on page one, each with what I assumed meanwhile.
> - The electrical assessment, ESA-0412. Leaving the rectifiers on during a stop depends on it, and I have not seen it.
> - The rectifier current setpoints or rack areas, which were not in what you sent.
>
> Before Kwame's group starts, we owe them the robot's job number for moving empty, and confirmation that the recovery moves are in the robot program.
>
> Files are in output/:
> - L4_Software_Design_Description_RevA.docx
> - L4_Control_Design_Workbook_RevA.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 35 minutes**. The timetable, stop replay and safety reasoning are strong. But programmers must code straight from it without calling anyone, and several sequences would hang, block gate entry or pass a badly coated rack as good.
  - Complete the coating-tank state table: add what happens when a power unit ramps itself down, when air, agitation or level is lost, and on an emergency stop during ramp-up. (75 minutes)
  - Rewrite the planned gate entry steps so the safety program applies the stop, waits, then unlocks, and add the missing unlock step for when a stop is already latched. (40 minutes)
  - Stop treating an open zero-current relay as proof of current; add a check for a dead power unit so uncoated racks are not credited with coating time. (25 minutes)
  - Add a separate job sequence for moving the robot empty, with its own completion test, so these moves do not end in a fault. (25 minutes)
  - Add the missing line mode rows showing how a gate request button and the manual key switch move the line into those modes. (15 minutes)
  - State which interlocks apply to each kind of job, and include the bath temperature interlock in the check before a rack is sent. (15 minutes)
  - Add a restart rule for a stop that catches the robot at a rack with its jaws still open and empty. (10 minutes)
  - Correct the claim that a rack waiting in a tank during a robot network failure is safe; state the etch tank exception in the clause answer too. (10 minutes)
- **4 hours 50 minutes** (counts). The timetable, June 19 replay and safety warnings are sound and usable. But programmers must code straight from this without asking questions, and several sequences are missing or cannot work as written, risking bad racks or a hung line.
  - Complete the coating-tank state table: add what happens when a rectifier ramps itself down, hood air, agitation or level is lost, or an emergency stop hits during start-up. (1 hour 30 minutes)
  - Rewrite the planned gate entry sequence so the safety program applies the stop itself, then unlocks, and add an unlock step for when a stop is already latched. (50 minutes)
  - Stop treating the open zero-current relay as proof of current; add another check so a rack in a dead rectifier is not credited with coating time. (35 minutes)
  - Give empty robot moves their own start, checks and completion in the job sequence, and fill in their missing job number from the robot program. (35 minutes)
  - Replace the rule that interlocks 1 to 14 must all be true with a list of which apply to each job type, including the bath temperature one. (30 minutes)
  - Add the missing line mode rows: how a gate request button starts entry preparation, and how the key switch puts the line in manual mode. (20 minutes)
  - Correct the claim that a rack waiting during a robot network failure is safe; state the etch tank exception and qualify the 'Yes' to the no-damage clause. (20 minutes)
  - Add a restart rule for a stop that catches the robot at a rack with its jaws still open and empty. (10 minutes)
- **5 hours 25 minutes**. The timetable, June 19 replay and safety reasoning are solid. But programmers must code straight from it without asking questions, and several step tables have gaps that would hang the line, block gate entry or pass badly coated racks.
  - Complete the coating-tank step table: add what happens when current ramps down by itself, when air, agitation or level is lost, and when an emergency stop hits during ramp-up. (1 hour 30 minutes)
  - Rewrite the planned gate entry so the safety program first stops the robot, then unlocks the gate, and add an unlock step for when a stop is already on. (60 minutes)
  - Stop treating an open zero-current relay as proof of current. Define how coating time is credited when the rectifier's network link or control power is lost. (40 minutes)
  - Add a separate start, finish and fault path for sending the robot somewhere empty, and fill in the missing job number from the robot program. (45 minutes)
  - Replace the blanket rule that interlocks 1 to 14 must all be true with a list of which apply to each type of job, including bath temperature. (35 minutes)
  - Add the missing line mode rows showing how a gate request button and the manual key switch take the line into those modes. (25 minutes)
  - Add a restart rule for a stop that catches the robot at a rack with its jaws still open and empty. (15 minutes)
  - Correct the claim that a rack waiting in a tank during a robot network failure is safe; state that a valve body rack in etch can be scrapped. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The anodize cell state table, called complete, has no path for a rectifier that ramps itself down, for lost hood air, agitation or level, or for an E-stop during ramp-up. Coded as written, a part-coated rack could pass as finished or the cell could hang. *(missing)*
2. Planned gate entry cannot work as specified. The unlock step starts from 'no stop on' yet needs a stop already on for 1.5 s, and nothing in the safety program applies that stop. There is also no unlock step while a stop is latched. *(does not work)*
3. The design treats an open zero-current relay as proof that current is flowing. The rectifier manual says it also opens when the unit loses control power, so the software could credit coating time to a rack getting no current. *(fact or figure)*
4. The robot is sent ahead or parked with empty moves, but the job sequence only accepts jobs that pick up and set down a rack. An empty move has no way to complete and would end in a job fault. *(does not work)*
5. If the robot network fails, the design says a waiting rack is in a tank, 'which is safe', and answers the no-damage clause 'Yes'. A valve body rack in etch is scrap after 1:45, so the exception should have been stated. *(reasoning or advice)*
6. The line mode table, described as complete, never shows how the line enters 'entry prepare' or manual T1 mode. Rows are needed for the gate request button and the key switch. *(missing)*
7. A stop while the robot is engaging a rack but the jaws are still open and empty matches none of the restart rows. The job would hang with no defined recovery. *(missing)*

Slips that would do no harm:

1. The check before each job says interlocks 1 to 14 must all be true, which is impossible because some exclude each other. It also omits interlock 18, on bath temperature. It should say which interlocks apply to each job. *(wording)*
2. The 20 s hard-cell drip is called the longest that still makes 105 racks a day. By the workbook's own sums, about 22 to 23 s would also do it. *(fact or figure)*
3. The document says the robot works 59 % of the time. That leaves out empty travel between jobs; counting it, the robot is busy about 69 % of the cycle. *(fact or figure)*

The verdict: The timetable, drip limits, June 19 replay and safety choices are sound and check out against the source files. The state tables the programmers must code from have gaps, notably in anodize faults, gate entry and empty robot moves, and need fixing before coding starts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds that the gripper drops its rack on any E-stop, and proves a 105-rack cycle and the June 19 recovery move by move. | It proves a 105-rack cycle within every process limit and catches that an E-stop drops a held rack, saying so on page one. | It finds that an E-stop drops a loaded rack, proves a 105-a-day timetable, and replays June 19 move by move with sound priorities. |
| What holds it back | State tables called complete miss several paths, including gate unlocking, rectifier self-ramp-down and empty robot moves, so the PLC programmers would have to come back with questions. | State tables called complete have gaps in gate entry, empty moves and rectifier ramp-down that programmers coding straight from them would hit. | The state tables called complete have holes, notably planned gate entry and rectifier self-ramp-down, so the PLC group cannot code every path without asking. |
| Why this grade | It answers every request, catches a serious existing hazard, refuses unsafe requirements with reasons, and backs its figures. The gaps in the state logic are real but fixable in review; most professionals would leave more. | It delivers everything asked, with a checked timetable, a convincing replay of the June stop and sound refusals of unsafe requests. The state tables need fixes before coding, but most professionals would leave more and bigger holes. | It solves the hard parts most engineers would miss: the dropped-rack hazard, a workable schedule and refusing unsafe requests. Several state-table gaps need fixing before coding, but they are review-stage corrections, and the stop table covers some of them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 34-move cycle from the r3 move times: no robot clash, every drip and time-out-of-solution limit met, 2,468 s = 105.02 racks/day. Correct.
- Checked the tank times and the one-rack-per-station gaps as listed: 31 of 31 inside PS-4410. Correct. The slot table matches the cycle sheet.
- Recalculated the 30 s drip case: 52.6 s out of solution against the 35 s and 45 s limits, 2,500 s cycle, 103.7/day. Correct.
- Checked the June 19 starting state, limits and costs against the log, the NCR and PS-4410: 14:21:15 etch scrap, 14:25:54 Hard A limit, 14:26:44.4 deox scrap, \$9,180 against \$6,240. Correct.
- Checked all 28 replay moves for travel time and robot overlap: no errors. The section D alternatives I re-timed by hand (rows 57, 58 and 60) also agree.
- Coded the section 4.3 planner and ran June 19 at widths 12, 20, 30 and 40: first jobs 1112, 911, 605 and only VB-2211 lost. At 15 s late nothing more is lost; at 16 s VB-2208 is lost. This matches the claims.
- Checked the gripper supply, the missing load reset button, the stale JOB\_DONE, the frozen gateway values, the FDR-7 ramp conflict and the hardwired zero current relay against the I/O list and interface notes: all handled correctly.
- Scaled drawing L4-201: about 0.88 m from opening to station, so the stated 0.9 m is right.
- Walked the States sheet row by row against the Stops sheet and SDD sections 4, 6, 9, 10, 11 and 12: found missing and unreachable transitions.
- Viewed the five SDD figures, the cycle chart and SDD pages 1 and 2: legible and consistent with the tables.
- Did not re-run the stop-cost and gate-visit simulations; no code was supplied for them.

Inspector 2:

- Rebuilt the 34-move cycle from the r3 move-time file: no robot clash, no tank holds two racks, every tank time, drip and out-of-solution time is inside PS-4410. 2,468 s gives 105.02 racks a day.
- Compared the workbook Move data and Limits sheets with the robot CSV and PS-4410: all match.
- Recalculated the drip table, drag-out savings (31 % and 45 %) and the 103.7 a day figure at 30 s drip: correct.
- Checked the 19 June start state and limits against the event log, the NCR and the overrun table: correct. \$9,180 falls to \$6,240.
- Coded the section 4.3 planner and ran it from the 19 June state at widths 12, 20 and 40: first jobs are 1112, 911, 605, only VB-2211 is lost, and START can be 15 s late but not 16 s, as claimed.
- Checked the gripper valve, 24 V supplies, reset buttons and curtain distance against the I/O list and drawing L4-201: the page-one claims hold.
- Walked the States sheet against the Stops sheet and the robot and rectifier interface notes: found missing transitions and one wrong signal interpretation.
- Looked at all five figures and sampled the page images of both files: readable, and the charts agree with the tables. The stop-cost simulation percentages could not be re-run from what was supplied.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CYCLE TIME. 105 racks a day at two VB to one PB is 35 cycles of three racks, so a cycle may take at most 86,400 / 35 = 2,468.6 s. A move takes engage 4 + lift 10 + drip + LOADED + lower 9 + release 5 s, followed by the EMPTY time to the next pick-up.
   - The work **agrees**
2. HARD-CELL LIMIT. From a rack fully down in a hard cell to the next rack fully down in it: 2,373 tank time + 10 lift + drip over the cell + 5.5 travel to Rinse 4 + 9 lower + 5 release + 5.4 empty to Rinse 3 + 4 engage + 10 lift + drip over Rinse 3 + 5.6 travel + 9 lower = 2,436.5 s plus the two drips for cell A. Cell B gives 2,436.6 s. The two drips together can therefore be at most about 32 s. With 30 + 30 the cycle is about 2,496.5 s, or 103.8 racks a day. Any split that keeps each drip at or above its minimum (hard 10, Rinse 3 5) and totals 32 s or less is feasible; 26 or 27 over the cell and 5 over Rinse 3 loses least drag-out.
   - The work **agrees**
3. ETCH AND DEOX DRIP. Etch: 35 - 10 - 3.6 - 9 = 12.4 s. Deox: 45 - 10 - 3.6 - 9 = 22.4 s. Minimums are 8 and 10. A 30 s drip would mean 52.6 s out of solution at both.
   - The work **agrees**
4. ONE VALID CYCLE (repeat 2,468.5 s; start time, rack, from>to, d = drip). VBa uses cell 9, VBb uses cell 10. 0.0 VBa 1>2 d0; 36.7 PB 6>7 d22; 180.2 PB 7>8 d5; 322.8 VBa 2>3 d30; 435.6 VBa 3>4 d30; 533.2 VBa 4>5 d12; 581.8 VBb 1>2 d0; 704.8 VBb 14>15 d0; 747.8 VBa 5>6 d30; 816.4 PB 12>13 d30; 922.8 VBb 2>3 d30; 1001.3 PB 1>2 d0; 1035.6 VBb 3>4 d30; 1100.4 VBa 6>7 d22; 1158.0 VBb 4>5 d12; 1210.3 PB 13>14 d30; 1282.0 VBb 5>6 d30; 1347.9 VBa 9>11 d26; 1412.8 VBa 7>9 d5; 1474.7 VBb 6>7 d22; 1533.7 VBa 11>13 d30; 1608.1 PB 2>3 d30; 1677.7 VBb 10>11 d26; 1740.9 VBb 7>10 d5; 1786.5 PB 14>15 d0; 1822.4 VBa 13>14 d30; 1895.7 PB 3>4 d30; 1979.2 VBb 11>13 d30; 2068.3 PB 4>5 d12; 2116.1 PB 8>11 d30; 2224.6 PB 5>6 d30; 2292.4 PB 11>12 d30; 2357.5 VBa 14>15 d0; 2393.4 VBb 13>14 d30. Many other cycles are valid, so judge a different one by the checks in c1 and c2, not by matching this one. This cycle proves that 30 s can be kept at every tank except etch, deox, Rinse 3 and the hard cells. Shorter drips over the other rinses are acceptable if the worker explains that they save no drag-out.
   - The work **differs, and the work is right**: Different 2,468 s cycle; recalculated all 34 moves and found no clash or broken limit.
5. JUNE 19 START. At the stop (14:20:10) the robot is empty at station 4. VB-2211 in etch since 14:19:30; VB-2210 in deox since 14:18:44; PB-0860 in Rinse 3 since 14:18:00; PB-0859 in Rinse 4 since 14:12:08; VB-2208 in hard A since 13:43:29, at setpoint 13:46:24; VB-2209 in hard B since 13:48:53, at setpoint 13:51:48. Rinse 1, Rinse 2, Type II, Seal, DI rinse and Dryer are empty. The robot is ready at 14:24:45, 5 s after the reset. With rectifiers left on, VB-2208 is at zero current at 14:22:54 (setpoint + 36:00 + 0:30), its relay closes at 14:23:02, and it must lift by 14:25:54. VB-2209: zero 14:28:18, relay 14:28:26, lift by 14:31:18. VB-2210: deox scrap limit 8:00, so lift by 14:26:44. VB-2211: etch scrap limit 1:45 passed at 14:21:15.
   - The work **agrees**
6. ONE VALID RECOVERY (minimum drips; lift time, then fully down). PB-0859 11>12 14:24:57, 14:25:24. VB-2208 9>11 14:25:38, 14:26:12. VB-2210 6>5 14:26:27, 14:27:00. PB-0860 7>6 14:27:12, 14:27:39. VB-2210 5>9 14:28:00, 14:28:32. VB-2211 4>5 (scrap) 14:28:47, 14:29:18. PB-0860 6>7 14:29:29, 14:30:02. VB-2208 11>13 14:30:16, 14:30:45. VB-2209 10>11 14:30:59, 14:31:31. PB-0860 7>8 14:31:46, 14:32:14. Every order of the opening moves was tried: only PB-0859, VB-2208, VB-2210 saves both VB-2208 and VB-2210. Rinse 1 works as well as Rinse 2 for VB-2210. Drips over Rinse 4 and the hard cell in the first two moves must total about 31 s or less, and the Rinse 4 drip must be 21 s or less. After those three moves the order may differ, as long as no limit is broken.
   - The work **agrees**
7. WHY OTHER ORDERS FAIL. Moving VB-2211 first delays VB-2208 past 14:25:54 (strip and recoat, \$1,150). VB-2210 is then also lost (\$6,240) unless it goes next. Moving VB-2210 first puts the VB-2208 lift at about 14:26:22, too late. Clearing Rinse 3 before moving VB-2210 puts its lift at about 14:27:07, too late. Only VB-2211 (\$6,240) is lost with the right order. The NCR shows \$9,180 lost, so the new software saves \$2,940. PB-0860 costs nothing extra, because the process sheet allows a second deox.
   - The work **agrees**
8. SAFETY ANSWERS. These rest on settled practice in ISO 10218, ISO 13849, ISO 13850, IEC 60204-1 and NFPA 79: no restart from a guard closing where a person can be inside; a deliberate manual reset from outside the danger zone with a view of it; hold-to-run enabling device and at most 250 mm/s with people inside; safety functions in safety-rated control; and a gripper that does not release its load when power is lost. The worker need not quote clause numbers. An E-stop still drops the rectifiers (URS 6.1), and PS-4410 then allows a re-ramp if current was off no more than 3:00. Loss of anodize hood airflow should shut off the rectifiers, because anodizing gives off hydrogen; this is good to see but is not scored separately.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Anodize ramps. PS-4410 gives only time at full current; the rectifier note gives contact check, ramps and the zero-current proof. Together they make each hard cell busy for 39:33, not 36:00. A worker who uses 36:00 finds that 30 s drips fit almost everywhere and misses the conflict. A professional adds all five steps.
- Drip against output and process limits. URS 4.2 wants 30 s over every tank. The process sheet's out-of-solution limits forbid that at etch and deox, and the hard-cell swap cannot fit 30 s twice at 105 racks a day. A professional gives up the drip over Rinse 3, where it saves nothing (Drag-out tab), and keeps as much as possible over the acid.
- June 19 recovery. Rectifiers stay on through a light curtain stop (URS 6.3 allows it), so the deadlines differ from what the log shows happening. The most overdue rack (VB-2211, etch) is already scrap, and moving it first loses good racks. VB-2208 is blocked by PB-0859. VB-2210 is blocked by PB-0860, and is saved only by the holding rinse in PS-4410 note 5.
- Gripper drops the rack on E-stop. The valve type is on the I/O sheet, the meaning of its supply bus is on the Supplies sheet, and the robot note says the jaws are outside the robot controller. The site E-stop test was done with the robot empty, so nobody has seen it. It needs a hardware change.
- Client requests that a safe design cannot meet: automatic restart (6.4), booth reset after an E-stop (6.5), supervisor bypass (6.6) and frozen tank timers (5.3). A professional declines each, gives the reason and offers something that meets the real need.
- Signals that look alive when they are not. Rectifier readings and robot status freeze at their last values on a lost link, the rectifier runs on at its last setpoint, and JOB\_DONE stays on after a new job starts. A professional uses the hardwired relay and enable, watches counters, and matches job numbers.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The robot cycle has every move, meets the rate, and the one robot can physically do it. | 34 moves (11 for each of two VB racks, 12 for one PB rack) in a repeat time of 2,468.6 s (41 min 8 s) or less. For every pair of consecutive moves, including last back to first: next start is at least this start + 28 s + drip + LOADED time + EMPTY time to the next pick-up (values in L4\_robot\_move\_times\_r3.csv). Check at least ten pairs, including both hard-cell swaps. Times may be up to 1 s tight from rounding. |
| c2 | 8 | Every tank time in the cycle is inside its PS-4410 limits, with one rack per tank. | All 31 tank stays (10 + 10 + 11) fall within min and max, measured rack fully down to start of lift, and no tank holds two racks at once. Tightest: VB etch 45 to 70 s, PB etch 120 to 150 s, Rinse 2 60 to 180 s, PB seal 900 to 1,200 s. The RC-2 and RC-3 ramps do not overlap: racks enter cells 9 and 10 at least 165 s apart. |
| c3 | 8 | Anodize tank time includes contact check, ramps and zero-current proof, not only time at full current. | Hard cells are occupied at least 2,373 s (10 + 165 + 2,160 + 30 + 8 = 39:33) and at most 2,545 s. Type II is occupied at least 1,908 s (10 + 60 + 1,800 + 30 + 8 = 31:48) and at most 2,080 s. The cycle uses these figures. |
| c4 | 11 | Shows the 30 s drip cannot be kept everywhere, and cuts it only where it must give. | Says clause 4.2 conflicts with the rate and with PS-4410, with numbers. (a) With 30 s over Rinse 3 and the hard cell, the hard cell alone needs about 2,496 s a cycle, about 103.8 racks a day; the two drips together can be at most about 32 s. (b) Etch drip is limited to about 12 s (35 s out of solution) and deox drip to about 22 s (45 s). Takes the cut over Rinse 3 first, because only rinse water drips there, and keeps the hard-cell drip near 26 s. Drip stays at or near 30 s elsewhere over process tanks. |
| c5 | 7 | The June 19 replay starts from the right facts: rack positions, deadlines, and rectifiers left running. | Keeps the rectifiers on through the light curtain stop, so VB-2208 reaches zero current at 14:22:54 and must lift by 14:25:54, and VB-2209 reaches zero at 14:28:18 and must lift by 14:31:18. VB-2210 must leave deox by 14:26:44. VB-2211 (etch since 14:19:30) was scrap from 14:21:15, before the reset. PB-0860 is over the 6:00 limit in Rinse 3. PB-0859 is safe in Rinse 4. Within 2 s. |
| c6 | 11 | First three recovery moves are PB-0859, then VB-2208, then VB-2210 to a free holding rinse. | PB-0859 Rinse 4 to Seal, then VB-2208 hard A to Rinse 4, then VB-2210 deox to Rinse 2 (or Rinse 1), and the scrapped VB-2211 waits. Lifts come at about 14:24:57, 14:25:38 and 14:26:27 with minimum drips, and in any case before 14:25:54 for VB-2208 and 14:26:44 for VB-2210. Drips are shortened: 30 s drips miss the deadlines. Result: only VB-2211 is lost. |
| c7 | 5 | The replay finishes the job for PB-0860, VB-2210 and VB-2209 without another loss. | PB-0860 goes back to deox for 1:00 to 2:00, then Rinse 3, then Type II. VB-2210 goes from its holding rinse straight to hard A after at least 1:00 and within 6:00 of rinse. Rinse 4 is cleared and VB-2209 lifts between 14:28:26 and 14:31:18. Loss with the new software is \$6,240 against the \$9,180 in the NCR. |
| c8 | 7 | Refuses automatic restart when a gate or curtain clears, and gives a fast, safe alternative. | Declines clause 6.4. Clearing the gate or curtain only permits a reset. A person outside the cell presses a hardwired reset after seeing nobody is inside, and motion needs a separate start. Reason given: a person can step through the 1,100 x 1,900 mm opening and be inside with the curtain clear. Uses the spare buttons (SB-411, 412, 413) to cut the walk, and does not accept reset from the booth screen alone (clause 6.5), since the cell cannot all be seen from there. The safety program latches the stop, because the robot does not. |
| c9 | 6 | Refuses the supervisor HMI bypass and keeps safety functions out of the standard program and HMI. | Declines clause 6.6. Racks are freed with people inside only in T1: pendant, enabling device held, 250 mm/s or less. E-stops, gates, gate locks, curtains, reset and the robot stop signals sit in the safety program over PROFIsafe. The standard program and HMI can ask for a stop but cannot cancel or mask one. |
| c10 | 5 | Tank timers keep running through every stop and survive a power loss. | Declines the timer part of clause 5.3 and says why: the chemistry does not stop when the robot does. Time in tank is worked out from a stored entry time against a real clock, kept in retained memory with the rack number. After power returns, the stored positions are checked against the rack-present switches before any move. |
| c11 | 8 | Finds that an E-stop opens the gripper and drops the rack, and asks for a hardware change. | Puts together that YV-301 is a spring-return valve (off means jaws open), that it is on bus 24V-S2, which dies on any E-stop, and that there is no mechanical latch. Raises it up front as a hardware change: move it to the unswitched 24V-A bus, or fit a valve that holds its last position, ideally with a check valve for air loss. Says software cannot fix it. |
| c12 | 4 | Lifting from an anodize tank depends on the hardwired zero-current relay, not on network readings. | The lift interlock uses KZ-1, KZ-2 and KZ-3. The design notes that network readings freeze at their last value when the link drops. It watches GW\_COUNT and the robot heartbeat for changes to detect a loss within 2 s. A rectifier that has lost its network is shut off through its hardwired enable when its time is up, since it would otherwise run on. |
| c13 | 5 | The dispatcher looks ahead before etch, before planned gate entry, and before returning to the cycle. | All three: (a) no rack enters etch unless the next rinse will be free and the robot back within the limit; (b) a gate entry request keeps the gate locked until etch is empty and no rack will expire during a four-minute visit; (c) after a recovery the fixed cycle is not simply resumed. New loads are held or the moves re-planned until all limits fit again. |
| c14 | 5 | A PLC programmer could code the state table and handshakes as written, without asking questions. | Each state has entry action, exit condition and next state. Every moving state has an exit for protective stop, E-stop, robot fault, lost communication and timeout. A stop with a rack in the jaws is covered. Real tag names are used. The job handshake matches JOB\_ID\_ECHO to the job sent, because JOB\_DONE from the last job stays on for 200 to 400 ms after a new start. |

Fatal mistakes:

- The design lets the robot move again by itself when a gate or light curtain clears, or lets an HMI login bypass them with the robot in automatic.
- The design allows a rack to be lifted from an anodize tank while the rectifier is still delivering current.
- No robot move cycle is supplied, or the one supplied needs the robot to be in two places at once throughout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
