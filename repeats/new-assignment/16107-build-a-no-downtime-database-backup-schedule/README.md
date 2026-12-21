# Build a no-downtime database backup schedule

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16107 of [Database Architects](../../../jobs/15-computing-and-math/15-1243.00-database-architects/README.md)

> **O\*NET task:** Develop load-balancing processes to eliminate down time for backup processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1243.00-database-architects/16107-everyday-rebalance-the-weekly-oracle-backup-schedule/README.md).

| What was asked | Design a weekly schedule and SQL Server script that run database backups on two standby servers in turn, moving read traffic between them so sign-offs never stop. |
|:---|:---|
| Employer (invented) | Lindley Aero Records, Inc., Greensboro, NC |
| To hand over | Excel backup schedule with load figures, and one T-SQL deployment script |
| Time a person needs from scratch | **32 hours** (three estimates: 26, 32, 32) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 40 minutes, 40 minutes, 60 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **Lindley Aero Records, Inc. (Greensboro, NC)**  
> **#hosted-platform, Tuesday, February 10, 2026**
>
> **Latoya Fox** (Director of Hosted Services), 8:42 AM  
> Good morning, Ms. Singh. HangarLog goes into read-only mode while the full backups run on the primary, from 12:30 to about 2:35 each morning and until nearly 6:00 on Sundays. Those are the hours when line crews need to sign off aircraft. Ms. West has told our clients that this will stop by the end of the month.
>
> **Latoya Fox**, 8:47 AM  
> Please design the replacement. The backups are to be shared between the two secondaries, with read sessions moved from one to the other so that sign-offs are never interrupted and no node is overloaded. I would be grateful for two files by Wednesday, February 18:
>
> 1. An Excel workbook with the weekly backup schedule: every database, its node, day, start and expected finish, and its log backups. Please include the load figures that show each node within the DBS-07 limits, at today's sizes and with six months of growth.
> 2. One .sql script that sets all of this up, including the read routing, and retires the three old jobs.
>
> **Charlotte Morgan** (Database Administrator), 8:55 AM  
> Good morning. I will run the script on the test cluster on February 19 and in production on Sunday, February 22. I would like to run the same file, unchanged, on each of the three nodes. It should also keep working without edits after a failover between SQL01 and SQL02. Jobs marked Fixed in the inventory cannot be moved.
>
> **Charlotte Morgan**, 8:58 AM  
> Files attached:
> - DBS-07_Backup_and_Read_Routing_Standard_Rev4.docx
> - HLAG01_inventory.xlsx
> - HLAG01_availability_group.sql
> - current_backup_jobs.sql
> - read_sessions_hourly_2026-01-12_to_2026-02-08.csv
> - backup_history_2026-01-26_to_2026-02-08.csv
>
> **Latoya Fox**, 9:01 AM  
> Thank you both.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-07\_Backup\_and\_Read\_Routing\_Standard\_Rev4.docx](inputs/DBS-07_Backup_and_Read_Routing_Standard_Rev4.docx) · Word document, 39 KB
- [HLAG01\_availability\_group.sql](inputs/HLAG01_availability_group.sql) · SQL code, 2 KB
- [HLAG01\_inventory.xlsx](inputs/HLAG01_inventory.xlsx) · Excel workbook, 11 KB
- [backup\_history\_2026-01-26\_to\_2026-02-08.csv](inputs/backup_history_2026-01-26_to_2026-02-08.csv) · CSV table, 17 KB
- [current\_backup\_jobs.sql](inputs/current_backup_jobs.sql) · SQL code, 6 KB
- [read\_sessions\_hourly\_2026-01-12\_to\_2026-02-08.csv](inputs/read_sessions_hourly_2026-01-12_to_2026-02-08.csv) · CSV table, 100 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HLAG01\_backup\_and\_routing.sql](output/HLAG01_backup_and_routing.sql) · SQL code, 56 KB
- [HLAG01\_weekly\_backup\_schedule.xlsx](output/HLAG01_weekly_backup_schedule.xlsx) · Excel workbook, 62 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Ms. Fox, Ms. Morgan,
>
> The weekly schedule workbook and the setup script are ready. **I had no SQL Server here, so the script has never been run.** I checked the timing and failover logic in a separate simulation that read its windows and database list from the script. February 19 will be the script's first real run.
>
> **The schedule**
>
> The new backups never put HangarLog in read-only mode. The old job will do so for the last time in the early hours of Sunday, February 22.
>
> | | SQL02 | SQL03 |
> |---|---|---|
> | Full backups | Tier 1 daily, Tier 3 weekly | Tier 2 daily, HL_Training weekly |
> | First backup starts | 05:15 | 08:15 (Sat 07:30) |
> | Latest finish, today's sizes | 06:58 | 10:21 |
> | Latest finish, with six months of growth | 07:27 | 10:36 |
> | Highest read sessions / limit | 860 / 900 | 590 / 640 |
> | Commit latency / limit | 7.9 / 10 ms | 2.9 / 10 ms |
> | Redo delay / limit | 6 / 60 s | 38 / 60 s |
>
> - **Why mornings:** read sessions reach 1,179 at night, more than either secondary may carry alone.
> - **Log backups:** they run day and night at the DBS-07 intervals, normally on SQL02.
> - **Failover:** SQL01 and SQL02 swap places with no edits. If a secondary fails, the rule 3.4 arrangements start by themselves.
>
> **For Ms. Fox**
> - **Sessions:** on weekdays around 10:00, SQL02 may reach 96% of its session limit. About 4% more sessions would reach it. The files give no session growth, so I assumed none.
> - **Database growth:** please have the schedule reviewed in September, and again when HL_Docs_2027 opens. By about then, SQL03 could no longer cover everything if SQL02 failed.
>
> **For Ms. Morgan**
> 1. **Order:** run the script on both secondaries first, then on the primary. It stops with a message if the order is wrong or an old backup job is still running.
> 2. **February 22:** start after the old Sunday job ends, at about 05:50, and finish the primary by 06:15. Any time up to 09:00 still works.
> 3. **Test cluster:** the script writes to `\\GSO-BK01\sqlbackup\HLAG01`. Before February 19, please make sure the test cluster cannot reach the production share. It also needs an availability group named HLAG01, the same linked servers and the DBA On Call operator.
> 4. **First check on February 19:** on a secondary, run `SELECT * FROM DBAUtil.bkp.RoutingNow`. It must show the routing lists, because a node starts full backups only once it sees it is off the list.
> 5. **Old jobs:** the script deletes the three jobs and the two procedures they called. `current_backup_jobs.sql` restores them, and the steps back are at the end of the script.
>
> **My decisions, for you to confirm**
> - If application sessions are still on a node 10 minutes after its planned start, the backup goes ahead and logs a warning. DBS-07 does not cover this case.
> - I added a daily 13:30 check that e-mails DBA On Call if a backup is missing or a new database has no schedule.
> - If SQL01 is down on a Saturday while SQL02 is primary, part of Tier 2 waits until Sunday because of CHECKDB.
>
> Files are in output/:
> - HLAG01_weekly_backup_schedule.xlsx
> - HLAG01_backup_and_routing.sql

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The schedule fits every limit, and the script sets up the live backups and session routing correctly. The two faults, a misleading optional preview and one overstated comment, do not affect the planned test or go-live.
- **Nothing** (the middle answer). The schedule covers every database, stays inside all limits, and the script does what was asked. The two faults are a misleading optional preview and one loose comment; neither affects the real backups.
- **Nothing**. The schedule keeps every server within its limits, now and in six months, and the script sets it up safely. The faults are a misleading optional preview and one inaccurate comment; neither changes the backups that actually run.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Make the full-backup preview of a future date assume the second server has already done its top-priority backups, then check it lists eight databases ending about 09:32. (25 minutes)
  - Change the two delete steps for fixed jobs and backup windows to replace only the script's own rows, correct the comment, and test that hand-added rows survive a rerun. (15 minutes)
- **40 minutes** (counts)
  - Make the preview of a future date assume the other server's top-priority backups and earlier weekly ones are done, then check that Saturday shows eight databases ending about 09:32. (25 minutes)
  - Change the fixed-job and backup-window sections to replace only the rows the script itself lists, as the database section does, then rerun to confirm hand-added rows survive. (15 minutes)
- **60 minutes**
  - Change the full-backup procedure so a preview of a future date assumes the second server's backups, and earlier scheduled ones, succeeded, then check that it lists eight databases ending about 09:32. (40 minutes)
  - Make the script replace only the fixed jobs and backup windows it lists itself, as it already does for databases, then rerun it to confirm hand-added rows survive. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script's suggested preview of a future Saturday on the third server is wrong. It lists six top-priority backups that the second server normally does and leaves five daily ones unplanned. It should show only that server's eight databases, finishing about 09:32. *(does not work)*
2. A comment in the script says extra settings rows added by hand are kept. Running it again silently wipes hand-added fixed jobs and backup windows, so backups could then overlap a job someone had added. Only added servers and databases are kept. *(fact or figure)*

The verdict: The schedule and script meet the backup standard: sign-offs are never blocked, server loads stay within limits, and six months of growth fits. The flaws are a built-in preview that shows a wrong plan for future dates and a misleading comment about hand-added settings.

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
| What it does best | One unchanged script finds each node's role on every run, so backups and read routing keep to the standard and survive a failover without edits. | It finds backup windows that respect every session limit and fixed job, then automates them in one failover-aware script that runs unchanged on all nodes. | The backup windows satisfy every session, speed and fixed-job limit, and one unchanged script runs them on all three servers, even after a failover. |
| What holds it back | The preview command suggested in the script gives a misleading plan for future dates, and re-running wipes hand-added fixed jobs despite a comment saying otherwise. | The script's suggested Saturday preview shows the wrong plan, and re-running it wipes hand-added fixed jobs despite a comment saying they are kept. | The suggested preview shows a wrong Saturday plan, and re-running the script silently deletes hand-added fixed jobs despite a comment saying they are kept. |
| Why this grade | The schedule avoids every fixed job, stays within all load limits now and in six months, and ends the read-only periods. The two confirmed faults affect a preview and hand-made settings, not the nightly backups. | Both files do what was asked: backups leave the sign-off hours, loads stay within limits with growth, and one safe script handles failover. The two faults affect a preview and later hand edits, not the live schedule. | The schedule keeps sign-offs open and every server within its limits, now and after six months' growth. The script handles failover and outages safely. Its two faults affect a preview and later manual edits, not the nightly backups. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed hourly session peaks from the CSV (weekday max 1,179; 860 at 10:00; 589 at 07:00; weekend max 1,056). All match the workbook, and both nodes stay within 900 and 640.
- Rebuilt full backup times at 17.7 and 12.0 GB/min, today and with six months of growth. All windows fit; the finish times on the schedule are right.
- Checked the windows against the BI extract, CHECKDB, off-site copy, clean-up and the 15-minute drain and return rule. No conflicts, including on Saturday.
- Checked databases, tiers, sizes, growth, log intervals, stripe tests and the exclusion of HL\_Conv\_2018 against the inventory. No errors.
- Ran the script on a three-node SQL Server 2019 CU32 test group (cluster type NONE, small databases, UNC path replaced by a local folder). It stopped correctly when run on the primary first, installed on SQL02, SQL03 then SQL01, removed the old jobs, and re-ran cleanly on SQL02 and SQL01.
- Opened window 1 in the test group. Routing moved sessions off SQL02, six COPY\_ONLY Tier 1 fulls ran with 4 files each, log backups ran alongside, and SQL02 returned to the list.
- Stopped SQL02. SQL01 took the sessions during SQL03's window and SQL03 ran Tier 1 and Tier 2 fulls.
- Failed over SQL01 to SQL02. The roles and routing followed without edits.
- Ran the preview commands given in the script header. The full backup preview for SQL03 gave a wrong plan (see mistake).
- Viewed page images of the Summary, Week at a glance, Log backups and Sunday load sheets. They are readable and match the figures.

Inspector 2:

- Session peaks recomputed from the hourly log: weekday 1,179 at 01:00, 860 at 10:00, 589 at 07:00; weekend 1,056. All match the workbook. SQL02 at 860 of 900 and SQL03 at 590 of 640 are within limits.
- Full backup durations recalculated from inventory sizes and the December test speeds (17.7 and 12.0 GB/min), today and with six months of growth: Sunday SQL02 103 and 132 min, SQL03 122 to 127 and 137 to 142 min. All match and fit the windows.
- Rule 3.4 case with SQL02 out: 207 to 212 min today and 265 to 269 min in six months, inside 280 min. Correct.
- Windows checked against BI extract, CHECKDB, off-site copy and clean-up at their longest run times: no clash, and rule 5.3 is met on Saturday and Sunday.
- All 22 group databases plus HL\_Training are scheduled with the right tier, frequency and log interval; HL\_Conv\_2018 is correctly left out.
- File counts checked against the limits: 4 on SQL01/SQL02 (7.9 ms, 6 s) and 2 on SQL03 (2.9 ms, 38 s) are right.
- Ran the script on a three-node SQL Server 2025 availability group I built (no Windows cluster, tiny databases, backup path swapped for a local one). Primary first: it stops as documented. Secondaries then primary: it installs six jobs, changes the routing and removes the old jobs.
- Ran the script a second time on all three nodes: no errors and no duplicate jobs. A hand-added row in bkp.FixedJob was deleted; one in bkp.DatabasePlan was kept.
- Let the Agent jobs run a window (window times and drain wait shortened for the test): SQL02 left the routing list, took COPY\_ONLY fulls of Tier 1 in 4 files with Tier 2 log backups alongside, and then returned to the list.
- Stopped SQL02: routing changed to an even share between SQL01 and SQL03, and changed back when SQL02 returned. After a forced failover to SQL02, SQL01 was given window 1 without edits.
- Ran the two preview commands from the script header: the routing preview is right; the full backup preview for the window 2 node is wrong (see mistakes).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Backup files per full: 4 on GSO-SQL02 (and SQL01, identical host), 2 on GSO-SQL03. The 8-file SQL02 test broke the 10 ms commit limit (21.4 ms); the 4- and 8-file SQL03 tests broke the 60 s redo limit (214 s, 390 s). Planning rates: 745 GB/42 min = 17.7 GB/min on SQL02 and 745/62 = 12.0 GB/min on SQL03.
   - The work **agrees**
2. SQL02 (synchronous secondary) window: SQL03 can carry all reads (640 rating) on weekdays only in the hours 05, 06, 07 and 17, 18, 19 (highest peaks 575, 493, 589, 573, 489, 605); weekends 05:00 to 20:00. With 15 minutes each side the natural window is fulls from 05:15 to 07:45, 150 min or about 2,660 GB. The evening hours are also usable apart from Wednesday's BK01 clean-up at 18:00 and the off-site copy, which can run to 17:20.
   - The work **agrees**
3. SQL03 window: SQL02 can carry all reads (900 rating) in the weekday hours 04 to 20. SQL03 must follow SQL02, not overlap it, and finish before the off-site copy at 13:00, so about 08:15 to 13:00 (285 min, about 3,420 GB). On Saturday, if SQL03 starts at 08:15, its fulls must end by 10:15 so reads are back on both nodes before SQL02's CHECKDB at 10:30 (120 min, about 1,440 GB).
   - The work **agrees**
4. Volumes: Tier 1 is 1,016 GB now and 1,528 GB in six months; Tier 2 is 1,460 and 1,640 GB; daily total 2,476 and 3,168 GB. Tier 3 in the group is 3,829 GB a week with no growth, plus HL\_Training 52 GB on SQL03. HL\_Conv\_2018 gets no backup. Daily fulls alone (3,168 GB) exceed SQL02's window at six months and SQL03's Saturday window, so databases must be split and Tier 3 spread over the week. Several splits are valid; one worked split peaks at 147 min on SQL02 and 176 min on SQL03.
   - The work **agrees**
5. Fulls on secondaries must be COPY\_ONLY (SQL Server 2019) and differentials are not possible there. Log backups must be ordinary, not COPY\_ONLY, every 15, 30 and 60 minutes by tier, continuing during fulls. HL\_Training takes an ordinary full on SQL03 and has no log backups.
   - The work **agrees**
6. Routing outside windows: equal sharing through a nested list such as (('GSO-SQL02','GSO-SQL03'),'GSO-SQL01'). The highest peak of 1,179 sessions becomes about 590 per node, within 640 and 900; today SQL02 alone carries 1,179, over its 900 rating. The list must be changed on the current primary, so jobs on a secondary call it through the linked server.
   - The work **agrees**
7. Failover: assignment must follow role (synchronous secondary, asynchronous secondary) and not a fixed server name, so SQL01 takes SQL02's work when SQL02 is primary. With one secondary out, the survivor runs all Tier 1 fulls: at six months about 86 min at the SQL02 rate or 127 min on SQL03, both inside the window.
   - The work **agrees**
8. The script disables or removes HL Nightly Full Backup, HL Log Backup 15 Min and HL Training Weekly Full, never calls SetServiceMode READONLY, restores shared routing even if a backup fails, can be run again, and follows DBS-07 section 6 (DBAUtil schema bkp, 'HL Backup - ' job names, owner sa, operator DBA On Call, file paths and names, logging).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
