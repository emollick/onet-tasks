# Plan the switchboard bus bar run

[All jobs](../../../README.md) › [Production](../../README.md) › [Cutting, Punching, and Press Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10132

> **O\*NET task:** Plan sequences of operations, applying knowledge of physical properties of workpiece materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the cutting, punching and bending sequence for eight switchboard bus parts in copper, aluminum and glass polyester, with process sheets, a cut plan and a run sheet. |
|:---|:---|
| Employer (invented) | Dutch Point Switchboard Co., Hartford, CT |
| To hand over | Excel workbook with eight process sheets, a cut plan and a run sheet |
| Time a person needs from scratch | **10 hours** (three estimates: 8, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jennifer Harvey <jharvey@dutchpointswitchboard.com>  
> **To:** Wayne Rivera <wrivera@dutchpointswitchboard.com>  
> **Date:** Friday, December 11, 2026, 10:42 AM  
> **Subject:** FW: 26-418 bus released, rev B
>
> Wayne,
>
> 26-418 is yours to plan. Ethan's release is below. I want the package by 7:00 Monday. Duane starts shearing at 7:30 and will run it as written.
>
> Send me one Excel workbook, 26-418_process_sheets.xlsx, built on the blank forms:
>
> - FM-22 process sheets for all eight parts, -01 through -08. Every operation in order, with station, tooling, stops and calculated tons. Hole table filled in from End A of the flat.
> - One FM-24 cut plan for the job, with lots.
> - One FM-23 run sheet for the job, in the order you want it run. No more tool changes than the parts require.
>
> Fill them in the way Duane did 26-397-04. I do not want to see "set at machine" or "see drawing." Where a hole has to wait for a bend, the sheet says which bend and why. Where bend order matters, the sheet says that too.
>
> I will read every sheet before it goes to the floor.
>
> Jennifer
>
> ---------- Forwarded message ----------  
> **From:** Ethan Goldberg  
> **To:** Jennifer Harvey  
> **Cc:** Layla Campbell  
> **Date:** Friday, December 11, 2026, 9:18 AM  
> **Subject:** 26-418 bus released, rev B
>
> Jennifer,
>
> Drawings and bus schedule for 26-418 are released at rev B. This is the replacement section for Trumbull Street.
>
> All bar has to be on the plater's truck Thursday the 17th. Nothing gets cut, punched or bent after tin.
>
> Layla wants the first finished piece of -03 and of -05 on her bench before the rest are bent. The web on -03 is the tight one, since that part lands on the breaker stabs.
>
> Tim counted stock this morning and the count is attached.
>
> Ethan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-418\_bus\_drawings\_revB.pdf](inputs/26-418_bus_drawings_revB.pdf) · PDF, 32 KB
- [26-418\_bus\_schedule\_revB.xlsx](inputs/26-418_bus_schedule_revB.xlsx) · Excel workbook, 7 KB
- [BM-1\_capacity\_and\_tooling.xlsx](inputs/BM-1_capacity_and_tooling.xlsx) · Excel workbook, 8 KB
- [FM-22\_23\_24\_blank.xlsx](inputs/FM-22_23_24_blank.xlsx) · Excel workbook, 9 KB
- [FM-22\_26-397-04\_filled.xlsx](inputs/FM-22_26-397-04_filled.xlsx) · Excel workbook, 7 KB
- [SP-07\_bus\_fabrication\_rev6.docx](inputs/SP-07_bus_fabrication_rev6.docx) · Word document, 38 KB
- [bend\_log\_BM-1.csv](inputs/bend_log_BM-1.csv) · CSV table, 3 KB
- [stock\_2026-12-11.xlsx](inputs/stock_2026-12-11.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-418\_process\_sheets.xlsx](output/26-418_process_sheets.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jennifer,
>
> The 26-418 workbook is ready for your read: eight process sheets, then the cut plan, then the run sheet.
>
> **Your call before Monday: the barrier sheet.** The GPO-3 was 48 F in Bay 4 at count. It needs 24 hours indoors and 65 F or above before it is sheared or punched. The run sheet has it coming in at 7:30 Monday, so -08 can't be cut before 7:30 Tuesday. If someone brings one sheet of G-118 in today, that wait is gone. It runs last either way.
>
> **Check these when you read:**
> - **-04, holes after a bend:** Rev B shortened leg A to 4.000. That puts the second hole row .594 from the web, and the rule is .750. The order is bend leg A, punch that row on the offset die block, then bend leg C. If leg C goes first, it hits the ram when leg A is bent, and it would also hit the punch pedestal.
> - **-05, holes after the bend:** The row 2.000 from leg A is 1.344 from the inside face, and the rule is 1.500. It waits for the bend and also needs the offset die block.
> - **-03, the tight web:** The second bend stops on the formed face of leg A, not on End C. That keeps length error out of the 3.000 +/-.03.
> - **-03 and -06, burr side:** The bar gets turned over between hole groups, because the inside of the bend changes faces.
> - **-08, blank width:** I held the 14.000 to +/-.03, tighter than the drawing. The fence only reaches 5 in., so the holes are gauged from both long edges.
>
> **First pieces for Layla:** The first -03 goes to her early, and Duane keeps running other copper while she checks it. On -05 there is nothing else to run, so the job waits for her release.
>
> **Tool changes:** Punch 7, bend 4, counting the first tool into each station. Every one is a different setup the parts require.
>
> **Stock:**
>
> | Stock | Used | Free at count |
> |---|---|---|
> | 1/4 x 4 H02 copper | 7 | 8 |
> | 1/4 x 2 H04 copper | 1 | 3 |
> | 3/8 x 3 T6 aluminum | 2 | 4 |
> | 1/8 GPO-3 sheet | 1 | 5 |
>
> No held bar is used, and each part comes from one lot. That leaves one spare bar of 1/4 x 4, so there is little room for scrap on that size.
>
> **Form changes:** I added or removed rows to fit each part, and the run sheet is two pages. Calculated tons are for BM-1 only, per SP-07, so the SH-2 lines are blank.
>
> Wayne
>
> Files are in /work/output:
> - 26-418_process_sheets.xlsx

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

- **Nothing**. All eight parts, the cut plan and the run order are complete. The lengths, hole positions, bend stops and tonnages I recalculated match the drawings and shop rules. The shop can run it as written.
- **Nothing** (counts). All eight part sheets, the cut plan and the run sheet are complete. Lengths, stops, holes, tonnages, stock and bend order agree with the drawings and shop rules, so the operator can run it as written.
- **Nothing**. All eight parts, the cut plan and the run order are complete. The lengths, hole positions, machine stops, tooling, tonnages and stock I checked agree with the drawings and shop rules, so the floor can run it as written.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete package the shop can run as written: lengths, stops, tooling, tonnages, cut plan and run order all check out against the drawings and shop standard. It explains which holes wait for a bend and why bend order matters. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Flat lengths, stops, tons and hole positions check out, and each delayed hole or bend order is explained with the actual clearance. | Flat lengths, stops, tonnages and bend-before-punch sequencing are all correct, with the reason for each delayed hole written on the sheet. | Flat lengths, stops, tonnages, dies and bend order all check out, with clear reasons wherever a hole must wait for a bend. |
| What holds it back | Some remark cells are crowded with several instructions at once, so the operator must read carefully to pick out the critical one. | Some remarks and operation cells are packed with text, so the operator must read closely to pick out the key instruction. | Some operation and remark cells are crammed with several instructions, so the operator must read small, dense text carefully. |
| Why this grade | The operator could run this Monday as written. The numbers I checked match the drawings and shop rules, stock is nested without touching held bars, tool changes are minimal, and traps like the cold sheet are caught. | All eight parts, the cut plan and the run order are complete and correct. It catches traps most planners would miss at least one of, such as late holes, held stock and cold sheet. The operator could run it as written. | The operator could run this as written. The numbers I checked match the drawings, shop rules and bend log, the job uses the fewest bars and tool changes, and the tricky holes and bends are handled correctly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the lengths, stops, hole positions, tonnages, tooling, bend order, stock and tool changes against the drawings and shop rules, and they hold. The sheets are specific enough for the operator to run as written.
- **Nothing** (counts). All eight parts, the cutting plan and the running order are complete. The lengths, hole positions, machine settings and stock I checked agree with the drawings and shop rules, so the operator can run it as written.
- **Nothing**. Lengths, hole positions, bend stops, tonnages, stock and tool changes agree with the drawings and shop rules wherever I checked. The bend-before-punch steps are explained, and the operator can run the sheets as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is complete and can go to the shop floor. Lengths, stops, tooling, tonnages, hole timing, bend order, stock use and run order all check out against the drawings and shop standard, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It correctly catches the holes that must wait for a bend, and gives the bend order, stops, tooling and reasons the operator needs. | Flats, stops, tons and bend order check out on every part, including the holes on -04 and -05 that must wait for a bend. | It catches every hole that must wait for a bend, picks the right die block, and explains the bend order with correct stops and tonnages. |
| What holds it back | Some operation and remark cells are dense, so the operator must read carefully to pick out the key warnings. | Some remarks are dense, and the long run sheet makes the operator follow many split steps across two pages. | Some remarks boxes are crowded, and the two-page run sheet takes careful reading on the shop floor. |
| Why this grade | All eight parts, the cut plan and the run order are complete, and the figures I checked are right. It handles the awkward bends, tight tolerance, stock limits and cold barrier sheet that many planners would partly miss. | The operator could run this as written. The dimensions, tooling, stock use and sequence I checked hold up, the hard traps are caught and explained, and the cover note flags the cold barrier sheet in time to act. | The lengths, stops, tonnages, lots and tool changes I checked against the drawings and shop rules hold up. The hidden traps are caught and explained, so the operator could run it as written. Most planners would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Flat lengths for all parts recalculated from the rev B drawings and latest good bend-log deductions (.450, .500, .820, +.040 offset): all match.
- Every hole X and Y position, flat, recalculated from End A: all match. Stops given from End B or End C agree with the table.
- 2t+R check on every hole row: only -04 row 2 (.594 against .750) and -05 row 3 (1.344 against 1.500) must wait for a bend. The sheets say so and give the bend and the reason.
- Die block clearance: ODB fits both late rows and SDB does not. -04 row 2 has to go in between bend 1 and bend 2 to clear the pedestal, and it is sequenced that way.
- -04 bend order and the .40 ram clearance worked out by geometry at 91.5 deg: about .40 with leg A first, and leg C first hits the ram. Claim holds.
- -03 web is gauged 2.775 from the outside face of leg A. Die clearance of 1.275 is right, and burr faces on the Z are right.
- Nose, V die, punch and die choices checked against SP-07 and the tooling rack: all correct.
- Punch, shear and bend tons recalculated with the SP-07 formulas: all match to 0.1. Offset tons of 12 match the log.
- Bend stops and test-piece leg lengths T1 to T4 recalculated: all match.
- Cut plan: trim, parts used, drops and 3 in. clamp hold-back check out. 7, 1 and 2 bars is the minimum, no held stock is used, and lots and tempers are right.
- GPO-3 layout, squaring trims, drops, .443 die, fence limit and 24-hour warm-up checked: correct.
- Run sheet: every process-sheet operation appears with the right quantity and in a workable order. Copper, aluminum and GPO-3 are kept apart, and first pieces of -03 and -05 are held for QC.
- Tool changes counted: 7 punch and 4 bend setups, each one needed. Matches the sheet and the message.
- All 11 pages rendered and read: nothing cut off or overlapping.
- Message claims on stock, tool changes, hole distances and the barrier wait compared with the files: all true.

Inspector 2:

- Flat lengths for all eight parts, reworked from the drawings and the latest good bend log entries: 58.000, 38.300, 13.600, 18.600, 25.680, 16.040, 48.500 and the 26.000 x 14.000 blank. All match.
- Every hole X and Y from End A, and every End A, End B and End C stop, against the rev B drawings: all match, and all are inside the station stop ranges.
- Nose, V die, deduction and program angle per material: .250/1-1/2 at .450 and 91.5, .375/2 at .500 and 93.0, .750/3 at .820 and 94.5, OT-25 at +.040. All are the right choices, and the cracked-bend log entries were avoided.
- Bend stops 4.025, 4.775, 2.775, 3.775, 5.775, 4.090, 5.020 and 2.750: all correct with the deduction split evenly.
- Hole-to-bend distances against 2t + R: all correct. Only -04 row 2 (.594) and -05 row 3 (1.344) need to wait, and both sheets say which bend and why.
- Offset die block reach: flat metal available is .625 on -04 and .875 on -05 against the 9/16 needed. The standard block does not fit either one.
- -04 bend order and ram clearance worked by geometry: .397 at a 91.5 degree bend, against the .40 stated. Bending leg C first does hit the ram.
- -03 second bend die clearance: 1.275, as stated.
- Calculated tons for every shear, punch and bend line: all match the SP-07 formulas to 0.1. OT-25 at 12 tons matches the log.
- Die choices against clearance: .593, .468, .608, .443 and .593 x .905 are all the nearest on the rack.
- Burr side and turn-over on -03 and -06 against the drawing views: correct.
- Cut plan sums, drops, 3 in. clamp limit, test pieces, lots, held stock and piece counts: all correct. Seven bars of 1/4 x 4 is the minimum.
- GPO-3 sheet layout, trims and drops: correct, and 5 per sheet is right.
- Run sheet against the process sheets: every operation on all eight parts appears once, in a workable order, with the QC holds and the copper, aluminum, GPO-3 blocks in place.
- Tool change count: 7 punch and 4 bend agrees with the Y marks and is the minimum the parts require.
- Message claims on stock, tool changes, GPO-3 warm-up and hole waits: all agree with the workbook and inputs.
- Seven of the 11 page images viewed (-03, -04, -05, -07, -08, the cut plan and both run sheet pages are covered): readable, with no lost content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bend tooling follows from SP-07 and the rack: C110 H02 1/4 takes .250 nose, 1-1/2 V, deduction .450, 91.5 deg; C110 H04 1/4 takes .375 nose, 2 V, deduction .500, 93 deg; 6101-T6 3/8 takes .750 nose, 3 V, deduction .820, 94.5 deg. The offset tool OT-25 adds .040 to the flat.
   - The work **agrees**
2. Flat lengths are the outside dimensions less one deduction per bend: -01 58.000, -02 38.300, -03 13.600, -04 18.600, -05 25.680, -06 16.040, -07 48.500. Barrier -08 is 26.000 x 14.000.
   - The work **agrees**
3. Two hole rows must wait for a bend under the 2t + R rule. On -04 leg A, the row at 2.875 from End A is .594 from the inside face and needs .750. On -05 leg B, the row at 2.000 from the outside bend face is 1.344 and needs 1.500. Both are punched on the offset die block with the formed leg hanging down. The -05 stop is 20.000 from End B and the -04 stop is 2.875 from End A. All other holes are punched flat.
   - The work **agrees**
4. -04 order is shear, punch flat holes, bend leg A (stop 3.775 from End A), punch the two inner leg A holes, then bend leg C (stop 9.275 from End C). Leg C first would strike the ram at the second bend (9.25 inside leg against about 4.4 of clearance), and with both bends made the U will not go over the solid pedestal.
   - The work **agrees**
5. Bend stops: -02 4.025, -03 first bend 4.775, -05 4.090, -07 2.750, all from End A. The -06 tool center is 5.020 from End A. The second bend on -03 is gauged 2.775 off the formed face because the 3.000 web is held to +/-.03. First finished pieces of -03 and -05 stop at QC before the rest are bent.
   - The work **agrees**
6. Dies are .593 for 9/16 in 1/4 copper, .593 x .905 for the slots, .468 for 7/16 in 1/4 copper, .608 for 9/16 in 3/8 aluminum and .443 for 7/16 in GPO-3. Calculated tons: 9/16 holes 5.7 in H02, 6.2 in H04 and 6.6 in aluminum; slots 7.8; 7/16 holes 4.8 in H04 and 1.2 in GPO-3; bends 4.7, 2.1 and 3.0 for H02, H04 and T6; shear 13.0, 7.0 and 11.3 (11.25); offset 12.
   - The work **agrees**
7. New stock needed is 7 bars of 1/4 x 4 H02 (908.84 in. of parts at 140.5 usable per bar, 8 bars free), 2 bars of 3/8 x 3 T6 (5 pieces per bar), 1 bar of 1/4 x 2 H04 and 1 sheet of GPO-3 for all four barriers. One layout: two bars of two -01 and one -04, two of two -01 and one -06, two of three -02 and one -06, and one of six -03 and two -06.
   - The work **agrees**
8. The fewest setups are 7 at the punch station and 4 at the bend station. Copper and aluminum run in separate blocks with a wipe-down between and separate deburr stations. GPO-3 runs last, after the bar is wrapped and the sheet has had 24 hours indoors from Bay 4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
