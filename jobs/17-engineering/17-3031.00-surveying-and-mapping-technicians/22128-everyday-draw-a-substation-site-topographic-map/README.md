# Draw a substation site topographic map

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22128

> **O\*NET task:** Prepare topographic or contour maps of land surveyed, including site features and other relevant information, such as charts, drawings, and survey notes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a field crew's survey shots and notes into a finished one-foot contour map of a rural tract where a power cooperative plans a substation. |
|:---|:---|
| Employer (invented) | Russell Creek Power Cooperative, Inc., Columbia, KY |
| To hand over | 24 x 36 topographic survey sheet (PDF) and its CAD drawing (DXF) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Richards <prichards@russellcreekpower.coop>  
> **To:** Cheyenne Kelley <ckelley@russellcreekpower.coop>  
> **Cc:** Josiah Wright <jwright@russellcreekpower.coop>  
> **Date:** Thursday, July 16, 2026, 7:52 AM  
> **Subject:** Pickett Chapel sub site: topo sheet, job 2618
>
> Good morning Cheyenne,
>
> Josiah and Yasmin wrapped up the field work at Pickett Chapel yesterday, so this one is ready for you. Please draw up the topographic map of the option tract for Hannah Bailey in Substation Design. She'll set her pad, drainage and entrance off it, and the geotech will use it to lay out borings.
>
> Everything is in the job folder:
>
> - Josiah's point file and his field notes. Read the notes before you build the surface. He has an elevation fix in there for one run of shots, plus the measure-down and the barn tie.
> - Hannah's request, SR-26-041, with the scale, the limits and what she needs shown
> - My boundary base from May. Bring it in as is.
> - Our sheet template, the field code list and the SM-12 standard
>
> What I need back is the finished sheet, drawing 2618-T1:
>
> 1. `2618-T1.pdf`, the 24 x 36 sheet plotted to scale at 1" = 30'
> 2. `2618-T1.dxf`, the drawing behind it, with the contours at elevation and the surface triangles on their own layer. Hannah will build her grading surface from this file.
>
> Leave the signature and seal for me. I'll go over it Monday morning, July 20, and get it to Hannah that afternoon.
>
> Thank you for taking this on. Your Line 041 sheets last month were lovely, and Hannah asked if you'd be the one doing this one too.
>
> Peggy
>
> Peggy Richards, PLS  
> Survey & Mapping Supervisor  
> Russell Creek Power Cooperative, Inc.  
> Columbia, Kentucky

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2618\_boundary\_base.dxf](inputs/2618_boundary_base.dxf) · CAD drawing (DXF), 30 KB
- [2618\_field\_notes.pdf](inputs/2618_field_notes.pdf) · PDF, 29 KB
- [2618\_topo\_pts.csv](inputs/2618_topo_pts.csv) · CSV table, 19 KB
- [RCPC\_field\_codes\_and\_layers.xlsx](inputs/RCPC_field_codes_and_layers.xlsx) · Excel workbook, 10 KB
- [RCPC\_survey\_template\_24x36.dxf](inputs/RCPC_survey_template_24x36.dxf) · CAD drawing (DXF), 56 KB
- [SM-12\_topo\_sheet\_standard.docx](inputs/SM-12_topo_sheet_standard.docx) · Word document, 38 KB
- [SR-26-041\_survey\_request.pdf](inputs/SR-26-041_survey_request.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2618-T1.dxf](output/2618-T1.dxf) · CAD drawing (DXF), 835 KB
- [2618-T1.pdf](output/2618-T1.pdf) · PDF, 171 KB

2618-T1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2618-T1.dxf, page 1" width="420"></a>

2618-T1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2618-T1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Good morning Peggy,
>
> Sheet 2618-T1 is finished: the 24 x 36 PDF at 1" = 30' and the DXF behind it. Signature, seal, date and Checked by are blank for you. I had no Civil 3D here. The DXF passed a file check and I plotted the sheet from it, but please open it once in Civil 3D before it goes to Hannah.
>
> **Corrections from Josiah's notes**
> - **Swale run:** I lowered points 428 through 463 by 1.64 ft.
> - **Point 537:** left out; 538 is used.
> - **18" RCP:** the east invert is 868.85, from the 2.10 measure-down. The 2.60 is the box floor. The pipe is 31 ft at 1.0%.
> - **24" CMP:** 48 ft at 1.9%.
> - **Barn:** the northwest corner is computed from the other three, and they match his taped dimensions.
>
> **Please look at these Monday**
> 1. **Your boundary base:** the lines and wording are unchanged. Three road-side bearing labels sat on the fence, so I moved each about 4 to 7 ft and added a short leader. I also moved the vicinity map to its panel on the sheet.
> 2. **Utilities inside the tract:** poles 3317 to 3320 are about 4.5 to 6 ft inside the tract line. The buried telephone line is about 1 ft inside for most of the frontage. Your base shows no easement for either one.
> 3. **Water main:** the paint marks pass about 2 ft from the south end of the 24" CMP. Hannah should know this before she changes that outlet.
> 4. **Sinkhole:** it is a closed low about 5 ft deep, with its bottom at 883.9 and its low rim near 889.1. It drains nowhere on the surface.
> 5. **Line 041 clearance:** 45.35 ft over the road centerline at 88°F on July 14. A note on the sheet says this is not maximum sag.
>
> **Drafting choices**
> - **Surface for Hannah:** she should build from the triangles on V-TOPO-TINN, which hold the shots exactly. I rounded the contours slightly, within about 0.06 ft of that surface. Everything else is flat at elevation 0, except the no-plot 3D breaklines.
> - **Lane entrance:** the road shoulder line crosses both lane edges there, about 0.35 ft lower. I held the lane elevations.
> - **25 kV line:** beyond the two end poles I carried it straight on, since the next poles were not shot.
> - **Coverage:** the shots reach 10 ft outside the tract except along part of the north line near the northwest corner, where they fall up to 3 ft short. The contours stop at the shots.
> - **Drawn date:** I used 7/16/26. Please change it if you want another date.
>
> Files are in output/:
> - 2618-T1.pdf
> - 2618-T1.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The field corrections, ground surface, contours, pipes, wire heights and boundary all check out against the crew's notes. Two small line tags overlap neighbouring lettering, but positions are right and the meter is separately named.
- **Nothing** (counts). The ground heights, contours, pipes, wire clearance and boundary match the field records, including the crew's corrections. Two small spots of overlapping utility lettering mislead nobody, because the lines are placed correctly and the meter is named separately.
- **Nothing**. The ground surface, field corrections, pipes, wire heights and utilities check out against the crew's records. The only confirmed fault is a few overlapping line letters, which mislead nobody. It is ready for the surveyor's review.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The buried telephone line's "UGT" letters print over the "WM" in the water meter symbol, and touch the overhead line's "OHE" letters at the southwest corner pin. The office standard wants labels clear of each other. Positions are right and a separate label names the meter. *(layout or craft)*

The verdict: A sound, complete topographic sheet: the field corrections, ground surface, contours, pipe figures, wire clearance and boundary all check against the survey data. The only fault found is a few utility-line letters printing over each other along the road, which misleads no one.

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
| What it does best | Every field correction was carried into the ground surface, so the engineer can grade directly from the drawing file. | The ground surface is right: the 1.64 ft rod error is corrected on exactly the right shots and the bad shot is left out. | Every field-note correction reached the surface: the swale rod-height fix, the bad shot removed, the pipe measure-down and the computed barn corner. |
| What holds it back | The crowded strip along the road has utility letters printing over the water meter symbol and touching each other. | Lettering is crowded along the road frontage, with telephone line letters printed over the water meter symbol and several long crossing leaders. | The road frontage is crowded, with telephone line letters printing over the water meter symbol and touching the overhead line's letters. |
| Why this grade | The elevation fix, rejected shot, pipe measure-down and blocked barn corner were all handled correctly, and everything requested is shown. Only tiny label overlaps remain, so the supervisor could review and pass it on almost untouched. | Every field correction was applied, pipe and wire figures are right, and everything the designer asked for is shown. The CAD file holds a usable 3D surface. Only minor label overlaps remain, which many working drafters would also leave. | The map and CAD file are correct, complete and ready for the supervisor's review. The field errors that would have spoiled the ground surface were all fixed, and only a couple of overlapping labels need tidying. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The field corrections are applied, the surface matches the survey shots, and everything requested is shown. The remaining faults are a few crowded labels, one unticked small ring and a slightly understated margin gap; none affects the design.
- **Nothing** (counts). The ground surface matches the corrected field shots, and the pipes, wire clearance, sinkhole and boundary are right. The few crowded labels and missing tick marks mislead nobody, so it is ready for the surveyor's review and signature.
- **Nothing**. The ground model matches the field shots with the crew's corrections applied, and pipes, clearances and utilities are clearly shown. The overlapping labels, missing ticks and slightly short north margin would not mislead the designer or drillers.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says the ground shots fall up to 3 ft short of the requested 10 ft margin along part of the north line. The largest gap is about 3.8 ft. The tract itself is fully covered. *(fact or figure)*
2. Along the road, the buried telephone line's "UGT" lettering prints over the water meter symbol, and the 69 kV line runs through an "OHE" label. The office standard says to keep labels clear; separate labels still identify these features. *(layout or craft)*
3. The smallest ring at the bottom of the sinkhole, the 884 ft contour, lacks the tick marks the office standard requires on closed low spots. The five rings around it have them, and the bottom elevation is labeled. *(layout or craft)*

The verdict: The map is accurate and ready for the surveyor's review: the field corrections, ground surface, pipes, wire clearance and boundary all check out against the files. Only small slips remain: two overprinted labels, one unticked sinkhole ring and a slightly understated coverage gap.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every field-note correction is applied properly, and the surface triangles match the corrected shots, so the designer can grade from the file. | It applies every field-note correction properly and delivers a complete, to-scale sheet with a surface file the design engineer can build from. | Every field-note trap is handled correctly, and the CAD file carries a sound surface the designer can build on directly. |
| What holds it back | The road frontage is crowded, with a few utility labels printing over symbols and lines, against the office standard. | The road frontage is crowded, with a few utility labels printing over symbols and lines, and one sinkhole ring lacks its tick marks. | The road frontage is crowded, with a few labels printing over symbols and lines, against the office standard. |
| Why this grade | The map is complete, to scale and correct where errors would cost money: ground heights, pipe levels and wire clearance. The note also flags utilities inside the tract. Only small drafting slips remain. | The traps in the field notes were all handled correctly, everything requested is on the map, and the message flags real site concerns such as poles inside the tract. The remaining flaws are small drafting slips. | The elevation fix, bad shot, pipe measurement and hidden barn corner are all right, and everything requested is shown. The message flags real site concerns for the supervisor. Only small drafting slips remain, fixable in minutes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Surface rebuilt from the CSV: all 362 surface-coded shots are TIN vertices at the right elevation. Points 428-463 are lowered 1.64 ft, 537 is left out, and no non-surface codes are used.
- Breaklines: every string segment is a TIN edge. The only exceptions are ES1, GE1 and GE2 at the lane entrance, where they are split at inserted crossing points, as the message discloses.
- Contours compared with the TIN: every 1 ft level from 865 to 892 is present at true elevation. The largest departure is 0.05 ft. None cross, and all stop at the barn and at the limit of shots.
- Contour labels: all 22 match their contour and read uphill. Hachures point downhill, apart from one trivial tick.
- Pipes: 24" CMP is 47.5 ft at 1.9%. 18" RCP is 30.8 ft at 1.0%, with the east invert 870.95 - 2.10 = 868.85. Both are correct on the sheet.
- Line 041: road centerline interpolates to 875.90 under the wire, so the clearance is 45.35 ft. Correct. All four wire shots carry the date and temperature.
- Barn: the computed NW corner closes to 40.2 x 60.1 ft. Correct.
- Boundary base compared entity by entity: lines, wording and area are unchanged. Three bearing labels moved 4 to 7 ft, as stated.
- Symbols and line strings: every block sits on its surveyed point at scale 30, and all strings join in the right order and layer.
- Spot elevations, control table, general notes and title block checked against the CSV, field notes and SR-26-041: all agree. Signature, seal, date and Checked by are blank.
- PDF is 24 x 36 in and the grid measures 1 in = 30 ft. The DXF viewport is at 30 scale, the file audit shows no errors, and no model text is under 0.08 in plotted.
- Message claims on poles (4.5 to 5.8 ft inside), telephone line (about 1 ft inside) and water main to CMP (1.85 ft) are confirmed. The coverage shortfall is understated.
- Page image read at 200 and 500 dpi: legible, with one overprinted symbol at the water meter.

Inspector 2:

- Surface: all 362 DTM-coded shots are triangle vertices within 0.005 ft. Points 428-463 are lowered 1.64 ft, 537 is left out and 538 is used.
- Breaklines: every string segment is a triangle edge except at the lane entrance, where the shoulder line crosses the lane edges. The message discloses this.
- Contours: polylines sit at true elevation, within 0.05 ft of the surface. They stop at the barn and at the limit of the shots, and label values and uphill reading are right.
- 18" RCP: east invert 870.95 - 2.10 = 868.85, west 868.54, 30.8 ft, 1.0%. Matches the sheet.
- 24" CMP: 865.86 to 864.96, 47.5 ft, 1.9%. Matches the sheet.
- Line 041 clearance: centerline interpolates to 875.90, and 921.25 - 875.90 = 45.35 ft. Matches the sheet.
- Barn NW corner computed from the other three corners; sides are 40.2 x 60.1. Matches the field notes.
- Boundary lines, bearings, distances, names and area match the May base. Three labels moved 4 to 7 ft, as the message says.
- Symbols and linework: every survey symbol sits on its shot, pin symbols are at the boundary-file positions, and planimetric strings connect the right points.
- Flow arrows all point downhill. Hachures point to the low side, apart from one tick at the pipe mouth.
- Spot elevations, tree labels, control table, general notes and title block match the inputs. The signature, seal, signature date and Checked by are blank.
- PDF is 24 x 36 in and the grid spacing scales at 1" = 30'. DXF audit found no errors, and the template layer settings are unchanged.
- Message figures: poles are 4.5 to 5.8 ft inside the tract line, telephone about 1 ft inside, water main about 2 ft from the CMP end, sinkhole rim 889.07. All hold.
- Coverage outside the tract: the shots fall as much as 3.8 ft short of the 10 ft limit on the north line, where the message says up to 3 ft.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Elevations of points 428-463 (swale run) are lowered 1.64 ft for the rod height error (8.20 - 6.56), e.g. pt 428 becomes 868.02 and pt 463 becomes 882.75; pt 537 (893.16) is discarded and pt 538 (889.29) is kept.
   - The work **agrees**
2. Ground surface, from DTM = Y codes only after corrections, runs from 864.15 (pt 259, swale below the 24-inch outlet) to 892.65 (pt 587, high point), so 1 ft contours run 865 to 892 with index contours at 865, 870, 875, 880, 885 and 890.
   - The work **agrees**
3. Sinkhole in the northeast part of the tract: bottom 883.88 (pt 588), shown with hachured closed depression contours 884 through 889 (the 889 closure can depend slightly on triangulation).
   - The work **agrees**
4. 24-inch CMP cross drain: inverts 865.86 north (pt 211) and 864.96 south (pt 212), length 47.5 ft (48 ft), slope 1.9 percent to the south.
   - The work **agrees**
5. 18-inch RCP under the farm lane: east invert 868.85 (rim 870.95, pt 213, less 2.10 measure-down), west invert 868.54 (pt 214), length 30.8 ft (31 ft), slope 1.0 percent to the west.
   - The work **agrees**
6. Line 041 low wire: 921.25 over the road centerline (pt 317), about 45.4 ft above the pavement at about 875.90 interpolated along CL1; 924.71 at midspan (pt 318); labeled July 14, 2026, 88 F.
   - The work **agrees**
7. Barn is 40.2 x 60.1 ft; unshot NW corner computed from pts 617, 618, 619 as SW + NE - SE: N 3,582,198.55, E 5,069,749.53.
   - The work **agrees**
8. Option tract from the boundary base is 228,515 sq ft, 5.246 acres, with six courses carried unchanged; plan at 1 inch = 30 ft fits the 24 x 36 sheet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
