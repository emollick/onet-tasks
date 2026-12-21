# Convert a chip logic cell to Rev D

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21963

> **O\*NET task:** Compare logic element configuration on display screen with engineering schematics and calculate figures to convert, redesign, or modify element.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare five chip logic cells on screen with revised schematics, correct the layouts, size and draw one new cell, and update its placement. |
|:---|:---|
| Employer (invented) | Brookland Institute for Space Instruments, Washington, DC |
| To hand over | DXF cell library, Excel comparison and sizing workbook, placement CSV and one-page note |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Carter <acarter@brooklandinstruments.org>  
> **Date:** Thursday, November 12, 2026, 9:20 AM  
> **Subject:** CRANE-2 row control cells to Rev D
>
> Morning! I've been meaning to send you this since Tuesday, so sorry, it's a bit of everything.
>
> Jennifer's change notice (ECN-2231) is approved. The AOI22 in the row control block becomes an AOI221, and her Rev D schematics are in the folder. What's in the layout database is still Rev C, and I exported it to DXF for you last night. We're freezing mask data on the 20th and I'd like all five cells to be right before then, not only the new one.
>
> So please go through each cell on the screen against its Rev D sheet, device by device. Where the layout doesn't agree, fix the layout. Then work out the sizes for the AOI221 and draw it. The rules document has the process numbers as well. Oh, and Dmitri sent dumps of the placement and the metal 2. He left filler beside the AOIs, so you have some room to grow. The other four cells go back into exactly the spots they have now, with their pins where they are.
>
> What I need back:
>
> 1. The Rev D cell library as a DXF, set up the same way as the Rev C export (one block per cell, same layers), with the filler cells still in it.
> 2. An Excel workbook with the device-by-device comparison for all five cells, and your sizing figures for the AOI221, with the formulas live so Jennifer can follow them.
> 3. The updated ROWCTL placement as a CSV for Dmitri. He reads it straight in, so keep his columns.
> 4. A one-page note, PDF or Word, to Jennifer and Dmitri: what you found, what you changed, how the new cell was sized and why it looks the way it does, and anything they have to decide.
>
> Jennifer is at Goddard most of this week and Dmitri is heads-down on the pad ring, so make your own calls and write them down. Tuesday the 17th would be great. That leaves Mary a couple of days to look it over.
>
> Thank you! I owe you a coffee. Possibly two.
>
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI-CR2-LIB-210\_revD\_schematics.pdf](inputs/BI-CR2-LIB-210_revD_schematics.pdf) · PDF, 15 KB
- [BI-CR2-PDK-014\_iss7\_layout\_rules.pdf](inputs/BI-CR2-PDK-014_iss7_layout_rules.pdf) · PDF, 7 KB
- [ECN-2231.docx](inputs/ECN-2231.docx) · Word document, 37 KB
- [crane2\_stdlib\_revC.dxf](inputs/crane2_stdlib_revC.dxf) · CAD drawing (DXF), 81 KB
- [dbutler\_rowctl\_handoff.eml](inputs/dbutler_rowctl_handoff.eml) · email, 1 KB
- [rowctl\_m2\_wires.csv](inputs/rowctl_m2_wires.csv) · CSV table, 32 KB
- [rowctl\_placement.csv](inputs/rowctl_placement.csv) · CSV table, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BI-CR2-LIB-210\_revD\_layout\_check.xlsx](output/BI-CR2-LIB-210_revD_layout_check.xlsx) · Excel workbook, 31 KB
- [crane2\_stdlib\_revD.dxf](output/crane2_stdlib_revD.dxf) · CAD drawing (DXF), 128 KB
- [ECN-2231\_layout\_note.pdf](output/ECN-2231_layout_note.pdf) · PDF, 94 KB
- [rowctl\_placement\_revD.csv](output/rowctl_placement_revD.csv) · CSV table, 16 KB

crane2\_stdlib\_revD.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="crane2_stdlib_revD.dxf, page 1" width="420"></a>

ECN-2231\_layout\_note.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="ECN-2231_layout_note.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Astrid,
>
> The Rev D library, comparison workbook, placement CSV and one-page note are done. The AOI221 meets Jennifer's drive limit and fits all 64 channels. No existing pin moved, and nothing but filler and the AOIs changed in the placement.
>
> **Three of the four "unchanged" cells didn't match their sheets. All three are fixed:**
>
> | Cell | What was wrong in the Rev C layout |
> |---|---|
> | NAND2X1 | The two N devices were in the wrong order, with A at ground and B at the output. |
> | NOR2X1 | The P devices were 6.6 wide; the sheet says 7.2. |
> | LATQX1 | The keeper gates were 0.6 long; the sheet says 2.4. |
>
> INVX4 was already right.
>
> **AOI221 sizes:**
> - **P side:** A to D are 7.8/0.6 and E is 24.3/0.6. The path from Y to VDD is 4.177 kilohm against a limit of 4.186.
> - **N side:** E is 1.95/0.6. The path from Y to ground is 3.485 kilohm, exactly at the limit.
>
> **It needed three layouts of the same circuit.** One cell covers 61 channels. XCH21 and XCH42 have no filler on the side where the others grow. XCH37 has only two tracks on each side, and two tracks on one side miss the drive limit by 3.4%. On those three channels, pin E sits on the other side of pin A.
>
> **Questions for Jennifer**
> 1. Is the extra load acceptable? The gate load on each of A to D goes up about 10%, so the row time needs a rerun.
> 2. Did her latch timing come from the sheet or from the Rev C layout? The corrected keeper is 4.6 times weaker and loads its node more. If it came from the layout, that needs a rerun too.
> 3. Are three layouts acceptable in place of the one she preferred? If so, sheet 5 needs the sizes above.
>
> **Question for Dmitri**
> - Can he wire E on the other side of pin A at XCH21, XCH37 and XCH42? The "E pins" sheet in the workbook gives the E track for every channel, and all 64 are clear of his metal 2. His CSV columns are unchanged; only the first comment line at the top was reworded.
>
> I checked the cells and the assembled block with my own scripts for design rules and connections, and both came out clean. That doesn't replace your sign-off DRC and LVS, which still need to run before the 20th.
>
> Files are in output/:
> - crane2_stdlib_revD.dxf
> - BI-CR2-LIB-210_revD_layout_check.xlsx
> - rowctl_placement_revD.csv
> - ECN-2231_layout_note.pdf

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

- **Nothing**. My own checks found the drawings match the schematics, the new cell meets its drive limit, nothing wired has moved, and the placement file fits without gaps. The note clearly leaves the open decisions to the right people.
- **Nothing** (counts). I re-traced every cell from the drawing. Devices match their sheets, the new cell meets its drive limit, spacing rules hold, no existing pins moved, and the new pin's track is clear at all 64 places.
- **Nothing**. My own check of the drawings found every cell matching its schematic and no design rule broken. The new cell meets its drive limit, the placement fits all 64 channels, and the note puts the open choices to the right people.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work corrects three faulty cells, and the new cell meets the drive limit and fits all 64 channels without moving any existing pin. Layout rules, circuit connections, placement and wiring clearance were rechecked from the files, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It catches all three hidden layout faults and delivers a new cell that meets the drive limit and fits all 64 channels. | It finds all three hidden layout errors and draws an AOI221 that meets the drive limit and fits all 64 channels without moving pins. | It finds all three hidden layout errors, then delivers a new cell that meets the drive limit and fits all 64 channels without moving finished wiring. |
| What holds it back | It needs three versions of the new cell where one was preferred, so the engineer and the wiring designer must agree exceptions before the freeze. | It needs three AOI221 layouts, with pin E in a different place at three channels, so Jennifer and Dmitri must accept an exception. | It needs three versions of the new cell, with pin E elsewhere at three channels, so the dense note leaves Jennifer and Dmitri extra decisions before the freeze. |
| Why this grade | All four items are complete and usable. My checks found no gaps in the rows, no fixed cells moved and the new pin's track clear at all 64 places. Many professionals would miss a fault or an awkward channel. | My checks of spacing, pin positions, row gaps and wiring clearance found no faults. It caught every mismatch, handled the three awkward channels that many would miss, and explained the decisions on one clear page. | My own checks of the drawing rules, circuit connections, sizes, pin positions and placement found no errors. It handles the three awkward channels many would miss, and explains its choices and open questions plainly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My own check of the drawings found every transistor matching its sheet, no spacing faults, no moved pins and clear wiring tracks at all 64 places. The calls needing others' agreement are plainly flagged.
- **Nothing** (counts). My own checks found all cells match the drawings, the main layout rules hold, no existing pin moved, and all 64 new connections are clear. Open decisions are stated plainly; final sign-off checks were always going to follow.
- **Nothing**. I re-traced every cell independently. All match the drawings and layout rules, the new cell meets its drive limit, no pins moved, and the placement fits. The open questions are properly put to the people who decide.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work finds and fixes all three mismatched cells. The new cell meets its drive limits, fits all 64 positions and moves no existing wiring point. The drawings, sizing and placement held up when rechecked, and open decisions are clearly flagged. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all three hidden layout mismatches and delivers a correctly sized new cell that fits all 64 channels without moving any finished pin. | It catches all three hidden layout mismatches and sizes a new cell that meets the drive limit and fits every one of the 64 channels. | It catches all three hidden layout errors and delivers a new cell that meets the drive limit and fits all 64 channels without moving a pin. |
| What holds it back | It needs three versions of the new cell, with pin E moved on three channels, so Jennifer and Dmitri must still agree to that. | It needs three versions of the new cell, with pin E moved on three channels, so Jennifer and Dmitri must still agree. | It needs three versions of the new cell, with pin E elsewhere on three channels, though the engineer preferred one design and one E position. |
| Why this grade | The drawings, sizing and placement file held up when checked against the rules and wiring. It caught faults in cells thought unchanged, handled the three awkward channels, and told each person what to decide. Most professionals would miss something here. | All four files are usable as delivered. Hidden errors in supposedly unchanged cells were found and fixed, the sizing is correct and traceable, awkward placements were handled, and open decisions are stated. Most professionals would miss something here. | My checks of spacing, pin positions, wiring clearance and placement came out clean. The sizing formulas are live and correct, hidden errors were fixed, and exceptions are explained with clear questions. Few professionals would deliver all this so cleanly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every device in the Rev C DXF from geometry (gate, nets, W, L). NAND2X1 N stack reversed, NOR2X1 P devices 6.6 against 7.2, LATQX1 keeper L 0.6 against 2.4, INVX4 agrees. This matches the submission's findings.
- Traced the Rev D DXF the same way. All four existing cells and all three AOI221 versions match the Rev D sheets for gates, nets, W, L and series order, with no shorts or opens.
- Recalculated the sizing. The limits are 4.186 kilohm (P) and 3.485 kilohm (N). The new cell gives 4.177 and 3.485 with A to D at 7.8, E at 24.3 and MN5 at 1.95. All correct.
- Checked the claim that two E fingers miss the limit even at full height. I get 4.327 kilohm, 3.4% over, so it is correct.
- Ran my own check of the PDK-014 section 3 rules and half-lambda grid on every Rev D block. No violations. The checker caught two deliberately planted errors.
- Ran the same check on all 39 side-by-side cell pairings in the new placement. No violations. My full-block run did not finish, so row-to-row abutment was checked only through identical tie strips, rails and poly ends.
- Compared the Rev C and Rev D blocks. INVX4 and the filler cells are identical, pin text is unchanged in the four kept cells, and the layers, DXF version and one-block-per-cell setup are the same.
- Checked the placement CSV. 16 rows filled edge to edge at 350.40 micron, flips correct, 256 other cells unchanged, columns unchanged, and new filler named XFN0001 to XFN0024.
- Checked pin positions. All 1024 existing pins are in the same place and under a metal 2 wire.
- Checked the E track at all 64 placements against the metal 2 dump, over the full row height with spacing. All are clear.
- Counted filler beside each AOI. XCH21 and XCH42 have none on the Y side and XCH37 has two tracks on each side, so the reason given for three layouts holds.
- Compared the workbook's E pins sheet row by row with the placement, including filler removed and added. All 64 rows agree.
- Recalculated the workbook. The 234 comparison formulas and the sizing formulas are live, there are no errors, and cached values match.
- Checked the note and message figures: gate load 17.1 fF (up 10%), Y diffusion about 13% more, keeper 4.6 times weaker, 13.5 fF added on QB. All correct. The note is one page.

Inspector 2:

- Traced every device from the geometry in the Rev C DXF. The only faults against the Rev D sheets are the NAND2X1 N order, NOR2X1 P at 6.6 instead of 7.2, and LATQX1 keeper L at 0.6 instead of 2.4. This matches the workbook and the note.
- Traced the Rev D DXF. INVX4, NAND2X1, NOR2X1, LATQX1 and all three AOI221 layouts match their sheets for gates, nets, W, L and series order.
- Recalculated the drive limits from the AOI22X1 layout (P 6.75, N 3.6): 4.186 and 3.485 kilohm. The new cell gives 4.177 and 3.485, so it meets ECN item 1.
- Recalculated MN5 at 1.95, MP5 at 3 x 8.1, A to D at 7.8 and the two-finger case at 3.4% over the limit. All correct.
- Ran my own DRC of PDK-014 section 3 and the half-lambda grid on every Rev D block: no violations.
- Ran the same DRC on all 68 distinct side-by-side cell pairs in the new placement: no violations.
- Full-block DRC: not completed. My run was stopped at its time limit for both revisions, and I did not check rules across row boundaries, so the submission's clean full-block result is unconfirmed by me.
- Checked the DXF setup: same layers, one block per cell, origin at PRBND lower left, closed rectangles, fillers present and identical, tie strips intact, pins at least 4 x 4 at y = 24.5.
- Checked the placement CSV: 439 cells, 16 rows filled edge to edge at 350.40 micron, columns kept, every non-filler non-AOI row unchanged, and new filler XFN0001 to XFN0024.
- Checked pin positions: A to D and Y did not move at any of the 64 sites, and all 1024 existing pins sit under exactly one metal 2 wire.
- Checked the E track at all 64 sites over the full row height with M2.2 spacing: all clear. Track 7 from pin A is blocked only at XCH21 and XCH42.
- Counted filler on each side of every AOI: XCH21 and XCH42 have none on the Y side and XCH37 has two tracks each side, so the reasons given for three layouts hold.
- Compared the E pins sheet with the CSV and the metal 2 dump: all 64 rows match, including filler removed and added.
- Recalculated the workbook in LibreOffice: no errors, stored values match, and the Comparison and Sizing formulas are live.
- Recalculated the load figures (10% gate load, 13% Y diffusion, 4.6 times weaker keeper, 13.5 fF on QB): all correct.
- Read the note and its figure: one page, legible, cell pictures match the DXF, and the open decisions are stated.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All four requested items are present and agree with each other, the Rev D sheets and PDK-014: library, comparison, placement and note. The remaining decisions are clearly flagged to Jennifer and Dmitri rather than hidden.
- **GPT-6.1 Terra (OpenAI): nothing**. The requested library, comparison, sizing, placement and note are supplied. The note clearly identifies the layout exceptions and the downstream decisions and sign-off checks.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MEASURE. One DXF unit is one lambda = 0.30 micron. A gate is where POLY crosses ACTIVE. Gate length is its x size and width its y size. P gates are inside NWELL, N gates outside. Nets join through CONT and overlapping MET1. Use a CAD viewer or a short script (ezdxf with shapely).
   - The work **agrees**
2. COMPARISON, layout Rev C against Rev D (drawn W/L, micron).<br>INVX4: P 2 x 6.6/0.6 = 13.2, N 2 x 3.0/0.6 = 6.0. Match.<br>NAND2X1: P 4.2/0.6 and N 3.6/0.6 match. N stack reversed: layout is GND-A-B-Y, drawing is Y-A-B-GND.<br>NOR2X1: P 6.6/0.6, should be 7.2/0.6, both devices. N 1.8/0.6 match. A is at VDD, which is right.<br>LATQX1: clock inverter 3.6 and 1.8, pass gate 3.6 and 2.4, both inverters 6.6 and 3.0, all match. Keeper P and N 1.5/0.6, should be 1.5/2.4.<br>AOI22X1: P 6.75/0.6 x 4, N 3.6/0.6 x 4. Replaced by AOI221X1 (ten devices on the sheet). N order Y-A-B-GND and Y-D-C-GND agrees with sheet 5.
   - The work **agrees**
3. SIZING. Electrical W = drawn - 0.30 for each finger. Electrical L = 0.60 - 0.10 = 0.50.<br>Limit Y to VDD: 2 x 27.0 x 0.50/6.45 = 4.186 kilohm. Limit Y to GND: 2 x 11.5 x 0.50/3.30 = 3.485 kilohm.<br>MN5 (E, N): 11.5 x 0.50/(W - 0.30) must be no more than 3.485, so W is at least 1.95 micron = 6.5 units.<br>Tallest P finger: the N top is at 18.5, the well edge must be 6 above it (24.5) and P ACTIVE 6 above that (30.5). The well tie strip starts at 61.5 and needs 4, so P tops out at 57.5. Height 27 units = 8.1 micron.<br>Reference: A to D P = 27 units, E P = 3 x 27. Path = 2 x 13.5/7.8 + 13.5/23.4 = 4.038 kilohm, 3.5 percent under the limit. E at 3 x 22 units with A to D at 27 also passes. With A to D at 26, E needs 3 x 27 (4.177, just passes). With A to D at 25 or less, three E fingers fail. Minimum E finger with A to D at 27 is 21.7, so 22 on the grid.<br>Failures: all 22.5 gives 6.28. All single fingers of 27 gives 5.19. Two E fingers of 27 gives 4.327, 3.4 percent over. Equal sizing needs 33.25 units as one finger or 17.125 as each of two.
   - The work **agrees**
4. WIDTH. Of 64 places, 37 have three tracks of filler on the E side, 24 have four, one has two and two have none. So the growth limit is three tracks: 48 + 24 = 72.
   - The work **agrees**
5. REFERENCE AOI221X1 (units). Gates at x = 8 A, 16 B, 24 C, 32 D as before, then 48, 56, 64 for E. P ACTIVE 1.5 to 38.5 and 41.5 to 70.5, y 30.5 to 57.5. N ACTIVE 1.5 to 38.5 at y 6.5 to 18.5, and 41.5 to 54.5 at y 6.5 to 13. P contacts by column: x = 4, 20, 36 middle node; 12 feed node from E; 28 Y; 44 and 60 feed node; 52 and 68 VDD. A MET1 strap at y 54 to 57 joins x = 12 to x = 44. The middle node strap is at y 38 to 41. Y leaves x = 28 at y 31 to 35 and drops at x = 40 to the N side. E poly is joined at y 23 to 26, with its pin at (64, 24.5). Only the E gate at x = 48 crosses N ACTIVE. This was checked clean alone, against its neighbours and in placed rows, and gives the right output for all 32 input combinations. Other arrangements are equally good if they meet the same tests.
   - The work **agrees**
6. E TRACK. Over the 61 good places a metal 2 wire crosses the row at x = 48 in 34 and at x = 56 in 44. At x = 64 there are none.
   - The work **agrees**
7. EXCEPTIONS. XCH21\_SEL (row 5, MX, x 91.20): E side 0 tracks, other side 5. XCH42\_SEL (row 10, MY, x 242.40): same. XCH37\_SEL (row 9, MX, x 86.40): 2 tracks on each side. A left-hand cell 80 units wide, with the E block to the left of A, was drawn and checks clean; it fits the first two, and tracks 8, 16 and 24 to the left of the old edge are clear there. For XCH37\_SEL a two-finger cell 64 wide was drawn and checks clean but is 3.4 percent over the drive limit. Delivering the variants is welcome but not required.
   - The work **agrees**
8. PLACEMENT SAMPLES. XCH00\_SEL 0.00, 0.00, R0 stays at x 0.00. XCH02\_SEL, MY, moves from 249.60 to 242.40. XCH05\_SEL, MX, stays at 81.60. XCH07\_SEL, R180, moves from 336.00 to 328.80. The input has 511 rows. With every E-side run of filler replaced, 92 fillers go and 24 FILL1 come in, leaving 443 rows. Counts can differ if leftover filler was split another way. No gaps or overlaps is the test. Row length is 350.40 micron in every row.
   - The work **agrees**
9. CORRECTED CELLS. LATQX1: lengthening the keeper gates by 6 units to the right moves their VDD and GND contacts from x = 80 to 86, and ACTIVE ends at 88.5 inside the 96 width. NAND2X1: the Y contact on the N side goes to x = 4 and the GND contact to x = 20, with a MET1 strap at about y 14.5 to 17.5 over to Y. NOR2X1: P ACTIVE from y 33.5 to 57.5.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Third series P device. Adding E makes the pull-up three deep. Giving E the Rev C width raises resistance by half (6.28 kilohm). Equal sizing needs about 33.5 units, taller than the 27 that fits, and folding everything needs 10 gate columns, more than the slot allows. A, B, C and D are in parallel pairs, so widening each group costs two devices, but E is alone. The answer is A to D at full height and E oversized in three fingers. Needs ECN-2231, the rules document, the Rev C DXF and the placement together.
- Edge loss applies to each finger. The process sheet gives 0.15 micron for each active edge. Each finger has two edges, so each loses 0.30 micron.
- The Rev C drive is not quoted anywhere. The P width (6.75 micron) must be measured in the DXF.
- E is static. The ECN says so only in its reason paragraph. The schematic draws E nearest Y but leaves the order to layout. A professional puts a static device at the supply rail.
- Room to grow is set by 61 places, not by the claim that filler is beside every cell. Flipped cells grow to the left on the chip. XCH21\_SEL and XCH42\_SEL have their filler on the wrong side, and XCH37\_SEL has two tracks.
- The E track must be clear at every place. Placement, flip and metal 2 wires have to be combined. Only x = 64 works.
- Spacing across the cell edge. The rules give ACTIVE and MET1 spacing as 3 but do not say how it applies at the boundary. Because cells touch, each must keep half, 1.5, on its own side.
- NAND2X1 has the right logic with the wrong stacking order. A logic comparison passes it. Swapping the pin names would put the finished wiring on the wrong inputs, so the N side has to be turned round.
- LATQX1 keeper length is wrong while its width and wiring are right.
- INVX4 looks wrong (6.6 against 13.2) but matches once its fingers are added.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Comparison finds the LATQX1 keeper gate length error on both devices and says why it matters. | MP5 and MN5 are reported as drawn 0.6 micron long (2 units) where sheet 6 calls for 2.4 micron (8 units), width 1.5 correct. The consequence is stated: the keeper is several times too strong and fights new data coming through the pass gate, so the latch may write slowly or not at all. |
| c2 | 7 | Comparison finds that the two series N devices in NAND2X1 are stacked in the wrong order. | Reports that the layout has A next to GND and B next to Y, where sheet 3 has A next to Y and B next to GND. Says the logic is unchanged but that the order still has to be corrected (sheet 1 note 4, or speed of the A path). |
| c3 | 4 | Comparison finds both NOR2X1 P devices too narrow. | Both P devices reported as 6.6 micron (22 units) drawn against 7.2 micron (24 units) on sheet 4. |
| c4 | 5 | INVX4 is passed as matching, and no false mismatches are reported in any cell. | INVX4 is shown as two P fingers of 6.6 (total 13.2) and two N fingers of 3.0 (total 6.0), matching sheet 2. Swapped source and drain are not called errors. No other mismatch is claimed beyond LATQX1 keeper, NAND2X1 order, NOR2X1 P width and the AOI change itself. |
| c5 | 8 | Workbook derives the drive limits from the Rev C cell as drawn, taking edge loss from every finger. | Rev C P width measured from the DXF as 6.75 micron (22.5 units). Electrical width is drawn less 0.30 micron for each finger. Limits: Y to VDD about 4.19 kilohm, Y to GND about 3.48 kilohm (electrical L 0.5). The equivalent in units is 2/21.5 = 0.0930 for P and 2/11 = 0.182 for N. |
| c6 | 11 | AOI221X1 as drawn meets both drive limits inside a 72-unit width by using unequal P sizes. | Measured in the DXF: cell 72 wide or less; N of A to D 12 units; N of E at least 6.5 units; P path resistance no higher than 4.19 kilohm. The expected answer is A to D P single fingers 26 to 27 units (7.8 to 8.1 micron) and E P three fingers (22 to 27 units each with A to D at 27; 27 each with A to D at 26). The work explains that three equal P groups (about 33.5 units, or two fingers of 17.5) do not fit. |
| c7 | 7 | E's P device is placed at the VDD end of the stack, and the reason is given. | In the drawn cell E's P fingers connect to VDD, not to Y. The note or workbook says why: E does not switch during a run, so it belongs at the rail and its large source/drain area stays off the output Y. |
| c8 | 9 | AOI221X1 as drawn is wired correctly and pins A, B, C, D and Y have not moved. | Tracing shapes gives Y = NOT(AB + CD + E): N pairs A-B and C-D and single E between Y and GND; P groups (A parallel B), (C parallel D) and E in series between VDD and Y. No shorts or opens. Pins at x = 8, 16, 24, 32, 40 and y = 24.5. Height 64. |
| c9 | 9 | AOI221X1 breaks no design rule, alone or placed against its neighbours. | No breach of section 3 rules inside the cell, and it is clean edge to edge: source/drain ACTIVE and signal MET1 stay at least 1.5 units inside the left and right PRBND. Well, selects, rails and both tie strips run the full new width, as section 5 asks, with contacts every 8. |
| c10 | 6 | Pin E sits on the one track that is clear wherever the cell goes, x = 64. | E is at x = 64, y = 24.5, with no MET2 drawn in the cell. The work shows that x = 48 is blocked at 34 and x = 56 at 44 of the 61 places that take the new cell, allowing for flipped cells, and that x = 64 is blocked at none. |
| c11 | 9 | The three places where the new cell will not fit are named, with the cause and a way forward. | XCH21\_SEL and XCH42\_SEL: no filler on the E side (NAND2X1 is hard against it), five tracks free on the other side, so a left-hand version, 80 wide, would fit. XCH37\_SEL: only two tracks on the E side, so a reduced version (two E fingers, about 3 percent over the limit) needs Chavez's approval, or the wiring must be reopened. Any workable alternative is fine. The decision is put to Chavez or Butler. |
| c12 | 6 | Placement CSV is correct for the 61 good places and leaves all non-filler cells alone. | 61 rows become AOI221X1. Where orient is MY or R180 (31 of them), x\_um drops by 7.20; elsewhere x\_um is unchanged. Filler is trimmed so no row has a gap or overlap. NAND2X1, NOR2X1, LATQX1 and INVX4 rows are identical to the input. Same six columns. The three exceptions are kept as AOI22X1 or given a fitting variant, not overlapped. |
| c13 | 7 | LATQX1, NAND2X1 and NOR2X1 are corrected in the DXF with width and pins unchanged. | LATQX1: both keeper gates 8 units long, width 5, cell still 96 wide. NAND2X1: N of A joins Y and N of B joins GND, done by changing the N side, not by swapping pin names; cell still 32 wide. NOR2X1: P 24 units wide. No new rule breaches. Pins where they were. |
| c14 | 4 | The note tells Chavez the side effect of the bigger P devices on inputs A to D. | Says the gate load on A to D goes up, by about 13 percent if P is 27 units (12 + 27 = 39 against 34.5), and that whatever drives those inputs should be checked. |

Fatal mistakes:

- The DXF is missing, will not open, or has no drawn AOI221X1 cell.
- AOI221X1 as drawn gives the wrong logic, or shorts VDD, GND or Y.
- Pins A, B, C, D or Y of the new cell, or any non-filler cell in the placement, are moved as if the finished metal 2 could change, with no warning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
