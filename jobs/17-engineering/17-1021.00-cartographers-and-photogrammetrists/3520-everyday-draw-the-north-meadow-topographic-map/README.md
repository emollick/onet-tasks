# Draw the North Meadow topographic map

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › everyday assignment for O\*NET task 3520

> **O\*NET task:** Examine and analyze data from ground surveys, reports, aerial photographs, and satellite images to prepare topographic maps, aerial-photograph mosaics, and related charts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a ground survey, field report and aerial photo of a zoo meadow into a finished one-foot contour map sheet and matching CAD file. |
|:---|:---|
| Employer (invented) | Hutchinson Zoological Society, New York, NY |
| To hand over | 36 x 24 in. topographic map (PDF) and matching DXF |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Mapping & Survey desk  
> **From:** Denise Bowman, Site Planning, Hutchinson Zoological Society (dbowman@hutchinsonzoo.org)  
> **cc:** Mason Soto, Christine Walsh  
> **Date:** Tuesday, February 10, 2026  
> **Re:** North Meadow topo, project SP-26-014
>
> Hello all,
>
> Happy snow week. The North Meadow is finally moving! Christine starts laying out the new deer yard on Thursday the 19th and she has nothing to draw on, so we need the existing conditions topo map of the meadow, please.
>
> Emeka and Bobby finished the ground survey in January. Their point file, field report and code list are in the folder, along with last September's ortho. Emeka says to read his report before you build anything. A few things the crew skipped are to come off the photo, and he lists them.
>
> What I need:
>
> - One 36 x 24 sheet, PDF, 1" = 20', 1-foot contours. It goes up on the wall at the kickoff, so it has to read well printed. Line map only, no photo behind it.
> - The matching DXF at real coordinates, so Christine can drop it straight into her CAD file.
>
> Mason asks that it follow the MS-07 standard (also in the folder). The map number is MS-2026-03, and you can date it February 2026. He'll check it and initial it himself.
>
> What Christine cares about most is where the water goes. She wants to see the brook, the culvert, and that soggy spot west of the gravel path. She's also hoping to keep the big oaks, so please make sure the tree sizes are readable. Oh, and the old stone wall by the tool shed! She needs heights top and bottom.
>
> No need for a write-up. If something matters, put it in the notes on the sheet.
>
> I owe you all bagels.
>
> Thanks so much,  
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FR-26-003\_North\_Meadow\_Field\_Report.docx](inputs/FR-26-003_North_Meadow_Field_Report.docx) · Word document, 40 KB
- [Field\_Code\_List.xlsx](inputs/Field_Code_List.xlsx) · Excel workbook, 9 KB
- [MS-07\_Topographic\_Base\_Map\_Standard.pdf](inputs/MS-07_Topographic_Base_Map_Standard.pdf) · PDF, 8 KB
- [NorthMeadow\_PNEZD.csv](inputs/NorthMeadow_PNEZD.csv) · CSV table, 18 KB
- [NorthMeadow\_ortho\_2025-09-18.jgw](inputs/NorthMeadow_ortho_2025-09-18.jgw) · JGW file, 1 KB
- [NorthMeadow\_ortho\_2025-09-18.jpg](inputs/NorthMeadow_ortho_2025-09-18.jpg) · picture, 374 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-2026-03\_NorthMeadow\_Topo.dxf](output/MS-2026-03_NorthMeadow_Topo.dxf) · CAD drawing (DXF), 366 KB
- [MS-2026-03\_NorthMeadow\_Topo.pdf](output/MS-2026-03_NorthMeadow_Topo.pdf) · PDF, 159 KB

MS-2026-03\_NorthMeadow\_Topo.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MS-2026-03_NorthMeadow_Topo.dxf, page 1" width="420"></a>

MS-2026-03\_NorthMeadow\_Topo.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MS-2026-03_NorthMeadow_Topo.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Hello Denise,
>
> The North Meadow map is done: one 36 x 24 sheet as a PDF, and a matching DXF at true State Plane coordinates. Print the PDF at 100%, not "fit to page", or the 1" = 20' scale will be off.
>
> **For Christine**
> - **Brook and culvert:** The brook runs north to south and goes under the drive in a single 24-inch concrete pipe. The pipe is about 36 ft long and falls from 23.72 to 23.35.
> - **Soggy spot:** It is a true closed low. The bottom is at 33.5, and the crew found no drain or outlet. By the surface, it would fill to about 34.9 (roughly 1.3 ft deep) before spilling over the gravel path.
> - **Stone wall:** Heights top and bottom are labeled at both ends and three places between. The tallest exposed part is about 2.5 ft.
> - **Oaks:** All 27 trees outside the woods show trunk size and species. The largest oaks are a 36" white, a 30" white, a 26" red and a 24" red. Trees inside the woods were not surveyed.
> - **Dashed contours in the woods:** These are approximate because brush limited the shots there. Please don't grade from them without more survey.
> - **Before bringing in the DXF:** Set the drawing units to US survey feet. If they are international feet and CAD rescales the file, everything shifts about 2 ft.
>
> **For Mason**
> - **Accuracy:** The surface tests at 0.12 ft RMSE against the 14 check shots. MS-07 allows 0.33 ft.
> - **Field report corrections:** I lowered points 424–430 by 2.00 ft and dropped point 347, as Emeka directed. Both are in the sheet notes.
> - **Contours above the culvert:** Contours 24 to 26 close on themselves there. I left off the depression ticks because the pipe drains that ground, and a sheet note says so.
> - **From the photo:** The woods edge, foot trail and exposed rock are traced from the September ortho, not surveyed.
> - **DXF:** It holds the map only, without the border and notes, which MS-07 allows. I checked it with drawing software but not in AutoCAD, so please open it once before Christine relies on it.
> - **Title block:** "Checked by" is blank for your initials. I put "Site Planning, D. Bowman" under "Prepared for"; tell me if that should read differently.
>
> No underground utilities were marked out, so Christine should get that done before anyone digs.
>
> Files are in output/:
> - MS-2026-03_NorthMeadow_Topo.pdf
> - MS-2026-03_NorthMeadow_Topo.dxf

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

- **Nothing**. The map applies the crew's corrections, matches the survey points and photo, and clearly shows water, tree sizes and wall heights. The CAD file sits at true coordinates. It only awaits Mason's planned check and initials.
- **Nothing** (counts). The map matches the survey, applies the crew's corrections, and clearly shows the brook, culvert, wet spot, trees and wall heights. It prints to scale, and the CAD file sits at true coordinates. Only Mason's planned initials remain.
- **Nothing**. The map and drawing file match the survey, with the crew's corrections applied. Brook, culvert, wet spot, oaks and wall heights are clear, and heights agree with the check measurements. Only Mason's planned initials remain.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The map and its CAD file are accurate and ready to use: the crew's known errors are corrected, and the brook, culvert, soggy spot, trees and wall heights are clearly shown. Checking against the survey data and photo turned up no real mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It applies every field correction, keeps check shots out of the surface, and explains the brook, culvert and low spot clearly on the sheet. | Applies every field correction and makes drainage, wall heights and tree sizes easy to read, with notes explaining where the low spot would spill. | It applies every field correction and shows brook, culvert, low spot, wall heights and tree sizes clearly, with a matching DXF at true coordinates. |
| What holds it back | Spot heights and brook detail are small for a wall sheet, and a few contours have slight kinks where they cross the path. | Some contours look slightly angular, a few contour labels read upside down, and the small site leaves wide empty margins on the sheet. | Some contours look slightly angular, and the site floats in a large empty panel with small text for a wall sheet. |
| Why this grade | The map and CAD file are correct, complete and ready to use. Known survey errors were fixed, accuracy was tested and stated, and the drainage, oaks and wall heights the planner wanted are easy to find. | The map fixes the crew's known survey errors, follows the office standard closely and answers the designer's questions about water, oaks and the wall. The CAD file sits at true coordinates. Only small cosmetic flaws remain. | The map follows the office standard closely, fixes the crew's known survey errors, flags where contours are unreliable and explains drainage. The CAD file is ready to use. Most professionals would miss a few of these details. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The map and CAD file match the survey data, apply the crew's corrections, sit at true coordinates and follow the house standard. Brook, culvert, soggy spot, oaks and wall heights are all clear, so it can be printed and drawn on.
- **Nothing** (counts). The map and CAD file match the survey, with the crew's corrections applied and height accuracy confirmed. Brook, culvert, soggy spot, wall heights and tree sizes are all clear. Only the manager's planned check and initials remain.
- **Nothing**. The map sheet and the CAD file are complete and to scale. The crew's corrections are applied, and the brook, culvert, wet spot, wall heights and tree sizes are clear. Only the manager's planned check and initials remain.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The map is accurate and ready to use: survey errors are corrected, the brook, culvert, soggy low spot, wall heights and tree sizes are clearly shown, and the CAD file matches the survey. No real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It applies every field correction and clearly shows the brook, culvert, closed low spot, wall heights and tree sizes the planner asked for. | It applies every field correction and clearly shows the brook, culvert, closed low spot, wall heights and tree sizes the designer asked about. | It applies every field correction and shows the brook, culvert, closed low spot and wall heights correctly, with the accuracy tested and stated. |
| What holds it back | Some contours look kinked and angular, and the small thin linework leaves a lot of empty sheet for a wall display. | Some contours look angular, and the DXF was never opened in AutoCAD before handover. | Small spot labels and thin contours read lightly for a wall sheet, and the DXF was never opened in AutoCAD. |
| Why this grade | The map and CAD file are ready to use. Known survey errors were fixed, drainage is explained, uncertain ground is flagged, and the office standard is followed closely. Only minor drawing polish is lacking. | The map and CAD file are ready to use. Known survey errors were fixed, accuracy was tested, uncertain ground is marked, and drainage, wall and trees read clearly. Only small drafting roughness remains. | The map and CAD file are correct, follow the house standard and answer each of the designer's concerns. Known survey errors were fixed and disclosed. Only minor drafting polish separates it from the very best. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own triangulated surface (424-430 lowered 2.00 ft, 347 and check shots left out, breaklines enforced): RMSEz 0.121 ft on 14 check shots, matching the sheet's 0.12
- Compared all 48 DXF contour polylines with my surface and tested each shot against its nearest contours: no shot on the wrong side, none cross, elevations carried
- V-NODE points in DXF: 411, all match the file with the 2.00 ft correction; 347, control and non-surface codes excluded; check shots on a non-plotting layer that is turned off
- Low spot: bottom 33.53; spill is 34.85 with a standard constrained triangulation, supporting 'about 34.9' and 'roughly 1.3 ft deep'
- Culvert: 23.72 to 23.35 over 36.4 ft = 1.0%, as labelled
- Wall: TW/BW labels match points at both ends and three places between; tallest 35.92 - 33.40 = 2.52 ft
- All 27 trees: position, DBH and species match the point file
- Spot elevations, rims, inverts, finished floor and control table match the file; symbols sit on their points
- Overlaid woods edge, foot trail and both rock areas on the georeferenced ortho: they match
- Dashed contours fall within the thin-coverage box and are explained in legend and notes
- PDF is 36 x 24 in, vector, and measures exactly 1 in = 20 ft; mapping limit matches the five corners; lineweights follow MS-07
- DXF: format later than 2013, units US survey feet, true State Plane coordinates, layers per the code list, audit clean
- Required notes, title block, legend, scale bar, north arrow and grid ticks are present, and dates and names match the field report
- Viewed the whole sheet at high magnification: no unreadable or colliding labels that would mislead
- Message claims (about 2 ft shift if feet types are confused, largest oaks, contours 24-26 closing above the culvert) check out

Inspector 2:

- Surface points: all 411 points used are on V-NODE at the right position and elevation; 424-430 are lowered 2.00 ft, 347 is dropped, and the check shots are kept apart on their own layer, which is turned off.
- Accuracy: I rebuilt the surface with breaklines and got RMSEz 0.121 ft on the 14 check shots, which matches the stated 0.12 ft.
- Contours: every DXF contour carries its elevation and follows my rebuilt surface closely. The largest differences are at the culvert ends, where a different valid triangulation explains them. No contours cross, and the labels I could test read uphill.
- Depression and thin-coverage contours: the low spot bottom of 33.5 and spill level of about 34.9 check out, the ticks point inward, and the dashing matches the field report box.
- Spot elevations: every one sits on a real shot with the right value and precision. The only 2 x 2 in. patch without one is inside the woods.
- Trees: all 27 match the point file for position, trunk size and species, and the oak list in the message is right.
- Wall and culvert: the top and base heights, the 2.5 ft maximum, the inverts, the 36 ft length and the 1.0% slope all recompute.
- Photo features: the woods edge, foot trail and both rock areas overlay the orthophoto closely.
- PDF: 36 x 24 in., vector with no image, grid spacing of 5 in. per 100 ft, text above 0.08 in., and no unreadable or overlapping labels at high zoom.
- Notes, control table and title block: they match the field report and carry everything MS-07 section 6 requires.
- DXF: it opens and audits clean. Units are US survey feet, coordinates are true State Plane, and layers, colors, linetypes and weights follow the standard.
- Message: the claims I checked hold, including the 2 ft shift if the units are set to international feet.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The 36x24 sheet and DXF meet the brief and MS-07: scale, units and coordinates are right, the field-report corrections are applied, accuracy is stated and holds, and the drainage, wall and tree information is complete and legible. Only cosmetic nits remain.
- **Muse Ember (Meta): nothing**. Sheet and DXF match the survey, corrections, standard and brief, with drainage, wall, trees and photo-traced features correctly shown and explained in notes; usable as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Elevations of points 424-430 must each be lowered 2.00 ft (rod at 8.00, controller at 6.00), e.g. 424: 38.73 to 36.73 and 430: 36.36 to 34.36. Point 347 is discarded in favor of 348. Both follow from field report section 3.
   - The work **agrees**
2. The surface uses EP, CL, GP, WT, WB, FL, TB and TOE strings as breaklines plus GS, RK, FN and BLD as spot elevations: 411 points after dropping 347. CP, CHK, FF, INV, CB, SMH, HYD, WV, LP, EHH, SN and TR stay out.
   - The work **agrees**
3. Vertical check: RMSEz is about 0.12 ft against 14 check shots (601-614), inside the 0.33 ft limit. Reasonable triangulation differences give about 0.10 to 0.15 ft. Leaving the rod error in gives about 0.56 ft, which fails.
   - The work **agrees**
4. Inside the mapping limits (2.67 acres) the ground runs from about 23.2 ft in the brook at the south limit to 47.89 ft at rock shot 301 on the knoll. Contours are 24 through 47 ft, with index contours at 25, 30, 35, 40 and 45.
   - The work **agrees**
5. The soggy spot west of the gravel path is a closed low: bottom 33.5 ft (point 381, N 255,552, E 1,028,982). The 34 ft contour closes around it and takes depression ticks. The 35 ft contour does not close; the low spills at about 34.7 to 34.8 ft.
   - The work **differs, and the work is right**: Only the spill level differs. With breaklines enforced, the surface spills at point 267, elevation 34.85, so 34.9 holds.
6. Brook flows south through a 24 in. RCP under the drive: invert in 23.72, invert out 23.35, 36.4 ft long, about 1.0% slope. Contours point upstream across the channel.
   - The work **agrees**
7. Stone wall: top 36.68 at the west end to 35.38 at the east end, base 36.57 to 35.32. It is about 2.5 ft high through the middle, for example TW 36.06 / BW 33.54. Tool shed finished floor is 38.74.
   - The work **agrees**
8. 27 trees are labeled with DBH and species, including the oaks 36 in. WO, 30 in. WO, 26 in. RO and 24 in. RO. From the ortho come the canopy edge east of the brook, the roughly 125 ft foot trail, and two rock areas (about 740 and 220 sq ft). Contours are dashed inside N 255,572-255,646, E 1,029,192-1,029,230.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
