# Compare fall truck smoke tests with limits

[All jobs](../../../README.md) › [Transport](../../README.md) › [Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation](../README.md) › everyday assignment for O\*NET task 19925

> **O\*NET task:** Compare emissions findings with applicable emissions standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a sanitary district's fall diesel smoke test results against California opacity limits and produce the register showing which trucks pass, fail or need retesting. |
|:---|:---|
| Employer (invented) | Silver Creek Sanitary District, San Jose, CA |
| To hand over | Excel workbook (opacity register and one-page summary) |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Silver Creek Sanitary District, Fleet Services**  
> **Work Order FS-26-1187**
>
> **Opened:** Thursday, December 10, 2026  
> **Requested by:** Thomas McDonald, Fleet Superintendent (tmcdonald@silvercreeksanitary.org)  
> **Assigned to:** Vehicle and Equipment Inspector, Fleet Services  
> **Copy:** Yolanda Sims, Environmental Compliance Manager  
> **Due:** Wednesday, December 16, 2026  
> **Subject:** Fall 2026 smoke opacity register
>
> **Request**
>
> Field testing for the fall round was completed on December 9. Please compare the results with the applicable opacity limits under FS-EP-07 Rev 4 and prepare the Fall 2026 Opacity Register.
>
> The register is to be one Excel workbook with the same two sheets as the spring register:
>
> 1. **Register.** One row for every unit on the opacity method in the heavy-duty diesel register, whether or not it was tested. Use the spring columns and add three: spring corrected opacity, change since spring, and Watch.
> 2. **Summary.** One printed page with counts by yard, the units not cleared and the reason for each, and the Watch units.
>
> Where a unit was tested more than once, please note the earlier test in Remarks.
>
> Ms. Sims will use the Summary to decide which units may be entered for Clean Truck Check in January, and I will use it to schedule shop time. Repair orders will be written separately and are not part of this work order. OBD units are also excluded.
>
> Please attach the finished workbook to this work order as `Opacity_Register_Fall_2026.xlsx`.
>
> **Attachments**
>
> - `FS-EP-07_Smoke_Opacity_Determination_Rev4.pdf`
> - `HD_Diesel_Register_2026-12-09.xlsx`
> - `Smoke_Meter_Export_2026-11-30_to_12-09.csv`
> - `Field_Inspection_Sheets_Fall_2026.pdf`
> - `Opacity_Register_Spring_2026.xlsx`
>
> Thomas McDonald  
> Fleet Superintendent

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-EP-07\_Smoke\_Opacity\_Determination\_Rev4.pdf](inputs/FS-EP-07_Smoke_Opacity_Determination_Rev4.pdf) · PDF, 6 KB
- [Field\_Inspection\_Sheets\_Fall\_2026.pdf](inputs/Field_Inspection_Sheets_Fall_2026.pdf) · PDF, 16 KB
- [HD\_Diesel\_Register\_2026-12-09.xlsx](inputs/HD_Diesel_Register_2026-12-09.xlsx) · Excel workbook, 11 KB
- [Opacity\_Register\_Spring\_2026.xlsx](inputs/Opacity_Register_Spring_2026.xlsx) · Excel workbook, 10 KB
- [Smoke\_Meter\_Export\_2026-11-30\_to\_12-09.csv](inputs/Smoke_Meter_Export_2026-11-30_to_12-09.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Opacity\_Register\_Fall\_2026.xlsx](output/Opacity_Register_Fall_2026.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Work Order FS-26-1187: Fall 2026 Opacity Register**
>
> Mr. McDonald,
>
> The Fall 2026 Opacity Register is attached as `Opacity_Register_Fall_2026.xlsx`. Of the 33 units on the opacity method, 25 pass and 8 are not cleared.
>
> | Yard | Units | Pass | Fail | Retest | Not tested |
> |---|---|---|---|---|---|
> | Monterey Rd | 12 | 7 | 3 | 1 | 1 |
> | Evergreen | 10 | 8 | 1 | 1 | 0 |
> | Alviso | 11 | 10 | 1 | 0 | 0 |
> | **District** | **33** | **25** | **5** | **2** | **1** |
>
> **Fail**
> - **3106:** 5.7% against a 5% limit.
> - **3205:** 26.0% against a 20% limit.
> - **3215:** 12.4% against a 5% limit, up from 1.1% in spring. The regen lamp was on at arrival.
> - **3305:** 22.4% against a 20% limit. The limit follows the 2003 replacement engine, not the 1994 chassis.
> - **3311:** failed on the visual inspection only. The DPF inlet clamp is loose and leaking; opacity was 0.5%.
>
> **Retest (no valid test this round)**
> - **3312:** the meter's zero drift was 2.6 points; the maximum is 2.0.
> - **3412:** the last three snaps spread 8.8 points; the maximum is 5.0. The idle was hunting, so it may need shop attention before a rerun.
>
> **Not tested**
> - **3316:** at Bayline Transmission since 11/12, with no return date given.
>
> **Watch (both pass and are cleared)**
> - **3208:** 4.5%, up 2.6 points since spring.
> - **3211:** 3.1%, up 2.3 points since spring.
>
> **Also worth knowing**
> - **3501** passes at 1.2% on its 12/09 rerun. It read 8.5% on 12/01, before its DPF was cleaned.
> - **3107** also passes on a rerun. Its first test was invalid.
> - **3098** passes by only 0.2 points (4.8% against 5%), and **3404** by 0.8 (19.2% against 20%). Neither meets the Watch rule, but you may want to consider both when scheduling shop time.
> - **3214** was keyed as 3241 in the meter export. I corrected it from the field sheet.
> - **3204** is no longer in the diesel register, so it has no row. **3413** is new and has no spring result, so Watch could not be assessed.
>
> **Before you issue it:** the "Prepared by" and date lines on both sheets are blank for you to complete. The Summary prints on one letter page. The Register is set for 11x17. I placed the three new columns just before Remarks.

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

- **Nothing**. All 33 trucks are listed, and the readings, limits and pass/fail results match the test records and the District's procedure. The one-page summary correctly shows which trucks are not cleared and why.
- **Nothing** (counts). Recalculating all 33 trucks from the meter readings, field sheets and limits gave the same results. The failures, retests, watch units and yard counts are right, reasons are clear, and the summary fits one page.
- **Nothing**. All 33 vehicles are listed. Readings, limits, corrected values and spring comparisons match the source records, and the one-page summary correctly names the eight vehicles not cleared and the two to watch.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The register covers all 33 units, and its readings, limits, corrections and results match the source records. The one-page summary correctly lists the eight units not cleared, with reasons, and the two to watch. Nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 33 units gets the right result, including reruns, invalid tests, a repowered engine and a miskeyed unit number. | Every reading, limit, corrected value and pass/fail call for all 33 trucks checks out, including the mis-keyed unit, repowered engine and invalid tests. | Every one of the 33 determinations is right, including the mis-keyed unit, the repowered truck, the invalid tests and the two reruns. |
| What holds it back | The 25-column register prints very small, and Summary reasons are typed text that will not update if results change. | The Register prints very small on one wide page, and the preparer's name and date are left blank. | The wide register prints very small on one page, and the preparer name and date are left blank. |
| Why this grade | Limits, corrections, pass/fail results and Watch flags all match the procedure and test records. The one-page Summary shows which trucks are held back and why. Most inspectors would slip on at least one of the tricky units. | I recalculated all 33 trucks and found no errors. It avoids traps many inspectors would miss, uses live formulas, and gives a one-page summary that can be used directly for January entries and shop scheduling. | Results, limits and Watch flags follow the procedure with no errors found. The one-page summary tells both managers which trucks are not cleared and why, and live formulas let them check the figures. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 33 vehicles are listed. Readings, limits, results and spring comparisons match the source records when recalculated, and the one-page summary gives correct reasons for each uncleared vehicle. Only the preparer's name and date are blank.
- **Nothing** (counts). All 33 vehicles are listed. Recalculated readings, limits and pass or fail results match the test records and the procedure. The one-page summary correctly shows which units are not cleared and why. Only the preparer's name and date are blank.
- **Nothing**. All 33 trucks are listed, and the readings, limits, corrections and results match the source records. The one-page summary correctly shows which trucks are cleared, which are not and why. Only the preparer's name and date are blank.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The register covers all 33 trucks, applies the right smoke limit to each, and correctly lists the eight not cleared and the two to watch. Every reading and result matches the test records, and no mistakes were found.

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
| What it does best | Every unit's result is right, including the miskeyed unit, reruns, invalid tests, repowered engine and visual-only failure, with live formulas to check them. | Every one of the 33 units gets the right determination, including reruns, invalid tests, a repowered truck and a mis-keyed unit number. | Every one of the 33 trucks gets the right limit, correction and result, including the mis-keyed unit, the repowered engine and the reruns. |
| What holds it back | The preparer and date lines are left blank, and the wide register prints in very small type. | Layout is plain, with small print on the wide register, and the preparer and date lines are left for someone to fill in. | Layout is plain: the wide register prints small, the Summary's "Not tested" column is oddly stretched, and preparer lines are left blank. |
| Why this grade | All 33 trucks are judged correctly against the procedure, and the one-page summary clearly shows which are not cleared and why. Most inspectors would miss at least one of the traps in these records. | The pass and fail calls are right, the awkward cases are handled and explained, and the one-page summary can be used directly for January entries and shop scheduling. Most inspectors would slip on at least one case. | All the pass, fail, retest and watch calls are right, and the traps in the records were caught. Both readers can act from the one-page summary, where many professionals would slip on at least one unit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Register rows compared with the 33 'Opacity' units in the diesel register: same set, no OBD units; yard, engine, model year, hp and PM control all match
- Limits recalculated from engine model year and PM control under FS-EP-07 section 5 (including 3305 repower, 3203 and 3401): all 33 match
- Last three snaps, mean, spread and zero drift recalculated from the meter export: all 32 tested rows match
- Path length correction recalculated per snap at full precision from rated hp and field sheet stack ID: every corrected opacity matches to 0.1%
- Validity checks: 3312 (drift 2.6), 3412 (spread 8.8) and the first 3107 test (drift -2.4) are invalid and handled correctly
- Repeat tests 3107 and 3501: latest valid test governs and the earlier test is noted in Remarks
- 3241 to 3214 keying correction confirmed by the field sheet
- Determinations recalculated: 25 Pass, 5 Fail, 2 Retest, 1 Not tested; counts by yard match
- Spring values, changes and Watch flags recalculated: only 3208 and 3211 qualify; 3413 correctly n/a
- Formulas traced: consistent down all 33 rows, and the Summary links point to the right rows
- Summary reasons, notes and the message's figures checked against the inputs: all agree
- Page images and print setup checked: Summary is one letter page, Register is 11x17, text is readable

Inspector 2:

- Units: the 33 rows match the 33 Opacity-method units in the diesel register; 3204 and the OBD units are left out, and 3413 and 3316 are included.
- Source data: yard, engine, model year, hp, PM control, spring corrected value, test number, date, last three snaps, zero drift and stack ID matched the inputs for every unit, with no differences.
- Corrected opacity: recalculated at full precision for all tests; every reported value agrees, including 3203 at 25.35 unrounded, which rounds to 25.3.
- Limits and standard paths: checked for every unit, including 3305 (2003 repower, 20%), 3203 (1996 engine, 30%), 3401 (Level 2, 20%), 3407 (200 hp, 3 in) and 3098 (300 hp, 4 in); all correct.
- Validity: 3312 (drift 2.6) and 3412 (spread 8.8) are correctly Retest; the first 3107 test (drift -2.4) is correctly invalid; the latest valid test governs for 3107 and 3501, and the earlier tests are in Remarks.
- Determinations: 25 Pass, 5 Fail, 2 Retest and 1 Not tested agree with my own working, by yard and in total.
- Watch: only 3208 (+2.6) and 3211 (+2.3) qualify; 3404 (+2.1) is correctly excluded because it has no DPF.
- Formulas: each calculated column uses one consistent formula down all 33 rows; Summary counts and links point to the right rows.
- Layout: the Summary fits one letter page and the Register fits one 11x17 page; the page images are readable with nothing cut off.
- Message: yard table, unit figures and reasons all agree with the workbook and the inputs.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 33 opacity units are present; limits, validity checks and corrected values reproduce exactly from the field records, and the Summary counts and reasons agree with the Register. Only the sign-off lines left for the requester to complete remain, which affect no decision.
- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the requested register and one-page summary, with the results and exceptions clearly presented for scheduling and compliance decisions.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 33 units are on the opacity method: 25 Pass, 5 Fail, 2 Retest, 1 Not tested. By yard (pass/fail/retest/not tested): Monterey Rd 7/3/1/1 of 12, Evergreen 8/1/1/0 of 10, Alviso 10/1/0/0 of 11. The 15 OBD units are excluded; unit 3204 is in the spring register but no longer in the fleet.
   - The work **agrees**
2. Four units fail on corrected opacity: 3106 at 5.7% against 5% (4.47% measured, 3.9 in stack, 5 in standard path at 315 hp); 3205 at 26.0% against 20% (1998 engine, no PM control); 3215 at 12.4% against 5% (OEM DPF); 3305 at 22.4% against 20% (1994 chassis repowered with a 2003 engine, so the 30% limit does not apply).
   - The work **agrees**
3. 3311 fails on visual inspection only: the DPF inlet clamp is loose and leaking. Its corrected opacity is 0.5% against 5%.
   - The work **agrees**
4. Retest: 3312 (zero drift 2.6 points, over 2.0) and 3412 (last three snaps 23.9, 15.1, 21.7 spread 8.8 points, and no three consecutive snaps agree within 5.0). No corrected opacity is reported. Not tested: 3316, out of service since 11/12/2026.
   - The work **agrees**
5. Two units measure above their limit but pass once corrected for stack size: 3098 at 4.8% against 5% (5.87% measured, 4.9 in stack, 4 in standard path at 300 hp) and 3404 at 19.2% against 20% (22.97% measured, 4.9 in stack, 4 in path).
   - The work **agrees**
6. Watch units are 3208 (4.5%, up 2.6 from 1.9) and 3211 (3.1%, up 2.3 from 0.8). 3203 and 3404 also rose by more than 2.0 but have no DPF; 3106 and 3215 rose but failed.
   - The work **agrees**
7. Repeat tests: 3501 passes at 1.2% on the 12/09 rerun (SM-26-0445) after 8.5% on 12/01; 3107 passes at 0.3% on the 12/08 rerun (SM-26-0444) after a void test on 12/02 with zero drift of -2.4.
   - The work **agrees**
8. Meter test SM-26-0431, keyed as unit 3241, belongs to unit 3214 per the field sheet: 0.6%, Pass. Unit 3203 uses snaps 3 to 5 (25.3% against 30%, 1996 engine) and 3302 uses snaps 2 to 4 (32.5% against 40%, 1989 engine). Unit 3413 has no spring result to compare.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
