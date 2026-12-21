# Rebalance the weekly Oracle backup schedule

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16107 of [Database Architects](../../../jobs/15-computing-and-math/15-1243.00-database-architects/README.md)

> **O\*NET task:** Develop load-balancing processes to eliminate down time for backup processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1243.00-database-architects/16107-everyday-rebalance-the-weekly-oracle-backup-schedule/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Build a weekly backup schedule for 22 databases, with the scripts to run it, so that no application is stopped or slowed while backups run. |
|:---|:---|
| Employer (invented) | Caprock Foodservice Company, Dallas, TX |
| To hand over | Excel schedule workbook and a zip of shell, RMAN and crontab files |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [Oracle\_Backup\_Scripts\_2027-01-23.zip](output/Oracle_Backup_Scripts_2027-01-23.zip) · ZIP archive, 10 KB
- [Oracle\_Weekly\_Backup\_Schedule\_2027-01-23.xlsx](output/Oracle_Weekly_Backup_Schedule_2027-01-23.xlsx) · Excel workbook, 80 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Mr. Kealoha,
>
> The backup schedule workbook and the script package are ready for Thursday's Change Advisory Board. From January 23, no application is stopped or held for a backup, so the 35.5 hours a week end.
>
> The schedule meets every schedule limit in revision 6.0. I also checked the finished crontabs and configuration file minute by minute against the host, media server and protected-window limits. The driver has been tested only against stand-ins for RMAN, SQL*Plus and the media server check, not on a live database or media server.
>
> - **Fullest night:** Saturday carries 19.0% of the week's volume, against the 20% limit.
> - **Late starts:** Any one datafile job can start up to 30 minutes late, the driver's retry time, without breaking a limit.
>
> **Decisions for you and the Board**
>
> 1. **Will the Board approve the January 17 patch-window work?** BRKPRD (broker commissions) and FLTPRD (fleet shops) must change to ARCHIVELOG mode, which needs a restart. If they miss that window, the next is April 18. Until then they keep their nightly shutdowns, 12.25 hours a week.
> 2. **May each new level 0 run once between January 16 and 22, beside the old schedule?** I recommend it. Without it, the first level 1 at a standby may read the whole database. OMSPRD (order management) would need more than four hours in an 85-minute slot.
> 3. **What should happen to the old Sunday level 0 jobs on January 17?** Thirteen of them run into the 04:00 patch window. If you hold them, the early runs in item 2 cover those databases by January 22.
> 4. **What should the on-call DBA do if the EDWPRD (data warehouse) level 0 is missed?** Only Saturday night is long enough for it, so the next-night make-up in clause 7.3 is not possible within the limits. Level 1 backups would continue until the next Saturday.
>
> **To confirm before use**
>
> - **Oracle path:** The `ORACLE_HOME` in `backup.conf` is my assumption. The inventory does not give the path on the control hosts.
> - **Media pool:** Confirm that `ORA_PROD` exists on dalmed02, alnmed01 and alnmed02. None of the three has carried a production backup.
> - **Primary parameter files:** Backups at Allen contain the standby's parameter file, so each primary's file needs a separate copy.
>
> **Addition to the driver:** After each archived log backup at Allen, it deletes from the Dallas primary the logs that are already backed up and applied. Nothing else would clear them once backups leave Dallas.
>
> The workbook also has the dated database changes, the cutover steps and a level 0 exceptions sheet for the on-call DBA.
>
> Respectfully,  
> Layla Howard
>
> Files are in /work/output:
> - Oracle_Weekly_Backup_Schedule_2027-01-23.xlsx
> - Oracle_Backup_Scripts_2027-01-23.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every planned backup was rechecked against the limits, blocked hours and scripts, and all agree. The wrong dates behind seven make-up times never show; the visible weekday and time are right. Live setup checks are already listed as rollout steps.
- **Nothing** (counts). The schedule avoids every blocked period and stays within the load limits I rechecked, and the scripts match it. The wrong dates are hidden; staff see the correct weekday and time. Remaining site checks are listed as rollout steps.
- **Nothing**. Every backup fits the limits and protected hours, the scripts match the schedule, and application outages drop to zero. The wrong hidden dates never show and change nothing; site details to confirm are already listed as cutover steps.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the L0 exceptions sheet, make-up times for the seven Friday full backups hold dates six days before the job they replace (January 23 or 24, not 30 or 31). The sheet shows only weekday and time, which are right. *(fact or figure)*

The verdict: The schedule ends all 35.5 weekly outage hours and stays within every load limit and protected window; the scripts match the workbook. The only fault found is a hidden wrong date behind seven make-up times, which still display correctly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | A schedule that meets every clause of the standard with live checks, plus a matching driver and a realistic cutover plan around the January 17 patch window. | The schedule meets every limit in the standard, shows the proof, and adds a careful cutover plan with first full backups before go-live. | The schedule meets every limit in the standard, with live formulas proving it, and the scripts and crontabs match it. |
| What holds it back | The scripts were tested only against stand-ins, with paths still to confirm, and a few hidden make-up dates are a week early. | The scripts were only tested against stand-ins, and some date values hidden behind the make-up times are a week early. | The driver was tested only against stand-ins, and seven hidden make-up dates on the exceptions sheet are a week early. |
| Why this grade | It ends all 35.5 weekly outage hours and obeys every load and timing limit. It also plans for risks most would miss, such as first-run tracking, log build-up and make-up slots. The only slip is hidden and harmless. | It ends all 35.5 hours of weekly outage, obeys every rule, and supplies matching scripts. It also foresees traps most would miss, such as slow first backups and logs piling up. The only slip is harmless. | It ends all 35.5 hours of weekly outage, follows every rule, and supplies working-looking scripts. It also plans the changeover and missed backups, which most professionals would leave out. The only slip found is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt volumes, rates, durations and ends for all 154 datafile jobs from the inventory, job history (failed level 1 jobs excluded, warnings included) and throughput test: no differences
- Checked every job against protected windows built from the source file, the 20:00-07:00 night, host channel limits, 12 streams and the 80% rate cap: no breaches
- Checked the claim that any single datafile job can start up to 30 minutes late, by shifting each job in 5-minute steps: no window or limit broken
- Recomputed volume shares: busiest night 19.0%, Allen servers 53.6/46.4%, Dallas servers 48.7/51.3%; all match the workbook and meet 4.5 and 4.6
- RMANCAT starts at least 115 minutes after the last datafile job every night, matching the workbook
- Expanded both crontabs for the first week and compared them with the Datafile jobs sheet: all 154 starts match, including day numbers after midnight
- Compared backup.conf media servers, alternates and channels with the workbook: all match
- Read the archived log minutes in the crontabs: intervals fit each tier and starts are at least 5 minutes apart on each media server
- Recomputed the L0 exceptions sheet: alternate run times, window conflicts and make-up slots are correct and the make-up slots fit the limits
- Compared the database changes list with the inventory: ARCHIVELOG for BRKPRD and FLTPRD in the January 17 patch window, tracking on all 14 standbys and the 6 primaries that lack it; complete
- Read the cutover dates, weekdays and arithmetic (12.25 hours, 85-minute slot, EDWPRD 02:05 end): consistent with the inputs
- Ran the driver with stand-ins for RMAN, SQL\*Plus and bkping: every configured job exits 0; high or unknown lag, wrong role, busy database and no connection give 20; RMAN error gives 10; both media servers down gives 30
- Ran the driver with the assigned media server down: it uses the alternate with half the channels rounded up (5 to 3)
- Read the RMAN command files: tags, control file and spfile, section size and deletion policy fit the standard; no passwords in any file
- Rendered the workbook pages: no unreadable or overlapping content seen that would mislead

Inspector 2:

- Rebuilt all 154 datafile jobs from the two crontabs and backup.conf and compared them with the workbook: host, media server, alternate, channels, start, minutes and volume all match
- Recomputed level 1 means from the job history (24 jobs each, warnings included, 3 failed jobs left out), planned rates and durations: all match
- Tested every job against the protected windows and the 20:00 to 07:00 night: no clash
- Recomputed peak MB/s, streams and host channels for each night: match the Load sheet and stay within 4.1 to 4.3
- Recomputed site shares (46% to 54%) and the highest night (19.0%): match and comply with 4.5 and 4.6
- Moved each datafile job except RMANCAT later by 1 to 30 minutes: no load limit broken. At 30 minutes late, no window is entered, as the Summary claims
- Checked archived log intervals and the 5 minute spacing on each media server: comply
- Recomputed the L0 exceptions sheet: alternate run lengths, window conflicts and make-up slots are right, but seven make-up cells hold a date before the missed job
- Ran the driver with stand-ins for RMAN, sqlplus and bkping: all configured jobs ran, and exit codes 0, 10, 20 and 30, the lag limit, alternate media at half channels, busy check, role check and dry run behave as the standard asks
- Checked the database change list (log mode, block change tracking, dates) and cutover steps against the inventory and patch window: consistent
- Looked at every sheet as a rendered page: readable, no overlaps or error values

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
