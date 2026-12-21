# Rework the nightly load and warehouse setup

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16133

> **O\*NET task:** Design, implement, or operate comprehensive data warehouse systems to balance optimization of data access with batch loading and resource utilization factors, according to customer requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reschedule a small data company's overnight loads and resize its Snowflake warehouses so every customer deadline holds within a monthly credit limit. |
|:---|:---|
| Employer (invented) | Coyote Creek Route Data, San Jose, CA |
| To hand over | Excel night schedule with November credit estimate, and Snowflake setup script (.sql) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **30 minutes**, so 97.2% of a person's time is saved (three judges: 30 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wed Oct 14, new-operators meeting: me, Kavita, Leilani, Randy, Eric, you**
>
> Typing this up before I forget it all!
>
> - San Joaquin and Kern River both go live Mon Nov 2. Hooray. Thomas Porter's crew in Fresno needs pick lists by 3:30, and we've never had anything out that early. Leilani's put everyone's times in one table.
> - Eric says Monday mornings are already tight, and the dashboards crawl while the night run is still going.
> - Kavita: Snowflake is way over. From November she wants the whole thing at 550 credits a month or less.
> - Randy has timed every job at each warehouse size, with the new folks' data in. Bless him.
> - Leilani is bringing cookies to the next one.
>
> **Action item (you): rework the night run and the warehouse setup for Nov 2.**
>
> Two things by Wed Oct 21, please:
>
> 1. **The new night schedule, as an Excel workbook.** Each job, where it runs, what it waits for, when it starts and when it should be done, on a typical night and on a heavy one, next to the time it's promised. Eric will have it open at 4 am when something's stuck, so make it easy to read half asleep. Put the November credit estimate in there too, by warehouse, so Kavita can see how it gets under 550.
> 2. **The setup script, as one .sql file,** that takes us from what we have now to the new setup: warehouses, who uses which, spending limits, tasks. Randy will run it Sunday afternoon, Nov 1, so the first new night is Monday morning.
>
> I want every promised time to hold on a heavy night with the files landing as late as they have in the last four weeks, and 20 minutes to spare on top. Please don't move anyone's promised time, and no Snowflake edition upgrade, we can't swing it this year.
>
> Moving jobs around, splitting things up, running some less often where Randy's list says that's OK: all your call.
>
> Thank you!!  
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [current\_setup.sql](inputs/current_setup.sql) · SQL code, 7 KB
- [feed\_arrivals\_0914\_1011.csv](inputs/feed_arrivals_0914_1011.csv) · CSV table, 10 KB
- [nightly\_jobs.xlsx](inputs/nightly_jobs.xlsx) · Excel workbook, 8 KB
- [ready\_by\_times\_nov2026.docx](inputs/ready_by_times_nov2026.docx) · Word document, 38 KB
- [sizing\_tests\_oct2026.xlsx](inputs/sizing_tests_oct2026.xlsx) · Excel workbook, 9 KB
- [task\_history\_0914\_1011.csv](inputs/task_history_0914_1011.csv) · CSV table, 75 KB
- [user\_query\_log\_0914\_1011.csv](inputs/user_query_log_0914_1011.csv) · CSV table, 1.0 MB
- [warehouse\_metering\_0914\_1011.csv](inputs/warehouse_metering_0914_1011.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [new\_setup\_nov2.sql](output/new_setup_nov2.sql) · SQL code, 18 KB
- [night\_schedule\_nov2.xlsx](output/night_schedule_nov2.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Deepa, the night schedule workbook and Randy's setup script are ready. Every promised time holds on a heavy night with the files as late as they've been. I estimate November at about 448 credits, against Kavita's 550. I had no Snowflake account to try the script on, so its first real run will be Randy's.
>
> **Promised times**
>
> San Joaquin has the earliest or joint-earliest time on every item. The tightest is their pick lists, done at 2:51 on a heavy night against 3:30.
>
> | | Promised | Done, heavy night | Minutes to spare |
> |---|---|---|---|
> | Pick lists | 3:30 | 2:51 | 39 |
> | Route sheets | 4:30 | 3:01 | 89 |
> | Sales Daily | 5:00 | 3:09 | 111 |
> | Extract files | 5:30 | 3:29 | 121 |
> | Market shrink | 6:00 | 3:10 | 170 |
> | 13-week trend | 7:00 | 3:33 | 207 |
> | Settlement | 7:00 | 5:16 | 104 |
>
> **What changes**
> - **Night run:** it gets its own warehouse, starts at 1:35 and runs two jobs at a time.
> - **Dashboards and analysts:** each gets its own smaller warehouse, so the night run can't slow customers down. Dashboard pages measured 6.8 seconds in Randy's replay, against the promised 8.
> - **Weekly jobs:** the late DEX re-merge and the clean-up move to early Sunday, as Randy's list allows.
>
> **November credits**
>
> | | Credits |
> |---|---|
> | Night run | 243 |
> | Dashboards | 161 |
> | Yasmin and Lars | 20 |
> | Old setup, Nov 1 | 20 |
> | Cloud services | 4 |
> | **Total** | **448** |
>
> If every night were Monday-heavy and dashboards and analysts were a quarter busier, it would be about 520. The new operators' dashboard use is my estimate, based on operators with similar numbers of logins.
>
> **For Randy**
> - Run the script Sunday after noon and finish by 4:00 pm, so the spending limits reset on the 1st of each month.
> - He needs the ACCOUNTADMIN role, and account admins need to turn on their limit emails first.
> - Afterwards, sign the dashboard tool and the analysts' SQL tool out and back in.
> - I recommend the optional rehearsal that evening. It costs about 7 credits on top of the estimate, and it sends Saturday's extract files to operators again.
>
> **Questions for you**
> 1. Who is watching at 2 am? If the DEX load, the vends merge or the pick list job fails, someone has to step in before Eric's 4 am. For the DEX load that means by 2:18. Nothing in the current setup sends an alert. Other main-chain jobs retry once by themselves, in time if the retry works.
> 2. Is Kavita happy with limits that mostly warn? Only the analysts' warehouse stops at its limit. The night run and dashboards just send emails, because stopping them would break promised times. A hard stop is one added line in the script.
>
> Files are in output/:
> - night_schedule_nov2.xlsx
> - new_setup_nov2.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 20 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The setup script is complete, every promised time holds on a heavy night with over 20 minutes spare, and November comes to about 448 credits. The slips are in side notes and rare emergencies, and wouldn't change the launch.
- **20 minutes** (counts). The schedule, credit estimate and setup script are sound: every promise holds with over 20 minutes spare, at about 448 credits. But the emergency sheet gives one wrong deadline, and two dependencies are missing, which could mislead Eric at night.
  - On the emergency sheet, correct the 2:18 restart time for a failed DEX load to about 2:00, or say to let the stock jobs finish before cancelling. (12 minutes)
  - In the "Waits for" column, add card sales to settlement and vend sales to the Sunday re-merge, and correct the script comment claiming its lists are complete. (8 minutes)
- **20 minutes**. The schedule meets every promised time, the cost is well under 550 and the script is sound. But two entries on the sheet Eric uses at 4 am could mislead him and cost San Joaquin its pick lists.
  - Correct the rescue advice for a failed DEX load: stopping the chain early means redoing the stock jobs, so the restart deadline is about 2:00, not 2:18. (12 minutes)
  - Add the two missing entries to the "Waits for" column (card sales for settlement, vend sales for the Sunday re-merge) and correct the script comment claiming its lists are complete. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The "Waits for" column leaves out two real dependencies: settlement also needs the card sales job, and the Sunday re-merge needs the vend sales job. The script wrongly says its lists cover everything. Eric could keep retrying settlement without seeing the cause. *(missing)*
2. If the DEX load fails, the sheet says cancel the chain, run jobs one at a time, and restart by 2:18. Cancelled early, the stock jobs must be rerun too, so the safe time is about 2:00. Restarting at 2:18 misses San Joaquin's 3:30 pick lists. *(fact or figure)*

Slips that would do no harm:

1. The credits sheet says the night warehouse will be on "for half as long". Its own figures, 353 credits falling to 243 on the same size, mean about 70% as long. The credit totals are right. *(fact or figure)*
2. The note on the March 14, 2027 clock change misses that the 3:45 Sunday re-merge would overlap two jobs still running, breaking the two-at-a-time rule. Its 3:23 pick-list time also leaves only 7 minutes to spare, not 20. *(reasoning or advice)*

The verdict: The schedule meets every promised time on a heavy night with at least 39 minutes to spare, and November comes to about 448 credits, under 550. The troubleshooting guidance is weaker: two dependencies are missing and one restart deadline is too late.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every promised time holds on a heavy night with at least 39 minutes to spare, at about 448 credits against the 550 cap. | Every promised time holds on a heavy night with at least 39 minutes to spare, at about 448 credits against the 550 limit. | Every promised time holds on a heavy night with at least 39 minutes to spare, at about 448 credits, with a careful, runnable setup script. |
| What holds it back | The 4 am recovery sheet gives too late a restart time for a failed DEX load, and "Waits for" omits two real dependencies. | The 4 am help sheet gives too late a restart time for a failed DEX load, and settlement's need for card sales is not shown. | The 4 am help sheet gives too late a restart time for a failed DEX load, and "Waits for" omits two real dependencies. |
| Why this grade | The schedule, budget and script all do what Deepa asked, and the stuck-job guide goes beyond what most would supply. The confirmed mistakes affect rare failure nights, not the normal run, and are quick to fix. | The schedule, budget and setup script all work and can be used as they stand. The real errors sit in failure guidance and two unlisted dependencies, which need a quick fix but don't affect a normal night. | It meets the deadlines, the late files and the budget, and the script is careful and can be undone. The errors only bite when a job fails, in recovery guidance most professionals would not have supplied. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The schedule, setup script and credit estimate are sound and meet every promised time. But the emergency instructions would not stop the running jobs on a bad night, when the 3:30 pick lists depend on them.
  - Correct the emergency steps for late pick lists so they cancel every job still running by name, not just the first job, which has already finished. (20 minutes)
  - Add the two missing dependencies to the schedule (settlement needs card sales, Sunday re-merge needs the vends merge) and correct the script's claim that its lists are complete. (10 minutes)
- **30 minutes** (counts). The schedule, setup script and credit estimate do what was asked. But the instructions for rescuing late pick lists don't work as written, and someone will rely on them in the middle of the night.
  - Correct the emergency steps for late pick lists so they cancel every running job by name, because the single command given leaves the other jobs running. (20 minutes)
  - Show on the schedule that settlement also needs the card sales job and the Sunday re-merge needs the vends job, and correct the script's note claiming full coverage. (10 minutes)
- **30 minutes**. The schedule, credit estimate and setup script meet the request. But the emergency instructions Eric would follow when pick lists are at risk don't stop the running jobs, and two things jobs wait for are missing.
  - Correct the emergency steps for late pick lists so they cancel each job still running by name, since the command given stops only the first, already finished job. (20 minutes)
  - Show on the schedule that settlement also needs card sales and the Sunday re-merge needs the vends merge, and correct the script note claiming its lists are complete. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The emergency steps for late pick lists say one command stops the chain. It cancels only the first job, already finished by then, so other jobs keep running. Each running job must be cancelled by name, or the 3:30 pick lists can be missed. *(does not work)*
2. The schedule omits two real dependencies: settlement also needs the card sales job, and the Sunday re-merge needs the vends merge. The script wrongly says its lists cover everything. If card sales is stuck, settlement fails and the schedule doesn't show why. *(missing)*

Slips that would do no harm:

1. The credits sheet says the night warehouse will be on for half as long. Its own figures, 353 credits falling to 243, mean about two-thirds as long. The credit totals are right. *(fact or figure)*

The verdict: The schedule meets every promised time on a heavy night with at least 39 minutes to spare, at about 448 credits against 550. But the emergency steps for rescuing late pick lists don't stop the running jobs, and two job dependencies are left out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every promised time holds on a heavy night with at least 39 minutes spare, at about 448 credits, using a complete setup script with a way back. | Every promised time holds on a heavy night with at least 39 minutes spare, at about 448 credits, with reasons and workings shown. | Every promised time holds on a heavy night with well over 20 minutes spare, at about 448 credits, with a careful, ordered setup script. |
| What holds it back | The emergency stop for late pick lists cancels only the first job, and two real dependencies are missing from the schedule. | The emergency step for late pick lists cancels only the first job, so someone following it at 2 am would lose precious minutes. | The emergency stop command for late pick lists cancels only the first job, so Eric could lose precious minutes when it matters most. |
| Why this grade | The schedule, budget and script all do what was asked, with a clear 4 am guide most would not supply. The emergency-stop error matters only on a bad night, and the guide's own check would reveal it. | The schedule, budget and setup script all do what was asked, and it handles traps many would miss. The faults sit in the failure instructions and two unlisted dependencies, so normal nights run correctly. | The schedule, budget and script all do what was asked, and the stuck-job guide goes beyond the usual. The faulty stop command and two unlisted dependencies need fixing, but neither affects a normal night. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 16-job main chain, settlement and Sunday jobs from Randy's Medium times with a 10 s gap. Every start and finish matches the Schedule: heavy night pick lists 2:51, Sales Daily 3:09, last job 3:33. Never more than two jobs at once.
- Took the latest landing of each feed from the arrivals file (12:12, 1:14, 1:31, 2:06, 4:42). Every load starts after its file, and the dates are right.
- Compared all 16 operators' promised times with Leilani's table. They match, the earliest times are right, and every one has at least 20 minutes to spare on a heavy night.
- Recomputed the night credits: Medium 243, Small 225, Large 389-390. All agree with the workbook.
- Replayed the query log and task history with the current settings: 1,195.0 credits, the same as the bill. My dashboard replay on Small/120 s gave 137 credits without the new operators and about 178 with them on staggered sessions. The estimate of 161 is reasonable and the total stays under 550.
- Read the SQL for roles, grants, users (all 18 moved), monitors, task order, cron lines and reset timing, checking task and monitor behaviour against Snowflake's documentation. Not run, as there was no account. No error found that would stop the script.
- Checked the AFTER lists against 'Needs first' in nightly\_jobs.xlsx. Two real upstream jobs are not covered.
- Checked the 'If it's stuck' commands against Snowflake's documentation. The cancel command does not do what the sheet says.
- Looked at all six page images. Nothing is cut off or overlapping.

Inspector 2:

- Rebuilt the heavy and typical night from Randy's Medium times, 10 s gaps and the script's AFTER lists: pick lists done 2:51, route sheets 3:01, Sales Daily 3:09, extracts 3:29, 13-week trend 3:33, settlement 5:16. All match the workbook and message, and never more than two main-chain jobs run at once.
- Checked the latest landing of each feed in the arrivals file (12:12, 1:14, 1:31, 2:06, 4:42). All match, and every load starts after its file.
- Compared all 16 operators' promised times with Leilani's table: no differences. Every promise keeps at least 20 minutes to spare.
- Compared all 20 jobs' typical and heavy times with the sizing workbook: no differences.
- Replayed the job history and query log at the current settings: 1,195.0 credits, matching the metering file.
- Replayed dashboards for 16 operators on Small with 120 s auto-suspend: about 157 to 159 credits against the stated 161. Analysts about 19 against 20.
- Recomputed the night run at 243 credits, the November total at 448 and the rough month at 520: all agree.
- Read through the SQL (no Snowflake account to run it on): 20 tasks, 18 users moved, the drop order and the rollback list are complete, and 4:00 pm PST is midnight UTC on Nov 1.
- Compared each task's AFTER list with the 'Needs first' list in nightly\_jobs.xlsx: 18 jobs are covered and 2 are not.
- Checked the retry times on 'If it's stuck' against the simulated chain: they hold.
- Looked at all six page images: nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Earliest ready-by time per item across the 16 operators (all set by San Joaquin, some shared): pick lists 3:30, route sheets 4:30, Sales Daily 5:00, extracts 5:30, market shrink 6:00, 13-week trend 7:00, settlement 7:00. With 20 minutes to spare, pick lists must be done by 3:10 on a heavy night.
   - The work **agrees**
2. Latest landings in the four weeks (feed arrivals file): VMS export 12:12 am, DEX 1:14, cashless 1:31, kiosk 2:06, settlement 4:42. No LOAD\_ job should be timed to start before its feed's latest landing, because SP\_RUN errors instead of waiting.
   - The work **agrees**
3. The pick-list path is LOAD\_DEX, FCT\_VEND\_SALES, MART\_PREKIT. Heavy night on Small: 37.6 + 82.4 + 29.6 = 149.6 min, so from about 1:15 to 1:20 it ends about 3:45 to 3:50 and misses. On Medium: 19.9 + 35.8 + 15.7 = 71.4 min, ending about 2:31. On Large: 43.3 min. So the heavy jobs on this path need Medium or larger, and the master, dimension and inventory jobs must run ahead of it. One single start after the 2:06 kiosk landing on Medium ends about 3:21, inside 3:30 but without the 20 minutes.
   - The work **agrees**
4. At most two jobs at once on one warehouse: the side-by-side tests show pairs do not slow down, while three at once take roughly 37 to 52% longer.
   - The work **agrees**
5. Reference schedule: one Medium load warehouse, two jobs at a time, starts at 12:20, 1:20, 1:35, 2:10 and 4:50. Heavy-night finishes: pick lists 2:31, route sheets 2:41, market shrink 2:50, Sales Daily 2:51, extracts 3:11, 13-week trend 3:13, settlement 5:05. About 9.9 credits on a heavy night and 9.2 on a typical one, roughly 280 for November (5 Mondays heavy, 25 typical), plus about 8 to 11 for a weekly late-DEX re-merge and purge. Other designs are valid if they hold the times and the budget: Small for side jobs plus Medium for the pick-list path is about 327; all Large is about 468.
   - The work **differs, and the work is right**: One 1:35 chain plus 5:00 settlement also meets every time with 39+ minutes spare, at 243 credits.
6. Dashboards need their own warehouse at Small with auto-suspend of 120 s or more, or Medium at 60 s or more, to keep 95% of pages within 8 s (Small/120 = 6.8 s, Medium/60 = 7.1 s; Small/60 = 8.9 s and every XS setting fail). Multi-cluster warehouses are not available on Standard Edition.
   - The work **agrees**
7. Dashboard running time from the query log: at 120 s auto-suspend about 2.9 h per weekday and 0.8 h per weekend day, about 68 h in November, or 81 h after adding 20% for logins going from 55 to 66. On Small that is about 135 to 163 credits. Small/300 s would be about 277 to 332, Medium/60 s about 149 to 178. Analysts on their own XS at 60 s: about 19 to 23 credits (query times scaled 2.9 times from Medium).
   - The work **agrees**
8. November total for the reference design is about 440 to 480 credits, under 550, against 1,195 compute credits metered in the 28 days (about 1,280 per 30 days). Only LATE\_DEX\_REMERGE and PURGE\_STAGE may go weekly; all other jobs stay nightly.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
