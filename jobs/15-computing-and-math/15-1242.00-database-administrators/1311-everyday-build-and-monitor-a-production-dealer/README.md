# Build and monitor a production dealer database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1311

> **O\*NET task:** Select and enter codes to monitor database performance and to create production databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the SQL Server scripts that create a heating-oil dealer's production database, set up monitoring on its server, and check that both were built as required. |
|:---|:---|
| Employer (invented) | Ash Creek Fuel Systems LLC, Bridgeport, CT |
| To hand over | Three T-SQL scripts: create, monitor, check |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **70 minutes**, so 94.7% of a person's time is saved (three judges: 65 minutes, 70 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#db-changes** · Monday 16 November 2026
>
> **Maxine Brown** 9:04 AM  
> @Minh Delgado CR-2611-07 is yours. Lordship Fuel & Burner goes on ACFS-SQL03 as BR_LORDSHIP, the first dealer on that server. I need the production build scripts and the monitoring that goes in with them.
>
> **Maxine Brown** 9:06 AM  
> Three files, plain T-SQL, run in this order around Dmitri's schema script:
> - `01_create_BR_LORDSHIP.sql`: the database, filegroups, files, options and first backup. Sized from the trial load per DB-07. Show the sizing.
> - `02_monitoring_SQL03.sql`: everything on watch list rev 3, all ten items, collecting and alerting.
> - `03_check_BR_LORDSHIP.sql`: proves the build and the monitoring match the standard, the 8.4.2 requirements and the watch list. One row per item, PASS or FAIL.
>
> **Dmitri Johnson** 9:11 AM  
> Mine runs between 01 and 02. It wants an empty database with the four filegroups in place and stops if they aren't. I've attached it so you can see what sits where. Please don't edit it.
>
> **Maxine Brown** 9:15 AM  
> Theresa runs all of it Thursday the 19th at 6 PM, from sqlcmd, without you there. So no placeholders and no "adjust as needed". If a number isn't from the standard, the requirements or the watch list, put a comment beside it saying why you chose it.
>
> **Maxine Brown** 9:17 AM  
> Not in this change: logins, roles, and the backup, CheckDB and index jobs. Theresa has those running. Server settings stay as they are in her inventory.
>
> **Maxine Brown** 9:18 AM  
> Scripts by end of day Tuesday so I can read them Wednesday. Files are attached.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACFS-DB-07\_build\_standard\_revD.docx](inputs/ACFS-DB-07_build_standard_revD.docx) · Word document, 39 KB
- [ACFS-SQL03\_inventory\_20261113.txt](inputs/ACFS-SQL03_inventory_20261113.txt) · text, 6 KB
- [ACFS\_watch\_list\_rev3.xlsx](inputs/ACFS_watch_list_rev3.xlsx) · Excel workbook, 7 KB
- [BR\_LORDSHIP\_trial\_load\_sizes\_20261112.csv](inputs/BR_LORDSHIP_trial_load_sizes_20261112.csv) · CSV table, 5 KB
- [BurnRate\_8.4.2\_database\_requirements.txt](inputs/BurnRate_8.4.2_database_requirements.txt) · text, 2 KB
- [BurnRate\_8.4.2\_schema.sql](inputs/BurnRate_8.4.2_schema.sql) · SQL code, 21 KB
- [Lordship\_new\_dealer\_sheet.xlsx](inputs/Lordship_new_dealer_sheet.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [01\_create\_BR\_LORDSHIP.sql](output/01_create_BR_LORDSHIP.sql) · SQL code, 14 KB
- [02\_monitoring\_SQL03.sql](output/02_monitoring_SQL03.sql) · SQL code, 64 KB
- [03\_check\_BR\_LORDSHIP.sql](output/03_check_BR_LORDSHIP.sql) · SQL code, 36 KB

Covering note. The graders had it too.

> @Maxine Brown The three scripts for CR-2611-07 are ready to read. **They have not been run on SQL Server; I had none here.** I checked them by reading and with a script that tests structure, variables, column counts, and 03's expected values against 01 and 02. Please have copies of all three run on a test instance before Thursday. The server name check in section 1 of 01 and 02 has to be changed in the copies.
>
> **Sizing, month 36**
>
> | Filegroup | Trial GB | Month-36 GB | Files |
> |---|---|---|---|
> | PRIMARY | – | – | 1 × 4 GB |
> | FG_DATA | 4.05 | 5.56 | 1 × 7 GB |
> | FG_INDEX | 1.29 | 1.81 | 1 × 3 GB |
> | FG_HIST | 3.01 | 6.30 | 1 × 8 GB |
> | FG_DOC | 71.84 | 130.77 | 3 × 55 GB |
> | Log | – | – | 1 × 8 GB (the minimum) |
>
> After the build, D: is 87.5% free, H: 56.5% and L: 81.7%. The table-by-table working is in the header of 01.
>
> **Thursday, in this order**
> ```
> sqlcmd -S ACFS-SQL03 -E -b -i 01_create_BR_LORDSHIP.sql
> sqlcmd -S ACFS-SQL03 -E -b -v DbName="BR_LORDSHIP" -i BurnRate_8.4.2_schema.sql
> sqlcmd -S ACFS-SQL03 -E -b -i 02_monitoring_SQL03.sql
> sqlcmd -S ACFS-SQL03 -E -b -w 250 -i 03_check_BR_LORDSHIP.sql -o 03_check_BR_LORDSHIP.txt
> ```
>
> **For Theresa**
> - **If any script stops with an error,** don't go on to the next one.
> - **01 may pause for up to three minutes.** It waits for the quarter-hour log backup, which would fail on a database with no full backup yet. At 6:00 sharp it will wait about a minute.
> - **02 sends one test mail** to DBA Weekday.
> - **03 gives 151 rows,** with a count of FAILs on the last line. Run it within 10 minutes of 02.
>
> **How I read the watch list**
> - **M05:** tempdb's files are recorded and can warn too, since every dealer shares them.
> - **M07:** each condition must hold for three samples by itself; a mix of the two doesn't count.
> - **M08:** queries are ranked by plan, so one that changed plan shows as two rows.
>
> **Questions for you**
> 1. Should Theresa send a test page on Thursday? 02 doesn't page DBA OnCall, so that route stays untested until a real page.
> 2. Who is on call for the load on 21–22 November? Monitoring will be live, and about 80 GB goes through an 8 GB log. It pages if the log passes 80%.
> 3. Do you want B: and the system database backups on the next watch list? Rev 3 covers neither, so a full backup drive or a missed master or msdb backup raises no alert from this monitoring. I added nothing for them.
>
> Files are in output/:
> - 01_create_BR_LORDSHIP.sql
> - 02_monitoring_SQL03.sql
> - 03_check_BR_LORDSHIP.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 70 minutes | 2 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database build, sizing, monitoring and checks follow the standard and can run unattended. Two rare corruption messages won't page anyone, a gap most professionals' setups share; the main corruption alerts work. The occasional false wait message is harmless.
- **Nothing** (the middle answer). The sizing recalculates correctly, and all ten watch items are collected and alerted. The gaps are two rare corruption codes most specialists would also miss, and an occasional false "not finished" message that the check script clears up.
- **Nothing**. The database build, sizing, monitoring and checks follow the standard and can run unattended. Two rare corruption messages would not page anyone, a gap common in professional setups. The occasional "not finished" message is harmless.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make the monitoring script switch on server logging for errors 5242 and 5243 so the existing alerts page, correct its note, and have the check script test both.
- **20 minutes** (counts). Make the monitoring script switch on server logging for errors 5242 and 5243 so the alerts fire, correct its note, and add both to the check script's logging test.
- **30 minutes**. Have the monitoring script switch on logging for errors 5242 and 5243, correct its comment, add both to the check script's logging test, then test on a spare server.

**Confirmed mistakes**

Mistakes that matter:

1. The monitoring script says corruption errors 5242 and 5243 will trigger its severity alerts. SQL Server does not log them, so nobody is paged, though the watch list wants a page for any corruption. The check script omits both and reports PASS. *(fact or figure)*

Slips that would do no harm:

1. The monitoring script's final wait can miss a job that finishes in the same second it starts counting. It then waits three minutes and wrongly says not every job finished. This happened in some repeat test runs; the monitoring itself was fine. *(does not work)*

The verdict: The database build, sizing and settings match the standard, and the monitoring covers all ten watch list items. One gap needs fixing before relying on it: two page corruption errors would page nobody, and the check script reports that area as passing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Sizing is exactly right and shown table by table, and all ten watch items are built to run unattended with limits held in a table. | Sizing is shown table by table, and all ten watch items collect and alert with adjustable limits, safe reruns and no placeholders. | Sizing is worked table by table, and all ten watch items collect and alert in scripts Theresa can run unattended without editing. |
| What holds it back | It wrongly says corruption errors 5242 and 5243 will page someone, and the check script passes without testing them. | It wrongly says corruption errors 5242 and 5243 will page someone, and the check script passes without testing for them. | It wrongly claims corruption errors 5242 and 5243 will page through severity alerts, and the check script passes without noticing the gap. |
| Why this grade | The database is built and sized correctly, and the monitoring and checks cover nearly everything asked. One narrow gap in corruption paging needs a small fix, but most experienced administrators would miss that and more. | Theresa could run these scripts unattended. The build follows the standard and the monitoring handles awkward cases most people miss. The gap covers two rare corruption errors many administrators would also miss, and is a small fix. | The database build follows the standard, the monitoring is careful and complete, and the check is thorough. Two rarer corruption errors would not page anyone, a gap most professionals' alert sets would share and a small fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The database build, sizing and checks follow the standard and look sound. But the scripts have never been run, and the monitoring can silently hold back an overdue-backup page and record false blocking. All are short fixes.
  - Run copies of all three scripts and the schema script on a test SQL Server, since they have never been run, and clear any errors. (45 minutes)
  - Change the alert-sending code so a page is logged as sent only when sending succeeded, and a failed send is tried again on the next run. (15 minutes)
  - Change the blocking monitor to ignore ordinary disk-read waits (code -5), so only sessions really held up by another are stored. (5 minutes)
- **70 minutes** (counts). The database build, sizing and checks are sound and follow the standard. But the scripts have never been run, a failed page can be recorded as sent, and the blocking history will fill with false entries. All are quick to fix.
  - Run all the scripts in order on a test server, because they have never been run and Thursday's production run happens without the author there. (45 minutes)
  - Change the alert-sending code so a page or warning is logged as sent only when the mail call succeeded, so a failed one is retried on the next run. (15 minutes)
  - Make the blocking monitor ignore the special negative codes SQL Server uses for ordinary disk waits, so only real blocking is stored. (10 minutes)
- **1 hour 35 minutes**. The database design, sizing and limits match the standard and watch list. But the scripts have never been run, and a failed backup page could stay silent for an hour. Both need attention before Thursday's production run.
  - Run all the scripts in order on a test server, with the server-name check changed in the copies, and clear any errors, because they have never been run. (75 minutes)
  - Change the alert routine so a page or warning is logged as sent only when sending worked, so a failed backup page is retried at the next check. (15 minutes)
  - Change the blocking monitor to ignore the code for ordinary disk waits, so only sessions really held up by another are stored. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The backup and blocking monitors record a page as sent even when sending it failed. The 60-minute repeat rule then suppresses it, so an overdue backup can go unpaged for up to an hour while the next run reports success. Only successful sends should be logged. *(does not work)*
2. The blocking monitor also stores ordinary disk-read waits, which SQL Server marks with the code -5, as if a session were blocking them. The watch list says to store only real blocking, so busy loads will put false entries in the history. *(does not work)*

The verdict: The database sizing, settings and ten monitoring items match the standard, and the scripts run in order. Two monitoring faults need fixing first: a failed page is logged as sent and then held back, and ordinary disk waits are recorded as blocking.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The sizing is correct and shown table by table, and all ten watch items are built, alerting and checked in 151 pass-or-fail rows. | It sizes the database correctly, table by table, and delivers all ten monitors plus a 151-row check that Theresa can run unaided. | Builds the database exactly to the standard, shows correct table-by-table sizing, and covers all ten watch items with a 151-row PASS/FAIL check. |
| What holds it back | A failed page is logged as sent and then held back for an hour, and ordinary disk waits are stored as blocking. | Backup and blocking pages are logged as sent even if sending fails, and ordinary disk waits can be stored as blocking. | Alerts are logged as sent even when sending failed, and ordinary disk-read waits are stored as blocking, so the monitoring needs two small fixes. |
| Why this grade | The database build follows the standard exactly, and the monitoring is complete and carefully thought out. Two monitoring faults need small fixes, and it admits it was never run, but most professionals would leave more gaps. | The build follows the standard exactly and the monitoring covers the whole watch list, with clear run instructions and an honest note that it is untested. The two faults are real, but narrow and quick to fix. | The sizing is right, the build follows the standard, and every monitoring item is there with careful trade detail. Two monitoring faults need short fixes, and it openly says it was never run on a server. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the DB-07 sizing from the trial-load CSV and dealer sheet: every filegroup, table row, file count, log size, maximum and volume percentage in 01 and the message agrees.
- Ran 01, Dmitri's schema, 02 and 03 in order on SQL Server 2022 Standard (Linux container). Paths were changed, DOC and log files shrunk and the drive-space check skipped. All scripts exited 0.
- 03 returned 151 rows as claimed: 140 PASS, 11 FAIL. Every FAIL traced to the test rig: shrunk file sizes, no D:/H:/L:/B:/T: volumes, no mail server.
- Re-ran 01 against an existing database: it stops with nothing changed, with and without -b.
- Re-ran 02: no errors, still 7 jobs, 7 schedules, 13 alerts and 13 notifications, and one limit row per item.
- Real three-session blocking chain: head session correct, WARN mail after 30 s, PAGE after 120 s, correct operators.
- Forced M01, M03 (real full log), M07 and M09 conditions, the 60-minute repeat rule, M05/M06 intervals, the M08 top 25 and the purge: all behaved as the watch list asks.
- Disabled operator DBA OnCall and ran the Backup age job: the unsent pages were logged as sent and then suppressed.
- Ran large cold reads while the blocking collector ran: ordinary disk-read waits were stored as blocking with head session -5.
- M02 and the actual firing of the M10 Agent alerts could not be exercised on Linux; checked by reading and against sys.messages.

Inspector 2:

- Recalculated the DB-07 sizing from the trial CSV and dealer sheet: trial pages, month-36 pages, GB and file counts match for all four filegroups, the log, and every table line in the header of 01
- Checked file names, folders, sizes, growth, maximums, volume percentages and every option in 01 against DB-07 rev D and the 8.4.2 requirements: all match
- Ran 01, Dmitri's unedited schema script, 02 and 03 in order on a real SQL Server 2022 container with Agent, changing only paths, file sizes, the drive-space check and the volume name for Linux: all ended with return code 0
- 03 returned 151 items. The only FAILs on the first full run came from my smaller files, Linux paths and volumes, and having no mail server
- Ran 01 again with BR\_LORDSHIP in place: it stopped with 'nothing changed' and return code 1
- Ran 02 again: no errors, no duplicate jobs or alerts, history and changed limits kept, and 03 showed the changed limits as FAIL, as documented
- Created a real blocking chain: the head session was found correctly, it warned at 41 s and paged at 157 s, and both statements, host and program were stored
- Forced M01, M03, M07 and M09 alerts with database overrides and lower limits: correct severity, operator and object, with no repeats inside 60 minutes
- Ran M08 against live Query Store data: top 25 by duration and by reads, with runs, averages, query text and plan id
- Checked the M10 alerts: 13 present, 900 s delay. A deliberately corrupted page raised error 5243 at severity 22 and was logged, as the comment in 02 says
- Checked limits, keep periods and schedules against watch list rev 3: all match
- Checked the figures, commands and row count in the message against the files: they agree, and it says openly that the scripts had not been run on SQL Server

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Month-36 used size by filegroup (used pages x 8 KB x projected rows / trial rows): FG\_DATA 5.56 GB (trial 4.05), FG\_INDEX 1.81 GB (trial 1.29), FG\_HIST 6.30 GB (trial 3.01), FG\_DOC 130.77 GB (trial 71.84).
   - The work **agrees**
2. Keep periods cap the rows of three tables: DeliveryForecast 12,483,000, TankReading 68,328,000, TruckPing 14,929,200. AuditLog is not capped, because 14,417,300 is below the 84-month figure of 14,700,000.
   - The work **agrees**
3. Initial data files after dividing by 0.80 and rounding up: PRIMARY 4 GB, FG\_DATA 7 GB (6.95), FG\_INDEX 3 GB (2.26), FG\_HIST 8 GB (7.88), FG\_DOC 163.46 GB as three equal files of 55 GB each. PRIMARY, DATA and INDEX go on D:, HIST and DOC on H:.
   - The work **agrees**
4. Log file: 25 percent of (5.56 + 1.81) is 1.84 GB, so the 8 GB minimum applies; 1,024 MB growth, 32 GB maximum, on L:. Data file maximums are 150 percent of initial: 6, 10.5, 4.5, 12 and 82.5 GB each for DOC. DOC grows by 2,048 MB, the other data files by 1,024 MB, and FG\_DOC is set to AUTOGROW\_ALL\_FILES.
   - The work **agrees**
5. Options: compatibility level 150 (not the server's 160), collation SQL\_Latin1\_General\_CP1\_CI\_AS, read committed snapshot ON, snapshot isolation OFF, database MAXDOP 4, asynchronous statistics update ON, legacy cardinality estimator OFF, FULL recovery, CHECKSUM, 60-second target recovery, FG\_DATA default, owner sa, Query Store read-write at 2,048 MB.
   - The work **agrees**
6. Free space after the build: D: 175 of 200 GB (87 percent), H: 226 of 400 GB (56 percent), L: 49 of 60 GB (82 percent), all above the 25 percent floor.
   - The work **agrees**
7. M10 needs Agent alerts for errors 823, 824, 825 (severity 10, so a severity alert misses it), 9002 and 1105 (both severity 17), plus severities 19 to 25, each notifying DBA OnCall with a 900-second delay between responses.
   - The work **agrees**
8. M05 and M06 must store the difference between two snapshots of cumulative counters (dm\_io\_virtual\_file\_stats, dm\_os\_wait\_stats). M09 must skip log-backup age for DBAdmin because it is in SIMPLE recovery, and M02 must record T: (about 16 percent free) without alerting.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
