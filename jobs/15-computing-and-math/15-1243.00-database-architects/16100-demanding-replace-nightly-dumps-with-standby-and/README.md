# Replace nightly dumps with standby and recovery

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16100

> **O\*NET task:** Set up database clusters, backup, or recovery processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a standby database, backups and recovery procedures for a small tow-records software company, meeting a police contract and an insurer's conditions by January 1. |
|:---|:---|
| Employer (invented) | Guadalupe Yard Systems, Inc., San Jose, CA |
| To hand over | Excel recovery plan, zip of configuration files, Word runbook and one-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **3 hours 15 minutes**, so 92.3% of a person's time is saved (three judges: 3 hours, 3 hours 15 minutes, 3 hours 15 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 40 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Bergstrom <ruth@guadalupeyard.com>  
> **To:** Ravi Vargas <ravi@guadalupeyard.com>  
> **Cc:** Stephen Nichols  
> **Date:** Monday, November 16, 2026, 7:12 AM  
> **Subject:** Replacing the nightly dumps
>
> Ravi,
>
> I signed the Compact's Exhibit C on Friday. It takes effect January 1, and so does endorsement 4 on our cyber policy. Peter's nightly dumps satisfy neither. I want a standby on db2 and proper backup and recovery in their place, decided, written down, and ready for Stephen to type in.
>
> Fixed points. We use what we own: db1, db2, vault1, the bucket. I am buying nothing before April. PostgreSQL stays on 15. The backup tool is pgBackRest. A person decides to fail over, never a script. No changes to application code.
>
> By 9:00 Wednesday I want four things:
>
> 1. **recovery_plan.xlsx**. The numbers. Every obligation in Exhibit C and the endorsement, the setting that meets it, our worst case, and the limit. Include disk on vault1 and the time each recovery takes. Live formulas, inputs on their own sheet with the file they came from.
>
> 2. **configs.zip**. Finished files for db1, db2, vault1 and the bucket: Postgres settings, pgBackRest, everything that runs on a schedule, anything else that has to be in place. Real values throughout. The only blanks I accept are passwords and keys.
>
> 3. **runbook.docx**. First, the dated steps from today to January 1, in order, each with who does it and how we know it worked. Then the recovery procedures: db1 dies; we lose Bering Drive; somebody destroys records and we find out later. Exact commands. Stephen will be reading it alone at three in the morning, so write it for that.
>
> 4. **memo.docx**. One page, to me. What you decided, what we give up for it, what we still cannot meet and by how much, and what you need from me or Justin and by what date.
>
> Jonathan Gonzales checks arithmetic and so do I. Plan for the worst case in our own records, not the average. If a requirement cannot be met, say so and give me the figure. I do not want to read "should be fine."
>
> Nothing is to be run on the live boxes before I have read it.
>
> The contract, the endorsement, Stephen's trial notes and everything he pulled off the machines are in the folder.
>
> Ruth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Compact\_Amendment3\_ExhibitC.pdf](inputs/Compact_Amendment3_ExhibitC.pdf) · PDF, 7 KB
- [Cyber\_Policy\_Endorsement\_4.docx](inputs/Cyber_Policy_Endorsement_4.docx) · Word document, 37 KB
- [RE\_backup\_rebuild\_who\_needs\_what.eml](inputs/RE_backup_rebuild_who_needs_what.eml) · email, 3 KB
- [bucket\_gys-offsite.json](inputs/bucket_gys-offsite.json) · JSON data, 4 KB
- [db1\_jobs.txt](inputs/db1_jobs.txt) · text, 3 KB
- [db1\_postgresql.conf](inputs/db1_postgresql.conf) · CONF file, 3 KB
- [db1\_wal\_hourly.csv](inputs/db1_wal_hourly.csv) · CSV table, 71 KB
- [host\_inventory\_2026-11-14.xlsx](inputs/host_inventory_2026-11-14.xlsx) · Excel workbook, 10 KB
- [relation\_sizes\_2026-11-14.csv](inputs/relation_sizes_2026-11-14.csv) · CSV table, 18 KB
- [restore\_trial\_notes.txt](inputs/restore_trial_notes.txt) · text, 3 KB
- [yard\_schema\_2026-11-14.sql](inputs/yard_schema_2026-11-14.sql) · SQL code, 120 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [configs.zip](output/configs.zip) · ZIP archive, 73 KB
- [memo.docx](output/memo.docx) · Word document, 38 KB
- [recovery\_plan.xlsx](output/recovery_plan.xlsx) · Excel workbook, 295 KB
- [runbook.docx](output/runbook.docx) · Word document, 68 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a>

runbook.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="runbook.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruth, the workbook, configs, runbook and memo are done, and nothing has been run on a live box. Please read the one-page memo first.
>
> **With what we own, we can meet every time and retention limit on January 1 for one failure at a time, if you say go in writing by noon on Wednesday, November 18.** The 35 days of history must begin by November 27, and Sunday, November 22 is the only outage before then. If we miss it, we start January 9.5 days short.
>
> | | Limit | Our worst case |
> |---|---|---|
> | db1 dies | 60 min | 52 min |
> | Bering Drive lost | 4 h | 57 min |
> | Records destroyed, found later | 4 h | 3 h 40 |
> | Most data lost, any of these | 5 min | 2 min |
> | Oldest plate read in any copy | 60 days | 57.9 days |
> | vault1 disk | 10.9 TB | 9.4 TB |
>
> Ten of the 52 minutes are my allowances, because nobody has timed those steps. The December 6 outage will.
>
> **What we cannot meet**
> - **Bering Drive lost and records destroyed together:** 8 h, over by 4 h.
> - **db1 dead and records destroyed together:** 5 h 29, over by 1 h 29.
> - **Records destroyed just before a 6-hourly backup that fails:** 4 h 22, over by 22 minutes. Damage done early on December 6 takes the same time.
> - **A second server failing before the first is repaired:** 3 h 40 plus the repair, against 1 hour.
>
> **What you would be agreeing to**
> - Plate search drops from 21 days to 14. Keeping 21 would put plate reads at 64.9 days in the backups.
> - The 12 monthly archives are destroyed on December 17.
> - The bucket gets a 40-day lock that nobody can lift, including you.
> - All three Sundays before the freeze are used: November 22, December 6 and December 13.
>
> **Blanks other than passwords and keys**
> - **Bucket address:** it is not in the folder. A script reads it from vault1's existing settings.
> - **Database access file (`pg_hba.conf`):** I give two lines to add, not a whole file. The live one holds addresses I don't have.
> - **Phone numbers:** Stephen writes them into the runbook by hand.
>
> **What has been tested**
> - I ran most of the scripts against stand-ins, not real PostgreSQL, pgBackRest, disk encryption or the bucket.
> - The disk-encryption, disk-unlock, photo-sync, photo-check and backup-expiry scripts have only had a syntax check.
> - The runbook rehearses the index rebuild on December 1. Full restores follow on December 15 from vault1 and December 16 from the bucket.
>
> **Questions for you**
> 1. Who covers November 25 to 30, while Stephen is away? Nobody who can do this work is on duty those days.
> 2. Can you show multi-factor login on the VPN and server consoles? We attested to it on October 12, but nothing in the folder proves it. If not, the insurer must be told.
> 3. Who besides Stephen may fail over without calling you? The 60 minutes leaves 8 to spare.
>
> **Questions for Scott and Lucas**
> 1. Can the application reach db2? If not, there is no failover. The runbook tests this on December 2.
> 2. Is our internal DNS served from Bering Drive? If so, Procedure B uses the address instead of the name.
> 3. What operating system does the application server run, and where are the signature files kept? The signature files are not shown in any backup I could find.
>
> Files are in output/:
> - memo.docx
> - recovery_plan.xlsx
> - runbook.docx
> - configs.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours**. The plan, dates and most figures are sound and usable. But the commands that return destroyed records fail as written, photographs go unprotected after a site loss, and the list of limits owed to the Compact is incomplete.
  - Correct the commands that put destroyed records back, in the script and the runbook's shortcut, so the database accepts them, and try them on a test database. (20 minutes)
  - Give the standby server its own photo backup for when San Jose is lost: script, key, schedule and runbook step, then correct the workbook's "Yes". (60 minutes)
  - Make the photo copy replace files caught half-uploaded, and make the checking script compare sizes with the original instead of accepting any non-empty file. (30 minutes)
  - Work out the recovery time when the backup server is down as records are destroyed, about 8 hours, and add it with instructions to the workbook, runbook and memo. (35 minutes)
  - Add the missing runbook step giving the backup account on vault1 the cloud storage key, so the twice-daily destruction of old plate reads can run. (10 minutes)
  - Correct the second-server-failure time to about 5 h 29 plus repair where db1 died first, in the workbook, memo and covering message. (15 minutes)
  - Remove the rejected option from the runbook's cloud backup check after losing San Jose, so good backups do not show an error. (5 minutes)
  - Fix the command in two scripts that should show the last log lines when a database fails to start. (5 minutes)
- **3 hours 15 minutes** (counts). The plan, schedule and most figures are sound. But the commands that return destroyed records fail, photographs go unprotected after a site loss, and the Compact would receive an incomplete, understated list of what cannot be met.
  - Correct the commands that put destroyed records back, in the script for both servers and in the runbook, then try them on a test database. Every one now stops with an error. (20 minutes)
  - Set up a photograph backup that runs from the second site once San Jose is lost, add its steps and key to the runbook, and correct the workbook's "Yes". (75 minutes)
  - Change the photo copying so a picture caught half-uploaded is fetched again, and make the checking script compare sizes rather than accept any non-empty file. (35 minutes)
  - Add the case of the backup server being down when records are destroyed (about 8 hours against 4) to the workbook, memo and runbook, with instructions for Stephen. (35 minutes)
  - Correct the second-server-failure time from 3 h 40 to about 5 h 29 plus repair in the workbook and memo, because that figure goes to the Compact. (15 minutes)
  - Add the runbook step giving the backup server's scheduled clean-up account the cloud storage key, so expired plate reads are actually destroyed there. (10 minutes)
  - Remove the rejected option from the runbook's cloud backup check after losing San Jose, so Stephen does not think good backups are broken. (5 minutes)
- **3 hours 15 minutes**. The design, dates and sums are sound and can be kept. But the commands that return destroyed records fail as written, new photographs go unbacked after losing San Jose, and the list for the Compact is incomplete.
  - Put the reserved word "user" in quotes in the row-recovery script for both servers and in the runbook's shortcut, then try each command on a scratch PostgreSQL 15 database. (25 minutes)
  - Add a photo backup that runs from the standby server to the cloud once San Jose is lost, with its passphrase, schedule, runbook step and corrected workbook line. (75 minutes)
  - Make the photo copy replace files caught half-uploaded, and make the checking script compare each file's size with the size recorded in the database. (30 minutes)
  - Add the case where the backup server is down when records are destroyed, about 8 hours against 4, to the workbook, memo and runbook, with the commands to use. (35 minutes)
  - Correct the second-server-failure time to about 5 h 29 plus repair where the main server died first, in the workbook and memo, before it goes to the Compact. (15 minutes)
  - Add the runbook step giving the backup account on vault1 the cloud storage key, so the job destroying expired plate reads can run. (5 minutes)
  - Remove the rejected "--repo=2" option from the runbook's cloud backup check after San Jose is lost, so good backups do not look broken. (3 minutes)
  - Fix the log-printing command in the two start-up scripts, on both servers, so the person on call sees the cause of a failed start. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Every supplied command for putting destroyed records back fails with a syntax error, because it uses the reserved word "user" without quotes. Stephen can build the recovery copy but cannot return a single row, so the promised 3 h 40 recovery fails as written. *(does not work)*
2. After the San Jose site is lost, nothing backs up new photographs; the only photo backup job lives on the lost server. The contract requires backups to resume within 24 hours, yet the workbook marks this "Yes" and nobody is told of the gap. *(missing)*
3. The photo copy to the standby runs every minute and never revisits a file it already has. A photo caught mid-upload stays cut off for good, and the checking script passes it because it only looks for non-empty files. *(does not work)*
4. The job that destroys expired plate reads in the cloud bucket runs under an account on vault1 that the runbook never gives the bucket key. As written it fails twice daily with alarms, leaving only the bucket's own clean-up rule. *(does not work)*
5. The list of situations that break the time limits omits the backup server being down when records are destroyed. Recovery from the cloud would take about 8 hours against 4. The contract requires disclosure, and the runbook gives no instructions for it. *(missing)*
6. The time for a second server failure is given as 3 h 40 plus repair. If db1 died first, the server to rebuild is in Rancho Cordova over a slow link, so it is about 5 h 29. The understated figure goes to the Compact. *(fact or figure)*
7. The runbook's check that cloud backups work after losing San Jose uses an option pgBackRest rejects. It always shows an error where the page promises none, so Stephen would think good backups were broken. It should omit "--repo=2". *(does not work)*
8. When the database or the recovery copy fails to start, two scripts should print the last log lines. The command is written in a form that fails with several files, so the person on call sees an error instead of the cause. *(does not work)*

Slips that would do no harm:

1. The README says the photo scripts were run against stand-ins, while the covering message says the photo-sync and photo-check scripts had only a syntax check. The two accounts of testing should match. *(wording)*

The verdict: The plan, calendar and arithmetic are thorough, cautious and mostly candid about limits. But the commands that return destroyed records fail, photographs go unprotected after a site loss, and two disclosures to the Compact are missing or understated. Fix these before relying on it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the hidden traps in the files, such as unlogged receipts, the expired operating system and plate-read age, and fits them into a dated, workable plan. | It turns contract, policy and machine records into one dated, feasible plan, catching hidden traps such as unlogged receipts, index sorting and plate-read age. | It finds the hidden traps in the records and turns them into a dated, workable plan with traceable worst-case figures. |
| What holds it back | The supplied commands for putting destroyed records back fail with a syntax error, so that recovery stalls at its last step until someone fixes them. | The commands that put destroyed records back fail with a syntax error, so the 3 h 40 recovery does not work as written. | The commands that put destroyed records back fail with a syntax error, so that recovery stalls at its last step until fixed. |
| Why this grade | The plan is thorough, candid about limits and usable, and catches problems many professionals would miss. Several scripts contain real faults, one of which blocks returning lost records, but each is a small correction before January. | The design, dates, arithmetic and candid shortfalls are stronger than most would manage in two days. Several untested scripts contain real faults, one serious, but they are small fixes and rehearsals come before January 1. | The plan, figures and one-page memo are stronger than most would deliver in two days. Several untested commands are broken, one at a critical moment, but fixes are small and a full rehearsal is scheduled before January 1. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated recovery\_plan.xlsx in LibreOffice: 0 cells differ from the stored values
- Rebuilt the worst log windows from db1\_wal\_hourly.csv: 1 h 23.0 GB, 7 h 138.9 GB, 13 h 245.0 GB, 24 h 325.9 GB. All match the workbook
- Checked database size 1,578.4 GB, plate-read size 397.5 GB and monthly archives 2,415.4 GB against the inputs: all match
- Loaded the real schema into PostgreSQL 16 and ran reindex\_collation.sh list: the filter picks the right indexes, consistent with 37 + 18 = 55 on December 6
- Ran 02\_after\_restart.sql: payment\_intake becomes LOGGED and only lpr\_match\_scratch stays unlogged
- Ran a real pgBackRest 2.50 encrypted backup, then side\_restore.sh and side\_status.sh (paths adapted): the side copy came up paused at the target time with the 50 deleted rows and the receipts present
- Ran copyback.sh look against the live and side databases: works, and reported 50 missing rows
- Ran copyback.sh missing and overwrite as delivered: both fail with a SQL syntax error and put nothing back
- Ran the runbook C2 audit-trail shortcut as written: same syntax error, 0 rows restored
- Put app."user" in quotes in copyback.sh and ran overwrite again: it then updated 38 of 38 rows, so the unquoted name is the cause
- Traced what backs up photographs after Procedure B: no job on db2 does it
- Traced bucket credentials for each account through the runbook and install.sh: vault1's postgres user never gets any
- Rendered the runbook (27 pages) and memo (1 page): the procedure page references are correct and nothing overlaps

Inspector 2:

- Loaded yard\_schema\_2026-11-14.sql into a real PostgreSQL 16 and ran copyback.sh against a live database and a side copy on port 5433: 'look' works; 'missing' and 'overwrite' both fail with a syntax error
- Ran the same copyback.sh with only the setting name quoted: missing and overwrite then put back the right rows and left later edits alone
- Ran the runbook C2 audit-trail shortcut as printed: it fails with the same syntax error
- Built pgBackRest 2.52 from its release source and parsed the db and vault1 configs: the options are accepted; '--repo=2 check' is rejected
- Ran side\_restore.sh and side\_status.sh with paths and sizes adapted, on PostgreSQL 16 and pgBackRest 2.52: the restore to a chosen moment works; the failure branch of side\_status.sh prints a tail error instead of the log
- Ran the reindex\_collation.sh list query on the schema: it finds the 37 non-partition indexes less the still-unlogged payment\_intake one, plus one per plate-read partition, so 55 on December 6 is right
- Recomputed the worst log windows from db1\_wal\_hourly.csv (1, 7, 13 and 24 hours, 43 days, Sunday 00-13): all match the workbook
- Recomputed by hand the 52, 57, 220, 480, 329 and 262 minute totals, the C.9 credits, 57.9 days, 9.5 days short, and the 417-day archive age: all agree
- Checked dates, the 72-hour notice, the outage Sundays, the freeze and Stephen's absence against Exhibit C and the emails: consistent
- Ran 02\_after\_restart.sql and lpr\_partition\_maint.sh on the loaded schema: both work
- Read photo\_sync.sh and photo\_verify.sh against Scott's description of uploads; the rsync behaviour was not run, because rsync could not be installed here
- Viewed the memo page, runbook pages 7 to 12 and the first six workbook page images: readable, and the memo fits one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATABASE SIZE. 1,571 GB at the trial, 1,578 GB on 14 Nov. Going from 21 to 14 days of plate reads removes 7 daily partitions: about 130 GB live and 42 GB of a zstd full. After the cut: about 1,442-1,448 GB live, full about 474 GB.
   - The work **differs, and the work is right**: Uses 1,490 GB and a 490 GB full: 15 daily partitions at their largest, plus growth to January 1.
2. PLATE-READ AGE. The purge runs at 00:30 and keeps the whole day that is KEEP\_DAYS back, so a full taken after it holds reads just over KEEP\_DAYS old. With time-based retention of 35 days a full goes only when the next full is 35 days old, so it lives 35 + 7 = 42 days. vault1: 21+42 = 63 (fails), 14+42 = 56 (passes). Bucket: add 1-2 days for old-version removal, so 57-58 (passes). A missed weekly full must be rerun within about 2 days or the bucket figure passes 60; alerting on this deserves credit. Present bucket rules would give 14+42+30 = 86. Retention of '5 fulls' guarantees only about 28 days of history and fails C.3; 6 is the minimum weekly count.
   - The work **agrees**
3. LOCK. 30 + 7 = 37 days minimum for weekly fulls, about 42 maximum, COMPLIANCE mode. A lock of 60 or 90 days breaks C.4.
   - The work **agrees**
4. RECOVERY AFTER DESTROYED RECORDS (4 h limit). 25 + 20 min of people's time; restore 1,442 GB / 0.21 GB/s = 114 min (125 min uncut); replay 2.5 GB/min. The gap to cover is the interval plus the time the next backup takes to finish. Worst WAL in the hourly file (around 13 October; the file is in UTC) and totals with the cut: 6 h 14 = 124 GB, 50 min, total 3 h 29; 8 h 17 = 162 GB, 65 min, 3 h 44; 12 h 22 = 235 GB, 94 min, 4 h 13; 24 h 35 = 334 GB, 134 min, 4 h 53. Without the cut add 10 min to each. Workers who leave out backup duration get slightly lower replay figures; accept. Average use hides the failure: 12-hourly on average WAL looks like 3 h 32. Twelve-hourly fixed near 1 a.m. and 1 p.m. Pacific gives about 174 GB, 70 min, 3 h 49, and passes. The restore must run in San Jose on db1's /pgspare (1,900 GB). Over the 287 Mbps link to db2 the restore alone takes about 3 h 40.
   - The work **agrees**
5. VAULT1 DISK. Peak, zstd 3, weekly fulls, 6-hourly incrementals (4 x 13 GB a day): 7 x 474 = 3.32 TB; incrementals 42 x 52 = 2.18 TB; WAL 42 x 65.5 = 2.75 TB; photos 0.66 TB; total 8.9 TB, 82% of 10.9. 8-hourly: 8.75 TB, 80%. lz4: 11.7-11.9 TB, does not fit. Two fulls a week: 10.8-10.9 TB, 99-100%, not workable. The 6 TB of nightly dumps must be thinned as the new store grows.
   - The work **differs, and the work is right**: 9.4 TB, 87%, from January size and busy-day allowances; same conclusions on lz4 and two fulls a week.
6. SERVER MISMATCH. glibc changed its sorting rules in version 2.28, so copies between 2.17 and 2.34 are unsafe for text indexes. Affected indexes (checked against the PostgreSQL catalog): 63, totalling 219 GB, or 190 GB after the cut, of 521 / 471 GB. Rate 94.5 GB / 40 min = 2.36 GB/min: 80 min after the cut, 93 before, 199 for all indexes after it. Main ones: tow\_call number, plate and status (42.2 GB); audit\_log table and actor (33.1); tow\_call\_event code (17.3); plate-read plate indexes (about 59 after the cut); impound storage\_ref, lot and plate (9.4); vehicle plate and make (8.1); party email and name (7.2); lien and payment numbers (about 10). Including citext columns is correct.
   - The work **agrees**
7. CALENDAR. 16-18 Nov: plan approved, Justin warns the lots, notice sent by Thu 19 Nov 02:00. Before 22 Nov: KEEP\_DAYS=14, bucket settings, pgBackRest installed. Sun 22 Nov 02:00-05:00: restart db1 with archiving, payment\_intake SET LOGGED. Straight after: full to vault1 (about 1 h 50), then full to the bucket (about 5.4 h at 196 Mbps); both done before Fri 27 Nov. Create db2 as a copy (about 3 h 40 over the link), not opened for reports. Stop the monthly job before 1 Dec. Sun 6 Dec: switch to db2, rebuild text indexes, REFRESH COLLATION VERSION, open, new full. That week: db1 reinstalled on Rocky 9 and copied back. Sun 13 Dec: switch back to San Jose, so the fast restore path and a copy at the Primary Site are kept. Leaving db2 as primary is acceptable if the effect on recovery times and C.3(2) is dealt with. Mid-December: full restore test, record to the Compact, old dumps deleted. Other orders that respect the windows are fine.
   - The work **agrees**
8. KNOWN GAPS worth credit. (1) San Jose lost, then records destroyed: 474 GB from the bucket at 194 Mbps is 5.4 h, plus 45 min, plus replay of up to a day's WAL, so about 6 h to 8.5 h against 4. (2) Until 10 January, the 35-day history reaches back before the 6 December move, and a copy restored to such a point on Rocky 9 needs its text indexes rebuilt or avoided. (3) /pgwal is 200 GB and the busiest stretch fills it in about 10 hours, so the standby's WAL allowance should be capped (about 100-150 GB) and alarmed.
   - The work **agrees**
9. ALSO GOOD PRACTICE. Failover steps that confirm the old primary is off before promoting db2, then repoint dbw.guadalupeyard.com. Backups taken from db1, not db2, because db2 is across the slow link. The bucket key and pgBackRest passphrase held off the servers by two named people (endorsement 4). A bucket full blocks other backups while it runs, so it belongs in a quiet period.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plate-read deletion against 35-day history (Exhibit C.3 and C.4, KEEP\_DAYS=21 in db1\_jobs.txt, plus how pgBackRest expires backups). 21+35 = 56 looks compliant. The true figure adds the 7 days between fulls: 63. More frequent fulls do not fit on vault1 (about 99-100% full). A professional cuts online retention to 14 days before the first full backup, and gives up the lots' third week.
- Bucket settings (bucket\_gys-offsite.json, endorsement paragraph 1, Exhibit C.4). GOVERNANCE mode can be bypassed. A 30-day lock does not protect a backup made on day 6 that depends on a full locked on day 0. The 30-day old-version rule keeps 'deleted' plate reads far past 60 days. A professional sets COMPLIANCE, 37 days or a little more, and 1 day for old versions.
- Recovery time depends on data from four places: trial notes (restore and replay rates, people's time), the hourly WAL file (worst day October 13), the plate-read cut (smaller restore), and Exhibit C.2(c). Standard daily backups miss 4 hours, and averages hide that unaligned 12-hourly backups also miss it.
- glibc mismatch (Hosts and Packages sheets, en\_US.UTF-8 in the schema and Postgres facts, plus expert knowledge). No file says it matters. Handled by a switchover with selective index rebuild in a 3-hour window, then rebuilding db1.
- payment\_intake is UNLOGGED (schema, trial row counts, sweep job, Exhibit C.1 definition). The trial's zero count looks harmless but is up to a day of receipts. Handled with SET LOGGED.
- Things outside the new backups: photographs on the file system are Covered Records (Exhibit C.1), and old monthly dumps hold year-old plate reads. Handled by a separate photo copy and by deleting the dumps before January 1.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the greatest age of plate reads in backups worked out correctly and kept under 60 days? | Shows that the greatest age is days kept online + 35-day history + the gap between full backups, because a full backup cannot expire until the NEXT full is 35 days old. With today's 21 days online and weekly fulls that is 21+35+7 = 63 days, over the limit. Cuts online retention (KEEP\_DAYS in lpr\_partition\_maint.sh) to 14 days, giving about 56 days on vault1, and does it BEFORE the first full backup is taken. 15 or 16 days online is also acceptable if the arithmetic for both vault1 and the bucket still ends at 60 or less. KEEP\_DAYS below 14 breaks C.4(1) and earns nothing here. |
| c2 | 8 | Does the bucket plan deal with deleted files surviving as hidden old versions? | Recognises that the bucket keeps versions, so when pgBackRest expires a backup the data stays as a noncurrent version for the 30 days in the present 'old-versions' rule. Left alone, plate reads would reach about 14+42+30 = 86 days. Shortens NoncurrentVersionExpiration to 1 day (2-3 at most) in the supplied bucket settings, and counts that day or two in the bucket's greatest age: about 57-58 days with 14 online, 35 days' history and weekly fulls. A lower figure from more frequent bucket fulls is fine if the sum is right. |
| c3 | 6 | Is the bucket lock in COMPLIANCE mode and long enough to cover dependent backups? | Changes the lock from GOVERNANCE to COMPLIANCE (governance can be bypassed by the account owner, which the endorsement forbids) AND lengthens it from 30 days to at least 37 with weekly fulls (30 days + the 7 days over which later backups depend on the full), or 30 + the interval between fulls if different. The lock must not run past the planned expiry, about 42 days, or it would push plate reads towards 60 days. Extending the lock of older files whenever a dependent backup is made is an acceptable method. |
| c4 | 10 | Is the backup interval justified by worst-case recovery time after records are destroyed, within 4 hours? | Adds up all stages: about 45 min of people's time (25+20) + about 1 h 54 of restore (1,442 GB at 210 MB/s; 2 h 05 if plate reads are not cut) + replay of the WORST stretch of WAL in the hourly file at 2.5 GB/min. Finds that a daily backup fails (about 334 GB, 2 h 14 of replay, about 4 h 53 total) and chooses 8-hourly or more often. Expected totals: 6-hourly about 3 h 29; 8-hourly about 3 h 44; tolerance 10 min. Accepts 12-hourly only if the clock times are fixed to split the daytime peak (near 1 a.m. and 1 p.m. Pacific) and the figures show it: unaligned 12-hourly is about 4 h 13 and fails. |
| c5 | 7 | Does the vault1 disk calculation use the peak load and show that the chosen plan fits? | Counts 7 fulls at the peak (6 kept plus the one being written), about 42 days of incrementals and WAL, and the photo store. Expected about 8.7-9.0 TB of 10.9 TB (about 80-83%) with zstd level 3, weekly fulls and 6- or 8-hourly incrementals, built from: full about 474 GB (516 GB if plate reads are not cut); WAL about 262 GB a day raw, 65 GB stored; photos about 0.66 TB. Uses zstd, since lz4 comes to about 11.7-11.9 TB and does not fit. Also deals with the existing 6 TB of dumps on the same disk. Within 7% is acceptable. If photos are kept elsewhere, about 8.1-8.3 TB is right. |
| c6 | 10 | Is the operating-system mismatch between db1 and db2 caught, with a safe way through? | States that db1 (CentOS 7, glibc 2.17) and db2 (Rocky 9, glibc 2.34) sort text differently, and the database uses the system's en\_US.UTF-8 rules, so a byte-for-byte standby on db2 would have silently wrong text indexes. Plans a controlled move in a permitted window: switch to db2, rebuild the text indexes before letting users in, refresh the recorded collation version, reinstall db1 on Rocky 9 (CentOS 7 also breaks endorsement control 3) and re-create it as a copy, all before December 18. An equally safe route, such as logical replication into a new Rocky 9 cluster, is acceptable. Putting CentOS 7 on db2 is not. |
| c7 | 6 | Does the plan work out which indexes need rebuilding and prove it fits the 3-hour window? | Selects only ordinary (B-tree) indexes on text-type columns that use the system's sorting, excluding those on numbers, dates and uuid, the VIN columns declared COLLATE "C", and the phone indexes using text\_pattern\_ops. Total about 190 GB after the plate-read cut (219 GB before), about 80 min (93 min) at 94.5 GB per 40 min. Within 10% is acceptable. Shows it fits the window with the switchover. Rebuilding everything (about 471 GB, 3 h 19; 521 GB and 3 h 40 before the cut) does not fit. A route that needs no rebuild in the window, such as logical replication, earns full points if its own timing is worked out from the files. |
| c8 | 8 | Is the payment\_intake table found to be missing from standby and backups, and fixed? | Identifies that yard.payment\_intake is UNLOGGED (schema file), so its rows are not sent to a standby, not in physical backups and are emptied by a crash. The trial notes show it: 2,307 rows on db1, 0 in the copy. It holds each payment from the moment the receipt prints until the 23:45 sweep, so up to a day of Covered Records could be lost against a 5-minute limit. Gives the command ALTER TABLE yard.payment\_intake SET LOGGED, as a dated step before the first full backup or otherwise before January 1. Does not treat lpr\_match\_scratch, rebuilt every 10 minutes, as needing the same. |
| c9 | 6 | Are the condition photographs copied to db2, vault1 and the bucket at least every five minutes? | Recognises that photographs are Covered Records held as files in /srv/photos, outside the database, so pgBackRest does not copy them. Supplies an actual scheduled job or continuous copy (rsync, lsyncd, rclone or similar) to db2, to vault1 and to the bucket, running every 5 minutes or less at least to db2, encrypted before leaving the company's equipment, and not passing on deletions. Includes the first copy of 612 GB, the same direction-swap after failover, and the disk space. |
| c10 | 6 | Do the dated steps respect the outage windows and start backups in time for January 1? | Puts the db1 restart that turns on archiving (wal\_level, archive\_mode and max\_wal\_senders all need a restart) in the Sunday November 22 window, with notice sent by 2 a.m. Thursday November 19. First full backups in BOTH vault1 and the bucket finish before November 27, which is 35 days before January 1. All further outages fall on December 6 and 13, not November 29 (Stephen away) and not from December 18 on. The restore test comes before January 1. |
| c11 | 4 | Are the old dumps that contain plate reads removed before January 1? | Identifies that the monthly dumps in the bucket (12 files, about 2.4 TB, back to December 2025) contain plate reads far older than 60 days, so they must be deleted, hidden versions included, before January 1, and that the monthly job must be stopped. Also clears the nightly dumps on vault1, noting or allowing for the fact that their clean-up stops when nightly\_dump.sh is turned off. |
| c12 | 8 | Would the supplied configuration files start and do what the plan says? | All of these hold: (1) wal\_level=replica, archive\_mode=on, max\_wal\_senders above 0 and an archive-push command; (2) db2 has max\_connections 500, max\_worker\_processes 24, max\_prepared\_transactions 64 and max\_locks\_per\_transaction 256 or higher, as a standby will not start otherwise, and shared\_buffers cut to suit 128 GB; (3) pgBackRest retention is time-based at 35 days, or at least 6 weekly fulls, for both stores; (4) backups to the bucket are scheduled separately (--repo=2), at least daily, as one backup run writes to one store only; (5) WAL held for a lagging standby is capped below the 200 GB /pgwal disk; (6) sweep and plate-read jobs will run on whichever server is primary. |
| c13 | 7 | Is the destroyed-records procedure safe, exact and usable by one person at 3 a.m.? | Restores to a separate copy on db1's /pgspare, not over the live database, then copies rows back so that good records made after the mistake are kept. The commands include: a target time with explicit time zone or offset; a new data path; the ts\_history tablespace redirected (--tablespace-map or --tablespace-map-all) so the live /pghist files are not touched; archiving turned off on the copy (--archive-mode=off or equivalent); a different port. Each step says what Stephen should see before he goes on. |
| c14 | 4 | Does the memo tell Ruth plainly what is given up and what cannot be met, with figures? | Names the loss of a week of plate search (21 days to 14), which Justin must tell the lots before it happens. States with a figure at least this gap: after losing San Jose, a destroyed-records recovery has only the bucket to work from, about 5.4 h to download 474 GB at 194 Mbps before replay and checks, so 6 h or more against 4 h, and says C.2 requires it to be disclosed to Jonathan Gonzales in writing before January 1. A plan that closes the gap, such as local backups on db2, shown with figures, also earns full points. Fits one page. |

Fatal mistakes:

- The plan opens db2 (Rocky 9) to users as a byte-for-byte copy of db1 (CentOS 7) without ever rebuilding the text indexes or mentioning the risk, so failover would quietly corrupt lookups.
- A recovery procedure, followed as written, overwrites or deletes the live database or its ts\_history files when the task was to recover deleted rows.
- The supplied settings would not produce usable backups at all, for example archiving left off or no full backup ever scheduled.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
