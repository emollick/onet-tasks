# Compute reference positions for two satellite antennas

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › demanding assignment for O\*NET task 16298

> **O\*NET task:** Calculate the exact horizontal and vertical position of points on the Earth's surface.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw satellite, total station and leveling measurements into exact positions and elevations for two dish antennas, for three different users. |
|:---|:---|
| Employer (invented) | Arroyo Meridian Geomatics, Los Angeles, CA |
| To hand over | Completed station parameter sheet (Excel), coordinate and calculation workbook (Excel), and a letter of up to two pages (PDF) |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **10 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Bell, Bee Canyon Teleport LLC  
> **To:** Jin Davis, Arroyo Meridian Geomatics, Los Angeles  
> **Cc:** Harold Black  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** Positions for ANT-1 and ANT-2 (your job 26-0117)
>
> Hi Jin,
>
> Andre and Lucas were lovely, and they left the place tidier than they found it. Harold says you're the one who turns all that measuring into actual positions, so here is what everybody's asking me for, more or less in the order they've been nagging.
>
> Madison Wells in flight dynamics needs her station parameter sheet filled in for both dishes. The blank is in the folder. She loads it straight into the tracking software. She wants the spot where the two axes cross on each dish, and says she can live with a centimeter but not with two. ANT-2 goes live July 1, so it's a bit of a thing.
>
> Sharon Jenkins is doing the license filing. She wants NAD 83 latitude and longitude for each antenna, to a tenth of a second, plus ground elevation above sea level at each one and how high the axis point sits above the ground. Meters for hers.
>
> Paul Gutierrez has the new conduit plan and wants the same two axis points on his base drawing. He says NAD 83(2011), epoch 2010.00, State Plane Zone 5, in feet, with NAVD 88 elevations. He took the elevations on his drawing from the two government bench marks down on the road, and I think your guys ran levels up from those.
>
> Oh, and the 2012 certificate for ANT-1 is in there too. That's what the software has been running on all this time. Madison will want to know how far the new position is from the old one and why, so please have an answer ready for her.
>
> What I'd like back:
>
> - Madison's sheet, filled in (.xlsx)
> - a workbook (.xlsx) with all the coordinates for Madison, Sharon and Paul, and enough of the calculations that Harold's checker can follow them
> - a letter to me, two pages at most (PDF), in words I can understand, with each person's numbers in it and anything they need to know before they use them. I'll forward it to all three.
>
> Friday the 20th would be perfect. I'm at the dentist on Thursday and my phone will be off all day, so if anything's unclear just make a sensible call and tell me what you did.
>
> Thanks so much!
>
> Joyce
>
> Joyce Bell  
> Station Manager, Bee Canyon Teleport LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ANT-1\_position\_2012.pdf](inputs/ANT-1_position_2012.pdf) · PDF, 2 KB
- [HT\_GNSS\_vectors\_2026-020-023.csv](inputs/HT_GNSS_vectors_2026-020-023.csv) · CSV table, 14 KB
- [HT\_TS\_raw\_20260126-29.csv](inputs/HT_TS_raw_20260126-29.csv) · CSV table, 83 KB
- [HT\_field\_notes\_26-0117.docx](inputs/HT_field_notes_26-0117.docx) · Word document, 38 KB
- [HT\_levels\_202601.xlsx](inputs/HT_levels_202601.xlsx) · Excel workbook, 8 KB
- [NGS\_datasheets\_K1158\_L1158.txt](inputs/NGS_datasheets_K1158_L1158.txt) · text, 5 KB · marked "simulated" for this repository
- [SCGC\_coordinate\_bulletin\_2022-1.pdf](inputs/SCGC_coordinate_bulletin_2022-1.pdf) · PDF, 5 KB
- [SCGC\_weekly\_residuals\_2020-2026.csv](inputs/SCGC_weekly_residuals_2020-2026.csv) · CSV table, 79 KB
- [antenna\_mount\_data\_ANT-1\_ANT-2.pdf](inputs/antenna_mount_data_ANT-1_ANT-2.pdf) · PDF, 57 KB
- [geoid18\_window\_HT.txt](inputs/geoid18_window_HT.txt) · text, 4 KB
- [site\_sketch.png](inputs/site_sketch.png) · picture, 81 KB
- [station\_parameter\_sheet\_FD-12\_rev3.xlsx](inputs/station_parameter_sheet_FD-12_rev3.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0117\_coordinates\_and\_calculations.xlsx](output/26-0117_coordinates_and_calculations.xlsx) · Excel workbook, 255 KB
- [26-0117\_letter\_to\_Joyce\_Bell.pdf](output/26-0117_letter_to_Joyce_Bell.pdf) · PDF, 39 KB
- [station\_parameter\_sheet\_FD-12\_rev3\_ANT-1\_ANT-2.xlsx](output/station_parameter_sheet_FD-12_rev3_ANT-1_ANT-2.xlsx) · Excel workbook, 6 KB

26-0117\_letter\_to\_Joyce\_Bell.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0117_letter_to_Joyce_Bell.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-0117_letter_to_Joyce_Bell.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Joyce,
>
> Both dishes are done. I've attached Madison's sheet, the workbook, and a two-page letter you can forward to all three.
>
> **Please ask Madison not to load her sheet until Harold confirms our check.** The calculations haven't been independently checked yet.
>
> **What everyone should know**
> - **ANT-2's axes don't cross.** One sits 0.709 m above the other. All ANT-2 numbers are for the lower axis, which is the point Madison's form calls for.
> - **The three sets of numbers can't be swapped.** Madison's positions are about 2 m from Sharon's and Paul's because each uses a different reference system.
>
> **Madison**
> - **ANT-1:** the new position is 2.16 m from the 2012 one, but the dish hasn't jumped.
>   - Most of the difference is a wrong label on the 2012 certificate. I worked that out from its numbers.
>   - The rest is about 16 years of ground movement. The two surveys themselves agree to about 3 cm.
> - **Accuracy:** about 6 mm sideways and 10 mm in height, 19 times out of 20. Height is the tighter fit to her one-centimeter limit.
> - **ANT-2:** the lower axis points 0.37° west of true north. Her form has no box for that, so it needs sorting before July 1.
>
> **Sharon**
> - Her ground elevations are today's values from GPS.
> - The axis height is not the top of the dish, which we didn't measure.
>
> **Paul**
> - The two bench marks disagree by 0.15 ft. I used L 1158, the one set in bedrock.
> - GPS puts the whole hill about 0.95 ft above both marks' 1991 elevations, probably because of the 1994 earthquake. I kept him on the bench-mark values so his drawing stays consistent. That's why his elevations are lower than Sharon's.
>
> **Two questions to pass on**
> 1. Paul: which bench mark did each drawing elevation come from, and is the drawing in US survey feet? I assumed US survey feet. If it's in international feet, the points would land about 13 ft off.
> 2. Madison: does her software assume ANT-2's lower axis runs exactly north-south?
>
> The letter and Madison's sheet are dated "February 2026", and the letter still needs my signature.
>
> Jin
>
> Files are in output/:
> - station_parameter_sheet_FD-12_rev3_ANT-1_ANT-2.xlsx
> - 26-0117_coordinates_and_calculations.xlsx
> - 26-0117_letter_to_Joyce_Bell.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Everyone's positions are complete, consistent and traceable, and my recheck of the map conversions matched. The two wrong remarks change no delivered number or instruction. The letter plainly says to wait for the firm's routine second check.
- **Nothing** (the middle answer). Every requested position, height and explanation is there, worked out soundly, with clear warnings. The two wrong remarks change no delivered number and nobody's actions. Signing the letter and the office's routine check are normal steps.
- **Nothing**. Everyone's positions and elevations are there, and the coordinate conversions recomputed correctly. The survey's hidden traps were handled and explained plainly. The two wrong remarks change no delivered number and nothing anyone would do.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Check the levelling figures, then reword the sentence in the letter and message to say about 0.95 ft above L 1158 and 1.10 ft above K 1158, and re-export the letter.
- **10 minutes** (counts). Reword the sentence in the letter and the message to say about 0.95 ft above L 1158 and 1.10 ft above K 1158, then reissue the PDF.
- **12 minutes**. Reword the sentence in the letter and message to say about 0.95 ft above L 1158 and 1.10 ft above K 1158, then reissue the letter PDF.

### Confirmed mistakes

Mistakes that matter:

1. The letter and message tell Paul the hill is about 0.95 ft higher than both bench marks say. That is true only for L 1158. Against K 1158 it is about 1.10 ft, because the two marks disagree by 0.15 ft. *(fact or figure)*

Slips that would do no harm:

1. The workbook notes say ignoring the local slope of the sea-level surface would put ANT-2 about 13 mm off in height. Its own slopes and distances give about 18 mm. The delivered height is corrected properly, so only this remark is wrong. *(fact or figure)*

The verdict: The positions, elevations and explanation of the old-versus-new difference are sound, and each person gets usable numbers with clear warnings. One figure in Paul's section is wrong for one of the two bench marks, and one side note in the workbook understates an effect.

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
| What it does best | It catches the traps in the field data and delivers correct positions on three reference systems, each with clear warnings about use. | It catches the shifted reference stations, the mislabeled 2012 certificate and ANT-2's non-crossing axes, and gives each person correct numbers in the right system. | It catches the hidden problems in the data, including two shifted GPS stations, the mislabeled 2012 certificate and ANT-2's non-crossing axes, and delivers usable coordinates. |
| What holds it back | It tells Paul the hill is 0.95 ft above both bench marks, when against K 1158 the figure is about 1.10 ft. | It tells Paul the hill is 0.95 ft above both bench marks, when against K 1158 it is about 1.10 ft. | It tells Paul the hill is 0.95 ft above both bench marks, when against K 1158 the figure is about 1.10 ft. |
| Why this grade | All three people get usable numbers, and the 2012 discrepancy is properly explained. Bad reference stations, a fallen target and mismatched bench marks were all caught. The one wrong remark to Paul does not change his delivered elevations. | All delivered positions hold up, and hidden problems in the field data were found and handled. The letter is plain and usable. The one loose bench-mark statement changes no delivered number, and the 0.15 ft disagreement is disclosed beside it. | All three people get correct, usable numbers in the right system, with plain warnings and a traceable workbook. Many professionals would miss at least one trap. The bench-mark misstatement is in an explanation and changes no delivered coordinate. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GNSS network: readjusted all 112 vectors myself, holding NWHG, TPGC and SMVE. P1 to P3 agree with the workbook to about 2 mm or better. VNBL (about +46 mm up) and SNLT (about +24 mm up) are rightly left out.
- Total station: reduced all 1,045 shots from the raw file, with weather ppm, +30 mm mini prisms, T12 split after it fell and S05 split at the re-level. My own two-axis mount fits gave ANT-1 and ANT-2 reference points within about 1 mm of the workbook.
- Axis offsets: I got 2.7 mm for ANT-1 and 709.4 mm for ANT-2, with the ANT-2 lower axis 0.37 deg west of north. All match.
- FD-12 sheet: X, Y, Z, latitude, longitude, height, velocity and mount type checked at epoch 2026.50. Coordinates agree within 2 mm, signs and units are right, and the preset form fields are unchanged.
- NAD 83(2011) epoch 2010.00 and State Plane Zone 5: recomputed with the bulletin's 14 parameters and PROJ. Northings and eastings agree to about 0.03 ft, within the spread from the choice of site velocity.
- Levels: recomputed from L 1158. Pillar and slab elevations, the 46 mm (0.15 ft) K to L disagreement, and axis heights of 5.95 m and 5.81 m all match.
- GPS against bench-mark elevation: I get about 0.28 to 0.29 m, matching the 0.29 m reported. Sharon's 469.7 m and 473.2 m follow from it, and the basis is disclosed.
- 2012 certificate: the 2.16 m shift and its 1.52 / 0.67 / 0.03 m split check out. Only NAD 83(2011) at 2010.00 fits the certificate numbers.
- Accuracy claim: the workbook sigmas give about 4 mm (ANT-1) and 6 mm (ANT-2) horizontally at 95 percent. This supports 'about 6 mm'.
- Workbook formulas: no error values or empty results. The worst total station residual is 2.9 sigma, so 'none exceeds four sigma' is true.
- Deliverables: filled sheet, workbook and two-page PDF letter are all present and legible, with each person's numbers. Letter, sheet and workbook agree.

Inspector 2:

- GNSS network: rebuilt the adjustment from the 112 vectors. With NWHG, TPGC and SMVE held, P1 to P3 agree with the workbook to about 1 mm. VNBL (+46 mm) and SNLT (+24 mm) do not fit the bulletin, so leaving them out is right.
- Total station: ran my own least-squares axis fit on all 1,045 shots, with prism +30 mm, weather ppm, T12 split at obs 225, S05 split at obs 746, deflection and curvature. ANT-1 and ANT-2 reference points agree within 0.3 mm. Offsets are 2.7 mm and 709.4 mm, and the ANT-2 X axis is 0.37 deg west of north.
- Madison's sheet: XYZ, latitude, longitude, height, velocity and epoch 2026.50 recomputed and match. The sheet, the For Madison tab and the letter agree with each other.
- NAD 83(2011) epoch 2010.00 and State Plane Zone 5: recomputed with my own code and PROJ. Both antennas match to 0.001 ft.
- 2012 certificate: the split of 1.52 m, 0.67 m and 0.03 m (2.16 m total) is reproduced. NAD 83(2011) at 2010.00 is the only candidate datum that fits to centimeters.
- Levels: section means, loops, the 46 mm (0.15 ft) misfit between K 1158 and L 1158, and pillar, plug and axis elevations all check.
- Sharon's values: rounding to 0.1 second, ground elevations from GPS with GEOID18, and axis heights of 5.95 m and 5.81 m all check.
- Workbook inputs: all 1,045 total station rows and 112 GNSS vectors match the raw files. No error values in any cell.
- Effect of ignoring the geoid slope: re-ran the fit without it. ANT-2 height changes by 19 mm, not the 13 mm stated.
- Letter and sheet pages viewed: two pages, readable, nothing overlapping, and all three people's numbers are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY WAS MADE. An independent least-squares solution used only the supplied files. It matched the positions from which the measurements were generated within 4 mm in each component.
   - The work **agrees**
2. STEP 1, NETWORK. Network stations moved from 2020.00 to 2026.06 with bulletin velocities, then corrected by the average of the last eight or so weekly residuals. Vectors then give P1, P2 and P3. Holding the bulletin for all five stations leaves VNBL 32 mm and SNLT 10 mm out of line in height and lowers the site by about 14 mm. Leaving out VNBL and SNLT and using the bulletin for the other three agrees with the key within 1 mm.
   - The work **agrees**
3. STEP 2, SITE. Both faces averaged. Distances corrected for weather (about +15 to +25 parts per million) and, for dish targets only, +30.0 mm. Curvature allowed for. Two notes in the field book matter: T12 was re-stuck during setup S02 (from observation 225), so it is a new target from then on, including all of S03; and P5 was re-leveled (from observation 746), so the later part of S05 needs its own orientation (about 31 arc-seconds different). Treating these as one target and one setup gives large misfits but shifts the final positions by only about 1 mm.
   - The work **agrees**
4. STEP 3, AXES. Fit circles or a full mount model to the targets. Either is acceptable.
   - The work **agrees**
5. ITRF2020, EPOCH 2026.50<br>ANT-1: X -2518069.6911, Y -4634620.4945, Z 3574877.0759. Lat 34.30701424, lon -118.51600051, height 440.528 m. Axis offset 0.0027 m.<br>ANT-2: X -2517898.2836, Y -4634593.9884, Z 3575037.1924. Lat 34.30874055, lon -118.51450186, height 443.945 m. Axis offset 0.7094 m.<br>Velocity (both): -0.0288, 0.0254, 0.0128 m/yr, that is 37.4 mm/yr west, 15.4 mm/yr north and about 0 up.<br>Height difference ANT-2 minus ANT-1: 3.417 m.<br>If the Y axis is wrongly used, ANT-2 height is about 444.654 m.
   - The work **agrees**
6. NAD 83(2011), EPOCH 2010.00<br>ANT-1: 34 18 25.2304 N, 118 30 57.5269 W, height 441.213 m. To a tenth of a second: 25.2, 57.5.<br>ANT-2: 34 18 31.4451 N, 118 30 52.1318 W, height 444.630 m. To a tenth of a second: 31.4, 52.1.<br>State Plane Zone 5, US survey feet: ANT-1 N 1,934,508.19, E 6,405,846.74. ANT-2 N 1,935,134.10, E 6,406,302.53.<br>In meters: ANT-1 N 589,639.276, E 1,952,505.992. ANT-2 N 589,830.053, E 1,952,644.916.
   - The work **agrees**
7. NAVD 88 (NAD 83 height minus GEOID18)<br>Axis points: ANT-1 475.601 m = 1560.37 ft. ANT-2 479.000 m = 1571.52 ft. Geoid heights -34.388 and -34.370 m.<br>Ground (brass plugs): ANT-1 469.652 m, ANT-2 473.189 m. Axis point above ground: 5.949 m and 5.812 m.<br>Leveling from the published bench mark heights instead gives ANT-1 475.264 m from K 1158 and 475.310 m from L 1158, which is 0.337 m (1.10 ft) and 0.291 m (0.95 ft) lower. Leveled difference K to L is 21.356 m; published, 21.402 m.<br>A common mistake is subtracting the geoid height from the ITRF2020 height, not the NAD 83 one. That gives about 474.92 m for ANT-1, 0.69 m too low.
   - The work **agrees**
8. 2012 CERTIFICATE<br>New ITRF2020 at 2026.50 minus certificate: 1.93 m west, 0.66 m north, 0.71 m down. Of this, the frame difference at 2010.00 is about 1.30 m west, 0.39 m north and 0.69 m down, and 16.5 years of plate motion is about 0.62 m west and 0.25 m north. New NAD 83(2011) at 2010.00 minus certificate: 0.014 m west, 0.017 m north, 0.025 m down, within the certificate's own stated accuracy. Its elevation, 1559.26 ft, is about 1.1 ft below the new one because it came from K 1158. The comparison may also be made at January 2026; the horizontal figures then change by under 0.02 m.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Any sound network weighting. Any sensible interpolation of velocity. The slope taken as deflections, as geoid height differences added to leveled height differences, or by building the tilt into the adjustment. For Paul, giving both the true current elevation and a version matched to his drawing is good practice, if the two are clearly labelled.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The axes of ANT-2 do not cross. The brief asks for 'the spot where the two axes cross', the parameter sheet says only 'IERS Conventions', and the mount data show an X/Y mount with axes 28 inches apart. By the IERS definition the reference point is on the fixed axis, at the point closest to the moving axis. On this mount the fixed axis is the lower, horizontal X axis. A professional gives that point and the measured offset, and says so.
- The site slopes relative to the ellipsoid. Total station and level work follows gravity, while GNSS follows the ellipsoid. The geoid file shows a slope of about 66 mm per km up to the north and 39 mm per km up to the east near the site (deflection about -13.6 arc-seconds north-south and -8.0 east-west). GNSS was possible only on P1 to P3, beside ANT-1, and ANT-2 is about 235 m away to the northeast. Ignoring the slope puts ANT-2 about 18 mm too low. Letting the three close pillars set the tilt is no better (about 20 mm too low), because 2 to 3 mm of ordinary GNSS height noise is magnified. A professional takes the slope from the geoid file.
- Two of the five network stations are no longer where the 2022 bulletin puts them. The weekly residual file shows VNBL rising from 2023 and SNLT jumping in October 2023. Using the bulletin for all five lowers every height by about 14 mm. A professional uses the January 2026 residuals, or leaves those two stations out.
- The two bench marks are first-order, agree with each other to 5 cm and are described as undisturbed, so holding them looks right. But their heights were leveled before the January 1994 Northridge earthquake, which raised this area by decimeters. The files never mention the earthquake. The clues are the 'June 1991' adjustment date, the 0.3 m conflict with GNSS and the geoid, and a 46 mm change between marks less than 1 km apart. The 2012 certificate repeats the old height because it was leveled from K 1158.
- Three epochs are in play: the January 2026 survey, 2026.50 for the tracking software and 2010.00 for NAD 83. The site moves about 40 mm a year. The position must be moved with an interpolated site velocity, since none is given for the site itself, and the 14-parameter transformation must be evaluated at the epoch of the coordinates going in.
- The 2012 certificate says WGS 84, but its values are NAD 83(2011). Modern WGS 84 agrees with ITRF to centimeters. Comparing the certificate with the new position in both frames shows this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | ANT-1 ITRF2020 horizontal position at epoch 2026.50 matches the key. | Latitude 34.30701424, longitude -118.51600051, both within 10 mm (0.00000009 deg of latitude, 0.00000011 deg of longitude). X, Y, Z near -2518069.691, -4634620.494, 3574877.076 (a height error shifts these, so judge height under c6). |
| c2 | 11 | ANT-2 reference point is on the fixed lower X axis, not the Y axis or a midpoint. | ANT-2 ITRF2020 height is about 443.945 m (accept 443.92 to 443.97), and the work says the two axes do not cross, so the point given is the point on the fixed lower X axis closest to the Y axis. |
| c3 | 7 | ANT-2 ITRF2020 horizontal position at epoch 2026.50 matches the key. | Latitude 34.30874055, longitude -118.51450186, both within 10 mm (0.00000009 deg, 0.00000011 deg). |
| c4 | 10 | Ellipsoid height difference ANT-2 minus ANT-1 allows for the slope of the geoid across the site. | The ITRF2020 height of ANT-2 minus that of ANT-1 is 3.417 m, within 6 mm. If the worker used a different point on ANT-2, first subtract its stated distance above the X axis (about 0.709 m for the Y axis). |
| c5 | 4 | Axis offsets are measured from the survey, not copied from the manual. | ANT-2 offset 0.709 m (accept 0.707 to 0.7105) and ANT-1 offset about 0.003 m (accept 0.001 to 0.005, or stated as not significant), both shown as results of the fit. |
| c6 | 9 | Recognizes that stations VNBL and SNLT have moved off their published positions, and corrects for it. | Names both: VNBL has risen about 40 to 46 mm since 2023, and SNLT jumped up about 25 mm in October 2023. Uses their actual January 2026 positions or leaves both out. ANT-1 ITRF2020 height is 440.528 m, within 8 mm. |
| c7 | 4 | Site velocity on the parameter sheet is right and has a stated source. | VEL X, Y, Z about -0.0288, 0.0254, 0.0128 m/yr, each within 0.0010 (about 37 mm/yr west, 15 mm/yr north, vertical near zero), interpolated or averaged from the network stations or taken from the nearest one, with the source stated. |
| c8 | 9 | NAD 83(2011) positions are truly at epoch 2010.00, with plate motion removed. | Read from the State Plane values or from latitude and longitude to three or more decimals of a second. ANT-1 34 18 25.230 N, 118 30 57.527 W. ANT-2 34 18 31.445 N, 118 30 52.132 W. Within 0.04 m (0.0013 second of latitude, 0.0016 of longitude). |
| c9 | 5 | State Plane coordinates are in Zone 5 and US survey feet, and say so. | ANT-1 N 1,934,508.19, E 6,405,846.74. ANT-2 N 1,935,134.10, E 6,406,302.53. The conversion is right to 0.1 ft for the worker's own NAD 83 position, and the unit is named as US survey feet. |
| c10 | 13 | NAVD 88 elevations rest on GNSS and the geoid, not on the outdated published bench mark heights. | ANT-1 axis point 475.60 m (1560.37 ft) and ANT-2 479.00 m (1571.52 ft), within 0.03 m. Says the published heights of K 1158 and L 1158 are about 0.34 and 0.29 m too low because they predate the 1994 Northridge earthquake, which raised this area. Tells Paul the offset from his drawing (about 1 ft). |
| c11 | 4 | Ground elevations and heights above ground for the license filing are right. | Ground 469.65 m at ANT-1 and 473.19 m at ANT-2, within 0.03 m. Axis point above ground 5.95 m and 5.81 m, within 0.02 m. If c10 was lost by holding the bench marks, accept ground about 469.32 to 469.36 and 472.85 to 472.90. |
| c12 | 6 | Explains how far ANT-1's new position is from the 2012 certificate, and why. | New minus old is about 1.93 m west, 0.66 m north and 0.71 m lower (about 2.0 m horizontally), each within 0.05 m. Says the certificate's 'WGS 84' values are really NAD 83(2011), since they match the new NAD 83 values within about 3 cm, so the dish has not shifted on its site. |
| c13 | 5 | The uncertainties on the parameter sheet are realistic for an absolute position. | One-sigma values of 2 to 8 mm east and north and 4 to 15 mm up, with a basis such as day-to-day scatter, agreement between network stations, or station motion, and not just the software's own figures. |
| c14 | 5 | The letter lets Joyce forward it and each reader use their numbers safely. | At most two pages, in plain language. Madison, Sharon and Paul each find their own values with units and datum. It says what each must do or watch for: Madison replaces the 2012 values and sets the axis offset, and Paul must not mix new elevations with old ones. Values agree with the workbook and the sheet. |

Fatal mistakes:

- The parameter sheet gives NAD 83 coordinates, or the 2012 values, as ITRF2020. The tracking software would be about 1.5 to 2 m wrong.
- The position given for either antenna is a pillar, a prism or the dish center, not a point on the mount's axes.
- The parameter sheet is left blank, or its X, Y, Z are more than 1 m from the key for either antenna.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
