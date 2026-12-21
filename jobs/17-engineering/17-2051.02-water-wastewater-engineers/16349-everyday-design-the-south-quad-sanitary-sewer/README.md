# Design the South Quad sanitary sewer

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16349

> **O\*NET task:** Design pumping systems, pumping stations, pipelines, force mains, or sewers for the collection of wastewater.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a gravity sanitary sewer from new campus residence halls to an existing trunk manhole, delivered as plan and profile sheets with run-by-run sizing computations. |
|:---|:---|
| Employer (invented) | Istrouma State University, Facilities Engineering (about 6,200 employees), Baton Rouge, LA |
| To hand over | 22x34 plan and profile sheets (PDF and DXF) and Excel sewer computations |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Douglas Fowler <dfowler@istroumastate.edu>  
> **To:** Nathan Tanaka <ntanaka@istroumastate.edu>  
> **Cc:** Isabella Campbell <icampbell@istroumastate.edu>  
> **Date:** Monday, January 26, 2026, 8:14 AM  
> **Subject:** South Quad sanitary sewer (FE-25-0418): plan and profile, plus comps
>
> Morning Nathan,
>
> Survey, test holes and the final load schedule are all in for South Quad, so the sewer is ready to design. It's all yours.
>
> It's the gravity line from the new dorms down to our existing manhole 4-117 on Trunk 4, plus the branch to the apartments. Please lay it out, size it, set the grades and put it on sheets. Two things to hand back:
>
> 1. Plan and profile sheets for the main and the branch, with the service stubs. I need a PDF plotted full size at 22x34 and the DXF behind it. Start the numbering at CU-301.
> 2. Sewer computations in Excel, so the sizes and grades can be followed run by run.
>
> Our sanitary standard (33 31 00) covers the criteria and what goes on the sheets. A few things that aren't in there:
>
> - Stay on the baselines. Campus Planning fought hard for that corridor, and the test holes are all on it.
> - Size for everything on Ama's schedule, Residence Hall C included. I don't want to dig up Heron Street twice.
> - Trunk 4 is fine. Anthony ran it in the fall with 1.5 cfs coming in at 4-117, so no need to look downstream.
> - Heron Street and Sugar Mill Lane are both open cut. Facilities is OK with it.
>
> Isabella needs the set Friday the 30th for the Health Department submittal. I'll check it and seal it before it goes, so leave the seal block empty and put me down as checker. Details, specs and the quantity takeoff come later, so don't worry about those now.
>
> Thanks, man. Holler if you want a second set of eyes on the profile.
>
> Doug

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BL-A\_BL-B\_topo\_PNEZD.csv](inputs/BL-A_BL-B_topo_PNEZD.csv) · CSV table, 11 KB
- [CSU-25-1187\_test\_holes.pdf](inputs/CSU-25-1187_test_holes.pdf) · PDF, 4 KB
- [ISU\_Design\_Std\_33\_31\_00\_Sanitary\_Sewers.pdf](inputs/ISU_Design_Std_33_31_00_Sanitary_Sewers.pdf) · PDF, 8 KB
- [ISU\_border\_22x34.dxf](inputs/ISU_border_22x34.dxf) · CAD drawing (DXF), 60 KB
- [SouthQuad\_sanitary\_loads\_RevC.xlsx](inputs/SouthQuad_sanitary_loads_RevC.xlsx) · Excel workbook, 7 KB
- [SouthQuad\_survey\_base.dxf](inputs/SouthQuad_survey_base.dxf) · CAD drawing (DXF), 198 KB
- [SouthQuad\_survey\_plot.pdf](inputs/SouthQuad_survey_plot.pdf) · PDF, 1.8 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FE-25-0418\_CU-301\_to\_CU-303.dxf](output/FE-25-0418_CU-301_to_CU-303.dxf) · CAD drawing (DXF), 667 KB
- [FE-25-0418\_CU-301\_to\_CU-303.pdf](output/FE-25-0418_CU-301_to_CU-303.pdf) · PDF, 2.9 MB
- [FE-25-0418\_Sewer\_Computations.xlsx](output/FE-25-0418_Sewer_Computations.xlsx) · Excel workbook, 69 KB

FE-25-0418\_CU-301\_to\_CU-303.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FE-25-0418_CU-301_to_CU-303.dxf, page 1" width="420"></a>

FE-25-0418\_CU-301\_to\_CU-303.pdf (the first 2 of 3 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="FE-25-0418_CU-301_to_CU-303.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="FE-25-0418_CU-301_to_CU-303.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Doug,
>
> The South Quad sanitary sewer is laid out, sized and on three sheets, CU-301 through CU-303, with the DXF and the Excel comps behind them. Everything checks against 33 31 00.
>
> **Layout**
> - The main runs 1,738 ft on BL-A with seven new manholes.
> - The branch runs 385 ft on BL-B with one new manhole.
>
> | Reach | Size | Slope | Peak flow, cfs | Highest d/D |
> |---|---|---|---|---|
> | 4-117 to SS-3 (BL-B junction) | 12" | 0.22% | 1.265 to 1.027 | 0.65 |
> | SS-3 to SS-4 (Dining) | 10" | 0.28% | 0.676 | 0.55 |
> | SS-4 to SS-7 (Residence Hall A) | 8" | 0.40% and 0.50% | 0.534 to 0.232 | 0.62 |
> | Branch, SS-3 to SS-8 | 8" | 0.80% | 0.404 | 0.42 |
>
> Flow at 4-117 is 1.26 cfs with Residence Hall C included, under Anthony's 1.5. The new crown matches the Trunk 4 crown at 15.70.
>
> **Look at these first**
> 1. **There is little spare grade from 4-117 up to the chilled water.** The 12" and 10" are at minimum slope. Clearance is 1.25 ft under both the 36" storm and the chilled water supply, against 1.0 ft required. If the 14.20 invert at 4-117 is off by more than about 0.25 ft, the profile has to be reworked, so please have it re-shot.
> 2. **12" to SS-3 is a close call.** Dropping to 10" at SS-2 misses the chilled water clearance by about 0.04 ft, which is inside the test-hole tolerance. The SizeCheck sheet shows it.
> 3. **Five stubs sit well below the building drains.** Ama and the building designers should know, because their contractors make up the difference at the cleanouts.
>    - SP-8 is 0.60 ft low and SP-9 is 0.90 ft low. At the drain inverts they would have less than 3.0 ft of cover at existing grade.
>    - SP-1 is 4.00 ft low, SP-2 is 2.44 ft and SP-3 is 1.70 ft. That keeps the stubs under 10 fps flowing full and avoids an outside drop at SS-1.
>
> **What I assumed**
> - Ground at the service points is interpolated from the survey.
> - The 12" water main along Tupelo is at its campus GIS location, which puts it 14.9 ft clear of the sewer.
> - The trench is shored past the live oaks. The nearest drip line is 14.4 ft off the baseline.
>
> **Before it goes to Isabella**
> - The seal block is empty and the sheets are marked PRELIMINARY.
> - I dated them January 30, with Nathan as designer and drafter and you as checker. Change any of that if it's wrong.
> - The PDF was plotted from the DXF, but I haven't opened the DXF in AutoCAD. Give the three layouts a quick look there.
>
> Files are in output/:
> - FE-25-0418_CU-301_to_CU-303.pdf
> - FE-25-0418_CU-301_to_CU-303.dxf
> - FE-25-0418_Sewer_Computations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 3 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Pipe sizes, slopes, depths and clearances meet the university's standard, and drawings and calculations agree. The clipped labels and 0.01 ft rounding differences change no decision, so it can go to Doug for checking and sealing.
- **Nothing** (counts). Pipe sizes, slopes, depths and clearances meet the university's standard, and my recheck of the flows matched. The clipped labels and hundredth-of-a-foot differences are cosmetic; nothing about building or approving the sewer changes.
- **Nothing**. The sewer is sized, graded and drawn to the university's standard, and the sheets agree with the calculations. The clipped or crossed labels and hundredth-of-a-foot rounding differences would not change what the checker, Health Department or a builder does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The plan on sheet CU-302 cuts off labels at its edges. Survey control point CP 3 has no readable elevation or coordinates, the South Chiller Plant name is sliced through, and Residence Hall A is not named. These labels should sit inside the view. *(layout or craft)*
2. Sheet CU-303 gives pipe cover at service points SP-2 and SP-8 as 8.34 ft and 3.23 ft, while the workbook gives 8.35 ft and 3.24 ft. The figures should match, though both are safely above the 3.0 ft minimum. *(fact or figure)*
3. On the CU-302 plan, the SP-8 service pipe is drawn straight through the survey label for the bend at station 15+79.64, hiding a digit of its northing. The label should be moved; the same coordinates are readable in the SS-6 callout. *(layout or craft)*

The verdict: The sewer design is sound: flows, pipe sizes, grades, clearances and service connections all meet the university standard, and the drawings and live workbook support them. The only faults are drafting slips: cut-off or overprinted plan labels and two cover figures 0.01 ft apart.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Pipe sizes and grades thread the fixed trunk, storm drain and chilled water correctly, and live trial calculations prove why each size was chosen. | The grades thread under the storm drain and live chilled water with clearance to spare, and trial runs prove each pipe size is the smallest that works. | The sizes and grades clear every buried utility and meet the university standard, with live calculations showing why smaller pipes would not fit. |
| What holds it back | Some plan labels on CU-302 are cut off at the view edge or crossed by a pipe, so the sheet needs a small drafting cleanup. | Plan drafting on CU-302 is a little careless, with a control point and building names cut off and a stub drawn through a label. | The CU-302 plan has cut-off and overprinted labels, including a survey control point and building names, that need a quick drafting cleanup. |
| Why this grade | The sewer design meets the university's standard throughout, and the drawings and live calculations agree apart from 0.01 ft rounding. Only small label fixes remain before the checker can seal it, which is cleaner than most first submittals. | The sewer is sized and graded correctly, clears every buried utility and meets the university's standard. The workbook shows every step. Only minor label and rounding slips remain, which the checker could mark up in minutes. | The sewer design works, meets the standard and covers every building, crossing and stub on full-size sheets backed by traceable calculations. Only small label and rounding slips remain, so the checker could mark it up lightly and seal it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The sizes, grades, clearances and cover meet the university's standard, and drawings and calculations agree to within 0.01 ft. The remaining faults are clipped labels and one missing profile caption, which change nothing anyone would build or review.
- **Nothing** (the middle answer). The sizes, grades, clearances and cover meet the university's standard, and the drawings and calculations agree apart from 0.01 ft rounding. The label faults are cosmetic, and the missing sheet reference appears on the plan directly above.
- **Nothing**. The pipe sizes, grades and clearances meet the university's standard, and the drawings agree with the calculations. The clipped labels, one unlabelled match line and hundredth-of-a-foot rounding differences would not change what anyone builds or approves.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Correct the message's limit to 0.21 ft, naming the 8-inch water main crossing as tightest, and make the workbook summary show spare clearance beyond the required minimum there.
- **15 minutes** (counts). Correct the message's limit to about 0.2 ft, naming the 8-inch water main crossing as tightest, and make the workbook summary show that 0.21 ft spare; the design stays unchanged.
- **20 minutes**. Correct the message's allowance to about 0.2 ft, name the 8-inch water main crossing as the tightest spot, and make the workbook summary show spare clearance there.

### Confirmed mistakes

Mistakes that matter:

1. The message says the design holds unless the starting elevation is off by about 0.25 ft. The tightest spot is the 8-inch water main crossing near the upper end, with only 0.21 ft to spare, and neither the message nor the summary flags it. *(reasoning or advice)*

Slips that would do no harm:

1. On the first sheet's profile, the line where the drawing continues onto the next sheet has no label. The text exists in the CAD file but falls outside the plotted window. It should read "Match line Sta 9+50, see CU-302". *(layout or craft)*
2. Some plan labels are cut off or overprinted. On CU-302 the South Chiller Plant name and the control point 3 label are clipped at the edges; on CU-303 a stub note and a pipe label print over ground elevations. *(layout or craft)*
3. Sheet CU-303 gives soil cover over two service stubs as 8.34 and 3.23 ft, while the computations round to 8.35 and 3.24 ft. The sheet and workbook should match; both values still exceed the 3.0 ft minimum. *(fact or figure)*

The verdict: The sewer is correctly sized, graded and drawn, and every check against the university standard passes. The cover message overstates the spare height slightly by overlooking the tightest water main crossing, and the sheets have a few minor labelling slips.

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
| What it does best | The sizes and grades meet the university standard, and the live run-by-run computations and note to the checker show where the design is tight. | Sizes and grades the whole line correctly under a tight chilled water crossing, and proves in live formulas why smaller pipe will not fit. | Pipe sizes and grades meet the standard, and live trial calculations show why smaller pipe would not clear the chilled water line. |
| What holds it back | It names the wrong tightest spot: the water main crossing has only 0.21 ft spare, and neither the message nor the summary says so. | The message overlooks the tightest clearance, 0.21 ft spare at the 8-inch water main, and some sheet labels are clipped or missing. | The message misses the tightest clearance, only 0.21 ft spare at the 8-inch water main, and some drawing labels are clipped or missing. |
| Why this grade | The sewer design meets the standard, the three sheets and workbook are complete, and the reviewer is told what to check. The misstated margin and few clipped labels are quick fixes that change nothing in the design. | The design meets every rule checked, and drawings and calculations agree almost everywhere. The message tells the checker what to verify first. The missed tight spot still passes, and the label faults are quick fixes before sealing. | The sewer design works, follows the university's rules and is fully drawn and calculated. It flags most real risks for the checker. The missed tight spot and label slips are quick fixes and do not change the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed ADF, P, PF, I/I and peak flow for all 8 runs from Rev C loads and Std 33 31 00: all match (1.265 cfs at 4-117, 220,450 gpd, 34.4 ac).
- Solved Manning full-flow capacity, q/Q and d/D independently for every run: all match, highest d/D 0.649 against a 0.67 limit.
- Walked inverts, 0.10 ft falls, crown matches and the trunk crown (15.70) manhole by manhole: all comply and agree between sheets and workbook.
- Checked smaller pipe options: 10-inch from SS-2 needs 0.353% and misses the chilled water clearance by about 0.04 ft, as stated, so 12-inch to SS-3 is justified.
- Recomputed all nine test-hole clearances and the ditch and swale covers: all match and pass.
- Checked the nine stubs for length, slope, velocity, crown, cover, drain invert and 24-inch drop trigger: all pass. Two covers differ by 0.01 ft between sheet and workbook.
- Measured the baseline to the 12-inch water main (16.0 ft) and to the live oak drip lines (nearest 14.4 ft): claims are true.
- Recalculated the workbook in LibreOffice: no value changed, no errors, formulas are live.
- Checked the PDF: 22x34 page, 1 in = 40 ft and 1 in = 4 ft scales, sheet numbers, title block, empty seal block and PRELIMINARY stamp are right.
- Opened the DXF: audit clean, three layouts, viewports at 1:40, sewer geometry on the baseline coordinates.
- Read the plan and profile views at 200 dpi: legible, with minor label clipping and overprinting.

Inspector 2:

- Loads: I rebuilt ADF by use from Rev C and Std 2.1. Total is 220,450 gpd and 34.4 acres, with Residence Hall C included. Matches.
- Flows: I recomputed P, peak factor, I/I and peak flow for all 8 runs (1.265, 1.027, 1.027, 0.676, 0.534, 0.447, 0.232, 0.404 cfs). All match.
- Hydraulics: an independent Manning and partial-flow solution gives d/D of 0.65, 0.57, 0.57, 0.55, 0.62, 0.51, 0.36 and 0.42. All are under 0.67 and match within rounding.
- Diameters: I reran the smaller-pipe trials. 10-inch from SS-2 gives about 0.96 ft at the chilled water supply, short of the 1.0 ft required. The 12/10/8 choice holds.
- Inverts, falls and crowns: I checked every manhole against Std 4.4 to 4.6 and the Trunk 4 crown of 15.70. All pass and agree between the workbook and the sheets.
- Crossings: all nine test-hole elevations match CSU-25-1187. Clearances recompute, with minimums of 1.25 ft at the storm and chilled water and 1.71 ft at the 8-inch water main.
- Cover: I checked the Grade sheet against the survey points. Minimum is 3.79 ft at the ditch (3.0 required) and 4.51 ft elsewhere (4.0 required). Pass.
- Stubs: lengths, slopes, full-flow velocities, cover at the service points, drain inverts and drop heights recompute. All pass, and the five low stubs are disclosed.
- Geometry: stations, offsets, manhole coordinates, the 16 ft water main offset and the live oak drip lines (14.4 ft nearest) were computed from the survey coordinates. All match.
- Workbook: a full LibreOffice recalculation of about 2,500 numeric cells gave no differences and no errors. Formulas are live.
- DXF: the file audits clean. It has three 34x22 layouts with viewports at 1:40, and pipe and profile geometry matches the labelled inverts at 1" = 4' vertical.
- PDF: three pages at 22x34, seal block empty, PRELIMINARY shown, Fowler as checker. All sheets were viewed and one label is missing (see mistakes).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Build-out load: ADF 220,450 gpd from 34.4 acres (Hall A 36,000, Hall B 36,000, Rec 14,000, Dining 25,200, Apt 1 31,200, Apt 2 30,800, Child Dev 2,250, Hall C 31,500, Academic 13,500). PF 3.55 at P = 2.20 thousand, I/I 34,400 gpd, peak design flow into MH 4-117 about 1.265 cfs (818,000 gpd, 568 gpm).
   - The work **agrees**
2. Manholes: existing 4-117 at 0+00, then one within 400 ft of it near Hall C's stub at 3+30, bends at 6+40.00, 8+79.64 (junction with the branch), and 15+79.64, Dining stub at about 11+59.64, one between there and 15+79.64 (about 13+69.64 at the Rec stub, because that gap is 420 ft), and the end at 17+38.46. Branch is 385 ft with a terminal manhole at 3+85. Eight new manholes in all with this layout.
   - The work **agrees**
3. Sizes: 12-inch from 4-117 to the junction at 8+79.64; 10-inch from the junction to the Dining manhole; 8-inch above that; 8-inch on the branch. Peak flows by run going upstream: 1.265, 1.027, 1.027, 0.676, 0.534, 0.447 and 0.232 cfs; branch 0.404 cfs. At minimum slopes d/D is 0.65, 0.57, 0.57, 0.55, 0.62, 0.55, 0.38; branch 0.52. All are under 0.67.
   - The work **agrees**
4. Why not smaller: the last run in 10-inch needs about 0.54%, the next two about 0.36%, and the Dining run in 8-inch about 0.51%. Even 10-inch on the single run below the junction leaves only about 0.96 ft at the chilled water. The extra rise takes the sewer within 12 inches of the 36-inch storm drain (bottom 18.20 at 5+08) or the chilled water supply (bottom 20.40 at 12+81.64).
   - The work **agrees**
5. Tie-in: trunk crown at 4-117 is 14.20 + 1.50 = 15.70, so the new 12-inch enters no lower than invert 14.70. No drop connection there because it is only 0.50 ft above the trunk invert.
   - The work **agrees**
6. Grades at or close to minimum: 12-inch 0.22%, 10-inch 0.28%, 8-inch 0.40%. Only about 0.25 ft of extra rise is available below the chilled water crossing, so slopes there can go up only slightly, for example 12-inch at 0.24%. With minimum slopes and 0.10 ft manhole drops, upstream ends of runs are about 15.43 (3+30), 16.21 (6+40), 16.84 (8+79.64), 17.79 (11+59.64), 18.79 (13+69.64), 19.73 (15+79.64), 20.47 (17+38.46). Branch runs from about 17.17 to 18.71. Slightly higher values are fine where clearances still hold.
   - The work **differs, and the work is right**: Lower main matches; upper runs at 0.50% and branch at 0.80% are steeper, but every clearance and cover still passes.
7. Crossing clearances at that profile: storm drain about 1.2 ft (1.0 required), chilled water supply about 1.25 ft (1.0), 8-inch water at 16+76 about 2.0 ft (1.5), abandoned 6-inch VCP about 1.8 ft (1.0). Others are over 2 ft. Cover is about 4.9 ft at the upper end and about 4.8 ft under the ditch flowline on the branch (3.0 required).
   - The work **differs, and the work is right**: Steeper upper runs give 1.71 ft at the water main and 3.80 ft ditch cover; both meet the standard.
8. All nine service points drain by gravity at 1.00% or steeper. Dining has the lowest drain invert, 19.60 at the service point, against a main crown of about 18.62 at its manhole. The 8-inch stubs enter at manholes; stubs entering 2.0 ft or more above the outgoing invert need an outside drop or a lower stub.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
