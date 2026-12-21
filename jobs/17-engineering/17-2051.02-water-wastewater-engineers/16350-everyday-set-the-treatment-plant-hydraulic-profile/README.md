# Set the treatment plant hydraulic profile

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16350

> **O\*NET task:** Design domestic or industrial water or wastewater treatment plants, including advanced facilities with sequencing batch reactors (SBR), membranes, lift stations, headworks, surge overflow basins, ultraviolet disinfection systems, aerobic digesters, sludge lagoons, or control buildings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate water levels through a new village wastewater plant, set its weir, floor and wall elevations, and draw the hydraulic profile sheet. |
|:---|:---|
| Employer (invented) | Wolcott Water Constructors, Inc. (design-build contractor), Chicago, IL |
| To hand over | Excel calculation workbook and a 22x34 hydraulic profile sheet (DXF and PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Alder Prairie WWTP (Job 2514), 60% coordination**  
> Tues 1/13/26, 10:00. Typed up by Linh Papadakis before the 11:00, sorry for the shorthand.  
> In the room: Olga Payne, Floyd Gardner, Nicholas Santiago, Lars Kelley, me
>
> - Floyd: hydraulic basis rev C is frozen. EDS-04 applies as written, no exceptions.
> - Juan's creek levels are in and final.
> - Lars can't start the concrete sheets until he has weir, floor and top of wall elevations. He's been waiting a week.
> - Nicholas: existing raw sewage pumps are staying. They're good to a water level of El. 613.50 in the headworks influent box at peak hour. Above that he needs new impellers, so he wants to know where we land.
> - Olga needs the profile sheet for the IEPA permit set. She checks the calcs herself before anything goes out.
>
> **ACTION (you): hydraulic profile, Sugar Run up to the headworks influent box. Due to me end of day Thurs 1/15.**
>
> Structure sizes and yard piping are fixed. The elevations aren't, you're setting those. Run all three flow cases in the basis file.
>
> Send me:
>
> 1. Calc workbook (.xlsx), live formulas, laid out so Olga can follow it reach by reach. Include the freeboard and submergence checks.
> 2. Sheet G-07, Hydraulic Profile, on our border. The .dxf plus a full size 22x34 .pdf plot. Vertical 1" = 2', horizontal not to scale. Put the table of controlling elevations on the sheet: crests, launder floor, floors, tops of wall, every structure. Lars will work straight off it.
>
> In the email with it, one line for Nicholas: influent box level at peak hour and how much room he has under 613.50.
>
> Everything's in the folder: basis file, EDS-04, creek memo, C-03 yard piping, the UV, clarifier and headworks vendor sheets, and the blank G-07 border.
>
> Linh

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2514\_Creek\_Levels\_Memo.pdf](inputs/2514_Creek_Levels_Memo.pdf) · PDF, 3 KB
- [2514\_Hydraulic\_Basis\_60pct\_revC.xlsx](inputs/2514_Hydraulic_Basis_60pct_revC.xlsx) · Excel workbook, 11 KB
- [C-03\_Yard\_Piping\_Plan\_rev2.pdf](inputs/C-03_Yard_Piping_Plan_rev2.pdf) · PDF, 36 KB
- [Clarifier\_GA\_LFC-60.pdf](inputs/Clarifier_GA_LFC-60.pdf) · PDF, 4 KB
- [EDS-04\_Plant\_Hydraulics\_rev6.docx](inputs/EDS-04_Plant_Hydraulics_rev6.docx) · Word document, 40 KB
- [Headworks\_Equipment\_Data\_Hanley.pdf](inputs/Headworks_Equipment_Data_Hanley.pdf) · PDF, 3 KB
- [UV\_Data\_Sheet\_BW-L3.pdf](inputs/UV_Data_Sheet_BW-L3.pdf) · PDF, 3 KB
- [WWC\_Border\_G-07\_22x34.dxf](inputs/WWC_Border_G-07_22x34.dxf) · CAD drawing (DXF), 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2514\_Hydraulic\_Profile\_Calc.xlsx](output/2514_Hydraulic_Profile_Calc.xlsx) · Excel workbook, 45 KB
- [G-07\_Hydraulic\_Profile.dxf](output/G-07_Hydraulic_Profile.dxf) · CAD drawing (DXF), 218 KB
- [G-07\_Hydraulic\_Profile.pdf](output/G-07_Hydraulic_Profile.pdf) · PDF, 1.3 MB

G-07\_Hydraulic\_Profile.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="G-07_Hydraulic_Profile.dxf, page 1" width="420"></a>

G-07\_Hydraulic\_Profile.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="G-07_Hydraulic_Profile.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Linh,
>
> The hydraulic profile is done: the calc workbook, and Sheet G-07 as a .dxf and a full size 22x34 .pdf. All three flow cases are run, and every freeboard, weir submergence and flume check passes.
>
> **For Nicholas:** the influent box is at El. 612.71 at peak hour, 0.79 ft under 613.50, so the existing impellers can stay.
>
> **For Lars** (the full table is on G-07):
>
> | Structure | Crest | Floor | Top of wall |
> |---|---|---|---|
> | Headworks influent box (IB) | – | 607.50 | 614.00 |
> | Screen and flume channels | 610.50 (flume) | 610.50 | 614.00 |
> | Grit unit (hopper bottom 601.50) | – | 607.50 | 614.00 |
> | Headworks split box (HSB) | 610.70 | 604.70 | 612.50 |
> | Aeration basins | 609.30 | 593.30 | 612.00 |
> | Mixed liquor effluent box | – | 601.30 | 612.00 |
> | Mixed liquor split box (MLSB) | 608.40 | 600.40 | 611.00 |
> | Clarifiers (launder floor 605.90) | 607.40 (notch) | 593.40 at wall | 609.50 |
> | Clarifier drop boxes | – | 602.40 | 609.50 |
> | UV influent box | – | 596.90 | 607.50 |
> | UV channels | 604.90 | 600.90 | 607.50 |
> | Effluent well | – | 598.70 | 606.50 |
>
> **Please confirm before Lars details the concrete:**
> 1. **Floyd: should the clarifier influent lines carry an exit loss?** I included it because the basis says every line has a submerged exit. The clarifier maker's column loss may already cover it. If so:
>    - The MLSB, aeration basin, HSB and flume crests drop 0.2 ft, along with the floors set from them, including IB, the grit unit and the mixed liquor effluent box.
>    - The MLSB top of wall drops to 610.50.
>    - The influent box drops to 612.51.
> 2. **Floyd: is the drop box top of wall right?** EDS-04 doesn't list the drop boxes, so I matched the clarifier wall.
>
> **Worth knowing:**
> - **Screen:** at the 50% blinded alarm the influent box would reach about 613.26, leaving Nicholas 0.24 ft. That isn't one of the basis cases.
> - **Pipe cover:** a 20" pipe leaving at floor level has only about 1.1 ft of cover at HSB and 2.4 ft at the drop boxes. Civil will need to drop those lines, and extra bends would add loss.
> - **Still open for concrete:** the basis gives no height for the aeration baffle opening, so it is drawn schematically. The clarifier's flat center and hopper need the manufacturer's dimensions. The 590.90 center floor is just the 1:12 slope projected to the centerline.
> - **Title block:** I left Designed, Drawn, the seal and the revision block blank. Olga's name under Checked came with the border; her check is still to be done.
>
> Files are in output/:
> - 2514_Hydraulic_Profile_Calc.xlsx
> - G-07_Hydraulic_Profile.dxf
> - G-07_Hydraulic_Profile.pdf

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

- **Nothing**. The calculations follow the company standard, every elevation is set by the right rule, and the drawing matches the workbook. The one wrong remark, about the creek memo's tolerance, changes no elevation anyone will build from.
- **Nothing** (counts). The elevations follow the company's rules, the calculation and drawing agree, and all three flow cases are covered. The pump answer is clearly stated. The one wrong remark, about the creek memo, changes no elevation.
- **Nothing**. Every elevation follows the company standard, the workbook and drawing agree, and the pump-limit answer is stated. The one wrong phrase, in a side note about the creek memo, changes no elevation or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A sensitivity row on the Notes tab calls 0.05 ft the creek memo's quoted tolerance for the 100-year level. The memo gives no tolerance; 0.05 ft is how closely that level matches the official flood elevation. No design elevation depends on it. *(wording)*

The verdict: The calculation and drawing agree with each other and follow the design standard. Every crest, floor and wall elevation holds up, and the influent box sits 0.79 ft under the pump limit. The only fault found is one mislabeled note that affects nothing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every crest, floor and wall elevation traces through live, numbered calculations to the governing design rule, and matches the drawing table the concrete designer needs. | Every crest, floor and wall elevation follows the company standard, traces line by line in live formulas, and matches the drawing. | Every crest, floor and wall elevation follows the company standard, traces through live formulas reach by reach, and matches the drawing. |
| What holds it back | The short email line for Nicholas is not among the files, though the level and spare room are at the top of the workbook. | The one-line email message for Nicholas is not among the files, though the workbook's first page gives both numbers. | The cover email with the one line for Nicholas is not in the folder, though its numbers head the workbook summary. |
| Why this grade | The elevations follow the company standard, all three flow cases are run, and the full-size drawing is clear enough to build sheets from. It also flags the pipe-loss assumption and shallow pipe cover. The one slip changes nothing. | The elevations are right under all three flow cases, the checker can follow each step, and the concrete designer can work straight from the sheet. It also flags real open questions, which many engineers would miss. | The elevations are right, so the concrete designer can start. The reviewer can follow each step, and the sheet is close to permit-ready. It also flags shallow pipe cover and a possible double-counted loss, which many would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every elevation the concrete designer needs follows the company rules and the fixed inputs, and the pump answer is clear. One water level in the UV channel row is understated, but the wall height is right and nobody's decision changes.
- **Nothing** (counts). The levels follow the company's rules, the drawing matches the calculations, and the concrete designer has every height he needs. One ultraviolet channel water level is listed slightly low, but no wall, floor or weir changes because of it.
- **Nothing**. The levels follow the company standard and frozen inputs, and drawing, workbook and email agree. The one wrong figure, the UV channel's highest water level, changes no wall, floor or weir height. Open questions are clearly flagged.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The drawing and workbook list the UV channels' highest water level as 605.13 with 2.37 ft of freeboard. That is the level at the outlet weir; upstream of the lamps it is 605.46, leaving 2.04 ft. The wall height is still correct. *(fact or figure)*

The verdict: The weir, floor and wall elevations are all correct, the calculation is easy to follow, and the pump answer is right. The one slip is an overstated freeboard figure for the UV channels, which changes no elevation to be built.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every crest, floor and wall elevation follows the company standard correctly, including the low-flow case that governs the flume, with live formulas traceable line by line. | Every crest, floor and wall elevation follows the company standard and holds up on recalculation, so the concrete designer can start from the sheet. | Sets every crest, floor and wall elevation correctly by the company standard, in a workbook a checker can follow line by line. |
| What holds it back | The UV channel's highest water level is listed at the outlet weir, not upstream of the lamps, so its stated freeboard is overstated. | The UV channel's highest water level is listed at the weir, not upstream of the lamps, overstating freeboard by about 0.3 ft. | The UV channel's highest water level is listed at the outlet weir rather than upstream of the lamps, overstating freeboard by 0.33 ft. |
| Why this grade | The elevations are right, the drawing is complete and to scale, and the calculation is easy to check. The pump answer is clear, and the message raises real questions before concrete is detailed. The one slip changes nothing built. | An independent recalculation matched the key levels, including the pump answer of 612.71. The workbook is easy to check, the drawing is complete and to scale, and real open questions are raised with their consequences. The one slip changes nothing built. | The levels are right, the drawing is close to permit-ready, and the concrete designer can start from its table. It also flags pipe cover and a possible double-counted loss. The one slip changes no wall height. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own creek-to-influent-box calculation from the basis file, EDS-04 and the vendor sheets for all three cases. Every water level, crest and launder floor I worked out matches the workbook and G-07 to 0.01 ft.
- Influent box at peak hour: I get El. 612.712, which is 0.79 ft under 613.50. The line for Nicholas is right.
- Outfall: normal depth plus entrance and velocity head in Case 1 gives 600.52. Full pipe with MH-1 gives 603.69 and 604.85 in Cases 2 and 3. All match.
- Flows: RAS is kept out of HSB and UV, IR is counted only at the baffle, and the longer line of each pair governs. All correct.
- Inputs sheet checked against the basis rev C, creek memo, C-03, UV, clarifier and headworks sheets. No transcription errors found.
- Floors, tops of wall, 0.5 ft rounding, common tops and grade + 0.5 ft checked against EDS-04 s.5 and the Units tab. All set elevations are correct.
- Highest level used for freeboard checked at each structure. The UV channel uses the level at the weir, not the higher level upstream of the lamp banks.
- Set the CI exit loss to 0 and recalculated the workbook. Crests drop 0.2 ft, MLSB top of wall becomes 610.50 and IB becomes 612.51, as the message says.
- Message side notes checked: 50% blinded screen gives 613.26, and pipe cover is 1.1 ft at HSB and 2.4 ft at the drop boxes. Both are right.
- DXF measured: 0.5 in per ft vertical. Floors, crests, walls and water lines plot at their labelled elevations, on the border's own layers.
- PDF is one page at 34 x 22 in. Tables and labels are readable and agree with the workbook.
- Checks sheet: 46 live checks, and the count behind ALL OK is correct.

Inspector 2:

- Computed the full profile independently in Python from the basis file, EDS-04, creek memo and vendor sheets: all crests, launder floor and water levels match in all three cases. Crests are UV 604.90, V-notch 607.40, MLSB 608.40, AB 609.30, HSB 610.70, flume 610.50; IB is 612.71 at peak hour, 0.79 ft under 613.50.
- Traced the Profile calc formulas reach by reach: RAS, IR and Q are routed correctly, all three UV banks are counted, the longer line of each pair governs, and EDS-04 K values, weir rules and rounding are applied correctly.
- Checked floors and tops of wall against the basis offsets, freeboard, the grade + 0.5 ft rule and the common tops: all 13 structures are correct.
- Checked all inputs against the basis file, C-03, creek memo and vendor data: no transcription errors found.
- Recalculated the workbook in LibreOffice, as issued and with changed inputs: the base case reproduces with ALL OK, and the three sensitivity rows (CI exit K = 0, conversion constants, creek +0.05 ft) match the Notes sheet and the message.
- Counted the Checks sheet: 46 live checks covering freeboard, grade, weir submergence, flume submergence and equipment limits, all correctly evaluated.
- Checked the message's side figures: 50% blinded screen gives IB 613.26 with 0.24 ft of room, and pipe cover is about 1.1 ft at HSB and 2.4 ft at the drop boxes. All are correct.
- Measured the DXF geometry: 1 in = 2 ft vertical holds for floors, crests, walls, grade and water surface lines, and the border file's layers are used.
- Checked the PDF: 2448 x 1584 pt, which is a full size 34 x 22 in sheet. Labels and tables are legible and agree with the workbook.
- Checked G-07 against EDS-04 s.6: three cases labeled, crests, inverts, floors, tops of wall, grade, line sizes, creek levels, flow table, controlling elevations table and notes are all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UV finger weir crest El. 604.90. Effluent well is 603.69 in Case 2 (+0.25 = 603.94) and 604.85 in Case 3; the 100-year rule governs, rounded up to 0.10 ft. Effluent well in Case 1 is about 600.52 (normal depth 0.59 ft plus entrance loss and velocity head). UV channel floor El. 600.90 (48 in below crest). Head on weir at peak is 0.23 ft (2.8 in), inside the 3.0 in limit.
   - The work **agrees**
2. Clarifier launder floor El. 605.90 and V-notch invert El. 607.40. Drop box is 605.85 in Case 2 through CE-1 (215 ft, the longer line); notch is 1.5 ft above launder floor per the manufacturer. In Case 3 the drop box is 606.60 and backs into the launder, upstream launder level about 607.02, notches stay clear.
   - The work **agrees**
3. Mixed liquor split box crest El. 608.40, set by Case 3 downstream level 608.34 through CI-2 (Case 2 gives 607.72 + 0.25 = 607.97). Aeration basin effluent weir crest El. 609.30, from 609.28 in Case 3 and 609.00 + 0.25 in Case 2.
   - The work **agrees**
4. Headworks split box crest El. 610.70, set by Case 3 (all forward flow in one 20 in line, AI-2, downstream level 610.66; Case 2 gives 610.09).
   - The work **agrees**
5. Parshall flume crest El. 610.50. Design average flow governs the 0.65 submergence limit: grit level 610.88 less 0.65 x Ha of 0.70 ft = 610.42. Cases 2 and 3 need only 610.16 and 610.38. Resulting Hb/Ha is about 0.54, 0.43, 0.58.
   - The work **agrees**
6. Headworks influent box level El. 611.30 in Case 1 and 612.71 in Cases 2 and 3. That is 0.79 ft below the 613.50 pump limit, so no new impellers are needed.
   - The work **agrees**
7. Water levels, Case 1 / 2 / 3: UV influent box 605.03 / 605.57 / 605.57; clarifier 607.47 / 607.51 / 607.55; mixed liquor split box 608.62 / 608.86 / 609.13; mixed liquor effluent box 608.64 / 609.00 / 609.28; aeration basin, anoxic end, 609.45 / 609.62 / 609.85; headworks split box 610.87 / 611.09 / 611.32; upstream of flume 611.20 / 612.09 / 612.09. Tolerance about 0.02 ft.
   - The work **agrees**
8. Tops of wall (highest level plus EDS-04 freeboard, up to next 0.5 ft): effluent well 606.5, UV structure 607.5, clarifiers 609.5, mixed liquor split box 611.0, aeration basins and effluent box 612.0, headworks split box 612.5, headworks influent box and channels 614.0. Floors: effluent well 598.70, UV influent box 596.90, clarifier at wall 593.40, clarifier drop box 602.40, mixed liquor split box 600.40, mixed liquor effluent box 601.30, aeration basins 593.30, headworks split box 604.70, grit upper chamber 607.50 and hopper 601.50, screen channel 610.50, influent box 607.50.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
