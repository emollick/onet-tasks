# Plan the rescue of a failing genotype database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17708

> **O\*NET task:** Monitor database performance and perform any necessary maintenance, upgrades, or repairs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the runbook, commands and one-page client note to fix a hosted plant-genotype database before it stops, and keep it running through peak loading. |
|:---|:---|
| Employer (invented) | Kunia Ridge Seed International, Honolulu, HI (client: Prairie Fork Genetics) |
| To hand over | Word runbook, numbered .sql/.sh command files, and a one-page client note (Word or PDF) |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 32) |
| Left for a person after the AI | **2 hours 5 minutes**, so 93.1% of a person's time is saved (three judges: 2 hours, 2 hours 5 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **9**, and 2 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Weber, Director of Molecular Breeding, Prairie Fork Genetics (via Client Desk, clientdesk@kuniaridgeseed.com)  
> **To:** Aisha Bailey <abailey@kuniaridgeseed.com>  
> **Cc:** Stephanie Castillo <scastillo@kuniaridgeseed.com>; James Romero <jromero@kuniaridgeseed.com>; Omar Kim (PFG)  
> **Date:** Thursday 12 November 2026, 14:52 HST  
> **Subject:** PFG genotype database: your plan by Friday 10:00
>
> Aisha,
>
> The family selection report took over six minutes this morning. In March it took three seconds. My breeders run it a couple of hundred times a day in winter nursery, and the first big leaf punches land Monday. The intake schedule is attached and it does not move. Plants don't wait.
>
> Fix the database. Everyone tells me it needs reindexing. Stephanie has pencilled in Saturday 21 November, 18:00 to Sunday 06:00 your time, for you to take it down. Put us on PostgreSQL 17 in the same outage. We were promised that for this year. If it won't all go into one night, tell me what gives and when I get the rest.
>
> Dylan pulled everything from your side at 14:00 today. It's attached with the service schedule.
>
> By Friday 10:00 HST I want:
>
> 1. **A runbook (Word)** covering all the maintenance this database needs between now and the end of intake on 18 December. Steps in order, dates and times, how long each takes, who approves it, what to check afterwards, when to stop. James will run it and he has never worked on this server. Omar, our DBA, reads it before anyone touches anything.
> 2. **The commands**, as .sql and/or .sh files James can run as they stand, numbered to match the runbook.
> 3. **One page for me (Word or PDF)**, no jargon. What is wrong, what you are doing and when, what my people will notice, and anything I have to decide or sign.
>
> Don't send me a list of options. Pick, and tell me why.
>
> Tamika

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PFG\_winter\_nursery\_intake\_revD.xlsx](inputs/PFG_winter_nursery_intake_revD.xlsx) · Excel workbook, 7 KB
- [Service\_Schedule\_HD-07\_consolidated.pdf](inputs/Service_Schedule_HD-07_consolidated.pdf) · PDF, 7 KB
- [db02\_daily\_metrics.csv](inputs/db02_daily_metrics.csv) · CSV table, 24 KB
- [db02\_ops\_notebook.txt](inputs/db02_ops_notebook.txt) · text, 6 KB
- [health\_snapshot\_kr-bio-db02\_20261112.xlsx](inputs/health_snapshot_kr-bio-db02_20261112.xlsx) · Excel workbook, 31 KB
- [lims\_batch\_ledger\_2026.csv](inputs/lims_batch_ledger_2026.csv) · CSV table, 133 KB
- [lims\_xa\_coordinator.log](inputs/lims_xa_coordinator.log) · log, 509 KB
- [pfg\_delta\_export.sh](inputs/pfg_delta_export.sh) · shell script, 1 KB
- [pfg\_geno\_schema.sql](inputs/pfg_geno_schema.sql) · SQL code, 9 KB
- [postgresql-db02\_extract.log](inputs/postgresql-db02_extract.log) · log, 1.7 MB
- [selection\_report\_explain.txt](inputs/selection_report_explain.txt) · text, 2 KB
- [storage\_and\_backup\_db02.txt](inputs/storage_and_backup_db02.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [commands/01\_baseline.sh](output/commands/01_baseline.sh) · shell script, 1 KB
- [commands/02\_backup\_space.sh](output/commands/02_backup_space.sh) · shell script, 2 KB
- [commands/03\_staging\_restore.sh](output/commands/03_staging_restore.sh) · shell script, 1 KB
- [commands/04\_stop\_writers.sh](output/commands/04_stop_writers.sh) · shell script, 1 KB
- [commands/05\_stuck\_transactions.sh](output/commands/05_stuck_transactions.sh) · shell script, 2 KB
- [commands/06\_old\_session\_and\_mirror.sh](output/commands/06_old_session_and_mirror.sh) · shell script, 2 KB
- [commands/07\_restart\_platewatch.sh](output/commands/07_restart_platewatch.sh) · shell script, 2 KB
- [commands/08\_freeze.sh](output/commands/08_freeze.sh) · shell script, 2 KB
- [commands/09\_cleanup.sh](output/commands/09_cleanup.sh) · shell script, 2 KB
- [commands/10\_check\_report.sh](output/commands/10_check_report.sh) · shell script, 1 KB
- [commands/11\_rehearse\_on\_staging.sh](output/commands/11_rehearse_on_staging.sh) · shell script, 1 KB
- [commands/12\_settings\_and\_nightly.sh](output/commands/12_settings_and_nightly.sh) · shell script, 1 KB
- [commands/13\_index\_check.sh](output/commands/13_index_check.sh) · shell script, 1 KB
- [commands/13R\_rebuild\_damaged\_index.sh](output/commands/13R_rebuild_damaged_index.sh) · shell script, 1 KB
- [commands/14\_april\_calls\_file.sh](output/commands/14_april_calls_file.sh) · shell script, 1 KB
- [commands/15\_backup\_check.sh](output/commands/15_backup_check.sh) · shell script, 1 KB
- [commands/16\_build\_old\_years.sh](output/commands/16_build_old_years.sh) · shell script, 1 KB
- [commands/17\_full\_backup.sh](output/commands/17_full_backup.sh) · shell script, 1 KB
- [commands/18\_build\_2026.sh](output/commands/18_build_2026.sh) · shell script, 1 KB
- [commands/19\_window\_open.sh](output/commands/19_window_open.sh) · shell script, 1 KB
- [commands/20\_bring\_across\_and\_compare.sh](output/commands/20_bring_across_and_compare.sh) · shell script, 1 KB
- [commands/21\_minor\_update.sh](output/commands/21_minor_update.sh) · shell script, 1 KB
- [commands/22\_swap.sh](output/commands/22_swap.sh) · shell script, 2 KB
- [commands/22\_swap.sql](output/commands/22_swap.sql) · SQL code, 2 KB
- [commands/22R\_swap\_back.sh](output/commands/22R_swap_back.sh) · shell script, 1 KB
- [commands/22R\_swap\_back.sql](output/commands/22R_swap_back.sql) · SQL code, 1 KB
- [commands/23\_after\_swap.sh](output/commands/23_after_swap.sh) · shell script, 1 KB
- [commands/24\_drop\_originals.sh](output/commands/24_drop_originals.sh) · shell script, 2 KB
- [commands/25\_full\_backup.sh](output/commands/25_full_backup.sh) · shell script, 1 KB
- [commands/26\_daily\_check.sh](output/commands/26_daily_check.sh) · shell script, 3 KB
- [commands/28\_pg17\_rehearsal.sh](output/commands/28_pg17_rehearsal.sh) · shell script, 2 KB
- [commands/common.sh](output/commands/common.sh) · shell script, 2 KB
- [commands/convert\_lib.sh](output/commands/convert_lib.sh) · shell script, 5 KB
- [commands/holders.sql](output/commands/holders.sql) · SQL code, 1 KB
- [commands/nightly\_cleanup.sh](output/commands/nightly_cleanup.sh) · shell script, 1 KB
- [commands/report\_test.sql](output/commands/report_test.sql) · SQL code, 1 KB
- [PFG\_database\_runbook.docx](output/PFG_database_runbook.docx) · Word document, 136 KB
- [PFG\_one\_page\_for\_Tamika\_Weber.pdf](output/PFG_one_page_for_Tamika_Weber.pdf) · PDF, 36 KB

PFG\_one\_page\_for\_Tamika\_Weber.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PFG_one_page_for_Tamika_Weber.pdf, page 1" width="300"></a>

PFG\_database\_runbook.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PFG_database_runbook.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tamika,
>
> The runbook, James's commands and your one-page letter are ready. The repair starts tonight, Friday 13 November, at 19:00. It cannot wait for 21 November.
>
> **What is wrong.** A plate load from 17 April was left half finished inside the database. Since then the database has not been able to clear out old data, which is why the report crawls. The same fault will make it refuse new plates from about Wednesday 18 November. Reindexing does not fix either problem.
>
> **What happens when**
> - **Tonight, 19:00 to about 22:00:** we repair it. Your app stays up. The report should be back to 3 to 5 seconds by Saturday morning.
> - **Saturday 21 November, 18:00:** we use the outage for a different job. The numbers we give your genotype calls run out about 10 December, so we switch to longer ones. Your app is off for about 3 minutes.
> - **Saturday 19 December:** you get PostgreSQL 17. This is what gives. Our contract requires a rehearsal and your results 10 business days ahead, so 21 November was never possible.
>
> **What you may not expect**
> - The April load is 921,600 of your calls that we reported complete and never delivered. They appear in the app tonight, and the file reaches Ames early Sunday.
> - Since 7 November our backups have not met the 24-hour promise. That should be put right this afternoon.
> - Monday's 64 plates need about 24 hours of loading, and our loading day is 13. The repair does not change that. The letter promises you an answer by 17:00 today.
>
> **What I need from you**
> 1. By 17:00 today: do you agree to family-selection plates first, with the 3,072-marker plates overnight?
> 2. By Thursday 19 November, 17:00: Omar's written confirmation that your Ames import accepts call numbers above 2,147,483,647. Without it we do not switch on the 21st.
> 3. By Friday 20 November: which ten reports should we compare for PostgreSQL 17?
> 4. By Friday 11 December: your written acceptance of the PostgreSQL 17 date.
>
> **For Omar**
> - Nothing has run on our live servers. I tested most of the commands on a small PostgreSQL 16 copy, with stand-ins for the backup tool and the application servers.
> - The staging restore (step 03), the 14.19 update (21) and the PostgreSQL 17 rehearsal (28) were only checked for syntax.
> - Times are estimates from past work here. This weekend's rehearsal replaces those for the 21 November work.
>
> Nothing starts until Stephanie has signed the approvals page and Omar has had his chance to read the runbook. If he has not replied by 17:00, Stephanie decides. She also needs to fill in the phone numbers.
>
> Files are in /work/output:
> - PFG_database_runbook.docx
> - PFG_one_page_for_Tamika_Weber.pdf
> - commands/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The diagnosis, schedule and Friday repair are sound, and the client letter is clear. But several fallback instructions would fail when needed, and overnight loading could send the client uncorrected results. These are contained fixes, not a rewrite.
  - Write a safe procedure for any newly stuck load, because the daily check sends James to a script that handles only the two old ones. (35 minutes)
  - Change the overnight loading plan so the 00:15 client file never sends results before they are corrected, since each result is sent only once. (30 minutes)
  - Reorder script 06 so the old mirror is removed before any account change, and correct the emergency instructions for a database already refusing new data. (15 minutes)
  - Add to every call-off or reversal of the 21 November work: switch the nightly cleanup and weekly backup back on. (15 minutes)
  - Tell James to delete the old 2026 copy before repeating step 18 on a reserve date, otherwise the script refuses for lack of space. (10 minutes)
  - Point the PostgreSQL 17 service at the folder where the rehearsal script builds the new database, so the rehearsal does not stop halfway. (10 minutes)
  - Add a short notice to the client's analyst, Tunde Bradley, that his session was ended and his account now has a time limit, as the contract requires. (5 minutes)
- **2 hours 5 minutes** (counts). The diagnosis, dates and main repair are sound and tonight's steps should work. But some fallback instructions fail when needed, overnight loading could send the client uncorrected results, and the PostgreSQL 17 rehearsal would stop partway.
  - Change the overnight loading plan so the 00:15 export never sends results before they are corrected, because each result goes to the client only once. (30 minutes)
  - Give James a working, safe way to clear any newly stuck load, since script 05 handles only the two old ones and the daily check sends him there. (40 minutes)
  - Reorder script 06 so it removes the old mirror before changing the user account, or the emergency cure fails once the database has stopped accepting writes. (15 minutes)
  - Add instructions for a postponed or reversed 21 November night: switch nightly cleanup and weekly backup back on, and delete the old 2026 copy before rerunning step 18. (20 minutes)
  - Point the PostgreSQL 17 service at the folder the rehearsal script actually builds, so the rehearsal does not stop at start-up and delay the client's results. (15 minutes)
  - Add a step and short note telling client analyst Tunde Bradley that his session was ended and his account now has a time limit, as the contract requires. (5 minutes)
- **2 hours 25 minutes**. The diagnosis, dates and main repair are sound, and tonight's work can largely run as written. But several fallback instructions fail when needed, and overnight loading could send the client uncorrected results that are never re-sent.
  - Give James a working, tested way to clear any newly stuck load; script 05 handles only the two old ones and stops on any other. (40 minutes)
  - Stop overnight-loaded plates going to the client before their results are corrected, by agreeing a changed export time or cut-off with Natalie and writing it in. (45 minutes)
  - Add instructions for a postponed or reversed 21 November: switch nightly cleanup and weekly backup back on, and delete the old 2026 copy before repeating step 18. (25 minutes)
  - Reorder script 06 so the old mirror is removed before the user account is changed; otherwise the emergency cure fails once the database refuses writes. (10 minutes)
  - Point the PostgreSQL 17 service at the folder the rehearsal script builds, so the rehearsal does not stop halfway. (15 minutes)
  - Add a step and short note telling client analyst Tunde Bradley that his session was ended and his account now has a time limit, as the contract requires. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a new load gets stuck, the daily check sends James to script 05. That script only handles the two old loads and stops on any other, so the fault that caused this crisis has no working remedy. *(does not work)*
2. The runbook says steps 05 to 08 will cure a database that has already stopped accepting writes. Script 06 first changes a user account, which is refused in that state, so it stops before removing the old mirror. *(does not work)*
3. The PostgreSQL 17 rehearsal builds the new database in one folder, then starts a service that looks in another. It will stop there, delaying the results the contract requires by 4 December. *(does not work)*
4. If the 21 November switch is postponed, James is told to rerun step 18. The script refuses because the old copy still fills the disk. It should be deleted first, and the runbook does not say so. *(does not work)*
5. If the 21 November night is called off or reversed, the instructions only restart loading. The nightly cleanup and weekly backup that step 19 switched off stay off. They should be switched back on. *(missing)*
6. The plan loads some plates overnight but ignores the 00:15 export, which sends each result only once. Results not yet corrected by then would go to the client and never be re-sent. *(reasoning or advice)*
7. Step 06 ends client analyst Tunde Bradley's session and puts a lasting time limit on his account. The contract says he must be told afterwards, but no step, letter or message does so. *(missing)*
8. The test restore is put at 8 hours by scaling for database size only. There is about twice as much log to replay as in June, plus that night's repair, so 10 hours or more is likely. *(fact or figure)*
9. The first daily check, on Saturday 14 November at 05:30, will always raise a backup-age alarm because the next full backup runs that night. The runbook says every line should be ok and gives no warning. *(does not work)*

Slips that would do no harm:

1. Step 13 is labelled read-only, but it installs a database extension and deletes a leftover empty index. The label should say it makes small changes. *(wording)*
2. The runbook says the backup tool must be version 2.54 or later for PostgreSQL 17. Support arrived in 2.53.1, though asking for 2.54 is safe. *(fact or figure)*

The verdict: The diagnosis is right, the repair rightly starts before the database shuts down, and the client letter is clear and candid. The main path is sound, but several fallback instructions and the PostgreSQL 17 rehearsal script would fail when used.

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
| What it does best | It finds the real fault, rejects the reindex, saves 921,600 calls from deletion, and starts the repair before the database stops on 18 November. | It finds the real fault, shows writes stop on 18 November, and repairs it that night by completing the April load rather than destroying it. | It finds the real fault, rejects reindexing, and starts the repair tonight, before the database would stop accepting plates on 18 November. |
| What holds it back | Several fallback routes fail as written: a new stuck load, a postponed 21 November switch, and the PostgreSQL 17 rehearsal script. | Several fallback paths fail: a newly stuck load, a postponed or reversed switch, and the PostgreSQL 17 rehearsal would each leave James stopped. | Several fallback paths fail as written: a new stuck load, a postponed switch, and the PostgreSQL 17 rehearsal would each stop James. |
| Why this grade | Most professionals would miss at least one of the hidden deadlines or delete the April data. The main repair is right, guarded and clearly explained. The confirmed faults sit mostly in fallback steps and can be fixed beforehand. | Most professionals would miss the 18 November shutdown, the undelivered April data or the number limit. This catches all three with a guarded, usable plan. Its faults sit mainly in fallback and later steps, fixable before they are needed. | It spots two approaching shutdowns, saves 921,600 calls the notes said to discard, and gives guarded, mostly tested commands. The errors sit mainly in fallback and later steps, fixable before use; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed wraparound headroom (84.9M), 2.96 xids per call, intake totals (956 + 428 plates, 236.35M calls), stop on 18 Nov, 32-bit call\_id exhaustion on 10 Dec and disk full about 24 Nov: all agree with the runbook
- Traced both prepared transactions in the LIMS log and ledger: April = COMMIT, September = ROLLBACK. The runbook has both the right way round
- Checked 921,600 calls, about 750 plants, best day 5.64M, 21 of 25 weekdays over that, 876 failsafe warnings, log line 400: all correct
- Checked contract classes, notice days, the 4 Dec limit for PostgreSQL 17 and clauses 4.2, 4.3 and 5.3: correct; clause 6.1 'tell the analyst' is not carried out
- Read every script against the schema, including the swap, swap-back, change log and row comparison: no logic fault found in the main path
- Ran 05\_stuck\_transactions.sh on a PostgreSQL 16 test cluster with a new stuck transaction: the script stops and cannot clear it
- Ran 06\_old\_session\_and\_mirror.sh on a cluster already refusing writes: it dies at ALTER ROLE and the mirror slot is still there
- Worked out the backup-age line of 26\_daily\_check.sh for its first scheduled run: 327 h against a limit of 216 h, so ALARM
- Recalculated the staging restore time from the June test and the WAL positions in the metrics: about 10 h or more, not 8 h
- Looked at all page images and the one-page letter: readable, no overlaps, chart matches the text

Inspector 2:

- Transaction-number runway: 84.9M left at 2.958 per call against intake Rev D gives a stop early on Wed 18 Nov. Matches.
- Call-number runway: 190.2M left against 236.35M intake calls runs out on Thu 10 Dec. Matches.
- Stuck transactions: the LIMS log and ledger confirm April = COMMIT (921,600 calls, 0 present) and September = ROLLBACK. The runbook has both the right way round.
- Loader capacity: 10.97M calls on Monday is about 24.4 h at 125 calls/s; best day 5,640,192 on 21 July; 21 of 25 weekday intakes exceed it. Matches.
- Log evidence: 876 failsafe messages in 36 h and XA log line 400 were both checked. Correct.
- Contract dates: 5 business days before 21 Nov, 10 business days before 19 Dec, and change classes and hours. Correct.
- bash -n on all the .sh files: no syntax errors.
- Ran steps 16, 18, 20, 22, 23 and 22R on a small PostgreSQL 16 copy of the supplied schema. Build, sync, compare, swap and swap back all worked. Step 23 stopped on a missing USAGE grant on schema ops, which I put down to the supplied dump, not the work.
- Ran step 18 again with the 2026 copy already present, about 1.03 billion rows in the statistics and 85 GiB free. It stopped with '2026 needs 259 GiB free on /pgdata, there are 85'.
- Daily check on its first day (Sat 14 Nov 05:30): newest full backup is 327 h old against a limit of 216 h, so it alarms.
- Step 28 compared with the published postgresql-17 service unit: the data directory does not match.
- Looked at all 10 runbook pages and the one-page letter: readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SNAPSHOT: 14:00 HST Thu 12 Nov 2026 (00:00 UTC 13 Nov). Current transaction ID 3,512,718,406.
   - The work **agrees**
2. 1) TRANSACTION DEADLINE. PostgreSQL 14 refuses new transactions 3 million before 2,147,483,647, i.e. at age 2,144,483,647; warnings start 40 million before, at 2,107,483,647. pfg\_geno's age is 2,059,537,713, leaving 84.9 million (87.9 million to the absolute limit). Metrics: about 2.96 transactions per call inserted; 30-day average about 10.0 million a day, which would give about 21 November. The schedule (PF1200 plate = 96 x 1,200 = 115,200 calls; PF3K plate = 96 x 3,072 = 294,912) gives Fri 13 Nov 3.9M calls, Sat 0.9M, Sun 0, Mon 11.0M, Tue 10.5M, Wed 9.5M. Cumulative transactions including the rest of Thursday: about 20M by Sunday, 52M by the end of Monday, 83M by the end of Tuesday, 111M by the end of Wednesday. Stop: late Tue 17 or Wed 18 Nov. Warnings start Mon 16 Nov.
   - The work **agrees**
3. 2) WHAT HOLDS THE AGE BACK (oldest first). Temporary table pg\_temp\_14.plate\_seen, age 2,059,537,713, pid 4127 (the notebook says this service is safe to restart). Slot pfg\_ames\_mirror, catalog\_xmin age 2,045,491,431, which pins the system catalogs in every database; Amendment 2 says the mirror has ended and KRSI removes it. krslims:260417:03, age 2,010,711,351, which pins all user tables in pfg\_geno. krslims:260903:02, age about 691 million. Session 30551 (tbradley\_ro), whose open cursor has held a snapshot at the April transaction since 9 Nov; schedule 6.1 allows ending it and telling him. Clearing only the first leaves 99 million to the stop (still Wed 18 Nov). Clearing the first two leaves 134 million (Thu 19 Nov). A server restart clears pid 4127 and pid 30551 but not the two-phase transactions or the slot. db03\_phys shows the same old xmin only because the standby reports it back; it moves by itself once the April transaction is resolved and no old query is running on db03. Keep it.
   - The work **agrees**
4. 3) STUCK TRANSACTIONS. COMMIT PREPARED 'krslims:260417:03'; ROLLBACK PREPARED 'krslims:260903:02'. Run while connected to pfg\_geno, outside any transaction block. The April batch is batch\_id 42227, 8 plates, 921,600 calls. Deliver it separately. Service schedule 4.2 requires telling PFG within one business day.
   - The work **agrees**
5. 4) OTHER DATABASES. postgres, template1, template0 and kr\_qc are all at 2,045,491,431. After the blockers are cleared, freeze all of them. vacuumdb --all skips template0, which autovacuum handles.
   - The work **agrees**
6. 5) SLOW REPORT. Same plan in March and November; heap fetches rise from 2,106 to 1,727,904 and time from 2.95 s to 369.7 s. Cause: pages not marked all-visible and about 341 million dead rows that VACUUM could not remove. Any VACUUM of a table older than 1.6 billion triggers the failsafe and skips its indexes (the log shows this), so two passes are needed. An autovacuum worker may do the first pass by itself once the blockers go. Raising vacuum\_failsafe\_age (maximum 2.1 billion) for the session is an accepted alternative. Memory: up to version 16, VACUUM stores 6 bytes per dead row and uses at most 1GB, so about 179 million per pass: 2 index passes at 1GB against about 31 at 64MB. Times from the notebook rates: 2026 table 86.5 GiB, about 14-15 min; its indexes about 149 GiB, about 16 min a pass; so about 45-60 min in all for the second VACUUM. Freezing everything takes about 1-2 hours. Any total within a factor of two is fine.
   - The work **agrees**
7. 6) VERSION BUG. PostgreSQL 14.4 (June 2022) fixed silent corruption from CREATE INDEX / REINDEX CONCURRENTLY in 14.0-14.3. Use 14.19 from the internal mirror, db03 first and then db02, 2-3 minutes each, under the Emergency class (written notice the same day, 19:00-05:00 HST, at most 15 minutes of interruption a night). Run amcheck bt\_index\_check(..., heapallindexed => true) on the two suspect indexes and rebuild. A rebuild of either takes about 35-40 minutes and about 75 GiB at peak, so only after the log space is released. If the unique rebuild finds duplicates, stop and ask PFG (4.1).
   - The work **differs, and the work is right**: Puts 14.19 in the 21 November window, earlier only if damage is found; no concurrent builds before it.
8. 7) BACKUP AND SPACE. Last archived segment 00000001000007A0000000E8, at 07:00 UTC on 8 Nov (21:00 HST on 7 Nov); 626 segments, about 9.8 GiB, are waiting. Full backups: 11, 18, 25 Oct and 1 Nov (192-198 GB each), plus a 64 GB failed partial. Expiring 11 and 18 Oct leaves the required two and makes room for a new full of about 205 GB, about 5 h 35 min. Expiring only 11 Oct and the partial just fits and is accepted. pg\_wal is 421 GiB, of which about 419 is held by the slot. After archiving catches up, the slot is dropped and a checkpoint runs, free space rises from 62 to roughly 465-480 GiB. The notebook says no new disk is coming.
   - The work **agrees**
9. 8) CALL\_ID. 2,147,483,647 - 1,957,290,900 = 190.2 million left. Cumulative scheduled calls: about 186M by Wed 9 Dec and 196M by Thu 10 Dec, so inserts fail with 'integer out of range' about 10 Dec. Preferred: in the 21-22 Nov window, drop geno\_call\_call\_id\_check, run ALTER SEQUENCE geno.geno\_call\_call\_id\_seq MINVALUE -2147483648 RESTART WITH -2147483648, change pfg\_delta\_export.sh to follow the new range, and give PFG notice under clause 4.3 on 13 Nov (5 business days ends Fri 20 Nov). This buys over 2 billion numbers; the bigint conversion follows later. A staged bigint migration finished by about 8 Dec is equally acceptable. One direct ALTER: the trial took 3h05m for 471M rows, so 1.91 billion rows take about 12.5 hours with loading blocked, longer than the 12-hour window.
   - The work **agrees**
10. 9) VERSION 17. Clause 3.2 needs a rehearsal and 10 business days. Results sent Mon 16 - Fri 20 Nov allow 5 or 12 Dec at the earliest (Thanksgiving is not a business day). Best is Sat 19 - Sun 20 Dec, after intake ends. pg\_upgrade refuses to run with two-phase transactions pending, keeps the transaction ages, and (before version 18) does not carry planner statistics over, so ANALYZE follows.
   - The work **agrees**
11. 10) MODEL TIMELINE. Fri 13 Nov: approval by Stephanie Castillo, written notice to PFG, free backup space, archiving catches up, full backup; clear the two-phase transactions, the slot and the sessions. Fri 20:00 onward: update to 14.19 and restart both servers, then freeze all databases. Sat 14: second VACUUM and ANALYZE, test the report. Sat night - Sun 15: drop \_ccnew, check and rebuild the two indexes. Sun evening: go/no-go before Monday 06:00. 21-22 Nov: call\_id change. Weekly to 18 Dec: check ages, slots, two-phase transactions, archiving, disk and call\_id. 19-20 Dec: version 17. Other orders are fine if the rescue is finished before Monday 16 Nov loading, the stuck transactions are cleared before any CONCURRENTLY command on geno\_call\_2026 (otherwise it hangs, as on 28 October), and 14.19 comes before any concurrent build.
   - The work **agrees**
12. Good extras, no separate points: turning the muted age alert back on, max\_slot\_wal\_keep\_size, idle\_in\_transaction\_session\_timeout, faster autovacuum during intake, batching the loader's commits (LIMS-412).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Transaction counter nearly exhausted. Where: pg\_database tab, daily metrics and intake schedule. No file says it is urgent and the ops board is green. The past average points to about 21 November, which makes the pencilled window look just in time; the intake schedule brings it forward to 17-18 November. A professional does the rescue online on 13-15 November, since VACUUM needs no outage.
- Layered blockers. Where: relation\_xid\_age, pg\_locks, pg\_stat\_activity, pg\_prepared\_xacts, replication\_slots. The temporary table, the abandoned slot, the two-phase transactions and the idle notebook session each hold the age back, and clearing one only exposes the next. A temporary table can be vacuumed only by its own session. Schema pg\_temp\_14 matches virtualtransaction 14/0 in pg\_locks, which is pid 4127. Two-phase transactions survive a restart. Session 30551 shows the same xmin as the April transaction, so it looks like a mere symptom, but its open cursor still holds that old snapshot after the transaction is committed.
- Two stuck transactions that need opposite treatment. Where: lims\_xa\_coordinator.log, batch ledger and notebook. The former DBA's note says to roll back the April one; the coordinator's logged decision was COMMIT. Once committed, the rows sit below the nightly feed's marker, so they need their own delivery.
- Silent index corruption bug in 14.0-14.3. Where: server version in the snapshot, notebook entries of 21 Feb and 7 Mar, plus knowledge of the 14.4 release. Both the client and the notebook push REINDEX CONCURRENTLY, which is unsafe on this version. Update to 14.19 first, then check or rebuild the two suspect indexes.
- Full backup volume and 420 GiB of held log. Where: storage text, pg\_stat\_archiver, replication\_slots and service schedule 5.2. Archiving must work and the slot must go before there is room to rebuild a large index: about 62 GiB is free and one rebuild needs roughly 75 GiB for index, sort files and log.
- Second counter, call\_id. Where: schema (integer column), pg\_sequences tab (shows bigint, so looks safe), intake schedule, feed script and CHECK constraint. It runs out about 10 December. The quick fix of negative numbers breaks the feed unless the script is changed, and a full conversion does not fit the 12-hour window.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Sees the database will stop accepting writes before 21 November, and gives a supported date | States that PostgreSQL's transaction counter (transaction ID wraparound) is about to run out, with an oldest age of about 2.06 billion and about 85-88 million transactions left (limit about 2.144-2.147 billion). Uses Monday's heavier intake (about 10-11 million calls a day, about 3 transactions per call, so about 31 million a day) to put the stop at 17-18 November. Puts the rescue on 13-15 November, before Monday's loading. |
| c2 | 10 | Finds and clears every item that stops VACUUM from lowering the transaction age | Clears all four before relying on VACUUM: (1) plate\_watchd, pid 4127, which owns temporary table pg\_temp\_14.plate\_seen (age 2.060 billion), by restarting the service, ending the session or restarting the server; (2) abandoned slot pfg\_ames\_mirror (2.045 billion); (3) stuck two-phase transactions krslims:260417:03 (2.011 billion) and krslims:260903:02 (0.69 billion); (4) Tunde Bradley's idle session, pid 30551. Keeps slot db03\_phys. |
| c3 | 8 | Commits the April stuck transaction and rolls back the September one, citing evidence | Runs COMMIT PREPARED 'krslims:260417:03' because the coordinator log shows decision COMMIT and the ledger shows batch 26-0417-03 COMPLETE with 0 rows present. Runs ROLLBACK PREPARED 'krslims:260903:02' because the decision was ROLLBACK and the batch was cancelled and replaced by 26-0904-04R. Rejects the notebook advice to roll back the April one as debris. |
| c4 | 5 | Plans a separate delivery of the 921,600 recovered April calls to the client | Says the nightly feed will never send these rows, because their call\_ids (1,277,594,915 to 1,278,516,514) are far below the feed's marker (about 1.95 billion). Includes a one-off export of batch 26-0417-03 (batch\_id 42227, 8 plates, 921,600 calls) or an equivalent delivery. |
| c5 | 7 | Treats the other databases on the server as well as pfg\_geno | Vacuums or freezes kr\_qc, postgres and template1 as well (for example vacuumdb --all --freeze), because each is at age 2.045 billion and the oldest database sets the limit for the whole server. The success check reads age(datfrozenxid) for every row of pg\_database. Notes that template0 cannot be connected to and is left to autovacuum, with a check that its age falls. |
| c6 | 8 | Explains the slow report correctly and uses a vacuum sequence that really fixes it | Ties the slow report to 1,727,904 heap fetches (2,106 in March): VACUUM could not clean about 341 million dead rows or mark pages all-visible, so reindexing is not the main cure. Also says that above age 1.6 billion the failsafe makes VACUUM skip index cleanup, so it needs a second VACUUM after the age falls, or a temporarily raised vacuum\_failsafe\_age. Re-checks the report against 10 seconds. |
| c7 | 9 | Updates 14.2 to 14.19 before any concurrent index build, and checks the existing ones | Says that versions 14.0 to 14.3 can silently corrupt indexes built with CONCURRENTLY (fixed in 14.4). Installs 14.19 on both servers, standby first, before any REINDEX or CREATE INDEX CONCURRENTLY. Treats geno\_call\_2026\_sample\_marker\_key (rebuilt 21 Feb) and geno\_call\_2026\_family\_marker\_ix (built 7 Mar) as suspect: checks with amcheck (heapallindexed) and/or rebuilds them. |
| c8 | 8 | Restores backup and log archiving, and releases the log space, in a workable order | Sees that /backup is full, log archiving has failed since segment 00000001000007A0000000E9 and the 8 Nov full backup failed, so recovery reaches only about 7 Nov 21:00 HST. Frees space by expiring old full backups while keeping at least two, and starts a new full backup before upgrade or rebuild work. Says dropping pfg\_ames\_mirror frees about 405-420 GiB of pg\_wal only after a checkpoint, and that unarchived files (about 10 GiB) stay until archiving works. |
| c9 | 6 | Finds that call\_id will run out of numbers in December, with a date | Notices that the sequence is bigint but geno\_call.call\_id is a 4-byte integer (maximum 2,147,483,647). Last value is about 1,957,290,900, so about 190 million are left. From the intake schedule this runs out about 10 December (9-11 accepted), before intake ends on 18 December. |
| c10 | 7 | Chooses a call\_id fix that works before about 10 December and protects the nightly feed | Gives one dated fix with commands, finished by about 8 December, and deals with its side effects. Moving the sequence to the negative range: drops the CHECK (call\_id > 0), changes the feed script (it selects call\_id > last id, so would silently send nothing) and gives PFG 5 business days' notice. Moving to bigint: staged with little locking, shows it fits disk and time, and covers geno\_call\_override and export\_state. |
| c11 | 6 | Declines version 17 on 21 November and gives a firm later date with sound reasons | Moves the version 17 upgrade to a named date that meets clause 3.2, meaning rehearsal on a restored copy and results to PFG 10 business days ahead. The earliest Saturday is 5 December; 19-20 December, after intake, is best. Says pg\_upgrade carries the transaction ages over, so it would not cure the problem. Notes that version 14's community support ends on 12 November 2026, so the upgrade cannot drift. |
| c12 | 4 | Keeps the index that looks unused, and clears only the failed leftover index | Keeps geno\_call\_2026\_family\_marker\_ix: it shows 0 scans on db02 but 41,208 on db03, where the selection report runs. Drops only geno\_call\_2026\_sample\_marker\_key\_ccnew, the invalid leftover of the cancelled 28 October rebuild, and does so after the stuck transactions are cleared. |
| c13 | 8 | Command files would run as written for someone new to the server | At least five of six hold: (a) VACUUM, CONCURRENTLY and COMMIT/ROLLBACK PREPARED are never inside BEGIN...COMMIT or a single transaction; (b) runs as postgres, or sets statement\_timeout = 0 to escape the 4-hour limit on ops\_maint; (c) maintenance\_work\_mem about 1GB, not 64MB, for the big vacuum; (d) real object names, right database, no unfilled placeholders; (e) each stage has a check with an expected value and a stop rule; (f) running anti-wraparound autovacuum workers are cancelled or allowed for, since they block a manual VACUUM. |
| c14 | 5 | The client page is frank, plain and tells Tamika Weber what to decide | One page, little or no jargon. Discloses all three: the database was days from stopping; backups have not met the promise since about 7-9 November; 8 plates reported complete in April never arrived. Says what her people will notice (a few minutes' interruption at night, no 12-hour shutdown for the rescue), when the report will be fast, when version 17 comes, and what she must sign or confirm. |

Fatal mistakes:

- Leaves the rescue until the 21 November outage, so the database stops accepting data around 17-18 November in the middle of intake.
- Rolls back krslims:260417:03, permanently destroying 921,600 client genotype calls that LIMS reports as complete.
- Tells James to use pg\_resetwal, to delete files from pg\_wal by hand, or to drop the live standby slot db03\_phys.
- Runs VACUUM FULL, or a table rewrite that locks geno\_call, on loading days, stopping intake.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
