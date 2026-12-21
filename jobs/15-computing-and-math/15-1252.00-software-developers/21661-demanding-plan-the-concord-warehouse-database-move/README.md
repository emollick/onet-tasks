# Plan the Concord warehouse database move

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21661

> **O\*NET task:** Analyze information to determine, recommend, and plan installation of a new system or modification of an existing system.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide how and when a grocery warehouse's main database should move to new servers, and write the plan, run sheet and SQL for doing it. |
|:---|:---|
| Employer (invented) | Sugaw Creek Automation, Charlotte, NC (for its customer Uwharrie Grocers Supply, Concord, NC) |
| To hand over | Word recommendation and installation plan, Excel workbook (schedule, run sheet, inventory) and .sql files |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 80) |
| Left for a person after the AI | **4 hours 15 minutes**, so 92.9% of a person's time is saved (three judges: 3 hours 40 minutes, 4 hours 15 minutes, 5 hours 5 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 40 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sharon Sims, Director of Distribution Systems, Uwharrie Grocers Supply  
> **To:** Development, Sugaw Creek Automation (Charlotte)  
> **Date:** Wednesday, November 18, 2026  
> **Subject:** Concord, moving FlowDeck to the new database servers (case 41872)
>
> Hi there,
>
> Benjamin Matthews says you're the one to write this up for us, so hello and thank you! I'm between two meetings so forgive the order of this.
>
> Short version: FlowDeck at our Concord warehouse runs on a database server from 2017. It has to go. The two new servers are already in the rack. What I don't have is a decision on HOW we move, WHICH weekend, and a plan people can follow. Kwame, who runs our servers, has one way he likes. Your Piotr says you did another customer a different way. Linh in operations has feelings about dates. And Benjamin asked about putting 8.4 in on the same night, which Linh would love. I'd like you to look at all of it and tell us what to do.
>
> Three things please:
>
> 1. A Word document with your recommendation and the installation plan. Arthur Reyes (our VP) signs it, and he'll read two pages, so put what he needs up front. The rest is for Kwame, Linh and Piotr to work from.
> 2. An Excel workbook with the dated schedule from now until the old servers are unplugged, the timed run sheet for the night itself including when we'd call it off, and a list of everything in the database and everything that connects to it, with how each one gets to the new side. I don't want to find out on a Monday that something got left behind.
> 3. The SQL, as plain .sql files, for setting it up beforehand and for the night. Piotr will run it, so it should be the real thing for our database and not a sketch.
>
> Oh, and Jean Warren in store claims wants to be kept in the loop, her note is in the thread with everyone else's.
>
> Everything I have is in the folder: the case thread (read that first, it's where all the opinions are), Linh's weekend calendar, the listings Piotr pulled, the build sheet for the new boxes, the connections list, the agreement, the release notes and the timings from your other job. If you have to assume something, just write it down and say so. I'm hard to reach until after Thanksgiving, and Arthur's meeting is Thursday, December 3.
>
> Thanks so much, really. I'll bring biscuits.
>
> Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Build\_sheet\_cdc-wes-db1n\_db2n.pdf](inputs/Build_sheet_cdc-wes-db1n_db2n.pdf) · PDF, 5 KB
- [Concord\_weekend\_windows\_rev6.xlsx](inputs/Concord_weekend_windows_rev6.xlsx) · Excel workbook, 8 KB
- [Database\_connections\_2026-11-06.xlsx](inputs/Database_connections_2026-11-06.xlsx) · Excel workbook, 7 KB
- [FlowDeck\_7.9\_and\_8.4\_installation\_notes.docx](inputs/FlowDeck_7.9_and_8.4_installation_notes.docx) · Word document, 38 KB
- [Greer\_move\_and\_Concord\_bench.xlsx](inputs/Greer_move_and_Concord_bench.xlsx) · Excel workbook, 9 KB
- [Service\_agreement\_Schedule\_C.pdf](inputs/Service_agreement_Schedule_C.pdf) · PDF, 4 KB
- [case\_41872\_thread.txt](inputs/case_41872_thread.txt) · text, 5 KB
- [cdc-wes-db1\_collect\_2026-11-16.txt](inputs/cdc-wes-db1_collect_2026-11-16.txt) · text, 10 KB
- [db\_indexes\_2026-11-16.csv](inputs/db_indexes_2026-11-16.csv) · CSV table, 43 KB
- [db\_relations\_2026-11-16.csv](inputs/db_relations_2026-11-16.csv) · CSV table, 14 KB
- [flowdeck\_schema\_2026-11-16.sql](inputs/flowdeck_schema_2026-11-16.sql) · SQL code, 230 KB
- [wal\_generated\_hourly\_2026-11-02\_to\_11-15.csv](inputs/wal_generated_hourly_2026-11-02_to_11-15.csv) · CSV table, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FlowDeck\_move\_Concord\_recommendation\_and\_plan.docx](output/FlowDeck_move_Concord_recommendation_and_plan.docx) · Word document, 48 KB
- [FlowDeck\_move\_Concord\_schedule\_runsheet\_inventory.xlsx](output/FlowDeck_move_Concord_schedule_runsheet_inventory.xlsx) · Excel workbook, 74 KB
- [sql/00\_settings.sql](output/sql/00_settings.sql) · SQL code, 1 KB
- [sql/01\_tools\_both.sql](output/sql/01_tools_both.sql) · SQL code, 18 KB
- [sql/10\_old\_prepare.sql](output/sql/10_old_prepare.sql) · SQL code, 5 KB
- [sql/11\_old\_check.sql](output/sql/11_old_check.sql) · SQL code, 3 KB
- [sql/12\_old\_check\_passwords.sql](output/sql/12_old_check_passwords.sql) · SQL code, 1 KB
- [sql/20\_new\_server.sql](output/sql/20_new_server.sql) · SQL code, 5 KB
- [sql/21\_new\_database.sql](output/sql/21_new_database.sql) · SQL code, 2 KB
- [sql/22\_new\_after\_schema.sql](output/sql/22_new_after_schema.sql) · SQL code, 2 KB
- [sql/23\_new\_check.sql](output/sql/23_new_check.sql) · SQL code, 7 KB
- [sql/24\_new\_drop\_expired.sql](output/sql/24_new_drop_expired.sql) · SQL code, 1 KB
- [sql/30\_old\_add\_load.sql](output/sql/30_old_add_load.sql) · SQL code, 1 KB
- [sql/31\_new\_start\_load.sql](output/sql/31_new_start_load.sql) · SQL code, 1 KB
- [sql/32\_new\_indexes.sql](output/sql/32_new_indexes.sql) · SQL code, 3 KB
- [sql/33\_new\_photos.sql](output/sql/33_new_photos.sql) · SQL code, 1 KB
- [sql/34\_old\_watch.sql](output/sql/34_old_watch.sql) · SQL code, 1 KB
- [sql/35\_new\_watch.sql](output/sql/35_new_watch.sql) · SQL code, 1 KB
- [sql/36\_old\_guard.sql](output/sql/36_old_guard.sql) · SQL code, 1 KB
- [sql/37\_new\_compare.sql](output/sql/37_new_compare.sql) · SQL code, 1 KB
- [sql/50\_old\_close.sql](output/sql/50_old_close.sql) · SQL code, 2 KB
- [sql/51\_new\_finish.sql](output/sql/51_new_finish.sql) · SQL code, 2 KB
- [sql/52\_new\_matviews.sql](output/sql/52_new_matviews.sql) · SQL code, 1 KB
- [sql/53\_new\_point\_of\_change.sql](output/sql/53_new_point_of_change.sql) · SQL code, 2 KB
- [sql/54\_old\_return\_path.sql](output/sql/54_old_return_path.sql) · SQL code, 1 KB
- [sql/55\_new\_open.sql](output/sql/55_new_open.sql) · SQL code, 1 KB
- [sql/56\_old\_go.sql](output/sql/56_old_go.sql) · SQL code, 1 KB
- [sql/58\_new\_nogo.sql](output/sql/58_new_nogo.sql) · SQL code, 1 KB
- [sql/59\_old\_nogo.sql](output/sql/59_old_nogo.sql) · SQL code, 1 KB
- [sql/60\_new\_heartbeat.sql](output/sql/60_new_heartbeat.sql) · SQL code, 1 KB
- [sql/61\_old\_follow.sql](output/sql/61_old_follow.sql) · SQL code, 1 KB
- [sql/62\_new\_close.sql](output/sql/62_new_close.sql) · SQL code, 1 KB
- [sql/63\_old\_reopen.sql](output/sql/63_old_reopen.sql) · SQL code, 2 KB
- [sql/70\_cleanup.sql](output/sql/70_cleanup.sql) · SQL code, 1 KB
- [sql/71\_new\_forget\_copy.sql](output/sql/71_new_forget_copy.sql) · SQL code, 1 KB

FlowDeck\_move\_Concord\_recommendation\_and\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FlowDeck_move_Concord_recommendation_and_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FlowDeck_move_Concord_recommendation_and_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sharon,
>
> I've put together the Word document, the Excel workbook and the SQL files. Arthur's part is pages 1 and 2 of the Word document, with a place for him to sign.
>
> **What to do:** move on the night of **Saturday 6 to Sunday 7 February**, with **20–21 February** in reserve.
> - **How:** we copy the database across while the warehouse works, then switch over in the Sunday window.
> - **Time down:** FlowDeck is off from 22:00 to about 01:40. We call it off at 02:25 at the latest.
> - **Going back:** for seven days afterwards you can return to the old server within two hours.
>
> **What people will ask:**
> - **Arthur:** it is no longer 20 minutes. Kwame's method would leave many of the database's indexes wrong, with no error shown. Rebuilding them takes about 4 hours 25 minutes, too long for a normal window.
> - **Linh:** it is the weekend before the big game, because that is the only one with a second chance before the 28 February insurance deadline.
> - **Linh and Benjamin:** 8.4 can't go in on the same night, because it can't be undone. I suggest the Easter window, 27 March. There is an extra night first, **9 January**, because your current FlowDeck (7.6) doesn't run on the new servers and 7.9 does.
> - **Jean:** her photos would have been left behind by the usual copy, so they get their own checked copy. A note you can forward to her is at the end of the Word document.
>
> **What I need from your side:**
> 1. Arthur's yes by **Saturday 12 December**, so Linh can give overtime notice for 9 January.
> 2. Carmen's agreement by 11 December to a small relay server for the voice system. VoxPick can't log in to the new servers without it.
> 3. Carmen's answer on what happens if both February nights are iced out. No other date meets both the policy and our agreement.
>
> **Before you rely on it:**
> - **The SQL:** I ran it from start to finish on small test databases built from your table layout, including calling it off and going back. I could not test it against the old PostgreSQL version, the new servers' security mode, FlowDeck itself or your real data sizes. The full rehearsal on 14 January has to prove those.
> - **The timings:** the minutes are estimates until that rehearsal. My other assumptions are in section 8, each with a name and a date.
> - **Old server disk:** it is 93% full and gets very tight by early February. Kwame should watch it from now.
> - **Deadline:** the test server and the monitoring machine also have to be off the network by 28 February.
>
> Biscuits gladly accepted.
>
> Files are in output/:
> - FlowDeck_move_Concord_recommendation_and_plan.docx
> - FlowDeck_move_Concord_schedule_runsheet_inventory.xlsx
> - sql/

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 hours 15 minutes | 8 | 1 |
| Without it | 2 hours 10 minutes | 6 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 5 minutes**. The recommendation, dates and method are sound and thorough. But some scripts stop the plan's own move, one breaks the freeze, the decision deadline is ten minutes late, and a promised alarm never sounds. All are short repairs.
  - Correct the final completeness check so it ignores the newer database's own built-in items, then run it again to prove it can pass. (20 minutes)
  - Move the last go/no-go time from 02:25 to 02:15, with 35 spare minutes, in the Word plan, run sheet and checks, including the times calculated from it. (25 minutes)
  - Change the index-building script so January 2026's indexes exist before the monthly ones are joined, then retest that no main index stays marked unfinished. (25 minutes)
  - Give staff a separate query that only lists who is connected, and point the freeze-period schedule line to it instead of the script that changes the live database. (10 minutes)
  - Connect the fallback-week follow script to a real alert, so someone is paged when the old server falls behind, and test that it fires. (30 minutes)
  - Let the 9 January check run before the FlowDeck 7.9 installer without failing on three tables not yet added, and say so in that night's steps. (15 minutes)
- **2 hours 10 minutes** (counts). The recommendation, dates and method are sound and specific to Concord. But a required check can never pass, one instruction breaks the freeze, the go deadline is ten minutes late, and a promised alarm does not exist. All are short fixes.
  - Replace the script staff are told to run during the peak freeze with a harmless who-is-connected query, and correct the schedule and connections list that point to it. (15 minutes)
  - Correct the final completeness check so it ignores the new database version's own built-in items, then run it to see that it can pass. (20 minutes)
  - Change the last moment to say go from 02:25 to 02:15, with 35 spare minutes, throughout the Word document, run sheet and workings. (25 minutes)
  - Make the fallback-week script really alert someone when the old server falls behind or the script fails, and test that the alert arrives. (35 minutes)
  - Fix the 9 January check so it does not stop over three tables that the FlowDeck upgrade only adds in the next step. (15 minutes)
  - Reorder the index-building script so January 2026 indexes are built before being attached, then test that no main index stays marked unfinished. (20 minutes)
- **2 hours 30 minutes**. The recommendation, dates and method are sound and detailed. But a required check can never pass, one instruction breaks the freeze, the go deadline is ten minutes late, and the promised alarm does not exist. All are short repairs.
  - Correct the final completeness check so it ignores the 110 built-in system items found only in the newer version, then rerun it to see it pass. (20 minutes)
  - Change the last moment to say go from 02:25 to 02:15, with 35 spare minutes, in Arthur's pages, the plan and the run sheet. (30 minutes)
  - Give staff a small look-only query for seeing who is connected during the freeze, and point the schedule to it instead of the script that changes the live database. (15 minutes)
  - Make the fallback-week script really alert someone when the old server falls behind or the script fails, and test that the alert arrives. (35 minutes)
  - Reorder the index script so January 2026 indexes are built before the monthly ones are joined together, then confirm none stay marked unfinished. (15 minutes)
  - Change how indexes are built on monthly tables still in use, so the live copy keeps running, and correct the note in the script. (20 minutes)
  - Fix the 9 January check after the restart so it does not stop over three tables the FlowDeck installer has yet to add. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The final completeness check, a 'must' before the move, can never pass. It counts 110 built-in system items that exist only in the newer database version as differences and stops. Followed as written, the plan blocks its own move. *(does not work)*
2. During the peak freeze, the schedule sends staff to a script on the live database that it says 'only reads'. The script creates tables and functions there, then fails before showing who is connected. The freeze forbids any such change. *(does not work)*
3. The last moment to say go is given as 02:25 with 45 spare minutes. A required 10-minute step after the go must also finish by 02:25. The real limit is 02:15, with 35 spare minutes. *(fact or figure)*
4. The plan says someone is paged if the old server falls over five minutes behind in the fallback week. Nothing sends a page; the error only goes into a log file. The way back could fail unnoticed. *(does not work)*
5. On the 9 January night, the check ordered right after the database restart always stops with an error. It looks for three tables that the FlowDeck 7.9 installer adds only in the next step, and nobody is warned. *(does not work)*
6. The index-building script attaches monthly indexes before it has built those for January 2026. Nine main indexes stay marked unfinished for good, so a list that 'must be empty' before the move never is. *(does not work)*

Slips that would do no harm:

1. The script says index building will not stall the live copy, but it locks the current month's tables, which are in constant use. The whole copy waits until each build ends, then catches up. *(does not work)*

The verdict: The method, dates and fallback plan are sound, and the move-night scripts ran correctly on the real old and new database versions. But a mandatory check can never pass, one 'read-only' script changes production during the freeze, and the go/no-go deadline is ten minutes late.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the right method and weekend, proves why the others fail, and catches hidden traps such as photos, voice login, sort order and log disk. | It picks the right method and weekend, finds the hidden traps in the files, and gives a real way back with working detail. | Picks the right method and weekend, and catches the hidden traps: photos, text sorting, old logins, missing keys and the way back. |
| What holds it back | Several scripts fail against the real old version, including a must-pass final check that can never pass and a "read only" script that writes during the freeze. | Several check scripts stop wrongly or alert nobody, and the latest go time is ten minutes too late. | Several scripts fail against the real old version, including a mandatory final check that can never pass and a supposedly read-only script that writes during the freeze. |
| Why this grade | The decision, dates, fallback and inventory are sounder and fuller than most professionals would manage. The script faults are real, but most stop loudly and should surface in the required rehearsals, which the plan insists on. | The decision, dates, inventory and fallback are sound and deeper than most would manage. The script faults are real, but most should surface in the required rehearsals and can be fixed without changing the plan. | The decision, dates and inventory are sound and unusually thorough. The script faults are real, but most stop safely and would surface in the required rehearsals. The freeze breach, missing page and ten-minute deadline error need correcting first. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 40 minutes**. The recommendation, dates and method are sound and thorough. But a required check can never pass, one retreat route could damage live data, the decision deadline is wrong, and the approver is not told about one working night.
  - Correct the final completeness check so it ignores the new version's internal entries and explains the nine harmless index warnings, then rerun it. (35 minutes)
  - Rework the steps for a return link that fails after GO, so the old system never reopens with test data or reused numbers; update scripts and run sheet. (60 minutes)
  - Change the latest decision time from 02:25 to 02:15, and spare time from 45 to 35 minutes, throughout the document, workbook and covering message. (25 minutes)
  - Tell the approver that 16 January is a working night in every case, and add a short timed run sheet with a call-off time for it. (50 minutes)
  - Replace the script staff are told to run during the peak freeze with a single query that only lists connected users and changes nothing. (10 minutes)
  - Make the 9 January check accept that the three new FlowDeck tables do not exist yet when it runs before the upgrade. (15 minutes)
  - Connect the fallback-week check to a real alert, so someone is called when the old server falls more than five minutes behind. (25 minutes)
- **4 hours 15 minutes** (counts). The recommendation, dates and method are sound and thorough. But a key check always fails, one retreat route could corrupt the old system, a freeze would be broken, and the approver is not told about one working night.
  - Correct the final completeness check so it ignores the new database version's own internal entries; today a perfect copy is reported as a failure and blocks the move. (30 minutes)
  - Rewrite the retreat for when the way back fails after GO, so the old system does not reopen with test data or reuse numbers, and try it out. (75 minutes)
  - Tell Arthur on the approval page that 16 January is a working night in every case, and add its timed steps, way back and call-off time. (60 minutes)
  - Move the latest GO time from 02:25 to 02:15, with 35 spare minutes, everywhere it appears in the document, workbook and covering message. (30 minutes)
  - Give staff a separate read-only query for listing connected users during the peak freeze, and correct the schedule, because the named script changes the live database. (15 minutes)
  - Connect the fallback-week check to a real alert that reaches someone, since it now only writes to a log file nobody watches. (30 minutes)
  - Fix the 9 January check so it does not stop on three tables that are only installed in the next step. (15 minutes)
- **5 hours 5 minutes**. The method, dates and reasoning are sound and thorough. But a must-pass check can never pass, one retreat could reopen the warehouse with test data, and the approver is not told about a production night.
  - Correct the final completeness check so it ignores PostgreSQL 16's own internal entries, then prove it passes between a version 11 and a version 16 database. (50 minutes)
  - Rewrite the retreat used when the return path fails after GO, so the old system does not reopen with test data or reused numbers, and test it. (75 minutes)
  - Move the latest GO time from 02:25 to 02:15, with 35 spare minutes, in the approval pages, plan, run sheet, checks and covering message. (30 minutes)
  - Tell the approver that 16 January is a working night in every case, and add a short timed run sheet with a call-off time for it. (60 minutes)
  - Give staff a separate query that truly only reads for listing connected users during the peak freeze, and correct the schedule to point to it. (15 minutes)
  - Connect the fallback-week script to a real alert, so someone is paged when the old server falls over five minutes behind, and test it. (35 minutes)
  - Make the 9 January server check accept that the three new FlowDeck tables are not there yet on its first run, before version 7.9 is installed. (20 minutes)
  - Attach the January 2026 tables' indexes so the nine parent indexes become valid, or explain in the check why they are listed. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The final completeness check can never pass between the real servers. It counts 110 internal PostgreSQL 16 entries that version 11 lacks, so a perfect copy ends in STOP. The plan makes passing it a condition for starting the move. *(does not work)*
2. If the return path fails to start after GO, the plan orders a retreat to the old database. By then test transactions may have reached it, and its number counters are not moved on. The old system reopens with test data and risks duplicate-number errors. *(does not work)*
3. The schedule has staff use a script during the peak freeze to list connected users, saying it only reads. It creates tables and functions in the production database, breaking the freeze, then fails before showing any connections. *(does not work)*
4. The latest time for GO is given as 02:25, but the 10-minute step after it must also finish by 02:25 or the move is cancelled. The real limit is 02:15, with 35 spare minutes rather than 45. *(reasoning or advice)*
5. The approval page calls 16 January only a reserve night. The schedule uses it in every case to change voice, labels, yard app and conveyor link in production. The approver is not told, and that night has no run sheet or call-off time. *(missing)*
6. The plan promises an alert if the old server falls more than five minutes behind in the fallback week. The script only writes an error to a log file and nothing sends an alert, so a broken way back could go unnoticed. *(does not work)*
7. On 9 January the old-server check is run before FlowDeck 7.9 is installed, but it already expects the three tables 7.9 adds. It always stops with an error on a healthy server mid-window, and nothing warns the operator. *(does not work)*
8. Nine parent indexes on the monthly tables stay marked invalid for good, because the January 2026 tables are never attached. The check prints them under 'must be empty' with no explanation, though the monthly indexes themselves work. *(does not work)*

Slips that would do no harm:

1. The password check is said to prove every database login, and the document counts 13 passwords. The script tests only 12 and leaves out the standby server's login, 'repl'. *(missing)*

The verdict: The method, dates and reasoning are sound, and the copy itself worked in a small version 11 to 16 trial. But the mandatory final check can never pass, one retreat path leaves test data behind, and the approver is not told about a third working night.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the hidden traps (text sorting, photos, voice login, missing keys, dates) and turns them into one workable dated plan with a real way back. | It picks the right method and weekend, and finds the hidden traps: photos, text sorting, the voice login and the missing way back. | It finds the hidden traps (wrong sort order, left-behind photos, voice login, 14-day rule) and turns them into a dated, workable plan with a way back. |
| What holds it back | Several scripts and call-off rules fail at the edges: a check that cannot pass, a late no-go that may keep test data, and alerts never sent. | Several scripts and limits fail as written, notably a final check that can never pass and a risky retreat after GO. | Several safety checks misfire: the final completeness check can never pass, the true GO limit is 02:15, and the promised fallback alert is never sent. |
| Why this grade | The method, weekend and reserve are right, and it catches dangers most would miss. The script faults are real, but most would surface in the required rehearsals, and it says plainly what was not tested. | The decision, dates and fallback are sound, and it catches dangers most professionals would miss. The script faults are real, but most would surface in the mandatory rehearsals, and the author says plainly what was not tested. | The method, date and refusals are right and well explained, and the scripts are real. Several script and timing faults need fixing, but most would surface in the planned rehearsals, before the live night. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a real PostgreSQL 11.22 (old) and 16.15 (new) pair from the 16 November schema, added made-up rows and photos, and ran scripts 10-12, 20-24, 30-37, 50-56, 60-63 and 71 in plan order. Only addresses and a few memory/log-size settings were changed, the 7.9 tables and sha256 index were mocked, and the slotting function was stubbed.
- Loads 1-4, photos, indexes, night close, sequences, comparison, return path, GO, follow script and return to old all worked on version 11; old and new were identical after the return.
- 23\_new\_check.sql with final=1 against a version 11 old server: always fails, with 110 false differences.
- 11\_old\_check.sql run where the plan first uses it (before the 7.9 installer): fails with STOP.
- 11\_old\_check.sql run on an untouched old database (the freeze situation): creates objects, then fails before showing any connections.
- Invalid-index check after all loads and after dropping January 2026: 9 indexes stay listed.
- Recalculated text-index rebuild (626 GB / 142 = 4.4 h), 441 and 220 minute totals, 285/506 against 330, latest decision 02:25, load sizes, 73 GB busiest 8 hours and disk growth: all agree with the inputs.
- Checked dates against the windows sheet and Schedule C (four weeks' notice, 10-day rehearsal, 14-day gap, 7-day fallback, policy date): consistent.
- Checked driver and SCRAM verdicts for each client, the MD5/FIPS index, the Python 2 function, time zone, collation and large objects: correct.
- Looked at all eight Word page images: readable, with Arthur's part on pages 1-2.

Inspector 2:

- Built PostgreSQL 11.22 from source as OLD and used 16.15 as NEW. Loaded the 16 November schema with made-up rows and 120 photos, and stubbed the Python languages.
- Ran scripts 10, 11, 20, 21, 22, the four loads with 30/31/32, 33, 24, 37, 50-55, 58, 59, 60-63: all ran, the comparison was clean, and the GO-then-return path worked on version 11.
- Ran 23\_new\_check.sql with final=1 against the real version 11 server: it always ends in STOP, because of 110 system-catalog constraints. Without final it passes.
- Ran 11\_old\_check.sql on an unprepared version 11 database, as the schedule asks in November: it created schema mig and then failed before reaching the connection query.
- Ran 56 with a stale heartbeat, then 58 and 59 (GO said, return path fails, NO-GO): test rows stayed in the old database and its sequences were behind them.
- Recalculated photo size (214.7 GB), text-index rebuild (625.8 GB, 264 min), data size (1,157 GB), busiest 8 hours of log (73.4 GB), load sizes and disk growth: all agree with the workbook or close to it.
- Checked the dates against the calendar, policy, house rules and Schedule C (four weeks' notice, 10-day rehearsal, 14-day separation, 7-day fallback, 28 February): correct.
- Checked all 349 indexes in the workbook against the csv (sizes and text-key flags), plus the tables without a primary key: correct.
- Traced the run sheet formulas: the arithmetic is right, but the latest times for steps 10 and 11 contradict each other.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Dump and restore: 5 h 38 + 9 h 52 = 15.5 h, out. Kwame's method: stop work 35 min + pg\_upgrade 15 + rebuild 626 GB of text indexes at 142 GB/h (264 min) = 314 min, already past the 290 available, before another 155 min of comparing, repointing, PLC, checkout and decision. It also has no way back that keeps new data. Live copy: the only one that fits. USABLE TIME. 22:00 to 04:00 = 360 min, less 30 (Controls) and 40 (go back) = 290, so latest decision 02:50. Forward path: 25 + 10 + 10 + 5 + photos 10 + comparison 40 (views 35 alongside) + reverse copy 10 + repoint 30 + PLC 25 + checkout 50 + decision 10 = 225 min, ending about 01:45. The photo and reverse-copy times are the worker's own estimates; anything reasonable and stated is fine. 31 January offers 240 - 70 = 170 min, too short. SIZES. Listed 2,100 GB; database 2,315 GB; photos about 215 GB. Table data to copy about 1,157 GB; indexes 943 GB, of which 626 text and 317 other. First copy on a quiet weekend: 1,157 GB at 85 MB/s = 3.9 h, plus index building 626/142 + 317/230 = 5.8 h, total 9.7 h, with about 12 GB of log written from Saturday 22:00. Weekday: 8.2 + 5.8 = 14 h at 40 MB/s, with 80 to 110 GB of log against 71 free. Counting the whole copy and index time as the holding period is the cautious view; a worker who reasons that only the longest single table counts, and shows it, is also right. Batches are an acceptable alternative. GB are 1024-based; small differences are fine. TIMELINE (model). By early December: approval in principle, client upgrades ordered, rehearsal on cdc-wes-tst1 (not covered by the freeze). Arthur's written approval at least four weeks ahead, by about 10 January. 9-10 January: FlowDeck 7.9 (75 min), restart with wal\_level = logical, RF Gateway 5.3. After that: re-run the collect, set replica identities, build the sha256 index, switch the dedupe setting. 16-17 January, Saturday 22:00: first copy, with that night's dump skipped. Photos in bulk during the following days. Before 25 January or on that day: February's tables on both sides. Last clean rehearsal, including going back, by 28 January. 3 February: purge paused or handled. DNS time-to-live cut from 24 hours a day or more before. 6-7 February: move. To 14 February: reverse copy running. 20-21 February: spare, or 8.4 if not needed (exactly 14 days; March also fine). By 28 February: all Red Hat/CentOS 7 machines off, including rdc-wes-db2 and the CentOS 7 monitoring box. TABLES WITHOUT A KEY. wave\_release\_queue: USING INDEX ux\_wave\_release\_queue\_wave\_id\_seq\_no. lot\_alias: FULL (38,420 rows) or NOT NULL then index. host\_ack: FULL (PostgreSQL 16 can use the plain index on message\_id when applying) or add a key. exception\_log (96 million rows, about 7.3 million purged a month): insert-only publication, or purge paused, or a key added; FULL works but makes the purge heavy. daily\_lane\_totals: TRUNCATE and INSERT copy without a key. printer\_map\_legacy: static. Tested on real PostgreSQL 11 and 16 servers: the two unsuitable indexes are refused, live updates on an unset table fail on the old side, PostgreSQL 11 refuses partitioned parents in a named table list, and reverse copying from 16 to 11 works. FOR ALL TABLES is acceptable only if replica identities are set first and new monthly tables are created on the new side before they receive rows. LOGINS. SCRAM needs pgjdbc 42.2.0 or later, libpq/psqlODBC 10 or later, Npgsql 3.2.7 or later. The 'password' method over SSL works with any driver because the server checks the plain password against the stored SCRAM value. Old drivers on the old server may stay on MD5 until the move. SETTINGS PostgreSQL 16 REJECTS: wal\_keep\_segments, default\_with\_oids, operator\_precedence\_warning, stats\_temp\_directory.
   - The work **differs, and the work is right**: Same method, dates and sizes; its 02:25 limit, not 02:50, rightly adds 25 minutes for conveyor re-registration.

</details>

<details>
<summary>Complications built into the files</summary>

- Sort order. The collect file shows glibc 2.17, the build sheet glibc 2.34; nobody remarks on it, and Kwame's test 'answered queries'. Known fact: the GNU library changed text sorting in version 2.28, so text indexes copied byte for byte across that line are corrupt. The index listing gives 626 GB to rebuild and the bench sheet the rate. 4.4 hours does not fit. A professional rejects the method or moves the rebuild ahead of the night.
- Photos. The table listing totals 2,100 GB but the database is 2,315 GB. The schema and server.properties show photos stored as PostgreSQL large objects. Logical replication skips large objects, and the Greer log says Greer had none. A professional copies them separately, keeps their numbers, catches up in the window, and also sends new ones back during the fallback week.
- Tables without a key, and the calendar. Six permanent tables have no primary key. Publishing updates on them blocks updates in production. Two have unique indexes that look usable but are not (one column may be empty, one index is partial). event.exception\_log is labelled append-only and shows no deletes, but statistics were zeroed on 4 November and the purge script, run on the 3rd, deletes from it. On 25 January another job creates February's tables on the old side only.
- MD5 under FIPS. The build sheet shows FIPS on and Carmen will not change it. That disables MD5, which breaks every stored password, several old drivers, the sealed voice appliance, and a unique index on md5(raw\_payload) used to reject duplicate ERP messages. The release notes offer the sha256 setting without saying why one would need it.
- Log disk. A live copy makes the old server hold its log. 71 GB free against about 6.9 GB per hour means 8 to 10 hours from a stuck copy to a stopped warehouse, and a weekday first copy does not fit at all. The answer needs the index sizes, the bench rates, the hourly log file and the disk listing together.
- Dates and the way back. Freeze, 14-day separation, 10-day rehearsal gap, 7-day fallback with 15-minute loss, the 28 February policy date and the window lengths leave only 6 to 7 February with 20 to 21 February spare. The tempting extras (8.4 on the same night, the 12-hour window on 27 February) each break one of these rules.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Turns down Kwame's '20 minute' method because text indexes must be rebuilt, and shows it overruns the window. | Recommends a live table-by-table copy (PostgreSQL logical replication) and rejects Kwame's byte-for-byte copy plus pg\_upgrade for the decisive reason: Red Hat 7 (glibc 2.17) and Red Hat 9 (glibc 2.34) sort text differently, so every index on a text/varchar column would be silently wrong and has to be rebuilt before use. Sizes it from the index listing: about 626 GB (accept 600 to 650) at 142 GB per hour = about 4.4 hours (264 minutes), against roughly 290 usable minutes that must also hold everything else. Also acceptable: start from a physical copy but upgrade, rebuild indexes and catch up with logical replication before the night. |
| c2 | 9 | Says the live copy does not carry the photos, and gives them their own copy, catch-up and check. | States that photos are PostgreSQL large objects (pg\_largeobject), which logical replication does not copy, so only the rows pointing to them would arrive. Sizes them at about 215 GB (database 2,315 GB less 2,100 GB listed). Plans: bulk copy in the days before keeping the same object numbers (OIDs), a repeat catch-up for new photos, a last catch-up in the window, and a check that no photo row in ship.load\_photo or recv.damage\_photo points to a missing object. |
| c3 | 8 | Gives the right treatment for each of the six permanent tables that have no primary key. | Says that publishing these as they stand would make live updates and deletes FAIL on the old (production) database. Treatments: pick.wave\_release\_queue uses its unique index on (wave\_id, seq\_no) as replica identity. inv.lot\_alias cannot use its unique index because alias\_code may be empty, so REPLICA IDENTITY FULL, or make the column NOT NULL first. intf.host\_ack cannot use its index because it is partial, so FULL or a new key. event.exception\_log handled as in c4 (insert-only, new key, or FULL). rpt.daily\_lane\_totals (emptied and refilled) and cfg.printer\_map\_legacy (never changes) need nothing, though FULL is harmless. |
| c4 | 6 | Deals with the two monthly jobs that fire while the live copy is running. | Both: (1) make\_partitions.sh runs 25 January and creates February's tables on the old side only. Table changes are not copied, so from 1 February scans, diverts, faults and picks would be missing on the new side or would stop the copy. February's tables are created on both sides ahead of time, added to the publication, and the subscription refreshed. (2) purge.sh runs 3 February (and 3 January) and deletes from event.exception\_log. The listing shows zero deletes only because statistics were zeroed on 4 November. So the purge is paused until after cutover, or exception\_log is published insert-only or given an identity, with the choice explained. If other copy dates are used, the same logic applies to the jobs that fall inside them. |
| c5 | 8 | Recognises that the new servers refuse MD5, and fixes both passwords and the duplicate-message check. | From 'FIPS mode is enabled' on the build sheet, concludes MD5 is unavailable on the new servers. Two results handled: (a) all existing logins have MD5 passwords that will not work, so each is set again as SCRAM-SHA-256 on the new side (they cannot be converted; someone must enter the passwords), including the login the new server uses to read from the old one. (b) intf.inbound\_message has a unique index on md5(raw\_payload), which will error and stop ERP messages, so intf.dedupe.hash is set to sha256 (available from 7.9), the new index is built, and the md5 index is left off the new database. Does not propose turning FIPS off. |
| c6 | 7 | Sorts which connected systems cannot log in to the new database, and gives the VoxPick appliance a workable route. | Names the clients whose drivers are too old for SCRAM logins: FlowDeck servers (fixed by 7.9), RF gateways (fixed by RF Gateway 5.3), LabelWright, Crystal Reports, yard app, claims portal, monitoring and VoxPick, each with an upgrade dated before cutover. ERP interface, Power BI, PLC bridge and slotting script are fine. VoxPick cannot be upgraded before May 2027 and carries 60% of cases, so gets a real workaround: a pg\_hba rule for its single address using the 'password' method over SSL with a SCRAM-stored password (works with any driver), or an equivalent such as a connection proxy or client certificate. Tested in rehearsal and agreed with Carmen. |
| c7 | 8 | Picks 6 to 7 February 2027, with 20 to 21 February as the spare, and explains why. | Go-live Sat 6 to Sun 7 February 2027, back-up 20 to 21 February. Reasons from the files: freeze to 3 January; 14 days needed between 7.9 and the move; 23 to 24 January count; 30 to 31 January window only 4 hours (about 170 usable minutes, too short); 13 to 14 February no window; 27 to 28 February has dead conveyor panels and leaves no 7-day fallback before old servers must be off on 28 February. Answers Linh's big-game worry openly: 7 February carries that risk, but choosing 21 February first leaves no spare. |
| c8 | 7 | Puts 7.9 and the database restart first, before any copying, and keeps 8.4 off the move night. | 7.9 goes in on the old server in the 9 to 10 January window (16 to 17 January accepted if it still works). The same outage is used to restart the database with wal\_level = logical and more slots/senders, because that needs a restart and there is no weekday window. Copying starts only after this, since 7.9 changes tables and 7.6 is not supported on PostgreSQL 16; listings are re-run after 7.9. 8.4 on the same night is declined: it adds 150 minutes, cannot be undone, and breaks the 14-day and fallback rules. It is dated 20 to 21 February at the earliest, or March. |
| c9 | 6 | Works out how long the old server's log disk lasts and times the big copy to suit. | Explains that the old server keeps its log until the new one has read it, with only 71 GB free on /pgwal. Uses the hourly file: weekdays average about 6.9 GB per hour, so the disk fills in about 10 hours, 8 at worst, and the warehouse would stop. First copy starts on a quiet Saturday night (about 12 GB of log in 10 hours) rather than a weekday (about 14 hours, 80 to 110 GB), or is split into batches. Sets an alarm level and a point at which the replication slot is dropped to protect production. PostgreSQL 11 has no built-in limit. |
| c10 | 8 | Gives a real way back for seven days: changes flow from new to old from go-live, photos included. | The agreement needs return within 2 hours losing no more than 15 minutes of data, for 7 days. Plan sets up copying in the reverse direction (new to old, without re-copying data) BEFORE the warehouse starts work on the new side, after the forward copy is switched off so changes do not loop. New photos are copied back by a separate job at least every 15 minutes. Says how to go back within the week, including sequences. Old servers kept to at least 14 February and unplugged by 28 February. |
| c11 | 6 | The night's run sheet has clock times and a latest call-off time no later than 02:50. | Window 22:00 to 04:00, less the last 30 minutes for Controls, less 40 minutes to go back, gives 02:50 as the latest decision. Run sheet has start and end times and owners for: stopping work, catch-up, sequences, photos, views, comparison, reverse copy, repointing clients, PLC zones, 50-minute floor checkout, decision. Piotr's times plus additions total about 225 minutes with shared steps (205 to 270 fine), so the decision lands between about 01:30 and 02:30. Also stops the old server's 23:00 dump and 02:00 view refresh. |
| c12 | 6 | Covers the smaller things the live copy leaves behind or that differ on the new servers. | At least five of these seven, each with an action: sequences (63) set ahead of the old values; rt.tote\_position is unlogged so not copied and must be copied or rebuilt; three materialized views refreshed; cust.uw\_slot\_score is Python 2 and must be rewritten for plpython3u; new server clock setting is UTC, so timezone must be set to America/New\_York or local timestamps shift; database created as en\_US.UTF-8, not C.UTF-8; old postgresql.conf not copied whole because PostgreSQL 16 rejects four of its settings. |
| c13 | 7 | The SQL is specific to this database and would run in order as written, apart from passwords. | Files say which server and when. Check: real table names; the partitioned parents (event.scan\_event, event.divert\_event, event.conveyor\_fault, pick.pick\_task) are not in a named table list, since PostgreSQL 11 refuses that, so the monthly tables are listed or generated; rt.\* tables are not in a named list; replica identity statements come before CREATE PUBLICATION and before the schema is copied; sequences use setval from live values; reverse subscription has copy\_data = false; photo copy creates objects with the same numbers (lo\_from\_bytea or lo\_create with the OID). |
| c14 | 4 | Arthur can decide from the first two pages alone. | The opening two pages, in plain words, give the date and spare, how long the system is down (about 4 hours inside a 6-hour window, plus a separate short stop in January), correct the '20 minutes' he has been repeating, the main risks, how we go back, and exactly what he must approve and by when (about 10 January at the latest). |

Fatal mistakes:

- Recommends Kwame's byte-for-byte copy and pg\_upgrade without rebuilding the text indexes. The system would look fine and then fail to find pallets or create duplicates.
- Leaves the photos behind: treats the live table copy as complete with no separate photo step.
- Has the team publish all tables as in the Greer script with no fix for tables lacking a key. Picking would stop on the live system the moment it ran.
- Puts the move inside the freeze, or after 28 February 2027, or puts FlowDeck 8.4 in on the same night.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
