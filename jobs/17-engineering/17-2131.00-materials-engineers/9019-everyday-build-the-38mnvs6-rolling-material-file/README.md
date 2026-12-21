# Build the 38MnVS6 rolling material file

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › everyday assignment for O\*NET task 9019

> **O\*NET task:** Replicate the characteristics of materials and their components, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn hot compression test data for a bar steel into a fitted flow stress model, a solver-ready material file and a supporting fit workbook. |
|:---|:---|
| Employer (invented) | Chartiers Rolling Technology LLC, Pittsburgh, PA |
| To hand over | Rolling material file (.rmf text) and fit workbook (.xlsx) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **40 minutes**, so 94.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Boyd <sboyd@chartiersrolling.com>  
> **To:** Logan Robertson <lrobertson@chartiersrolling.com>  
> **Cc:** Anthony Carlson <acarlson@chartiersrolling.com>  
> **Date:** Friday, December 11, 2026, 1:40 PM  
> **Subject:** 38MnVS6 material file for the Conemaugh job
>
> Logan,
>
> The compression tests on Conemaugh's 38MnVS6 are back from Turtle Creek. Please build the material file so we can run their bar schedule in the solver.
>
> I need two things:
>
> 1. The material file, `38MnVS6_6K4417_r0.rmf`, complete: flow stress constants and table, thermal and elastic blocks.
> 2. The fit workbook that goes with it, `38MnVS6_6K4417_r0.xlsx`.
>
> Follow MP-04 for the reduction, the fit and the layout. The 1045 file from last year is attached as the pattern. Fit on the 16 tests and keep C1 and C2 out as the check. Monique Rogers at the mill sent calculated thermal and elastic properties for the same heat; use those.
>
> Their schedule enters the first stand at about 1160 °C and leaves the last at about 960 °C. The finishing stands run from 50 up to about 130 /s, at pass strains of 0.2 to 0.45. The motors on those stands are close to their limit. So on the front sheet of the workbook, tell me in a few lines how far off the file is likely to be there and in which direction, so I know how to read the loads.
>
> Anthony will check it Tuesday morning and I want to start runs that afternoon, so please have both files in the job folder by end of day Monday. Put your name as preparer and Monday's date on it.
>
> Thanks,  
> Susan
>
> Attached:
> - TCT-26-1187_test_report.pdf
> - TCT-26-1187_raw_data.xlsx
> - 38MnVS6_heat6K4417_thermophys.csv
> - MP-04_flow_stress_fits_rev3.docx
> - 1045_5J2208_r2.rmf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1045\_5J2208\_r2.rmf](inputs/1045_5J2208_r2.rmf) · RMF file, 6 KB
- [38MnVS6\_heat6K4417\_thermophys.csv](inputs/38MnVS6_heat6K4417_thermophys.csv) · CSV table, 2 KB
- [MP-04\_flow\_stress\_fits\_rev3.docx](inputs/MP-04_flow_stress_fits_rev3.docx) · Word document, 38 KB
- [TCT-26-1187\_raw\_data.xlsx](inputs/TCT-26-1187_raw_data.xlsx) · Excel workbook, 183 KB
- [TCT-26-1187\_test\_report.pdf](inputs/TCT-26-1187_test_report.pdf) · PDF, 293 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [38MnVS6\_6K4417\_r0.rmf](output/38MnVS6_6K4417_r0.rmf) · RMF file, 6 KB
- [38MnVS6\_6K4417\_r0.xlsx](output/38MnVS6_6K4417_r0.xlsx) · Excel workbook, 1.3 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Susan,
>
> The 38MnVS6 material file and its fit workbook are done. Both carry Logan's name as preparer and Monday's date. The status is DRAFT and CHECKED is left as a dash for Anthony.
>
> **The file reads high at the finishing stands.** The table shows how far the load averaged over a pass is likely to be above the true value:
>
> | Rate | Pass strain 0.20 | 0.30 | 0.45 | Basis |
> |---|---|---|---|---|
> | 50 /s | +8 to +11 % | +6 to +8 % | +3 to +5 % | tests |
> | 130 /s | +12 to +17 % | +9 to +14 % | +6 to +9 % | extrapolated |
>
> - **Why it is high:** the MP-04 equation keeps raising stress with rate, while the tests show the rise easing between 10 and 50 /s.
> - **Where this does not apply:** the table assumes the bar softens fully between stands. If strain carries over, which is likely at these speeds, the file is about level with the tests. It is 3 to 6 % low by strain 0.6 to 0.7, so count on no margin at those stands.
> - **Motors:** don't use the table to clear a stand that shows over its limit. If one comes out that close, a compression test at 100 /s or more, at 950 to 1000 °C, would settle it.
> - **Check test C1:** the file reads 4.4 % low there, but C1 ran at 5 /s. Don't carry that over to the finishing stands.
>
> **The fit meets all the MP-04 limits:**
>
> | Measure | Result | Limit |
> |---|---|---|
> | Mean error | 4.1 % | 6 % |
> | Worst single test (T05) | 6.8 % | 10 % |
> | Check test C1 | 4.4 % | 8 % |
> | Check test C2 | 1.9 % | 8 % |
>
> **My assumptions:**
> - I took the finishing stands as 960 to 1040 °C, since only the 960 °C exit was given. Please correct that if you have the stand temperatures.
> - MP-04 doesn't name a smoothing method, so I used one fixed window for every test. Fitting the unsmoothed curves moves the acceptance figures by no more than 0.2 points.
>
> **Before you run:** the stresses are isothermal, so run the solver with deformation heating on. Bar surface that chills below 900 °C is outside the tested range.
>
> **For Anthony:** the workbook uses live formulas from the lab's load channel through to the constants, with the smoothing weights listed on their own sheet. The order to follow is at the foot of the front sheet.
>
> Files are in output/:
> - 38MnVS6_6K4417_r0.rmf
> - 38MnVS6_6K4417_r0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the fit from the lab's raw data, and the constants, tables and error figures hold up. The bold note on loads is too one-sided, but the same box corrects it and says to count on no margin.
- **Nothing** (counts). Refitting the workbook's data reproduced the constants, the file's strength table matches them, and all accuracy limits are met. The bold headline is too simple, but the lines beneath correct it and warn against relying on spare motor capacity.
- **Nothing**. I refitted the lab data and got matching stresses; tables and limits check out. The bold load warning is too sweeping, but the lines just below correct it and say to count on no margin.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The bold front-sheet line says finishing-stand loads will read 3 to 17 % high. The next line limits that to bar that softens fully between stands, then calls the opposite case likely, where the file is near zero or slightly low. The headline should carry that condition. *(wording)*

The verdict: Both files are complete and sound: the constants, stress table, property blocks and error figures all hold up when recalculated from the lab data. The finishing-stand note is useful and well evidenced, though its bold headline is firmer than the caveat beneath it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It shows the file reads high at the finishing stands, by rate and pass strain, and explains why the low-reading check test does not apply there. | The fit is correct and fully traceable, and the front sheet gives direction and size of load error by pass strain and rate, backed by two estimates. | The constants reproduce from the lab data, and the front sheet gives error by strain and rate at the finishing stands, with direction and evidence. |
| What holds it back | The bold headline says loads read high without its condition; the next lines say strain carry-over, which is likely, removes that margin. | The bold front-sheet headline says loads read high without the condition that the bar softens between stands, which the next lines call unlikely. | The bold headline says loads read high without its condition; the next lines say strain carry-over is likely and could remove that margin. |
| Why this grade | Both files are complete, follow the company procedure and can be traced from lab load to final constants. The advice on reading motor loads goes deeper than most engineers would offer, with only a slightly overstated headline. | Both files are complete, follow the house procedure and meet every limit. The table matches its constants. The load advice goes deeper than most engineers would, though its headline is firmer than the caveat beneath it. | Both files are complete, follow the company procedure and can be checked from raw load to final constants. The load guidance goes further than most engineers would. The only flaw is a headline needing its caveat. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The material file is complete, and my recalculation from the lab data agrees with it. The bold "reads high" line is too strong, but the text just below corrects it and says to count on no margin.
- **Nothing** (the middle answer). I recalculated the constants and tables and they hold up. The headline on loads is too simple, but the lines beneath it say to count on no spare margin and not to clear overloaded stands.
- **Nothing**. Recalculating from the lab's raw data gave the same constants, table and error figures. The bold note on loads is too confident, but the lines beneath it say to count on no margin, so nobody would be misled.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Rewrite the lead answer, its table and the covering message to put the likely case first: loads level to 6 % low, no margin; high readings only if steel fully softens.
- **40 minutes** (counts). Rewrite the front-sheet lead and message to open with the likely case, level to 6 % low with no margin, adding its figures and labelling the high table full-softening only.
- **40 minutes**. Rewrite the front-sheet lead, its table and the covering message to put the likely carried-over-strain case first (level to 6 % low, no margin), with the high readings as the exception.

### Confirmed mistakes

Mistakes that matter:

1. The bold lead answer says finishing-stand loads will read 3 to 17 % high. That holds only if the bar softens fully between stands, which the work itself calls unlikely. In its likely case the file is level to 6 % low, so there is no margin. *(reasoning or advice)*

Slips that would do no harm:

1. The front sheet says the tests show stress rising more slowly between 10 and 50 /s, as if always true. The 1100 °C tests show no such easing. It also leaves out the other cause, a mismatch in curve shape at low strain, given only on a back sheet. *(reasoning or advice)*

The verdict: The material file and fit are sound: constants, tables, property data and acceptance figures all check out and can be traced. The weak point is the front-sheet note, which leads with loads reading high although its own likely case leaves no motor margin.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The material file is correct and complete, and live formulas trace every figure from the lab's load readings to the final constants. | The material file is correct and follows the procedure, and every constant can be traced by live formulas back to the lab's raw load. | The material file is complete and correct, and every constant traces back to the lab's load readings through live formulas. |
| What holds it back | The bold headline says loads read 3 to 17 % high, though its own likely case is level to 6 % low. | The bold headline says loads read 3 to 17 % high, but the work's own likely case, strain carrying over, is level to 6 % low. | The bold headline says finishing loads read high, but the likely case, given just below it, is level to 6 % low. |
| Why this grade | I refitted the data and got the same constants, and the stress table checks out. The headline on finishing loads is too confident, but the note just below corrects it and warns against counting on any margin. | My own refit gave nearly the same stresses and errors, and the file is ready to run. The headline on motor loads is too confident, but the lines beneath it correct that and warn against counting on margin. | Both files are ready to check and run, and the fit meets every limit. The headline on finishing loads is too confident, but the next lines correct it and warn against relying on any motor margin. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the reduction from raw force and stroke (hot dimensions, constant volume, ring-test m by temperature, 61-point cubic smoothing) and refitted the 16 tests: the constants agree closely and stresses differ by about 1 % at most, at strain 0.05.
- Recomputed acceptance figures with the quoted constants: mean 4.1 %, worst test T05 6.8 %, C1 4.4 %, C2 1.9 %. All match the workbook and the \*FIT block to within smoothing differences.
- Recalculated all 490 flow table values in the .rmf from the quoted constants, with strain 1.00 held at the 0.70 value: every one agrees to 0.1 MPa.
- Checked the thermal and elastic blocks against the mill CSV, 600 to 1250 °C by 50: values and units (kg/m3, W/m-K, J/kg-K, MPa) are correct.
- Checked the .rmf header, block order, DRAFT status, CHECKED dash, revision 0, date 2026-12-14, range and temperature/strain/rate grids against MP-04 and the 1045 file: all conform.
- Compared the raw channels on all 18 test sheets with the lab workbook: identical. The formulas trace live from load to stress to LINEST, with no error cells.
- Integrated the 50 /s errors over the pass from the unsmoothed data: T08 (1000 °C) gives about +9, +6 and +3 % at strain 0.20, 0.30 and 0.45, which supports the front-sheet table.
- Checked the rate slopes: at 900 and 1000 °C they ease between 10 and 50 /s and sit below the file's slope, so the stated high bias and its direction hold at the finishing stands.
- Traced the extrapolation to 90 and 130 /s through both estimates on the High rate sheet: the front-sheet ranges match the working and are labelled extrapolated.
- Refitted without smoothing: the acceptance figures move by less than 0.2 points, as claimed.
- Looked at the front sheet, error, check-load, stress and smoothing plots: readable, and they match the data. All content required by MP-04 section 5 is present.

Inspector 2:

- Compared all 18 raw test sheets in the workbook with the lab file: channels identical
- Rebuilt strain, area, friction, achieved rate and the 61-point smoothing independently: all 14 points per test agree within 0.1 %
- Refitted ln stress by least squares on the 16 tests: all seven constants match to six figures, and C1/C2 are left out of the fit
- Recalculated acceptance: mean 4.10 %, worst T05 6.78 %, C1 4.43 %, C2 1.86 %; all match and are within MP-04 limits
- Recalculated all 490 flow table values from the quoted constants, with 0.70 held at 1.00: no differences
- Checked the thermal and elastic blocks against the mill CSV, including units and the 750 °C Cp value: correct
- Checked rmf layout, name, revision, date, preparer, status and block order against MP-04 and the 1045 file: correct
- Refitted with no smoothing and with windows of 21 to 101 samples: acceptance figures move by no more than about 0.2 points, as claimed
- Checked the High rate sheet's pass-average errors and the front-sheet table: the arithmetic agrees
- Calculated rate sensitivity between rate pairs at each temperature: it eases from 10 to 50 /s at 900, 1000 and 1200 °C, but not at 1100 °C
- Rendered the front sheet, the stress and check-load plots, and the first page of smoothing plots: readable and consistent with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fitted constants, 16 tests x 14 points, ln-stress least squares on measured temperature and achieved rate with hot dimensions and friction removed: about A=3320, M1=-2.256E-03, M2=0.607, M3=-0.125, M4=0.0051, M5=-2.02E-03, M8=2.40E-04. M2, M4, M5 and A shift with the smoothing chosen; the stresses do not (within about 0.5 %).
   - The work **agrees**
2. Isothermal table values (MPa, +/-1 %): 1000C/0.30/10 per s = 130.5; 950C/0.40/100 = 190.2; 900C/0.70/50 = 191.9; 1150C/0.20/1 = 62.7; 1200C/0.70/0.1 = 34.0; 1050C/0.30/50 = 143.2. Omitting friction raises these by roughly 4 to 8 %; using set temperature lowers the 900-950C high-rate values by about 3 %.
   - The work **agrees**
3. Acceptance, all passed: mean error about 4.1 % (limit 6); worst single test about 6.7 % (limit 10; T05 and T13 about equal, T04 6.5); check tests on load, strain 0.10-0.70: C1 about 4.4 %, C2 about 1.8 % (limit 8).
   - The work **agrees**
4. Table rows at strain 1.00 equal the 0.70 rows (MP-04 section 4). \*RANGE reads 900-1200 C, 0.1-50 per s, strain 0.05-0.70, although the table runs to 200 per s and strain 1.00.
   - The work **agrees**
5. Thermal and elastic blocks: 14 rows, 600 to 1250 C by 50, converted to solver units. Examples: 750 C = 7605 kg/m3, 30.1 W/m-K, 1462 J/kg-K, 145800 MPa, 0.332; 1000 C = 7520, 27.7, 632, 115900, 0.348.
   - The work **agrees**
6. Finishing stands (about 960-1000 C, 50-130 per s, strain 0.2-0.45): at 50 per s the fit is high at low strain (T04 +9 %, T08 +6 % at 0.20), near zero at about 0.35-0.40 and about 2 % low at 0.45. C1 (950 C, 5 per s) load is 3 to 6 % low over strain 0.20-0.45. Above 50 per s there are no tests, so the file is an extrapolation; residuals turn more positive from 10 to 50 per s, which suggests it reads high rather than low there.
   - The work **agrees**
7. Header: revision 0, STATUS DRAFT, CHECKED a dash, PREPARED L. Robertson, DATE 2026-12-14, heat 6K4417, source TCT-26-1187. Test T07R stands in for the aborted T07.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
