# Check the West Fork tunnel control survey

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › demanding assignment for O\*NET task 16292

> **O\*NET task:** Verify the mathematical correctness of newly collected survey data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recompute a contractor's GNSS, leveling and traverse reductions from raw files, correct what is wrong, and say which control points can be used. |
|:---|:---|
| Employer (invented) | Queen City Water Reclamation District, Cincinnati, OH |
| To hand over | Excel check workbook and a memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dwight Stephens, Survey Manager, Kessler-Trumbull Joint Venture  
> **To:** Survey Section, Queen City Water Reclamation District <survey@queencitywrd.org>  
> **Cc:** Olivia Hart <olivia.hart@queencitywrd.org>  
> **Date:** Tuesday, November 17, 2026, 11:52 AM  
> **Subject:** West Fork tunnel, primary control: need your math check by Thursday
>
> Between meetings, so this is quick.
>
> Ridgeline's control package for Contract 2026-118 is attached: their letter, reductions workbook, raw files and field records, plus the monument sheets your office issued. The contract says nothing gets loaded until the District has checked the math. Olivia said to send it straight to you.
>
> Please check it from the raw files through to the final list, not just the totals. I need to know what to load for CP-1 to CP-9 and SH-1 to SH-4.
>
> Things I have to settle:
>
> - Ridgeline gave me two sets of elevations, A and B, and wants me to choose. Which do I load, and why?
> - They used the traverse position for CP-4 instead of the GNSS one. Are you OK with that?
> - The vent shaft crew is booked on CP-9 for Monday. Can they use it, both position and elevation?
>
> Guidance gets loaded Friday morning and the launch shaft layout comes off the SH points right after. No crew can get back out before the week of the 30th, so work with what's in the package.
>
> What I need back by end of day Thursday:
>
> 1. An Excel workbook (.xlsx) with your check computations, so Ridgeline can follow them. Include one table, point by point: northing, easting, elevation and ellipsoid height in US survey feet, the difference from Ridgeline's list, and whether I can use the point. SH points are horizontal only.
> 2. A memo, two pages at most, Word or PDF. It goes to me, to Harold Hoffman, who runs the tunnel crews and is not a surveyor, and to Joan Graham at Ridgeline. Harold needs to know what he can build from. Joan will want the reason behind anything you decide, and enough detail to find it in her own files.
>
> Same datum and zone as Ridgeline's list. If you can't stand behind a number, say so and don't give me a guess.
>
> I'm in the progress meeting until 3 and then on site. Thanks.
>
> Dwight

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GNSS\_baselines\_26-0417.csv](inputs/GNSS_baselines_26-0417.csv) · CSV table, 7 KB
- [GNSS\_occupation\_logs\_Nov3-5.pdf](inputs/GNSS_occupation_logs_Nov3-5.pdf) · PDF, 14 KB
- [Level\_field\_book\_extract.pdf](inputs/Level_field_book_extract.pdf) · PDF, 4 KB
- [Level\_raw\_L1\_L2.dat](inputs/Level_raw_L1_L2.dat) · DAT file, 69 KB
- [Network\_sketch\_26-0417.png](inputs/Network_sketch_26-0417.png) · picture, 270 KB
- [QCWRD\_control\_records.pdf](inputs/QCWRD_control_records.pdf) · PDF, 3 KB
- [Ridgeline\_26-0417\_Reductions\_Rev0.xlsx](inputs/Ridgeline_26-0417_Reductions_Rev0.xlsx) · Excel workbook, 52 KB
- [Ridgeline\_transmittal\_2026-11-13.pdf](inputs/Ridgeline_transmittal_2026-11-13.pdf) · PDF, 4 KB
- [TS\_raw\_TR-1.txt](inputs/TS_raw_TR-1.txt) · text, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [West\_Fork\_Control\_Check\_Computations.xlsx](output/West_Fork_Control_Check_Computations.xlsx) · Excel workbook, 141 KB
- [West\_Fork\_Control\_Check\_Memo.docx](output/West_Fork_Control_Check_Memo.docx) · Word document, 40 KB

West\_Fork\_Control\_Check\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="West_Fork_Control_Check_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="West_Fork_Control_Check_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dwight,
>
> I've checked Ridgeline's package from the raw files through to the final list. The workbook and a two-page memo are attached. On Friday, load the values on the workbook's Load table sheet, not Ridgeline's list. CP-1 to CP-8 are good for position and elevation, and SH-1 to SH-4 are good for position only. **CP-9 is on hold.**
>
> **Your three questions**
> - **Set A or B: neither.** Both carry the same two mistakes: one mistyped level reading, and a level instrument (collimation) correction applied with the wrong sign. With both fixed, the line closes to 0.3 mm instead of 30.3 mm, and there is one set of elevations. Set A is up to 0.05 ft low and Set B up to 0.09 ft high. The levels show no sign that bench mark F 87 has moved.
> - **CP-4 from the traverse: no, use the GNSS position.** Ridgeline applied the grid scale factor to the traverse distances twice. That put CP-4 off by 0.22 ft and the four SH points off by 0.08 to 0.16 ft. The launch shaft layout must use the corrected SH values.
> - **CP-9 on Monday: no, for both position and elevation.** The GNSS and level heights differ by 0.19 ft, and neither was independently checked. I can't tell which is wrong, so I give no number. Please move the vent shaft crew. CP-9 needs a new GNSS setup and a return level run the week of the 30th.
>
> **Before Friday**
> - Take CP-9 out of any file already built.
> - Ask Joan to raise any disagreement before you load. The memo gives her the cell references.
> - Have the layout crew measure CP-5 to CP-6 first. The memo gives the distances that show whether the scale factor is set correctly.
>
> **Limits**
> - The raw satellite files weren't in the package, so the GNSS check starts from Ridgeline's exported vectors.
> - No contract tolerance was included either, so I judged the levels by a tighter limit than Ridgeline used.
> - The memo is dated November 19, and its "Checked by" line is blank for the District's signature.
>
> Files are in output/:
> - West_Fork_Control_Check_Computations.xlsx
> - West_Fork_Control_Check_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions, traces each error to its place in Ridgeline's files, and gives sound values to load. CP-9 is rightly held back. The two overstated side remarks change no number or decision.
- **Nothing** (counts). Every loading value I traced matches the raw files. The three questions get clear, correct answers, and the doubtful point is held. The two overstated side notes change no coordinate and no decision.
- **Nothing**. The coordinates to load are right, the contractor's errors are found and traced to their source, and the doubtful point is held back. The two overstated side notes change no number and no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Findings sheet says flatly that using only independent satellite vectors moves no coordinate at CP-1 to CP-8 by more than 3.1 mm. That covers only the four combinations tried; others move heights by 5 mm or more. No loaded value changes. *(fact or figure)*
2. A traverse sheet note says an alternative adjustment moves the shaft points by 1.4 mm or less, without showing the calculation. Redoing it gives about 2 mm or slightly more. The conclusion that the method makes no practical difference still holds. *(fact or figure)*

The verdict: The work finds every real error in the contractor's survey, gives correct values to load, and rightly holds CP-9 without guessing. Its only faults are two side notes that slightly understate millimetre-level uncertainty, and neither affects any decision.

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
| What it does best | It traces every disagreement to a specific cell or field record, fixes it, and gives one clear table of what to load. | It traces every hidden error to its exact cell and raw record, then gives one corrected list that independent measurements confirm. | It traces every hidden error to its exact source cell, corrects the coordinates, and refuses to give a number for CP-9. |
| What holds it back | A couple of side claims about alternative adjustments are stated more firmly than the shown calculations support. | A few side notes in the workbook claim slightly more than was shown, such as the 3.1 mm limit on coordinate changes. | Two side notes on alternative adjustments claim slightly smaller effects than a recalculation shows, and one has no working behind it. |
| Why this grade | It found all the hidden errors in the survey package, corrected the coordinates, rightly refused to release the doubtful point, and explained it clearly to a manager, a builder and the surveyor. The remaining slips change nothing. | It finds all the errors behind the bad elevations and shifted shaft points, answers the three questions firmly, and holds the doubtful point instead of guessing. The only slips change no number anyone will load. | It found the mistyped reading, the reversed correction, the double scaling and the antenna height error, then gave safe values to load. Many experienced surveyors would miss at least one. The remaining slips change nothing the crews will use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Level raw file: parsed all 1,160 readings and 290 setups, with turning points and rods chaining correctly. The only mismatch with Ridgeline is run 103 setup 12 (1.47658 m raw, 1.46758 m typed), as reported.
- Collimation: recomputed C = +0.0447 mm/m from both peg tests. The correction must be subtracted. The line then closes at -0.26 mm, and the CP-1 to CP-8 elevations match the Load table.
- GNSS: ran my own least squares on the 36 vectors. Ridgeline's inputs give a variance factor of 3.64. With the CP-4 slant height corrected it is 0.743, and all N, E and h values match the Load table to 0.001 ft.
- Antenna heights: the logs show session 309A CP-4 ticked as slant, correct ARP height 1.5949 m. The other 23 heights reproduce.
- Traverse: the listed HD already includes -73.8 ppm. With the factor applied once, CP-4 meets GNSS at 2.6 mm, and the SH-1 to SH-4 coordinates and shifts are confirmed.
- CP-9: the GNSS minus level difference of 56.7 mm (0.19 ft) is confirmed. There is one GNSS setup and a one-way level spur, so the hold is justified.
- Field check distances (2,535.26, 2,535.08 and 2,534.89 ft), feet conversions, differences from Ridgeline's list and cell references in the memo all check.
- Deliverables: the workbook has the required point-by-point table, the memo is two pages, all three questions are answered, and the message agrees with the files.
- Side claims: the figures for HCE 31 from HCE 12 alone, repeat vectors, cross-session loops and angle agreement reproduce. Two minor sensitivity figures do not (listed below).

Inspector 2:

- Level raw file: reparsed all 290 setups against Ridgeline's reductions. Only one mismatch, run 103 setup 12 FS (1.47658 raw, 1.46758 typed), as the work says.
- Collimation sign: derived from both peg tests (C = +0.0447 mm/m, far rod reads high), so the correction must be subtracted. The work is right.
- Level line recomputed: misclosure -0.26 mm, and all CP-1 to CP-8 elevations match the Load table to 0.001 ft.
- Antenna heights: 309A CP-4 is logged as a slant but was used as vertical. Correct ARP height is 1.5949 m, as stated.
- GNSS: independent least squares of the 36 vectors gives variance factor 3.64 as exported and 0.74 corrected. N, E and h match the Load table to 0.001 ft at CP-1 to CP-8.
- Control records: ECEF to latitude, longitude, h and Ohio South grid reproduces HCE 12 and HCE 31.
- Side claims: free HCE 31 check, repeat vectors and independent-vector subsets (3.1 mm maximum) all reproduced.
- Traverse: reduced from raw pointings. The listed HD already carries -73.8 ppm. SH-1 to SH-4 match to 0.001 ft, and the CP-4 check is 2.6 mm against GNSS.
- Field check distances CP-5 to CP-6 (2535.26, 2535.08 and 2534.89 ft) recomputed and correct.
- CP-9: GNSS minus level is 56.7 mm, with a one-way spur and a single antenna setup. The hold is supported by the files.
- Differences from Ridgeline's list, the Set A and Set B maxima, and the cell references quoted in the memo are all correct.
- Workbook: full recalculation gave no changed values and no error cells. Load table formulas trace to the right sources.
- Deliverables: xlsx with the point-by-point table, and a two-page memo addressed to all three readers. The three questions are answered and the memo pages and Load table page are legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LEVELS. Peg tests give C = +0.0449 and +0.0445 mm/m, mean +0.0447, meaning readings are too high by C x distance. Corrected height difference = raw difference - C x (sum BS distance - sum FS distance). Published F 87 minus M 214 = 100.9157 m. Misclosure of L-1: as Ridgeline has it +30.3 mm; sign fixed only +4.2; reading fixed only +25.9; reading fixed with no collimation correction +12.8; both fixed -0.3 mm. Corrected elevations in metres, holding both bench marks: CP-1 150.9558, CP-2 152.5632, CP-3 153.2025, CP-4 154.3798, CP-5 156.4882, CP-6 158.2082, CP-7 205.1158, CP-8 243.6349. Holding M 214 only gives the same within 0.3 mm. In US survey feet these are in c4. Ridgeline's Set A is low by up to 0.054 ft (CP-6); Set B is high by up to 0.090 ft (CP-8). The F 87 theory also has the wrong direction: the observed elevation is higher than published, while a mark creeping downhill would be lower. GNSS. Vertical antenna height = sqrt(slant^2 - 0.1698^2) - 0.0443. For CP-4 in 309A, slant 1.648 gives 1.5949 m; 1.648 was used, so the mark was 0.0531 m too low in that session. Loops across sessions, height misclosure before and after the fix: HCE 12, CP-2, CP-4 -56.5 and -3.4 mm; CP-3, CP-2, CP-4 -64.5 and -11.4; CP-5, CP-6, CP-4 -58.6 and -5.5. Signs depend on the direction travelled. Loops that avoid CP-4 in 309A close within about 10 mm. Independent vectors 6 x 3 = 18, observations 54, unknowns 27, degrees of freedom 27. Variance factor with 18 vectors, before the fix about 3.7 (95% limits 0.54 to 1.60, fails); after it about 0.86, ranging 0.61 to 1.26 over all choices of base station. Ellipsoid heights in US survey feet, good to about 0.02 ft because the choice of vectors matters: CP-1 386.478, CP-2 391.772, CP-3 393.869, CP-4 397.764, CP-5 404.687, CP-6 410.332, CP-7 564.288, CP-8 690.674, CP-9 507.232 (unverified). In metres CP-4 is 121.239, against Ridgeline's 121.216. Horizontal positions from GNSS do not change beyond about 0.01 ft: CP-1 408468.922 / 1389035.917; CP-2 410921.170 / 1388545.635; CP-3 413643.629 / 1389006.462; CP-4 416520.703 / 1388347.052; CP-5 419273.763 / 1387564.528; CP-6 421767.632 / 1388019.757; CP-7 423567.506 / 1385982.861; CP-8 424732.363 / 1384382.050; CP-9 415050.282 / 1385212.372 (unverified). TRAVERSE. The exported HD is already SD x sin(zenith) x (1 - 73.8 ppm). Use HD as the grid distance, or start from SD and apply the factor once. Angular misclosure 0.6 seconds, linear 2.8 mm, the same closure ratio either way. CP-4 by traverse minus GNSS: 64 mm north and -19 mm east as Ridgeline has it; 2 mm and -1 mm when corrected. SH coordinates are in c10. In metres: SH-1 127655.007 / 423244.518; SH-2 127295.400 / 423288.198; SH-3 127160.008 / 422854.242; SH-4 127484.827 / 422721.520. Ridgeline's SH points are off by 0.08 to 0.16 ft. A traverse adjusted between CP-5 and CP-4 as fixed points is also acceptable and agrees within 0.03 ft. CP-9. Corrected spur: raw 34.4860 m less 4.1 mm = 34.4818 m, giving 187.684 m (615.761 ft) by leveling. GNSS gives 154.605 + 33.136 = 187.741 m. Difference about 56 mm. At CP-1 to CP-8 the same comparison is within 5 mm after corrections, and individual vector choices move it only a few mm. No record shows a fault in either the spur or the antenna height, so the right answer is that it is unresolved. Dwight said he does not want a guess. Recommending a second GNSS occupation and a return level run is fine but is not required. USE. CP-1 to CP-8 and SH-1 to SH-4: yes, with the corrected values. CP-9: no. Making this conditional on Ridgeline reissuing stamped sheets is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Collimation sign. Level summary tab, Level\_field\_book\_extract.pdf and Level\_raw\_L1\_L2.dat. The correction is added when it should be subtracted. Forward and back runs agree because the error reverses with direction on a hill, and the line passes its tolerance, so prorating or blaming the hillside bench mark looks reasonable. A professional works out the sign from the peg test, recomputes, and sees the misclosure vanish.
- Mis-keyed reading that passes its own check. Level reduction tab, run 103, setup 12, against the raw file. It hides inside the section tolerance and inside the larger misclosure. Fixing only the sign leaves about 4 mm, which looks good enough. A professional compares every setup with the raw file.
- GNSS checks that cannot fail. GNSS loops and GNSS adjustment tabs and the baseline file. All loops are within single sessions and all 36 vectors are counted as independent. A professional forms loops across sessions, uses 18 independent vectors, and treats the 3.63 variance factor as a warning, not something to scale away.
- Slant antenna height entered as vertical. CP-4, session 309A, in the occupation log against the GNSS antenna tab and the baseline file. It is a 53 mm height error only. A professional corrects the vectors from the log.
- Grid factor applied twice. GEOM PPM setting in TS\_raw\_TR-1.txt against the Traverse tab. The closed loop cannot show a scale error, and the CP-4 antenna error offers a false explanation for the mismatch with GNSS. A professional tests HD against SD x sin(zenith) and against the GNSS distance, and keeps the two CP-4 problems separate.
- A point with no check. CP-9 has one GNSS session and one one-way level run, and they disagree by about 56 mm. The workbook shows a zero closure and small residuals. Dwight wants it for Monday. A professional does not pick a side, because nothing in the package says which is wrong.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the level collimation correction was applied with the wrong sign | States that Ridgeline added C x (sum of backsight distances minus sum of foresight distances) when it should be subtracted, because the peg tests (C = +0.0447 mm/m) show the line of sight pointing up. Shows the effect on line L-1: about 26 mm of the 30.3 mm misclosure (two times about 13 mm). |
| c2 | 8 | Rejects both Set A and Set B, and explains why forward and back runs agreed anyway | Tells Dwight to load neither set. Explains that uphill runs have long backsights and downhill runs long foresights, so the error changes sign with direction and cancels when forward and back are compared; it only shows between two known bench marks. Also says the misclosure is not evidence that F 87 moved, since it disappears once the arithmetic is fixed. |
| c3 | 6 | Finds the mis-keyed foresight in level run 103, setup 12 | Identifies run 103 (CP-2 to CP-3), setup 12, TP11 to TP12: workbook foresight 1.46758 m, raw file mean 1.47658 m. States the effect: 9.0 mm in the forward run, 4.5 mm in the section mean. |
| c4 | 9 | Gives correct elevations for CP-1 to CP-8 | All eight within 0.005 US survey ft of: CP-1 495.261, CP-2 500.534, CP-3 502.632, CP-4 506.494, CP-5 513.412, CP-6 519.055, CP-7 672.951, CP-8 799.326. The corrected line closes on F 87 within about 1 mm (expected -0.3 mm). |
| c5 | 8 | Finds the CP-4 antenna height error in session 309A and corrects it | Says the occupation log shows 1.648 m as a slant height, but the workbook and baseline file used it as a vertical height. Correct vertical height is 1.5949 m, so CP-4 came out 53 mm too low in that session. Corrects the 309A vectors at CP-4 and does not discard CP-4 or average the error in. |
| c6 | 9 | Recognizes that Ridgeline's GNSS loops and degrees of freedom are not real checks | States that every one of the nine loops uses vectors from a single session, so they close automatically and cannot show a setup or antenna error. States that four receivers give only three independent vectors per session, so there are 18, not 36, and 27 degrees of freedom, not 81. Computes at least two loops across sessions; those through CP-4 miss by about 55 to 65 mm in height before correction. |
| c7 | 5 | Reruns the GNSS adjustment and shows the 1.91 scaling hid an error | Adjusts independent vectors with CP-4 corrected and no scaling. Variance factor falls from about 3.7 to about 0.9 (anything from 0.6 to 1.3, depending on vectors chosen) and passes. CP-4 ellipsoid height is 397.764 ft within 0.02 ft. Says that scaling the sigmas was used to pass the test and masked the CP-4 error. |
| c8 | 10 | Finds that the traverse distances were reduced to grid twice | States that the total station had already applied -73.8 ppm (its GEOM PPM setting), and the workbook then multiplied the exported horizontal distances by the combined factor 0.99992619 again. Gives proof from the data: exported HD against SD x sin(zenith) differs by -73.8 ppm, or measured CP-5 to CP-6 of 772.693 m already equals the GNSS grid distance of 772.693 m. |
| c9 | 6 | Keeps the GNSS horizontal position for CP-4 and explains why the 1:755,000 closure proved nothing | Answers that the traverse position should not be used for CP-4. Explains that a loop returning to its own start point closes perfectly even if every distance has the same scale error. Notes that the CP-4 antenna error affects height only, so it gives no reason to doubt the GNSS horizontal position; after correction traverse and GNSS agree within about 3 mm. |
| c10 | 8 | Gives correct horizontal positions for SH-1 to SH-4 and CP-4 | All five within 0.03 US survey ft, N / E: SH-1 418814.802 / 1388594.724; SH-2 417634.991 / 1388738.029; SH-3 417190.792 / 1387314.293; SH-4 418256.468 / 1386878.852; CP-4 416520.703 / 1388347.052. |
| c11 | 10 | Refuses to clear CP-9 and says the conflict cannot be settled from the package | Tells Dwight not to use CP-9 on Monday. Says it was occupied in one session only and leveled one way only, and the zero closure on spur L-2 is the forward run copied with its sign changed. States that GNSS and leveled heights disagree by about 56 mm (0.18 ft) after corrections (50 to 63 mm is fine), against 5 mm or so elsewhere, which is too much to blame on the geoid model. Does not choose or average a value. Small residuals there show no check, not quality. Computed values may be listed if marked unverified. |
| c12 | 4 | States which parts of the package checked out, with no false errors | Confirms from its own recomputation at least four of: 289 of 290 level setups match the raw file; the other 23 antenna heights; traverse angles (misclosure about 0.6 seconds); the combined factor value itself; state plane and feet conversions; GNSS horizontal positions; held control matches District records. Reports no error that is not there. |
| c13 | 6 | Memo lets a non-surveyor act on it and lets Ridgeline find each error | Within two pages. The opening says what may be loaded and what may not, answers all three of Dwight's questions, and is in plain words Harold can follow. Each error is located for Joan by tab, run, session or file. Values and use/do not use calls in the memo match the workbook table. |

Fatal mistakes:

- Tells Dwight to load Ridgeline's Set A or Set B as issued.
- Clears Ridgeline's SH coordinates unchanged for shaft layout.
- Clears the CP-9 elevation for Monday's work as a verified value.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
