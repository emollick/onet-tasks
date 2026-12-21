# Set the new database server's parameters

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 21654

> **O\*NET task:** Establish and calculate optimum values for database parameters, using manuals and calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every PostgreSQL memory, connection, log and autovacuum setting for a milk testing lab's new server, and hand over the files that install them. |
|:---|:---|
| Employer (invented) | Kings River Herd Testing Cooperative, Fresno, CA |
| To hand over | PostgreSQL settings file, SQL script for role and table settings, and Excel parameter sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **25 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, 15 minutes; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anna Hollis <ahollis@kingsriverherd.com>  
> **To:** Stephen Ramirez <sramirez@kingsriverherd.com>  
> **Date:** Tuesday, March 10, 2026, 7:52 AM  
> **Subject:** Fwd: db02 is ready for its numbers
>
> Hi Stephen,
>
> Homer's note is below. The new database server is in the rack (finally!!) and it needs its settings worked out before we load anything. Could you do the whole set, please? Bruce's standard is attached and it still applies. He wrote it, I signed it, let's stick to it.
>
> Three things back by end of day Friday the 13th:
>
> 1. the settings file for db02 (.conf)
> 2. the script with the role and table settings (.sql)
> 3. the parameter sheet (.xlsx), which goes in the server binder
>
> Homer will install straight from 1 and 2, so please have them ready to run. Oh, and Joe says the pool sizes aren't changing, so don't let him talk you into it later.
>
> Thanks a million. There are peaches in the break room, the canned kind, sorry, it's March.
>
> Anna
>
> ---------- Forwarded message ---------  
> **From:** Homer Parker <hparker@kingsriverherd.com>  
> **To:** Anna Hollis <ahollis@kingsriverherd.com>  
> **Date:** Monday, March 9, 2026, 4:38 PM  
> **Subject:** db02 is ready for its numbers
>
> Anna,
>
> db02 is up with Postgres 16 on stock settings. I pulled everything I could think of off both boxes:
>
> - db02_hostinfo.txt: hardware, disk tests, what else runs there
> - db01_pg_settings.csv: what the old server runs today
> - db01_table_stats.csv: 13 weeks of table activity
> - db01_wal_snapshots.csv: every 15 minutes for two weeks, month end included
> - db01_tempfiles log, same two weeks
> - Joe's connection list
>
> Plan is a practice dump and restore on Monday the 16th, then the real one Saturday the 21st. The table script runs after the restore. Old db01 gets wiped and becomes the standby the week after.
>
> I also need the number for vm.nr_hugepages. Put it on the sheet and I'll set it before I restart.
>
> Homer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-DB-04\_PostgreSQL\_Parameter\_Standard\_rev3.docx](inputs/IT-DB-04_PostgreSQL_Parameter_Standard_rev3.docx) · Word document, 40 KB
- [db01\_pg\_settings.csv](inputs/db01_pg_settings.csv) · CSV table, 30 KB
- [db01\_table\_stats.csv](inputs/db01_table_stats.csv) · CSV table, 5 KB
- [db01\_tempfiles\_20260221-20260306.log](inputs/db01_tempfiles_20260221-20260306.log) · log, 159 KB
- [db01\_wal\_snapshots.csv](inputs/db01_wal_snapshots.csv) · CSV table, 108 KB
- [db02\_hostinfo.txt](inputs/db02_hostinfo.txt) · text, 4 KB
- [herdlab\_connections.xlsx](inputs/herdlab_connections.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [20-krh-params.conf](output/20-krh-params.conf) · CONF file, 4 KB
- [db02\_parameter\_sheet.xlsx](output/db02_parameter_sheet.xlsx) · Excel workbook, 171 KB
- [db02\_role\_table\_settings.sql](output/db02_role_table_settings.sql) · SQL code, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Anna,
>
> The settings file, the script and the parameter sheet for db02 are done, following Bruce's standard as written. **Homer needs to sort out pgBackRest before Monday's practice load.** There is also one memory question for you before the 21st.
>
> Homer's number is **vm.nr_hugepages = 15800**. It has to be set before he restarts, or PostgreSQL will refuse to start. The install steps are on the Notes tab.
>
> | Setting | db01 | db02 |
> |---|---|---|
> | max_connections | 400 | 140 |
> | shared_buffers | 4GB | 30GB |
> | work_mem, everyday logins | 4MB | 16MB |
> | work_mem, the two reporting logins | 4MB | 256MB |
> | max_wal_size | 1GB | 16GB |
> | WAL held for the standby | no limit | 48GB |
>
> **For Homer**
> - **pgBackRest before Monday's load:** archiving carries over from db01 and starts at the first restart. If pgBackRest isn't working on db02, WAL piles up on /pgwal. Two full loads could fill that volume and stop the server. db02 can't share db01's backup stanza while db01 is live, so it needs its own, or archiving turned off for the practice.
> - **db01 as standby:** don't copy this settings file to it. 30GB of shared_buffers won't fit in a 32 GB machine, so it needs its own file.
>
> **What I tested:** I loaded the settings file on PostgreSQL 16.15 (db02 has 16.11), and every line was accepted. I ran the script twice on an empty copy of the tables, with the same result both times. I couldn't test with real huge pages, so Homer should do the page count check in step 3 of the install order.
>
> I added one setting the standard doesn't cover, max_worker_processes = 10. Without it, only 7 of the 8 parallel workers could run. "Prepared by" and "Approved by" on the sheet are blank for you to fill in.
>
> **Question for you**
> - Should Jasper's memory be counted separately? The standard sets aside 4 GB for the system and everything else on the server, but Jasper alone can use 8 GB there. I kept the 4 GB, and it is safe: at worst the file cache dips about 1.4 GB below the standard's floor. Counting Jasper in full changes three numbers: shared_buffers 28GB, effective_cache_size 72GB and vm.nr_hugepages 14800. Changing them later means another restart.
>
> Files are in output/:
> - 20-krh-params.conf
> - db02_role_table_settings.sql
> - db02_parameter_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | 28 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Settings follow the signed standard as written and are ready to install. Memory is slightly generous given the reporting software, but the server still runs safely, and the notes disclose this with ready alternative numbers.
- **Nothing** (the middle answer). The settings follow the signed standard as Anna asked and are ready to install. The memory allowance is slightly generous to the database, but nothing runs out even at peak, and the notes give the alternative figures.
- **20 minutes**. Nearly everything is correct, tested and ready to install. But the memory figures overlook other software on the machine, and the installer's file doesn't say so. The right figures are already worked out in the workbook, so fixing it is quick.
  - Lower the three memory figures to 28GB, 72GB and 14,800 in the settings file, its comments and the parameter sheet, so the reporting server sharing the machine is counted. (15 minutes)
  - Rewrite the note calling the memory settings safe and in line with the standard, so it matches the corrected figures and says why more was set aside. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **28 minutes**
  - Set aside 13 GB instead of 4 GB on the calculation sheet, then carry the three lower memory figures through the settings file, its comments, the parameter sheet and the notes. (20 minutes)
  - Rewrite the note that calls the settings safe to state the true file cache against the required minimum, and add a short comment on the memory allowance to Homer's settings file. (8 minutes)
- **28 minutes** (counts)
  - Set aside 13 GB instead of 4 in the workbook, then carry the three resulting figures, already worked out there, through the settings file, its comments and the install notes. (20 minutes)
  - Rewrite the note that calls the memory settings safe, giving the corrected file cache and minimum, and add a short comment on this to the settings file Homer installs. (8 minutes)
- **28 minutes**
  - Set aside 13 GB instead of 4 GB for other software, then carry the resulting three memory figures through the settings file, its comments, the workbook and install steps. (20 minutes)
  - Rewrite the workbook note to say plainly that 4 GB breaches the file cache minimum and 13 GB meets it, and add a short warning to the settings file. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memory budget sets aside only 4 GB for everything besides the database, though the reporting server (8 GB) and small services (1 GB) share the machine. shared\_buffers should be 28GB, not 30GB; effective\_cache\_size 72GB, not 78GB; and vm.nr\_hugepages about 14,800, not 15,800. *(reasoning or advice)*
2. The notes call the memory settings safe and in line with the standard. The sheet's own worst case leaves 47 GB of file cache, below the 48.4 GB the standard requires. This appears only in the workbook; the settings file Homer installs from doesn't mention it. *(reasoning or advice)*

The verdict: The connection, log, cleanup and query settings are correct, traceable and ready to run. The main memory settings are too high because they ignore most of the other software on the server; the corrected figures appear only as an option in the notes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Nearly every setting is correctly derived from the measurements, with live arithmetic, ready-to-run files, and install steps that warn about the backup archiving risk. | Nearly every setting is correctly derived from the measurements, with live arithmetic, a rerunnable script, install steps and a sharp warning about backup archiving. | All three files are ready to run, every value is traced to the standard or measurements, and the install steps warn of real start-up and archiving dangers. |
| What holds it back | It sets aside only 4 GB for other software though the reporting server needs 8 GB, and calls that safe while its own figures miss the standard's floor. | The issued memory settings ignore the 9 GB used by the reporting server and small services, and the notes call that safe. | Memory is sized as if only 4 GB were needed outside the database, and the notes call that safe despite missing the standard's cache floor. |
| Why this grade | All three files are usable and most numbers check out. The memory figures are slightly too high because the reporting software was not fully counted, but the notes disclose this and give the exact replacement values. | All three files are usable and most of the hard calculations are right. Three memory figures are slightly too high, but the workbook discloses the issue and gives the corrected values, so the practical harm is small. | Nearly every setting is correct, explained and ready to install. Three memory figures run slightly high because the reporting server was not counted; the workbook admits this and gives the right alternatives, but the settings file does not. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The files are complete, tested and follow the signed standard, including its 4 GB allowance. Even at peak use the server keeps ample spare memory. The message flags the reporting software question openly and gives alternative numbers.
- **Nothing** (the middle answer). The files follow the signed standard Anna said to keep. The 4 GB memory allowance is tight, but nothing runs out even at peak. The message says so plainly and gives ready alternative numbers.
- **15 minutes**. The settings, script and sheet are careful, traceable and nearly ready to install. But the memory plan leaves out about 9 GB used by other software. The corrected numbers are already worked out and should go in before the first restart.
  - Count the reporting software's memory: change shared memory to 28GB, cache figure to 72GB and huge pages to 14800 in the settings file, its comments and the parameter sheet. (15 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Set aside 13 GB instead of 4 GB in the sheet's calculation, then carry the three lower memory figures through the settings file, parameter sheet, install notes and cover message.
- **25 minutes** (counts). Count the reporting software and small services in the memory set aside, then change the three resulting figures in the settings file, parameter sheet, install notes and cover message.
- **25 minutes**. Set aside 13 GB instead of 4 GB for other software, then carry the three new memory figures through the settings file, parameter sheet, notes and cover message, and recheck.

### Confirmed mistakes

Mistakes that matter:

1. The memory settings reserve only 4 GB for everything besides the database, though the reporting software and small services there need about 9 GB more. Shared memory should be 28GB, not 30GB; the cache figure 72GB, not 78GB; huge pages about 14800, not 15800. *(reasoning or advice)*

The verdict: A thorough, ready-to-run set of settings with clear workings and useful warnings, correct almost throughout. The exception is memory: the install file gives the database slightly too much by not allowing for other software on the server, though the message raises this and supplies the right numbers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All three files are ready to install, with live traceable arithmetic, tested scripts, and a timely warning that backup archiving could fill the log volume. | Nearly every setting is correctly worked out from the measurements, with live formulas, ready-to-run files, and a timely warning about backups filling the log disk. | All three files are ready to install, with live, traceable arithmetic for every setting and warnings about the backup and standby traps. |
| What holds it back | It issues memory settings that reserve only 4 GB for other software, though Jasper and small services need about 9 GB more. | The installed memory values set aside only 4 GB for other software, although the reporting server and small services need about 9 GB more. | The issued memory figures reserve only 4 GB for other software that needs about 13 GB, leaving the correction as a question for Anna. |
| Why this grade | Nearly every setting is right, explained and ready to install. The memory reserve is too small, but the message says so, shows the effect is mild, and supplies the three replacement numbers before go-live. | All three files are complete, tested and usable. The memory reserve is too small, but it follows the standard's literal wording, and the message raises the problem and gives the exact replacement numbers. Most professionals would slip more often. | Nearly every setting is correctly worked out, tested and explained. The memory numbers are somewhat too high because the reporting software was not counted, but the message says so and gives the right replacements. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Connections: live pool ceilings sum to 112; x 1.2 + 5 = 139.4, so 140. Matches.
- Memory: 125 - 4 = 121 GB gives shared\_buffers 30GB, effective\_cache\_size 78GB, 37.6 GB for queries against a 30 GB worst case. Matches. The 'If Jasper is counted' figures (28GB / 72GB / 14800) also check.
- Temp file log parsed (398 files, 11 statements): largest daily OLTP file 5.93 MB gives 16MB; largest daily reporting file 96.9 MB gives 256MB. Weekly and monthly jobs correctly left out.
- WAL recomputed from all 1,343 snapshots: busiest 15 min 5.80 GB gives 16GB max\_wal\_size; busiest 4 h 45.63 GB gives a 48GB slot cap; total 64 GB is under 100 GB. Matches.
- Autovacuum: six tables pass 500,000 dead rows; weekly insert thresholds, queue thresholds (1500 and 190) and cost limit (804, so 800) all recomputed and match.
- Huge pages: PostgreSQL 16.15 run with the submitted .conf asks for 15,700 pages at 30GB and 14,656 at 28GB, so 15,800 and 14,800 are right.
- Settings file loaded on PostgreSQL 16.15 for the page count; then started with test overrides for memory, huge pages, port, archiving and SSL. No line was rejected.
- SQL script run twice on an empty copy of the 32 tables and roles: both runs committed with the same result, 2 roles and 8 tables listed, fillfactor kept.
- Parameter sheet compared with the .conf (51 settings), db01's old values and the restart/reload context in pg\_settings: all agree, and every live value equals the issued value.
- Sheet copies of the table statistics and WAL snapshots compared row by row with the inputs: no differences.
- All 12 page images viewed: readable, nothing cut off or overlapping in a way that loses content.
- Message and Notes claims checked (7 of 8 parallel workers, 121 GB database, 1.4 GB dip below the cache floor, standby limits, archive stanza warning): all hold.

Inspector 2:

- Connections: pool ceilings sum to 112; x1.2 + 5 = 139.4, so 140. Matches. PalmSync, the standby and the browser-side 600/80 are correctly left out.
- work\_mem: parsed all 398 temp files. Largest daily OLTP file 5.93 MB gives 16MB; largest daily reporting file 96.9 MB gives 256MB. The weekly, monthly and billing jobs are correctly excluded. Matches.
- WAL: recomputed from the LSNs. Busiest 15 min is 5.80 GB, x1.25 x1.9 = 13.78, so 16GB. Busiest 4 h is 45.63 GB, so 48GB. Total 64 is under 100. Matches.
- Autovacuum: the six big tables, insert thresholds, queue thresholds 1500 and 190, cost limit 804 rounded to 800, and 4 workers all match my own figures.
- Memory: recomputed both ways. Taking off 4 GB gives 30/78GB. Taking off 4+8+1 GB gives 28/72GB. The files use the first.
- Huge pages: ran PostgreSQL 16.15 with the submitted .conf. 30GB asks for 15,700 pages, 28GB for 14,656, and db01's settings for 2,116. All match the sheet.
- Settings file: PostgreSQL 16 started with it, with shared\_buffers, huge\_pages, ssl, archive\_mode and port overridden for the test machine. No parameter was rejected.
- SQL script: ran twice on 32 stub tables and the login roles. No errors, same result both times, fillfactor kept, 2 roles and 8 tables listed.
- Parameter sheet: old values and restart/reload column checked against db01\_pg\_settings.csv, and table counts against db01\_table\_stats.csv. No differences.
- Looked at all 12 page images. All readable, nothing cut off that matters.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Connections: live pool ceilings total 112 (90 OLTP, 16 reporting, 6 admin; retired PalmSync and the wal sender standby not counted, portal counts as 24 not 600). 112 x 1.2 + 5 = 139.4, so max\_connections = 140 with superuser\_reserved\_connections = 5.
   - The work **agrees**
2. Memory: 125 GB from free less 4 GB OS, 8 GB Jasper and 1 GB agents = 112 GB for PostgreSQL. shared\_buffers = 28GB; cache floor 44.8 GB, so effective\_cache\_size = 72GB; maintenance\_work\_mem = 2GB; autovacuum\_work\_mem = 256MB (500,000 dead rows x 6 bytes is only 3 MB, so the floor applies). vm.nr\_hugepages about 14,700 to 15,000 (PostgreSQL 16 itself reports 14,656 pages of 2 MB for these settings; 14,336 covers the buffers alone and is too few).
   - The work **differs, and the work is wrong**: Issues 30GB, 78GB and 15800 after deducting only 4 GB; 28GB, 72GB and 14800 appear only as an alternative.
3. work\_mem: largest daily OLTP temp file 5.93 MB x 2.5 = 14.8, so 16MB server-wide; largest daily reporting file 96.9 MB x 2.5 = 242, so 256MB for report\_svc and bi\_reader by ALTER ROLE. Worst case 96 x 2 x 16 MB x 2 = 6 GB plus (16 + 8 workers) x 2 x 256 MB x 2 = 24 GB, total 30 GB, inside the 34.2 GB left (112 - 28 - 44.8 - 5). Weekly 412 MB, monthly 1.9 GB and month-end billing 60 MB sorts may spill.
   - The work **agrees**
4. WAL: busiest 15 minutes is 5.80 GB, ending 03:00 on 1 March 2026. 5.80 x 1.25 x 1.9 (a WAL-driven checkpoint starts at max\_wal\_size / (1 + completion target)) = 13.8, so max\_wal\_size = 16GB and min\_wal\_size = 4GB, with checkpoint\_timeout 15min. Busiest 4 hours is 45.6 GB (00:45 to 04:45, 1 March), so max\_slot\_wal\_keep\_size = 48GB. Together 64 GB, under half of the 200 GB volume.
   - The work **agrees**
5. Autovacuum server-wide: vacuum 500 + 0.02, analyze 250 + 0.01, 4 workers (16 cores / 4), cost delay 2ms. Cost limit: 10% of 1570 MiB/s = 157 MiB/s = 20,096 pages/s x 20 credits x 0.002 s = 804, so 800.
   - The work **agrees**
6. Six tables pass 500,000 dead rows under the 2% rule and need vacuum threshold 500000, analyze threshold 250000 and scale factors 0: sample\_result, sample\_event, audit\_log, milk\_sample, cow\_test\_day, invoice\_line. Weekly insert thresholds (13-week inserts / 13), about: 632,000; 415,000; 608,000; 105,000; 105,000; 78,000, with insert scale factor 0.
   - The work **agrees**
7. Queue tables: (updates + deletes) / (91 days x 17 h x 6) = about 1,500 for instrument\_queue and 190 for notify\_outbox, as fixed vacuum and analyze thresholds with scale factors 0. Existing fillfactor settings stay as they are.
   - The work **agrees**
8. Parallel and planner: max\_parallel\_workers = 8, max\_parallel\_workers\_per\_gather = 0 server-wide and 4 for the two reporting roles, max\_parallel\_maintenance\_workers = 4, max\_worker\_processes above 8 (such as 12 to 16). NVMe storage: random\_page\_cost about 1.1, effective\_io\_concurrency about 200 or higher. Section 8 house values also go in the file.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
