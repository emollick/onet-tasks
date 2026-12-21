# Program the gasket path for a window door

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › everyday assignment for O\*NET task 16585

> **O\*NET task:** Develop robotic path motions to maximize efficiency, safety, and quality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the robot program and path sheet for pouring two foam gasket beads on a new stainless enclosure door, within a 30-second robot time. |
|:---|:---|
| Employer (invented) | Meramec Enclosure Company, St. Louis, MO |
| To hand over | FANUC robot program (.LS) and Excel path sheet with numbered plot |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **8 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Li, Automation Supervisor <kli@meramecenclosure.com>  
> **To:** Zachary Simmons <zsimmons@meramecenclosure.com>  
> **Date:** Friday, December 11, 2026, 10:06 AM  
> **Subject:** Gasket path for the new window door, 41-2420-W
>
> Hi Zach,
>
> Thanks again for staying with Cell 3 on Wednesday night. Steven said second shift ran like a dream afterwards.
>
> I have a nice one for you today. Curtis released Rev B of the 24 x 20 window door, and it needs a dispensing program for Cell 3. It gets two poured beads, the door gasket and a smaller one around the window. Could you write the program offline and make up the path sheet to go with it?
>
> Please send me:
>
> 1. **DR2420W.LS**, the complete program, ready to load from USB
> 2. **PATH-DR2420W.xlsx**, the path sheet, laid out like the DR1616 one, with the numbered plot on the second tab. Leave the floor sign-off results blank and we'll fill them in at the cell.
>
> I've attached the drawing and CAD file, Charlotte's gasket work instruction, the Cell 3 card, and Jordan's DR1616 program and path sheet, which are a good pattern for how we set these up. DR1616 has only the one bead, so the window and the change between beads will be new.
>
> The line is balanced at 30 seconds of robot time for this door, HOME to HOME, so please keep the estimate at or under that.
>
> Steven and I will dry-run it Monday morning with the head empty, and Charlotte has the first article booked for Tuesday. If I can have both files by the end of today, that gives me time to look them over with a cup of coffee before we load anything.
>
> Thank you, Zach. I really appreciate the care you put into these.
>
> Karen
>
> Attachments:
> - 41-2420-W_revB.pdf
> - 41-2420-W_revB.dxf
> - WI-GSK-07_Poured_Gaskets_revE.docx
> - CRC-03_Cell3_Reference_revF.pdf
> - DR1616.LS
> - PATH-DR1616.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [41-2420-W\_revB.dxf](inputs/41-2420-W_revB.dxf) · CAD drawing (DXF), 42 KB
- [41-2420-W\_revB.pdf](inputs/41-2420-W_revB.pdf) · PDF, 41 KB
- [CRC-03\_Cell3\_Reference\_revF.pdf](inputs/CRC-03_Cell3_Reference_revF.pdf) · PDF, 51 KB
- [DR1616.LS](inputs/DR1616.LS) · LS file, 5 KB
- [PATH-DR1616.xlsx](inputs/PATH-DR1616.xlsx) · Excel workbook, 46 KB
- [WI-GSK-07\_Poured\_Gaskets\_revE.docx](inputs/WI-GSK-07_Poured_Gaskets_revE.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DR2420W.LS](output/DR2420W.LS) · LS file, 13 KB
- [PATH-DR2420W.xlsx](output/PATH-DR2420W.xlsx) · Excel workbook, 182 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Karen,
>
> The program and path sheet for the 24 x 20 window door are ready. The estimate is **27.3 s HOME to HOME**, against your 30 s limit. I checked the program's points against Curtis's CAD file and the path sheet. It hasn't been loaded on a controller or simulated, so Monday's dry run is its first real test.
>
> | Bead | Order | Recipe | Speed | Pour time | Expected weight |
> |---|---|---|---|---|---|
> | W, window | 1st | 2 | 160 mm/s | 5.8 s | 7.0 g |
> | D, door | 2nd | 1 | 150 mm/s | 14.3 s | 30.1 g |
>
> Both joints are on the bottom runs, at the middle of the door.
>
> **Different from DR1616**
> - **Recipe change between beads:** after the window bead, the robot waits for SHOT ACTIVE to go off and then calls recipe 1. It lifts, moves to the door bead, and waits for RECIPE READY before dropping.
> - **Recipe change at the start:** each door ends on recipe 1, so the next one has to change back to 2 at HOME. I allowed the full 1.5 s for that in the estimate. The program checks RECIPE READY at HOME and again above the window, in case the signal is slow to drop.
> - **Full stop after each lift:** P18 and P48 are FINE instead of CNT50. Z 80 is only 3 mm above the minimum travel height, so the nozzle reaches full height before it moves sideways.
>
> **To watch on Monday**
> - **Latch jog, P25 to P36:** two of the straights there are only 6 mm long. If the robot slows down, the bead will be heavy at that spot.
> - **Window studs:** the nozzle passes 6.3 mm from them, and the minimum is 5 mm.
>
> **To settle with Charlotte before Tuesday**
> - **How will she weigh each bead?** Her instruction calls for a weight before and after each one, but the program pours both without stopping. Pausing longer than 10 s between beads triggers a purge. I suggest pouring the window bead alone on a scrap door, stopping at P18, and then running the first article complete. The total for both beads should be about 37.1 g.
>
> The sign-off results are blank, with separate weight and size lines for each bead.
>
> Zach
>
> Files are in output/:
> - DR2420W.LS
> - PATH-DR2420W.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both bead paths match the drawing, and the speeds, heights, joints, bead order and recipe change follow the instructions. Estimated robot time is 27.3 seconds against a 30-second limit. The planned dry run can go ahead with these files.
- **Nothing** (counts). The programmed path matches the drawing, follows the gasket and cell rules, and agrees with the path sheet. Estimated robot time is 27.3 seconds against the 30-second limit. It is ready for Monday's planned dry run.
- **Nothing**. Both bead paths match the drawing. Speeds, heights, valve timing, recipe change and pour order follow the shop's rules. The sheet agrees with the program, and the estimate is 27.3 seconds against a 30-second limit.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program and path sheet are ready for the dry run. Both gasket paths match the drawing, speeds, heights and signals follow the shop's rules, the two files agree point for point, and the 27.3-second estimate is under the 30-second limit. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Both bead paths, speeds, heights and the recipe change between beads match the drawing, work instruction and cell card, with no error found. | Every bead point matches the CAD file, and the new recipe change between beads is sequenced safely with the right waits. | Every bead point matches the CAD file, and the change between beads waits for foam off and recipe ready before pouring again. |
| What holds it back | It has no short note pointing Karen to the new recipe-change logic or what to watch in the dry run. | No short note tells Karen about choices to watch at dry run, such as the repeated recipe-ready wait and changing recipe during run-out. | Point labels are crowded on the plot around the joints and corners, and no short note points out the new logic for review. |
| Why this grade | The program looks ready to load and dry-run. It pours the window first, waits safely before changing recipe, clears the studs and takes an estimated 27.3 seconds against a 30-second limit. Most technicians would slip somewhere. | The program follows the drawing, gasket instruction and cell card throughout, pours the inner bead first, and estimates 27.3 seconds against a 30-second limit. Most technicians would slip somewhere on the new two-bead changeover or the latch jog. | Coordinates, heights, speeds, valve timing, bead order and joint placement all follow the drawing and work instruction. The estimate is 27.3 seconds against a 30-second limit. Many professionals would slip somewhere; this is ready to dry-run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The robot program matches the drawing, gasket instruction and cell rules, agrees with the path sheet, and is under 30 seconds. The poor weighing tip is only a suggestion in the message, still to be settled with Charlotte.
- **Nothing** (the middle answer). Both files match the drawing, the gasket instruction and the cell card, and the time is under 30 seconds. The flawed weighing tip is only a suggestion to discuss before Tuesday; Monday's dry run goes ahead unchanged.
- **Nothing**. The program and path sheet match the drawing, gasket instruction and cell card, and come in under 30 seconds. The poor weighing tip is only a suggestion in the message, left to settle with Charlotte; neither file depends on it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Rewrite the weighing suggestion in the message: after the window bead lifts clear, end the program, send the robot to HOME and release the door for weighing.
- **8 minutes** (counts). Rewrite the message's weighing advice so that, after the window bead, the robot lifts and goes straight to HOME over the purge cup, releasing the door for weighing.
- **8 minutes**. Rewrite the weighing suggestion in the message so the robot pours the window bead, lifts, and goes straight to HOME over the purge cup, saying which program lines to run.

### Confirmed mistakes

Mistakes that matter:

1. The message suggests stopping at point P18 to weigh the window bead alone. That parks the nozzle over the fresh bead, where the cell purges foam after 10 seconds idle, spoiling the weight. The robot should return to HOME, over the purge cup. *(reasoning or advice)*

The verdict: The program and path sheet are sound: path, speeds, heights, signals and the 27.3-second estimate all check out against the drawing and cell documents. The one fault is the message's weighing suggestion, which would leave the nozzle over the wet window bead and trigger a purge.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The program follows both gasket lines in the CAD file exactly and handles the new recipe change between beads correctly, within the time limit. | Every path point matches the CAD file, and the new recipe change between beads is sequenced safely within the 30-second limit. | The program is right throughout: both bead paths match the CAD file, with correct heights, speeds, valve timing and a safe recipe change between beads. |
| What holds it back | The message suggests stopping at P18 to weigh the window bead, where the idle head would purge foam onto the door. | The message suggests stopping over the fresh window bead to weigh it, where an automatic purge could drop foam and spoil the weight. | The message suggests stopping at P18 to weigh the window bead, which parks the nozzle over fresh foam where an automatic purge would spoil it. |
| Why this grade | Both files are ready for Monday's dry run: path, speeds, valve timing and recipe changes match the drawing and shop rules. The one bad tip affects an optional scrap-door trial, not the program itself. | The program and path sheet are correct, complete and ready for Monday's dry run, with useful warnings. The one bad tip concerns a trial on a scrap door, sits only in the message and is easily corrected. | Both files are complete, correct and ready for Monday's dry run, at 27.3 seconds against the 30 allowed. The one poor suggestion concerns a scrap-door weighing trial, not the program, and is easily corrected beforehand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted all DXF bead geometry to UF3 (X = dxf Y, Y = -dxf X, x25.4): every tangent, via and corner centre/radius in DR2420W.LS matches the CAD and drawing Rev B, including the latch jog
- Closed loops recomputed from the program points: W 921.58 mm, D 2142.60 mm; both match the sheet
- Speeds 160 and 150 mm/s, pour times 5.8 and 14.3 s, and weights 7.0 and 30.1 g recomputed correctly; bead D closes well inside the 35 s cream time
- Nozzle heights Z 7.9 and 9.9, 25 mm run-in, 8 mm overlap, 30 mm run-out with 20 mm rise, joint distance from corners, and Z 80 travel over the 52 mm pushers all meet WI-GSK-07
- Stud clearance recomputed at 6.3 mm, above the 5 mm minimum
- Signals and order: window poured first, SHOT ACTIVE off before recipe change, RECIPE READY waits, TB .09/.06 valve lag, ROBOT CLEAR and CYCLE COMPLETE all correct per CRC-03
- LS format compared with DR1616: header, 66-line count, CRLF endings, point comments at most 15 characters and remarks at most 30 characters are fine
- All 48 points compared between the LS file and the path sheet: no differences in coordinates or comments
- Robot time re-added from the cell card allowances: 27.3 s, under the 30 s limit
- Plot tab checked at full size: point numbers, orientation, studs and jog detail are correct and readable; sign-off results are blank as asked
- Message advice checked against the WI idle/purge rule: the suggested stop at P18 conflicts with it

Inspector 2:

- Converted all DXF centerline tangents and arc midpoints to UF3 (X = DXF y, Y = -DXF x, x25.4) and compared them with P4-P15 and P22-P45: every point matches within 0.002 mm, none missing
- Recomputed loop lengths from the DXF: W 921.6 mm, D 2142.6 mm; both match the sheet
- Recalculated speeds (160 and 150 mm/s), pour times, shot weights (7.0 g and 30.1 g) and the robot time (27.3 s): all correct and under 30 s
- Compared all 48 rows of the path sheet with the /POS data in the .LS: names and coordinates are identical
- Checked the .LS structure against DR1616: header, 66 lines, CRLF endings, comments 16 characters or fewer, remarks 32 or fewer, frame/tool/config all consistent
- Checked the WI-GSK-07 path rules: inner bead first, run-in 25 mm, overlap 8 mm, run-out 30 mm rising 20 mm, joint more than 50 mm from tangents, nozzle heights Z 7.9 and 9.9, valve lag .09/.06 s; all met
- Checked clearances: 6.3 mm from nozzle to window studs, about 10 mm to the flange, travel Z 80 against a 77 mm minimum; all OK
- Traced the recipe and signal sequence: SHOT ACTIVE off before the recipe change, RECIPE READY checked before each drop; OK
- Viewed the plot and sheet pages: point labels, detail inset and travel directions match the points; sign-off results are blank
- Checked the first-article advice in the message against the idle and purge rule and the HOME definition: found a problem

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Frame conversion: UF3 X = height from the door bottom edge x 25.4, UF3 Y = distance from the hinge edge x 25.4 (DXF x is negative toward the latch, so Y = -x). Bead D centerline runs X 15.875 to 600.075 and Y 15.875 to 498.475 mm; bead W centerline runs X 317.5 to 520.7 and Y 117.475 to 396.875 mm. Corner radii are 19.05 mm (D) and 25.4 mm (W).
   - The work **agrees**
2. Latch jog in bead D: the bead steps in from Y 498.475 to Y 466.725 mm, with its cross legs at X 269.875 and 346.075 mm and four 12.7 mm radius arcs (tangents on the latch side at X 257.175 and 358.775).
   - The work **agrees**
3. Bead speed = output / target weight: bead D 2.10 / 14.0 = 150 mm/sec on recipe 1; bead W 1.20 / 7.5 = 160 mm/sec on recipe 2. Speed is constant through corners with CNT100.
   - The work **agrees**
4. Nozzle height in UF3 = 1.9 mm sheet + standoff: Z 9.9 mm for bead D and Z 7.9 mm for bead W. Travel height is at least Z 77 mm (52 mm pushers + 25 mm); Z 80 as in DR1616 is fine. Tool stays at W 180, P 0, R 0.
   - The work **agrees**
5. Closed loop lengths: bead D 2142.6 mm (84.354 in), bead W 921.6 mm (36.283 in). With the 8 mm overlap, poured lengths are 2150.6 and 929.6 mm, pour times 14.3 s and 5.8 s, shot weights 30.1 g (27.1 to 33.1) and 7.0 g (6.3 to 7.7).
   - The work **agrees**
6. Order: window bead W first (inner), then door bead D, each with its joint on its own bottom run, at least 50 mm from a corner tangent (gun on and off within Y 192.9 to 321.5 for W and Y 84.9 to 429.4 for D). The head then never crosses a wet bead. The exact joint location and direction of travel are the worker's choice.
   - The work **agrees**
7. Signals: DO[12] on 0.09 s before gun-on and off 0.06 s before gun-off, 8 mm past gun-on; 25 mm run-in; 30 mm run-out rising 20 mm. Between beads wait for DI[22] off, set GO[2] from 2 to 1, and wait for DI[25] on before pouring. DO[14] goes off before entering the nest and on at HOME.
   - The work **agrees**
8. Robot time estimate from the cell card allowances is about 26 s HOME to HOME (1.2 + 0.4 + 6.2 + about 1.5 recipe change covering lift and travel + 0.4 + 14.7 + 0.4 + 1.2), under the 30 s limit. Nozzle clearance to the window studs at bead height is 6.3 mm, above the 5 mm minimum.
   - The work **differs, and the work is right**: 27.3 s adds 1.5 s for the recipe change back to 2 at HOME, which the program really waits for.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
