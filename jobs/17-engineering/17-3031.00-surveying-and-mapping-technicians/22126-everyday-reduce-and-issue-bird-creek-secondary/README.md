# Reduce and issue Bird Creek secondary control

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22126

> **O\*NET task:** Perform calculations to determine earth curvature corrections, atmospheric impacts on measurements, traverse closures or adjustments, azimuths, level runs, or placement of markers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce and adjust a field traverse and level run for a bridge project, then issue the computations, a control sheet and a collector point file. |
|:---|:---|
| Employer (invented) | Hallett-Burke Constructors, Inc. (heavy civil contractor), Tulsa, OK |
| To hand over | Excel computation workbook, PDF control sheet and CSV point file |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Patel, PLS, Survey Manager <judith.patel@hallettburke.com>  
> **To:** Marisol Oliver, Survey Technician <marisol.oliver@hallettburke.com>  
> **Cc:** Keoni Olson  
> **Date:** Thursday, August 20, 2026, 7:42 AM  
> **Subject:** 26-114 Bird Creek: reduce and issue secondary control
>
> Marisol,
>
> Keoni's crew finished the secondary control at Bird Creek yesterday. I need it reduced, adjusted and ready to issue. Russell Palmer's layout crew starts on the Abutment 1 drilled shafts Monday and they'll be working off these points.
>
> Two pieces of work:
>
> - Traverse, NX-12 to NX-21, seven new points, HB-301 through HB-307.
> - Level run, BM 7 to BM 9, through all seven points plus three TBMs. There's one long shot over the creek in there.
>
> Follow SP-07 for the method and for what goes on the sheet. Final coordinates on the project grid. Russell's people will be checking between points with the gun, so make sure the ground distances are on there.
>
> Send me:
>
> 1. The computation workbook, 26-114_Control_Comps.xlsx
> 2. The control sheet, 26-114_Control_Sheet.pdf
> 3. The point file for the collectors, 26-114_Control_Points.csv
>
> I'll check and sign the sheet Friday afternoon, then it goes to Russell and to Rachel Jones for the Authority's file. I need all three by noon Friday.
>
> Attached:
>
> - NOEA_C3_Survey_Control_Data_Sheet.pdf (Owner's control)
> - 26-114_Traverse_Raw_2026-08-18.csv (collector download)
> - Field_Book_318_pp22-28.pdf (sketch, descriptions, met log, level notes)
> - SP-07_Project_Control_Reduction_Rev4.docx
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-114\_Traverse\_Raw\_2026-08-18.csv](inputs/26-114_Traverse_Raw_2026-08-18.csv) · CSV table, 5 KB
- [Field\_Book\_318\_pp22-28.pdf](inputs/Field_Book_318_pp22-28.pdf) · PDF, 82 KB
- [NOEA\_C3\_Survey\_Control\_Data\_Sheet.pdf](inputs/NOEA_C3_Survey_Control_Data_Sheet.pdf) · PDF, 55 KB
- [SP-07\_Project\_Control\_Reduction\_Rev4.docx](inputs/SP-07_Project_Control_Reduction_Rev4.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-114\_Control\_Comps.xlsx](output/26-114_Control_Comps.xlsx) · Excel workbook, 66 KB
- [26-114\_Control\_Points.csv](output/26-114_Control_Points.csv) · CSV table, 1 KB
- [26-114\_Control\_Sheet.pdf](output/26-114_Control_Sheet.pdf) · PDF, 61 KB

26-114\_Control\_Sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-114_Control_Sheet.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Judith,
>
> The Bird Creek secondary control is reduced, adjusted and ready for your check. All closures are inside the SP-07 limits.
>
> | Closure | Obtained | Limit |
> |---|---|---|
> | Angular, 9 angles | +8.5" | 15" |
> | Traverse position | 1 : 52,195 (0.111 ft in 5,769 ft) | 1 : 20,000 |
> | Levels, 1.28 mi | −0.015 ft | 0.057 ft |
>
> **Look at these before you sign**
>
> 1. **Creek crossing.** The level run crossed once, with a 574 ft foresight against a 42 ft backsight. Curvature and refraction on that setup came to 0.007 ft and is applied. As an independent check, I ran trig elevations from the traverse zeniths. HB-303 to HB-304 agrees with the levels within 0.001 ft, and the other five legs between new points agree within about 0.005 ft. The trig is not used in the elevations.
> 2. **HB-302, set 2.** This set is out because the tripod was kicked (FB 318 p 25). I meaned sets 1 and 3, per Keoni's note.
>
> **For Russell's crew**
>
> - **Layout:** The point file is grid. They need the combined factor, 0.99992191, set in the collector, or layout distances will be off about 0.08 ft per 1,000 ft.
> - **Checking between points:** They should compare against the ground distance column, with scale factor 1.0 and temperature and pressure set in the gun. At 0 ppm, the HB-303 to HB-304 leg reads about 0.02 ft short.
> - Both points are on the sheet under "Field use".
>
> **About the sheet**
>
> - It is one 11 x 17 page, with the plan at 1 in = 1,000 ft. The creek, bench marks and TBMs are plotted from the field descriptions, not surveyed positions.
> - The point-to-point table also has the two NOEA azimuth lines, NX-12 to NX-11 and NX-21 to NX-22, as extra checks.
> - Distances are inversed from unrounded coordinates, so an inverse of the printed values can differ by 0.001 ft.
> - I marked it "Not for layout until signed here". Your signature and both date lines are blank.
>
> In the workbook, start at the Summary tab. The formulas are live back to the collector record numbers and field book pages.
>
> Files are in output/:
> - 26-114_Control_Comps.xlsx
> - 26-114_Control_Sheet.pdf
> - 26-114_Control_Points.csv
>
> Marisol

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

- **Nothing**. I recalculated every position, height and distance from the field records and all matched. The voided readings, weather corrections and long creek shot were handled correctly, and the sheet and point file follow the company procedure.
- **Nothing** (counts). I recomputed every coordinate, elevation, distance and closure from the raw field records and all matched to the thousandth. The voided readings were left out, and the sheet, workbook and point file agree and follow the company procedure.
- **Nothing**. I recalculated every position, height and distance from the field records and they matched. The sheet carries everything the company procedure asks for, and the collector file is in the right format. It is ready for the manager's planned check and signature.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The coordinates, elevations, ground distances and accuracy checks all match a fresh calculation from the field records. The workbook, control sheet and point file agree with each other and follow the company procedure. Nothing wrong was found; it is ready for the manager's check and signature.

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
| What it does best | Every coordinate and elevation traces through live formulas to the field record, with the voided set, air corrections and long creek shot all handled correctly. | Coordinates, elevations and ground distances are right, and every number can be traced by live formula back to the field record. | Every coordinate, elevation and closure matched my independent recomputation, and live formulas trace each number back to the field record. |
| What holds it back | The single unrepeated creek level crossing is only noted on the sheet, and the reassuring cross-check stays buried in the workbook. | The single unchecked creek level crossing is noted on the sheet, but the reassuring independent check result appears only in the workbook. | The single unrepeated creek level shot is disclosed on the sheet, but the reassuring independent check on it stays buried in the workbook. |
| Why this grade | All three files are complete, correct and follow the company procedure. The one-page sheet is ready to sign and gives the layout crew clear ground distances, and extra independent checks go beyond what most technicians would supply. | My own recomputation of the traverse matched every coordinate to the thousandth. All three files follow the office procedure, the one-page sheet is ready to sign, and extra checks go beyond what most technicians would supply. | All three files are correct, follow the company procedure and are ready to sign. The sheet gives the layout crew ground distances and clear scale-factor instructions, and the workbook adds independent checks most technicians would skip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recomputed everything from the raw field records, and every coordinate, elevation, distance and closure matched. The sheet, workbook and point file follow the company procedure, and only the manager's planned check and signature remain.
- **Nothing** (counts). I recalculated every position, distance and height from the field records and they match. The sheet and data file follow the company procedure, and the unusual readings are explained. It is ready for the manager's planned check and signature.
- **Nothing**. I recalculated every position, height and distance from the field records and all matched. The sheet carries everything the company procedure requires, the point file is in the right format, and it is ready for Judith's check and signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The coordinates, elevations, ground distances and accuracy checks all match a fresh calculation from the field records. The workbook, control sheet and point file agree with each other and contain everything the office procedure asks for. No mistakes were found.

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
| What it does best | Every coordinate, elevation and closure matches an independent recomputation, and the workbook traces each number back to the field record with live formulas. | Every coordinate, elevation and closure reproduces from the raw field data, and the workbook traces each figure back to its record. | The reduction is correct from raw shots to final coordinates, with live formulas and an independent trig check on the risky creek level crossing. |
| What holds it back | The control sheet is dense for field use, with small type and a narrow plan that leaves the bench mark positions only approximate. | The one-page sheet is dense, and the plan is small, with the creek and bench marks only placed from descriptions. | The one-page control sheet is dense, with small type and a small plan for crews reading it in the field. |
| Why this grade | I recomputed the survey from raw data and every final position and height matched. All three files follow the company procedure, and it adds an independent creek check and clear field warnings most technicians would omit. | My own recalculation matched all seven points, the bench marks and the closures. All three files follow the company procedure, and the message flags the creek shot, the voided set and grid-versus-ground use. Few technicians deliver this cleanly. | Every required correction was applied, the bad measurement set was dropped, and all checks fall within limits. The three files follow the company procedure, and the manager gets clear warnings that should prevent layout errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced the traverse independently from the raw CSV and met log (set 2 at HB-302 left out): angular +8.5" against 15", position 0.1105 ft in 5,768.96 ft = 1:52,195. Both match.
- Compass-rule coordinates for HB-301 to HB-307: all seven match the sheet, workbook and CSV to 0.001 ft.
- Reduced the levels independently with C&R on every sight: misclosure -0.0152 ft against 0.0566 ft. All seven point elevations and three TBM elevations match to 0.001 ft.
- Point-to-point table: grid azimuths, grid distances and ground distances for all 8 legs and the two NOEA azimuth lines match my inverse.
- All 76 raw records in the workbook match the collector download, with no differences. The met log and level notes match the field book.
- Recalculated the workbook in LibreOffice: no cell changed. Formulas are live and trace back to the Raw, Met and Levels inputs.
- Trig elevation check recomputed from the zeniths: the creek leg agrees with the levels within 0.001 ft and the other legs within about 0.005 ft, as the message says.
- Point file: PNEZD, no header, three decimals, numeric point numbers, correct RBC/MAG codes, new points only. It meets SP-07 5.3.
- Control sheet against SP-07 5.2: every required item is present, on one 11 x 17 page, with the checker's signature left blank.
- Measured the plan: 72 pt per 1,000 ft = 1 in to 1,000 ft. Points, scale bar, creek banks and TBMs plot where they should.
- Monument descriptions, ties, TBM and bench mark descriptions, dates, datums and combined factor match SC-1 and Field Book 318.
- Message claims checked: 0.08 ft per 1,000 ft for the combined factor, about 0.02 ft short at 0 ppm on the creek leg, and 0.007 ft C&R at the creek are all correct.
- Viewed the sheet and all 14 workbook page images: nothing is cut off, overlapping or unreadable.

Inspector 2:

- Reduced the traverse independently in Python from the raw CSV and met log, with HB-302 set 2 left out: all seven northings and eastings match the sheet, CSV and workbook to 0.001 ft
- Angular misclosure +8.5 sec against a 15 sec limit, and position misclosure 0.111 ft in 5,769 ft, 1:52,195: both match
- Checked the ppm formula at all nine setups, applied to every shot from the occupied station, with forward and back distances meaned and the combined factor applied to grid: correct
- Re-ran the levels from FB 318 pp 27-28 with C&R on every sight: misclosure -0.015 ft in 1.282 mi against a 0.057 ft limit; all HB and TBM elevations match
- Point-to-point table: grid azimuths, grid distances and ground distances (grid divided by factor) all match my inverse; inverses of the printed coordinates differ by no more than 0.001 ft, as noted
- Compared all 76 raw records in the workbook with the collector CSV: no differences
- Recalculated the workbook in LibreOffice: no cell value changed; the formulas I traced link from the raw data to the finals
- Trig level check in the workbook: creek leg agrees within 0.001 ft and the other five legs within about 0.005 ft, as the message says
- Point file: PNEZD, no header, three decimals, no thousands separators, seven new points only, RBC/MAG codes match FB 318 p 24
- Sheet contents against SP-07 5.2: job, dates, field book, datums, factor, control held, ties, TBMs, leg table, closures, scaled plan with north arrow and the signature block are all present
- Plan scale measured at 1 in = 1,000 ft on the 11 x 17 page; points plot at their coordinates and the text is readable with no harmful overlap
- Monument descriptions, ties, TBM descriptions and bench mark data match the field book and SC-1
- Message claims checked: 0.08 ft per 1,000 ft for the factor, about 0.02 ft short at 0 ppm on HB-303 to HB-304, and 0.007 ft creek C&R are all correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Azimuths and angular closure: inverse of published coordinates gives start azimuth NX-12 to NX-11 = 197-21-36 and closing azimuth NX-21 to NX-22 = 12-46-12. Nine mean angles right (HB-302 from sets 1 and 3, void set 2 excluded) carry to a misclosure of +8.5 sec (limit 15 sec); correction about -0.94 sec per angle.
   - The work **agrees**
2. Atmospheric correction from the SP-07 formula and the met log runs from +17.5 ppm at NX-12 to +27.2 ppm at NX-21. Mean ground horizontal legs, before adjustment: 611.804, 548.301, 734.609, 883.900, 566.396, 803.205, 697.496, 923.700 ft (+/-0.001).
   - The work **agrees**
3. Linear closure with legs on grid (combined factor 0.99992191) and balanced angles: traverse length 5,768.96 ft, error N +0.031 ft, E -0.106 ft (computed minus published), total 0.111 ft, about 1:52,000 (limit 1:20,000).
   - The work **agrees**
4. Final compass-rule grid coordinates N, E (+/-0.002 ft): HB-301 461230.449, 2596371.792; HB-302 461562.912, 2596807.754; HB-303 462289.256, 2596698.289; HB-304 463147.282, 2596910.297; HB-305 463531.290, 2597326.588; HB-306 464329.853, 2597412.208; HB-307 464978.085, 2597154.899.
   - The work **agrees**
5. Level run: 26 setups, 6,770 ft (1.28 mi). Misclosure at BM 9 is -0.022 ft as booked and -0.015 ft after curvature and refraction (the 574 ft creek foresight carries 0.0068 ft); limit 0.057 ft. Spread by distance, total +0.015 ft.
   - The work **agrees**
6. Final elevations, NAVD 88 (+/-0.001 ft): HB-301 607.816, HB-302 605.268, HB-303 602.444, HB-304 603.922, HB-305 606.734, HB-306 609.110, HB-307 611.457; TBM-31 609.939, TBM-32 604.592, TBM-33 608.696.
   - The work **agrees**
7. Inversed legs from final coordinates, azimuth / grid / ground ft: NX-12 to HB-301 18-12-36 / 611.756 / 611.804; 301-302 52-40-16 / 548.264 / 548.307; 302-303 351-25-47 / 734.546 / 734.603; 303-304 13-52-45 / 883.830 / 883.899; 304-305 47-18-36 / 566.357 / 566.401; 305-306 6-07-11 / 803.140 / 803.202; 306-307 338-20-59 / 697.433 / 697.488; HB-307 to NX-21 29-02-25 / 923.632 / 923.704. Ground = grid / 0.99992191.
   - The work **agrees**
8. Point file: seven lines, PNEZD, no header, e.g. 301,461230.449,2596371.792,607.816,RBC HB-301; HB-305 and HB-307 carry code MAG, the other five RBC.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
