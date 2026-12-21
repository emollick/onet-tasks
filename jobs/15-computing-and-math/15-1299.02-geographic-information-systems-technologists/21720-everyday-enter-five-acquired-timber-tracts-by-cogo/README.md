# Enter five acquired timber tracts by COGO

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21720

> **O\*NET task:** Enter data into Geographic Information Systems (GIS) databases, using techniques such as coordinate geometry, keyboard entry of tabular data, manual digitizing of maps, scanning or automatic conversion to vectors, or conversion of other sources of digital data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter five newly bought timber tracts and an access easement into a GIS database from recorded deeds and a survey plat, with a closure sheet. |
|:---|:---|
| Employer (invented) | Chiwapa Forest Products, Inc., Tupelo, MS |
| To hand over | GeoPackage with four layers and an Excel closure sheet |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Layla Murray <lmurray@chiwapaforest.com>  
> **To:** Mason Hayes <mhayes@chiwapaforest.com>  
> **Date:** Tuesday, May 19, 2026, 8:12 AM  
> **Subject:** FW: Bull Mountain Creek block, recorded deeds
>
> Mason,
>
> This one is yours. Enter all five tracts and the access easement from the deeds and plat, following LR-07. Corner control for the township is attached.
>
> I need two files by noon Friday, May 22:
>
> 1. BMC_2026-05_tracts.gpkg, with all four LR-07 layers filled in
> 2. BMC_2026-05_closure.xlsx, the closure sheet
>
> Kwame's crew starts painting lines Tuesday the 26th and will load the corners and lines straight from your GeoPackage, so the monuments need to be keyed as well as the calls. I'll append it to the master after I look at the closures. Leave the master alone.
>
> Layla
>
> ---------- Forwarded message ----------  
> **From:** Gregory Marquez <gmarquez@chiwapaforest.com>  
> **To:** Layla Murray <lmurray@chiwapaforest.com>  
> **Cc:** Kwame Cook <kcook@chiwapaforest.com>  
> **Date:** Monday, May 18, 2026, 4:37 PM  
> **Subject:** Bull Mountain Creek block, recorded deeds
>
> Layla,
>
> We closed Bull Mountain Creek on Thursday and Beatriz Matthews got both deeds recorded Friday. Three tracts from Marilyn Howell, two from Clyde Guerrero, plus a haul road easement across what Clyde kept. Recorded copies, Hassan Fontenot's easement plat and the closing schedule are attached.
>
> Howell Tract 2 is still on the 1954 chain calls. We did not resurvey it. Guerrero Parcel B is on the 1987 survey.
>
> Kwame wants it on the map before his crew goes out next week.
>
> Gregory Marquez  
> Land Acquisitions, Chiwapa Forest Products, Inc.  
> Tupelo, MS
>
> **Attachments:** Deed_2026-1874_Howell.pdf, Deed_2026-1875_Guerrero.pdf, Plat_26-041_Access_Easement.pdf, Closing_Schedule_BMC_2026-05.xlsx, LR-07_Tract_Entry_Standard.docx, Corner_Control_T10S_R9E.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Closing\_Schedule\_BMC\_2026-05.xlsx](inputs/Closing_Schedule_BMC_2026-05.xlsx) · Excel workbook, 8 KB
- [Corner\_Control\_T10S\_R9E.csv](inputs/Corner_Control_T10S_R9E.csv) · CSV table, 4 KB
- [Deed\_2026-1874\_Howell.pdf](inputs/Deed_2026-1874_Howell.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [Deed\_2026-1875\_Guerrero.pdf](inputs/Deed_2026-1875_Guerrero.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [LR-07\_Tract\_Entry\_Standard.docx](inputs/LR-07_Tract_Entry_Standard.docx) · Word document, 41 KB
- [Plat\_26-041\_Access\_Easement.pdf](inputs/Plat_26-041_Access_Easement.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BMC\_2026-05\_closure.xlsx](output/BMC_2026-05_closure.xlsx) · Excel workbook, 25 KB
- [BMC\_2026-05\_tracts.gpkg](output/BMC_2026-05_tracts.gpkg) · map data, 164 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Layla,
>
> All five tracts and the access easement are entered, and all four LR-07 layers are filled in. Everything with a traverse passes closure, and nothing has to go back to Land Acquisitions. I did not touch the master.
>
> | Tract | Misclosure (ft) | Ratio | Limit | Rotation | deed_ac | gis_ac | Diff. |
> |---|---|---|---|---|---|---|---|
> | BMC-01 | aliquot | n/a | n/a | n/a | 120.00 | 118.25 | -1.46% |
> | BMC-02 | 5.44 | 1:1,164 | 1:300 | +4°33'18" | 48.00 | 50.57 | **+5.35%** |
> | BMC-03 | aliquot | n/a | n/a | n/a | 18.00 | 17.57 | **-2.39%** |
> | BMC-04 | 0.01 | 1:677,756 | 1:5,000 | none | 46.28 | 46.28 | 0.00% |
> | BMC-05 | 0.07 | 1:120,290 | 1:5,000 | -0°45'14" | 104.00 | 103.96 | -0.04% |
>
> The easement ends 0.03 ft from the northwest corner of BMC-05, so I set its last vertex to that corner.
>
> **Over 2 percent on acres**
> - **BMC-02:** The 1954 calls as written enclose about 50.7 acres. The 48 acres in the deed does not match its own calls.
> - **BMC-03:** The deed assumes a nominal 20-acre half. On control it is 19.57 acres, less the 2-acre church lot.
>
> **For Kwame before Tuesday**
> - **BMC-02:** This is a needle survey. Its positions can be off by several feet, so the crew should find the axle, post oak, stones and lightwood knot before painting. Only the section corner is on control.
> - **BMC-01 and BMC-03:** Only one corner of BMC-01, the east quarter corner, has a monument. The other six, and all six on BMC-03, are calculated (CAL), so there is nothing called to find.
> - **Church lot:** I laid it out from the deed wording alone, with 295.17 ft sides. Deed Book 96 Page 41 was not in the package, so check for a fence or pins there.
>
> **Please confirm**
> - **County road on BMC-03:** PUB comes from the closing schedule. The deed names no road, and BMC-01's access depends on it. Gregory should confirm which road it is.
> - **Curve on BMC-04:** The deed's chord is slightly off its own radius and delta, by about 0.1 ft. I entered it as written.
> - **Entry stamp:** I used MH and 2026-05-19, the date of your request. Change the date if you want a different one.
>
> LR-07 has no layer for the easement pins, so their coordinates are on the Traverse sheet of the closure workbook.
>
> Files are in output/:
> - BMC_2026-05_tracts.gpkg
> - BMC_2026-05_closure.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five tracts and the easement match the deeds, close within limits and fit together, so the crew can load them. One note loosely describes a corner's position by the church lot, but the mapped points and lines are right.
- **Nothing** (counts). The lines, corners, monuments and acreages match the deeds and the company standard, and every closure passes. One remark describes a corner post loosely, but the mapped position is right, so the paint crew would do nothing differently.
- **Nothing**. All five tracts and the easement follow the deeds and the company standard, and the closures pass. One remark misplaces a corner slightly against the church lot, but the mapped lines and points the crew will use are right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note on tract BMC-03 says the west quarter corner of Section 14 is inside the church lot. It is actually the lot's northwest corner, on its boundary. The mapped lines and corner points are correct. *(wording)*

The verdict: All five tracts and the access easement are mapped correctly from the deeds and plat, with sound closures, acreages, monuments and codes. The only fault is a loosely worded note placing a survey corner inside the church lot instead of at its corner.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every tract, curve, exception and monument follows the company standard exactly, and live formulas show how each corner position was reached. | Every tract, line, corner and monument is entered to the company standard, with live traverse math that lets the reviewer check each closure. | All five tracts, the easement and every monument are placed and coded correctly to the company standard, with live traverse math to check. |
| What holds it back | One remark wrongly says a quarter corner is inside the church lot, when it sits on the lot's corner. | A remark on BMC-03 wrongly puts the quarter corner inside the church lot, when it is the lot's own corner. | The remark on tract BMC-03 wrongly puts the quarter corner inside the church lot, when it is the lot's own corner. |
| Why this grade | Both files are complete and the mapped lines and corners are right, so the crew can load them directly. The rotations, curves and old chain calls that often trip people up are handled correctly. Only one harmless remark is wrong. | Both files are complete and the mapped corners and lines are right, including the tricky 1954 bearings, curves and exceptions. The paint crew can load it as is. The only slip is one harmless remark. | The painting crew can load these corners and lines as they stand. Rotations, closures, acreages and codes follow the standard, the working is shown, and the only slip is one harmless phrase in a remark. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Boundaries, corners, markers and acreages match the deeds, plat and office standard, and the closure checks pass. One remark loosely places a marker inside the church lot instead of at its corner, but the mapped positions are right.
- **Nothing** (counts). All tracts, corners and the easement are mapped correctly and follow the company standard, with closures shown. One remark words a marker's position loosely, but the mapped lines and coordinates the crew will load are right.
- **Nothing**. Boundaries, corners, markers and closure figures match the deeds, plat and entry standard. One note loosely says a marker is inside the church lot rather than at its corner, but the mapped lines the crew will load are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note on tract BMC-03 says the section's west quarter corner is inside the excluded church lot. That marker is actually the lot's northwest corner. The mapped lines and coordinates are correct. *(wording)*

The verdict: All five tracts and the easement are mapped correctly from the deeds, with acreages, codes and closure figures that hold up, and the message flags what the field crew must check. The only flaw is one loosely worded note about a corner marker.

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
| What it does best | Every tract is rotated, balanced, snapped to control and coded to the company standard, with live closure formulas that let the reviewer check it. | Every tract, course, corner and monument follows the company standard, with live closure calculations the coordinator can check line by line. | All five tracts, the easement and every monument are entered correctly to the company standard, with live closure calculations that can be checked line by line. |
| What holds it back | The note on BMC-03 says the quarter corner is inside the church lot, when it is actually the lot's northwest corner. | The BMC-03 remark wrongly says the quarter corner is inside the church lot, when it is the lot's corner. | One tract remark wrongly says the section's quarter corner lies inside the church lot, when it is the lot's own corner. |
| Why this grade | Both files are complete and load-ready. Boundaries, acreages, monuments and codes follow the standard, including the easily missed steps. The message warns the paint crew where old lines are uncertain. The one slip is harmless wording. | Both files are complete and correct, and the paint crew can load them as they are. The message explains the acreage differences and warns which old corners to find first. The only confirmed slip is one harmless remark. | Boundaries, areas, rotations and markers follow the house rules and check out. The message warns the paint crew about unreliable old corners and asks the right questions. The only slip is one harmless remark. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- BMC-02: rotation +4°33'18", misclosure 5.44 ft, 1:1,164, pass at 1:300, and the corner moves of 1.29 and 1.04 ft all check against the deed calls and control. The unadjusted calls enclose 50.66 ac and the finished polygon 50.57 ac, as stated.
- BMC-04: the tie, all seven courses and the south-line corners agree with the deed and control. The polygon measures 46.28 ac. The curve is a true arc of radius 1,115.92 ft with vertices 9.94 ft apart. The chord note (about 35 seconds, 0.1 ft) is correct.
- BMC-05: rotation -0°45'14", misclosure 0.07 ft and 1:120,290 check. The cemetery is a 2.00 ac hole on the parent rotation, and net area is 103.96 ac.
- BMC-01 and BMC-03: I rebuilt the aliquot corners by BLM subdivision from control and they match to the hundredth. Areas are 118.25 and 17.57 ac, and the church lot is a 2.00 ac equal-sided figure in the northwest corner.
- Easement: the plat tie and courses end 0.03 ft from BMC-05 corner 3, and the last vertex is on that corner. Both curves are stored with vertices under 10 ft apart. The recorded length of 2,496.23 ft is right.
- GeoPackage: integrity check is ok, the CRS is EPSG 2254, and all four layers and every LR-07 field are present. There are 5 tracts, 36 lines, 36 corners and 1 easement.
- Line and corner records: bearings, distances, units, monument codes, monument descriptions and control IDs were compared with the deeds and the control file. All agree, and every corner point sits on a polygon vertex.
- Tract attributes: grantor, instrument, dates, PPIN, cost, minerals, access and district match the deeds and closing schedule. All remarks are under 254 characters.
- Closure workbook: every item LR-07 section 5 asks for is present, formulas trace to the Traverse and Control sheets, there are no error values, and the pages I viewed are readable.
- Cover message: its figures and statements agree with the files.

Inspector 2:

- Rebuilt BMC-01 and BMC-03 from the control file by BLM subdivision: all corners match within 0.01 ft; areas 118.25 and 17.57 ac; church lot sides 295.17 ft.
- Re-ran the BMC-02 traverse: rotation +4°33'18", misclosure 5.44 ft, 1:1,164. Raw area is 50.66 ac and final area 50.57 ac. All match.
- Re-ran the BMC-04 traverse: misclosure 0.009 ft, 1:677,756 on the arc perimeter. Final corners match, and the area with the curve is 46.28 ac.
- Re-ran the BMC-05 traverse: rotation -0°45'14", misclosure 0.074 ft, 1:120,290. The cemetery hole is 2.00 ac and the net area is 103.96 ac. All match.
- Checked the BMC-04 curve geometry: radius 1,115.92 ft, vertices no more than 9.94 ft apart, ends on the corners. The disclosed 0.1 ft chord discrepancy is real.
- Checked the easement centerline: pins, curves and length 2,496.23 ft match the plat. The end gap is 0.03 ft and the last vertex is set to BMC-05 corner 3.
- Checked GeoPackage structure: four layers, EPSG 2254, LR-07 field names, 5/36/36/1 records, rings closed, lines meet corners, remarks under 254 characters.
- Checked attributes against the deeds, closing schedule and LR-07 codes: grantors, dates, PPIN, cost, minerals, access, recorded bearings and distances all agree.
- Checked monuments against the control file at control corners and against the deed calls elsewhere: descriptions and codes agree.
- Checked closure workbook formulas, hard-coded final positions and page images: values agree with the recomputation, with no errors or unreadable cells.
- Checked the figures and claims in the message against the files: they agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Geometry, corners and closure figures are correct and the other sheets correctly identify 500440 as the lot's corner, so the one loose remark changes no loading, painting or checking decision.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. Coordinates, closures, monuments, acreages and curve geometry all check out against the deeds, plat and control file. Only one remark in the GeoPackage misplaces a found corner; it is a five-minute text fix before the crew and the master record use it.
  - In the tract database, correct the BMC-03 note saying the section's west quarter corner lies inside the excluded church lot; it is the lot's northwest corner. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. gis\_ac: BMC-01 118.25, BMC-02 50.57, BMC-03 17.57 (19.57 gross less 2.00), BMC-04 46.28, BMC-05 103.96 (105.96 gross less 2.00 cemetery hole). Grid areas in EPSG 2254 from the control corners and deed calls. Accept about 0.02 ac on aliquots and modern surveys, 0.1 ac on BMC-02.
   - The work **agrees**
2. BMC-02 (1954 chains): 6 courses, 96.00 ch = 6,336.00 ft. Rotation about +4°33'18" clockwise, from control bearing S 89°56'42" E (500400 to 540400) against recorded N 85½ E. Misclosure E +2.06, N -5.04, 5.44 ft, about 1:1,164, passes 1:300. Corners 2 and 6 are then moved onto the section lines by about 1.3 and 1.0 ft.
   - The work **agrees**
3. BMC-04: 7 courses, grid bearings so no rotation, perimeter by chord 5,936.79 ft, misclosure about 0.01 ft (far better than 1:5,000). Point of beginning about N 1,708,150.62, E 1,129,601.28. The curve (R 1,115.92, arc 666.24, right, delta 34°12'27") must be a true arc, which bulges outward and adds 0.50 ac over the chord.
   - The work **agrees**
4. BMC-05: 6 courses, rotation -0°45'14" (control line 500300 to 500340 runs N 00°45'14" W, deed calls it North), perimeter 8,936.6 ft, misclosure about 0.07 ft, about 1:120,000. NW corner about N 1,705,476.84, E 1,126,557.82. Cemetery hole starts about N 1,704,003.11, E 1,127,592.23 and uses the same rotation.
   - The work **agrees**
5. BMC-01 and BMC-03 are built by midpoint and intersection subdivision from section and quarter corners, not 1,320 ft squares. BMC-01 is L-shaped. BMC-03 has a 295.16 ft square notch at control corner 500440. Centre of Section 15 is about N 1,710,769.79, E 1,125,529.54.
   - The work **agrees**
6. BMC-E1: centerline tied S 51°18'00" E 612.48 ft from corner 440400, starts about N 1,707,752.58, E 1,126,042.57. C1 turns left and C2 right. Length 2,496.23 ft, width 40. End falls about 0.03 ft from the BMC-05 NW corner and is snapped to it.
   - The work **agrees**
7. Acreage remarks are needed on BMC-02 (+5.3 percent, 48 ac deed against 50.57, old chain survey) and BMC-03 (-2.4 percent, 18 ac against 17.57, sections run short of nominal). BMC-01 (-1.5 percent), BMC-04 and BMC-05 are within 2 percent.
   - The work **agrees**
8. Codes: all SWD, district TB, county 28057, deed date 2026-05-14, recorded 2026-05-15. Minerals HALF for BMC-01 to 03, ALL for BMC-04 and 05. desc\_type ALQ, MB, ALX, MB, MBX. Access CFP, CFP, PUB, PUB, ESM. Cost 198,000, 72,000, 27,900, 87,932 and 176,800, total 562,632.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
