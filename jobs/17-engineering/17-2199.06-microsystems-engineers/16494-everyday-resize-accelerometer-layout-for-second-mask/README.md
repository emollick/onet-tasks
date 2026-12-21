# Resize accelerometer layout for second mask order

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16494

> **O\*NET task:** Refine final microelectromechanical systems (MEMS) design to optimize design for target dimensions, physical tolerances, or processing constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a MEMS accelerometer's mask layout and dimension sheet so finished parts hit their target sizes and frequency under the foundry's new release rule. |
|:---|:---|
| Employer (invented) | Corlears Instrument Company, New York, NY |
| To hand over | Revised die layout (DXF) and updated critical dimension workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Reggie Dixon  
> **To:** Thuy Franklin  
> **Date:** Monday, November 16, 2026  
> **Subject:** HL20 rev B layout
>
> Hey Thuy,
>
> So rev A works, it's just slow. Leilani's probing about 1140 Hz where we wanted 1500, and the SEM says everything etched fatter than the guide told us. On top of that Oriskany has shortened their release, so the hole pattern has to change too. Mike's email has the details.
>
> Can you turn rev A into rev B for me? It's the same part with the sizes fixed, so that what comes out of the fab lands on Latoya's targets and clears the new guide. Use our own lot's numbers for the bias. Hole pitch is your call. Please don't touch anything on the fixed list in the targets doc, the probe cards are already paid for.
>
> Two files, please:
>
> - **HL20_DEV_revB.dxf**, the full die, ready to go to Oriskany. Same layers and setup as rev A, with the label rolled to B.
> - **HL20_CD_sheet_revB.xlsx**, your rev A sheet brought up to date: new targets, bias, drawn sizes, rule checks, the f0 calc and the rev log. If something can't hit its nominal, put a line in there saying why.
>
> Mike needs the DXF by noon Friday, and I'd like to flip through both on Thursday before they go. We only get one mask order this quarter, so let's make it a good one.
>
> Everything's in the folder:
>
> - HL20_DEV_revA.dxf
> - HL20_CD_sheet_revA.xlsx
> - HL20_revA_metrology.xlsx
> - HL20-DT-02_design_targets.pdf
> - OM-DG-25_rev4.2_design_guide.pdf
> - Oriskany_release_change.eml
>
> Thanks!  
> Reggie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HL20-DT-02\_design\_targets.pdf](inputs/HL20-DT-02_design_targets.pdf) · PDF, 132 KB
- [HL20\_CD\_sheet\_revA.xlsx](inputs/HL20_CD_sheet_revA.xlsx) · Excel workbook, 12 KB
- [HL20\_DEV\_revA.dxf](inputs/HL20_DEV_revA.dxf) · CAD drawing (DXF), 216 KB
- [HL20\_revA\_metrology.xlsx](inputs/HL20_revA_metrology.xlsx) · Excel workbook, 11 KB
- [OM-DG-25\_rev4.2\_design\_guide.pdf](inputs/OM-DG-25_rev4.2_design_guide.pdf) · PDF, 17 KB
- [Oriskany\_release\_change.eml](inputs/Oriskany_release_change.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HL20\_CD\_sheet\_revB.xlsx](output/HL20_CD_sheet_revB.xlsx) · Excel workbook, 21 KB
- [HL20\_DEV\_revB.dxf](output/HL20_DEV_revB.dxf) · CAD drawing (DXF), 468 KB

HL20\_DEV\_revB.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HL20_DEV_revB.dxf, page 1" width="420"></a>

Covering note. The graders had it too.

> Reggie,
>
> The rev B layout and CD sheet are ready for your Thursday review. The layout passes every drawn rule in guide 4.2, and nothing on the fixed list moved. It should come out at about 1,499 Hz, with 87.5 µg moving mass and 1.52 pF per side.
>
> | Feature | Rev A drawn (µm) | Rev B drawn (µm) | Should finish (µm) |
> |---|---|---|---|
> | Flexure leg | 4.20 | 4.75 | 3.93 |
> | Rotor and stator fingers | 4.20 | 4.46 | 4.00 |
> | Sense gap | 2.30 | 2.13 | 2.50 |
> | Back gap | 7.30 | 6.95 | 7.50 |
> | Shock stop gap | 1.80 | 1.80 | **2.14** (nominal 2.00) |
> | Release hole | 9.80 | 9.40 | 10.00 |
>
> - **Shock stop misses nominal.** It would have to be drawn at about 1.67 µm, and S1 stops at 1.80. At 2.14 it is in tolerance and still hits 0.36 µm before the fingers touch. Only 0.06 µm is left to the 2.20 upper limit, so a slightly heavier etch would use that up. Latoya should know before this goes.
> - **Bias depends on the trench beside each edge.** Our lot lost 0.17 µm per edge in the narrowest gap and 0.41 beside the flexures, so I biased each edge separately. I left out the one SEM shot Leilani rejected.
> - **The leg width is set from the probe data.** The f0 formula reads 1.6% high against rev A, so I corrected for that. Without the correction, rev B would land near 1,477 Hz.
> - **Hole pitch is 26 µm, 69 × 34 holes.** The farthest point from an etch edge is 11.74 µm against the 12 µm limit. A 25 µm pitch gives more release margin, but mass could drop to about 84.1 µg in the worst case, against the 84 minimum. At 26 the worst case is 85.5.
> - **The arms needed new holes too.** Each now has four instead of three. The trusses clear as they are.
>
> The end finger in each row has one side facing open space, so it should finish near 3.87 µm. That is in tolerance, so I left those eight alone.
>
> I dated both files 16 November. If you want the release date instead, change it in the DXF notes, the sheet header and the rev log.
>
> Files are in output/:
> - HL20_DEV_revB.dxf
> - HL20_CD_sheet_revB.xlsx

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

- **Nothing**. The drawing's sizes, hole pattern, fixed items and label check out against the targets and the new fab rules. The sheet's numbers match the drawing, and it explains the one gap that cannot reach its ideal size.
- **Nothing** (counts). I measured the drawing against the new foundry rules and the fixed list, and it passes. The sizes follow the lot's own measurements, predicted frequency is 1499 Hz, and the one off-nominal gap is explained.
- **Nothing**. My own check of the drawing matched the sheet: sizes, gaps, hole spacing, label and fixed items are right. The predicted frequency is 1499 Hz against 1500, and the one off-target gap is explained.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The layout and dimension sheet are ready to send. Sizes are corrected from the lot's own measurements, predicted resonance is 1499 Hz, the new hole pattern clears the shorter release, fixed items are untouched, and the one off-target gap is explained. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It corrects each edge by its own trench width and calibrates the frequency formula against rev A's measured result, landing at about 1499 Hz. | It sizes every feature from the lot's own etch data, edge by edge, and calibrates the frequency calculation to measured parts, landing at 1499 Hz. | Corrects each edge using the lot's own etch data and calibrates the resonance calculation to measured rev A parts, landing at 1499 Hz. |
| What holds it back | The sheet is dense, and the thin 0.06 µm margin on the shock stop sits in a note rather than being flagged up front. | The sheet is dense, with small notes and long formulas, so the few points Reggie must weigh on Thursday are not pulled out. | The Dims sheet is dense, and the thin 0.06 µm margin on the shock stop sits in a note rather than being flagged up front. |
| Why this grade | My own check of the drawing confirmed the sizes, grid, hole spacing and release clearance, with fixed items I checked unchanged. It avoids traps many engineers would hit, such as one flat etch correction or an uncalibrated frequency formula. | I measured the drawing: gaps, widths, holes, release distances and label all match the sheet and clear the foundry's rules. It avoids the common traps, such as one bias for everything or an uncorrected frequency formula. | The drawing matches the sheet, meets the foundry's new release and gap rules, and leaves fixed items alone. It also corrects for the calculation reading high against real parts, which many engineers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing matches the size sheet, meets the factory's rules, leaves the fixed items alone and should hit the target frequency. The one dimension that misses its ideal value is within tolerance and explained.
- **Nothing** (counts). The layout measures as the sheet says: sizes, hole spacing and label are right and fixed items are unmoved. The etch corrections follow the lot data, and the one size that misses nominal is explained and within tolerance.
- **Nothing**. I measured the layout file: sizes, hole spacing, label and fixed items match the sheet and meet the factory's rules. Predicted speed is on target, and the one dimension that misses its nominal is explained and within tolerance.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The layout and dimension sheet do what was asked: sizes corrected from the lot's own measurements, predicted frequency about 1,499 Hz, new hole pattern within the release limit, fixed items untouched. The one off-nominal gap is explained. No mistakes were found.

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
| What it does best | It biases each edge from the lot's own data and corrects the frequency formula against measured parts, so the new die should land near 1,500 Hz. | It biases each edge by its neighbouring trench width and corrects the frequency formula against measured rev A parts, landing at 1,499 Hz. | It sizes each edge from the lot's own etch data and corrects the frequency formula against probe results, landing at about 1,499 Hz. |
| What holds it back | The sheet is dense, with long lookup formulas and several rule-check results typed in rather than calculated, so a reviewer must take them on trust. | The sheet is dense, with long lookup formulas and tightly packed notes that take effort to review. | The shock stop has only 0.06 µm left to its upper limit, and some sheet notes are dense to read. |
| Why this grade | The layout measures as claimed: sizes, hole spacing, arm holes and label are right, and fixed items did not move. It avoids traps many would miss and clearly flags the one gap that cannot reach nominal. | The layout clears the fab's new release rule everywhere, including the arms, and leaves fixed items alone. It should hit the frequency target. It also explains the one gap that misses nominal, which many engineers would handle less carefully. | My own check of the layout confirmed the sizes, grid, release clearance and unchanged pads. It avoids the usual traps: one flat bias, uncorrected frequency and forgotten arms. It also explains the one missed nominal plainly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed lot means and per-edge bias from all raw CD-SEM rows, leaving out the rejected W11/E sense gap shot: every wafer mean in the sheet matches
- Checked ladder interpolation, drawn sizes and predicted finished sizes (FLX 3.93, RF/SF 4.00, GS 2.50, GB 7.50, STP 2.14, HOL 10.00): all correct
- Recalculated the workbook in LibreOffice and compared it with the stored values: no differences and no errors
- Checked mass (87.5 ug), stiffness, f0 (1523 Hz ideal, 1499 Hz corrected by the 1143.6 Hz probe mean), C0 (1.52 pF) and worst-case mass (85.5 ug at 26 pitch, 84.1 ug at 25 pitch): all confirmed
- DXF format: units are um, layers match rev A, mask layers hold only closed polylines, all vertices are on the 0.005 um grid, and no polygon is invalid
- DXF against rev A: die, pads, plate, anchors, stator bars, trusses and stop nubs are identical; leg centrelines, the 18.00 cell and 46 cells per bank are kept
- Measured drawn gaps in the merged geometry: every sense gap is 2.13, every back gap 6.95 and both stop gaps 1.80
- R3 distance to the nearest etch edge: plate 11.738, arms about 11.4, edge strips about 10.29, trusses 10.0, all under 12 um
- Hole webs are 14.6 and 9.3 um minimum, hole area is 12.8%, and metal sits at least 5 um inside silicon: all pass
- Die label polygons read HL20-B, and the notes text is rolled to rev B with a 2026-11-16 date
- Message claims checked against the files (hole counts, arm holes, 8 end fingers near 3.87 um, stop gap margin, 1477 Hz without the correction): all hold
- Viewed the Dims, f0 calc and Rule checks page images and the DXF plots: legible, with no cut-off or overlapping content

Inspector 2:

- Lot bias recomputed from all CD-SEM rows, leaving out the rejected W11/E shot: FLX 0.410, RF and SF 0.235, GS 0.190, GB 0.280, STP 0.170, HOL 0.300 per edge. All match the sheet.
- Ladder interpolation at the new gaps gives GS 2.499, GB 7.501, fingers 4.000 and STP 2.14 finished. The end fingers come out at about 3.87. All match.
- f0 chain recomputed: mass 87.51 µg, ideal 1523 Hz, rev A factor 0.984, predicted 1499 Hz. C0 is 1.52 pF. All correct and inside DT-02 limits.
- Worst-case mass: 85.5 µg at 26 µm pitch and 84.1 µg at 25 µm pitch. Both claims hold.
- DXF drawn sizes measured: 368 fingers at 4.46, 8 legs at 4.75, gaps 2.13 and 6.95, stop gap 1.80 both sides, 2354 holes at 9.40. They match the sheet.
- S1 and S2 banks are correctly mirrored.
- R3 sampled on the merged geometry: plate 11.738 at centre, edges and corners, arm and junction about 11.4, edge strips about 10.3, trusses 10.0 µm. All are under 12.
- Other guide rules: no vertices off the 0.005 grid, webs 14.6 and 9.3, hole area 12.8%, metal inset 10. All pass.
- Fixed items compared with rev A: die, pads, plate, 18.00 pitch, 4 x 46 cells, finger length and overlap, and leg centrelines are all unchanged.
- DXF format: units in µm, same layers as rev A, closed polylines only on mask layers, no duplicate holes, clean audit, and the label polygons read HL20-B.
- Workbook: every requested part is present (targets, bias, drawn sizes, rule checks, f0 calc, rev log, off-nominal note for STP). The page images show no formula errors.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bias from lot OM26-0871 (top/bottom CD averaged, the W11-E rejected GS row left out), per edge: flexure 0.41, sense gap 0.19, back gap 0.28, stop gap 0.17, hole 0.30 um. Fingers lose 0.47 um in total, one edge at the sense-gap value and the other at the back-gap value.
   - The work **agrees**
2. Finger cell drawn at about RF 4.46-4.47, GS 2.12-2.13, SF 4.46-4.47, GB 6.94-6.95 um, finishing at 4.00 / 2.50 / 4.00 / 7.50. The sum stays 18.00, and the edges move unequally because the sense-gap and back-gap sides have different bias. S2 banks are mirrored. C0 stays about 1.52 pF per side.
   - The work **agrees**
3. Shock stop: 2.00 finished would need about 1.66 drawn, below S1 (1.8 um) and S2 (14:1). It stays at 1.80 drawn, finishing about 2.14: inside +/-0.20 and 0.36 um below the sense gap. This is the one item that needs a note.
   - The work **agrees**
4. Release holes drawn 9.4 um to finish at 10.0. R3 (12 um max to a hole corner) limits a square pitch to 9.4 + 12\*sqrt(2) = 26.37 um. 25 um fits the 1800 x 900 plate as 72 x 36 = 2592 holes, farthest point 11.03 um, hole area 14%. Other pitches are fine if they meet R3 everywhere, sit on the 0.005 um grid and keep moving mass at 84 ug or more.
   - The work **agrees**
5. The arm holes must change too. With the rev A arm holes (33 um spacing) at 9.4 um beside a 25 um plate grid, the farthest arm point is about 13.2 um, over R3. Four holes per arm carried on from the plate grid (x = +/-912.5, y = +/-12.5 and +/-37.5) bring it to about 11 um. Trusses (20 um wide, 10 um) pass.
   - The work **agrees**
6. Moving mass at 25 um pitch with four holes per arm is about 86.1 ug (rev A 95.7 ug as built), above the 84 ug minimum.
   - The work **agrees**
7. Flexure width: rev A measured mean f0 is 1144 Hz against 1162 Hz from the ideal formula at measured dimensions, ratio 0.984. For 1500 Hz at 86.1 ug the finished width is about 3.91 um, so drawn about 4.73 um (3.87 finished, 4.69 drawn without the correction, about 1477 Hz, still inside +/-2%). Keeping 4.00 finished gives about 1552 Hz, outside the +/-2% design-centre limit.
   - The work **agrees**
8. Unchanged: die outline, pads, plate outline, cell pitch and count, finger length and overlap, leg length and leg centrelines. The METAL label reads HL20-B in polygons, layer names, micrometre units and closed polylines are kept, and all vertices sit on the 0.005 um grid.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
