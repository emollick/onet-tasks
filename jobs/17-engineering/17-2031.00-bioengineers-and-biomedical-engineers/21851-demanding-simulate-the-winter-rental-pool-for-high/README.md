# Simulate the winter rental pool for high-flow units

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › demanding assignment for O\*NET task 21851

> **O\*NET task:** Develop statistical models or simulations, using statistical or modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a simulation of a medical rental fleet and tell the owner which mix of equipment and staffing best meets a winter service promise. |
|:---|:---|
| Employer (invented) | Harlem River Biomedical Services, Inc., New York, NY |
| To hand over | Simulation script(s) with run instructions, Excel workbook, and Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 46) |
| Left for a person after the AI | **75 minutes**, so 96.9% of a person's time is saved (three judges: 75 minutes, 75 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 2 hours 13 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Vasquez  
> **To:** Selam Taylor  
> **Date:** Monday, September 14, 2026, 9:12 AM  
> **Subject:** HF60 sim before Carl signs the PO
>
> Hey Selam,
>
> You've probably heard Carl is about ready to sign for 20 more HF60s. Before he does, could you build us a simulation of the HF60 pool and run this winter through it? December 1 through the end of February, with Edgecombe coming on.
>
> What I want out of it: which mix of Jeff's options gives us the best shot at the service level in the new co-op agreement, and what each one does month by month. Carl has about \$120k to spend on this, all in. If 20 units is the answer, great, tell him so. If it's something else, tell him that too, and how sure you are.
>
> Everything's in the folder: the order, unit and bench exports, Madison's turndown log, the register, Jeff's note on the options, the agreement, the Norvane stuff, Edgecombe's letter and Carl's email with his math. Use whatever software you like as long as I can rerun it here (Python or R is fine, we have both).
>
> Please send back:
>
> - The model: script(s), plus a line or two on how to run it. I'd like to be able to change the number of units or the bench setup and go again next year.
> - An Excel workbook with the inputs you ended up using and where they came from, how the model does against the last two winters, and the results for the options, by month.
> - A memo to Carl, Word, two pages tops. He'll read the first paragraph and look at one chart, so make those count. No stats talk he'd have to look up.
>
> The PO has to be at Norvane by October 2 to make the December delivery, so if I have it by the end of next week we're in good shape.
>
> Thanks! Coffee's on me.
>
> Judy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Edgecombe\_letter\_2026-09-03.docx](inputs/Edgecombe_letter_2026-09-03.docx) · Word document, 37 KB
- [FB-2026-014\_agreement\_excerpt.pdf](inputs/FB-2026-014_agreement_excerpt.pdf) · PDF, 5 KB
- [FW\_HF60\_PO.eml](inputs/FW_HF60_PO.eml) · email, 1 KB
- [Norvane\_TSB-26-04.pdf](inputs/Norvane_TSB-26-04.pdf) · PDF, 4 KB
- [Norvane\_quote\_Q-88213.pdf](inputs/Norvane_quote_Q-88213.pdf) · PDF, 3 KB
- [RE\_HF60\_winter\_options.eml](inputs/RE_HF60_winter_options.eml) · email, 3 KB
- [bench\_worklog\_20241001-20260831.csv](inputs/bench_worklog_20241001-20260831.csv) · CSV table, 443 KB
- [hf60\_asset\_register.xlsx](inputs/hf60_asset_register.xlsx) · Excel workbook, 9 KB
- [hf\_orders\_20241001-20260831.csv](inputs/hf_orders_20241001-20260831.csv) · CSV table, 121 KB
- [hf\_turndown\_log.xlsx](inputs/hf_turndown_log.xlsx) · Excel workbook, 9 KB
- [hf\_unit\_moves\_20241001-20260831.csv](inputs/hf_unit_moves_20241001-20260831.csv) · CSV table, 201 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HF60\_memo\_to\_Carl.docx](output/HF60_memo_to_Carl.docx) · Word document, 112 KB
- [HF60\_winter\_results.xlsx](output/HF60_winter_results.xlsx) · Excel workbook, 112 KB
- [model/hf60\_sim.py](output/model/hf60_sim.py) · Python code, 45 KB
- [model/inputs/bench\_worklog\_20241001-20260831.csv](output/model/inputs/bench_worklog_20241001-20260831.csv) · CSV table, 443 KB
- [model/inputs/hf60\_asset\_register.xlsx](output/model/inputs/hf60_asset_register.xlsx) · Excel workbook, 9 KB
- [model/inputs/hf\_orders\_20241001-20260831.csv](output/model/inputs/hf_orders_20241001-20260831.csv) · CSV table, 121 KB
- [model/inputs/hf\_turndown\_log.xlsx](output/model/inputs/hf_turndown_log.xlsx) · Excel workbook, 9 KB
- [model/inputs/hf\_unit\_moves\_20241001-20260831.csv](output/model/inputs/hf_unit_moves_20241001-20260831.csv) · CSV table, 201 KB
- [model/make\_workbook.py](output/model/make_workbook.py) · Python code, 23 KB
- [model/README.txt](output/model/README.txt) · text, 1 KB
- [model/results/backtest.csv](output/model/results/backtest.csv) · CSV table, 2 KB
- [model/results/chart.png](output/model/results/chart.png) · picture, 81 KB
- [model/results/inputs\_used.csv](output/model/results/inputs_used.csv) · CSV table, 3 KB
- [model/results/options.csv](output/model/results/options.csv) · CSV table, 3 KB
- [model/results/options\_by\_month.csv](output/model/results/options_by_month.csv) · CSV table, 20 KB
- [model/results/what\_ifs.csv](output/model/results/what_ifs.csv) · CSV table, 19 KB
- [model/settings.ini](output/model/settings.ini) · INI file, 3 KB

model/results/chart.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="model/results/chart.png, page 1" width="420"></a>

HF60\_memo\_to\_Carl.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HF60_memo_to_Carl.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="HF60_memo_to_Carl.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy,
>
> The model, the workbook and the memo to Carl are ready. **Twenty units isn't the answer, so please hold the PO as written.** The best shot under \$120k is 10 units plus the agency tech, the Saturday bench and the Tuesday/Thursday van, for \$108,166.
>
> | Mix | Cost | Dec | Jan | Feb | Chance all three months make 95% |
> |---|---|---|---|---|---|
> | 20 units | \$118,000 | 88% | 58% | 61% | under 1% |
> | **10 units + tech + Saturdays + van** | **\$108,166** | **99%** | **95%** | **95%** | **about 41%** |
> | 15 units + tech + van | \$126,590 | 99% | 96% | 96% | about 50% |
> | 15 units + all three | \$137,666 | 99% | 97% | 97% | about 59% |
>
> Month columns are the average share of requests delivered on time.
>
> **Why not 20:** since Norvane's April bulletin, a unit ties up the bench for 1:53 instead of 1:15, then has to dry overnight. The bench can do about 6 or 7 HF60 jobs a day, not Carl's 16, so extra units just wait in line.
>
> **How sure I am**
> - **Very sure** that 20 units alone is wrong. I ran 17 what-ifs, and the 10-unit plan led the other leading mixes under \$120k in all of them.
> - **Not sure** we make 95% even with the plan. With last winter's calls plus Edgecombe, the chance is about 67%. With calls like the winter before, it's about 2%.
> - **Against the last two winters**, the model came within about a point for each winter as a whole. Single months were off by up to 8 points.
>
> **Before October 2**
> 1. Will Carl go over \$120k? Going \$6,590 over gets about even odds, but the PO becomes 15 units.
> 2. What do Norvane's seal kits and brushes cost? Every turn now needs one of each, and the bulletin gives no price. They aren't in my costs. The plan leaves \$11,834, or about \$24 a turn.
> 3. Could Joseph and Ama start a second job during the 55-minute heat cycle? The log shows nobody does now. It's free and helps a little, but it doesn't rescue the 20-unit plan.
>
> **Please check**
> - I assumed this winter's demand is the average of the last two, plus Edgecombe.
> - I read callbacks from Madison's notes. The workbook shows how I took each line.
> - I couldn't put a dollar figure on the 8% credit because rental charges weren't in the folder.
> - The memo is dated just "September 2026", so add the day when it goes out.
>
> **To rerun it:** run `python hf60_sim.py`, then `python make_workbook.py`. Units, bench setup and dates are in `settings.ini`, and the README covers next year. The main run takes 5 to 20 minutes. Adding the what-ifs can take up to an hour.
>
> Selam
>
> Files are in output/:
> - HF60_memo_to_Carl.docx
> - HF60_winter_results.xlsx
> - model/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The simulation, costs and main advice hold up for how the bench works today. But Carl is told a free change in bench routine hardly matters, when it could make a different purchase the best one.
  - Re-run every affordable mix with the full 55-minute heat cycle freed for other jobs, not 28, and correct that row in the workbook's what-if table. (50 minutes)
  - Rewrite the memo's and cover message's claims that this free change barely helps 20 units and that the plan always wins, saying what would change the order. (25 minutes)
- **75 minutes** (counts). The main advice holds for how the bench works today. But the memo badly understates a free change in working practice that could alter which mix to buy, and Carl would be deciding on that wrong figure.
  - Re-run the test where staff do other jobs during the heat cycle, freeing the full 55 minutes and including the mixes without the agency technician. (45 minutes)
  - Correct the memo, workbook and cover message: 20 units alone could reach about 48%, and a cheaper mix without the technician could win if staff can work that way. (30 minutes)
- **1 hour 45 minutes**. The model, costs and main recommendation hold for how the bench works today. But the memo tells Carl a free change in working habits barely matters, when it could change which purchase is best.
  - Re-run the second-job-during-heat-cycle case with all 55 minutes freed, include the mixes without the agency tech, and update the What-ifs sheet. (50 minutes)
  - Rewrite the memo's "very sure" paragraph and the cover message: if the techs can overlap jobs, 20 units or a cheaper mix may match or beat the plan. (20 minutes)
  - Make reruns safe: drop or flag old What-ifs results, and keep the past-winter check on the staffing those winters actually had. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says using the 55-minute unattended heat cycle for other jobs lifts 20 units alone to only about 10%. The test freed just 28 minutes, undisclosed. Freeing all 55 gives about 48%, matching the recommended plan. *(reasoning or advice)*
2. The memo says the plan beat the others under \$120,000 every time, but mixes without the agency tech, except 20 units alone, were never stress-tested. With the full heat cycle freed, 15 units, Saturdays and van wins, 61% to 48%. *(reasoning or advice)*
3. The check against past winters uses today's staffing setting and ignores any agency tech, Saturdays, extra van or new units. Changing the bench setup, or rerunning next year after adopting the plan, gives a false check without warning. *(does not work)*
4. Following the stated rerun steps after changing a setting leaves the old What-ifs table in the new workbook, unmarked. The Summary can name one best mix while What-ifs still shows last time's results. *(does not work)*

Slips that would do no harm:

1. After a quick run of 200 winters, the rebuilt workbook still claims 2,000 simulated winters and 1,000 history runs. It should state the number actually run; the delivered workbook is correct. *(wording)*

The verdict: The model is sound and matches past winters well, and the memo clearly shows why 20 units alone fails. But it undersells a free bench change that could alter the purchase, and rerunning it next year can give stale or misleading checks.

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
| What it does best | It shows from the records that bench time, not unit count, is the bottleneck, and gives Carl a costed alternative with honest odds. | It shows the cleaning bench, not unit count, is the bottleneck, and gives Carl a costed alternative with honest odds in his first paragraph. | It shows the cleaning bench, not the unit count, is the bottleneck, and gives Carl a costed plan with honest odds in plain words. |
| What holds it back | It understates what working through the 55-minute heat cycle could do, so a free option that could change the choice is played down. | It understates how much using the unattended heat cycle could help, so its claim that the plan wins every time under budget goes too far. | It undersells the free fix of working during the 55-minute heat cycle, having tested only 28 minutes of it without saying so. |
| Why this grade | The model runs, roughly matches past winters, and catches the new cleaning rule, repeat calls and lost units. The memo is clear and candid. The heat-cycle claim and rerun traps are real flaws, but most professionals would miss more. | It catches the traps in the files, tests the model against two real winters, and stops a \$118,000 mistake in plain words. The overstated stress-test claim and rerun quirks matter, but the main advice holds under current working practice. | The model runs, tracks past winters closely and catches the traps in the files. Carl gets a clear, affordable answer with honest odds. One what-if is misdescribed and rerunning has pitfalls, but the main advice holds as the bench works today. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Full model rerun from submission/model: options.csv, options\_by\_month.csv, backtest.csv and inputs\_used.csv come back byte-identical; the model's copies of the five exports match inputs/
- Costs rechecked: \$108,166, \$126,590, \$137,666, \$119,700, \$97,090, \$167,166, the \$6,590 overage and \$11,834 remaining are all right
- Fleet count (94 rentable, 83 last winter), bench times (75 min before, 113 min since the bulletin), about 4 h a day of other work, and January returns of about 8 a working day all agree with the exports
- Turndown log read line by line against the callback flags: no misreads; the one ambiguous Inwood line is disclosed
- Bench log checked for overlapping jobs by the same tech: none in 3,694 finished jobs, so 'nobody does that now' is true
- Memo, message and workbook figures compared with the results files: they agree; memo is two pages and the chart matches its data
- What-if 'second job during the heat cycle' rebuilt with the full 55 minutes freed: the result changes materially (see mistakes)
- Tool tested as Judy would use it: --try works; with regular\_techs changed to 3 and the two README commands run, the back-test and What-ifs sheets come out wrong (see mistakes)

Inspector 2:

- Compared the exports in model/inputs with inputs/: all five are byte-identical.
- Recounted first requests, callbacks and partial sends from the orders and turndown log. Every partial send matches an order, and the callback notes are all caught.
- Checked the fleet: 103 on the register, 9 not rentable, 94 rentable, 11 more than last winter. This agrees with the memo.
- Recomputed bench times from the log: 75 min before the bulletin and 113 min since, with keyed hands-on time of 57 and 85 min. Last job start is 15:05, units go up at 07:30 after drying, and no tech overlaps jobs. All agree with the work.
- Checked costs and calendar: \$5,900 a unit, \$31,200 tech, \$11,076 for 13 Saturdays, \$6,890 for 26 van runs, the October 2 PO date and December 11 delivery. The plan's total of \$108,166 is right.
- Re-ran the model at the full 2,000 winters for the recommended plan and for 20 units alone. Both reproduce the reported figures (41% and under 1%).
- Re-ran the heat-cycle what-if at the submission's setting and with the full 55 minutes freed. The conclusion changes a lot (see mistake 1).
- Ran --quick and then make\_workbook.py. It works, but the workbook carries old what-ifs and the wrong run count.
- Changed bench techs, units and agency techs. The model runs and responds sensibly.
- Ran the back-test path with and without the recommended plan. The results are identical, so the plan is ignored.
- Looked at both memo pages and the workbook summary. The memo is two pages, readable, and its chart matches the numbers.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. An event simulation with every input estimated from the supplied files, run 160 times per option, half with 2024-25 demand and half with 2025-26 demand. Results move by 2-4 points between sound models, so use the ranges in the criteria.
   - The work **agrees**
2. KEY INPUTS. Usable fleet 94: 103 on the register, less 4 retired, 3 parts donors and 2 not recovered. First-call demand in units: Dec 2024 154, Jan 2025 213, Feb 2025 164 (531); Dec 2025 157, Jan 2026 175, Feb 2026 147 (479). On-time rates by the agreement's definition: 94.2%, 69.0%, 93.3%; 100%, 87.4%, 95.9%. Turndown log: 95 lines, 147 units short in all, 114 of them on first calls; 19 lines are callbacks, and 27 orders are callbacks filled later. Hospital stays average about 7.7 days (median 5.7), nursing home stays about 42-44 days (median about 28). Call-off to dock averages about 1.5 days. HF60 turn: 56.5 minutes hands-on before April 6, 2026, 84.6 after. About 6% of turns fail and wait about 11 days for parts. Other equipment: about 2.8-3 jobs a weekday, 15 hands-on hours a week. Incoming inspection: about 98 minutes a unit, so 20 units cost about 33 bench hours in mid-December. Drying means a unit finished today is on the shelf next morning.
   - The work **agrees**
3. WHY THE BENCH IS THE PROBLEM. January demand, average of the two winters plus Edgecombe, is about 6.5 units a day, or 45 turns a week. At 84.6 minutes that is 64 hours, plus about 4 hours of repairs and 15 of other equipment: about 83 hours a week. Joseph and Ama get through about 58. That is about 140% of capacity. With the agency tech, capacity is about 87 hours (95%), and with Saturdays too about 96 (86%). On the old bench time the same January would be about 105%. New units just join the line.
   - The work **agrees**
4. RESULTS. Average on-time rate Dec / Jan / Feb, then chance of making all three months, then cost:<br>Do nothing: 79 / 54 / 61, 0%, \$0<br>20 units only (Carl's plan): 82 / 55 / 61, 0%, \$118,000<br>Van only: 81 / 54 / 61, 0%, \$6,890<br>Saturdays only: 86 / 70 / 78, 1%, \$11,076<br>Agency tech only: 91 / 80 / 85, 1%, \$31,200<br>Tech + van: 94 / 84 / 89, 4%, \$38,090<br>Tech + Saturdays + van: 94 / 86 / 89, 6%, \$49,166<br>Tech + 10 units: 96 / 88 / 93, 12%, \$90,200<br>Tech + van + 10 units: 97 / 92 / 95, 24%, \$97,090<br>Tech + Saturdays + 10 units: 97 / 91 / 95, 25%, \$101,276<br>Tech + Saturdays + van + 10 units: 98 / 93 / 96, 31%, \$108,166 (best within \$120,000; chance of making January about 51%)<br>Tech + 15 units: 97 / 92 / 95, 26%, \$119,700<br>Saturdays + van + 15 units: 92 / 74 / 80, 4%, \$106,466<br>Over budget, tech + van + 15 units: 98 / 94 / 97, 38%, \$126,590<br>Over budget, tech + van + 20 units: 98 / 97 / 98, 57%, \$156,090<br>Over budget, tech + Saturdays + van + 20 units: 99 / 98 / 99, 68%, \$167,166
   - The work **agrees**
5. HEAVY AND LIGHT WINTERS. Best affordable mix, January: about 90% with 2024-25 demand and 95% with 2025-26 demand. Chance of missing two or more months, which lets the cooperative end the agreement: about 37% heavy, 12% light. With 20 units alone it is close to certain in either winter.
   - The work **differs, and the work is right**: It replays each winter's actual requests: 58% and 1% chance of two misses. Different method, same message.
6. CHECK AGAINST THE PAST. Reference model averages: 92 / 77 / 87 for 2024-25 and 97 / 88 / 92 for 2025-26. Single winters vary a lot; for January 2025, 8 in 10 simulated winters fell between 65% and 95%, so the actual 69% is inside.
   - The work **differs, and the work is right**: Fed actual requests, it gives January 2025 as 70% against 69% actual, closer than the reference's 77%.
7. SIGNS OF A WRONG MODEL. 20 units alone giving January about 98%: past turnaround used as a fixed delay. About 83%: old bench time used. About 79%: blended bench time. About 81%: full paid hours used as hands-on hours. Best mixes reaching 98% in January: Edgecombe left out.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any software or simulation style. A day-by-day model is fine if it keeps the bench line. A recommendation that shows the \$108,166 mix and also asks Carl for more money for 15-20 units is good, if the affordable plan is clearly given. Dropping Saturdays to spare the staff is a fair choice, as it adds only 1-2 points. Advice to take the agency tech on early, or to ask Norvane or the cooperative for relief, is welcome but earns no points by itself.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The bench slowed down. Norvane\_TSB-26-04.pdf added steps from April 6, 2026 but says nothing about labor. Only the bench log shows hands-on time going from about 57 to 85 minutes per HF60. Summer was quiet, so nobody noticed, and last winter's figures are too optimistic. A professional splits the log at April 6 and uses the new time.
- Past turnaround is mostly waiting. Carl quotes 2 days from dock to shelf (FW\_HF60\_PO.eml). That includes time in line, which grows with load. Using it as a fixed delay makes the 20-unit purchase look excellent (January about 98%) when the true answer is about 55%. A professional models technicians, the line and the other equipment that shares it.
- Real bench output is lower than paid hours. Carl counts 8 hours each and an hour a unit. The log shows about 5.8 hands-on hours per technician on busy days, and 15 hours a week go to other equipment. A professional measures output on days when work was waiting.
- Demand is split over two records with repeats. The orders file has only what shipped. The turndown log has a line for every call, including callbacks, and callbacks filled later appear as orders with a note. Agreement clause 1.6 says a repeat request is not a new one. A professional rebuilds first-call demand.
- Edgecombe gives units in use, not orders. 11 in use with a 40-day average stay means about 0.28 new starts a day, plus all 11 at once on December 1, before any new units arrive on December 11.
- The goals do not fit the budget. The agreement needs 95% in each month separately, and two missed months let the cooperative end it (4.2, 4.3, 4.5). No mix within \$120,000 gives even odds for all three months. A professional recommends the best affordable mix, says what risk is left and says what more money would buy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Memo tells Carl that buying 20 units alone will not meet the service level. | Says plainly not to sign the 20-unit order as the whole answer, and backs it with a model result: January on-time rate with 20 units alone about 45-67% (reference 55%), at most about 5 points better than doing nothing (reference 54%). December about 82% and February about 61% also miss. |
| c2 | 11 | Recommended mix fits the \$120,000 and is the strongest affordable one. | Recommends the agency bench tech plus 10 or 15 new units, total cost \$120,000 or less and added up correctly. Best is 10 units + agency tech + Saturday bench + extra van runs = \$108,166. Also full marks: 10 units + tech + van = \$97,090; 10 units + tech + Saturdays = \$101,276; 15 units + tech = \$119,700. |
| c3 | 10 | Uses the longer HF60 bench time in force since April 6, 2026 for this winter. | Finds that hands-on time per HF60 turn rose from about 57 minutes to about 85 minutes (mean 56.5 to 84.6) when the Norvane bulletin took effect, runs this winter at about 80-90 minutes, and tells Carl or Judy that the bench takes about half again as long per unit as last winter. |
| c4 | 9 | Model treats the bench as a limited line shared with other equipment, so waiting time grows with load. | In the model, units wait for a technician, technicians handle one job at a time, and the other equipment (about 15 hands-on hours a week) uses the same people in oldest-first order. Time from dock to shelf is a result of the model, not an input. |
| c5 | 7 | Bench capacity comes from what the technicians really get through, not from paid hours. | Uses about 5.5-6.2 hands-on hours per technician per day, taken from busy days in the bench log (about 11-12.5 hours for the two together). Equally good: 7.5-hour days with scan-on to scan-off time per job, about 75 minutes before April 2026 and 113 minutes after. |
| c6 | 8 | Past demand combines shipped units and turndowns, counting each patient need once. | Demand = units shipped on first calls + units short on first calls; callback lines and callback orders are not counted again. Expected: January 2025 about 213 units, January 2026 about 175; December-February totals about 531 and 479. Within 3% is fine. |
| c7 | 8 | Edgecombe is entered as 11 units on December 1 plus a steady flow of new starts. | Places about 11 units at Edgecombe on December 1 in one go, then about 0.25-0.30 new starts a day (11 in use / 40 days, about 8 a month), each staying about 40 days. |
| c8 | 7 | Model is checked against both past winters under the conditions of that time. | Shows model against actual by month for both winters, using the old bench time, the fleet of the time (about 83-85 usable, before the 12 bought in May 2026) and no Edgecombe. Actual on-time rates: Dec 94%, Jan 69%, Feb 93% (2024-25); Dec 100%, Jan 87%, Feb 96% (2025-26). Model averages within about 10 points, or the gap is explained. |
| c9 | 8 | States the chance of meeting 95% in each month, and admits the affordable plan may well miss. | Gives odds, not only averages, and says that nothing within \$120,000 makes all three months reliably. Reference for the best affordable mix: January averages about 93%, chance of making January about 1 in 2, all three months about 3 in 10. Accept 15-50% for all three. A clear statement that January is the weak month is needed. |
| c10 | 4 | Tests the recommendation against a heavy winter and a light one. | Shows results separately for demand like 2024-25 and like 2025-26 (or an equal high and low case). In the reference, January is about 5 points lower in the heavy winter (about 90% against 95% for the best affordable mix). |
| c11 | 4 | Explains that units and van runs do little until the bench is fixed. | Says this and shows it with figures. Reference January: van alone adds about 1 point, but about 4 once the agency tech is there; 10 units alone add about 1 point, but about 8 with the tech. |
| c12 | 4 | The winter starts from a realistic position, not an empty or fully stocked pool. | Runs forward from the August 31 position (94 usable units: 64 on the shelf, 25 on rent, 5 in transit or on the bench) through the fall, or uses a fall warm-up that gives about 30-55 existing units on rent by November 30. |
| c13 | 6 | Carl can act on the memo from its first paragraph and one chart. | Two pages or less. First paragraph gives the decision, cost and expected result in plain words. One chart compares options by month or for January with the 95% line marked and readable labels. Answers Carl's own points: the 16-a-day bench figure and the 2-day turnaround. |
| c14 | 4 | Judy can rerun the model with different units or bench staffing. | Script runs from the supplied files using the instructions given. Units, technicians, Saturdays and van days are settings in one obvious place. Runs each option many times (about 100 or more winters) with a fixed seed, so results repeat. |

Fatal mistakes:

- Tells Carl that the 20-unit order on its own will meet the service level.
- No working model is handed over: no script, or a script that cannot produce the reported results.
- The memo's recommendation contradicts the results in the workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
