# Plan the lab database server move

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21661

> **O\*NET task:** Analyze information to determine, recommend, and plan installation of a new system or modification of an existing system.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full change plan for moving a testing lab's database to a new server in one Sunday outage, with method, date, preparation, timed commands and a way back. |
|:---|:---|
| Employer (invented) | Reems Creek Analytical, Asheville, NC |
| To hand over | Word change plan (CHG-2026-07) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **35 minutes**, so 95.8% of a person's time is saved (three judges: 25 minutes, 35 minutes, 45 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 1 hour 55 minutes; GPT-6.1 Terra: 2 hours 40 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Tyler Armstrong  
> **From:** Sven Collins  
> **Date:** Thu 10 Dec 2026  
> **Subject:** LIMS database meeting, notes and your action item
>
> There: Carlos, Keisha, Joshua, Jamal, me.
>
> **Agreed**
>
> - The LIMS database moves from lims-db1 (Postgres 12) to lims-db2 (Postgres 17). The version is settled.
> - It has to be live before the insurance form goes back on Friday 26 Feb. They won't cover an unsupported database.
> - One outage, on a Sunday, starting at 14:00 once the micro reads are in. 8 hours at most, start to finish.
> - A full hour of that is for Cheyenne to check the system before everyone else is let in.
> - No gap in the temperature record. Joshua has auditors in January.
> - lims-db1 stays untouched for 30 days afterwards.
> - Not part of this: app changes, the Django upgrade, more hardware.
>
> **Action: Tyler to write the change plan, CHG-2026-07**
>
> Word document, same layout as CHG-2025-03. It needs:
>
> - How we move the data, and why not the other ways. Jamal timed three.
> - The date, and a backup date.
> - Everything to fix or set up beforehand, with who and by when. Include the new server's settings and jobs, and a list of every machine that connects and what changes on it.
> - The run sheet for the day, with times and the actual commands. You and Jamal will work straight from it.
> - When we decide go or no-go, and how we go back.
> - What happens afterwards.
>
> Carlos approves it on Tuesday. He will read the first page. Jamal will read all of it.
>
> Send me the .docx by end of Monday.
>
> Sven
>
> **Attached**
>
> - `lims-db1_inventory.txt`
> - `lims-db1_config.txt`
> - `lims-db1_cron_and_scripts.txt`
> - `trial_runs_nov-dec.txt`
> - `lims_db_connections.xlsx`
> - `lab_calendar_dec-feb.xlsx`
> - `CHG-2025-03_app_server_move.docx`
> - `RE_lims-db2_is_ready.eml`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-2025-03\_app\_server\_move.docx](inputs/CHG-2025-03_app_server_move.docx) · Word document, 39 KB
- [RE\_lims-db2\_is\_ready.eml](inputs/RE_lims-db2_is_ready.eml) · email, 2 KB
- [lab\_calendar\_dec-feb.xlsx](inputs/lab_calendar_dec-feb.xlsx) · Excel workbook, 9 KB
- [lims-db1\_config.txt](inputs/lims-db1_config.txt) · text, 2 KB
- [lims-db1\_cron\_and\_scripts.txt](inputs/lims-db1_cron_and_scripts.txt) · text, 2 KB
- [lims-db1\_inventory.txt](inputs/lims-db1_inventory.txt) · text, 9 KB
- [lims\_db\_connections.xlsx](inputs/lims_db_connections.xlsx) · Excel workbook, 8 KB
- [trial\_runs\_nov-dec.txt](inputs/trial_runs_nov-dec.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-2026-07\_lims\_database\_move.docx](output/CHG-2026-07_lims_database_move.docx) · Word document, 54 KB

CHG-2026-07\_lims\_database\_move.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG-2026-07_lims_database_move.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHG-2026-07_lims_database_move.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sven,
>
> The change plan, CHG-2026-07, is ready for Carlos. It's 13 pages in the CHG-2025-03 layout, and the first page has what he needs to decide.
>
> - **Date:** Sunday 17 January at 14:00, with staff back in at about 21:00 and 22:00 as the limit. The lab is closed that Monday.
> - **Backup date:** Sunday 14 February. It's the only other Sunday that works before the form is due.
> - **Method:** Jamal's trial C. We copy the 2015–2024 results in early January and the rest on the day. The other two ways he timed would take more than 8 hours.
> - **Going back:** this takes about 30 minutes, which is an estimate. It's possible until about 20:50, just before staff are let in.
>
> **What I need from you**
> 1. **Approval on Tuesday.** Work starts Wednesday 16 December because Jamal is away from the 19th to 3 January.
> 2. **The insurance form.** One password has to stay in the old md5 format until mid 2027. It belongs to the temperature gateway, whose sealed box can't use the newer kind. I've put you down to tell the insurer.
> 3. **People's time.** Nobody has been asked yet:
>    - Tyler and Jamal: a practice run on Saturday 9 January, and short checks from home on MLK Day.
>    - Cheyenne: 19:30 to 20:30 on the 17th, after her morning reads. Jonathan is away that weekend, so she has no stand-in.
>
> **For Joshua, before the auditors come:** the temperature table has about 1.47 million new rows this year. 22 probes reading every 5 minutes should give about 2.17 million. There may be a simple reason, such as probes added mid-year, but he should find out.
>
> **Not yet proven**
> - I tried the main database commands and the new settings on a small PostgreSQL 16 test copy, not on version 17 or your servers. The practice run is the real test.
> - Jamal should check the firewall, DNS and service commands against the actual machines.
> - The plan assumes the LIMS web page can be limited to one PC during Cheyenne's check. That gets tested on 13 January.
> - The phone numbers are from last year's plan and need checking. Joshua's is missing.
>
> The plan is in `output/CHG-2026-07_lims_database_move.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 2 |
| Without it | 40 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The plan is thorough, fits the outage limit and can be followed on the day. But its first page wrongly promises a safe return after the temperature readings may have moved, and two fallback instructions would fail as written.
  - Correct the promise that going back loses nothing until 20:50: either stop going back once the temperature box is switched at 20:35, or add steps to copy its readings back. (20 minutes)
  - Fix the instruction for an old year that has changed: show which year, how to replace it, and what Sunday's start check should then accept. (15 minutes)
  - Add the command that deletes the half-filled database on the new server before the early copy is repeated for the backup date. (5 minutes)
- **40 minutes** (counts). The plan is thorough, fits the time limits and can nearly be followed as written. But its promise of a safe way back could leave a gap in the temperature record, and two fallback steps would fail.
  - Correct the promise that going back loses nothing until 20:50: either end it when the temperature box switches at 20:35, or add a step copying its readings back. (20 minutes)
  - Change the check for edits to old years so it names the year changed and can pass once that year is recopied, and add the recopying commands. (15 minutes)
  - Add the command that deletes the half-filled database on the new server before the early copy is repeated for the backup date. (5 minutes)
- **70 minutes**. The plan is thorough and the main route works. But its way back can leave a gap in the temperature record auditors will inspect, while page one tells the approver nothing is lost. The fallback instructions also fail as written.
  - Add a step that copies temperature readings back to the old server if the move is reversed after 20:35, and correct the "nothing is lost" promises, including on page one. (30 minutes)
  - For the backup date, add the command that deletes the half-filled database on the new server before the early copy is repeated. (10 minutes)
  - Fix the check for changed old years so it shows which year changed and no longer cancels Sunday after that year has been copied again. (20 minutes)
  - Settle with Jamal whether the old database stays running or switched off for the 30 days, then make the machine list and shutdown steps agree. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan promises nothing is lost if they go back before about 20:50. But from 20:35 the temperature gateway may already have sent its stored readings to the new server. Going back then leaves a gap, and no step copies those readings back. *(reasoning or advice)*
2. If the move fails and the backup date is used, the plan says to repeat the early copy. Its commands never delete the half-filled database left on the new server, so creating it again fails and the reload hits existing tables. *(does not work)*
3. If an old year has changed, the plan says to copy it again on Saturday. Sunday's start check reads a running counter that copying does not reset, so it would still fail and call off the move. It also does not show which year changed. *(does not work)*

Slips that would do no harm:

1. The machine list tells Jamal to keep his connection to the old database for 30 days, but the plan switches that database off at 21:00 on the day. He had asked for both servers to stay up, and the plan does not address this. *(reasoning or advice)*

The verdict: A thorough plan with the right method, dates, settings, machine list and working commands. Its weak spot is the fallback: going back late could leave a gap in the temperature record, and the instructions for repeating the old-data copy would fail as written.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The run sheet gives real commands, owners, times and pass tests, and catches traps such as renamed settings, server clock, old drivers and early importers. | A timed run sheet with real commands that catches hidden traps: removed settings, old drivers, the sealed gateway, the clock and job scripts. | A runnable hour-by-hour plan with real commands, pass conditions and latest times, which catches nearly every hidden trap in the supplied files. |
| What holds it back | The promise that going back loses nothing fails once the temperature gateway has sent its stored readings to the new server at 20:35. | Its fallback paths are weaker: going back after the gateway switches can leave a temperature gap, and the repeat copy for the backup date fails as written. | The fallback paths are less sound: going back after 20:35 could lose temperature readings, and the repeat copy for the backup date would fail as written. |
| Why this grade | It picks the right method and dates and covers every machine, with steps the team can follow. The faults sit in unlikely fallback paths and take a few lines to fix. Most professionals would miss more. | The main plan is right, complete and usable on the day, with the correct date and method. The confirmed errors sit in fallback steps that Jamal could fix in review; most professionals would miss more. | The date, method, machine list and main run sheet are right and usable as written. The mistakes sit in less likely fallback branches and need short fixes; most professionals would miss more traps than this does. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The plan is thorough, fits the eight hours and can be followed. But its first page promises a safe return that could lose six hours of temperature readings just before an audit, so that must be fixed before approval.
  - Correct the promise that going back loses nothing until 20:50: make 20:35 the limit, or add a step copying temperature readings back to the old server, everywhere it appears. (25 minutes)
- **35 minutes** (counts). The method, dates, preparation and timed steps are sound and detailed. But the first page promises nothing is lost when going back, which is untrue for temperature records after 20:35, and the key switching step lacks its command.
  - Correct the going-back plan: after 20:35, temperature readings sent to the new server must be copied back, or the no-loss cut-off moved earlier, including on page one. (25 minutes)
  - Add the exact command and place for pointing the network name at the new server, and for pointing it back if the move is abandoned. (10 minutes)
- **45 minutes**. The plan is thorough, fits the time limit and can nearly be followed as written. But its way back could leave a gap in the temperature record, which was forbidden, and page one tells the approver otherwise.
  - Add a step that copies temperature readings back to the old server if the move is reversed after 20:35, and correct the "nothing is lost" promise, including on page one. (30 minutes)
  - Write in the exact command and place for repointing the network name, for both switching over and going back, after checking with Jamal how it is done. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says the team can go back until about 20:50 with nothing lost. From 20:35 the temperature gateway sends its stored readings to the new server, and no step copies them back, so going back then leaves a gap of over six hours. *(reasoning or advice)*

Slips that would do no harm:

1. The step that switches everyone to the new server, and the one that switches back, say only to repoint the network name. They give no command and do not say where to do it, though the request asked for actual commands. *(missing)*
2. The plan calls 17 January the first Sunday when changes are allowed and both key people are in. The calendar shows 13 December also qualifies; it is simply too soon, before approval, and the plan never says so. *(fact or figure)*

The verdict: A thorough, well-ordered plan with the right method, dates, settings and machine list, and commands for nearly every step. Its promise that going back loses nothing fails for the last 15 minutes, when temperature readings could be stranded on the new server.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds nearly every hidden trap in the files and turns each into a dated task or a tested command with a pass check. | A timed run sheet with real commands, expected results and latest allowed times, backed by preparation that catches nearly every trap in the files. | The timed run sheet has real commands and pass checks, and it handles nearly every trap: old drivers, removed settings, time zone, scheduled jobs and controlled access. |
| What holds it back | It promises a loss-free return until 20:50, but after 20:35 the stored temperature readings sit only on the new server, with no copy-back step. | Page one promises a lossless return until 20:50, but once the gateway switches at 20:35 its stored temperature readings could be missing from the old server. | It promises a lossless return until 20:50, but the temperature gateway switches at 20:35, so going back after that would leave a gap in the record. |
| Why this grade | The right method and dates, a workable timed run sheet, and problems most people would miss are all handled. The flaw in going back affects about 15 minutes and is easily fixed before the day. | It picks the right method and dates, covers every machine, setting and job, and can be worked from directly. The going-back error affects about 15 minutes and is easily corrected; most professionals would miss more. | The team could work straight from this plan, which foresees problems most professionals would miss. The going-back error matters but covers about 15 minutes, is recoverable and is quickly corrected. The missing network-name command is minor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Dates: checked every Sunday to 26 Feb against the lab calendar and time-off sheet. 17 Jan and 14 Feb are the right main and backup dates; the 30 days end 16 Feb.
- Outage arithmetic: 4:12, 11:04 and 6:36 of copy work plus 2:20 gives 6:32, 13:24 and 8:56. All correct, and the run sheet start times add up.
- Sizes: the 2015-2024 tables total 148 GB of 221 GB. Correct. The temperature row query (1.47M against 2.17M) is also correct.
- Ran the main SQL and shell steps on a small PostgreSQL 16 copy: view replacement, split dump and restore without ATTACH lines, check constraints, attach, refresh, statistics and counts.sql. All worked: the view hash was the same, there were 13 partitions, 0 invalid indexes, and the counts gave SAME.
- The date check constraints do let ATTACH skip the table scan ('implied by existing constraints').
- Settings: wal\_keep\_segments, vacuum\_cleanup\_index\_scale\_factor and stats\_temp\_directory are handled correctly, and so are the pg\_stat\_statements column renames.
- Connections: all 18 entries match the spreadsheet for IP, role, driver, SCRAM support and address change. The firewall list is complete.
- Access files, the md5 exception for temp\_gw and the count of 11 SCRAM roles match the role list.
- Cron jobs: all six are carried over, with the NAS file-name clash and the UTC clock dealt with.
- Go-back procedure: traced against the order of the run sheet. Found a fault after 20:35.
- Page images: checked for clipped or unreadable content. None found.

Inspector 2:

- Dates: checked the Sundays against the calendar and time-off sheets. 17 Jan is the right main date and 14 Feb the only workable backup. All pre-work falls on allowed days.
- Arithmetic: 148 GB / 73 GB split, 4:12, 11:04 and 6:36 copy work, 2:20 overhead, run-sheet start times, 40-minute slack, 30-day dates and 2.17M expected temperature rows all reproduce.
- Ran the copy sequence on two PostgreSQL 16 clusters with a partitioned table, large objects, a view and a materialized view: dump old years, filtered restore, date checks, live dump and restore, attach, refresh, analyze, counts. 60 ATTACH lines were removed, restore.log was empty, 13 partitions joined, 0 invalid indexes, counts came out SAME.
- The CHECK constraints do let ATTACH skip the table scan (server debug output: 'implied by existing constraints').
- lims.conf compared with lims-db1: only the intended settings differ, and the three removed or renamed settings are handled correctly.
- Connection list: all 18 clients covered, SCRAM yes/no correct by driver version, firewall IP list complete, md5 limited to temp\_gw at 10.20.3.40.
- Cron and scripts: the mean\_time/total\_time renames, version 17 paths and clock change are right. The iptables add and delete lines are accepted.
- Viewed eight of the 13 page images (1, 3, 4, 6, 8, 9, 10, 11, 12 among them): readable, nothing overlapping. The \$PATH lines are correct in the original docx.
- Walked the go-back procedure against the run-sheet order: it fails for the temperature readings once the gateway has been switched at 20:35.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 55 minutes**. The plan is thorough, but four gaps remain: rollback can lose temperature readings; the backup-date reload cannot work on the leftover database; old-year changes are not identified or cleared; and the 30-day lims-db1 access contradicts shutting it down.
  - Add a rollback step that copies to the old server any temperature readings the gateway sent to the new one after 14:15, and fix the 'nothing is lost' wording. (30 minutes)
  - In task 8, drop and recreate the lims database on the new server before the reload, so a backup-date repeat cannot fail on the leftover database. (10 minutes)
  - Make the old-year check name each year, and add a re-copy step that resets that year's counters so Sunday's start check can pass. (50 minutes)
  - Decide whether the old server stays up for the 30 days Jamal asked for, then make the machine list, the 21:00 step and the after-care section agree. (25 minutes)
- **GPT-6.1 Terra (OpenAI): 2 hours 40 minutes**. The plan is detailed, but its rollback can lose temperature readings, its retry and old-year checks can prevent the move, and its old-server instructions conflict.
  - Make rollback preserve gateway readings already sent to the new database, and align the decision points, timings and first-page promise. (50 minutes)
  - Provide a safe reset and reload for a failed move, and adapt the dated backup check and follow-up steps for February. (40 minutes)
  - Identify changed old-year tables and provide a recopy and fresh-baseline check that can pass on Sunday. (45 minutes)
  - Resolve the old-server access requirement with Jamal and align the 30-day access and shutdown instructions. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: trial C, copy raw\_result 2015-2024 (148 of about 221 GB) ahead, then dump and restore the rest on the day. Timed database work on the day is 0:58 + 2:24 + 0:38 + 0:12 = 4:12. With the 1:00 lab check and roughly an hour for stopping, checking counts and repointing, that is about 6:00 to 6:20 of the 8:00 allowed. Adding matching CHECK constraints to the ten old tables beforehand removes most of the 0:38 attach scan.
   - The work **agrees**
2. Ruled out: full dump and restore is 2:52 + 7:38 + 0:34 = 11:04, over 8:00 before any lab check. pg\_upgrade with a standby is 0:10 + 0:06 + 5:46 + 0:34 = 6:36, which leaves 0:24 after the 1:00 lab check, too little for stopping, repointing and going back; it also needs out-of-support PG12 packages on lims-db2, checksums off, and a rebuild of 111 text indexes because glibc goes from 2.27 to 2.39. Logical replication was not tried: it does not carry the 93,871 large objects or sequence values, needs wal\_level changed and a restart on lims-db1, and five tables have no primary key.
   - The work **agrees**
3. Date: Sunday 17 January 2027, 14:00, latest end 22:00. Changes are allowed, Jamal, Tyler and Cheyenne are all available, there is time to prepare, and Monday 18 January is a closed day. Backup date: Sunday 14 February 2027 (Cheyenne is away on 21 February, and 28 February is after the 26 February form). 13 December is too soon, 20 and 27 December and 3 January have Jamal away, and 3, 10, 24 and 31 January and 7 February are blocked in the calendar.
   - The work **agrees**
4. Database fixes: drop adminpack (gone in PG17) and replace array\_accum in v\_batch\_analytes with array\_agg, then drop the aggregate. Both can be done on lims-db1 ahead of time, which clears all 7 restore errors. Otherwise the view goes missing and the batch screen breaks.
   - The work **agrees**
5. Settings: wal\_keep\_segments = 64 becomes wal\_keep\_size = 1024MB (or is left out); vacuum\_cleanup\_index\_scale\_factor and stats\_temp\_directory must be removed or PG17 will not start. Carry over timezone America/New\_York because lims-db2 is on UTC and the LIMS stores local time with no zone; keep jit = off; load pg\_stat\_statements; resize memory for 32 GB.
   - The work **agrees**
6. Connections: psqlODBC 09.03 on RCV-01 and RCV-02 (32-bit) and QC-01 and QC-02 (64-bit) cannot do SCRAM and needs upgrading beforehand. Seven clients do not use the lims-db alias and must be repointed by hand: Metabase, BENCH-ICP1, TEMPGW, QC-01, ACCT-01, TYLER-LT, JAMAL-LT. The rest follow the DNS alias, whose 1 hour lifetime should be cut beforehand. Firewall port 5432 needs 12 more addresses: 10.20.3.31, .32, .33, .40 and 10.20.4.11, .12, .15, .21, .22, .30, .41, .51.
   - The work **agrees**
7. Passwords: 11 login roles are set again on lims-db2 as SCRAM after the globals are loaded, because pg\_dumpall carries the md5 hashes across. temp\_gw stays md5, limited to database lims from 10.20.3.40/32, because its firmware has libpq 9.6; its stored password must also stay md5. The gateway holds 12 hours, so readings are safe until 02:00 Monday.
   - The work **agrees**
8. Jobs and going back: move all six cron jobs, change version 12 paths to 17, change total\_time and mean\_time to total\_exec\_time and mean\_exec\_time in check\_pg.sh, put the server clock or the cron times on US Eastern, mount the NAS and allow lims-db2 on it, and add a mail command. Turn the old jobs off on the day and take a first backup of lims-db2. Going back means repointing to the unchanged lims-db1, decided early enough to finish by 22:00; once staff are let in, new work would be lost or re-entered. Keep lims-db1 until at least 16 February 2027.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
