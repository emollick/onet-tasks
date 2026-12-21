# Model a cargo dolly caster in 3D

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Drafters](../README.md) › everyday assignment for O\*NET task 20964

> **O\*NET task:** Produce three-dimensional models, using computer-aided design (CAD) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build solid CAD models of every part of an 8-inch cargo dolly caster, plus the full assembly, from old 2D drawings and a change notice. |
|:---|:---|
| Employer (invented) | Turnagain Ground Equipment, Inc., Anchorage, AK |
| To hand over | STEP part and assembly models with a review PDF |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#eng-dollies**  
> Monday, December 14, 2026
>
> **Victoria Contreras** 8:12 AM  
> @Kimberly Lewis I need the DC8 rigid caster as solid models. We only have the 2D set. Please build the seven made parts, the five purchased parts and the full assembly from these files:
>
> - DC8_drawing_set.pdf (5 sheets)
> - ECN-0417.pdf
> - TGE-CAD-004_solid_model_standard.docx
> - purchased_part_model_data.xlsx
>
> **Victoria Contreras** 8:15 AM  
> The fork drawing is still at Rev C. ECN-0417 was released in 2011 and never drawn in. Model the fork with the ECN included and release it as DC8-01 Rev D. Everything else is at the revision on its sheet.
>
> **Brian Murray** 8:21 AM  
> The assembly goes straight into my dolly frame model to check clearance at the mounting slots and the scraper. Origin and direction have to be per the standard or it lands in the wrong place.
>
> **Mary Price** 8:26 AM  
> I'm sending the fork and wheel files out for quote. They have to be true solids in inches, not surfaces or meshes. I also need the caster weight for the dolly tare sheet, to the tenth of a pound.
>
> **Victoria Contreras** 8:31 AM  
> Follow the standard to the letter: sizes, tapped holes, origins, names, colors. No rounding and no "close enough" dimensions. Run the interference check before you send it. If you find anything the standard doesn't accept, write it on the assembly page of the review PDF. If it's clean, write that.
>
> **Victoria Contreras** 8:33 AM  
> Hand over one zip, DC8-00_D.zip, with:
>
> - 12 part files, STEP
> - 1 assembly file, STEP
> - the review PDF
>
> No new 2D drawings. I need it by noon Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC8\_drawing\_set.pdf](inputs/DC8_drawing_set.pdf) · PDF, 134 KB
- [ECN-0417.pdf](inputs/ECN-0417.pdf) · PDF, 44 KB
- [TGE-CAD-004\_solid\_model\_standard.docx](inputs/TGE-CAD-004_solid_model_standard.docx) · Word document, 39 KB
- [purchased\_part\_model\_data.xlsx](inputs/purchased_part_model_data.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DC8-00\_D.zip](output/DC8-00_D.zip) · ZIP archive, 1.3 MB

Covering note. The graders had it too.

> The DC8 release is ready: `DC8-00_D.zip` holds the 12 part files, the assembly file and the review PDF. The interference check is clean, and the caster weighs **29.9 lb**. I reopened every file from the zip to check it. All of them are closed solids in inches (STEP AP214).
>
> **Victoria**
> - **Fork:** it is released as DC8-01 Rev D with both ECN-0417 changes: the four slots and the two 5/16-18 scraper holes. Everything else is at the revision on its sheet.
> - **Interference:** I found six overlaps, all of kinds the standard accepts: two bearing press fits and four screws in tapped holes. Page 8 of the review PDF says it is clean and lists them.
> - **Drawing fits:** the model matches the drawing, with .005 from spacer to leg on each side and .120 from tread to scraper (.12 REF).
>
> **Brian**
> - **Origin:** the assembly origin is the axle centerline, midway between the legs, not the mounting face. The mounting face is at Z = +5.500.
> - **Direction:** the scraper end is +X and the keeper side is -Y. Slot centers are at X ±3.125, Y ±2.625.
> - **Scraper screws:** they stop .016 below the mounting face, so they don't reach your frame at basic sizes.
>
> **Mary**
> - **Quote files:** send `DC8-01_D.step` for the fork and `DC8-02_B.step` for the wheel. The fork is five separate solids and the wheel is two (core and tread), as the standard requires. The fork file has no weld beads and its tapped holes are plain, so tell the shop about:
>   - the 1/4 fillet welds, all around the legs and gussets
>   - the 3/8-16 and 5/16-18 threads
> - **Fork drawing:** the only fork drawing is still Rev C, so any drawing you send needs ECN-0417 with it.
> - **Tare weight:** 29.9 lb (29.87 before rounding) follows the standard, which leaves out weld metal. I estimate the welds add about 0.3 lb, so a real caster should weigh about 30.2 lb. Please agree with Victoria which number goes on the tare sheet.
>
> **My choices:** the standard doesn't cover two small points. I added the side to the leg and gusset names (for example, LEG KEEPER SIDE), and I turned the screw head flats to match the side view.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 requested files are there. Sizes, hole positions, origins, names and colors match the drawings, change notice and standard. My own interference check found only the permitted overlaps, and the 29.9 lb weight is properly supported.
- **Nothing** (counts). All 14 files are there. Sizes, hole positions, origins, names, colors and the 2011 change match the drawings and company standard. I re-ran the interference check, and it came out clean, as reported.
- **Nothing**. All thirteen models are true solids in inches that match the drawings, the 2011 change and the company standard. My own overlap check agreed with the "clean" result, and the 29.9 lb weight is properly worked out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The package is complete and can be used as delivered. The solid models match the drawings, the 2011 fork change and the company standard. The 29.9 lb weight and the clean interference result both hold up when rechecked, and no mistakes were found.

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
| What it does best | Every solid matches the drawings, change notice and modeling standard exactly, and the assembly sits at the correct origin with a true interference result. | Every model checks out to the drawings, change notice and standard, including limit-size means, tap drill holes, origins, separate named solids and colors. | Every solid matches the drawings, change notice and standard exactly, including limit means, tap drill holes, origins, names, colors and assembly position. |
| What holds it back | The review PDF leaves small gaps, such as not listing the scraper corner radii and not labeling the scraper hardware in a view. | Small review-page niggles only: the mold-line sizes are shown to five decimals, and the weld weight is only an estimate left outside the total. | The review PDF is plain, with small balloons and dark shaded views that show some features poorly. |
| Why this grade | I reopened all 13 models and re-measured them. Sizes, hole positions, origins, piece counts, weight and the clean interference check all held up. Most professionals would slip somewhere on a standard this strict. | All 14 files are there, are true inch solids and measure correctly. The old design change is built in on the correct side, the interference check repeats cleanly, and the 29.9 lb weight is fully itemized. | I opened and measured all 13 models. Sizes, positions, units and colors were right, and the clean interference result and 29.9 lb weight held up. Most drafters would slip somewhere on a standard this strict. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Reopening the models showed sizes, hole positions, origins, names, colors and weight matching the drawings, change notice and standard. The interference check really is clean. The one slip, a wrong section number in a footnote, changes nothing.
- **Nothing** (counts). Sizes, positions, colors, weights and the clash check matched the drawings, change notice and company standard when I reopened the models. The one slip, a wrong section number in a footnote, changes nothing anyone would do.
- **Nothing**. I reopened the models: sizes, positions, colors, weight and the clean interference check all match the drawings, change notice and standard. The one slip is a wrong section number in a footnote, which changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note under the weights table on page 8 of the review PDF says weld beads are left out under section 4 of the company standard. That rule is in section 2. The models and weights are still correct. *(fact or figure)*

The verdict: The models match the drawings, the change notice and the company standard. The assembly sits in the right position, the interference check is clean and the 29.9 lb weight is correct. The only fault is a wrong section number in one note.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All parts and the assembly follow the drawings, the change notice and the company standard exactly, including limit means, tap drill holes, origins and separate named solids. | All thirteen models are true inch solids with exact sizes, origins and names per the standard, including the never-drawn 2011 fork change. | Every part, the assembly and the 2011 fork change follow the company standard, with origins, tapped holes, colors and weights all correct. |
| What holds it back | A note on the assembly page cites the wrong section of the standard for leaving out weld beads, which changes nothing in use. | One note on the assembly page cites the wrong section of the company standard for leaving out weld beads. | One note on the assembly page cites the wrong section of the standard for leaving out weld beads. |
| Why this grade | Every requested file is there and correct, the old change is built in, and weight and interference results hold up. The message warns each colleague about what could trip them up. Most professionals would miss some detail. | Every requested file is there, opens as a valid solid and matches the drawings. The interference check and weight hold up, and each colleague gets the warnings they need. The only slip is a harmless wrong section number. | All 14 files are there, are true solids in inches and match the drawings and standard. The message warns the buyer about missing welds and threads. Most drafters would slip on at least one strict rule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Opened all 13 STEP files in a CAD kernel: all are AP214, inch units, valid closed solids. File names and revisions match the standard, and the zip holds 12 parts, 1 assembly and the PDF.
- Fork DC8-01 Rev D: measured every face against Rev C plus ECN-0417 (slots .56 x .81 on 6.25 x 5.25, 2X .257 holes at X 2.75 / Y ±.75, 1.254 bores, 3/8-16 holes in keeper leg only, gussets with .38 cope). All correct, with 5 separately named solids.
- Wheel: bores 2.2493 x .530 deep, fillets, chamfers, 6X .62 holes on 4.25 BC with one on +X, core and tread separate. All correct.
- Axle, keeper, spacers and scraper: sizes, mean limits, slot position, 118° drill point, 75° bend, mold-line origin and directions all match the drawings and the standard.
- Purchased parts: bearing, screw and washer sizes and supplier weights match the spreadsheet rows.
- Assembly: 18 components named by part number, quantities match the item list. Origin, +X scraper end, -Y keeper, mounting face at Z 5.500 and .12 axle projection are correct.
- Re-ran the interference check on all component pairs: only the 2 bearing press fits (.00124 in³) and 4 screws in tapped holes (.01201 and .01370 in³) overlap, as reported.
- Clearances re-measured: spacer to leg .005, keeper to slot .010, hub to leg .125, tread to scraper .1197, scraper screws .016 below mounting face. All agree with the work.
- Weights recomputed from model volumes, standard densities and supplier weights: 29.870 lb, so 29.9 lb is right. The weld estimate of about 0.3 lb also checks.
- Colors: raw RGB values in the STEP files match the standard for every part.
- Review PDF: read all 8 landscape pages. Required views and data are present and legible, and figures match the models. One wrong section reference on page 8.

Inspector 2:

- Zip contents: 12 part STEP files, 1 assembly STEP file and the review PDF are all present. Names and revisions match section 8 of the standard.
- STEP files: AP214, inch units, every solid valid and closed. Names and RGB colors match the standard.
- Fork DC8-01 Rev D: plate, 4 slots .56 x .81 long on X at 6.25 x 5.25, and 2 Ø.257 holes at X +2.75, Y ±.75, all match ECN-0417. Legs, bores Ø1.254, Ø.3125 holes in keeper leg only, and gussets match the drawing. Five named solids.
- Wheel DC8-02: every diameter, width, fillet and chamfer matches. Bearing bores are 2.2493 x .530, with six Ø.62 holes and one on +X. Core and tread are separate solids.
- Axle, keeper, spacers and scraper: all dimensions match, including the Ø1.24925 mean, the 118° drill point, the 75° bend to the outside mold lines, and the origins and directions.
- Purchased parts: bearing, screws and lock washers match the rows in the data workbook.
- Assembly: 18 components with the right quantities in a stand-alone tree. Origin is at the axle centerline, mounting face at Z +5.500, scraper at +X, keeper at -Y, axle slot up.
- Interference rerun on every pair: only 6 overlaps (2 bearing press fits, 4 screws in tapped holes), with the same volumes as listed on page 8. The result is clean, as claimed.
- Clearances remeasured: spacer to leg .005, keeper to slot .010, hub to leg .125, tread to scraper .120, scraper screw .016 below the mounting face. All match what was stated.
- Weights recalculated from model volumes and supplier weights: total 29.87 lb, which rounds to 29.9 lb. The 0.3 lb weld estimate also checks out, at about 35 in of 1/4 fillet.
- Review PDF: all 8 landscape pages were viewed. The required views, section and data are present and readable, and they agree with the models.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fork DC8-01 is modeled at Rev D: Rev C drawing plus ECN-0417. Four slots .56 x .81 overall, long way along the 8.00 edge, on the 6.25 x 5.25 pattern, and two Ø.257 through holes 2.75 from plate center, 1.50 apart, at the +X end when the keeper leg is at -Y. Five separate solids. Two Ø.3125 holes in the keeper leg only. Volume 48.45 in3, 13.76 lb (48.79 in3 if the ECN was missed).
   - The work **agrees**
2. Wheel DC8-02 Rev B is two solids. Core 42.21 in3 at .257 = 10.85 lb; tread 42.04 in3 at .045 = 1.89 lb; total 12.74 lb. Bearing bores are modeled at the mean of 2.2490/2.2496 = 2.2493, shoulders 1.690 apart.
   - The work **agrees**
3. Axle DC8-03 Rev B: OD at mean 1.24925, length 4.75, slot .27 wide starting 4.11 from the left end with its floor 1.060 from the opposite side, Ø.3125 hole 1.00 deep plus 118 degree point (.094). Volume 5.70 in3, 1.62 lb.
   - The work **agrees**
4. Keeper DC8-04 .621 in3, .18 lb. Center spacer DC8-05 .863 in3, .24 lb. Side spacer DC8-06 .0765 in3, .022 lb each. All three Rev B.
   - The work **agrees**
5. Scraper DC8-07 Rev A: .188 thick, inside radius .25, 75 degrees included, 1.62 and 2.28 to outside mold lines, 2.50 wide. Volume 1.553 in3, .44 lb. In the assembly the blade tip clears the 8.00 tread by .12, matching the REF gap on sheet 1.
   - The work **agrees**
6. Assembly DC8-00 Rev D has 18 component instances of 12 items. Origin is the axle centerline midway between the legs. Overall extents: X -4.00 to 4.00, Y -3.50 to 3.50, Z -4.00 to 5.50 (9.50 high). Keeper leg at -Y, scraper at +X, axle slot up, axle plain end .12 past the far leg.
   - The work **agrees**
7. Total caster weight is 29.9 lb (29.87): made parts 29.03 lb from the models plus purchased parts .84 lb at supplier weights (2 each of .340, .042, .007, .029, .004).
   - The work **agrees**
8. Interference check is clean under the standard. The only overlaps are the two bearing press fits (.0007 on diameter) and the four screws in holes modeled at tap drill size. Side spacers clear the legs by .005 each side; the keeper clears the axle slot by .01 each side and about .015 at the floor.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
