# Compute 2026 quarry disturbance map data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22115

> **O\*NET task:** Calculate latitudes, longitudes, angles, areas, or other information for mapmaking, using survey field notes or reference tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce a hand-booked quarry survey to coordinates, then calculate elevations, latitudes and longitudes, acreages and map sheet data for the yearly disturbance map. |
|:---|:---|
| Employer (invented) | Arroyo Crest Materials Company, Riverside, CA |
| To hand over | Excel map data workbook and CSV point file |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Wilson, PLS <swilson@arroyocrestmaterials.com>  
> **To:** Timothy Marshall <tmarshall@arroyocrestmaterials.com>  
> **Cc:** Olivia Ramirez; Christine Chapman  
> **Date:** Tuesday, December 8, 2026, 8:12 AM  
> **Subject:** Cajalco Ridge: 2026 disturbance map data
>
> Timothy,
>
> Earl and Steven finished the year-end limits at Cajalco Ridge last week. The collector was down, so it is all hand booked in FB 412, pp. 31-38. Please reduce the notes and work up the map data for CRQ-DM-26.
>
> I need two files:
>
> 1. An Excel workbook, CRQ-DM-26_map_data.xlsx, with the same three sections as last year's issue (Area Summary, Map Sheet Data, Point List), plus a tab with the reduction of every shot in the book. Show 2025 acres, 2026 acres and change. Keep the formulas live so I can check it.
> 2. A point file, CRQ-DM-26_points.csv, in the same layout as the 2025 file (point, N, E, elevation, description, no header row).
>
> The point list and the point file should hold only the current points: everything on a 2026 limit, including the 2025 points we are holding, plus this year's pit floor shots. Leave out the 2025 points that are no longer on a limit.
>
> Same 1" = 200' sheet as last year, but the pit has moved north, so shift the neatline up 500 feet. The SW corner is now N 2,242,500, E 6,191,000 and the NE corner is N 2,246,500, E 6,197,000.
>
> Follow CS-07 for the method and rounding. Last year's issue, last year's point file and the control list are attached with the field book.
>
> Olivia will plot straight from your files, and Christine will take the acreages for the annual mining report, so I would like them by Friday morning.
>
> Thanks,  
> Susan
>
> Susan Wilson, PLS  
> Survey & Mapping Manager  
> Arroyo Crest Materials Company, Riverside, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CRQ-DM-25\_map\_data\_issued.pdf](inputs/CRQ-DM-25_map_data_issued.pdf) · PDF, 52 KB
- [CRQ-DM-25\_points.csv](inputs/CRQ-DM-25_points.csv) · CSV table, 5 KB
- [CRQ\_control\_list.xlsx](inputs/CRQ_control_list.xlsx) · Excel workbook, 25 KB
- [CS-07\_Field\_Note\_Reduction.pdf](inputs/CS-07_Field_Note_Reduction.pdf) · PDF, 39 KB
- [FB412\_pp31-38.pdf](inputs/FB412_pp31-38.pdf) · PDF, 57 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CRQ-DM-26\_map\_data.xlsx](output/CRQ-DM-26_map_data.xlsx) · Excel workbook, 123 KB
- [CRQ-DM-26\_points.csv](output/CRQ-DM-26_points.csv) · CSV table, 6 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Susan,
>
> The CRQ-DM-26 workbook and point file are ready. Total disturbed is **116.62 acres, up 21.00 from 95.62**. There is one question below to settle before Christine uses the total.
>
> | Area | 2025 ac | 2026 ac | Change |
> |---|---|---|---|
> | A Main pit | 47.18 | 55.99 | +8.81 |
> | B Plant site, net of BX | 20.63 | 24.27 | +3.64 |
> | C Overburden fill | 13.07 | 18.31 | +5.24 |
> | D Settling ponds | 4.13 | 4.13 | 0.00 |
> | E Haul road, 1,115.1 ft | 1.14 | 1.34 | +0.20 |
> | H Topsoil stockpile (new) | 0.00 | 3.11 | +3.11 |
> | **Active (A to E, and H)** | **86.15** | **107.15** | **+21.00** |
> | F West bench, in reclamation | 9.47 | 9.47 | 0.00 |
> | **Total disturbed** | **95.62** | **116.62** | **+21.00** |
> | G East slope, released, not in total | 4.95 | 4.95 | 0.00 |
>
> **Question for you**
> - **Is the old haul road strip still disturbed?** The lower end of the road moved east this year. About 0.22 acre of last year's 40' road, from near old point 1096 to the pad, now falls outside every 2026 limit. The notes don't say whether it was reclaimed or released. I followed the limits on p. 37 and left it out. If it still counts, active becomes 107.37 and the total 116.84.
>
> **Checks**
> - **Backsights:** all five closed within 5".
> - **Check shots:** all five are within 0.08 ft in N, E and elevation, so I held the published 2025 coordinates.
> - **Lat/long conversion:** it matches all six control points to 0.00001". Every held point matches last year's issued latitude and longitude.
> - **Pit:** the lowest floor is 1,103.6 ft (pt 2012) and the highest limit point is 1,358.0 ft (pt 2005), for a depth of 254.4 ft.
>
> **How I read the notes**
> - **Haul road width:** I used 60' on the two legs from 2027 to 2029 and 50' on the rest.
> - **Topsoil stockpile:** I counted it as active because the book calls it that.
> - **Void shot 2047:** it is shown struck through on the Reduction tab and is not used anywhere.
>
> **For Olivia:** the point file has 129 points: 66 held and 63 new, including the four pit floor shots. Everything fits inside the shifted neatline. I left the offset notes out of the point descriptions.
>
> I added two tabs you didn't ask for, Area Calc and Control & Geodetic, so the live formulas can be traced. The issued, prepared and checked lines are blank for you to fill in.
>
> Files are in output/:
> - CRQ-DM-26_map_data.xlsx
> - CRQ-DM-26_points.csv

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

- **Nothing**. Recalculated acreages, map positions and point coordinates all match, the right points were kept or dropped, and both files follow the requested layout. The one wrong remark is a background note that affects no result.
- **Nothing** (counts). The field notes are reduced correctly, the areas and totals add up, and the point file matches the workbook. The one wrong remark is a background note that changes no coordinate or acreage.
- **Nothing**. I recalculated the new points, acreages, road length and map positions from the field book, and they match. Both files agree and follow the request. The one wrong background remark changes no figure anyone will use.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A background note on the Control & Geodetic tab says using a rounded map constant would shift four of last year's points by 0.001 second. Only two shift (1021 and 1059). No delivered coordinate or acreage is affected. *(fact or figure)*

The verdict: The acreages, coordinates, map corners and point file all match an independent rework of the field book, and the formulas are live for checking. The only error is a wrong count in a background note, which changes no result.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every field shot is reduced correctly with live formulas, and the acreages, coordinates and point file all follow from them and agree. | Every field shot is reduced correctly with live formulas, and the acreages, offsets, voided shot and road widening all check out. | Every field shot is reduced correctly with live formulas that carry through to the acreages, map positions and point file. |
| What holds it back | A background note miscounts how many held points a rounded constant would shift, and the wide reduction tab prints very small. | A background note miscounts how many held points shift with a rounded constant, and no short summary explains the year's changes. | No short cover note tells the manager the headline changes, and one background note misstates how many points a rounding choice affects. |
| Why this grade | Both files are ready to use. The traps in the handwritten notes (offsets, changing rod heights, a voided shot, the wider passing bay) were all handled correctly, and the manager can trace every number. Most professionals would slip somewhere. | Independent recalculation matched the acreages and road length. The right points were kept and dropped, and the workbook can be traced from field notes to totals. Most professionals would let at least one real slip through. | The acreages, coordinates and point list are right, and the book's traps (offsets, voided shot, rod heights, two road widths) were all handled. The manager can trace every figure. The only slip is a harmless side note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every field measurement was copied correctly, the calculations follow the company method, and the point file matches the workbook. The acreages follow the crew's recorded limits. The old road question is clearly flagged and needs only Susan's answer.
- **Nothing** (counts). I recalculated every shot, area and map position from the field notes and they all matched. Both files follow the request. The one open question, about an old road strip, is clearly raised with figures for either answer.
- **Nothing**. I recalculated every field shot, area and road length from the field book, and all match. The point file has exactly the right 129 points. The old road strip is a fair question, clearly flagged, with both totals given.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook and point file are sound: every coordinate, acreage and map corner matches an independent recalculation from the field book, and the formulas are live. It also rightly asks whether the abandoned road strip still counts as disturbed. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every shot, offset, rod height, area and road width is reduced correctly with live formulas, and the point file holds exactly the right 129 points. | Every shot, offset, area and coordinate checks out against the field book, with live formulas the surveyor can trace from start to finish. | Every offset, rod height, width and limit is reduced correctly, with live formulas tracing field notes through to acreages. |
| What holds it back | The Reduction and Control & Geodetic tabs are very wide and print too small to check comfortably on paper. | The open question about the old haul road strip appears only in the message, not in the workbook, and the calculation tabs print very small. | The Reduction tab is wide and dense, printing very small, and the old haul road question appears only in the message. |
| Why this grade | I recomputed all the field shots and acreages independently and they matched. The traps in the notes were handled correctly, and the message raises a useful question about the abandoned road strip before the acreage is reported. | An independent recalculation matched all acreages and all 129 points. It handles the offsets, voided shot and road widths correctly, follows the office standard, and flags a real acreage question most technicians would miss. | My recalculated coordinates and acreages matched exactly. Both files follow the requested layout, the formulas can be checked, and it spots an abandoned road strip that could change the reported total, which many technicians would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-reduced every shot on FB 412 pp. 32-36 independently, including rod heights, offsets and combined factor: all 63 new points match the CSV and Point List to 0.01 ft in N and E and 0.1 ft in elevation.
- Backsight closures come to -3", 4", 4", 5" and 5", and the five check shots are within 0.08 ft, as stated.
- Recomputed all areas by coordinates: A 55.99, B net 24.27 (BX 1.12), C 18.31, D 4.13, F 9.47, G 4.95 and H 3.11. All match, the totals of 107.15 and 116.62 add from the rounded values, and the limits do not cross or overlap.
- Haul road leg by leg is 1,115.1 ft and 1.34 ac, with 60' on 2027-2028 and 2028-2029 and 50' elsewhere. This matches p. 34.
- Point order for every area matches FB p. 37, and the 2025 acres match the issued CRQ-DM-25.
- Point list and CSV hold 129 points (66 held, 63 new). The 37 superseded 2025 points, the check shots and void 2047 are all left out. CSV layout matches 2025 and agrees with the Point List.
- Independent Lambert inverse: all 129 points, the neatline corners, the center and the pit centroid match in DMS and decimal degrees. Held points match last year's issued values, and convergence is -0°39'55".
- Neatline corners match the request, and all points fall inside the sheet.
- Lowest floor is 1,103.6 ft (2012), highest limit point is 1,358.0 ft (2005) and depth is 254.4 ft: confirmed.
- Old haul road strip outside the 2026 limits measured by polygon difference: about 0.22 ac, as the message says.
- Recalculated the workbook in LibreOffice: no differences from the stored values, no errors, and formulas are live from the field notes through to the summary.
- Viewed the rendered pages: nothing cut off or overlapping, and 2047 is struck through as described.

Inspector 2:

- Reduced all shots in FB 412 pp. 32-36 independently (HR changes, OUT/IN/L/R offsets, combined factor 0.9999348): every 2026 N, E and elevation in the point file agrees to rounding
- Backsight closures (5" or less) and five check shots (all within 0.08 ft) reproduce as stated
- Recomputed areas with p. 37 point order: A 55.99, B 25.39 less 1.12 = 24.27, C 18.31, D 4.13, F 9.47, G 4.95, H 3.11; all match
- Haul road leg by leg with 60 ft on 2027-2029 and 50 ft elsewhere: 1,115.1 ft and 1.34 ac; matches
- Totals added from rounded areas: active 107.15, total disturbed 116.62, change +21.00; released area G correctly excluded
- Latitude/longitude recomputed with the CS-07 constants for all 129 points, neatline corners, sheet center and pit centroid: all agree to the shown rounding; the 66 held points equal last year's issue
- Sheet convergence -0°39'55", pit centroid, lowest floor 1,103.6 (2012), highest limit 1,358.0 (2005) and depth 254.4 all confirmed
- Point set: 129 points, exactly those on 2026 limits plus four pit floor shots; void 2047, check shots and dropped 2025 points are absent; CSV matches the Point List and the 2025 layout
- Geometry check: old 40 ft road outside all 2026 limits is about 0.22 ac as the message says; no old pit, pad or fill area is lost; no unintended overlaps
- Workbook recalculated in LibreOffice: no errors and no changed values; formulas are live from reduction through to summary
- Page images and field book pages viewed: readable, booked values transcribed correctly, 2047 struck through as stated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2026 areas in ground acres (grid area / 0.9999348 squared / 43,560, point order from FB 412 p. 37): A 55.99; B 24.27 net (gross 25.39 less BX 1.12); C 18.31; D 4.13; E 1.34; F 9.47; G 4.95; H 3.11. Allow 0.01.
   - The work **agrees**
2. Totals: active disturbed (A, B net, C, D, E, H) 107.15 ac; reclamation in progress (F) 9.47 ac; total disturbed 116.62 ac, up 21.00 from 95.62 in 2025. G (4.95 ac, released) is listed but not in the total. Changes: A +8.81, B +3.64, C +5.24, E +0.20, H +3.11 (new), D, F and G 0.00.
   - The work **agrees**
3. Haul road E: centerline 1021, 2025 to 2032, 2045 is 1,115.1 ft ground; 266.2 ft of it (2027 to 2029) is 60 ft wide and the rest 50 ft, giving 1.34 ac.
   - The work **agrees**
4. Sample reduced points (N, E, elev; 0.02 ft tolerance): 2004 (OUT 12) 2245791.02, 6193407.64, 1357.5; 2017 (L 10) 2245717.84, 6194652.08, 1338.4; 2020 (IN 8) 2245400.82, 6194829.86, 1329.4; 2039 (L 5) 2244389.28, 6195322.94, 1272.2; 2057 (R 6) 2243662.11, 6192465.64, 1206.0. Orientation is by inverse between control points; grid distance = horizontal distance x 0.9999348. All five check shots agree with held 2025 points within 0.1 ft.
   - The work **agrees**
5. Neatline lat/long: SW 33°48'55.486" N, 117°28'13.188" W; NW 33°49'35.054", 117°28'13.743"; NE 33°49'35.743", 117°27'02.628"; SE 33°48'56.175", 117°27'02.082". Center (N 2,244,500, E 6,194,000) 33°49'15.616", 117°27'37.910", convergence -0°39'55".
   - The work **agrees**
6. Pit reference position (area centroid of A): N 2245100.08, E 6193946.51, 33°49'21.546" N, 117°27'38.627" W (33.8226516, -117.4607297).
   - The work **agrees**
7. Lowest pit floor 1,103.6 ft (pt 2012); highest point on the pit limit 1,358.0 ft (pt 2005); depth 254.4 ft.
   - The work **agrees**
8. Point list and CSV hold 129 points: 66 held 2025 points and 63 new ones (2001 to 2064 without voided 2047). 37 superseded 2025 points are dropped: 1006-1018, 1047-1051, 1074-1081, 1091-1098, 1111-1113. Check shots are left out.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/22115-compute-2026-quarry-disturbance-map-data/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/22115-compute-map-data-for-west-ponds-update/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
