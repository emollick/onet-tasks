# Design the propeller grinding cell control software

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16528

> **O\*NET task:** Design software to control robotic systems for applications, such as military defense or manufacturing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the control software for a robotic propeller grinding cell, covering its sequence, robot handshake, disc changes, stops and recovery, so a programmer can code it. |
|:---|:---|
| Employer (invented) | Algiers Point Automation LLC, New Orleans, LA |
| To hand over | Software design document (Word, with state diagram) and tables workbook (Excel) |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **55 minutes**, so 97.3% of a person's time is saved (three judges: 55 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 63 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Silvia Torres <silvia@algierspointautomation.com>  
> **To:** Abigail Tanaka <abigail@algierspointautomation.com>  
> **Cc:** Nathan Berry  
> **Date:** Tuesday, March 10, 2026, 8:20 AM  
> **Subject:** PG-1 software design (job 2607)
>
> Morning Abigail!
>
> Pamela got the last of the recipe times in yesterday, so I think you finally have everything for the propeller cell. Could you do the control software design for PG-1? The whole cell sequence: load, side A, flip, side B, unload, plus the robot handshake, disc changes, stops and recovery. Nathan starts writing the PLC code from it Monday, so it needs to be something he can build from without coming to find you. (He will come find you anyway. He likes your coffee.)
>
> Usual two files, per our outline:
>
> - the design document, Word, with the state diagram drawn in it
> - the tables workbook, Excel
>
> For the check numbers sheet, please give him discs needed by grit and minutes per side and total for every recipe with all the blades ticked, and Guadalupe's two-blade R-05 job as well. He'll test his code against those.
>
> Oh, and Heather is walking Liam through the front half of the Word doc next Wednesday, so keep the sequence part readable for a shop guy. Liam's email has a few adds we said yes to. Make sure those are in.
>
> Not in this one: the safety task (Darnell has that), the robot path programs (Pamela), and HMI artwork. Just say which screens and what's on them.
>
> Friday end of day is great. If you have to pick something one way or the other, pick it and write it down in the assumptions.
>
> Darnell's I/O list is Rev 3 now, the layout is in there too. I'm at the dentist Thursday morning, otherwise around.
>
> Thanks!!  
> Silvia
>
> Attached: functional description Rev B, I/O list Rev 3, recipes, safety functions, cell layout, Liam's email, our software design outline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [APA\_Software\_Design\_Outline.docx](inputs/APA_Software_Design_Outline.docx) · Word document, 39 KB
- [FW\_PG-1\_how\_the\_guys\_want\_it\_to\_run.eml](inputs/FW_PG-1_how_the_guys_want_it_to_run.eml) · email, 2 KB
- [PG-1\_Cell\_Layout.pdf](inputs/PG-1_Cell_Layout.pdf) · PDF, 23 KB
- [PG-1\_Functional\_Description\_RevB.docx](inputs/PG-1_Functional_Description_RevB.docx) · Word document, 41 KB
- [PG-1\_IO\_List\_Rev3.xlsx](inputs/PG-1_IO_List_Rev3.xlsx) · Excel workbook, 16 KB
- [PG-1\_Recipes.xlsx](inputs/PG-1_Recipes.xlsx) · Excel workbook, 8 KB
- [PG-1\_Safety\_Functions.pdf](inputs/PG-1_Safety_Functions.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PG-1\_Software\_Design.docx](output/PG-1_Software_Design.docx) · Word document, 806 KB
- [PG-1\_Software\_Tables.xlsx](output/PG-1_Software_Tables.xlsx) · Excel workbook, 56 KB

PG-1\_Software\_Design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PG-1_Software_Design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PG-1_Software_Design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Silvia, the PG-1 software design is done: a 15-page Word document and the five-sheet tables workbook. Nathan can start from them Monday. Sections 1 to 4 are written plainly for Heather's walk-through with Liam, and section 1 has a short table showing where each of his six adds is covered.
>
> | Job | Discs 60 / 120 / 240 | Side A, min | Side B, min | Total, min |
> |---|---|---|---|---|
> | R-07, all blades (acceptance test) | 4 / 3 / 2 | 68.75 | 61.6 | 130.35 |
> | R-05, blades 2 and 4 (Guadalupe) | 2 / 2 / 2 | 28.05 | 25.65 | 53.7 |
>
> The Check numbers sheet has the same for every recipe. R-09 is an empty slot, so the cell refuses it. I also added odd cases for Nathan to try. For example, an E-stop on blade 3 of R-07 followed by "do it over" uses one extra 60 grit disc.
>
> I ran the sequence in a simple computer model of the cell: every recipe, then thousands of made-up jobs with random stops, faults and power cuts. The disc counts matched, and I fixed several gaps it turned up. It is only a model; nothing has run on a PLC or the robot.
>
> These points need an answer. Nathan isn't held up, because each has a working choice in section 9.
>
> 1. **Darnell:** Can the safety task also unlock the gate with the robot at the service position? As issued, it unlocks only with the robot at home or its servo power off. For now somebody has to press E-stop first.
> 2. **Heather and Guadalupe:** If she skips a blade in 60 grit, does it still get 120 and 240? I assumed yes.
> 3. **Darnell and Heather:** From a held cell, is it all right for the Gate request button to send the robot home after the horn, without Start? I assumed yes, so she can go look at the blade.
> 4. **Pamela:** Will her programs be named the way the controller's program select expects, for example PNS0020 calling GRIND_BLADE?
> 5. **Pamela:** What are the real times for robot ready, abort, pause, disc check and boot-up? They aren't on the I/O list, so I assumed them. They are yellow on the Parameters sheet.
>
> My other decisions are listed in 9.2. I left "prepared by" off the document for you to fill in.
>
> Files are in output/:
> - PG-1_Software_Design.docx
> - PG-1_Software_Tables.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 3 | 0 |
| Without it | 1 hour 50 minutes | 7 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The design is complete, readable and its check numbers are sound. But a few rules would stop a normal first run, trap the finisher after a clamp fault, or move machinery unexpectedly. Each needs only a small, local correction.
  - Make any stop or fault cancel a waiting gate request, so the robot never drives itself home without someone pressing a button again. (15 minutes)
  - Clear the robot's 'may continue' flag on every resume, so Start can never carry on an old grinding program after a failed retreat from a blade. (10 minutes)
  - Correct the stopping column on the Outputs sheet so a moving table is stopped before its brake sets and its motor switches off. (10 minutes)
  - Let the robot go home and the gate open after clamp pressure is lost, so the finisher can get in to re-clamp. (25 minutes)
  - Make the grinding step ignore leftover robot signals until the new program is running, so redoing or skipping a blade does not stop the cell again. (10 minutes)
  - Check for lost dust airflow only after the collector has been started and proven, so a normal first Start does not trip a false alarm. (10 minutes)
  - Have a restart during a paused disc change start the dust collector and prove airflow before carrying on. (15 minutes)
- **1 hour 50 minutes** (counts). The design is complete, well organised and its check numbers hold up. But several stop and restart rules, coded as written, would stall the cell or move the robot unexpectedly. They are contained fixes, best made before coding starts.
  - Clear the "may continue" flag every time a paused robot move is resumed, so Start can never carry on an old grinding program after a failed retreat from a blade. (10 minutes)
  - Make any stop or fault cancel a waiting gate request, so the robot cannot drive home by itself, and say so in the gate and stop sections. (15 minutes)
  - Correct the Outputs sheet so a moving table is stopped before its brake and motor drive are switched off, matching the Sequence sheet. (10 minutes)
  - Rework the lost clamp pressure case so that alarm no longer blocks the robot's trip home, and the finisher can open the gate and re-clamp. (30 minutes)
  - Watch for lost dust airflow only after the collector has been started and proven, so a normal first Start does not stop itself. (10 minutes)
  - Make the grinding step ignore leftover robot signals until the new program is running, so redoing or skipping a blade does not stop the cell again. (15 minutes)
  - Make a restart in the middle of a disc change start the dust collector and prove airflow before carrying on to the next blade. (20 minutes)
- **1 hour 50 minutes**. The design is complete, clear and its check numbers hold up. But the programmer will build exactly what it says, and several stop-and-restart rules would halt the cell wrongly, trap the finisher or move the robot unasked.
  - Make any stop or fault cancel a waiting gate request, so the robot never drives itself home without somebody pressing a button again. (15 minutes)
  - Clear the "may continue" marker each time a paused robot move is resumed, so Start cannot later carry on an old grinding program. (10 minutes)
  - Let the robot go home and the gate open after clamp pressure is lost, so the finisher can re-clamp as the screen tells her. (25 minutes)
  - Watch for lost dust airflow only after airflow has been proven, so a normal first Start does not stop the cell on a false alarm. (15 minutes)
  - Make the grinding step ignore leftover robot signals until the new program is running, so redoing or skipping a blade does not stop the cell again. (15 minutes)
  - When a disc change is restarted after a long pause, start the dust collector and prove airflow before the paused move carries on. (20 minutes)
  - Correct the Outputs sheet for the stopping state so a turning table is stopped before its brake clamps, matching the Sequence sheet. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. After a blade fails to come off in time, Start can carry on the old grinding program instead of cancelling it. The 'may continue' flag is never cleared after an earlier paused move is resumed. It should be cleared on every resume. *(does not work)*
2. After clamp pressure is lost on a blade, the screen says to open the gate and re-clamp. The gate request just loops back to Held because that alarm is still on, and Start is refused. The alarm must not block the trip home. *(does not work)*
3. After the robot loses force or is stopped on a blade, redoing or skipping on the same disc stops the cell again at once. The grind step reads leftover robot signals before the new program starts. It should wait until the program is running. *(does not work)*
4. If Gate request was pressed before a Stop or fault, the robot can drive itself home after a 3-second horn with nobody pressing anything more. The customer's description says nothing restarts without Start. A stop should cancel the waiting request. *(does not work)*
5. On a normal first Start, the 'dust airflow lost' alarm is checked before the dust collector has been started. It latches and stops the cell at the next step. It should be checked only once airflow has been proven. *(does not work)*
6. The Outputs sheet drops the table brake release and motor drive at once in the stopping state. The Sequence sheet says to stop a moving table first. Coded from the Outputs sheet, the brake would clamp on a turning propeller. *(fact or figure)*
7. Restarting a disc change paused for over a minute skips the step that starts the dust collector and proves airflow. The cell then stops again on a false airflow alarm. The restart should prove airflow first. *(does not work)*

Slips that would do no harm:

1. Section 4.2 tells shop readers that Start never jumps back into the middle of something. The design does finish a paused robot move on Start, as section 4.6 says. The sentence should state that exception. *(wording)*

The verdict: The design is thorough and readable, and its disc counts, minutes, table angles and time limits are right. Several restart and recovery paths fail as written, including a normal first Start and clamp-pressure recovery, so the sequence needs correcting before anyone codes from it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every state, exit, output, alarm and limit is written out, with correct check numbers and worked recovery cases the programmer can test against. | Complete, buildable state-by-state design with clear diagrams, all six of Liam's requests included, and disc and minute check numbers that work out correctly. | Gives the programmer every state, exit, output, alarm and limit, plus correct worked disc and minute figures for every recipe and the two-blade job. |
| What holds it back | Several restart paths fail as written: stale robot signals, a falsely latched airflow alarm, and a leftover gate request that moves the robot. | Several restart and recovery paths are wrong, including a false airflow alarm on a normal first Start and a leftover gate request that moves the robot. | Several restart and recovery paths fail if coded as written, including a false airflow alarm on a normal first Start. |
| Why this grade | It delivers both files in full, includes all six shop requests, and reads clearly for a shop manager. The recovery logic has real bugs needing fixes before running, but most engineers' first issue would have similar ones and less detail. | The programmer could start Monday from this, and the shop could follow the front half. The stop and restart logic has real faults needing correction, but they are local fixes that review and testing should catch. | Complete, readable and buildable, with Liam's six requests included and test figures right. Some stop and restart logic is wrong and needs correcting during code testing, but most engineers' first issues carry similar faults with less detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The normal job, disc counts and times are sound and complete. But coded as written, the cell would jam when restarting after common stops, and recovery is something the programmer must build straight from these tables. The fixes are small.
  - Make the "robot program stopped early" alarm (213) count only after that program has started, so restarting or bringing the robot home after a stop does not trip again. (15 minutes)
  - Give the finisher a way in after clamping pressure is lost: let the gate request or Start bring the robot home despite that alarm, and correct the instructions to match. (30 minutes)
  - Make the grinding step ignore the robot's old lost-force signal until the new program is running, so "do it over" works. (10 minutes)
- **55 minutes** (counts). The normal job, disc counts and minutes are sound and complete. But coded as written, restarting after common stops trips straight back to held, and lost clamping leaves the finisher stuck. These are short fixes to make before coding starts.
  - Give the finisher a working way out after clamping pressure is lost: let the robot go home and the gate open despite that alarm, and correct the instructions. (30 minutes)
  - Make the "robot program stopped before its end" alarm count only once the program has started, in the alarm list, the blade step and the handshake section. (15 minutes)
  - Make the grinding step ignore the old "could not hold force" signal until the new robot program is running, so "do it over" works. (10 minutes)
- **60 minutes**. The design is complete, and its disc counts and times can be used. But if coded as written, restarting after a stop fails and lost clamping leaves the operator stuck. Those rules need correcting before programming starts.
  - Make the "robot program stopped early" alarm wait until that program has actually started, in every step that runs a robot program, so restarting after a stop works. (15 minutes)
  - Give the finisher a working way to open the gate and re-clamp after clamping pressure is lost, and match the sequence, alarm and recovery instructions to it. (35 minutes)
  - Make the grinding step ignore the old "lost force" signal until the new robot program is running, so "do it over" does not stop at once. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "robot program stopped before its end" alarm (213) does not first require that the program has started. After a Stop, E-stop or power cut the idle robot already matches it, so redoing the blade or bringing the robot home trips straight back to Held. *(does not work)*
2. After the robot loses grinding force, its fault signal stays on until another robot program starts. The grind step reacts to that old signal immediately, so "do it over" on the same disc stops again before the robot moves. It should ignore the signal until the program is running. *(does not work)*
3. After arbor clamping pressure is lost, the alarm tells the finisher to open the gate and re-clamp. That same alarm cancels the gate request, and Start is refused while unclamped. She is stuck unless she uses E-stop or Manual, which the instructions never mention. *(does not work)*

The verdict: A thorough, readable design with correct disc counts, times, table angles and time limits, and all the shop's requests covered. But the recovery logic has gaps: built as written, the cell can get stuck after a stopped blade, E-stop, force fault or lost clamping pressure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives the programmer a complete state-by-state table, robot handshake and correct check numbers, while the front half stays readable for a shop manager. | Every way out of every state is tabulated with limits and alarms, backed by correct disc and minute check numbers and plain, readable diagrams. | It gives the programmer a complete, plainly written sequence, with every exit, output, alarm and limit tabled, plus check numbers for every recipe. |
| What holds it back | Three recovery paths fail as written: two alarms trip again on restart, and lost clamping pressure leaves the finisher unable to open the gate. | Some recovery logic fails as written: stale robot signals trip the cell back to Held, and lost clamp pressure leaves the finisher stuck. | Several recovery paths fail if coded exactly as written: old robot signals send a restart straight back to Held, and lost clamp pressure strands the finisher. |
| Why this grade | Everything asked for is there, all the disc and minute figures I recalculated were right, and the programmer can start Monday. The three restart faults are real but local fixes, and most professionals' designs would leave more gaps. | The programmer can build from it, the numbers are right and all six shop requests are covered. Three recovery faults need fixing, but they are small logic corrections bench testing should expose; most professionals' designs would leave more gaps. | Complete, readable and ready to start coding from, with the customer's six requests and all the test figures included. Three recovery faults would show up in early testing and need small fixes, not a redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed discs by grit and minutes per side for all 12 live recipes, plus R-05 blades 2 and 4, from PG-1\_Recipes.xlsx: every figure on Check numbers Table 1 matches.
- Recomputed the odd cases in Table 7 (do-over 412/724 s, 3324 s and 7020 s left, skip, power cut, stack short, low switch): all correct.
- Checked the table angles for sides A and B against the I/O list direction note: correct.
- Checked the step time limits against the outline rule (2 x typical, rounded up to 5 s; 125% for grind): correct.
- Checked program-number bit patterns, robot word.bit addresses and the output matrix against I/O list Rev 3: consistent.
- Traced each fault-table row and each of Liam's six points through the Sequence and Alarms sheets: two recovery paths fail (see mistakes).
- Viewed the four figures: readable and consistent with the text.

Inspector 2:

- Recalculated discs by grit, side A, side B and total minutes for all 12 live recipes and R-05 blades 2 and 4 from PG-1\_Recipes.xlsx: every figure matches Check numbers Table 1 and the message
- Checked the Table 7 odd cases (E-stop at 100 s on R-07 blade 3: 5/3/2 discs, 3324 s and 7020 s left; 360/361 s disc life; stack short): all correct
- Checked table angles for side A and side B with 3, 4 and 5 blades against the direction note on the Drives sheet: correct
- Checked step time limits against the house rule (twice typical, rounded up to the next 5 s; 125% for the grind): correct
- Checked PNS bit patterns for programs 1, 2, 11, 12 and 20, word.bit numbers, allowed start points and the SNO bit map against I/O list Rev 3: correct
- Checked all 16 fault-table rows and Liam's six points against the Alarms and Sequence sheets: all are covered
- Viewed the four figures and the rendered pages: readable, and they agree with the state table; the Word file renders to 15 pages as claimed
- Walked the Sequence sheet rows literally through restart after Stop, force fault, E-stop and power cut, using the ProgDone and ForceFault behaviour in the robot map: restart is blocked in states 160 and 950 (see mistakes)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Discs per whole job, both sides, 60/120/240 grit, all blades ticked: R-01 2/2/2; R-02 2/2/2; R-03 2/2/2; R-04 3/2/2; R-05 and R-06 4/3/2; R-07 and R-08 4/3/2; R-10 6/4/4; R-11 8/4/4; R-12 0/0/2; R-13 8/5/4; R-09 is reserved with no data. Per side and grit: blades per disc = floor(life / contact per blade), discs = ceil(blades / blades per disc), because a disc is never changed mid-blade and every grit on every side starts new. Dividing total contact by life gives too few for R-10, R-11 and R-13.
   - The work **agrees**
2. Minutes side A / side B / total: R-01 21.85/20.05/41.90; R-02 33.25/30.45/63.70; R-03 30.25/28.15/58.40; R-04 46.40/41.25/87.65; R-05 and R-06 66.75/60.00/126.75; R-07 and R-08 68.75/61.60/130.35; R-10 83.80/74.70/158.50; R-11 101.40/91.80/193.20; R-12 16.15/14.55/30.70; R-13 106.00/94.25/200.25. Each side = 60 s + for each grit used, blades x (contact + 24 s + 12 s) + discs x 45 s. Sensible rounding is fine.
   - The work **agrees**
3. R-05 with blades 2 and 4 only: discs 2/2/2; side A 28.05 min, side B 25.65 min, total 53.70 min.
   - The work **agrees**
4. Table angle for blade n of Z: side A (n-1) x 360/Z. Side B runs the other way, (360 - (n-1) x 360/Z) mod 360, because the blade numbers reverse round the hub after the flip (I/O list, Drives sheet). R-05 blades 2 and 4 are at 72 and 216 deg on side A, 288 and 144 deg on side B.
   - The work **agrees**
5. Time limits by the house rule (twice typical, rounded up to next 5 s): hydraulic unit 5, clamp 10, unclamp 10, airflow 20, spindle to speed 10, spindle to standstill 20, brake release or set 5, table turn 20, GO\_HOME 20, RECOVER 40, DISC\_DROP 25, DISC\_PICK 40, retract 10, GO\_SERVICE 20, program select 5, program start 5, gate unlock 5 s. GRIND\_BLADE is 125% of (contact + 24 s), for example R-07 side A 60 grit = 420 s. Waits for a person have no limit.
   - The work **agrees**
6. Robot start handshake: with CMDENBL on, set the PNS bits and path, grit and force data, turn on PNSTROBE, wait for SNACK with SNO matching, pulse PROD\_START (starts on the falling edge), confirm PROGRUN, then finish on ProgDone. UI 1, 2, 3 and 8 are held on. After a safety stop: FAULT RESET, CSTOPI to abort, then program 2 RECOVER. The paused grind is never continued with START.
   - The work **agrees**
7. Reaction classes from the fault table: E-stop or gate forced = S; air, airflow, spindle, force, arbor pressure and table/brake faults = R; bin full, stack empty or drawer open = F at the next disc change; dirty filter = warn then F at end of side; low hydraulic oil = warn then F at end of job; stack low and HMI lost = W; missing disc = three tries in all then hold; robot fault or link loss = spindle off and hold.
   - The work **agrees**
8. Any interruption on a blade, including power loss, leads to an operator choice of redo, skip or end job. Gate request finishes the blade, homes the robot, stops the spindle, then unlocks. Retained data includes job, recipe, side, grit, blade, ticked and finished blades, interrupted-blade flag, disc contact used and stack counts. Planned gate openings raise no alarm, and restart needs Reset then Start.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
