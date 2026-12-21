# Design a liquid cell chip pair for fabrication

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › demanding assignment for O\*NET task 16544

> **O\*NET task:** Design or engineer nanomaterials, nanodevices, nano-enabled products, or nanosystems, using three-dimensional computer-aided design (CAD) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design two matching silicon microchips that hold liquid inside an electron microscope, and issue the mask file, 3D models, drawings and design record. |
|:---|:---|
| Employer (invented) | Passyunk Membrane Works LLC, Philadelphia, PA |
| To hand over | DXF mask set, three STEP models, PDF drawings and a Word design record |
| Time a person needs from scratch | **80 hours** (three estimates: 76, 80, 80) |
| Left for a person after the AI | **85 minutes**, so 98.2% of a person's time is saved (three judges: 80 minutes, 85 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **PASSYUNK MEMBRANE WORKS LLC, WORK ORDER WO-2026-0117**
>
> **Raised by:** Mei Webb, Operations Manager  
> **Date:** Wednesday, 14 January 2026  
> **Assigned to:** Design engineer  
> **Job:** LC-7 liquid cell chip pair for the Halvorsen HC-20 holder  
> **Customer:** Tacony Institute for Materials Research, sales order SO-1188, 700 accepted pairs
>
> **Work required**
>
> Please carry out the full design of the LC-7 top and base chips and issue it for fabrication. Six wafers from present stock are allocated to this job and will be run together in one lot at Gray's Ferry Microfabrication Commons. Top and base chips are to share the same wafers. The quotation covers up to three photomask plates. There will be no trial run: the plates are ordered from your files, and the lot that follows is the delivery.
>
> Dr. Esposito's requirements are in her message of 12 January and the earlier messages below it. LC-6 was our last design of this kind. Its mask file, window measurements and close-out report are supplied, and you may reuse whatever remains suitable.
>
> **To be handed over**
>
> 1. `LC-7_maskset.dxf`: the complete plate set at full wafer scale, ready for the fabricator, in accordance with their design guide.
> 2. `LC-7_top.step`, `LC-7_base.step` and `LC-7_pair.step`: solid models of each finished chip, and of the pair as it sits in the holder.
> 3. `LC-7_drawings.pdf`: dimensioned drawings of each chip and of the assembled pair, with finished sizes and tolerances.
> 4. `LC-7_design_record.docx`, no more than eight pages. It is to state the six wafers to be used, the calculations and tolerances that fix each critical dimension, the order of process steps, and the position against each of the customer's requirements. Include any instructions that the customer must follow when using the chips.
>
> Kwame Spencer will review the design record before he releases the plates for purchase, and Luis Duncan will work from the mask file and drawings. Each will need to be able to follow the design without further explanation from you.
>
> **Files supplied**
>
> - `2026-01-12_Esposito_RE_HC-20_chips.eml`
> - `TIMR_microscope_configuration.txt`
> - `HC-20-ICD_revC.pdf`
> - `GFMC-DG-07_revF_membrane_design_guide.pdf`
> - `wafer_stock_2026-01-09.xlsx`
> - `LC-6_maskset_revB.dxf`
> - `LC-6_window_metrology.csv`
> - `LC-6_run_closeout.docx`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-12\_Esposito\_RE\_HC-20\_chips.eml](inputs/2026-01-12_Esposito_RE_HC-20_chips.eml) · email, 4 KB
- [GFMC-DG-07\_revF\_membrane\_design\_guide.pdf](inputs/GFMC-DG-07_revF_membrane_design_guide.pdf) · PDF, 45 KB
- [HC-20-ICD\_revC.pdf](inputs/HC-20-ICD_revC.pdf) · PDF, 66 KB
- [LC-6\_maskset\_revB.dxf](inputs/LC-6_maskset_revB.dxf) · CAD drawing (DXF), 126 KB
- [LC-6\_run\_closeout.docx](inputs/LC-6_run_closeout.docx) · Word document, 38 KB
- [LC-6\_window\_metrology.csv](inputs/LC-6_window_metrology.csv) · CSV table, 10 KB
- [TIMR\_microscope\_configuration.txt](inputs/TIMR_microscope_configuration.txt) · text, 2 KB
- [wafer\_stock\_2026-01-09.xlsx](inputs/wafer_stock_2026-01-09.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LC-7\_base.step](output/LC-7_base.step) · STEP file, 2.6 MB
- [LC-7\_design\_record.docx](output/LC-7_design_record.docx) · Word document, 295 KB
- [LC-7\_drawings.pdf](output/LC-7_drawings.pdf) · PDF, 137 KB
- [LC-7\_maskset.dxf](output/LC-7_maskset.dxf) · CAD drawing (DXF), 353 KB
- [LC-7\_pair.step](output/LC-7_pair.step) · STEP file, 3.4 MB
- [LC-7\_top.step](output/LC-7_top.step) · STEP file, 834 KB

LC-7\_maskset.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LC-7_maskset.dxf, page 1" width="300"></a>

LC-7\_drawings.pdf (the first 1 of 5 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="LC-7_drawings.pdf, page 1" width="420"></a>

LC-7\_design\_record.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="LC-7_design_record.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've completed the LC-7 design: the mask file, three solid models, a five-sheet drawing set and a six-page design record. By calculation it meets Dr. Esposito's firm requirements; two of her preferences are not met. Nothing has been tested, and this lot has no trial run.
>
> | | LC-7 |
> |---|---|
> | Clear field | 24 × 24 µm nominal, never below 20.5 × 20.5 µm |
> | Liquid thickness at 5 µL/min | 0.91 µm nominal, 1.17 µm at the widest window we accept (limit 1.2 µm) |
> | Wafers | PW-2511-03, -06, -10, -14, -18 and -22, with no substitutes |
> | Plates | Three |
> | Quantity | 1,380 pairs started, so 700 needs a 51% yield (LC-6 gave 58%) |
>
> **Preferences not met**
> - **30 nm film:** it bulges too far and would break the 1.2 µm limit, so the design uses 50 nm.
> - **EDS at zero tilt:** silicon blocks the line to the detector. She needs to tilt to alpha = +10°, the most her lines allow, and should expect roughly half the unshadowed count rate.
>
> **Where I depart from the LC-6 close-out report**
> - **Window size:** most of the variation came from the pattern being turned relative to the crystal. Taking 8.5 µm off every opening would not fix that. The first plate now finds the crystal direction on each wafer.
> - **500 nm gap:** this was the top chip's oxide label sitting on the base chip's rail, not particles. The new top chip has no oxide.
> - **Lost corners:** KOH attacked them where the streets cross, not the breaking. The streets now stop short of each crossing.
>
> **For Kwame to settle before buying plates**
> 1. Are there window measurements from PW-2511-05, the "LC-6 repeat wafer"? I assumed this lot undercuts like LC-6. This is the largest risk, because the window limits have no slack.
> 2. Would Dr. Esposito rather have EDS at zero tilt? Moving the field about 0.24 mm off the holder's marked axis should allow it, but plates 2 and 3 would change. I kept it on the axis because Halvorsen has not confirmed off-axis use.
> 3. Is her outlet line 3 m or shorter? Her configuration sheet doesn't say, and I assumed 3 m.
>
> Luis has three points to confirm, listed in section 8 of the record. The four hold points where the lot must stop for a check are in section 5 and on drawing sheet 5. The "prepared by", "drawn" and "checked" boxes are blank for you to fill in.
>
> Files are in output/:
> - LC-7_maskset.dxf
> - LC-7_top.step
> - LC-7_base.step
> - LC-7_pair.step
> - LC-7_drawings.pdf
> - LC-7_design_record.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The core design is sound and fits the holder, wafers and firm customer limits. But plates are bought straight from these files with no trial, so a weak safety check, overlapping marks and a harmful packing step need fixing first.
  - Tighten the early warning check on sideways etching, and add a slot measurement before etching, in both the record and drawing sheet 5, so bad wafers are stopped. (25 minutes)
  - Separate the first plate's alignment crosses from the second's in the mask file, so etching cannot distort the mark plate 3 relies on, and correct the drawing notes. (30 minutes)
  - Change the packing instruction so the top chip's fragile window film never rests on the sticky gel. (5 minutes)
  - Work out and state how far the window may sit from its intended position on each chip, including the assumed break position, on both chip drawings and in the record. (20 minutes)
- **85 minutes** (counts). The design is sound, complete and honest about its risks. But plates are bought straight from these files with no trial run, so a mark clash, a weak warning check and a harmful packing instruction need fixing first.
  - Move the first plate's alignment crosses clear of the second plate's in the mask file, and update the drawings, so etching cannot distort the marks used to place plate 3. (30 minutes)
  - Tighten the early warning limit on sideways etching, and add a slot measurement before etching, in both the record and drawing sheet 5. (25 minutes)
  - Correct the packing step so top chips are not laid with their fragile window film against the sticky gel. (10 minutes)
  - Add a tolerance to the window's position on both chip drawings, and state the assumed break position accuracy in the record. (20 minutes)
- **2 hours 25 minutes**. The design is sound and answers the customer's limits. But there is no trial run, and a loose etch check, spoiled alignment marks and a harmful packing step could cost the only batch. All are quick to fix.
  - Tighten the first check on sideways etching to a few tenths of a micrometre, and add a slot measurement before etching, in both the record and drawing sheet 5. (40 minutes)
  - Move or redraw the first plate's alignment crosses so they cannot overlap the second plate's, then correct the mask file and the drawing note. (45 minutes)
  - Ask whether windows on the earlier repeat wafer from this batch were measured, and compare them with the assumed sideways etching before buying plates. (20 minutes)
  - Change the packing step so top chips do not lie with their fragile window film against the sticky gel. (10 minutes)
  - Work out and add tolerances for the window's position on both chip drawings, and state the assumed break position error in the record. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The check meant to warn of excess sideways etching accepts test slots from 20.5 to 22.5 µm. That passes wafers whose windows would come out far too wide. It needs a much tighter limit and a slot measurement before etching. *(reasoning or advice)*
2. The packing step says to put both chips marks-up in sticky gel boxes. The top chip's mark is on its back, so its bare 50 nm window film would lie on the gel and could tear or pick up residue. *(reasoning or advice)*
3. The drawings give the window's position on the chip (0.500 and 0.100 mm) with no tolerance, though the work order asked for tolerances. The record says break position is assumed but never states the value. *(missing)*

Slips that would do no harm:

1. The worst-case tilts for X-ray analysis are about 0.2° too low because one chip's rotation was left out. They should be about 9.8° and 10.5°, not 9.6° and 10.2°, so the +10° setting has less margin than stated. *(fact or figure)*
2. The drawing says the alignment crosses keep their shape in the etch. On most settings the first plate's cross partly overlaps the second's, making outward corners that etch away and distort the mark used to align plate 3. *(layout or craft)*

The verdict: A strong, well-reasoned design: the wafers, window sizes, liquid thickness and mask file all check out, and it corrects wrong conclusions from the last run. Before release, fix the over-loose etch check, the packing instruction that endangers top windows, and the missing window-position tolerance.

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
| What it does best | It finds the true causes of LC-6's window scatter, doubled gap and lost corners, and designs each one out within three plates. | It finds the true causes of LC-6's wide windows, doubled gap and lost corners, and designs each one out within three plates. | It finds the real causes of LC-6's bad windows, double gap and lost corners, and designs each one out within three plates. |
| What holds it back | The early undercut check is too loose to catch a bad lot, and the packing instruction puts the top chip's bare film on gel. | The undercut check before plate 2 is too loose to catch a bad lot, and the packing step puts top-chip films face down on gel. | The early undercut check is too loose to catch over-wide windows, and the packing instruction would lay the top chip's fragile film on gel. |
| Why this grade | The full package is delivered, meets the customer's firm limits by calculation, and corrects misleading conclusions from the last job. The loose check, packing slip and missing position tolerance are text corrections; none shown requires redrawing the plates. | The plates, wafer choice and film choice are sound, and it corrects errors in the earlier report that most designers would have copied. The loose check, packing instruction and missing position tolerance can be fixed on paper at review. | The plates, models and drawings agree and meet the customer's firm limits. It corrects wrong conclusions in the earlier report that most engineers would have followed. The faults are in shop instructions and one missing tolerance, fixable before release. |

<details>
<summary>1 report that did not hold when checked</summary>

- The record says the webs left at every street crossing and at each chip's mid-length 'break with the street', and gives the streets as meeting the 55 to 85 µm rule. The webs are unetched, full-thickness silicon, so the break line does not meet the rule there. The record never says so, and the webs are not among the points Luis Duncan is asked to confirm.
  - Dropped: Stopping streets short is a sound fix for corner loss. The record calls the webs untested and sets a check; nothing shows they break badly.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wafer choice: checked every group of six available wafers. The chosen set has the smallest spread (3.5 µm, 204.6 to 208.1). The next best 50 nm group is 5.6 and the best 30 nm group is 6.4, as stated.
- LC-6 metrology refit: undercut 4.06 to 4.50 µm and angles 0.23, 0.46, 0.29 and 0.38°. This agrees with the record. The label-on-rail overlap is 98%, also confirmed.
- Bulge and liquid thickness recalculated: 0.90 µm nominal, 1.17 µm at 28.5 µm, limit reached at 29.1 µm. The flow-stopped, 10 µL/min and 100 µm bore figures also agree.
- Mask opening and width budget: 311.4 µm gives 24.0 µm, and the worst-case sum is 20.5 to 28.5. Correct.
- Mask DXF: units, layer names, 0.1 µm grid, closed shapes, minimum feature, 45 mm radius (max 44.69), flat clearance, clear areas and crosses all pass. Counts are 236 top and 230 base.
- Orientation: top chip turned over about X puts the window at +0.5/+0.1 with the cavity toward +Y. TOP, BASE, arrows and cross read correctly.
- Plate 1 to plate 2 overlay tested for all 27 pointer positions. The small plate 1 crosses partly overlap the large plate 2 crosses at 21 of them.
- EDS geometry recalculated: +5.2° centred is right. The worst-case rows are low by about 0.2°.
- Keep-in circle, sealing band and street depth: opening corner radius 506 µm, flat to 0.894 mm, 73 µm of silicon left. All agree with the rules.
- STEP files: valid solids in mm. Outline, thickness, openings, 81 posts and pair height (0.4129 mm) match the drawings.
- Hold A limits converted to undercut over the main etch: the range is far too wide to protect the window limits.

Inspector 2:

- Wafer choice: ran every group of six available wafers. The named six give the smallest spread, 3.5 µm (204.6 to 208.1). Next best 50 nm group is 5.6 and best 30 nm group 6.4, as stated.
- LC-6 metrology refitted: constant undercut 4.1 to 4.5 µm and angles 0.22, 0.46, 0.29 and 0.38 degrees. This agrees with the record.
- LC-6 label on rail overlap worked out from the DXF: 97.5 to 98.1% of label area. The 500 nm gap explanation holds.
- Bulge and liquid thickness recalculated: 0.90 µm nominal, 1.17 at 28.5 µm, 1.25 at 10 µL/min, 1.2 µm limit reached at 29.1 µm (50 nm) and 23.6 µm (30 nm). All agree.
- Film stress at 200 kPa recalculated: 0.66 + 2.03 GPa. Agrees.
- Width budget, opening size, KOH time, street depth and residual silicon recalculated. All agree.
- Mask DXF: R2010, µm, on the 0.1 µm grid, all shapes closed, no overlaps on L2, 236 top and 230 base chips. Chips lie inside 44.69 mm radius and clear the flat, including at 0.65 degrees rotation. Crosses are on every plate.
- Mask positions: windows cross at X +0.5, Y +0.1 in the holder frame after the top chip is turned over. Top labels read correctly from the back. Post grid has 73 + 8 and matches the drawing.
- Pointer pairs and fans: signs and angles in the DXF match sheet 5.
- STEP models: solids are valid, and size, window and opening positions, gap and orientation match the mask and drawings.
- EDS sight line recalculated with chip float and rotation: centred case agrees, worst-case angles do not. Visible detector fraction at +10 degrees is about 50 to 62%, consistent with 'roughly half'.
- Hold A slot limits converted to main-etch undercut using the record's own time scaling: the limits are far too wide to protect the window limits.
- Street ends and webs compared with the break street rule in design guide section 6: the webs are outside it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Angles and sizes. KOH leaves walls at 54.74°, so finished window = opening − 1.414 × wafer thickness + undercut + (opening length × sin of mask-to-crystal angle).
   - The work **agrees**
2. LC-6 data. Excess = window width − opening after RIE + 1.414 × thickness. Mean 8.5 µm. By variant: A (383 µm opening) 6.6, B (683) 8.3, C (1083) 10.7. Straight-line fits by wafer give a total undercut of 4.1 to 4.5 µm (mean 4.3) and angles of 0.23° (wafer 03), 0.46° (07), 0.29° (08) and 0.38° (11).
   - The work **agrees**
3. Pressure. 101.3 + 20 = 121.3 kPa. The 20 kPa is the holder table at 5 µL/min with a 150 µm line. The 5 µL/min replaces the earlier 2 µL/min.
   - The work **agrees**
4. Bulge of a long window, half-width a, film thickness t, stress s, rise h: P = 2·s·t·h/a² + 4·E·t·h³ / (3·(1−ν²)·a⁴), with E = 250 GPa, ν = 0.23, s about 311 MPa (50 nm film) or 264 MPa (30 nm film). Liquid = 150 nm + 2h.<br>Width 20 µm: 50 nm film 0.70 µm, 30 nm film 0.92 µm.<br>Width 25 µm: 0.93 and 1.22 µm.<br>Width 28 µm: 1.09 and 1.42 µm.<br>Width 30 µm: 1.19 and 1.55 µm.<br>Largest width for 1.2 µm: 50 nm film 29.8 to 30.1 µm; 30 nm film 24.5 to 24.8 µm. Using 101.3 kPa alone gives about 32 µm, which is wrong.<br>At the 200 kPa leak check, in-plane film stress is about 0.6 to 0.7 GPa, and about 2 to 3 GPa including bending at the edge, against 6 GPa fracture. Strength does not control the design.
   - The work **agrees**
5. Window width must therefore stay between 20 and about 29.8 µm on every chip, a range of 9.8 µm. Worst-case users of it: RIE ±0.5 µm (1.0), undercut spread about 0.8, rotation 1.35 µm with a crystal finder (0.08° on 965 µm) or about 8.4 µm without one, and 1.414 × thickness spread. With a finder, about 6.6 µm is left, which allows 4.7 µm of total thickness spread.
   - The work **agrees**
6. Wafers. PW-2511-03, 06, 10, 14, 18, 22 span 204.6 to 208.1 µm (3.5 µm, or 4.95 µm of window width), mean 206.6. The next best set of six available wafers spans 5.6 µm and does not fit. The best six 30 nm wafers span 6.4 µm. Wafer 08 has mean near 206.7 but spans about 6 µm. Wafer 12 is on hold.
   - The work **agrees**
7. Opening width. Worst-case limits are 310.9 to 312.6 µm on the top chip and 310.9 to 313.2 µm on the base. At 312 µm, finished windows run from about 21.1 to 29.2 µm, typically 25 µm. Statistical (root-sum-square) stacking is acceptable and slightly widens the range.
   - The work **agrees**
8. Top opening length. The etched rectangle must fit the Ø1.02 mm circle: 2 × sqrt(510² − (316/2)²) = about 970 µm etched, so about 965 µm drawn. Finished window is about 677 µm long. Line of sight to the detector must clear the back edge: angle = arctan(thickness / half length) = about 23.1° to 23.7°. The detector is at 18°, so tilt is about 5.1° to 5.7°; instruct 6°. Positive alpha lowers the +Y edge, which turns the upper face toward the detector on +Y. Zero tilt would need about 1.28 mm.<br>Acceptable alternative: a top opening lengthened toward the detector only (about 480 µm on the detector side, shorter on the far side). This reduces the rotation error. It must be on the correct side after the chip is turned over.
   - The work **differs, and the work is right**: Uses the acceptable detector-side opening; +10° covers chips sitting off-centre, which 6° would not.
9. Base window. It runs along X. It needs a finished length of at least 180 µm (20 µm field + two chips each moving ±40 µm), so the opening is at least about 470 µm. 200 to 400 µm finished is sensible. A longer one inside the circle is acceptable if rotation is allowed for.
   - The work **agrees**
10. Turning over. Top chip loaded front down about its long axis maps (x, y) to (x, −y). Base window is drawn at (+500, +100) and top window at (+500, −100). Turning about the short axis gives (−500, +100), which is the same chip rotated by 180°.
   - The work **agrees**
11. Streets. Groove depth = finished width × 0.707. For 55 to 85 µm left on all six wafers, finished width is 174 to 211 µm. Drawn width is about 168 to 205 µm. Outside corners where grooves cross etch quickly in KOH; stopping one or both grooves short leaves only inside corners, which are stable. Grooves at the chip edge must also leave the sealing band intact: on the +Y side the band reaches Y = 0.88 mm and the groove starts at about 0.90 mm.
   - The work **agrees**
12. Gap. 150 nm, the smallest the customer allows. LC-6 mask: the top label at (−2.65, +0.70) mm turns over onto the base rail at Y = −0.70 mm, so 250 + 250 = 500 nm, as measured.
   - The work **differs, and the work is right**: 165 nm nominal keeps the gap above 150 nm after the ±10 nm oxide tolerance; 150 nominal could fall to 140.
13. Rails. They run along X so the path from −X to +X stays open. Rails that pass under the sealing band carry the clamp load directly.
   - The work **differs, and the work is right**: Uses posts under the sealing band, which carry the clamp load and leave the flow path open.
14. Pairs. About 215 to 225 per wafer fit, or about 1,290 to 1,350 gross. At 58% this is 750 to 780 accepted.
   - The work **differs, and the work is right**: The mask file holds 230 base and 236 top chips, all inside the 45 mm radius: 1,380 pairs.

</details>

<details>
<summary>Complications built into the files</summary>

- LC-6 window oversize (close-out report against window\_metrology.csv). The report blames undercut and advises taking 8.5 µm off. The excess grows with opening length, which shows the mask was rotated from the crystal. A professional separates the two effects, uses about 4.3 µm, and adds a crystal-finding plate, because the wafer flat is only good to ±0.5°.
- Wafer thickness (stock list, with knowledge of the 54.74° wall). Window width moves 1.414 µm per µm of thickness, and the width has only about 10 µm to move in. Only one set of six available wafers is close enough together, and it sits near 206.6 µm, not the nominal 200. One tempting wafer varies too much inside itself and one is on hold.
- Membrane bulge (customer message, configuration sheet, holder pressure table, film data). The liquid is mostly bulge and not gap. Pressure includes 20 kPa from the flow. The 30 nm film the customer prefers makes the liquid thicker, so it is declined with figures.
- EDS without tilt (customer message, detector position, holder keep-in circle). The sloped silicon blocks the 18° view unless the opening is longer than the seal allows. The professional turns the long window toward the detector, makes it as long as the circle permits, and specifies about +6° of tilt.
- Off-centre optical axis and the turned-over top chip (holder drawing, design guide). The top chip's window must be mirrored in the mask. LC-6 had centred windows, so copying its practice hides the error.
- Two LC-6 faults with wrong explanations (close-out report and LC-6 DXF). Corner loss is fast etching at street crossings, not handling. The double gap is a raised label stacked on a rail, not particles. Both would return if LC-6 features were reused.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The etched-window width opening drawn on the back plate is right for the chosen wafers. | In LC-7\_maskset.dxf, the short side of the back opening is 310.5 to 313.0 µm on both chip types (best value about 312 µm). The record gets there from finished window + 1.414 × the thickness of the chosen wafers (about 206.6 µm) − about 4.3 µm undercut − a small rotation allowance. If other wafers were justified, use opening = 25 + 1.414 × their mid thickness − 4.9, within ±1.3 µm. |
| c2 | 12 | The LC-6 oversize is traced to crystal misalignment, not accepted as 8.5 µm of undercut. | The record shows that the excess width in LC-6 grows with opening length (about 6.6, 8.3 and 10.7 µm for variants A, B, C). It splits this into a fixed undercut of 4.0 to 4.6 µm in total and a part equal to length × sin(angle), with the mask 0.2° to 0.5° off the crystal axis. It rejects the advice to take 8.5 µm off every opening. |
| c3 | 10 | The plate set finds the true crystal direction before the window plate is aligned. | A separate first plate in the DXF carries a crystal-finding pattern (a fan or row of marks at small known angles, covering at least ±0.5° in steps of 0.1° or finer). The process order gives it a short KOH etch and then aligns the window plate to the result. The record explains that the flat is only good to ±0.5°, which would widen a 965 µm opening by up to 8.4 µm. Any equivalent etched method is acceptable. |
| c4 | 9 | Liquid thickness is calculated with both windows bulging at the true working pressure. | Uses a pressure difference of about 121 kPa (101.3 room + 20 from the holder table at 5 µL/min, 150 µm line), a long-membrane bulge formula with film stress and stretching, and adds both bulges to the 150 nm gap. Gives about 0.39 µm bulge per 50 nm window at 25 µm width (total about 0.93 µm, accept 0.85 to 1.0) and a largest allowed width of about 30 µm (accept 29 to 31). |
| c5 | 9 | The six wafers are chosen for a tight thickness band, with wafer-by-wafer reasons. | Names PW-2511-03, -06, -10, -14, -18 and -22. Their 30 thickness readings all lie between 204.6 and 208.1 µm, a 3.5 µm band. Says why the band matters (window width changes by 1.414 × thickness). Leaves out -08 (mean fits, but varies by about 6 µm within the wafer) and -12 (on hold for a scratch). |
| c6 | 6 | The customer's request for 30 nm film is declined with numbers. | Uses the 50 nm film. Shows that the 30 nm film bulges more: at 25 µm width the liquid is about 1.22 µm against about 0.93 µm for 50 nm, so it breaks the 1.2 µm limit. Its largest width of about 24.5 µm leaves too little above the 20 µm minimum for wafer variation. Notes that the extra liquid costs more image quality than the thinner film saves. |
| c7 | 9 | EDS at zero tilt is shown to be impossible, and a workable tilt and window direction are given. | The top chip's long window runs across the rod (Y), toward the detector. The back opening is 900 to 966 µm long (or reaches at least 450 µm on the detector side), so that its corners, and not just its ends, stay in the Ø1.02 mm circle once etched. States that zero tilt would need an opening of about 1.28 mm, and instructs the customer to tilt +5.5° to +8° (positive alpha, toward the detector). This is inside the 10° limit. |
| c8 | 8 | Top and base windows land on the optical axis when the top chip is turned over. | In front-face coordinates the base window centre is at (+0.50, +0.10) mm and the top window centre is at (+0.50, −0.10) mm, or (−0.50, +0.10) if turned about the short axis. In the pair STEP, both windows cross at (+0.50, +0.10), front faces together, with a gap of 0.15 µm. The two long directions are at right angles. |
| c9 | 6 | Break streets stop short of their crossings, or are otherwise protected, and are the right width. | Grooves do not cross. At each crossing at least one direction stops short (gaps of roughly 50 to 250 µm), or recognised corner compensation is drawn. The record blames the LC-6 corner loss on fast etching at outside corners, not on handling. Groove width drawn is about 168 to 205 µm (about 185 is ideal), leaving 55 to 85 µm of silicon on 204.6 to 208.1 µm wafers. |
| c10 | 6 | The LC-6 double gap is explained, and LC-7 cannot repeat it. | The record says the 500 nm gap came from the top chip's raised 250 nm front label sitting on a 250 nm base rail (two layers stacked), not from particles. In LC-7, rails of 150 nm are on one chip only and nothing raised on the other chip's front face lies over them once it is turned over. |
| c11 | 5 | Type and direction marks can be read on loaded chips and will survive the etch. | The top chip is marked on its back face and the base chip where it can be seen before the top goes on. Marks show chip type and which end goes where. They are outside the Ø1.56 mm sealing band. Back-face marks are separate bars or dots along the X and Y directions, not joined-up letters, because outside corners on letters are eaten away in KOH. |
| c12 | 4 | The plate set would be accepted by the fabricator and yields enough pairs. | The DXF is full wafer scale in micrometres, drawn from the front with back plates not mirrored, using closed shapes only and no text on plate layers. It has at least 200 top and 200 base chips, all within 45 mm radius, with crosses at X = ±40 mm on every plate. Six wafers × 200 pairs at 58% yield gives about 700. |
| c13 | 4 | Drawings and solid models are complete, agree with the mask, and can be worked from. | Drawings show back view, front view, section and assembled pair, with sizes and tolerances legible and no overlapping text. Solids show sloping cavity walls (54.7°), a separate thin film and the street bevels. Window width, opening, position and thickness are the same in the models, drawings, mask and record. |

Fatal mistakes:

- The windows do not overlap on the optical axis when the chips are assembled, so no beam can pass.
- The back openings are so far off that windows on most of the chosen wafers would be closed or wider than 40 µm.
- No usable mask file is supplied, or it contains a single chip in place of a wafer layout.
- An etched opening, groove or mark crosses the O-ring sealing band (Ø1.10 to Ø1.56 mm about the optical axis), so the cell leaks into the microscope.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
