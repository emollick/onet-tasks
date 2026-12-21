# Design a dry-pipe sprinkler system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fire-Prevention and Protection Engineers](../README.md) › everyday assignment for O\*NET task 8982

> **O\*NET task:** Design fire detection equipment, alarm systems, and fire extinguishing devices and systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the dry-pipe sprinkler system for an unheated utility truck storage building, and produce the working plan sheet and the hydraulic calculations that support it. |
|:---|:---|
| Employer (invented) | Menominee Range Mechanical, Inc., Norway, MI |
| To hand over | Sprinkler working plan (DXF and PDF) and hydraulic calculations (PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **65 minutes**, so 95.1% of a person's time is saved (three judges: 60 minutes, 65 minutes, 75 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#26-0417-prec-csb3**  
> Tuesday, June 9, 2026
>
> **Martha Santiago** 8:12 AM  
> Delia, Paint River Electric's Cold Storage Building 3 in Crystal Falls is yours. Design the dry-pipe sprinkler system. It goes to Amy Ferguson, Yasmin Garrett at the insurer, and the county plan reviewer.
>
> **Martha Santiago** 8:15 AM  
> I want two things back:
>
> 1. Sheet FP-1, the complete working plan, 24x36, as a DXF and a plotted PDF. Build it on `PREC_CSB3_FP-1_base.dxf`. Our title block and layers are already in it. Cover the whole building, riser room included. Show sprinklers, pipe with sizes, dimensions and elevations, hangers, drains, test connection, riser detail, section and notes.
> 2. Hydraulic calculations as one PDF: summary sheet, node-by-node worksheet, supply and demand graph. Node numbers must match the sheet.
>
> Spec 21 13 16 governs. Where it is silent, NFPA 13, 2019 edition.
>
> **Walter Delgado** 8:21 AM  
> Everything is in the job folder: contract drawings, flow test, product data, our pipe and fitting table. Read Carlos Howell's June 4 email too. His clear height, FDC location and compressor circuit are settled. The underground is by the site contractor up to the 6" flange, so don't redesign it, but carry it in the calc back to the city main.
>
> **Martha Santiago** 8:26 AM  
> Use only the products in the product data file. Pick the sprinkler and the pipe sizes that make the calc work with the margin the spec asks for, and don't oversize past that for comfort. State the system volume and the compressor model on the sheet. Leave the seal, signature and "checked by" blank. I check it, then it gets sealed.
>
> I need it by noon Thursday, June 11.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [21\_13\_16\_Dry-Pipe\_Sprinkler\_Systems.docx](inputs/21_13_16_Dry-Pipe_Sprinkler_Systems.docx) · Word document, 40 KB
- [26-0417\_product\_data.pdf](inputs/26-0417_product_data.pdf) · PDF, 46 KB
- [DS-03\_pipe\_and\_fitting\_data.xlsx](inputs/DS-03_pipe_and_fitting_data.xlsx) · Excel workbook, 8 KB
- [Hydrant\_flow\_test\_2026-05-19.pdf](inputs/Hydrant_flow_test_2026-05-19.pdf) · PDF, 60 KB
- [PREC\_CSB3\_FP-1\_base.dxf](inputs/PREC_CSB3_FP-1_base.dxf) · CAD drawing (DXF), 95 KB
- [PREC\_CSB3\_contract\_drawings.pdf](inputs/PREC_CSB3_contract_drawings.pdf) · PDF, 53 KB
- [RE\_CSB3\_clear\_height\_FDC\_compressor\_power.eml](inputs/RE_CSB3_clear_height_FDC_compressor_power.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PREC\_CSB3\_FP-1.dxf](output/PREC_CSB3_FP-1.dxf) · CAD drawing (DXF), 320 KB
- [PREC\_CSB3\_FP-1.pdf](output/PREC_CSB3_FP-1.pdf) · PDF, 1.3 MB
- [PREC\_CSB3\_Hydraulic\_Calculations.pdf](output/PREC_CSB3_Hydraulic_Calculations.pdf) · PDF, 284 KB

PREC\_CSB3\_FP-1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PREC_CSB3_FP-1.dxf, page 1" width="420"></a>

PREC\_CSB3\_FP-1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PREC_CSB3_FP-1.pdf, page 1" width="420"></a>

PREC\_CSB3\_Hydraulic\_Calculations.pdf (the first 1 of 6 pages):

<a href="preview/3.webp"><img src="preview/3.webp" alt="PREC_CSB3_Hydraulic_Calculations.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha, sheet FP-1 (DXF and plotted 24x36 PDF) and the hydraulic calculations are finished and ready for your check. The system meets the 5 psi margin, with 5.25 psi to spare over demand.
>
> | Item | Result |
> |---|---|
> | Sprinklers | 61 Halvard HV2180 uprights, K-8.0: 60 at 200°F, 1 at 155°F in the riser room |
> | Branch lines | 12 lines running north-south, 1-1/2" and 2" Sch 40 |
> | Main and riser | 4" Sch 10 |
> | Design area | 17 sprinklers, 2,040 sq ft (1,950 required) |
> | Demand at city main | 738.5 gpm at 47.7 psi, including 250 gpm hose |
> | Supply at that flow | 53.0 psi |
> | System volume | 169 gallons |
> | Compressor | Norcraft OL-50, 120 V, 8.8 A; air at 34/44 psi |
> | Lowest pipe | Bottom at 115'-1 3/4" |
>
> - **Layout:** The deflectors have to sit above the bottom of the rafters, so branch lines can't run east-west. Feeding from the low north eave drains everything back to the riser. Only the trip-test drop is trapped, and it has a drum drip.
> - **Sizes:** No pipe in the remote area can drop one size and still hold 5 psi. K-5.6 sprinklers with all-2" branches reach only 4.92 psi. The trials are in the calculations.
>
> **Please check or confirm**
> 1. **NFPA 13:** There was no copy in the job folder. I worked the rules not quoted in the job documents from memory, including deflector position, sprinkler-to-rafter clearance and fire department connection (FDC) placement. Check those against the book.
> 2. **Backflow test loop:** I added a normally closed BF-300 valve around the FDC check valve so the double check assembly can be flow-tested at full demand. The spec doesn't ask for it.
> 3. **Unit heater:** Its location isn't on the drawings. The 155°F sprinkler needs it at least 7'-0" away, so confirm with Amy Ferguson.
> 4. **Lights:** The main passes about 5" below the rafters, where the lights mount. The electrical contractor needs to keep them 1'-0" clear.
> 5. **Grade at the west wall:** I assumed it matches the finished floor. The FDC inlets must be 3'-0" above actual grade.
> 6. **Cut lengths:** Fitting takeouts and the BF-300, CV-4 and reducer lengths aren't in our data, so I used typical values. Confirm them before fabrication.
>
> **Title block and base file:** Seal, signature, "checked by" and "drawn by" are blank. The sheet is marked revision 0, "Issued for check", dated June 11. In our base file I added a missing linetype, changed the linetype scale so dashed lines plot, and moved a few labels clear of pipe. I haven't opened the DXF in AutoCAD, so open and plot it once before it goes out.
>
> Files are in output/:
> - PREC_CSB3_FP-1.dxf
> - PREC_CSB3_FP-1.pdf
> - PREC_CSB3_Hydraulic_Calculations.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 2 | 2 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design meets the required water-pressure margin, and the drawing and calculations agree. The faults are a slightly tight outline, three short pipes that get measured on site anyway, and blank name boxes. None changes what anyone builds or approves.
- **Nothing** (counts). The design is complete, meets the required water-pressure margin, and the drawing and calculations agree. The slightly short outline, three small pipes to be measured on site and blank preparer name change nothing anyone builds or approves.
- **Nothing**. The design meets the specification, the calculations show the required safety margin, and the drawing matches them. The slightly small outline, three unlisted short pipe lengths and empty preparer boxes change nothing anyone would build or approve.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The dashed outline of the design area on the plan is labelled 2,040 sq ft but encloses only about 1,934, under the 1,950 minimum. It should run to the walls. The right 17 sprinklers are inside it, so the calculation is unaffected. *(layout or craft)*
2. The pipe cut schedule says "SEE PLAN" for the lengths of three 1-inch test-line pieces, but the plan gives none. The specification asks for these; they should read about 1'-0", 3'-10" and 10'-0". *(missing)*
3. "Drawn by" on the sheet and "Calculated by" on the calculation summary are empty, with no note saying so. Only the seal, signature and "checked by" were to be left blank, so the preparer should be named. *(missing)*

The verdict: The sprinkler design is sound: the calculations hold up when reworked, meet the required 5 psi margin at 5.25, and match the sheet. Only small drafting slips remain: an undersized area outline, three missing pipe lengths and blank preparer names.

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
| What it does best | The hydraulic design is right: it meets the 5 psi margin at 5.25 psi and proves no remote pipe could be a size smaller. | The hydraulic calculation balances back to the city main with a 5.25 psi margin, and trials show that smaller pipe would fail the requirement. | The calculation closes at a 5.25 psi margin and tests each smaller size to prove nothing is oversized, with nodes matching the sheet. |
| What holds it back | Small drafting gaps remain: the design-area outline is drawn short of the walls, and three test-line pieces have no lengths. | Small drafting gaps remain: the design-area outline is drawn short, three test-line lengths are missing, and the preparer is not named. | Small drafting gaps remain: the design-area outline is drawn short, three test-line lengths are missing, and the preparer's name is blank. |
| Why this grade | The plan and calculations agree, follow the specification and the owner's email, and use the right products. Checks of other areas and pipe sizes go beyond usual practice. The remaining slips are minutes of drafting cleanup. | The design meets the specification, owner's clearance, fire department and power limits, and the plan and calculations agree. The remaining slips are quick drafting fixes at checking. Most professionals would leave more to correct. | The sprinkler design works, meets the specification and the owner's settled points, and is proven by a clear, traceable calculation. The few slips are quick drafting fixes at the checking stage and change nothing in the design. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The sprinkler layout, pipe sizes and water calculations hold up and meet the required margin. The sheet, though, lacks site water supply details a plan reviewer expects, and leaves almost nowhere to put the riser room heater.
  - Add a small site diagram to the sheet showing the city main, test hydrants and underground fire pipe, with its size, length and valve, so the plan reviewer has them. (30 minutes)
  - Fix the riser room clash: move the sprinkler so the heater has a workable spot, and add that the heater must not blow toward it. (20 minutes)
  - Put the missing lengths of the three test line pieces on the plan and pipe schedule, and move the misplaced hanger onto its roof beam. (10 minutes)
- **65 minutes** (counts). The design, pipe sizes and water calculations hold up and meet the required margin. But the sheet lacks water supply information reviewers require, and its riser room sprinkler leaves almost nowhere to put the heater.
  - Add a small site plan to the sheet showing the city main, test hydrants and underground fire pipe with its size, length and valve, copied from the site drawing. (40 minutes)
  - Move the riser room sprinkler so the heater has a workable spot, correct the pipe lengths and details, and note that the heater must not blow at it. (25 minutes)
- **75 minutes**. The layout, pipe sizes and water calculations hold up and meet the required margin. But the sheet lacks water supply information a plan reviewer expects, and its riser room heater instruction is barely workable.
  - Add a small site plan to the sheet showing the city main, test hydrants and underground fire pipe with its size, length and fittings, then replot. (40 minutes)
  - Settle the riser room clash by moving the sprinkler or fixing a workable heater position and airflow direction, and correct the plan, detail and note to match. (25 minutes)
  - Put the three missing test line lengths on the sheet and move the one misplaced hanger onto its roof beam. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sheet tells others to keep the riser room heater 7 ft from a sprinkler placed mid-room, which leaves only two small corner slivers. It also omits that the heater must not blow toward that sprinkler. The sprinkler should move, or the conflict be stated. *(reasoning or advice)*
2. The sheet was to be a complete working plan, but it does not show the city main, test hydrants or underground fire service, or give that pipe's size and length. It only refers to another drawing, so a plan reviewer could send it back. *(missing)*

Slips that would do no harm:

1. The pipe schedule says "see plan" for the lengths of three test line pieces, but the plan gives no lengths. The specification asks for them; the fitter must work them out from other dimensions. *(missing)*
2. One hanger on the test line is drawn 6 inches away from the roof beam it must hang from, contrary to the sheet's own note. It belongs on the beam 15 ft north of Grid A. *(layout or craft)*

The verdict: The sprinkler design and water calculations are sound: they recompute correctly and meet the required pressure margin. The drawing still needs a workable heater and sprinkler arrangement in the riser room, and the underground supply and hydrant information, before it goes to reviewers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The hydraulic design is sound, traced node by node to the city main, and proves each pipe size is the smallest that keeps the required margin. | The calculations balance back to the city main, match the sheet's node numbers, and show by trial that no remote-area pipe can be smaller. | The hydraulic design holds the required 5 psi margin without oversizing, and trial runs show that no remote-area pipe can be made smaller. |
| What holds it back | The sheet leaves out the city main, hydrants and underground fire service, and its heater clearance note is nearly unworkable in the small riser room. | The sheet omits the city main, test hydrants and underground fire service, and its riser room heater note is nearly impossible to follow. | The sheet omits the city main, hydrants and underground fire service, and its riser room heater clearance is barely workable. |
| Why this grade | The sprinkler layout, pipe sizes, compressor and calculations work and meet the owner's limits, with open questions flagged honestly. The missing site piping and awkward heater note are quick fixes during the planned check. | The sprinkler layout, pipe sizes, water pressure margin, clear height and compressor all meet the request. The missing site piping and poor heater note need correcting before submission, but Martha's check can fix both without redesigning the system. | The design works, meets the owner's clearance, power and drainage limits, and its calculations match the drawing. A missing site connection diagram and an awkward heater clearance need fixing at check, but neither changes the system. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full hydraulic model independently (17 sprinklers, K-8.0, C=100 and 150, DS-03 equivalent lengths, 350DC curve). Got 488.5 gpm, 32.95 psi at node 30, 44.12 at node 34, 47.73 at node 40, 52.99 available, 5.25 psi margin. All match.
- Re-ran the three alternate remote areas (margins 6.09, 5.63, 5.98) and all six size and K-factor trials (3.91, -6.63, -0.64, -1.07, 4.92, 4.92). All match the page 4 tables.
- Checked the design area: 1,500 + 30% = 1,950 sq ft, 1.2 x sqrt(A) = 53 ft, 5 per line, 17 sprinklers, 2,040 sq ft. The outline on the plan matches.
- Checked the flow test data, gauge elevation, underground length and fittings, PVC inside diameter and 250 gpm hose against the inputs. All correct.
- Recomputed system volume at 169 gal, air pressure row 34/44 psi, and the compressor. OL-50 suits the 120 V circuit and OL-33 is too small. Correct.
- Counted DXF blocks: 61 sprinklers, 64 hangers (48+12+3+1), nodes 1-17, 21-24 and 30-34. They match the sheet lists and the calculations.
- Measured DXF dimensions, sprinkler spacing, wall distances and hanger spacing (branch 15 ft max., main 11 ft max.). All agree with the labels and limits.
- Checked elevations: deflectors 11 in. below deck and 3 in. below purlins, rafter obstruction clearance, main pitch, and lowest pipe bottom at 115'-1 3/4". Correct.
- Recomputed riser nipple, branch and main cut lengths from the stated takeouts. They agree.
- Checked FDC location and height, valve order, main drain, trip test location, FDC check and bypass loop, and spare sprinklers against the spec and the June 4 email. All comply.
- Viewed the plotted sheet at 200 dpi and the calculation pages and graph. Legible, with only minor linework crossing text. Seal, signature and checked-by are blank as asked.
- Compared the base DXF with the submitted DXF. Base geometry was kept, only labels moved, and the file passes audit with no errors.
- Checked the unit heater clearance note against the riser room geometry and the NFPA 13 heat-source table. Found a problem.

Inspector 2:

- Rebuilt the full hydraulic calculation independently from DS-03, BV-350 and HF-420: 488.5 gpm, 47.73 psi at the main, 52.99 psi available, 5.25 psi margin. It matches the submission.
- Re-ran the alternate remote areas and all size trials, including one-line-at-a-time drops. The published margins match, and the claim that no pipe in the remote area can drop a size holds.
- Checked the design criteria (OH2, 0.20, 1,500 + 30% = 1,950 sq ft, 250 gpm hose, C values, 5 psi margin, 130 sq ft max.) against spec 21 13 16: correct.
- Checked elevations and clearance: lowest main bottom is 115'-1 3/4", above the 115'-0" minimum. Deflectors are 11" below deck and 3" below purlins. Riser stack elevations add up.
- Checked system volume (169 gal), air pressure row (34/44 psi), OL-50 selection and its 120 V circuit against the data sheets and the email: correct.
- Counted DXF blocks: 61 sprinklers and 64 hangers, matching the sheet lists. Spacing is 10'-0" x 12'-0". The DXF opens and audits with no errors.
- Compared hanger coordinates with the purlin lines: all S101 hangers fall on purlins except one on the 1" test line.
- Checked the pipe cut schedule against its stated takeouts: main, branch and the riser nipples checked are right. Test line lengths are not given.
- Checked FDC side and height, main drain route, test connection location, spare sprinklers and blank title block fields against the spec and email: correct.
- Measured the riser room layout against the 7'-0" unit heater clearance in note 7: there is practically no space that meets it.
- Looked for node 40, the hydrants and the underground service on FP-1: none is drawn.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design area is at least 1,950 sq ft: the spec's 1,500 sq ft base area plus the 30% increase NFPA 13 requires for dry-pipe systems. Density stays 0.20 gpm/sq ft. The side of the area parallel to the branch lines is at least 1.2 x sqrt(1,950) = 53 ft.
   - The work **agrees**
2. Sprinkler count: at 130 sq ft maximum, the 7,200 sq ft building needs at least 56 upright sprinklers at the roof, plus 1 in the riser room. The natural layout is 12 lines at 10'-0" with 5 sprinklers at 12'-0" (120 sq ft each), 60 at the roof plus 1 = 61. With that layout the design area has 17 sprinklers (1,950/120 = 16.25, rounded up). Other compliant spacings are acceptable. Roof sprinklers are 200F upright, riser room 155F.
   - The work **agrees**
3. Minimum flow at the most remote sprinkler on 120 sq ft is 24.0 gpm: 9.0 psi with K8.0, or 18.4 psi with K5.6 (both above the 7 psi listing minimum).
   - The work **agrees**
4. Hose allowance is 250 gpm (OH2, combined), added at the city main and not carried through the 6 in service. C = 100 for dry black steel, C = 150 for the PVC service. Fitting lengths are corrected by 0.713 (C = 100), by 1.51 (C = 150) and for Sch 10 ID.
   - The work **agrees**
5. Available supply from FT-26-038: 62 psi static, 46 psi at 1,007 gpm, so P = 62 - 16 x (Q/1,007)^1.85, about 53 psi at 730 gpm total. The sprinkler sits about 22.8 ft above the gauge (19.3 ft above floor plus 3.5 ft), about 9.9 psi of elevation loss.
   - The work **agrees**
6. Reference solution: K8.0, end-fed lines of 1-1/4, 1-1/2, 2, 2, 2 in, 4 in main and riser. Demand about 478 gpm for sprinklers, 728 gpm with hose, at the city main: about 44 psi with a 6 in double check (margin about 9.6 psi) or 46 psi with a 4 in double check (margin about 6.9 psi). Both meet the 5 psi margin. K5.6 also works with larger line pipe (2-1/2 in near the main): about 439 gpm and 47.5 psi with a 6 in double check, margin 6.6 psi. A worker's result depends on layout, but should fall near 430-520 gpm for sprinklers and 37-49 psi at the main.
   - The work **agrees**
7. A 3 in main does not meet the margin in any of the end-fed arrangements tried (demand 55 psi or more at the city main against about 53 available). Lines that start at 1 in also fail in the reference layout.
   - The work **agrees**
8. System volume is about 180-220 gal for the reference layouts (4 in main and riser about 93 gal, the rest branch lines), under the 500 gal limit. Compressor is Norcraft OL-50 (230 gal, 120 V, 8.8 A), which suits the 120 V, 20 A circuit; OL-75 if the worker's volume exceeds 230 gal. Air pressure setting is 34 psi low / 44 psi high (static about 59 psi at the valve, next row up is 75 psi).
   - The work **differs, and the work is right**: 169 gallons is correct for its smaller 1-1/2" branch pipe; compressor and air settings match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
