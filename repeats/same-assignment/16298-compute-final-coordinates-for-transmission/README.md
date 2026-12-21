# Compute final coordinates for transmission line control

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16298 of [Geodetic Surveyors](../../../jobs/17-engineering/17-1022.01-geodetic-surveyors/README.md)

> **O\*NET task:** Calculate the exact horizontal and vertical position of points on the Earth's surface.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-1022.01-geodetic-surveyors/16298-everyday-compute-final-coordinates-for-transmission/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Adjust a satellite survey network and produce final map coordinates and elevations for ten new survey marks along a power line route. |
|:---|:---|
| Employer (invented) | Suwannee & Gulf Power Company, Tallahassee, FL |
| To hand over | Completed Excel control coordinate form and CSV point file |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **2 minutes**, so 99.6% of a person's time is saved (three judges: 2 minutes, 2 minutes, 2 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **LTW control, Line 47 rebuild: yours from here**
>
> Mon 12 Jan 2026
>
> Sorry, typing this between outage meetings, and I'm in Perry the rest of the week. I got the Line 47 (Lake Talquin-Woodville) static processed Friday and that's as far as I got. I need you to take it from baselines to final coordinates.
>
> Ten new marks, L101 to L110, in five pairs. Three CORS, four NGS bench marks, 42 vectors over six sessions, 6-8 Jan. Floyd's crew did a nice job, and I've been through the baselines. The one float file is already commented out, so leave it out.
>
> What I need back:
>
> 1. The TS-41 form filled in, all four tabs, as .xlsx. Call it `LTW_TS-41.xlsx`.
> 2. The point file for the data collectors, `LTW_PNEZD.csv`.
>
> Section 4 of TSS-04 is in the folder. Do it that way: Runs A, B, C, same as always. Use LKTQ for Run A.
>
> For the NAVD 88 run hold J 352, K 297 and D 354. Don't hold W 312. Something has hit that headwall and it's leaning (see Floyd's log). Carry it as a check so we have a number on how far it's moved.
>
> GEOID18 values are already pulled for every point, so no need to look those up. CORS sheets and bench mark datasheets are together in one text file.
>
> Janice Yazzie reviews and signs, so leave the PSM line blank for her. Put yourself down as computed by. After that it goes to Juan Thomas for line design, and to Linh Carr, who sends it to the LiDAR contractor for the corridor flight. Floyd's crew loads the csv Thursday to start setting ground panels, so Janice needs both files by end of day Wednesday.
>
> Thanks, I owe you one.
>
> Kwame Phillips  
> Transmission Survey & Geomatics, Tallahassee  
> kwame.phillips@suwanneegulfpower.com
>
> Folder:
> - LTW_vectors_2026-006-008.gps
> - NGS_control_LTW.txt
> - LTW_GEOID18.txt
> - LTW_occupation_log.xlsx
> - LTW_network_sketch.pdf
> - TSS-04_section4_control_computation.pdf
> - TS-41_control_form_BLANK.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LTW\_GEOID18.txt](inputs/LTW_GEOID18.txt) · text, 2 KB
- [LTW\_network\_sketch.pdf](inputs/LTW_network_sketch.pdf) · PDF, 28 KB
- [LTW\_occupation\_log.xlsx](inputs/LTW_occupation_log.xlsx) · Excel workbook, 9 KB
- [LTW\_vectors\_2026-006-008.gps](inputs/LTW_vectors_2026-006-008.gps) · GPS file, 9 KB
- [NGS\_control\_LTW.txt](inputs/NGS_control_LTW.txt) · text, 15 KB · marked "simulated" for this repository
- [TS-41\_control\_form\_BLANK.xlsx](inputs/TS-41_control_form_BLANK.xlsx) · Excel workbook, 10 KB
- [TSS-04\_section4\_control\_computation.pdf](inputs/TSS-04_section4_control_computation.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LTW\_PNEZD.csv](output/LTW_PNEZD.csv) · CSV table, 1 KB
- [LTW\_TS-41.xlsx](output/LTW_TS-41.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Kwame,
>
> The TS-41 is filled in on all four tabs, and the point file is ready for the data collectors. Both are ready for Janice, except for the computed-by name. I worked to TSS-04 Section 4 throughout, and all 42 vectors went in with none rejected.
>
> | Run | Held | Degrees of freedom | Reference variance | Scalar |
> |---|---|---|---|---|
> | A | LKTQ | 78 | 7.866 | 1.000 |
> | B | Three CORS | 84 | 1.072 | 7.866 |
> | C | J 352, K 297, D 354 | 84 | 1.013 | 7.866 |
>
> **New marks:** At 95 percent, the largest values are 0.004 m horizontal, 0.007 m ellipsoid height and 0.006 m NAVD 88. These come from the adjustment only, as 4.5 requires. They leave out GEOID18 error, which is about 0.02 to 0.026 m on your geoid printout. Juan and Linh should know that before quoting the heights as absolute.
>
> **Held bench marks:** All three agree with Run B (ellipsoid height minus N) within 5 mm, so your choice of holds looks sound.
>
> **W 312:** It comes out at 21.407 m against 21.458 m published, so it is **0.051 m (0.17 ft) low**.
> - The two sessions agree within 1 mm. But both used the same short-tripod height, so they would not catch a wrong HI.
> - The number is vertical only. The published horizontal position is scaled from a map, so there is nothing to measure sideways movement against.
> - I marked it CHECK and added "DO NOT USE for vertical control" in Remarks. The csv carries today's height, 70.23 ft, not the published 70.40.
>
> **Before it goes out**
> 1. **Computed by:** I left the name blank and dated it 12 Jan 2026. Please have the name filled in before Janice signs. Her PSM line is blank.
> 2. **Floyd's crew:** The csv is SPCS 83 Florida North grid, in US survey feet, with no header. Set the collectors to US survey feet. International feet would shift eastings by about 4 ft and northings by about 1 ft. Ground distances for the pairs are on the Pairs tab.
>
> **Choices I made**
> - I held the CORS at their published latitude, longitude and ellipsoid height. The sheet XYZ values differ by less than 1 mm from rounding.
> - D 354 uses N = -27.711 from your GEOID18 file. Its datasheet shows -27.712.
>
> Files are in output/:
> - LTW_TS-41.xlsx
> - LTW_PNEZD.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. I recomputed the coordinates, heights, accuracies and pair distances, and they match. The damaged bench mark is handled as asked. Only the preparer's name is missing, and the official record needs it before Janice signs.
  - Enter the name of the person responsible for the computation on the "Computed by" line of the control form, which now shows only a blank and a date. (2 minutes)
- **2 minutes** (counts). I recomputed the whole survey independently, and every coordinate, height, accuracy figure and point-file entry matched. Only the name of who did the computation is missing, and the signed official record needs it.
  - Enter the name of the person responsible for the computation on the blank "Computed by" line of the control form, before the reviewer signs it. (2 minutes)
- **2 minutes**. I recomputed the whole survey independently, and the coordinates, heights, accuracies and point file all match. Only the name of whoever did the computation is missing from the official form, and it was specifically asked for.
  - Enter the name of the person responsible for the computation on the "Computed by" line of the control form, which now shows only a blank and a date. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "Computed by" line on the control form has a blank underscore and a date, with no name. The preparer was told to enter themselves there, so the official record does not say who did the computation and must be completed before issue. *(missing)*

The verdict: The survey computation is sound: recomputing it from the raw measurements reproduced the coordinates, heights, accuracies and pair distances, and the point file matches the form. The one fault is that the form does not name who did the computation, as the request required.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All three adjustment runs, coordinates, heights, accuracies, factors, pairs and residuals match an independent recomputation to the last digit shown. | All three adjustment runs, the coordinates, heights, accuracies and residuals match an independent recomputation to rounding, following the company standard exactly. | All three adjustment runs, coordinates, heights, factors and accuracies match an independent recomputation to within rounding, and follow the company standard. |
| What holds it back | The "Computed by" line is blank although the preparer was told to enter a name, so the form needs completing before issue. | The "Computed by" line has a blank where the preparer's name was specifically requested, so the form must be completed before signing. | The "Computed by" line is left as a blank underscore, though the preparer was told to enter themselves, and nothing flags it. |
| Why this grade | I reran the whole adjustment and every published figure checks. The damaged bench mark is correctly flagged with its 0.051 m movement, and the crew's point file is ready to load. The missing preparer name takes seconds to fix. | I recomputed the survey and every checked coordinate, height and accuracy figure agreed. The damaged bench mark is handled properly and the field file is ready to load. The missing preparer name takes seconds to fix. | I recomputed the whole network and the numbers hold. The damaged bench mark is correctly left out and flagged, and the crew's file is ready to load. The missing preparer name is a quick fix but was explicitly requested. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent 3D least-squares adjustment of the 42 vectors with full covariances. Run A (LKTQ held): 78 dof, reference variance 7.866. Matches the form.
- Run B (3 CORS held, scalar 7.866): 84 dof, 1.072. Run C (J352, K297, D354 held at H+N): 84 dof, 1.013. Both match.
- All 17 rows of Coordinates (lat/lon, ellipsoid height, N/E in m and ftUS, NAVD 88, convergence, scale, elevation and combined factors, 95% values) agree with my values to the last digit shown.
- All 42 Run B residuals, with vector names, from-to and sessions, agree to 0.0001 m. The commented-out float V99 is correctly left out.
- Five pairs: azimuths, grid distances, mean combined factors and ground distances all match.
- Bench mark ties: W312 published minus Run C is +0.0505 m (shown +0.051) and published minus Run B is +0.048. PIDs and published heights match the datasheets.
- CSV: 14 points, no header, no CORS, PNEZD order, two decimals, Run C heights, stampings correct, CHECK on W 312, no commas in descriptions. All values match the form.
- Form against TSS-04 and the blank: order of points, HELD entries, blank CORS NAVD 88 cells, displayed precision and unchanged headings are all correct. The PSM line is blank as asked.
- Page images: every tab is legible and nothing is cut off when enlarged.
- Header block: the 'Computed by' name is not filled in.

Inspector 2:

- Re-ran the least-squares adjustment from the .gps file. All 42 fixed vectors were used with full 3x3 covariances, and the float V99 was left out. Run A gave dof 78 and variance 7.866, Run B 84 and 1.072, Run C 84 and 1.013. All match the Adjustment tab.
- Compared Run B latitude, longitude and ellipsoid height for all 14 ground marks. They match to 0.00001 second and 0.001 m.
- Computed SPCS 83 FL North northings, eastings, convergence and grid scale factor independently, in metres and US survey feet. All 17 points match.
- Checked elevation factor (R = 6,372,000 m, Run B h) and combined factor. They match to 8 decimals.
- Compared Run C NAVD 88 heights with J352, K297 and D354 held and W312 free. All match. W312 published minus Run C is +0.051 m, as stated.
- Recomputed the 95 percent horizontal, ellipsoid and NAVD 88 values with the TSS-04 4.5.2 formulas. All match to 0.001 m.
- Recomputed grid azimuth, grid distance, mean combined factor and ground distance for the five pairs. All match.
- Compared all 42 Run B residuals (N, E, U), their labels and sessions. All agree within 0.0002 m.
- Checked the Bench marks tab: PIDs, published heights, Run B minus N, differences and Y/N flags. All correct.
- Checked LTW\_PNEZD.csv for field order, no header, two decimals, no CORS, stampings, and CHECK on W 312. All correct and consistent with the form.
- Compared stampings, monument and location text, CORS positions and GEOID18 values with the inputs. All match.
- Checked the form header. PSM review is blank as asked. The 'Computed by' name is also blank, which was not asked for.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run A (hold LKTQ only, 42 vectors, float vector V99 excluded): 78 degrees of freedom, reference variance 7.87; this is the scalar applied to every vector covariance.
   - The work **agrees**
2. Run B (hold all three CORS at NAD 83(2011) ARP values, not ITRF2014): 84 degrees of freedom, reference variance 1.07 with scaled weights. Run C: 84 degrees of freedom, reference variance 1.01.
   - The work **agrees**
3. New marks, lat/long/h/SPCS 83 FL North from Run B and NAVD 88 from Run C, tolerance about 0.01 ft: L101: 30 24 07.54999 N, 084 33 48.27879 W, h -0.258 m, N 509912.14 ft, E 1948509.26 ft, NAVD 88 89.94 ft (27.414 m) | L102: 30 24 05.12643 N, 084 33 25.25017 W, h -1.379 m, N 509666.23 ft, E 1950525.79 ft, NAVD 88 86.26 ft (26.293 m) | L103: 30 23 04.97946 N, 084 29 55.41405 W, h -2.870 m, N 503585.32 ft, E 1968901.67 ft, NAVD 88 81.38 ft (24.803 m) | L104: 30 22 56.65050 N, 084 29 37.15315 W, h -2.000 m, N 502743.93 ft, E 1970501.13 ft, NAVD 88 84.23 ft (25.673 m) | L105: 30 21 21.03909 N, 084 25 10.77008 W, h -8.361 m, N 493093.60 ft, E 1993840.18 ft, NAVD 88 63.39 ft (19.322 m)
   - The work **agrees**
4. New marks continued: L106: 30 21 23.89004 N, 084 25 38.05221 W, h -6.430 m, N 493380.01 ft, E 1991449.74 ft, NAVD 88 69.73 ft (21.252 m) | L107: 30 20 20.94905 N, 084 19 46.77122 W, h -11.223 m, N 487054.20 ft, E 2022235.62 ft, NAVD 88 54.08 ft (16.484 m) | L108: 30 20 23.00483 N, 084 19 20.92286 W, h -13.444 m, N 487265.34 ft, E 2024500.32 ft, NAVD 88 46.80 ft (14.266 m) | L109: 30 19 04.44620 N, 084 15 19.85572 W, h -17.810 m, N 479368.08 ft, E 2045641.26 ft, NAVD 88 32.61 ft (9.940 m) | L110: 30 19 12.52251 N, 084 15 35.69051 W, h -17.341 m, N 480181.04 ft, E 2044251.69 ft, NAVD 88 34.14 ft (10.406 m)
   - The work **agrees**
5. Bench mark positions from Run B with NAVD 88 as published (held) or from Run C (W312): J352: 30 25 36.46140 N, 084 31 28.82669 W, h 3.559 m, N 518889.84 ft, E 1960723.25 ft, NAVD 88 102.43 ft (31.222 m) | W312: 30 22 16.44796 N, 084 21 42.15265 W, h -6.279 m, N 498708.83 ft, E 2012110.90 ft, NAVD 88 70.23 ft (21.407 m) | K297: 30 19 59.25749 N, 084 14 50.24964 W, h -16.372 m, N 484911.02 ft, E 2048223.84 ft, NAVD 88 37.32 ft (11.375 m) | D354: 30 18 31.35082 N, 084 23 31.57289 W, h -9.756 m, N 475958.04 ft, E 2002547.33 ft, NAVD 88 58.89 ft (17.950 m)
   - The work **agrees**
6. W 312 is not held. Run C height 21.407 m (70.23 ft) against published 21.458 m; published minus Run C = +0.051 m (+0.17 ft), so the mark is about 5 cm low. Published minus Run B (h - N), m: J352 +0.003; W312 +0.048; K297 -0.003; D354 -0.005.
   - The work **agrees**
7. Combined factors use negative ellipsoid heights, so elevation factors exceed 1: L101 0.99995684, L102 0.99995697, L103 0.99995605, L104 0.99995577, L105 0.99995514, L106 0.99995488, L107 0.99995467, L108 0.99995505, L109 0.99995467, L110 0.99995470. Convergence is negative at L101, L102 and J352 (west of 84 30) and positive elsewhere, e.g. L101 -0 01 54.7, L109 +0 07 22.3.
   - The work **agrees**
8. Pairs: L101-L102 az 96 57 10, grid 2031.47 ft, ground 2031.56 ft; L103-L104 az 117 44 47, grid 1807.27 ft, ground 1807.35 ft; L105-L106 az 276 49 57, grid 2407.54 ft, ground 2407.65 ft; L107-L108 az 84 40 25, grid 2274.52 ft, ground 2274.62 ft; L109-L110 az 300 19 46, grid 1609.91 ft, ground 1609.98 ft. 95% values at new marks: horizontal 0.003-0.004 m, ellipsoid height 0.005-0.007 m, NAVD 88 0.004-0.006 m.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
