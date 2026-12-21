# Program the C318 vision pick-and-tray routine

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › everyday assignment for O\*NET task 16577

> **O\*NET task:** Program complex robotic systems, such as vision systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the FANUC robot program that uses camera results to find, check, pick and tray a new left/right brake caliper family, and hook it into the cell. |
|:---|:---|
| Employer (invented) | Hueco Reman (brake caliper remanufacturer), El Paso, TX |
| To hand over | FANUC .LS robot programs (C318\_VPK and updated MAIN) and updated I/O and register workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **5 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, 4 minutes; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Aaron Ward <award@huecoreman.com>  
> **To:** George Duncan <gduncan@huecoreman.com>  
> **Date:** Thursday, March 12, 2026, 8:12 AM  
> **Subject:** FW: C318 in Cell 7 next week
>
> Hey George,
>
> Patricia's note is below. Can you write the C318 program for Cell 7? Kelly finished the vision side yesterday. The models are trained, the picks and pocket 1 are taught, and she ran a snap trial you can set the score cutoffs from.
>
> C212_VPK is the running program, so start from that. C318 has its own trays and can land face down, so it isn't a straight copy. The cell rules doc covers the rest.
>
> Send me back:
>
> - C318_VPK.LS, the whole thing: snap, checks, pick, place both hands, rejects. Positions filled in.
> - MAIN.LS with C318 added
> - Cell7_IO_Registers.xlsx with whatever you used added to it
>
> I'll load the .LS files with ASCII upload on Saturday while the cell is down, so keep them clean enough to go straight in. End of day Friday is fine. I'll step through it in T1 at low speed before anything runs in auto, no need to write that up.
>
> Thanks man,  
> Aaron
>
> Attached: C212_VPK.LS, MAIN.LS, Cell7_IO_Registers.xlsx, AUT-C7-004_Cell7_sequence.docx, VS-C318_vision_setup.pdf, TD-318_tray_print.pdf, C318_snap_trial_031126.csv
>
> ---------- Forwarded message ----------  
> **From:** Patricia Stewart <pstewart@huecoreman.com>  
> **To:** Aaron Ward <award@huecoreman.com>  
> **Cc:** Kelly Contreras, Sven Martin  
> **Date:** Wednesday, March 11, 2026, 4:47 PM  
> **Subject:** C318 in Cell 7 next week
>
> Aaron,
>
> First C318 calipers come out of plating Monday night, about 1,400 housings, lefts and rights mixed. I'd like Cell 7 traying them Tuesday first shift so we aren't doing it by hand again. Trays are here, Aisha dropped off 20 of each. Sven says the PLC is ready on his end, recipe 3.
>
> Are we good for Tuesday?
>
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AUT-C7-004\_Cell7\_sequence.docx](inputs/AUT-C7-004_Cell7_sequence.docx) · Word document, 38 KB
- [C212\_VPK.LS](inputs/C212_VPK.LS) · LS file, 6 KB
- [C318\_snap\_trial\_031126.csv](inputs/C318_snap_trial_031126.csv) · CSV table, 18 KB
- [Cell7\_IO\_Registers.xlsx](inputs/Cell7_IO_Registers.xlsx) · Excel workbook, 13 KB
- [MAIN.LS](inputs/MAIN.LS) · LS file, 2 KB
- [TD-318\_tray\_print.pdf](inputs/TD-318_tray_print.pdf) · PDF, 12 KB
- [VS-C318\_vision\_setup.pdf](inputs/VS-C318_vision_setup.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C318\_VPK.LS](output/C318_VPK.LS) · LS file, 8 KB
- [Cell7\_IO\_Registers.xlsx](output/Cell7_IO_Registers.xlsx) · Excel workbook, 13 KB
- [MAIN.LS](output/MAIN.LS) · LS file, 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Aaron,
>
> The C318 program is written, and MAIN and the register list are updated. I had no FANUC software to compile them on, so Saturday's upload is the first real syntax check. I did run the logic through a simulation I wrote. All 12 pockets per hand match the prints, every reject path counts once, and every good trial snap sorts correctly.
>
> **Values in C318_VPK**
>
> | Item | LH (ID 1) | RH (ID 2) | Face down (ID 3) |
> |---|---|---|---|
> | Lowest good score | 82.3 | 79.1 | 73.2 |
> | Highest wrong score | 61.2 | 68.4 | 57.5 |
> | **Cutoff** | **72** | **74** | **65** |
>
> - **Scores:** I left out snap 15, where the ring light cable fell out. I kept snap 92, the dark patch, because it wasn't marked bad. It sets the RH low.
> - **Pick window:** Y 121 to 399.
> - **Row 2:** turned 180°, shifted 22 mm toward pin B on LH and toward pin A on RH.
> - **New registers:** R[34] to R[36] are the cutoffs, R[54] is the face-down count, and PR[12] is the 150 mm approach. The program loads PR[12] itself. The upload won't bring in register comments, so key those on the pendant.
>
> **Different from C212**
> - **Tray approach is FINE, not CNT50.** The carried part clears the 118 mm posts by only about 22 mm, so I didn't want the corner rounded. Single-stepping in T1 wouldn't show that rounding.
> - **Pockets are figured from the taught pocket 1.** If you touch up P[3] or P[4], the whole tray follows. C212 overwrites X and Y with typed numbers.
> - **Face down is rejected before the window check.** A face-down part near a rail counts as face down.
>
> **Check before Tuesday**
> 1. **LH part angle:** Kelly's belt sketch shows the 318-L at about +14°, but the taught pick is R -14.2. The sketch, taught angles and tray print don't agree. I used her taught numbers. It may just be the drawing, but check how the first LH part lines up over pocket 1 before you lower it.
> 2. **Trays at changeover:** pull both C212 trays. The 318 trays fit either nest and nothing checks which one is in, so make sure L is in A and R is in B.
> 3. **Tray counts:** zero R[11] and R[12] after your T1 run, and any time someone aborts while the robot is waiting for tray OK to drop. Otherwise the next part can go to the wrong pocket or past the end of the tray. C212 has the same problem.
> 4. **HMI:** ask Sven to label R[54] as face down.
>
> **For Patricia:** the program is ready for Tuesday if Saturday's load and your T1 run go well. 20 trays per hand hold 480 parts in total, so 1,400 housings means emptying and reusing them about three times.
>
> I put GD and 3/12/26 on the rev lines, with C318_VPK at rev A and MAIN at rev G.
>
> George
>
> Files are in output/:
> - C318_VPK.LS
> - MAIN.LS
> - Cell7_IO_Registers.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Positions, score cutoffs, pick limits, tray layout for both hands and reject handling all match the source documents. The main program and register list are updated to match. It is ready for the planned slow-speed check.
- **Nothing** (counts). The positions, score cutoffs, safe picking limits and tray layout all match the source documents. Upside-down parts are rejected and counted, and the main program and register list are updated. It can be loaded for the planned slow-speed check.
- **Nothing**. The score cutoffs, safe picking zone, taught positions, tray layout and reject handling all match the source documents. The files look ready to load, and the planned slow-speed walk-through is the normal next step.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The robot program, main program and register list are complete and match the vision sheet, tray prints, trial data and cell rules. All 24 tray positions, score cutoffs, the pick window and reject handling check out, with no mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | Every changed value is right: score cutoffs, pick window, light delay, approach height, payload, and the opposite middle-row shifts for left and right trays. | Every cutoff, pick limit, position and pocket offset matches the source documents, including the opposite row 2 shifts for left and right trays. | Every C318 difference is right: separate score cutoffs, pick window, light delay, taller approach, and the opposite row 2 shifts with the half turn. |
| What holds it back | Small points only: it sends no note on the changes made from C212, such as stopping fully above the pocket. | It comes with no short note telling Aaron about small choices, such as stopping fully above the pocket before the part check. | Tray pitches and the 22 mm shift are typed into the code, and no short note points Aaron to what changed from C212. |
| Why this grade | The program avoids every trap in switching from the old part: cutoffs, face-down rejects, turned middle row, taller tray posts. Files look ready to load and the register list matches. Most experienced technicians would slip somewhere. | The program handles both hands, face-down parts, rejects and the odd tray layout correctly, and the files look clean enough to load. Most experienced technicians would slip on at least one cutoff, offset or register entry. | The cutoffs, positions, tray math and reject handling all match the source documents. The files look ready to load, and the register list is fully updated. Many experienced programmers would miss at least one of these details. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both programs and the register list match the cell rules, tray prints and trial data, and can be loaded Saturday. The message's abort tip should say to zero only the full tray's count; no file needs changing.
- **Nothing** (the middle answer). The programs and register list match the cell rules, tray drawings, taught positions and trial scores, and can be loaded Saturday. The slip is one over-broad recovery tip in the message; the files themselves need no change.
- **4 minutes**. The programs and register list match the cell rules, tray prints and trial data, and can be loaded Saturday. One restart instruction in the message is wrong and could drive a housing down onto one already in the tray.
  - Correct the restart instruction: after an abort while waiting for a tray change, zero only the full tray's count, never the part-filled tray's count. (4 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the message's tray count note: after an abort during a full-tray wait, zero only the full tray's count (R[11] left, R[12] right) and leave the other alone.
- **5 minutes** (counts). Reword the message's tray count note: after an abort during a full-tray change, zero only that tray's count (R[11] left, R[12] right) and leave the other alone.
- **5 minutes**. Reword check 3 in the message: after an abort, zero only the count for the full tray being swapped, and leave the other tray's count alone.

### Confirmed mistakes

Mistakes that matter:

1. The message says to zero both tray counts if someone aborts while a full tray is waiting to be changed. Only the full tray's count should be zeroed; clearing the other, part-filled tray's count sends the next housing down onto one already in pocket 1. *(reasoning or advice)*

The verdict: The robot program, main program and register list match the vision sheet, tray prints and cell rules, with sound cutoffs, positions and reject handling. One recovery instruction in the message is wrong: resetting both tray counts after an abort could crash a part into a filled pocket.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | The robot program gets every cutoff, pick limit, pocket position, part turn and reject count right, and is clean enough to load directly. | The robot program is complete, with correct score cutoffs, pick window, tray pocket math for both hands, and separately counted rejects. | The robot program gets every cutoff, window limit, pocket position, rotation and reject path right, and follows the cell rules closely. |
| What holds it back | The message says to zero both tray counts after an abort, which could lower a housing onto one already in a part-filled tray. | The message says to zero both tray counts after an abort, which could lower a housing onto one already in the part-filled tray. | The message says to zero both tray counts after an abort, which could drop a housing onto one already in the part-filled tray. |
| Why this grade | All three files are complete and match the vision sheet, tray prints and cell rules, including traps many would miss. One piece of recovery advice in the message is wrong and needs correcting, but the program itself is sound. | All three files look ready to load, and the numbers match the source sheets. It flags real risks most would miss. One recovery tip is wrong and needs correcting, but it affects only a rare abort, not normal running. | All three files look ready to load, and the program matches the drawings, vision sheet and trial data. One recovery tip in the message is wrong and needs correcting, but the program itself is sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Score cutoffs recalculated from the trial CSV, leaving out snap 15: ID1 82.3/61.2 gives 72, ID2 79.1/68.4 gives 74, ID3 73.2/57.5 gives 65. All match the program, message and register list.
- All trial snaps run through the 60 process threshold, cutoffs and window: every good LH, RH and face-down snap sorts correctly, and C212 parts and empty belt give no find.
- Pick window recalculated: 10+96+15 = 121 and 510-96-15 = 399. Matches.
- All 24 pocket positions worked out from the program logic and compared with TD-318-L and TD-318-R: X, Y, the 22 mm row 2 shift direction and the 180 degree turn are all correct.
- Taught positions P[1] to P[4], config, frames, 0.40 s light settle, 150 mm approach, payload 3 and speeds checked against the vision sheet and cell rules: all match.
- Reject paths traced (no find, out of window, missed pick, face down): each counts once, light off, arm clear, then RECIRC. Retry after the first miss gives three fresh snaps.
- Tray logic traced: tray OK wait, beacon, second RI[2] check over the pocket, full pulse at 12, wait for drop, count zeroed. Correct for both hands.
- MAIN.LS compared with the original: only recipe 3 call, R[54] reset, rev G and header lines changed. SELECT structure is valid.
- LS format checked: line numbers run in order, LINE\_COUNT correct, CRLF endings kept, no missing jump labels, remarks within 32 and register comments within 16 characters.
- Register workbook compared cell by cell with the original: R[32] to R[36], R[54], PR[12] and the Programs tab are updated correctly, with nothing lost. Page images are readable.
- Message claims checked: 22 mm post clearance (181.5 - 41.5 - 118), 480 parts in 40 trays, C212 count problem after an abort, and the LH sketch angle conflict are supported by the files.

Inspector 2:

- Recomputed cutoffs from the snap trial without snap 15: LH 82.3/61.2 gives 72, RH 79.1/68.4 gives 74, face down 73.2/57.5 gives 65. All match.
- Pick window: 10+96+15=121 and 510-96-15=399. Matches.
- Worked out all 12 pockets per hand from the program logic and compared them with TD-318-L and TD-318-R, including the 22 mm row 2 shift and 180 degree turn. All match.
- Taught picks, pocket 1 positions, frames, payload 3, 0.40 s light settle and 150 mm approach against VS-C318: all match.
- Traced no find, low score, out of window, missed pick (retry with fresh snaps), face down and part lost paths: each reject counts once, light off, arm clear, then recirc.
- MAIN.LS compared with the original: recipe 3 call, R[54] zeroing and rev G are correct, nothing else in the logic changed.
- LS format: line numbers are sequential, LINE\_COUNT matches in both files, CRLF kept, comments within 16 and remarks within 32 characters.
- Workbook compared cell by cell with the original: new R, PR and Programs entries are correct, no original data lost, page images readable.
- Post clearance claim: 31.5+150-41.5-118 = 22 mm. Correct.
- Traced the message's tray count advice against the program: the step for an abort while waiting on a full tray is wrong for the other nest.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Score cutoffs from the snap trial, half way between lowest right find and highest wrong find, leaving out snap 15 (ring light out): model 1 LH (82.3 + 61.2)/2 = 71.75 -> 72; model 2 RH (79.1 + 68.4)/2 = 73.75 -> 74; model 3 face down (73.2 + 57.5)/2 = 65.35 -> 65. Each is held in its own register loaded at the top of the program. A find under cutoff is re-snapped, three snaps maximum, then R[51] and recirc.
   - The work **agrees**
2. Pick window on found Y is 121 to 399 mm: rails at 10 and 510, swing radius 96 plus 15 clearance = 111 each side. Outside it: no pick, R[52], recirc.
   - The work **agrees**
3. LH places in UF2, pockets 1-12 in fill order: pockets 1-4 X 105/280/455/630 Y110 R90; pockets 5-8 X 127/302/477/652 Y300 R-90; pockets 9-12 X 105/280/455/630 Y490 R90. Z 31.5 throughout.
   - The work **agrees**
4. RH places in UF3: pockets 1-4 X 150/325/500/675 Y110 R-90; pockets 5-8 X 128/303/478/653 Y300 R90 (row 2 shifts 22 toward pin A, opposite to LH); pockets 9-12 X 150/325/500/675 Y490 R-90. Z 31.5 throughout.
   - The work **agrees**
5. Position data: P LH pick UF1 318.6, 247.3, 41.5, 180, 0, -14.2; RH pick UF1 309.9, 262.4, 41.5, 180, 0, 171.3; pocket 1 LH UF2 105, 110, 31.5, 180, 0, 90; pocket 1 RH UF3 150, 110, 31.5, 180, 0, -90. Both picks use VOFFSET,VR[1]. Approach/depart is a tool offset of Z -150 (C212 uses -120) in a spare PR, so PR[11] stays unchanged.
   - The work **agrees**
6. Other C318 differences from C212: VP\_C318, 0.40 s light settle (not 0.20), PAYLOAD[3] with part, tray full at 12 (not 10), rows and columns from MOD/DIV 4 (not 5).
   - The work **agrees**
7. Model 3 (face down) with a good score goes straight to recirc without a pick and adds one to its own new count in a spare register R[54]-R[56]. Missed pick gets one full retry with three fresh snaps, then R[53] and recirc.
   - The work **agrees**
8. MAIN: recipe 3 calls C318\_VPK in the SELECT, the new face-down count is zeroed with the others on DI[109], rev goes from F to G. Workbook shows the new R and PR entries, C318 window values, the C318\_VPK program and recipe status.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
