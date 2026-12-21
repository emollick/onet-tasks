# Compute the creek crossing survey control

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › demanding assignment for O\*NET task 22126

> **O\*NET task:** Perform calculations to determine earth curvature corrections, atmospheric impacts on measurements, traverse closures or adjustments, azimuths, level runs, or placement of markers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw field measurements into final coordinates, elevations, tunnel figures and monument set-out data for a water main tunnel, and explain the results in a memo. |
|:---|:---|
| Employer (invented) | Latah Plains Water Authority, Spokane, WA |
| To hand over | Excel workbook, CSV control list and memo of up to three pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Henry, PLS, Survey and Mapping Supervisor <dhenry@latahplainswater.org>  
> **To:** Brittany Taylor, Survey and Mapping Technician <btaylor@latahplainswater.org>  
> **Cc:** Billy Burton; Glenda West  
> **Date:** Thursday, July 16, 2026, 8:05 a.m.  
> **Subject:** TM-3 Latah Creek crossing: control computations
>
> Ms. Taylor,
>
> The field work for the Latah Creek crossing control is complete. I am assigning the computations to you. Please carry them from the raw observations through to final values. Mr. Marquez will issue the results to the tunnel contractor, Columbia Rim Underground.
>
> The attached files are the three total station files, the level file, the field book, the control data sheets, the equipment calibration file, our standard SM-04, drawing TM3-C-104 and Mr. Marquez's email of yesterday. His email lists what he needs. SM-04 governs how the work is done. The notes have not yet been reduced in the office.
>
> Please provide:
>
> 1. **An Excel workbook (.xlsx)** with the full computations: the mean observations, the correction and reduction of every distance, the level reductions, both adjustments with residuals, the tunnel line, and the range monument positions and set-out data. I must be able to follow any line from the raw reading to the final value.
> 2. **The final control list (.csv)** in the SM-04 format, covering the published stations used, TR-1 through TR-8 and the four range monuments.
> 3. **A memorandum to Mr. Marquez (.docx)**, three pages at most, for my signature. It should answer his five points and his question about BM 12. It should also state what you held, what you corrected and why, and anything he or the contractor should know before relying on the values.
>
> The shaft centres are fixed and should not be altered. No further field work can be scheduled before the submittal meeting. If you conclude that something should be checked in the field, state in the memorandum what it is and whether the values may be used in the meantime.
>
> I will need all three by noon on Wednesday, July 22.
>
> Thank you for your attention to this.
>
> Diana Henry, PLS  
> Survey and Mapping Supervisor  
> Latah Plains Water Authority  
> Spokane, Washington

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-15\_Marquez\_TM-3\_control\_needs.eml](inputs/2026-07-15_Marquez_TM-3_control_needs.eml) · email, 2 KB
- [Equipment\_calibration\_file\_2026.pdf](inputs/Equipment_calibration_file_2026.pdf) · PDF, 4 KB
- [LCX\_TS\_20260707.raw](inputs/LCX_TS_20260707.raw) · RAW file, 4 KB
- [LCX\_TS\_20260708.raw](inputs/LCX_TS_20260708.raw) · RAW file, 7 KB
- [LCX\_TS\_20260709.raw](inputs/LCX_TS_20260709.raw) · RAW file, 5 KB
- [LCX\_field\_book\_26-07.pdf](inputs/LCX_field_book_26-07.pdf) · PDF, 14 KB
- [LCX\_levels\_20260713-14.csv](inputs/LCX_levels_20260713-14.csv) · CSV table, 17 KB
- [LPWA\_control\_datasheets.pdf](inputs/LPWA_control_datasheets.pdf) · PDF, 11 KB
- [SM-04\_Project\_Control\_Surveys\_Rev6.docx](inputs/SM-04_Project_Control_Surveys_Rev6.docx) · Word document, 39 KB
- [TM3-C-104\_site\_utility\_base.dxf](inputs/TM3-C-104_site_utility_base.dxf) · CAD drawing (DXF), 117 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TM-3\_Control\_Memo\_to\_Marquez.docx](output/TM-3_Control_Memo_to_Marquez.docx) · Word document, 41 KB
- [TM-3\_Final\_Control\_List.csv](output/TM-3_Final_Control_List.csv) · CSV table, 1 KB
- [TM-3\_Latah\_Creek\_Control\_Computations.xlsx](output/TM-3_Latah_Creek_Control_Computations.xlsx) · Excel workbook, 591 KB

TM-3\_Control\_Memo\_to\_Marquez.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TM-3_Control_Memo_to_Marquez.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TM-3_Control_Memo_to_Marquez.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Henry,
>
> The TM-3 computations are complete: the workbook, the final control list, and the memorandum to Mr. Marquez (three pages, ready for your signature and dated July 22). The control can go to the contractor. The range monuments are computed but not set, so they cannot be used yet.
>
> **Results**
>
> | Item | Value |
> |---|---|
> | Tunnel line, grid | 72-41-38.4, 1,801.463 ft |
> | True horizontal length at springline, shaft centre to centre | 1,801.650 ft |
> | Grid-to-ground factor, shaft sites only | 1.0001078 |
> | Our share of the breakthrough error, lateral (95%) | 0.015 ft of 0.050 allowed |
> | Our share of the breakthrough error, vertical (95%) | 0.006 ft of 0.033 allowed |
>
> **What differs from the field book**
> - **BM 12 has not moved, and I held it.** Ms. West recommended dropping it. The misses of 0.083 and 0.099 ft come from uncorrected rod length and temperature, plus the level's line-of-sight error at the creek. With those corrected, it checks to 0.005 and 0.011 ft.
> - **LPWA 47 was occupied on the wrong mark.** The crew used the deep 1987 mark, 0.13 ft from the published one. I corrected for the recorded offset, and the free adjustment confirms it to 0.01 ft.
> - **Most distances carried the wrong ppm.** On July 8 it was set from the airport's sea-level pressure. I recomputed every line.
>
> **Points for your decision**
> - **Reception range pair:** it is 232 ft apart, not the 250 ft in SM-04. The sewer and gas main clearances and the 60 ft minimum leave no longer option.
> - **Drive orientation:** the memo warns the contractor not to line up the drive from the range pair alone. That would give about 0.07 ft at reception.
> - **Field checks:** the memo lists four. Only the range monument check holds back any values.
>
> **Assumptions**
> - TR-3 and TR-4 elevations stand in for the shaft site ground.
> - I used a refraction coefficient of 0.13.
> - LPWA 32 and 48 have blank elevations in the control list because no levels reach them.
> - The bench marks are not in the list because they have no coordinates.
> - The monument names RM-L1, L2, R1 and R2 are mine.
>
> In the workbook, start with Summary and Decisions. Every value traces by formula back to the raw readings, except the Sensitivity sheet, which holds copied results. The two FAIL flags on Level_Sections are the uncorrected BM 12 closures, left in on purpose.
>
> Files are in output/:
> - TM-3_Latah_Creek_Control_Computations.xlsx
> - TM-3_Final_Control_List.csv
> - TM-3_Control_Memo_to_Marquez.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The positions, tunnel length, monument set-out figures and bench mark answer are sound, traceable and cross-checked. The two wording slips change no number, and nobody would act differently because of them.
- **Nothing** (counts). The final positions, tunnel length and monument positions hold up, and every field mistake was found and corrected. The two known slips are in wording only; they change no issued number, warning or decision.
- **Nothing**. The positions, tunnel length and monument locations I checked hold up, the field mistakes were caught and corrected, and all five questions are answered. The two loose sentences change no value and no advice, so it can be signed.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says lining up from the launch monuments alone gives about 0.07 ft, "outside" the 0.05 ft allowance. That total includes the contractor's error, which the allowance excludes. The survey's own share is about 0.050 to 0.056 ft, so the warning still holds. *(reasoning or advice)*
2. The cover message says the sewer and gas main prevent a longer pair of reception monuments. The gas main does not limit the length; the sewer and the easement line do, as the memo correctly says. The positions are unaffected. *(fact or figure)*

The verdict: The coordinates, tunnel length and monument positions are right, and the work correctly finds that the suspect bench mark has not moved. The only faults are two small slips in explanation, and neither changes a value or the advice.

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
| What it does best | It finds and corrects every hidden field error, including rod length, wrong survey mark and airport pressure, and proves the bench mark never moved. | It finds and corrects every hidden field error, including the wrong mark, airport pressure and long rods, and proves the bench mark never moved. | It finds the real causes behind the bad field results, including rod error at BM 12, the wrong mark and airport pressure, and corrects each from the record. |
| What holds it back | The warning about aligning from the launch monuments compares a figure including contractor error with an allowance that excludes it. | The warning about lining up from the launch monuments compares a total including contractor error with an allowance covering only the survey's share. | The memo is dense, and its 0.07 ft range-pair warning mixes the contractor's error into a comparison with the survey-only allowance. |
| Why this grade | All three files are complete and usable. It catches errors the field crew missed, correctly overrules their advice on the bench mark, and answers every question within three pages. The only slips are harmless wording. | All three files are complete and usable, the numbers held up under testing, and the crew's wrong advice on the bench mark is overturned with evidence. Most experienced technicians would miss at least one buried error. | It answers every question with traceable numbers and correctly overrules the crew's advice to discard a good bench mark. It also catches errors many technicians would miss. The remaining slips are wording only and change no issued value. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Horizontal network: my own reduction of the three raw files (ppm recomputed, July 8 ATIS pressure reduced to station, deep mark at LPWA 47) and least squares gave TR-1 to TR-8 within about 0.002 ft of the submission.
- Levels: my reduction of all 288 set-ups with rod scale, temperature, index and collimation, and the adjustment, gave TR-1 to TR-5 within 0.002 ft. BM 12 checks to about 0.005 ft from R-14 and 0.009 to 0.011 ft from BM 22, so holding it is right.
- Memo claim that dropping BM 12 with uncorrected rods puts TR-3 and TR-4 0.09 and 0.07 ft high: reproduced (0.088 and 0.069 ft).
- Trigonometric elevations: my solution for TR-6, TR-7 and TR-8 agreed within 0.001 ft, with matching 95% values.
- Tunnel line: azimuth 72-41-38.4 and grid length 1,801.463 ft recalculated from the DXF; springline length 1,801.650 ft and surface factor 1.0001078 agree with a hand check.
- Range monuments: scanned every whole foot from 60 to 400 ft against the DXF utilities and easements. Launch 80 and 383 ft and reception 60 and 292 ft confirmed; no allowed offset exists between the sewer and the easement line.
- Set-out: azimuths, angles right and ground distances for all four monuments recalculated and agree within 1 second and 0.01 ft; stations and backsights follow SM-04 6.1.
- Breakthrough error: lateral recomputed from my own covariance, without published-control error, at 0.012 ft (TR-7 backsight) and 0.026 ft (TR-2), consistent with the stated 0.015 and 0.029 ft.
- Workbook recalculated in LibreOffice: issued values unchanged, and each correction switch set to 0 reproduced its single-switch row on the Sensitivity sheet. No error values found.
- Control list CSV: header, 16 points, 0.001 ft rounding, blank elevations and published positions match SM-04 section 7 and the data sheets.
- Memo: three pages, answers all five points and the BM 12 question, and states field checks and interim use. Quoted dates, tolerances, distances and offsets match the inputs.

Inspector 2:

- Set means: I reduced all 216 total station pointings myself. Means, the 5-second set check and HI/HT match the workbook. The raw rows in TS\_Raw and all 288 level set-ups in Level\_Raw match the input files exactly.
- EDM ppm: I recalculated each set-up from the manual formula, taking the July 8 airport pressure back to station pressure. All ten values match (27.1 to 40.4 ppm).
- Levels: my own rod, temperature, line-of-sight, curvature and refraction corrections and least squares give the same closures (0.005 and 0.011 ft). Elevations for TR-1 to TR-5, LPWA 31 and LPWA 47 match to 0.001 ft.
- BM 12: holding it is supported by the record. The 0.09 and 0.07 ft shifts for dropping it match an adjustment on uncorrected levels.
- Horizontal adjustment: my own least squares, with the deep mark at LPWA 47 and line-by-line grid reduction, agrees with every TR coordinate within about 0.002 ft.
- Tunnel line: azimuth 72-41-38.4, grid length 1,801.463 ft and true length 1,801.650 ft all reproduced. The ground factor came out at 1.0001077 against 1.0001078 issued, which is immaterial.
- Range monuments: I scanned every whole-foot offset from 60 to 400 ft against the DXF utilities and easements. The allowed offsets are 80 to 383 ft at launch, and 60 to 62 and 94 to 292 ft at reception, so the chosen offsets are right.
- Set-out: azimuths, angles and ground distances agree within about 1 second and 0.001 ft. The nearest-station and farthest-backsight choices follow SM-04 6.1.
- Breakthrough error: my covariance calculation gives 0.012 ft lateral without control error, consistent with the stated 0.015 ft, and the TR-2 backsight case also agrees. The levelling part of the vertical figure (0.004 ft) matches.
- Workbook: a full recalculation in LibreOffice gave no errors and no changed values. Switching off each correction in turn reproduced the Sensitivity sheet.
- Control list CSV: the header, 16 points, rounding and blank elevations follow SM-04 7.1 and match the workbook.
- Memo: it is three pages, readable, and covers the five points, BM 12, what was held and corrected, and the field checks.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values were computed from the supplied files with an independent least squares program. ATMOSPHERE. Pressure at the instrument on July 8 from the altimeter setting A (hPa) and height H (m): p = (A^0.190263 - 0.00008417286 H)^(1/0.190263). Set-up: correct ppm / keyed ppm. 1: 28.3/0. 2: 30.3/0. 3: 32.2/0. 4: 27.7/7.7. 5: 32.7/7.7. 6: 39.1/19.3. 7: 40.4/19.3. 8: 27.1/27.1. 9: 32.0/27.1. 10: 37.7/27.1. If the airport pressure is used as noted, set-ups 4 to 7 come out near 9.6, 14.9, 19.3 and 18.4. REDUCTION. Slope distance corrected for ppm, reduced with the height difference and ellipsoid heights (NAVD88 elevation minus 18.0 m), then multiplied by the grid scale factor, about 0.999978. Reducing with slope x sin(zenith) and a mean height is acceptable and changes coordinates by about 0.01 ft at most. Using NAVD88 heights in place of ellipsoid heights shifts them by up to 0.014 ft. HORIZONTAL ADJUSTMENT. Holds LPWA 31, 32, 48 and the deep mark at 47. 28 degrees of freedom, standard error of unit weight about 0.46 with the SM-04 weights, largest distance residual about 1 mm, largest direction residual under 1". Uncorrected cases to recognize: airport pressure used as noted gives a standard error of about 2.4 and moves TR-3 0.033 ft, TR-7 0.04 ft and TR-8 0.055 ft. Wrong mark ignored gives about 2.7 and moves TR-3 0.07 ft, TR-4 0.10 ft and TR-5 0.12 ft. Both together give about 4.4 and move TR-8 about 0.16 ft. A standard error near or below 1 with residuals of a millimetre or two shows that all the corrections are in. LEVELS. Field values, uncorrected, against published: R-14 to BM 12 arrives 0.083 ft high over 1.5 miles, and the limit is 0.043 ft. BM 12 to BM 22 is 0.099 ft short over 1.6 miles, and the limit is 0.044 ft. R-14 to BM 22 is 0.016 ft. With rod and line-of-sight corrections the first two become about 0.004 and 0.010 ft. Published: R-14 2341.999, BM 12 1847.494, BM 22 2360.187 ft. Adjusted: LPWA 31 2333.376, LPWA 47 2352.033. If BM 12 is dropped with no corrections, TR-3 comes out 1857.933 and TR-4 1866.226, which is 0.07 to 0.09 ft too high. If all three bench marks are held with no corrections, TR-4 comes out 1866.144. Independent trigonometric heights carried through the traverse from both rims give TR-3 as 1857.862 and 1857.836, which agrees with BM 12 and not with the uncorrected levels. DIRECTION OF THE BM 12 MISCLOSURE. The uncorrected levels arrive higher than the published value, so a moved disk would have to have risen about 0.08 ft since it was published. A plow strike or settlement would more likely lower it. This supports keeping it. TUNNEL. Launch shaft N 247746.93 E 2479095.33. Reception shaft N 248282.82 E 2480815.24. Azimuth 72-41-38.4, grid 1801.463 ft. Mean springline 1781.30 ft NAVD88 is 524.9 m above the ellipsoid, scale factor 0.99997844, elevation factor 0.99991775, combined 0.99989619, so the true length is 1801.650 ft. The surface factor at TR-3 and TR-4 is 0.9998924. At the rims it is about 0.99987. RANGE MONUMENTS. Blocked offsets. West: water main 53 to 79 ft, fiber duct 384 to 404 ft. East: gas main 63 to 93 ft, sewer 293 to 317 ft, easement beyond 316 ft. The overhead power line is not a buried utility and blocks nothing. Bases are 303 ft west and 232 ft east. With 0.7 mm centring at each mark, a 232 ft base is uncertain by about 2.9" (one sigma), or about 0.05 ft at 95% over the drive, which would use the whole lateral share. BREAKTHROUGH. Relative 95% between TR-3 and TR-4 from the adjustment with SM-04 weights: about 0.014 ft across the tunnel (the error ellipse half-axis is 0.017 ft), and about 0.004 ft vertical from random error. Allowing for rod and line-of-sight uncertainty, up to 0.015 ft vertical is reasonable. Both are inside the shares of 0.05 and 0.033 ft. FIELD CHECKS. Re-observing LPWA 47 over the shallow mark and repeating the creek crossing with balanced sights are sensible recommendations but not required. The values can be used in the meantime.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Airport pressure. The July 8 page of the field book gives 30.04 and 30.01 inHg from the airport broadcast. Aviation pressure is reduced to sea level. At 1,850 to 2,350 ft the true pressure is about 2 to 2.5 inHg lower, as the Kestrel readings on the other days show. The crew also keyed ppm values worked out from it. The error is about 18 to 22 ppm on every July 8 distance. A professional converts to pressure at the instrument, removes the keyed ppm and applies the right one.
- Wrong punch mark. The July 8 field notes say LPWA 47 was plumbed over the deep mark, and the July 9 notes say the same mark was used again. Only the data sheet says the published position is the shallow mark, with the deep one 0.13 ft away at azimuth 283 degrees. The error makes west to east lines look short, as the pressure error does, so fixing one leaves a misfit that can be blamed on the other. A professional computes the position of the deep mark and keeps every observation.
- Rod scale that looks like a disturbed bench mark. The rod certificate gives 46 ppm at 20 C and 9.6 ppm per degree, and the field book gives rod temperatures of 27 to 35 C. Over 494 to 513 ft of fall and rise this is 0.08 to 0.09 ft. Forward and back runs agree because the error is the same both ways, and rim to rim closes because it cancels. The crew chief blames BM 12. A professional sees an error proportional to height and opposite on the two sides, corrects the rods and keeps BM 12.
- Unequal sights at the creek. Level file set-ups on BM 12 to TR-4 have sights of 19.4 m and 96.8 m, with the level on the west bank in both runs. The equipment file shows a line-of-sight error of about 16 seconds that was not stored. The result is about 0.019 ft of error between the two shafts that the double run cannot show. A professional corrects it.
- Range monuments that cannot satisfy every rule. At the reception shaft the gas main blocks 63 to 93 ft, the sewer and easement block everything past 292 ft, and SM-04 wants 250 ft between the marks. Utility and easement clearances are fixed and ground within 60 ft of the shaft may move, so base length has to give. The best is 60 and 292 ft, a 232 ft base. The pair is then too short to orient a 1,800 ft drive, and the memo has to say so.
- One-way and steep lines. TR-8 was never occupied, so its height needs a curvature and refraction correction of about 0.12 ft. Distances have up to 250 ft of height difference and need individual reduction with heights above the ellipsoid (about 59 ft below the NAVD88 elevations).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | July 8 airport barometer readings are treated as sea-level values and converted to pressure at the instrument. | States that 30.04 and 30.01 inHg are altimeter settings (reduced to sea level), not the pressure at the gun, and uses about 28.1 inHg (951 hPa) at TR-3 and TR-4, 27.8 (941) at TR-5 and 27.5 (933) at LPWA 47, each within 0.1 inHg. Scaling from the Kestrel readings of July 7 and 9 by elevation is also fine. The resulting ppm is about 28, 33, 39 and 40. |
| c2 | 6 | Each distance has the keyed ppm removed and the correct ppm for that set-up applied. | Correction is (correct ppm minus keyed ppm) x distance. Keyed values: 0.0 on July 7, 7.7 then 19.3 on July 8, 27.1 all day on July 9. Correct values, each within 1.5 ppm: set-ups 1 to 3 = 28, 30, 32; set-ups 8 to 10 = 27, 32, 38. Example: TR-3 to TR-4 (set-up 4) grows by about 12 mm, and LPWA 31 to LPWA 47 (set-up 8) does not change. |
| c3 | 10 | LPWA 47 observations are corrected for having been made over the wrong punch mark. | Finds that the crew used the deep 1987 mark on July 8 and July 9 while the published position is the shallow mark 0.13 ft away, and corrects for it. Either adds a separate point for the deep mark (N 248,096.482, E 2,483,651.077 US ft, within 0.005) and uses it for all LPWA 47 set-ups and sights, or applies the equal eccentric correction. All observations are kept. The list still shows the published LPWA 47 position. |
| c4 | 10 | Final coordinates of TR-1 to TR-8 match the key. | All eight within 0.02 ft in north and in east. N / E: TR-1 247138.039 / 2476912.379. TR-2 246648.580 / 2478213.897. TR-3 247619.489 / 2478998.265. TR-4 248130.187 / 2480928.070. TR-5 247107.358 / 2482325.997. TR-6 249629.779 / 2477392.232. TR-7 250421.046 / 2479672.395. TR-8 250127.057 / 2481976.923. |
| c5 | 10 | Level differences are corrected for rod scale and rod temperature, with the right sign. | Multiplies each section by about 1 + 0.000046 + 0.0000096 x (rod temperature - 20), roughly 110 to 190 ppm, so every height difference gets larger. R-14 to BM 12 changes from about -150.700 m to -150.724 m, and BM 12 to BM 22 gains about 0.027 m (0.087 ft). |
| c6 | 9 | BM 12 is kept, and the memo explains why the crew's advice to drop it is wrong. | Holds BM 12 and tells Mr. Marquez it has not moved (under 0.02 ft), so his shaft inverts stand. Gives the cause: long rods make both hillsides read short, about 0.08 ft high coming down and 0.10 ft short going up, and the two cancel rim to rim. Supports this with at least one independent point: closure after correction near 0.01 ft, trigonometric heights through the traverse, the 2021 check levels, or that the direction of the misfit does not suit a disk struck or settled. |
| c7 | 7 | Creek crossing levels are corrected for the level's line-of-sight error on the unequal sights. | Uses the test log (about 15 to 16 seconds, line inclined up, never stored in the level) with the 77 m difference between sights on BM 12 to TR-4. TR-4 rises by about 0.018 to 0.020 ft relative to BM 12. Says that forward and back runs agree only because the level stood on the west bank both times. |
| c8 | 7 | Final elevations of TR-1 to TR-8 match the key. | In US ft. TR-1 2192.697, TR-2 1994.472, TR-3 1857.845, TR-4 1866.157 and TR-5 2108.101, each within 0.008. TR-6 2206.299, TR-7 2103.429 and TR-8 2294.326, each within 0.04. TR-8 was sighted one way only, so it needs the curvature and refraction correction. Without it TR-8 comes out near 2294.20. |
| c9 | 6 | Tunnel line figures and the single surface factor are right. | Grid azimuth 72-41-38 (within 2"), grid length 1,801.46 ft, true horizontal length at springline 1,801.65 ft (within 0.01), which is longer than grid. Single surface factor 0.99989 (0.999892 to 0.999893), used by dividing grid by the factor, with a statement that it is not for the rims, control lines or long lines. |
| c10 | 8 | Range monuments sit at the best offsets that the utilities and easements allow. | West: 80 ft and 383 ft back from the launch shaft centre. East: 60 ft and 292 ft beyond the reception shaft centre. Clearances are measured square to each utility, not along the centreline. Coordinates N / E: west near 247723.13 / 2479018.95, west far 247633.00 / 2478729.67, east near 248300.67 / 2480872.52, east far 248369.68 / 2481094.02, each within 0.02 ft. |
| c11 | 4 | Set-out azimuths, angles and ground distances for the monuments are right. | Backsight TR-7 throughout. From TR-3: west near azimuth 11-17-16, angle 357-45-29, 105.70 ft. West far 272-52-45, 259-20-58, 268.96 ft. From TR-4: east near 341-57-13, 10-40-54, 179.32 ft. East far 34-43-08, 63-26-49, 291.40 ft. Allow 30" (40" at 105.70 ft) and 0.02 ft. If the monuments are placed elsewhere, mark against the worker's own coordinates. |
| c12 | 5 | Memo says the east pair falls short of 250 ft and limits how the pairs may be used. | States that the east base is 232 ft (230 to 232), under the 250 ft rule, and that base length was given up because the gas main, sewer, easement and 60 ft movement zone cannot be. Says guidance must be oriented from the longer adjusted lines (such as TR-3 to TR-7) with the pairs as a check, and supports it with a figure: centring errors of 2 to 3 thousandths of a foot at each mark turn a base this short by several seconds, or 0.03 to 0.06 ft over the drive. |
| c13 | 5 | Memo answers whether the control is inside its share of the breakthrough tolerance. | Gives a 95% figure between the two shafts taken from the adjustment, about 0.01 to 0.03 ft lateral and 0.004 to 0.015 ft vertical, and says both are inside 0.05 ft and 0.033 ft. Makes clear that this covers the control only, not the contractor's guidance. |
| c14 | 3 | A reviewer can follow one line from raw reading to final value, and the memo leads with the answers. | Pick TR-3 to TR-4. The workbook shows mean readings, keyed and correct ppm, reduction to grid and residual, with units and live formulas or a clear calculation trail. The memo is three pages or less and ready to sign, with the numbers Mr. Marquez asked for near the top. |

Fatal mistakes:

- Distances are not reduced to the state plane grid, or feet and metres are mixed, so that any traverse point is wrong by more than 0.3 ft.
- A range monument is placed on top of or within 5 ft of the gas main or the water main, or outside the easement.
- A shaft centre is moved or the published shaft coordinates are changed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
