# Compute 2026 quarry disturbance map data

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 22115 of [Surveying and Mapping Technicians](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/README.md)

> **O\*NET task:** Calculate latitudes, longitudes, angles, areas, or other information for mapmaking, using survey field notes or reference tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/22115-everyday-compute-2026-quarry-disturbance-map-data/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Reduce a hand-booked quarry survey to coordinates, then calculate elevations, latitudes and longitudes, acreages and map sheet data for the yearly disturbance map. |
|:---|:---|
| Employer (invented) | Arroyo Crest Materials Company, Riverside, CA |
| To hand over | Excel map data workbook and CSV point file |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Susan,
>
> The CRQ-DM-26 workbook and point file are ready for your check. Total disturbed is 116.62 acres, up 21.00 from 2025. **Please settle one question before Christine uses the acreages.**
>
> **Old haul road, 0.22 acre.** The lower end of the haul road moved east this year. The part of last year's road from about 1096 to the new pad edge is now outside every 2026 limit, and the field book doesn't mention it. I followed the limits on p. 37, so it is not in the totals. CS-07 keeps ground in the disturbed total until it is released, so it may belong there. Adding it would make the total 116.84 acres. There is a note under the Area Summary to delete once you decide; the figures are at the end of the Area Calc tab.
>
> | Area | 2025 acres | 2026 acres | Change |
> |---|---|---|---|
> | A Main pit | 47.18 | 55.99 | +8.81 |
> | B Plant site, net of cultural site | 20.63 | 24.27 | +3.64 |
> | C Overburden fill | 13.07 | 18.31 | +5.24 |
> | D Settling ponds | 4.13 | 4.13 | 0.00 |
> | E Haul road | 1.14 | 1.34 | +0.20 |
> | H Topsoil stockpile (new) | 0.00 | 3.11 | +3.11 |
> | **Active disturbed** | **86.15** | **107.15** | **+21.00** |
> | F West bench, in reclamation | 9.47 | 9.47 | 0.00 |
> | **Total disturbed** | **95.62** | **116.62** | **+21.00** |
> | G East slope, released (not in total) | 4.95 | 4.95 | 0.00 |
>
> - **Field checks:** All five backsights closed within 5". The five check shots agree with last year's coordinates within 0.08 ft horizontally and 0.02 ft vertically.
> - **Pit:** The lowest floor is 1,103.6 ft (pt 2012) and the highest limit point is 1,358.0 ft (pt 2005), for a depth of 254.4 ft.
> - **Haul road:** It is figured at 50 ft wide, and 60 ft from 2027 to 2029, as taped. Length is 1,115.1 ft.
> - **Points:** Both files hold the same 129 points, and all of them fall inside the new neatline. Shot 2047 was voided in the book, so it appears only in the reduction.
> - **2025 figures:** Last year's acreages recompute to the issued values from last year's point file.
> - **Latitude and longitude:** The conversion matches all six control points. Held points show the same values as last year's issue.
>
> I added three supporting tabs so you can trace the formulas: Area Calc, Lat-Long Calc and Control. Blue figures are typed inputs. The issued, prepared and checked blanks are left for you to fill in.
>
> Files are in output/:
> - CRQ-DM-26_map_data.xlsx
> - CRQ-DM-26_points.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the points and acreages from the field book and they match. The point file holds exactly the points asked for, in last year's layout. One leftover strip of old road is clearly flagged.
- **Nothing** (counts). Every field shot is worked out correctly, the acreages follow the field book's limits, and the point file matches the list. A small strip of old road is openly flagged rather than hidden, so both files can be used.
- **Nothing**. I reworked every field shot, area and road length independently and they all matched. The point file holds exactly the right points. The one open question, a strip of old road, is clearly flagged and left out of the totals.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook and point file are correct and ready to use: every coordinate, acreage and map figure matched an independent recalculation from the field book. It also usefully flags 0.22 acre of old haul road that falls outside this year's limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every shot is reduced correctly with live formulas, including offsets, the voided shot, check shots and road widths, and the acreages follow through cleanly. | Every coordinate, elevation and acreage matches an independent recalculation from the field book, with live formulas the manager can trace. | Every field shot is reduced correctly with live formulas, so coordinates, acreages and the point file all agree and can be checked. |
| What holds it back | The 0.22 acre of old haul road outside the limits gets only a short note, with no recommendation on how to treat it. | The abandoned 2025 haul road question gets only a terse note, with no clear recommendation on whether to count the 0.22 acre. | The abandoned haul road question is a brief note with its detail buried at the bottom of a dense calculation tab. |
| Why this grade | The acreages, coordinates and point file are right and match each other, so both users can work straight from them. The manager can trace every figure, and it flags leftover road ground most technicians would miss. | I recalculated all points and areas from the field notes and they matched. Offsets, the voided shot and road widths were handled correctly, both files are ready to use, and it flags leftover road ground most would miss. | I recomputed the field shots independently and all matched. Offsets, rod heights, the voided shot and road widths were handled correctly, both files agree, and it flags leftover road ground most technicians would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced every shot in FB 412 pp. 32-36 independently: all 2026 points agree within rounding, including the OUT, IN, L and R offsets and the 6.50, 7.00 and 8.00 rod heights
- Backsight closures (-3" to +5") and the five check-shot differences (largest 0.08 ft) match my own values
- Recomputed all areas in field-book point order: A 55.99, B 24.27 net, C 18.31, D 4.13, F 9.47, G 4.95, H 3.11. All match
- Haul road leg by leg at 50 ft, with 60 ft from 2027 to 2029: 1,115.1 ft and 1.34 ac. Matches
- Totals: active 107.15, total disturbed 116.62, change +21.00. They add from the rounded areas; the 2025 column matches the issued sheet
- Lat/long conversion proved on all six control points; neatline corners, sheet center, pit centroid and all 129 points match
- Convergence -0°39'55", lowest floor 1,103.6 (2012), highest limit 1,358.0 (2005) and depth 254.4 ft all match
- Point set: exactly the 129 expected points; void 2047, the check shots and the retired 2025 points are left out
- CSV and Point List tab agree on every point; CSV layout matches the 2025 file with no header row
- Open-item note of 0.22 ac of old haul road outside the 2026 limits: polygon overlay gives 0.219 ac, so it is correct
- Full recalculation in LibreOffice: no cell values changed and no errors; formulas are live from the reduction through to the summary
- Viewed page images of the summary, map sheet, point list, reduction and area calc tabs: legible, nothing cut off

Inspector 2:

- Compared all 79 booked shots (HR, Hz, zenith, slope distance) in the Reduction tab with FB 412: no mismatches
- Independently reduced every shot, including the OUT/IN/L/R offsets and the combined factor: all 2026 N, E and elevations agree to rounding
- Backsight closures and five check shots recomputed: all match, within 15 seconds and 0.3 ft
- Areas A to H recomputed from coordinates: 55.99, 24.27 net, 18.31, 4.13, 1.34, 9.47, 4.95, 3.11; active 107.15 and total 116.62 all agree
- Haul road recomputed leg by leg with 60 ft width from 2027 to 2029: 1,115.1 ft and 1.34 ac agree
- Lat/long recomputed for all 129 points, the neatline corners, center and pit centroid: all agree; conversion reproduces all six control points
- Sheet convergence -0°39'55", pit centroid, lowest floor 1,103.6 (2012), highest limit 1,358.0 (2005) and depth 254.4 ft all agree
- Point membership checked against the FB p. 37 limits plus four pit floor shots: 129 points, none missing or extra, void and check shots excluded
- CSV compared with the Point List and with the 2025 file layout: values, descriptions and no-header format agree
- 2025 acres checked against the issued CRQ-DM-25: all agree
- Open item of 0.22 ac of old haul road outside the 2026 limits tested by polygon overlay: 0.22 ac confirmed
- Formulas traced as live from field notes to summary; no error cells, and the rendered pages viewed were legible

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
