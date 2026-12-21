# Draw the valve driver circuit board assembly

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21951

> **O\*NET task:** Draft detail and assembly drawings of design components, circuitry or printed circuit boards, using computer-assisted equipment or standard drafting techniques and devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the multi-sheet assembly drawing for a new solenoid valve driver circuit board, with both sides, edge view, heatsink detail, parts list and notes. |
|:---|:---|
| Employer (invented) | Arlanza Produce Sorting Equipment, Inc., Riverside, CA |
| To hand over | Circuit board assembly drawing (DXF or DWG, and PDF plot) |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Svetlana Alvarez, Drafting Supervisor <svetlana.alvarez@arlanzasorting.com>  
> **To:** Emily Soto <emily.soto@arlanzasorting.com>  
> **Cc:** Arjun Richardson, Igor Whitfield  
> **Date:** Tuesday, July 14, 2026, 7:52 AM  
> **Subject:** 71-20418 valve driver board, assembly drawing
>
> Emily,
>
> I need the assembly drawing for the new 8 channel valve driver board, 71-20418 Rev A. First release, ECN-26-0413. The bare board drawing is already out, so this is the assembly only.
>
> Arjun's layout is frozen. The DXF export gives you body outlines, pads, pin 1 points and holes, all as seen from the top. It comes out without reference designators, so take those from the placement file. The BOM is released. His assembly notes cover the heatsink stack, coating, label and no-loads.
>
> Use our C-size format and follow DS-014. I want the full drawing: near side, far side, edge view, the U1/HS1 detail, parts list and notes. Two sheets should hold it. Use a third if it gets crowded.
>
> Put today's date in the DRAWN box and the rev block. Leave the other signatures open.
>
> It goes to Igor for checking Wednesday afternoon, then out to Temescal Circuit Assembly in Corona with the kit on Friday. Their inspectors will be working from the print at the bench, so every part has to be findable and every polarity has to be readable at plot size.
>
> Send me:
>
> - 71-20418_A.dxf (DWG is fine too)
> - 71-20418_A.pdf, all sheets, C size, black on white
>
> Files are in the job folder: board export, placement, package dimensions, BOM, Arjun's notes, DS-014 and the format.
>
> Svetlana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [70-20418\_A\_assy\_export.dxf](inputs/70-20418_A_assy_export.dxf) · CAD drawing (DXF), 110 KB
- [70-20418\_A\_placement.csv](inputs/70-20418_A_placement.csv) · CSV table, 4 KB
- [71-20418\_A\_BOM.xlsx](inputs/71-20418_A_BOM.xlsx) · Excel workbook, 9 KB
- [71-20418\_assembly\_notes.docx](inputs/71-20418_assembly_notes.docx) · Word document, 166 KB
- [APSE\_C-size\_format.dxf](inputs/APSE_C-size_format.dxf) · CAD drawing (DXF), 66 KB
- [DS-014\_F\_PCB\_assembly\_drawings.pdf](inputs/DS-014_F_PCB_assembly_drawings.pdf) · PDF, 10 KB
- [package\_dims.csv](inputs/package_dims.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [71-20418\_A.dxf](output/71-20418_A.dxf) · CAD drawing (DXF), 282 KB
- [71-20418\_A.pdf](output/71-20418_A.pdf) · PDF, 1.2 MB

71-20418\_A.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="71-20418_A.dxf, page 1" width="420"></a>

71-20418\_A.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="71-20418_A.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="71-20418_A.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Svetlana,
>
> The 71-20418 Rev A assembly drawing is done and ready for Igor. It took two C-size sheets.
>
> - **Sheet 1:** near side and edge view at 2:1, notes 1 to 14, and a small key to the polarity marks, since Temescal may not have DS-014.
> - **Sheet 2:** far side at 2:1, U1/HS1 Detail A at 3:1, and the 43-line parts list.
>
> For the enclosure group, heights are 38.1 MAX above the near side, 12.0 MAX below the far side and 51.7 MAX overall.
>
> The placement file, board export, package dimensions and BOM agree on every part, quantity and no-load. Two polarities look wrong at a glance but are right per both the export and the placement file:
> - C2 plus is on the right, opposite to C1.
> - D10 cathode is at the top; D9 cathode is at the bottom.
>
> **For Arjun, before Friday**
> 1. **HS1 screw clearance.** The export shows a heatsink fin directly behind U1's screw. By my estimate the M3x8 tip comes about 1 mm past the 4.0 base. Please confirm on 62-01180 that the hole is clear there.
> 2. **SW1.** Note 12 says all six switches OFF, but nothing in the job folder shows which way OFF is. Inspectors will have to go by the marking on the switch.
> 3. **51.7 overall.** This adds the nominal 1.6 board thickness. If the new cover is tight, board thickness tolerance needs to be added.
>
> **What I assumed or changed**
> - I read "8 mm circle" for the coating keep-out as 8 mm diameter, and drew it that way on the far side.
> - DRAWN and BY show E. SOTO, dated 14-Jul-2026. All other signature boxes are blank.
> - The company name on the sheet 1 format ran past its box and the border, so I narrowed that text to fit. The master format needs the same fix.
> - In Detail A, the screw head, washers and U1 lead bends are drawn to look right. They are not from part drawings.
>
> I plotted the PDF from the DXF and checked both sheets at plot size. I have not opened the DXF in AutoCAD, so give it a quick look there before it goes out.
>
> Files are in output/:
> - 71-20418_A.dxf
> - 71-20418_A.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Parts, polarity marks, parts list, heights and assembly steps agree with the supplied files and read clearly. The two known faults, a thin heatsink outline and slightly small captions, change nothing for builders or inspectors.
- **Nothing** (counts). Parts, polarity marks, parts list, heights and build notes agree with the engineer's files and read clearly. The thin heatsink outline and slightly small captions change nothing for the people building or inspecting the board.
- **Nothing**. Parts, polarity marks, parts list, heights and build notes agree with the engineer's files, and everything is readable at print size. The thin heatsink outline and slightly small captions change nothing for the builder or inspector.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the near side view the heatsink outline is drawn on the component layer at 0.25 mm line weight. The drafting standard puts heatsinks on the hardware layer at 0.35 mm, as the other two views do. Its shape and position are correct. *(layout or craft)*
2. The captions under the key to marks, plus 'SEE NOTE 4' and 'SH 2', are lettered 2.5 mm high. The drafting standard calls for 3.0 mm for notes. They are still readable on the print. *(layout or craft)*

The verdict: A complete, accurate assembly drawing: every part is placed and labelled correctly, polarity marks are right, and the parts list, dimensions and build notes match the source files. The only faults are two small departures from the drafting standard, in line weight and caption size.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every part, polarity mark and hardware item is correctly placed and readable, with the heatsink build sequence shown clearly in both note and detail. | Every part is in its true position with a readable designator and correct polarity mark, and the far side is mirrored properly. | Every part, polarity mark and pin 1 is correctly placed and readable, and the far side view is properly mirrored with upright text. |
| What holds it back | Small departures from the drafting standard: the near side heatsink is on the wrong layer and line weight, and some captions are lettered undersize. | Small departures from the drafting standard: the near side heatsink is on the wrong layer and some captions are lettered undersize. | Small drafting standard slips: the heatsink outline is on the wrong layer in one view, and some captions are lettered slightly small. |
| Why this grade | The drawing is complete and could go to the checker as it stands. Part positions, polarities, parts list and assembly notes agree with the source files, and the only slips are minor line weight and lettering points. | All requested views, notes and parts list are present and agree with the source files. Polarities, heights and the bolt-before-solder sequence are right. Only trivial layer and lettering slips remain, so it could go to checking as is. | All requested views, notes and the parts list are there and match the source files. Polarities, heights and the bolt-before-solder sequence are right. Only trivial line weight and lettering slips remain, so it could go to checking as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every part, polarity mark, height, note and parts-list line I checked matches the engineer's files and the company standard. The drawing is clear at print size, and its open questions are flagged for the normal checking step.
- **Nothing** (counts). Every part is shown, named and the right way round. The parts list matches the released one, and the required views, notes and heights are there. It can go to the checker as planned, with open engineering questions clearly flagged.
- **Nothing**. Every part, polarity mark, height, note and parts list line I compared matches the engineer's files and the drafting standard. Both sheets read clearly at plot size, and the open engineering questions are flagged, so it can go to checking.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawing is complete and ready for checking: every part is in its true position and labelled, polarities are correct and readable, and the parts list, notes and heights match the source files. Checking turned up no mistakes.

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
| What it does best | Every part is in its true position with a readable label and correct polarity mark, and the parts list matches the released bill of material. | Every part, polarity mark, find number and note I checked matches the source files, and all are readable at plot size. | Every part, polarity mark and pin 1 I checked matches the placement data, and all are easy to find and read at plot size. |
| What holds it back | The switch OFF direction is not shown on the drawing, and the CAD file was never opened in AutoCAD before hand-off. | The edge view is slightly cluttered by overlapping parts, and the switch OFF direction is left for the engineer to settle. | The switch OFF direction is not shown on the drawing, and the DXF was never opened in AutoCAD before hand-in. |
| Why this grade | The drawing is complete, follows the company standard and can go straight to checking. Part positions, polarities, heights and assembly sequence agree with the source files, and the message raises real questions for the engineer before release. | The drawing has every view, note and parts line requested and follows the company standard, with no significant error. It also flags a possible screw clearance problem. Most drafters would leave more for the checker to correct. | All requested views, notes and parts are there and follow the company standard. Part directions are right, the assembly order is clear, and the message raises real questions for the engineer. It is ready for checking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the near side with the board export at 2:1: all fitted body outlines are in true position, and C14, J6, R27 and R28 are drawn dashed.
- Compared the far side with the export: it is mirrored correctly about the vertical axis, and all 13 bottom parts, 66 through-hole pads, 4 holes and 3 fiducials match.
- Checked every reference designator against the placement file: all are present, beside or inside the right part, 2.5 mm high and not mirrored.
- Checked polarity and pin 1 marks against the export pin 1 points and placement rotations (C1-C3, D1-D11, DS1-DS10, U1-U4, J1-J6, JP1, SW1): all are right, including C2 and D10.
- Checked the JP1 shunt: it is shown on pins 2-3, as the notes require.
- Checked the label: 25 x 8, centred at 138.0 and 17.0 from the board edges, with the correct marking text.
- Measured the edge view: part heights match package\_dims.csv, 38.1 + 1.6 + 12.0 = 51.7, hidden parts are correctly left out, and no leads are drawn for the uninstalled J6.
- Measured Detail A at 3:1: the screw is at 17.2, the base is 4.0, and the U1 lead and HS1 pin offsets match the export. The view direction matches the engineer's sketch.
- Compared the parts list with the BOM by script: all 43 lines match on find number, quantity, part number, description and reference designators.
- Compared notes 1-14 with DS-014 wording and the engineer's notes: class, torques, coating range and keep-offs, bolt-then-solder sequence, no-loads and label are all correct.
- Checked balloons: every item without a designator is ballooned or called out in the notes, with 4X shown for find numbers 39 and 40.
- Checked the title and revision blocks: title, ECN, next assembly, date and drafter are correct, and the other signature boxes are blank.
- Checked the files: the PDF is 2 pages, 22 x 17 in, with no colour. The DXF passes audit with no errors, has both sheets, uses DS-014 layers and has live dimensions.
- Viewed enlarged crops of most of both sheets, covering every view except part of the far side: no unreadable text, and no designators touching part lines or each other.
- Checked the message claims: there is a heatsink fin on the U1 screw centreline, the screw tip is drawn about 1 mm or slightly more past the base, and the company name text was narrowed to 0.86 width. All are true.

Inspector 2:

- Overlaid all export geometry on the near and far side views: board, holes, fiducials, through-hole pads and every body match at 2:1. Far side is correctly mirrored. The only bodies without a solid match are the 4 no-loads, which are drawn dashed.
- Compared polarity and pin 1 marks with the export's pin 1 points and the placement rotations: C1, C2, C3, D1-D11, DS1-DS10, U1-U4, J1-J6, JP1 and SW1 are all correct.
- Compared the parts list with the BOM by script: all 43 lines match in find no., qty, part no., description and ref des.
- Compared BOM with placement: quantities and part numbers agree. F1 is the only BOM part not in the placement file, as the BOM remark says.
- Checked designators: every part is labelled in the plan views, none mirrored, none touching part lines, all 2.5 mm high.
- Checked edge view heights against package\_dims.csv: all agree. 38.1 + 1.6 + 12.0 = 51.7 is correct.
- Measured Detail A: 4.0 base, 12.7 depth, 17.2 screw height, 20.0 U1 height, pin and lead positions, and view direction all agree with the sketch and export.
- Checked notes 1-14 against Arjun's notes and the DS-014 wording: classes, torques, coating range and keep-offs, label marking, build sequence, shunt 2-3 and SW1 OFF are all correct.
- Checked label position (138.0 / 17.0), reference dimensions (160, 100, 150, 90, 1.6, dia 3.2) and balloons 1, 32, 37-41: all correct.
- Checked title and revision blocks: title, ECN, next assembly, date and DRAWN/BY are filled in, and the other signature boxes are blank.
- Checked files: the DXF audits clean with two C-size layouts and DS-014 layers and line weights. The PDF is 22 x 17 in, 2 pages, pure black on white.
- Checked the message's claims: the fin behind the U1 screw, the C2 and D10 orientation and the narrowed company name are all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Part count: 92 placements excluding 6 fiducials. 88 are fitted: 75 near side (top) and 13 far side (R9-R16, C7-C11). With fuse F1, which is in the BOM but not the placement file, 89 reference-designated parts are fitted. All must appear with designators.
   - The work **agrees**
2. Not installed: R27, R28, C14, J6. All four are on the near side, drawn dashed, listed in the do-not-install note and left off the parts list.
   - The work **agrees**
3. Envelope: board (160.0) x (100.0) x (1.6); four 3.2 dia holes on (150.0) x (90.0) centers, 5.0 from the edges. Near side 38.1 MAX (HS1), far side 12.0 MAX (standoffs), overall 38.1 + 1.6 + 12.0 = 51.7 MAX.
   - The work **agrees**
4. Far side view is mirrored about the vertical axis, so X becomes 160 - X: R9 (X 20.36) sits 139.64 from the left, R16 (X 98.84) at 61.16, C7 (X 31) at 129, C11 (X 68) at 92. Text is not mirrored; four standoffs are shown.
   - The work **agrees**
5. Near side polarity: D1-D8 cathode left; D9 cathode toward bottom edge; D10 cathode toward top edge; DS1-DS10 cathode toward bottom edge; C1 plus left, C2 plus right, C3 plus toward bottom edge. Follows from rotation plus package\_dims.csv and agrees with the PIN1 points in the export.
   - The work **agrees**
6. Near side pin 1: J1, J3, J4, JP1, U1 at left; J2 at the bottom end; J5 at right; SW1 lower left; U2, U3, U4, D11 upper left. The shunt (find 32) covers JP1 pins 2-3, the two right-hand pins.
   - The work **agrees**
7. Parts list has find numbers 1 to 43 exactly as in the BOM (42 and 43 AR). Items needing balloons because they have no designator: 1, 32, 37, 38, 39 (4X), 40 (4X), 41. Items 42 and 43 may be called out in notes.
   - The work **agrees**
8. Notes: J-STD-001 and IPC-A-610 Class 2 with find 43; lead protrusion 2.5 max; find 38 at 0.6 N-m before soldering U1 and HS1; find 40 at 0.5 N-m after coating; coat with find 42 at 30 to 80 microns, keeping off J1-J5, JP1, SW1, XF1/F1, TP1-TP3, J6 pads and 8 dia at mounting holes; SW1 all OFF; label find 41 (25 x 8) centered 138.0 from left and 17.0 from bottom, marked 71-20418 REV A and WWYY-NNNN, applied before coating.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
