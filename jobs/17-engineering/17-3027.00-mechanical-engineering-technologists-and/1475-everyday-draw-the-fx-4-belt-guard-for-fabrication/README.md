# Draw the FX-4 belt guard for fabrication

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 1475

> **O\*NET task:** Draft detail drawing or sketch for drafting room completion or to request parts fabrication by machine, sheet or wood shops.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an engineer's hand sketch into a sheet metal detail drawing and laser cut file so the shop can make three belt guards. |
|:---|:---|
| Employer (invented) | Readville Test Machine Co. (footwear test equipment, under 10 people), Boston, MA |
| To hand over | B-size detail drawing (PDF and DXF) and 1:1 flat pattern cut file (DXF) |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **READVILLE TEST MACHINE CO.**
>
> **MEMO**
>
> **To:** Abebe Peterson  
> **From:** Sara Pena  
> **Date:** Friday, December 11, 2026  
> **Re:** Belt guard for the FX-4, dwg 26-147
>
> Abebe,
>
> Happy Friday! I finally sketched the belt guard for the FX-4 drive side, and I'm hoping you can turn it into a proper detail drawing so George can make them. We need three: one for each of the two flex testers going out in January, plus a spare. They've been running behind a piece of cardboard, and Samuel winces every time he walks by.
>
> My sketch is in the folder (sorry about the graph paper). Lucas's drive layout, 26-131, has the tapped holes and the shaft it has to line up with. Make sure you're on Rev B, since the prox switch moved over to the right and that's why the cable notch is where it is. The window and the hole plug are ones we stock, and Guadalupe's hardware list has the hole sizes. Oh, and the number's already reserved in the log.
>
> George wants to cut on Tuesday, before the laser gets tied up, and then he's out until after New Year's. So besides the drawing he needs the flat as a cut file he can load straight in. He'll brake, weld and coat from the drawing.
>
> So, for me to check Monday morning:
>
> - 26-147 Rev A, the detail drawing on our B-size title block, with the formed views and the flat pattern: PDF and DXF
> - the flat pattern cut file, DXF
>
> The usual shop practice sheet (DP-01) is in there too, with George's bend chart and how he likes the cut files set up.
>
> The sizes on the sketch are what I want. If something has to give to make it buildable, go ahead and fix it and tell me what you changed.
>
> Thank you!! There are cider donuts by the coffee machine.
>
> Sara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-131\_B\_drive\_layout.dxf](inputs/26-131_B_drive_layout.dxf) · CAD drawing (DXF), 99 KB
- [26-131\_B\_drive\_layout.pdf](inputs/26-131_B_drive_layout.pdf) · PDF, 226 KB
- [DP-01\_F\_drafting\_and\_sheet\_shop\_practice.pdf](inputs/DP-01_F_drafting_and_sheet_shop_practice.pdf) · PDF, 46 KB
- [FX-4\_guard\_sketch.jpg](inputs/FX-4_guard_sketch.jpg) · picture, 374 KB
- [RTM-B\_title\_block.dxf](inputs/RTM-B_title_block.dxf) · CAD drawing (DXF), 49 KB
- [drawing\_log\_2026\_Jun-Dec.xlsx](inputs/drawing_log_2026_Jun-Dec.xlsx) · Excel workbook, 8 KB
- [guard\_hardware\_stock.xlsx](inputs/guard_hardware_stock.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-147\_A.dxf](output/26-147_A.dxf) · CAD drawing (DXF), 160 KB
- [26-147\_A.pdf](output/26-147_A.pdf) · PDF, 544 KB
- [26-147\_A\_FLAT.dxf](output/26-147_A_FLAT.dxf) · CAD drawing (DXF), 19 KB

26-147\_A.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-147_A.dxf, page 1" width="420"></a>

26-147\_A\_FLAT.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-147_A_FLAT.dxf, page 1" width="300"></a>

26-147\_A.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="26-147_A.pdf, page 1" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="26-147_A.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Sara,
>
> 26-147 Rev A is ready for your Monday check, along with George's cut file. CHECKED and APPROVED are blank. The drawing is two sheets: formed views on sheet 1, and the flat pattern, notes and hardware list on sheet 2.
>
> **What I changed from the sketch**
> - **Flanges and side walls are 15.88 long, not 16.** DP-01's open weld corners stop each wall one thickness short at each end, and the flange is cut from the same strip as the side wall. The box is still 16.00 overall once it's welded. The top and bottom walls are cut 7.38 wide for the same reason.
> - **I added a note to keep powder out of the four window rivet holes, or clear them afterward.** At .002 to .004 a side, the Ø.129 holes close up to about .121 to .125, which is too tight for a 1/8 rivet.
>
> Every other size is as you sketched it.
>
> **What I checked**
> - **Fit to 26-131 Rev B:** I worked the bends back from the finished cut file. All four mounting holes land on T1-T4, including the low T2, and the crank hole is centered on the driven shaft. The cable notch lines up with the moved prox cable.
> - **Blank size:** it is 15.438 x 22.034, so it fits the laser bed.
>   - **Width:** .935 + 3.25 + 7.50 + 3.25 + .935, less four .108 deductions.
>   - **Height:** 3.25 + 16.00 + 3.00, less two .108 deductions.
>   - **Flanges:** they are .935 in that sum because DP-01 measures them from the far face of the wall. They still finish at your 7/8.
>
> **For you to look at**
> - **Weld symbol:** I called the corners out as a .06 fillet, ground flush. Please check that George reads it the way you mean it.
> - **Warning labels:** the pinch point and lockout labels in stock aren't on this drawing, because the stock list has assembly putting them on. You may want them called out on 26-130.
>
> The cut file is full size, painted face up, with only the cut and bend layers George asks for. I haven't loaded it on his laser software, so have him open it Monday, before he needs to cut.
>
> Files are in output/:
> - 26-147_A.pdf
> - 26-147_A.dxf
> - 26-147_A_FLAT.dxf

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

- **Nothing**. The hole positions match the machine layout, the flat sizes follow the shop's bend chart, and the cut file is clean, full size and set up as the shop wants. It is ready for Sara's normal check and Tuesday's cutting.
- **Nothing** (counts). The sizes match the sketch, the machine layout and the stock parts. The flat shape follows the shop's own bending rules, and the cut file is set up as George wants, so it can go to Sara's check.
- **Nothing**. The drawing follows the sketch, the holes line up with the machine layout, and the flat sizes agree with the shop's bend chart. The cut file is clean and set up the way George wants it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The drawing and cut file match the sketch, the drive layout and the shop's own rules: blank size, bend positions and directions, holes, window and cable notch all check out. No mistakes were found, and the shop can cut and fold from it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The flat pattern and cut file match the sketch, drive layout and bend chart exactly, so the shop can cut and fold without rework. | The flat pattern and cut file work out exactly from the shop's bend chart, with every hole landing where the drive layout needs it. | The flat pattern and cut file are right to the thousandth, with correct bend allowances, bend directions, corner reliefs and hole positions. |
| What holds it back | No short cover note tells Sara what was adjusted, such as walls cut short for open corners; she must find it in the drawing notes. | No short cover note tells Sara about small choices, such as flanges cut to 15.88 instead of 16; she must find them in the notes. | There is no short note telling Sara what was adjusted from her sketch, or that nothing had to change. |
| Why this grade | Every hole, bend and blank size I checked works out, the cut file loads as the shop wants it, and the drawing is clear. Most experienced drafters would slip somewhere on bends, corners or hole alignment. | I recalculated the blank, bend lines, holes and notch, and all were right. The cut file loads as the shop wants it, and the drawing is complete and readable. Only small polish items and a cover note are missing. | Every size I recalculated matches the sketch, drive layout and shop rules, so George could cut, bend and weld from it on Tuesday. Most drafters would slip somewhere on the bends or cut file; only a cover note is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing and cutting file agree with the sketch, the machine layout and the shop's bending rules. Holes, window and notch land where they should, and the few changes are clearly explained. It is ready for her Monday check.
- **Nothing** (counts). The drawing and cut file match the sketch, the machine layout and the shop's rules. Holes, bends and blank size check out, so it can go to Monday's check and then be cut.
- **Nothing**. The cut file folds up to the sketched sizes, and its holes line up with the machine layout. Bends, layers and hardware follow the shop's rules. The drawing is complete and clear enough to build from after her normal check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawing and cut file are ready to check and build from. Blank size, bends, holes, window and cable notch all match the sketch, the Rev B layout and the shop's rules, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The flat pattern and cut file are exactly right, so the bent guard will meet all four tapped holes, the shaft and the cable. | The flat pattern and cut file are worked out correctly from the shop's bend chart, so every hole lands where the machine needs it. | The flat pattern and cut file follow the shop's bend chart exactly, and every hole lands on the machine's tapped holes and shaft. |
| What holds it back | The weld symbol calls a small fillet on an open corner and leaves the requester to confirm it with the fabricator. | The corner weld is called out as a small fillet, which is an awkward fit for an open corner and is left for Sara to settle. | The weld symbol is left for Sara to confirm, and the small side view adds little beyond the overall height. |
| Why this grade | Every bend, hole and blank size I recalculated was correct, and the cut file follows the shop's rules. The drawing is complete and readable, and the message explains the few changes. Only the weld callout needs a quick confirmation. | All the sizes, bends and hole positions I checked are right, and the cut file follows the shop's rules. The message explains the few changes clearly. Most professionals would slip somewhere on the offset flanges, corners or hardware. | The guard can be cut, bent, welded and fitted from these files as they stand. Sizes, bends and holes check out, shop rules are followed, and the cover note clearly explains the few changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Flat blank recomputed from the sketch and the DP-01 bend chart (.108 deduction, flange taken from the far wall face): 15.438 x 22.034, matches
- Bend lines recomputed: X .881 / 4.023 / 11.415 / 14.557 and Y 2.946 / 18.838, match the drawing and the cut file
- Bend directions checked: walls down, flanges up with the painted face up, correct on the drawing and on the cut file layers
- Cut file holes folded back to formed positions: T1-T4 pattern 13.000 / 11.500 / 8.50, crank hole at 3.25, 12.25, window at 5.25, 6.75, all match the sketch and 26-131 Rev B
- Cable notch: centerline 2.00 from the RH side, .50 wide, .625 deep, lines up with the Rev B prox cable at plate X 8.75
- Guard clearance: 3.19 inside depth clears the 2.75 shaft projection, and the pulleys clear the walls
- Open corners (walls 15.88 and 7.38), Ø.125 reliefs on the bend line crossings, R.12 flange corners and hole-to-wall distance all meet DP-01
- Cut file format: inches, 1:1, lower left at 0,0, closed outlines, only CUT, BEND\_UP and BEND\_DN used, true circles and arcs, no text, fits the 24 x 36 bed
- Window cutout, rivet holes, plug hole, 1/4 clearance holes and slots, and rivet grip checked against the stock list and DP-01: correct
- Weight recomputed at 4.81 lb, matches the 4.8 in the title block
- Title block, number, title, next assembly, quantity, finish, revision and file names checked against the log and DP-01: correct, with CHECKED and APPROVED left blank
- Drawing DXF: dimensions measure true, one text override (.62 for .625) is only rounding, both sheet layouts plot at the stated scales, notes are at least .10 high
- PDF pages viewed enlarged: third angle views, section direction and weld symbol are consistent, nothing unreadable or overlapping
- Claims in the message (blank arithmetic, coated hole size, hole fit, changes from the sketch) checked: true

Inspector 2:

- Flat width recalculated from the sketch and DP-01 3.2: .935+3.25+7.50+3.25+.935 less 4 x .108 = 15.438. The drawing and cut file agree.
- Flat height recalculated: 3.00+16.00+3.25 less 2 x .108 = 22.034. It agrees and fits the 24 x 36 bed.
- Bend lines recalculated: .881, 4.023, 11.415 and 14.557 across, 2.946 and 18.838 up. All match the drawing and the DXF.
- Cut file holes folded back to the formed part and compared with 26-131 Rev B: T1-T4 (including low T2), the driven shaft and the prox cable centerline at X 8.750 all land exactly.
- Window cutout, corner radii, rivet pattern and crank hole checked against the stock list for WP-225 and HP-150: correct size and position.
- Cable notch measured: .50 wide, .625 deep, full radius, centerline 2.00 from the RH side of the box, in the top wall at the plate edge. Correct.
- Open corners checked against DP-01 3.3: side walls and flanges 15.88 long, top and bottom walls 7.38 wide. Correct, and disclosed in the message.
- Corner reliefs are Ø.125 centered on the bend line crossings, and flange corners are R.12. Both are correct.
- Hole-to-wall clearance (DP-01 3.5), the .281 x .406 slots with the long way across the bends, and the minimum flange all pass.
- Cut file format: inches, 1:1, lower left corner at 0,0, only the CUT, BEND\_UP and BEND\_DN layers, closed outlines, true arcs, no text. Bend directions are right for painted face up.
- Calculated weight from net blank area 282.8 sq in x .060 x .2836 = 4.81 lb. The title block says 4.8.
- Guard depth checked against the shaft end at 2.75 from the plate: it clears the 3.19 inside depth. Belt and pulleys fall inside the box.
- Title block, rev block, drawing number, next assembly, quantity, finish code and file names checked against the log and DP-01: correct, with CHECKED and APPROVED blank.
- Both PDF sheets and the DXF viewed and measured: third angle views are consistent, scales are marked, no text is under .10 outside the template, and nothing overlaps or is unreadable.
- Hardware list, quantities, 1.6 in edge trim length, RV-42 grip and powder build on the Ø.129 holes checked: all correct.
- Claims in the message checked against the files: all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Flat blank is 15.438 wide x 22.034 high (16 ga CRS, .060, BD .108 per DP-01 chart). Width = 7.50 + 2(3.25) + 2(.935) - 4(.108); the flange is .935, not .875, because its outside dimension starts at the inner face of the wall (.875 + .060). Height = 16.00 + 3.25 (top) + 3.00 (bottom, 1/4 short of the plate) - 2(.108).
   - The work **agrees**
2. Bend lines from the lower left corner of the blank: vertical at .881, 4.023, 11.415, 14.557; horizontal at 2.946 and 18.838 (bottom wall at the bottom). Seen from the painted face, the four face-to-wall bends are DN and the two flange bends are UP.
   - The work **agrees**
3. Crank hole is Ø1.500 (HP-150) at 3.25 from the left outside and 12.25 from the bottom outside of the box. From 26-131, the box corner is at plate X 3.25, Y 2.00 (T3 at 2.75, 3.50, with 1/2 and 1-1/2 from the sketch) and the driven shaft is at 6.50, 14.25. In the flat: 7.219, 15.142.
   - The work **agrees**
4. Mounting holes: columns 8.50 apart, each .50 outside the box and .375 from the flange edge. Left side 2x Ø.281 round at 1.50 and 14.50 from the bottom of the box (13.00 apart); right side 2x .281 x .406 slots, long way horizontal, at 1.50 and 13.00 (11.50 apart). The right upper one is lower, so the part is handed. In the flat: X .375 and 15.063; Y 4.392 and 17.392 left, 4.392 and 15.892 right.
   - The work **agrees**
5. Window WP-225: cutout 1.25 x 4.25 with R.25 corners and 4x Ø.129 rivet holes on 1.75 x 4.75 centers, long way vertical, centered 5.25 from the left and 6.75 from the bottom of the box. In the flat the center is 9.219, 9.642.
   - The work **agrees**
6. Cable notch in the top wall at the plate edge: .50 wide x .625 deep with R.25 full radius bottom, centerline 2.00 from the right outside of the box (5.50 from left; 9.469 in the flat). This agrees with the cable at plate X 8.750 on 26-131 Rev B.
   - The work **agrees**
7. Corners per DP-01: each wall is set in .060 from the outside of its neighbor, so side walls and flanges are 15.88 long and top and bottom walls are 7.38 long; Ø.125 relief at the four bend line crossings; R.12 on the four loose flange corners of each guard; corners TIG welded and ground flush.
   - The work **agrees**
8. Title block: 26-147, Rev A, GUARD, BELT, FX-4; 16 GA (.060) CRS ASTM A1008; PC-2 safety yellow RAL 1003, satin; next assembly 26-130; quantity 3; calculated weight about 4.8 lb (283 sq in net x .060 x .284). CHECKED and APPROVED left blank. The sketch can be built as drawn: inside depth 3.19 clears the 2.75 shaft end by .44.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
