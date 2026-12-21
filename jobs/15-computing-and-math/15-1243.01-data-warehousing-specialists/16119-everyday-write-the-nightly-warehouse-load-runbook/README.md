# Write the nightly warehouse load runbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16119

> **O\*NET task:** Prepare functional or technical documentation for data warehouses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the on-call runbook for a fuel distributor's overnight data warehouse loads, from job scripts, procedures, run history, an incident log and a colleague's notes. |
|:---|:---|
| Employer (invented) | Comite River Fuels, Inc., Baton Rouge, LA |
| To hand over | Word runbook (RB-07) covering two scheduled jobs |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **14 minutes**, so 98.4% of a person's time is saved (three judges: 5 minutes, 14 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday, June 22
>
> Hi Winona,
>
> Today is my last day before leave, and the warehouse is yours. Thank you for taking it on. It behaves itself most nights, I promise.
>
> There is one thing I meant to finish and didn't: the runbook for the overnight loads. From July 1 Jack Dixon has the on-call phone. He is good with SQL Server but has never looked inside our warehouse, and until now the instructions have mostly been in my head. He needs something he can open at 3 in the morning, find the step that failed, and know what to do.
>
> Please write it up as RB-07, Nightly Warehouse Load, in Word. Cover both jobs, the nightly load and the evening rack price load. Ravi's RB-03 is the layout Russell likes, so follow that.
>
> For each step I'd like Jack to see:
>
> - what it does, in plain words
> - how long it normally takes
> - whether it can simply be run again, and what to do first if it can't
> - what usually goes wrong and how to fix it, with the commands ready to paste
> - for the nightly load, the latest time he can restart from that step and still have the marts ready for the 5:15 refresh. Use May, and add up the slowest good time for each step still to go. Sundays need their own times.
>
> He also needs to know how to start over from the top, how to catch up a missed night, how to check in the morning that it really worked, and who to tell and when.
>
> I've left you the job script, the procedures, May's job history, my incident log, my notes and an email from Yolanda and Edward about what they need. I never wrote down which steps are safe to run twice, so go by the procedures for that.
>
> Russell will sign it on Monday the 29th, so please have it to him by Friday.
>
> You'll be great at this. Thank you, truly.
>
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DW\_agent\_jobs.sql](inputs/DW_agent_jobs.sql) · SQL code, 11 KB
- [DW\_etl\_procs.sql](inputs/DW_etl_procs.sql) · SQL code, 20 KB
- [DW\_incident\_log.xlsx](inputs/DW_incident_log.xlsx) · Excel workbook, 8 KB
- [RB-03\_FuelTrac\_Nightly\_Backup.docx](inputs/RB-03_FuelTrac_Nightly_Backup.docx) · Word document, 39 KB
- [RE\_When\_the\_numbers\_are\_late.eml](inputs/RE_When_the_numbers_are_late.eml) · email, 2 KB
- [Warehouse\_notes\_NCastillo.docx](inputs/Warehouse_notes_NCastillo.docx) · Word document, 39 KB
- [job\_history\_2026-05.csv](inputs/job_history_2026-05.csv) · CSV table, 68 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RB-07\_Nightly\_Warehouse\_Load.docx](output/RB-07_Nightly_Warehouse_Load.docx) · Word document, 54 KB

RB-07\_Nightly\_Warehouse\_Load.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RB-07_Nightly_Warehouse_Load.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RB-07_Nightly_Warehouse_Load.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nadia,
>
> RB-07 is done: 13 pages in Word, in Ravi's RB-03 layout. Page 1 takes Jack from the text on his phone to the fix and the latest time to start it. The approval line says "Not yet signed", ready for Russell on the 29th.
>
> **None of the commands have been run.** I wrote them from your scripts and checked every job, step and procedure name against those. Before July 1, Jack should try the read-only queries, the file access and one by-hand load with his own login.
>
> **What the procedures say about running steps twice**
> - **Step 9 is never safe to repeat as it stands.** It adds the tank readings again each time, which is what happened last August. Jack has to delete that batch's rows first.
> - **Steps 4 and 5 move their files to archive once loaded.** To repeat them, or to start over from the top, he has to move the files back first.
> - **Nobody should skip past a failed step 3.** On a Sunday, step 8 would then mark two years of deliveries as deleted, and running it again would not bring them back.
>
> **Latest restart times, from May**
>
> | Start at step | Mon–Sat | Sunday |
> |---|---|---|
> | 1, 2 or 3 | 3:40 | 2:05 |
> | 4 | 4:08 | 3:46 |
> | 5 | 4:12 | 3:49 |
> | 6 | 4:13 | 3:51 |
> | 7 | 4:21 | 3:58 |
> | 8 | 4:29 | 4:05 |
> | 9 | 4:48 | 4:49 |
> | 10 | 4:50 | 4:50 |
>
> I counted through step 10, because that is when the marts are ready. On a Sunday, step 2 doesn't give up on the BOL file until 2:15, which is already too late for a full reload. Jack then switches to your weeknight-size load, which can start as late as 3:40.
>
> **Rules I added, for you or Russell to change**
> - If the marts aren't finished at 4:45, Jack calls Yolanda.
> - If the BOL file still isn't there at 3:30, he uses the header-only file.
> - On Sundays he also looks at 3:20, because a late start can miss 5:15 without sending a text.
> - If a later night has already loaded, he leaves the missed one for the warehouse person. Loading out of order can count corrected BOLs twice.
>
> **Dates for Jack:** he may get a rack price text over the July 4 weekend, when no prices are posted. The next FuelTrac patch night is July 14.
>
> **One question:** is Jack's first load the one at 1:15 am on Wednesday, July 1? The runbook only says he is on call "from 7/1/2026", so please settle that with him.
>
> Enjoy your leave.
>
> Files are in output/:
> - RB-07_Nightly_Warehouse_Load.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 2 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The restart times match May's records, and the rerun advice and fixes match the procedures. The date commands are labelled "yesterday" and only mislead in a rare double failure. The patch-night "stuck" wording costs a quick check at most.
- **20 minutes** (counts). The guide is complete, and its restart times and safety advice match the records. But when an older night is being finished, one pasted command could wipe out tonight's good file, so that needs correcting first.
  - Make the ready-to-paste file commands in sections 5.2 and 5.4 use the date of the unfinished night, not always yesterday, so tonight's real fuel file cannot be overwritten. (15 minutes)
  - On the front table and in section 6, say that a weekday load restarted around 3:00 am is normally still running at 4:15, so it is not treated as stuck. (5 minutes)
- **22 minutes**. The restart times, safe-to-rerun advice and contacts match the source files, and it covers everything asked. But one pasted command could wipe a real file on a bad night, and one check gives a false alarm.
  - Make the paste-ready file commands in 5.2 and 5.4 use the open night's date, not always yesterday's, so finishing an older night cannot overwrite tonight's real fuel-lift file. (15 minutes)
  - On the front table and in section 6, say that a Monday–Saturday load restarted late, as on patch nights, may normally still be running at 4:15; check again at 4:30. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The paste-ready file commands in 5.2 and 5.4 always use yesterday's date, even when Jack is finishing an older night. That could overwrite tonight's real fuel-lift file with an empty one and leave the older night still failing. They should use the open batch's date. *(does not work)*

Slips that would do no harm:

1. The front table and section 6 say a Monday–Saturday load still running at 4:15 am is stuck or failed. After a normal 3:00 am restart, as on every patch night, it usually runs until about 4:25. Restarted loads need an exception. *(fact or figure)*

The verdict: A thorough, easy-to-follow runbook whose restart times, rerun rules and contacts match the source files. Its main fault is file commands fixed to yesterday's date, which can damage tonight's data when an older night is being finished.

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
| What it does best | A one-page front table takes Jack from the failed step to the right fix and a correct latest start time, including separate Sunday times. | A one-page front table takes Jack from the failed step to the fix and a correct restart deadline, with separate Sunday times. | The one-page front table takes Jack from the failed step to the right fix, with correct restart deadlines for weeknights and Sundays. |
| What holds it back | File commands for a missing or bad fuel-lift file always use yesterday's date, which is wrong when Jack is finishing an older night. | Paste-ready file commands always use yesterday's date, so finishing an older night could overwrite tonight's real fuel-lift file with an empty one. | The paste-ready file commands assume yesterday's date, so finishing an older night could overwrite tonight's real fuel-lift file. |
| Why this grade | Every restart time matches May's records, and it catches traps most would miss, such as tanks loading twice and late Sundays. The wrong-date command only bites in a rare double failure and is quickly fixed. | All restart times match May's history, and it catches hidden traps such as tank readings doubling and Sunday deletions. The wrong-date command needs fixing but only bites on rare older-night recoveries. Most professionals would miss more. | Every restart time matches May's history, and the advice on what is safe to rerun follows the procedures. It catches dangers most would miss. The wrong-date command matters, but only on rare nights when an older load is unfinished. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The runbook is complete, its restart times match May's history, and its fixes follow the procedures. But one rule calls a delete command harmless when it can erase good data, and a newcomer would trust that at 3 am.
  - In the restart rules, replace "if in doubt, run this anyway" with a check that the newest batch is tonight's, so the delete command cannot erase last night's good tank readings. (5 minutes)
- **14 minutes** (counts). The runbook is complete, clear and follows the real procedures. But one ready-to-paste delete command is wrongly called harmless, and the morning check raises a false alarm on patch nights. Both are quick wording fixes.
  - Correct the restart rule that calls deleting tank readings harmless; tell Jack to check first that the newest batch is tonight's, or he could erase last night's good readings. (8 minutes)
  - Change the 4:15 am check on page 1 and in section 6 so a load restarted late, as on monthly patch nights, is not called stuck. (6 minutes)
- **20 minutes**. The guide is complete, its restart times match May's records and its commands match the scripts. But one rule could make Jack erase good data, and one check gives a false alarm on monthly patch nights. Both are quick wording fixes.
  - In the restart rules, replace "if in doubt, run this anyway" with a check that the newest batch is the one being restarted, so good tank readings are not erased. (10 minutes)
  - On page 1 and in section 6, say that a load restarted late, as on patch nights, is normally still running at 4:15 and is not stuck. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The runbook says a Monday-to-Saturday load still running at 4:15 am has failed or is stuck. After a 3:00 am restart, which it prescribes for monthly patch nights, the load is normally still running then and finishes around 4:25. *(reasoning or advice)*
2. The restart rules say that, if in doubt, deleting the newest batch's tank readings does no harm. If tonight's batch has not been opened yet, the command erases the previous night's good readings. Jack should first check that the newest batch is tonight's. *(reasoning or advice)*

The verdict: A thorough, well-laid-out runbook with correct restart times, sound repeat-run rules and ready-to-paste fixes. Two instructions need correcting: one calls healthy restarted loads stuck, and one calls a delete command harmless when it can erase the previous night's tank readings.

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
| What it does best | Page one takes Jack from the alert text to the right fix and a correct latest start time, with commands ready to paste. | The front page takes Jack from the text on his phone to the fix, with correct latest restart times for weeknights and Sundays. | Page one takes Jack from the failed step to the fix and a correct latest restart time, with ready-to-paste commands behind it. |
| What holds it back | Its "if in doubt" delete can erase the previous night's good tank readings, and it calls a normal patch-night load stuck at 4:15. | It calls any weeknight load still running at 4:15 stuck, though a normal patch-night restart is still running then. | It calls a normal patch-night load at 4:15 stuck, and its "if in doubt" delete can erase the previous night's tank readings. |
| Why this grade | Every restart time matches May's history, and it catches hidden traps such as doubled tank readings and moved files. Two instructions need correcting before July 1, but both are quick fixes affecting few nights. | Everything requested is there, the restart times match May's history, and it catches traps hidden in the procedures. Two loose warnings need a line each, but in practice would rarely cause harm. Most professionals would miss more. | Restart times match May's history, and the hidden dangers of rerunning steps are caught and explained. Everything requested is covered in the house layout. Two misleading lines need correcting before sign-off, but they affect few nights. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed May 2026 slowest good runs per step from job\_history (Mon-Sat and Sunday separately) and summed steps to go through step 10: every slowest time and every 'start by' time in 4.2, page 1 and the message matches, including the Sunday 2:05 and the 4:46/4:47 tank fix times
- Recomputed the middle run times for both jobs: the 'Usually' column agrees
- Read every procedure for rerun safety: step 9 adds rows each run, steps 4 and 5 move their files, step 3 followed by step 8 on a full reload voids deliveries and does not restore them; the runbook states all of these correctly
- Compared all job, step, procedure, column and parameter names in the commands with the two SQL scripts: all match. Commands were read, not run, as there was no SQL Server
- Traced start-over, Sunday switch to weeknight size, missed night, still-open batch, header-only BOL and late tank file procedures through the code: they work as written
- Checked phones, hours, deadlines and contact rules against the notes and the Yolanda/Edward email: all match
- Checked dates: patch Tuesdays July 14, August 11 and September 8, July 1 is a Wednesday, July 4 is a Saturday: correct
- Checked retry timing: BOL failure text at 2:15, FuelTrac failure about 1:26, rack failure 6:50 pm: correct
- Looked at all 13 page images: readable, nothing cut off or overlapping, section order follows RB-03
- Compared the 4:15 am check with the incident log's patch-night finish times: the Mon-Sat 'stuck' wording does not hold after a normal 3:00 am restart

Inspector 2:

- Recalculated all 'start by' times from May job history (slowest good run per step, steps 1-10, Mon-Sat and Sunday separately): every time and every slowest run matches
- Recalculated the median 'usually' times and normal finish times: they agree within reasonable rounding
- Traced each 'safe to run again' answer through DW\_etl\_procs.sql: steps 1-11 and both rack steps are right, including the step 3/step 8 Sunday void trap and the step 9 duplicates
- Checked job names, step names, retry counts and intervals, failure actions and schedules against DW\_agent\_jobs.sql: all match
- Read every SQL and PowerShell command against the procedures, for object names, parameters, file paths and quoting: names and syntax look right (not run, no server available)
- Tested restart rule 2 (the tank-row delete) for the case where tonight's batch has not been opened: it deletes the previous night's good rows
- Tested the 4:15 check against the May history and incident log for nights restarted after a failure: a normal restarted weeknight is still RUNNING at 4:15
- Checked phone numbers, hours, contact rules and deadlines against the notes and the Yolanda/Edward email: all match
- Checked calendar dates (second Tuesdays, July 4 2026, batch date examples): right
- Looked at all 13 page images: no clipping, overlap or unreadable parts; page 1 table fits on one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Latest restart for a 5:15 am finish, Monday to Saturday (sum of the slowest succeeded May time for each remaining step): steps 1-3 3:40; step 4 4:08; step 5 4:12; step 6 4:13; step 7 4:20; step 8 4:29; step 9 4:48; step 10 4:50; step 11 5:14. Rounding each step to whole minutes may move these by a few minutes.
   - The work **agrees**
2. Latest restart on Sundays (full reload): steps 1-3 2:05; step 4 3:46; step 5 3:49; step 6 3:51; step 7 3:57; step 8 4:05; step 9 4:49; step 10 4:50; step 11 5:14. The BOL wait step gives up at about 2:15, so a Sunday BOL failure is already too late for a full reload: abandon the batch, open a new one with @FullReload = 0, start at step 2, and weeknight times apply.
   - The work **agrees**
3. Normal (median) May times: FuelTrac stage 25 min (Sunday 94), BOL 3, tanks 1.5, dimensions 6, lifts 7, deliveries 16 (Sunday 41), tank snapshot 1.3, marts 21; steps 1, 2 and 11 take seconds. run\_duration is in HHMMSS form. A normal run ends about 2:40 am on weeknights and 4:15 am on Sundays.
   - The work **agrees**
4. Safe to run again as is: steps 2, 3, 6, 7 (deletes its own batch first), 8 (MERGE), 10, and both rack steps. Step 1 errors 50010 if a batch is open and 50011 if the date is complete. Steps 4 and 5 move their file to archive on success, so the file must be copied back to the in folder first. Step 11 errors 50012 if already closed.
   - The work **agrees**
5. Step 9 is a plain INSERT with no delete. If it has already succeeded for the batch, running it again, or restarting the job at any step from 6 to 9, doubles the tank rows and shows tanks twice on the board. First DELETE dw.FactTankSnapshot for the current BatchID.
   - The work **agrees**
6. Steps 5 and 9 go to the next step on failure, so the job shows Succeeded and no text is sent while the board has old tank readings. The check is TankRows in etl.vLastNight (normally 400 to 412), not job status. Fix: put the file in place, run stg.usp\_StageTank, dw.usp\_LoadFactTankSnapshot and mart.usp\_RefreshMarts, then refresh Dispatch Board, before the next 1:15 am run.
   - The work **agrees**
7. Start over from the top: EXEC etl.usp\_CloseBatch @Status = 'ABANDONED' (backs out lifts and tank snapshot), copy any archived BOL and TANK files back to their in folders, start at step 1. On a Sunday running late, open the batch by hand with @FullReload = 0 and start at step 2. Missed night: no batch open, EXEC etl.usp\_OpenBatch @BatchDate = the missed business date, start at step 2, oldest first.
   - The work **agrees**
8. Known events and contacts: the FuelTrac step fails on the second Tuesday (next July 14, 2026) during 1:00 to 3:00 am patching, so restart at step 3 after 3:00 and by 3:40. Rack failures on holidays need no action; a rack fix after midnight needs @EffectiveDate, then the marts. Call Yolanda by 4:45 am if the board will be late, text her if only tanks are old; email Edward and Rosa by 8:00 am for margin problems, with no overnight calls.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
