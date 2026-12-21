# Analyze eddy current data for a condenser

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Non-Destructive Testing Specialists](../README.md) › everyday assignment for O\*NET task 16626

> **O\*NET task:** Interpret the results of all methods of non-destructive testing (NDT), such as acoustic emission, electromagnetic, leak, liquid penetrant, magnetic particle, neutron radiographic, radiographic, thermal or infrared, ultrasonic, vibration analysis, and visual testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret eddy current signals from a fishing vessel's 168-tube condenser, then produce a tube-by-tube results workbook and a tubesheet map the plugging crew can work from. |
|:---|:---|
| Employer (invented) | Chuckanut Exchanger & Tube Service, Inc., Bellingham, WA |
| To hand over | Excel results workbook with sizing curves, and a one-page PDF tubesheet map |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Angela Garrett <agarrett@chuckanutexchanger.com>  
> **To:** Tariq Ellis <tellis@chuckanutexchanger.com>  
> **Cc:** Mark Porter <mporter@chuckanutexchanger.com>  
> **Date:** Wednesday, May 20, 2026, 7:40 AM  
> **Subject:** Job 26-0147, F/V Marrowstone condenser: final eddy current analysis
>
> Tariq,
>
> Olga Gonzales finished scanning the seawater condenser on the Marrowstone yesterday. Her data are attached. Please complete the final analysis and have it to me by noon tomorrow, Thursday.
>
> I need two files:
>
> 1. An Excel workbook with the result for every tube in the bundle, all 168. For each reportable signal, please give the code, the depth where one applies, the location, and the scan and signal number it came from. Include the sizing curves you used on their own sheet.
>
> 2. A one-page PDF map of the tubesheet, viewed from the FTE as on drawing C-1187. Color each tube by its deepest wall loss: under 20%, 20 to 39%, 40 to 59%, and 60% or more. Tubes already plugged, and any tube we could not test over its full length, should be easy to tell apart from the rest.
>
> Please work to Technique Sheet ET-TS-014, including its codes and its way of giving locations.
>
> The owner has set the plugging limit at 60% wall loss. Mark Porter's crew will be aboard on Friday and will plug directly from your map, so please mark those tubes plainly and list them by row and tube number on the same page. Heather Reyes, the vessel's chief engineer, will receive a copy of both files. She will decide what is done about any tube not fully tested.
>
> The vessel leaves for Bristol Bay on May 28, and the crew will not have another opportunity to open the condenser before the season.
>
> Thank you for your attention to this.
>
> Angela Garrett  
> Inspection Manager, ET Level III  
> Chuckanut Exchanger & Tube Service, Inc.  
> Bellingham, Washington
>
> Attachments: signal table, signal prints, calibration record, scan log, drawing C-1187 (DXF and PDF), ET-TS-014 Rev 2

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0147\_C1\_calibration\_record.xlsx](inputs/26-0147_C1_calibration_record.xlsx) · Excel workbook, 12 KB
- [26-0147\_C1\_scan\_log.xlsx](inputs/26-0147_C1_scan_log.xlsx) · Excel workbook, 12 KB
- [26-0147\_C1\_signal\_prints.pdf](inputs/26-0147_C1_signal_prints.pdf) · PDF, 756 KB
- [26-0147\_C1\_signal\_table.csv](inputs/26-0147_C1_signal_table.csv) · CSV table, 6 KB
- [C-1187\_tube\_layout.dxf](inputs/C-1187_tube_layout.dxf) · CAD drawing (DXF), 74 KB
- [C-1187\_tube\_layout.pdf](inputs/C-1187_tube_layout.pdf) · PDF, 37 KB
- [ET-TS-014\_Rev2\_technique\_sheet.docx](inputs/ET-TS-014_Rev2_technique_sheet.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0147\_C1\_ECT\_results.xlsx](output/26-0147_C1_ECT_results.xlsx) · Excel workbook, 52 KB
- [26-0147\_C1\_tubesheet\_map.pdf](output/26-0147_C1_tubesheet_map.pdf) · PDF, 18 KB

26-0147\_C1\_tubesheet\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0147_C1_tubesheet_map.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Angela,
>
> The final analysis for Job 26-0147 is done. The workbook and the one-page tubesheet map are attached. **Eleven tubes are at or over the 60% limit and need plugging, and one tube could not be fully tested.**
>
> | Row | Tube | Wall loss | Code and location |
> |---|---|---|---|
> | 1 | 2 | 69% | WAR at S2 |
> | 1 | 3 | 73% | WAR at S3 |
> | 9 | 7 | 71% | IDP, FTE + 2.9 |
> | 10 | 5 | 67% | IDP, FTE + 2.8 |
> | 11 | 7 | 85% | IDP, FTE + 3.1 |
> | 12 | 1 | 77% | ODP, S4 + 19.3 |
> | 13 | 8 | 70% | IDP, S2 + 6.3 |
> | 14 | 4 | 87% | IDP, S2 + 15.5 |
> | 15 | 2 | 74% | IDP, S2 + 9.5 |
> | 15 | 3 | 99% | IDP, S2 + 13.9 |
> | 16 | 1 | 69% | IDP at S3 |
>
> The deepest tube below the limit is 53% (row 8, tube 1), so no tube is close to the line.
>
> **Needs attention before Friday**
> - **Row 15, tube 3:** The signal matches the through-wall hole in the standard. Please tell Heather to treat this tube as leaking.
> - **Row 12, tube 8:** The probe stops 71 in. from the FTE, even after two brushings. The last 49 in., including S3 and S4, have no data. The deepest wall loss in the tested part is 34%. It is not on the plug list, because the decision is Heather's.
> - **Chance to finish that tube:** Olga could not pull it from the RTE because the return head was on. If the head comes off for plugging on Friday, the rest could be tested from that end. She would need to be aboard with the probe and standards.
> - **Mark's crew:** The map is drawn from the FTE. From the RTE it is reversed, left for right, and the map says so.
>
> **Other tubes**
>
> | Deepest wall loss | Tubes |
> |---|---|
> | 40 to 59% | 15 |
> | 20 to 39% | 20 |
> | Under 20%, or none found | 118 |
> | Already plugged (2-7, 10-7, 15-4) | 3 |
>
> **Judgment calls for your review**
> - ET-TS-014 does not name a curve fit, so I used straight lines between the calibration points. A smooth curve changes no depth by more than 2 points and moves no tube to another color.
> - NDD tubes and tubes with only dents or deposits are colored "under 20%".
> - For the six tubes pulled twice, I used only the later scan.
>
> The analyst and reviewer sign-off lines on the Summary sheet are blank.
>
> Files are in output/:
> - 26-0147_C1_ECT_results.xlsx
> - 26-0147_C1_tubesheet_map.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every tube from the raw readings and all depths, codes and locations matched. The 11 tubes to plug are right and plainly marked, and the one partly tested tube is clearly set apart.
- **Nothing** (counts). I recalculated every depth, location and code from the raw data and all matched. The 11 tubes to plug, the one partly tested tube and the map are right and clearly marked. Only the normal signatures remain.
- **Nothing**. Recalculating every depth from the calibration readings gave the same results. The 11 tubes to plug are right and clearly marked, the map matches the drawing, and the one partly tested tube is plainly flagged for the chief engineer.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook and map can be relied on: all 168 tubes are accounted for, every depth and location matches the scan data, and the 11 tubes to plug are correct and plainly marked. The partly tested tube is kept separate for the chief engineer.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The plug list and map are correct and unmistakable, and every depth traces back to its scan, signal and the right calibration curve. | Every depth, code and location matches the technique sheet, and the map tells the plugging crew exactly which 11 tubes to plug. | Every depth, code and location checks out against the calibration data, and the map gives the plugging crew an unmistakable list of 11 tubes. |
| What holds it back | The analyst and reviewer sign-off lines are blank, and the tube-by-tube sheet prints very small. | The analyst and reviewer lines are unsigned, and the blocked tube's options for the chief engineer are only briefly explained. | The map tells the crew to plug both ends but does not warn that the return head was still on during testing. |
| Why this grade | My recalculation matched all 11 plug tubes and every depth. It handled repeat scans, wear versus internal pits, and the blocked tube correctly. The crew could plug straight from the map, and few professionals document it this well. | I recalculated every reported depth and all agreed. It avoided the traps: replaced scans, two calibration groups, inside pits hidden at supports. The one-page map is clear enough to plug from directly, with a tick-box list. | I recalculated all the depths and they matched. The traps (repeat scans, pits hidden at supports, small dents, two calibration groups) were handled correctly, and the one-page map can be used directly for plugging. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every tube's depth from the raw readings and all matched. The 11 tubes to plug are right and clearly marked, the partly tested tube is flagged for the chief engineer, and both files follow the technique sheet.
- **Nothing** (counts). I recalculated every depth, code and location from the raw readings and all matched. The map colors, 11-tube plug list and partly tested tube are right and plainly marked, so the crew can plug from it.
- **Nothing**. I re-sized every signal from the calibration readings. The depths, codes, locations and all eleven tubes to plug match. The map follows the drawing, is clear to plug from, and the partly tested tube is flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work correctly sizes every defect, accounts for all 168 tubes, and gives the crew a clear map naming the right 11 tubes to plug. It sets apart the one tube that could not be fully tested, and no errors were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The plug list is right, and the one-page map shows it so plainly that a crew could plug straight from it. | The plug list is correct, traceable to each scan and signal, and shown on a map a crew can plug from directly. | It names the right eleven tubes to plug, each traceable to its scan, signal and sizing curve, on a map a crew can work from. |
| What holds it back | The all-tube results sheet prints very small, and the analyst and reviewer sign-off lines are left blank for others to complete. | The printed tube-by-tube sheets are small and dense, and the sign-off lines are left blank for someone to complete. | The tube results sheet prints very small, and the analyst and reviewer sign-off lines are left blank for others to fill. |
| Why this grade | Depths I recalculated matched, including tricky signals at supports and repeat scans. All 168 tubes are accounted for, the map is ready to use, and the partly tested tube is flagged with a practical way to finish it. | It names the right eleven tubes to plug, avoids the traps in the data, accounts for every signal, flags the partly tested tube with a practical fix, and gives the crew a clear map. | Depths, codes and repeat scans I checked against the source data held up, including a hidden defect at a support. The plugging map is plain and safe to use, and the one partly tested tube is handled honestly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sized all 92 signals independently from the start-of-group calibration readings, each group on its own curves; every reported code, depth and location agrees
- Plug list: the same 11 tubes come out at 60% or more (1-2, 1-3, 9-7, 10-5, 11-7, 12-1, 13-8, 14-4, 15-2, 15-3, 16-1); the next deepest is 8-1 at 53%
- Signals at supports: P1 used throughout, wear sized on volts; 15-5 and 16-1 correctly called ID loss and sized on P1 phase
- Dents under 5.0 V (4-11, 12-12) and support mix residuals under 0.50 V are correctly left out; DEP and DNT calls match the phase patterns
- Re-pulls: the later scan is used for 7-12, 9-12, 11-3, 12-8, 14-7 and 15-1, as the technique sheet requires
- 12-8 restriction: stop at 71 in. = S2 + 23.0, 49 in. untested, and the 34% IDP in the tested length all check
- Signal prints compared with the signal table: voltages, phases, positions and tube numbers match for all 92
- Tube results sheet: 168 rows, three plugged tubes, and scan numbers agree with the scan log
- Map: all 168 tube positions match the DXF layout viewed from the FTE, and every fill color matches the workbook class
- Counts 118 / 20 / 15 / 11 / 1 / 3 = 168 agree across the map, workbook and message; the pass 1 and pass 2 split sums correctly
- Workbook formulas traced: each points to the correct group and curve, with no errors; the end-of-group calibration check figures are right
- Alternative curve fits (monotone, cubic spline, quadratic) move no tube to another color class or across the 60% limit
- Looked at the map and the main workbook pages (Summary, Reportable signals, Sizing curves, Signal table): legible, with no overlap or cut-off text

Inspector 2:

- Recalculated the depth of every sized signal from the start-of-group calibration curves, each group on its own curve: all match the workbook after rounding
- Assigned a code to all 92 signals using the ET-TS-014 thresholds and phase, then compared: 73 reported, 9 below the limit and 10 superseded, all matching
- Compared all 168 tube rows for code, depth, class, location, scan, signal number and length tested against the signal table and scan log: no differences
- Checked the re-pulls (7-12, 9-12, 11-3, 12-8, 14-7, 15-1): the last good scan is used for each
- Checked the support locations against C-1187 (24, 48, 72 and 96 in.) and the FTE or S-number plus inches format: correct
- Checked the plug list of 11 tubes in the workbook, the map and the message: they agree with each other and with my own list
- Checked the map layout, orientation, tube counts per row, colors, plugged tubes and the 12-8 marking against C-1187 and my results: they match, and the page is readable
- Checked the class counts 118/20/15/11/1/3 = 168 and the split by pass: correct
- Recalculated the end-of-group calibration drift: at most 1.3 degrees and 3.0% of volts, as stated and within limits
- Compared the values on all 92 signal prints with the CSV: identical, and the trace shapes support the codes
- Tried alternative curve fits: no tube changes class, and shape-preserving fits stay within 2 points
- Looked at all the workbook page images and the sizing curve charts: complete and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tube count closes at 168: 3 already plugged (2-7, 10-7, 15-4), 52 with wall loss, 14 with only dents or deposits, and 99 NDD. 12-8 is inside the 52 because it has an ID pit in the tested length.
   - The work **agrees**
2. Eleven tubes are at 60% or more (about +/-3 points by curve fit): 1-2 69% wear at S2; 1-3 73% wear at S3; 9-7 71%; 10-5 67%; 11-7 85%; 12-1 77% OD; 13-8 70%; 14-4 87%; 15-2 74%; 15-3 99-100%; 16-1 69% ID pit at S3. Those without a note are ID pits. No other tube is above about 54%.
   - The work **agrees**
3. Deepest-loss bands for the 52 tubes: 5 under 20% (2-6, 4-6, 6-13, 10-8, 15-6), 21 at 20-39%, 15 at 40-59%, 11 at 60% or more. The bands are the same with linear, quadratic or cubic curves.
   - The work **agrees**
4. 15-3 at S2 + 13.9 is through-wall or nearly so: phase is 40 degrees on all four channels, which matches the through-wall hole. It is the likely leak.
   - The work **agrees**
5. Reportable signals on the scans of record: 36 ID pits, 6 OD pits between supports (2-1, 4-2, 5-12, 6-13, 8-1, 12-1), 15 OD wear at S2 or S3 in rows 1-4, 6 dents and 10 magnetic deposits. ID is below 40 degrees; OD is above 40 and rotates upward with frequency; dents are near 180 on all channels; deposits are large on Ch5 and vanish on P1.
   - The work **agrees**
6. Nine signals on scans of record are not reportable: seven support mix residuals with P1 under 0.50 V (5-5, 5-8, 7-8, 8-6, 9-4, 11-12, 13-10) and two dents under 5.0 V (4-11, 12-12). Those nine tubes are NDD.
   - The work **agrees**
7. The re-pull is the scan of record: 7-12 (scan 166, 47% at S1 + 13.1), 9-12 (scan 167, NDD), 11-3 (scan 168, 28%), 14-7 (scan 169, 52%), 15-1 (scan 170, 45%), 12-8 (scan 171). They are sized on Cal 02, including rows 7 and 9.
   - The work **agrees**
8. 12-8 is restricted at 71 in. from the FTE (S2 + 23.0). It is tested from 0 to 71 in. only, with a 34% ID pit at FTE + 4.2. The last 49 in. is untested, so it is shown apart on the map and left to the chief engineer.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
