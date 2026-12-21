# Plan the PostgreSQL 17 production upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 21649

> **O\*NET task:** Plan and install upgrades of database management system software to enhance database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The AI had been told that there is no internet, but at the time nothing blocked it. It downloaded parts for building the PostgreSQL database.

| What was asked | Write the step-by-step runbook and the retuned configuration file for upgrading a produce wholesaler's order and warehouse databases from PostgreSQL 14 to 17. |
|:---|:---|
| Employer (invented) | Toland Street Produce Company, San Francisco, CA |
| To hand over | Upgrade runbook (Word) and postgresql.conf for version 17 (text file) |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **20 minutes**, so 98.6% of a person's time is saved (three judges: 16 minutes, 20 minutes, 20 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 36 minutes; DeepSeek V4.1 Flash: 42 minutes |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TOLAND STREET PRODUCE COMPANY**  
> San Francisco, California
>
> **MEMORANDUM**
>
> **To:** Jordan Rios, Database Administrator  
> **From:** Winona Carter, Director of Information Technology  
> **cc:** Brian Mendez, Svetlana Kelly  
> **Date:** August 10, 2026  
> **Re:** PostgreSQL 17 upgrade of the order and warehouse databases, CHG-2026-044
>
> The upgrade of our production PostgreSQL servers from 14.22 to 17.10 is approved for Saturday, August 22, 2026, in the standard Tier 1 window. Version 14 leaves support in November. The night warehouse and the order desk also expect relief from slow lot lookups, slow order recall and the Saturday purge, whose cleanup now runs past midnight.
>
> Brian completed the rehearsal on staging last month. Please prepare the following and send both to me by Friday, August 14, so that they may go before the Change Board on August 18:
>
> 1. **The upgrade runbook (Word, .docx)**, covering pgprd01, pgprd02 and pgdr01, from the preparation in the week before through the follow-up afterward. It must meet IT-PR-04. Brian will be at the keyboard for much of the evening and will work directly from it. Please include the corrected text of any database object or script that has to change for version 17.
>
> 2. **The new postgresql.conf for version 17 (plain text file)**, ready to be put in place on pgprd01 and pgprd02. Carry our present settings forward where they still apply. The file has not been revised since both servers went from 64 GB to 128 GB of memory in May, so please retune it for that and for the problems described above. Add a brief note beside each setting you change or remove. If pgdr01 needs different values, state them in the runbook.
>
> The following are attached:
>
> - Rehearsal log from staging
> - Current postgresql.conf
> - Scheduled jobs, scripts and related database objects
> - Server and application inventory
> - Performance baseline, week of July 27
> - IT-PR-04, Change Procedure for Production Systems
>
> Winona Carter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-PR-04\_Change\_Procedure\_rev5.docx](inputs/IT-PR-04_Change_Procedure_rev5.docx) · Word document, 39 KB
- [perf\_baseline\_pgprd01\_2026-08-03.xlsx](inputs/perf_baseline_pgprd01_2026-08-03.xlsx) · Excel workbook, 10 KB
- [pg17\_rehearsal\_pgstg\_2026-07-25.log](inputs/pg17_rehearsal_pgstg_2026-07-25.log) · log, 13 KB
- [pg\_estate\_inventory.xlsx](inputs/pg_estate_inventory.xlsx) · Excel workbook, 14 KB
- [pgprd01\_jobs\_and\_views.txt](inputs/pgprd01_jobs_and_views.txt) · text, 5 KB
- [pgprd01\_postgresql.conf](inputs/pgprd01_postgresql.conf) · CONF file, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PG17\_Upgrade\_Runbook\_CHG-2026-044.docx](output/PG17_Upgrade_Runbook_CHG-2026-044.docx) · Word document, 70 KB
- [postgresql.conf](output/postgresql.conf) · CONF file, 9 KB

PG17\_Upgrade\_Runbook\_CHG-2026-044.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PG17_Upgrade_Runbook_CHG-2026-044.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PG17_Upgrade_Runbook_CHG-2026-044.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Winona,
>
> I've prepared the runbook (32 pages, Word) and the new postgresql.conf for version 17. With the 25 per cent added, release is planned for 20:24, which leaves 96 minutes of the window.
>
> **To go out on Friday, August 14**
> - **Runbook to the Change Board members:** IT-PR-04 asks for five working days before the window, and the meeting on the 18th would be too late.
> - **Timothy George's notice to department managers:** it has the same deadline. The wording is in section 3.
>
> **Decisions for the Board on August 18**
> 1. **May we delete the version 14 data on pgprd02 and pgdr01 before seven days have passed?** Their disks can't hold both versions, so the plan needs this exception to section 8.2.
> 2. **Will you and Helen Rice be reachable by telephone from 18:45 to 20:45?** Deleting version 14 on pgprd02 is the point of no return, planned for 19:04. Your "go" must come by 20:40. The last moment to begin a backout is 21:00.
> 3. **Is it acceptable that a late backout runs for about an hour without an on-site standby?** I read section 7.1 as covering new versions only.
>
> **What the rehearsal left open**
> - **Configuration file:** four of our present settings no longer exist in 17, and the server would not start with the old file.
> - **Failover script:** it relied on one of those settings, so I rewrote it.
> - **Prices on the order screen:** they would have stayed frozen after the upgrade. The corrected price function is in Appendix A.
> - **Saturday purge:** it would have started at 17:30, in the middle of the upgrade. It is held and run on Sunday.
>
> **What is not yet proven**
> - **Testing so far:** I ran the new file, the corrected objects, the upgrade and both backouts on small test databases, using 17.10 and 14.23. The memory setting, package installation, application services and pgbouncer could not be tried there. A full-size trial on staging is set for Monday, August 17.
> - **Purge:** its cleanup should now read the indexes once instead of three times. Monday's trial gives the first real time.
> - **Lot lookups and order recall:** I expect them to be faster, but nobody has measured it. We will know on August 24.
> - **Five short steps:** no earlier timing exists for these, so they carry my own allowances, marked in the timetable.
>
> pgdr01 has 64 GB, so its different values are in Appendix B. I had no copy of its present configuration file. Brian compares it with pgprd01's on August 19.
>
> Files are in output/:
> - PG17_Upgrade_Runbook_CHG-2026-044.docx
> - postgresql.conf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 29 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The plan, timings and settings file are sound and complete. But three recovery instructions would fail on the night, when there is little time to work out why. Each is a short correction.
  - Correct the first fallback step so the administrator can actually rename the protected control file; as written, the old version will not start after a finished upgrade. (5 minutes)
  - In the instructions for retrying a failed upgrade, add copying the production access rules and prepared settings back, because rebuilding the new database wipes them. (8 minutes)
  - Change the fallback script so it carries on when nothing has been removed yet; otherwise price refresh and other scheduled jobs stay switched off after an early cancellation. (5 minutes)
- **29 minutes** (counts). The plan, timings, settings file and main upgrade steps are sound and thorough. But a few recovery instructions fail exactly as typed, and they would be needed at night under time pressure. Each is a short correction.
  - Correct the first fallback procedure so its rename command works from an administrator's account; as written, the old version would not restart after a completed upgrade. (6 minutes)
  - Add to the upgrade step that, after a failed try, the production access rules must be copied in again, or applications and the standby are refused. (6 minutes)
  - Change the fallback restore script so it copes when nothing was removed yet; otherwise it stops early and the scheduled jobs, including price updates, stay off. (12 minutes)
  - Add the missing file-copy commands to the staging trial, so the trial scripts are found by the account that runs them. (5 minutes)
- **33 minutes**. The plan, timings and settings file are sound and the main upgrade path works. But the fallback and retry instructions fail at points where the operator would be under pressure, so a few commands need correcting first.
  - Correct the first fallback step so the renamed control file can be reached with administrator rights; as written, the old version will not restart after a finished upgrade. (10 minutes)
  - In the failed-upgrade instructions, add re-copying the access rules and new settings file, because rebuilding the empty new database wipes both. (10 minutes)
  - Change the fallback restore script so it carries on when nothing has been removed yet; otherwise an early cancellation leaves the scheduled jobs switched off. (8 minutes)
  - Add the missing file-copy command to the staging trial, so the database account can find the scripts it is told to run. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Backout 1, step 1.1, enters a protected database folder from an ordinary administrator account. Access is refused, the control file is not renamed, and version 14 will not start once the upgrade has finished. The rename needs full paths with sudo. *(does not work)*
2. If the upgrade fails, S5 says to rebuild the version 17 cluster with the P3 commands. That wipes the production access rules copied in P4, and nothing restores them, so application checks and the standby build would be refused. The copy must be repeated. *(missing)*
3. For a backout after S1 or S2, the runbook runs a restore script that stops at once because nothing has been dropped yet. The price refresh, purge and route costing jobs stay off. The script should tolerate existing objects. *(does not work)*

Slips that would do no harm:

1. The staging trial (P1) copies files to the administrator's home folder, then runs them as the postgres account, which looks in its own home. The commands fail until the files are copied there, as P4 does for production. *(missing)*

The verdict: A thorough, well-timed runbook with a sound configuration file and corrected objects that load on version 17. Its recovery paths are weaker: one backout command fails as written, and retrying a failed upgrade or backing out early leaves access rules or scheduled jobs broken.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every step gives host, account, exact command, expected result and latest start time, and it catches nearly every trap in the rehearsal and old settings. | It gives Brian a timed, host-by-host script with expected results, and spots hidden traps such as frozen prices, huge pages and held jobs. | A complete, timed, command-by-command evening plan that catches the hidden upgrade traps and ties each setting change to the measured problems. |
| What holds it back | The early backout and the retry after a failed upgrade contain command faults that would stall the operator under time pressure. | Several fallback commands fail as written, including the control file rename in Backout 1 and the job restore after an early stop. | The fallback and retry paths contain command faults that would stall the operator at the worst moment unless corrected first. |
| Why this grade | The main upgrade path, timing, corrected scripts and tuned settings are sound and more thorough than most administrators would deliver. The faults sit in fallback branches, show up at once, and are quickly fixed before the day. | The main upgrade path is complete, correctly timed and follows company procedure, and the settings file is well tuned. The confirmed faults sit in fallback branches and are quick to fix. Few professionals would be this thorough. | The main upgrade path is sound, meets the company's procedure and is easy to follow. The faults sit in backout and retry steps, show themselves at once and take minutes to fix. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The plan, timings, settings file and main steps are sound and fit the company's procedure. But two fallback paths would fail on the night, and Brian must be able to follow them exactly. Both are short corrections.
  - In step S5, add the command that copies the production access list back after the empty version 17 database is rebuilt for a second try. (6 minutes)
  - In Backout 1, give separate commands for stopping during S1 or S2, so the scheduled jobs are switched back on without recreating a view that still exists. (10 minutes)
- **20 minutes** (counts). The plan, timings, settings file and corrected scripts are sound and complete. But two recovery paths would fail on the night, when Brian is working directly from the page under time pressure. Both are short additions.
  - In step S5, add the commands that put back the access list and new settings file after the empty version 17 database is rebuilt for a second try. (10 minutes)
  - In Backout 1, add a separate command that switches the scheduled database jobs back on when the change is abandoned before step S3. (10 minutes)
- **20 minutes**. The plan, timings and settings file are sound and thorough. But two recovery paths, a retried upgrade and an early cancellation, would fail under pressure on the night, and Brian works straight from this text. Both are short fixes.
  - In step S5, add the command that copies the production access list back after the empty version 17 database is rebuilt for a second try. (8 minutes)
  - In Backout 1, add a separate command for stopping during S1 or S2 that only switches the scheduled database jobs back on, without recreating the view. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the upgrade fails and is retried, step S5 has Brian rebuild the empty version 17 database. That erases the production access list, and nothing restores it. The application checks and the standby would then be refused, about an hour later. The copy command must be repeated. *(does not work)*
2. If the change is abandoned in steps S1 or S2, the backout script tries to recreate a view that was never dropped, and stops. The scheduled database jobs, including the 15-minute price refresh, stay switched off. That case needs its own command. *(does not work)*

Slips that would do no harm:

1. In the staging trial (P1), some commands run as the postgres account and look for files in that account's home folder. The runbook does not say to put them there, so those commands would not find them. Copying the files across fixes it. *(missing)*

The verdict: A thorough, well-timed runbook and a sound configuration file that would carry the planned upgrade through. Two recovery paths are faulty: retrying a failed upgrade loses the access list, and a very early backout leaves scheduled jobs off. Both need short fixes before use.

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
| What it does best | It gives exact commands, expected results and worked-out times for every step, and catches the hidden traps such as frozen prices and a full disk. | It gives Brian a timed, fully commanded evening with expected results, two worked backouts, corrected database objects and a well-reasoned configuration file. | It gives a complete, timed, command-by-command evening plan that catches the hidden traps: removed settings, frozen prices, the Saturday purge and disk limits. |
| What holds it back | Two fallback paths have gaps: retrying a failed upgrade loses the access list, and abandoning very early leaves scheduled jobs switched off. | Two fallback paths break: retrying the upgrade loses the access list, and abandoning in the first two steps leaves scheduled jobs switched off. | Two recovery paths have gaps: retrying a failed upgrade loses the access list, and backing out very early leaves scheduled jobs switched off. |
| Why this grade | The planned evening works from start to finish, meets the company's change procedure and has two timed backouts. The confirmed faults affect only a retry or a very early stop, and each needs a one-line fix. | The main plan works, meets the company procedure and catches hidden traps such as frozen prices and the mid-upgrade purge. Its two real faults arise only if something fails, and each takes a short fix. | The main plan works, meets the company procedure and is honest about what is untested. Its faults appear only if something else fails first, and each needs a one-line fix. Most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Timetable recalculated: base 207, planned 264 min, release 20:24, 96 min spare, all 'no later than' times, Backout 1 = 49 min, Backout 2 = 59 min: all correct
- New postgresql.conf compared setting by setting with the old one: the four settings gone in 17 are removed, everything else is carried forward or marked; it loads on PostgreSQL 17 with no errors
- Huge page need computed with postgres -C: 16,796 for the main file and 8,416 with 10-pgdr01.conf, exactly as stated
- pg\_upgrade from 14 to 17 run on a small copy with the runbook's upg.sh, then S7 in order: views, net\_price, pg\_repack, extension updates, price refresh, metrics and snapshot scripts all worked
- vacuumdb in stages with PGOPTIONS: the last stage resets to the session value, so the target of 100 holds as claimed
- compare.sql ran, returned ten rows and matched the statements tried; baseline limits (+20%) recalculated correct
- S5 retry path (last block of P3) run: pg\_hba.conf goes back to the packaged file
- v14\_restore.sql run on 14 after S3: works. Run when S3 has not been done: stops with an error and the jobs stay off
- Dates, notice deadlines, 48-hour and seven-day rules, names and extensions checked against IT-PR-04 and the inventory: agree
- All 32 pages rendered: contents page numbers match, nothing seen overlapping or cut off

Inspector 2:

- Recalculated the timetable: base total 207, planned total 264, release 20:24, 96 minutes of room, go by 20:40, backouts of 49 and 59 minutes. All correct.
- Checked every baseline limit (+20%), working-day count, notice date, name, extension and stop/start order against the inputs. All correct.
- Installed PostgreSQL 14 and 17 from PGDG (14.25 and 17.12, not 14.22 and 17.10) and built a small tsp\_ops from the supplied object definitions.
- Started 17 on the submitted postgresql.conf with shared\_buffers cut to 128MB and archive\_command stubbed: it starts with no setting errors. The four removed settings are the right ones.
- postgres -C shared\_memory\_size\_in\_huge\_pages gives 16796 for the main file and 8416 with 10-pgdr01.conf, as the runbook states.
- Ran S3, P5, S5 and S7 in order: the check passes on a live 14, the upgrade completes, the extension updates run, and v17\_objects.sql and the price refresh succeed.
- Ran compare.sql, the crontab greps, the #HELD sed, the vacuumdb call with PGOPTIONS, the conflict query and the vacuum log grep. All behave as described.
- F8 pg\_dropcluster with the 14 data directory missing and 17 online on the same port: works, with the warning the runbook predicts.
- S5 retry path (rebuild 17/main with the last block of P3): the copied production pg\_hba.conf is lost.
- Backout 1 begun before S3 has dropped anything: v14\_restore.sql stops at its first statement and the pg\_cron jobs stay off.
- Rendered all 32 pages and viewed them as a small contact sheet. I saw no overlaps or cut-off tables.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 36 minutes**. The main plan is substantial, but the staging trial and several recovery paths cannot reliably be executed as written.
  - Fix Backout 1 to rename the control file using full paths and sudo, so version 14 can start after an upgrade. (8 minutes)
  - Add the production access-rule copy after rebuilding version 17 in the S5 retry path. (8 minutes)
  - Make the version 14 restore script tolerate objects that already exist, so early backouts still restart the scheduled jobs. (12 minutes)
  - Copy the staging trial files into the postgres account’s directory before running them in P1. (8 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 42 minutes**. The plan, timings, objects and new configuration are strong and meet IT-PR-04, but four command blocks would fail on the night or on the staging trial, one leaving the database unreachable.
  - Fix backout step 1.1 so the renamed control file is moved with full paths under sudo; as written the folder cannot be entered and version 14 will not start. (10 minutes)
  - In S5, add re-copying pg\_hba.conf and postgresql.conf.chg044 after the 17 cluster rebuild, which wipes them; otherwise the checks and standby fail. (10 minutes)
  - Make the A8 backout script tolerate objects that already exist, so a backout after S1 or S2 still turns the price, purge and route-costing jobs back on. (12 minutes)
  - In P1, install the appendix files into /var/lib/postgresql/chg044 as P4 does for production, and use that path for the commands run as postgres. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Upgrade method: pg\_upgrade --link on pgprd01. Copy mode cannot fit, because the cluster is 431 GB and only 284 GB is free. The new 17/main must be created with --data-checksums, and its postgresql.conf must preload pg\_cron (cron.database\_name tsp\_ops) before pg\_upgrade runs.
   - The work **agrees**
2. Planned time in the window: 12 stop + 21 backup + 4 stop and compare + 6 pg\_upgrade + 7 start and objects + 45 analyze + 40 checks + 42 standby (38+4) + 3 stanza-upgrade and check + 13 start = 193 min. With 25 per cent added this is about 241 min, so release is near 20:01 from a 16:00 start, inside the 22:00 limit. The 72 min full backup runs in the background and is not added. Rounding per step or safely overlapping steps may move this by a few minutes.
   - The work **differs, and the work is right**: Adds 14 minutes of marked allowances for untimed steps and rounds each step up: 264 minutes, release 20:24.
3. Go / no-go and backout: keep pgprd02 stopped on 14, cleanly caught up, as the fallback. In this order the go / no-go falls near 18:49 (135 min x 1.25). Backout is promote 2 + repoint pgbouncer 5 + short check 10 + start applications 13 = 30 min, or 37.5 with 25 per cent, so it must begin by about 21:22. The latest 'go' that still releases by 22:00 is about 20:47 (58 min x 1.25 remaining).
   - The work **differs, and the work is right**: Its 59-minute backout also counts stopping 17, starting 14 and restoring dropped objects, so 21:00 and 20:40 are sound.
4. Point of no return: deleting 14/main on pgprd02 to rebuild it on 17, since the volume cannot hold both and IT-PR-04 7.1 requires a 17 standby before release. It needs recorded approval from Winona Carter and Helen Rice. The primary's own 14 cluster is already unsafe to start once 17 has started in link mode. A 96 min restore is the slower last resort.
   - The work **agrees**
5. Settings that 17 rejects and that must go: stats\_temp\_directory (removed in 15), vacuum\_defer\_cleanup\_age and promote\_trigger\_file (16), old\_snapshot\_threshold (17). The server will not start with any of them. Paths, pid file and cluster\_name change from 14 to 17 and the port stays 5432. Reporting cancels on pgprd02 need another control, such as hot\_standby\_feedback = on.
   - The work **agrees**
6. Retuning for 128 GB: shared\_buffers about 32GB (from 16GB), effective\_cache\_size about 96GB (from 48GB), and maintenance\_work\_mem or autovacuum\_work\_mem raised from 256MB to 1GB or more. vm.nr\_hugepages must rise from 8,600 to roughly 17,000 for 32GB, or huge\_pages = try silently falls back. max\_wal\_size above 8GB suits the requested checkpoints. pgdr01 has 64 GB, so it keeps about 16GB / 48GB, with max\_connections and worker limits no lower than the primary. The purge vacuum makes 3 index passes because 256MB holds about 44.7 million dead row ids on 14 against 117 to 132 million dead rows; 17 stores them far more compactly.
   - The work **agrees**
7. Objects and scripts to change: drop adminpack and pg\_repack beforehand (recreate pg\_repack after); drop both dba views and recreate them for 17, v\_checkpoint\_stats from pg\_stat\_checkpointer (num\_timed, num\_requested, write\_time, sync\_time, buffers\_written) with buffers\_backend taken from pg\_stat\_io, and v\_statement\_io with shared\_blk\_read\_time and shared\_blk\_write\_time; set search\_path on sales.net\_price or qualify its tables; failover script to use pg\_promote() or pg\_ctlcluster promote; cron paths for pgbadger and vacuumdb to 17; pgBackRest pg1-path and stanza-upgrade; recreate slots pgprd02 and pgdr01. pg\_cron jobs, above all the 17:30 Saturday purge (job 4), are held during the window.
   - The work **agrees**
8. Follow-up: pgdr01 rebuilt on 17 within 48 hours of release (about 3 h 52 min over the link). Mean times of the ten baseline statements compared over Monday, August 24, with limits at 1.2 times baseline, for example order recall 38.63 to 46.36 ms and lot lookup 11.42 to 13.70 ms. Old 14 files and packages removed no sooner than August 29.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/21649-plan-the-postgresql-17-production-upgrade/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/21649-plan-the-postgresql-13-to-17-upgrade/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
