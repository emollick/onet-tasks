# Build and backtest a heating-oil tank forecast

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21667

> **O\*NET task:** Design, develop and modify software systems, using scientific analysis and mathematical models to predict and measure outcomes and consequences of design.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python module that learns how fast each customer's oil tank empties, then replay past deliveries to show stops saved and run-outs risked. |
|:---|:---|
| Employer (invented) | Harborton Fuel & Heating, Portland, OR |
| To hand over | Zip with Python module, unit tests, backtest script, two CSVs and a pull request description |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 24) |
| Left for a person after the AI | **30 minutes**, so 97.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 28 minutes, 30 minutes, 37 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 75 minutes; Muse Ember: 2 hours 20 minutes; GPT-6.2 Sol: 3 hours 50 minutes |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Morgan <cmorgan@harbortonfuel.com>  
> **To:** Andrew Valdez <avaldez@harbortonfuel.com>  
> **Date:** Tuesday, October 20, 2026, 8:47 AM  
> **Subject:** Fwd: half-full tanks again
>
> Hi Andrew,
>
> Lawrence's note is below. This is the tank forecast thing, DISP-412, and yes, it's finally yours! Rachel wrote up the design before she went on leave (attached, it's good), so please build from that.
>
> What I need is the PR: the new forecast module with its tests, the backtest, the two CSVs and the description. The file list is at the end of her note. Zip it up and send it to me, and I'll get it into the repo and merge once I've read it. I'm going to walk Lawrence through the description, so put the before and after right at the top where he'll see it.
>
> Oh, and the as-of date for the due list is Sunday the 18th, since that's where the export stops. The current module and the data files are all attached. W1 and W2 only for now.
>
> Thank you!! Coffee's on me.
>
> Carol
>
> Carol Morgan  
> Software Manager, Harborton Fuel & Heating, Portland, OR
>
> ---------- Forwarded message ----------  
> **From:** Lawrence Burton <lburton@harbortonfuel.com>  
> **To:** Carol Morgan <cmorgan@harbortonfuel.com>  
> **Date:** Monday, October 19, 2026, 4:22 PM  
> **Subject:** half-full tanks again
>
> Carol, the board is sending us to tanks that don't need us. Omar put 151 gallons in a 250 last Tuesday and says that's every day. It gets cold in about three weeks and I'm short a driver, so I need those stops back. But I can't have people running out in January to get them. If the new forecast does it, show me how many stops it saves and how many run-outs it costs me, and I'll switch over.
>
> Lawrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DISP-412\_design\_note.docx](inputs/DISP-412_design_note.docx) · Word document, 39 KB
- [current\_forecast.py](inputs/current_forecast.py) · Python code, 4 KB
- [fills.csv](inputs/fills.csv) · CSV table, 194 KB
- [hdd\_normals.csv](inputs/hdd_normals.csv) · CSV table, 4 KB
- [tanks.csv](inputs/tanks.csv) · CSV table, 17 KB
- [weather\_yard.csv](inputs/weather_yard.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DISP-412.zip](output/DISP-412.zip) · ZIP archive, 32 KB
- [DISP-412/backtest.py](output/DISP-412/backtest.py) · Python code, 16 KB
- [DISP-412/backtest\_fills.csv](output/DISP-412/backtest_fills.csv) · CSV table, 48 KB
- [DISP-412/due\_list.csv](output/DISP-412/due_list.csv) · CSV table, 15 KB
- [DISP-412/PR.md](output/DISP-412/PR.md) · text, 5 KB
- [DISP-412/tank\_forecast.py](output/DISP-412/tank_forecast.py) · Python code, 7 KB
- [DISP-412/test\_tank\_forecast.py](output/DISP-412/test_tank_forecast.py) · Python code, 10 KB

Covering note. The graders had it too.

> Carol, the PR is ready: `DISP-412.zip` has the six files on Rachel's list. The before and after for Lawrence is at the top of `PR.md`.
>
> | 2025-26 replay | Current | New |
> |---|---:|---:|
> | Stops | 1,053 | 817 (22% fewer) |
> | Run-outs | 1 | 2 |
> | Forecast error | 16.6% | 7.4% |
>
> These are modeled results on the same 1,040 fills. The new forecast meets Rachel's targets of 10% error and 5 run-outs per 1,000 fills. I set it up on the two earlier seasons only, as her note asks.
>
> **One decision for Lawrence: how low should tanks go before we deliver?** I set it at 26% left, down from 40% today. That works if trucks run about as close to the due day as they did last season. If being a driver short means every truck runs 5 days late, run-outs go to 9. Delivering at 30% saves 190 stops instead of 236, and has only 2 run-outs even when trucks are that late. It is one number to change.
>
> **These tanks shouldn't wait for the merge:**
> - **T2050:** it is due now by the new forecast, but the board says November 3.
> - **T1232:** it has run dry seven times since 2022. The board has it on December 1, and the new forecast expects it to be empty around November 27.
> - **Nine others:** these also come due sooner than the board says. In `due_list.csv`, they are the rows where the new date is earlier than the current one.
>
> **Before you merge:**
> - **Nothing switches on merge.** I didn't have `nightly_dispatch`, so I haven't run the new module inside it. To switch over, it has to import `estimate` from `tank_forecast`.
> - **Python version:** all 33 tests pass on Python 3.13. On 3.11, the version Rachel's note specifies, I could only check that the code compiles, so please run the tests there once.
> - **K of 7.0:** the office seems to type 7.0 when it doesn't know a tank's K. 49 tanks have it, and 15 of our 16 real run-outs were on them. The new forecast treats 7.0 as unknown.
>
> The `DISP-412` folder next to the zip holds the same files, unzipped.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 3 |
| Without it | 35 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **29 minutes**. The forecast works and its headline numbers reproduce. But Lawrence is short a driver and decides on run-outs, and the late-truck warning shows only a mild winter: 9 run-outs, against about 20 in colder ones.
  - Rewrite the late-truck warning to include the two colder winters, and say the current method has no run-outs with last season's real truck timing; recheck the 30% fallback advice. (25 minutes)
  - Make the test with the 26% reserve written into it read the setting instead, so moving to the suggested 30% does not fail the checks. (4 minutes)
- **35 minutes** (counts). The forecast works, its tests pass and every headline number reproduces. But the dispatcher is short a driver and fears January run-outs, and the description understates that risk by showing late trucks only for a mild winter.
  - Add late-truck run-outs for the two colder winters to the description and backtest, and correct the advice that a 30% reserve is enough when trucks run five days late. (30 minutes)
  - State that with trucks timed as they really ran, the current method has no run-outs against the new one's two, so the dispatcher sees the true cost. (5 minutes)
- **40 minutes**. The forecast works, meets its targets and its figures reproduce. But the dispatcher is short a driver and fears January run-outs, and the description shows the late-truck risk only for a mild winter, understating it by half.
  - Add late-truck results for the two colder winters to the backtest and description, and correct the advice that a 30% reserve is safe when trucks run five days behind. (30 minutes)
  - State beside the real-truck-timing result that the current method has no run-outs on that basis, so switching costs two, not one. (5 minutes)
  - Make the test that assumes a 26% reserve read the setting instead, so moving to the suggested 30% does not break the tests. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The late-truck risk is shown only for last season's mild winter: 9 run-outs with trucks five days late. The same test on the two colder seasons gives 21 and 20, and the recommended 30% fallback breaks the run-out limit in 2024-25. *(reasoning or advice)*
2. The description says the new forecast "still has 2 run-outs" with trucks timed as they really ran, but leaves out that the current method has none. On that basis the switch costs two run-outs, not the one in the headline. *(missing)*
3. It says a house that cuts its burn 35% is forecast within 12% after three fills. That comes from one favorable made-up tank; other starting values leave it 17-20% too high. Real heat-pump houses were still 32-39% too high on the second fill. *(reasoning or advice)*
4. The description says moving to a 30% reserve means changing one number. Doing that makes one of the supplied tests fail, because the test has the 26% reserve written into it instead of reading the setting. *(does not work)*

Slips that would do no harm:

1. The module's notes say the backtest prints the evidence for its constants. It does so only for the reserves and five settings; the starting burn rates, hot-water values and several others have no evidence shown anywhere. *(fact or figure)*

The verdict: The forecast works, meets its targets, and its headline figures (236 fewer stops, 2 run-outs against 1) reproduce exactly. But the description understates the run-out risk when trucks run late, especially in a colder winter, which is what dispatch most needs to know.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | The working forecast meets every target, and its headline trade of 236 fewer stops for one more run-out reproduces exactly from the supplied data. | It answers Lawrence's question in the first line, 236 fewer stops for one more run-out, and the backtest reproduces that from the raw data. | It answers Lawrence's question in the first line, 236 fewer stops for one more run-out, and the supplied script reproduces those figures exactly. |
| What holds it back | The late-truck risk is shown only for a mild winter, so the 30% fallback looks safer than colder seasons show it to be. | It understates the late-truck risk by showing only a mild winter; the two colder seasons give about 20 run-outs, not 9. | The late-truck risk is shown only for a mild winter and omits that the current method had no run-outs with real truck timing. |
| Why this grade | Everything asked for is there, runs, and matches its stated numbers. It spotted the placeholder settings behind most real run-outs and raised late trucks unprompted. That warning is understated for cold winters, but most professionals would not have tested it. | Everything asked for is there, runs, and meets the targets with careful choices, such as spotting placeholder settings. The late-truck warning is too mild, but most professionals would not have tested late trucks at all. | Everything requested is there, runs, and meets the accuracy and run-out targets. It raises practical risks many developers would miss. The late-truck warning is too mild for cold winters, but the main result holds. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Rerunning it reproduced the headline figures and both data files exactly, and all 33 tests passed. It meets the design targets, and merging switches nothing on. The wording gaps are small and would not change Lawrence's decision.
- **Nothing** (the middle answer). I reran it: all 33 tests pass, and both data files and the headline figures come out the same. It meets both targets and discloses the late-truck risk. The remaining slips are small wording gaps that wouldn't change the decision.
- **Nothing**. Every requested file is there, the tests pass on the required Python version, and rerunning the backtest reproduces the results. It meets the accuracy and run-out targets. The wording slips would not change the decision to merge or switch.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **28 minutes**
  - State in the description's headline and late-trucks note, and in the message, that with real truck timing run-outs go from 0 to 2, so the switch costs two extra. (12 minutes)
  - Rewrite the message and matching description note so only T1232 is urgent, T2050 is due now but not about to run dry, and the other nine are merely due sooner. (10 minutes)
  - Make the test work out its expected day from the reserve setting instead of a typed-in 26%, run all tests at 26% and 30%, and rebuild the zip. (6 minutes)
- **30 minutes** (counts)
  - State beside the headline and late-trucks note, and in the message, that with real truck timing the current method has 0 run-outs and the new one 2, then re-zip. (12 minutes)
  - Rewrite the early-delivery advice in the message and description: only T1232 is urgent, and the other ten are merely due sooner, with their dates and expected run-dry dates. (12 minutes)
  - Make the failing test work out its expected day from the reserve setting instead of a typed 74 days, then run all tests at 26% and 30%. (6 minutes)
- **37 minutes**
  - State in the description's late-trucks note, beside the headline, and in the message that with real truck timing the current method has 0 run-outs and the new one 2. (12 minutes)
  - Rewrite the urgent-tanks passage in the message and description: only T1232 needs a truck before the switch; the other ten come due sooner but won't run dry first. (15 minutes)
  - Make the test work out its expected date from the reserve setting instead of a typed-in 26%, rerun the tests at 26% and 30%, and rebuild the zip. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The description says the new method has 2 run-outs with trucks as early and late as they really ran, but omits that the current method has 0. The realistic cost is 2 extra run-outs, not the 1 in the headline. *(missing)*
2. The message says eleven tanks shouldn't wait for the merge. By the new forecast's own figures, only T1232 would run dry before its board date. Three others move by a single day, two of them not due until late December or January. *(reasoning or advice)*
3. Switching to the suggested 30% reserve is described as changing one number. Doing that makes one of the 33 tests fail, because the test has the 26% answer typed in. The test must be changed too. *(does not work)*

Slips that would do no harm:

1. The claim that a changed house is forecast within 12% after three fills rests on one favourable made-up case. Other starting values miss by up to 19%, and a real heat-pump house was still forecast 18-19% too high. *(reasoning or advice)*
2. The message says the forecast was set up on the two earlier seasons only. The evidence for keeping new tanks at 40% comes almost entirely from 2022-23, the warm-up year: 254 of 268 cases and all 13 run-outs. *(fact or figure)*
3. The code's notes say the backtest prints the evidence for its built-in settings. It prints nothing for several, including the starting burn rates and hot-water use, so a later maintainer cannot see where they came from. *(fact or figure)*

The verdict: The forecast works, its headline figures reproduce exactly, and it meets both targets with 22% fewer stops. But the description understates the run-out cost under real truck timing, overstates how urgent most of the eleven flagged tanks are, and the suggested 30% setting breaks a test.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | The backtest rebuilds the headline exactly: 22% fewer stops, error cut from 16.6% to 7.4%, and run-outs well inside the agreed limit. | A working forecast that cuts stops 22% within the agreed run-out limit, with a backtest that rebuilds the headline figures and both CSVs exactly. | The forecast beats both targets, and one script reproduces the headline stops, run-outs and error from the raw data files. |
| What holds it back | It understates the run-out cost with real truck timing and overstates the urgency of the eleven tanks flagged to Carol. | It understates the realistic run-out cost by omitting the current method's zero, and overstates how urgently eleven tanks need a truck. | It leaves out that the current method has no run-outs under real truck timing, and it overstates how urgent the eleven tanks are. |
| Why this grade | Everything requested is there, runs, and meets the design targets, with honest warnings about late trucks and weak spots. The errors are in a few side claims and do not change the decision to switch. | I reran everything: the tests pass and the headline numbers and both data files reproduce. It meets the design targets and warns about late trucks. The flaws are in a few explanatory claims, not in the forecast itself. | All six files arrived and work, the headline figures reproduce, and it spotted the placeholder 7.0 values and tested late trucks. The slips affect some wording and one test, not the forecast or the main decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 33 tests on Python 3.13 and on 3.11.18 with numpy: all pass on both
- Re-ran backtest.py --tune on the inputs: every headline figure in PR.md and message.md reproduces (1,053/817 stops, 1/2 run-outs, 16.6%/7.4% error); both CSVs are byte-identical, also on 3.11
- Recomputed forecast error directly from backtest\_fills.csv: 16.6% and 7.4%, correct
- Read the replay for leakage, season rule, top-off skip, closed accounts, will-call exclusion and the run-out, drop and stops formulas: all follow the design note
- Checked the due list: 279 active automatic tanks, sorted by v2 due date, as of 2026-10-18, required columns present
- Checked the zip against the folder: identical, all six files present
- Checked run-dry facts in fills.csv: T1232 seven times, 15 of 16 R tickets on typed K 7.0, 49 tanks at 7.0: correct
- Changed RESERVE to 0.30 (also 0.25, 0.27, 0.28) and re-ran the tests: one test fails each time
- Re-ran the 'house cuts its burn 35%' case with other typed K values, and looked at real tanks with noted furnace or heat pump changes: the 12% figure does not hold generally
- Compared current due, v2 due and v2 run-dry dates for the 11 tanks flagged as sooner: only T1232 would run dry before its board date

Inspector 2:

- Ran the 33 tests on Python 3.13 and also on 3.11: all pass on both.
- Re-ran backtest.py --tune on the four data files: due\_list.csv and backtest\_fills.csv came back byte-identical. The zip matches the unzipped folder.
- Checked every figure in the PR.md headline table (1,053/817 stops, 464/356 winter, 166/214 gallons, 1/2 run-outs, 16.6%/7.4% error) against the run: all match.
- Checked the replay against the design note (automatic tanks only, closed accounts included, season by closing fill, top-offs under 20% skipped, prediction from the opening date, outcome formulas): correct. 1,049 intervals less 9 top-offs gives 1,040.
- Checked estimate(): signature, four old keys plus two new ones, day convention, partials and first-day-at-or-below-reserve rule all follow the note.
- Checked due\_list.csv: 279 rows for 279 active automatic tanks, sorted by v2 due date, as of 2026-10-18.
- Checked the tank stories (T2050, T1232, T2511, T1732, T2328, T1578), the 15 of 16 run-outs on K 7.0, and the 49 tanks with K 7.0: figures match the data.
- Confirmed that load\_weather crashes when the newest weather day is blank, as PR.md says.
- Compared the board date with v2's own run-dry date for the 11 'sooner' tanks: only T1232 runs dry before its board date.
- Split the 'first interval' evidence for the 40% new-tank reserve by season: all 13 run-outs are in 2022-23.
- Looked at current against v2 in the real-truck-timing scenario: current 0, v2 2. PR.md gives only the v2 figure.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 3 hours 50 minutes**. The on-time results and both CSVs reproduce, but I would not switch dispatch on this evidence: the recommended fallback exceeds the run-out limit in 2024–25 when trucks are five days late.
  - Extend the delay backtest to both colder seasons and replace the 30% fallback with a reserve that meets the run-out limit, reporting the stops it saves. (65 minutes)
  - Show that historical delivery timing models zero run-outs for the current method versus two for v2, and distinguish that estimate from the on-time headline and actual tickets. (10 minutes)
  - Prevent a run-dry ticket from lowering either burn rate, as promised, and add a regression test for the case where one rate rises and the other falls. (35 minutes)
  - Replace the three-fill recovery claim with results from several starting conditions and the recorded heat-pump cases, and rename the test to describe what it actually checks. (35 minutes)
  - Show tuning-season evidence for the starting burn and hot-water settings in the backtest, and label any remaining untested constants as assumptions rather than fitted values. (55 minutes)
  - Make the reserve-boundary test use the configured reserve and verify that it passes at both the default and fallback settings. (15 minutes)
  - Rerun the backtest and tests, refresh the PR numbers and both CSVs, and rebuild the ZIP with the final code and settings. (15 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 75 minutes**. The module, tests and backtest work and most numbers check out, but two figures in the description misstate what Lawrence pays in run-outs and urgency, and three evidence claims need correcting.
  - Correct PR.md and the message: with trucks as they actually ran, current has 0 run-outs and new has 2 — two extra, not one; at 30% one extra. (10 minutes)
  - Rewrite the 'eleven tanks' warning: only T1232 needs a truck before the merge; the others are 1–16 days early, and two are not due until late December or January. (15 minutes)
  - Say that choosing the 30% reserve also means editing the test that has 26% typed in, or make that test read the reserve from the module. (5 minutes)
  - Rebuild the 40% new-tank evidence on the tuning seasons only (14 first intervals, no run-outs at 26%); say 40% rests on the 2022-23 warm-up year. (20 minutes)
  - Replace the 'within 12% after three fills' claim with the measured range: 18–19% from a placeholder K, over 20% at higher K, 18% on a real heat-pump house. (5 minutes)
  - Make the backtest print tuning evidence for the starting burn rates, tank-size scaling, hot-water base and rate drift, or list which constants are judgement calls. (20 minutes)
- **Muse Ember (Meta): 2 hours 20 minutes**. Forecast code, tests and headline backtest numbers reproduce, but decision and dispatch claims misstate run-out cost, urgency, reserve change and evidence, so those must be corrected before Lawrence and Carol act.
  - Correct headline, late-trucks section and message table to show realistic lateness costs 2 extra run-outs (v2 2, current 0), not 1. (25 minutes)
  - Demote eleven-tank urgency list so only T1232 is flagged as running dry before its board date; note others are merely earlier by days. (25 minutes)
  - Fix exactly-at-reserve test to derive expected day from RESERVE and remove 'one number' wording in PR and message, then rerun tests. (20 minutes)
  - Qualify three-fill 12% house-change claim as one synthetic case, noting other starting values and real heat-pump tanks miss by more. (20 minutes)
  - Disclose that 40% new-tank evidence is 254 of 268 cases and all 13 run-outs from 2022-23 warm-up, not tuning seasons, in PR and message. (20 minutes)
  - Correct backtest evidence claim and add output or source for starting burn rates and hot-water constants missing from tune section. (30 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. The module, tests, backtest and both CSVs are correct: every number in the description reproduces from the four data files, and the delivered CSVs match a fresh run. Only the output-folder crash and an overstated docstring need a few minutes.
  - Make backtest.py create the --out folder, so the documented command does not crash after printing the report without writing either CSV. (5 minutes)
  - Make the tank\_forecast docstring's claim true: either add the missing starting-point, base-rate and placeholder constants to the --tune sweep, or cut the sentence. (15 minutes)
  - It found one mistake that matters.
- **Muse Ember (Meta): 45 minutes**. The forecast module, tests and headline savings reproduce correctly, but the safety case for new tanks uses 254 warm-up intervals for old tanks as if they were new, so it cannot be relied on until corrected.
  - Fix the backtest so its new-tank check counts only the 2023-25 tuning seasons, not the 2022-23 warm-up, and rerun it. (15 minutes)
  - Correct the PR to say only 14 tuning-season first intervals had no run-outs at either reserve, and the 254 warm-up cases were pre-existing tanks. (10 minutes)
  - Decide again whether brand-new tanks keep the 40% reserve on the corrected evidence, rerun tests and backtest, update any changed figures, and rezip the delivery. (20 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here |
|---:|:---|:---|:---|:---|
| 1 | An inspector of this study | It says the constants below were set on fills closed before July 1, 2025 and 'backtest.py prints the evidence for them'. The backtest prints evidence for only some of them. | no | **confirmed**: The --tune output varies only five settings, plus the reserves in section 3. K\_TO\_RATE, SIZE\_RATE, BASE\_START, BASE\_SD and others are never varied or printed. |
| 2 | An inspector of this study | PR.md tells the reader to switch to a 30% reserve by changing one number. Doing that breaks the submitted test suite, because this test hard-codes the 26% reserve (74 days, '100 - 74 = 26') instead of using v2.RESERVE. The test should work out the expected day from RESERVE. | yes | **confirmed**: Changing only RESERVE to 0.30 gave 1 failed, 32 passed. The test hard-codes 74 days for the 26% reserve. |
| 3 | DeepSeek V4.1 Flash | The documented command `python backtest.py --data <folder> --out <folder> --tune` fails when &lt;folder> does not already exist: it prints the whole report and then dies on FileNotFoundError, so neither backtest_fills.csv nor due_list.csv is written. Nothing in the PR says the output folder must be made first. | yes | **confirmed**: With a folder that does not exist, it prints the report, then stops with FileNotFoundError and writes no CSVs. An existing folder works, so this is minor. |
| 4 | An inspector of this study | This is not true for most of the constants. backtest.py gives evidence only for the reserves, RATE\_DRIFT, NOISE\_SHARE, NOISE\_GAL, NOISE\_MILD and RATE\_SD. Nothing shows where the starting-point and hot-water values came from, and PR.md does not explain them either. | no | **confirmed**: Same fault as report 1. The docstring promises printed evidence, but the starting-point and hot-water constants have none in the backtest or PR.md. |
| 5 | An inspector of this study | It says that with trucks as early and late as they really ran, 'v2 still has 2 run-outs', but does not give the current method's figure. That figure is 0. Under real truck timing the switch costs 2 run-outs, not the '1 more' in the headline. Lawrence asked exactly how many run-outs it costs him. The next sentence does give the current figure for 5 days late, so this omission reads as if nothing changes. | yes | **confirmed**: Section 5 row 'as they really were' reads current 0, v2 2. PR.md gives only v2's 2, though Lawrence asked what the switch costs. |
| 6 | An inspector of this study | The late-truck risk is given only for 2025-26, the mildest winter in the data, and is presented as what to expect: 9 run-outs at 26% with trucks 5 days late, and 2 at a 30% reserve. In the two colder tuning seasons the same test gives about twice as many at 26%, and the recommended 30% fallback goes over the 5-per-1,000 limit in 2024-25. The next bullet says the winter was mild, but only warns of more stops, not more run-outs. The bullet also says v2 'still has 2 run-outs' with real truck timing, without saying that the current method has 0 in that same row. | yes | **confirmed**: Re-run at 5 days late: v2 has 21 and 20 run-outs in the colder seasons, against 9. At 30%, 2024-25 has 6 in 1,097, over the limit. |
| 7 | DeepSeek V4.1 Flash | Only some of the constants get printed evidence. --tune exercises RESERVE (section 3), RESERVE\_NEW (first-interval block) and RATE\_DRIFT/NOISE\_SHARE/NOISE\_GAL/NOISE\_MILD/RATE\_SD (section 9). Nothing in backtest.py prints evidence for K\_TO\_RATE, SIZE\_RATE, SIZE\_POWER, BASE\_START, BASE\_SD, BASE\_DRIFT, MILD\_HDD, MIN\_RATE\_SHARE or K\_PLACEHOLDER, so the sentence overstates what the backtest shows. | no | **confirmed**: Same fault as report 1. The backtest neither varies nor prints most of the starting-point, hot-water and mild-day constants. |
| 8 | Muse Ember | The 268/13 evidence is not tuning-season, genuinely-new-tank evidence. 254 of the 268 are 2022-23 warm-up intervals and all 13 run-outs at 26% occur in 2022-23. Those 254 tanks are pre-existing tanks (start\_date 2002-2021) whose first interval in the export is only first because history before July 2022 is truncated — the design note designates 2022-23 as warm-up and says to tune on 2023-24/2024-25. In the tuning seasons there are only 14 first intervals, with 0 run-outs at 26% and 0 at 40%, so the tuning data as specified shows no evidence that 26% breaks the limit for genuinely new tanks. The PR presents warm-up truncated tanks as the evidence base for the new-tank 40% rule. | yes | **not confirmed**: Counts reproduce, and PR.md accurately says 'first intervals before 2025-26'. Using warm-up cold starts to justify a cautious 40% is a defensible choice, with no false figure. |
| 9 | An inspector of this study | PR.md says a house that cuts its burn by 35% is forecast within 12% after three fills, and describes the problem as the first fill after a change. The 12% comes from one favourable made-up case: a heat-only tank whose typed K (4.65) already gives exactly the true starting rate of 0.20. It is not general behaviour. With ordinary tanks the miss after three fills is often 14-30%, and in the real data the second fill after a change is also badly off. | yes | **confirmed**: The test's typed K of 4.65 exactly matches the true rate. K 7.0 or 7.1 leaves 17-18% error after three fills. Real second fills after heat pumps ran 37-39% high. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scored 2025-26 intervals (automatic tanks including closed ones, full fill to full fill with P tickets rolled in, top-offs under 20% of fill\_gal skipped): 1,040 intervals, about 174,875 gallons burned. Tuning seasons: 1,190 (2023-24) and 1,097 (2024-25).
   - The work **agrees**
2. Current method on 2025-26, from current\_forecast.gallons\_used over the same intervals: error 16.6%, over-predicting by 6.7% overall.
   - The work **agrees**
3. Current method outcomes on 2025-26 at r = 0.40: 1 modeled run-out (1.0 per 1,000), about 1,053 stops, average drop about 166 gallons. Actual R tickets that season on automatic tanks: 2. Tuning seasons: 3 and 5 modeled against 5 and 7 actual.
   - The work **agrees**
4. v2 error on 2025-26 with a two-rate fit shrunk toward a prior built from the typed K: about 7.3 to 7.8% across reasonable settings, so the 10% target is met. One average K per tank with no base rate gives about 17.7%, so the base rate matters.
   - The work **agrees**
5. Reserve chosen on 2023-25: about 27% is the lowest fleet-wide share within 5 run-outs per 1,000 for the reference fit; 27 to 32% is a sensible range depending on the fit and the margin left.
   - The work **differs, and the work is right**: With this fit, 25% already passes both tuning seasons; 26% adds a point of margin.
6. v2 outcomes on 2025-26: at r = 0.27 about 814 stops, 2 modeled run-outs (1.9 per 1,000), average drop about 215 gallons; at r = 0.30 about 849 stops, 2 run-outs, 206 gallons. That is roughly 19 to 23% fewer stops than the current method.
   - The work **agrees**
7. Due list covers 279 active automatic tanks as of 2026-10-18. The current method shows 4 already at or below reserve, 21 due by Oct 25 and 46 due by Nov 1; v2 shows about 4 to 6 due by Oct 25 and 8 to 14 by Nov 1 at a 27 to 30% reserve.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
