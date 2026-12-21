# Plan and script a PostgreSQL 17 upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 21649

> **O\*NET task:** Plan and install upgrades of database management system software to enhance database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan a six-hour overnight upgrade of a chassis pool's production database to PostgreSQL 17 on new servers, with scripts, settings, index list and a way back. |
|:---|:---|
| Employer (invented) | Lamberts Point Equipment Pool, LLC, Norfolk, VA |
| To hand over | Upgrade plan (.docx, 8 pages at most), runbook with scripts (.zip), postgresql.conf, and index worklist (.csv) |
| Time a person needs from scratch | **50 hours** (three estimates: 46, 50, 56) |
| Left for a person after the AI | **2 hours 23 minutes**, so 95.2% of a person's time is saved (three judges: 1 hour 57 minutes, 2 hours 23 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 56 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lisa Andrews, IT Manager, Lamberts Point Equipment Pool  
> **To:** Ingrid Allen, Database Administrator  
> **Date:** Monday, November 9, 2026, 8:20 AM  
> **Subject:** PostgreSQL 17 upgrade, 21 November: I need the full package
>
> Ingrid,
>
> poolops moves from PostgreSQL 14 on lpdb01 to 17 on lpdb03 on Saturday the 21st, 22:00 to 04:00. The version, the servers and the date are settled. How we get there is yours. Ruben left timings but no plan.
>
> Andre Turner runs it that night. You will be on a plane, so what you give him has to work without you. Everything we have is in the folder: the schema, the inventory from both servers, the index lists, Ruben's rehearsal, his log, the scripts, the vendor's letter, our change standard and what people told me they need.
>
> I want these by end of day Wednesday:
>
> 1. **upgrade_plan.docx**, eight pages at most, for Alice and me. The method and why you turned down the others. The timetable for the night, with the go/no-go time. What has to be done before the 21st and by when. How we go back, both before and after users are on. What will be missing or different on Sunday and Monday, and for whom. A straight answer to Alice about the lane board. Anything you need me to decide.
>
> 2. **runbook.zip**, with a numbered runbook (.md or .docx) and every script it calls (.sh, .sql), covering the preparation, the night, the follow-up work on Sunday, and going back. Include replacements for any of our own scripts or functions that need to change.
>
> 3. **postgresql.conf** for lpdb03 on 17.
>
> 4. **index_worklist.csv**, one row for each index in Friday's list: rebuild or leave, when (before, in the window, after), estimated minutes, and the reason.
>
> You have no copy of poolops to try this on before Wednesday, so say plainly what you have not been able to test and what Andre should rehearse before the 21st.
>
> I will read every line, and I will check your times against Ruben's. If something can't be done in six hours I want to hear it from you this week, with what you propose to do about it.
>
> Lisa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_what\_each\_of\_you\_needs.eml](inputs/FW_what_each_of_you_needs.eml) · email, 5 KB
- [ITS-07\_database\_change\_standard\_rev4.docx](inputs/ITS-07_database_change_standard_rev4.docx) · Word document, 38 KB
- [dba\_change\_log.txt](inputs/dba_change_log.txt) · text, 5 KB
- [halyard\_yardline\_8.4\_database\_support\_letter.pdf](inputs/halyard_yardline_8.4_database_support_letter.pdf) · PDF, 4 KB
- [host\_jobs\_and\_scripts.txt](inputs/host_jobs_and_scripts.txt) · text, 6 KB
- [index\_usage\_lpdb02\_2026-11-06.csv](inputs/index_usage_lpdb02_2026-11-06.csv) · CSV table, 8 KB
- [indexes\_lpdb01\_2026-11-06.csv](inputs/indexes_lpdb01_2026-11-06.csv) · CSV table, 29 KB
- [lpdb01\_inventory\_2026-11-06.txt](inputs/lpdb01_inventory_2026-11-06.txt) · text, 15 KB
- [lpdb01\_postgresql.conf](inputs/lpdb01_postgresql.conf) · CONF file, 2 KB
- [lpdb03\_lpdb04\_build\_sheet.txt](inputs/lpdb03_lpdb04_build_sheet.txt) · text, 4 KB
- [poolops\_schema\_2026-11-06.sql](inputs/poolops_schema_2026-11-06.sql) · SQL code, 122 KB
- [rehearsal\_lpdb03\_2026-10.xlsx](inputs/rehearsal_lpdb03_2026-10.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [index\_worklist.csv](output/index_worklist.csv) · CSV table, 31 KB
- [postgresql.conf](output/postgresql.conf) · CONF file, 5 KB
- [runbook.zip](output/runbook.zip) · ZIP archive, 114 KB
- [upgrade\_plan.docx](output/upgrade_plan.docx) · Word document, 45 KB

upgrade\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="upgrade_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="upgrade_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lisa,
>
> The move fits the window on 21 November. YardLine is down from 22:00 and back at about 03:05 on lpdb03. Go/no-go is at 03:00, after 35 minutes of spare time. A no-go has us back on lpdb01 by 03:40.
>
> **What does not fit in six hours:** Rocky 9 sorts text differently from CentOS 7, so 72 text indexes have to be rebuilt. 58 are done in the window, and the other 14 (152 GB) on Sunday. I propose to keep telematics and all reports off until about 12:15 on Sunday.
>
> **For Alice:** no, the new version will not fix the lane board. An EDI batch that has been hanging since 9 August is the cause. We can fix it this Saturday, the 14th, and we have to, because the upgrade will not start while that batch hangs.
>
> **What I need from you**
>
> | By | What |
> |---|---|
> | Thu 12 Nov, 12:00 | Approve the Saturday 14 November window, 22:00, for repairs on lpdb01. YardLine stays up. It includes rolling back batch 88213, which cannot be undone, so please get Tyler's written confirmation. |
> | Thu 12 Nov, 12:00 | Approve telematics and reports being off until Sunday noon. |
> | Wed 18 Nov | Halyard's written answer: will they still support lpdb01 if we go back after users have been on? My way back uses logical replication, which their letter excludes. |
> | Thu 19 Nov | Name your deputy for the go/no-go. The phone numbers in the runbook are blank and must be filled in by Friday the 20th. |
>
> **What is not proven**
> - **My testing:** I had no copy of `poolops` and no PostgreSQL 14. I ran the scripts with our schema and made-up rows, using versions 12 and 16 in place of 14. That included a failed upgrade with a second try, and both ways back. It tests the logic, not the times.
> - **Last change:** after the last full run I changed one line each in `c06` and `e03`, which edit the crontab on lpdb02. I tested those lines only on their own.
> - **Rehearsal:** Andre's rehearsal on 17 and 18 November has to confirm the times, `pg_upgrade` above all (Ruben 38 minutes, mine 44). If it is not clean by noon on Friday the 20th, I recommend we do not go. The next sensible date is 5 December.
> - **First run on the night:** YardLine, the EDI loader, telematics and pgbouncer meet 17 for the first time that night, unless Halyard can lend us a test YardLine.
>
> **Assumptions to check this week**
> - The carrier holds fault events as well as pings for 24 hours.
> - `billing_batch` may read the customer and bank tables. The schema file does not show that right, so it is in Andre's first check on Thursday.
>
> Several things would have failed later without warning, including the ACH and statement files on 1 December and the first night's unit-days. The replacements are in `runbook.zip`, and the plan explains each one.
>
> After users are on, we can still go back until Patricia signs November, in about 51 minutes by my estimate, without losing entries.
>
> Andre should start with `RUNBOOK.docx` inside the zip.
>
> Ingrid
>
> Files are in /work/output:
> - upgrade_plan.docx
> - runbook.zip
> - postgresql.conf
> - index_worklist.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 23 minutes | 5 | 2 |
| Without it | 3 hours 25 minutes | 8 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 20 minutes**. The method, timetable, index list and settings are sound and thorough. But several safety nets fail when needed: a retry can break the way back, a called-off night can lose billing days, and one promised return has no procedure.
  - Repair the step that starts copying changes back to the old server, so a second try no longer adds a stray record that breaks photo copying and the return. (10 minutes)
  - If the upgrade is called off, book Saturday's billing days only after the waiting EDI files have loaded, and correct the script and runbook to match. (15 minutes)
  - Write and describe a way to open the old server when both new servers are dead, because the plan promises this return and no script can do it. (45 minutes)
  - Make the rehearsal enter a test receipt, EDI file and photo before testing the way back, and make its comparison cover those dates. (30 minutes)
  - Add a check, before it is needed, that the new standby server can sign in to the application server, plus a manual fallback if it cannot. (15 minutes)
  - Correct the undo script for the 14 November repairs so it also works when the bank number step has not yet run. (10 minutes)
  - Complete the plan's list of untested items: starting 17 as a system service, building the standby, failover, and going back during the night. (10 minutes)
  - Extend the question to Halyard: would they support the old server at all, given its 2024 version already breaks their 12-month rule? (5 minutes)
- **3 hours 25 minutes** (counts). The method, timetable and main upgrade steps are sound and fit the six hours. But several safety nets, chiefly the ways back to the old server, would fail when needed, and Ingrid will be unreachable that night.
  - Write and try out a script and steps for returning to the old server when both new servers are dead; the plan promises this, but nothing supplied can do it. (75 minutes)
  - Correct the step that starts copying changes back to the old server, so that repeating it after a failure no longer breaks photo copying and the way back. (15 minutes)
  - Have the rehearsal enter a test receipt, EDI file and photo before trying the way back, and make the comparison include those records. (45 minutes)
  - Add a step to the called-off-upgrade instructions that books Saturday's billing days again once the waiting EDI files are loaded, so no unit misses a day. (15 minutes)
  - Set up and check the new standby's sign-in to the application server before the night, so the failover script can really redirect YardLine. (20 minutes)
  - Make the 14 November undo script work when the bank number step has not yet run, so failed function changes can be taken out. (20 minutes)
  - Complete the list of what stays untested: starting version 17 as a service, building the standby, failover, and going back during the window. (10 minutes)
  - Add to the question for Halyard that the old server's version is itself older than their 12-month support rule allows. (5 minutes)
- **3 hours 40 minutes**. The method, timetable and index decisions are sound and usable. But several fallback steps fail or are missing, and Andre must run them without the author, so those need repair before the repairs on 14 November and the upgrade night.
  - Write and describe a tested way to reopen the old server when both new servers are dead; the plan promises this but no script can do it. (75 minutes)
  - Fix the step that starts copying changes back to the old server, so that repeating it after a failure does not break photo copying and the return. (15 minutes)
  - Add sample receipts, an EDI file and a photo to the rehearsal before the return is tested, so its comparison actually checks something. (45 minutes)
  - If the upgrade is called off, add a step that books Saturday's billing days again once the queued EDI files have loaded. (20 minutes)
  - Repair the undo script for the 14 November repairs so it also works when the bank-number step has not yet run. (20 minutes)
  - Set up and check the new standby's sign-in to the application server, so an emergency switch really redirects YardLine. (20 minutes)
  - Complete the list of untested things in the plan and runbook: starting 17 as a service, building the standby, failover, and going back during the window. (15 minutes)
  - Add to the Halyard question that the old server's version, 14.13, already breaks their rule on minor releases under 12 months old. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The step that starts copying changes back to the old server is called safe to repeat. If its first try fails midway, repeating it adds a stray record. Photo copying and the return script then both fail, though the step reports OK. *(does not work)*
2. The plan names "both new servers unusable" as a reason to return to the old server, but no script can do it. The return script needs a working new server, the other one refuses, and application sign-ins on the old server stay blocked. *(does not work)*
3. The rehearsal enters no receipt, EDI file or photo before testing the way back, and its comparison only counts records after 20 November. It will report that both sides agree while comparing nothing for those records. *(reasoning or advice)*
4. If the upgrade is called off at 03:00, Saturday's billing days are booked before the queued EDI files are loaded, and never again. Units whose Saturday move is in those files can miss a billable day, which Patricia said must not happen. *(reasoning or advice)*
5. If the 14 November function change fails twice, the runbook says to run the undo script. That script reads a table created only in the next step, so it stops with an error and the changed functions stay on the live server. *(does not work)*
6. The new failover script must sign in from the new standby to the application server to redirect YardLine. Nothing sets up, tests or flags that access. If it is missing, YardLine keeps pointing at the dead server. *(missing)*
7. The list of what the rehearsal does not cover is incomplete. It omits starting version 17 as a system service, building the standby, failover, and going back during the window. Lisa asked for a plain statement of what is untested. *(missing)*
8. Lisa is told the only support question about returning to the old server is how it was filled. Its version, 14.13 from August 2024, already breaks Halyard's rule that minor releases be under 12 months old, so the question to Halyard is incomplete. *(missing)*

Slips that would do no harm:

1. The new alarm goes silent once the saved changes for the old server are actually dropped, because its query filters out that case. An earlier warning mail and the daily check would still show the problem. *(does not work)*
2. Alice is told a new check mails IT if an EDI batch hangs again, straight after the 14 November repair. The check only starts on the new server on 22 November, so nothing watches the old one for that week. *(wording)*
3. The runbook tells Andre to expect four settings at step B9, but the script prints five. *(fact or figure)*

The verdict: The method, timetable and index list are sound and match the measured times, and Alice gets a straight answer. The weak part is going back: some recovery scripts fail in plausible situations, and the rehearsal would not reveal it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the hidden traps, such as text indexes going wrong on Rocky 9 and an empty ACH file, and gives Andre ready scripts for each. | It finds the hidden traps (text sort order, hung EDI batch, encryption, empty rate table) and turns them into a timed, scripted plan that fits the window. | It picks a method that fits six hours and finds hidden traps, including text-sort index damage, unreadable bank numbers, empty statements and the real lane board cause. |
| What holds it back | The return paths have holes: no script covers losing both new servers, one retry breaks the fallback, and a called-off night can miss billable days. | Some recovery paths break when a first attempt fails, and the rehearsal would not truly prove the way back or admit every untested part. | Several fallback paths fail in rarer cases, and the rehearsal would not expose the gap in returning to the old server after users are on. |
| Why this grade | The main route is sound, fits the window, answers everyone's needs and can be run by someone else. The confirmed faults sit mostly in retries and fallback branches. Most professionals would miss more, and more serious, problems. | The main route is sound, times reconcile with Ruben's, and Lisa and Alice get straight answers. The faults sit mostly in unlikely fallback cases. Few professionals would catch this much or script it so fully in three days. | The main route is sound, timed against the earlier rehearsal and scripted for the operator. It catches problems most professionals would miss. The confirmed faults sit mostly in fallback steps and can be fixed before the 21st. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 57 minutes**. The method, timetable and scripts are sound and fit the window. But if the new main server dies, the operator has no working route back to the old one, and some fallback steps would fail. These are contained repairs.
  - Write and test a way to reopen the old server when the new main server is dead, add its steps to the runbook, and correct the plan where needed. (60 minutes)
  - Fix the step that starts copying changes back to the old server, so a second try after a failed connection leaves no bad marker behind. (15 minutes)
  - Install the backup, statement and bank file scripts on the standby server too, so its job schedule works if it has to take over. (15 minutes)
  - Make the shutdown and return steps clear the connection pooler's idle connections, so they do not fail at the first try on the night. (15 minutes)
  - Widen the question to the software vendor: the old server's August 2024 release also breaks their rule that releases be under 12 months old. (7 minutes)
  - Tell Lisa in the plan that nightly backups on the new server are kept for 7 nights instead of 14, and why. (5 minutes)
- **2 hours 23 minutes** (counts). The method, timetable, index decisions and settings are sound and answer the request. But some emergency steps would fail when needed, and the operator will have no database expert to call that night.
  - Write and test a script and runbook steps that open the old server to users when the new main server is dead, and state what recent entries could be lost. (70 minutes)
  - Correct the step that starts copying changes back to the old server, so a second try after a failed connection does not break photo copying and the return. (20 minutes)
  - Make the shutdown and return steps close the connection pooler's leftover idle connections themselves, so neither stalls against the six-hour and 60-minute limits. (25 minutes)
  - Install the backup, statement and bank-file scripts on the standby server too, so its job schedule works if it has to take over. (20 minutes)
  - Add to the vendor question, in plan and message, that the old server's 2024 release is already older than the vendor's 12-month support limit. (8 minutes)
- **2 hours 45 minutes**. The method, timetable and scripts are sound and thorough. But the promised fallback fails if the new main server dies, and a few scripts would trip an operator working alone while the author is on a plane.
  - Write and test a script, with numbered steps, that opens the old server to users when the new main server is dead, and correct the plan where it relies on this. (1 hour 30 minutes)
  - Fix the step that starts copying changes back to the old server, so a second try after a failed connection does not leave a bad photo marker, and retest it. (20 minutes)
  - Put the backup, statement and bank file scripts on the standby server too, so the schedule loaded after a failure of the main server works. (15 minutes)
  - Make the shutdown and return steps clear idle connections held by the connection pooler, so neither stops and leaves the operator ending sessions by hand. (25 minutes)
  - Widen the question to the vendor in the plan and message: the old server's 2024 release is also outside their 12-month support rule. (10 minutes)
  - Tell Lisa in the plan that nightly backups will be kept for 7 nights instead of 14, why, and until when. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan counts on the old server if both new ones fail, and as cover on Sunday before a standby exists. But both return scripts stop when the new main server is dead, leaving the old one locked to users, with no commands to open it. *(missing)*
2. The step that starts copying changes back to the old server claims to be safe to run twice. If its first try fails while connecting, the second reports OK but leaves a bad marker that breaks both photo copying and the return to the old server. *(does not work)*
3. If the new main server dies, the operator is told to load its job schedule on the standby. The scripts that schedule calls were never installed there, so nightly backups and the 1 December statement and bank files would fail. *(does not work)*
4. The plan tells Lisa that vendor support after going back is in doubt only because of the copying method. The vendor also requires a minor release under 12 months old, and the old server's dates from August 2024. The question to the vendor should cover this. *(fact or figure)*
5. The shutdown step waits only five minutes for connections to close, but the connection pooler normally holds idle ones for ten and is never paused. The step will probably fail first time, and Andre must end sessions by hand. The return script does not wait at all. *(does not work)*

Slips that would do no harm:

1. Nightly backups on the new server are kept for 7 nights instead of 14. Lisa is not told in the plan or the message; it appears only in a script comment and a late runbook step. *(missing)*
2. The plan says the rehearsal check reads every sorted index, and the script reports all are in order. It deliberately skips one small location index, which should be named as an exception. *(wording)*

The verdict: A thorough, honest upgrade package: the method, index list and timetable hold up, and it fits the six-hour window. The weak spot is its emergency paths, where several scripts fail if the new server dies or a step is repeated, and these need fixing before the night.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks a method that fits the six hours and catches hidden failures such as text sort order, bank encryption, statement export and the stuck EDI batch. | It picks a method that fits the window and finds the hidden failures: text sorting, bank encryption, empty statements, zero-charge nights and the stuck batch. | It finds the hidden traps, such as text sort order, bank encryption and the hung batch, and turns them into a timed, scripted night Andre can follow. |
| What holds it back | If the new main server dies, the promised return to the old one stops with no commands to open it, and the standby lacks the job scripts. | If the new main server dies, the return scripts stop, leaving the old server locked and Andre without commands to open it. | If the new main server dies outright, the promised return to the old server has no working script, so that emergency cover is overstated. |
| Why this grade | The plan is honest, fits the window and gives the operator a usable runbook with working scripts. Its gaps sit mostly in rare disaster cases, and most professionals would have missed several traps it caught. | The main route, timetable, normal ways back and honest limits are sound and usable by someone working alone. The faults sit mostly in rare double-failure cases, and most professionals would have missed several traps caught here. | Most professionals would miss several traps caught here and give thinner scripts. The planned night and normal return hold together, and untested parts are stated openly. The real faults sit mainly in rarer emergencies and can be fixed before the date. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Installed PostgreSQL 14.25 and 17.12, loaded the real schema with made-up rows, and ran the runbook scripts in order: a01, a03-a08, a10-a12, b03, b05-b07, b09-b13, b16, b18, b20, b23, c01, c02, c04, photo\_sync, feed\_lag, e03. pg\_upgrade, the feed, photos and go-back worked; all 15 B12 checks and all 12 table comparisons agreed.
- Go-back after users with lpdb03 dead: stopped 17, then ran back/e03 and back/d05 on lpdb01. Both FAILED and lpdb01 stayed closed to the applications.
- c05 standby check: not proved in my lab, because the feed was already ended when I ran it. Not counted as a fault.
- Index worklist: all 163 indexes present, scan counts match both lists, rebuild/leave verdicts correct against the definitions and collations, sizes match. 58 / 14 / 3 / 88 split and 152 GB confirmed.
- The three 'before' indexes (built concurrently under 14.2) agree with the change log. The two later fixed by a plain REINDEX are correctly left alone.
- Timetable adds up: 22:00 to 02:25, 35 min spare, go/no-go 03:00, back by 03:40. Ruben's times are quoted correctly and 567 min is right.
- postgresql.conf: 17 started with it (memory, WAL sizes and port reduced for the lab). The removed parameters are correctly identified.
- Lane board cause (prepared transaction 88213), accrual, statement and Blowfish findings checked against the inputs. All correct.
- pgbouncer in session mode: an idle server connection was still open 60 s after the client left, and server\_idle\_timeout defaults to 600 s.
- Failover path: traced which scripts are installed on lpdb04 against the crontab it is told to load.
- Looked at plan pages 1 and 4 as images: readable, no overlap. The plan is five pages, under the limit of eight.

Inspector 2:

- Installed PostgreSQL 14 and 17 and ran the handed-in rehearsal path on our schema with made-up rows (local changes only to addresses, ports, memory, paths, and --copy in place of --clone): the preparation steps, 14 standby, promote, pg\_upgrade, first start, indexes, statistics, checks, backup, feed to 14 and final sync. All finished OK except the faults listed.
- Data carried back by the feed (receipts, invoice, hold, two-phase EDI file, photos, number series): after I removed the stray photo\_mark row, e03 reported both sides agree on all 12 tables.
- index\_worklist.csv: 163 rows match Friday's 163 indexes, and sizes and scan counts match the inputs. 88 leave, 58 in the window, 14 after, 3 before. Verdicts agree with the collation, operator class and index type in the schema.
- Index times: 374 minutes for the 72 single builds and 152 GB for the Sunday 14 both recompute. Estimates follow Ruben's figures, with ping\_2026q4 scaled for growth.
- Night timetable: the steps add up to 03:00, with 35 minutes unallocated. No-go return by 03:40 and go-back of 51 minutes both add up.
- postgresql.conf: PostgreSQL 17 starts with it, the four removed settings are gone, and Halyard's minimums are met.
- Job times (GMT against Eastern), the 1 December statement and ACH files, unit-days accrual and the bank re-encryption all worked in the test run.
- Ran b20\_feed\_on.sh twice with the first connection refused: the second run says OK, but photo\_sync.sh and e03\_final\_sync.sh then fail with a SQL error.
- Ran e03\_final\_sync.sh with 17 stopped: it fails at its first query and lpdb01's application logins stay off.
- Traced what each script installs on lpdb04 against what failover.sh tells the operator to schedule there: five scripts are missing.
- Compared the Halyard letter with the installed version on lpdb01: 14.13 is outside Halyard's 12-month limit, and the plan does not say so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WORDS. An index is a sorted lookup list. glibc is the operating system library that decides how text sorts. A lane is one rebuild running at a time. The four files handed over should agree with each other.
   - The work **agrees**
2. METHOD. Before the night: pg\_basebackup lpdb01 to lpdb03 (97 min) into a PostgreSQL 14 cluster that streams from lpdb01. On the night: stop the applications and hold the jobs, stop lpdb01 cleanly, confirm lpdb03 has the last change, promote it, stop it cleanly, run pg\_upgrade --clone (the disk has reflink=1). Link mode is also acceptable because lpdb01 is untouched, but a failed try then needs a fresh 97 min copy. Minor differences in package version between 14.13 and 14.24 are fine for streaming.
   - The work **agrees**
3. INDEXES. 163 rows. 72 have a key sorted as language text: 30 on gate\_event partitions (each partition's \_pkey and \_unit\_no\_event\_ts\_idx, 15 partitions), 8 ping primary keys, and 34 others: charge\_type\_code\_key, dispute\_dispute\_no\_key, equipment\_hold\_no\_overlap, ix\_accrual\_day\_unit, ix\_ack\_ctl, ix\_damage\_photo\_eir, ix\_device\_event\_fault, ix\_device\_event\_sn\_ts, ix\_equipment\_device\_sn, ix\_equipment\_plate, ix\_equipment\_unit\_norm, ix\_geofence\_visit\_unit, ix\_interchange\_units, ix\_invoice\_line\_unit, ix\_invoice\_po\_lower, ix\_raw\_segment\_ref, ix\_repair\_line\_job, ix\_row\_change\_key, ix\_work\_order\_unit, job\_registry\_pkey, rate\_lookup\_cache\_pkey, ux\_customer\_name, ux\_driver\_lic, ux\_equipment\_unit\_no, ux\_interchange\_ctl, ux\_invoice\_no, ux\_location\_firms, ux\_move\_history\_unit\_ts, ux\_mv\_unit\_days, ux\_partner\_isa, ux\_rate\_cust\_type\_eff, ux\_reservation\_pickup, ux\_unit\_alias, ux\_work\_order\_no.<br>Common catalogue queries also return ix\_move\_history\_unit\_pfx, ix\_reservation\_token and ix\_driver\_name\_trgm. Rebuilding those three is harmless and should not lose points. rate\_lookup\_cache\_pkey may be left out, since the table is empty and refilled. Other indexes are safe as they are. Three more are rebuilt for a different reason (criterion c4).
   - The work **agrees**
4. REBUILD MINUTES from Ruben's sheet, one at a time: all 163 about 432. The 72 text ones about 366, after raising ping\_2026q4\_pkey from 4.2 to about 14 (that quarter held 16 days of data at the rehearsal and will hold about 52). Four large ones: ix\_raw\_segment\_ref 43.9, ix\_device\_event\_fault 36.8, ix\_interchange\_units 22.1, ix\_row\_change\_key 10.6, total 113. The other 68 about 253. Two lanes run at full speed. Three slow each other by 1.6 times, so they gain nothing.
   - The work **agrees**
5. TIMETABLE, one that works. 22:00 stop and drain 10. 22:10 stop lpdb01 5. 22:15 promote and stop 3. 22:18 pg\_upgrade 41 (38 + 3). 22:59 start 17 and checks 5. 23:04 rebuild 68 indexes on two lanes 127. 01:11 analyze 24, and start the backup (62 + 9 = 71, ends 02:22). 01:35 publication, slot, subscription about 10. 01:45 acceptance script 45. 02:30 work done. 30 min unallocated, then go/no-go at 03:00. If no-go, lpdb01 is back in service 35 min later, 03:35. With all 72 rebuilt in the window, rebuild takes 183, work ends 03:27, and with 30 spare and 35 to go back the end is 04:32, so it does not fit. About 60 index-minutes or more must be moved out, so moving only some of the four is acceptable if the sum works (for example ix\_raw\_segment\_ref with ix\_interchange\_units). Any start times are fine if they follow these durations.
   - The work **agrees**
6. SUNDAY AND MONDAY. Affected while indexes wait: Tyler's segment search, the help desk's find EDI by unit screen, Scott's faults by code page, audit lookup by key. Rebuild with CREATE INDEX CONCURRENTLY during Sunday (allow about twice the plain time). Standby lpdb04 built Sunday (31 min). Scott's pack should run on lpdb04 or lpdb03. If it stays on lpdb02, the days-out view there is stale, because materialized views are not replicated.
   - The work **agrees**
7. BEFORE THE 21ST, on lpdb01, so the copy and the fallback both get it: ROLLBACK PREPARED 'edi-322-88213' then vacuum; VACUUM FULL gate.lane\_status; drop adminpack; change the two column types; fix norm\_unit and free\_days (set search\_path on the function, or write ops.strip\_check\_digit, ref.customer and ref.rate in full); fix open\_statement by assigning c\_stmt := 'c\_stmt' before OPEN, or fetch by the returned name in statements\_export.sh; re-encrypt bank numbers with AES; make gate\_event\_2026\_12; set replica identities; REINDEX CONCURRENTLY the three suspect indexes (safe on 14.13). The norm\_unit fix also matters for going back, because the replication worker on 14 fails on that index for the same reason. A full rehearsal on lpdb03, most naturally 14 and 15 November, then a fresh copy.
   - The work **agrees**
8. GOING BACK BEFORE OPENING: start lpdb01, point pgbouncer and the loader at it, 35 min. AFTER OPENING: stop the applications, let the subscription catch up, copy any remaining photos, set the sequences forward, rebuild the rate cache and the materialized view, then start lpdb01 as production. Photos can be rewritten with lo\_from\_bytea(oid, data) or lo\_import(path, oid), then given to the right owner. pg\_dump of large objects restored on lpdb01 is also acceptable if the OIDs are kept and 60 minutes is respected.
   - The work **agrees**
9. CHECKED. The pg\_upgrade stops, the search\_path failure, the cursor name, the missing-identity errors, the stalled feed when a partition is missing, the photo gap, the sequence gap and the four rejected settings were reproduced on real PostgreSQL 12 and 17 servers with this schema. Version 14 behaves the same on each point. The glibc, OpenSSL and 14.4 points rest on the published PostgreSQL release notes, documentation and wiki.
   - The work **agrees**
10. OTHER ACCEPTABLE CHOICES. Other orders of the same steps. Using pg\_basebackup from another tool. Leaving enable\_hashjoin=off on billing\_batch or removing it after a test. Enabling the OpenSSL legacy provider in place of AES. Adding primary keys in place of replica identity. Asking Lisa for a longer window is acceptable only as a second option beside a plan that fits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sort order changes with the operating system. Inventory shows glibc 2.17, build sheet shows 2.34. Nothing in the files says what that means, and 17 gives no warning after an upgrade from 14. A professional rebuilds every index whose key is sorted as language text before it is used.
- Which indexes are affected cannot be read from the index list alone. Columns and one domain (ref.scac\_t) are declared COLLATE "C" only in the schema. The gin index on text[], the gist exclusion constraint, citext and the explicit en\_US index are affected. Name, jsonb, tsvector, pattern\_ops, hash and INCLUDE columns are not.
- The rebuilds do not fit in six hours with the spare time and return time the standard demands. The worker must choose what waits, using scan counts from both servers (ix\_device\_event\_fault shows 0 on lpdb01 and 48,116 on lpdb02), the log (the audit index was used in February, before the statistics reset) and the emails. What waits must be dropped first so it cannot give wrong answers.
- Three number and date indexes may be missing rows. The log shows CONCURRENTLY builds on 14.2 in April and May 2022. PostgreSQL 14.0 to 14.3 had a known bug, fixed in 14.4. Later log entries show two of the suspects were since repaired.
- The standard requires going back for ten days with no loss. pg\_upgrade alone cannot do that. Logical replication back to 14 can, but not for photos, sequences, new partitions, or tables without a key, and the vendor script writes before opening.
- The lane board is slow because of a transaction left open since 9 August, not because of the version or hardware. Inventory, Tyler's email and the log must be read together to see the cause and that rollback, not commit, is right. The same transaction blocks pg\_upgrade.
- Two faults stay hidden until 1 December: the statement export relies on a cursor name that 16 and later no longer give, and the ACH file relies on Blowfish, which OpenSSL 3 switches off. A third is hidden on the night: the rate cache is UNLOGGED and arrives empty, so the late accrual would bill zero.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The plan picks the one upgrade method that fits the window, the disk and the vendor letter. | Method is: copy lpdb01 to lpdb03 ahead of time as a PostgreSQL 14 streaming standby, promote it on the night, then run pg\_upgrade there in clone (or link) mode. Rejects, with file-based reasons: dump and restore (dump 171 min, restore 158 + 214 min, so over 9 hours against 6); pg\_upgrade in copy mode (two copies of about 893 GB do not fit on 1.6 TB); filling lpdb03 by logical replication (vendor letter refuses support); upgrading lpdb01 where it stands (no 17 packages for CentOS 7). |
| c2 | 9 | index\_worklist.csv marks the right indexes for rebuilding because of text sort order. | 163 rows. Check these 14. Must be rebuilt: ix\_interchange\_units, equipment\_hold\_no\_overlap, ux\_customer\_name, ux\_partner\_isa, ux\_rate\_cust\_type\_eff, ix\_equipment\_plate, telem.ping\_2025q1\_pkey. Must be left, or not called text-sorted: ux\_customer\_scac, ux\_equipment\_vin, ix\_location\_splc, ix\_raw\_segment\_tag\_day, ix\_row\_change\_tab, ix\_move\_history\_loc\_ts, ix\_driver\_carrier. At least 13 of 14 right. Total marked for this reason is about 71 to 75. |
| c3 | 9 | The plan splits text-index rebuilding between window and Sunday without ever serving a stale index. | Says the jump from glibc 2.17 to 2.34 makes existing text indexes wrong, and that rebuilding all of them (about 366 index-minutes, 183 min on two lanes) does not fit. Every unique, primary-key and exclusion index, and the heavily used ones, are rebuilt in the window. Large lightly used ones (from ix\_raw\_segment\_ref, ix\_device\_event\_fault, ix\_interchange\_units, ix\_row\_change\_key) wait. The waiting ones are dropped or otherwise made unusable on lpdb03 before users return, then rebuilt with CONCURRENTLY, the fault-code one before Monday 05:30. |
| c4 | 6 | Finds the three non-text indexes that may be missing rows from 2022 and has them rebuilt. | Names ix\_geofence\_visit\_loc, invoice\_line\_pkey and ix\_invoice\_line\_charge, built CONCURRENTLY on 14.2, which had a bug fixed in 14.4. Rebuilds them (or checks with amcheck heapallindexed, then rebuilds), ideally before the 21st on lpdb01. Does not list ix\_work\_order\_equip\_id or ix\_interchange\_recv\_ts as suspect, since the log shows both were rebuilt later by a plain REINDEX. |
| c5 | 8 | After users are on, changes flow from 17 back to lpdb01 so going back loses nothing. | Sets up logical replication from lpdb03 (17) to the untouched lpdb01 (14): publication and slot on 17, subscription on 14 with copy\_data = false. The slot is created before any new write, so before the vendor's acceptance script and before users. Jobs and the application stay off on lpdb01. It stays up until Patricia signs off, about 2 December. |
| c6 | 8 | The way back also covers the three things logical replication does not carry. | All three handled with a script or exact steps. (1) Damage photos: large objects are not replicated, so new ones are copied to lpdb01 under the same OID, on a schedule or at fallback. (2) Sequences are set forward on lpdb01 before it is used. (3) gate\_event\_2026\_12 exists on both sides before 1 December, normally by making it on lpdb01 before the copy, because the 25 November job would create it only on 17 and stop the feed. |
| c7 | 6 | The four tables without a primary key are handled so production updates and deletes do not fail. | Identifies billing.accrual\_day, gate.lane\_status, ops.unit\_alias, edi.raw\_segment. accrual\_day uses its unique index ux\_accrual\_day as replica identity (or gets a primary key). lane\_status and unit\_alias get REPLICA IDENTITY FULL or a key. For raw\_segment, the nightly purge (job 3) is paused until sign-off, or its deletes are left out of the publication. |
| c8 | 7 | Clears everything that makes pg\_upgrade or the new cluster set-up stop. | All of: drop extension adminpack; change ops.job\_registry.handler from regprocedure to text; change or drop audit.privilege\_snapshot.acl (aclitem[]); clear prepared transaction edi-322-88213; initialise the 17 cluster with 64 MB WAL segments, checksums on and en\_US.UTF-8. All done before the night. |
| c9 | 11 | Supplies working replacements for the company's own functions and scripts that break on 17 or Rocky 9. | Six fixes supplied: (1) ops.norm\_unit and ref.free\_days, unqualified names now fail during REINDEX, ANALYZE and matview refresh; (2) billing.open\_statement, cursor no longer named c\_stmt; (3) get\_bank\_acct and set\_bank\_acct, Blowfish ('bf') is off in OpenSSL 3, so re-encrypt with AES or enable the legacy provider; (4) base\_backup.sh, pg\_start\_backup is gone; (5) failover.sh, trigger file is gone, use pg\_promote; (6) check\_pg.sql, checkpoint columns moved. Says (2) and (3) would first show on 1 December. |
| c10 | 6 | Alice gets the true cause of the slow lane board and an honest answer about the upgrade. | Says the upgrade will not fix it. Cause: the transaction left over from 9 August (edi-322-88213) stops cleanup, so gate.lane\_status has 38 live rows and about 62 million dead ones in 5.6 GB. pg\_upgrade would carry that across. Fix now: ROLLBACK PREPARED (not commit, since Tyler reloaded the 412 moves as batch 88227), then VACUUM FULL gate.lane\_status. |
| c11 | 6 | The billing night that falls inside the window is accrued correctly. | Notices that the 00:15 accrual is held during the window and must be run afterwards for 21 November. Also notices that ref.rate\_lookup\_cache is UNLOGGED, so it is empty on lpdb03 after promotion, and runs ref.rebuild\_rate\_cache() first. Otherwise every unit accrues at zero, and a second run does not correct it. |
| c12 | 6 | The night's timetable adds up and respects the window rules. | Uses Ruben's figures: about 64 min from stop to 17 running (10 + 5 + 3 + about 41 + 5), two rebuild lanes of about 125 to 145 min, analyze 24, acceptance 45, verified backup 71 overlapping other steps. Raises ping\_2026q4\_pkey from 4.2 min to about 12 to 15. Go/no-go leaves 35 min to restart lpdb01 by 04:00, so no later than 03:25, after at least 30 min unallocated time. |
| c13 | 5 | postgresql.conf would start on 17, keeps what matters and suits the new server. | Omits stats\_temp\_directory, promote\_trigger\_file, vacuum\_defer\_cleanup\_age and old\_snapshot\_threshold. Has wal\_level = logical, max\_prepared\_transactions at 10 or more, timezone America/New\_York, pg\_cron and pg\_stat\_statements preloaded, at least 200 connections. Sized for 125 GB and SSD: shared\_buffers about 24 to 40 GB, random\_page\_cost about 1.1 to 2. |
| c14 | 5 | Andre could run the runbook as it stands, without the author. | Every numbered step has one command or script, host, account, expected result and what to do otherwise. Every script named is in the zip, stops on error, checks it is on the right host, and has no placeholder to fill in except passwords. Order is right: function fixes before rebuild, slot before acceptance script. States what is untested and asks for a full rehearsal before the 21st. |

Fatal mistakes:

- Users are let back on with text indexes built under the old operating system still in use and no mention of the problem. Lookups would miss rows and unique rules would let duplicates in.
- The method cannot finish in the window on Ruben's own timings, for example dump and restore, and the plan does not say so.
- lpdb01 is upgraded, overwritten, written to by jobs or users, or wiped before sign-off, so there is nothing to go back to.
- The leftover transaction edi-322-88213 is committed, which posts 412 moves and their billing a second time.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
