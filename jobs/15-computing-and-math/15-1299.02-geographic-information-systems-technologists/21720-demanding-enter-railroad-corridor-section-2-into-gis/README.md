# Enter railroad corridor Section 2 into GIS

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21720

> **O\*NET task:** Enter data into Geographic Information Systems (GIS) databases, using techniques such as coordinate geometry, keyboard entry of tabular data, manual digitizing of maps, scanning or automatic conversion to vectors, or conversion of other sources of digital data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter 2.9 miles of former railroad corridor from a 1918 map, deeds and field ties into a GIS database, with an entry log and a lawyer's note. |
|:---|:---|
| Employer (invented) | Waterford Grade Trail Conservancy, Erie, PA |
| To hand over | GeoPackage database with Section 2 loaded, Excel entry log, one-page Word note |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Waterford Grade Trail Conservancy (Erie, PA), team chat, #corridor-data**
>
> **Andrea Webb** · Mon, July 13, 2026, 8:52 AM  
> Jorge, Section 2 is ready for you to enter. It runs from 540+00 to 690+00. Everything is in the folder:
> - the railroad's 1918 valuation map (four plan sheets and two schedule sheets, scanned)
> - Olga Thompson's deed abstract
> - Vernon's field ties (his email and the point file)
> - the structures and occupancies register Crystal typed from the card file
> - our entry standard
> - the working database, `wgt_corridor.gpkg`, with Section 1 already in it
>
> **Andrea Webb** · 8:54 AM  
> Please enter the center line and the right-of-way parcels from the bearings, curves, stations and deeds. Don't trace the scans. Then enter the railroad's sales, the register items and Vernon's ties. Key in all the attributes too. Section 1 was traced off the ortho in 2023, and I want this one to be better than that.
>
> **Henry Powell** · 8:58 AM  
> What this is for: the state grant people want to know what we hold between those stations, and Luz meets with them on Friday the 17th. After that the surveyor and the bridge engineer will both be working from this file, so it has to be right on the ground.
>
> **Luz Jimenez** · 9:06 AM  
> I need a short note with it, one page at most, in plain words. Give me acres acquired, sold and still held, broken down by our interest codes. Tell me which parcels I should read the file on before Friday, and why. I won't have the database open in the meeting.
>
> **Andrea Webb** · 9:11 AM  
> So please send back three things:
> 1. `wgt_corridor.gpkg` with Section 2 loaded, same layers and fields
> 2. the entry log for Section 2, Excel (.xlsx)
> 3. the note to Luz, Word (.docx)
>
> I'm at the Corry trailhead with Richard until Thursday and won't have signal. Vernon is away too. If something needs deciding, decide it, and put what you did and why in the log.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-19\_begay\_field\_ties.eml](inputs/2026-06-19_begay_field_ties.eml) · email, 2 KB
- [EWS\_ValMap\_V3\_sheets\_11-14\_16-17.pdf](inputs/EWS_ValMap_V3_sheets_11-14_16-17.pdf) · PDF, 2.0 MB
- [begay\_ties\_2026-06-18.csv](inputs/begay_ties_2026-06-18.csv) · CSV table, 1 KB
- [corridor\_entry\_standard\_v1.3.docx](inputs/corridor_entry_standard_v1.3.docx) · Word document, 38 KB
- [structures\_occupancies\_register.xlsx](inputs/structures_occupancies_register.xlsx) · Excel workbook, 8 KB
- [thompson\_abstract\_section2.docx](inputs/thompson_abstract_section2.docx) · Word document, 40 KB
- [wgt\_corridor.gpkg](inputs/wgt_corridor.gpkg) · map data, 96 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [section2\_entry\_log.xlsx](output/section2_entry_log.xlsx) · Excel workbook, 46 KB
- [section2\_note\_to\_luz.docx](output/section2_note_to_luz.docx) · Word document, 38 KB
- [wgt\_corridor.gpkg](output/wgt_corridor.gpkg) · map data, 176 KB

section2\_note\_to\_luz.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="section2_note_to_luz.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea, Section 2 is loaded. You have the database, the entry log and a one-page note for Luz. I did not change Section 1.
>
> **Fit to Vernon's ties:** Seven of his eight points land within 0.4 ft of the entered line; the standard is 1.5 ft. I left out the eighth, the stone at 640+00 East (tie 205). It is 8.5 ft off and set in a concrete collar, so it has probably been reset. The surveyor should not use it as a corner.
>
> **Acres**
>
> | Code | Acquired | Sold | Still held |
> |---|---|---|---|
> | FEE | 19.73 | 0.77 | 18.96 |
> | FEEDET | 2.16 | 0 | 2.16 |
> | EASE | 4.69 | 0 | 4.69 |
> | COND | 1.73 | 0 | 1.73 |
> | UNK | 0.72 | 0 | 0.72 |
> | **Total** | **29.03** | **0.77** | **28.26** |
>
> Luz should look first at parcels 49 (goes back to the family if railway use stops), 51 (no deed found) and 42 (called a deed, but only a right of way).
>
> **What I decided (reasons are in the log)**
> - **Stations repeat:** 613+60 to 616+80 occurs twice on the railroad's map, so Section 2 is 15,320 ft long, not 15,000.
> - **Bearings:** The south sheets use 1907 bearings that differ by 3°36' from the 1916 bearings on the north sheets. I corrected for it. Used as printed, the line would be about 450 ft off at the south end.
> - **Parcel 44:** The railroad's schedule and map have the widths backwards. The deed and Vernon's stone both put the 50 ft on the East.
> - **Parcel 48A:** I added this 1924 side track right, which came after the railroad's schedule.
>
> **For you to settle**
> 1. Section 1's traced line misses the new start at 540+00 by 4.3 ft, so the center line has a step there. Parcels 40 and 41 overlap by 94 sq ft. Do you want Section 1 re-entered? I think it is the one to move.
> 2. Card A-124, the 12 kv. line at 615+75, could be in either of two places 320 ft apart. It is recorded but not placed until Vernon can check it.
> 3. Bridge 11.17 is placed by station only and needs a field tie before the bridge engineer relies on it.
>
> I put "Jorge" and July 13, 2026 in the entered-by and entered-on fields. Change them if you use initials. I checked the database by script, not in GIS software, so please open it once in yours before passing it on.
>
> Files are in /work/output:
> - wgt_corridor.gpkg
> - section2_entry_log.xlsx
> - section2_note_to_luz.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The map fits the field measurements to within half a foot, the acreages add up, and the note is clear. The two misdescribed compass offsets are in side remarks; positions and total distances are right, so nobody would act differently.
- **Nothing** (counts). The map matches seven good field points within half a foot, acreages match the deeds, and the note is clear. Two remarks give slightly wrong compass directions, but positions and total distances are right, so nobody would act differently.
- **Nothing**. The map matches the field measurements, the acres add up, and the note tells Luz plainly what is doubtful. Two log remarks give slightly wrong compass directions, but the recorded positions are right and nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The rejected boundary stone (tie 205) is described as 4.3 ft South and 7.4 ft East of its proper place. Those distances are measured along and across the track. By compass it is 4.8 ft South and 7.1 ft East. The coordinates and the 8.5 ft total are right. *(fact or figure)*
2. The log says the old Section 1 line ends 4.0 ft West of the new start and 1.5 ft past it. Those are also track-based distances. By compass it is about 3.5 ft West and 2.4 ft South. The 4.3 ft total is right. *(fact or figure)*

The verdict: The line, parcels, acreages and interest codes are right and fit the good field ties within 0.4 ft, and the note is clear and usable on Friday. The only faults are two small offsets given as compass directions when they were measured along the track.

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
| What it does best | It places the 1918 line within 0.4 ft of seven field ties, after catching the repeated stations, two bearing systems, reversed widths and a moved stone. | It spots every conflict in the old records, settles each with evidence, and lands the line within 0.4 ft of seven field points. | It reconciles two bearing systems and repeated stationing, then proves the line against seven field ties to within 0.4 ft. |
| What holds it back | Two offsets in the log are labelled South, East or West when they were measured along and across the track. | Two small offsets in the log are given as compass directions when they were measured along and across the track. | A few offsets in the log are given as compass directions when they were measured along and across the track. |
| Why this grade | The map data fits the field measurements closely, the acreage matches the deeds, and the traps in the old records were caught and explained. The one-page note gives Luz what she needs. The only slips are two harmless direction labels. | The map data fits the ground, the acreage matches the deeds, and the one-page note tells Luz what is safe to say. Most professionals would miss at least one trap, such as the reversed widths or repeated stations. | It catches the traps in the old records that many would miss, such as reversed widths, a moved stone and an unlisted 1924 right. The log can be rebuilt, the one-page note is plain, and the only slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new map section matches the field measurements to within half a foot, the acreages agree with the old records, and the note fits one page. Conflicts in the sources were settled sensibly and the open questions are clearly flagged.
- **Nothing** (counts). The map matches seven of eight field points within half a foot, parcels and acres agree with the deeds, traps in the old maps were caught, and Luz's one-page note is clear. Open questions are honestly flagged.
- **Nothing**. The map line lands within half a foot of seven field points, the acreages match the railroad's and deeds' figures, the conflicts in the old records are resolved and explained, and Luz's one-page note is ready to use.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The map line fits seven of eight field points within 0.4 ft. Parcels, acres, the 1953 sale and the register match the deeds and railroad records. Doubtful points are explained, and the one-page note is clear. Nothing was found wrong.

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
| What it does best | It resolves the repeated stations, the two bearing systems and the reversed parcel widths, and the resulting line fits seven field ties within 0.4 ft. | It catches the repeated stations, the two bearing systems, the reversed parcel 44 widths and the moved stone, and fits the field ties within 0.4 ft. | It catches the repeated stations, the two bearing systems, the reversed parcel widths and the moved stone, and proves each against deeds and field ties. |
| What holds it back | The database was checked only by script, never opened in GIS software, and the note gives Luz a long reading list for Friday. | The note sends Luz to nine or so parcels with little ranking, and the file was never opened in GIS software. | Luz's reading list covers ten of the seventeen parcels, so the urgent ones stand out less, and the file was never opened in GIS software. |
| Why this grade | The map data matches the field measurements closely, every trap in the old records was caught and explained, Section 1 was left alone, and Luz gets a plain one-page note she can use on Friday. | The map matches the field survey closely, every conflict hidden in the old records was found and explained, the acreage adds up, and Luz gets a usable one-page note. Most professionals would miss at least one of these conflicts. | The map line lands within 0.4 feet of seven field points, and acreages match the deeds. It avoids traps many professionals would miss, explains every decision, and gives Luz a careful one-page note she can use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 11-course center line from the sheets (two bearing datums, station equation, chord-definition curves) and refitted it to the seven ties: same start, rotation and residuals (0.10 to 0.40 ft); tie 205 is off 8.53 ft
- Compared the geopackage center line with my rebuild: vertices agree to under 0.01 ft, segments join end to end, and curve vertices are about 5 ft apart
- Re-laid every property line by bearing and datum, including the 44/45 deed-angle line: both parcels on each line share the same corners, with no gaps or overlaps inside Section 2
- Recomputed acreages from the polygons: 29.03 acquired, 0.77 sold, 28.26 held; the code totals match in the log, note and message
- Checked 46A, the 1953 sale and 48A against the deeds: shapes and acreages agree, and 0.86 acre of 46A is left
- Checked grantors, dates, book and page, widths, stations and interest codes against the schedule, abstract and standard: all agree; parcel 44 widths correctly follow the deed and stone 202
- Compared all 32 register cards with the typed register field by field: no keying differences; back and ahead stations are right; A-124 correctly left unplaced
- Confirmed Section 1 records and lookup tables are unchanged, layers and fields are the same, and file integrity is OK
- Checked the stated side figures (4.3 ft step and 94 sq ft overlap at 540+00, 453 ft error if bearings are used as printed, convergence, scale, leave-one-out residuals): all reproduce
- Checked the note to Luz: one page, figures and quotations match the sources, and the parcels to read are explained

Inspector 2:

- Center line: I rebuilt all 11 courses from the sheet bearings, curves and stations. Every start, end and length matches the database to 0.01 ft. Curve vertices are at most 5 ft apart (standard: 10 ft).
- Station equation (616+80 BK = 613+60 AH) and the 3°36' shift between the 1907 and 1916 bearings are both handled correctly. Length is 15,320 ft, and the Vincent deed lengths and card mileposts agree.
- Fit to ties: my own least-squares fit without tie 205 gives the same start point and rotation (1.5361°). Residuals of 0.10 to 0.40 ft on seven ties and 8.53 ft on tie 205 are reproduced, as are the leave-one-out figures.
- The log's error figures for the wrong readings (no rotation, bearings used as printed, starting on the traced Section 1, arc-definition curves) all reproduce.
- Grid convergence at the site works out to 1.50°, which supports the log's explanation of the rotation.
- Parcels: all 17 polygons are valid, with no gaps or overlaps inside Section 2. Areas recomputed from the geometry match ac\_gis to 0.01 acre.
- The join with Section 1 is off by 4.26 ft and parcels 40 and 41 overlap by 93.9 sq ft, as stated. Section 1 attributes are unchanged.
- Parcel 44 widths (50 ft East, 33 ft West) agree with the deed and with tie 202. The schedule and map are reversed, as reported.
- 46A, the 1953 sale and 48A: metes and bounds, bearing rotation, areas (1.63, 0.77 and 0.41 acre) and the remaining 0.86 acre all check.
- Grantors, dates, books and pages, widths, stations and interest codes checked against the schedule, the abstract and the standard. No errors found.
- Register: cards A-106 to A-137 compared field by field with the source. All match, and point positions match station and offset or the field tie. Leaving A-124 unplaced follows the standard.
- Entry log: formulas, property-line corners and card coordinates agree with the database.
- Note to Luz: one page. Acres by code, parcel facts and the suggested wording agree with the database and the deeds.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Complete and internally consistent: database, log and note agree; seven ties fit within 0.4 ft; the joint step, A-124 and bridge 11.17 are explicitly flagged as decisions or field checks for others, not defects in the Section 2 entry.
- **Muse Ember (Meta): nothing**. Section 2 fits Vernon's ties within standard, acreages and interest codes reconcile, and the log, note and database agree. The section-join gap, unplaced card and untied bridge are disclosed future checks, not defects in this entry.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES are east, north in US survey feet, NAD83 Pennsylvania North (EPSG:2271). METHOD: build the line from the map's curve data and distances in one bearing reference, then shift and rotate it to ties 201, 202, 203, 204, 206, 207 and 208 by least squares. Sheet 11 and 12 bearings turn clockwise by 1°32' to grid. Sheet 13 and 14 bearings turn counter-clockwise by 2°04' (1°32' less 3°36'). Best-fit scale is 0.99996. Holding scale at 1 moves the ends by only 0.3 ft and is equally acceptable. TIE RESIDUALS: 201 0.12, 202 0.15, 203 0.13, 204 0.17, 206 0.16, 207 0.12, 208 0.14, 205 8.64 ft. With scale held at 1 the good ones are 0.1 to 0.4. If all eight are used, 205 shows about 7.3, several others rise to 1.5 to 1.7, and the south end moves 1.9 ft. With 33 ft used at 202, that tie misses by 16.8 ft. LINE FEET AND COORDINATES: 540+00 = 0 (1351077.1, 671061.3). 556+40 = 1,640 (1351440.4, 669462.1). 564+60 = 2,460 (1351447.5, 668648.4). 583+25 = 4,325 (1351066.0, 666822.9). 589+25 = 4,925 (1351021.1, 666226.3). 595+45 = 5,545 (1351217.5, 665646.0). Equation = 7,680 (1352417.4, 663880.2). 628+10 = 9,130 (1353232.3, 662680.9). 637+70 = 10,090 (1353476.2, 661770.7). 655+30 = 11,850 (1353347.2, 660015.5). 659+88.3 = 12,308.3 (1353422.5, 659567.7). 665+42.5 = 12,862.5 (1353486.0, 659024.8). 690+00 = 15,320 (1353061.3, 656604.3). Before the equation, line feet = station minus 54,000. After it, line feet = station minus 61,360 plus 7,680. Drawn length is about 1 ft more than 15,320 because stations on curves are measured along 100-ft chords. GRID BEARINGS of the straights in order: S 12°48' E, S 11°48' W, S 34°12' E, S 4°12' W, S 9°57' W (allow 2'). PARCEL ACRES: 41 1.26, 42 1.73, 43 1.73, 44 2.05, 45 2.68, 46 1.77, 46A 1.63, 47 0.91, 48 2.98, 48A 0.41, 49 2.16, 50 1.79, 51 0.72, 52 1.89, 53 1.64, 54 2.01, 55 1.67 inside the section. That is 17 parcels, 29.03 ac. If the equation is ignored, 48 comes out at about 2.25 ac. ACRES BY CODE: acquired FEE 19.73, EASE 4.69, COND 1.73, FEEDET 2.16, UNK 0.72. The sale comes out of FEE (46A), leaving FEE 18.96. Net is 28.25 to 28.26, or 27.53 to 27.54 without Parcel 51. 46A: calls convert to 122.1, 498.3, 161.7 and 504.9 ft. Turned by 2°44', the third call meets the right-of-way line at 161.4 ft, so it closes within about 0.3 ft. Sale corners: (1351619.9, 664708.3), (1351497.3, 664923.3), (1351600.5, 664993.4), (1351743.4, 664783.1). What is left of 46A is about 0.86 ac. PARCEL 55 runs to 697+40 in the deed (2.79 ac), but the section stops at 690+00. Either figure is fine in ac\_source if explained. REGISTER: 32 cards, A-106 to A-137, belong to Section 2. A-101 to A-105 were already loaded, and A-138 to A-140 are south of 690+00. Cancelled and Gone items are still entered, with that status. A-121 is settled by Parcel 47's deed, which reserves the crossing near its south end. A-122 is settled by sheet 12 or milepost 11.64, A-123 by milepost 11.71 or sheet 13, and A-125 by sheet 13. ALTERNATIVES: the long straight may be one record or split at the equation. Another suffix or label for the 1924 strip is fine if explained. Coding 54 (quitclaim of a strip of land) as FEE with a remark is correct under Luz's rule, and 46 and 52 stay FEE because they only mention railroad use. The note may subtotal with or without Parcel 51 if it says which.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Station equation: sheets 12 and 13 show 616+80.0 back = 613+60.0 ahead. Stations 613+60 to 616+80 therefore occur twice. A professional works in running distance and settles each doubtful item from other evidence: map sheet, acreage or distance in the deed, or milepost. This affects parcels 47 and 48, the 1924 strip, tie 204 and register items A-121 to A-125. A-124 has no such evidence and cannot be placed honestly.
- Bearing reference change: sheets 11 and 12 use 1916 solar bearings, and sheets 13 and 14 use the 1907 survey's. It is visible only by comparing the same straight on two sheets (S 35°44' E and S 32°08' E) or from the ties failing. A professional holds the curve angles and turns everything on sheets 13 and 14 by 3°36'.
- Two suspect stones, only one of them bad: with the schedule width of 33 ft, stone 202 misses by about 17 ft and looks worse than 205. The deed for Parcel 44 puts 50 ft on the east, which makes 202 fit. Stone 205 misses by 8.6 ft although deed and map agree on 50 ft there, so the stone itself has moved. Deed, map and field file must be read together.
- Old deed units and compass bearings: the 46A deed is in perches (16.5 ft) and links (0.66 ft), with compass bearings 2°44' different from the map. The 44/45 line is given only in the deed, 2°14' different. The deeds give the track's bearing at the same place, so a professional carries the angle and not the raw bearing. 46A must close on the right-of-way line.
- Instruments later than the 1918 map: the 1924 side-track strip and the 1953 sale are only in the abstract. The first adds 0.41 ac of easement. The second removes 0.77 ac but leaves a 17-ft sliver of 46A. Interest also has to come from the deed wording, because the schedule calls several easements 'Deed'.
- Join with Section 1: the 2023 traced line ends about 4.1 ft from the correct 540+00. The standard locks Section 1 yet wants one continuous line. A professional holds the better-controlled new work, leaves Section 1 alone and reports the offset.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the station equation (616+80 back = 613+60 ahead) carried through the center line? | The 'centerline' layer runs on past the equation without losing the 320 ft that is numbered twice. Running line feet are 7,680 at the equation and 15,320 at station 690+00. Total drawn length of Section 2 is 15,321 ft (accept 15,318 to 15,324). |
| c2 | 11 | Does the center line sit in the right place on the ground at the check points? | Within 1.5 ft (east, north) at all six: start 540+00 (1351077.1, 671061.3); end of curve C-9 (1351447.5, 668648.4); end of C-11 (1351217.5, 665646.0); equation (1352417.4, 663880.2); end of C-12 (1353476.2, 661770.7); end 690+00 (1353061.3, 656604.3). |
| c3 | 8 | Is the change in bearing reference between sheets 12 and 13 found and corrected? | The straight that crosses the equation has one grid bearing, about S 34°12' E, with no bend at the equation. The log says the same straight reads S 35°44' E on sheet 12 and S 32°08' E on sheet 13, so sheets 13 and 14 (center line and property lines) are on a reference 3°36' different. |
| c4 | 6 | Are curve radii computed by the railroad chord definition of degree of curve? | radius\_ft = 50 / sin(D/2): C-9 (3°) 1910.08; C-10 (2°30') 2292.01; C-11 (5°) 1146.28; C-12 (4°) 1432.69; C-13 and C-14 (6°) 955.37. Allow 0.02 ft. |
| c5 | 10 | Is tie 205 rejected, and only tie 205, with residuals shown? | Tie 205 (stone opposite 640+00, in a concrete collar) is marked not used, misses by about 8.6 ft (accept 8 to 9), and the log says the stone was probably moved or reset. The other seven, including 202, are used and each fits within about 0.5 ft. |
| c6 | 8 | Is Parcel 44 entered 50 ft left (east) and 33 ft right (west)? | width\_l\_ft 50, width\_r\_ft 33, polygon drawn that way (tie 202 at N 667620.30, E 1351283.57 falls within 1 ft of its east edge). The log says map and schedule have the widths reversed, the deed puts the 50 ft on the east, and stone 202 confirms it. |
| c7 | 8 | Are parcels 47, 48 and 48A on the correct side of the station equation? | 47 ends at 615+00 back (line feet 7,500), 0.91 ac. 48 runs from there 1,300 ft, 2.98 ac. The 1924 side-track strip is entered as its own parcel (48A), right side, 50 to 80 ft from center, line feet 7,530 to 8,120, 590 ft long, 0.41 ac. |
| c8 | 9 | Are the station grounds (46A) and the 1953 sale drawn correctly from the deeds? | 46A is 1.63 ac and closes on the west right-of-way line, with corners within 2 ft of (1351474, 665210), (1351373, 665141), (1351620, 664708), (1351758, 664792). The sale is a separate row\_disposition polygon of 0.77 ac. The strip 33 to 50 ft from center stays with 46A, whose status is PART SOLD. |
| c9 | 4 | Do the other parcels have the right acreage, slanted end lines and shared edges? | ac\_gis within 0.02: 41 1.26; 42 1.73; 43 1.73; 44 2.05; 45 2.68 (with 27 ft extra width left, 586+00 to 592+00); 46 1.77; 49 2.16; 50 1.79; 51 0.72; 52 1.89; 53 1.64; 54 2.01; 55 1.67 (cut at 690+00, not the schedule's 2.79). End lines follow the property-line bearings, with no gaps or overlaps. |
| c10 | 5 | Do interest codes follow the granting words and not the schedule's label? | FEE: 41, 44, 45, 46, 46A, 48, 50, 52, 54, 55. EASE: 42, 47, 53, 48A. FEEDET: 49. COND: 43. UNK: 51. |
| c11 | 4 | Are the four resolvable register items in the twice-numbered stretch placed correctly? | Line feet and position within 5 ft (east, north): A-121 farm crossing 7,405 (1352263, 664108); A-122 bridge 7,452 (1352289, 664069); A-123 culvert 7,810 (1352491, 663773); A-125 gas pipe 7,940 (1352564, 663665). |
| c12 | 5 | Is wire crossing A-124 (615+75) left unplaced, with the reason given? | The record is entered with null geometry and loc\_code U. Remarks or log say 615+75 occurs twice, the card has no sheet or milepost, and the two possible spots are 320 ft apart (line feet 7,575 or 7,895). |
| c13 | 8 | Can Luz use the note alone for the acreage and the parcels to read? | One page, plain words. Acquired 29.03 ac, sold 0.77, left 28.26 (allow 0.03). Left by code: FEE 18.96, EASE 4.69, COND 1.73, FEEDET 2.16, UNK 0.72. It warns that 51 has no instrument, so its 0.72 ac is not proven as held. It singles out 49 (reverts if rail use ends, and the line is abandoned), and names 43 and the easements 42, 47, 53, 48A. |
| c14 | 4 | Is the mismatch with Section 1 at 540+00 reported, with neither section bent to hide it? | The log gives the offset as about 4.1 ft (accept 3.5 to 4.7). Section 2 stays on the field ties, Section 1 records are unchanged, and the question goes to Andrea. A short connector labeled as such is also acceptable. |

Fatal mistakes:

- The center line bends about 3.6° at the equation because sheet 13 and 14 bearings were used as printed. The south end then lands about 450 ft from its true position.
- The station equation is ignored, so everything south of 616+80 is about 320 ft out of place.
- The GeoPackage will not open, or Section 2 geometry is missing or not in Pennsylvania North State Plane feet (for example, north and east swapped).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
