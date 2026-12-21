# Set up title plant backups and recovery

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16100

> **O\*NET task:** Set up database clusters, backup, or recovery processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the SQL Server script that sets up backups for a small title plant, and the runbook for restoring its databases after a disaster or a mistake. |
|:---|:---|
| Employer (invented) | White River Title Plant, LLC, Indianapolis, IN |
| To hand over | T-SQL setup script and Word recovery runbook |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **35 minutes**, so 98.4% of a person's time is saved (three judges: 30 minutes, 35 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Ross, Director of Vendor Oversight, Monon Settlement & Title, Inc.  
> **To:** Andrew Hunt, Database Architect, White River Title Plant, LLC (andrew.hunt@whiteriverplant.com)  
> **Cc:** Josiah Hunter; Carl West  
> **Date:** Friday, December 11, 2026  
> **Subject:** Schedule C: backup setup script and recovery runbook
>
> Andrew,
>
> Our new agreement starts January 1. Schedule C sets out how your databases must be backed up and recovered, and your present jobs do not meet it. I need the replacement from you in finished form, two files:
>
> 1. **WRP-SQL1_backup_setup.sql**. One T-SQL script that sets up everything Schedule C asks for on WRP-SQL1 and retires the old backup jobs. It must be ready to run as it stands, apart from passwords, which are supplied when it is run. It must be safe to run a second time. Comment it well enough that a reader can match each part to its clause.
>
> 2. **WRP_recovery_runbook.docx**. The runbook described in section 7, covering both events, with the opening table in 7.4. Work the restore times and the space from your own measurements, and show the arithmetic briefly beneath the table.
>
> Carl West, our consulting DBA, will read both line by line before anything is run. Josiah plans to run the script on Sunday, December 20, between 08:00 and 18:00, so December 31 will be the first month-end copy. Please have both files to me by noon on Thursday, December 17.
>
> Please use the two servers, the vault and the licenses you have now. I am not asking for new equipment or for a standby that is kept in step.
>
> Josiah sent me the inventory, backup history, log and change volumes, November restore test, current job script and site notes. They are attached with Schedule C, so that we all work from the same figures. Where a clause gives a number, I expect that number to be met. "Approximately" will not do.
>
> Denise Ross  
> Monon Settlement & Title, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Schedule\_C\_Data\_Protection.pdf](inputs/Schedule_C_Data_Protection.pdf) · PDF, 6 KB
- [WRP-SQL1\_inventory\_2026-12-08.xlsx](inputs/WRP-SQL1_inventory_2026-12-08.xlsx) · Excel workbook, 13 KB
- [backup\_history\_WRP-SQL1.csv](inputs/backup_history_WRP-SQL1.csv) · CSV table, 408 KB
- [changed\_extents\_daily.csv](inputs/changed_extents_daily.csv) · CSV table, 11 KB
- [current\_backup\_jobs.sql](inputs/current_backup_jobs.sql) · SQL code, 7 KB
- [log\_generated\_hourly.csv](inputs/log_generated_hourly.csv) · CSV table, 18 KB
- [restore\_test\_2026-11-14.txt](inputs/restore_test_2026-11-14.txt) · text, 12 KB
- [site\_notes\_2026-12-08.docx](inputs/site_notes_2026-12-08.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRP-SQL1\_backup\_setup.sql](output/WRP-SQL1_backup_setup.sql) · SQL code, 61 KB
- [WRP\_recovery\_runbook.docx](output/WRP_recovery_runbook.docx) · Word document, 62 KB

WRP\_recovery\_runbook.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WRP_recovery_runbook.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WRP_recovery_runbook.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The setup script and the recovery runbook are ready for Carl. **Neither has been run.** I had no SQL Server or PowerShell to test on, so I checked them only by reading and simple consistency checks. Carl's reading matters, and so does the rehearsal I have set for December 28–30 (runbook, step P6).
>
> | Schedule C | Limit | Result |
> |---|---|---|
> | Class A, data lost | 15 min | 6 min; 11 min if one run fails |
> | Class B and system, data lost | 26 h | 24 h 10 min |
> | Class A, all restored | 4 h | about 2 h 32 min; 3 h 29 min in the worst case at the end of 2027 |
> | Class B, restored | 24 h | about 2 h 44 min; 3 h 47 min at worst |
> | Fort Wayne space, December 2027 | 18,432 GB | 14,577 GB |
> | Indianapolis backup drive, December 2027 | 5,588 GB | 4,726 GB |
>
> The restore times rest on the November test plus 10%, because reading encrypted backups has not been timed. The rehearsal will replace that allowance with measured times.
>
> **One number cannot be met on January 1.** No backup goes to Fort Wayne on a schedule today, so the 14-day window there starts with the first full backup on December 20. The full 14 days are available from the afternoon of January 3.
>
> **What the script changes**
> - **Recovery settings:** OrderDesk and DocImages move to full recovery. OrderDesk has no log backups today and could lose a full day of orders.
> - **Deletions:** once every Class A and B database has a verified, encrypted full backup in Fort Wayne, the script deletes the old unencrypted backups after five days, as now. It also deletes the November test folder, which Josiah's notes say can go.
> - **Timing:** the script itself should take a minute or two. It then starts about five hours of checking and backups, so Josiah should start by noon if he can.
>
> **What I need from Josiah**
> 1. Before December 20: create the three password entries listed in step P1.
> 2. By December 30 (step P5):
>    - How does Sergio reach the Fort Wayne servers from home if Indianapolis is dark?
>    - Can Sergio change the DNS alias there?
>    - Are the two build scripts on the vault, and do they use Fort Wayne's drive letters?
>    - Is Reporting Services installed in Fort Wayne?
>
> On December 20, Sergio must also load the restore commands and the encryption key onto the recovery server (steps P3 and P4). The recovery steps depend on both.
>
> Files are in output/:
> - WRP-SQL1_backup_setup.sql
> - WRP_recovery_runbook.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 3 | 2 |
| Without it | 50 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The design, figures and recovery steps are thorough and sound. But as delivered the setup script stops early, and the copies to Fort Wayne would fail. Both are small corrections, as is the restore tool's gap.
  - Take the comma out of the encryption certificate's description in the setup script, because it stops the script before any new backup job is installed. (5 minutes)
  - Change the script line ending in a backslash, which breaks both copy jobs, then check that the stored jobs run, so backups reach Fort Wayne and old files are deleted. (15 minutes)
  - Make the point-in-time restore tool in the runbook judge a full backup by when it finished, not by a two-hour guess, and test it at the 14-day edge. (30 minutes)
- **50 minutes** (counts). The design, timings and runbook are sound and thorough. But the setup script stops before installing anything, and once past that, no backup would reach the second site. Both are small corrections, not a redesign.
  - Take the comma out of the encryption certificate's name in the setup script, so the script runs past its second section and installs the new backup jobs. (5 minutes)
  - Change the script line that ends in a backslash, so both copy jobs run, then check the stored job text. Otherwise no backup reaches Fort Wayne. (15 minutes)
  - Make the restore tool in the runbook's appendix judge a full backup by when it finished, so it works right back to the 14-day limit, and test it. (30 minutes)
- **60 minutes**. The design, timings and runbook are thorough and usable. But the setup script stops early, and once past that no backup would reach Fort Wayne. The causes are small and quick to correct.
  - Change the line ending in a backslash in the two copy jobs, then run both on a test server to confirm backups reach Fort Wayne and old files are deleted. (20 minutes)
  - Remove the comma from the encryption certificate's description, then run the setup script through twice on a test server to confirm it finishes. (15 minutes)
  - Make the restore tool in the runbook's appendix judge a full backup by when it finished, not a two-hour guess, and test it at the 14-day edge. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The setup script stops at its second section because the encryption certificate's name contains a comma that SQL Server rejects. No new backup jobs are installed and the old ones stay. Removing the comma fixes it. *(does not work)*
2. A line ending in a backslash is joined to the next line when the two copy jobs are stored, so both fail on every run. No backup reaches Fort Wayne and no old file is deleted. The line must not end in a backslash. *(does not work)*
3. The point-in-time restore tool ignores any full backup started less than two hours before the chosen time, even if finished. At the oldest edge of the 14 days it wrongly says no backup exists. It should test the finish time. *(does not work)*

The verdict: The backup design, restore timings, space figures and step-by-step runbook are sound and fit the contract. But the setup script fails as delivered, and once that is fixed its copy jobs still send nothing to Fort Wayne, so it cannot be run yet.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It covers nearly every Schedule C clause with sound design, and gives a step-by-step runbook with worked times, space figures, names and success checks. | Thorough design that matches each contract clause, with a step-by-step runbook a lone administrator could follow at night and restore times worked from measurements. | Every contract clause is matched to a well-reasoned part of the design, and the runbook gives timed, named steps with clear success checks. |
| What holds it back | The setup script stops at the certificate, and once that is fixed both copy jobs still fail, so no backup reaches Fort Wayne. | The script stops at the encryption certificate, and once that is fixed both copy jobs still fail, so no backup reaches Fort Wayne. | The script stops before installing any job, and once that is fixed both copy jobs fail, so no backup reaches Fort Wayne. |
| Why this grade | The planning and runbook are excellent, but the script had to run as delivered. It halts early, and its off-site copying then fails every time. The fixes are small and failures are visible, yet it must go back. | The client asked for a script ready to run as it stands. This one halts early, and its off-site copying would fail even after that fix. The fixes are small and the planning excellent, but it must go back. | The planning and runbook are stronger than usual, but the script had to run as delivered. It stops early, and a second fault blocks all off-site copies. Both fixes are tiny, yet it must go back. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The design, figures and runbook are sound and thorough, but the script stops early because of one stray comma. The disaster steps also let White River's own staff into restored databases before they are protected or tested.
  - Remove the comma from the encryption certificate's description in section 2 of the setup script; the database server rejects it and the whole setup stops there. (5 minutes)
  - Change the disaster steps so White River's own staff and order system also stay out until log backups are running, and adjust the steps, commands and times that depend on this. (25 minutes)
- **35 minutes** (counts). The design, figures and instructions are sound, but the setup script stops early on one stray comma, so no new backups start. The disaster steps also let staff enter data before it is protected. Both are quick fixes.
  - Remove the comma from the encryption certificate's subject text in section 2 of the setup script, then try that statement on a SQL Server to confirm it is accepted. (10 minutes)
  - Change the disaster steps so White River's own staff and order system are also kept out of the Fort Wayne databases until log backups run and testing is done. (25 minutes)
- **60 minutes**. The design, schedules, space and restore arithmetic are sound and thorough. But the setup script stops early on one character, and the disaster steps let staff change databases before they are protected or tested. Both are quick repairs.
  - Remove the comma from the encryption certificate's description in the setup script, then confirm on a test server that this section runs, because the script now stops there. (15 minutes)
  - In the disaster steps, keep White River's own staff and programs out until log backups run and testing is done, or redirect the server name later, and adjust the timings. (30 minutes)
  - Rewrite the November 7, 2027 clock-change instruction so manual log backups start before the repeated hour, and tell Monon about this exception to the 15-minute limit. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The setup script stops in section 2. A comma in the encryption certificate's subject text makes SQL Server reject it (error 15297), so no new backups or jobs are set up. It was required to run as it stands; removing the comma fixes it. *(does not work)*
2. When clocks go back on November 7, 2027, scheduled log backups and the alert job can pause for an hour. The manual check at the second 01:10 comes when the 15-minute loss limit is already used up, and the client is not told of this exception. *(reasoning or advice)*
3. In the disaster steps only Monon's two logins are blocked. Step A9 then points every program at Fort Wayne, so White River's own staff and order system can write to databases before log backups start and testing is done. Block them too, or move the name later. *(reasoning or advice)*

Slips that would do no harm:

1. The restore command ignores any full backup begun less than two hours before the chosen time. Briefly on Sundays it refuses a time just inside the promised 14 days, and the runbook wrongly says that time is too old. *(does not work)*
2. Event B says the steps other than the restore add about 15 minutes. The times given for those steps add up to about 20. *(fact or figure)*

The verdict: The backup design, restore times, space figures and step-by-step runbook are thorough and mostly sound. But the setup script stops near the start on a one-character fault, so it cannot be run as delivered, and two recovery gaps need closing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | about the same | about the same | worse |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It covers nearly every Schedule C clause with tailored jobs, safe deletion and alerts, plus a step-by-step runbook whose restore times come from measured figures. | It turns every Schedule C clause into a working design, with measured restore and space arithmetic and a runbook a lone administrator can follow. | It meets nearly every Schedule C clause with a well-reasoned backup design, and its step-by-step runbook has measured restore times and clear success checks. |
| What holds it back | The setup script stops at the encryption certificate because of one comma, so it is not ready to run as it stands. | The setup script stops in section 2 because of a comma in the certificate subject, though it had to run as it stands. | The setup script stops at the encryption certificate because of a comma, so it does not run as it stands, which was an explicit requirement. |
| Why this grade | The design and runbook are more thorough than most professionals would deliver. The script fails on first run, but it fails early, leaves the old backups working, needs a one-character fix, and was openly declared untested. | The design and runbook are more thorough than most professionals would deliver. The script fails on first run, but it stops safely with the old jobs intact, takes one character to fix, and was openly declared untested. | The design and runbook are stronger than usual, but the script halts early on a one-character fault. It stops safely, is quickly fixed and was declared untested. The disaster steps also let White River's own staff in too soon. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the whole setup script with Microsoft's SQL Server 2022 T-SQL parser: 35 batches, 0 syntax errors. SQL Server itself would not start in the sandbox, so nothing was executed against a live server.
- Parsed the two Agent PowerShell steps, Appendix A and the recovery-job T-SQL inside it: 0 errors. Appendix A defines 13 functions, as step P3 says.
- Ran the Appendix A planning and restore functions on 2,654 simulated backup file names: correct full, differential and logs for the newest-data, point-in-time, -FullBefore, -NoDiff and -ScriptOnly cases. One edge case at the 14-day limit failed.
- Read the schedules, closed periods, weekday arithmetic, retention rule, differential-to-full matching, copy-only month-ends and 13-month deletion against Schedule C: no fault found apart from the November clock change.
- Recalculated seconds per GB from the November restore test (4.84, 5.08, 5.44, 4.98) and the step clock (2:32 and 3:29; Class B 2:44 and 3:47): all agree.
- Recalculated the space table, peak log hour (39,373 MB), index-maintenance change volume (about 135 GB), full-set size (about 768 GB) and growth: all agree or are reasonable.
- Checked logical file names, paths, logins, owners, people, phone numbers and the DNS alias against the inventory and site notes: all match.
- Looked at all 14 page images: readable, nothing overlapping, and the page references for Event A and Event B are right.

Inspector 2:

- Ran the setup script as submitted, changing only the paths, on a SQL Server 2022 Standard container (Linux) named WRP-SQL1 that had the same databases, old jobs, operator and mail profile. It stopped in section 2 with Msg 15297 and exit code 1. No schema, tables or new jobs were created, and the old jobs stayed in place.
- Isolated the failure by running CREATE CERTIFICATE alone. The submitted subject text fails with or without EXPIRY\_DATE. It succeeds with the comma removed, or with the subject wrapped in double quotes.
- Reran the script with only that comma removed. It finished with exit code 0, retired the four old jobs, created C1 to C7 and started the first check-and-full. A second run was also clean.
- With the comma removed, the weekly CHECKDB and full, nightly differential, log, month-end, verification and watch procedures all ran and recorded correctly. The quiet-hours function gave correct answers for 14 test times.
- Ran the copy and deletion PowerShell steps under PowerShell 7 with a stand-in for robocopy. Files reached the vault folder, and month-end files were removed from the local drive. I could not run them inside SQL Agent, because the Linux version has no PowerShell subsystem.
- Extracted runbook Appendix A from the docx. It parses with no errors and gives the 13 functions stated. Restores with a differential, without one, and to a point in time under a new name returned the right rows. To test on fresh backups I shortened the 2-hour and 1-hour StopAt margins.
- The T-SQL for the Fort Wayne recovery backup jobs ran. It wrote log files for the four Class A databases and fulls for all six.
- Recalculated restore rates, step clocks (2:32 and 3:29), growth (about 95 GB a year against 94 stated), month-end totals and peak log volume from the inputs. All agree with the runbook within rounding.
- Checked names, phone numbers, logical file names, paths, schedules and the page references for Events A and B against the inputs. No errors found.
- The test container could not be removed at the end because the shell command was refused, so it may still be running on the test machine. Nothing in the submission or inputs folders was changed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recovery models: OrderDesk must go from SIMPLE to FULL and DocImages from BULK\_LOGGED to FULL, since Class A needs point-in-time restore with 15 minutes' loss. A full (or differential on an existing full) is needed straight after the OrderDesk change to start its log chain. StarterFiles and ReportServer can stay SIMPLE; PlantStage and ReportServerTempDB get no backup.
   - The work **agrees**
2. Cadence: weekly full, daily differential and frequent log backups. Keeping nightly fulls for 14 days would need at least 15 x 767 GB = about 11.5 TB against 5,588 GB on B:. The full belongs on Sunday after index maintenance (01:00, longest run 2:48) and a weekly CHECKDB (longest run 2:11), for example CHECKDB 04:00 and full about 06:30. The differential runs after 22:05, for example 22:30, on every day including Sunday so that the 26-hour limit in 6.2 holds.
   - The work **agrees**
3. Log interval: the 15 minutes is measured at the vault, so logs must run more often than every 15 minutes and be copied at once by a job separate from the large-file copy. Every 5 minutes plus copy gives a worst case of roughly 6 to 7 minutes; every 10 minutes also fits if the copy follows immediately.
   - The work **agrees**
4. Retention: 14 days of point-in-time restore with weekly fulls means a full, and the differentials and logs after it, must stay until the next full is itself 14 days old, so up to about 21 days and up to 4 fulls at the peak. A flat 14-day delete breaks clause 5.1. This applies on B: and on the vault separately.
   - The work **agrees**
5. Month-end: a COPY\_ONLY full of the 4 Class A and 2 Class B databases on the last calendar day of each month after the county load, so that the differential base is not reset. First one is Thursday, December 31, 2026. Kept 13 months on the vault in a place the 14-day clean-up does not touch.
   - The work **agrees**
6. Space: one full set of Class A and B is about 767 GB compressed (736 + 31), growing about 8 GB a month. B: peaks near 3.4 TB now and 3.8 TB after 12 months, of 5,588 GB. The vault needs about 10.6 TB for 13 month-ends plus about 3.8 TB for the chain, so about 14.4 TB of 18,432 GB. A full set takes about 2.5 hours to copy at 88 MB/s, inside the 6-hour limit.
   - The work **differs, and the work is right**: Vault matches; B: peak is 4,726 GB because it counts a month-end copy waiting there to be copied.
7. Class A restore time on WRP-SQLDR1, one after another: fulls about 89 minutes (PlantIndex 25, GeneralIndex 8, DocImages 53, OrderDesk 4) at 207 to 215 MB/s, differentials about 5 minutes for some 60 GB, and a day of logs about 22 minutes with 5-minute backups (14 GB at about 95 MB/s plus 1 second for each of 1,152 files). That is about 1 hour 56 minutes, and about 2.5 hours with preparation, checks and the DNS change, inside the 4-hour limit.
   - The work **agrees**
8. Encryption and restore paths: the setup creates a master key and certificate in master and backs the certificate and private key up to \\FW-VAULT1\sqlkeys\$ with passwords supplied at run time. The runbook must restore that certificate on WRP-SQLDR1 before any RESTORE, and every RESTORE DATABASE needs MOVE for each logical file to R:\SQLData and S:\SQLLog (3 files PlantIndex, 2 GeneralIndex, 7 DocImages, 2 OrderDesk as OrdDesk\_Dat and OrdDesk\_log, 2 StarterFiles as SPF\_Data and SPF\_Log, 2 ReportServer).
   - The work **differs, and the work is wrong**: Design and file paths match, but the certificate statement fails, so no key is created or exported.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16100-everyday](../../../../grader-tests/16100-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
