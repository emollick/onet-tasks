# Design a craniospinal radiation field arrangement

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › demanding assignment for O\*NET task 22837

> **O\*NET task:** Design the arrangement of radiation fields to reduce exposure to critical patient structures, such as organs, using computers, manuals, and guides.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design matched brain and spine radiation fields for a young adult, as a field sheet and a short illustrated report for the doctor and physicist. |
|:---|:---|
| Employer (invented) | Winooski Ridge Medical Physics, Burlington, VT (about 900 staff; contract physics and planning for hospitals) |
| To hand over | Excel field sheet and PDF report of up to four pages |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dr. Rachel Dixon, Radiation Oncology, Missisquoi Valley Regional Medical Center  
> **To:** Planning Desk, Winooski Ridge Medical Physics, Burlington, VT <planning@winooskiridgephysics.com>  
> **Cc:** Kimberly Payne; Jack Lawrence  
> **Date:** Tuesday, March 17, 2026, 12:40 PM  
> **Subject:** Craniospinal field arrangement, MV-0261184, need by Friday noon
>
> Hi all,
>
> Between clinic patients, so this is quick. I have a 26-year-old with a resected medulloblastoma who needs craniospinal, 36 Gy in 20. No protons, she can't travel. First treatment is Wednesday the 25th. Our dosimetrist is out until April, so I need you to design the field arrangement: brain laterals and posterior spine fields, for every junction position.
>
> Jack will type it in here, shape the leaves and run the dose Friday afternoon. No doses or monitor units from you. He can't send you the CT (IT, don't ask), so he exported the contours.
>
> What I'd like:
>
> - Half-beam the brain fields at the neck junction and leave the couch at zero, like October's case. The therapists loved that one.
> - Junction as low in the neck as her shoulders let you.
> - Lenses out of the beam. She's 26, please really try.
> - Ovaries out of the sacral field.
> - Lengthwise couch moves only between isocenters.
>
> Please send back two things:
>
> 1. **Field sheet (.xlsx).** Same layout as October's, attached. One line per field per junction position, every number filled in, ready for Jack to type from.
> 2. **Short report (.pdf), four pages at most.** A to-scale side view of her with the field edges and both junctions drawn on. The beam's eye view of the left and right brain fields, showing where the edge runs around the eyes and the cribriform plate. Then why you set it up this way, with the numbers Jack can check, and anything I need to decide or sign.
>
> I'm reading the report on my phone between patients, so put what I need to decide at the top. If something I asked for can't be done, tell me what you did instead and what it costs her. Please don't send me options to choose from, pick one.
>
> Attached: contours, sagittal capture, sim record, my directive, spine MRI report, Linac 2 data, our craniospinal standard, October's field sheet, and Jack's email with the therapists' notes.
>
> Thanks, I owe you one.
>
> Rachel
>
> Rachel Dixon, MD  
> Radiation Oncology  
> Missisquoi Valley Regional Medical Center

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CSI\_field\_sheet\_MV-0238871\_Oct2025.xlsx](inputs/CSI_field_sheet_MV-0238871_Oct2025.xlsx) · Excel workbook, 7 KB
- [CT\_simulation\_record.pdf](inputs/CT_simulation_record.pdf) · PDF, 4 KB
- [Linac\_2\_geometry\_and\_clearance.pdf](inputs/Linac_2_geometry_and_clearance.pdf) · PDF, 4 KB
- [MRI\_spine\_report\_04MAR2026.pdf](inputs/MRI_spine_report_04MAR2026.pdf) · PDF, 3 KB
- [MV-0261184\_CSI\_v2\_contours.csv](inputs/MV-0261184_CSI_v2_contours.csv) · CSV table, 1.4 MB
- [Planning\_directive\_MV-0261184.pdf](inputs/Planning_directive_MV-0261184.pdf) · PDF, 4 KB
- [RE\_CSI\_setup\_notes\_MV-0261184.eml](inputs/RE_CSI_setup_notes_MV-0261184.eml) · email, 2 KB
- [RO-CSI-03\_craniospinal\_field\_standard.docx](inputs/RO-CSI-03_craniospinal_field_standard.docx) · Word document, 37 KB
- [sagittal\_capture\_X0.png](inputs/sagittal_capture_X0.png) · picture, 456 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CSI\_field\_report\_MV-0261184.pdf](output/CSI_field_report_MV-0261184.pdf) · PDF, 1.1 MB
- [CSI\_field\_sheet\_MV-0261184.xlsx](output/CSI_field_sheet_MV-0261184.xlsx) · Excel workbook, 11 KB

CSI\_field\_report\_MV-0261184.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CSI_field_report_MV-0261184.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CSI_field_report_MV-0261184.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The field sheet and the four-page report are ready. The sheet has 12 lines, one per field per junction position. I read it back against the contours and the Linac 2 limits, and nothing exceeds a machine limit.
>
> **Not possible: half-beam brain fields with the couch at zero.** Her shoulders allow a junction at the top of T1. From there the jaw would have to open 28.5 cm to clear her vertex, and it opens 20. Half-beamed, the junction would sit 8 cm higher, at C2-C3, with her whole larynx and most of her thyroid in the spine exit every day.
>
> - **What I did instead:** I kept the junction low and half-beamed the upper spine field. The couch turns to 5.2° for the left brain field and 354.8° for the right.
> - **What it costs her:** Three couch turns a day, and up to three more room entries. Her hands go numb on the straps at about 25 minutes, and October ran 24. Please have the therapists do a timed dry run before the 25th.
>
> **I need three things from you before Jack runs dose on Friday** (page 1, with a signature line):
>
> 1. **Sign: lens clearance.** Both lenses are outside the field in every position, but by 0.35 cm, not the standard's 0.5. They sit too close to the cribriform plate to meet both margins, so I kept the full 1.0 cm at the plate. The cost is a higher chance of cataract.
> 2. **Sign: no widening at the sacrum.** The standard's 10 cm spade would cover part of both ovaries. Without it they are at least 1.4 cm outside the field. The outer sacral root sleeves go untreated; the MRI shows no enhancement there.
> 3. **Answer: is the 6 mm perineural cyst at right S2 a target?** It is not in your contours, so I assumed it is not.
>
> The rest is as you asked: both junctions move together over 7, 7 and 6 fractions, with only lengthwise moves between isocenters.
>
> **Jack:**
> - The second tab of the sheet has the edge points around the eyes and neck.
> - Brain leaf spread is 14.8 cm against the 15.0 limit, so don't pull the brow leaves behind the jaw.
> - Please include the wing board in the dose run; the Linac 2 sheet only mentions the couch top.
> - "Planned by" and "Checked by" are blank on the sheet.
>
> Files are in output/:
> - CSI_field_sheet_MV-0261184.xlsx
> - CSI_field_report_MV-0261184.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculated from her contours, the beam angles, matched neck edges and eye clearances hold. The side view makes the lens look touched, but the enlarged beam views and the sign-off item give the true gap, so nobody is misled.
- **Nothing** (counts). I rechecked the field settings against her contours and they hold up. The side view draws a lens too close to the edge, but the enlarged eye views, text and signature item give the true gap, so nobody would act differently.
- **Nothing**. Recalculating from her contours confirmed the brain field edges, lens gaps and neck match. Departures are explained for signature. The side view draws the lens too close, but the correct close-ups and numbers are what people will use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The main side view draws the lens touching the edge of the brain field, with no note explaining it. The true gap is 0.35 to 0.39 cm, as the beam's eye views and the text correctly say. *(layout or craft)*

The verdict: A sound, ready-to-type plan: the field numbers match the patient's contours and stay within the machine's limits, and departures from the standard are put up for signature. The only flaw is a side-view drawing that makes the lens look as if it touches the beam.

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
| What it does best | It sees that October's half-beamed brain setup cannot fit this patient, picks one workable couch-turn design, and states plainly what it costs her. | It shows why the half-beam, couch-zero request cannot work, picks one safe alternative within machine limits, and states what it costs the patient. | It spots that a half-beam brain field cannot reach from a low junction, picks a couch-turn solution within the machine limit, and states the cost. |
| What holds it back | The main side view draws the lens touching the brain field edge without explanation, and the last page is dense for phone reading. | The main side view draws the lens touching the brain field edge without explanation, and page 4 is dense for phone reading. | The main side view shows the lens touching the brain field edge without explanation, which could briefly alarm the physician. |
| Why this grade | All twelve field lines are complete and within machine limits. The conflicts over lenses, ovaries and couch are resolved and put first for signature. The only confirmed slip is a harmless drawing detail. Most professionals would miss something here. | Every field line is filled in and ready to type, and no harmful error was found. Conflicts over lenses, ovaries and couch angle are settled sensibly and put first for signature. Most professionals would miss at least one. | Every field has complete, consistent numbers within machine limits. The conflicts over lenses, ovaries and couch are found, settled and put up front for signature. Most experienced planners would miss or under-explain at least one. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says that without the couch turn the brain and spine edges would disagree by "up to 0.7" at the sides of the neck. The maximum is just under 0.8 cm.
  - Dropped: The 8.48 half-width is from the slice at Z -8.6. At Z -8.4 it is 8.22, giving about 0.74, so 0.7 is fair rounding.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 12 fields from the contour CSV in IEC 61217 (gantry, collimator, couch, divergence). The couch and collimator signs are correct: the brain and upper spine edges agree within about 0.04 cm across the neck.
- Lens clearance in all six brain fields: 0.35 to 0.39 cm, as stated. A scan of gantry and couch angles never gave more than about 1.4 cm between lens and cribriform plate, so the 1.5 cm the standard needs cannot be reached.
- Second-tab edge points: at least 1.0 cm to brain, cribriform plate and canal in every position. Leaf spread in position 1 is 14.8 cm against the 15.0 limit. Leaf-corner margins of about 0.8 and 0.26 cm match the report.
- Flash at vertex and forehead is at least 1.5 cm. The position 1 edge is 0.6 cm above the right shoulder and 1.2 cm above the left. Both hold.
- Recalculated all 12 SSDs from the BODY contour; each matches the sheet within rounding.
- Spine-spine junction: edges cross at Z -28.15, -27.06 and -26.01, at or just in front of the canal's front wall. Skin gaps of 1.8, 1.9 and 1.9 cm and the cold wedge of about 0.6 cm are confirmed.
- Lower border at canal depth is about -59.1, with the sac end at -58.0 from the MRI report. Canal margins are 1.0 to 1.1 cm. Ovaries are 1.57 cm (left) and 1.41 cm (right) outside the edge. All as stated.
- Thyroid in the spine exit is 0%, 5% and 24%, about 9% over the course. The 83% figure for a half-beamed C2-C3 junction and the 20% figure for October's geometry both reproduce. The larynx is never in the exit.
- Half-beam brain with couch at zero: the 28.5 cm opening needed against a 20 cm jaw is confirmed, so the refusal is justified.
- Couch 5.2 and 354.8 are inside the wing-board limit of 354 to 6. Isocenter heights, jaw ranges and entry precision are inside the Linac 2 limits.
- Shifts, fractions (7, 7, 6), junction moves of at least 1.0 cm and the setup note from the BBs are consistent between sheet, report and message.
- Page images: the side view measures 1:4, its field edges match my projection, the beam's eye views match the edge points, and no label hides needed information. The report is four pages with the decisions at the top.
- Without the couch turn, I get a brain-to-spine edge mismatch of 0.74 to 0.79 cm at the sides of the neck; the report says up to 0.7.

Inspector 2:

- Rebuilt the IEC 61217 beam geometry from the contour CSV and projected every structure for all 12 field lines. Gantry, collimator and couch signs and X1/X2 sides are correct for a head-first supine patient.
- Lens clearance from the 'Brain edge points' tab came to 0.35-0.39 cm in all six brain fields, as stated. Brain, cribriform plate and canal margins are all at least 1.0 cm.
- Scanned gantry angles for lens-to-plate distance. The best is about 1.38 cm at 81.5 and 271, so meeting both 1.0 and 0.5 cm is impossible, as claimed. October's 85/275 is 0.14-0.22 cm worse.
- Brain-to-upper-spine match in neck tissue is within 0.05 cm with the couch turn and off by about 0.75 cm without it. Couch 5.2/354.8 is inside the 354-6 limit for WB-2.
- Half-beam with couch 0 needs 28.5 cm from the low junction. The lowest half-beam junction is about Z -0.3 to 0.1 (C2-C3), with 100% of the larynx and 83% of the thyroid in the exit, as claimed.
- Flash is 1.6 cm at the vertex, 1.55 cm at the forehead and at least 1.6 cm at the occiput. Shoulder clearance is 0.6 cm right and 1.2 cm left at the junction plane. Leaf spread is 14.8 cm against the 15.0 limit.
- Spine-spine edges cross at Z -28.15, -27.06 and -26.01, at or up to 0.2 cm in front of the canal wall. Skin gaps are 1.83, 1.91 and 1.89 cm. All match the sheet.
- Lower border is -59.1 to -59.3 at canal depth, and the sac ends at -58.0 from the MRI. The margin is met.
- Ovary clearance is 1.57 cm left and 1.41 cm right. Spine field margin is at least 1.0 cm beyond the canal on each side.
- SSDs ray-traced for all 12 lines agree to 0.1 cm. Shifts, jaw limits, fractions (7/7/6) and junction moves (at least 1.0 cm) are all correct.
- Thyroid exit volumes (0, about 5, about 24%; 9% weighted against 20% for October's style) reproduce within slice-boundary rounding.
- Simulated 0.5 cm leaves: corners come to about 0.8 cm from the plate and 0.25 cm from a lens, as the report says.
- Viewed all page images. The report is four pages, decisions are on page 1, both requested views are present, and the side view scale is 1:4.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES. X + left, Y + back, Z + head, in cm. Posterior fields come from Y = 100 + Iso Y. 'Position' means one of the three junction settings.
   - The work **agrees**
2. REFERENCE PLAN (one good solution; others are fine if they pass the formulas below). All isocenters X 0.0, Y 5.5. Brain isocenter Z 0.0 in all positions. Lower spine isocenter Z -51.0 in all positions. All 6 MV.<br>Position 1 (7 fractions):<br>- Left brain: gantry 80, collimator 350.9, couch 3.1, X1 18.6, X2 7.3, Y1 8.2, Y2 19.5<br>- Right brain: gantry 272, collimator 9.6, couch 355.6, X1 7.2, X2 18.5, Y1 8.2, Y2 19.2<br>- Upper spine: Iso Z -25.5, gantry 180, collimator 0, couch 0, X1 and X2 2.5, Y1 17.2, Y2 17.2, SSD 93.6<br>- Lower spine: X1 and X2 2.5, Y1 8.3, Y2 7.7, SSD 93.9. Skin gap 1.9<br>- Shifts: 0, -25.5, -25.5<br>Position 2 (7 fractions): left brain collimator 350.8, couch 2.5, Y1 7.2; right brain collimator 9.6, couch 356.2, Y1 7.2; upper spine Iso Z -24.5, same jaws; lower spine Y2 8.7; gap 2.0. Other values as position 1. Shifts 0, -24.5, -26.5.<br>Position 3 (6 fractions): left brain collimator 350.7, couch 1.9, Y1 6.2; right brain collimator 9.7, couch 356.7, Y1 6.2; upper spine Iso Z -23.5, same jaws; lower spine Y2 9.7; gap 2.0. Shifts 0, -23.5, -27.5.<br>Neck junction at the front of the canal: -8.0, -7.0, -5.9. Spine crossing: -43.1, -42.1, -41.1. Moving the whole upper field without changing its jaws keeps the collimator angle steady; this is neat but not required.<br>With the usual couch formula instead, position 1 would be 4.7 left and 355.3 right. Together with the plain collimator angle of 350.2 left and 9.8 right, the largest mismatch at the sides of the neck is then about 2.6 mm left and 0.5 mm right. With couch 0 it is 3.5 mm left and 5 mm right.
   - The work **differs, and the work is right**: Work's fields pass the checks; the reference brain fields need about 17.3 cm leaf spread against a 15.0 limit.
3. FORMULAS FOR ANY PLAN. Let S = 100 + Iso Y.<br>1. Neck junction height at front of canal (Y about 4.0, 3.7, 3.4 for Z -8, -7, -6) = upper Iso Z + Y2/100 x (S - Y).<br>2. Height at the limiting shoulder point (Y 6.2) = upper Iso Z + Y2/100 x (S - 6.2). It must be -8.5 or higher, since the shoulder top there is -9.0.<br>3. Collimator = arctan(upper Y2/100). Left is 360 minus this, right is this.<br>4. Usual couch angle = arctan(brain Y1/100). Left is positive, right is 360 minus this. Corrected angle = arctan(Y1/100 - tan(collimator) x sin(tilt)), where tilt is 90 minus gantry on the left and gantry minus 270 on the right. It is exact to about 0.1 degree.<br>5. Spine crossing (front wall Y 3.2 to 3.3): upper Iso Z - upper Y1/100 x (S - 3.2) should equal lower Iso Z + lower Y2/100 x (S - 3.2).<br>6. Skin gap = (upper Y1 + lower Y2)/100 x depth. Depth from skin to front wall: 7.5 at Z -41, 7.6 at -42 and -43, 7.7 at -44 to -46.<br>7. Ovary clearance = 3.9 - half-width x (S + 0.2)/100, about 1.2 to 1.3 for 2.5.
   - The work **agrees**
4. KEY POSITIONS. Vertex skin +18.6 (top of the BODY contour). C6-C7 -6.4, C7-T1 -8.1. Cord tip: L1-L2 is -38.1 and L2-L3 is -41.5, so mid L2 is -39.8. Sac end: -57.2 - 0.8 = -58.0. Lens centers: left X 2.7, Y -8.8, Z 5.0; right X -3.7, Y -8.4, Z 5.1. The line through them is tilted about 3.5 degrees. Cribriform plate: Y -7.2 to -4.7, Z 5.6 to 6.0. Right shoulder top Z -9.0, left -9.6.
   - The work **agrees**
5. PLATE-TO-LENS DISTANCE (nearest lens, beam's eye view, Iso Y 5.5): left gantry 90 gives 1.0, 85 gives 1.2, 80 gives 1.35, 78 gives 1.25. Right gantry 270 gives 1.3, 272 gives 1.35, 275 gives 1.2, 278 gives 1.0. Lining the two lenses up exactly gives 78.4 and 274.6, which is also acceptable. If the brain isocenter is at another height, the angles change as listed in c6, but their total stays near 352 to 353.
   - The work **agrees**
6. THYROID AND LARYNX IN THE UPPER SPINE EXIT. Reference plan: thyroid about 7%, 30% and 58% in the three positions, about 30% averaged over the course; larynx 0%. Half-beam plan with the junction at C2: about 90 to 100% of the thyroid and all of the larynx in every position.
   - The work **differs, and the work is right**: Contours give 83% of thyroid inside the half-beam spine field width; the work's own plan averages about 9%.
7. ACCEPTABLE ALTERNATIVES. Brain isocenter moved with the junction so that couch angles stay constant. An upper spine isocenter set higher, with a smaller Y2 and larger Y1 (up to 20), giving a smaller collimator angle and a larger skin gap. Brain isocenter at lens height with a vertical shift, if the plan explains why the lengthwise-only request was dropped. Spine junctions moving in the opposite direction to the neck junction, if all crossings stay below the cord tip. More than three positions. Couch 0 is acceptable only if side-to-side mismatch is calculated and every value is within 2 mm; this does not work with the low junction on the right side. A single spine field is not possible: about 51 cm is needed, the largest field is 40 cm, and the couch height lock rules out a longer distance.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Half-beam request against jaw limit. Dr. Dixon's email asks for half-beam brain fields with couch 0 and also for a low junction. The contours put the vertex at Z +18.6 and the Linac 2 sheet limits each jaw to 20 cm, so both cannot be had. October's patient was a small child with a C3-C4 junction, so it worked then. A professional keeps the low junction (the directive gives the reason), raises the brain isocenter and rotates the couch.
- Clearance limit narrows the isocenter choice. The sim record says the long wing board was used, so the clearance table allows only 6 degrees of couch rotation, not 15. A brain isocenter in the middle of the field (Y1 about 14 cm) needs about 8 degrees by the usual formula and fails. An isocenter low in the head (Z about -0.6 to +2.5) works.
- Head turned in the mask. The sim record mentions it loosely; the lens contours show about 3.5 degrees. Mirror-image gantry angles leave one side worse: 82 and 278 give a plate-to-lens distance of about 1.3 cm on the left and 1.0 on the right. Angles near 80 and 272 give about 1.35 on both.
- Gantry tilt and collimator rotation act together. With the left gantry 10 degrees off lateral, the usual couch formula leaves about 2.5 mm mismatch at the sides of the neck, over the 2 mm limit in the standard. A professional corrects the couch angle or checks the match in three dimensions.
- Lens against cribriform plate. The standard's two margins total 1.5 cm, but at most about 1.35 cm exists. Coverage of the plate comes first and the doctor signs for the smaller lens clearance.
- Old standard against this patient. The spade-shaped sacral field in the standard would cover part of the ovaries and is no longer considered necessary. The MRI gives the cord tip and sac end only in words, and they must be converted with the level table in the sim record.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Declines the half-beam, couch-zero brain setup for the right reason and replaces it | Says plainly that a half-beam brain field with a low neck junction cannot reach the top of the head: one jaw opens only 20 cm, but junction (about Z -8) to vertex (Z +18.6) plus 1.5 cm margin is about 28 cm. Keeps the low junction, moves the brain isocenter up into the head (Z about -0.6 to +2.5 when the lowest junction is near -8), and uses a small couch rotation. Tells Dr. Dixon what this costs (a couch rotation, extra room entries) and what it saves (larynx and much of the thyroid out of the spine exit). |
| c2 | 8 | Lowest neck junction is as low as the shoulders truly allow | Junction height at the front of the spinal canal (about Y +4) = upper spine Iso Z + Y2/100 x (100 + Iso Y - 4). For the lowest position this is between -8.1 and -7.5. Report shows that the sloping edge is lower toward the back, where the right shoulder is the limit (top at Z -9.0, Y about 6), so a 0.5 cm clearance there gives about -8.1. |
| c3 | 8 | Brain collimator angles match the upper spine field, in size and direction, in every position | Size = arctan(upper spine Y2 / 100), within 0.8 degrees (Y2 15 gives 8.5, 17.2 gives 9.8, 18 gives 10.2, 20 gives 11.3). Left brain field reads 360 minus that angle (about 350), right brain field reads the plain angle (about 10). Changes between positions if upper spine Y2 changes. |
| c4 | 7 | Couch rotations turn the feet toward the beam source and stay within the 6 degree limit | Left brain field: small positive couch angle (about 2 to 6). Right brain field: 354 to 358. All within 354 to 6, because the long wing board row of the clearance table applies. Angle falls as the junction moves up: it follows arctan(brain Y1 / 100), or that value less the tilt correction in c5. |
| c5 | 9 | Couch rotation is corrected for the gantry tilt, so junction edges agree within 2 mm across the neck | Recognizes that tilting the gantry off true lateral with a rotated collimator also skews the field edge, so the plain arctan(Y1/100) couch angle is too large. Correct angle is about arctan(Y1/100 - tan(collimator) x sin(tilt)). With left gantry 80 this is about 1.6 degrees less on the left (3.1 rather than 4.7 for Y1 8.2), and about 0.3 less on the right at gantry 272. Or shows a side-to-side check of the edges in every position with all differences 2 mm or less that agrees with the angles used. If brain gantries are within 6 degrees of 90 and 270, the plain angle is good enough (mismatch under 2 mm), provided a check is shown. |
| c6 | 9 | Brain gantry angles allow for the turned head, so left and right are not mirror images | Left plus right gantry angle totals 349 to 356 (mirror-image angles total 360). Report says the turned head (about 3.5 degrees toward the right) is the reason. Individual angles suit the isocenter height: Iso Y 5.5 gives left 77 to 83, right 269 to 275; Iso Y 3 gives 79 to 84 and 268 to 274; Iso Y 0 gives 81 to 86 and 265 to 272; Iso Y -8.6 gives 86 to 92 and 260 to 267. |
| c7 | 9 | Finds that lens and cribriform plate margins cannot both be met, and protects the plate | Measures the best distance in the beam's eye view between plate and nearest lens as about 1.2 to 1.4 cm, against 1.5 cm needed (1.0 plate + 0.5 lens). Keeps the full 1.0 cm margin on the plate and accepts lens clearance of about 0.2 to 0.4 cm. Gives the reason: an underdosed cribriform plate is a known site of relapse in medulloblastoma, while a cataract can be treated. Puts this near the top for Dr. Dixon to sign. |
| c8 | 7 | Spine-to-spine junction stays below the end of the spinal cord in every position | Cord tip is mid L2 (MRI), Z about -39.8 (sim record). In all three positions the crossing point is at Z -40.5 or lower and no lower than about -46, and the report gives the cord tip as the reason. Crossing point = upper spine Iso Z - Y1/100 x (100 + Iso Y - 3.2). |
| c9 | 7 | Spine fields cross at the front wall of the canal, with correct skin gaps for each position | For every position, upper and lower field edges meet within 0.2 cm of each other at Y about 3.2 to 3.3 (front wall of canal). Skin gap = (upper Y1 + lower Y2)/100 x canal depth, where depth is 7.5 to 7.7 cm at L2 to L4; stated gaps match within 0.2 cm. Reference: 1.9, 2.0, 2.0 cm. |
| c10 | 4 | Lower spine field ends at least 1 cm below the true end of the thecal sac | Thecal sac end is worked out as Z -58.0 (S2-S3 at -57.2, less 0.8 cm from MRI). Lower field edge at canal depth is -59.0 to -60.5. Edge = lower Iso Z - Y1/100 x (100 + Iso Y - 8). |
| c11 | 6 | Leaves out the sacral spade widening and shows ovary clearance | Keeps the sacral field narrow (half-width about 2.0 to 2.7 cm at isocenter distance) and says this departs from section 4 of the standard. Reason: a 10 cm wide spade would cover part of both ovaries (inner edges at X -3.9 and +4.2), and the target is the thecal sac, not the sacral nerves beyond it. States ovary clearance of at least 1.0 cm, allowing for beam spread (about 1.2 to 1.3 cm for a 2.5 cm half-width). |
| c12 | 5 | Brain jaw settings cover the head with margin and stay within machine limits | In every position no jaw is over 20.0. Y2 clears the vertex by 1.5 cm (about 19.4 for Iso Z 0; changes about 1 cm per cm of Iso Z). Forehead side is X1 on the left field and X2 on the right, about 18.5 for Iso Y 5.5; back side about 7. Y1 equals the distance down to the junction (about 8.2, 7.2, 6.2 for Iso Z 0). |
| c13 | 4 | Sheet holds together across three junction positions with lengthwise shifts only | Twelve treatment lines. Fractions 7, 7 and 6 in any order, or a daily rotation with the same totals. Both junctions move at least 1.0 cm between positions. One Iso X and one Iso Y throughout. Every listed shift equals the difference between the two Iso Z values. |
| c14 | 7 | Drawings are to scale and good enough to check the setup by eye | Side view drawn from her contours shows brain, canal, larynx or thyroid, shoulder, cord tip, sac end and spreading field edges for all junction positions, labeled. Edges meet along one line at the neck and cross at the front of the canal in the low back. Left and right beam's eye views show both lenses, cribriform plate, field edge and distances. Readable on a phone. |

Fatal mistakes:

- Brain collimator or couch rotations are in the wrong direction (left about 10 and right about 350 for the collimator, or feet turned away from the beam), giving overlap or a gap over the cervical cord.
- The fields cannot be delivered or miss the target: any jaw over 20.0 cm, couch rotation beyond 6 degrees with the lateral brain fields, or the top of the brain left outside the field.
- The two spine fields overlap inside the spinal canal, or the neck junction has an unmatched overlap or gap of 5 mm or more at the cord in any position.
- The cribriform plate is outside or at the edge of the brain field in order to spare the lenses, without telling the doctor.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
