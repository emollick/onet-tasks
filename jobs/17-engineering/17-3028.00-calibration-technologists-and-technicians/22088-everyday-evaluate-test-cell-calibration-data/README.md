# Evaluate test cell calibration data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22088

> **O\*NET task:** Analyze test data to identify defects or determine calibration requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze as-found calibration readings from 21 engine test cell channels, decide which to accept, rescale or hold, and issue new scaling values and due dates. |
|:---|:---|
| Employer (invented) | Delray Dyno & Cell Service, Detroit, MI |
| To hand over | Excel workbook and scaling CSV file |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **20 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keith Hunt, Test Operations, Lonyo Engine Laboratory <k.hunt@lonyoenginelab.com>  
> **To:** Minh Green, Delray Dyno & Cell Service <minh@delraydyno.com>  
> **Cc:** Omar Thibodeaux; Walter Ortiz  
> **Date:** Monday, February 16, 2026, 7:52 AM  
> **Subject:** Cell 4 calibration data, job 26-0038
>
> Minh,
>
> Keoni and Bobby closed the Cell 4 visit on Friday with as-found data only. I need that data evaluated to TP-117 Rev F by noon Wednesday, February 18. Walter loads the scaling that afternoon and the cell runs Thursday.
>
> Send two files.
>
> 1. An Excel workbook covering all 21 channels you calibrated. I want one summary sheet, one line per channel: worst as-found error and where it occurred, in or out of tolerance, hysteresis, repeatability, fit residual, disposition, old and new slope and offset, and next due date. Behind it I want the point-by-point errors for every channel, with live formulas. I will check them.
>
> 2. The scaling file as a CSV that Walter can import without editing. All 25 channels, per section 8.
>
> For any channel you hold, tell me in the workbook what is wrong with it, what in the data shows that, and what has to be done to get it back. "Replace sensor" without a reason will come back to you. If the sensor is not the problem, say so, because I am not buying parts I don't need.
>
> For any channel found out of tolerance, Walter needs the error at each calibration point, with sign, so he can go through the runs since August. Put those together on one sheet.
>
> Restate the torque shunt check value for the new scaling.
>
> Attached: your run data and visit notes, our channel table with history, the current scaling export, and TP-117.
>
> Keith Hunt

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cell4\_AsFound\_2026-02-13.csv](inputs/Cell4_AsFound_2026-02-13.csv) · CSV table, 28 KB
- [Cell4\_Channel\_Table\_Rev11.xlsx](inputs/Cell4_Channel_Table_Rev11.xlsx) · Excel workbook, 13 KB
- [Cell4\_Scaling\_Current.csv](inputs/Cell4_Scaling_Current.csv) · CSV table, 1 KB
- [TP-117\_RevF\_Evaluation\_of\_Calibration\_Data.pdf](inputs/TP-117_RevF_Evaluation_of_Calibration_Data.pdf) · PDF, 6 KB
- [Visit\_Notes\_26-0038.docx](inputs/Visit_Notes_26-0038.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cell4\_Calibration\_Evaluation\_26-0038.xlsx](output/Cell4_Calibration_Evaluation_26-0038.xlsx) · Excel workbook, 164 KB
- [Cell4\_Scaling\_2026-02-13.csv](output/Cell4_Scaling_2026-02-13.csv) · CSV table, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keith,
>
> The evaluation workbook and the scaling CSV for Cell 4, job 26-0038, are ready. Of the 21 channels, 10 are accepted, 6 rescaled and 5 held. Seven were found out of tolerance: CH 1, 6, 9, 13, 17, 20 and 21.
>
> **Before Thursday:** once Walter loads the file, the DAQ will block the five held channels from test use. Check that the run can go without them.
>
> | CH | What is wrong | Buy |
> |---|---|---|
> | 3 gallery oil pressure | Transducer hysteresis is 76 % of tolerance (limit 50 %). It is held even though its worst error is in tolerance. | One transducer, after a quick check off the engine |
> | 9 intake manifold pressure | The DAQ input clips at 5.000 V, about 49.6 psia. The sensor is not the cause. | Nothing. Change the input range and recalibrate. |
> | 13 exhaust back pressure | The transmitter is heat damaged because its pigtail is missing. | Transmitter and pigtail. A new one without the pigtail will fail the same way. |
> | 20 intake air temperature | The probe fitted 18 November matches a 3916 curve, but the card is set for 385. The probe is not faulty. | Nothing, if the card can be set to the probe's curve. Otherwise one 385 probe. |
> | 21 turbine-in temperature | The thermocouple has drifted low, 15.5 °F at 1200 °F. | One Type K thermocouple |
>
> The evidence and the steps to get each one back are on the "Held channels" sheet, with charts on "Held evidence".
>
> **Torque shunt check:** the new value is **718.25 lb-ft** at 1.43120 mV/V. It was 716.28.
>
> **For Walter's review of runs since August** (signed errors are on the "OOT errors" sheet):
> - **Torque:** it read low in both directions, by 2.8 lb-ft CW and 3.7 lb-ft CCW at 1000 lb-ft.
> - **CH 20:** the errors apply only to runs from 18 November, when the probe was changed.
> - **CH 9:** any reading near 50.14 psia means "49.6 or more", not a measurement.
> - **All channels:** these are February errors that built up or began after August. Don't use them as exact corrections to older runs.
>
> **Open item, CH 14:** our visit notes list DS-023 as the standard, but it only covers ±3 psi and the points go to 5 psig.
> - The 4 and 5 psig points agree with the line through the lower ones, so I kept them and rescaled the channel.
> - Without those two points it would have been accepted unchanged.
> - We need to confirm from the run record which standard was used before you rely on CH 14. If it was DS-023, those two points must be repeated.
>
> **Next due:** CH 1, 6 and 17 are due 13 May 2026. The drift on all three was larger this period than in the one before. The other dates are on the Summary sheet.
>
> Files are in output/:
> - Cell4_Calibration_Evaluation_26-0038.xlsx
> - Cell4_Scaling_2026-02-13.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 8 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every channel from the raw readings. Errors, decisions and new settings all match, and the import file is correct. Held channels are well explained. The slips are in background remarks and change no setting, repair or due date.
- **Nothing** (the middle answer). I recalculated every channel's worst error, fit and new scaling, and all matched. The import file follows the procedure and the held-channel diagnoses are sound. The wrong remarks about past drift change no decision.
- **Nothing**. The settings file is right and loads as is. Errors, decisions and due dates match the procedure, and held channels are well explained. The slips are in background remarks and change no setting, repair or date.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Exempt intake air temperature from the heading note, and state there and in its channel notes that runs from 18 November 2025 can be corrected by subtracting the listed error.
- **8 minutes** (counts). Reword the sheet's top note to exclude intake air temperature, and say in that channel's notes that runs from 18 November 2025 can be corrected by subtracting the listed error.
- **10 minutes**. Exempt intake air temperature from the sheet's heading note, and state there and in both CH 20 notes that runs from 18 November 2025 can be corrected by subtracting the listed error.

**Confirmed mistakes**

Mistakes that matter:

1. The note heading the out-of-tolerance sheet says to treat all errors as upper limits for older runs. For intake air temperature (CH 20) that is wrong: the mismatched probe gave the full error from 18 November 2025, so those runs can be corrected directly. *(reasoning or advice)*

Slips that would do no harm:

1. The intake manifold pressure (CH 9) note says the sensor drifted 0.3 to 0.4 % in each of the two periods before August 2025. The earlier period was only about 0.12 %; the larger figure includes older error. The hold and the fix are unaffected. *(fact or figure)*
2. The dyno torque (CH 1) remark gives drift of 0.14, 0.18, then 0.33 % over three periods. The first period was only about 0.05 %; 0.14 % is error built up over a longer time. The new scaling and due date are unaffected. *(fact or figure)*

The verdict: The calculations, accept/rescale/hold decisions, new scaling, due dates and import file are all correct, and the held-channel faults are well explained. One general note wrongly tells the reader to treat the fixed intake air temperature error as only an upper limit; two drift histories are slightly misstated.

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
| What it does best | Each held channel gets a correct fault diagnosis proved from the data, including two where the sensor should not be bought. | Every fit, disposition and scaling value checks out, and each held channel gets a data-backed diagnosis saying whether the sensor is really to blame. | Every held channel gets a correct cause, proof from the data and a practical repair, including two where buying a sensor is unnecessary. |
| What holds it back | The out-of-tolerance sheet's general note wrongly says errors are only upper limits, which misleads on intake air temperature runs since 18 November. | The heading note on the out-of-tolerance sheet treats all errors as upper limits, which is wrong for the mismatched intake air probe. | The heading note on the out-of-tolerance sheet wrongly treats intake air temperature errors as upper limits, when runs since 18 November can be corrected directly. |
| Why this grade | My recalculation matched every new scaling value, and the import file follows the procedure. Fault findings are well proved, and it caught a questionable standard on one channel. The one misleading note affects only the review of past runs. | The scaling file is correct and ready to load, the formulas are live, and the fault findings save needless parts. It even catches a doubtful standard on one channel. The misworded note affects only one channel's back-review. | The new scalings I recomputed match, the import file follows the procedure, and the fault diagnoses are sound. It even spots a questionable reference standard. The mistakes are in side notes and change no setting, hold or date. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My recalculation matched the errors, pass/fail results and new scaling values, and the import file is correct. The loose "errors begin at" notes sit beside complete error tables, and the drift slip changes no result or date.
- **Nothing** (the middle answer). The new settings, pass/fail results, holds and torque check value are right, and the file loads as it is. The loose "errors begin" notes sit above full signed error tables, and the drift slip changes no decision.
- **Nothing**. I recalculated the new settings and worst errors, and they match. The import file follows the rules and held channels are well explained. Loose wording about where errors begin sits beside correct point-by-point tables, so it can be used.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Work out between test points where each of the four channels first exceeds its limit, then correct those starting values in the error-sheet notes and matching held-channel notes.
- **20 minutes** (counts). Work out where each error crosses its limit between test points, then correct the four starting values in the error sheet notes and the two repeats on the held-channels sheet.
- **25 minutes**. Work out between test points where each channel's error crosses its limit, then correct the starting values in the notes on the "OOT errors" and "Held channels" sheets.

### Confirmed mistakes

Mistakes that matter:

1. Notes for reviewing past runs give the first failed test point as where errors begin: 4000 psig, 30 psia, 180 °F and 1000 °F. Limits are actually crossed near 3600 psig, 24.5 psia, 138 °F and 870 °F, so some bad data would be passed. *(reasoning or advice)*

Slips that would do no harm:

1. Drift histories for intake manifold pressure and torque treat error built up over several visits as one period's drift. The earliest figures should be about 0.12 %, not 0.3 %, and 0.05 %, not 0.14 %. No result or date changes. *(fact or figure)*

The verdict: The calculations, accept/rescale/hold decisions, new scaling, due dates and fault diagnoses are all correct, and the scaling file is ready to load. The main flaw is that notes for reviewing past runs say four channels go out of tolerance later than they do.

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
| What it does best | Every disposition, coefficient and due date checks out, and each held channel gets a data-backed diagnosis saying whether the sensor is really at fault. | It correctly diagnoses all five held channels from the data, separating bad sensors from a clipped input and a mismatched probe setting. | Every result, coefficient and disposition I recalculated was right, and each held channel has a data-backed cause that avoids unnecessary parts. |
| What holds it back | Notes for reviewing past runs start the out-of-tolerance range at the first failed test point, so some slightly lower readings could be wrongly passed. | Run-review notes start the out-of-tolerance range at the first failed test point, so some bad readings just below it could be passed. | Run-review notes start the out-of-tolerance range at the first failed test point, so some bad readings just below it could be passed. |
| Why this grade | I recalculated all 21 channels and the results matched. The scaling file follows the required format, and faults are traced to real causes, avoiding needless parts. The loose range notes sit beside complete signed error tables. | Results, live formulas and import file are sound, and it avoids needless parts purchases. It even catches a questionable test standard. The loosely stated error ranges matter, but the full signed error tables sit beside them. | The scaling file loads as is, and the figures and fault diagnoses hold up. It also catches a doubtful reference standard. The range notes are loose, but the full signed error tables beside them let the reader correct for that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated worst error, hysteresis, repeatability, fit residual, status, disposition and fitted coefficients for all 21 channels from the raw data: all match the Summary.
- Torque reference (arm length, local g) and new shunt value recalculated: 718.248 lb-ft, matches 718.25.
- VOID point on CH 5 is excluded and the RETAKE used: correct.
- Next-due intervals checked against TP-117 section 7 and the history: all correct.
- Scaling CSV: 25 channels, header and order as the export, six decimals, dates and status codes correct, held and not-visited rows unchanged.
- Formulas on Summary, Fit, OOT errors, Standards and Scaling file traced, with a sample of Points rows: they are live and point to the right cells.
- Standards check: uncertainty ratios correct, and the CH 14 range conflict with DS-023 is real and disclosed.
- Held-channel diagnoses (CH 3, 9, 13, 20, 21) tested against the data, including the 3916/385 curve calculation: supported.
- OOT onset statements tested by interpolating the error as a percentage of tolerance between points: several start too high.
- Drift-per-period statements for CH 1 and CH 9 compared with the history sheet: the earliest period is wrong for both.
- Viewed page images 1 to 5 (Summary, Held channels, Held evidence): readable, charts match their tables.

Inspector 2:

- Recomputed all 381 readings from the raw CSV (torque reference = lb x 4.0006 ft x 9.8032/9.80665, VOID left out, RETAKE used). Worst error, hysteresis, repeatability, fit residual and in/out status match the Summary for all 21 channels.
- Refitted every channel by least squares (temperature channels by mean-error offset). All fitted slopes and offsets agree to six decimals. Dispositions of 10 A, 6 R and 5 H are right under TP-117 sections 4 and 6.
- Recomputed the shunt check: 1.43120 x 502.718113 - 1.241714 = 718.25 lb-ft. Correct.
- Checked next-due intervals against the three-visit history. The 3, 6 and 12 month results and the dates are all correct.
- Compared the scaling CSV with the current export. All 25 channels are present, with the same header, order and line format. Held channels keep their old coefficients and dates, and CH 2, 23, 24 and 25 are unchanged.
- Compared the Points sheet with the as-found CSV row by row. All 381 rows match.
- Recalculated the workbook in LibreOffice. No cell value changed and there were no errors.
- Checked standards uncertainty and range against TP-117 3.1. The CH 14 / DS-023 range conflict is real and is disclosed.
- Checked the held-channel evidence: CH 3 loop, CH 9 clipping at 5.000 V and about 49.64 psia, CH 13 bow, CH 20 3916-versus-385 curve, CH 21 against CH 22. The diagnoses hold.
- Checked the drift-history statements against the History sheet. The period figures for CH 9 and CH 1 are wrong.
- Interpolated where each out-of-tolerance channel crosses its limit. Several stated onset points are too high.
- Viewed the page images of the Summary, Held channels, Held evidence and OOT errors sheets. They are readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions: 10 accept (CH 4, 5, 7, 10, 11, 12, 15, 16, 18, 22), 6 rescale (CH 1, 6, 8, 14, 17, 19), 5 hold (CH 3, 9, 13, 20, 21). From worst error, hysteresis, repeatability and fit residual against the 50 % of tolerance limits in TP-117.
   - The work **agrees**
2. Seven channels are out of tolerance as found, worst error: CH 1 +3.70 lb-ft at -999.8 lb-ft (148 % of tolerance; CW side also OOT, reading about 3 lb-ft low at +999.8), CH 6 +35.3 psi at 5000 (141 %), CH 9 +0.426 psi at 40 psia (170 %), CH 13 +0.298 psi at 9 psig (199 %), CH 17 -2.82 F at 230 (141 %), CH 20 +4.41 F at 280 (221 %), CH 21 -15.5 F at 1200 (172 %).
   - The work **agrees**
3. New coefficients (slope, offset): CH 1 502.718113, -1.241714; CH 6 310.155217, -1241.055740; CH 8 3.122120, -12.823857; CH 14 0.314205, -1.250915; CH 17 1.000000, 3.231111; CH 19 1.000000, -1.827778. Least squares of reference on raw, or present offset minus mean error for temperature. Last digits may move slightly with rounding.
   - The work **agrees**
4. Torque reference = hanger mass x (9.8032/9.80665) x 4.0006 ft, so 250 lb gives about 999.8 lb-ft. The restated shunt check at 1.43120 mV/V is 718.25 lb-ft, up from 716.28.
   - The work **agrees**
5. CH 3 is in tolerance (+0.359 psi, 48 %) but hysteresis is about 0.57 psi, 76 % of tolerance, repeatable in both cycles: a mechanical or diaphragm fault in the transducer (contamination or wear), so clean or replace, then recalibrate. CH 13 has a bowed error curve, fit residual 104 % of tolerance, and the missing pigtail points to heat or overpressure damage: replace the sensor and refit the pigtail.
   - The work **agrees**
6. CH 9: raw signal is stuck at exactly 5.0000 V at 50 psia in both cycles because the DAQ input range is +/-5 V. Points below 50 psia fit a line within about 8 % of tolerance and predict about 5.036 V at 50 psia. The sensor has only a span shift. Change the input range to the next higher one, rerun, then rescale; no new sensor needed on this evidence.
   - The work **agrees**
7. CH 20: error grows in proportion to (T - 32), about 1.7 to 2.0 % of it, which matches a 0.003916 curve Pt100 probe read on the 385 setting after the 18 Nov 2025 probe change. Correct the curve setting or fit a 385 probe, then recalibrate. CH 21: type K reads increasingly low with temperature (-1.4 F at 400 to -15.5 F at 1200), fit residual 118 % of tolerance, aged thermocouple: replace.
   - The work **agrees**
8. Next due: 2026-05-13 for CH 1, 6, 17; 2027-02-13 for CH 4, 7, 11, 15, 16, 18; 2026-08-13 for CH 5, 8, 10, 12, 14, 19, 22; none for the held channels. In the CSV, held channels keep old coefficients and the 2025-08-15 date with status H, and CH 2, 23, 24, 25 are unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
