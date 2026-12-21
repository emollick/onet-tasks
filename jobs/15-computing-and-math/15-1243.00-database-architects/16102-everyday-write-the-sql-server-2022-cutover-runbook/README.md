# Write the SQL Server 2022 cutover runbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16102

> **O\*NET task:** Plan and install upgrades of database management system software to enhance database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a timed runbook and T-SQL scripts to move six production databases from SQL Server 2016 to a new 2022 server in one overnight window. |
|:---|:---|
| Employer (invented) | Shawmut Provision Company (foodservice distributor), Boston, MA |
| To hand over | Word runbook and zip of T-SQL scripts (setup, cutover, rollback) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **2 hours 20 minutes**, so 92.7% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 20 minutes, 2 hours 35 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Thibodeaux  
> **Sent:** Tuesday, June 30, 2026 9:24 AM  
> **Subject:** FW: CHG-20418, SQL04 upgrade, slot confirmed
>
> Good morning!
>
> We got the weekend we wanted (Debra's note is below), so it's time for the runbook. Would you write it, along with the scripts?
>
> This moves our six production databases off SPC-SQL04, on SQL Server 2016, and onto SPC-SQL11, on 2022. The method is the one Arjun rehearsed on Saturday, and we're staying with it. He'll be at the keyboard on the night, and I'd like him to be able to run the whole thing from your document, from configuring the new server this week through to reopening, or going back if we have to.
>
> Please send me:
>
> - the runbook, as a Word document
> - a zip of the T-SQL scripts it calls: SQL11 setup, the cutover, and the rollback. Anything that has to be exported live from SQL04, like password hashes and job definitions, can be a script that generates it.
>
> Monday, July 6 at noon would be perfect. That gives me time to read it before CAB.
>
> Attached are Arjun's inventory of SQL04 and his rehearsal log, the assessment output, Darnell's build sheet for SQL11, Justin's list of connections and tests, and our upgrade standard.
>
> Thank you so much. The order desk has waited a long time for a faster server, and I'm really glad you're on this one.
>
> Carmen
>
> ---------- Forwarded message ----------  
> **From:** Debra Mills  
> **Sent:** Monday, June 29, 2026 4:10 PM  
> **To:** Carmen Thibodeaux  
> **Cc:** Tammy Drummond  
> **Subject:** CHG-20418, SQL04 upgrade, slot confirmed
>
> Hi Carmen,
>
> Your window is Saturday, July 11, 7:00 PM to Sunday, July 12, 6:00 AM. Tammy confirmed that the last Saturday truck is checked in by 6:15 PM, and that the Sunday crew starts picking Monday's loads at 6:00 AM, so everything has to be up by then.
>
> CAB meets Tuesday, July 7 at 10:00. Please have the runbook and scripts attached to the change by then.
>
> Good luck, and thank you for planning this one so carefully!
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [App\_connections\_and\_tests.xlsx](inputs/App_connections_and_tests.xlsx) · Excel workbook, 8 KB
- [DB-STD-07\_Upgrades\_and\_server\_moves.docx](inputs/DB-STD-07_Upgrades_and_server_moves.docx) · Word document, 40 KB
- [DMA\_assessment\_SPC-SQL04.csv](inputs/DMA_assessment_SPC-SQL04.csv) · CSV table, 4 KB
- [Rehearsal\_2\_log.xlsx](inputs/Rehearsal_2_log.xlsx) · Excel workbook, 10 KB
- [SPC-SQL04\_inventory\_2026-06-29.xlsx](inputs/SPC-SQL04_inventory_2026-06-29.xlsx) · Excel workbook, 17 KB
- [SPC-SQL11\_build\_sheet.pdf](inputs/SPC-SQL11_build_sheet.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-20418\_Runbook.docx](output/CHG-20418_Runbook.docx) · Word document, 57 KB
- [CHG-20418\_Scripts.zip](output/CHG-20418_Scripts.zip) · ZIP archive, 65 KB

CHG-20418\_Runbook.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG-20418_Runbook.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHG-20418_Runbook.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Carmen,
>
> The runbook (16 pages, Word) and the zip of 38 T-SQL scripts are ready for CAB. Arjun's method is unchanged.
>
> **The scripts have not been run.** I had no SQL Server here, so I could only check their text. In Task 2 Arjun checks the syntax of every script on SQL11, where nothing is executed. Task 7 is a small restore test. Please don't let either be skipped.
>
> **The night**
>
> | | Time |
> |---|---|
> | Applications stop | Sat 19:00 |
> | Planned go / no-go | Sun 02:25 |
> | Latest go / no-go | Sun 03:45 |
> | Planned reopening | Sun 03:05 to 03:15 |
> | Rollback, if needed | 1 h 45 min, possible until we reopen |
>
> The times come from the second rehearsal, without its two faults. Both are now fixed during setup. The ten minutes for reopening are my allowance.
>
> **What I added to the rehearsed method**
> - **EDI:** No real partner traffic goes through SQL11 before your "go". Otherwise a rollback could send invoices or acknowledgements twice, or lose orders. Joe needs a holding folder for incoming files.
> - **ReportStage:** It will be read-only when its last backup is taken, as Arjun planned but did not rehearse. The test in Task 7 covers it.
> - **Application logins:** Three of them, including the order desk's, get in today because they own their database. The standard makes sa the owner, so the script gives each its own access.
> - **Rollback:** The script also restores a setting EDIHub needs on SQL04, which the rollback test didn't check.
>
> **From you**
> 1. Who steps in if Arjun can't go on? He is the only DBA listed, and his work starts with the 1:00 AM restore on Saturday. That restore can start as late as 8:00 AM.
> 2. Can Tammy take a call at 2:25 AM, and as late as 3:45?
> 3. Are you happy to send Debra the three status emails? I put your name on them.
>
> Item search was the only transaction slower in rehearsal, by 9% against a 20% limit. Appendix C lists my assumptions for Arjun to confirm by Thursday, July 9. If it's a no-go, SQL04 runs on past the end of Microsoft support on July 14.
>
> The generated logins file holds password hashes, so it should not be attached to the change.
>
> Files are in output/:
> - CHG-20418_Runbook.docx
> - CHG-20418_Scripts.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 20 minutes | 5 | 2 |
| Without it | 2 hours 25 minutes | 6 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 20 minutes**. The plan, timings and most scripts are sound and thorough. But job setup will fail, a connection script will probably stop mid-move, and the go and rollback rules could mislead people on the night.
  - Rewrite the script that redirects two other servers' stored connections so it recreates them, with passwords from the vault, and works both in the move and when going back. (45 minutes)
  - Move creation of the 13 business jobs to after the databases are running on the new server, and adjust the setup check, later check and instructions to match. (35 minutes)
  - Change the speed check behind the go decision so it measures whole transactions, such as a complete order save, instead of single database statements. (40 minutes)
  - State everywhere that going back ends when the live jobs are switched on, not when the maintenance page comes down, including the late-decision case. (15 minutes)
  - Correct the runbook's warning against rerunning the script that locks the old server, so it agrees with the script, which can safely be run again. (5 minutes)
- **2 hours 25 minutes** (counts). The plan, timings and most scripts are sound and detailed. But as written, setup would fail at the jobs step, a redirect would probably stop mid-cutover, and the go and rollback rules could mislead people on the night.
  - Move creation of the 13 business jobs to after the databases are live on the new server, and move their check out of the earlier setup test. (40 minutes)
  - Rewrite the script that redirects the two linked servers so it recreates them, with vault passwords, for both the cutover and the rollback steps. (45 minutes)
  - Change the speed test for the go decision so it measures whole transactions, such as saving an order, instead of the slowest single database statement. (30 minutes)
  - State everywhere that going back ends when the live jobs are switched on, not when the maintenance page comes down, including the late-decision case. (20 minutes)
  - Correct the runbook's general rule so it agrees that the script locking the old server can safely be run again after a failure. (5 minutes)
  - Say in the first syntax check that script 12 will show one expected error about a missing test database, or change the script to avoid it. (5 minutes)
- **2 hours 25 minutes**. The plan is thorough, well timed and mostly ready to run. But a setup step and a connection script will probably fail, and the go decision and point of no return could mislead people. All are contained fixes.
  - Move creation of the 13 scheduled jobs to after the databases are running on the new server, and move the matching setup check there too. (30 minutes)
  - Rewrite the script that redirects the two stored connections on other servers so it deletes and recreates them, with passwords supplied, for both cutover and rollback. (40 minutes)
  - Change the speed test for the go decision so it times whole transactions, such as a complete order save, instead of the slowest single statement. (45 minutes)
  - Set the point of no return at switching on the live jobs, not at removing the maintenance page, everywhere the runbook mentions it, including the late-decision case. (20 minutes)
  - Correct the instruction that the script locking the old server must not be run again; after a failure it should be rerun. (5 minutes)
  - State in the first syntax check that script 12 will show one expected error about a missing test database. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The runbook creates the 13 business jobs on the new server on July 8, before their databases exist there. SQL Server refuses such job steps, so no jobs are created and the setup check fails. They should be created after the databases come online. *(does not work)*
2. The script that redirects two linked servers (stored connections on other servers) uses a command that refuses the usual kind of linked server. It will probably stop during the cutover and again in a rollback. It should recreate them, or their type should be checked beforehand. *(does not work)*
3. For the go decision, the runbook compares the slowest single database statement with limits set for whole transactions. A slow order save made of many quick statements would pass, giving a false GO. Whole-transaction times are needed. *(reasoning or advice)*
4. The runbook says rollback is possible until the maintenance page comes down. But live partner order jobs are switched on before that, up to 75 minutes earlier after a late GO. Going back then would lose or repeat real orders; the cut-off should be that switch-on. *(reasoning or advice)*
5. The runbook says the script that locks the old server must not be run again once started. The script itself says it can be, and tells the operator to do so after a failure. The script is right, so the operator gets conflicting orders at a critical step. *(fact or figure)*
6. The compulsory first syntax check is meant to show no errors, but script 12 will always raise one because it names a test database that does not exist on the new server. The runbook should say this error is expected, or the script should avoid it. *(does not work)*

Slips that would do no harm:

1. The README says scripts are numbered in the order they are first used, as the company standard requires. In fact 05 runs after 06 and 07, and 09 runs before 08. The runbook's commands are in the right order. *(fact or figure)*

The verdict: A thorough, clear runbook with correct timings, settings and decision times. It cannot be run as written: the job setup fails, the linked-server switch will probably fail, and the speed test and rollback cut-off could lead to a wrong decision or lost orders.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete, timed, minute-by-minute runbook with exact commands, guarded scripts and a real rollback, catching traps the rehearsal missed, such as live partner orders during testing. | A complete, timed runbook with exact commands, clear success checks, guarded scripts and a correct latest go/no-go, covering setup, cutover, rollback and aftercare. | Every step has an owner, time, exact command and success check, backed by guarded scripts that cover setup, cutover, rollback and the week after. |
| What holds it back | Some scripts fail as sequenced: jobs are created before their databases exist, and the linked-server redirect will probably stop mid-cutover. | Several untested steps would stop or mislead the operator, notably creating jobs before their databases exist and the linked-server redirect during cutover. | Several untested steps would fail or mislead: jobs created too early, a doubtful linked-server command, a weak speed check and a rollback cut-off set too late. |
| Why this grade | It covers setup, cutover, go/no-go and rollback more thoroughly than most professionals would. Its faults are real, but two surface days before the night and the redirect script carries a written fallback. | It covers everything asked and handles most technical traps well. A few script and instruction faults need fixing, but most would surface in the pre-window checks or have a written fallback, so it remains solid professional work. | A thorough, usable plan with correct timings and careful scripts. Some steps need correcting first, but most would surface during setup week or have a fallback, and few professionals would deliver this much with fewer faults. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The plan, timings and most scripts are sound and follow the rehearsal. But redirecting two servers could fail mid-move, the speed check could approve a slow system, and a late rollback could lose or repeat partner orders.
  - Rewrite the script that redirects the finance and warehouse servers so it works for any link type, and check both links' settings before the night. (40 minutes)
  - Change the go / no-go speed check to time whole transactions, not single statements, and correct the runbook instructions that rely on it. (45 minutes)
  - For a late go decision, keep the partner order jobs off until the maintenance page comes down, in both the script and the runbook. (25 minutes)
  - Correct the runbook's warning about rerunning the script that locks the old server, so it agrees with the script: rerunning is safe. (5 minutes)
- **2 hours 20 minutes** (counts). The plan, timings and most scripts are sound and follow the rehearsal. But one server switch could fail mid-move, the speed check could approve a slow system, and a late rollback could lose or repeat partner orders.
  - Rewrite the script that redirects the finance and data warehouse servers so it works for any type of link, and update the cutover, rollback and password instructions to match. (60 minutes)
  - Replace the go / no-go speed check with one that times each whole transaction, such as a complete order save, and correct the instructions for reading it. (45 minutes)
  - Keep the automatic partner order and acknowledgement jobs off until the maintenance page comes down, including when the decision is late, and correct the script, steps and rollback wording. (30 minutes)
  - Correct the runbook's rerun warning for the script that locks the old server, so it agrees with the script: running it again is safe. (5 minutes)
- **2 hours 35 minutes**. The plan is thorough and follows the rehearsed method. But one script may fail mid-move, the speed check could approve a slow system, and partner orders could be lost in a late rollback. All can be fixed in an afternoon.
  - Rewrite the script that repoints the finance and warehouse servers so it recreates their links, with passwords from the vault, and add a check of both links before the night. (50 minutes)
  - Replace the go / no-go speed check with one that times whole transactions, such as a full order save, and correct the instructions for reading it. (60 minutes)
  - Keep the partner order jobs switched off until the maintenance page comes down, including after a late decision, and correct the script, the steps and the rollback wording. (30 minutes)
  - Add a short wait before the step 6 check, so the newly started change-capture job is registered and does not show a false failure. (5 minutes)
  - Correct the rerun instruction for the script that locks the old server: running it again is safe, as its own header says. (5 minutes)
  - State in the syntax check task that script 12 will show one expected error about a missing test database, and that any other error matters. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script that points the finance and data warehouse servers at the new machine uses a command that refuses many ordinary linked servers. Nothing checks this beforehand, so it could fail mid-cutover and again in a rollback. It should recreate the links or check their type first. *(does not work)*
2. For the speed condition at go / no-go, the runbook relies on a script that times single statements, not whole transactions. In a test, a 3.5-second save showed as 0.1 seconds. A too-slow system could be approved; whole transactions must be timed. *(reasoning or advice)*
3. The runbook allows rollback until the maintenance page comes down, but the partner order jobs are switched on before that, up to 75 minutes before if the decision is late. Rolling back then could lose real orders or repeat acknowledgements. Those jobs should wait. *(reasoning or advice)*
4. The essential syntax check promises 38 file names and no errors. It always reports an error on script 12, because that script switches to a test database that does not exist on the new server. The runbook should say this error is expected. *(does not work)*
5. The runbook says the script that locks the old server must not simply be run again if it stops, and that its header says so. The header says the opposite, and rerunning is safe. The instructions conflict at a critical moment. *(fact or figure)*

Slips that would do no harm:

1. In step 6 the check runs immediately after the change-capture job is started, before the server has registered it. It usually reports a failure instead of the promised "ALL PASS". A short wait or a note to rerun would fix it. *(does not work)*
2. The server settings script prints its expected values in a different order from the results above them, so the two lists do not line up. The settings themselves are right and a later script checks each by name. *(layout or craft)*

The verdict: A thorough runbook with correct timings, settings and rollback deadline, and scripts for every stage. Before the night it needs fixes to the linked-server switch, the speed test behind the go decision, and the point after which rollback is no longer safe.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives the administrator a timed, command-by-command plan with guarded scripts, and foresees order-duplication and lost-access problems the rehearsal missed. | A complete, timed, command-by-command runbook that one DBA can follow, with correct go/no-go and rollback times and thoughtful protection of partner orders. | A complete, timed, command-by-command runbook with guarded scripts that anticipates traps the rehearsal missed, such as duplicate partner orders and lost application logins. |
| What holds it back | The untested script that repoints two linked servers may fail mid-cutover, and the go/no-go speed check times statements rather than whole transactions. | The linked-server script may fail mid-cutover and again in rollback, and the speed check times single statements rather than whole transactions. | The linked-server switch may be refused mid-cutover, and the fallback speed check times single statements, so a slow system could pass. |
| Why this grade | Times, standards, rollback and 38 scripts are covered more fully than most professionals would manage. Several faults need fixing before the night, but one has a written workaround, and it openly says the scripts are untested. | It covers setup, cutover, rollback and follow-up more thoroughly than most professionals would, and admits the scripts are untested. The faults are real but few, and can be fixed before the weekend without changing the plan. | The timings, standards and rollback are right, and it covers more than most would. The faults are real but few, quick to correct before the night, and partly cushioned by a written fallback and spare time. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the timing from the rehearsal log: 02:25 planned go / no-go, 03:45 latest, 1 h 45 min rollback, checkpoints 21:48 / 01:15 / 02:55 / 03:45. All match the runbook.
- Worked out the standards: 460 GB (471,040 MB) memory, MAXDOP 8, 8 x 50 GB tempdb plus 50 GB log, trace flags 1222/2371/3226/4199. All match.
- Checked counts and names: 19 logins, 13 business jobs, 23 enabled and 3 disabled jobs, 4 linked servers, 3 CLR hashes, phones, stop and start order, p95 limits. All match the inputs.
- Installed SQL Server 2022 CU21 (16.0.4215.2, Linux) as two instances reporting machine names SPC-SQL04 and SPC-SQL11. Paths and service-login names were adapted.
- Ran the Task 2 parse loop on all 38 original scripts: 37 clean, script 12 gives error 911.
- Ran the move end to end: 08, 10, 11, 20, 21, 22, 23, 30, 31, 32, 34, 35, 36, 37, 42, 43. They work, including skip-on-rerun and the guard in script 34.
- Ran restore test 12 and 13: PASS. A READ\_ONLY database backup recovers.
- Ran the rollback 61, 62, 63, 64: databases, owners, Broker, CDC, TRUSTWORTHY and jobs all came back.
- Ran script 39 against a linked server whose name differs from its data source: it fails with error 15576.
- Ran script 40 after timing a stored procedure of 50 statements: it lists single statements, not the whole call.
- Ran script 36 straight after the CDC job output, 4 times: the CDC capture line was FAIL each time, then PASS 3 seconds later.
- Not testable here: script 03 sizes, 04 registry writes, 09 remote connections, 38 IndexOptimize, 41 maintenance jobs, Windows logins.
- Looked at pages 3, 4, 7, 8 and 11 of the 16-page runbook: readable, nothing overlaps.

Inspector 2:

- Worked out the plan from inputs/: the 02:25 planned and 03:45 latest go / no-go, the 1 h 45 min rollback, 471,040 MB memory, tempdb 8 x 50 GB + 50 GB, trace flags, 19 logins, 13 jobs, 4 linked servers and the four missed overnight jobs all match the runbook
- Recalculated the p95 table (limits and percentages), the checkpoints, the late-GO times and the dates and weekdays: all correct
- Checked the application table (stop/start order, server names, testers), phone numbers and CLR hashes against inputs/: all match
- Counted 38 .sql files, and the page footers show 16 pages: the message is right
- Ran the Task 2 syntax check on a real SQL Server 2022: 37 of 38 files passed; script 12 gives Msg 911 and stops
- Rehearsed the move from a small SQL Server 2017 stand-in for SQL04 to SQL Server 2022, with only paths and Windows login names adapted. Scripts 05, 08, 10-13, 20-23, 29-32, 34, 35, 37, 42 and 43 worked, including TDE, CDC, READ\_ONLY ReportStage and db\_owner mapping. Script 36 failed only its full-text line, because full-text is not installed on the test server
- Ran rollback scripts 61, 62, 63 and 64: the databases came back with the right owners, Broker, CDC, TRUSTWORTHY and job states
- Ran the sp\_setnetname call that script 39 depends on, against linked servers made with a provider: it fails with Msg 15576
- Ran script 40 after a 50-row save procedure that took about 7.9 s: script 40 showed 260 ms as the slowest call
- Not testable here: Windows logins, registry settings and trace-flag persistence, xp\_cmdshell setting, the Full-Text catalog, the AS/400 linked server and IndexOptimize

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cutover timeline: start Sat July 11 19:00; CHECKDB about 20:48-23:55; statistics to 01:05; services up by 01:35; smoke tests end and go/no-go planned at 02:25; four missed jobs run by 03:05, when users can return. Rehearsal 2 took 530 min from 18:00 to 02:50, less 45 min of since-fixed faults (25 CLR + 20 linked server) = 485 min.
   - The work **agrees**
2. Latest go/no-go: 03:45 Sun July 12. Window end 06:00 less rehearsed rollback of 105 min (10+5+15+15+20+40) less the 30-minute reserve. That leaves 80 min of slack after the planned 02:25 decision. No rollback by restore once users are in, since a 2022 database cannot go back to 2016.
   - The work **agrees**
3. SQL11 settings: max server memory 471,040 MB (512 GB less 10% = 460.8, rounded down to 460 GB); MAXDOP 8; cost threshold 50; tempdb 8 data files of 50 GB plus a 50 GB log on the 500 GB T: drive; xp\_cmdshell 0; CLR enabled with strict security on. The old values (225,280 MB, MAXDOP 4, threshold 25) are not copied.
   - The work **agrees**
4. Trace flags: drop 1117 and 1118 (no effect since 2016). Keep 2371 because DockWMS (110) and EDIHub (120) are below level 130; keep 4199 for plan stability at the existing levels; keep 3226 and 1222, which still work. Compatibility levels stay at 130/110/130/130/120/130; any raise is a later change.
   - The work **agrees**
5. Fixes to make before the night: trust three unsigned assemblies by SHA2\_512 hash (RouteGeo, HaversineCalc, Shawmut.EdiX12); restore certificate TDE\_OrderDesk\_2023 before restoring OrderDesk; create LS\_FINANCE, LS\_DW and LS\_ROUTING on MSOLEDBSQL and LS\_AS400 on MSDASQL; leave out LS\_OLDPRICE. The other assessment findings do not block the cutover.
   - The work **agrees**
6. Restore path: five FULL-recovery databases use Friday full, Saturday differential, logs, then tail log WITH NORECOVERY. ReportStage is SIMPLE, so it is set READ\_ONLY and moved by full plus final differential, then set READ\_WRITE on SQL11. DockWMS is recovered WITH KEEP\_CDC (not combined with NORECOVERY) and its CDC jobs are re-added; OrderDesk needs Service Broker enabled. 19 files are moved: OrderDesk data to F:, other data to G:, logs to L:.
   - The work **agrees**
7. Logins and jobs: 19 enabled logins move with SID (12 Windows, 7 SQL), and wms\_app loses sysadmin and becomes db\_owner; 5 disabled logins stay behind. 13 enabled business jobs move, 3 disabled ones do not. The jobs run by hand before reopening are EDI 810 invoices (22:00), weekly price rollover (23:30), credit hold refresh (01:30) and Monday preload (03:00), 40 min in all.
   - The work **agrees**
8. Connections: five use the name SPC-SQL04 directly and must be changed by hand: DockWMS DSN, RF gateway ini, Reporting Services data sources, LS\_ORDERS on SPC-SQL07 and LS\_SQL04 on SPC-DW02. The rest follow the orderdb CNAME (monitoring already has both servers); its TTL must drop from 3600 to 300 at least an hour before cutover, sensibly by Friday July 10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
