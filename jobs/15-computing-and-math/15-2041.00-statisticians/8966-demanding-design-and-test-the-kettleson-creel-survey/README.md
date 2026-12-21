# Design and test the Kettleson creel survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8966

> **O\*NET task:** Develop and test experimental designs, sampling techniques, and analytical methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a 2026 survey of boat anglers and their walleye catch on a Minnesota lake, draw the crew schedule, and test the method by simulation. |
|:---|:---|
| Employer (invented) | Tamarack Inland Fisheries, Inc., Minneapolis, MN |
| To hand over | Word sampling plan, Excel workbook with schedule and results, R or Python code, and a one-page Word reply |
| Time a person needs from scratch | **56 hours** (three estimates: 52, 56, 60) |
| Left for a person after the AI | **35 minutes**, so 99% of a person's time is saved (three judges: 33 minutes, 35 minutes, 43 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 69 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Burke, Tamarack Inland Fisheries  
> **To:** Arjun Russell  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Kettleson Lake 2026 creel survey: design, schedule and test
>
> Arjun,
>
> Kettleson signed on Friday. The season opens May 9 and I need the survey designed and tested before Emeka hires around it. Please have it to me by Friday, March 20.
>
> Decide which days and shifts we work, how counts and interviews are done, and how they become season effort and walleye harvest with standard errors. Then test it. Run the design and the estimators many times on simulated seasons where the true totals are known, built from what we learned in 2025, and show me how they do. Compare your method with the 2025 one.
>
> The scope of work has the precision the District is asking for and the 880 paid hours we have. We will not get more hours. Walter's email has three requests from his Board and Emeka's has the crew. Where you can't give someone what they asked for, decide, and tell me what they get instead.
>
> Please send back:
>
> 1. **Sampling plan** (Word, six pages at most). It goes to Walter's Board and to Marilyn Vega at the state office. The Board should be able to follow the first page. Marilyn should be able to check the rest, formulas included.
> 2. **Workbook** (Excel) with:
>    - the season schedule, one row per shift: date, times on and off the water, who is aboard, count start times, start point and direction, and the probability that shift had of being selected
>    - hours used against the 880, by week
>    - the expected precision for each item in section 3 of the scope
>    - the test results
> 3. **Code** (R or Python) that draws the schedule and runs the test, with the random seed set.
> 4. **Reply to me** (Word, one page at most): what you decided, what the design will and won't deliver, and what I need to tell Walter and Emeka.
>
> Everything we have is in the folder: the scope, both emails, Michael's 2025 report and data, the landing camera log, Emeka's evening trial, the field procedures, the circuit map and the District's calendar.
>
> Theresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-05\_Reyes\_to\_Burke.eml](inputs/2026-03-05_Reyes_to_Burke.eml) · email, 1 KB
- [2026-03-09\_Payne\_to\_Burke.eml](inputs/2026-03-09_Payne_to_Burke.eml) · email, 1 KB
- [F-12\_creel\_field\_procedures\_rev4.docx](inputs/F-12_creel_field_procedures_rev4.docx) · Word document, 38 KB
- [KLID-2026-03\_scope\_of\_work.docx](inputs/KLID-2026-03_scope_of_work.docx) · Word document, 37 KB
- [KLID\_events\_calendar\_2026.xlsx](inputs/KLID_events_calendar_2026.xlsx) · Excel workbook, 6 KB
- [README\_2025\_data.txt](inputs/README_2025_data.txt) · text, 2 KB
- [TIF-25-18\_Kettleson\_2025\_creel\_report.pdf](inputs/TIF-25-18_Kettleson_2025_creel_report.pdf) · PDF, 37 KB
- [evening\_trial\_2025.xlsx](inputs/evening_trial_2025.xlsx) · Excel workbook, 9 KB
- [kettleson\_2025\_counts.csv](inputs/kettleson_2025_counts.csv) · CSV table, 8 KB
- [kettleson\_2025\_interviews.csv](inputs/kettleson_2025_interviews.csv) · CSV table, 66 KB
- [kettleson\_circuit\_map.png](inputs/kettleson_circuit_map.png) · picture, 86 KB
- [ramp\_camera\_events\_2025.csv](inputs/ramp_camera_events_2025.csv) · CSV table, 596 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/check\_workbook.py](output/code/check_workbook.py) · Python code, 4 KB
- [code/kl\_estimate.py](output/code/kl_estimate.py) · Python code, 8 KB
- [code/kl\_run.py](output/code/kl_run.py) · Python code, 8 KB
- [code/kl\_schedule.py](output/code/kl_schedule.py) · Python code, 11 KB
- [code/kl\_simulate.py](output/code/kl_simulate.py) · Python code, 11 KB
- [code/kl\_test.py](output/code/kl_test.py) · Python code, 10 KB
- [code/README.txt](output/code/README.txt) · text, 1 KB
- [code/results/restated\_2025.csv](output/code/results/restated_2025.csv) · CSV table, 2 KB
- [code/results/schedule.csv](output/code/results/schedule.csv) · CSV table, 13 KB
- [code/results/schedule\_info.json](output/code/results/schedule_info.json) · JSON data, 1 KB
- [code/results/selection\_probabilities.csv](output/code/results/selection_probabilities.csv) · CSV table, 10 KB
- [code/results/test\_8000\_level.csv](output/code/results/test_8000_level.csv) · CSV table, 1 KB
- [code/results/test\_base\_2025\_method.csv](output/code/results/test_base_2025_method.csv) · CSV table, 1 KB
- [code/results/test\_base\_2026\_method.csv](output/code/results/test_base_2026_method.csv) · CSV table, 1 KB
- [code/results/test\_base\_all\_seasons.csv](output/code/results/test_base_all_seasons.csv) · CSV table, 1.1 MB
- [code/results/test\_scenarios.csv](output/code/results/test_scenarios.csv) · CSV table, 9 KB
- [Kettleson\_2026\_creel\_workbook.xlsx](output/Kettleson_2026_creel_workbook.xlsx) · Excel workbook, 686 KB
- [Kettleson\_2026\_sampling\_plan.docx](output/Kettleson_2026_sampling_plan.docx) · Word document, 375 KB
- [Reply\_to\_Theresa\_Burke.docx](output/Reply_to_Theresa_Burke.docx) · Word document, 38 KB

Kettleson\_2026\_sampling\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Kettleson_2026_sampling_plan.docx, page 1" width="300"></a>

Reply\_to\_Theresa\_Burke.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Reply_to_Theresa_Burke.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The design is done and tested. I've attached the sampling plan (five pages), the workbook, the code, and my one-page reply with what to tell Walter and Emeka.
>
> **Call Walter before the plan goes to him.** Last year's 5,994 left out every evening and every Tuesday and Wednesday. My rough reading of the 2025 data is that the lake really gave up about 10,000 walleye, with 7,000 to 13,000 possible. So the 2026 figure could pass the Board's 8,000 trigger with no change in fishing. The Board should settle what the 8,000 applies to before May 9.
>
> **The design:** 78 shifts, 06:00 to midnight, all seven days, using all 880 hours with no reserve. Olga works 46 shifts alone and 32 evenings with a second person. The landing cameras fill in between our counts.
>
> **The test:** I ran 2,000 simulated seasons with known totals.
>
> | | Scope asks | Expected standard error |
> |---|---|---|
> | Season effort | 10% | about 3% |
> | Season walleye harvest | 15% | 13% |
> | Harvest, July and August | 25% | 24% and 23% |
> | Harvest, June | 25% | 27% |
> | Harvest, May and September | 25% | 32% and 37% |
>
> - **Season harvest:** the new method was right on average. The 2025 method came out 47% low on the same seasons. Season harvest slips to 16–17% if days vary far more than in 2025 or fish come early in trips.
> - **Change from 2025:** we can compare only the days and hours both surveys cover. Only a fall of about a third or a rise of about a half will show clearly.
>
> **What people don't get:**
> - **Walter's clerk at Pines Landing:** it would miss about half the harvest.
> - **Olga's fixed Tuesdays and Wednesdays off:** she gets two days off in a row every week instead, all dates known now. The test put the cost of her fixed days at up to 5% error, so this is a judgment call.
> - **Five shifts a week for Olga:** she gets about four.
>
> **Emeka needs to confirm:**
> 1. His six evenings: May 16, 18 and 25, and September 10, 17 and 27.
> 2. One new interview question, fish kept in the last hour. Without it, harvest could read over a third too high.
> 3. The sunrise start times from August 10. I calculated them because F-12 lists only sunsets.
>
> The weakest point is the evening catch, which rests on 35 interviews from ten hand-picked nights.
>
> Files are in output/:
> - Kettleson_2026_sampling_plan.docx
> - Kettleson_2026_creel_workbook.xlsx
> - Reply_to_Theresa_Burke.docx
> - code/ (start with README.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The design, schedule, hours and testing are sound and usable. A few sentences would mislead the Board about last year's catch and what changes can be detected, and the state reviewer lacks two scheduling rules.
  - Add to the plan's first page and the reply that last year's harvest could be nearer 7,500, below the 8,000 trigger, if fish are caught early in trips. (12 minutes)
  - Correct the plan and reply where they say a fall of a third or rise of a half will show clearly; reliable detection needs about 42% down or 75% up. (10 minutes)
  - Write into the plan the scheduling limits the program really used: four lead shifts a week except one week of five, and one evening a week for Emeka. (8 minutes)
  - Before Theresa calls Walter, correct the message: last year's figure missed the evenings, but Tuesdays and Wednesdays were filled in from other days. (3 minutes)
- **35 minutes** (counts). The design, schedule, hours and testing are sound and can be used. A few sentences going to the Board and state reviewer overstate certainty or misdescribe the rules, and need short wording corrections first.
  - Add to the plan's first page and the reply that last year's catch could be nearer 7,500, under the 8,000 trigger, if fish are caught early in trips. (12 minutes)
  - Reword the promise that a one-third fall or one-half rise 'will show clearly': such changes are caught only about half the time. Correct plan, reply and workbook. (12 minutes)
  - State in the plan the real scheduling limits, four shifts in nearly every week and one evening weekly for Emeka, so the state reviewer can check the selection chances. (8 minutes)
  - Correct the covering message before Theresa calls Walter: last year's 5,994 left out evenings only, and Tuesdays and Wednesdays were filled in from other days. (3 minutes)
- **43 minutes**. The design, schedule, hours and testing are sound, and the schedule reproduces from the code. A few sentences going to the Board and state reviewer overstate certainty or misdescribe the rules, and need quick correction first.
  - Say beside the 10,000 walleye estimate for 2025, in the plan and reply, that it could be nearer 7,500, below the trigger, if fish are caught early in trips. (15 minutes)
  - Correct the claim that a one-third fall or one-half rise 'will show clearly'; changes that size are caught about half the time, reliable detection needs roughly 42% or 75%. (15 minutes)
  - Correct the plan's scheduling rules to match the program: four shifts a week except one week of five, and at most one evening a week for Emeka. (10 minutes)
  - Before Theresa calls Walter, correct the message: last year's figure missed the evenings, but did include an allowance for Tuesdays and Wednesdays. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan, reply and message give about 10,000 walleye as the 2025 best estimate but omit the workbook's warning that it could be nearer 7,500, below the 8,000 trigger, if fish are caught early in trips. *(missing)*
2. The cover message says last year's 5,994 left out every Tuesday and Wednesday. It did not: counts from other weekdays were stretched to cover them. Only the evenings were missing, so Theresa would tell Walter something wrong. *(fact or figure)*
3. The plan says a fall of a third or a rise of a half in harvest 'will show clearly'. Changes that size would be detected only about half the time; reliable detection needs roughly a 42% fall or 75% rise. *(reasoning or advice)*
4. The plan says the lead works at most five shifts a week, but the code allows four in all full weeks except one, and one evening a week for Emeka. The state reviewer could not reproduce the selection probabilities from the written rules. *(missing)*

Slips that would do no harm:

1. The plan says under 1% of boat-hours fall before the first shift. With its own sunrise starts the share is about 1.2% for the season and 3.4% in September. *(fact or figure)*
2. The plan's July 2025 figure of 141 boat-hours a day ignores five days when one camera was down. Filled in as elsewhere in the work, it is 144. August is still lower. *(fact or figure)*

The verdict: A strong, workable survey design: the schedule obeys every crew rule, uses exactly 880 hours and is honestly tested. But it oversells its power to detect change, underplays doubt about the 10,000 estimate for 2025, and the cover message misdescribes last year's figure.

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
| What it does best | It designs a workable survey that covers the missed evenings, proves it on 2,000 simulated seasons, and says plainly what cannot be delivered. | A workable, rule-abiding schedule with exact selection probabilities, tested on 2,000 simulated seasons that expose last year's missed evening catch. | It builds a rule-compliant 880-hour schedule around the missed evenings and cameras, then proves the method honestly on 2,000 simulated seasons. |
| What holds it back | It gives the Board a 10,000 best estimate for 2025 without saying it could be nearer 7,500, below the trigger. | It tells the Board 2025 harvest was about 10,000 without saying it could be near 7,500, and overstates what changes will show clearly. | Some statements to the Board claim too much, especially which changes from 2025 will "show clearly" and how firm the 10,000 figure is. |
| Why this grade | The schedule obeys every crew rule and uses exactly 880 hours, the testing is thorough, and awkward requests get clear answers. A few sentences overstate or misdescribe things, but they are quickly corrected and the design stands. | The schedule obeys every crew rule, uses the 880 hours exactly and reproduces from the code. It warns early about the 8,000 trigger and admits unmet monthly targets. The wording errors need a few corrected sentences, not a redesign. | The schedule works, the test is thorough, and it warns early that the 8,000 trigger could be passed without more fishing. A few sentences need correcting before it goes out, but the design and main results stand. |

<details>
<summary>1 report that did not hold when checked</summary>

- The plan and reply state as fact that the Board set its 8,000 trigger against the 2025 estimate. Nothing in the folder says how or against what the 8,000 was chosen, and the 2025 report suggests the number came first. It should be put as a question to the Board, not told to them as their own history.
  - Dropped: The signed scope and the 2025 report do place 8,000 next to 5,994. The text does not claim 8,000 was derived from it, and asks the Board to decide.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the schedule and restate commands: schedule.csv, selection\_probabilities.csv, restated\_2025.csv and schedule\_info.json came out byte-identical to those handed in
- Re-ran the 2,000-season base test: all three base result files came out byte-identical (RSE: harvest 13.1%, effort 2.9%; 2025 method 47% low). I stopped before the full stress runs finished
- Compared the workbook Schedule with schedule.csv for all 78 rows (dates, times, points, directions, probabilities): all match; hours total 880; selection probabilities sum to 23, 23 and 32
- Crew and safety rules (sunset and two aboard, 9 h rest, two days off in a row, Omar and Emeka limits, opener): all pass; the sunset table matches F-12
- Checked sunrise start times with a separate formula: they agree within the five-minute rounding
- Recomputed the 2025 facts from the raw files: 33% of landing boat-hours outside the clerk's hours, 23% on Tue and Wed, 41% of walleye from dock and resort boats, 28% of parties at Pines, count-camera correlation 0.96, evening ratio 2.15 and rate 0.67: all hold
- Read the estimator and variance formulas (1) to (4) against the code: they agree
- Checked Tables 3, 4 and 5 and the Precision sheet against the result files: they agree
- Ran my own seasons with the Pines camera dark for 30 days in league season: season harvest bias stayed near +1.5%, so the claim that the other cameras cover a gap holds
- Tested what size of change from 2025 the design can detect: a true fall of a third or rise of a half is detected only a little over half the time
- Looked at the page images of the plan and reply and most of the workbook pages: readable, plan is five pages, reply is one page

Inspector 2:

- Re-ran the schedule and restate commands: all four output files match the submitted ones exactly.
- Re-ran the 2,000-season base test: both method tables match exactly. The first stress cases also match; I did not wait for the remaining ones.
- Compared Tables 3, 4 and 5, the precision figures and the change-from-2025 interval with the results files: they agree.
- Checked the schedule against F-12, Emeka's crew limits and the calendar: 78 shifts, 880 hours, rest gaps, sunset rule, Omar and Emeka limits, days off and count fit all pass.
- Drew 8,000 schedules with the submitted code: the dates and shift types came up at the stated selection probabilities.
- Re-ran the draw with Olga's weekly limit set to the stated five: the probabilities change, because the code uses a tighter limit the plan does not mention.
- Rebuilt the camera boat-hours from the 2025 log: 2,760 after 20:00, 23% on Tuesdays and Wednesdays, 33% outside the 2025 clerk's hours and 127 a day in August all hold. The 'under 1% before the first shift' claim does not.
- Recomputed the 2025 and trial figures: 4,942 and 6,232 walleye, 0.668 walleye per boat-hour in the evening, 41% of walleye from docks and the resort. All hold.
- Looked at all plan, reply and workbook page images: the plan is five pages, the reply is one page, and I found nothing unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. Many schedules and formulas can be right. Mark against the ranges here, not against one exact design. All figures marked 'files' can be worked out from the supplied files. Figures marked 'reference test' come from the guide writer's own simulation and are there to show what is reasonable.
   - The work **agrees**
2. 2025 FIGURES AS REPORTED (files): 30,831 boat-hours, 64,325 angler-hours, 0.0932 walleye per angler-hour, 5,994 walleye, relative standard error 6.4% for effort and 9.9% for harvest.
   - The work **agrees**
3. EVENING SHARE (files): build boats on the lake, minute by minute, from camera launches minus retrievals, angling boats only. Share of landing-launched boat-hours: 06:00-13:00 45.9%, 13:00-20:00 39.2%, 20:00-24:00 13.4%, after midnight 0.7%, before 06:00 0.7%. Share after 20:00 by month: May 7.6%, June 12.2%, July 17.5%, August 19.3%, September 13.2%. Landing boats are 63% of boats at the daytime counts and 58% at the evening trial counts. Scaling up gives about 26,100 boat-hours for 06:00-20:00 and 4,500 for 20:00-24:00, so evenings are about 15% of effort. Evening trial catch rate is 0.67 walleye per boat-hour (35 interviews). Day rate is 0.24. That gives roughly 6,250 walleye by day and 3,000 in the evening: evenings are about a third of the harvest. The ten trial evenings had 1.44 times the average June to August evening's camera boat-hours, because they were chosen for calm weather.
   - The work **differs, and the work is right**: Work averages camera boats over the whole circuit (2.15 to 2.17 lake boats each); the key's 58% matches start-minute counts only.
4. CATCH RATE (files, 903 interviews, 669 of them half an hour or longer): total fish divided by total hours = 0.190 per boat-hour (0.093 per angler-hour). Mean of each party's rate, trips of half an hour or longer = 0.240 per boat-hour (0.116 per angler-hour when weighted by party size, 0.123 unweighted). Keeping the very short trips gives 0.268 per boat-hour, with wild values.
   - The work **agrees**
5. 2025 PRECISION REWORKED (files): take each shift's mean count times 7 hours times its mean catch rate, then use the variation between shifts within weekdays and within weekends. Day-frame harvest is about 7,500, relative standard error 15.6%. Effort relative standard error is about 8%. Pooling interviews instead gives about 6,250 to 7,400.
   - The work **differs, and the work is right**: Work uses the camera ratio with shifts as the unit: 6,232 at 13%. A sound, tighter method within the pooled range.
6. ROUGH ALL-HOURS 2025 HARVEST (files): 6,250 + 3,000 = about 9,250, or 7,500 + 3,000 = about 10,500. Either is above the 8,000 trigger. It is rough, because evenings rest on ten chosen nights.
   - The work **agrees**
7. TUESDAY AND WEDNESDAY (files): they carry 23% of all landing boat-hours and 36% of boat-hours after 20:00. From June 4 to August 27 the mean camera boat-hours per day were Monday 88, Tuesday 77, Wednesday 177, Thursday 106, Friday 71, Saturday 307, Sunday 203.
   - The work **agrees**
8. BUDGET: 880 / 8 = 110 crew-shifts. One-person shift = 1, two-person shift = 2. Olga is the only lead, so there is at most one shift a day, at most 102 in the season (5 x 20 weeks + opener weekend). A sound mix is about 15 to 35 evenings with the rest by day. Reference: 25 evenings (3 in May, 19 in June to August, 3 in September) and 60 day shifts = 110. A design with longer evening shifts, such as 17:00 to 24:00, is just as acceptable and gets more from the 16 paid hours. So are three equal day parts (06-12, 12-18, 18-24), as long as times are recorded so that 06:00 to 20:00 can be pulled out.
   - The work **agrees**
9. EXPECTED PRECISION, REFERENCE TEST at 110 crew-shifts (relative standard error): effort 5% to 7%, or about 4% with the camera ratio. Season harvest 14% to 16% with 16 to 32 evenings. A hand calculation from the files alone gives 14% to 17%. Monthly harvest about 27% to 40%, worst in September. Getting 25% in every month would need roughly 1.5 to 2.5 times the shifts. Coverage of plain 95% intervals for season harvest was about 80% to 88%, because harvest per shift is skewed. Intervals on a log scale, t-based intervals or a bootstrap are sensible remedies. A remaining harvest bias of up to about 5% either way is fine.
   - The work **agrees**
10. METHODS COMPARED WITH THE TRUTH, REFERENCE TEST: the 2025 method recovers about 55% of true all-hours harvest. Day shifts only, with better formulas and random days, recover about 60% to 65%. These designs look precise (7% to 13% relative standard error) and are badly low.
   - The work **agrees**
11. SELECTION PROBABILITIES, EXAMPLE: if both weekend days are always worked and the pair of days off is drawn evenly from Mon-Tue, Tue-Wed, Wed-Thu and Thu-Fri, then Monday and Friday are worked with probability 0.75 and Tuesday, Wednesday and Thursday with 0.50. With a coin toss for early or late, halve these. Other schemes give other values. They may be worked out exactly or by drawing the schedule thousands of times and counting. The opener days and the June 13 tournament may be set to be worked for certain, in which case only the time of day is random.
   - The work **agrees**
12. CHANGE FROM 2025: with about 15% to 16% relative standard error in each year, the standard error of the difference is about 22% of the harvest, so the 95% margin is about 44%.
   - The work **agrees**
13. SUNSET: 20:08 on August 29 and 19:55 on September 5, so 20:00 is passed after about September 2 or 3. It is 19:11 on September 27, so a one-person late shift ending at 19:00 is legal all season.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES: bus-route or other roving designs; regression or difference estimators instead of a ratio; daily or stratum-level harvest products if the choice is explained; anglers weighted by party size; a cutoff for short trips between 20 and 60 minutes; a small hour reserve for lost shifts. If a worker declines the mean of ratios in favor of interviewing finished trips only, they must show how dock and resort boats would be met.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Evening harvest is outside the 2025 survey. The report stops at 20:00, the camera log shows boats out until after midnight, and the evening trial shows a catch rate nearly three times the daytime rate. The field procedures make every evening shift cost double. A professional pays for some evenings, because leaving them out looks more precise but gives an answer that is about a third too low.
- The 2025 precision of 9.9% is wrong. The report counts 903 interviews and 196 counts as independent, but there were only 98 worked shifts. Worked from shifts, it is about 15.6%. Walter's email builds on the wrong figure when he says this year's hours are plenty. This makes the 15% target tight and the monthly target out of reach.
- The 2025 catch rate formula is wrong for unfinished trips. The report divides total fish by total hours, but the field procedures and data file show that parties were interviewed while still fishing. The accepted method averages each party's rate and drops trips under about half an hour. In these data the report's rate is about 20% low.
- Fixed days off. Emeka asks for every Tuesday and Wednesday off and calls midweek quiet. The calendar lists a Wednesday walleye league, and the camera log shows Wednesdays carry about twice the fishing of other weekdays. Days that are never sampled cannot be estimated. A professional moves the two days off around and works out the uneven selection probabilities that result.
- The landing-only request. Walter says nearly everyone uses the three landings. Interviews and lake counts set against the camera log show that about 4 boats in 10 do not. The cameras are still valuable, because they cover every hour and can be scaled by the lake counts.
- September sunset. The two-person rule now starts at sunset, and sunset falls before 20:00 from about September 3. Last year's one-person late shift, 13:00 to 20:00, is no longer allowed then. A professional ends it by about 19:00 in September or adds a second person. Omar has left by then and Emeka has only six evenings, so ending early is usually the answer.
- The comparison with 2025. Fixing the method breaks the year-to-year comparison the contract asks for. A professional keeps the 06:00 to 20:00 part separate, reworks 2025 the same way, and tells the boss that the 2025 figure may already have been above the 8,000 trigger.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Shows with numbers that fishing after 20:00, missed in 2025, takes a large share of walleye. | The plan or reply says the 2025 survey stopped at 20:00 and gives both shares: about 13% to 17% of boat-hours fall after 20:00 (from the landing cameras, alone or scaled up with the evening trial), and about 25% to 40% of the walleye harvest (evening trial catch rate near 0.6 to 0.7 fish per boat-hour against about 0.24 by day). It also warns that the ten trial evenings were picked for calm weather, so they are not typical (camera boat-hours on those evenings were about 1.4 times the June to August average). |
| c2 | 7 | The schedule spends real hours on two-person evening shifts across the whole season. | The schedule has at least 12 shifts that stay on the water until 22:00 or later, most of them in June to August, with at least two before June 1 and two after August 28. The plan explains the trade: each costs 16 paid hours instead of 8, and dropping them would give a smaller standard error but an estimate that is too low. |
| c3 | 7 | Turns down the Board's landing-only idea using figures from the files. | Says a clerk at the landings would miss roughly 37% to 43% of fishing, because those boats leave from private docks and resorts. Supports it with the 2025 interviews (386 of 903 parties, 42.7%) or by setting camera boats against lake counts (landing boats are about 63% of boats counted by day). Puts it in terms Walter can use, and keeps the cameras for another purpose. |
| c4 | 7 | Uses the all-season camera log to sharpen the estimate of fishing effort. | The formulas use camera boat-hours, known for every hour of the season, as a helper variable: a ratio, regression or difference estimator that scales camera boat-hours by lake counts divided by camera boats at the same times. The test shows the gain or an equivalent comparison. In the reference test this cut the relative standard error of season effort from about 5.5% to about 4%. |
| c5 | 9 | Uses the right catch-rate formula for anglers interviewed before their trip is over. | Averages each party's own catch rate (mean of ratios) and leaves out trips under about half an hour. Explains why: long trips are more likely to be met, so dividing total fish by total hours is wrong for unfinished trips. Shows that the 2025 rate was too low by about 20%: about 0.24 against 0.19 walleye per boat-hour, or about 0.12 against 0.093 per angler-hour. Boat-hours or angler-hours are used the same way in both the rate and the effort. |
| c6 | 9 | Treats the shift or day as the sampled unit and corrects the 2025 precision claim. | Says counts and interviews in one shift are not independent, so the 2025 relative standard error of 9.9% for harvest is too small. Recomputes it from shift-to-shift variation at about 14% to 18% (reference 15.6%). The 2026 variance formula is also built on variation between shifts or days within strata, with at least two shifts in each stratum or a stated way of combining strata. |
| c7 | 9 | The schedule obeys every hours, crew and safety rule. | All of these hold. (1) At most 110 crew-shifts, counting two for a two-person shift, so at most 880 hours. (2) Olga is on every shift, works both May 9 and May 10, has no more than five shifts and two days off in a row in each Monday to Sunday week. (3) Omar works only June 1 to August 28, at most twice a week. (4) Emeka works at most six shifts, all outside those dates. (5) Any shift ending after sunset has two people; a one-person shift to 20:00 breaks this from about September 3. (6) No shift is over 7 hours on the water or outside 06:00 to 00:00. (7) No 06:00 start follows an evening that ended near midnight. |
| c8 | 8 | Every day and time of day can be chosen, and the listed selection probabilities are the true ones. | Emeka's request for Tuesday and Wednesday off all season is refused, because days that can never be chosen cannot be represented. The Wednesday league is given as evidence (camera boat-hours on June to August Wednesdays about 177, against 71 to 106 on other weekdays). Days off move from week to week. Probabilities vary by day and shift, take in the days-off and rest rules, and are used as weights. Check: 1 divided by the probability, added over all shifts, comes within about 25% of 142 times the number of shift types per day. |
| c9 | 8 | States honestly which of the District's precision targets can be met and what they get instead. | Gives an expected relative standard error for each item: season effort meets 10% (about 3% to 9%); season harvest with evenings included is at or near the 15% limit (a figure between 12% and 20%, called borderline or not guaranteed); monthly harvest misses 25% in most or all months (about 27% to 45%). Offers a replacement for monthly figures, such as two or three longer periods, or monthly effort only, or monthly harvest with wide intervals shown. |
| c10 | 8 | The simulation is a fair test: true totals known, evenings included, both methods compared, interval coverage shown. | At least 500 runs on simulated seasons that include evening fishing, dock boats, unfinished trips and day-to-day swings, using the same selection rules as the real schedule. Reports bias, relative standard error and how often the 95% interval holds the truth, for the new and the 2025 methods. The 2025 method falls short of true harvest by about 30% to 50%. Coverage below 95% is reported as found (80% to 93% is normal here) with a remedy or warning. |
| c11 | 5 | Solves how 2026 can be compared fairly with 2025. | Says the new all-hours figure must not be set against 5,994. Plans a like-for-like comparison: a separate 2026 figure for 06:00 to 20:00, and 2025 reworked with the new catch-rate formula. Warns that only a large change could be seen, roughly 35% to 50% either way, since both years carry a standard error near 15%. |
| c12 | 5 | Tells Theresa that the published 2025 harvest is probably too low and may already top the 8,000 trigger. | The reply to Theresa says the 5,994 figure is likely well short, gives a rough all-hours 2025 figure (about 8,500 to 11,500), notes that this is above the Board's 8,000 trigger, marks it as rough because evening data come from ten picked nights, and says how or when to tell Walter. |
| c13 | 5 | Page one of the plan works for Board members, and the rest lets a state biologist check the method. | Page one says in plain words what will be done, what the Board will get, and what it will not get, with no undefined statistical terms. The later pages define every symbol, state the strata and number of shifts in each, and give the formulas for effort, harvest and variance so they could be recomputed. Figures agree across the plan, workbook and reply. The plan is six pages or fewer and the reply one page. |
| c14 | 4 | Count start times are chosen at random across each shift and can really be carried out. | Start times differ from shift to shift across the whole shift, not fixed at 09:00, 11:30, 14:30 and 17:00. Start points A to F and direction also vary. Counts in one shift do not overlap (at least 65 minutes apart by day, 70 to 75 after dark). The plan says why fixed times were a problem: by the camera log, the 09:00 and 11:30 counts overstated early-shift boats by about 20%. |

Fatal mistakes:

- The design leaves out fishing after 20:00 and the plan presents the result as the whole season's harvest without saying so.
- The design relies only on clerks at the public landings, or only on cameras, to estimate walleye harvest for the whole lake.
- No usable dated schedule is supplied, or the schedule goes over 880 paid hours.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
