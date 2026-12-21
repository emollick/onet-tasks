# Write the 2026 farm irrigation water plan

[All jobs](../../../README.md) › [Science](../../README.md) › [Conservation Scientists](../README.md) › everyday assignment for O\*NET task 22155

> **O\*NET task:** Develop water conservation or harvest plans, using weather information systems, irrigation information management systems, or other sources of daily evapotranspiration (ET) data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use five seasons of daily evapotranspiration data to write a shared vegetable farm's irrigation schedule, permit water budget and dry-year cutback plan. |
|:---|:---|
| Employer (invented) | Long Furrow Farm Commons, Minneapolis, MN |
| To hand over | Word irrigation water plan and Excel checkbook workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **55 minutes**, so 97.1% of a person's time is saved (three judges: 25 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Land and water specialist  
> **From:** Denise Hayes, Farm Program Director, Long Furrow Farm Commons  
> **Date:** Tuesday, February 10, 2026  
> **Re:** 2026 water plan for the Becker farm
>
> Sorry for the rush, I'm between a lender call and a board call.
>
> I need the 2026 irrigation water plan by Friday, February 20. It goes to the growers on the 26th, then into our DNR permit file. Curtis's block plan is final, so build on that. Run the daily checkbook on the five seasons of station data, using our usual settings (last tab of the block plan).
>
> Please send two files.
>
> 1. **The plan, in Word.** Growers need to be able to use it, so keep it plain. Include:
>    - A season calendar: hours per zone, week by week, for every block in a normal year.
>    - A one-page pump house board for the week of July 20: which zones run, which day, start and stop. Set it for average July ET and no rain. It has to work with the pump, the hours and the picking times in the January notes.
>    - A simple rule for how much to take off after rain, by block.
>    - Gallons for the season, normal and dry, against the permit.
>    - What we cut, in what order, if we get another 2023. Give Curtis meter numbers and dates to act on, and show that it gets us under the permit.
>    - What we pumped in 2025 next to what this plan would have pumped in the same weather. Dana Kaplan on the board keeps asking.
>
> 2. **The checkbook, in Excel,** so Curtis and I can trace the numbers and you can update it in season.
>
> Everything is in the folder: weather, block plan, soil pits, well and system sheet, permit sheet, last year's pump log and the meeting notes.
>
> Thank you!
>
> Denise  
> denise@longfurrowcommons.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [block\_plan\_2026.xlsx](inputs/block_plan_2026.xlsx) · Excel workbook, 9 KB
- [dnr\_permit\_file\_sheet.pdf](inputs/dnr_permit_file_sheet.pdf) · PDF, 3 KB
- [growers\_meeting\_notes\_2026-01-22.docx](inputs/growers_meeting_notes_2026-01-22.docx) · Word document, 37 KB
- [pump\_log\_2025.xlsx](inputs/pump_log_2025.xlsx) · Excel workbook, 16 KB
- [soil\_pit\_summary\_2022.pdf](inputs/soil_pit_summary_2022.pdf) · PDF, 3 KB
- [weather\_daily\_ElkRiverSands\_2021-2025.csv](inputs/weather_daily_ElkRiverSands_2021-2025.csv) · CSV table, 43 KB
- [well\_and\_irrigation\_system.pdf](inputs/well_and_irrigation_system.pdf) · PDF, 58 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Becker\_2026\_Irrigation\_Checkbook.xlsx](output/Becker_2026_Irrigation_Checkbook.xlsx) · Excel workbook, 812 KB
- [Becker\_2026\_Irrigation\_Water\_Plan.docx](output/Becker_2026_Irrigation_Water_Plan.docx) · Word document, 133 KB

Becker\_2026\_Irrigation\_Water\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Becker_2026_Irrigation_Water_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Becker_2026_Irrigation_Water_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The 2026 water plan (Word, 10 pages) and the checkbook (Excel) are done. A normal year fits the permit. Another 2023 does not, unless we start cutting in July.
>
> | | Million gallons | Share of permit |
> |---|---|---|
> | Normal year | 6.90 | 88% |
> | Another 2023, no cuts | 8.33 | 107% |
> | Another 2023, with the cuts | 7.60 | 97% |
> | Pumped in 2025 | 7.30 | 94% |
> | This plan in 2025 weather | 6.00 | 77% |
>
> **For Dana:** this plan would have pumped 1.3 million gallons less than we did in 2025, or 18%. The crops have moved since then, but that explains only about 0.2 million of it. The savings depend on growers actually taking hours off for rain.
>
> **If it turns dry:** Curtis acts if the meter is above 154,800 on July 15 or 172,900 on August 1.
> - **First cuts:** corn and potatoes, then carrots and beets, flowers and peppers. In a 2023, the school contract crops are not cut.
> - **False alarm:** in 2021 weather, the July 15 cut would have started and turned out not to be needed.
> - **Limit:** a year about 5% hotter than 2023 would still go over, so there is a hard stop at 192,000.
>
> **Two calendars:** Table 1 is the normal-year calendar you asked for, with rain already counted. Growers should set timers from Table 2, which assumes no rain, and then take hours off for rain. Please point this out on the 26th. Setting timers from Table 1 and then taking off rain would count the rain twice.
>
> **Please check before the 26th:**
> 1. **Does "no watering while people are picking" mean only the block being picked?** I assumed so. The July 20 board runs the M2 and S1 sprinklers while N1 and N2 are picked on Tuesday and Friday mornings. If you meant the whole farm, the board has to be redone.
> 2. **Does the meter still read 114,844?** That is the last 2025 log entry, and every action number depends on it. Curtis should enter the start-up reading on the Settings sheet. The workbook's Meter track sheet then adjusts itself, but the printed numbers need the difference added.
> 3. **Are you comfortable aiming for 7.6 million in a dry year, not 7.8?** I left that cushion because the meter is only good to within 2%.
>
> I did not estimate yield loss from the cuts. The "Prepared by" line on the last page is blank for you to fill in.
>
> Files are in output/:
> - Becker_2026_Irrigation_Water_Plan.docx
> - Becker_2026_Irrigation_Checkbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 4 | 1 |
| Without it | 35 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The timetable, gallons, rain rule and dry-year cuts are sound and answer the request. One workbook sheet fails under the severest cut, and two statements growers will rely on are wrong or incomplete. All are quick fixes.
  - Repair the workbook's Monday sheet so entering the most severe cut, Step 4, gives watering hours instead of errors, then test it. (5 minutes)
  - Correct the claim that the cuts hold with half of 2023's rain: the pump would stop in late September. Say these worse years also cut the school-contract crops. (8 minutes)
  - Add to the picking note that sprinklers run beside Joyce's block while she picks Monday and Friday, so the growers can accept or reject that. (5 minutes)
- **35 minutes** (counts). The season plan, pump schedule, rain rule and 2023 cuts are sound and fit the permit. But the weekly sheet fails at the severest cut, and two statements going to growers and the state file are wrong.
  - Repair the Monday sheet lookup so entering the most severe cut, Step 4, gives hours instead of errors, then test all four steps. (10 minutes)
  - Correct the claim that the cuts hold in years worse than 2023: half the rain hits the pump-off number in late September, and both cases need cuts to school crops. (15 minutes)
  - Correct the reason given for cutting potatoes from July 15: the farm's own crop table keeps them at peak water need until August 2, so state that risk openly. (10 minutes)
- **40 minutes**. The schedule, pump board, rain rule and permit totals are sound and usable. But the emergency cut setting breaks the weekly sheet, and a few statements growers and the state would rely on are wrong or incomplete.
  - Repair the weekly watering sheet in the workbook so it gives hours, not errors, when the most severe cut (Step 4) is entered, then test every step. (10 minutes)
  - Correct the claim that the cuts hold in years worse than 2023: say Step 4 cuts contract crops, half rain still triggers the pump shut-off, and "hotter" means crop water demand. (15 minutes)
  - Correct the reason for cutting potatoes from July 15: the farm's own table keeps them at peak water need until August 2, so state that risk openly. (10 minutes)
  - Add to the picking note that cucumbers are picked Monday, Wednesday and Friday while other blocks, including neighbouring sprinklers, are running, so growers can object. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's Monday sheet breaks when the most severe cut, Step 4, is entered. Fall broccoli and flower hours, farm gallons and pump hours all show errors, because the lookup range stops at row 60 and needs to reach row 66. *(does not work)*
2. The plan says the cuts "hold" if 2023 returns with half the rain. That case ends at about 192,630 on the meter, past the plan's own 192,000 pump-off number, so the pump would stop in late September. *(reasoning or advice)*
3. The plan says the cuts cover a year 3% "hotter" or with half the rain, but not that both need Step 4, which cuts the school-contract tomatoes and cucumbers. "3% hotter" really means 3% more crop water demand, not temperature. *(missing)*
4. The plan justifies cutting potato water from July 15 by saying tubers set and size only until then. The farm's own crop table keeps potatoes at peak water need until August 2, so the cut falls inside that stage. *(reasoning or advice)*
5. The note on watering near pickers mentions only Tuesday and Friday, blocks N1 and N2. It omits M1, picked Monday, Wednesday and Friday mornings while other blocks are watered, including sprinklers in the block beside it on Monday and Friday. *(missing)*

Slips that would do no harm:

1. The plan says a hot mid-July week needs about 98 of the 103 available pump hours. Counting the water needed to plant the fall broccoli that week, it is about 101.5, leaving almost no slack. *(fact or figure)*
2. The note under the timer table says those rounded-up hours would use about 11.2 million gallons with no rain taken off. The printed hours add up to about 11.4 million. Both are far over the permit. *(fact or figure)*

The verdict: The season gallons, pump schedule, rain rule and 2025 comparison are right, and the cuts keep a repeat of 2023 under the permit. But the weekly sheet fails at the deepest cut, and the plan overstates how well it handles a worse drought.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The daily water calculation is right, and it feeds a usable pump schedule, a simple rain rule and dated meter triggers. | The season gallons reproduce exactly from the weather data, and they feed a usable pump board, rain rule and dated meter triggers. | Turns a correct five-season water calculation into timer hours, a workable pump board, a simple rain rule and dated meter triggers that growers can act on. |
| What holds it back | The dry-year section cuts potatoes while they still need peak water, overstates how the cuts hold in worse years, and Step 4 breaks the Monday sheet. | The Monday sheet shows errors at Step 4, and the claim that cuts hold in years worse than 2023 is too confident. | The harshest dry-year cut breaks the weekly sheet, and the plan overstates how well its cuts hold in a year worse than 2023. |
| Why this grade | I reran the season totals independently and they matched. Every item requested is there in a form growers can use. The confirmed mistakes sit mostly in rare, worse-than-2023 cases and are quick to fix. | Everything requested is here, the core numbers check out independently, and growers could act on it. The mistakes sit mostly in rare, extreme cases and are quick to fix. Few professionals would deliver this much, this clearly. | Everything asked for is here, and my own rerun of the water calculation closely matched its season totals. The pump schedule fits the limits. The faults sit mostly in extreme cases and are quick to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The calendar, pump board, rain rule and 2023 cuts are sound and usable. But the weekly sheet breaks at the most severe cut, and growers with school contracts are not told how easily their crops could be cut.
  - Extend the lookup range on the workbook's Monday sheet so step 4 gives hours instead of errors, then test every cut step. (10 minutes)
  - State in the plan that a year slightly hotter or drier than 2023 also cuts the school cucumbers and tomatoes, and that a hot September could still trigger the shutoff. (15 minutes)
- **55 minutes** (counts). The calendar, pump board, rain rule and gallon totals are sound and usable. But the weekly sheet breaks at the deepest cut, and growers would agree to dry-year cuts without being told who really gets hurt.
  - Extend the lookup range on the workbook's Monday sheet so cut step 4 gives hours instead of errors, then test all four steps. (10 minutes)
  - Tell growers plainly that the first cut hits corn and potatoes while they still need peak water, and why they were chosen; correct the stage wording. (20 minutes)
  - State that a year slightly worse than 2023 also cuts the school-contract cucumbers and tomatoes, and that a thirsty September can reach the pump shutoff without earlier warning. (25 minutes)
- **55 minutes**. The calendar, pump board, rain rule and permit figures are sound and usable. But the weekly sheet breaks at the deepest cut, and growers are not told some drought risks they need to know before agreeing.
  - Fix the Monday sheet lookup so entering cut step 4 gives hours for every block instead of errors, then test all four steps. (10 minutes)
  - Warn that a season like 2022 but slightly hotter could trigger no cuts yet reach the pump shutoff, and say what Curtis should do in September. (25 minutes)
  - Say plainly that the plan survives a year worse than 2023 only by cutting the school-contract cucumbers and tomatoes. (10 minutes)
  - Tell growers that the first cuts reach corn and potatoes while the block plan still shows peak water need, and correct the note claiming otherwise. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's Monday sheet fails when cut step 4 is entered. Hours for the fall broccoli and flowers, and the farm totals, show #REF! errors because the lookup range stops six rows short. Curtis would have no numbers to text in the worst drought. *(does not work)*
2. The plan says dry-year cuts follow the block plan's crop stages. But Step 1 cuts corn and potatoes from July 15, when both are still at peak water need (to July 25 and August 2). Growers agreed to cut crops past their sensitive stage first, and are not warned. *(reasoning or advice)*
3. The plan says the cuts 'hold' if 2023 returns 3% hotter or with half the rain. It omits that both cases need Step 4, which cuts the school-contract cucumbers and tomatoes. Even 1% more crop water demand triggers that step. *(missing)*
4. The meter action numbers assume 2023's light September demand. A 2022-type season with 3% more water demand triggers no cuts, yet needs 7.84 million gallons and hits the pump shutoff, putting the fall broccoli at risk. The plan does not warn of this. *(reasoning or advice)*

Slips that would do no harm:

1. The note under Table 2 says the farm would use about 11.2 million gallons if no hours came off for rain. The printed hours add up to about 11.4 million. Either way it is far over the permit. *(fact or figure)*

The verdict: The water budget, pump schedule, rain rule and 2025 comparison are sound and easy to use. The drought section is weaker: it cuts corn and potatoes at peak need, understates the risk to contract crops, and the weekly sheet breaks at the deepest cut.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The five-season water calculation is exactly right and becomes timer hours, a workable pump board and a simple rain rule growers can use. | It turns a five-season daily water calculation into plain timer hours, a workable pump schedule, a rain rule and dated meter triggers. | Growers get usable weekly timer hours, a simple rain rule and a one-page July 20 pump board that fits pump, hours, wind and picking. |
| What holds it back | The dry-year cuts hit corn and potatoes at peak need without saying so, and the plan overstates how well they hold in worse years. | The drought section oversells itself: corn and potatoes are cut while still at peak need, and the workbook breaks at cut step 4. | The drought plan is shakier than it claims: early corn and potato cuts, understated Step 4 risk, and a Monday sheet that breaks at Step 4. |
| Why this grade | Everything requested is there, and my own rerun matched its season totals. The dry-year section needs clearer warnings and one spreadsheet fix, but the plan works for a 2023 repeat and beats what most professionals would deliver. | Everything asked for is there, usable by growers and traceable in the workbook. The drought-cut flaws need fixing, but they bite mainly in extreme years, and most professionals would deliver a thinner, less tested plan. | Everything requested is there, traceable and easy for growers to use, and the main totals stand. The worst-drought part needs a workbook fix and franker warnings, but those are corrections, not a redo. |

<details>
<summary>1 report that did not hold when checked</summary>

- The board tells the operator to 'open the next zones, then close the last ones', and also says 'never over 230 gpm'. Following the first instruction breaks the second at each changeover. It should say the overlap is momentary, or tell the operator to switch zones together.
  - Dropped: Opening the next valve before closing the last is normal practice. The overlap is momentary, and every scheduled run on the board stays within 230 gpm.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the daily checkbook from the raw weather, soil pits and block plan for all 5 seasons and 9 crop lines: every block and season total matches (normal 6,901,860; 2023 8,328,431; 2025 5,998,216 gal)
- Recalculated Tables 1 and 2 for all 22 weeks: Table 1 is within quarter-hour rounding and Table 2 matches exactly
- Checked the July 20 board against pump limit, 5am-9pm, Sunday noon, sprinkler noon, 4 h / 3.5 h run limits and block-by-block picking times: all pass, 90.5 pump hours, and it prints legibly on one page
- Checked the rain rule (0.10 in = 1 h drip, 1/2 h sprinkler) and the July monthly limits, plus spot checks in May and June: correct
- Re-ran the dry-year steps on all 5 seasons and all the what-if cases: gallons match, but the what-ifs reach Step 4, which the plan does not say
- Recomputed the 2025 pump log: monthly totals, 7,302,100 season, and 14 runs / 430,900 gal after soaking rain all match
- Compared the cut dates with the crop stage lengths in the block plan: Step 1 starts inside the mid stage for corn and potatoes
- Entered 2023 weather and run hours plus meter readings into the workbook and recalculated: Monday sheet and Meter track respond correctly
- Summed the printed Table 2 hours: 11.45 million gal, not the 11.2 million stated

Inspector 2:

- Rebuilt the daily checkbook in Python from the block plan, soil pits and weather file: all 45 block-season totals match. Normal 6,901,860 gal, 2023 8,328,431 gal, 2025 weather 5,998,216 gal.
- Recomputed the meter track on every reading date for normal and 2023: matches Table 4 and the dial table.
- Re-ran the dry-year steps on five seasons, plus 3% and 5% more ET and half rain: 2023 figures match (7,596,043; 7,565,032; 7,813,315; 7,778,793).
- Checked the July 20 board run by run for gpm, run length, noon sprinkler finish, Sunday noon, picking times and hours per zone: all fit, 90.5 pump hours.
- Checked the rain rule rates, the monthly limits and both worked examples: correct.
- Checked 2025 pumping from the meter log, by month and season, and the 14 runs (430,900 gal) after soaking rain: correct.
- Recalculated the workbook in LibreOffice with the Monday sheet at cut steps 0 to 4: steps 0 to 3 work, step 4 returns #REF!.
- Entered 2023 weather and run hours through July 26 on the 2026 entries sheet: the Monday sheet returns sensible hours at step 0.
- Ran the action numbers against 2022 weather with 3% and 5% more ET: the season goes over the permit with no step, or only Step 1, triggered.
- Compared the cut dates in Table 5 with the crop stages in the block plan: the corn and potato cuts begin inside the mid stage.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Season pumping with the standing checkbook settings, watering-in included: 2021 7.36, 2022 7.40, 2023 8.33, 2024 5.43, 2025 6.00 million gallons (MG). Normal year (five-season average) is about 6.90 MG, 0.90 MG under the 7.8 MG permit. Small differences from rounding or day-count conventions are fine.
   - The work **agrees**
2. Normal-year gallons by block (MG): N1 0.87, N2 0.79, M1 0.85, M2 0.92, S1 0.76, S2 spring 0.40, S2 fall 0.45, E1 0.48, E2 1.39. By month: Apr 0.09, May 0.56, Jun 1.59, Jul 2.63, Aug 1.50, Sep 0.52.
   - The work **agrees**
3. Dry year (2023) needs about 8.33 MG, about 0.53 MG (7%) over the permit, so cuts are required. Uncut 2023 running totals: 2.76 MG on Jun 30, 4.72 on Jul 14, 6.44 on Jul 31, 7.20 on Aug 14. The trigger must come by about mid-July, because most savings come from late July and early August.
   - The work **agrees**
4. One workable cut list, rerun on 2023: last water on E2 potatoes Jul 27 (saves 0.18), M2 sweet corn Jul 24 (0.20), S1 carrots and beets Aug 5 (0.11), N1 peppers Aug 31 (0.11), E1 flowers Sep 8 (0.04). Total about 0.65 MG, giving about 7.68 MG. Other lists are fine if they spare contract crops N2, M1 and fall S2 until last, abandon no block, and are shown to land under 7.8 MG.
   - The work **agrees**
5. Application rates (gpm x 60 / (27,154 x zone acres)): drip about 0.107-0.108 in/hr, sprinklers about 0.285 in/hr. Full-root-depth allowable depletion, net inches: N1 and E2 0.57, N2 0.80, M1 0.74, M2 1.35, S1 and S2 1.10, E1 0.79.
   - The work **agrees**
6. Week of July 20 at average July ET (0.188 in/day) with no rain, hours per zone for the week: N1 10.8, N2 11.8, M1 11.6, M2 6.8, S1 6.1, S2 fall 6.8, E1 12.9, E2 15.0, about 0.94 MG in all. A valid board exists: total flow within 230 gpm, 5 am-9 pm, Sunday off by noon, sprinklers off by noon, drip runs at most 4 h and sprinkler runs at most 3.5 h a zone, no water on M1 Mon/Wed/Fri or N1/N2 Tue/Fri between 6 and 11 am.
   - The work **agrees**
7. Rain rule: each inch of useful rain replaces about 10.3 hours a zone on drip and 4.7 hours on sprinklers (1 / efficiency / rate), so about 1 hour per 0.1 in on drip and half an hour on sprinklers. Ignore rain under 0.10 in, and cap the credit at the block's deficit, at most its allowable depletion.
   - The work **agrees**
8. 2025 metered use is 7.30 MG (meter 41,823 to 114,844, in hundreds of gallons). This plan in 2025 weather uses about 6.00 MG, about 1.30 MG or 18% less. Over 24.8 acres in both years that is 10.8 against 8.9 inches. The crop mix by block differs between years, which should be noted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
