# Model construction dewatering for a Brooklyn excavation

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › demanding assignment for O\*NET task 22297

> **O\*NET task:** Develop computer models for hydrologic predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a groundwater model from pumping-test data, judge a proposed well system beside a tidal slip, recommend a better one, and predict levels and timing. |
|:---|:---|
| Employer (invented) | Corlears Groundwater Control, Inc., New York, NY |
| To hand over | Excel workbook model (with any script used) and a Word memo of up to three pages |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 38) |
| Left for a person after the AI | **3 hours**, so 92.1% of a person's time is saved (three judges: 2 hours 10 minutes, 3 hours, 3 hours 5 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 55 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover note: Job 2611, Halsted Slip Building 3, Red Hook, Brooklyn**
>
> From: Tyrone Jimenez, Senior Hydrologic Technician  
> Date: Friday, 16 October 2026  
> Corlears Groundwater Control, Inc., New York, NY
>
> I start on the Yonkers shaft on Monday and am handing the groundwater model for Job 2611 to you. The pumping test was completed in August and the data are in the folder. No model has been started.
>
> Andrea Larson, the project manager, needs a computer model that predicts groundwater levels in the sand during construction dewatering. She will use it to settle the well arrangement with Brightwater Builders and to answer Roger Stone's email of 13 October. Raymond Jacobs, P.E., will review the model and seal the submittal.
>
> Please build the model from the August test and the site data, and use it to answer the following:
>
> 1. Will the system in Terry Zhou's proposal of 2 October do what the contract and the approvals require? If it will not, which wells should run, and at what rate each?
> 2. How long after the pumps start can Brightwater dig to general subgrade, and to the bottom of the pit?
> 3. What should OW-1, OW-2, OW-4 and OW-5 read after 1, 3, 7 and 14 days of pumping under the arrangement you recommend? The field crew will check the readings against these figures.
> 4. With the pit open, how long is there before water reaches the pit bottom if all power is lost, and what happens if a single pump fails?
>
> Please hand over:
>
> - **The model, as an Excel workbook (.xlsx).** Raymond will want to change the rate of any well and see the predicted levels change, so the formulas must be live. It should show how the aquifer properties were obtained from the test and how well the model reproduces the test. If part of the work is done in a script, include the script and bring its results into the workbook.
> - **A memo to Andrea, as a Word document (.docx), three pages at most,** copied to Raymond. It should give the answers, the reasons for them and how far the predictions can be relied on.
>
> Andrea has asked for both by Thursday, 22 October. Everything I have is in the folder. Give all levels in NAVD 88.
>
> Respectfully,
>
> Tyrone Jimenez

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2611\_OW-2\_monthly\_levels.csv](inputs/2611_OW-2_monthly_levels.csv) · CSV table, 1 KB
- [2611\_approvals\_summary.pdf](inputs/2611_approvals_summary.pdf) · PDF, 3 KB
- [2611\_borings\_wells\_survey.xlsx](inputs/2611_borings_wells_survey.xlsx) · Excel workbook, 9 KB
- [2611\_field\_sheets\_Aug2026.xlsx](inputs/2611_field_sheets_Aug2026.xlsx) · Excel workbook, 8 KB
- [2611\_geotech\_letter\_warehouse.pdf](inputs/2611_geotech_letter_warehouse.pdf) · PDF, 3 KB
- [2611\_proposal\_P2.docx](inputs/2611_proposal_P2.docx) · Word document, 37 KB
- [2611\_site\_plan.pdf](inputs/2611_site_plan.pdf) · PDF, 29 KB
- [2611\_slip\_gauge\_Aug2026.csv](inputs/2611_slip_gauge_Aug2026.csv) · CSV table, 61 KB
- [2611\_spec\_31-23-19\_dewatering.docx](inputs/2611_spec_31-23-19_dewatering.docx) · Word document, 38 KB
- [2611\_test\_levels\_Aug2026.csv](inputs/2611_test_levels_Aug2026.csv) · CSV table, 100 KB
- [RE\_start\_of\_pumping\_2026-10-13.eml](inputs/RE_start_of_pumping_2026-10-13.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2611\_groundwater\_model.py](output/2611_groundwater_model.py) · Python code, 24 KB
- [2611\_groundwater\_model.xlsx](output/2611_groundwater_model.xlsx) · Excel workbook, 563 KB
- [2611\_memo\_groundwater\_model.docx](output/2611_memo_groundwater_model.docx) · Word document, 145 KB

2611\_memo\_groundwater\_model.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2611_memo_groundwater_model.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2611_memo_groundwater_model.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tyrone, I've built the groundwater model as an Excel workbook, written the three-page memo to Andrea (copied to Raymond), and included the script behind the time-based results. All levels below are NAVD 88.
>
> **Answers**
>
> 1. **Terry's proposal does not work.**
>
>    | | Required | Proposal | Recommended |
>    |---|---|---|---|
>    | Pit level at high tide (pit bottom is -18.5) | -20.5 or lower | -17.3 | -20.9 |
>    | Warehouse west wall at low tide | never below -8.5 | -10.6 | -7.1 |
>    | Flow to sewer | 375 gpm at most | 390 gpm | 370 gpm |
>
>    Run all 14 dewatering wells and all four recharge wells:
>    - DW-2 and DW-3 at 38 gpm
>    - DW-12, DW-13 and DW-14 at 33 gpm
>    - the other nine dewatering wells at 35 gpm
>    - 30 gpm returned to each recharge well
>
> 2. **Roger's one day is not enough.** The model predicts 2.4 days to reach the level for general subgrade and 3.2 days for the pit. Plan on 4 and 7 days, which is 12 and 15 February, and dig only when the readings allow it.
>
> 3. **Observation wells, with the tide averaged out:**
>
>    | Days of pumping | OW-1 | OW-2 | OW-4 | OW-5 |
>    |---|---|---|---|---|
>    | 1 | -14.2 | -12.4 | -4.4 | -5.1 |
>    | 3 | -15.2 | -13.4 | -5.2 | -6.0 |
>    | 7 | -15.4 | -13.8 | -5.4 | -6.3 |
>    | 14 | -15.5 | -13.8 | -5.4 | -6.3 |
>
> 4. **Loss of power or of one pump:**
>    - **All power lost:** water reaches the pit bottom in about 2 hours, possibly under 1. The Maspeth generator takes 4.
>    - **One pump lost:** if nothing is done, the worst cases reach the pit bottom in 17 to 48 hours. Turning up the other pumps keeps the pit dry, but digging there must stop until the pump is replaced.
>
> **What Raymond should look at first**
> - **The pit margin is only 0.4 ft.** Pumping 1% less uses up 0.3 ft of it, and the permits leave almost no room to pump more.
> - **The recharge wells are untested.** Below about 27 gpm each, the design fails, so they need a trial before he seals the submittal, due 10 December.
> - **Two inputs are my assumptions.** How much water the sand gives up as it drains (specific yield 0.20, tried from 0.10 to 0.30) could not be measured in August. The tide allowance is calculated and does not cover a storm surge.
> - **One point is outside the model.** Uplift during the hold at El. -4.00 BHD looks close, and the memo asks for Marquez to check it.
>
> In the workbook, changing a well rate updates the levels at once. The power-loss times and the hours after a well failure come from the script and do not update. If the aquifer properties change, the script must be run again for the start-up and field-check figures.
>
> The "From" line on the memo is blank for you to fill in. I dated the memo 22 October and suggested who does what by when, so please check those names and dates.
>
> Files are in output/:
> - 2611_groundwater_model.xlsx
> - 2611_memo_groundwater_model.docx
> - 2611_groundwater_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 10 minutes**. The model, recommended rates, digging dates and field readings are sound and usable. But the pump-failure advice overstates the warning time and misses a stop-work case, and two statements could mislead decisions on well numbers and recharge.
  - Redo the single-pump-failure advice: include high tide in the warning times (about 8 hours, not 17), and say work on the general excavation floor must also stop if an east-side pump fails. (50 minutes)
  - Reset the emergency pump rates so no pump loses its required water cover, and say which failures allow pit work to resume after rebalancing. (30 minutes)
  - Correct the claim that 13 wells fall short, add a 13-well set of rates that passes, and say whether the fourteenth well is worth \$18,400 as a spare. (30 minutes)
  - Correct the statement that the design fails below 27 gpm per recharge well, since rebalanced pumps pass at 20, so the November trial is judged against the right figure. (15 minutes)
  - State that starting pumps on 5 February moves the sealed submittal deadline from 10 December to 7 December. (5 minutes)
- **3 hours** (counts). The model is sound and its main answers hold: the proposal fails, one day is too short, and backup power is needed. But the pump-failure advice is unsafe in places, and two statements could mislead decisions on wells.
  - Rework the pump-failure plan well by well: say when digging must stop in the general excavation too, and give pump rates that restore required levels without starving any pump. (75 minutes)
  - Recalculate how fast water rises after one pump fails at spring high tide, about 8 hours rather than 17, and correct the memo, workbook and message. (35 minutes)
  - Correct the claim that 13 wells fall short; test better 13-well rates, then recommend 13, or 14 with a stated reason, before wells are priced. (45 minutes)
  - Correct the claim that the design fails below 27 gallons a minute per recharge well; rebalanced pumps work at 20, so the field trial needs the right pass mark. (20 minutes)
  - State that starting pumps on 5 February moves the sealed submittal's due date up from 10 December to 7 December. (5 minutes)
- **3 hours 5 minutes**. The model, main well rates, digging dates and field readings are sound and usable. But the pump-failure advice misses a safety stop and overstates the time available, and two statements behind cost and recharge decisions are wrong.
  - Correct the pump-failure advice: if an east-side pump (DW-6 to DW-9) fails, general excavation work there must also stop, because water stays within 1 ft of the floor. (25 minutes)
  - Work out replacement pump rates for each failed well that keep pumps covered, and say where pit work can resume before the pump is replaced. (60 minutes)
  - Restate how long water takes to reach the pit bottom after one pump fails, allowing for high tide: about 8 hours at worst, not 17. (30 minutes)
  - Correct the claim that 13 wells fall short; other rates pass with more margin, so give Andrea the real choice between saving \$18,400 and keeping a spare. (40 minutes)
  - Correct the claim that the design fails below 27 gpm per recharge well; rebalanced pumps still pass at 20, which changes how the recharge trial is judged. (25 minutes)
  - State that starting pumps on 5 February moves the sealed submittal deadline from 10 December to 7 December. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If one of the four east-side pumps (DW-6 to DW-9) fails, the memo's fix still leaves water within 1 ft of the general excavation floor at high tide. The contract then requires work there to stop. The memo stops only pit work. *(missing)*
2. The memo says water reaches the pit bottom 17 to 48 hours after one pump fails. Those times leave out the tide, and nobody is told. At spring high tide it can take about 8 hours. *(fact or figure)*
3. The memo says pit work must stop until a failed pump is replaced. For several wells, including DW-3, DW-7 and DW-9, rebalancing the remaining pumps up to 45 gpm meets every requirement again in its own workbook. *(reasoning or advice)*
4. The memo says 13 wells just miss the required pit level. Only one set of rates was tried. Other 13-well rates pass every check, with more pit margin than the recommended 14 and one fewer \$18,400 well. *(reasoning or advice)*
5. The memo and message say the design fails if each recharge well takes less than about 27 gpm. That holds only if all pumps are cut equally. With rebalanced rates, the workbook passes at 20 gpm each. *(reasoning or advice)*
6. The memo offers a 5 February pump start to keep the truck bookings but still gives 10 December for the sealed submittal. The contract's 60 days would make it due by 7 December. *(missing)*
7. The pump-failure response raises the three wells beside the pit to 35 gpm. If DW-6, DW-7 or DW-8 is the one lost, water in a pumped well drops up to 0.5 ft below the required cover over the pump. *(reasoning or advice)*

Slips that would do no harm:

1. The sensitivity table marks pumping 500 gpm as meeting everything. With 120 gpm returned, 380 gpm goes to the sewer, over the 375 gpm permit. The check looks only at water levels. *(fact or figure)*
2. The response to losing a recharge well leaves the pit up to 0.07 ft short of its required level at spring high tide in three of four cases. The memo does not say so. *(missing)*
3. The reviewer is told to rerun the script if the sand properties change. The script ignores the workbook's inputs and writes a separate file, with no steps for getting new results into the workbook. *(missing)*

The verdict: The model is sound and live, matches the August test closely, rightly rejects the proposal and gives rates that work. Its pump-failure advice is unsafe in places: times ignore the tide and an east-side stoppage is missed. Its 13-well and minimum-recharge claims are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A live, well-checked model shows why the proposal fails and gives well rates that meet every contract and permit limit. | It correctly rejects the proposal and gives well rates that meet every permit, pit and warehouse limit, in a live model fitted to the August test. | A live, well-checked model shows why the proposal fails and gives a well arrangement that meets every contract and permit limit. |
| What holds it back | The single-pump-failure advice leaves out the tide and misses that general excavation work must also stop if an east-side pump fails. | The single-pump failure advice leaves out the tide and misses a required stop-work in the general excavation when an east-side pump fails. | The single-pump failure advice is unreliable: its times ignore the tide, and its fix leaves the east side short without stopping work there. |
| Why this grade | All four questions get usable answers from a working model, with limits stated openly. The pump-failure advice and the claim that 13 wells cannot work need correcting in review, but the main recommendation holds. | All four questions get usable answers, and the main ones hold up: the proposal fails, these rates work, one day is too short. The pump-failure advice needs correcting at review, but most professionals would miss more. | All four questions get usable answers from a working model that closely matches the test, with risks plainly flagged. The pump-failure advice needs correcting in review, but most professionals would hand in a weaker model and memo. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says the quoted DEP and DEC times 'run to mid-January and mid-February' if Judith Luna applies by 30 October. The quoted times run about a week later than that.
  - Dropped: The memo says apply now. From its 22 October date, 12 and 16 weeks end 14 January and 11 February, so the rounding is fair.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the fitting part of the script on inputs/: T 1,245 ft²/day, S 4.9e-4, line of recharge 70 ft west of the bulkhead. All match the workbook; EDT/EST shift, totalizer rate and generator trip are handled correctly.
- Rebuilt steady levels for P2 and the recommended rates in Python: pit, general, wall and well levels agree with sheet Rates. P2 fails on the pit, the warehouse and the sewer limit as stated.
- Checked the BHD to NAVD 88 conversion, required levels, warehouse limit, permit limits, OW-1 casing, costs (\$103,400; about \$31,000) and calendar dates: all correct.
- Checked a fine grid of points over the pit and excavation for the recommended rates: highest levels unchanged (-21.52 and -15.35).
- Typed other rates into the TRIAL column and recalculated in LibreOffice: formulas are live, no error cells. A 13-well set and a set with 20 gpm recharge per well both returned ALL REQUIREMENTS MET = YES.
- Re-ran single-pump failures with the script's own finite-difference model: the workbook hours reproduce only with the tide left out. With tide the times are much shorter.
- Checked levels after the recommended response for all 18 single-well losses: general excavation fails the 2 ft rule and the stop-work line for DW-6 to DW-9.
- Viewed the memo pages: three pages, legible, charts match the tables.
- Did not finish the script's full transient run, so the start-up and all-power-loss hours were not independently re-run end to end.

Inspector 2:

- Refitted the August test by running the script's fit: T 1,245 ft²/day, S 0.0005, line of recharge 70 ft west of the bulkhead, RMS 0.016 ft. Matches the workbook.
- Totalizer rate, EDT to EST shift, generator outage, OW-1 re-cut casing (8.77) and BHD + 1.46 conversion checked against inputs/. All correct.
- Recomputed steady levels for P2 and the recommended rates. Pit -17.87 and -21.52, wall -10.01 and -6.47 before tide allowance. Both match, and finer point grids gave the same highs and lows.
- Checked flows against the DEP (375 gpm, 540,000 gal/day) and DEC (500 gpm) limits. P2 fails at 390 gpm to sewer; the recommended arrangement passes.
- Changed the TRIAL rates and recalculated in LibreOffice. Levels, flows and pass/fail update live, with no formula errors.
- Re-ran power loss at yields 0.10 and 0.20, mean tide: 1.14 h and 2.28 h to the pit bottom. Matches the memo.
- Re-ran single-pump failures with the script's own tide record. Water reaches the pit bottom much sooner than the memo says, and three wells marked 'no' also flood it.
- Put the one-pump-lost response rates into the model. It fails the general excavation for DW-6 to DW-9, and the pump-intake cover for some wells.
- Dates and costs checked: 10 December is 60 days before 8 February, 15 February 2027 is Presidents' Day, and added wells cost \$103,400. All correct.
- Memo is three pages, with no overlaps or unreadable parts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All levels are NAVD 88. The figures were computed two ways: an exact steady formula, and a numerical model of draining and refilling.
   - The work **agrees**
2. REQUIRED LEVELS. General subgrade -14.00 BHD = -12.54, so water at -14.54 or lower. Pit -20.00 BHD = -18.54, so water at -20.54 or lower. Warehouse wall never below -8.5. Water inside a running well no lower than -30.0 (intake -33.0 plus 3 ft). Pumped total 500 gpm or less. Pumped minus returned 375 gpm or less.
   - The work **agrees**
3. AQUIFER. T 1,248 ft2/day, sand 24 ft thick (El. -14 to -38), K 52 ft/day, S 0.0005, effective slip line 70 ft beyond the bulkhead. Test rate 61.8 gpm (264,697 gal in 4,282 min of pumping). An independent fit from the supplied files alone gave T 1,247, S 0.00049, distance 69.6 ft and typical error 0.015 ft. Step test: drawdown = B x Q + C x Q squared, with C about 0.0004 ft per gpm squared, so about 0.8 ft of well loss at 45 gpm. Hazen's rule on D10 of 0.135 mm gives about 52 ft/day, a useful cross-check. August static level: about -0.2 at the slip, +0.2 at OW-1, +0.6 at OW-2 and +0.9 at OW-5. April is about 0.65 ft higher at OW-2 and February about 0.37 ft higher.
   - The work **agrees**
4. PROPOSED SYSTEM (DW-1 to DW-10 at 45, RW-2 and RW-3 at 30). At April high water: general excavation -16.5 (passes), pit -17.8 (fails by 2.7 ft, and water stands about 0.7 ft above the pit bottom). Warehouse wall -10.1 to -10.5 before tide (fails by about 2 ft). Sewer 390 gpm (fails by 15). Pumped total 450 gpm (passes). Wells inside about -21 to -27 (pass).
   - The work **agrees**
5. REFERENCE ARRANGEMENT (one of many that work). DW-1 40, DW-2 45, DW-3 45, DW-4 30, DW-5 off, DW-6 45, DW-7 40, DW-8 40, DW-9 40, DW-10 20, DW-11 off, DW-12 45, DW-13 45, DW-14 45; RW-1 to RW-4 at 30 each. Pumped 480, returned 120, to sewer 360 gpm. April high water: general -15.1, pit -21.3. Warehouse wall -6.6 to -6.7 before tide, about -7.1 at low tide with the swing damped, or about -8.5 with the August swing used unchanged. Pit wells inside -28.7 to -29.6. Least return flow for a workable set: about 70 gpm gives -7.9 at the wall before tide (marginal), 80 gives -7.6, 100 gives -6.9, 120 gives -6.3. Pumping needed at those returns: about 430, 438, 453 and 469 gpm.
   - The work **agrees**
6. TIME. Reference arrangement started in February, tide ignored: general level reached after 1.5, 1.9 and 2.4 days, and pit level after 1.7, 2.2 and 2.7 days, for specific yield 0.15, 0.20 and 0.25. With a quarter foot for tide the pit takes 2.0 to 3.3 days. After 24 hours the pit is at about -19 to -20 and the general area at about -14, so neither is ready. Arrangements with less margin take longer, up to about 5 days. Pumps on Monday 8 February means digging from about Thursday 11 or Friday 12 February, once readings confirm it. Starting the pumps some days earlier is an equally good answer. With the confined storage coefficient the model would show the final level within a few hours, which is wrong.
   - The work **agrees**
7. POWER LOSS with everything stopped: the pit loses its 2 ft of clearance in under an hour, and water reaches the pit bottom in 1.6, 2.1 and 2.6 hours for specific yield 0.15, 0.20 and 0.25.
   - The work **agrees**
8. SINGLE PUMP. Reference arrangement, final pit level with one well off: DW-12 -17.2, DW-13 -16.9, DW-14 -16.8, DW-2 -17.6, DW-3 -17.8. Water reaches the pit bottom in roughly 12 to 30 hours. For the loss of any one well, new rates exist that meet all limits again, using DW-5 and DW-11 and raising the others to 45 gpm.
   - The work **differs, and the work is wrong**: Times leave out tide; rebalanced rates can restore full compliance for several lost pumps, which the memo rules out.
9. SENSITIVITY. For the reference arrangement, pit level is -22.3 with K 3 percent lower and -20.5 with K 3 percent higher; for 5 percent, -23.0 and -19.9. Moving the slip line by 8 ft moves the pit level by about 0.5 ft.
   - The work **agrees**
10. HOW TO CHECK ANY SET OF RATES. For a point, P = P0 - (sum of a x gpm for pumped wells) + (sum of a x gpm for recharge wells). If P is 14,976 or more, level = (P + 14,976) / 1,248 - 38. If P is less, level = square root of (P / 26) - 38. If P is zero or less, the wells cannot deliver that much. Levels are before tide. For the four inside-well rows, also subtract 0.0004 x gpm squared. Coefficients are in the order DW-1 to DW-14 | RW-1 to RW-4.<br>Pit SW corner (April high): P0=33335; a = 76.0, 83.5, 56.1, 71.6, 57.8, 47.1, 43.8, 42.1, 43.2, 49.6, 54.0, 121.9, 67.7, 73.2 | 34.0, 34.7, 34.1, 32.4; reference scheme gives -23.0<br>Pit SE corner (April high): P0=33495; a = 62.3, 64.5, 52.2, 73.6, 70.8, 57.2, 53.2, 50.3, 50.9, 56.9, 56.0, 79.9, 69.7, 98.9 | 40.1, 41.0, 40.2, 37.8; reference scheme gives -21.3<br>Pit NE corner (April high): P0=33495; a = 51.5, 64.0, 62.9, 55.1, 56.0, 50.4, 50.0, 53.3, 57.6, 71.9, 75.3, 64.4, 101.1, 95.6 | 38.1, 40.3, 41.0, 39.9; reference scheme gives -21.6<br>Pit NW corner (April high): P0=33335; a = 55.1, 81.6, 77.8, 53.1, 49.1, 42.9, 41.9, 43.9, 47.3, 58.3, 73.3, 68.7, 99.0, 72.5 | 32.6, 34.2, 34.6, 33.9; reference scheme gives -21.4<br>Excavation NE corner (April high): P0=34003; a = 34.7, 38.1, 39.7, 40.4, 49.3, 55.5, 64.8, 109.7, 108.5, 69.7, 50.1, 40.4, 49.6, 54.5 | 52.6, 60.9, 68.1, 68.8; reference scheme gives -15.0<br>Excavation SE corner (April high): P0=34003; a = 39.7, 38.1, 34.7, 50.1, 69.7, 108.5, 109.7, 64.8, 55.5, 49.3, 40.4, 44.1, 44.1, 54.5 | 69.3, 67.4, 59.7, 51.5; reference scheme gives -15.1<br>Excavation NW corner (April high): P0=33268; a = 44.2, 63.0, 115.6, 42.3, 40.2, 36.5, 36.6, 40.4, 44.9, 56.4, 83.0, 52.3, 76.9, 56.6 | 29.0, 30.9, 32.0, 32.1; reference scheme gives -18.5<br>Excavation SW corner (April high): P0=33268; a = 115.6, 63.0, 44.2, 83.0, 56.4, 44.9, 40.4, 36.6, 36.5, 40.2, 42.3, 83.5, 50.6, 56.6 | 32.2, 31.9, 30.7, 28.7; reference scheme gives -19.3<br>Excavation east side, middle (April high): P0=34003; a = 38.4, 39.7, 38.4, 46.6, 60.7, 73.4, 92.5, 92.5, 73.4, 60.7, 46.6, 44.1, 49.2, 58.8 | 62.1, 68.8, 68.1, 60.9; reference scheme gives -15.1<br>Excavation north side, middle (April high): P0=33635; a = 41.4, 49.8, 55.1, 45.5, 50.2, 49.5, 52.3, 63.1, 74.5, 123.2, 75.7, 49.8, 72.6, 70.1 | 40.5, 44.3, 46.8, 47.0; reference scheme gives -18.1<br>Excavation south side, middle (April high): P0=33635; a = 55.1, 49.8, 41.4, 75.7, 123.2, 74.5, 63.1, 52.3, 49.5, 50.2, 45.5, 61.8, 53.1, 70.1 | 47.1, 46.6, 43.9, 39.9; reference scheme gives -17.3<br>Warehouse wall north (August static): P0=33528; a = 26.8, 28.0, 28.5, 31.7, 39.5, 47.4, 55.7, 63.2, 55.7, 44.4, 34.7, 30.2, 34.6, 38.4 | 61.6, 75.0, 95.5, 98.6; reference scheme gives -6.6<br>Warehouse wall centre at OW-5 (August static): P0=33528; a = 28.1, 28.5, 28.1, 33.8, 42.8, 52.9, 62.1, 62.1, 52.9, 42.8, 33.8, 31.4, 34.5, 39.3 | 77.4, 98.6, 95.5, 75.0; reference scheme gives -6.6<br>Warehouse wall south (August static): P0=33528; a = 28.5, 28.0, 26.8, 34.7, 44.4, 55.7, 63.2, 55.7, 47.4, 39.5, 31.7, 31.4, 33.0, 38.4 | 101.4, 92.1, 72.7, 60.0; reference scheme gives -6.7<br>OW-1 (February static): P0=32903; a = 57.9, 75.7, 57.9, 46.4, 38.3, 32.6, 30.9, 30.9, 32.6, 38.3, 46.4, 59.4, 52.2, 47.2 | 24.6, 25.3, 25.2, 24.5; reference scheme gives -15.6<br>OW-2 (February static): P0=33694; a = 32.8, 36.3, 38.4, 37.9, 45.9, 51.7, 60.3, 93.6, 99.2, 66.7, 48.5, 38.1, 47.2, 50.8 | 51.1, 59.6, 68.8, 73.0; reference scheme gives -13.5<br>OW-4 (February static): P0=34387; a = 24.3, 24.6, 24.3, 29.2, 36.6, 44.5, 50.6, 50.6, 44.5, 36.6, 29.2, 27.0, 29.6, 33.5 | 65.3, 70.6, 70.1, 64.3; reference scheme gives -5.3<br>OW-5 (February static): P0=34121; a = 28.1, 28.5, 28.1, 33.8, 42.8, 52.9, 62.1, 62.1, 52.9, 42.8, 33.8, 31.4, 34.5, 39.3 | 77.4, 98.6, 95.5, 75.0; reference scheme gives -6.1<br>Inside DW-2 before well loss (August static): P0=32775; a = 66.0, 196.8, 66.0, 56.4, 47.3, 40.0, 38.0, 38.0, 40.0, 47.3, 56.4, 79.1, 68.3, 61.9 | 29.8, 30.7, 30.6, 29.6; reference scheme gives -26.5<br>Inside DW-12 before well loss (August static): P0=32827; a = 83.3, 79.1, 53.1, 75.8, 58.2, 46.9, 43.3, 40.9, 41.7, 47.3, 51.0, 199.5, 62.9, 69.2 | 33.7, 34.1, 33.4, 31.6; reference scheme gives -28.7<br>Inside DW-13 before well loss (August static): P0=32880; a = 50.6, 68.3, 73.2, 51.5, 50.4, 45.3, 45.0, 48.5, 53.1, 67.5, 84.7, 62.9, 201.9, 78.3 | 34.8, 36.9, 37.7, 37.1; reference scheme gives -27.9<br>Inside DW-14 before well loss (August static): P0=32951; a = 55.0, 61.9, 55.0, 62.7, 65.6, 56.9, 55.0, 55.0, 56.9, 65.6, 62.7, 69.2, 78.3, 205.0 | 41.0, 42.8, 42.7, 40.7; reference scheme gives -28.8
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. A numerical model in place of the formula; a leaky boundary at the bulkhead that matches all five wells equally well; any set of rates that passes the check above; tide handled by a damped or an undamped allowance; August or February static level for the warehouse check.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The slip feeds the sand, but not at the bulkhead face. The test data (2611\_test\_levels, 2611\_slip\_gauge) fit only if the fixed-level line is about 70 ft out in the slip. With the line at the bulkhead the fit is several times worse (typical error about 0.10 ft against 0.015 ft, and 0.20 ft in OW-1), T comes out near 1,070, and the warehouse level is predicted about 1 ft too high. A leaky-aquifer curve fits about as badly. OW-3 and OW-4 are both 128 ft from TW-1, but OW-4, farther from the slip, draws down more. That rules out simple leakage. A professional fits the distance.
- The test stayed confined, and the job will not. The lowest level in TW-1 was about El. -13.1 and the top of sand is about -14 (borings file). Construction levels of -15 to -21 drain the sand. This needs the test, the borings and trade knowledge together: thickness shrinks, the pit wells pull down much further than a constant-thickness model shows, and storage rises from 0.0005 to about 0.2. Roger Stone's one-day allowance rests on the August test leveling off by evening. A professional predicts two to four days.
- The limits pull against each other. Pumping harder around the perimeter dries the pit but takes the warehouse below -8.5. Recharge protects the warehouse but needs more pumping. DEC caps the pumped total at 500 gpm and DEP caps the sewer flow at 375 gpm. With only the perimeter wells there is no answer inside the approvals. The way through is to move pumping to the pit wells (at least two of DW-12, DW-13, DW-14) and use three or four recharge wells. Two recharge wells at 35 gpm only just pass, with the tide damped, and leave nothing for clogging.
- The safe assumption is different in two places. The excavation must be checked at high water: the April seasonal high is about 0.65 ft above August in the OW-2 monthly record, plus tide. The warehouse limit applies at any time, so low tide governs there. In August the tide moved OW-5 by up to about 1.8 ft either way. Once the sand drains, the swing falls to about 0.3 to 0.5 ft. Either allowance is acceptable if stated.
- Power loss. With the confined storage coefficient the water would seem to return in minutes. Because drained sand must refill, it takes about two hours. The proposal offers a generator four hours away, so the pit would flood.
- Ordinary traps, which earn little alone: drawings are in Brooklyn Highway Datum (add 1.46 ft for NAVD 88); the dial reads 62 to 67 gpm but the totalizer gives 61.8 gpm; loggers are on standard time and field sheets on daylight time; the generator tripped for 38 minutes on 12 August; OW-6S is in the fill and does not respond.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Aquifer properties obtained from the August test are right. | Transmissivity (T) between 1,150 and 1,350 ft2/day (about 8,600 to 10,100 gpd/ft), which is a hydraulic conductivity (K) of about 48 to 56 ft/day over 24 ft of sand, AND storage coefficient (S) between 0.0003 and 0.0008. Best values: T 1,248, K 52, S 0.0005. |
| c2 | 9 | Slip is modeled as a recharge boundary lying beyond the bulkhead, at a distance found from the test. | The model holds the level at the slip (image wells or a fixed-head edge) and places the effective line 50 to 90 ft west of the bulkhead face (best value 70 ft), justified by the fit to the test. Equivalent statement: the image of TW-1 is about 550 ft from TW-1. |
| c3 | 5 | Tide is removed from the test data and the model is shown to reproduce all five sand wells. | Tide is taken out using the slip gauge or the pre-test record; modeled and measured drawdown are compared for OW-1 to OW-5, with typical error of 0.15 ft or less in each; OW-6S (in the fill) is left out. |
| c4 | 8 | Finds that the proposed system leaves the pit too wet, with the predicted level. | States that the ten-well system fails in the pit. Highest water level in the pit is about El. -17.8 at the April high (accept -16.5 to -19.0), against the El. -20.5 required. A complete answer makes clear that the general excavation is met (about -16.5 against -14.5) and the pit is not. |
| c5 | 7 | Finds that the proposed system breaks both the warehouse limit and the sewer limit. | Both found: (1) level under the warehouse west wall about El. -10.1 to -10.5 before tide (accept -9.5 to -11.3), below the -8.5 limit; (2) 390 gpm to the sewer against 375 allowed. |
| c6 | 11 | Recommended wells and rates actually meet every limit at the same time. | Gives a rate for every well, and the set passes all of these when checked with the coefficients in 'answers': pit -20.5 or lower; general excavation -14.5 or lower; warehouse wall no lower than -8.0 before tide; pumped total 500 gpm or less; pumped minus returned 375 gpm or less; no pump over 45 gpm; no recharge well over 35 gpm. Allow 0.7 ft on the pit and 0.3 ft on the other levels for differences in fitted properties. Sets that pass have at least two of DW-12, DW-13 and DW-14 running, pump about 440 to 500 gpm and return about 70 to 140 gpm. |
| c7 | 7 | Model lets the sand drain below its top, and checks the water level inside the pit wells. | Uses reduced saturated thickness (unconfined flow) where the level is below the top of sand at about El. -14, AND reports levels inside the hardest-worked wells, including well loss from the step test, against El. -30. At 45 gpm the pit wells run at about -28 to -30, with little or nothing to spare. A constant-thickness model shows about -25. |
| c8 | 7 | Uses high water for the excavation and low water for the warehouse. | Both done: the excavation is checked at the spring seasonal high (static level about 0.5 to 0.8 ft above August, from the OW-2 record) with a tide allowance; and the warehouse is checked at low tide, with an allowance of at least 0.3 ft (up to about 1.8 ft if the tide measured in August is used unchanged). |
| c9 | 8 | Predicts the time to reach the required levels, and rejects the one-day allowance for the right reason. | Says one day is not enough. Pit ready after about 1.5 to 5 days of pumping and general subgrade after about 1.2 to 4 days. Explains that the August test stayed confined and leveled off quickly, while construction pumping must drain the sand itself (specific yield about 0.15 to 0.28, taken from experience because the test cannot show it). |
| c10 | 5 | Gives day 1, 3, 7 and 14 readings for OW-1, OW-2, OW-4 and OW-5 that fit its own arrangement. | All 16 values are given. Day 14 values are within 1.0 ft of the levels found with the coefficients in 'answers' for the recommended rates. Levels fall quickly on day 1, then change by about 0.5 to 1.5 ft to day 7 and almost nothing after. For the reference scheme: OW-1 -14.4, -15.3, -15.5, -15.6; OW-2 -12.2, -13.2, -13.4, -13.5; OW-4 -4.5, -5.1, -5.3, -5.4; OW-5 -5.2, -5.9, -6.2, -6.2. |
| c11 | 7 | Predicts how fast water returns after a power loss, and acts on the four-hour generator call-out. | Water reaches the pit bottom (El. -18.5) in about 1 to 3.5 hours (best estimate 2), AND the memo says the generator in the Maspeth yard, four hours away, is too slow and asks for standby power on site with automatic start. |
| c12 | 5 | Predicts what happens when a single critical pump stops, and gives the response. | Tests the loss of at least one pit well or DW-2 or DW-3, shows the pit level rising by about 2 to 5 ft to above the pit bottom (about -16.8 to -17.8 in the reference scheme) within roughly half a day to a day and a half, and gives a workable response such as raising or starting named wells within the approvals, or a spare pump on site. |
| c13 | 6 | Says how far the predictions can be trusted and ties the dig to readings. | States the size of the uncertainty with a calculation (a 3 to 5 percent change in K moves the pit level by about 1 to 1.5 ft) AND makes the start of digging depend on measured levels, not only a date. A strong answer also warns that recharge wells clog and that none has been tried on this site. |
| c14 | 7 | Workbook responds correctly to a changed rate, and the memo can be acted on at once. | Setting DW-14 to zero changes the levels in the pit, the excavation, at the warehouse and in the observation wells through live formulas, and pass or fail against each limit is visible on the same sheet. The memo is three pages or less and opens with the verdict on the proposal, the rates to run and the date to dig, so Andrea could answer Roger Stone from it. |

Fatal mistakes:

- Tells Andrea that the ten-well system as proposed meets the requirements.
- Recommends rates that leave the water above the pit bottom (El. -18.54) when checked with the coefficients in 'answers', or that take the warehouse wall below El. -8.5 before any tide is allowed for.
- Tells Brightwater that the pit can be dug one day after the pumps start.
- The workbook holds only pasted values, so no predicted level changes when a well rate is changed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
