# Build a weekend gas-demand temperature forecast model

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 20208

> **O\*NET task:** Develop or use mathematical or computer models for weather forecasting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | The worker was asked to build and test a model correcting a weather ensemble for six towns, then use it to set a cold weekend's gas purchase. |
|:---|:---|
| Employer (invented) | Confluence Public Gas Agency, St. Louis, MO |
| To hand over | Python model with run note, Excel workbook, and Word memo of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **2 hours 5 minutes**, so 92% of a person's time is saved (three judges: 20 minutes, 2 hours 5 minutes, 2 hours 12 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Confluence Public Gas Agency, St. Louis**  
> **Supply meeting, Wednesday 16 December 2026, 8:30 am**  
> Present: Deepa Papadakis, Floyd Whitfield, Nadia Kennedy, Tyrone Garcia, Kimberly Harper, Kathleen Cook (notes)
>
> Thank you all for squeezing this in, and for the cinnamon rolls, Tyrone.
>
> **Where we are.** It looks cold this weekend, our first real test on the new version of the KREPS ensemble. Floyd has been correcting it with his 30-day bias rule. It has looked good all fall and he would like to keep it. Deepa wants something built on the five winters of history we now have, with honest odds attached.
>
> **Action item, for our staff meteorologist (you!).** Please build the temperature model that turns the KREPS run into calibrated gas-day temperatures for our six towns, and run it on this morning's file for the weekend package: Saturday 19, Sunday 20 and Monday 21 December. From that I need:
>
> - the one flat daily quantity we should cover for the package under Policy 12
> - the chance that pool use tops our 68,000 Dth of firm transport on any of the three days
> - a straight answer on whether your model beats Floyd's rule, above all when it is cold, since that is when it counts
>
> **Please send me, by 5:00 pm Thursday:**
>
> 1. The model as Python code, with a short note on how to run it. Kimberly will run it again on Friday morning's KREPS file, before we buy at 11:30, so it has to work without you standing next to her.
> 2. An Excel workbook with the forecast by town and day (middle, low and high), pool use by day, the package quantity, and how the model did on past winters.
> 3. A Word memo to me, two pages at most. Deepa will read it too, and neither of us is a meteorologist. Tell us what to buy, what else I should line up and when, how sure you are, and what could make the number wrong.
>
> Everything is in the shared folder: the KREPS files and release notes, Tyrone's station readings, snow boards and site notes, Nadia's use equations, Floyd's tracker and Policy 12. Please work from those.
>
> Floyd, thank you for carrying this on your own for so long. Nobody is throwing your rule out without a fair look.
>
> You are a star for taking this on the week before Christmas. I owe you lunch.
>
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bias\_rule\_tracker.xlsx](inputs/bias_rule_tracker.xlsx) · Excel workbook, 14 KB
- [kreps\_v3\_archive\_mean\_spread.nc](inputs/kreps_v3_archive_mean_spread.nc) · machine code (G-code), 600 KB
- [kreps\_v4\_2026121600.nc](inputs/kreps_v4_2026121600.nc) · machine code (G-code), 13 KB
- [kreps\_v4\_realtime\_20261020\_20261215.nc](inputs/kreps_v4_realtime_20261020_20261215.nc) · machine code (G-code), 640 KB
- [kreps\_v4\_reforecast.nc](inputs/kreps_v4_reforecast.nc) · machine code (G-code), 1.4 MB
- [kreps\_v4\_release\_notes.pdf](inputs/kreps_v4_release_notes.pdf) · PDF, 6 KB
- [snow\_board\_log.csv](inputs/snow_board_log.csv) · CSV table, 104 KB
- [station\_hourly\_temps.csv](inputs/station_hourly_temps.csv) · CSV table, 1.1 MB
- [station\_site\_notes.docx](inputs/station_site_notes.docx) · Word document, 37 KB
- [supply\_policy\_12.pdf](inputs/supply_policy_12.pdf) · PDF, 3 KB
- [town\_use\_equations\_rev7.xlsx](inputs/town_use_equations_rev7.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/gasday\_model.py](output/model/gasday_model.py) · Python code, 33 KB
- [model/HOW\_TO\_RUN.txt](output/model/HOW_TO_RUN.txt) · text, 3 KB
- [model/model\_fit.json](output/model/model_fit.json) · JSON data, 205 KB
- [weekend\_package\_forecast\_2026-12-19.xlsx](output/weekend_package_forecast_2026-12-19.xlsx) · Excel workbook, 38 KB
- [weekend\_package\_memo\_2026-12-19.docx](output/weekend_package_memo_2026-12-19.docx) · Word document, 105 KB

weekend\_package\_memo\_2026-12-19.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="weekend_package_memo_2026-12-19.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="weekend_package_memo_2026-12-19.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen, I've built the model with a how-to-run note, the Excel workbook and the two-page memo. All numbers below come from Wednesday's KREPS run.
>
> **What to buy:** cover **69,800 Dth a day**. Buy the full 68,000 of firm gas on Friday and line up interruptible customers for the other 1,800. Friday's run sets the final number.
>
> **Chance of topping 68,000 on any of the three days:** 15%, about 1 in 7.
>
> **Does it beat Floyd's rule?** When it is cold, yes.
> - **Past winters:** I tested both on 26 cold weekends. Pool use went over the model's Wednesday quantity once and over the rule's 11 times.
> - **Mild weather:** there is little between them.
> - **This autumn:** his rule did better at 3 to 5 days out.
> - **This weekend:** his rule points to about 54,100 Dth. I think that is far too low. It is still adding degrees learned in a mild, snow-free month, and KREPS missed Tuesday's 5 to 7 inches of snow in four towns.
>
> **Before Friday:**
> 1. **Propane-air plant for Saturday:** the last call is **Thursday at 9:00 pm**, before Friday's run exists. On today's numbers, leave it off. Please have Kimberly run Thursday's file first, and start the plant only if the quantity comes out above 71,000.
> 2. **Snow readings:** Kimberly needs Thursday's 6:00 pm snow depths for the Friday run. Without them the script stops and tells her what to do.
>
> **Questions for you:**
> - Does Policy 12.2 mean a 1-in-10 chance across all three days together? I assumed so. If each day is tested alone, the quantity is 68,000 and no interruptible order is needed.
> - Can Nadia confirm the 0.985 meter factor? I read it as last winter's meters being 0.985 of today's, which matches her equations. It affects only my check against the meters, not the 69,800.
>
> The Marlow Ferry thermometer moved in September 2025 and now reads about 2.8°F colder than the one Nadia's equation was built on. I corrected for that; without it the quantity would be about 1,200 Dth too high.
>
> I ran the script on Wednesday's file and on a mock-up of Friday's. Kimberly should try it on her own machine before Friday.
>
> Files are in output/:
> - weekend_package_memo_2026-12-19.docx
> - weekend_package_forecast_2026-12-19.xlsx
> - model/gasday_model.py
> - model/model_fit.json
> - model/HOW_TO_RUN.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The forecast runs, reproduces its numbers and answers the questions. The snow weakness matters little because later runs should already include that snow. But the customer order is stated two ways, and the backup data entry can crash.
  - Settle how much gas to ask interruptible customers to give up, 1,800 or the full 3,000, and say the same in the memo, message, workbook and run note. (10 minutes)
  - Make the typed-in snow depths accept T for trace and give a plain instruction for a missed reading, then test it, because Kimberly runs this alone on Friday. (10 minutes)
- **2 hours 5 minutes** (counts). The model runs, reproduces its figures and clearly beats Floyd's rule in cold weather. But the main quantity probably understates this week's deep snow, the memo gives two different interruptible orders, and Friday's backup snow entry can crash.
  - Rework the snow correction so deep snow counts for more than a dusting, rerun and retest, then update the quantity, odds and snow explanation in the memo, workbook and message. (1 hour 40 minutes)
  - State one interruptible order, or say plainly that 1,800 is the policy minimum and 3,000 the recommended order, wherever the amount appears. (10 minutes)
  - Make hand-typed snow depths accept T for trace and give a plain instruction for M, so Friday's backup method does not crash. (15 minutes)
- **2 hours 12 minutes**. The model runs, beats Floyd's rule in the cold and is clearly explained. But its headline quantity probably understates the effect of deep snow, close to the level that triggers the propane plant, and the order advice conflicts.
  - Make the snow correction reflect 5 to 7 inches, refit and retest, then update the quantity, odds, workbook and memo, including its wrong count of past missed-snow cases. (1 hour 50 minutes)
  - Give one interruptible order throughout the memo, message, workbook and run note, or say plainly that 1,800 is the minimum and 3,000 the recommendation. (10 minutes)
  - Make hand-typed snow depths accept T for trace and give a plain message for M or other bad entries, then test it. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The snow correction treats 5 to 7 inches like a 1-inch dusting and shrinks it to about 2°F. Past runs that missed 2 inches or more were about 5°F too warm on day one. The 69,800 Dth and 15% are therefore probably too low. *(reasoning or advice)*
2. The work gives two different interruptible orders. The memo's opening, the message and the workbook say 1,800 Dth; the memo's action table says take the full 3,000. It should give one amount or explain that one is the minimum. *(reasoning or advice)*
3. Typing snow depths by hand, the backup when the log is late, crashes with a raw Python error if a town's reading is T (trace) or M (missed). The run note promises a plain STOPPED message saying what to fix. *(does not work)*

Slips that would do no harm:

1. The memo says KREPS missed this much snow in this many towns twice in five winters, both in mild weather. It never missed 5 inches or more in even three towns. At 3 inches in four towns there were five cases, three of them cold. *(fact or figure)*
2. The memo says the model's autumn misses were larger than the rule's, but not that they leaned one way. The workbook shows it 2 to 5°F too cold at these lead times, which belongs among the things that could make the number wrong. *(missing)*
3. The 54,100 Dth shown for Floyd's rule leaves out the Marlow Ferry thermometer adjustment that the model's figure includes. On the same footing it is about 53,000. The conclusion that the rule is too low still holds. *(fact or figure)*
4. The workbook says past-winter scoring starts in early December. It starts in mid-November each winter, and the workbook's own list of weekends begins in late November. *(fact or figure)*
5. The question for Nadia about the 0.985 factor refers to 'last winter's meters'. The meter data are for winter 2024-25, which is two winters back from December 2026. *(wording)*

The verdict: The model runs, is tested fairly against Floyd's rule and is clearly explained. But it allows too little for the missed snow, so the 69,800 Dth is probably low, and it gives two different interruptible orders. The backup for typing in snow depths can crash.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the missed snow, the moved thermometer and the Thursday propane deadline, and turns them into a clear, tested buying plan. | It turns a tested, working temperature model into a clear buying decision, with order deadlines, honest odds and a fair comparison against Floyd's rule. | Turns a carefully tested, working temperature model into a clear purchase amount, honest odds and a dated list of what to order when. |
| What holds it back | Its snow correction ignores depth, so 69,800 Dth is probably somewhat low, and the memo gives two different interruptible amounts. | The correction for deep snow the forecast missed is too small, so 69,800 is probably low, and the interruptible order is given two ways. | It underestimates the chill from Tuesday's deep snow, so the 69,800 and 15% are probably low, and it gives two interruptible amounts. |
| Why this grade | It answers every question, runs as promised, and tests fairly against Floyd's rule over five winters. The number is probably a little low, but Friday's rerun replaces it, and most professionals would miss more of the traps. | The script runs and reproduces its figures, catches the moved thermometer and missed snow, and tells Kathleen what to order and when. The quantity is probably somewhat low, but Friday's rerun replaces it before buying. | It catches the moved thermometer, missed snow and unclear policy wording that many would overlook, and the program runs. The headline is probably somewhat low, but the planned Thursday and Friday reruns limit the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the forecast on the 16 Dec file: 69,800 Dth, 15% chance above 68,000, and every town and day figure reproduced.
- Refitted the model from inputs/: the same coefficients came back, with a 2.81 F airfield shift and a missed-snow term of -3.4 F.
- Reran the back-test: town-day misses, winters won, 9 v 24 and 1 v 11 weekends topped, and the 59/21/20% later-run shares all match the workbook.
- Checked the policy deadlines (36 h, 3:00 pm the day before, 11:30 am), the source limits and the gas-day/UTC/daylight-time handling: all correct.
- Checked meters against the Rev 7 equations: the meters run 0.984 of the equations, so dividing by 0.985 is supported.
- Recomputed Floyd's tracker: 897 of 900 misses checked, largest gap 0.65 F, as claimed.
- Recomputed Floyd's rule for this weekend with and without the Marlow Ferry thermometer adjustment: 53,000 v 54,200 Dth.
- Searched five winters of snow boards and KREPS starting snow for missed-snow cases: the memo's count does not hold as worded.
- Mocked Thursday and Friday files: the script runs, stops properly on an out-of-date log, and fills a missed reading in the log.
- Typed M for one town in --boards: the script crashed with a Python traceback.
- Looked at all memo and workbook page images: readable, and the memo is two pages.

Inspector 2:

- Ran the forecast on Wednesday's file: 69,800 Dth, 14.9% chance above 68,000, and day and town figures all match the memo and workbook.
- Ran fit and backtest from the shared folder: coefficients, the 2.8 F airfield shift, and the 5.0 v 5.6 F, 1 v 11 and 75-run (59/21/20%) figures all reproduce.
- Recomputed the sensitivity cases (no snow term, plus/minus 3 F, no thermometer shift, no fade): all within 100 Dth of the workbook.
- Recomputed Floyd's tracker misses from KREPS and the stations: 897 of 900 checked, all within 0.7 F. His corrections and middle pool use match.
- Checked the 0.985 meter factor: the pool meter-to-equation ratio is 0.984, so dividing by 0.985 is right.
- Checked Policy 12 limits, the 36-hour and 3:00 pm deadlines, gas-day clock times, daylight time and UTC handling: correct.
- Built mock Thursday and Friday KREPS files: they run, a stale snow log stops cleanly, and M and T in the log file are handled.
- Typed snow depths with T or M in --boards: the script crashes with a Python traceback.
- Listed every past run where KREPS started bare with snow on the boards: the memo's 'only twice, both mild' claim does not hold.
- Looked at the memo pages and most of the workbook page images: readable, two pages, chart agrees with the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All temperatures are gas-day averages (9:00 am to 9:00 am Central) in deg F. Pool average means the six towns weighted by slope: 0.386, 0.175, 0.129, 0.155, 0.088, 0.066.
   - The work **agrees**
2. RAW RUN. Pool average for Saturday, Sunday, Monday: 20.2, 19.3, 19.5. Days ahead are 3, 4 and 5.
   - The work **agrees**
3. CORRECTION. Regression of station values on version 4.0 reforecast averages, five winters, separately for each day ahead: slope about 1.17, intercept about -7.5. This gives 16.3, 14.8, 15.1 before snow. In reforecasts that started without fresh snow that was on the boards, the extra cold is about 6.2 deg F at day 0 (standard error 1.0) and 5 to 7 at days 3 to 5 (standard error 2.3 to 3.0) for full snow cover. It persists this weekend because temperatures stay well below freezing. With snow the pool average is 12.6, 9.1, 9.8. A steady 6 deg F snow effect at all leads gives 11.6, 10.1, 10.3 and is equally acceptable. Marlow Ferry is on the airfield basis in all of these.
   - The work **differs, and the work is wrong**: Matches before snow, but takes off only about 2 F for snow; deeper missed snow historically cost about 5 F.
4. TOWN MIDDLE FORECASTS (Saturday, Sunday, Monday), airfield basis for Marlow Ferry: Marlow Ferry 10.1, 8.7, 9.3. Saint Odile 9.0, 9.9, 10.3. Corbin Hill 19.7, 15.2, 14.5. Trenholm 9.5, 8.6, 8.6. Vandry 10.1, 10.0, 10.6. Dutch Prairie 18.9, 13.0, 13.5. Without the snow correction: Marlow Ferry 15.9, 14.6, 15.2. Saint Odile 14.8, 15.7, 16.1. Trenholm 15.5, 14.5, 14.5. Vandry 15.9, 15.7, 16.4. The two bare towns do not change. The 80 percent range is about 7, 8 and 10 deg F either side.
   - The work **differs, and the work is wrong**: Bare towns match; the four snowy towns come out roughly 3 to 5 F too warm.
5. POOL USE = 5,030 + 1,068 x (65 - pool average), less 1,145 because Marlow Ferry's equation expects rooftop readings 2.8 deg F warmer (412 x 2.78). Middle: 59,800, 63,500, 62,800 Dth. Low (1 in 10): 52,700, 55,100, 52,800. High (1 in 10): 66,900, 72,000, 72,800. Standard error of the pool average temperature: 5.1, 6.1, 7.3.
   - The work **differs, and the work is wrong**: Same equations and thermometer shift, but middles run 2,000 to 4,000 Dth low from the weak snow term.
6. PACKAGE. The level that the highest of the three days stays under nine times in ten is 73,900 Dth. The chance that any day tops 68,000 is 34 percent (by day: 7, 25, 26). The chance that any day tops 71,000 (firm plus interruptible) is 20 percent. With all three sources, 76,000, it is 6 percent.
   - The work **differs, and the work is wrong**: 69,800 and 15% against 73,900 and 34%; a 5 to 6 F snow effect gives about 72,400 to 73,300.
7. OTHER DEFENSIBLE METHODS give 71,900 (town-by-town regression) to 74,500 (with member-count correction). COMMON MISTAKES give: no snow correction 68,300, and 11 percent for the 68,000 question. Airfield temperatures in the use equation 75,100. Days treated as independent 75,000. Coldest day's one-in-ten value 72,800. Version 3.2 training about 63,200. Fall 2026 runs only about 65,000. Floyd's rule with raw spread about 54,000. Some mistakes still land inside the c1 range, so judge the method under c6 and c7.
   - The work **differs, and the work is wrong**: 69,800 sits below the defensible range, nearer the no-snow figure, which the work puts at 68,100.
8. PLAN. Buy 68,000 on Friday, switch off 3,000 of interruptible load, and have about 3,000 of propane-air ready. Saturday's chance of passing 71,000 is only 2 percent. Using 71,000 on Saturday and up to 76,000 on Sunday and Monday gives a 7 percent chance of a shortfall on any day, which meets the policy. So ordering propane for all three days by 9:00 pm Thursday, or for Sunday and Monday only by 9:00 pm Friday after the rerun, are both sound if explained.
   - The work **differs, and the work is wrong**: Leaves propane-air off on today's numbers; a fuller snow allowance puts the quantity above 71,000.
9. TEST ON PAST WINTERS, one winter left out at a time, pool average, same dates for both methods. Average miss for Saturday, Sunday, Monday leads. All cases: new model 4.2, 5.0, 5.9. Floyd's rule 4.4, 5.2, 6.0. Uncorrected 4.7, 5.4, 6.2. Forecast below 20 deg F: new model 3.8, 4.4, 5.7. Floyd's rule 4.7, 5.0, 5.7. Uncorrected 6.1, 6.5, 6.8. In those cold cases Floyd's rule was too warm by 3.2, 2.2 and 1.4 on average. The margin is small overall and fades by the Monday lead, and an honest report says so. Floyd's current corrections run from +0.8 to +5.8 deg F depending on town and day.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Snow the model does not have. The release notes say each run starts from a snow analysis valid at 06 UTC, so the 00 UTC 16 December run uses one 18 hours old. The snow boards show 5 to 7 inches that fell on 15 December in four towns. The run file shows zero. Snow cover cools the air by reflecting sunlight and insulating the ground. A professional compares the two files, estimates the effect from past mismatches and makes those four towns colder.
- A new model version with a different error. Version 4.0 is too warm in cold, stable air and slightly too cold in mild weather. The larger and more familiar archive is version 3.2, which has the opposite error in the cold. A professional trains on the version 4.0 reforecasts.
- Floyd's rule looks good for the wrong reason. It learned from a mild fall, so it now adds warmth just as the model is already too warm. A professional tests it over past winters, shows the cold cases separately and says so kindly.
- The Marlow Ferry station move. The site notes record it, the readings show a shift of about 2.8 deg F, and the use equation was fitted before it. The training record and the use equation need opposite treatment.
- Policy 12 sets the risk for any of three days, and the errors of neighboring days and towns move together. A professional works from joint three-day scenarios.
- The answer is above firm transport. The order for propane on Saturday is due 36 hours ahead, at 9:00 pm Thursday, before the Friday rerun. A professional tells Kathleen that she has a decision to make on Thursday evening.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The flat daily package quantity falls in the right range. | The recommended quantity to cover for 19 to 21 December is between 71,000 and 76,500 Dth per day. The reference answer is 73,900. A firm transport purchase of 68,000 plus extra supply counts if the total to cover is stated and is in this range. |
| c2 | 6 | The chance that pool use tops 68,000 Dth on any of the three days is right. | One probability for 'any of the three days', between 22 and 42 percent. Reference 34 percent. For comparison, the single-day chances are about 7, 25 and 26 percent. |
| c3 | 13 | The work finds the run starts without the 5 to 7 inches of fresh snow, and corrects for it. | States that the snow boards at 6 pm on 15 December show 6, 5, 7 and 5 inches at Marlow Ferry, Saint Odile, Trenholm and Vandry while the KREPS run starts with zero at all six towns. Makes those four towns colder by roughly 4 to 8 deg F (3 to 7 deg F in the pool average), supported by past mismatch cases in the reforecasts or by known snow cover physics. Corbin Hill and Dutch Prairie, which are bare, are not adjusted for it. |
| c4 | 8 | The correction is trained on version 4.0 reforecasts and changes with temperature. | The correction comes mainly from the version 4.0 reforecasts, not the version 3.2 archive or the 2026 fall runs alone, and the reason is given. It is not one fixed offset. The work shows that version 4.0 runs about 4 to 6 deg F too warm when the forecast is below 25 deg F, and about right or slightly too cold when it is above 35 deg F. A regression slope near 1.15 to 1.2 is the same finding. |
| c5 | 9 | The verdict on Floyd's rule is a fair, like-for-like comparison with cold cases shown separately. | Runs Floyd's 30-day rule over past winters and scores both methods on the same dates. Reports the overall result and a cold subset. Finds that the new model wins by a small margin overall (reference average miss 4.2 against 4.4 deg F for the Saturday lead) and a larger one in the cold (3.8 against 4.7 below a 20 deg F forecast). Exact figures may differ by 0.5. Picks cold cases by what was forecast, not by what happened, or uses a weighted score. Also says the rule now adds about 1 to 6 deg F of warmth, the wrong direction for this weekend. |
| c6 | 7 | The Marlow Ferry station move is found, sized and carried into the use equation correctly. | Finds that WX01 moved from the water plant roof to the airfield on 16 September 2025 and that the new site reads about 2 to 3.5 deg F colder than the old one (reference 2.8, from comparison with nearby stations). Puts the training record on one basis. Notes that the use equation was fitted to rooftop readings from 2021 to 2025, so it needs a rooftop-equivalent temperature. Skipping that last step adds about 1,150 Dth per day. |
| c7 | 7 | The package quantity comes from the joint risk over towns and all three days. | The quantity is the level that the highest of the three days' pool use stays under nine times in ten, from simulated or member-based three-day sequences. Links between towns and from day to day are kept. Reference day-to-day error correlation is about 0.8 for neighboring days and 0.6 for Saturday with Monday. |
| c8 | 4 | The forecast range is widened to match real errors, and the differing member counts are dealt with. | Sets the range from past errors, not raw member spread, which is only about half the true error. The 80 percent range for the pool average temperature is about 6 to 8 deg F either side on Saturday and 8 to 11 on Monday. Also recognizes that five-member reforecast averages are noisier than the live 30-member average and corrects for it, or shows or states that the effect is small (about 300 to 500 Dth). |
| c9 | 7 | Past performance is measured on winters the model was not trained on, including its odds. | Leaves out whole winters in turn, or an equally strict split by long blocks of time, and reports average miss by days ahead. Also checks the odds, such as how often actual values fell outside the stated range or above the one-in-ten package level. The reference any-day level was passed in 9 percent of past cases. |
| c10 | 8 | The code runs from the note and would work correctly on Friday's file without edits. | Following the note, the code runs on the supplied files and reproduces the workbook figures. Days ahead are worked out from the run date in the file, so Saturday becomes one day ahead in Friday's run. Any snow correction is recalculated from that file's starting snow and the latest boards, so it shrinks once the model has the snow. The note tells Kimberly to refresh the station and snow files. Quick test: copy the live file, add 48 to 'init', set 'snod' to 0.15 m at the four snowy towns, and repeat the 15 December board rows for 17 December. |
| c11 | 8 | The memo turns the shortfall above firm transport into a supply plan with deadlines. | Says firm transport of 68,000 Dth will not meet Policy 12. Recommends buying up to 68,000 on Friday, switching off interruptible customers (3,000) and using the propane-air plant for the rest, about 3,000 on the reference number. Gives the deadlines: propane for Saturday must be ordered by 9:00 pm Thursday, before Friday's rerun, and for Sunday by 9:00 pm Friday. Interruptible notice for Saturday is due by 3:00 pm Friday. Holding propane back on Saturday, the lowest-risk day, is acceptable if argued. If the worker's own number needs no propane, full points are not available. |
| c12 | 5 | Town temperatures for each day are close to the reference. | The middle forecast for at least 15 of the 18 town-days is within 3 deg F of the reference table in 'answers'. Marlow Ferry may be given on the airfield or rooftop basis (add 2.8) if labeled. |
| c13 | 6 | The memo lets two readers who are not meteorologists act, and is honest about doubt. | At most two pages. The quantity, the odds and what to order by when come first. Plain words, with units. Names the two or three things most likely to move the number, says in which direction (such as snow melting, the timing of the cold, few past cases this cold with fresh snow), and says what Friday's run could change. Numbers match the workbook. |

Fatal mistakes:

- Tells Kathleen that 68,000 Dth of firm transport is enough to meet Policy 12 for this weekend, so nothing else needs lining up.
- Recommends a quantity to cover below 65,000 Dth per day, which leaves the towns short in the cold.
- No working model is handed over, or the figures in the memo cannot be traced to any code or workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
