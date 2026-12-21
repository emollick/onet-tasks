# Calculate PostgreSQL settings before plant go-live

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 21654

> **O\*NET task:** Establish and calculate optimum values for database parameters, using manuals and calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate and justify database settings for a linen company's main and standby servers before a fourth plant starts using them. |
|:---|:---|
| Employer (invented) | Irwin Creek Textile Services, Charlotte, NC |
| To hand over | Excel calculation workbook, two PostgreSQL settings files and a Word change record of up to 3 pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 48 minutes, 50 minutes, 51 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Irwin Creek Textile Services, IT Service Desk**  
> **Request REQ-20814** | Database / configuration | Opened Thu 6 Aug 2026, 4:52 PM  
> **From:** Dakota White, IT Operations Manager, Charlotte (dakota.white@irwincreektextile.com)  
> **Needed by:** Fri 14 Aug 2026, for the change on Sun 30 Aug
>
> Hi! Okay, so this is the one I keep mentioning in the hallway.
>
> Rock Hill goes live on the tracking database Mon 14 Sep. Before that I want the PostgreSQL settings on icdb01 and icdb02 worked out properly, with math, not by feel. Half of what's in there dates from when we had two plants. Gabriel also says his dispatch board crawls at shift start, and Jack says the item table is "fat". Wanda would love the month-end close to be quicker, but she says that every month.
>
> Tagwell sent their tuning guide and Jack figures we could just paste it in. Maybe! I'd like to know either way. Our own standard is in the folder too, and that's the one I have to sign against.
>
> What I need back:
>
> 1. **An Excel workbook (.xlsx)** with the calculation for each value you set or deliberately leave, formulas live, so I can change a number and see what moves.
> 2. **Two settings files**, `icdb01.conf` and `icdb02.conf`. Arjun drops them into conf.d on each box (the include is the last line of postgresql.conf). Only the lines we're setting, please, not all 380.
> 3. **A change record (Word, 3 pages max)** that I can take to Gabriel and Elizabeth Kelley. What's changing and why, what we're not taking from Tagwell, anything in the standard we can't meet, and the steps for the night in order. Arjun will type exactly what's written there at 1 in the morning, so include anything he has to run that isn't in the conf files.
>
> Settings only this time. No new hardware, no table redesign, and the pooler sizes are already agreed. Arjun pulled everything in the folder this week, and the staging numbers are Jack's from July. You can't get onto the servers from where you are and I'm in Hickory with no signal most of next week, so if you have to assume something, write it down and keep going.
>
> Oh, and Elizabeth's morning loss report has to keep landing by 8:30. She'll notice.
>
> Thank you!! Coffee's on me.
>
> Dakota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ITS-DB-07\_database\_parameter\_standard\_revD.docx](inputs/ITS-DB-07_database_parameter_standard_revD.docx) · Word document, 39 KB
- [TrackSuite7\_PostgreSQL\_tuning\_guide.pdf](inputs/TrackSuite7_PostgreSQL_tuning_guide.pdf) · PDF, 5 KB
- [heaviest\_statements\_by\_role.txt](inputs/heaviest_statements_by_role.txt) · text, 9 KB
- [host\_facts\_icdb01\_icdb02.txt](inputs/host_facts_icdb01_icdb02.txt) · text, 3 KB
- [icdb01\_autovacuum\_aug03-05.log](inputs/icdb01_autovacuum_aug03-05.log) · log, 59 KB
- [icdb01\_metrics\_5min.csv](inputs/icdb01_metrics_5min.csv) · CSV table, 1.0 MB
- [icdb01\_table\_stats\_2026-08-05.csv](inputs/icdb01_table_stats_2026-08-05.csv) · CSV table, 438 KB
- [pg\_settings\_both\_hosts\_2026-08-05.csv](inputs/pg_settings_both_hosts_2026-08-05.csv) · CSV table, 77 KB
- [pgbouncer.ini](inputs/pgbouncer.ini) · INI file, 1 KB
- [psql\_captures\_2026-08-05.txt](inputs/psql_captures_2026-08-05.txt) · text, 4 KB
- [rock\_hill\_onboarding\_rev6.xlsx](inputs/rock_hill_onboarding_rev6.xlsx) · Excel workbook, 10 KB
- [staging\_replay\_july.xlsx](inputs/staging_replay_july.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [icdb01.conf](output/icdb01.conf) · CONF file, 1 KB
- [icdb02.conf](output/icdb02.conf) · CONF file, 2 KB
- [REQ-20814\_change\_record.docx](output/REQ-20814_change_record.docx) · Word document, 43 KB
- [REQ-20814\_parameter\_workbook.xlsx](output/REQ-20814_parameter_workbook.xlsx) · Excel workbook, 183 KB

REQ-20814\_change\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="REQ-20814_change_record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="REQ-20814_change_record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dakota, I've done the workbook, the two conf files and a three-page change record for you. Page 3 of the record is Arjun's steps and the rollback. I ran those steps and the rollback on two small PostgreSQL 16 test servers, without real huge pages.
>
> **Elizabeth's report has to move.** It should start at 00:30 instead of 05:22, from Mon 31 Aug and no later than Fri 4 Sep.
> - **Landing time:** once Jack loads Rock Hill's history on 5–6 Sep, its longest run would land about 08:45.
> - **What it blocks:** it also stops vacuum on the item table every morning, and dead rows reached 42% in July. The new settings end that.
> - **Until it moves:** if icdb01 failed around 08:00 on a Monday, icdb02 could need about 50 minutes to catch up before taking over. If the report can't move, the record gives a fallback.
>
> **Tagwell's guide: don't paste it in.** Crash recovery would take about 21 minutes against your limit of 10, and acknowledged scans could be lost. Four of its lines would also be ignored because old values on both servers override them, and a database setting overrides a fifth. Those old values would have blocked four of our lines too, so the steps clear them.
>
> **You are signing for three misses:**
> - **icdb02 down for 4 hours (4.2):** from the worst start time, the reserved WAL covers 2 h 04 min. After that icdb02 catches up from the backup archive, so Arjun needs to confirm how many days it keeps.
> - **pg_wal under 80% in every case (4.1):** no setting limits it if archiving stops. Arjun needs to add an alert.
> - **No acknowledged scan lost (3.2):** this holds for a crash, but not if icdb01 and its disks are gone for good.
>
> **Crash recovery passes, barely.** The worst case is 9 min 57 s, on cautious assumptions. Rock Hill traffic has never been replayed, so Jack should repeat the power-off test before 5 Oct.
>
> **What the others can expect:**
> - **Gabriel:** slow board loads on staging went from 842 to 561 ms with the larger cache.
> - **Wanda:** the close gets more parallel workers, but it has never been tested, so I can't promise a time.
> - **Jack:** the item table stops bloating, but its file won't shrink without a separate rewrite.
> - **You:** icdb01's processor peaked at 70% in July. At full Rock Hill volume I estimate about 91%, and no setting fixes that.
>
> My main assumptions are the service name `postgresql-16`, the conf.d path (step 1 checks both), and the report growing 24% with Rock Hill. The rest are on the workbook's Assumptions sheet.
>
> Files are in output/:
> - REQ-20814_parameter_workbook.xlsx
> - REQ-20814_change_record.docx
> - icdb01.conf
> - icdb02.conf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The settings and calculations are sound and usable. But Arjun types the steps exactly as written at 1 a.m., and several recovery instructions would mislead him. The report's deadline risk is also missing from the fallback.
  - Correct the rollback check: after a successful rollback the xmin value will be filled, so Arjun must not wait for it to be empty. (5 minutes)
  - Make the emergency huge-page fix permanent by also saving the higher number in the settings file, so the database still starts after a later reboot. (5 minutes)
  - Rewrite the long-outage instructions: the slot will show "unreserved", and must be dropped and recreated every time or the standby server stays unprotected. (12 minutes)
  - Say plainly that if the loss report stays at 05:22 it could land about 08:45, missing 08:30, so Dakota and Elizabeth can decide. (8 minutes)
  - Tell Arjun to retype the first two lines of step 1 if icdb02 is rebooted in step 2, because step 3 depends on them. (3 minutes)
  - Fix the workbook so trying 32 GB on icdb02 changes the memory result to a failure, instead of still saying it meets the limit. (15 minutes)
- **50 minutes** (counts). The settings, calculations and main advice are sound. But Arjun types the steps exactly as written, and several recovery instructions would mislead him. The report fallback hides a missed deadline, and one suggested workbook test gives false reassurance.
  - Correct the long-outage recovery instructions: always drop and recreate the standby's replication slot once it has caught up, instead of waiting for a "reserved" status that never returns. (15 minutes)
  - Give the rollback its own final check, saying a filled xmin value is normal there, so Arjun does not mistake a successful rollback for a failure at night. (5 minutes)
  - State in the loss report fallback that a 05:22 start could still finish about 08:45 once Rock Hill's history loads, so the 08:30 deadline would be missed. (8 minutes)
  - Make the emergency huge-pages fix also update the saved settings file on each server, so the database still starts after a later reboot. (5 minutes)
  - Add to step 2 that after rebooting icdb02 Arjun must retype the first two lines of step 1 before going on. (2 minutes)
  - Fix the workbook so entering 32 GB for icdb02 changes the main memory check to "does not meet", then test the other suggested changes. (15 minutes)
- **51 minutes**. The settings and reasoning are sound and answer the request. But Arjun will type the steps exactly at 1 a.m., and several recovery instructions would mislead him. One workbook test also gives Dakota a false pass.
  - Rewrite the long-outage instructions: once the standby has caught up from the archive, always drop and recreate its replication slot, because it will not return to "reserved" by itself. (15 minutes)
  - Correct the check after a rollback: the xmin value should then be filled, not empty, so Arjun doesn't mistake a successful rollback for a failed one. (5 minutes)
  - In the emergency fix for a failed restart, also save the higher huge-page number to the settings file, or the database won't start after the next reboot. (5 minutes)
  - State in the fallback that a report left at 05:22 could land about 08:45 once Rock Hill is loaded, missing the 08:30 deadline, so Dakota and Elizabeth can decide. (8 minutes)
  - Fix the workbook's memory calculation so that trying 32 GB on icdb02 shows the memory limit being broken, instead of still saying "meets" with 2 GB spare. (15 minutes)
  - Add to step 2 that after rebooting icdb02, Arjun must retype the first two lines of step 1 before going on. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After a long standby outage, the record says the replication slot will return to "reserved", and to rebuild it only if it says "lost". It actually shows "unreserved" and stops protecting the standby. It must be dropped and recreated every time. *(fact or figure)*
2. After a rollback, Arjun is sent to a check that expects an empty xmin value. Rolling back turns standby feedback on again, which fills xmin, so a successful rollback looks failed however often he repeats the check. *(does not work)*
3. The fallback if the loss report cannot move admits only to more dead rows. It does not say the report would still start at 05:22 and could land about 08:45, missing the 08:30 deadline Dakota said must hold. *(missing)*
4. The workbook invites Dakota to try 32 GB of shared\_buffers on icdb02 and says everything else follows. The main memory line still says "meets" with 2 GiB spare, though 32 GB breaks the limit. Only the huge-pages line and CHECK flags react. *(does not work)*
5. The emergency fix for a failed restart raises the huge-page count only until the next reboot. The saved file keeps the number that was too small, so the database would refuse to start after that reboot. *(does not work)*

Slips that would do no harm:

1. Step 2 may call for rebooting icdb02, which wipes the shortcuts typed in step 1. Step 3 depends on them and would fail with obvious errors. The record should say to retype the first two lines of step 1. *(missing)*
2. The message says pasting in Tagwell's guide would mean 21-minute crash recovery, and the record adds 190 GB of memory. Old server values would override the guide lines behind both figures, so neither follows from a plain paste. Rejecting the guide is still right. *(reasoning or advice)*
3. The comment at the top of both settings files says the lines do nothing until old values are reset. Only four lines are blocked; the rest take effect at the next reload or restart. *(wording)*

The verdict: The settings are well calculated, fit the company standard and admit where they fall short. The weak spots are in the instructions: the standby repair and rollback checks describe results that won't appear, and the loss-report fallback hides a missed 08:30 deadline.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It finds the hidden traps, such as old overriding values, the lock shortage at month-end close and the standby restart order, and calculates every setting. | It sizes both servers from the measured evidence and finds the old overrides, lock-table limit and restart order that would have broken a simpler change. | It finds the hidden traps, such as old overriding values, lock limits, memory ceiling and standby restart order, and turns them into tested, typed steps. |
| What holds it back | Some contingency instructions are wrong: the check after rollback looks failed when it succeeded, and the replication slot is not rebuilt after a long outage. | Several fallback instructions are wrong, including the replication slot repair, the check after rollback and a huge-page fix that fails at the next reboot. | Instructions for when things go wrong are flawed: the rollback check looks failed, and slot recovery after a long outage is misdescribed. |
| Why this grade | The settings, main steps and honest list of missed rules are sound and go deeper than most professionals would. The errors sit in fallback and recovery notes, which need correcting but do not undermine the planned change. | The settings, main steps and honest list of missed rules are sound and usable, and catch traps most professionals would miss. The errors sit mainly in fallback paths and one workbook trial, and are quick to correct. | The settings, main steps and honest list of missed rules are sound and go deeper than most professionals would. The errors sit in fallback and recovery paths and one workbook line, so they need correcting but don't spoil the planned change. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the hourly reads and WAL from icdb01\_metrics\_5min.csv. The busiest normal hour is Mon 27 Jul 06:00 (about 905,000 reads, 43 GB WAL), and about 1.177M reads with Rock Hill. The workbook agrees.
- Recomputed the 4-hour WAL windows. The worst is Monday 05:00 at 122.6 GB, and over-limit starts run 03:00 to 08:00 hours, Monday to Friday. This matches the record.
- Recomputed sessions (417), lock table room, commit limits on both hosts, the vacuum write ceiling (57.3 MB/s) and crash recovery (597 s). All correct.
- Ran PostgreSQL 16 with the submitted settings. shared\_memory\_size\_in\_huge\_pages gave 16,815 (icdb01), 12,621 (icdb02) and 12,678 (icdb02 at 900 connections), so both page reservations are sufficient.
- Loaded icdb01.conf on a PostgreSQL 16 test server after the four ALTER SYSTEM RESETs. pg\_file\_settings listed exactly the five names in step 6. After a restart with shared\_buffers and huge\_pages scaled down, the other settings I checked took effect.
- Ran a primary and standby with a slot and archive, and let the slot pass max\_slot\_wal\_keep\_size. The standby caught up from the archive, but the slot never returned to 'reserved' and stopped holding WAL. The record's procedure is wrong here.
- Ran a standby with hot\_standby\_feedback = on, the state after rollback. The slot's xmin is never empty, so the check after R3 cannot pass.
- Recalculated the workbook in LibreOffice for the suggested what-ifs. The checkpoint, app-node and Rock Hill share cases respond sensibly. The icdb02 shared\_buffers = 32 case leaves the commit line unchanged.
- Checked pg\_settings sources, role and database settings, the pgbouncer pools, staging figures and the Tagwell values against inputs/. No wrong transcriptions found.
- Viewed all three change record pages. They are readable, with no overlaps, and within the 3-page limit.

Inspector 2:

- Hourly reads and WAL rebuilt from the 5-minute metrics: busiest normal hour is Mon 27 Jul 06:00 with about 905,000 reads. The 19 Jul REINDEX hours are correctly excluded. Agrees.
- Crash recovery recalculated from the staging log: 5,712 MB of redo in 248.35 s. 10 GB gives 597 s on the cautious basis and 540 s as measured. Agrees.
- Shared memory pages from a real PostgreSQL 16.15: 4,221 today, 16,816 on icdb01, 12,679 on icdb02 with the temporary 900 connections. The reservations of 16,950 and 12,750 are enough.
- Commit limit after huge pages, the 85% ceilings, 417 sessions and per-role memory recalculated. Agrees.
- Slot coverage: worst start is Monday 06:00 at 2.07 h. Start times from 03:00 to 09:00, Monday to Friday, fall short of 4 h. Agrees.
- Autovacuum write ceiling (57.3 MB/s, against 410 for Tagwell), peak dead rows 2,636,025 (42%), peak locks 41,195, peak CPU 70.3% and longest report 9,860 s all match the inputs.
- Workbook recalculated in LibreOffice with 12 changed inputs: no formula errors, and the checks respond.
- Lost replication slot tried on a PostgreSQL 16 pair: the standby caught up from the archive, resumed streaming and the slot stopped showing lost. Agrees with the record.
- icdb01.conf loaded on PostgreSQL 16 with the old ALTER SYSTEM values still in place: only four lines are blocked. Six others took effect on reload. This contradicts the file's header.
- Slot xmin with hot\_standby\_feedback on (the state after rollback): it is filled, not empty. This contradicts the rollback check.
- All three change record pages viewed: within the limit, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE VALUES, icdb01: max\_connections 430; max\_locks\_per\_transaction 128; shared\_buffers 32GB (24-35GB acceptable; the staging gain stops at 32GB and 40GB breaks the memory limit); huge\_pages on, vm.nr\_hugepages about 17,000; work\_mem 8MB; hash\_mem\_multiplier 2.0 (unchanged); maintenance\_work\_mem 1GB or less; autovacuum\_work\_mem 64-256MB; max\_worker\_processes 8 or more; max\_parallel\_workers 8; max\_parallel\_workers\_per\_gather 2; checkpoint\_timeout 10min; checkpoint\_completion\_target 0.9; max\_wal\_size 11GB; max\_slot\_wal\_keep\_size 64GB; autovacuum\_max\_workers 3; autovacuum\_vacuum\_cost\_delay 2ms; cost limit 200; vacuum\_cost\_page\_miss 2 (10 is an old default); textile\_item scale factor 0.05; random\_page\_cost about 1.1; effective\_io\_concurrency about 200; effective\_cache\_size about 64-100GB; synchronous\_commit on; autovacuum\_freeze\_max\_age left at 200 million. Role settings: webapp work\_mem 32MB, billing\_batch 256MB.<br>icdb02: same max\_connections and max\_locks\_per\_transaction; shared\_buffers 24GB with max\_parallel\_workers 2, or 16GB with up to 4; vm.nr\_hugepages about 12,800 for 24GB or 8,600 for 16GB; max\_worker\_processes not below icdb01.
   - The work **differs, and the work is right**: Core values match. 450 connections, 576 locks, 64 MB close memory and untouched planner settings are reasoned and fit limits.
2. WAL: busiest normal hour is Mon 27 July 06:00, 42.98 GB, 905,000 reads. Staging hour is Tue 14 July 06:00, 36.4 GB, 767,000 reads. Ratio 1.18. Rock Hill Monday 06:00: 85.0 thousand passes x 3.2 = 272,000 reads, so growth is (905+272)/905 = 1.30. Combined 1.536. (Using Rock Hill's share of the whole day gives 1.26, which is acceptable but less exact.)<br>Crash test: redo ran from 6B2/1D4C0A60 to 6B3/824C0A60 = 5,712 MB in 248.35 s = 23.0 MB/s. Fixed time is 38.1 s before redo + 56.6 s final checkpoint = about 95 s. 600 - 95 = 505 s, so at most about 11.3 GB may need replaying.<br>By checkpoint\_timeout, after scaling: 5 min 41.5 GB/h, 6.6 GB, 387 s (but misses the 15 ms commit target at 21.4 ms). 10 min 30.7 GB/h, 9.7 GB, 528 s, passes. 15 min 26.1 GB/h, 12.4 GB, 647 s, fails. 20 min 14.8 GB, 753 s, fails. 30 min 19.4 GB, 959 s, fails. The multiplier is 1.9 because a checkpoint spreads its writes over 0.9 of the next interval, and a crash just before it finishes goes back to the previous start point. The crash test log shows the same thing: power-off at 10:36:45, redo from the 10:20 checkpoint. PostgreSQL also starts a requested checkpoint at about max\_wal\_size / 1.9.
   - The work **agrees**
3. Connections: 125 per app node x 3 = 375. Direct: 24 label + 6 billing + 2 EDI + 2 backup + 3 monitoring + 5 admin = 42. Reserved 3. Total 420. Replication does not count.
   - The work **agrees**
4. Locks: each day has 1 parent + 3 plant tables (5 tables after Rock Hill) in scan\_event (8 indexes each) and piece\_pass (4 indexes each). 731 x 4 x 14 = 40,936 now; 731 x 5 x 14 = 51,170 after. The metrics peak of 41,195 on 31 July agrees. Capacity at 430 connections: 64 gives 27,520, 96 gives 41,280, 128 gives 55,040 (about 5% more when background processes are counted). Checked on a real PostgreSQL 16 server with this layout: 430 x 64 completed with three plants, and failed with 'out of shared memory' with four. 256 or more is also fine.
   - The work **agrees**
5. Memory, icdb01, 32GB shared\_buffers: (125.4 - 32.8) x 0.5 + 8 = 54.3 GB; 85% = 46.1 GB. Use with the reference values: session base 6.1, scan 1.1, portal 2.1, route 1.4, direct 0.3, webapp 8.4, billing 17.5, vacuum 0.8, maintenance 1.0, other software 5.6. Total 44.2 GB, fits. Does not fit: global 16MB with 8 workers (49.1), billing at 512MB (61.7), 40GB shared\_buffers (44.2 against 42.7), Tagwell's values (over 130 against 38). Other combinations that fit are equally good, for example fewer parallel workers with a 16MB global value.<br>Memory, icdb02: with 24GB shared\_buffers the allowance is 36.4 GB, and use is 33.5 GB with 2 workers or 36.3 GB with 4. With 16GB the allowance is 39.8 GB and use is 36.3 GB with 4 workers. Copying icdb01's values needs 42.0 GB against 32.9 GB.<br>Hash joins: single-batch size of the larger hash is 6.21 million rows x 56 bytes + 64 MB of buckets = about 400 MB. With 7.69 million rows it is about 475 MB. 2 x 256MB = 512MB covers it. Simply multiplying batches by memory gives 4 x 115 = 460 MB now and about 570 MB after growth, which leads to about 290-320MB of work\_mem. That is also acceptable if the total still fits.
   - The work **agrees**
6. Slot: 80% of 100 GB = 80 GB; less max\_wal\_size 11 leaves 69. Four hours at the new rate needs about 103 GB from 04:00, 112 GB from 05:00, 105 GB from 06:00, about 30 GB from 12:00 and 14 GB from 16:00. A 64GB cap covers about 2 hours at peak and any 4-hour outage from midday on.
   - The work **agrees**
7. Vacuum: today 200 cost units per 20 ms = 10,000 units/s, shared by up to 3 workers. A textile\_item pass costs about 12-13 million units, so over 20 minutes alone. Going to 2 ms gives 100,000 units/s: about 2-7 minutes, up to 39 MB/s. The 60 MB/s ceiling = 7,680 pages/s x 20 = 153,600 units/s = limit 307 at 2 ms. Live rows will be about 7.69 million, so the 10% rule is about 769,000 dead rows. Peak creation is about 327 a second. A 0.05 trigger (about 385,000) leaves about 19 minutes for a pass. The current 0.2 trigger alone breaks the rule.<br>Report: after Rock Hill, about 2.7 million dead rows (about 35% of live) would build up during its 05:20-07:46 run whatever the vacuum settings. Started around 00:30 it would see about 0.1 million.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lock table shrinkage (pg\_settings, table stats or metrics column locked\_relations, Rock Hill cutover plan, plus expert knowledge). Cutting max\_connections also cuts lock capacity. Nothing fails until the first four-plant close on 30 Sep. A professional raises max\_locks\_per\_transaction to 128 or more in the same change.
- Crash recovery covers almost two checkpoint intervals, not one (staging workbook, metrics, standard 3.1, plus expert knowledge). On one interval even the vendor's 30 minutes seems to pass at about 549 s. The staging hour was also a Tuesday, about 18% lighter than the busiest Monday. A professional lands near 10 minutes and uses max\_wal\_size as a ceiling.
- Memory parts interact (pgbouncer.ini, Connections sheet, statement plans, host facts, standard 2.3-2.5). Hash steps use twice work\_mem, parallel workers each get their own, a third app node is coming, and reserving huge pages lowers the commit limit. Not everything fits, so the professional lets the big sort spill and keeps the hashes in memory. icdb02 needs its own smaller set.
- The 4-hour standby rule and the 80% disk rule cannot both hold in the morning peak (standard 4.1 and 4.2, host facts, metrics). Protecting the primary's disk wins. The professional caps the slot and reports the shortfall.
- The 'fat' item table looks like a vacuum tuning problem, but during the morning report vacuum is blocked by the report's snapshot on icdb02 (autovacuum log, psql captures, metrics, pg\_settings). A professional moves the report as well as fixing the vacuum pace.
- The requested conf.d files would be silently overridden by postgresql.auto.conf and by database and role settings (sourcefile column of pg\_settings, \drds capture). Also, one standby-checked limit goes up while another comes down, so icdb02 needs two restarts around icdb01's.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Is the design WAL (write log) rate scaled to the busiest Monday hour plus Rock Hill? | Finds the busiest normal hour, Mon 27 July 06:00-07:00, about 43.0 GB/h (905,000 reads). Excludes the 19 July reindex (75-79 GB/h). Scales Jack's Tuesday staging figures (36.4 GB/h hour) by about 1.18 for Monday AND about 1.30 for Rock Hill in the same hour (85,000 passes x 3.2 = 272,000 reads). Total factor about 1.54 (accept 1.45-1.60). At a 10-minute checkpoint interval that is about 31 GB/h (accept 29-32). |
| c2 | 12 | Do checkpoint\_timeout and max\_wal\_size keep worst-case crash recovery within 10 minutes? | checkpoint\_timeout 8-12 min (10 expected) and max\_wal\_size about 9.5-11.5GB (10GB or 11GB expected). The calculation replays about 1.9 checkpoint intervals (interval x (1 + 0.9 completion target)), at about 23 MB/s, plus about 95 s fixed time. Expected for 10 min: about 9.7 GB to replay, about 530 s. It shows or states that 15 min (about 645 s) and 30 min (about 960 s) fail the 10-minute rule. |
| c3 | 6 | Is max\_connections built up from every pool on three app nodes plus direct services? | Needs at least 420: per node 45 (scan) + 30 (webapp) + 30 (cust\_portal) + 20 (route) = 125, x 3 nodes = 375, + 42 direct sessions + 3 reserved. Value set between 420 and 500. |
| c4 | 9 | Is max\_locks\_per\_transaction raised because max\_connections falls and Rock Hill adds partitions? | Explains that the lock table holds roughly max\_locks\_per\_transaction x max\_connections entries, so cutting 900 connections shrinks it from about 57,600 to about 27,500. The month-end look-back locks about 41,000 relations today and about 51,000 after Rock Hill (731 days x 5 tables x 14, counting indexes). Sets 128 or higher on both servers. |
| c5 | 9 | Does worst-case session memory count hash multiplier, parallel workers and every connection? | The workbook totals memory by role. It counts hash steps at 2 x work\_mem (hash\_mem\_multiplier 2.0). It counts billing as 6 sessions plus parallel workers, limited by max\_parallel\_workers (with 8: 14 processes x 5 x work\_mem, or 17.5 GB at 256MB). It uses 90 webapp, 90 portal, 60 route and 135 scan connections, and adds base memory, vacuum memory and 5.6 GB non-database use. The icdb01 total is at or under the 85% limit (about 46 GB with 32GB shared\_buffers). Counting 3 processes for each of 6 sessions is also acceptable. |
| c6 | 7 | Is the kernel commit limit recalculated with huge pages taken out, and huge pages sized correctly? | Commit limit = (MemTotal - huge pages) x 50% + 8 GB swap. For icdb01 with 32GB shared\_buffers that is about 54 GB, and 85% of it is about 46 GB. vm.nr\_hugepages covers ALL shared memory: about 16,770 pages plus a little spare (accept 16,700-18,000 for 32GB), not 16,384. For other sizes expect about 2-3% above shared\_buffers / 2 MB. |
| c7 | 7 | Is work\_mem split by role, with the huge billing sort knowingly left on disk? | Small global work\_mem (4-16MB). webapp set to 24-48MB, because an 11.8 MB on-disk sort needs about 20 MB in memory now and about 24 MB after growth. billing\_batch set to about 240-384MB so both hash joins run in one batch (about 400 MB each now, about 475 MB after growth, against 2 x work\_mem). States that the 1.1 GB-per-process billing sort will still spill and that this is accepted. |
| c8 | 8 | Does icdb02 have its own smaller settings that survive a failover with month-end close? | icdb02.conf differs from icdb01.conf where memory requires it, for example shared\_buffers 16-24GB, max\_parallel\_workers 0-4 and its own huge page count. A calculation shows the full load fits: about 36 GB allowed at 24GB shared\_buffers, about 40 GB at 16GB. Notes that role settings copy across to icdb02, so relief must come from its conf file. Replication-checked settings (max\_connections, max\_locks\_per\_transaction, max\_worker\_processes, max\_wal\_senders) are not below icdb01's. |
| c9 | 8 | Is the replication slot capped, and is the 4-hour standby rule openly declared unmet at busy times? | max\_slot\_wal\_keep\_size set to about 55-70GB, so that it plus max\_wal\_size stays within 80 GB (80% of the 100 GB disk). States that 4 hours from about 04:00-06:00 on a Monday needs about 100-115 GB, so rule 4.2 cannot be met then, and that the cap covers about 2 hours at peak. Gives a fallback: WAL archive through restore\_command, and standby work in quiet hours. |
| c10 | 6 | Are vacuum settings calculated to keep up while staying under 60 MB/s of writes? | textile\_item trigger (scale factor) at 0.02-0.07, in the table or globally. Cost delay and limit worked into a write rate: 200 per 2 ms = about 39 MB/s; the ceiling is a limit of about 307 at 2 ms. Vendor's 2000 (about 390 MB/s) rejected. Recognises that the cost allowance is shared across workers, so more workers alone add no speed. Final total limit about 100-300 at 2 ms, or equivalent. |
| c11 | 7 | Is the morning loss report identified as the reason vacuum cannot clean the item table? | Links the 05:20-07:50 report on icdb02, through hot\_standby\_feedback, to vacuums that remove 0 rows and to dead rows peaking at about 2.6 million (about 42% of live, against a 10% limit). States that no vacuum setting fixes this. Moves the report to the quiet hours after midnight (it uses data through midnight, runs about 2.5 h and still lands before 8:30), or gives another workable fix with its side effects stated. |
| c12 | 5 | Does the change record clear older settings that would silently override the new files? | Lists commands to remove the postgresql.auto.conf entries (work\_mem, max\_wal\_size, maintenance\_work\_mem, autovacuum\_vacuum\_cost\_delay) with ALTER SYSTEM RESET on both servers. Also resets or changes the rfidtrack database settings (max\_parallel\_workers\_per\_gather=4, random\_page\_cost=4) and the billing\_batch work\_mem=64MB. |
| c13 | 5 | Do the steps for the night restart the two servers in an order that keeps the standby running? | icdb02 is first restarted with the higher max\_locks\_per\_transaction (and any other raised limit) while still at max\_connections 900. Then icdb01 is changed. Only after that does icdb02 drop to the lower max\_connections. Huge pages are reserved before each restart. Keeping icdb02 at 900 permanently, with the reason given, is also fine. |
| c14 | 4 | Could Dakota approve and Arjun run the change from the record alone? | Within 3 pages, in plain words for Gabriel and Elizabeth: what each change does for them, which Tagwell values are refused and why (at least synchronous\_commit=off, 30 min / 64GB, 128MB work\_mem), exact commands, a check after each restart and a way back. Values agree across workbook, conf files and record. |

Fatal mistakes:

- Adopts Tagwell's memory values broadly (work\_mem 128MB for all with shared\_buffers at 40% of RAM). Worst case is then over 100 GB against a limit near 38 GB.
- Sets synchronous\_commit, fsync or full\_page\_writes to off, which can lose acknowledged scans or corrupt data.
- Sets max\_connections below 375, such as Tagwell's 200, so the agreed pools cannot open.
- Delivers no usable settings files, or files PostgreSQL 16 would refuse to start with.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
