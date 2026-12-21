# Compute final control coordinates and elevations

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16298 of [Geodetic Surveyors](../../../jobs/17-engineering/17-1022.01-geodetic-surveyors/README.md)

> **O\*NET task:** Calculate the exact horizontal and vertical position of points on the Earth's surface.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-1022.01-geodetic-surveyors/16298-everyday-compute-final-coordinates-for-transmission/README.md).

| What was asked | Compute final positions and elevations for nine survey marks from satellite and leveling data, so engineers can lay out new treatment plant tanks and a sewer. |
|:---|:---|
| Employer (invented) | South Basin Sanitation Districts, Los Angeles, CA |
| To hand over | Excel coordinate workbook and CSV point file |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **SOUTH BASIN SANITATION DISTRICTS**  
> Survey Section, Los Angeles
>
> **MEMORANDUM**
>
> **To:** Scott Ramos, Geodetic Surveyor  
> **From:** Jacqueline Bryant, PLS, Supervising Geodetic Surveyor  
> **cc:** Ravi Duncan; Astrid Ortiz, Design Division  
> **Date:** January 13, 2026  
> **Subject:** Job 2601-014, Compton Creek WRP control: final coordinates and elevations
>
> Compute final positions for the six new control marks, CC-101 through CC-106, and for benchmarks SB 31-14, SB 31-22 and SB 28-09. Field work is complete. Astrid's group will lay out Primary Tanks 9-12 and the Influent Relief Sewer from these values, and the contractor will stake from them.
>
> Follow SS-06, Rev. 4, without exception. Use the held control as issued on January 12. CC-101 through CC-104 take their elevations from the level line. CC-105 and CC-106 were not leveled and take theirs from GNSS and GEOID18.
>
> Deliver two files by noon on Friday, January 16:
>
> 1. **2601-014_Coordinates.xlsx**
>    - First tab: the coordinate sheet, ready to print, for my signature.
>    - Second tab: grid azimuth, grid distance and ground distance for all six lines among CC-101, CC-102, CC-103 and CC-104.
>    - Following tabs: the supporting computations. Show the GNSS adjustment with residuals for every vector, the level reduction and closure, and the GNSS-derived heights. I will check your figures from these tabs, so every value on the sheet must trace to them.
> 2. **2601-014_Points.csv**
>    - The point file for the nine marks.
>
> State one project combined factor for the plant, taken from CC-101 through CC-104. Astrid will put it on the drawings.
>
> Vector V21 stays disabled. Ravi re-observed that line on January 8.
>
> No cover memo or report is needed.
>
> J. Bryant  
> jbryant@southbasinsan.org
>
> **Attachments:** vector file, GNSS log, level file, GEOID18 heights, held control, control sketch, SS-06 Rev. 4

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2601-014\_Control\_sketch.pdf](inputs/2601-014_Control_sketch.pdf) · PDF, 27 KB
- [2601-014\_GEOID18.txt](inputs/2601-014_GEOID18.txt) · text, 1 KB
- [2601-014\_GNSS\_log.xlsx](inputs/2601-014_GNSS_log.xlsx) · Excel workbook, 9 KB
- [2601-014\_Held\_control.pdf](inputs/2601-014_Held_control.pdf) · PDF, 4 KB
- [2601-014\_levels.csv](inputs/2601-014_levels.csv) · CSV table, 6 KB
- [2601-014\_vectors.gps](inputs/2601-014_vectors.gps) · GPS file, 8 KB
- [SS-06\_Control\_computations\_rev4.pdf](inputs/SS-06_Control_computations_rev4.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2601-014\_Coordinates.xlsx](output/2601-014_Coordinates.xlsx) · Excel workbook, 115 KB
- [2601-014\_Points.csv](output/2601-014_Points.csv) · CSV table, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Jacqueline, the coordinate workbook and point file for Job 2601-014 are ready for your check and signature. The plant combined factor, the mean of CC-101 through CC-104, is **1.00004118**. Ground distance is grid distance divided by this factor.
>
> | Mark | Northing (ft) | Easting (ft) | NAVD 88 (ft) | Method |
> |---|---|---|---|---|
> | CC-101 | 1,776,656.713 | 6,489,284.385 | 68.477 | Leveled |
> | CC-102 | 1,776,602.261 | 6,490,663.370 | 66.939 | Leveled |
> | CC-103 | 1,775,282.734 | 6,490,738.581 | 64.595 | Leveled |
> | CC-104 | 1,775,380.228 | 6,489,350.683 | 66.097 | Leveled |
> | CC-105 | 1,770,970.755 | 6,494,512.150 | 55.57 | GNSS |
> | CC-106 | 1,767,000.200 | 6,497,355.380 | 47.00 | GNSS |
> | SB 31-14 | 1,777,434.946 | 6,488,451.886 | 71.348 | Published |
> | SB 31-22 | 1,774,389.122 | 6,491,597.314 | 63.917 | Published |
> | SB 28-09 | 1,765,606.488 | 6,498,842.918 | 57.206 | Published |
>
> **Quality of the work**
> - **GNSS:** I adjusted the 35 enabled vectors with V21 left out. The largest 95% uncertainty is 0.019 ft horizontal and 0.030 ft in ellipsoid height.
> - **Levels:** The line closes by 0.5 mm (0.0016 ft) in 2.53 km.
> - **GNSS heights:** The local correction averages 0.122 ft, and the three benchmarks agree within 0.026 ft. At the four leveled marks, the same method comes within 0.022 ft of the levels.
>
> **Please look at these before you sign**
> 1. **Field record conflict on January 8.** The forward level run has the rod on CC-101 at 08:39–08:55 and on CC-104 at 10:36–10:51. The GNSS log has antennas over both marks at those times. The January 9 backward run alone gives the same elevations within 0.002 ft, so I kept the results. Ravi should explain the times for the file.
> 2. **Variance of unit weight is 2.15.** This is above the expected range of 0.71 to 1.34, so the exported covariances are optimistic. I applied the scaling SS-06 requires, and the stated uncertainties include it.
> 3. **V24 (DR09 to CC-106) has the largest standardized residual, 3.0 in north.** SS-06 sets no rejection limit, so I kept it. Dropping it would move CC-106 by 0.008 ft horizontally and raise its elevation 0.005 ft.
>
> **For Astrid**
> - The combined factor fits the plant, not the sewer. From CC-104 to CC-106, about 11,590 ft, it gives a ground distance about 0.05 ft longer than the factors at those two marks.
> - CC-105 and CC-106 elevations are good to hundredths only. If the sewer grades are tight, those marks should be leveled.
>
> I dated the computation January 13, 2026, the date of your memo. To change it, edit the date cell at the bottom of the Inputs tab. The signature, name, license and date blocks are blank.
>
> The supporting tabs use live formulas from the field data through to the sheet. A separate computation outside the workbook gave the same coordinates, heights and scale factors.
>
> Files are in output/:
> - 2601-014_Coordinates.xlsx
> - 2601-014_Points.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recomputed the positions, elevations, distances and project factor from the raw field files, and all matched. The sheet follows the office standard, prints on one page, traces to its supporting tabs and agrees with the point file.
- **Nothing** (counts). I recomputed the positions, grid factors, uncertainties and level-run totals from the raw field files, and they match the sheet. The disabled measurement stayed out, the district standard was followed, and both files are ready to sign and use.
- **Nothing**. I recalculated the positions, levels and scale factors from the raw field files, and they match the sheet to the last printed digit. The office standard was followed, the point file agrees, and the sheet is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The coordinates, elevations, factors, line distances and uncertainties all match an independent recomputation from the field files. The sheet follows the office standard, its values trace through live formulas, and the point file matches it. No mistakes were found.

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
| What it does best | Every coordinate, elevation, factor and line matches an independent recomputation, and each traces through live formulas back to the raw field data. | Every coordinate, elevation and factor is correct and traces by live formula from the field data to the signature sheet. | Every coordinate, height and factor is right and traces by live formula from the raw field readings to the sheet awaiting signature. |
| What holds it back | The matrix and vector tabs print very small, and the statistical warning about the survey data sits only on a supporting tab. | The vector and matrix tabs print very small, and the notes on the one poorly fitting vector sit off the front sheet. | The weak vector V24 and the failed chi-square test are noted only in small text on the adjustment tab, where a signer could miss them. |
| Why this grade | I recomputed the whole job from the raw files and every figure agreed. It follows the office standard closely, leaves out the bad measurement, and lets the supervisor check everything before signing. Few professionals make it this traceable. | An independent recomputation matched the coordinates, GNSS heights and factors to the last printed place. The office standard is followed, and the supervisor can check every figure from live formulas, which most professionals would not provide. | I recomputed the satellite adjustment independently and the positions, ellipsoid heights and scale factors matched to the last printed digit. The sheet follows the office standard, and the supervisor can check every figure inside the workbook, which few surveyors would provide. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent 3-D least squares of the 35 enabled vectors (V21 out, three reference stations held at Epoch 2017.50): variance of unit weight 2.15425 with 78 degrees of freedom; residuals match the GNSS Adjustment tab.
- Latitude, longitude, ellipsoid height, CCS83 Zone 5 N/E, convergence, and scale, elevation and combined factors recomputed for 9 marks and 3 reference stations: all match to the printed places.
- 95% uncertainties (semi-major axis x 2.448, height x 1.960, scaled by variance of unit weight): all 18 values match.
- Project combined factor from CC-101 to CC-104: 1.00004118, matches and the marks are listed.
- Six lines: grid azimuth, grid distance and ground distance all match.
- Level line reduced from the raw readings: closure 0.00050 m, CC-101 to CC-104 = 68.477, 66.939, 64.595, 66.097 ft, matches. All 72 setups transcribed correctly.
- GNSS-derived heights: mean c = 0.03714 m, CC-105 = 55.57 ft and CC-106 = 47.00 ft, matches.
- Input transcription checked: vectors, covariances, held control, geoid heights, stampings, monuments and point numbers agree with the source files.
- Workbook formulas: sheet values trace by live formula to the support tabs, including the matrix inverse; no error cells.
- Notes tested: chi-square range 0.71 to 1.34, largest standardized residual on V24, and the effect of removing V24 (0.008 ft at CC-106, 0.004 ft or less elsewhere) are all true.
- Point file: PNEZD order, no header, nine marks, descriptions per the Marks tab, values match the sheet, reference stations left out.
- Page images: coordinate sheet is set to one 11 x 17 landscape page with a blank signature and license block; no clipped or overlapping content found.

Inspector 2:

- Re-ran the 3D least-squares adjustment independently from the .gps file (35 vectors, full covariances, V21 left out, DR02/DR05/DR09 held at Epoch 2017.50). DOF 78, v'Wv 168.0315, variance 2.15425: matches, and all 105 ECEF residuals agree to better than 0.0001 mm
- Standardized residuals for every vector, and the V24 note (3.0 in north; CC-106 moves 0.008 ft horizontally and vertically without it): reproduced
- Recomputed latitude, longitude, ellipsoid height and CCS83 Zone 5 northing, easting, convergence and scale factor for 9 marks and 3 reference stations: all match to the printed places
- Elevation and combined factors (R = 20,906,000 ft, ellipsoid height) and project combined factor 1.00004118 from CC-101 to CC-104: match
- 95% uncertainties (semi-major axis x 2.448, height x 1.960, scaled by the variance of unit weight): match
- Level reduction from the raw CSV (72 setups, both runs, length-proportional closure): closure +0.0016 ft; 68.477, 66.939, 64.595 and 66.097 all match
- GNSS heights (three benchmark corrections, unweighted mean 0.1219 ft): CC-105 55.57 and CC-106 47.00 match
- Six line azimuths, grid distances and ground distances: all match
- Input transcription: vectors, covariances and level readings compared with the source files by code, held control, geoid heights, stampings and monuments compared by reading: no differences
- Points CSV: PNEZD order, no header, nine marks, point numbers and descriptions as in the Marks tab, values equal to the sheet
- Full recalculation in LibreOffice: no errors and no changed values; sheet figures trace by formula to the supporting tabs
- Page images and print setup: coordinate sheet is one 11 x 17 landscape page, SS-06 section 6 heading, columns and blank signature block present, nothing clipped or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GNSS adjustment: 35 enabled vectors (V21 disabled), 105 observations, 27 unknowns, 78 degrees of freedom, with DR02, DR05 and DR09 held at Epoch 2017.50. Standard error of unit weight is about 1.468, so the uniform covariance scale is about 2.154.
   - The work **agrees**
2. CCS83 Zone 5, US survey ft (N, E; tolerance about 0.002 ft): CC-101 1776656.713, 6489284.385; CC-102 1776602.261, 6490663.370; CC-103 1775282.734, 6490738.581; CC-104 1775380.228, 6489350.683; CC-105 1770970.755, 6494512.150; CC-106 1767000.200, 6497355.380. Benchmarks: SB 31-14 1777434.946, 6488451.886; SB 31-22 1774389.122, 6491597.314; SB 28-09 1765606.488, 6498842.918. From the adjusted geocentric coordinates through GRS 80 and the Lambert projection.
   - The work **agrees**
3. Geodetic positions (lat N, lon W, ellipsoid height m): CC-101 33 52 26.82466, 118 14 18.41008, -14.573; CC-102 33 52 26.31807, 118 14 02.05471, -15.037; CC-103 33 52 13.26686, 118 14 01.12638, -15.751; CC-104 33 52 14.19906, 118 14 17.58794, -15.307; CC-105 33 51 30.69666, 118 13 16.26377, -18.530; CC-106 33 50 51.48002, 118 12 42.45196, -21.164.
   - The work **agrees**
4. Leveled NAVD 88 elevations: CC-101 68.477 ft, CC-102 66.938 or 66.939 ft (unrounded 66.9385), CC-103 64.595 ft, CC-104 66.097 ft. Forward and backward means are summed from SB 31-14 (71.348 ft) to SB 31-22 (63.917 ft); closure is about 0.5 mm over 2.53 km, spread by section length.
   - The work **agrees**
5. GNSS-derived NAVD 88 elevations: CC-105 55.57 ft, CC-106 47.00 ft. The local correction is +0.0343 m at SB 31-14, +0.0423 m at SB 31-22 and +0.0348 m at SB 28-09, mean +0.0371 m, applied to h - N.
   - The work **agrees**
6. Project combined factor for the plant is 1.00004118, the mean of CC-101 1.00004060, CC-102 1.00004071, CC-103 1.00004178 and CC-104 1.00004164. Ellipsoid heights are negative, so elevation factors exceed 1. Other combined factors: CC-105 1.00004538, CC-106 1.00004874. Convergence is negative at every mark, for example -0 08 09 at CC-101.
   - The work **agrees**
7. Plant lines (grid azimuth; grid ft; ground ft): 101-102 92 15 41; 1380.060; 1380.004. 101-103 133 22 31; 2000.626; 2000.544. 101-104 177 01 37; 1278.206; 1278.153. 102-103 176 44 16; 1321.669; 1321.614. 102-104 227 02 54; 1793.464; 1793.390. 103-104 274 01 06; 1391.318; 1391.260. Ground is shorter than grid because the combined factor exceeds 1.
   - The work **differs, and the work is right**: Differences of 0.001 ft and 1 second; the work uses unrounded coordinates, as SS-06 section 1.3 requires.
8. 95% uncertainty for the new marks is 0.014 to 0.016 ft horizontal and 0.022 to 0.025 ft in ellipsoid height, from the scaled covariance of the constrained adjustment with multipliers 2.448 and 1.960.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
