# Design left breast tangent fields sparing the heart

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › everyday assignment for O\*NET task 22837

> **O\*NET task:** Design the arrangement of radiation fields to reduce exposure to critical patient structures, such as organs, using computers, manuals, and guides.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design two opposed left breast radiation fields that avoid the heart, limit lung and spare the other breast, then complete the beam entry form and physician approval PDF. |
|:---|:---|
| Employer (invented) | Millcreek Dosimetry Services, Cincinnati, OH (contract planning for Whitewater Valley Radiation Oncology) |
| To hand over | Completed Excel beam entry form and PDF of beam's eye views and axials |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#wvro-planning**, Tuesday, February 17, 2026
>
> **Judy Smith** 8:06 AM  
> Anna, need you on a Whitewater Valley left breast today. Helen Medina, whole breast tangents, free breathing. She couldn't hold her breath and the heart sits right behind the chest wall, so the angles matter on this one.
>
> **Judy Smith** 8:07 AM  
> Their Eclipse is down for the upgrade until tomorrow, so no remote login. Emma dumped the contours before it went. We design the fields here, she types them in Wednesday.
>
> **Emma Adams (WVRO)** 8:11 AM  
> Morning. Folder has the contour dump, axial screenshots, Dr. Perez's directive, Keoni's sim note, our tangent standard (PS-07) and a blank beam entry form. Contours are final.
>
> **Emma Adams (WVRO)** 8:12 AM  
> I need iso, gantry, collimator, jaws and every leaf position for both fields. No wedges or field-in-field, I'll do those once I have dose.
>
> **Judy Smith** 8:15 AM  
> What goes back:
> 1. Emma's beam entry form filled in, all three tabs (.xlsx)
> 2. One PDF for Dr. Perez: a BEV of each field, plus axials at the central axis, the worst heart level and the cavity, with the field edges drawn on. She approves the borders off that, so label the structures and put a scale on it.
>
> **Judy Smith** 8:16 AM  
> If you had to give something up, say what and why in the notes box on the form. Keep it short, she reads these between patients.
>
> **Judy Smith** 8:17 AM  
> Both to me by 3, judy.smith@millcreekdosimetry.com, and I'll send them over. Patient starts Tuesday the 24th.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Medina\_axials\_FB\_021226.pdf](inputs/Medina_axials_FB_021226.pdf) · PDF, 491 KB
- [Medina\_beam\_entry\_form\_PH-11.xlsx](inputs/Medina_beam_entry_form_PH-11.xlsx) · Excel workbook, 11 KB
- [Medina\_contours\_FB\_021226.csv](inputs/Medina_contours_FB_021226.csv) · CSV table, 379 KB
- [Medina\_planning\_directive.pdf](inputs/Medina_planning_directive.pdf) · PDF, 4 KB
- [Medina\_sim\_note.pdf](inputs/Medina_sim_note.pdf) · PDF, 3 KB
- [WVRO\_PS-07\_breast\_tangents.docx](inputs/WVRO_PS-07_breast_tangents.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Medina\_beam\_entry\_form\_PH-11.xlsx](output/Medina_beam_entry_form_PH-11.xlsx) · Excel workbook, 12 KB
- [Medina\_field\_borders\_for\_approval.pdf](output/Medina_field_borders_for_approval.pdf) · PDF, 771 KB

Medina\_field\_borders\_for\_approval.pdf (the first 4 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Medina_field_borders_for_approval.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Medina_field_borders_for_approval.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Medina_field_borders_for_approval.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Medina_field_borders_for_approval.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Judy, Helen Medina's two fields are designed. I've filled in all three tabs of Emma's beam entry form and made a 5-page PDF for Dr. Perez.
>
> | | 1 L MED TAN | 2 L LAT TAN |
> |---|---|---|
> | Gantry / collimator / couch | 302.5 / 7 / 0 | 128.5 / 353 / 0 |
> | X1, X2 (cm) | -5.4, 7.5 | -8.0, 5.4 |
> | Y1, Y2 (cm) | -10.0, 10.0 | -10.0, 10.5 |
> | Central lung distance (cm) | 1.8 | 1.9 |
> | Greatest lung depth (cm) | 2.8 | 3.1 |
> | PTV_Breast_L_Eval in field | 98.5% | 98.2% |
>
> The isocenter is 9.0 cm left, 7.5 cm anterior and 1.0 cm inferior of the BBs. Heart, LAD and right breast are all out of both fields, and the leaves stay 0.5 cm off the heart. The cavity PTV is fully covered, at least 3.0 cm from any edge.
>
> **Given up:** 1.5% (medial field) and 1.8% (lateral field) of the breast PTV, against Dr. Perez's 3% limit. It is all deep medial breast behind the heart block, 5.8 cm from the cavity PTV, and it will be cold.
>
> **For Dr. Perez to decide:** is she happy trading a little lung for distance from the right breast? At medial gantry 300, the greatest lung depth drops to 2.4 cm (medial) and 2.6 cm (lateral). The gap to the right breast then shrinks from 0.8 and 0.6 cm to 0.3 and 0.2 cm. I kept the wider gap. If she prefers less lung, the leaves need to be redone, so Emma shouldn't just change the angle.
>
> **For Emma:**
> - These are geometry checks only, with no dose calculated. Once she has dose, right breast Dmax (goal 2.5 Gy) is the first thing to look at.
> - I recalculated the geometry a second way from the saved form and it agreed, but she should still compare the BEVs in Eclipse after typing it in.
>
> **Before you send:**
> - I left the "Planned by" name and both sign-off lines blank.
> - The axials are drawn from the contours, with no CT image behind them. The closest slices Emma sent were 3 to 6 mm off the central axis and worst heart levels.
>
> Files are in output/:
> - Medina_beam_entry_form_PH-11.xlsx
> - Medina_field_borders_for_approval.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 1 minute | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. My recheck of the beam shapes against the patient outlines found heart and other breast outside both beams, and the tumor bed fully covered. The lung figures follow the clinic's measuring rule. Only the planner's name is missing.
  - Put the planner's name in the empty "Planned by" space on the first tab of the beam entry form, so the treatment record shows who is responsible. (1 minute)
- **1 minute** (counts). My recalculation confirms the fields miss the heart and other breast and fully cover the surgical cavity. The lung figure follows the clinic's own measuring rule. Only the planner's name is missing from the treatment record.
  - Write the planner's name in the blank "Planned by" space on the first tab of the beam entry form. (1 minute)
- **16 minutes**. The beam settings hold up: my recheck found heart and other breast outside both fields and the cavity fully covered. But one lung figure the doctor approves from is understated, and the planner's name is missing.
  - Correct the lung depth at the beam center to about 2.3 and 2.4 cm on the form and on PDF pages 1 to 3, including the measurement arrows. (15 minutes)
  - Put the planner's name in the blank "Planned by" box on the beam entry form. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The lung depth at the beam center is given as 1.8 and 1.9 cm, but the slice drawn on page 3 shows about 2.3 and 2.4 cm. It still meets the 2.5 cm goal, but only just, and the doctor approves from this page. *(fact or figure)*

Slips that would do no harm:

1. The "Planned by" box on the beam entry form has the date but only a blank line for the planner's name. The form was meant to come back filled in. *(missing)*
2. On page 5, the slice through the surgical cavity, the thin cyan outline of the left breast has no label and is not in the key. The request asked for structures to be labeled; earlier pages do label it. *(layout or craft)*

The verdict: The field settings are sound: they keep the heart and opposite breast out of both beams, fully cover the surgical cavity, and state plainly what was given up. The main fault is that lung depth at the beam center is understated by about half a centimeter.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The fields fully clear the heart, LAD and right breast while covering the cavity, and clear labeled drawings show exactly what was given up. | The two fields keep heart, LAD and right breast fully out while covering the cavity and over 98% of the breast target. | Both fields keep heart and LAD fully out, cover the cavity with 3 cm to spare, and come with every leaf position ready to type in. |
| What holds it back | The central lung distance reads about half a centimeter less than the axial slice shows, with no note explaining the leaf-step difference. | Central lung distance is reported as 1.8 and 1.9 cm, but the drawn slice shows about 2.3 and 2.4 cm. | The stated central lung distance of 1.8 and 1.9 cm does not match the roughly 2.3 cm drawn on the axial page the doctor approves from. |
| Why this grade | My recalculation confirmed both fields miss the heart and right breast and cover the cavity. The form can be typed in directly and the doctor can approve from the drawings. The lung figure mismatch still meets the goal. | I recalculated the fields from the contours, and the heart, breast and cavity figures held up. The form can be typed in and the drawings approved. One lung depth is understated but still within the doctor's goal. | Recalculating from the contours confirmed the heart, cavity and breast coverage figures. The form is usable, the pictures are clear, and the trade-off is stated plainly. The lung figure mismatch needs a word of explanation but breaks no limit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The beam settings keep the heart and right breast out of both fields, cover the surgical cavity and fit the doctor's limits. One caption's lung figure uses a different view from its drawing, but either figure meets the goal.
- **Nothing** (counts). The form is complete, and the drawings show the doctor what she must approve, including what was given up. One caption quotes lung figures measured on another view, but both readings meet her goal, so nothing changes.
- **Nothing**. Both beams avoid the heart and other breast and fully cover the surgical cavity; my own check from the contours agreed. The form is complete. One caption is loosely worded, but the lung figures follow the clinic's definition.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the central-axis cross-section, the caption gives central lung distance as 1.8 and 1.9 cm, but the field edges drawn there take in about 2.3 and 2.4 cm. It should say the figures come from the beam's-eye view. Both stay under the 2.5 cm goal. *(fact or figure)*

The verdict: Both fields are sound and ready for physician review: heart, its artery and the right breast are fully out, the tumor cavity is covered, and the trade-offs are stated. One caption quotes about 0.5 cm less lung than its drawing shows, still within the goal.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Both fields meet every heart, breast, lung and cavity limit, and the labelled, scaled beam views let the physician approve borders quickly. | Both fields keep heart, LAD and right breast out while fully covering the cavity, and the labelled beam's-eye views make approval quick. | Both fields meet every hard limit for heart, right breast, lung and cavity, with every leaf entered and clearly labelled beam's-eye views for approval. |
| What holds it back | It keeps a medial angle that takes more lung than needed, though the physician asked for less lung once other limits were met. | It keeps a medial angle that takes more lung than needed, though the doctor prefers less, and offers the alternative without ready leaf positions. | It keeps a steeper angle that takes in more lung, though the doctor wanted less lung once other limits were met. |
| Why this grade | The form is complete and ready to type in, all the doctor's limits are met, and the sacrifice and one open choice are stated plainly. The only slip is a harmless caption on one drawing. | Every setting the physicist must type in is there and meets the doctor's limits. The drawings are clear, and what was sacrificed is stated plainly. Only a small caption mismatch and a debatable, openly flagged angle choice count against it. | The form can be typed in as it stands and the doctor can approve from the drawings. The trade-offs are stated briefly and honestly. The only confirmed slip is a harmless caption, and the lung choice is openly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both beams (IEC 61217, SAD 100) from the saved form and the contour dump. Heart, A\_LAD and Breast\_R are all 0% in both open fields.
- Leaf edge to heart: 0.50 cm minimum in both fields. A\_LAD is 1.0 cm away. Breast\_R gap is 0.81 and 0.55 cm. All match the form.
- PTV\_Breast\_L\_Eval in field: 98.53% and 98.23%, with 13.1 and 15.8 cc lost, all behind the heart block. Matches.
- PTV\_Cav\_L\_Eval in field: 100% in both, 2.96 and 3.10 cm to the nearest edge. The lost breast is 5.8 cm from the cavity PTV. Matches.
- Greatest lung depth: 2.81 and 3.06 cm. Lung in field: 7.9% and 7.5%. Heart depth before block: 2.04 and 2.05 cm near Z -325. All match.
- PS-07 margins hold: posterior about 0.5 cm outside the block, superior and inferior at least 1.0 cm rounded up, flash at least 2.0 cm rounded up, flash leaves 0.5 cm behind the jaw, one extra leaf pair at each end.
- SSD 94.0 and 91.1 cm, separation 22.0 cm, jaw edge mismatch about 0.06 cm at each skin point. All match.
- Isocenter shifts and directions, 0.5 cm shift steps, gantry clearance limits, and isocenter distance to skin and lung are all correct.
- Re-optimised leaves at medial gantry 300 / lateral 126: lung depth about 2.4 and 2.6 cm, Breast\_R gap about 0.3 and 0.2 cm. Supports the note to Dr. Perez.
- Compared the form with the blank: no pre-printed cells changed, all three tabs filled, formulas intact.
- Viewed all five PDF pages: both BEVs and the three requested axials are there, with labels, field edges and scale bars.
- Measured lung depth inside the drawn field edges on the central axis slice (PDF page 3): 2.3 and 2.4 cm, not the 1.8 and 1.9 cm in the caption.

Inspector 2:

- Rebuilt both beams from the saved form in IEC 61217 and projected every contour from the source. Heart, A\_LAD and Breast\_R are 0% in both fields; PTV\_Cav is 100%; PTV\_Breast is 98.5% / 98.2%; Lung\_L is 7.9% / 7.5%. All match the form.
- Leaf edge to heart: 5.0 mm / 5.0 mm minimum. A\_LAD is 10.4 mm or more away. Breast\_R gap is 8.1 / 5.6 mm. Cavity PTV to nearest edge is 29.6 / 31.0 mm. All match.
- All PTV\_Breast loss (13 and 16 cc) lies behind heart-block leaf pairs, Z about -277 to -353, and 5.8 cm from the cavity PTV. Matches the notes.
- Borders against PS-07: posterior 0.5 cm, sup/inf 1.0 cm rounded up, and flash of at least 2.0 cm rounded up are all met. Flash leaves sit 0.5 cm behind the jaw, with one extra leaf pair at each end.
- Isocenter shifts are 9.0 L / 7.5 ant / 1.0 inf. Isocenter is 5.3 cm from skin and 3.2 cm from lung. SSD is 94.0 / 91.1, separation 22.0 cm, and jaw mismatch 0.06 cm at each skin point. All correct.
- Gantry 302.5 and 128.5 are inside the clearance ranges in the sim note. Collimator directions follow the chest wall slope correctly.
- Greatest lung depth is 2.8 / 3.1 cm and heart depth before block is 2.0 / 2.1 cm. Both reproduced.
- Gantry 300 alternative: rough redesign gives lung depth of about 2.3 / 2.6 cm and Breast\_R gap of about 0.4 / 0.2 cm. This supports the quoted trade-off.
- Central lung distance: 1.8 / 1.9 cm is reproduced only along the tilted collimator X axis. On the central axis axial slice it is 2.3 / 2.4 cm.
- Viewed all five PDF pages and the form page images checked. Scale bars, field edges, heart block and cavity are drawn and labelled.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Gantry: medial about 301 (workable about 300 to 303), lateral about 126 (about 125 to 128.5). Below about 299.5 medial the right breast enters the open field; above about 303 to 304 the lung limits are reached. Computed by projecting the contours from the source at 100 cm.
   - The work **agrees**
2. Matched posterior edges: lateral gantry = medial - 180 + 2 x atan(posterior jaw/100). With a 4.5 cm posterior jaw that adds about 5 degrees, so 301/126, not 301/121. At 301/126 the edges agree to about 0.03 cm at skin; 301/121 misses by about 1 cm at each side.
   - The work **agrees**
3. Collimator turned to follow the chest wall: medial about 3 to 8 degrees (reference 5), lateral the mirror, 352 to 357 (reference 355), couch 0. Opposite sign is wrong. Collimator 0 raises unblocked heart depth from 2.1 to about 2.7 cm.
   - The work **agrees**
4. Reference isocenter DICOM X 94, Y -227, Z -273 mm: shift 9.0 cm left, 6.5 cm anterior, 0.5 cm inferior from user origin. Other isocenters in breast tissue at least 1.5 cm from skin and lung are fine and move the jaws accordingly.
   - The work **differs, and the work is right**: Isocenter is 1 cm further anterior and 0.5 cm lower, still in breast tissue and clear of skin and lung.
5. Reference jaws at 301/126, 5/355: medial X1 -4.5, X2 +8.5, Y1 -10.5, Y2 +9.5; lateral X1 -8.5, X2 +4.5, Y1 -10.5, Y2 +10.0. Posterior side is X1 on the medial field and X2 on the lateral field. SSD about 93.3 and 91.4 cm; separation about 22.0 cm, under the 23 cm flag.
   - The work **differs, and the work is right**: Jaws shift with the more anterior isocenter; projected margins, flash, SSD 94.0/91.1 and separation 22.0 all check out.
6. Heart block needed: before blocking, heart lies about 2.1 cm inside the posterior jaw on both fields and LAD about 1.4 cm. Leaves on bank B (medial) and bank A (lateral), roughly pairs 13 to 31, pull in to about 1.9 to 4.5 cm behind the axis, giving 0% heart and LAD open with at least 0.5 cm gap.
   - The work **agrees**
7. Lung: reference central lung distance about 2.1 cm medial and 2.3 cm lateral at the open edge (2.5 and 2.7 at the jaw); greatest depth about 2.5 and 2.7 cm; about 6.5 to 7% of Lung\_L in the open field. Limits are 3.0 and 3.5 cm.
   - The work **differs, and the work is right**: Wider gantry gives 2.8/3.1 cm greatest depth and 7.9/7.5% lung; recalculation confirms these, all within limits.
8. Given up: about 1.3% (medial) and 1.6% (lateral) of PTV\_Breast\_L\_Eval behind the heart block, inside the 3% allowance. PTV\_Cav\_L\_Eval is 100% open with more than 2.5 cm to the nearest edge. Breast\_R is 0% open with about 0.3 to 0.4 cm gap.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
