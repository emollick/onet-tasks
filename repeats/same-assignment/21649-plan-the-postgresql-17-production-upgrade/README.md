# Plan the PostgreSQL 17 production upgrade

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 21649 of [Database Administrators](../../../jobs/15-computing-and-math/15-1242.00-database-administrators/README.md)

> **O\*NET task:** Plan and install upgrades of database management system software to enhance database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The AI had been told that there is no internet, but at the time nothing blocked it. It downloaded parts for building the PostgreSQL database.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1242.00-database-administrators/21649-everyday-plan-the-postgresql-17-production-upgrade/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Write the step-by-step runbook and the retuned configuration file for upgrading a produce wholesaler's order and warehouse databases from PostgreSQL 14 to 17. |
|:---|:---|
| Employer (invented) | Toland Street Produce Company, San Francisco, CA |
| To hand over | Upgrade runbook (Word) and postgresql.conf for version 17 (text file) |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **38 minutes**, so 97.4% of a person's time is saved (three judges: 28 minutes, 38 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [CHG-2026-044\_PostgreSQL17\_Upgrade\_Runbook.docx](output/CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx) · Word document, 70 KB
- [postgresql.conf](output/postgresql.conf) · CONF file, 10 KB

CHG-2026-044\_PostgreSQL17\_Upgrade\_Runbook.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Winona,
>
> I've prepared the runbook and the version 17 `postgresql.conf`. The plan releases users at 20:15 on August 22, with the 25 per cent included, which leaves 105 minutes in the window.
>
> **Needed on Friday, August 14**
> - The runbook has to go to the Change Board that day to meet the five-working-day rule.
> - Timothy has to send the first notice to department managers. The text is in section 7.
>
> **Decisions for the Board**
> 1. **An exception to 8.2 for pgprd02 and pgdr01.** Their disks cannot hold both versions, so the version 14 files must be deleted before each rebuild instead of being kept seven days. The final version 14 backup stays until about September 13.
> 2. **No on-site standby at first if we back out.** Users would return to version 14 on pgprd02 alone, and pgprd01 would be rebuilt as its standby that evening. I read 7.1 as applying only to the release of the new version.
> 3. **That week's purge moves to Sunday, August 23, 14:30.** At its usual 17:30 it would run in the middle of the upgrade.
>
> **The evening**
> - The go / no-go is at 18:51. The latest "go" is 20:45, and a backout must begin by 21:00.
> - After you and Helen approve, pgprd02 is rebuilt, and from then on there is no way back within the window.
> - pgdr01 follows on Sunday. It still has 64 GB, so its separate values are in Appendix B.
>
> **What is not yet proven**
> - **The new settings have never run on version 17.** Brian's rehearsal used the packaged settings. I could check the file only on version 16, where it loads without errors. The database objects and the failover script also ran there on a small test copy with stand-ins for the version 17 views. A staging trial on Monday, August 17, must pass before we go ahead.
> - **I can't promise a figure for the slow lookups or the purge.** The purge cleanup should need one pass over the indexes instead of three. Monday, August 24, is the first comparison with the baseline.
> - **The present failover script would not work on version 17.** The corrected one is in Appendix A and is also tried on staging on August 17.
> - **I assumed the `customer` table is in the `sales` schema.** The runbook checks this before the price function is changed.
>
> Files are in output/:
> - CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx
> - postgresql.conf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The upgrade plan, timings, corrected scripts and settings file are sound and usable. But the last-resort backout leaves production without scheduled backups or a spare copy, and the person at the keyboard will follow it literally.
  - Finish the last-resort backout: add the commands that switch scheduled backups back on, take a fresh backup and rebuild both standby servers. (25 minutes)
  - Correct the early-abandonment instruction so only the first restore command is skipped and the removed pg\_repack maintenance tool is put back. (3 minutes)
- **38 minutes** (counts). The upgrade plan, timings, settings file and corrected scripts are sound and usable. But the last-resort way back leaves production without scheduled backups or a spare copy, and a colleague may have to follow it alone.
  - Finish the last-resort way back: add the commands that switch scheduled backups on again and bring both standby servers back as copies of the main one. (30 minutes)
  - Correct the early-abandon instruction so only the first restore command is skipped and the pg\_repack maintenance tool is put back. (4 minutes)
  - Lengthen the log search in the staging trial and Sunday's purge check so it shows how long the cleanup took. (4 minutes)
- **45 minutes**. The main upgrade plan, timings, settings file and normal fallback are sound and detailed enough to follow. But the last-resort fallback would leave production without scheduled backups or a spare copy, and two small instructions are wrong.
  - Finish the last-resort backout: add the commands to switch scheduled backups back on and bring both spare servers back as copies of the restored main server. (35 minutes)
  - Correct the early-abandonment instruction so only the first restore command is skipped and the pg\_repack maintenance tool is put back. (4 minutes)
  - Lengthen the log search in the staging trial and in Sunday's purge check so it shows how long the cleanup took. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The last-resort backout, restoring the old version to the main server, stops too early. It never switches the scheduled backups back on or brings back either standby server, so production would run with no scheduled backups and no spare copy. *(missing)*
2. The command meant to show how long the purge cleanup took prints only 8 lines, and the elapsed time comes further down the log entry. The staging trial and Sunday's purge check will not show the promised figure; about 20 lines are needed. *(does not work)*

Slips that would do no harm:

1. If the upgrade is abandoned before step 3, the runbook says to skip two restore commands. Only the first should be skipped. The second puts back the pg\_repack maintenance tool, removed days earlier, so the old version would return without it. *(reasoning or advice)*
2. The memory note says 300 connections use at most 10 GB. The 32 MB limit applies to each sort or hash within a query, not to each connection, so use can go higher. The setting itself is reasonable. *(fact or figure)*

The verdict: A thorough, well-timed runbook and a sound settings file that a second administrator could follow through the main upgrade. The weak spots are the last-resort backout, which leaves production without scheduled backups or standbys, and a purge timing check that cannot show the time.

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
| What it does best | Turns every rehearsal failure and company rule into a timed, command-by-command evening plan that the second administrator could run alone. | It turns every rehearsal failure into a tested fix and a timed, command-by-command plan that keeps an untouched old server as the way back. | A second administrator could run the whole evening from it, with full commands, expected results, correct timings and a working main backout. |
| What holds it back | The last-resort restore plan ends without restarting scheduled backups or rebuilding either standby server. | The last-resort restore path ends without switching scheduled backups back on or bringing back either standby server. | The last-resort restore stops before scheduled backups and the two standby servers are brought back. |
| Why this grade | It catches traps most would miss, such as disk space, the broken failover script and frozen prices, and its timings add up. The gaps sit in a rarely used fallback and one log check, both easily fixed. | The main upgrade, timings, approvals and normal way back are sound and usable at the keyboard. The gaps sit in a rarely used reserve path and a log check, both quickly fixed before the Board meets. | It catches nearly every trap in the files, fixes the broken database objects, retunes memory sensibly and meets the company's change rules. The confirmed faults sit in a rarely used fallback and a log check, and are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Schedule arithmetic: every step x 1.25 rounded up, total 193 -> 255 min, release 20:15, last go 20:45, backouts A 49 / B 59 / C 164 min. All correct.
- Submitted postgresql.conf loaded in PostgreSQL 17 (17.12; shared\_buffers and max\_wal\_size lowered to start on the test machine). No rejected settings; the four removed settings are handled correctly.
- Huge pages from 'postgres -C shared\_memory\_size\_in\_huge\_pages' with the submitted files: 16796 for pgprd01/02 and 8416 with the pgdr01 override. Both fit 17100 and 8600.
- Setting-by-setting comparison of the old and new conf: every changed, added or removed setting carries a note.
- Ran P5, P6 and steps 3 to 6 on a 14 -> 17 pair with matching views, function, matview and extensions, using upg.sh with --link. The check passed on the live server, and the upgrade, extension updates, A.1, A.2, both metric scripts and the matview refresh all worked.
- PGOPTIONS default\_statistics\_target=100 with vacuumdb --analyze-in-stages: the stage SET/RESET commands behave as the runbook relies on.
- A.3 failover script on a 17 standby: promoted correctly, and refused to act on a primary. A.6 and A.7 ran correctly.
- pg\_dropcluster 14 main after a link upgrade: 14 removed, 17 data still readable.
- Purge-cleanup log check (grep -A8) run against a real 17 autovacuum log entry: the elapsed line is not shown.
- Baseline x 1.2 limits, dates, contacts, notices, IT-PR-04 clauses, backup retention to September 13 and the 48-hour limit for pgdr01: all agree with the inputs.
- Rendered all 23 pages: contents page numbers are right, with no overlap or cut-off text.

Inspector 2:

- Schedule recalculated: each duration +25% rounded up, 193 timed / 255 planned minutes, release 20:15, latest go 20:45 (74 min), backouts 49/59/164 min with latest starts. All correct.
- Application check sub-times, 20% incident limits, the September 13 backup expiry, pgdr01's 290+5 min and the 7-day rule date: all correct.
- postgresql.conf compared line by line with the 14 file: every changed, added or removed setting is noted. The four removed names are each rejected by a real PostgreSQL 17.
- Huge pages measured on PostgreSQL 17 with the submitted file: 16,796 (runbook says about 16,800, limit 17,100). With the pgdr01 override: 8,416 (about 8,400, limit 8,600).
- Built a small 14 cluster with the supplied views, function, materialized view and extensions, then ran P5, P6 (live --check), and steps 3, 4, 5 and 6 with the runbook's own commands. All gave the expected results.
- A.1 and A.2 load on 17. Both metric scripts insert rows and the concurrent refresh succeeds.
- A.6 comparison query run against all ten baseline statements: all ten matched.
- A.3 failover script and A.7 repl.sql run on a streaming 17 standby: it showed as streaming, was promoted, and a second run was refused safely.
- A.4 crontab compared with the original: only the two version paths change.
- IT-PR-04 sections 3 to 9 checked against the runbook: required parts present, exceptions to 8.2 and 7.1 put to the Board.
- Backout paths A, B and C traced command by command: B holds together. Gaps found in C and one wrong instruction in A.
- All 23 pages rendered and contact sheets of pages 1 to 8 and 17 to 23 viewed: no overlaps or cut-off text. Contents page numbers match.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Upgrade method: pg\_upgrade --link on pgprd01. Copy mode cannot fit, because the cluster is 431 GB and only 284 GB is free. The new 17/main must be created with --data-checksums, and its postgresql.conf must preload pg\_cron (cron.database\_name tsp\_ops) before pg\_upgrade runs.
   - The work **agrees**
2. Planned time in the window: 12 stop + 21 backup + 4 stop and compare + 6 pg\_upgrade + 7 start and objects + 45 analyze + 40 checks + 42 standby (38+4) + 3 stanza-upgrade and check + 13 start = 193 min. With 25 per cent added this is about 241 min, so release is near 20:01 from a 16:00 start, inside the 22:00 limit. The 72 min full backup runs in the background and is not added. Rounding per step or safely overlapping steps may move this by a few minutes.
   - The work **differs, and the work is right**: Same 193 minutes. Rounding each step up and reserving 10 minutes for the decision gives 20:15, still inside the window.
3. Go / no-go and backout: keep pgprd02 stopped on 14, cleanly caught up, as the fallback. In this order the go / no-go falls near 18:49 (135 min x 1.25). Backout is promote 2 + repoint pgbouncer 5 + short check 10 + start applications 13 = 30 min, or 37.5 with 25 per cent, so it must begin by about 21:22. The latest 'go' that still releases by 22:00 is about 20:47 (58 min x 1.25 remaining).
   - The work **differs, and the work is right**: It also counts stopping 17, starting 14 and restoring views and jobs: 59 minutes, so 21:00 is the safer limit.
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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
