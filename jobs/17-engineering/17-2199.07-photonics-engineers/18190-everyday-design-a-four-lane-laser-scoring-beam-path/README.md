# Design a four-lane laser scoring beam path

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 18190

> **O\*NET task:** Design laser machining equipment for purposes such as high-speed ablation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the laser, optics and beam path for a machine that scores packaging film at high speed, and deliver the layout drawing, calculations and parts list. |
|:---|:---|
| Employer (invented) | Lackawanna Converting Machinery, Inc., Scranton, PA |
| To hand over | Layout drawing (DXF and PDF) and Excel design workbook with parts list |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Priya Esposito, Laser Systems  
> **From:** Matthew Adams, Manager, Laser Systems Engineering, Lackawanna Converting Machinery, Inc.  
> **Date:** February 9, 2026  
> **Re:** Job 26-0417, Nescopeck Flexible Packaging, beam delivery layout for four-lane laser score module
>
> Please design the beam delivery for the laser score module on Nescopeck's SR-1400 slitter rewinder. One CO2 laser on the drive side shelf feeds four heads above the backing roll. The module has to run all three products on the data sheet at their full speeds, with head moves only between products.
>
> Pick the laser, expander, splitters, lenses and rail from our standard parts list, set the beam path on the machine, and confirm the spot and the power at every head. Work to design guide LS-DG-210. Keisha Edwards has finished the lab trial on the customer's film, so use her line energies.
>
> Hand over:
>
> 1. Layout drawing 26-0417-300 Rev A, as DXF and as a PDF print. Draw it over Christina Wood's interface drawing. LS-DG-210 section 9 lists what it has to show.
> 2. Design workbook 26-0417-CALC (.xlsx) with the calculations, checks, setup table and parts list, per sections 8 and 10.
>
> Christina will check the drawing and detail from it. Theresa Chapman will place the laser, chiller and optics order from the parts list, so part numbers, spares and extended costs need to be final. I need both by end of day Friday, February 13.
>
> Guarding, fume extraction and controls are being done separately and are not in this package.
>
> Files:
>
> - `26-0417_laser_score_data_sheet.pdf`: products, lanes, speeds, depths
> - `LAB-26-011_score_trial.xlsx`: lab trial
> - `LS-PL-07_standard_parts.xlsx`: standard parts and costs
> - `LS-DG-210_optical_design_guide.docx`: design guide
> - `1400-2291-100_B_interface.dxf` and `.pdf`: machine interface
> - `LS-OD-031_C_outlines.dxf` and `.pdf`: component outlines
>
> Matt

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1400-2291-100\_B\_interface.dxf](inputs/1400-2291-100_B_interface.dxf) · CAD drawing (DXF), 88 KB
- [1400-2291-100\_B\_interface.pdf](inputs/1400-2291-100_B_interface.pdf) · PDF, 289 KB
- [26-0417\_laser\_score\_data\_sheet.pdf](inputs/26-0417_laser_score_data_sheet.pdf) · PDF, 45 KB
- [LAB-26-011\_score\_trial.xlsx](inputs/LAB-26-011_score_trial.xlsx) · Excel workbook, 10 KB
- [LS-DG-210\_optical\_design\_guide.docx](inputs/LS-DG-210_optical_design_guide.docx) · Word document, 39 KB
- [LS-OD-031\_C\_outlines.dxf](inputs/LS-OD-031_C_outlines.dxf) · CAD drawing (DXF), 90 KB
- [LS-OD-031\_C\_outlines.pdf](inputs/LS-OD-031_C_outlines.pdf) · PDF, 221 KB
- [LS-PL-07\_standard\_parts.xlsx](inputs/LS-PL-07_standard_parts.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417-300\_A\_layout.dxf](output/26-0417-300_A_layout.dxf) · CAD drawing (DXF), 270 KB
- [26-0417-300\_A\_layout.pdf](output/26-0417-300_A_layout.pdf) · PDF, 771 KB
- [26-0417-CALC.xlsx](output/26-0417-CALC.xlsx) · Excel workbook, 74 KB

26-0417-300\_A\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417-300_A_layout.dxf, page 1" width="420"></a>

26-0417-300\_A\_layout.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-0417-300_A_layout.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The layout drawing (DXF and PDF print) and the design workbook for Job 26-0417 are finished. The design runs all three products at full speed, with head moves only between products. All 49 checks against LS-DG-210, the interface drawing and the parts list limits pass.
>
> **Design**
> - **Laser:** LX-102-600 (10.2 µm, 600 W) with chiller CH-9. At 10.6 µm, Product B needs about 2.5 times the energy, and the lab saw a melted lip.
> - **Optics:** 2.0x expander BX-20 and 158.75 mm lens FL-38-6.25. This is the only standard expander and lens pair that passes every check.
> - **Splitters:** 25%, 33% and 50% on heads 4, 3 and 2, with a mirror on head 1. Head shares are within 0.9% of their mean.
> - **Beam path:** the laser lies along the web direction, and a two-mirror periscope takes the beam up to rail RL-1500. This gives s-polarization at the splitters. Beam height is 938 mm at the laser and 1418.75 mm at the rail.
> - **Spot and clearance:** the spot is 0.174 to 0.176 mm at every head, against 0.180 mm in the lab. The lens cell clears the hood by 18.75 mm.
>
> | | Product A | Product B | Product C |
> |---|---|---|---|
> | Laser power, W | 447 | 417 | 422 |
> | Percent of rated | 74.5% | 69.5% | 70.3% |
> | Lowest head, W at web | 105.0 | 98.0 | 99.1 |
> | PWM frequency, kHz | 65 | 55 | 40 |
>
> **Cost:** \$82,184 for the module plus \$1,565 for spares, \$83,749 in total at standard cost. Every item is covered by the January 12 stock figures; Theresa should confirm these before ordering.
>
> **Needs action**
> 1. **Riser, for Christina:** the periscope post needs a riser 78 mm high to reach this laser's beam height. It is not in LS-PL-07, so it has to be detailed and made, and it is not in the cost.
> 2. **Splitter tolerance:** at the worst end of the ±1.5 point coating tolerance, Product A would need 80.2% of rated power. The highest head would also cut too deep on Products B and C. Measure the splitters at receiving and the power at each head at commissioning.
> 3. **Laser beam quality:** the guide sizes the spot at the maximum M² of 1.2. A laser near 1.1 would put the spot about 11% under the lab spot, outside the ±10% band. Measure the spot at commissioning.
> 4. **Head moves, for controls:** all four heads must move together. Moving head 1 alone from Product A to C would over-compress its beam tube.
>
> **Please check**
> - The title block shows P. Esposito as drawn, dated 02/13/2026, with "Checked" left blank.
> - The parts list arrival dates assume an order on February 16.
> - The machine geometry is unmoved. Christina's notes and a few labels are on a frozen layer.
> - The chiller's floor position is not set.
>
> Files are in output/:
> - 26-0417-300_A_layout.dxf
> - 26-0417-300_A_layout.pdf
> - 26-0417-CALC.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The parts fit the machine, every head gets enough power, and the order list adds up with correct part numbers and spares. The one wrong remark concerns a laser that was rightly rejected, so it changes nothing.
- **Nothing** (counts). The laser, optics and beam path meet every design rule, the drawing agrees with the workbook, and the order list is complete and correctly priced. The one wrong remark concerns a laser that was rightly rejected.
- **Nothing**. The chosen parts meet every design limit, costs and spares match the standard list, and the drawing shows what the guide asks for. One loosely worded remark about a rejected laser changes nothing anyone will order or build.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The laser comparison rejects the 250 W laser with the remark "Under half the power needed". It supplies about 56% of the 447 W needed, so slightly over half. Rejecting it is still correct. *(wording)*

The verdict: The design is sound and complete: laser, optics, head positions, power and parts cost all check out against the source files, and the drawing matches the workbook. The only fault found is one loosely worded remark about a rejected laser, which changes nothing.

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
| What it does best | Every part choice, beam height and head position is correct, traceable through live formulas, and matches between the drawing, setup table and parts list. | Every part choice is proven by live calculations at every head and product, and the drawing and parts list agree with them. | Every selection is traced through live calculations to a working design, and problems like the missing post riser are caught and flagged. |
| What holds it back | The drawing sheet is dense with small text, and the riser the periscope post needs is flagged but left for someone else to detail. | The periscope post needs a 78 mm riser that is not in the standard parts; it is flagged but left undetailed and uncosted. | The main drawing views are small and dense, with item balloons and reference lines crowding around the periscope. |
| Why this grade | The design works at full speed for all three products, and the order can be placed from it. It also warns of risks most engineers would miss, such as splitter tolerances and a missing riser. Its only error is one harmless remark. | The laser, optics and layout meet every design rule, and purchasing can order from the list. It also warns about coating tolerance and beam quality risks many engineers would miss. The only error found is one harmless remark. | The laser, optics and layout all meet the design guide, and the order list is complete and correctly costed. It also warns of coating and beam-quality risks most engineers would leave out. The only slip is a harmless remark. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Laser, optics, positions, power and costs agree with the source files, and the drawing can be checked and detailed from. The two known slips are wording and rounding; neither changes a part, dimension or setting.
- **Nothing** (counts). The design works, the drawing shows what the guide asks for, and the order list is complete and adds up. The two confirmed slips are wording and rounding, and change no part, setting or cost.
- **Nothing**. The laser, optics, layout, power figures and priced parts list agree with the source files and meet the design guide. The two wording slips change no part, dimension or setting, and the open points are clearly flagged.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The laser comparison says the rejected 250 W laser has "under half the power needed". It has about 56% of the 447 W that Product A needs. It is still far too small, so the choice of laser does not change. *(wording)*
2. The covering message gives the laser spot as 0.174 to 0.176 mm. The workbook's largest normal value is 0.1755 mm (0.17548), which rounds to 0.175. The spot is well inside the allowed range either way. *(fact or figure)*

The verdict: The design is sound and complete: laser, optics, beam path, power, drawing and costed parts list all hold up against the source files, and open risks are flagged. The only faults are a loose remark about a rejected laser and a tiny rounding slip.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the one standard laser, expander and lens combination that works, and proves it with live calculations matching the drawing and parts list. | It picks the one laser, expander and lens combination that meets every rule, and proves it with live calculations and 49 checks. | It picks the one laser, expander and lens set that works, proves it with live checks, and flags the missing periscope riser. |
| What holds it back | The needed 78 mm riser is flagged but left undetailed and uncosted, and a few drawing labels and lines are crowded. | The post needs a custom riser that is only flagged, not detailed or costed, and the drawing is crowded in places. | The drawing is dense, with small labels and some dimension text crossed by lines, and the riser is left undetailed and uncosted. |
| Why this grade | The drawing, calculations and order list agree and meet the design guide. It also warns about splitter tolerance, laser quality, a missing riser and head movement, which many engineers would miss. The two slips found change nothing. | The parts, beam path and power are right for all three products, the drawing and parts list can be used as they stand, and it warns of real risks most engineers would leave unmentioned. The slips are trivial. | The design works for all three products, the drawing and workbook cover what the guide asks, and the parts list is ready to order. It also warns of real risks most engineers would miss. The slips are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Head positions: worked out from lane widths and score offsets for all three products. All 12 match the Geometry sheet, setup table and drawing table.
- Line energies: refitted from the lab data at 10.2 µm with void pass P29 left out. Got 21.0 / 23.5 / 33.0 J/m, which match. All 63 copied lab rows agree with LAB-26-011.
- Laser power: traced the mirror, expander, lens and splitter losses (95.56% common, lowest head share 24.58%). Got 447 / 417 / 422 W, 74.5% worst case, which match. LX-102-600 is the only laser that passes.
- Beam and spot: recalculated beam growth, spot, focus growth, 1.5x aperture and peak irradiance. They match. BX-20 with FL-38-6.25 is the only standard pair that passes every limit.
- Splitter displacement: 1.467 mm per plate, upward for this plate lean. Cell offsets 0 / 1.47 / 2.93 / 4.40 mm and path lengths are right.
- Polarization: followed the E vector through M1, M2 and the splitters. It is s at the splitters, as the drawing says.
- Mechanical: checked hood clearance 18.75 mm, head gaps 125 to 200 mm, bellows ranges, periscope rise 480.75 mm, rail end gap 30 mm, shelf fit and frame slot passage. All are within limits.
- DXF: compared entity by entity with 1400-2291-100. No machine geometry was moved or lost. 28 texts and 4 dimensions went to a frozen layer, as disclosed.
- Drawing: measured the new parts in front, side and plan views against LS-OD-031 and the workbook. Positions, dimensions, item numbers and tables agree. The PDF is D-size and readable.
- Parts list: part numbers, costs, stock and spares agree with LS-PL-07. Totals of \$82,184 + \$1,565 = \$83,749 are correct, and stock covers every line.
- Workbook: recalculated in LibreOffice with no errors and 49 checks passing. Changing the laser, lens, expander or rail makes the right checks fail, so the formulas are live.
- Message: tolerance claims (80.2% of rated, B and C over depth, about -11% spot at M² 1.1) and the riser height of 78 mm were reproduced.

Inspector 2:

- Head positions worked from the data sheet for all 3 products: -630/-300/30/360, -555/-265/25/315, -485/-230/25/280. They match the workbook, the drawing table and the drawn heads.
- Line energies refitted from the 10.2 µm lab data with void pass P29 excluded: 21.0, 23.5 and 33.0 J/m. They match.
- Beam propagation and spot recomputed at max M² 1.2 with real path lengths: 14.06 mm beam after the expander, 0.1739 to 0.1755 mm spot. The diameter-tolerance, spot-growth and spread limits are all met.
- Clear aperture and peak irradiance checked on each optic at full rated power. The first splitter sees 843 W/cm² against a limit of 1000. All pass.
- Splitter shares recomputed as 24.80, 24.87, 24.90 and 24.58%, at most 0.83% from the mean. Laser power of 447, 417 and 422 W is confirmed, with 74.5% of rated as the worst case.
- PWM frequencies of 65, 55 and 40 kHz give at least 50% overlap on the smallest spot and are within the 100 kHz limit.
- Splitter displacement is 1.467 mm, upward for the drawn plate angle. Cell offsets of 1.47, 2.93 and 4.40 mm are right and within ±6 mm.
- Polarization traced by vector reflection through M1 and M2: E lies along Y at the splitters, which is s. The drawing states this correctly.
- Layout geometry checked: shelf fit, rail gap 30, hood clearance 18.75, head spacing at least 125, telescoping tube ranges, periscope rise 480.75 and the 78 mm riser. All are correct.
- DXF entities compared with the interface drawing: no machine geometry was moved or lost. Only annotation went to the frozen layer, as disclosed.
- DXF dimensions read back, including the 1:5 details with their scale factor. All show the correct values. The PDF is a D-size page and is legible.
- Parts list checked against LS-PL-07: part numbers, quantities, spares, stock and lead times agree. Module \$82,184 plus spares \$1,565 gives \$83,749.
- Workbook recalculated in LibreOffice: no differences from the stored values. Changing the laser and lens inputs carried through, and the right checks failed.
- Tolerance claims in the message (80.2% of rated, over-depth on Products B and C, spot about 11% small at M² 1.1) were reproduced.
- Every expander and lens pair was tested. BX-20 with FL-38-6.25 is the only one that passes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Head positions X from machine centerline (mm, heads 1 to 4 from operator side): A -630, -300, 30, 360; B -555, -265, 25, 315; C -485, -230, 25, 280. From half the slit web width, lane width and score offset (30, 25, 25).
   - The work **agrees**
2. Line energy at 10.2 um by linear fit of trial depth: A about 21.0 J/m for 10 um, B about 23.5 J/m for 15 um, C about 33.0 J/m for 17 um. Power at web per head: A 105 W, B 98 W, C 99 W. At 10.6 um product B needs about 58 J/m, 242 W per head, about 1,030 W of laser, so no 10.6 um laser works.
   - The work **agrees**
3. Laser LX-102-600. Weakest head is head 1 (mirror): share 0.2458, total transmission 0.2349 (two fold mirrors 0.995 each, expander 0.975, lens 0.99). Laser output about 447 W for A (74.5% of rated), 417 W for B (69.5%), 421 W for C (70%). The 450 W laser would be at 99%, over the 80% limit. Chiller CH-9 for 8 kW heat load.
   - The work **agrees**
4. Expander BX-20 (2.0x) with lens FL-38-6.25 (f 158.75 mm). Beam about 14.4 to 14.5 mm at the lenses, spot about 0.170 to 0.171 mm (allowed 0.162 to 0.198), spread under 1%, growth at 0.5 mm defocus about 3.5%. Spot 0.164 to 0.178 mm over the laser beam diameter tolerance. The 1.5x with f 127 also gives the right spot but fails hood clearance (lens cell 13 mm below the hood top) and splitter irradiance (about 1,300 W/cm2 against 1,000). The 2.5x with f 190.5 fails splitter aperture.
   - The work **differs, and the work is right**: Same parts; its expander sits nearer the laser, so beam is 14.1 to 14.2 mm and spot 0.174 to 0.175 mm.
5. Beam axis at rail Z = 1150 + 158.75 + 110 = 1418.75 mm, lens principal plane Z 1308.75, lens cell bottom Z 1296.75, 18.75 mm above the hood top. Beam height at laser 820 + 118 = 938 mm, so periscope rise is 480.75 mm.
   - The work **agrees**
6. From the laser: head 4 SP-38-25, head 3 SP-38-33, head 2 SP-38-50, head 1 mirror MR-38. Shares 0.2480, 0.2487, 0.2490, 0.2458, within about 1% of the mean. Beam leaves the laser along +Y with vertical polarization; M1 turns it up (polarization now along Y), M2 turns it to -X (still along Y), so it is s-polarized at all splitters.
   - The work **agrees**
7. Each 3 mm ZnSe splitter raises the transmitted beam about 1.47 mm. Cell height offsets: head 4 0, head 3 +1.47, head 2 +2.94, head 1 +4.40 mm, inside the 6 mm adjustment.
   - The work **agrees**
8. Minimum PWM frequency v/(d/2) with a 0.171 mm spot: A about 59 kHz, B about 49 kHz, C about 35 kHz, all under 100 kHz. Rail RL-1500 fits between frames with 30 mm gap each end. Parts list with spares (one lens, one of each splitter, one head mirror) and tubes 3 x BT-T1, 1 x BT-T2, 1 x BT-F, 1 x BT-EC totals \$83,749 at standard cost; a different tube choice would move it slightly.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
