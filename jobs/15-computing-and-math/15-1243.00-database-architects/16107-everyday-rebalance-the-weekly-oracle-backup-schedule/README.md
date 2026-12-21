# Rebalance the weekly Oracle backup schedule

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16107

> **O\*NET task:** Develop load-balancing processes to eliminate down time for backup processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a weekly backup schedule for 22 databases, with the scripts to run it, so that no application is stopped or slowed while backups run. |
|:---|:---|
| Employer (invented) | Caprock Foodservice Company, Dallas, TX |
| To hand over | Excel schedule workbook and a zip of shell, RMAN and crontab files |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **30 minutes**, so 98.2% of a person's time is saved (three judges: 25 minutes, 30 minutes, 40 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Noah Kealoha, Director, Database Engineering  
> **To:** Layla Howard, Senior Database Architect  
> **Date:** Friday, December 11, 2026, 8:42 AM  
> **Subject:** FW: Application outages for database backups
>
> Ms. Howard,
>
> Please see Ms. Hanson's message below. I have agreed to her request.
>
> Please prepare the new weekly backup schedule for all 22 Oracle production databases. It should spread the work over the Allen standbys, the four media servers and the seven nights, so that no application is stopped or held for a backup. The new schedule must comply with revision 6.0 of DBA-STD-014. It will start on the night of Saturday, January 23, 2027.
>
> I would be grateful for two items by noon on Wednesday, December 16, for the Change Advisory Board on Thursday:
>
> 1. The schedule workbook (.xlsx), as described in section 6 of the standard.
> 2. One .zip file with the shell driver, its configuration file, the RMAN command files and the crontab for each of the two control hosts.
>
> The database inventory, RMAN job history, protected windows, throughput test, current scripts and the standard are attached.
>
> Respectfully,  
> Noah Kealoha  
> nkealoha@caprockfoodservice.com
>
> ---
>
> **From:** Denise Hanson, Vice President, Distribution Center Operations  
> **To:** Noah Kealoha  
> **Cc:** Adam Rose  
> **Date:** Thursday, December 10, 2026, 4:15 PM  
> **Subject:** Application outages for database backups
>
> Mr. Kealoha,
>
> Every Sunday from midnight to 6:00 AM, order management, warehouse management and the customer portal are held while backups run. The time clocks, the fleet shop system and broker commissions are closed every night for the same reason. Mr. Rose counts 35.5 hours of application outage a week.
>
> Our distribution centers now receive and pick on Sundays, and I can no longer plan around these holds. I request that they end by the close of January.
>
> Sincerely,  
> Denise Hanson  
> dhanson@caprockfoodservice.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBA-STD-014\_Oracle\_Backup\_and\_Recovery\_r6.docx](inputs/DBA-STD-014_Oracle_Backup_and_Recovery_r6.docx) · Word document, 40 KB
- [SBS-2026-118\_backup\_throughput\_test.pdf](inputs/SBS-2026-118_backup_throughput_test.pdf) · PDF, 5 KB
- [current\_crontabs\_and\_scripts.txt](inputs/current_crontabs_and_scripts.txt) · text, 10 KB
- [ora\_database\_inventory\_2026-12.xlsx](inputs/ora_database_inventory_2026-12.xlsx) · Excel workbook, 11 KB
- [protected\_windows\_2026-12.xlsx](inputs/protected_windows_2026-12.xlsx) · Excel workbook, 8 KB
- [rman\_job\_history\_2026-11-08\_to\_2026-12-05.csv](inputs/rman_job_history_2026-11-08_to_2026-12-05.csv) · CSV table, 70 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Oracle\_Backup\_Schedule\_2027-01-23.xlsx](output/Oracle_Backup_Schedule_2027-01-23.xlsx) · Excel workbook, 85 KB
- [oracle\_backup\_scripts\_2027-01-23.zip](output/oracle_backup_scripts_2027-01-23.zip) · ZIP archive, 12 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The schedule workbook and the script package are ready for Thursday's Change Advisory Board. The new schedule ends all 35.5 hours of weekly backup outage. The last Sunday hold is January 17, and the last closed backups are on the morning of Friday, January 22.
>
> **The schedule**
> - It meets every limit in section 4 of revision 6.0.
> - 14 databases are backed up at their Allen standbys. The 8 without a standby are backed up at Dallas while open and in use.
> - The heaviest night is Saturday, with 19.0% of the week's volume against the 20% limit. The busiest media server peaks at 450 MB/s against its 480 limit.
> - No datafile job crosses a protected window, and each has at least 30 minutes to spare.
>
> **Testing**  
> I ran the driver only against stand-ins for RMAN, SQL*Plus and the media servers, never against an Oracle database. The workbook includes a live test on EDIPRD for January 14.
>
> **Approvals needed on Thursday**
> 1. **Log mode change on January 17.** BRKPRD and FLTPRD need a restart to enter ARCHIVELOG mode. The next patch window is April 18, so missing this one keeps their nightly outages until then.
> 2. **Level 0 backups before the official start.** The new jobs would take a first level 0 of 19 databases on the nights of January 17 to 22. Without these, most first level 1 jobs would read the whole database and overrun. If you do not agree, one date in the configuration file turns them off.
> 3. **Archived log deletion at the 14 Dallas primaries.** Today's backup job also deletes those logs. Once backups move to Allen, nothing would, and the disks would fill. I added a deletion job that removes only logs already backed up and applied.
>
> **Other points**
> - Block change tracking is off on all 14 standbys and on 6 Dallas databases. The workbook dates this change January 12 to 14.
> - On January 17, the old Sunday level 0 jobs overlap the 04:00 to 10:00 patch window. The workbook gives a way around it.
> - A missed EDWPRD level 0 has no permitted slot the next night, because of the warehouse load. Make-ups for OMSPRD, ERPFIN and some others would exceed the 20% limit. The workbook lists each case for the on-call DBA.
>
> **To confirm before installation**
> - The Oracle client path on the two control hosts; the one in the configuration file is my assumption.
> - That the wallets on both hosts hold all the needed connections.
>
> Files are in output/:
> - Oracle_Backup_Schedule_2027-01-23.xlsx
> - oracle_backup_scripts_2027-01-23.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 5 | 1 |
| Without it | 75 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **64 minutes**. The weekly timetable, load checks and scripts are sound and end the outages. But one trial step could fill a key database's disk, and some failure instructions and summary statements going to the approval board are wrong or missing.
  - Rewrite the January 14 trial steps so the supplier gateway's standby database gets its old log-deletion rule back afterwards, or its disk could fill before January 23. (12 minutes)
  - Tell on-call staff to switch off a database's nightly incremental backup when rerunning its missed full backup, and name the five databases where the two would collide. (15 minutes)
  - Add the required 35-day and 21-day recovery periods to the change list as a setting to check or set, and correct the summary line marking that section as met. (15 minutes)
  - Correct the summary's statement on missed full backups: finance and warehouse management also have no free slot, and four others would exceed the nightly volume limit. (8 minutes)
  - State that a backup-server failure on the data warehouse or finance night also skips the recovery catalog's backup, and tell on-call staff to run it by hand afterwards. (10 minutes)
  - Correct the last outage date for time clocks, fleet shops and broker commissions to the morning of Friday, January 22, instead of Sunday, January 17. (4 minutes)
- **75 minutes** (counts). The weekly timetable and scripts are sound and end the outages. But the trial could fill a live standby's disk, the required recovery period is never addressed, and some failure instructions and summary statements are missing or wrong.
  - Add a step to the January 14 trial that restores the supplier gateway standby's old log-deletion rule afterwards, so logs do not pile up there until January 23. (10 minutes)
  - State how the required 35-day and 21-day recovery periods are kept, add the setting or a check with the storage team, and correct the summary line marked as met. (25 minutes)
  - Tell on-call staff to switch off a database's nightly incremental backup when rerunning its missed full backup, and how to do so, in the fallback sheet and instructions. (15 minutes)
  - Say what happens to the nightly recovery catalog backup when a failed backup server makes the warehouse or finance job overrun, and instruct staff to run it afterwards. (15 minutes)
  - Correct the summary to say finance and warehouse management also have no ready rerun slot, and that four other databases would exceed the nightly volume limit. (5 minutes)
  - Correct the last outage date: time clocks, fleet shops and broker commissions still close nightly until the morning of Friday, January 22. (5 minutes)
- **75 minutes**. The timetable, load limits and scripts are sound and end the outages. But a few change-over and emergency instructions are missing or wrong, and following them could fill a standby's disk or leave a backup missing.
  - Add a step to the January 14 trial that puts the supplier gateway standby's log-deletion rule back afterwards, so logs do not pile up until January 23. (10 minutes)
  - Tell on-call staff to switch off a database's nightly incremental job when rerunning its missed full backup, and how to switch it back on. (15 minutes)
  - Add a step to set or confirm the 35-day and 21-day backup retention periods, and show that requirement separately in the summary's compliance table. (20 minutes)
  - State that a server failure on the warehouse or finance full-backup night skips the catalog backup, and instruct on-call staff to run it by hand afterwards. (10 minutes)
  - Correct the summary on missed full backups: finance and warehouse management also have no ready slot, and four others would exceed the nightly volume limit. (10 minutes)
  - Correct the change-over list: three systems still close nightly until January 22, and the catalog's 06:15 backup on January 17 must move out of the maintenance window. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The January 14 trial has staff change the log-deletion rule on the supplier gateway's standby database, which the workbook says must wait until January 23. With no undo step, about nine days of logs (over 900 GB) could pile up there. *(reasoning or advice)*
2. If a backup server fails on the data warehouse or finance full-backup night, that job overruns and the recovery catalog gets no backup. The standard requires one every night. The workbook says only that the overrun is allowed. *(missing)*
3. The workbook assumes a database's nightly incremental backup is skipped when a missed full backup is rerun. The timetable still starts it, and nobody is told to disable it. For five databases the two jobs collide, causing failures and false alarms. *(reasoning or advice)*
4. The standard requires backups to be recoverable for 35 days, or 21 for the lowest tier. The work never sets, checks or mentions this, yet its summary marks that section of the standard as met. *(missing)*
5. The summary says only the data warehouse's missed full backup cannot be rerun the next night within the rules. The workbook's own fallback sheet shows no slot for finance or warehouse management either, and four others would break the nightly volume limit. *(fact or figure)*

Slips that would do no harm:

1. The change list gives Sunday, January 17 as the last outage for all six applications. Time clocks, fleet shops and broker commissions are still shut down nightly until the morning of Friday, January 22. *(fact or figure)*
2. The plan moves old backup jobs clear of the January 17 maintenance window but overlooks the recovery catalog's 06:15 backup, which also falls inside it. That job should be moved or flagged too. *(missing)*

The verdict: The weekly schedule is sound: it ends the outages, stays inside every load limit and protected window, and matches the scripts. The weak parts are around it: a risky trial step, incomplete instructions for failed backups, and no mention of how long backups are kept.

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
| What it does best | All 154 weekly jobs fit every load limit and protected window, with working scripts and a dated change-over plan that foresees problems most would miss. | All 154 weekly jobs fit the load, channel and protected-window limits, with live checks, and the crontabs and configuration match the workbook. | All 154 weekly jobs fit every load limit and blackout window, with working scripts and a dated change-over that ends the application outages. |
| What holds it back | Exception handling is thin: the January 14 trial could fill a standby's log area, and rerun full backups can collide with nightly ones. | Failure and trial steps have holes: an early log-rule change with no undo, make-up nights that collide, and recovery windows never mentioned. | Failure and trial procedures have holes: reruns collide with nightly jobs, the early trial can pile up logs, and the recovery window is never addressed. |
| Why this grade | The normal weekly schedule works, ends the outages and matches the scripts. It also catches traps such as log clean-up at Dallas. The faults lie in the trial, reruns and an unmentioned retention rule, all fixable before January. | The schedule ends the outages, meets the load limits and comes with careful scripts and a dated changeover plan. Its gaps affect the trial and failure nights, and short edits would fix them. Most professionals would miss more. | The core schedule and scripts are sound and catch traps many specialists would miss. The confirmed mistakes affect a trial step, rare failure nights and one unmentioned rule, all fixable with short notes before launch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The schedule meets the standard's load limits, ends the outages, and the scripts match it. But one choice put to the board is misdescribed and could leave databases without a backup, and one test step could fill a disk.
  - Correct the board's opt-out for early full backups: it means changing 19 lines, and six Dallas databases' old jobs must then stay until January 23. (15 minutes)
  - Add a step after the January 14 live test that restores the old log-deletion rule on the EDIPRD standby, so logs do not pile up for nine days. (10 minutes)
- **30 minutes** (counts). The schedule meets the load limits and ends the outages, and the scripts are sound. But two change-over instructions, followed as written, could fill a key standby's disk or leave six databases without a backup one night.
  - Add a step after the January 14 EDIPRD trial that puts the standby's log-keeping rule back until January 23, so nine days of logs cannot fill its disk. (10 minutes)
  - Correct the opt-out for early full backups: it is 19 settings, not one, and the old jobs for six Dallas databases must then stay through Friday night, January 22. (20 minutes)
- **40 minutes**. The weekly schedule and scripts are sound and meet the load limits. But a choice offered to Thursday's board is misdescribed, the live test could fill a standby's disk, and one fault would stop backups silently.
  - Correct the opt-out instructions for the early full backups: 19 lines must change, and six Dallas databases must keep their old jobs one more night. (15 minutes)
  - Add a step after the January 14 live test to restore the EDIPRD standby's old log-keeping rule until January 23, so its disk does not fill. (10 minutes)
  - Make a missing or unreadable settings file send an email to the on-call team, so backups cannot stop on a whole site unnoticed. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says one date turns off the early full backups. It sits on 19 separate lines, and opting out leaves six Dallas databases with no backup on Friday, January 22, because their old jobs are removed that evening. Nothing warns of this. *(reasoning or advice)*
2. The January 14 live test sets a log-keeping rule on the EDIPRD standby that the workbook says must wait until January 23. No step undoes it, so about nine days of logs (roughly 940 GB) could pile up there. *(reasoning or advice)*
3. If a media server fails on the EDWPRD or ERPFIN full backup night, the job runs past 07:00 and the recovery catalog gets no backup. The workbook says only that the standard allows the overrun; it should warn the on-call DBA. *(missing)*
4. The standard says the driver must confirm no other datafile backup of the same database is running. For 14 databases it checks only the Allen copy, so it misses jobs at Dallas, such as HCMPRD's old job on January 17. *(does not work)*
5. The README says every failure is emailed to the on-call team. If the configuration file is missing or unreadable, the driver stops with no email and no log, so every backup on that control host would fail silently. *(does not work)*

Slips that would do no harm:

1. The plan for the January 17 patch window moves the old Sunday jobs on two Dallas servers but overlooks the recovery catalog backup at 06:15 on dalora22, which also falls inside the window. *(missing)*

The verdict: The weekly schedule is sound: it meets every load limit and protected window and ends all 35.5 hours of outage. The weak spots are in the change-over and failure handling, where a few gaps could leave databases or the catalog without a backup unnoticed.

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
| What it does best | All 154 weekly backup jobs fit every load limit and protected window, and live formulas and a working driver back this up. | A complete weekly schedule that meets every load limit and protected window, with live checks, dated changeover steps and scripts that match it. | It fits all 154 weekly jobs inside every load limit and protected window, and proves it with live calculations in the workbook. |
| What holds it back | The change-over has traps: opting out of early full backups leaves six databases unprotected one night, and the message calls it one date. | Changeover and failure handling have gaps: opting out of early full backups leaves six databases unprotected one night, and a missing configuration file fails silently. | The changeover has traps: opting out of early full backups leaves six Dallas databases unprotected one night, and nothing warns of it. |
| Why this grade | The schedule ends every outage, meets the written standard and comes with usable scripts and a dated change-over plan. The confirmed faults sit in opt-out, test and failure cases, and can be fixed before January. | The schedule ends every outage and follows the company standard, and the scripts match it. It foresees problems many would miss, such as disks filling with logs. The flaws are in side cases and can be fixed before January. | The schedule meets every limit and ends the outages, with working scripts and a dated changeover plan. The flaws sit in side cases and the transition, and can be fixed before January. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Level 1 means rebuilt from the RMAN history (completed and completed with warnings, 24 jobs each): all match the Planning figures sheet
- All 154 datafile jobs recalculated for volume, rate and duration: no differences
- Protected windows rebuilt from the source file: no job crosses one, and the smallest gap is 30 minutes, as claimed
- Peak host channels 10/8/4/4, streams 6, rates 360 MB/s Dallas and 450 MB/s Allen, night share 19.0%, media server split: all within section 4 and as stated
- All 79 crontab lines and 79 configuration lines compared with the workbook: nights, starts, channels and media servers agree
- Archived log starts on each media server: at least 5 minutes apart, with the right interval for each tier
- Level 0 fallback sheet recalculated (alternate end times, make-up slots, night shares): figures correct
- Driver run with stand-ins: all 79 jobs ran, and codes 10, 20 and 30, the alternate at half channels, the lag check, the role check and the tags behaved as the standard asks
- Driver run for RMANCAT FULL with a datafile job still active past the latest start: exit 20, 'catalog not backed up'
- Change-over dates and steps checked against the patch window, the old crontabs and the README: one conflict found, on the EDIPRD live test

Inspector 2:

- Recomputed level 1 volumes from the job history (completed plus completed with warnings, 3 failed jobs excluded): all match the workbook
- Rebuilt all 154 datafile jobs from the two crontabs and the configuration file: night, start, channels, media server, duration and end all match the workbook
- Recomputed nightly shares (highest 19.0%, Saturday), site shares, media server peaks (450 and 360 MB/s), streams and host channels: all within section 4 and as stated
- Checked every job against every protected window: none crossed, and at least 30 minutes free before the next window
- Archived log starts are at least 5 minutes apart on each media server: correct
- Recomputed all 21 fallback rows (alternate end times, make-up slots, shares): correct
- Ran the driver with stand-ins for L0, L1, ARCH, FULL and PURGE, with the media server down, both down and an RMAN error: codes 0, 10 and 30, half channels rounded up, and tags as specified
- Ran the driver with an unreadable configuration file: exit 20, no mail and no log
- Ran RMANCAT FULL with the EDWPRD job still running at the cut-off: exit 20, catalog not backed up
- Ran a standby L0 while the stand-in primary reported a running datafile job: the driver never asked the primary and went ahead
- Walked through the January 11 to 23 change-over by date against the old crontabs, the patch window and the first-night settings

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Planned weekly datafile volume is about 46,830 GB: level 0 of 36,485 GB for all 22 databases (used GB, RMANCAT counted once), level 1 of about 1,664 GB a night for 21 databases times 6, and six further RMANCAT fulls of 60 GB. The even nightly share is about 6,690 GB and the 20 percent cap is about 9,366 GB. About 41,570 GB is at Allen and 5,260 GB at Dallas.
   - The work **agrees**
2. EDWPRD level 0 can run only on Saturday night. 7,600 GB at 6 channels x 75 MB/s (450; a seventh would pass the 480 MB/s ceiling) plus 15 percent is 335 minutes. On every other night the longest gap is 300 minutes (20:00 to 01:00), because the warehouse load runs 01:00 to 04:30 Monday to Saturday and the host closes at 06:30. With level 1 for the rest, that night carries about 8,906 GB (19.0 percent), leaving about 460 GB of room for other level 0 work.
   - The work **agrees**
3. Fourteen databases (7 Tier 1 on ALNRAC1, 7 Tier 2 on ALNORA11) are backed up at the Allen standbys to alnmed01/02. Eight without a standby are backed up open at the Dallas primaries to dalmed01/02.
   - The work **agrees**
4. Planned level 0 durations: OMSPRD 175, WMSPRD 150, INVPRD 95, ERPFIN 225, PURPRD 85, HCMPRD 65 minutes at 6 channels; ECMPRD 220 minutes at 4 channels. Durations at other channel counts follow from section 5. ERPFIN level 0 on a weekday night must start at or after 00:30; HCMPRD cannot start before 03:00 on Tuesday and Wednesday nights.
   - The work **agrees**
5. Media server ceilings are 480 MB/s (Allen, 80 percent of 600) and 400 MB/s (Dallas, 80 percent of 500), with 12 datafile streams each. Host channel limits are 12, 8, 4 and 4. A full schedule that meets every limit was built and checked by code, with nightly shares of 13.3 to 19.0 percent.
   - The work **agrees**
6. BRKPRD and FLTPRD are in NOARCHIVELOG mode and must be changed to ARCHIVELOG in the patch window on Sunday, January 17, 2027, 04:00 to 10:00. TMCPRD is already in ARCHIVELOG mode, so only its cold script has to be retired.
   - The work **agrees**
7. Block change tracking must be turned on at all 14 standbys and on the Dallas primaries TMCPRD, QALPRD, BRKPRD, MDMPRD, FLTPRD and OEMREP. ECMPRD already has it. RMANCAT takes nightly fulls and does not need it. This is an online change.
   - The work **agrees**
8. Archived log jobs: 7 every 30 minutes and 7 hourly at Allen, 8 every 4 hours at Dallas. With starts 5 minutes apart a media server has 6 starting points in each half hour, so the Tier 1 jobs cannot all use one Allen server. The outage total falls from 35.5 hours a week to zero.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16107-rebalance-the-weekly-oracle-backup-schedule/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16107-build-a-no-downtime-database-backup-schedule/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
