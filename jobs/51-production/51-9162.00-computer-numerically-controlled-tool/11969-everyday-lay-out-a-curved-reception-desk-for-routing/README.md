# Lay out a curved reception desk for routing

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11969

> **O\*NET task:** Prepare geometric layouts from graphic displays, using computer-assisted drafting software or drafting instruments and graph paper.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redraw an approved curved reception desk from PDF shop drawings as a full-size CAD layout of 15 routed parts, with a dimensioned check plot. |
|:---|:---|
| Employer (invented) | Verdigris Valley Millwork, Tulsa, OK |
| To hand over | DXF layout (assembled plan plus 15 flat parts) and dimensioned 11 x 17 PDF check plot |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Martinez <gmartinez@verdigrisvalleymillwork.com>  
> **To:** Jesse Novak <jnovak@verdigrisvalleymillwork.com>  
> **Cc:** Emma Henderson; George Mejia  
> **Date:** Tuesday, November 10, 2026, 7:42 AM  
> **Subject:** 26-318 RD-1 layout for the router
>
> Jesse,
>
> RD-1, the curved reception desk for Crow Creek Pediatrics, came back from the architect approved as noted. Redfork only gives us PDFs, so we need our own geometry before it can go to the router. Please draw it up today and tomorrow.
>
> Work from the four shop drawing sheets. Draw from the dimensions, don't trace the PDF. Helen Meyer's red notes on SD-1 override what's printed under them.
>
> I need two things in one DXF:
>
> - the assembled plan, full size, with the parts in position
> - every part Deepa's cut list routes to CNC, drawn flat and tagged
>
> Follow CNC-04 for layers, pockets, which way up, and how to develop the bending ply. Start from the template. Skip the saw and bench parts. No nesting and no toolpaths, George will do those in CAM.
>
> Send me:
>
> 1. 26-318_RD-1_layout.dxf
> 2. 26-318_RD-1_checkplot.pdf, 11 x 17, dimensioned so Emma can check every part against the shop drawings without opening CAD
>
> George has the router open Thursday morning, so I need both by end of day Wednesday.
>
> Attached:
> - 26-318_RD-1_shop_drawings_reviewed.pdf
> - 26-318_RD-1_cut_list.xlsx
> - CNC-04_DXF_layout_standard_RevE.docx
> - VVM_CNC_template.dxf
>
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-318\_RD-1\_cut\_list.xlsx](inputs/26-318_RD-1_cut_list.xlsx) · Excel workbook, 7 KB
- [26-318\_RD-1\_shop\_drawings\_reviewed.pdf](inputs/26-318_RD-1_shop_drawings_reviewed.pdf) · PDF, 115 KB
- [CNC-04\_DXF\_layout\_standard\_RevE.docx](inputs/CNC-04_DXF_layout_standard_RevE.docx) · Word document, 96 KB
- [VVM\_CNC\_template.dxf](inputs/VVM_CNC_template.dxf) · CAD drawing (DXF), 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-318\_RD-1\_checkplot.pdf](output/26-318_RD-1_checkplot.pdf) · PDF, 2.0 MB
- [26-318\_RD-1\_layout.dxf](output/26-318_RD-1_layout.dxf) · CAD drawing (DXF), 575 KB

26-318\_RD-1\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-318_RD-1_layout.dxf, page 1" width="420"></a>

26-318\_RD-1\_checkplot.pdf (the first 4 of 11 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-318_RD-1_checkplot.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="26-318_RD-1_checkplot.pdf, page 2" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="26-318_RD-1_checkplot.pdf, page 3" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="26-318_RD-1_checkplot.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Gloria,
>
> RD-1 is ready for the router: all 15 parts Deepa routes to CNC are drawn and tagged, along with the full-size assembled plan. I laid the plan over SD-1 and SD-2 as a check, and it only differs at Helen's two changes. I haven't opened the DXF in our CAD or in George's CAM software, so he should do a test import before Thursday.
>
> **Helen's red notes are in**
> - The TT front corners are R3 at both ends instead of R2. The back corners stay R1/2.
> - The last grommet in WS-2 is at 66° instead of 72°.
>
> **Where Emma should look first**
> - **Bending ply:** each layer is developed at its own mid-thickness radius, R95.4375 inner and R95.8125 outer. The slots are placed at the same radius.
>
> | Skin | Cut length |
> |---|---|
> | SK-1 | 59.965 |
> | SK-2 | 79.954 |
> | SK-3 | 80.268 |
> | SK-4 | 60.201 |
>
> - **RB-1 cable holes:** they are 5.500 and 25.500 up from the bottom of the part. SD-4 gives 6 and 26 above the floor, and the rib starts 1/2 above the floor.
> - **GB-1 notch:** the inside corner is R1/4 per CNC-04, because the shop drawing gives no radius.
>
> **For George**
> - The draw-bolt slots are 3/8 wide, as in CNC-04 Fig. 1, so the standard 1/2 tool won't fit them. All 16 pockets need a smaller cutter for the slot.
> - The top plate dados and draw-bolt pockets are on the PKT_B layers, drawn as seen from above and not mirrored.
>
> **My choices**
> - In the plan, shared edges are drawn once, so the parts there are not separate closed shapes. The cut parts are.
> - EP-1 and the back skin face are dashed in for reference. MP-1 and AG-1 are left out.
> - The template's dimension styles use a comma for the decimal, so I set mine to a point.
> - The title block says J. Novak, 11/11/2026. Change it if you want something else there.
>
> The check plot is 11 sheets: two of the assembled plan and nine of parts. Sheet 2 also has a list of every part with its overall size and sheet number.
>
> Files are in output/:
> - 26-318_RD-1_layout.dxf
> - 26-318_RD-1_checkplot.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every routed part is drawn to the approved sizes, with the architect's red notes included and the shop standard followed. A few labels on the check plot have lines through them but still read correctly.
- **Nothing** (counts). All 15 router parts are drawn to the shop drawing sizes, with the architect's red changes and shop layering rules followed. The few labels crossed by lines are still readable and correct, so checking and cutting can go ahead.
- **Nothing**. All 15 router parts are drawn, and the sizes, holes and pockets checked match the shop drawings, including both red corrections. The few labels crossed by lines are still readable and don't affect cutting.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the check plot, lines run through a few labels: the R95.250 radius on all four wall plates (sheets 7 and 8), the 2.000 notch depth (sheet 9) and the 0° label (sheet 1). They should sit clear, though each is still readable and correct. *(layout or craft)*

The verdict: The cutting file is accurate and ready for the router: all 15 parts match the shop drawings, the architect's red corrections and the shop standard. The only flaw is cosmetic, with a few check-plot labels crossed by lines but still readable.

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
| What it does best | Every routed part is drawn to the figured dimensions, with both red notes, the skin developments and underside pockets all handled correctly. | All 15 routed parts are drawn to the figured dimensions, with both red notes, underside pockets and bending-ply lengths handled correctly. | All 15 routed parts are drawn correctly, with the architect's red notes, underside pockets and flattened curved skins handled as the shop standard requires. |
| What holds it back | A few check plot labels have lines running through them, such as the R95.250 radius on the wall plates. | A few check plot labels, such as the R95.250 radius on the wall plates, have dimension lines running through them. | A few check plot labels, such as the R95.250 radius on the wall plates, have dimension lines running through them. |
| Why this grade | All 15 router parts and the assembled plan are correct and on the right layers. The check plot lets Emma verify each part without CAD. Most professionals would slip somewhere on a job this fiddly; here only label placement is untidy. | George can program from this file as it stands, and Emma can check every part on paper. It avoids the usual traps: superseded notes, mirrored parts, wrong skin lengths. Only a few crossed labels are untidy. | Close testing found no error that would spoil a part. The check plot shows every size, explains converted dimensions and enlarges tricky details, so Emma can check it without CAD. Only a few crossed labels need tidying. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 15 router parts match the shop drawings, the architect's red corrections and the shop standard. A few dimension numbers on the check plot are crossed by lines, but they are correct and can still be read.
- **Nothing** (counts). All 15 routed parts match the shop drawings, the architect's red notes and the shop standard, and the cutting file is clean. A few dimension numbers are crossed by lines but still readable and correct.
- **Nothing**. All 15 router parts are drawn, tagged and sized to match the shop drawings, with both red-note changes made. A few dimension numbers have lines through them but are still readable and correct.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On check plot sheets 7, 8 and 9, a few dimension numbers have another dimension's line running through them: R95.250 on the four wall plates and 2.000 on the gable notch. They should sit clear, though the values are right and readable. *(layout or craft)*

The verdict: All 15 router parts are drawn accurately to the shop drawings, with the architect's red-note changes, pocket layers and flattened bending-plywood lengths all correct. The only flaw is cosmetic: a few check plot dimensions have lines running through their numbers.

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
| What it does best | All 15 routed parts are drawn to the right size, with the red-note changes, the bending ply lengths and the underside pockets handled correctly. | All 15 routed parts are drawn correctly to the shop standard, with the architect's red changes and bending-ply lengths worked out right. | All 15 routed parts are drawn to the figured dimensions, with both red notes, the pocket sides and the bending-ply lengths handled correctly. |
| What holds it back | A few dimension numbers on sheets 7 to 9 have other dimension lines running through them, and the file was never test-opened in CAD or CAM. | A few dimension numbers on sheets 7 to 9 have other dimension lines running through them, though they stay readable. | A few dimension numbers on sheets 7 to 9 have other dimension lines running through them, and the file was not test-opened in CAD or CAM. |
| Why this grade | Every part is present, correctly sized and on the right layer, so the router file can be used as it is. The check sheets are thorough, and the message flags the real shop concerns. Only small drafting overlaps remain. | The router file is clean and complete, and it avoids the traps in the drawings. The check sheets let a colleague verify every part, and the note warns the operator about tooling. Most professionals would slip somewhere. | Every part is present, correctly sized and set up to the shop's own standard. The checking drawings are easy to follow, and the message warns about the narrow slots. Most professionals would slip somewhere on a job this detailed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt TT-1, TT-2, WS-1, WS-2 and DP-1 to DP-4 from the SD-1, SD-2 and SD-4 figures and compared them with the DXF. Profiles, grommets, power feeds, dados and draw-bolt pockets match within rebuild tolerance.
- Checked the TT and WS-2 corner arcs separately. TT front corners are R3 and back corners R1/2 at both ends. The WS-2 inner corner is R2. All are tangent.
- Helen's red notes: R3 TT front corners and the WS-2 grommet at 66° on R87 are in the cut parts, the plan and the check plot.
- AT-1: 42 x 36, notch .875 x 9 with R1/4 corner, R6 and R2 corners, and pockets 4, 13.5 and 23 from the R90 line are all correct.
- RB-1: 4.5 x 39.875, with holes at 5.5 and 25.5 from the part bottom. This is correct because the rib starts 1/2 AFF.
- GB-1: 24 x 28.875, 3 x 2 notch with R1/4 corner, 30° slope meeting the nose 4 down, and tangent R8 and R1/2 arcs are all correct.
- Skins: recalculated at R95.4375 and R95.8125, the lengths are 59.965, 79.954, 80.268 and 60.201. Slot centers, sizes and heights are correct, with the 0° end at left as seen from the public side.
- Draw-bolt pockets: 16 in total, each matching CNC-04 Fig. 1 (Ø1-3/8 bore at 1-3/4, 3/8 slot, 1/2 past the edge), on PKT\_B\_0625.
- Dados: bottom plates are on PKT\_F\_0250 and top plates on PKT\_B\_0250, not mirrored. End dados are 3/4 in and 1/2 past the open sides, as in Fig. 2.
- CNC-04 rules: closed polylines with true arcs, correct layers, mid-angle up, 15 parts each drawn once and tagged to match the cut list, and at least 13 inches between parts.
- Assembled plan: C is at 0,0. Ribs, gables, plate splices, skin joints, tops and seams sit at the SD-1 and SD-2 positions.
- DXF opens and audits with no errors. It is AC1024 (DXF 2010) in inches. All model-space dimension text matches the measured geometry with no typed overrides.
- Check plot: viewed all 11 sheets. They are 11 x 17, scales match the viewports, every part is dimensioned, and the sheet 2 parts table agrees with the geometry.
- Message: the skin table, 16-pocket count, 3/8 slot warning, template comma-decimal note and sheet count are all true.

Inspector 2:

- Rebuilt TT-1, TT-2, WS-1, WS-2, AT-1 and DP-1 to DP-4 from the figured dimensions and compared with the DXF. Radii, end lines, corner radii, notch and feature positions agree within 0.001.
- Red notes: TT front corners are R3 at both ends with back corners R1/2, and the last WS-2 grommet is at 66° on R87. Both correct.
- Skins: SK-1 to SK-4 recomputed at R95.4375 and R95.8125 give 59.965, 79.954, 80.268 and 60.201. Slot positions, sizes and 0°-at-left orientation are correct.
- Draw-bolt pockets: 16 in total, the right count on each part. Offsets from the outer edge, 1.75 bore setback, 3/8 slot, 1-3/8 bore and 1/2 overrun match SD-1 and CNC-04 Fig. 1.
- Dados: 8 on PKT\_F\_0250 and 8 on PKT\_B\_0250, at every rib. End dados are flush and run 1/2 past the open sides, and the top plates are not mirrored. Correct.
- RB-1 holes are 5.5 and 25.5 from the part bottom (6 and 26 AFF less 1/2). GB-1 slope, R8 tangent points, R1/2 nose and R1/4 notch recompute correctly.
- Assembled plan: C at 0,0; ribs, gables, plate splices, skin joints, power feeds and grommets are all in the right place and orientation.
- DXF structure: audit shows no errors. Cut profiles are closed polylines with true arcs, layers match the template, no splines, 15 correct tags, parts more than 6 in apart and more than 12 in from the plan.
- Check plot: all 11 sheets viewed at 11 x 17. Viewport scales match the stated scales, every dimension's text matches its measured geometry, and every part has size, radii, angles, locations and depths.
- Message claims checked (pocket count, cut lengths, comma decimal in the template dimension styles, sheet count, parts left out). All true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fifteen distinct flat parts, each drawn once: TT-1, TT-2, WS-1, WS-2, AT-1, DP-1 to DP-4, RB-1 (qty 8), GB-1 (qty 4), SK-1 to SK-4. These are the CNC rows of the cut list; EP-1, MP-1, AG-1, BS-1, SC-1 and SP-1 are saw or bench and are not laid out as cut parts.
   - The work **agrees**
2. Front skins developed at mid-thickness (CNC-04 sec. 5), all 40.875 high. Inner layer R95.4375: SK-1 (36 deg) 59.965 long, SK-2 (48 deg) 79.954, total 139.919. Outer layer R95.8125: SK-3 (48 deg) 80.268, SK-4 (36 deg) 60.201, total 140.468.
   - The work **agrees**
3. Light slot centers from the lower-angle (left, seen from public side) edge of each skin: SK-1 29.983 and 49.971; SK-2 9.994, 29.983, 49.971; SK-3 30.100, 50.167, 70.234; SK-4 10.033, 30.100. Inner openings 2.5 x 25 with R.25 corners, 8.5 to 33.5 up; outer 1.5 x 24 obround, 9 to 33 up.
   - The work **agrees**
4. Architect's red notes applied: outer end corners of TT-1 and TT-2 are R3, not R2 (TT-1 fillet center at X -1.500, Y 95.988 with C at 0,0 and the 0 deg line on +Y; tangent to the end line at 1.500, 95.988 and to R99 at -1.547, 98.988). The third grommet is at 66 deg, not 72: center X -79.478, Y 35.386 at R87. Others: 24 deg = -35.386, 79.478; 48 deg = -64.654, 58.214.
   - The work **agrees**
5. TT end edges are parallel to the 0 and 84 deg lines and 1.5 beyond them, not radial. Overall sizes with mid-angle up (TT-1 15 deg, TT-2 57 deg): TT-1 52.018 x 17.178, TT-2 90.186 x 23.778, WS-1 and WS-2 64.506 x 31.184, DP-1 and DP-4 49.305 x 7.592, DP-2 and DP-3 86.485 x 14.391.
   - The work **agrees**
6. GB-1 profile: the 30 deg slope from (24, 24.875) meets the leg line x = 10 at y = 16.792. R8 fillet center (18, 12.173), tangent to the leg at (10, 12.173) and to the slope at (14, 19.101). R.5 at the nose, R.25 in the 3 x 2 notch.
   - The work **agrees**
7. Plates R90.75 to R95.25. Dados .75 wide at 0, 12, 24 ... 84 deg, with the 0 and 84 deg dados set inside the plate ends, running .5 past every open edge: DP-1 three (0, 12, 24), DP-2 five (36 to 84), DP-3 five (0 to 48), DP-4 three (60, 72, 84). DP-1 and DP-2 on PKT\_F\_0250, DP-3 and DP-4 on PKT\_B\_0250, unmirrored. 2 x 4 obround feeds at R93 in the bottom plate only: 18 deg in DP-1, 66 deg in DP-2.
   - The work **agrees**
8. Draw-bolt pockets, all PKT\_B\_0625: TT seam at R97.5 and R87.5 on both parts; WS seam (42 deg) and 0 deg seam at R86, R76.5 and R67 on both sides. Counts: TT-1 2, TT-2 2, WS-1 6, WS-2 3, AT-1 3, 16 in all. Bore centers 1.75 from the seam, slots running .5 past it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
