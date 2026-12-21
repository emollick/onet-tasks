# Calculate clamp spacing for a rooftop solar array

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › everyday assignment for O\*NET task 16565

> **O\*NET task:** Perform thermal, stress, or cost reduction analyses for solar systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how far apart roof clamps can be on a Baltimore warehouse solar array, write the permit calculation package, and recount the clamps. |
|:---|:---|
| Employer (invented) | Brandt-Hollis Roofing & Energy, Inc., Baltimore, MD |
| To hand over | Calculation package (PDF) and calculation workbook (Excel) |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ENG-26-0847**  
> **Job:** 26-S-0318, Quad Avenue Distribution Center, Building 2  
> **Requested by:** Latoya Ferguson, Project Manager, Solar Group  
> **Opened:** Tuesday, August 11, 2026  
> **Due:** Monday, August 17, 2026, end of day  
> **Subject:** Clamp attachment calcs and clamp count for permit set
>
> We need the attachment calculation package for the 965 kW rooftop array on Building 2. It goes in the Baltimore City permit set. Cheryl Evans will review and seal it, so please write it for her to check and for the plan reviewer to follow.
>
> Sanjay priced this job in July with a clamp at every seam on every rail. I don't think we need that many away from the roof edges. Please work out the widest clamp spacing that passes in each part of the roof, following ES-07, and give me the clamp count that comes out of it. Jack Valdez in Purchasing is holding the clamp and L-foot order for your number.
>
> The layout, modules, rails and clamp model are final. Only the clamp spacing is open.
>
> Please hand over:
>
> 1. **Calculation package, PDF.** Contents per ES-07 section 6. The crew will lay out clamps from the spacing plan, so it has to be readable on letter or 11x17 paper.
> 2. **Calculation workbook, .xlsx.** The calculations behind the package with live formulas, plus the clamp and L-foot count by array. Add the change from the July estimate in quantity, material and labor. Count what gets installed. Jack adds the spares.
>
> Attached:
>
> - S-101 Rev B array layout (PDF and DXF)
> - Project design criteria
> - ES-07 Rev 4
> - Corvane rail and clamp data
> - Tarrant roof panel and clip load tables
> - Halvorsen module datasheet
> - Racking estimate
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-S-0318\_project\_design\_criteria.docx](inputs/26-S-0318_project_design_criteria.docx) · Word document, 39 KB
- [26-S-0318\_racking\_estimate.xlsx](inputs/26-S-0318_racking_estimate.xlsx) · Excel workbook, 8 KB
- [Corvane\_CM-300\_SL-2\_engineering\_data.pdf](inputs/Corvane_CM-300_SL-2_engineering_data.pdf) · PDF, 44 KB
- [ES-07\_R4\_standing\_seam\_attachment\_calcs.pdf](inputs/ES-07_R4_standing_seam_attachment_calcs.pdf) · PDF, 85 KB
- [Halvorsen\_HS-580N-144\_datasheet.pdf](inputs/Halvorsen_HS-580N-144_datasheet.pdf) · PDF, 41 KB
- [QAD2\_S-101\_RevB.dxf](inputs/QAD2_S-101_RevB.dxf) · CAD drawing (DXF), 352 KB
- [QAD2\_S-101\_array\_layout\_RevB.pdf](inputs/QAD2_S-101_array_layout_RevB.pdf) · PDF, 61 KB
- [Tarrant\_TS-324\_panel\_and\_clip\_loads.pdf](inputs/Tarrant_TS-324_panel_and_clip_loads.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-S-0318\_Attachment\_Calculation\_Package.pdf](output/26-S-0318_Attachment_Calculation_Package.pdf) · PDF, 292 KB
- [26-S-0318\_Attachment\_Calculation\_Workbook.xlsx](output/26-S-0318_Attachment_Calculation_Workbook.xlsx) · Excel workbook, 342 KB

26-S-0318\_Attachment\_Calculation\_Package.pdf (the first 2 of 13 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-S-0318_Attachment_Calculation_Package.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-S-0318_Attachment_Calculation_Package.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> The calculation package and workbook are done. The count is **3,196 clamps and 3,196 L-feet**, down from 6,304 of each in July. Please have Cheryl settle the question below before Jack releases the order.
>
> | Part of the roof | Clamp spacing | Highest demand/capacity | Governing check |
> |---|---|---|---|
> | Zone 2, along the eaves and gable ends | 24 in. | 0.92 | Module uplift |
> | Zone 1, at array edges | 48 in. | 0.92 | Roof panel clip uplift |
> | Zone 1 interior and all of zone 1′ | 72 in. | 0.95 | Rail deflection |
>
> Sanjay's clamp at every seam is still needed along the eaves and gable ends. Everywhere else opens up, and 72 in. is the rail maker's maximum span.
>
> | | Count (clamps, and the same number of L-feet) |
> |---|---|
> | Arrays A, B and C | 800 each |
> | Array D | 796 |
>
> | Change from July | |
> |---|---|
> | Clamps and L-feet | 3,108 fewer of each |
> | Material | −\$34,033 |
> | Labor | −170.9 h, −\$14,017 |
> | Total | −\$48,050 |
>
> **Question for Cheryl**
> - Does she accept ES-07's pressure equalization factor for this module? ASCE 7-16 Section 29.4.4 limits the spacing of gaps between panels to 6.7 ft, and ES-07 doesn't mention that limit. I cited it from memory, so she should check the text.
> - Our gaps are 3.76 ft apart along the rail but 7.52 ft apart up the slope, because the module is 7.47 ft long. I took the limit as met by the 3.76 ft gaps and said so in the package.
> - If she disagrees, this count doesn't stand. The modules themselves would fail uplift at the zone 1 and zone 2 array edges (1.10 and 1.52), and more clamps would not fix that.
>
> **Other points for her review**
> - **Tight clip:** ES-07 spreads clamp load evenly along the seam. At the actual rail positions, the worst-placed roof clip in zone 1 reaches 0.99, which still passes.
> - **Panel weight:** I took the roof panel's own 1.28 psf off its downward allowable, because Tarrant's table doesn't deduct it.
> - **Not checked:** module mid clamps and end clamps. Corvane's data sheet gives no allowable loads for them.
>
> For the crew, sheets P-2 to P-5 (11x17) show every clamp, with one sheet per array. Stations run from the west gable for Arrays A and C, and from the east gable for B and D.
>
> I left "Prepared by" and the dates blank on the cover, with space for Cheryl's seal. If she wants a tighter spacing anywhere, she can type it on the workbook's Results sheet and the count and cost will update. The PDF would then need reissuing.
>
> Files are in output/:
> - 26-S-0318_Attachment_Calculation_Package.pdf
> - 26-S-0318_Attachment_Calculation_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 30 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The spacing, clamp count, drawings and costs follow the company standard and agree with each other. But the engineer sealing it must be told plainly how much rests on one debatable wind assumption.
  - Warn in the PDF that if the sealing engineer rejects the wind-load reduction, clamps, roof clips and some modules are overloaded by up to 52%, and give the figures. (20 minutes)
  - Correct the opening line of the workbook's side-check sheet, which says nothing changes although its second table shows four of five roof regions failing. (5 minutes)
- **30 minutes** (counts). The spacing, layout drawings, clamp count and cost change are sound and follow the company standard. But the result rests on a debatable code reading, and the PDF doesn't tell the sealing engineer how much fails without it.
  - State prominently in the PDF that without the wind-load reduction, clamps, roof clips and modules fail by up to 52%, and ask the sealing engineer to accept or reject it. (25 minutes)
  - Correct the workbook's side-check opening line, which says nothing changes the spacing although its own table shows failures in four of five roof regions. (5 minutes)
- **30 minutes**. The spacing, clamp count, costs and crew drawings are sound and follow the company standard. But everything rests on one debatable code reading, and the document being sealed does not say what fails if that reading is rejected.
  - Warn the sealing engineer in the PDF that clamps, roof clips and modules fail if the wind-load reduction is disallowed, show the figures, and get her ruling before ordering. (25 minutes)
  - Correct the opening line of the workbook's side-check sheet, which says the spacing is unaffected although its own table shows failures in four of five roof regions. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The PDF assumes a wind-load reduction applies although the up-slope panel gaps exceed the code's 6.7 ft limit. It never warns the sealing engineer that without it clamps, roof clips and modules fail, by up to 52%. Only the workbook shows this. *(missing)*
2. The workbook's side-check sheet opens with "Neither check changes the adopted spacing." Its own second table shows the adopted spacing failing in four of five roof regions if the wind-load reduction is not allowed. *(wording)*

The verdict: The spacing, 3,196-clamp count, cost change and layout sheets are correct and easy to follow. However, the PDF to be sealed does not warn that the design fails if one debatable wind-load reduction is disallowed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Region classification, spacings and the 3,196-clamp count are correct, and the layout sheets show the crew every clamp by seam number. | Correct clamp spacing for each roof region, carried through to seam-by-seam crew layout sheets and a 3,196 clamp count from live formulas. | Every module is correctly zoned, every ES-07 check is traceable by hand, and crew-ready drawings tie exactly to a 3,196-clamp count. |
| What holds it back | The PDF assumes the panel-gap limit is met without telling the sealing engineer that clamps, clips and modules fail if it is not. | The PDF states the panel-gap assumption but never warns the sealing engineer that clips, clamps and modules fail if it is rejected. | The PDF states the panel-gap assumption but never warns the sealing engineer that clips, clamps and modules fail if it is rejected. |
| Why this grade | An independent recount matched every region and the clamp total. It follows the company standard, is easy to check by hand and ready to order from. The gap assumption is stated, but its consequences appear only in the workbook. | It follows the company standard correctly, can be checked by hand, and gives crew and purchasing exactly what they need. The wind-reduction risk is under-flagged, but most engineers would apply that reduction without mentioning the limit at all. | The spacing, count and savings follow the company standard correctly and are ready to build from. One code assumption is disclosed but its serious consequence is only in the workbook; most engineers would not have raised it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The spacings, clamp count, cost change and crew drawings agree with the source files and company standard. The one confirmed flaw appears only if someone later tries a different spacing, and the workbook's layout sheet flags it.
- **Nothing** (counts). Loads, roof areas, spacings, clamp positions, count and cost change all held up when rechecked. The drawings are clear, and the one open code question is put to the sealing engineer. The spreadsheet warning gap doesn't affect the issued design.
- **Nothing**. Loads, spacings, layout sheets, the count of 3,196 and the savings all check out against the company standard and supplied data. The open code question is clearly flagged for the reviewing engineer. The spreadsheet warning gap doesn't affect the issued design.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says a tighter spacing can be typed in anywhere. Tightening the zone 1′ edge breaks the rail overhang rule beside the roof fans, yet the Results sheet still says PASS. Only the Clamp\_layout sheet shows the failure. The issued layout is unaffected. *(does not work)*

The verdict: The clamp spacings, the 3,196 count and the \$48,050 saving are correct, and the drawings are clear enough to build from. The one flaw is minor: the workbook's what-if entry can show a pass for a tighter spacing that breaks the overhang rule.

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
| What it does best | Correct clamp spacing and count for every roof region, backed by hand-checkable calculations and layout sheets showing every single clamp. | Every clamp is correctly derived, counted and drawn on readable array sheets, with a hand-followable worked example the sealing engineer can check. | It finds the widest passing spacing for every roof region, then draws every clamp by seam number, so the count can be checked and built. |
| What holds it back | The workbook's Results sheet can still say PASS when a tighter typed-in spacing breaks the rail overhang rule beside the roof fans. | The workbook's Results sheet can still say PASS when a tighter spacing typed in breaks the rail overhang rule beside the fans. | The workbook's Results sheet can still say PASS when a tighter spacing beside the fans breaks the rail overhang rule. |
| Why this grade | The spacing, count and savings are right, the crew drawings are clear, and it warns the sealing engineer about a code limit the company standard omits. Its only confirmed slip doesn't touch the issued design. | The spacings, count and savings are right and follow the company standard. It also raises a building-code question the standard misses, before the order is released. The only flaw affects later what-if changes, not the issued design. | Spacing, count and cost change are right and easy to follow by hand. The crew sheets show every clamp, and a real code question is raised for the sealing engineer. The only slip doesn't touch the issued design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Roof regions: worked out zone and edge/interior for all 1,664 modules myself from S-101 and ES-07. Got 376 / 92 / 336 / 320 / 540, same as the package and workbook.
- Loads: qh 28.20 psf, D 2.98 psf, S 20.0 psf and the governing downward load of 25.2 psf all confirmed.
- Section 5 checks: recalculated D/C ratios by hand at the adopted and next wider spacings, including 0.92 module, 0.92 roof clip, 0.95 rail deflection, 1.28, 1.17 and 1.63. They match.
- Allowables: clamp, L-foot, rail, HC-3 clip, TS-324 panel and module values match the correct rows in the supplier data.
- Clamp count: an independent minimum-clamp search under the ES-07 span and overhang rules gives 800 / 800 / 800 / 796, total 3,196. Same as submitted.
- Sheets P-2 to P-5: extracted every plotted dot. 800 / 800 / 800 / 796 dots, and the stations match the tables on every rail.
- Rail overhangs: 7.5, 6.7, 19.35 and 18.55 in., all within one third of the local spacing.
- Change from July: -3,108 each, -\$34,032.60 material, -170.94 h, -\$14,017.08 labor, -\$48,049.68 total. Confirmed against the estimate.
- Roof clip at actual rail positions: checked all purlins. The zone 1 edge worst case is 5.60 ft of PV at the 85 ft purlin, D/C 0.99, as stated.
- Pressure equalization sensitivity: the module D/C values of 1.10 and 1.52 without the factor are confirmed, and the message flags this question openly.
- Workbook: formulas are live. After recalculating with several spacing overrides, count and cost updated, and the counts matched my own wherever the ES-07 overhang rule can be met. Tightening zone 1' edge breaks that rule at the fan opening, and the Clamp\_layout sheet flags it as FAIL.
- ES-07 section 6 contents: cover with seal space, design basis, load derivation, worked region, results table, roof plan and component list are all present. The drawings are legible at 11x17.

Inspector 2:

- Recomputed wind, snow, dead load and every ES-07 check by hand or code: qh 28.20 psf, D 2.98 psf, S 20 psf, downward 25.2 psf. Spacings of 24/48/72/72/72 in and D/C of 0.92/0.92/0.95 all match.
- Classified all 1,664 modules independently from S-101 geometry: 376/92/336/320/540 by region, matching the package.
- Ran an independent minimum-clamp layout for all 92 rail runs: A, B and C 800 each, D 796, total 3,196. Matches.
- Checked allowables against the vendor sheets: SL-2 24 ga 490/690/320 lb, HC-3 14 ga 2-screw 550 lb, TS-324 88 psf at 5 ft, module 33.4/75.2 psf. All correct.
- Checked rail ends, seams, purlins and the fan opening against the DXF. Overhangs of 7.5, 6.7, 19.35 and 18.55 in are right and within limits.
- Recomputed every roof clip at actual rail and purlin positions with the actual clamp stations: worst is 0.989 at the purlin 85 ft from the eave, as claimed.
- Recomputed the no-equalization case: module uplift 1.10 in zone 1 edge and 1.52 in zone 2, as stated in the message.
- Rechecked the cost change against the July estimate: -3,108 each, -\$34,032.60 material, -170.94 h, -\$14,017.08 labor, -\$48,049.68 total. Correct.
- Recalculated the workbook in LibreOffice as delivered and with nine override cases. Counts and costs update, but the overhang check fails at the fan opening when zone 1' edge is tightened.
- Viewed sheets P-1 to P-5: 11x17, readable, and the clamp dots agree with the station tables. All ES-07 section 6 contents and the seal space are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Velocity pressure qh = 28.2 psf: 0.00256 x Kh 0.98 (Exposure C, h = 30 ft eave height) x Kzt 1.0 x Kd 0.85 x Ke 1.0 x 115^2. Dead load D is about 3.0 psf (module 2.45 + two rails 0.28 + 0.25). Roof snow S = 20 psf: the low-slope minimum (20 x Is) governs over pf = 0.7 x 0.9 x 1.2 x 1.0 x 25 = 18.9 psf.
   - The work **agrees**
2. Governing downward load is D + 0.75(0.6W) + 0.75S = about 25.2 psf with W at the 16 psf minimum; D + S is 23.0 psf.
   - The work **agrees**
3. Five regions occur on this layout: Zone 2 edge, Zone 1 edge, Zone 1 interior, Zone 1' edge, Zone 1' interior. Zone widths are 0.6h = 18 ft and 1.2h = 36 ft, zone 3 is an L only 6 ft wide so no module touches it (setbacks 8 ft and 11.5 ft). Edge width 1.5 Lp = 11.2 ft = outer 2 rows and outer 3 columns, also around the EF-1/EF-2 opening. All zone 2 modules (rows 1-2, and columns 1-2 at the gable ends) are edge modules. Module counts: 376 / 92 / 336 / 320 / 540, total 1,664.
   - The work **agrees**
4. Widest passing clamp spacing: Zone 2 edge 24 in (every seam); Zone 1 edge 48 in; Zone 1 interior 72 in; Zone 1' edge 72 in; Zone 1' interior 72 in.
   - The work **agrees**
5. Governing checks. Zone 2 edge at 24 in: clip uplift about 449 lb / 550 = 0.82 (clamp 338 / 490 = 0.69); 48 in fails (clamp 587 lb, 1.20; clip 703 lb, 1.28). Zone 1 edge at 48 in: clip about 508 / 550 = 0.92 (clamp 426 / 490 = 0.87); 72 in fails (clamp 1.11, clip 1.17). The three 72 in regions: rail deflection about 0.38 in against L/180 = 0.40 in, 0.95; roof panel downward 75.6 / 88 psf = 0.86; clamp downward 568 / 690 lb = 0.82; rail bending 11.1 / 19.5 ksi = 0.57.
   - The work **agrees**
6. Module back-side load: worst case Zone 2 edge net uplift about 30.8 psf (A = 27.8 sf) against 33.4 psf design load, ratio 0.92. Front: 25.2 against 75.2 psf. Sliding along the seam is negligible (about 12 lb against 320 lb).
   - The work **agrees**
7. Clamp count is about 3,196 (A 800, B 800, C 800, D 796) using actual seam positions, two rails per row, the ES-07 transition and overhang rules. Rows 1-2 stay at 72 clamps per rail; other full rails need about 28-29. A careful takeoff within about 4 percent is acceptable because placement at transitions can differ. L-feet equal clamps.
   - The work **agrees**
8. Change from the July estimate of 6,304 clamps and 6,304 L-feet: about 3,108 fewer of each. Material 3,108 x (\$7.85 + \$3.10) = about \$34,000; labor 3,108 x 0.055 h = about 171 h x \$82 = about \$14,000; total about \$48,000 before spares and tax.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
