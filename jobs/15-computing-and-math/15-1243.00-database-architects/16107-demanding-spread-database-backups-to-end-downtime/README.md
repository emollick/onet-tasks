# Spread database backups to end downtime

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16107

> **O\*NET task:** Develop load-balancing processes to eliminate down time for backup processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan and script how one alarm-monitoring company spreads its database backups over three servers so the operators never lose their screens. |
|:---|:---|
| Employer (invented) | Sinnissippi Central Monitoring, Inc., Rockford, IL |
| To hand over | Excel schedule workbook, SQL job script and two- to three-page Word memo |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 50) |
| Left for a person after the AI | **2 hours 45 minutes**, so 94% of a person's time is saved (three judges: 2 hours 30 minutes, 2 hours 45 minutes, 3 hours 10 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Russell Davis, IT Director <rdavis@sinnissippicentral.com>  
> **Date:** Tuesday, October 13, 2026, 8:12 AM  
> **Subject:** FW: backups and the boards
>
> Morning! Bruce's email is below and Debra has picked it up, so this one is yours now. I want backups to stop costing the floor anything: no more manual mode, no more slow boards, at any hour.
>
> We have three SQL servers and nearly all the backup work lands on two of them while they're busy. Please work out how to spread it, which server does what and when, so we still meet DBSTD-014. Hector's trials and his idea are in the folder. He's on leave until November 9 and can't be reached, so use whatever of it helps.
>
> What I need back:
>
> 1. **A schedule workbook (.xlsx).** Every backup of every database: server, day, start, stripes, expected length. Show the numbers that tell us it fits and meets the standard.
> 2. **The job code (.sql).** The procedure, whatever tables it needs, and the Agent jobs, ready for us to test. It has to keep working by itself when roles are swapped or a server is down. We swap for patching every month, oh, and it happened by surprise in September too.
> 3. **A memo to Debra (.docx, two to three pages).** She approves it. She runs operations and isn't a database person. What changes, what the floor will see, what happens with a server out, and anything she has to decide.
>
> No new hardware, storage or software, Theresa was very clear on that. If someone else's job has to move, say which and to when and I'll go ask them. I'd like to switch over the week of November 2.
>
> Oh, and Andre's inventory is from yesterday so it's current. Thank you!!
>
> Russell  
> Sinnissippi Central Monitoring, Rockford
>
> ---------- Forwarded message ----------  
> **From:** Bruce Payne, Overnight Floor Manager  
> **To:** Debra Willis, VP Operations  
> **Cc:** Russell Davis  
> **Date:** Monday, October 12, 2026, 6:47 AM
>
> Debra, we were on paper cards again Saturday and Sunday, two hours each, for backups. It's the busiest stretch of the night for us with all the panel test signals coming in. Then there's the slow spell at 1 most weeknights and the freezes after 3:30. My log is attached. Can somebody please fix the backups for good?
>
> Bruce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-09\_Griffin\_backup\_trials.eml](inputs/2026-10-09_Griffin_backup_trials.eml) · email, 2 KB
- [DBSTD-014\_rev6.docx](inputs/DBSTD-014_rev6.docx) · Word document, 38 KB
- [ERRORLOG\_RKF-SQL01\_extract.txt](inputs/ERRORLOG_RKF-SQL01_extract.txt) · text, 56 KB
- [backup\_jobs\_current.sql](inputs/backup_jobs_current.sql) · SQL code, 4 KB
- [floor\_log\_overnight\_sept-oct.xlsx](inputs/floor_log_overnight_sept-oct.xlsx) · Excel workbook, 7 KB
- [image\_backup\_jobs.json](inputs/image_backup_jobs.json) · JSON data, 4 KB
- [msdb\_backupset\_export\_2026-09-21\_to\_10-11.csv](inputs/msdb_backupset_export_2026-09-21_to_10-11.csv) · CSV table, 2.5 MB
- [perf\_hourly\_2026-09-21\_to\_10-11.csv](inputs/perf_hourly_2026-09-21_to_10-11.csv) · CSV table, 79 KB
- [platform\_inventory\_2026-10.xlsx](inputs/platform_inventory_2026-10.xlsx) · Excel workbook, 12 KB
- [restore\_drill\_RD-2026-2.pdf](inputs/restore_drill_RD-2026-2.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [backup\_jobs\_new.sql](output/backup_jobs_new.sql) · SQL code, 60 KB
- [backup\_schedule.xlsx](output/backup_schedule.xlsx) · Excel workbook, 89 KB
- [memo\_debra\_willis.docx](output/memo_debra_willis.docx) · Word document, 39 KB

memo\_debra\_willis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_debra_willis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_debra_willis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Russell, I've done the schedule workbook, the job code and the memo to Debra. On paper the plan ends manual mode, the 1:00 slow spell and the freezes from November 2, and it meets DBSTD-014. **I had no SQL Server here, so the job code has never been run.** I checked its rules by simulation. It installs switched off, and the tests are in the workbook.
>
> **This week, please**
> - **Our recovery has been broken since August 19.** Andre's image jobs 31 and 32 take a log backup every morning and throw it away, so we can't restore past that point. If data were damaged today, we could lose up to a day.
> - The same two jobs cause the 3:40 and 4:15 freezes, and the 3:40 one caused the September 24 swap.
> - Ask Andre to set them back to C: only, like job 33. Tell Judith too, because the change was made for an audit request.
> - Then run one fresh full on Wednesday night; the steps are in the workbook.
>
> **Who does what**
>
> | Server | Backup work |
> |---|---|
> | RKF-SQL01 (boards) | Log and system backups only |
> | RKF-SQL02 | Rockford's full backups, 8:00 p.m. to midnight and weekend days |
> | BEL-SQL03 | Belvidere's full backups, from 9:20 p.m. and on Saturdays |
>
> If roles swap, the Rockford server without the boards takes over the Rockford fulls. If a server is out, the other site covers, except for the three largest databases, which wait.
>
> **People to ask**
> - **Andre, beyond the image jobs:**
>   - Leave the new full backup folder out of the copy job between sites. The plan doesn't work without this.
>   - Keep files longer before they are purged.
>   - Start patching after 10:00 p.m. at Rockford and 11:00 p.m. at Belvidere.
>   - The inventory doesn't say who owns the copy job or the purge; I assumed Andre.
> - **Your own team:** index maintenance moves to Saturday 7:00 a.m. and Sunday 8:00 a.m., starting October 31.
>
> **Where it is tight**
> - **SignalCore restore:** 3 h 52 min at worst against the 4 h limit, based on one drill. Growth uses up that margin in about a year.
> - **First night after a Rockford server fails without warning:** a restore could take nearly 4 h 30 min. Debra is asked for an exception.
> - **Rockford backup storage:** peaks at 84% around December 5, against the 85% limit.
>
> **Hector's trials:** RKF-SQL02 isn't a coin flip. His bad September 22 run hit index maintenance. Sending everything to Belvidere at 2:00 a.m. wouldn't work: that is the busiest hour, and Belvidere is already 10 to 12 minutes behind then.
>
> The memo is written as coming from you. It asks Debra for three approvals, including an exception for being below standard until the changes are in. Please read it before you send it.
>
> Files are in /work/output:
> - backup_schedule.xlsx
> - backup_jobs_new.sql
> - memo_debra_willis.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 30 minutes**. The plan is sound, detailed and honest about being untested. But the code can stall or miss backups in situations it was asked to handle, and Debra would sign exceptions that understate today's risk and leave gaps.
  - Change the job code so a paused or offline database is recorded and skipped, instead of blocking every later full backup at that site. (35 minutes)
  - Give the stand-in Rockford server a morning slot long enough for its 165-minute signal backup, then recheck server load, restore times and the swap statements. (60 minutes)
  - Correct the memo and message: damage today could lose nearly a week of signal data from the official backups, not up to a day. (15 minutes)
  - Widen the failed-server exception Debra signs, so it covers a Saturday failure, when the 4-hour limit is missed from late afternoon. (25 minutes)
  - Add the missing present-day breaches to the exception: billing and portal logs saved too rarely, and two servers with no system backups. (10 minutes)
  - Tell Debra and the floor that the old 1:00 a.m. job still causes one last slow spell on November 2. (5 minutes)
- **2 hours 45 minutes** (counts). The plan is sound and well evidenced, but Debra would sign on an understated data loss and incomplete exceptions, and the job code can stall or miss a night in cases it was asked to handle alone.
  - Correct the memo and message: damage today could lose most of a week of signal data, not one day, because nothing after Sunday's full backup can be relied on. (25 minutes)
  - Fix the job code so one paused or offline database is recorded and skipped, instead of stopping every lower-priority full backup at that site until someone steps in. (35 minutes)
  - Give the stand-in Rockford server a morning slot long enough for the signal database, recheck the load, and update the code and workbook. (60 minutes)
  - Rewrite the failed-server exception Debra signs so it also covers a Saturday failure, when the four-hour restore limit is missed from late afternoon into the evening. (30 minutes)
  - Widen the present-state exception to include billing and portal logs saved too rarely and the two servers with no system backups. (15 minutes)
- **3 hours 10 minutes**. The plan is sound, well evidenced and honest about being untested. But Debra would sign on an understated risk and incomplete exceptions, and the code can stall or miss backups in the very swap situations Russell said it must handle.
  - Correct the memo and message: damage today could lose nearly a week of signal data from the official backups, not up to a day. (20 minutes)
  - Give the stand-in Rockford server enough morning time for the signal database after a role swap, in both code and workbook, then recheck storage load and restore times. (1 hour 30 minutes)
  - Change the job code so one paused or offline database is recorded and skipped, instead of blocking every backup queued behind it. (40 minutes)
  - Reword both exceptions Debra signs: cover weekend server failures, late billing and portal log backups, and the two servers without system backups. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say damage today could lose up to a day of signal data. From the SQL backups, the official recovery path, nothing after early Sunday can be restored, so the loss can approach a week. Debra is asked to sign on the smaller figure. *(fact or figure)*
2. When the Rockford servers swap roles, the stand-in needs 165 minutes for the signal database but its morning slot is 130. After a late-evening swap, or over a month start, there is no new copy for about 48 hours and restore takes about 5 hours, not 4. *(does not work)*
3. If one database is paused or offline on the backup server, the job stops there, records nothing and retries the same one every ten minutes. Every lower-priority full backup at that site is blocked until someone steps in, though the memo promises it adapts by itself. *(does not work)*
4. The exception for a failed Rockford server covers only one night, about 1:20 to 8:00 a.m. If the server fails on a Saturday, the 4 hour restore limit is already missed from late that afternoon into the evening, which the exception does not cover. *(fact or figure)*
5. The calendar shows three backups per site on the first live night. The code treats every weekly backup as overdue, so it runs seven at Rockford and six at Belvidere, almost to midnight. Staff checking the cutover against the calendar will see mismatches. *(fact or figure)*
6. The exception for the present state covers only the signal system. It leaves out breaches the workbook itself lists: billing and portal logs saved every 30 minutes instead of 15, and two servers with no system backups. *(missing)*

Slips that would do no harm:

1. The memo promises the floor will notice nothing from November 2. The switch happens in the daytime that Monday, so the old 1:00 a.m. job still runs and causes one more slow spell that night. *(fact or figure)*
2. The summary says every figure is a formula, but the week-by-week storage projection behind the tight 53.7 of 54.4 TB result is typed-in numbers. It cannot be traced or recalculated if database sizes change. *(layout or craft)*

The verdict: The plan finds the real causes and gives a well-supported schedule that fits in normal running. But the memo understates today's possible data loss, and the job code leaves gaps after some server swaps or when one database is paused.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the true causes, including image jobs breaking recovery since August, and builds a schedule checked against load, restore time, storage and circuit limits. | It traces every floor problem to its real cause, including image jobs breaking recovery since August, and builds a measured, load-checked schedule around that. | It traces the freezes, the September swap and the broken recovery to the image jobs, then builds a role-aware schedule checked against every limit. |
| What holds it back | Server-swap and failure cases are weaker than promised, and the memo understates today's possible data loss and the scope of the exceptions Debra signs. | Some failure cases are understated or unhandled: today's possible data loss, late role swaps, and one offline database blocking the remaining full backups. | It understates today's possible data loss as a day rather than nearly a week, and the failover code and exceptions leave real gaps. |
| Why this grade | It solves the real problem, explains the confusing trials, and supplies careful code, tests and a readable memo. Some failure cases and risk figures need correcting, but testing comes first and most professionals would miss more. | It finds hidden causes most specialists would miss, proves the plan fits, and admits the code is untested. The gaps in rare failure cases and the exception wording need fixing, but testing before switchover allows that. | It finds the real causes, delivers all three pieces and openly says the code is untested. Testing should catch the code faults, but the memo's risk figure and exceptions need correcting before Debra signs. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Installed backup\_jobs\_new.sql twice on a real SQL Server 2022 instance: no errors, nine BK2 jobs, all disabled, as claimed.
- Built a three-server availability group test (RKF-SQL01, RKF-SQL02, BEL-SQL03) with all ten databases, test repository paths and widened windows. Roles were detected correctly, and fulls, logs and system backups ran on the right servers.
- Stopped RKF-SQL02. The other two servers marked it unreachable, Rockford had no runner, and Belvidere started the cover backups as described.
- Suspended one database on RKF-SQL02 and ran the full-backup job four times: no Rockford full of any database was taken (mistake 1).
- Stepped through the schedule from 2 Nov 2026 to mid-June 2027 using the script's own fn\_DueFulls and window rows. It matches the Calendar sheet in the first week and at the December month start, except on the go-live night and its leftover on 4 Nov (mistake 5).
- Ran the same simulation with RKF-SQL01 doing the Rockford set across 1 December: SignalCore is skipped for 48 hours (mistake 2).
- Recalculated log volumes from the msdb export: SignalCore 190 GB on a weekday, about 86 GB extra per index maintenance set, 207 GB a day average. These match the workbook.
- Recalculated the normal-week SignalCore restore: 126 + 70 + 35 = 231.5 min. It matches.
- Compared the Load check's usual loads and limits with the perf export, including the 1 October billing evening. They agree.
- Traced the Summary and Restore time formulas: they point to the right cells. The weekly Capacity figures and Server out minutes are typed values.
- Traced the log chain and differential base LSNs in the msdb export: image jobs send logs to NUL, and every nightly differential after the first is based on an image snapshot.
- Recalculated restore times for a server lost on a Saturday or over a weekend: over 240 min outside the window given to Debra (mistake 4).

Inspector 2:

- Installed backup\_jobs\_new.sql twice on a real SQL Server 2022 instance named RKF-SQL01: no errors, nine BK2 jobs, all disabled, as claimed.
- Built one-replica AG\_SIGNAL and AG\_BIZ groups and ran log, system, full, cover, brake, check and clock-change procedures: all ran, and backup files were written with the right names.
- Ran two COPY\_ONLY fulls of one database at the same time: both completed, so the cover design is workable.
- Stepped fn\_DueFulls and the window rules from go-live on 2 Nov to 10 Nov: matches the Calendar sheet except in the first week (see mistakes).
- Stepped the same rules for a surprise role swap at 21:20 on a weekday: the SignalCore full is not taken until 20:00 the next day (see mistakes).
- Recalculated restore times from the June drill: 231.5 min normal worst case is right.
- Checked database sizes, log volumes, stripe speeds and trial results against the msdb and perf exports: they agree.
- Checked storage limits and hourly load against the perf export: the thresholds and totals hold.
- Checked differential base LSNs and log chain in the msdb export: every differential is based on the image snapshot, and the chain breaks every morning at 03:41.
- Checked WAN hours, repository capacity and the 84% December peak: they hold.
- Looked at memo pages 1 and 3 and the Weekly schedule page image: readable, memo is three pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WORKING LIMITS. RKF-SQL02 array: every hour with total load at or under about 565 MB/s is fine; from about 618 acknowledgement goes over 800 ms. Trials: 9/22 21:00 654 total, 1,990 ms; 9/23 about 455, fine; 9/25 4 stripes 627, 1,239 ms; 9/28 02:00 618, 1,073 ms; 9/30 and 10/7 3 stripes 535-565, under 370 ms. Use about 600, or 550-565 with margin. 10/1 evening had 610 with no backup at all (index job plus billing). Normal RKF-SQL02 load: weekday daytime 380-450, 21:00-23:00 230-260, 20:00 300, midnight 330, 01:00-03:00 380-400; weekend 08:00-16:00 about 240. Panel test signals make 01:00-04:00 the busiest signal hours, so 'run it at 2 a.m.' is wrong. BEL-SQL03: 4 stripes at night (407-442) is fine, 8 stripes or daytime running (590-620) puts it 22-33 min behind; avoid 04:00-06:00 (report ETL). RKF-SQL01 as primary shows no useful spare room.
   - The work **agrees**
2. SIGNALCORE RESTORE. 1,480/702 = 2.11 h, plus 0.58 h fixed, plus log/165. 190 GB gives 3.84 h. 275 GB (Tue or Thu with index work) gives 4.35 h. 380 GB (one full missed) gives 4.99 h. Full taken at Belvidere and copied (518 GB, 7.2 h) leaves about 31 h of log, about 4.3 h. The June drill passed at 3 h 40 min only because it used a full from the evening before; a real weekly full would take about 10-11 h. Other databases meet their limits with weekly fulls: VoiceLog 5.0 h, SignalHistory 8.0 h, DocVault 2.7 h, AccountMaster 2.0 h, ReceiverGateway 3.2 h.
   - The work **agrees**
3. REFERENCE SCHEDULE (one good answer, not the only one). RKF-SQL02 daily 21:00, 3 stripes: SignalCore to 22:20, AccountMaster 22:40, ReceiverGateway 22:43, DealerPortal 22:59, BillingGP 23:11, Workforce 23:14; peak 565. Index set A Saturday 08:00-10:00 and set B Sunday 08:00-10:00, each followed by an extra SignalCore full 10:15-11:35. Saturday from 11:36 VoiceLog then DocVault, done 14:46. Sunday from 11:36 SignalHistory, done 15:09. DealerReports weekly in any free slot. BEL-SQL03 from 21:00, 4 stripes, to the Belvidere repository: the same six daily databases, done about 23:36, then DocVault and DealerReports Friday, VoiceLog Saturday (done 02:05), SignalHistory Sunday starting 20:45 (done 03:32). Billing on the 1st from 23:30. Logs at Rockford: class S every 5 min, class B every 15, class C every 60 or less. Plans that take business-database fulls only at Belvidere and copy them back (about 162 GB a day, 2.3 h) are fine if logs do not wait behind them. Log backups of AG\_BIZ on either RKF-SQL01 or RKF-SQL02 are fine.
   - The work **differs, and the work is right**: Starts 20:00 at 2 stripes, smaller databases weekly or four-weekly; still fits load, restore and space limits.
4. LINK. 160 Mbps is 20 MB/s, 72 GB/h. VoiceLog 2,231 GB 31 h; SignalHistory 1,170 GB 16.3 h; DocVault 978 GB 13.6 h; SignalCore 518 GB 7.2 h. Logs about 430 GB a day raw, 172 GB compressed, 2.4 h a day.
   - The work **agrees**
5. STORAGE. Compressed TB: SignalCore .518, AccountMaster .102, ReceiverGateway .018, VoiceLog 2.231, SignalHistory 1.170, DealerPortal .091, BillingGP .059, Workforce .012, DocVault .978, DealerReports .155. Thinned plan: dailies for 14 days, then weeklies, plus extra weekend SignalCore fulls; six weekly fulls for class C (the oldest must be older than 35 days); logs about 7.2 TB. Total about 50 TB, 78-80% of 64 TB. All dailies for 35 days: about 63 TB, 98%.
   - The work **differs, and the work is right**: Same file sizes, different retention plan: settles near 47 TB, peaks 53.7 TB, under the 54.4 TB ceiling.
6. IMAGE JOBS. In the history, rows with user svc\_image and device NUL are log backups; rows with is\_snapshot = 1 and is\_copy\_only = 0 are image fulls. Without the NUL rows each database's log chain has 21 breaks (first\_lsn does not match the previous last\_lsn). All 170 differentials whose base falls inside the export point to an image full; the remaining 10, from 9/21, have a base before the export starts. After the Sunday 01:00 full, SQL backups can be rolled forward only to about 03:40 that morning. On 9/24 the freeze on RKF-SQL01 outlasted the cluster lease and forced the failover at 03:41; class S log backups then stopped until 06:15 because the jobs exist only on RKF-SQL01. Setting the image job to copy-only with no truncation repairs the chain but not the freeze. The August change answered an audit request (AR-2026-17), so Judith Lawson should be told it is being reversed.
   - The work **differs, and the work is wrong**: Cause and fix match, but memo says up to a day lost; SQL backups stop at Sunday 03:40.
7. HECTOR'S IDEA fails because: no differentials on a secondary; the preference setting is per group; SECONDARY\_ONLY stops log backups when no secondary is up and the logs then fill; logs from Belvidere are up to about 13 min old; the link is too slow; and 02:00 is not quiet. The full backups at Belvidere themselves are useful as the second-site copy. He also cites RKF-SQL02 as a coin flip, which the index job explains.
   - The work **agrees**
8. CODE. No particular style is required. A static read is enough; it cannot be run without three servers. COPY\_ONLY on a log backup is an error in design: it does not free the log, and it is not supported on a secondary.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The freezes have a different cause from the slow spells. ERRORLOG, floor log and image\_backup\_jobs.json together show the image jobs pause SQL Server at 03:40 and 04:15. A professional changes both image jobs as well as moving the SQL backups.
- The same image jobs throw away a log backup every night (msdb export, device NUL; JSON, sqlLogHandling truncate). Any plan of fulls plus logs stays unrestorable until that stops. A professional raises it at once.
- RKF-SQL02 looks unreliable in the trials. Matching trial times to the Scheduled jobs sheet and performance file shows index maintenance was running. The same method exposes the billing run on the 1st, which no trial touched.
- Index maintenance also writes about 85 GB of log each time, which pushes the SignalCore restore past 4 h. Fixing the load clash alone is not enough; a full has to follow it.
- The quiet-looking hours are the busiest, and daytime is busy on RKF-SQL02. The usable gap is about 20:00-01:00 on weekdays and daytime at weekends.
- Belvidere looks like free capacity, but the 20 MB/s link, the oldest-first copy queue and its 9-13 minute night lag rule it out as the only source. It works best as an independent second-site full.
- Daily fulls kept for 35 days do not fit the Rockford repository. Retention, storage and restore limits have to be solved together by thinning old dailies and keeping all logs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | SignalCore gets a daily full on the Rockford secondary in a slot the array can carry | Workbook shows a SignalCore full every day on RKF-SQL02 (about 1,480 GB), on weekdays inside roughly 20:00-01:00 and never 01:00-05:00 or weekday daytime. Load is tested against a working limit for RKF-SQL02 read from the performance file, about 600 MB/s (accept 550-610), not the 1,100 nameplate. Sound examples: 2 stripes from 21:00, about 1.9 h, total about 455-475; 3 stripes 21:00-24:00, about 1.35 h, total about 535-565. |
| c2 | 8 | Explains why the 9/22 trial failed and 9/23 passed, and fixes the clash | States that index maintenance (SC-INDEX-MAINT, Tue and Thu 21:00) was adding about 200 MB/s to RKF-SQL02, taking it to about 650 on 9/22 against about 455 on 9/23. Then moves the index job or the full so they never overlap, with the new time given. Weekend daytime is the natural new home for the index job. A one-stripe full beside the index job is acceptable if the total (about 550) is shown. |
| c3 | 7 | Handles the monthly billing run that collides with the evening full | Spots that BILL-MONTHLY (1st of month, 20:00, about 5 h) adds about 170 MB/s to RKF-SQL02, so a normal 2- or 3-stripe full goes over about 600 that night. Gives a worked fix: ask Cheyenne Cooper to start billing about 23:30 (ends about 04:30, before the 07:00 deadline); or a one-stripe full from 20:00; or use BEL-SQL03 that night and state the restore-time effect. |
| c4 | 10 | Identifies the server image jobs as the separate cause of the freezes and stops them | Says the 03:40 and 04:15 freezes, and the 9/24 surprise failover, come from the image jobs on RKF-SQL01 and RKF-SQL02 (changed 2026-08-19), not from SQL backups, so moving SQL backups alone will not cure them. Changes both jobs to leave the SQL data and log disks out and stop pausing SQL Server, as the BEL-SQL03 job already does, keeping at least a weekly image. Covers the RKF-SQL02 job too: pausing a synchronous secondary also stalls the primary. |
| c5 | 10 | Finds that image jobs break the SQL restore chain every night, and treats it as urgent | Shows from the backup history that the image account takes a log backup to NUL (thrown away) for every availability group database each night, leaving a gap: 21 gaps per database in 21 days. Says point-in-time restore from SQL backups fails past about 03:40 (04:15 for the business databases) until the next full, and that today's real loss could reach nearly a week. Says it must be fixed now, before the November switch, and followed by new fulls. Noting that the nightly differentials are based on the image, not the Sunday full, is further proof. |
| c6 | 7 | Uses only the backup types that SQL Server 2022 allows on a secondary | Schedule and code use COPY\_ONLY for full backups on a secondary, ordinary log backups (no COPY\_ONLY), and no differentials on any secondary. The work says that differentials cannot run on a secondary and that copy-only fulls cannot serve as their base, so Hector's weekly full plus nightly differential at Belvidere will not work. |
| c7 | 8 | Calculates SignalCore worst-case restore time against the 4-hour limit from measured rates | Uses drill rates (about 700 GB/h for data, 165 GB/h for log, 35 min fixed) and log volume from the backup history (about 190 GB on a weekday). Gets about 3.8-3.9 h with a daily full, and about 5 h if fulls are two days apart. Also shows that 85 GB of index-maintenance log pushes it over, about 4.2-4.4 h, and solves that with an extra full straight after index maintenance, smaller pieces spread out, or an exception put to Debra. |
| c8 | 8 | Meets the two-site rules despite the slow link between the sites | Shows the 20 MB/s link cannot carry everything: VoiceLog alone is about 2,230 GB compressed and takes about 31 h, over the 24-hour rule. Also sees that the oldest-first copy queue holds log files behind big fulls, breaking the 30-minute rule. Fixes both, best by taking separate copy-only fulls at each site so only logs cross; also acceptable is splitting VoiceLog plus giving logs priority or writing them to both sites. |
| c9 | 6 | Shows backup storage stays under 85 percent with a workable retention plan | Gives a size total per site against the limits, 54.4 TB at Rockford and 61.2 TB at Belvidere. Sees that keeping every daily full for 35 days needs about 62-63 TB at Rockford and does not fit, so thins daily fulls after 14 days to one a week while keeping all logs. Result is about 48-53 TB. Older restores still meet the 24 h limit (SignalCore about 11-12 h). |
| c10 | 9 | Job code picks the server per database, re-checks at run time and never leaves logs unprotected | Code can be followed and has all of: a table or similar giving server order per database, since SQL Server's built-in preference is set per group and cannot split databases in one group; a live check of role and health before running; log backups that fall back to any healthy server including the primary; large fulls that do not fall back silently to the signal primary; jobs on all three servers; errors raised and logged. |
| c11 | 5 | Takes class S and B log backups at Rockford, often enough | Class S logs every 5 minutes or less and class B every 15 or less, taken on a Rockford server in normal running. Explains that BEL-SQL03 runs about 9-13 minutes behind from 01:00 to 04:00, so logs taken there miss the 5-minute limit, and class B limits too at 5-minute intervals or more on the worst nights. |
| c12 | 6 | Sets out what runs where when roles swap or a server is out, with the cost | Covers at least: roles swapped (SignalCore full moves to RKF-SQL01, now the Rockford secondary); RKF-SQL02 out (full moves to BEL-SQL03, about 7 h to copy back, so the 4 h restore limit is missed, about 4.3 h or more); BEL-SQL03 out (Belvidere fulls pause or files are copied later, second-site rule at risk). The missed limit is told to Debra as a temporary exception. |
| c13 | 4 | Covers databases that no availability group protects, on every server | Schedule and code back up master and msdb daily on all three servers, SSISDB on RKF-SQL02 and MapCache on RKF-SQL01. Today SSISDB is not backed up at all and system databases only on RKF-SQL01. |
| c14 | 4 | Memo to Debra is plain, short and puts clear decisions to her | Two to three pages with no unexplained database terms. Says what the floor will stop seeing (about 4 h of manual mode a week, the 1 a.m. slow spells, the freezes), what could still go wrong, and lists each decision with a recommendation and owner. |

Fatal mistakes:

- The plan still needs manual mode, or any other planned shutdown of the operator boards, to take backups.
- Recovery depends on differential backups taken on a secondary server, which SQL Server 2022 refuses to run.
- The job code takes no log backups at all when the secondary servers are unavailable, so logs fill and the signal database stops.
- The plan depends on buying hardware, storage or software, which the request rules out.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
