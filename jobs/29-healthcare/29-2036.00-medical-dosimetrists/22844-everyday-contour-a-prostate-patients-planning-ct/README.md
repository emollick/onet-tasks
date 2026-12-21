# Contour a prostate patient's planning CT

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › everyday assignment for O\*NET task 22844

> **O\*NET task:** Identify and outline bodily structures, using imaging procedures, such as x-ray, magnetic resonance imaging, computed tomography, or positron emission tomography.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Outline the normal organs on a prostate patient's planning CT, build the target volumes from the physician's contours, and prepare a contour review PDF. |
|:---|:---|
| Employer (invented) | Thornapple Urology Associates, Radiation Center, Grand Rapids, MI |
| To hand over | DICOM RT structure set and contour review PDF |
| Time a person needs from scratch | **3 hours** (three estimates: 2.75, 3, 3) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#dosimetry** · Thornapple Urology Associates, Radiation Center · Tuesday, June 9, 2026
>
> **Deborah Tanaka, MD** 3:42 PM  
> hey! got one for you. Joseph Kennedy, TUA-208841, intact prostate with gel, 60 in 20. Emma simmed him this morning and the scan looks good. I drew the prostate and SVs already, they're in the PHYS structure set. can you do all the normals and build the targets?
>
> **Deborah Tanaka, MD** 3:44 PM  
> CTV_6000 = my prostate plus my SVs, but only take the SVs up to 1 cm above my top prostate slice. then PTV_6000 with the usual margins for 20 fractions. please leave my two contours how they are
>
> **Timothy Lawson** 3:47 PM  
> heads up, the atlas server is still down so it's all by hand this week, sorry. limits, names and colors are in the contouring guide (rev 7). everything goes in one RT structure set on this CT, Deb's two included
>
> **Deborah Tanaka, MD** 3:51 PM  
> also I'm in the Holland office all day tomorrow with no planning system. could you make me the review PDF too, so I can flip through it between patients? every other axial slice is plenty, from the bottom of the rectum to the top of it. sag and coronal and the volume table like usual
>
> **Deborah Tanaka, MD** 3:52 PM  
> if I have both by noon tomorrow I'll look tomorrow night and you can start planning Thursday
>
> **Timothy Lawson** 3:54 PM  
> so that's RS_TUA-208841_ALL.dcm and RS_TUA-208841_review.pdf. drop them in his folder and ping us here. thx!
>
> *Files in his folder:*
> - CT_TUA-208841_2026-06-09.zip (planning CT, DICOM)
> - RS_TUA-208841_PHYS.dcm (Dr. Tanaka's contours)
> - CT_Sim_Record_TUA-208841.pdf
> - RC-CG-04_Contouring_Guide_Male_Pelvis_r7.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CT\_Sim\_Record\_TUA-208841.pdf](inputs/CT_Sim_Record_TUA-208841.pdf) · PDF, 4 KB
- [CT\_TUA-208841\_2026-06-09.zip](inputs/CT_TUA-208841_2026-06-09.zip) · ZIP archive, 2.7 MB
- [RC-CG-04\_Contouring\_Guide\_Male\_Pelvis\_r7.pdf](inputs/RC-CG-04_Contouring_Guide_Male_Pelvis_r7.pdf) · PDF, 6 KB
- [RS\_TUA-208841\_PHYS.dcm](inputs/RS_TUA-208841_PHYS.dcm) · DCM file, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RS\_TUA-208841\_ALL.dcm](output/RS_TUA-208841_ALL.dcm) · DCM file, 736 KB
- [RS\_TUA-208841\_review.pdf](output/RS_TUA-208841_review.pdf) · PDF, 5.5 MB

RS\_TUA-208841\_review.pdf (the first 4 of 18 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RS_TUA-208841_review.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RS_TUA-208841_review.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="RS_TUA-208841_review.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="RS_TUA-208841_review.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> @Deborah Tanaka @Timothy Lawson: Joseph Kennedy (TUA-208841) is ready for review. The structure set has all 12 structures, with Deb's prostate and SVs carried over point for point. It's labeled ALL and left UNAPPROVED.
>
> **Targets**
>
> | | Volume | Slices (z, mm) | How it was built |
> |---|---|---|---|
> | CTV_6000 | 54.2 cc | -25.0 to +32.5 | Prostate plus SVs, stopping 1 cm above your top prostate slice (+22.5) |
> | PTV_6000 | 101.6 cc | -30.0 to +37.5 | CTV plus 5 mm, 3 mm posterior, not cropped |
>
> The PTV doesn't touch the rectum on any slice. It overlaps the bladder by 1.9 cc.
>
> **Deb, please check these when you review:**
> 1. **Rectum top, +85.0:** on +87.5 it stretches forward into the sigmoid. Both slices are side by side on the last PDF page.
> 2. **Rectum and femur bottom, -55.0:** this is the first slice with clear tuberosity bone, on both sides. There is a faint density on the left at -57.5 that I read as partial volume. If you call it bone, all three structures go down one slice.
> 3. **SV tips, +35.0 to +42.5:** these are outside the CTV under your 1 cm rule.
> 4. **Bowel bag, +45.0 to +67.5:** it holds one loop, between the bladder and rectum. The other loops start at about +75, above the 3 cm limit.
> 5. **Gel bottom, -12.5:** this slice has only a thin, partial-volume crescent on the front of the rectum.
>
> **PDF:** 18 pages. The volume table is first, then the sagittal and coronal, then every other axial from -55.0 to +85.0. CTV_6000 is dashed so your outlines show underneath.
>
> **Tim:** I drew the normals with CT-threshold help and checked them against the scan. I read the DICOM file back and confirmed the slice references, names, colors and PTV margins. I couldn't test an import into the planning system, so please load it before Deb sits down tomorrow night. I also couldn't reach his folder or the channel from here, so both files still need to be dropped in and pinged.
>
> Files are in output/:
> - RS_TUA-208841_ALL.dcm
> - RS_TUA-208841_review.pdf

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

- **Nothing**. The outlines follow the anatomy on the scan, the doctor's own two are untouched, and the target margins measure correctly. The review PDF has everything she asked for and flags the judgment calls for her normal sign-off.
- **Nothing** (counts). Every organ and target asked for is drawn, follows the clinic's guide and fits the scan. The doctor's two outlines are unchanged, the margins are right, and the review PDF is complete and flags the judgement calls.
- **Nothing**. All twelve outlines are present, follow the anatomy and the clinic's guide, and the doctor's two are unchanged. The target margins check out, and the review PDF shows every slice she asked for, with judgment calls flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both requested files are complete and usable. The organ outlines follow the scan, the treatment targets use the right margins, the doctor's own outlines are untouched, and the review PDF matches the structure file and flags the judgment calls. No mistakes found.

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
| What it does best | Every contour follows the guide and the visible anatomy, the targets use the right margins, and the doctor's own outlines are untouched. | Targets match the doctor's instructions and the guide's margins exactly, her own contours are untouched, and the organ outlines follow the anatomy cleanly. | Every structure follows the clinic's guide, the doctor's contours are untouched, and the targets are built exactly to the stated cutoff and margins. |
| What holds it back | The bottom rectum and femur slice is a close call, with faint left-sided bone one slice lower, though this is openly flagged. | Femurs are shown only in the soft-tissue window, so bone edges are hard to check, and the lowest-bone call at -57.5 is left to her. | The rectum and femur bottom slice is debatable, because faint left-side bone shows one slice lower, though this is openly flagged for the doctor. |
| Why this grade | Both files are complete and ready to use. Names, colors, limits, margins and volumes check out against the scan. The review PDF is easy to flip through and points the doctor to the five judgment calls worth checking. | Both files are complete and ready to use. The treatment target recalculates exactly, no organs overlap wrongly, and a short list points the doctor to the few judgment calls. Most hand-drawn sets have more slips. | Both files are ready to use. Outlines match the scan, names, colors and margins follow the guide, and the review PDF is easy to flip through, with a short list of the judgment calls the doctor should check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The organ outlines match the scan, the doctor's own drawings are untouched, and the target margins are right. The only flaw is a tiny slit in the body outline, well below the treated area, which changes nothing.
- **Nothing** (counts). Every outline follows the clinic's guide, the doctor's own two are untouched, and the treatment margins check out. The tiny slit in the body outline lies well below the treated area and changes nothing.
- **Nothing**. All twelve outlines are present and follow the clinic's guide, the doctor's own two are untouched, and the target margins are right. The tiny slit in the body outline sits well below the treatment area and changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On three slices below the treatment area (z -72.5 to -67.5), the body outline cuts a thin slit through solid tissue between the thighs, leaving about 0.5 cc outside. The guide wants everything inside the skin filled. The effect on dose is negligible. *(layout or craft)*

The verdict: All 12 structures are present, correctly named and within the guide's limits. The doctor's contours are untouched, the target margins are right, and the review PDF is clear and complete. The only flaw is a harmless sliver of tissue left outside the body outline.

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
| What it does best | All twelve structures closely follow the anatomy and the guide's limits, and the targets are built with exactly the right margins. | All twelve structures follow the guide's limits, names, colors and margins, and the judgment calls are listed by slice for the physician. | All twelve structures follow the guide's limits, names, colors and margins, and the doctor's two contours are carried through exactly unchanged. |
| What holds it back | The body outline cuts a thin slit through tissue between the thighs on three low slices, and import into the planning system was not tested. | The body outline cuts a thin slit through solid tissue between the thighs on three slices well below the treatment area. | The body outline cuts a thin slit through tissue between the thighs on three low slices, and import into the planning system was untested. |
| Why this grade | The outlines match the scan and the clinic's rules, the doctor's own contours are untouched, and the review PDF is easy to flip through. It points her to the few real judgment calls. The only slip is harmless. | The targets and organs are drawn correctly, the doctor's own outlines are untouched, and the review PDF is easy to flip through. Doubtful slices are flagged honestly. The only slip is tiny and far from treatment. | The treatment targets and normal organs are drawn correctly and completely. The review PDF is easy to flip through and points the doctor to the few real judgment calls. The only flaw has negligible effect on dose. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- DICOM header: patient, study, series, frame of reference and all 85 CT image references match the planning CT. Every contour points to the right slice. Label is ALL, status UNAPPROVED.
- All 12 names, colors and interpreted types match guide rev 7. No skipped slices, stray islands or self-crossing contours.
- Prostate (20 contours) and SeminalVes (21 contours) are identical point for point to the PHYS file.
- CTV\_6000 rebuilt as prostate plus SVs through z +32.5 (top prostate slice +22.5 plus 10 mm): matches on every slice, 54.2 cc.
- PTV\_6000 rebuilt as a 3D expansion (5 mm, 3 mm posterior): agrees within 0.05 mm on every slice, 101.6 cc, z -30.0 to +37.5.
- All 12 volumes and slice limits recalculated: they match the PDF table and the message.
- Overlaps: PTV never touches the rectum (closest 2.3 mm). PTV and bladder overlap is about 1.9 cc, as stated. Spacer does not overlap prostate or rectum.
- Ischial tuberosities: both sides show clear bone at -55.0 (about 900 HU). At -57.5 only a faint left density (127 HU), and the work flags it.
- Rectum top: +85.0 measures about 29 x 34 mm, and at +87.5 it clearly stretches forward. The stop at +85.0 is reasonable and is flagged.
- Femurs checked at bone window: head, neck, trochanters and shaft are included and the acetabulum is kept out. Tops at +45.0 (L) and +42.5 (R) fit the scan.
- Bladder, bulb, spacer and bowel bag checked slice by slice against the CT: edges follow the anatomy. The bag stops at +67.5, 3 cm above the PTV.
- External follows the skin, includes the genitals, and leaves out the couch and BBs on the slices checked.
- PDF: all 18 pages viewed. Every other axial from -55.0 to +85.0, sagittal, coronal, color key and table are present, with MRN and scan date on each page. Outlines match the DICOM file.

Inspector 2:

- Deb's Prostate and SeminalVes compared point for point with the PHYS file: identical, 20 and 21 contours
- CTV\_6000 rebuilt as prostate plus SVs up to z +32.5 (1 cm above +22.5): no difference, 54.2 cc
- PTV\_6000 rebuilt as a 3D expansion (5 mm, 3 mm posterior): largest boundary difference 0.05 mm, 101.6 cc, z -30.0 to +37.5
- PTV does not touch the rectum (closest 2.3 mm in plane); bladder overlap is 1.95 cc, as the message says
- All 12 names, RGB colours, interpreted types, the ALL label, UNAPPROVED status and file name match guide rev 7
- Frame of reference, study and series UIDs and every contour's slice reference match the CT; no skipped slices or invalid loops
- All volumes and bottom and top slices in the PDF table recalculated from the DICOM: all agree
- Bladder, rectum, femurs, bulb, bowel bag and spacer overlaid on the CT: they follow the anatomy, with no forbidden overlaps and left/right correct
- Tuberosity bone: about 900 HU on both sides at -55.0; only a 127 HU partial-volume spot on the left at -57.5, which the message discloses
- Bowel bag starts at the first loop (+45.0) and stops 3 cm above the PTV top (+67.5): correct
- External checked on the lower slices and at the BBs: couch left out and genitals included; one thin slit of tissue left out at -72.5 to -67.5
- All 18 PDF pages viewed: every other axial from -55.0 to +85.0, sagittal, coronal, key, table, and MRN and scan date on each page; all readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The structure set holds 12 structures with guide names: External, Bladder, Rectum, Femur\_L, Femur\_R, PenileBulb, Bag\_Bowel, Spacer, Prostate, SeminalVes, CTV\_6000, PTV\_6000. Prostate (about 48 cc, z -25.0 to +22.5) and SeminalVes (about 8.4 cc, z +15.0 to +42.5) are carried over unchanged, and every contour references the supplied CT (85 slices, z -95.0 to +115.0).
   - The work **agrees**
2. CTV\_6000 is about 55 cc, z -25.0 to +32.5. The top prostate slice is +22.5, so the seminal vesicles are included through +32.5 and the slices from +35.0 to +42.5 are left out.
   - The work **agrees**
3. PTV\_6000 is about 101 cc (97 to 106 depending on the expansion method), z -30.0 to +37.5: a 3D expansion of 5 mm in every direction except 3 mm posterior, from the 60 Gy in 20 row of the guide.
   - The work **agrees**
4. Rectum is about 120 cc including gas (roughly 108 to 132). It starts at the lowest ischial tuberosity bone, z -55.0 (one slice either way is fine), and ends at the rectosigmoid turn, about z +82.5 (+77.5 to +87.5 acceptable).
   - The work **agrees**
5. Bladder with its wall is about 217 cc (roughly 200 to 232), z about +17.5 to +77.5. The lowest slices lie in front of the prostate.
   - The work **agrees**
6. Femur\_L is about 145 cc, z -55.0 to about +45.0, and Femur\_R about 140 cc, z -55.0 to about +42.5. Both are cut at the same bottom slice as the rectum and exclude the acetabulum. Patient left is +x, on the right side of a standard axial view.
   - The work **agrees**
7. Spacer (bright gel, about 120 HU) is about 15 cc, z about -12.5 to +22.5. PenileBulb is about 5.4 cc (4 to 7), z about -45.0 to -30.0.
   - The work **agrees**
8. Bag\_Bowel runs from the lowest bowel loop, behind the bladder at z +45.0, up to +67.5, which is 3 cm above the PTV top at +37.5. The loops alone are about 31 cc, so the bag with the fat between them is larger. External covers all 85 slices, about 13,250 cc, without couch, pad or BBs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
