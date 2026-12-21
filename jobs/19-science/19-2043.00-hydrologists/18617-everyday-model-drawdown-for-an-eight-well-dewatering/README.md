# Model drawdown for an eight-well dewatering system

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › everyday assignment for O\*NET task 18617

> **O\*NET task:** Develop computer models for hydrologic predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit a 72-hour pumping test, then build a spreadsheet groundwater model that predicts water levels, pumping rates and neighbor drawdown for an apartment excavation. |
|:---|:---|
| Employer (invented) | Centinela Groundwater Control, Inc. (8-person construction dewatering contractor), Los Angeles, CA |
| To hand over | Live Excel drawdown model and one-page 11x17 PDF water level map |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-0187**  
> **Job:** 2614 Beethoven Street Apartments, Del Rey  
> **Requested by:** Linh Rojas, project manager  
> **Assigned to:** Leilani Nunez, hydrologist  
> **Opened:** Tue May 5, 2026. **Due:** Tue May 12, noon
>
> Leilani,
>
> I need the drawdown model for Beethoven. Carlos's 72-hour test on PW-1 is in, and so is Peter Hamilton's criteria letter. The well plan is final at 8 wells. Amanda's email has the dates and the discharge limit.
>
> Fit the test, put the 8-well layout on it, and get me:
>
> 1. The stage 1 rate: one rate for all 8 wells, rounded up to the next 5 gpm, that meets target at every control point. Same for stage 2, after the pit is done. Check both against the discharge limit and the skid.
> 2. Hours from pumps-on to target at each control point, stage 1.
> 3. Steady drawdown at N-1 to N-5, stage 1.
> 4. Stage 1 with one well out, for each well in turn. Which one hurts most, what the levels do, and what the other seven have to run at to hold target (next 5 gpm again).
> 5. Minutes from a full power loss, at steady stage 1 pumping, until the level is back up to the bottom of the elevator pit. That decides whether we put an auto-start generator on site.
>
> Hand over two files:
>
> - **The model, .xlsx.** Bryan will change rates and switch wells off from the trailer, so steady levels at the control points and drawdown at the neighbors have to update when he does. Include the test fit with plots, the five runs above, and the other items Peter lists in section 5.
> - **Stage 1 level map, one-page PDF, 11x17.** Steady water level contours over the well plan, with levels marked at C-1 to C-6 and drawdown at N-1 to N-5. It goes to Peter with the submittal, so it has to make sense without the workbook.
>
> Linh

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-01\_Bowman\_dates\_and\_discharge.eml](inputs/2026-05-01_Bowman_dates_and_discharge.eml) · email, 2 KB
- [2614\_BoringLogs\_B-1\_B-2\_PW-1.pdf](inputs/2614_BoringLogs_B-1_B-2_PW-1.pdf) · PDF, 10 KB
- [2614\_D-1\_WellPlan\_R2.dxf](inputs/2614_D-1_WellPlan_R2.dxf) · CAD drawing (DXF), 47 KB
- [2614\_D-1\_WellPlan\_R2.pdf](inputs/2614_D-1_WellPlan_R2.pdf) · PDF, 44 KB
- [2614\_Geotech\_DewateringCriteria\_2026-04-28.pdf](inputs/2614_Geotech_DewateringCriteria_2026-04-28.pdf) · PDF, 5 KB
- [2614\_PW-1\_PumpTest\_Apr2026.xlsx](inputs/2614_PW-1_PumpTest_Apr2026.xlsx) · Excel workbook, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2614\_DrawdownModel.xlsx](output/2614_DrawdownModel.xlsx) · Excel workbook, 442 KB
- [2614\_Stage1\_LevelMap.pdf](output/2614_Stage1_LevelMap.pdf) · PDF, 336 KB

2614\_Stage1\_LevelMap.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2614_Stage1_LevelMap.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Linh,
>
> The drawdown model and the stage 1 level map are done. The 8-well layout works at 45 gpm per well in stage 1 and 40 in stage 2. Both are inside the permit (0.60 MGD, or 417 gpm) and the 450 gpm skid.
>
> **1. Rates**
>
> | | Each well | Total | Governing point |
> |---|---|---|---|
> | Stage 1 | 45 gpm (41.0 needed) | 360 gpm, 0.518 MGD | C-6, pit |
> | Stage 2 | 40 gpm (35.4 needed) | 320 gpm, 0.461 MGD | C-2, SE corner |
>
> In stage 2, 35 gpm misses the target by about 0.2 ft.
>
> **2. Hours from pumps-on to target, stage 1**
>
> | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 |
> |---|---|---|---|---|---|
> | 3.6 | 3.8 | 3.8 | 3.8 | 2.6 | 8.1 |
>
> The schedule allows 73 hours before the dig goes below El. -2.
>
> **3. Steady drawdown at the neighbors, stage 1**
>
> | N-1 | N-2 | N-3 (school) | N-4 | N-5 |
> |---|---|---|---|---|
> | 19.8 ft | 18.9 ft | 10.2 ft | 19.4 ft | 8.3 ft |
>
> N-1, N-2 and N-4 are over Peter's 12 ft limit. They need settlement markers and a baseline survey before pumps-on July 20.
>
> **4. One well out**
> - **Worst well:** DW-3. With the other seven still at 45 gpm, C-6 rises to El. -12.5, only 0.5 ft below the pit bottom. It passes the -14 target in about 38 minutes.
> - **Levels:** Losing any one well puts C-6 above target. C-1 to C-5 stay at target.
> - **Fix:** Run the other seven at 50 gpm, 350 total. That works whichever well is out.
>
> **5. Power loss**  
> C-6 is back at the pit bottom in **8.8 minutes**, so put the auto-start generator on site. When the generator quit during the April test, it took 14 minutes to restart.
>
> **Test fit**
> - **Properties:** Transmissivity is 1,060 ft²/day, storativity 0.00142 and leakance 0.00297 per day. The fit is within about 0.07 ft at all three observation wells.
> - **Peter's 25% check (5c):** Stage 1 needs 35 gpm per well if transmissivity is 25% lower, and 50 if it is 25% higher. In the higher case with the worst well out, the other seven need 60 gpm each. That is 420 total, just over the permit.
>
> **To settle before this goes to Peter**
> 1. **No way to measure levels during the dig.** B-2 is gone, and D-1 note 6 abandons OW-1 to OW-3 when excavation starts. Peter wants target met at all six points before the dig passes El. -2. I suggest keeping OW-1, which is outside the dig, and adding a piezometer near the pit.
> 2. **Sump water.** If the perched water goes to the same storm drain, it has to fit in the 57 gpm left on the permit in stage 1. It is not in my totals. Please ask Amanda where it goes.
> 3. **The school.** N-3 is 1.8 ft under the limit. It would reach 12 ft if all 8 wells ran at about 53 gpm. It could also get there at 45 gpm if leakage from the shallow sand drops by about a third over the months of pumping. A baseline survey there would be cheap protection.
>
> **Using the files**
> - Bryan uses the Field sheet and changes only the yellow cells. The five runs stay at the design rates when he does.
> - All levels start from Peter's design static of El. +5.5. The test started near El. 4.1.
> - I left "Drawn" and "Checked" blank on the map.
>
> Files are in output/:
> - 2614_DrawdownModel.xlsx
> - 2614_Stage1_LevelMap.pdf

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

- **Nothing**. Every run requested is there. My separate calculation gave the same pumping rates, levels, times and neighbor drawdowns. The trailer sheet is built to update when rates change, and the map makes sense without the workbook.
- **Nothing** (counts). Every question asked is answered. My separate calculation matched the water levels, neighbor drawdowns and the timings I checked. The trailer sheet updates as requested, and the map is clear enough to send on its own.
- **Nothing**. An independent recalculation from the raw test data gave the same pumping rates, water levels, timings and power-loss answer. The trailer sheet updates correctly when wells are switched off, and the map is clear by itself.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The model fits the pumping test closely, and its pumping rates, water levels, timings and well-failure results held up when recalculated separately. The trailer sheet updates correctly when wells are switched off, and the map reads clearly on its own. No mistakes were found.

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
| What it does best | The test fit matches all three observation wells, through the outage and recovery, and feeds a live field sheet that updates levels correctly. | The test fit is careful and the answers are right: rates, times, well-out and power-loss results matched my independent recalculation. | Every answer holds up on independent recalculation, and the field sheet updates levels, drawdowns and permit checks correctly when a well is switched off. |
| What holds it back | Key warnings, such as losing a well breaking the permit if transmissivity is higher, sit in tables rather than being called out. | The level map is busy, with its drawn-by and checked-by lines blank, and key cautions sit on the Method sheet rather than up front. | The warning that a well failure could exceed the permit if transmissivity is higher sits in a table, not called out in words. |
| Why this grade | All five questions are answered, and the levels I recomputed matched. The trailer crew can change rates safely, the map stands alone, and extra checks on data choice and permit risk go beyond usual practice. | Every question is answered correctly on one summary page, the trailer sheet updates live, and the map stands alone. It also warns that losing a well could break the discharge permit if the ground carries more water than fitted. | All five questions and the engineer's list are answered correctly. The pump test fit is careful about tide, outage and rate changes. The trailer sheet works, and the map stands alone. Most professionals would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested answer is there, and an independent recalculation gave the same rates, times, levels and power-loss figure. The field sheet updates when a well is switched off, and the map is clear without the workbook.
- **Nothing** (counts). My own recalculation matched the pumping rates, water levels, timings and power-loss answer. The trailer sheet updates correctly when a well is switched off. The map stands alone, and everything Linh and Peter asked for is there.
- **Nothing**. I refitted the test and recalculated the rates, levels, neighbor drawdowns and the pit's timings; they matched. The trailer sheet updates when wells change, and the map reads clearly alone. Open questions are flagged honestly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The pumping rates, timings, water levels and neighbor drawdowns all held up when recalculated independently. The trailer sheet updates correctly when a well is switched off, and the map stands on its own. No mistakes were found.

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
| What it does best | It fits the pumping test closely, including the generator outage, and turns it into correct rates and a simple sheet the field crew can use. | The test fit is tight and handles tide, rate changes and the outage, so every rate, time and drawdown built on it holds up. | It fits the pump test closely with a leaky-aquifer model and answers all five runs correctly in a live workbook the field crew can use. |
| What holds it back | The level map is busy, with labels crowding contours and some neighbor points only noted at the edge or on a small inset. | The fit is pasted in as fixed values rather than solved in the workbook, and some map contours near wells are unlabeled. | The map is dense, its inner contours carry few labels, and some workbook pages print small with much empty space. |
| Why this grade | Every question is answered with numbers that hold up, and the workbook updates when wells are switched off. It also warns about lost monitoring wells, sump water and the school, which many professionals would miss. | All five questions are answered correctly; my own recalculation of key levels and times matched. The trailer sheet is simple and live, the map stands alone, and it flags real problems such as losing every monitoring well. | Every question is answered, and the steady levels I recalculated match. The workbook updates when wells change, the map stands alone, and the message flags real problems such as lost monitoring wells and tight permit room. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the 72-hour test independently (Hantush-Jacob, outage and recovery included). On the workbook's tide-corrected data: T 1,060, S 0.00142, leakance 0.00297, matching. Using raw readings instead gives the same design rates.
- Compared OW-1 to OW-3 readings in Fit\_Data with the source file: identical. Largest misfit is 0.072 ft, as claimed.
- Recomputed the stage 1 and stage 2 rates: 41.0 and 35.4 gpm needed, so 45 and 40. Totals of 360 and 320 gpm are within the permit and the skid.
- Recomputed hours to target at C-1 to C-6: 3.6, 3.8, 3.8, 3.8, 2.6 and 8.1, matching. The 73 hours available also checks against the Bowman email.
- Recomputed neighbor drawdown: 19.8, 18.9, 10.2, 19.4 and 8.3 ft, matching. The over-12-ft flags are right.
- Recomputed all eight one-well-out cases: DW-3 is worst, C-6 goes to El. -12.5 and passes -14 at 38 minutes, and the other seven need 48.8, so 50 gpm. All match.
- Recomputed power loss: C-6 is back at El. -12 in 8.8 minutes and at -14 in 4.1 minutes, matching.
- Recomputed the 25% transmissivity cases: 33.0, so 35 gpm, and 48.7, so 50 gpm. Worst well out in the high case is 57.9, so 60 gpm each and 420 total. All match.
- Changed rates, switched wells off and changed stage on the Field sheet in four scenarios and recalculated. Levels, drawdowns and flags updated correctly, matched my own code, and gave no formula errors.
- Re-ran the six alternative fits listed on Test Fit: all reproduced.
- Checked the side claims: school reaches 12 ft at 52.7 gpm or with leakance down about a third, and the grid check of the dig and pit. All hold.
- Checked coordinates, targets, permit, skid, pump limits and dates against the drawing, letter and email: all agree.
- Checked the level map: 11x17, true at 1 in. = 20 ft, contours agree with computed levels at spot points, and all C and N values are shown and readable.
- Checked that the requested items and Peter's section 5 items are present: all found.

Inspector 2:

- Refitted the PW-1 test independently (Hantush-Jacob, totalizer rate steps, outage and recovery): T about 1,060 ft²/day, S 0.00142, leakance 0.00297/day. Matches the submission, and all six rows of the data-choice table reproduce.
- Recomputed every reading in Fit\_Data: computed drawdowns agree to 0.0002 ft. Largest residual is 0.072 ft, so 'within about 0.07 ft' holds.
- Recalculated stage 1 and stage 2 rates: 41.0 rounds to 45 gpm and 35.4 rounds to 40 gpm. Totals of 360 and 320 gpm are inside the permit (417 gpm) and the skid (450 gpm).
- Recalculated hours to target: 3.6, 3.8, 3.8, 3.8, 2.6 and 8.1. All match.
- Recalculated steady drawdown at N-1 to N-5: 19.8, 18.9, 10.2, 19.4 and 8.3 ft. All match, and the 12 ft flags are right.
- Ran one well out for all eight wells: DW-3 is worst, C-6 goes to El. -12.5, C-1 to C-5 stay at target, and the other seven need at most 48.8, so 50 gpm. All match.
- Recalculated power loss: C-6 reaches El. -12 in 8.8 minutes and El. -14 in 4.1 minutes. Both match.
- Ran transmissivity 25% lower and higher: 35 and 50 gpm. In the higher case with the worst well out, 60 gpm each, 420 total, is over the permit. Matches.
- Checked side claims: N-3 reaches 12 ft at 52.7 gpm per well, or at about a one-third drop in leakance. The grid check over the dig and the pit also holds.
- Recalculated the workbook in LibreOffice with wells off, mixed rates, stage 2, all wells off and a changed T: Field levels, drawdowns and flags update correctly with no errors. Input cells are unlocked.
- Checked coordinates, targets, dates, permit, skid and pump data against the well plan, criteria letter and email: no discrepancies.
- Checked the map: 11x17 page, 1 in. = 20 ft scale, contour positions against independently computed levels, and point labels and tables. All correct and readable.
- Checked that the five runs, test fit with plots and criteria letter items 5a to 5d are all present.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The model, the runs and the map are complete and check out. I recomputed the steady levels, times to target, neighbour drawdowns and recovery independently and they match. Rates, permit and skid checks are right, and the map is correctly scaled and consistent with the workbook. The open items are questions for the client, already flagged.
- **GPT-6.1 Terra (OpenAI): nothing**. The model and map cover the requested runs and criteria, and the message clearly flags the project decisions that remain.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Aquifer properties: the observation wells flatten within the 72 hours and SP-1 barely moves, so the response is leaky confined (Hantush-Jacob). Joint fit of OW-1 to OW-3 at about 45 gpm, RMS error about 0.03 ft: T about 1,060 ft2/day (fits of 1,000 to 1,100 are fine), S about 0.0014 to 0.0015, leakage factor B about 590 ft (560 to 660), leakance about 0.003 per day, K about 35 ft/day over 30 ft. A plain Theis fit misses by about 0.4 ft RMS and gives T about 1,800, which is wrong.
   - The work **agrees**
2. Stage 1 rate: 45 gpm per well, 360 gpm total, 0.52 MGD. Pit center C-6 controls: 19.5 ft of drawdown from El. +5.5 to -14 needs about 41 gpm per well (40.4 to 41.9). Steady levels at 45 gpm: C-6 about El. -15.8, C-5 about -15.7, corners about -14.1 to -14.4. Under the 0.60 MGD limit and the 450 gpm skid.
   - The work **agrees**
3. Stage 2 rate: 40 gpm per well, 320 gpm total, 0.46 MGD. C-2 controls among C-1 to C-5: 15.5 ft of drawdown needs about 35.5 gpm per well (34.9 to 36.1). Corners sit at about El. -12.0.
   - The work **agrees**
4. Time to target at 45 gpm: C-6 last at about 8.5 hours (7.5 to 10), corners about 4 hours, C-5 about 3 hours. Well ahead of the Jul 23 dig, 73 hours after the Jul 20 6:00 am start.
   - The work **agrees**
5. Steady stage 1 drawdown from El. +5.5: N-1 about 19.8 ft, N-2 about 18.9, N-3 about 10.2, N-4 about 19.4, N-5 about 8.2 (each within about 0.5 ft). N-1, N-2 and N-4 are over 12 ft and need settlement markers and a baseline survey. N-3 and N-5 do not.
   - The work **agrees**
6. One well out: DW-3 is worst, DW-2 close behind. With DW-3 off and seven wells at 45 gpm, C-6 rises to about El. -12.4, which misses the -14 target but stays about 0.4 ft below the pit bottom. C-1 to C-5 still meet -10 (worst about -10.2). Any single well out leaves C-6 above -14. The other seven need about 49 gpm, so 50 gpm each, 350 gpm total, within the 65 gpm pump maximum.
   - The work **agrees**
7. Full power loss: the level at the pit rises from about El. -15.8 to the pit bottom at -12 in about 9 minutes (8 to 10). That is too short for a manual start, so an auto-start generator belongs on site.
   - The work **agrees**
8. Transmissivity sensitivity with S and leakance held: T up 25 percent needs about 49 gpm per well (50 rounded, 400 gpm total, 0.576 MGD, just under the limit). T down 25 percent needs about 33 gpm per well (35 rounded).
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [18617-everyday](../../../../grader-tests/18617-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
