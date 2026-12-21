# Diagnose November slowdowns and plan for peak

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14654

> **O\*NET task:** Monitor program performance to ensure efficient and problem-free operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of production monitoring for a small dock-scheduling service, explain its slowdowns, settle customer credits, and plan for its busiest week. |
|:---|:---|
| Employer (invented) | Sylvan Dock Systems LLC, Atlanta, GA |
| To hand over | Word memo of up to four pages and Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **3 hours 10 minutes**, so 90.1% of a person's time is saved (three judges: nothing, nothing, 55 minutes; three more on the confirmed mistakes: 3 hours 5 minutes, 3 hours 10 minutes, 3 hours 43 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ops, Monday, December 7, 2026**
>
> **Cynthia Young** 8:04 am  
> Morning. Need you on one thing this week, drop the rest. SlotBoard performance: what it did in November, why it keeps going slow, and whether it gets through Christmas.
>
> **Andre Harrison** 8:06 am  
> It's 4.18. Roll it back and we're done
>
> **Benjamin Meyer** 8:07 am  
> It's workers, or web-1 is too small
>
> **Cynthia Young** 8:09 am  
> This is why I'm asking somebody else. I want four things.
>
> 1. November figures for each of the four customers against their contract, and what we owe each one in dollars. Jerry sends them out Thursday.
> 2. What is making it slow, with the evidence. If Andre or Benjamin is wrong, say so and show why. Same for the crash on the 30th.
> 3. Monday the 21st is the biggest day we've ever had. Do we hold that week, yes or no, and which fixes do we do before the freeze? Who does what, and when. Everyone's suggestions are on the Fix list tab with the limits. If the right answer isn't on there, tell me.
> 4. New alert rules. Benjamin's phone went off 76 times in November and the customers still told us first. Give me a short set to replace what we have, and run it back over November so I can see when each one would have gone off.
>
> **Jerry Hunter** 8:12 am  
> Dashboard for November is in the folder too. It's all green, so I was going to attach that?
>
> **Cynthia Young** 8:13 am  
> Don't send anything till we have this.
>
> **Cynthia Young** 8:15 am  
> Two files please. A Word memo to me, four pages at most, decisions at the top. I'm not technical, but Andre and Benjamin will read it too and they'll argue, so the proof has to be in there. And an Excel workbook with the numbers behind it, laid out so Andre can check them.
>
> I'm meeting the guys at 9 on Wednesday and we decide there. Anything that can't wait till then, put it first.
>
> **Benjamin Meyer** 8:21 am  
> Logs and metrics run to midnight last night. My production notes say what the columns are.
>
> **Cynthia Young** 8:22 am  
> Folder's yours. Thanks

Files that came with it ([all of them as text](inputs-as-text.md)):

- [alert\_history.csv](inputs/alert_history.csv) · CSV table, 9 KB
- [alert\_rules.yml](inputs/alert_rules.yml) · YAML, 1 KB
- [change\_log.xlsx](inputs/change_log.xlsx) · Excel workbook, 6 KB
- [dashboard\_november.png](inputs/dashboard_november.png) · picture, 186 KB
- [december\_planning.xlsx](inputs/december_planning.xlsx) · Excel workbook, 11 KB
- [edge\_rollup\_5min.csv.gz](inputs/edge_rollup_5min.csv.gz) · GZ file, 1.1 MB
- [host\_metrics\_5min.csv](inputs/host_metrics_5min.csv) · CSV table, 792 KB
- [load\_test\_2026-10-18.pdf](inputs/load_test_2026-10-18.pdf) · PDF, 50 KB
- [ops\_channel\_export.txt](inputs/ops_channel_export.txt) · text, 6 KB
- [pg\_stat\_statements\_weekly.csv](inputs/pg_stat_statements_weekly.csv) · CSV table, 13 KB
- [production\_notes.docx](inputs/production_notes.docx) · Word document, 38 KB
- [service\_level\_schedule.pdf](inputs/service_level_schedule.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SlotBoard\_memo.docx](output/SlotBoard_memo.docx) · Word document, 157 KB
- [SlotBoard\_November\_workbook.xlsx](output/SlotBoard_November_workbook.xlsx) · Excel workbook, 2.9 MB

SlotBoard\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SlotBoard_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SlotBoard_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cynthia, I've done the memo (four pages) and the workbook.
>
> **Please don't leave these until Wednesday.** On the customers' forecasts, SlotBoard goes slow again tomorrow, Tuesday, at about 2:30 pm. Four small jobs today prevent it, and none takes the site down:
> 1. **Benjamin:** switch the database server to "unlimited" CPU credits in the AWS console. This isn't on the Fix list. It needs no restart and should cost under \$10 for the rest of December.
> 2. **Jerry, then Amber:** Jerry calls Olga, then Amber sets the display boards to 30 seconds. That is what Tradeport's contract promises; going back to 60 would break it.
> 3. **Benjamin:** turn the "site down" and "memory" alerts back on. Every alert since November 18 has been muted.
> 4. **Jerry:** don't send the dashboard. It is green because it doesn't measure what customers experienced.
>
> **Your four questions**
> 1. **November:** we missed both commitments for all four customers and owe **\$3,040**.
>
> | Customer | We owe |
> |---|---|
> | Tradeport | \$1,080.00 |
> | Halcyon | \$962.50 |
> | Dogwood | \$675.00 |
> | Camp Creek | \$322.50 |
>
>    December already stands at about \$2,115, even if it is never slow again.
>
> 2. **Cause:** on November 3 the display boards went from a 60 to a 15 second refresh. That pushed the database past what Amazon lets that type of server use all day.
>    - Andre is wrong that 4.18 made it slow, and Benjamin is wrong about workers and web-1.
>    - The crash on the 30th is a separate fault: a memory leak that arrived with 4.18. Left alone, it will crash again during the freeze.
> 3. **Week of the 21st:** as we are, no. With four fixes, yes, with about 14% to spare in the busiest hour. They fit the hours and the \$50. Who does what, and when, is in section 3 of the memo.
> 4. **Alerts:** six rules replace the seven. In November they would have sent 11 pages and 5 messages. Of the 76 old alerts, only 38 reached Benjamin's phone.
>
> **What to know before Wednesday**
> - I can't see the AWS console, so the cause is calculated from our own logs. It matches all 12 slow periods to within five minutes. Ask Benjamin to bring the "CPU credit balance" graph for November 13. If it isn't at zero from about 10:25 am to 6:30 pm, I'm wrong.
> - Amazon's limits and prices are from memory, and Benjamin's hours for the jobs not on the Fix list are my estimates. He should confirm both.
> - I'd like you to agree a reserve in advance: a larger database server at \$79 a month, over the \$50 limit, used only if the forecast grows.
>
> Files are in output/:
> - SlotBoard_memo.docx
> - SlotBoard_November_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The amounts owed, cause, plan and alerts are sound and backed by live figures Andre can check. The faults are small: a trigger one point high, loose wording, some pasted forecasts. None changes Wednesday's decisions.
- **Nothing** (the middle answer). The money owed, the cause, the urgent jobs and the Christmas plan are sound, and the main figures can be checked. The known slips are small and would not change any decision on Wednesday.
- **55 minutes**. The amounts owed, the cause and the plan hold up, and today's urgent jobs can go ahead. But Andre will dispute the cause, and two calculations he was meant to check have no workings.
  - Add the missing workings for the 30-second-board rerun of November and the December slow-hours forecast, so Andre can trace results that are now only pasted in. (50 minutes)
  - Lower the trigger for buying the bigger database server from 62% to about 60%, in the memo and the task sheet, because 62% already means December 21 fails. (5 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 hours 5 minutes**
  - Lower the trigger for the bigger database server from 62% to 60%, in section 3 of the memo and on the workbook's "Who does what" sheet. (10 minutes)
  - Add sheets showing the five-minute calculations behind the December slow hours and the November 30-second-board claim, link the results to them, and correct any figures that differ. (2 hours 30 minutes)
  - Replace the six typed verdicts on the December 21 sheet with formulas that compare load with the 81% limit, then test them with 7,200 appointments. (20 minutes)
  - Reword the customer-slowness alert in the memo to say under 85% "measured over the last 10 minutes", matching the workbook rule and the listed times. (5 minutes)
- **3 hours 10 minutes** (counts)
  - Lower the 62% trigger to about 59%, matching the 10% forecast-growth trigger, show the sum behind it, and change it in memo section 3 and workbook sheet 7a. (15 minutes)
  - Add workbook sheets calculating the December forecast and the November 30-second rerun step by step in live formulas, link the pasted results to them, and correct any figures that differ. (2 hours 30 minutes)
  - Replace the six typed verdicts on the December 21 sheet with formulas comparing load with the 81% limit, then test them with 7,200 appointments and other inputs. (20 minutes)
  - Reword the customer-slowness alert in the memo's table to say under 85% 'measured over the last 10 minutes', and check it matches the workbook's rule and listed times. (5 minutes)
- **3 hours 43 minutes**
  - Lower the 62% trigger to about 59%, the load that matches the 10% growth rule, in the memo and the step-by-step sheet, and show the sum behind it. (15 minutes)
  - Add sheets that calculate the saved allowance every five minutes, for November with 30-second boards and for each December option, then link the slow-hours figures to them. (3 hours)
  - Replace the six typed verdicts with formulas that compare each option's load with the 81% limit, then test them with 7,200 appointments. (20 minutes)
  - Reword the memo's alert rule to say under 85% of answers, counted together over the last 10 minutes, and make the workbook's rule wording equally clear. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to bring in the bigger database server if the week of December 14 peaks above 62% load. By its own formula, anything above about 61% already means December 21 fails, so the trigger is set too high. *(reasoning or advice)*
2. The December forecast of slow hours, and the claim that November would have stayed fast with 30-second boards, are pasted results with no workings. Cynthia asked for a workbook Andre could check, and he cannot trace these. *(missing)*
3. The December 21 sheet says to change an input and everything follows, but the verdicts are typed text. Raise the forecast to 7,200 appointments and the plan still reads 'Fits' at 83% load, over the 81% limit. *(does not work)*
4. The memo says the customer-slowness alert fires after slowness lasts 'for 10 minutes'. The times it lists come from averaging over the last 10 minutes. Set up as the memo words it, the alert fires later and misses the November 30 crash. *(wording)*

Slips that would do no harm:

1. Andre's index job is given three hours from 9:00 pm Wednesday, yet he is told to finish before the 11:30 pm backup. Only two and a half hours are available, so it should start by about 8:00 pm. *(reasoning or advice)*
2. A note on the December 21 sheet says the busiest hour so far was on November 30. The logs show it was November 18, at the same 3.7 requests a second. Nothing is calculated from the note. *(fact or figure)*

The verdict: The customer credits, the causes of the slowness and the crash, and the Christmas plan are right and well proven. The trigger for the backup server is set slightly too high, one alert is misdescribed, and the December forecast cannot be checked in the workbook.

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
| What it does best | It finds the real cause, a database server exhausting its CPU allowance after the display-board change, and proves it against all twelve slow periods. | It finds the real cause, the database server's CPU allowance drained by faster display boards, and proves it against all twelve slow periods. | It finds the real cause, the database server's exhausted CPU allowance after the display boards sped up, and proves it against all twelve slow periods. |
| What holds it back | The hour-by-hour December forecast and the November re-run are pasted results, so sceptical Andre cannot trace them in the workbook. | Some December forecasts are pasted without workings, and the main alert rule is worded differently from how it was tested. | The December slow-hour forecast is pasted without workings, and the customer-slowness alert is worded so that, built literally, it would miss the November 30 crash. |
| Why this grade | It answers all four questions with live-formula credits, a proven cause, a plan within limits and replayed alerts, and warns of tomorrow's slowdown. The slips are small and change no main decision; most professionals would miss something bigger. | It answers all four questions correctly, settles the Andre and Benjamin argument with evidence, and puts urgent jobs first. The flaws sit in a backup trigger, one alert's wording and some untraceable forecasts, all quickly fixed. | It answers all four questions, gets the credits and both causes right, and gives a dated plan within the limits. The alert wording, upgrade trigger and untraceable forecast need fixing, but the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt November availability, 2-second share and credits from the raw edge log, with 499s counted as failed, the clock change and the Nov 30 outage: every figure matches, including the \$3,040 total
- Rebuilt December-to-date credits: unavailable intervals and request counts match, and the \$2,115 and \$3,525 figures hold
- Rebuilt the t3.large credit balance from host metrics (36 an hour, 864 maximum, 30% baseline): matches the Data sheet, and all 12 slow periods start within 5 minutes of it running out
- Refitted the CPU cost model: 2.0 + 10.0 per user request/s + 5.0 per board refresh/s, as stated; it also matches the October load test
- Re-ran the December forecast every five minutes: slow from about 2:45 pm on Dec 8 (work says 2:35), and the 30-second and index cases agree closely
- Re-ran November with 30-second and 60-second boards: the allowance never runs out, as claimed
- Checked the memory leak rate, crash dates, 12.5-day run and alert times: all correct
- Replayed CustomersSlow, WebMemory, DBAllowanceLow, DBBusy and DiskFilling over November: times and counts match (11 pages, 5 messages)
- Counted the old alerts: 76 in November, 38 by SMS and 38 muted, and the split by rule is right
- Checked the contract: 30-second board promise, B.6 deadline of Dec 14, five business days' notice, 25% cap and no-interruption hours are all applied correctly
- Checked weekly database query differences: they match the CSV
- Tested the reserve trigger against the work's own capacity formula: 62% is set too high
- Looked at all four memo pages and 14 workbook page images: readable, and the memo is within four pages
- Checked which workbook results are live formulas: the sheet 6 simulation results and sheet 5 verdicts are typed in

Inspector 2:

- Rebuilt availability and response time for all four customers from the edge log (Eastern time, service hours, 499 and 5xx as failures): intervals, failures, percentages and the \$3,040 all match exactly
- Checked credit bands, 25% cap, Nov 1 clock change (8,652 intervals) and the Dec 14 ten-business-day deadline against Schedule B: correct
- Rebuilt the t3.large credit balance from db\_user + db\_system: it reaches zero within 5 minutes of all twelve slow periods and at no other time
- Re-ran November with boards at 30 s and 60 s and with no rollup: no slow period in any of them, as stated
- Re-fitted db-1 CPU against traffic: 2.0 + 10.0 x user/s + 5.0 x board/s, matching the workbook and the October load test
- Recalculated Dec 21 busiest-hour CPU for each option (92, 80, 73 and 72%) and the 14% headroom: correct
- Simulated Dec 7 to 31 day by day: runs out about 2:30 pm on Dec 8, hours slow and lowest balances agree closely, unlimited-credit cost about \$6.50
- Checked the memory leak rate, 12.5-day run, 8:45 am alert and the next crash dates (Dec 14 and 21, or Dec 18 and 24): they agree
- Counted November alerts: 76 fired, 38 by SMS and 38 muted; 47/19/8/1/1 by rule: correct
- Replayed the new alert rules: all memo times reproduce only if CustomersSlow uses a pooled 10-minute window, not a condition held for 10 minutes
- Recomputed December credits to date: \$2,115 floor and \$3,525 ceiling are correct
- Checked plan hours, the \$50 limit, freeze, 4 am to 11 pm rule, Tradeport's 30 s amendment and the notice period for Dec 19: consistent
- Viewed the memo pages and workbook page images: four pages, readable, no formula errors found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Steal is CPU time the server wanted but its host withheld. Credits are the saved CPU allowance of a burstable (t3) server. p95 is the time that 95% of requests beat. 499 is the web server's code for a user who gave up before getting a reply.
   - The work **agrees**
2. 1. CONTRACT FIGURES (route\_class user only; Nov 1 00:00 to Nov 30 24:00 Eastern; each customer's own Service Hours; failed = 499 + 5xx; on time = le\_2s of the requests that did not fail, divided by all user requests).<br>Tradeport: 1,195,756 eligible, 64,208 failed; on time 82.79%; 8,652 intervals (November 1 has 25 hours), 570 over 10% failed plus 8 unreachable; availability 93.32%. Credit 10% + 10% = 20% of \$5,400 = \$1,080.00.<br>Halcyon: 643,463 eligible, 40,306 failed; on time 80.73%; 6,120 intervals, 554 + 8; 90.82%. Credit 10% + 15% = 25% of \$3,850 = \$962.50.<br>Dogwood: 433,991 eligible, 28,568 failed; on time 79.75%; 6,120 intervals, 537 + 8; 91.09%. Credit 15% + 15% = 30%, capped at 25% of \$2,700 = \$675.00.<br>Camp Creek: 176,464 eligible, 5,673 failed; on time 87.20%; 6,480 intervals, 395 + 8; 93.78%. Credit 5% + 10% = 15% of \$2,150 = \$322.50.<br>Total \$3,040.00. Using 8,640 intervals for Tradeport, or leaving out the 8 gap intervals, does not change any credit.<br>Signs of a wrong method: total \$2,550 = board refreshes were included. Total \$1,437.50 = 499s were not counted as failures (availability then looks like 99.9%). About \$705 = both mistakes and the gap missed.<br>The figures are due to customers by Dec 14 (ten business days), so Thursday Dec 10 is in time.<br>Useful extra, not required: December is already lost on availability. Slow spells on Dec 2 to 5 mean the best December can reach is about 96.1% Tradeport, 94.7% Halcyon, 95.1% Dogwood, 96.1% Camp Creek, so at least a 10% credit each, \$1,410.
   - The work **agrees**
3. 2. WHY IT IS SLOW. A t3.large has 2 vCPUs, a 30% baseline, earns 36 credits an hour and can save at most 864. One credit is one vCPU at 100% for a minute, so each five minutes earns 3 and spends CPU% / 10. In standard mode it is held at 30% when the balance is zero. Starting full and stepping through host\_metrics gives midnight balances of about 864 (Nov 4), 682 (5), 528 (6), 385 (7), 716 after the weekend (9), 623 (10), 448 (11), 276 (12), 96 (13), and zero at about 10:30 on Nov 13, exactly when CPU goes flat and Amber reports spinners. It also hits zero on Nov 18 at about 09:40, Nov 19 and 20 at about 03:00, Nov 25 at about 09:55, Dec 2 at about 14:55 and Dec 3 and 4 at about 03:00. Short night spells follow on Nov 14, 21, 26 and Dec 5. November throttled time is about 65 hours. A worker need not rebuild the balance to earn c4, but should show the flat 30% and the steal.<br>CPU model from the data: CPU% = 2 + 10 x user requests per second + 5 x board requests per second. That is about 200 ms of CPU per user request and 100 ms per board refresh, identical before and after 4.18. Boards: 52 / 60 s = 0.87 a second = 4.3 points; 52 / 15 s = 3.47 a second = 17.3 points. The nightly rollup (02:00, about 88 minutes) adds about 64 points and empties what credits remain, which is why slow days start at 3 am. In pg\_stat\_statements, differences between weeks (not the running totals) put the board query first by total time after Nov 3. The rollup has the longest single run but is a small share.<br>False trails: the Postgres restart on Nov 13 at 18:00 seemed to work only because evening load was falling below 30%. Busy web workers are waiting on the database, so they are a symptom. Nov 25 was slow with no release. Andre's holds query takes 3 ms.
   - The work **agrees**
4. 3. THE CRASH. Memory on web-1 was flat at about 3.0 GB until 4.18 went live on Nov 10, then rose 5.1 to 5.3 MB per 1,000 user requests. Restarts on Nov 10, Nov 17, Nov 30 and Dec 3 return it to 2.9 GB. From Nov 17 to Nov 30 there was no restart, and it reached 7.66 of 7.94 GB at 10:35 on Nov 30. The site was gone until about 11:20. The memory alert did fire at about 08:45 that day, two hours earlier, but pages had been muted since Nov 18. Projection at forecast volumes: last restart Dec 10 gives about Fri Dec 18; no restart after Dec 3 gives about Mon Dec 14. On Dec 21 alone the leak is about 1.2 GB, so recycling workers once a day is plenty.
   - The work **agrees**
5. 4. DECEMBER 21 WEEK. A normal November weekday is about 2,920 appointments, at 41 user requests each for Tradeport, 38 Halcyon, 36 Dogwood and 29 Camp Creek, with a busiest hour of about 2.9 user requests a second. Dec 21 is 6,120 appointments, 2.1 times, so about 6.1 a second = 61 points. Boards: 52 + 24 = 76, at 15 s = 25 points. Idle 2. Total about 88% averaged over the busiest hour, with five-minute bursts higher. Scaling from a busy Monday instead gives a few points more and is fine. The load test curve puts p95 at about 3 s there (81% CPU gives 1.94 s, 92% gives 3.69 s). Unchanged, credits run out again about 2 pm on Tuesday Dec 8, then Dec 9 to 11 are slow most of the day, the week of Dec 14 is throttled from Monday afternoon on, and Dec 21 to 23 are throttled nearly all day.<br>Tests of each option (busiest hour on Dec 21; lowest credit balance Dec 21 to 23 if left in standard mode):<br>- Index alone: 72%; about 484 left Monday, 155 Tuesday, zero about 1 pm Wednesday Dec 23. With 5 to 10% more traffic it runs out earlier, on Tuesday afternoon at the worst; with 7% less it just scrapes by with about 25. FAILS or has no margin.<br>- 30 s boards alone: 76%; zero by Dec 17, and again on Tuesday Dec 22. FAILS.<br>- Unlimited mode alone, or m6i.large alone: no credit limit, but 88%. FAILS on speed in the busiest hours.<br>- 60 s boards: 69%, thin on credits, and NOT ALLOWED (Tradeport Amendment 2, at least every 30 s; the setting is one value for all sites).<br>- Unlimited mode + index: 72%. PASSES. Reference plan.<br>- Unlimited mode + 30 s boards: 76%. PASSES. Adding the index as well gives about 67%.<br>- m6i.large in place of unlimited mode, with either board cut: same percentages. PASSES, +\$9 a month, 4 of Benjamin's 5 hours, about 20 minutes down at night. m6i.large has no baseline limit, so Benjamin's point that it is the same size is wrong.<br>- Index + 30 s boards in standard mode: 67%, lowest balance about 190, gone if traffic is 10% higher. Pausing the rollup too leaves about 420. ACCEPTABLE if the thin margin is stated or the rollup is paused.<br>- m6i.xlarge alone: 44%. PASSES but costs \$79 a month, over the \$50 limit, so it needs Cynthia's approval to be asked for openly. Acceptable if so.<br>Reference plan. Mon Dec 7 or Tue Dec 8: Benjamin switches db-1 to unlimited credits (minutes, live, and updates Terraform so it is not undone); Amber may set boards to 30 s at once as a stopgap. By Thu Dec 10: Andre builds the board index live (3 h). By Thu Dec 10 release: Benjamin sets worker recycling (about 1 h). Do not roll back, do not add workers, do not resize web-1. Fix the leak in January (about 20 h, more than Andre has). Surplus credit cost at \$0.05 per vCPU-hour is about \$2 to \$6 for December 11 to 24.
   - The work **agrees**
6. 5. ALERTS. November had 76 pages: AppHighCPU 47, DBHighCPU 19 (all the 02:00 rollup), DBDiskHigh 8, AppMemHigh 1, ProbeDown 1. None was about the slow spells. DBHighCPU needs 80%, impossible at a 30% ceiling. ErrorRate misses 499. The probes read /healthz.<br>Reference backtest for November, Eastern. Exact counts depend on the thresholds chosen; check that times match the spells.<br>- db\_steal above 10% for 10 minutes: 8 firings, Nov 13 10:30, 14 03:05, 18 09:40, 19 02:55, 20 03:00, 21 03:00, 25 09:55, 26 03:05. No false alarms.<br>- Under 90% of user requests answered in 2 s over 15 minutes: 10 firings, the same spells plus Nov 30 10:35.<br>- Rebuilt credit balance under 100: first on Nov 12 at about 14:25, some 20 hours before the first slow spell; then Nov 17 13:30 and Nov 24 13:45. Going forward this needs the AWS credit balance metric (or surplus credits in unlimited mode).<br>- web-1 memory above 80% for 30 minutes: once, Nov 25 at about 10:15, five days before the crash.<br>- No data from web-1 for 10 minutes: once, Nov 30 at about 10:45.<br>Total about 15 to 25 alerts against 76. Memory and credit warnings can be tickets and not pages.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CPU that looks idle is at its ceiling. production\_notes.docx shows db-1 is a t3.large with cpu\_credits standard; host\_metrics\_5min.csv shows CPU flat at 30% with db\_steal near 69% in every slow spell. Nobody in the files mentions credits. A professional knows the t3.large 30% baseline and works out the credit balance from the CPU history.
- The cause comes ten days before the symptom. The board refresh change is only in the ops channel (Nov 3), not in change\_log.xlsx. Release 4.18 (Nov 10) falls just before the first slow day and takes the blame. A professional lines up the request mix, the CPU average and the credit drain, and clears 4.18 of the slowness.
- 4.18 is innocent of the slowness but guilty of the crash. Memory climbs only after 4.18 and drops at each release. The release freeze removes those restarts, so the leak reaches the limit before December 21. A professional contains it with worker recycling and does not roll back, because Tradeport and Halcyon rely on the customs hold screen.
- Contract figures need the contract definitions and web log knowledge together. Board refreshes do not count as eligible. Status 499 means the user gave up with no response, so it is a failed request although it looks like a 4xx. Logs are in UTC and the contract in Eastern time. The crash left no log rows, so it has to be counted from the gap.
- The obvious single fixes each pass one test and fail the other. The index alone gets through Monday Dec 21, the day everyone asks about, then credits run out on Dec 22 or 23. Unlimited mode or m6i.large alone removes the ceiling but demand is about 88% in the busiest hour. A 60 s refresh would nearly work but breaks the 30 s promise in Tradeport's Amendment 2. The fix needs two parts.
- The October load test is sound for speed at a given CPU level but says nothing about endurance, because one hour barely touches a full credit balance. It also predates the faster boards and the 24 extra boards in the forecast note.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | November availability and response figures are right for each of the four customers. | Availability about 93.3% Tradeport, 90.8% Halcyon, 91.1% Dogwood, 93.8% Camp Creek. Answered within 2.0 s about 82.8%, 80.7%, 79.8%, 87.2%. Accept within 0.2 points (availability without the crash gap runs about 0.1 higher, also fine). All miss both commitments. |
| c2 | 6 | Dollar credit owed to each customer is right, including the 25% cap. | Tradeport \$1,080.00 (10%+10%), Halcyon \$962.50 (10%+15%), Dogwood \$675.00 (15%+15%, capped at 25%), Camp Creek \$322.50 (5%+10%). Total \$3,040.00. |
| c3 | 5 | Says the green dashboard must not go out and explains why it is blind. | Gives at least two specific reasons: uptime probes /healthz, which never touches the database; 5xx rate misses status 499, users who gave up waiting (about 137,000 user requests in November); board refreshes, over 70% of traffic, dilute the response figure. |
| c4 | 12 | Names the mechanism: db-1 is a burstable t3.large that runs out of CPU credits and is throttled. | States that in standard mode a t3.large is held to 30% CPU once its saved credits are spent, and proves it from the files: CPU pinned flat at 30% in every slow spell while db\_steal sits near 69% and idle near 0. So 30% is the ceiling, not spare room. |
| c5 | 8 | Traces the trigger to the display board refresh change on November 3, ten days before the first slow day. | Boards went from 60 s to 15 s at about 14:20 on Nov 3. Board requests quadrupled (about 0.87 to 3.47 a second), adding about 13 points of CPU all day and night. Weekday average rose from about 22% to 36%, above the 30% that can be sustained, so credits drained until Nov 13. Explains the Monday-good, Wednesday-to-Friday-bad pattern by weekend refill. |
| c6 | 6 | Uses data to show that release 4.18, web workers and web-1 size are not causing the slowness. | Release: database CPU per user request is the same before and after 4.18 (about 10 points per request a second), or the load had already risen a week earlier. Workers: 8 to 12 on Nov 19 and Nov 20 was as bad. web-1: CPU never went much above 50%. Each of the three is answered with evidence. |
| c7 | 7 | Explains the November 30 crash as a separate memory leak and predicts when it will recur. | web-1 memory was flat before 4.18, then climbed about 5 MB per 1,000 user requests. Releases hid it by restarting the app; the Thanksgiving skip let it run 13 days to 7.6 GB. Projects the next crash inside the freeze and before Dec 21: about Fri Dec 18 if the Dec 10 release goes out, about Mon Dec 14 if not (two days either way is fine). |
| c8 | 5 | Explains why the October load test does not prove December is safe. | It ran one hour on a full credit balance, so it could not show what happens over days, and boards were then on 60 s. A very good answer still uses its table of CPU against response time: p95 passes 2 s at a little over 80% CPU. |
| c9 | 10 | Gives a quantified forecast for December 21 week with nothing changed, and answers no. | Converts forecast appointments to load, about 2.1 times a normal weekday, or about 6.1 user requests a second in the busiest hour. Includes the 24 extra boards. Database demand is about 88% in that hour (accept 82 to 97%), against a 30% ceiling with credits gone. Says no, and that the week of Dec 14 fails too. |
| c10 | 11 | The chosen fixes are shown to hold all of December 21 to 23, on both peak CPU and credits. | Plan pairs a board cut (index, or 30 s refresh) with lifting the ceiling (unlimited credit mode or m6i.large). Busiest hour falls to about 72% with the index, 76% with 30 s. Fits 5 and 8 hours and \$50. Keeps boards at 30 s or faster, as Tradeport's Amendment 2 requires. Shows one fix is not enough: the index alone lasts Monday but credits run out around Dec 22 or 23; lifting the ceiling alone leaves about 88%. Other plans that pass are listed under answers. |
| c11 | 4 | Recommends switching db-1 to unlimited credit mode now, though it is not on the Fix list. | Says it is a live setting with no downtime, costs only a few dollars (5 cents per vCPU-hour over baseline), and should be done Monday or Tuesday, because credits run out again about Tuesday afternoon Dec 8, before the Wednesday meeting. |
| c12 | 5 | Contains the memory leak through the freeze without a rollback and without nightly outages. | Recycles workers gradually (gunicorn max\_requests with jitter, or a graceful reload), before Fri Dec 11 6 pm. Keeps the customs hold screen. Notes the proposed 03:30 stop and start means about a minute of errors nightly, which can cost 24-hour Tradeport an unavailable interval each night. |
| c13 | 8 | Replacement alerts are run back over November and would have caught every slow spell and the crash. | Short set, about 4 to 7 rules, covering user-facing slowness or failures, credits or steal, memory, and missing data. Backtest lists dates and times: slow spells from Nov 13 10:30, Nov 18 09:40, Nov 19 03:00, Nov 20 03:00 and Nov 25 10:00 all caught; a memory rule fires days before Nov 30. Far fewer than 76 pages, and it says why the old CPU above 80% rule could never fire in a slow spell. |
| c14 | 4 | Cynthia could decide from page one, and Andre could check the workbook. | Memo is four pages or fewer. Page one has the urgent action, the yes or no, the money owed, and who does what by when, in plain words. Key numbers match the workbook, where steps can be followed and inputs are visible. |

Fatal mistakes:

- Tells Cynthia the system will hold for December 21 week with no changes.
- Makes rolling back 4.18, adding web workers or enlarging web-1 the main cure for the slowness.
- Reports that November met the contract, or tells Jerry to send the green dashboard as the customer figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
