# Compute map data for West Ponds update

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 22115 of [Surveying and Mapping Technicians](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/README.md)

> **O\*NET task:** Calculate latitudes, longitudes, angles, areas, or other information for mapmaking, using survey field notes or reference tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/22115-everyday-compute-2026-quarry-disturbance-map-data/README.md).

| What was asked | Reduce survey field notes for four evaporation ponds and compute the coordinates, latitudes and longitudes, dike bearings, angles, acreages and grid ticks for the updated map. |
|:---|:---|
| Employer (invented) | Oquirrh Basin Minerals Company, Salt Lake City, UT |
| To hand over | Excel workbook of map data and CSV point file for CAD |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **Work order SM-26-1187**
>
> **Title:** West Ponds map, 2026 update: compute map data  
> **Opened:** Mon 11/16/2026, 8:12 AM  
> **Requested by:** Grace Daniels, PLS, Chief Surveyor (grace.daniels@oquirrhbasinminerals.com)  
> **Assigned to:** Mapping technician, Survey & Mapping, Salt Lake City  
> **Due:** Thu 11/19/2026, noon  
> **Job:** WP-26-04
>
> Bradley's crew finished locating the W-4 to W-7 dikes last week, after the summer regrade. I need the notes reduced and the map data computed for sheet WP-1.
>
> Follow SM-07 for content, rounding and tabs. Hand over:
>
> 1. `WP-1_map_data_2026.xlsx`: reduction, points with lat/long, dike courses and curve data, interior angles, gross and net acreage against 2025, graticule.
> 2. `WP-1_points_2026.csv`: CAD import file.
>
> Sheet WP-1 is 1" = 500'. Neatline limits, grid:
>
> - N 7,440,500 to 7,450,500
> - E 1,325,000 to 1,337,000
>
> Kai Grant loads the CSV and places the tables and graticule Thursday afternoon, so the numbers go on the map as you give them. Lorraine Zhou takes the net acres straight off the Acreage tab for the State mineral lease report. Where a pond changed by more than 1 acre from 2025, put a few words in that row saying why. She will be asked.
>
> D-3 and D-4 moved this summer. The other dikes were only bladed, so their points should land close to 2025.
>
> I check and sign before it goes out. Keep formulas live where you can.
>
> **Attachments**
>
> - FB-118_p22-25_West_Ponds.pdf
> - SBM_control_West_Ponds.pdf
> - West_Ponds_dike_schedule_2026.xlsx
> - West_Ponds_acreage_2022-2025.xlsx
> - SM-07_Pond_Map_Data_Standard.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FB-118\_p22-25\_West\_Ponds.pdf](inputs/FB-118_p22-25_West_Ponds.pdf) · PDF, 67 KB
- [SBM\_control\_West\_Ponds.pdf](inputs/SBM_control_West_Ponds.pdf) · PDF, 37 KB
- [SM-07\_Pond\_Map\_Data\_Standard.docx](inputs/SM-07_Pond_Map_Data_Standard.docx) · Word document, 38 KB
- [West\_Ponds\_acreage\_2022-2025.xlsx](inputs/West_Ponds_acreage_2022-2025.xlsx) · Excel workbook, 7 KB
- [West\_Ponds\_dike\_schedule\_2026.xlsx](inputs/West_Ponds_dike_schedule_2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WP-1\_map\_data\_2026.xlsx](output/WP-1_map_data_2026.xlsx) · Excel workbook, 57 KB
- [WP-1\_points\_2026.csv](output/WP-1_points_2026.csv) · CSV table, 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Grace,
>
> The West Ponds notes are reduced and the WP-1 map data is ready for your check. The workbook has the six SM-07 tabs with live formulas, and the CSV has 28 located points.
>
> | Pond | 2025 gross | 2026 gross | Change | 2025 net | 2026 net | Change |
> |---|---|---|---|---|---|---|
> | W-4 | 378.17 | 378.17 | 0.00 | 371.66 | **371.66** | 0.00 |
> | W-5 | 350.73 | 356.68 | +5.95 | 343.07 | **348.18** | +5.11 |
> | W-6 | 360.54 | 360.54 | 0.00 | 352.67 | **352.67** | 0.00 |
> | W-7 | 322.44 | 317.42 | -5.02 | 314.51 | **307.99** | -6.52 |
> | Total | 1,411.88 | 1,412.81 | +0.93 | 1,381.91 | **1,380.50** | -1.41 |
>
> **Why W-5 and W-7 changed** (also in those rows for Lorraine)
> - **W-5:** The D-3 angle point (404) moved about 140 ft east, which enlarged the pond. The wider rebuilt dike takes back 0.84 ac at brine level.
> - **W-7:** The D-4 curve was flattened from about 1,250 ft to 1,600 ft radius, which cuts off the southeast corner. The wider rebuilt dike takes another 1.50 ac.
> - **Basis for "wider":** The 2025 sections for D-3 and D-4 weren't in the package. I inferred the widening from last year's net acres and the 2026 schedule. Pond Operations can confirm it if Lorraine is pressed.
>
> **Checks**
> - **Backsight:** All three setups used SBM-34, the PK nail on the dike pad. Measured distances agree with control within 0.01 ft, so there is no sign it moved in the regrade.
> - **Unmoved points:** Every point outside the D-3 and D-4 changes is within 0.08 ft of 2025.
> - **Point 406:** The two ties agree within 0.03 ft, so I used the mean.
> - **Acreage method:** Run on the 2025 points, it reproduces last year's gross for all four ponds, and net for W-4 and W-6, to 0.01 ac.
>
> **Choices to confirm**
> - The mean backsight uses the opening direct and reverse readings. The closing shots, 1" to 2" off zero, are a check only.
> - Interior angles are differences of the published bearings, so each pond closes exactly. A few differ by 1" from the unrounded angle.
> - Graticule ticks are the 20 points where 30" parallels and meridians cross. Neatline edge crossings aren't listed.
>
> **Don't take elevations from these notes yet.** The zeniths put SBM-34 about 0.8 to 1.0 ft above its control elevation from all three setups, after curvature and refraction. This doesn't affect the horizontal positions. The net acres use the crest elevations in the dike schedule.
>
> The "Computed by" and "Checked by" lines on the Reduction tab are blank for signature.
>
> Files are in output/:
> - WP-1_map_data_2026.xlsx
> - WP-1_points_2026.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the positions, dike lengths, angles, acreages and map grid, and they hold up. The one confirmed fault is a tenth of a foot in a 6,967-foot dike total, which still matches its listed parts and changes no decision.
- **Nothing** (counts). Points, acreages, angles and grid ticks follow the standard and agree with the control sheet and last year's figures. One dike total is a tenth of a foot high from adding rounded lengths, which changes nothing anyone does.
- **Nothing**. An independent recalculation matched the points, curve and acreages, and the acreage changes are explained. The one fault, a tenth of a foot in a 6,967-foot dike total, matches its listed parts and affects nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The total length of dike D-4 is given as 6,967.3 ft because three already-rounded lengths were added. The unrounded lengths add to 6,967.23 ft, so it should read 6,967.2 ft. *(fact or figure)*

The verdict: The coordinates, pond acreages, curve data, angles and map grid all hold up when recalculated from the field notes, and the acreage changes are clearly explained. The only flaw is a harmless 0.1 ft rounding slip in one dike's total length.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every coordinate, bearing, acreage and graticule figure traces through live formulas to the field notes, with checks against control, 2025 points and 2025 acreage. | Every figure runs by live formula from field reading to map value, with checks against the control marks and the 2025 points. | Every point runs in live formulas from field reading to grid coordinate, and the results are checked against control marks and 2025 figures. |
| What holds it back | The D-4 total length is 0.1 ft high because rounded course lengths were added, and the wide working tables are dense to check. | One dike total is 0.1 ft high from adding rounded lengths, and the working columns are dense for a checker to read. | The total length of dike D-4 adds already-rounded lengths, so it reads 0.1 ft too long. |
| Why this grade | All the requested tables and the import file are there and correct, including the tricky curve, offset and voided-shot steps. Acreage changes are clearly explained, and the only slip is a tenth of a foot. | It follows the company standard throughout, avoids the traps in the field notes, and gives lease acreage with clear reasons for change. The only confirmed slip is a tenth of a foot in one total. | Everything requested is there and correct, including the lease acreage and the reasons it changed. It avoids the traps in the field notes and adds checks most technicians would skip. The only slip is a harmless tenth of a foot. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-reduced every shot in FB-118 independently (D/R means, mean backsight correction, slope to horizontal, combined factor 0.99982824): all 28 points match the CSV and Points tab to 0.01 ft
- Voided first shot on 404 is excluded; the two ties to 406 differ by 0.026 ft and are correctly meaned
- Field readings, control coordinates and BS checks on the Reduction tab match the field book and control sheet
- Lat/long recomputed with pyproj (Utah Central, NAD 83): all points agree within rounding at 8 decimals, and the four control marks reproduce the control sheet
- CSV: header, 28 rows, descriptions, signs and decimals meet SM-07 and agree with the Points tab
- Courses: lengths, the dike order from the schedule and totals are consistent; D-4 total is the sum of rounded courses (6,967.3 against 6,967.23 unrounded), an acceptable convention
- Curve C1 recomputed: R 1,599.9 ft, delta 90°31'23", arc 2,527.8 ft; the near-tangent claim holds (44" and 51" off)
- Interior angles: every pond closes to its theoretical sum; the PI is used for W-7 as SM-07 requires
- Offsets recomputed from the dike schedule and brine levels for all ponds: all correct
- Gross acreage recomputed by separate polygon code: 378.17, 356.68, 360.54, 317.42, all match
- Net acreage recomputed: 371.66, 348.18, 307.99 match; W-6 formulas traced to 352.67, and my buffer method differed by 0.01 only from trimming at the reflex corner 414
- 2025 points run through the same method: gross for all ponds and net for W-4 and W-6 reproduce the 2025 figures as claimed; 2025 curve radius is 1,250 ft as stated
- 2025 figures, changes, totals and the reasons given for W-5 and W-7 checked against the inputs: correct
- Graticule: all 20 ticks inside the neatline are present and match pyproj to 0.1 ft; the four corners match to 0.01"
- Convergence at sheet center -0°42'55.4" confirmed, and the true north direction note is right
- Recalculated the workbook in LibreOffice: no errors and no changed values; formulas are live
- All ten page images viewed: nothing cut off, overlapping or unreadable

Inspector 2:

- Field entries: all 58 angle/zenith/distance sets on the Reduction tab match Field Book 118 pp. 23-25. The voided first shot on 404 is excluded.
- Control: inversing the marks agrees with the measured backsights within 0.01 ft. My own Lambert projection reproduces the control sheet lat/longs and convergences.
- Reduction: independent recomputation of all 28 points (D/R mean, backsight correction, project combined factor) matches the workbook to 0.01 ft.
- Point 406: the two ties differ by 0.026 ft, so meaning them is right under SM-07. The mean is correct.
- Lat/long: all 28 points match my inverse projection to 0.001" on the Points tab and to 8 decimals in the CSV.
- CSV: header, 28 rows, west longitude negative, field book descriptions, plain ASCII. All agree with the Points tab.
- Courses: all bearings and ground lengths recomputed and agree. The D-4 total is 6,967.3 as the sum of its rounded courses, against 6,967.23 unrounded. This is a rounding convention, not an error.
- Curve C1: radius 1,599.9, delta 90-31-23, arc 2,527.8, chord 2,272.9, S 50-52-05 W all confirmed. The within-1-minute tangency note is true.
- Interior angles: all four ponds recomputed, including W-7 with the PI. Differences are at most 1" from using rounded bearings, and the sums close.
- Gross acres: 378.17, 356.68, 360.54 and 317.42 confirmed independently, including the curve segment.
- Net acres: 371.66, 348.18, 352.67 and 307.99 confirmed using the schedule offsets, a concentric curve and the 0.78 ac pad deduction. Total is 1,380.50.
- 2025 comparison: prior figures copied correctly and changes are right. The same method on the 2025 points reproduces the 2025 gross for all ponds and the net for W-4 and W-6, as claimed.
- Reasons for change: 404 moved 140.7 ft east, the 2025 curve radius is 1,250 ft, and the 0.84 and 1.50 ac splits all check.
- Graticule: all 20 ticks inside the neatline are present and correct to 0.1 ft. The four corners, the center convergence of -0-42-55.4 and the true-north direction are right.
- Workbook: full recalculation in LibreOffice gave no changed values and no errors. Formulas are live and trace correctly. All six required tabs are present.
- Page images: 9 of the 10 views pages were covered by image or cell text, with no unreadable or overlapping content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Net acreage 2026 (ground): W-4 371.66, W-5 348.18, W-6 352.67, W-7 307.99, total 1,380.50 (tolerance about 0.03 ac). Each centerline offset inward by half crest width + slope x (crest elev - brine elev), offset lines intersected, and PS-2 pad (0.78 ac) deducted from W-5.
   - The work **agrees**
2. Gross acreage 2026 (ground, with curve segment): W-4 378.17, W-5 356.68, W-6 360.54, W-7 317.42, total 1,412.81. Grid area divided by the combined factor 0.99982824 squared; grid acres would be about 0.13 ac low per pond.
   - The work **agrees**
3. Change from 2025: W-5 +5.95 gross / +5.11 net because D-3 was realigned outward at point 404 (about 141 ft east); W-7 -5.02 gross / -6.52 net because the D-4 curve was flattened from about 1,250 ft to 1,600 ft radius, cutting the corner, and the dike was widened. W-4 and W-6 are within 0.01 ac.
   - The work **agrees**
4. Sample points from mean D/R angles, backsight correction and ground-to-grid distance: 401 N 7,449,251.60 E 1,327,396.28, lat 40-45-52.683 N, long 112-37-47.926 W; 404 (voided shot ignored) N 7,446,258.74 E 1,335,511.20, lat 40-45-24.113, long 112-36-01.999; 406 (mean of two ties 0.03 ft apart) N 7,444,979.71 E 1,331,047.69, lat 40-45-10.930, long 112-36-59.786. 28 located points in all; allow 0.03 ft.
   - The work **agrees**
5. D-4 curve through 411-412-413, ground: radius 1,599.9 ft, delta 90-31-23, arc 2,527.8 ft, chord 2,272.9 ft, chord bearing S50-52-05W from 413 to 411. Total D-4 length 6,967.2 ft; D-3 total 3,621.4 ft.
   - The work **differs, and the work is wrong**: Curve data and D-3 agree; D-4 total shows 6,967.3 because rounded lengths were summed; unrounded sum is 6,967.23.
6. Interior angle sums close exactly: W-4 540, W-5 540, W-6 720, W-7 360 degrees. Samples: 401 in W-4 95-56-02; 404 in W-5 163-44-30; 414 in W-4 168-37-23 and in W-6 191-22-37; W-7 PI 89-30-12 (a few seconds of variation is normal).
   - The work **agrees**
7. Graticule has 20 ticks: latitudes 40-44-30, 40-45-00, 40-45-30 and 40-46-00 by longitudes 112-36-00 to 112-38-00 at 30 seconds. Sample: 40-45-00 N, 112-37-00 W is N 7,443,873.8 E 1,331,017.4. Convergence at the sheet center (N 7,445,500 E 1,331,000) is about -0-42-55.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
