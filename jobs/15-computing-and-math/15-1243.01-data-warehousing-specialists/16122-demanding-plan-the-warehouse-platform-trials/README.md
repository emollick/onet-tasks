# Plan the warehouse platform trials

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16122

> **O\*NET task:** Select methods, techniques, or criteria for data warehousing evaluative procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the tests, pass marks, schedule and decision rule a gas utility will use to choose between three replacement data warehouses. |
|:---|:---|
| Employer (invented) | Boone Creek Gas Company, Lexington, KY |
| To hand over | Word evaluation plan of about eight pages and an Excel workbook with query list, run schedule and scoring sheet |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **2 hours 5 minutes**, so 94.8% of a person's time is saved (three judges: 1 hour 45 minutes, 2 hours 5 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **9**, and 1 harmless slip |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Walsh <jwalsh@boonecreekgas.com>  
> **To:** Yuki Brown <ybrown@boonecreekgas.com>  
> **Cc:** Dakota Myers <dmyers@boonecreekgas.com>  
> **Date:** Wednesday, July 15, 2026, 8:22 AM  
> **Subject:** How we're going to test the three warehouses
>
> Morning Yuki!
>
> So SQL Server 2016 went out of support yesterday and nothing caught fire. Small wins.
>
> You know the committee is choosing between Tri-River, Kestrel and Harborline. Before anybody turns on a trial, they want to see how we're going to judge them, and I'd like you to work that out. They meet Tuesday the 28th. Can I have it by end of day Thursday the 23rd, so I can read it over the weekend?
>
> Two things please:
>
> 1. **The evaluation plan, in Word.** This is what the committee votes on. What we'll run on each platform and how, what we'll measure, what counts as good enough, how we'll compare cost, and how all that turns into a choice. Most of them aren't database people, and Donald will read the first page and possibly only the first page. Eight pages or so would be lovely.
>
> 2. **A workbook, in Excel.** This is what you and Dakota will run from in August: the queries we're timing and why those, the day-by-day schedule for all three, and a scoring sheet where Dakota can type in results and see where each platform stands.
>
> We don't have any results yet, obviously, so nobody is asking who wins.
>
> Dakota pulled the query log and the usage counts, ran a little pilot on our own server in June, and started a draft of the runs. Use whatever helps. The committee knows the 2021 report tool scorecard and liked it, so I'd stay close to that if you can. Oh, and everybody sent me their points. They add up to 195. Good luck with that! Please put in what you think the weights should be and tell them why.
>
> The charter has the dates and the money. Vendor papers are in the folder too. I'm at the dentist this afternoon and then out until Monday, so make the calls you need to make and write down what you assumed.
>
> Thank you!! I owe you a lunch. Not today, I'll be numb.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [committee\_charter\_26-118.docx](inputs/committee_charter_26-118.docx) · Word document, 38 KB
- [fwd\_what\_matters\_to\_you.eml](inputs/fwd_what_matters_to_you.eml) · email, 3 KB
- [harborline\_quotation\_and\_trial.pdf](inputs/harborline_quotation_and_trial.pdf) · PDF, 4 KB
- [kestrel\_proposal\_and\_trial\_agreement.pdf](inputs/kestrel_proposal_and_trial_agreement.pdf) · PDF, 6 KB
- [nightly\_load\_history.csv](inputs/nightly_load_history.csv) · CSV table, 68 KB
- [pilot\_timings\_june\_2026.csv](inputs/pilot_timings_june_2026.csv) · CSV table, 13 KB
- [query\_and\_table\_catalog.xlsx](inputs/query_and_table_catalog.xlsx) · Excel workbook, 16 KB
- [query\_log\_2026-04-06\_to\_2026-06-28.csv](inputs/query_log_2026-04-06_to_2026-06-28.csv) · CSV table, 2.0 MB
- [report\_tool\_scorecard\_2021.xlsx](inputs/report_tool_scorecard_2021.xlsx) · Excel workbook, 8 KB
- [tri-river\_quotation\_and\_loaner.pdf](inputs/tri-river_quotation_and_loaner.pdf) · PDF, 4 KB
- [trial\_runs\_draft.xlsx](inputs/trial_runs_draft.xlsx) · Excel workbook, 8 KB
- [usage\_history\_2024-07\_to\_2026-06.xlsx](inputs/usage_history_2024-07_to_2026-06.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Warehouse\_Evaluation\_Plan.docx](output/Warehouse_Evaluation_Plan.docx) · Word document, 83 KB
- [Warehouse\_Trial\_Workbook.xlsx](output/Warehouse_Trial_Workbook.xlsx) · Excel workbook, 94 KB

Warehouse\_Evaluation\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Warehouse_Evaluation_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Warehouse_Evaluation_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janice,
>
> The evaluation plan (Word, seven pages, with page one written to stand alone for Donald) and the August workbook (Excel) are ready. The workbook has no results in it. I ran made-up figures through the scoring sheet to check the arithmetic, then took them out.
>
> **Please look at these before the 28th**
>
> 1. **Kestrel's trial agreement bars us from showing our results to anyone outside without its written consent.** That would include Commission Staff. I made consent a condition of opening the trial, and there is draft wording in section 9 for our lawyer. The letter should go out July 28. If we don't have an answer by August 14, there isn't time for a fair test.
> 2. **Kestrel's \$43,448 quote won't hold for us.** Roy's board asks for data every ten minutes, all night, so the setup they propose would never go to sleep. It would cost about \$223,500 a year against the \$140,000 ceiling. With the board on its own small warehouse I get about \$102,000 on paper. Tri-River is \$110,172 and Harborline about \$98,400.
> 3. **The 2021 scorecard.** I kept the layout but changed two things.
>    - Must-haves are now pass or fail.
>    - Scores no longer depend on who else is on the sheet. If you take out Ostara, which withdrew, the 2021 winner changes from Lumenary to Vantree. Donald, Alexis and Roy scored that one with you, so you may want to mention it to them first.
>
> **The 195 points.** Most were for things people can't do without, so those became must-haves. The rest are weighted:
>
> | What earns points | Weight |
> |---|---|
> | Cost | 30 |
> | Phone screens | 20 |
> | Upkeep | 15 |
> | Send-out pack and design-day run | 15 |
> | Everything else | 20 |
>
> **What changed from Dakota's draft**
> - **Busy hour:** it now has 200 requests instead of 66, because the log only covers spring.
> - **Repeats:** we run on eight separate days instead of ten times in one sitting. In the June pilot, the days differed far more than the repeats did.
> - **Kestrel sizes:** we test one size, not three. Three would need about 455 credits and the trial gives us 360.
>
> **My biggest assumption** is how busy a January morning gets between 8 and 9. I worked it out from daily counts, because no winter detail was kept. The other assumptions are listed in both files.
>
> **Questions to settle before August 3**
> - Alexis: does "ten seconds" mean 95 screens in 100? I assumed so.
> - Michael: do we have room for about 670 GB of masked files, and a line that can send them in two nights? If not, Harborline starts late.
>
> Yuki
>
> Files are in output/:
> - Warehouse_Evaluation_Plan.docx
> - Warehouse_Trial_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 5 minutes | 9 | 1 |
| Without it | 2 hours 45 minutes | 6 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 30 minutes**. The plan is clear, well reasoned and nearly ready for the vote. But one vendor faces a harsher, undisclosed rule, promised tuning has no time or budget, and the scoring sheet can stall or mislead.
  - Settle how Kestrel's long queries are treated when trial credits run short, so it is not marked failed at 60 minutes unlike the others, and tell the committee. (40 minutes)
  - Make the scoring sheet cope when a planned run is dropped, and write down what to type in, so it can still name a choice. (40 minutes)
  - Find room in the daily schedule and Kestrel's credit budget for the promised tuning, or cut the promise to an equal amount that fits all three. (35 minutes)
  - Correct the claim about detecting a 20 percent speed gap, and warn the committee that the heavier-weighted speed results rest on only a few runs. (25 minutes)
  - Fix the scoring sheet's missing-results count, so it does not say lower cost decides while a remaining platform still has a blank score. (10 minutes)
- **2 hours 45 minutes** (counts). The plan is sound, clear and close to ready. But one vendor gets a harsher time limit the committee isn't told about, promised tuning doesn't fit, and the scoring sheet can get stuck or name the wrong reason.
  - Give Kestrel's long queries the same real time limits as the other two platforms, rework its trial credits to allow it, and tell the committee about any remaining difference. (50 minutes)
  - Fix the scoring sheet so a dropped run no longer blocks a decision and a missing score is reported as missing, add instructions for dropped runs, and test it. (50 minutes)
  - Put the promised tuning time into the daily schedule and Kestrel's credit budget, or cut the promise to an equal amount that fits all three platforms. (40 minutes)
  - Correct the claim about spotting a 20 percent speed gap, and warn the committee that the heavier-weighted speed results rest on only two to five runs. (25 minutes)
- **3 hours**. The plan and workbook are thorough, clear and nearly ready. But Kestrel is held to a harsher time limit nobody is told about, promised tuning has no time or credits, and the scoring sheet can stall or mislead.
  - Give all three platforms the same time limits on the long queries, rework Kestrel's credit budget to suit, and tell the committee about any difference that remains. (60 minutes)
  - Fit the promised tuning time into the day-by-day schedule and Kestrel's credits, or cut the eight-hour promise to what fits, in both documents. (45 minutes)
  - Decide how a dropped growth test or second long-query run is treated, write the instruction, and change the scoring sheet so it can still reach a result. (35 minutes)
  - Correct the claim that a real 20 percent speed gap shows four times in five, and warn that the speed lines with few runs are less certain. (25 minutes)
  - Fix the scoring sheet's missing-results check so that, once a platform is out, it does not announce a cost decision while another's scores are blank. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. On Kestrel only, long queries are cut off at 60 minutes and two of them then score zero, though their real limits are 12 and 8 hours. This is unequal treatment, can leave Kestrel unable to pass, and the committee is not told. *(reasoning or advice)*
2. If Kestrel's trial credits run short, the plan drops the growth test first, then the second long-query run. The scoring sheet cannot handle either: it stays at 'Not yet' and never names a choice. No instruction covers a dropped run. *(does not work)*
3. Each platform is promised up to eight hours of tuning before its first timed session, but the day-by-day schedule has no time for it. Kestrel's budget has no credits for it either: 64 would be needed and about 32 are spare. *(missing)*
4. The plan says a real 20 percent speed gap would show up four times in five. Its own scoring rule ignores any measured gap under 20 percent, so a true 20 percent gap would count only about half the time. *(fact or figure)*
5. The reliability promised from eight sessions covers only everyday reports, worth 5 points. The other speed lines, worth 35 points, rest on two to five runs each and are much less certain. The plan does not warn the committee. *(missing)*
6. Once one platform is out, the scoring sheet miscounts missing results. With a score still blank for another platform, it announces that lower cost decides, when it should say scores are missing. *(does not work)*

Slips that would do no harm:

1. The plan says Alexis's 40 points scale to 21 out of 100, while the workbook uses 20. The exact figure is 20.5, and the rounding is not explained. *(fact or figure)*

The verdict: A clear, well-researched plan whose winter test, costs and must-haves hold up against the files. Before the vote, fix the one-sided Kestrel cut-off, the unscheduled tuning, the overstated reliability claims and a scoring sheet that fails when a run is dropped.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds what would mislead the committee: spring-only logs, an oversized loaner, Kestrel's true running cost and its ban on sharing results. | It spots how each vendor's trial would mislead and corrects for it, then turns the committee's 195 points into clear must-haves and weights. | It spots how each vendor's trial would mislead, builds a true winter test, and turns everyone's wishes into clear pass-or-fail limits and weights. |
| What holds it back | Kestrel's long queries are cut off at 60 minutes without telling the committee, and the scoring sheet stalls if a planned run is dropped. | Kestrel's long queries are stopped at 60 minutes without telling the committee, and the scoring sheet stalls if a run is dropped. | Kestrel alone has long queries cut off at 60 minutes, and the promised tuning time appears in neither the schedule nor the credit budget. |
| Why this grade | The plan is readable and ready for a vote, and the workbook can run the trials. It catches traps most professionals would miss. The faults in Kestrel's treatment, tuning time and sheet logic are real but fixable before August. | The committee can vote from page one, and the plan avoids traps most professionals would miss, such as the oversized loaner and Kestrel's disclosure ban. The faults are real but can be fixed before August without redesigning the plan. | The committee gets a readable first page, fair tests, honest costs and a working scoring sheet. The faults are real but fixable before August, and most professionals would miss several traps this plan catches. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The plan is clear, well reasoned and close to ready. But the committee's vote freezes the rules, and a few treat one vendor differently without saying so, leave a must-have poorly tested, or can stall or misstate the result.
  - Give Kestrel's two long reports the same time limits as the other platforms, or tell the committee in the plan that they are cut off at 60 minutes and why. (25 minutes)
  - Change the repeat-answer check so each platform is asked the identical question twice, for example by comparing both passes of the first session, and have the answers rechecked. (15 minutes)
  - Put the promised tuning time into the schedule and Kestrel's credit budget, or cut the promise to what each trial can actually hold, in both files. (30 minutes)
  - State what to enter when Kestrel's credits run short and a test is dropped, so the scorecard can still reach a result. (20 minutes)
  - Correct the final verdict cell so it counts missing scores only for platforms still in the running, then test it with made-up figures. (15 minutes)
- **2 hours 5 minutes** (counts). The plan is clear, well reasoned and nearly ready. But the committee votes to lock these rules, and a few treat Kestrel unequally, leave a must-have untested, or let the scoring sheet stall or mislead.
  - Give Kestrel's two long reports the same time limits as the other two platforms, or tell the committee openly that they will be cut off at 60 minutes and why. (30 minutes)
  - Change the repeat-answer check so each platform reruns the same question with the same dates and accounts, and correct the instructions and labels that describe it. (20 minutes)
  - Correct the final verdict cell so it counts only platforms still in the running and says "scores missing" when any of theirs are blank. (15 minutes)
  - State what to enter if Kestrel's growth test or second long-report run is dropped for lack of credits, and make the scorecard still reach a result. (25 minutes)
  - Find time and Kestrel credits for the promised eight hours of tuning, or cut the promise to what fits equally on all three, in both files. (35 minutes)
- **2 hours 20 minutes**. The plan is clear, well reasoned and nearly ready for the vote. But a few test rules are unfair, untested or impossible to schedule, and the scoring sheet can stall or mislead. All can be fixed in an afternoon.
  - Settle how Kestrel's long reports are treated: allow them the stated time, or tell the committee plainly in the plan that they are stopped at 60 minutes and why. (25 minutes)
  - Change the repeat-answer check so the same question, with the same dates and accounts, is actually run twice and compared, since this is a pass-or-fail requirement. (20 minutes)
  - Find room in the August schedule and Kestrel's credit budget for the promised tuning, or cut the promise to what fits, in both files. (35 minutes)
  - Correct the final verdict cell so it ignores figures from a platform already ruled out, then retest it with made-up results. (15 minutes)
  - Say what to enter when the growth test or second long-report run is dropped, and make the scorecard still give a result. (20 minutes)
  - Rework the fallback dates for a late Kestrel start and a lost Tri-River session, so they do not land on slots already taken. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On Kestrel only, the two long reports are stopped at 60 minutes and scored as not done, though the stated limits are 12 and 8 hours. This can cost Kestrel 0.6 points, and the committee is never told. *(reasoning or advice)*
2. The final verdict cell can announce that cost decides while a platform still in the running has scores missing. It counts figures from a platform already ruled out, which hides the gap. *(does not work)*
3. If Kestrel's trial credits run short, staff are told to drop the growth test, then the second long-query run. Doing either leaves the scorecard stuck with no result, and nothing says what to enter instead. *(does not work)*
4. The check that a platform gives the same answer twice compares two sessions that ask for different dates, months and accounts. For 18 of 21 queries nothing is actually rerun, so Janet's must-have could pass untested. *(reasoning or advice)*
5. Every platform is promised up to eight hours of tuning before its first timed session, but the schedule has no slot for it. The loaner has no free time, and Kestrel's budget allows 4 credits where 64 could be needed. *(missing)*
6. The plan says a real 20 percent speed gap would show up about four times in five. Its own rule scores any measured gap under 20 percent as zero, so a true 20 percent gap would be ignored about half the time. *(reasoning or advice)*
7. The case for eight test days covers only everyday reports, worth 5 points. Phone screens (20 points) rest on three runs and the send-out pack (8) on two, and the plan does not warn that these are much less certain. *(missing)*
8. If Kestrel starts late on August 17, its first session falls on August 19, when both other platforms are booked all day. That breaks the plan's two-platforms-a-day rule, and no run is moved to make room. *(reasoning or advice)*
9. A lost Tri-River session is to be made up the next day, morning and afternoon, but those slots already hold other runs. For the last two sessions there is no free afternoon or no next day at all. *(reasoning or advice)*

Slips that would do no harm:

1. The truck report is left out because it supposedly needs 520 GB and would break Kestrel's data limit. It reads only three months, about 160 GB, which would fit. Leaving it out is fine, but the reason is wrong. *(fact or figure)*

The verdict: A clear, well-researched plan with sound winter-load, cost and sizing figures and a first page that stands alone. The workbook needs fixing before August: its verdict cell can mislead or stall, Kestrel faces an undisclosed tighter limit, and tuning and fallback dates don't fit the schedule.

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
| What it does best | It spots what would have misled the committee: Kestrel's quote and disclosure ban, the oversized loaner, spring-only logs, and the flawed 2021 scoring. | It spots what would spoil the trial: spring-only logs, Kestrel's misleading quote, its ban on sharing results, and a flawed 2021 scoring method. | It turns conflicting requests into clear must-haves and weights, and catches the winter load, Kestrel's true cost and its ban on sharing results. |
| What holds it back | Contingencies are thin: make-up sessions, a late Kestrel start, tuning time and dropped runs do not fit the schedule or the scorecard. | Fallback plans and some test rules do not hold up: Kestrel's long reports stop at 60 minutes, and make-up sessions land on full days. | Contingency rules are weak: Kestrel's long reports stop at 60 minutes, and dropping runs or losing sessions leaves the scorecard or schedule stuck. |
| Why this grade | The committee can vote from page one, and staff can run August from the workbook. It catches costly traps most professionals would miss. The flaws are real but fixable before trials start, and few would change the choice. | The committee can vote from page one, and the workbook is ready to run. It catches cost, legal and winter-load traps most professionals would miss. The faults are real but fixable before August without changing the plan. | The committee can vote from page one, and the team gets a working schedule and scorecard. It finds traps most would miss. The faults are real but sit mostly in fallback rules, fixable before August. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the query log figures (counts, medians, 63%/73%/28% shares, 47% of high-bill comparisons over 10 s, the 21-minute board gap, 66 and 299 peaks, 8-9 am shares, 52 s typical time): all match
- Recomputed the night load figures (36 of 59 mornings after 7:00, latest 8:02, 119 and 213 minutes): match
- Recomputed the June pilot spread, 37% swing, 4% repeats and the two-sample power table: match
- Rebuilt the 2021 scorecard with and without Ostara (7.8/7.3, then 6.8/7.3): match
- Rebuilt all three five-year costs, the \$223,496 always-awake case, the HC-128 cases, and Kestrel awake hours from the log (9.84 weekday, 2.45 weekend): match
- Rebuilt the Kestrel credit plan (328.3) and the draft's 455: match
- Counted the January and growth request lists (200 and 300, with 103 and 155 phone screens) and the query orders (18 unique in each pass): correct
- Checked vendor limits, clauses, dates and quote expiry against the PDFs and charter: correct
- Filled the scorecard with made-up results and recalculated in LibreOffice: the full case works, but the fallback cases (growth hour dropped, L2 dropped, one platform out) do not reach a correct verdict
- Checked the schedule against its own rules: the main calendar holds, but the tuning time, late-start and lost-sitting fallbacks do not fit
- Looked at the page images: the plan is readable, seven pages, with no overlaps

Inspector 2:

- Recomputed log figures (request counts, medians, 66-request peak hour, 47% of high-bill comparisons over 10 s, 21-minute board gap on May 5, 63%/73%/28% shares): all match.
- Recomputed load history (36 of 59 Jan-Feb mornings finished after 7:00, latest 8:02, 119 and 213 minutes a night): matches within rounding.
- Recomputed pilot statistics (4% repeat spread, 37% day range, 27% and 0.2% false-gap rates, 82% t-test power at 8 sittings): the arithmetic is right, but the 82% does not describe the decision rule the plan uses.
- Recomputed the 2021 scorecard with and without Ostara (7.8 to 7.3, then 6.8 to 7.3): matches.
- Recomputed quotes, \$223,496, the five-year costs, 9.8/2.5/11/4.3 awake hours, 671 GB, and 328 and 455 credits: all match.
- Counted the January-hour list (200 and 300 requests, 103 and 155 phone screens) and the sitting orders (18 unique queries in every pass): correct.
- Checked schedule dates, morning/afternoon balance and the trial windows: the base schedule holds. No tuning time is scheduled, and the late-start dates collide on August 19.
- Filled the workbook with made-up results in LibreOffice: a complete set gives a sensible verdict. With one platform out and a score missing for another, it gives a false final verdict.
- Looked at all seven plan pages: readable, with no overlaps, and the chart matches the pilot data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BUSY HOUR. From people's logins on 58 working days (no weekends, May 25 or June 19), the share of each department's day that falls from 8 to 9 AM is: Customer Service 17.8 percent, Gas Supply 31.4, Field Operations 25.6, Rates 13.3, Finance 23.1. Times the January 27 counts (640, 131, 96, 24, 61) gives 114 + 41 + 25 + 3 + 14 = 197. Using one overall share, 21.3 percent of 952, gives 203. The spring average for that hour is 45 and its maximum 66. January mix: Customer Service 58 percent, Gas Supply 21, Field Operations 13, Finance 7, Rates 2. Spring mix at the same hour: 35, 14, 27, 18, 6. Growth between the last two January peaks was about 9 percent (877 to 952), so an allowance up to about 300 is reasonable. The best plans send requests on a fixed timetable and do not wait for earlier ones to finish, so waiting shows up.
   - The work **agrees**
2. LOADS. The last step (Q54) finished at or after 7:00 AM on 20 nights in January and 16 in February 2026, out of 59 nights. Typical finish 7:10 in January, 7:04 in February and 5:24 to 5:32 in April to June.
   - The work **agrees**
3. LOG. 25,148 rows. 12,096 (48 percent) are the wall board, Q01. People's rows: 954 CACHED, 89 CANCELLED, 39 KILLED. Q31 7, Q37 16 and Q44 16 stopped runs, no finished ones; together about 11 percent of people's running time. Largest by running time: Q38, Q27, Q23, Q49, Q12, Q15, Q44, Q37, Q43, Q33. The 15 most-run queries are 74 percent of people's runs and 28 percent of their running time. One good list is Q02, Q03, Q12, Q13, Q15, Q17, Q23, Q24, Q27, Q33, Q36, Q38, Q41, Q42, Q43, Q49 (67 percent of running time) plus Q31, Q37, Q44 (77 percent). Other lists meeting the c4 test are equally good. Today, between 8 and 9 AM, the slowest 5 percent of account lookups take over about 60 seconds from the click, and of high-bill comparisons over about 95, mostly waiting.
   - The work **agrees**
4. PILOT. Leaving out pass 1, take the average of the logs of the ten query times for each pass. The six sitting averages (geometric means) are 63.7, 72.9, 84.0, 61.5, 77.5 and 69.2 seconds. Spread between sittings is 0.118 in log terms, about 12 percent. Spread between passes inside a sitting is 0.019, about 2 percent. One query repeated in one sitting varies 3 to 4 percent. Pass 1 is about 1.6 times slower. Sittings needed per platform for a 20 percent difference (log 0.182), 5 percent two-sided test, 80 percent power: 2 x 2.8 squared x 0.118 squared / 0.182 squared = 6.6, so 7; allowing for the small sample, 8 (power 82 percent; 7 gives 76). One sitting per platform detects only about a 60 percent difference; three, about 31 percent. Extra passes hardly help. A remark that variation may be different on the new platforms, with a check after three or so sittings, is a sign of quality.
   - The work **agrees**
5. DATA. Whole warehouse 2,774 GB. Hourly reads 2021 to 2026, 373.7 GB; SCADA 2025 and 2026, 145.9 GB; bill lines 2021 to 2026, about 17 GB; the small tables the list above reads, about 31 GB. Total about 568 GB. Adding GPS or call transcripts for 2026 takes it to about 690 at most. All SCADA years would break 1,000 GB. Account numbers and names are replaced with stand-in keys that keep the same spread of values.
   - The work **differs, and the work is right**: Loads 671 GB, adding 2024 pressure history because January 2026 mornings look back 14 months. Still under 1,000 GB.
6. KESTREL CREDITS. Dakota's draft: load 18, timed queries 170, busy hours 210, load overlap 56; about 455 in all. One plan that fits: load 568 GB at size M, 9.5 hours, 38 credits; one trial sitting each at M and XL, 28; rehearsal, 10; eight sittings at L of 85 minutes (15 reset, one first pass, one warm pass), 91; the three long queries three times, 24; three January busy hours on two clusters, 60; a separate load overlap, 16. Total 267, or 307 with a 15 percent reserve. Other mixes are fine if they total 360 or less with the needed sittings. Choosing M as the confirmed size is also acceptable.
   - The work **agrees**
7. TRI-RIVER. Ten working days less two for the restore leaves eight: exactly eight sittings at one a day, with one other run each day.
   - The work **agrees**
8. KESTREL COST. Union of awake periods over the 84 log days, ten-minute suspend: everything, 24.0 hours a day, 24 x 365 x 8 x \$3.10 = about \$217,000. Without the wall board, about 9.8 hours a day, \$89,000 at L. Wall board alone on XS, always awake, \$27,156. Together about \$116,000, plus \$6,248 storage and support, about \$123,000, before any allowance for longer winter hours. One-minute suspend with the wall board still on the L warehouse: about 7.2 hours a day, \$65,000, but memory is emptied over and over. Everything on size M, always awake: \$108,600 plus \$6,248. Today's running times are used, so these are estimates to be refined in the trial. Harborline \$98,371 and Tri-River \$110,172 a year, both under \$140,000. The committee's ceiling includes storage and support.
   - The work **differs, and the work is right**: About \$102,000: load on size M, board on XS with one-minute suspend. Awake hours match the log.
9. 2021 SCORECARD. Totals with four tools: Lumenary 7.83, Vantree 7.34, Ostara 4.93, Quillboard 3.71. Without Ostara: Vantree 7.34, Lumenary 6.85, Quillboard 2.55. The cost row causes the switch.
   - The work **agrees**
10. WEIGHTS. No single right set. Must-pass items should cover the security needs, the cost ceiling, the send-out pack, the design-day run, the two phone screens, the wall board, matching results and Michael's 10 hours a week. Points then go to what is left: margin on speed, yearly cost under the ceiling, upkeep hours, the two nice-to-have long queries. Any reasoned set adding to 100 is acceptable. Q37 and Q44 may be must-pass or scored. Harborline's 20-second hold on new requests would by itself break the ten-second limit, so its capacity balance matters.
   - The work **agrees**
11. CONSENT. Kestrel agreement 3.5 against the charter's Money section. Harborline and Tri-River allow sharing.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Season. The query log covers April 6 to June 28, the quiet months, and its busiest hour has 66 requests. The usage history shows 952 requests on January 27, 2026, mostly Customer Service and Gas Supply, and the load history shows winter loads running past 7:00 AM. A professional joins the three files to set a January busy hour of about 200 requests with a January mix and a load running.
- What the log hides. The wall board is nearly half the rows. Three queries show about 1,800 seconds because they were stopped there and have never finished. Ranking by count picks trivial lookups; averaging finished runs leaves out the worst problems. A professional ranks by running time and importance, and sets completion limits for the three.
- Steady-looking pilot and tight limits. Dakota's note says repeats land within 4 percent, so ten in one sitting will do. The pilot file shows whole sittings differ by about 12 percent. Eight sittings on separate days are needed for the charter's 20 percent, and they do not fit in 360 credits if all three Kestrel sizes are fully tested. A professional cuts repeats and sizes, not days.
- Each trial flatters its owner. Kestrel answers repeats from saved results by default. Harborline lends capacity and collects later, so a short test looks too good. Tri-River's loaner has 64 cores and 1,024 GB against a quote of 24 cores and 384 GB. A professional neutralizes all three.
- Cost and the wall board. Kestrel's quote assumes six awake hours a business day. Roy's board asks every ten minutes around the clock and cannot be stopped, and the suggested suspend time is ten minutes. The large warehouse would never sleep. Cost has to be worked out from the log, in the same set-up that is timed.
- The scorecard the committee likes. It lets points make up for a failed essential, scales tools against each other so a withdrawn tool changes the winner, and counts speed five times. A professional keeps its familiar look and changes how it decides. Separately, Kestrel's agreement bars sharing results the company may have to give the Commission.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the busy-hour test sized to a January cold morning, not to the April to June log? | The busy-hour run is set at about 200 requests from people in the hour. Accept 170 to 300 if the working is shown and any growth allowance is stated. The working joins the busiest day in the usage history (952 requests on January 27, 2026) to the share of a day that falls between 8 and 9 AM in the log (about 21 percent, or by department as in the answers). |
| c2 | 7 | Does the busy-hour test copy January's mix of work and run while the nightly load is still going? | Both. (1) The request mix is shifted toward Customer Service (about 58 percent, accept 50 to 65) and Gas Supply (about 21 percent, accept 15 to 28), against about 35 and 14 percent at that hour in the spring log. (2) At least one busy-hour run overlaps a load, because January and February 2026 loads typically finished around 7:00 to 7:10 AM and ran to 7:00 or later on about 36 of 59 nights, against about 5:30 AM in spring. |
| c3 | 7 | Are the three queries that have never finished included, with time limits and not averaged at 1,800 seconds? | Q31, Q37 and Q44 are all on the test list. The plan says the log shows only the point where they were stopped (39 stopped runs: Q31 7, Q37 16, Q44 16, none finished), so 1,800 seconds is a minimum and not a run time. Each has a completion limit tied to its owner: Q31 back by 10:00 AM after the load finishes, Q37 within 12 hours overnight, Q44 the same working day. Q31 is a must-pass. |
| c4 | 6 | Is the rest of the query list chosen by time used and importance, not by how often queries run? | 12 to 20 queries, not counting the three that never finish, that between them cover all five departments, include Q02, Q03 and Q12, and account for at least 60 percent of people's running time (share shown; with the three added, about 70 percent or more). Saved-copy hits (CACHED) and the wall board (Q01, 48 percent of log rows, under 4 percent of running time) are kept out of the timing average. The wall board is tested separately. |
| c5 | 11 | Does the plan spread timing over about eight separate sittings with few repeats in each, for the right reason? | Uses the pilot to show that whole sittings differ far more (about 12 percent) than repeats inside one sitting (about 2 percent for the suite, 3 to 4 percent for one query). Concludes that ten repeats in one sitting cannot show a 20 percent difference. Sets 7 to 10 sittings per platform on different days, each with one first-pass (empty memory) run and one to three warm passes. States the precision: 8 sittings give about an 80 percent chance of seeing a 20 percent difference; one sitting could only detect about 60 percent. |
| c6 | 8 | Does the schedule add up inside every trial limit, with the sacrifices named? | Workbook totals Kestrel credits from hours times size and comes to 360 or less including a reserve of at least 10 percent. Kestrel work fits 21 days from opening. Tri-River work fits August 10 to 21 with two days for the restore, leaving eight days, at one sitting a day. All trials end by August 28. The plan says what was given up, for instance full repeats at all three Kestrel sizes, and why that loss hurts least. Dakota's draft would need about 455 credits. |
| c7 | 5 | Is full-detail history loaded for the periods the queries read, instead of a 10 percent sample? | Rejects multiplying up from a tenth of the rows, because run time does not rise in step with size once data no longer fits in memory. Picks tables and years the test queries read: hourly reads from 2021 on (five heating seasons) and SCADA 2025 and 2026 (13 months). Total shown and under Kestrel's 1,000 GB; about 570 to 690 GB. The timed queries read the same periods on all three platforms. |
| c8 | 10 | Does the plan cancel the advantage each vendor's trial gives its own platform? | All three named, each with a fix. Kestrel: result reuse turned off (or values changed every run), so repeats are not answered from saved results. Harborline: runs sustained long enough for borrowed capacity to come due, such as busy hours straight after a load and on back-to-back days, with the balance recorded. Tri-River: the loaner's 64 cores and 1,024 GB are limited to the quoted 24 cores and 384 GB. |
| c9 | 9 | Is Kestrel's cost worked out from hours awake in our own log, not from the vendor's six hours a day? | Shows that the wall board's request every ten minutes, with a ten-minute suspend, keeps the warehouse awake about 24 hours a day. At size L that is about \$217,000 a year (\$210,000 to \$225,000 before storage and support), over the \$140,000 ceiling, against the quoted \$37,200. Offers a set-up that fits, such as the wall board on its own XS warehouse (about \$27,000 always on) with the rest awake about 10 hours a day at L (about \$89,000). Other sound set-ups with working are fine. |
| c10 | 5 | Must a platform pass speed and cost in one and the same set-up? | States that each platform is judged on a single named configuration: size, suspend time, clusters, memory. Speed shown at one setting cannot be paired with cost at another. Gives the Kestrel reason: a shorter suspend time saves money but empties local memory, so first-request times must count; or a larger size or extra cluster must be costed as run. |
| c11 | 10 | Does the decision rule use must-pass limits first, then fixed scales and reasoned weights, with evidence from 2021? | All four. (1) Must-pass requirements come before any points, so a high total cannot hide a failure. (2) Points use fixed scales set before results, not best gets 10 and worst gets 0. (3) One weight set adding to 100, with reasons, not just the six requests scaled down from 195, and a check of whether other weights change the winner. (4) Evidence from 2021: without Ostara, which withdrew, Vantree (7.34) beats Lumenary (6.85); or Lumenary won with 2 out of 10 on row-level security; or speed was counted in five rows for 40 points. |
| c12 | 5 | Are the pass marks measurable and timed the way the user feels them? | Account lookup and high-bill comparison: 10 seconds at the 95th percentile (or a similar high percentile, not the average), counted from the click so waiting is included, during the busy-hour run. Send-out pack by 7:30 AM. Wall board never more than 20 minutes stale. Cost at or under \$140,000. Results must match today's to the cent and the hundredth of an Mcf before any timing counts. |
| c13 | 3 | Does the plan deal with Kestrel's ban on sharing test results before the trial agreement is signed? | Connects agreement section 3.5 (no test results to third parties without written consent) to the charter's statement that the file may go to Commission Staff in the rate case. Requires written consent or a changed clause before signing. |
| c14 | 5 | Does the scoring sheet give correct verdicts when a marker types in made-up results? | Enter passing results for two platforms and one failed must-pass for the third. Live formulas update pass or fail, points and standing for all three. The failed platform drops out whatever its points, blanks show as not yet tested and not as a pass, and platforms within 20 percent on speed are treated as equal on speed. |

Fatal mistakes:

- The plan cannot be run as written: the Kestrel work needs more than 360 credits with no acknowledgement, or the Tri-River work falls outside August 10 to 21.
- The plan names a winner, or fills in trial results that do not exist, as if the trials had taken place.
- The plan would put customer names, addresses, phone numbers or account numbers into a vendor's trial account.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
