# Compute final coordinates for transmission line control

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › everyday assignment for O\*NET task 16298

> **O\*NET task:** Calculate the exact horizontal and vertical position of points on the Earth's surface.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Adjust a satellite survey network and produce final map coordinates and elevations for ten new survey marks along a power line route. |
|:---|:---|
| Employer (invented) | Suwannee & Gulf Power Company, Tallahassee, FL |
| To hand over | Completed Excel control coordinate form and CSV point file |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **2 minutes**, so 99.6% of a person's time is saved (three judges: 2 minutes, 2 minutes, 2 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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
- [LTW\_TS-41.xlsx](output/LTW_TS-41.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kwame, both files are done: the TS-41 with all four tabs filled in, and the point file with the ten new marks and four bench marks.
>
> **Needs your action before it goes to Janice:** the "Computed by" name is blank. I didn't put a name on it, so please add whoever is taking that line. I dated it 12 Jan 2026. The PSM line is blank for her.
>
> **W 312 is 0.051 m (0.17 ft) below its published height.** That is published 21.458 m minus Run C 21.407 m.
> - **What the number covers:** it is all the change since the published height, not only the hit. We have no horizontal figure, because the datasheet position is only scaled.
> - **Weak spot:** both occupations used the same 1.5 m tripod setup, so a wrong antenna height there would not show in the adjustment.
> - **In the files:** W 312 is marked CHECK and carries the Run C height, not the published one. Floyd's crew and the LiDAR contractor should not use it as control.
>
> **The adjustment is clean.** All 42 vectors went in, with the float left out.
>
> | Run | Degrees of freedom | Reference variance | Scalar used |
> |---|---|---|---|
> | A (LKTQ held) | 78 | 7.866 | 1.000 |
> | B | 84 | 1.072 | 7.866 |
> | C | 84 | 1.013 | 7.866 |
>
> - **No vector looks bad.** The largest Run B residual is 0.023 m up, on V17, a 48.6 km line from MNTF.
> - **The three bench marks you held agree with the CORS.** Published minus Run B is +0.003 m at J 352, -0.003 m at K 297 and -0.005 m at D 354.
> - **Accuracy of the new marks at 95%:** 0.003-0.004 m horizontal, 0.005-0.007 m ellipsoid height and 0.004-0.006 m NAVD 88.
> - **Checks:** a second, separately built solution and a separate state plane conversion both matched.
>
> **To pass along:**
> - **Juan:** the csv coordinates are grid. Grid and ground distances for each pair are on the Pairs tab, and they differ by about 0.1 ft.
> - **Linh:** the contractor must load these as US survey feet. Read as international feet, eastings would be off by about 4 ft.
> - **Janice and Linh:** the NAVD 88 accuracies cover the adjustment only, as TSS-04 asks. GEOID18 has its own uncertainty of about 0.02-0.03 m at 95%.
>
> **Geoid value for D 354:** your GEOID18 file gives -27.711 m and the datasheet gives -27.712 m. I used your file. It makes no more than about 1 mm of difference.
>
> Files are in output/:
> - LTW_TS-41.xlsx
> - LTW_PNEZD.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 minutes | 1 | 0 |
| Without it | 2 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. I recomputed the whole adjustment from the raw measurements, and every coordinate, height, accuracy figure and distance matched. The points file agrees with the form. Only the requested name of who did the computing is missing.
  - Type the name of the person responsible for the computation on the blank "Computed by" line of the control form before it goes to the reviewer. (2 minutes)
- **2 minutes** (counts). I recomputed the whole survey independently, and every coordinate, height, accuracy figure and distance matched. The crew's point file is ready to load. The official form only lacks the preparer's name, which was specifically requested.
  - Enter the name of the person taking responsibility for the computation on the form's "Computed by" line, which was left blank, before the reviewer signs. (2 minutes)
- **2 minutes**. I reran the calculations, and the positions, heights and accuracy figures agree with the form. The data collector file matches it too. Only the preparer's name is missing, and the official record needs it before the reviewer signs.
  - Put the name of the person responsible for the calculations on the form's "Computed by" line, which was left blank although the request asked for it. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The "Computed by" line on the control form is a blank underscore with only a date. The request said to enter the preparer there and leave only the reviewer's line blank, so the official record names nobody as responsible for the computation. *(missing)*

The verdict: The survey computation is sound: an independent recalculation reproduced the coordinates, heights, accuracies and pair distances, and the damaged bench mark is handled properly. The one fault is that the form does not name who computed it, which must be filled in before signing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All three adjustment runs, coordinates, heights, pair distances and accuracies match an independent recomputation, and follow the company standard. | An independent recomputation of all three adjustment runs reproduced every coordinate, height, accuracy figure and residual to the last digit or so. | All three adjustment runs, coordinates, heights and accuracy figures match an independent recomputation to within rounding, following the company standard exactly. |
| What holds it back | The "Computed by" line has a date but no name, though the request explicitly asked for the preparer to be entered. | The "Computed by" line is blank although the request asked for the preparer's name, so the official record names nobody responsible. | The "Computed by" line is left blank although the request said to fill it in, so the record names no preparer. |
| Why this grade | The survey numbers are right throughout, the damaged bench mark is clearly flagged, and the point file is ready to load. The missing preparer name is a real lapse on an official record, but takes seconds to fix. | The survey math is right throughout, follows the company standard, and flags the damaged bench mark correctly. The crew can load the point file as is. The missing preparer name is a real lapse but takes seconds to fix. | I recomputed the survey network and the coordinates, heights and error figures all agree. The crew file is ready to load. The missing preparer name ignores a direct instruction, but takes seconds to fix before signing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. I recalculated the whole survey from the raw measurements and every coordinate, height, accuracy figure and distance matched. The data collector file is ready to load. Only the missing name on the form needs filling in.
  - Type the name of the person taking responsibility for the calculations on the form's "Computed by" line, which has only a date, before Janice reviews and signs. (2 minutes)
- **2 minutes** (counts). I recomputed the survey from the raw measurements, and the positions, heights, accuracies and point file all matched. Only the name of whoever computed it is missing, and the form needs that before it is reviewed and signed.
  - Write the name of the person responsible for the computation on the form's blank "Computed by" line before it goes to Janice for review and signature. (2 minutes)
- **2 minutes**. I reran the calculations and the positions, heights and accuracies all matched. The point file is ready to load. Only the preparer's name is missing from a form that will be signed and kept as the official record.
  - Type the name of the person taking responsibility for the calculations on the form's blank "Computed by" line before it goes to Janice for signature. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form's "Computed by" line has a date but no name. The request told the preparer to put themselves down there, so Kwame, who is away all week, must fill it in before the form goes for review and signature. *(missing)*

The verdict: The coordinates, heights, accuracies and point file are correct, match an independent recomputation and follow the company standard; the damaged bench mark is handled properly. The one fault is that the \"Computed by\" name was left blank despite a clear instruction to fill it in.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every coordinate, height, accuracy and residual I recomputed from the raw vectors matched, and the company standard was followed exactly. | Coordinates, heights, accuracies and run statistics all matched my independent re-adjustment to the last printed digit, following the company standard throughout. | All three adjustments, coordinates, heights, factors and accuracies match an independent recomputation, and the company standard is followed closely. |
| What holds it back | The "Computed by" name was left blank despite the instruction, so someone must fill it in before the form can be reviewed and signed. | The "Computed by" name is blank despite a clear instruction, so someone must fill it in before the form goes to Janice. | The "Computed by" name is blank despite a direct instruction, so someone must fill it in before Janice can review and sign. |
| Why this grade | The survey numbers are right throughout, the damaged bench mark is properly handled, and the cover note warns each user of real pitfalls. The missing name is openly flagged and takes seconds to fix. | The survey computation is right throughout, both files are ready to load, and the damaged bench mark is handled and explained well. The missing name is a real lapse, but it is flagged first and takes seconds to fix. | I recomputed the survey and every coordinate, height and accuracy figure agreed. The damaged bench mark is handled properly and the cautions are useful. The missing preparer's name is a real but quickly fixed gap, clearly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own least-squares adjustment from the .gps file: 42 vectors used, float V99 left out. Run A dof 78 / 7.8664, Run B dof 84 / 1.0723, Run C dof 84 / 1.0133. All match the form.
- Run B latitude, longitude and ellipsoid height for all 17 points match to the last digit shown. The CORS positions held are the NAD 83(2011) ARP values, not ITRF2014.
- Run C NAVD 88 heights for all 14 marks match. J352, K297 and D354 are held at published values through h = H + N. W312 is free at 21.407 m, 0.051 m below published.
- My own Florida North (0903) Lambert projection matches northings, eastings, convergence, scale, elevation and combined factors for every point.
- The 95% horizontal, ellipsoid and NAVD 88 values, computed by the TSS-04 4.5 formulas, match at 0.001 m.
- All five pairs match for grid azimuth, grid distance, mean combined factor and ground distance.
- All 42 Run B residuals match within 0.00005 m. From-to names and sessions are correct.
- Bench mark tab: PIDs, published heights, differences and held flags are all correct.
- The CSV has 14 points, no header, no CORS, two decimals, US survey feet, correct stampings and CHECK on W312. It agrees with the form.
- Template headings are unchanged, all four tabs are filled in, and the PSM line is blank as asked.
- Message figures checked: V17 residual and length, ranges of accuracies, the 4 ft international-foot shift, the D354 geoid note and the grid/ground difference. All are supported.
- Computed-by line checked against the brief: the name was not filled in.

Inspector 2:

- Wrote an independent least-squares adjustment from the .gps file with full 3x3 covariances. Run A gave 78 dof and 7.866, Run B 84 and 1.072, Run C 84 and 1.013. All match the form.
- Recomputed latitude, longitude, ellipsoid height and NAVD 88 height for all 17 points. All match to the last digit shown.
- Checked that the CORS were held at NAD 83(2011) epoch 2010.00 ARP positions, not ITRF2014. They were.
- Recomputed SPCS 83 FL North (0903) coordinates, convergence, scale, elevation and combined factors. All match, in metres and US survey feet.
- Recomputed the five pairs from unrounded coordinates: azimuths, grid distances and ground distances all match.
- Recomputed 95% values with the TSS-04 formula, without a second multiplication by reference variance. All match.
- Compared all 42 Run B residuals, N/E/U. All match. The largest is V17 up at 0.0226 m, and no standardized residual exceeds about 2.8.
- Recomputed the bench mark ties: W 312 is +0.051 m against Run C and +0.048 m against Run B. J 352, K 297 and D 354 also match.
- Checked the CSV against 4.6.2: no header, right column order, two decimals, no CORS, CHECK on W312, no commas in descriptions. Values agree with the form.
- Checked stampings, PIDs, monument descriptions and pairings against the log and datasheets. All correct.
- Checked message claims: 4 ft international-foot error, 0.1 ft grid/ground difference, D 354 geoid difference and GEOID18 uncertainty. All hold.
- Checked form completeness: all tabs are filled and the PSM line is blank as asked, but the Computed by name is blank.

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16298-compute-final-coordinates-for-transmission/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16298-compute-final-control-coordinates-and/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
