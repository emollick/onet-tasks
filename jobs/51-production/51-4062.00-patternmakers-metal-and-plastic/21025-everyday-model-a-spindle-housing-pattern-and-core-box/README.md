# Model a spindle housing pattern and core box

[All jobs](../../../README.md) › [Production](../../README.md) › [Patternmakers, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 21025

> **O\*NET task:** Create computer models of patterns or parts, using modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build 3D solid models of a split foundry pattern and its two-piece core box for a farm machinery housing, with a dimensioned check print. |
|:---|:---|
| Employer (invented) | Pemberton Hale Corporation, Dothan Works Foundry, Dothan, AL |
| To hand over | Four solid model files (STEP or STL) and a PDF check print |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Jackson, Pattern Shop Supervisor <c.jackson@pembertonhaleag.com>  
> **To:** Tyler Begay, Patternmaker  
> **Cc:** Floyd Sorensen; Billy White  
> **Date:** Monday, May 11, 2026, 7:42 AM  
> **Subject:** FW: New pattern equipment, spindle housing 418-2207, P2207C
>
> Mr. Begay,
>
> Please take the request below. I need solid models of all four pieces: the cope pattern half, the drag pattern half, and both halves of the core box. Model them complete at pattern size, with finish, shrink, draft, core prints and clearances in them, so that Mr. White can program directly from your files.
>
> Please deliver the following by end of shift Friday, May 15:
>
> 1. Four model files, P2207C-1 through P2207C-4, one piece per file. STEP is preferred; binary STL is acceptable.
> 2. The check print, P2207C_Check_Print.pdf. Mr. Sorensen will check the models against it before they are released.
>
> Follow PS-114 Rev 6 throughout. The cutting programs are Mr. White's and are not part of this assignment.
>
> Respectfully,  
> Carmen Jackson
>
> ---------- Forwarded message ----------  
> **From:** Russell Webb, Foundry Methods <r.webb@pembertonhaleag.com>  
> **To:** Carmen Jackson  
> **Date:** Friday, May 8, 2026, 3:15 PM  
> **Subject:** New pattern equipment, spindle housing 418-2207, P2207C
>
> Ms. Jackson,
>
> Mr. Graham has approved new pattern equipment for the digger-shaker spindle housing. The 1987 wood pattern is no longer fit for use, and Tractor Works requires castings before the fall harvest.
>
> Attached are the methods sheet, the part drawing at Rev C in PDF and DXF, and the current pattern standard. The DXF is full size and shows the finished part.
>
> The housing is molded on its side with the grease boss up, and it takes one core. Please have the models made and checked so that cutting can begin the week of May 18.
>
> Regards,  
> Russell Webb  
> Foundry Methods Engineer  
> Pemberton Hale Corporation, Dothan Works

Files that came with it ([all of them as text](inputs-as-text.md)):

- [418-2207\_RevC.dxf](inputs/418-2207_RevC.dxf) · CAD drawing (DXF), 104 KB
- [418-2207\_RevC.pdf](inputs/418-2207_RevC.pdf) · PDF, 256 KB
- [MS-26-0418\_Methods\_Sheet.xlsx](inputs/MS-26-0418_Methods_Sheet.xlsx) · Excel workbook, 7 KB
- [PS-114\_Pattern\_Model\_Standard.pdf](inputs/PS-114_Pattern_Model_Standard.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P2207C-1.stp](output/P2207C-1.stp) · STP file, 178 KB
- [P2207C-2.stp](output/P2207C-2.stp) · STP file, 176 KB
- [P2207C-3.stp](output/P2207C-3.stp) · STP file, 157 KB
- [P2207C-4.stp](output/P2207C-4.stp) · STP file, 140 KB
- [P2207C\_Check\_Print.pdf](output/P2207C_Check_Print.pdf) · PDF, 152 KB

P2207C\_Check\_Print.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="P2207C_Check_Print.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="P2207C_Check_Print.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Ms. Jackson,
>
> The four models and the check print for P2207C are finished and ready for Mr. Sorensen to check. The models are STEP files in inches at pattern size, one closed solid each. They share one origin, so they open in place.
>
> I read the finished files back and checked them against separate arithmetic. Outside the fillets, every surface agrees within .0005, and neither the patterns nor the box cavities have undercuts. The casting works out to 35.0 lb rough, against 35 lb estimated on the methods sheet.
>
> | Item | Volume at pattern size |
> |---|---|
> | Cope pattern half | 140.50 cu in |
> | Drag pattern half | 139.40 cu in |
> | Core | 137.08 cu in |
>
> **For Mr. Sorensen**
> - **RH bore:** it is not cored to its own size. After finish, the step is only .022 per side, so PS-114 6.3 applies and the 3.25 bore carries through. The RH print is sized to match, and Tractor Works will turn the RH shoulder from solid.
> - **Core prints:** the cope prints are .020 larger on the radius than the drag prints. The small step at the parting is the standard's clearance, not an error.
>
> **For Mr. White**
> - **Sharp corners on the pattern:** ribs, boss and ID pad are left sharp where they meet the body, as 7.2 allows. This is noted on the print.
> - **Core box corners:** the LH shoulder corner is R.12 and needs a ball cutter .24 diameter or smaller. The closed-end corner is modeled sharp; a small radius left there by the cutter will still clear the print.
>
> **My choices where the papers left room**
> - The LH bore is worked from its low limit, 3.9370, as drawn in the DXF.
> - The pattern dowels are at X -1.000 and X 9.000.
> - On the two ribs at the parting, the outer edge carries the 1 degree draft.
>
> The "modeled by" and "checked by" blocks are blank for signature. The print is D size, two sheets; please plot it full size, as the lettering is small at B size. I could not delete my working folder, `tmp`, beside `output`. It is not part of the job and can be discarded.
>
> Files are in output/:
> - P2207C-1.stp
> - P2207C-2.stp
> - P2207C-3.stp
> - P2207C-4.stp
> - P2207C_Check_Print.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four models are sound single solids, and their sizes match the part drawing, shop standard and check print. The print's faults are drafting blemishes; the correct values are still readable and cutting runs from the models.
- **Nothing** (the middle answer). The four models are sound, and their main sizes match the drawing and shop standard. Cutting runs from them. The check print's faults are drafting slips; every value is correct and can be confirmed from its notes, tables and models.
- **Nothing**. The four models, which the cutting is programmed from, are sound, and the sizes I checked match the check print. The print's faults are in how a few lines are drawn; its numbers are right and a checker can follow them.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On sheet 1, relabel the dowel holes X -1.000 and X 9.000 from a marked zero line in both pattern-half views, check against the models, and reissue the PDF.
- **10 minutes** (counts). On sheet 1, relabel the dowel holes X -1.000 and X 9.000 in both the cope top view and drag bottom view, matching the models, then reissue the print.
- **10 minutes**. In both the cope and drag plan views on sheet 1, relabel the dowel holes X -1.000 and X 9.000, check them against the models, and reissue the PDF.

**Confirmed mistakes**

Mistakes that matter:

1. On sheet 1, the 1.000 and 9.000 dowel hole dimensions do not show where they are measured from. They should run from a marked X zero line, or the holes should be labeled X -1.000 and X 9.000, as in the models. *(layout or craft)*

Slips that would do no harm:

1. In the full-size section on sheet 2, the core shading hides the lines joining the core diameter and corner radius labels to the surfaces they describe. Only loose arrowheads and floating numbers show. The lines should be visible; the values are correct. *(layout or craft)*
2. In the sheet 1 side views, each hidden dowel hole is drawn with only its right wall and bottom, so it looks like a corner mark. Both walls should be dashed. The written hole size and the models are correct. *(layout or craft)*

The verdict: All four models are sound: sizes, shrink, draft, clearances and volumes follow the shop standard, and the core fits the closed pattern. The check print has drafting faults, chiefly dowel hole dimensions that do not show their starting point.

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
| What it does best | All four solid models are valid, share one origin, and carry the right finish, shrink, draft, print clearance and core-step decisions, ready for programming. | All four models are valid single solids in inches on one shared origin, with finish, shrink, draft, prints and clearances correctly built in. | All four solid models are correct to the shop standard, including shrink, draft direction, clearances and the small bore step that should not be cored. |
| What holds it back | The check print leaves the dowel hole dimensions without a marked zero line, and some section labels have lost their leader lines. | The check print does not show where the 1.000 and 9.000 dowel hole dimensions start, so the checker must confirm them in the models. | The check print's dowel hole dimensions do not show their starting point, and some section leaders and hidden hole lines are missing. |
| Why this grade | The models are what gets cut, and they measured correctly against the shop standard, including the traps. The print shows how each size was worked out. Its faults are drafting slips that cost the checker a moment. | The models, which the cutting will be programmed from, match the drawing and shop standard, including the small bore step that should not be cored. The faults are drafting slips on the check print, quickly fixed. | The programmer can cut directly from these models, which are clean, correctly sized and share one origin. The check print shows how each size was worked out. Its drafting slips need a quick fix but would not spoil a part. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four models are sound, and their sizes match the drawing and shop standard. The check print has a few missing lines, but every size is readable and correct, so checking and cutting can go ahead.
- **Nothing** (counts). The four models follow the shop standard and can be programmed from directly. The print's faults are a few hidden or incomplete drafting lines; every size is right and shown elsewhere, so the checker can still do his job.
- **Nothing**. The four models follow the drawing and shop standard, so cutting can be programmed from them. The check print's faults are only missing or hidden lines; every size is correct and readable elsewhere on the sheets.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the main section on sheet 2, the lines joining three core diameters and three corner radii to their surfaces are hidden by the core shading. Only loose arrowheads and floating labels show. The sizes are right and are repeated elsewhere on the sheet. *(layout or craft)*
2. In the side views of both pattern halves on sheet 1, each alignment-pin hole shows only its right wall and bottom, so it looks like an L. Both walls should be dashed. The models, top and bottom views and written callout are correct. *(layout or craft)*
3. The 1.000 and 9.000 dimensions locating the pin holes on sheet 1 have no line marking the zero point they start from. The 9.000 arrow ends in blank space inside the flange. The models and message give the positions correctly. *(layout or craft)*

The verdict: The four models are sound: sizes, shrinkage, machining stock, draft, core fit and volumes all follow the shop standard and drawing, so they can be programmed from. Only the check print has flaws, a few missing or hidden drawing lines that change no size.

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
| What it does best | All four models carry shrink, finish, draft and clearances correctly, including the right decision not to core the small right-hand bore step. | All four models carry finish, shrink, draft, prints and clearances correctly, including the small right-hand bore step that the standard says not to core. | All four models carry the right finish, shrink, draft and clearances, including the small right-hand bore step that must not be cored. |
| What holds it back | The check print has drafting slips: hidden leader lines in the main section, half-drawn dowel holes, and pin dimensions with no marked zero. | The check print has drafting slips: hidden leader lines in the core section, half-drawn dowel holes, and pin dimensions with no marked zero line. | The check print has small drafting faults: hidden leader lines in the core section, half-drawn pin holes and dimensions with no marked zero. |
| Why this grade | The models are right and ready to program from, every shop rule was followed, and the sizing is laid out step by step for the checker. Only small drawing blemishes remain, and none would cause a bad cut. | The models can go to checking and programming as they are. The sizing rules were applied correctly, the one real trap was caught and explained, and the only faults are small drawing slips that mislead nobody. | The models can go to programming as they are, and the tables let the checker trace every size. It catches traps many would miss. The drawing slips are cosmetic and the sizes are given correctly elsewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked every pattern and core size from the drawing and PS-114 (finish, then x 1.0083, then draft): X locations, radii, ribs, boss, ID pad, prints and core all agree with the tables on the print.
- Loaded all four STEP files in a CAD kernel: one valid closed solid each, in inches, on a shared origin with Z zero at the parting.
- Read every plane, cylinder and cone in the models: positions, radii and draft angles (1, 3 and 1-1/2 deg) match the print and PS-114.
- Measured model volumes: 140.50, 139.40, 215.55 and 215.67 cu in. Core from the box cavities is 137.08 cu in. All match the print.
- Worked the rough casting weight from the models: 136.4 cu in after shrink, 34.9 lb at .256 lb/cu in and 35.5 lb at .260. The 35.0 lb stated is sound.
- RH bore step after finish is .022 per side, so PS-114 6.3 applies. Carrying 3.25 through and sizing the RH print to it is right.
- Core box walls, outside size, dowel holes and pry slots: all meet PS-114 section 9, and the slots are in the cope-side half only.
- Pattern dowels at X -1.000 and 9.000: 10 in. apart and more than 1.00 in. from each end, as 8.1 requires.
- Undercuts: ray sampling of all four models at 1,200 random points each found none.
- Viewed both print sheets enlarged: text is readable, views are oriented correctly, and the scales checked on the full-size section and half-scale views are true. One hidden-line slip found.

Inspector 2:

- STEP files: each opens as one valid closed solid in inches, named correctly, on the shared origin (X along the core axis, Z up into the cope).
- Pattern sizes: recalculated every one as finish, then x 1.0083, then draft per PS-114. All model faces and print table values agree, including -.126/-.201, .887/.962, 6.806/6.755, 8.192/8.243 and boss top 3.335.
- Core prints: 2.250 length plus .06, .030 cope and .010 drag radius clearance, and 3 degree ends are all correct in both halves.
- RH bore: the step after finish is .022 per side, so carrying 3.25 through under PS-114 6.3 is correct. The RH print is sized to match.
- Core box: cavity radii, shoulder and relief positions, 1-1/2 degree draft direction, R.12 and R.25 corners, walls 1.108/1.233/1.182, 14 x 6.25 x 3.25 outside, dowels and pry slots (cope half only) are all correct.
- Volumes: measured 140.50, 139.40, 215.55 and 215.67 cu in, and 137.08 for the core from the closed box. All match the print and message.
- Casting weight: pattern less prints less core is 139.8 cu in at pattern size, 136.4 after shrink, or about 35.0 lb. This matches the message.
- Undercuts: sampled face normals on all four solids and found none, as claimed.
- Pattern dowels: X -1.000 and 9.000, .375 x .75 deep, 10 in apart and more than 1.00 in from the ends. They match in both halves and meet 8.1.
- Check print: both sheets viewed enlarged. All items required by PS-114 11.1 are present and the dimensions match the models. Two small drafting slips found.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The models and print agree, share the required origin, and contain all four pieces; the three print blemishes are annotation-only, with every affected size repeated in the tables or message, so they change no manufacturing or checking decision.
- **Muse Ember (Meta): nothing**. Models that will be cut are correct and checked; the three drawing slips are only missing leader/extension lines, with every size stated again elsewhere, so checker and programmer are not misled.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Allowances: shrink factor 1.0083 (ductile 65-45-12), applied after finish; finish 0.188 on the boss top in the cope, 0.125 on both end faces and the LH shoulder face, 0.125 per side in the bores (largest casting dimension 8.50, so the 'over 6 to 12' row of PS-114).
   - The work **agrees**
2. Nominal end faces before draft: LH X = -0.126, RH X = +8.192 (8.318 long). Flange dia 8.571, barrel 5.294, collar 5.798, flange back X = 0.887, collar start X = 6.806. With 1 degree draft the faces grow toward the parting, by about 0.075 per face at the flange.
   - The work **agrees**
3. Cope and drag halves differ: boss only in the cope, 1.260 dia at the top, centered at X = 5.294, raw top at Z = +3.336 ((3.12 + 0.188) x 1.0083); ID pad only in the drag, face at Z = -2.773, about 2.269 x 1.008. Both carry half of each parting-line rib and one vertical rib.
   - The work **agrees**
4. Core: LH print and seat dia 3.718 ((3.937 - 0.250) x 1.0083) to the step at X = 1.003; then 3.277 dia; relief 4.033 dia from X = 1.633 to 6.614; then 3.277 dia straight out the RH end. The RH seat step would be only 0.022 per side, under 1/8, so it is not cored.
   - The work **agrees**
5. Print length 2.25 at each end; core runs from X = -2.376 to 10.442, 12.818 long. Pattern prints are 0.06 longer at each end (12.938 at the point farthest from the parting, about 13.12 at the parting with 3 degree draft). Print diameters: cope 3.778 LH and 3.337 RH; drag 3.738 LH and 3.297 RH.
   - The work **agrees**
6. Core box halves are each 14.00 long x 6.25 wide x 3.25 deep (12.818 + 1; 4.033 + 2; 2.017 + 1; each taken up to the next 1/4). LH end open and flush at X = -2.376, RH end closed, 1.5 degree draft on step and end faces narrowing with depth, pry slots in the cope-side half only.
   - The work **agrees**
7. Approximate model volumes: cope pattern 140.5 cu in, drag pattern 139.4 cu in, core 137.1 cu in (small differences for fillets and dowels). Cope plus drag casting portions less the core give about 35 lb of iron, agreeing with the drawing.
   - The work **agrees**
8. All surfaces draw straight from Z = 0 with no undercut, and all four files share one origin, so the core lies in the closed prints with 0.030 radial clearance in the cope, 0.010 in the drag and at least 0.06 at each end.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
