# Prepare a hillside lot slope analysis map

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › everyday assignment for O\*NET task 20492

> **O\*NET task:** Analyze survey reports, maps, drawings, blueprints, aerial photography, or other topographical or geologic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a topographic survey of a vacant Los Angeles hillside lot into a color-banded slope map with band areas and the maximum floor area allowed. |
|:---|:---|
| Employer (invented) | Tilden Crest Design-Build, Inc., Los Angeles, CA |
| To hand over | 24x36 slope analysis map sheet (PDF) and its CAD file (DXF) |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Sullivan  
> **To:** Austin Payne  
> **Date:** Tuesday, September 15, 2026, 10:52 AM  
> **Subject:** Larkmont slope map, need it for Thursday's package
>
> Austin,
>
> Between meetings so this is quick. I need the slope analysis map for 3218 Larkmont (job 26-041). It goes in with the planning submittal Thursday and I want to look at it and stamp it before then.
>
> Hassan's final topo is in the folder: CAD, plot, point file and his cover email. Christopher's zoning summary has the FARs. Do it per our checklist (TC-CD-07), on our 24x36 title block, sheet SA-1. Slope bands colored over the topo, the band table with areas and RFA, all the notes. Put yourself as drawn by, and leave my stamp and signature blank.
>
> Please send me:
>
> - 26-041_SA-1.pdf, the full size sheet, ready to stamp
> - 26-041_SA-1.dxf, the CAD behind it. Yuki will xref this under her site plan, so keep it on Hassan's coordinates.
>
> Also, Yuki is carrying 4,650 sq ft in Scheme B and Juan Peterson has already seen it. When you send the files, tell me in a line or two what the max RFA comes out to and whether she fits, and by how much. If she's over I need to call her before she draws any more.
>
> Existing ground only, we're not showing any grading yet.
>
> Thanks, running to the next one
>
> Jeanette

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-31\_survey-transmittal.eml](inputs/2026-08-31_survey-transmittal.eml) · email, 1 KB
- [26-041\_zoning-summary.docx](inputs/26-041_zoning-summary.docx) · Word document, 37 KB
- [26-118\_points\_PNEZD.csv](inputs/26-118_points_PNEZD.csv) · CSV table, 11 KB
- [26-118\_topo\_3218-Larkmont.dxf](inputs/26-118_topo_3218-Larkmont.dxf) · CAD drawing (DXF), 258 KB
- [26-118\_topo\_3218-Larkmont.pdf](inputs/26-118_topo_3218-Larkmont.pdf) · PDF, 80 KB
- [TC-CD-07\_slope-analysis-checklist.pdf](inputs/TC-CD-07_slope-analysis-checklist.pdf) · PDF, 59 KB
- [TC-TB-D\_titleblock\_24x36.dxf](inputs/TC-TB-D_titleblock_24x36.dxf) · CAD drawing (DXF), 58 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-041\_SA-1.dxf](output/26-041_SA-1.dxf) · CAD drawing (DXF), 652 KB
- [26-041\_SA-1.pdf](output/26-041_SA-1.pdf) · PDF, 938 KB

26-041\_SA-1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-041_SA-1.dxf, page 1" width="300"></a>

26-041\_SA-1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-041_SA-1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Jeanette,
>
> **Scheme B doesn't fit, so please call Yuki before she draws any more.** Max RFA comes out to 4,372 sq ft. She's carrying 4,650, so she's **278 sq ft over** (about 6%). Her 4,650 is already after the garage exemption, so there's no relief left there. The slope band total governs, because the 18% guaranteed minimum is only 3,097. Christopher's summary says we aren't asking for the RFA bonus, so I left it out.
>
> SA-1 is ready for your review, as the full-size PDF at 1" = 10' and the DXF on Hassan's coordinates. Your stamp, signature, license number and date lines are blank.
>
> | Band (%) | Area (sq ft) | FAR | RFA (sq ft) |
> |---|---|---|---|
> | 0 to 14.99 | 4,760 | 0.35 | 1,666 |
> | 15 to 29.99 | 2,885 | 0.30 | 866 |
> | 30 to 44.99 | 3,699 | 0.25 | 925 |
> | 45 to 59.99 | 2,265 | 0.20 | 453 |
> | 60 to 99.99 | 3,084 | 0.15 | 462 |
> | 100 and over | 513 | 0.00 | 0 |
> | **Total** | **17,206** | | **4,372** |
>
> Before you stamp:
> - **Software:** I ran the surface and slopes in Python, not Civil 3D, and the method note on the sheet says so. You're certifying the calculation, so make sure you're comfortable with that. The surface matches Hassan's contours on the lot to within 0.01 ft. A separate grid check came out slightly lower (4,330 to 4,366), so she's over either way.
> - **Lot area:** I used Hassan's surveyed 17,206 sq ft, not the City parcel report's 17,190.
> - **Rear neighbor:** Hassan's topo labels Lots 13 and 15 but not the lot behind us, so it's unlabeled on the sheet. The checklist asks for adjoining lots, so we need that number from the tract map or Hassan.
> - **Driveway:** Hassan's CAD had no driveway outline, so I drew the edges through his driveway shots.
> - **Title block:** "Checked: JS" is filled in per the checklist, and the sheet is dated 09-15-2026. Tell me if you want Thursday's date instead.
>
> For Yuki: each slope band is on its own layer. Hassan's shots and breaklines and my surface lines are in the file but frozen.
>
> Austin
>
> Files are in output/:
> - 26-041_SA-1.pdf
> - 26-041_SA-1.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My recalculation from the survey closely matches the areas and the 4,372 sq ft limit. The sheet is complete and ready to stamp. Contour gaps at labels are common drafting practice, and the CAD file sits on the surveyor's coordinates.
- **Nothing** (counts). The areas and the 4,372 sq ft limit hold up against the survey, and the sheet covers the office checklist. The drawing sits on the surveyor's coordinates. Small contour gaps at labels change no decision.
- **Nothing**. I recalculated the areas and the 4,372 sq ft limit from the survey and they match. The sheet covers the checklist and is ready to stamp. The contour gaps are small, mostly at labels, with positions and heights intact.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the CAD file, the surveyor's contour lines are cut into 118 pieces, with real gaps at labels, bearings and tree names. They should stay as the original 32 unbroken lines with the text masked, because the architect will see the gaps under her site plan. *(layout or craft)*

The verdict: The slope areas, the 4,372 sq ft maximum floor area and the required notes all check out against the survey, and the sheet is ready for stamping. The one flaw is that contour lines in the CAD file are broken at labels.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The slope areas and 4,372 sq ft maximum come from the surveyed ground, breaklines and wall, and they add up exactly to the surveyed lot. | The slope areas and 4,372 sq ft maximum are right, built from the proper ground shots and breaklines and tied exactly to the surveyed lot area. | The slope areas and the 4,372 sq ft floor-area limit are right, add up exactly, and match the coloured areas in the CAD file. |
| What holds it back | Contour lines in the CAD file are chopped into 118 pieces with real gaps, which will show under the architect's site plan. | The surveyor's contours are chopped into 118 pieces in the CAD file, leaving gaps the architect will see under her site plan. | The surveyor's contour lines are chopped into 118 pieces in the CAD file, so gaps will show under the architect's site plan. |
| Why this grade | The sheet is ready to stamp: correct floor-area limit, every checklist item present, clear colored map, and CAD on the surveyor's coordinates. The only confirmed flaw is cosmetic gaps in the CAD contour lines. | The sheet is ready to stamp: the floor-area limit checks out independently, every checklist item on the sheet is there, and the CAD file sits on survey coordinates. Only the broken contour lines need tidying. | The sheet follows the firm's checklist, its key numbers hold up when remeasured from the CAD file, and it is ready to stamp. The broken contour lines are a small drafting nuisance, not a reason to return it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The areas and the 4,372 sq ft limit held up when recalculated from the survey. The sheet and drawing file follow the checklist, except for the unnumbered lot behind, which is openly flagged and changes no result.
- **Nothing** (counts). My own recalculation from the survey gave nearly the same floor area limit, so the answer that Scheme B is too big holds. The sheet is complete and ready to stamp; the unlabeled rear lot is minor and openly flagged.
- **Nothing**. My independent recalculation gave almost the same floor area limit, 4,376 against 4,372 sq ft. The sheet is complete and the drawing sits on the surveyor's coordinates. The unlabeled rear lot is openly flagged and changes nothing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The slope map is sound and follows the office checklist. Its 4,372 sq ft floor area limit holds up when recalculated, and it correctly warns that Scheme B is 278 sq ft over. The one gap, the unlabeled rear lot, is openly flagged.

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
| What it does best | The slope areas and floor area limit are right, match the CAD exactly, and the message says plainly that Scheme B is 278 sq ft over. | The band areas and 4,372 sq ft limit hold up, and the message says at once that Scheme B is 278 sq ft over. | The slope areas are right, tie exactly to the surveyed lot, and lead to a clear answer: Scheme B is 278 sq ft over. |
| What holds it back | The slopes were run in Python rather than standard civil software, so the stamping engineer has an unfamiliar method to get comfortable with. | The lot behind is left unlabeled, and the surface was computed in Python rather than standard civil software, so the engineer must get comfortable before stamping. | The rear adjoining lot is unlabeled, and the engineer must accept a Python calculation instead of the usual civil design software. |
| Why this grade | The sheet follows the office checklist, its numbers hold up, and the CAD file sits on the survey coordinates. The message answers the urgent question first and flags what to check before stamping. Few would hand in better. | The sheet is essentially ready to stamp, the numbers match the CAD file, and the drawing sits on the surveyor's coordinates. The message answers the key question first and openly lists the few things to check. | The sheet follows the office checklist almost completely, its areas match the CAD file, and the message tells the boss at once to call the architect. The few open items are flagged honestly before stamping. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the constrained TIN independently from the 254 ground shots and 17 breaklines. All 748 edges match the submission's frozen TIN layer and no breakline segment is missing.
- Recalculated the band areas clipped to the lot: 4,759.8 / 2,885.2 / 3,699.5 / 2,264.8 / 3,083.7 / 512.7, total 17,205.9 sq ft. This agrees with the table.
- Recalculated maximum RFA: 4,371.9 sq ft, shown as 4,372. The 18% minimum is 3,097, so the slope bands govern. Scheme B at 4,650 is 278 over, about 6%. All match the sheet and message.
- Checked FARs, guaranteed minimum, zone, APN, legal description, owner and lot area against the zoning summary and survey: all correct. The surveyed area of 17,206 was used, not the City's 17,190.
- Compared the DXF hatch areas by layer (C-SLPE-BND1 to BND6) with my own band polygons: they match to within 0.03 sq ft.
- Compared the DXF model space with the survey: lot line, wall, slab, easement, curb, centerline and adjacent buildings are identical, on State Plane coordinates. Contours lie exactly on the surveyor's, with gaps at labels.
- Tested the contour-to-TIN claim: the largest difference on the lot is far below 0.01 ft, so the claim is true.
- Ran my own grid check at 1, 2, 3 and 5 ft spacing: RFA came out about 4,323 to 4,351. That supports the message's statement that a grid runs slightly lower and Scheme B is still over.
- Measured the PDF: the sheet is 24x36, the property lines plot at 14.974 in and 14.639 in, so 1" = 10' is true and the scale bar is right.
- Checked bearings, distances, curve data, monuments, datums, benchmark, and field and survey dates against the survey: all correct.
- Checked the driveway edges: they run through the surveyor's DWY shots, as the message says.
- Compared the title block with TC-TB-D: the template is intact, the fields are filled per the checklist, and the stamp, signature, license and date lines are blank.
- Viewed the sheet at high zoom: text, labels, legend colors and the certification wording are readable and correct.
- Went through checklist TC-CD-07: every item is present except the rear lot number. It is not in the supplied files, and the message says so openly.
- Rounding: band 5 RFA is 462.6 and shown as 462. The sheet's note explains that the columns are adjusted to add to the totals, so I did not count it as an error.

Inspector 2:

- Rebuilt the TIN from Hassan's 254 ground shots and 17 breaklines. My RFA is 4,372 to 4,376 sq ft depending on how the breaklines are enforced, which agrees with the 4,372 submitted.
- Re-measured the TIN in the submitted DXF (748 edges, 495 triangles). Every breakline segment is a triangle edge. Clipped to the lot, the bands are 4,759.8 / 2,885.2 / 3,699.5 / 2,264.9 / 3,083.7 / 512.8, total 17,205.9 sq ft, and RFA is 4,371.9.
- Measured the slope hatches on layers C-SLPE-BND1 to BND6. Each area matches the table and the TIN to within 1 sq ft.
- Checked FARs, the 18% guaranteed minimum (3,097) and which limit governs against the zoning summary. All are correct.
- Checked the Scheme B answer: 4,650 - 4,372 = 278 sq ft over, about 6%. Correct.
- Checked table rounding. 3,699 and 462 are each adjusted by under 1 sq ft so the columns add up, and the sheet states this under the table.
- Tested the claim that the surface matches the surveyor's contours within 0.01 ft. At 6,536 points on the lot the largest difference was about 0.00001 ft, so it is true.
- Repeated the separate grid check at several spacings. I got about 4,327 to 4,366, which supports the stated 4,330 to 4,366.
- Compared boundary geometry, bearings, distances, curve data and lot area with the survey. All match.
- Compared easement, wall, slab, trees, adjacent buildings, curb and centerline with Hassan's CAD. They are identical. The contours are his, broken only at labels.
- Checked the driveway outline. It runs through the DWY shots, and the message says it was drawn that way.
- Checked the DXF: units are feet, model space is on survey coordinates, the viewport is 1 in = 10 ft, the required layers are present, the frozen layers are as described, and the file audit is clean.
- Checked title block, property data, survey source, datum, certification wording and blank signature lines against the checklist and inputs. All are correct.
- Viewed the full sheet and enlarged areas of it. The text is readable, the legend colors match the plan, and the stamp space is clear.
- Checked adjoining lot labels. Lots 13 and 15 are shown. The rear lot number is not in any input, and the message says so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Surveyed lot area = 17,206 sq ft (0.395 AC), from the closed boundary including the front curve (R=250.00', L=112.96'). It matches survey note 6. The 17,190 sq ft City figure is not used. Band areas must total 17,206.
   - The work **agrees**
2. Band areas from a constrained TIN of the V-NODE-GRND shots and V-TOPO-BRKL breaklines, clipped to the lot: 0-14.99% = 4,760 sq ft (27.7%); 15-29.99% = 2,885 (16.8%); 30-44.99% = 3,700 (21.5%); 45-59.99% = 2,265 (13.2%); 60-99.99% = 3,084 (17.9%); 100%+ = 513 (3.0%). Other sound triangulations move single bands by up to about 150 sq ft.
   - The work **agrees**
3. RFA by band (area x RE15 FAR): 1,666 + 866 + 925 + 453 + 463 + 0 = about 4,372 sq ft maximum RFA. Sound alternative triangulations gave 4,372 and 4,376, and fine grids about 4,330 to 4,360, so roughly 4,330 to 4,410 is acceptable.
   - The work **agrees**
4. Guaranteed minimum RFA = 18% x 17,206 = 3,097 sq ft. It is less than the slope band total, so the slope band method governs.
   - The work **agrees**
5. Scheme B at 4,650 sq ft does not fit. It is over by about 278 sq ft (roughly 240 to 320 depending on triangulation), about 6%.
   - The work **agrees**
6. Ground at 100% or steeper lies mainly in the cut slope above the street at the west half of the frontage, plus a thin strip at the CMU wall. The flattest ground is the old pad, with the mid-slope bench also in the low bands.
   - The work **agrees**
7. Surface uses ground shots only. The 26 shots on V-NODE-MISC (wall caps, sewer invert, eaves, low wire, hydrant top, monuments, control) are left out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
