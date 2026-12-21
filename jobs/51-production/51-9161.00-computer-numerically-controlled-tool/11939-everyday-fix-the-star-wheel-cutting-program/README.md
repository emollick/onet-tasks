# Fix the star wheel cutting program

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › everyday assignment for O\*NET task 11939

> **O\*NET task:** Modify cutting programs to account for problems encountered during operation, and save modified programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a two-part CNC milling program to cure every problem found on its first run, and update the setup sheet so the operator can run the remaining blanks. |
|:---|:---|
| Employer (invented) | Shoreham Change Parts, Minneapolis, MN |
| To hand over | Revised CNC program (.nc) and updated setup sheet (Excel) |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#vf4-jobs** · Shoreham Change Parts · Friday, March 13, 2026
>
> **Karen Hollis** 8:12 AM  
> Logan. Billy ran O04127 Rev A last night, first piece on the Stinson Street star wheels. One wheel is scrap and the other is a setup piece. His run log and inspection sheet are in the job folder with the program, setup sheet, drawing and our program rules.
>
> **Karen Hollis** 8:14 AM  
> I need Rev B from you. Every problem in Billy's log gets fixed in the code, not with a knob or an offset at the machine. If the same fault is sitting somewhere else in the program, fix it there too. Edit the program we have. Don't repost it, and leave alone what ran right.
>
> **Billy Wong** 8:19 AM  
> I mic'd the 4 blanks we have left, numbers are at the bottom of the log. T6 never ran, so nobody has seen that part of the program cut yet.
>
> **Logan Morrison** 8:26 AM  
> How do you want the wheels held at the end? Tabs, or stop and bolt them down through the hub?
>
> **Karen Hollis** 8:29 AM  
> Tabs. I don't want anyone reaching in there mid-program. On the lands only. Cans ride in the pockets and I won't have a tab scar in one.
>
> **Karen Hollis** 8:31 AM  
> Two files back to me today:
> 1. O04127_B.nc. The complete program, ready to load.
> 2. O04127_setup_sheet_RevB.xlsx. Same form, brought up to Rev B. Every number on it agrees with the program, and it tells Billy anything he has to do differently.
>
> Mark the edits the way the rules say. No separate write-up, the header is the record.
>
> **Karen Hollis** 8:33 AM  
> Billy loads Monday at 7 and runs all 4 blanks. Stinson Street gets 8 good wheels on the 20th and there is no spare sheet. He should not have to ask you anything or touch an override.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [O04127.nc](inputs/O04127.nc) · machine code (G-code), 6 KB
- [O04127\_run\_log\_03-12-26.docx](inputs/O04127_run_log_03-12-26.docx) · Word document, 37 KB
- [O04127\_setup\_sheet\_RevA.xlsx](inputs/O04127_setup_sheet_RevA.xlsx) · Excel workbook, 56 KB
- [Program\_rules\_2026.pdf](inputs/Program_rules_2026.pdf) · PDF, 3 KB
- [SW-8-211-U\_RevA\_drawing.pdf](inputs/SW-8-211-U_RevA_drawing.pdf) · PDF, 11 KB
- [SW-8-211-U\_first\_piece\_inspection.xlsx](inputs/SW-8-211-U_first_piece_inspection.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O04127\_B.nc](output/O04127_B.nc) · machine code (G-code), 10 KB
- [O04127\_setup\_sheet\_RevB.xlsx](output/O04127_setup_sheet_RevB.xlsx) · Excel workbook, 399 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Karen, Rev B of the program and the setup sheet are done. I backplotted the whole program in software at .785 and .768 thick, but not on the Haas. No tool hits a clamp, everything cuts through, and the wheels stay tabbed in the sheet to M30. The same check on Rev A shows Billy's C5 crash.
>
> Every problem in Billy's log is fixed in the code, and the header lists the edits as B1 to B9. Lines I didn't change are exactly as they were in Rev A. Datum, tool numbers, offset numbers and D05 are the same.
>
> **T6, which never ran:**
> - **Clearance:** it had the same Z.1 move through C5 that broke T5. It now crosses at Z2.0.
> - **Tabs:** T5 and T6 share the star contour, so I put the tabs in a separate T5 last-pass sub. The chamfer pass doesn't see them.
> - **Speed and feed:** it had the same 8000 RPM and thin chip that melted on T5, so I gave it the same 70/130 correction: S5600, F65. This is my call, not proven at the machine.
>
> **Hub bore:** the finish path is now 3.0068 diameter. Billy's bores averaged 2.9943 after resting, so this should land at 3.001. That comes from one blank, and an oversize bore can't be saved.
>
> **One thing to decide:** because of the hub and T6, I had Billy run blank #2 first. He rests it an hour and checks both hubs and the chamfer before cutting #3. He can trim tabs while he waits. If it's out, the sheet tells him to stop and get you. If you don't want the hold, delete step 11 and "Run blank #2 first" in step 3 on the sheet.
>
> **What's different for Billy, marked yellow on the sheet:**
> - All knobs go back to 100%, because his 70/130 is in the program now.
> - He touches off Z0 on every blank. They run .768 to .785, and the tabs depend on it.
> - Rev A has the same O-number, so he checks that the header reads REV B.
> - The whole sheet comes out with the wheels still tabbed in. He cuts and trims the tabs at the bench, on the lands only. I marked the tabs on the layout picture.
>
> Files are in output/:
> - O04127_B.nc
> - O04127_setup_sheet_RevB.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every fault in the run log is fixed in the program, including the part not yet run. Depths, tabs and bore size check out against the measured blanks and shop rules, and the setup sheet matches.
- **Nothing** (counts). Every fault in the operator's log is fixed in the code, including in the sections not yet run. Depths, speeds, holding tabs and hub size check out against the shop rules, and the setup sheet matches the program.
- **Nothing**. Every fault in the operator's log is fixed in the program, including the matching spots elsewhere. Depths, holding tabs, speeds and hub size check out against the shop's rules, and the setup sheet agrees and gives clear instructions.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The revised program fixes every problem in the run log, follows the shop rules, and matches its setup sheet throughout. No mistakes found. Changing the untested chamfer tool's speed and feed is a judgement call, but it is recorded and checked on the first blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every logged fault is fixed in the code and carried to its twin elsewhere, with depths and tabs that suit all four measured blanks. | Every logged fault is fixed in the code and carried to matching spots, including the chamfer tool that had never run. | Every logged fault is fixed in the code, including in the untested chamfer tool, with depths and tabs that suit all four blanks. |
| What holds it back | The program header packs its edit notes into dense, clipped lines that take some effort to read. | The header edit list is dense, and the setup sheet packs a lot of small text onto one page. | The header and run steps are dense, and the operator must wait an hour after the first blank before continuing. |
| Why this grade | The program can be loaded as is. Drill depths, tabs, hub size, speeds and clamp clearance all check out against the shop rules, and the setup sheet matches and tells Billy exactly what changes. Most would miss something. | Depths, tabs, speeds, clearances and bore size all check out against the shop rules and the measured blanks. Untouched code was left alone, and the setup sheet matches the program, so Billy can load and run it Monday. | Depths, speeds, tab sizes, hub correction and clearance moves all check out against the log and shop rules. Edits are marked, good code is untouched, and the setup sheet matches. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every fault in the operator's log is corrected in the program. Depths, speeds, tabs and hub size work out against the measurements and shop rules. The setup sheet agrees with the program and tells the operator what changed.
- **Nothing** (counts). Every fault in the operator's log is fixed in the program and marked as the shop rules require. Depths, tabs, clearances and bore size check out, and the setup sheet matches the program.
- **Nothing**. Every fault in the operator's log is fixed in the program, including the same faults elsewhere. Depths, tabs, clearances and bore size follow the shop rules, and the setup sheet matches. It can be loaded Monday.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The revised program fixes every problem in the operator's log, including the same clamp crash waiting in the last tool, and leaves everything else untouched. The setup sheet matches it throughout. No mistakes found; the untested chamfer speed change is openly flagged.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Fixes every logged fault in the code, including the same crash move and melting speeds hidden in the chamfer tool that never ran. | Fixes every logged fault in code, carries the same fixes into the untested chamfer tool, and keeps tabs off the can pockets. | Every logged fault is fixed in code to shop rules, including the same hidden faults in the never-run chamfer tool, with tabs kept out of it. |
| What holds it back | It adds a one-hour hold after the first blank that Karen did not ask for, though it flags this and says how to remove it. | It adds an hour's hold after the first blank, and the covering message is longer than someone who wanted no write-up needed. | It adds a stop-and-check hold after the first blank that Karen did not ask for, and the header edit list is dense. |
| Why this grade | Depths, tabs, speeds, clearances and hub size all check out against the shop rules and measured blanks. Untouched lines stayed untouched, the setup sheet matches the program, and most machinists would have missed something here. | Depths, tabs, speeds, clearances and hub size all check out against the shop's rules and measurements. Untouched code stayed untouched, the setup sheet matches the program, and unproven points are openly flagged. Most professionals would miss something here. | Depths, tab sizes, speeds and bore correction all check out against the blanks and shop rules. The setup sheet matches the program, and the untested section was fixed too. Most machinists would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Line-by-line diff of Rev A against Rev B: only the intended lines changed, and every changed or added code line carries a B number. Old rev line kept, datum, tool and offset numbers and D05 unchanged.
- Through depths recalculated for blanks .768 to .785. End mill Z-.805 is .020 past the thickest and .037 into the spoilboard. The 9/32 drill at Z-.89 and the F drill at Z-.883 clear full diameter by .0205 and .0208. Points go .122 and .115 past the thinnest. All within the rules.
- Drill cycles: all G73 changed to G83, and the .25 peck is under both drill diameters. OK.
- Ran my own toolpath simulation of both programs. Rev A hits strap C5 with T5 and with T6. Rev B has no hits against C5 or C6, and every G54/G55 move and first approach is at Z2.0.
- Arc check on every G02/G03: worst start/end radius mismatch is .0001. New hub lead-in and tab arcs close correctly.
- Tabs: 4 per wheel at 22.5, 112.5, 202.5 and 292.5 degrees, mid-land. Narrowest width is .300 after the cutter, thickness .057 to .074. T5 last pass only, and the T6 contour is separate. OK.
- Speeds and feeds: T5 S5600 with F26/F52/F78 equals the 70/130 override on 8000 and 20/40/60. No old values left in the T5 or T6 paths.
- Hub bore: rested average 2.99425, path 3.0068 diameter, expected 3.001, mid-tolerance. The T6 hub path follows it and keeps the .030 chamfer with D06 .1400.
- Setup sheet checked against the program: every RPM, feed, depth, cycle, tab and clearance figure agrees. Yellow marks match the real changes, the layout picture shows the tabs on the right lands, and it prints on one page.
- Message claims (bore average, crash found in Rev A, unchanged lines, T6 sharing the C5 fault) checked and true.

Inspector 2:

- Diffed Rev B against Rev A: every changed or added line carries an edit number, unchanged lines are identical, and the CRLF and % format is kept.
- Ran both programs through a simple motion simulator. Every G54-G55 move in Rev B is at Z2.0 for all tools. Rev A shows the Z.1 crossing that hit C5, and T6 had the same move. All arcs close.
- Through depths against blanks .768 to .785: T5 at -.805 is .020 past the thickest and .037 into the spoilboard. T2 needs -.8895 and gets -.89. T3 needs -.8822 and gets -.883. Drill points reach .122 at most. All are inside rule 5.
- Drilling: G83 Q.25 on both drills at both wheels, and the peck is under one drill diameter (.257 and .281). Meets rule 6.
- T5 speeds and feeds: 8000 x .7 = 5600, and 20/40/60 x 1.3 = 26/52/78. No old T5 feeds are left in any sub. T6 has S5600 with F26 and F65, and the message says this is a judgment call.
- Tabs: 4 at 22.5, 112.5, 202.5 and 292.5 deg, all inside the lands and clear of the R.125 corners. Width left is .300. Thickness is .057 to .074 on the four blanks. They are on the last pass only and T6 does not call that sub. Meets rule 7.
- N7100 contour follows the same path as N7000, with matching endpoints and centers. Pocket and tab comments are right.
- Hub bore: average shrink from the four readings gives 2.99425, so the path needed for a 3.001 bore is 3.00675. The program cuts 3.0068. Lead-in and lead-out arcs are right, and D05 is unchanged as rule 3 requires.
- T6 chamfer: D06 .1400 at Z-.1 with a pointed 90 deg tool gives .030 on the profile and about .030 to .033 on the hub, within .030 +/-.010.
- Setup sheet Rev B: depths, RPM, feeds, cycles, clearance, tabs, blank sizes and rev block agree with the program. All changed values are marked yellow. Tab positions on the layout picture match the code.
- Message claims about edits, datum, offsets, hub math, T6 and the blank #2 hold agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Clearance: every move between G54 and G55 goes up to Z2.0 or higher (strap .50, studs 1.40 above blank). Two moves at Z.1 cross clamp C5 in Rev A: the T5 profile move that crashed, and the identical T6 chamfer move that never ran. Under the rules all G54/G55 moves on T1, T2, T3, T5 and T6, and the first approach after each tool change, also go to Z2.0.
   - The work **agrees**
2. Drilling: both G73 blocks on T2 and both on T3 become G83 with full retract, peck no more than one drill diameter (Q.25 is acceptable).
   - The work **agrees**
3. End mill through depth: thickest remaining blank .785 + .020 = Z-.805, replacing Z-.77 in three places: hub bore second level, window sub N5200, and last profile pass. Under the thinnest blank (.768) that is .037 into the spoilboard, inside the .060 limit. Counterbore depth stays Z-.300.
   - The work **agrees**
4. Drill depth: full diameter to .805 plus 118 degree point. T2 (.281, point .084) about Z-.89, T3 (.257, point .077) about Z-.882. Point is about .12 into the spoilboard under the .768 blank, inside the .150 limit.
   - The work **agrees**
5. Tabs: 4 per wheel, 90 degrees apart, on lands only, last T5 pass only. Z over the tab must lie between about -.705 and -.718 to leave .050 to .080 on blanks from .768 to .785 (Z-.71 leaves .058 to .075). The raised move must be at least about .75 long at cutter center (.250 + .499 cutter). Each land gives about 1.42 at cutter center, so it fits. The lead-in land at 67.5 degrees is best avoided.
   - The work **agrees**
6. Contour sub N7000 is shared by the T5 profile passes and the T6 chamfer, so tabs go in a separate last-pass contour (or equivalent), leaving the T6 chamfer and the first two T5 passes free of Z lifts.
   - The work **agrees**
7. T5 speed and feed: S8000 x 70% = S5600; F60 x 130% = F78, F40 x 130% = F52, F20 x 130% = F26, on every T5 feed including plunges, windows, counterbores and hub finish. T6, T1, T2 and T3 speeds and feeds do not change.
   - The work **differs, and the work is right**: T5 matches. T6 also slowed to S5600/F65: same RPM, thin chip, never proven; a defensible call, openly flagged.
8. Hub bore: average measured 2.99425, target mid-tolerance 3.001, so diameter grows about .0068 and the finish path radius goes from 1.5000 to about 1.5034, with lead-in and lead-out arcs adjusted to match. D05 is not changed because the pockets cut with it are on size.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
