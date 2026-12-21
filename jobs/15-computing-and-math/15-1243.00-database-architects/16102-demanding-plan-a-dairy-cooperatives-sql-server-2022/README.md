# Plan a dairy cooperative's SQL Server 2022 upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16102

> **O\*NET task:** Plan and install upgrades of database management system software to enhance database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan a dairy cooperative's move from SQL Server 2016 to 2022, with a board plan, a timed cutover runbook and the database scripts. |
|:---|:---|
| Employer (invented) | Frio Draw Dairy Producers, Inc., Friona, TX |
| To hand over | Word upgrade plan, Excel cutover runbook and numbered T-SQL scripts |
| Time a person needs from scratch | **68 hours** (three estimates: 50, 68, 68) |
| Left for a person after the AI | **6 hours 15 minutes**, so 90.8% of a person's time is saved (three judges: 6 hours 5 minutes, 6 hours 15 minutes, 6 hours 30 minutes) |
| Mistakes that matter | **12** |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ngozi Pruitt, Director, Enterprise Data Systems  
> **To:** Tamika Brooks, Senior Database Architect  
> **Date:** Monday, 9 March 2026  
> **Subject:** CR-2026-0117: plan and runbook for the FRDSQL01 upgrade
>
> Dear Tamika,
>
> The Executive Committee has approved the replacement of SQL Server 2016 on FRDSQL01 with SQL Server 2022. The new server is built, the licenses are in hand and the second rehearsal is finished. I should be grateful if you would now take charge of the upgrade and prepare the documents from which it will be approved and carried out.
>
> Please let me have three things.
>
> 1. **An upgrade plan (Word, no more than ten pages)** for the Change Advisory Board, which Sharon Stone chairs. It should state what will move and when, how the new servers will be configured, what must be corrected beforehand, how the change can be reversed, and what the Board or I must decide. It should also give the performance improvement the business may rely on, both on the first morning and later. Mr. Guzman's summary reports a 36 percent reduction in query time, and I have been asked to confirm a figure to the Committee.
>
> 2. **A cutover runbook (Excel)** for the people working on the night. It should run from the preparation in the preceding weeks to the close of the first days in service, with clock times, durations, a named person for each step, the decision points and the rollback.
>
> 3. **The T-SQL scripts (.sql, one file or several, numbered in the order they are run)** for the preparation, the cutover, the rollback and the follow-up. Mr. Luna should be able to run them with nothing to fill in except passwords and file names that cannot be known until the night. Nothing is to be run on any server at this stage.
>
> My own expectation has been that we would move all four databases over the Memorial Day weekend. If the evidence supports a different course, please say so plainly and give your reasons, because I shall have to explain it to the Committee.
>
> The change request, our standard, the inventory, the rehearsal results, the calendar and the replies from the business owners are attached. I will be travelling from tomorrow, so please rely on the papers and state any assumption you have to make.
>
> Yours sincerely,
>
> Ngozi Pruitt  
> Director, Enterprise Data Systems  
> Frio Draw Dairy Producers, Inc.  
> Friona, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-0117\_change\_request.docx](inputs/CR-2026-0117_change_request.docx) · Word document, 38 KB
- [CR-SO-118862\_license\_confirmation.pdf](inputs/CR-SO-118862_license_confirmation.pdf) · PDF, 3 KB
- [DBS-07\_Change\_to\_production\_databases\_iss4.pdf](inputs/DBS-07_Change_to_production_databases_iss4.pdf) · PDF, 5 KB
- [FRDSQL01\_inventory\_2026-03-06.xlsx](inputs/FRDSQL01_inventory_2026-03-06.xlsx) · Excel workbook, 24 KB
- [FRDSQL01\_modules\_extract.sql](inputs/FRDSQL01_modules_extract.sql) · SQL code, 42 KB
- [FRDSQLT1\_ERRORLOG.txt](inputs/FRDSQLT1_ERRORLOG.txt) · text, 159 KB
- [FW\_CR-2026-0117\_downtime\_limits.eml](inputs/FW_CR-2026-0117_downtime_limits.eml) · email, 4 KB
- [Operations\_calendar\_2026\_rev6.xlsx](inputs/Operations_calendar_2026_rev6.xlsx) · Excel workbook, 13 KB
- [Rehearsal\_2\_summary.docx](inputs/Rehearsal_2_summary.docx) · Word document, 37 KB
- [VM\_build\_record\_CR-2026-0117.pdf](inputs/VM_build_record_CR-2026-0117.pdf) · PDF, 5 KB
- [rehearsal2\_query\_compare.csv](inputs/rehearsal2_query_compare.csv) · CSV table, 487 KB
- [rehearsal\_step\_timings.csv](inputs/rehearsal_step_timings.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-2026-0117\_Cutover\_runbook.xlsx](output/CR-2026-0117_Cutover_runbook.xlsx) · Excel workbook, 41 KB
- [CR-2026-0117\_Upgrade\_plan.docx](output/CR-2026-0117_Upgrade_plan.docx) · Word document, 93 KB
- [scripts/01\_prep\_FRDSQL01\_capture.sql](output/scripts/01_prep_FRDSQL01_capture.sql) · SQL code, 9 KB
- [scripts/02\_prep\_key\_backup.sql](output/scripts/02_prep_key_backup.sql) · SQL code, 3 KB
- [scripts/03\_prep\_FRDSQL11\_FRDSQL12\_instance.sql](output/scripts/03_prep_FRDSQL11_FRDSQL12_instance.sql) · SQL code, 8 KB
- [scripts/04\_prep\_FRDSQL11\_FRDSQL12\_server\_objects.sql](output/scripts/04_prep_FRDSQL11_FRDSQL12_server_objects.sql) · SQL code, 25 KB
- [scripts/05\_prep\_FRDSQL01\_tier1\_seed\_backup.sql](output/scripts/05_prep_FRDSQL01_tier1_seed_backup.sql) · SQL code, 3 KB
- [scripts/06\_prep\_FRDSQL11\_FRDSQL12\_tier1\_seed\_restore.sql](output/scripts/06_prep_FRDSQL11_FRDSQL12_tier1_seed_restore.sql) · SQL code, 9 KB
- [scripts/07\_prep\_FRDSQL01\_lottrace\_noexpand.sql](output/scripts/07_prep_FRDSQL01_lottrace_noexpand.sql) · SQL code, 4 KB
- [scripts/08\_prep\_FRDSQL01\_friodw\_full\_backup.sql](output/scripts/08_prep_FRDSQL01_friodw_full_backup.sql) · SQL code, 2 KB
- [scripts/09\_prep\_FRDSQL11\_friodw\_full\_restore.sql](output/scripts/09_prep_FRDSQL11_friodw_full_restore.sql) · SQL code, 3 KB
- [scripts/10\_prep\_readiness\_check.sql](output/scripts/10_prep_readiness_check.sql) · SQL code, 6 KB
- [scripts/11\_cut\_FRDSQL01\_friodw\_differential.sql](output/scripts/11_cut_FRDSQL01_friodw_differential.sql) · SQL code, 3 KB
- [scripts/12\_cut\_FRDSQL11\_friodw\_online.sql](output/scripts/12_cut_FRDSQL11_friodw_online.sql) · SQL code, 4 KB
- [scripts/13\_cut\_FRDSQL01\_dispatch\_plan.sql](output/scripts/13_cut_FRDSQL01_dispatch_plan.sql) · SQL code, 3 KB
- [scripts/14\_cut\_FRDSQL11\_dispatch\_plan\_copy.sql](output/scripts/14_cut_FRDSQL11_dispatch_plan_copy.sql) · SQL code, 3 KB
- [scripts/15\_cut\_FRDSQL01\_stop\_jobs.sql](output/scripts/15_cut_FRDSQL01_stop_jobs.sql) · SQL code, 4 KB
- [scripts/16\_cut\_FRDSQL01\_tail\_log.sql](output/scripts/16_cut_FRDSQL01_tail_log.sql) · SQL code, 3 KB
- [scripts/17\_cut\_FRDSQL11\_restore\_tail\_recover.sql](output/scripts/17_cut_FRDSQL11_restore_tail_recover.sql) · SQL code, 5 KB
- [scripts/18\_cut\_FRDSQL12\_restore\_tail.sql](output/scripts/18_cut_FRDSQL12_restore_tail.sql) · SQL code, 5 KB
- [scripts/19\_cut\_FRDSQL11\_checkdb.sql](output/scripts/19_cut_FRDSQL11_checkdb.sql) · SQL code, 2 KB
- [scripts/20\_cut\_FRDSQL11\_configure.sql](output/scripts/20_cut_FRDSQL11_configure.sql) · SQL code, 5 KB
- [scripts/21\_cut\_FRDSQL11\_technical\_checks.sql](output/scripts/21_cut_FRDSQL11_technical_checks.sql) · SQL code, 8 KB
- [scripts/22\_cut\_FRDSQL11\_open\_for\_service.sql](output/scripts/22_cut_FRDSQL11_open_for_service.sql) · SQL code, 3 KB
- [scripts/23\_cut\_FRDSQL11\_logshipping\_primary.sql](output/scripts/23_cut_FRDSQL11_logshipping_primary.sql) · SQL code, 5 KB
- [scripts/24\_cut\_FRDSQL12\_logshipping\_secondary.sql](output/scripts/24_cut_FRDSQL12_logshipping_secondary.sql) · SQL code, 6 KB
- [scripts/31\_rb\_FRDSQL11\_export\_since\_release.sql](output/scripts/31_rb_FRDSQL11_export_since_release.sql) · SQL code, 3 KB
- [scripts/32\_rb\_FRDSQL11\_stop.sql](output/scripts/32_rb_FRDSQL11_stop.sql) · SQL code, 2 KB
- [scripts/33\_rb\_FRDSQL01\_recover.sql](output/scripts/33_rb_FRDSQL01_recover.sql) · SQL code, 4 KB
- [scripts/34\_rb\_FRDSQLDR\_restore\_tail.sql](output/scripts/34_rb_FRDSQLDR_restore_tail.sql) · SQL code, 2 KB
- [scripts/35\_rb\_FRDSQL01\_warehouse\_load.sql](output/scripts/35_rb_FRDSQL01_warehouse_load.sql) · SQL code, 2 KB
- [scripts/36\_rb\_FRDSQL12\_bring\_up.sql](output/scripts/36_rb_FRDSQL12_bring_up.sql) · SQL code, 4 KB
- [scripts/41\_fu\_FRDSQL11\_sunday\_jobs.sql](output/scripts/41_fu_FRDSQL11_sunday_jobs.sql) · SQL code, 3 KB
- [scripts/42\_fu\_FRDSQL11\_register\_check.sql](output/scripts/42_fu_FRDSQL11_register_check.sql) · SQL code, 2 KB
- [scripts/43\_fu\_FRDSQL11\_report\_limits.sql](output/scripts/43_fu_FRDSQL11_report_limits.sql) · SQL code, 3 KB
- [scripts/44\_fu\_FRDSQL11\_settlement\_compare.sql](output/scripts/44_fu_FRDSQL11_settlement_compare.sql) · SQL code, 3 KB
- [scripts/45\_fu\_FRDSQL11\_lottrace\_160.sql](output/scripts/45_fu_FRDSQL11_lottrace_160.sql) · SQL code, 3 KB
- [scripts/46\_fu\_FRDSQL11\_friodw\_160.sql](output/scripts/46_fu_FRDSQL11_friodw_160.sql) · SQL code, 2 KB
- [scripts/47\_fu\_FRDSQL01\_final\_backup.sql](output/scripts/47_fu_FRDSQL01_final_backup.sql) · SQL code, 3 KB
- [scripts/48\_fu\_FRDSQL11\_milktrack\_160.sql](output/scripts/48_fu_FRDSQL11_milktrack_160.sql) · SQL code, 3 KB
- [scripts/49\_fu\_FRDSQL11\_producerpay\_160.sql](output/scripts/49_fu_FRDSQL11_producerpay_160.sql) · SQL code, 7 KB

CR-2026-0117\_Upgrade\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CR-2026-0117_Upgrade_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CR-2026-0117_Upgrade_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ngozi,
>
> The upgrade plan (7 pages), the cutover runbook and 39 numbered scripts are ready. Nothing has been run on any server. The scripts have had only a basic text check, so rehearsal 3 will be their first real test.
>
> **Move on 20 and 21 June, not over Memorial Day**
> - **Freeze:** 23 to 26 May is the advance payment freeze. It covers ProducerPay and the systems it reads.
> - **Time:** Mr. Freeman allows three hours on paper until the end of May. All four databases in one outage need 6 h 11 min under DBS-07, which is also more than his June limit of 4 h 30 min.
> - **What fits:** MilkTrack, LotTrace and ProducerPay move together on Sunday 21 June from 00:00, with release planned for 03:09. With contingency and a full rollback it ends at 04:18, 12 minutes inside the limit.
> - **FrioDW:** It is copied on Saturday without an outage. The dispatch plan is written before midnight.
> - **Reserve date:** 18 and 19 July also fits, but falls five days after Microsoft's support ends.
>
> **Please do not confirm 36 percent**
> - **What you can say:** about 10 percent less query time for the three operational databases on the first morning, and about 28 percent from late August. Rehearsal 3 must confirm both.
> - **Why not 36:** the rehearsal ran on Developer Edition, which has features our Standard Edition lacks. Mr. Guzman's setting also made four scale house statements 61 to 286 percent slower. It paid only 1,229 of 3,697 settlement lines, without any error.
> - **Warehouse:** it will probably become slower. I estimate the nightly load at about 5 h 20 min instead of 2 h 08 min.
>
> **Decisions needed**
> 1. **Second administrator (you, by 2 April).** DBS-07 requires two on the night, and Mr. Luna has approved leave from 19 to 28 June. I have named Mr. Guzman, who would need the rights. Mr. Luna's part is the preparation and the follow-up.
> 2. **Exception to DBS-07 (Ms. Stone, in writing, by 2 April).** After release there is no way back to SQL Server 2016 without losing what was entered since. Reversing log shipping, as Mr. Guzman suggests, cannot work. The request is in section 7 of the plan.
> 3. **Edition (the Committee, by 15 May).** Please ask Canyon Rim now for an Enterprise quotation, and decide once rehearsal 3 has measured the warehouse.
>
> **Two conditions could still change the plan**
> - **Database check:** it may take longer on Standard Edition than the 69 minutes we measured. The steps inside the outage may take 200 minutes at most.
> - **Amarillo copy:** the hand-over to the new server has not been rehearsed.
>
> I took the Standard Edition limits and the support end date from memory. Please have them checked against Microsoft's current pages before approval. The other assumptions are in section 10, including that you can be reached by telephone on the night. The Change Office still has to enter the telephone numbers in the runbook.
>
> Files are in /work/output:
> - CR-2026-0117_Upgrade_plan.docx
> - CR-2026-0117_Cutover_runbook.xlsx
> - scripts/ (01 to 49, with gaps between the phases)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 hours 5 minutes**. The date, reasoning and performance advice are sound and the documents are thorough. But the rehearsals cannot run safely as written, and the call-off, emergency switch and some promises to approvers are wrong. All can be corrected within the existing plan.
  - Keep live business jobs and outside connections switched off in both rehearsals, so customers do not get duplicate ship notices and lab files are not taken. (45 minutes)
  - Fix the call-off at 23:45 so the 01:30 load cannot write Sunday's dispatch plan twice, and correct the claim that nothing has changed. (20 minutes)
  - Make the emergency switch to Amarillo work without the warehouse database, or send that database earlier, and correct the 30-minute promise. (60 minutes)
  - Reschedule rehearsal 3, and rehearsal 4 where affected, so copying and restoring finish before the timed run and the listed work fits the hours allowed. (40 minutes)
  - Make the rehearsal scripts fetch log backups from the stand-in server's folder instead of the live server's, and correct the rehearsal instructions. (25 minutes)
  - Correct the claim that turning back before release loses nothing: hold the jobs until release and say how early entries are kept or re-entered. (35 minutes)
  - Make the list of rows added since release cover tables without automatic numbers, or tell the Vice President plainly in the exception request what it misses. (50 minutes)
  - Keep log backups on the new server for 35 days as the company standard requires, instead of 7, and check there is storage for them. (10 minutes)
  - Change the go/no-go check so the deliberately filled temporary-storage drive no longer causes a certain failure. (10 minutes)
  - Make the Power BI refresh wait until the longer nightly load has finished, so managers do not see incomplete figures. (25 minutes)
  - Correct the follow-up check so it shows how far behind Amarillo really is and lists the Enterprise features in use, as promised. (20 minutes)
  - Make the slow-statement check after later database changes cover the first hour, or change the instruction on when staff should run it. (25 minutes)
- **6 hours 15 minutes** (counts). The date, reasoning and performance advice are sound and the documents are thorough. But rehearsals could send real customer notices, and several fallback steps would fail or lose data, so these need correcting before approval.
  - Add a rehearsal safeguard that keeps live business jobs, customer ship notices and lab file pickup switched off or pointed at test systems. (60 minutes)
  - Make rehearsal servers fetch log backups from the stand-in server's folder, not production's, so the rehearsed final restore can work. (30 minutes)
  - Reschedule rehearsal 3, and check rehearsal 4: start copying to Amarillo earlier and allow about 600 minutes for the timed run. (40 minutes)
  - Fix the call-off path so the old server's 01:30 load cannot write Sunday's dispatch plan a second time, and correct the runbook wording. (25 minutes)
  - Make the emergency switch to Amarillo workable without the warehouse database, by restoring it first or skipping those steps, and correct the 30-minute claim. (60 minutes)
  - Correct the claim that turning back before release loses nothing: hold jobs until release, and say how the test weigh-in and other early entries are recovered. (35 minutes)
  - Extend the list of rows added since release to tables without automatic numbers, or state the gap plainly in the exception request the Vice President signs. (45 minutes)
  - Keep the new server's log backups for 35 days as the company standard requires, and check the backup storage can hold them. (15 minutes)
  - Change the go/no-go check so the deliberately filled temporary-storage drive does not always fail it. (10 minutes)
  - Make the Power BI extract refresh wait for the nightly load to finish, rather than starting at 06:15 on incomplete figures. (20 minutes)
  - Make the follow-up check show how far behind the Amarillo copy really is, not just the age of the backup at Friona. (20 minutes)
  - Correct the slow-statement check used after the later database changes so it includes the hour in which the change was made. (15 minutes)
- **6 hours 30 minutes**. The date, reasoning, performance advice and structure are sound and can be kept. But the rehearsals could disturb live systems and cannot run as timed, and the call-off, emergency switch and some promises to approvers are wrong.
  - Keep customer ship notices, lab file pickup and other outward-facing jobs switched off during both rehearsals, in script 22 and the runbook, so no duplicates reach real systems. (45 minutes)
  - Re-plan rehearsals 3 and 4: start after the Amarillo copy and restores are finished, and allow enough hours for all the listed work. (50 minutes)
  - Make the rehearsal copies fetch log backups from the stand-in server's folder instead of the production server's, and correct the rehearsal instructions. (35 minutes)
  - Change the call-off procedure so the 01:30 load cannot write Sunday's dispatch plan twice, either by deleting the early plan or holding the job. (25 minutes)
  - Make the emergency switch to Amarillo work without the warehouse database, by skipping those steps or restoring it first, and correct the 30-minute estimate. (60 minutes)
  - Stop claiming that turning back before release loses nothing: start business jobs only after release, and say how entries made from 02:49 are re-entered. (35 minutes)
  - Extend the export script to tables without an automatic number, such as settlement lines, or state the gap plainly in the exception request the Vice President signs. (50 minutes)
  - Keep the new server's log backups for 35 days as the company standard requires, instead of 7, and check the backup storage has room. (20 minutes)
  - Exempt the temporary-storage drive from the free-space test, or size its files smaller, so the go or no-go check can actually pass. (10 minutes)
  - Make the daily Power BI refresh wait until the slower nightly warehouse load has finished, so managers do not receive incomplete figures. (20 minutes)
  - Give the runbook a check on the Amarillo server showing how far its copy is behind, since script 42 only shows the backup's age at Friona. (20 minutes)
  - Correct the slow-statement check so it includes the hour in which a setting was changed, otherwise the early checks after the summer changes show nothing. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the night is called off at 23:45, the runbook restarts the old server's jobs and says nothing has changed. The 01:30 load then writes Sunday's dispatch plan a second time. That job must stay off, or the first plan must be deleted. *(does not work)*
2. Both rehearsals run the script that switches on the live business jobs, including ship notices to customers and lab file pickup, against the real outside systems. Nothing says to hold these back, so duplicate notices could go out while the old server is still in use. *(reasoning or advice)*
3. The emergency switch to Amarillo is given as 30 minutes, but its scripts stop with an error because the warehouse database is not there. The first copy is sent only on 24 June. It must be restored first, or those steps skipped. *(does not work)*
4. Transaction log backups of the three main databases on the new server are deleted after 7 days. The company standard requires 35 days, and neither the plan nor the exception request mentions the difference. *(fact or figure)*
5. The go/no-go check can never pass on the new servers. The setup script fills the temporary-storage drive to within 20 to 40 GB, and the check fails any drive with 50 GB or less free. Yet the runbook demands that every line pass. *(does not work)*
6. Rehearsal 3 cannot run as timed. Copying to Amarillo would end about 10:24, before any restore, but the timed run starts at 08:00. The listed work also needs about 600 minutes against 480 allowed. Board approval depends on this rehearsal. *(reasoning or advice)*
7. In rehearsals the new servers would still fetch log backups from the production server's folder, not from the stand-in. Changing the server name as instructed does not change the folder, so the copies would not follow and the final restore would fail. *(does not work)*
8. The plan says turning back before release loses nothing. Jobs and applications start on the new server at 02:49, with one real truck weigh-in, before the release decision at 03:09. Going back to 00:20 would lose those entries. *(reasoning or advice)*
9. The exception request tells the Vice President that a script lists all rows added since release. It covers only tables with an automatic number column and silently skips others, such as settlement lines. *(fact or figure)*
10. The plan expects the nightly load to run until about 06:50, but the job that refreshes the Power BI extracts still starts at 06:15. Nothing moves it or makes it wait, so managers could get incomplete figures. *(missing)*
11. After the August change to the scale house database, staff are told to check for slow statements after 15 minutes. The check leaves out the hour in which the change was made, so it shows nothing then and almost nothing after one hour. *(does not work)*
12. The runbook uses script 42 to confirm that Amarillo is less than 45 minutes behind. The script shows only the age of the backup at Friona, so a stalled Amarillo copy would go unseen. It also omits the Enterprise features its header promises. *(does not work)*

The verdict: The date, outage sums, performance figures and main technical risks are right and clearly argued. The runbook and scripts still need correcting: calling off the night duplicates the dispatch plan, the Amarillo failover stops with an error, and the rehearsals cannot run as written.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the one workable weekend and shows, with evidence, why neither Memorial Day nor the 36 percent figure can be promised. | It proves Memorial Day and the 36 percent figure are wrong, finds the one workable weekend, and gives honest replacement figures with reasons. | It rejects Memorial Day and the 36 percent claim with solid evidence, and offers a workable June date and defensible figures instead. |
| What holds it back | Several scripts and runbook branches fail or mislead when used, notably the call-off path, live jobs during rehearsals and the Amarillo emergency switch. | Rehearsal and fallback paths have real faults: live jobs could send duplicate customer notices, and the Amarillo emergency switch stops with an error. | Rehearsals as written would start live business jobs against real outside systems, and they cannot run in the time or from the folders given. |
| Why this grade | The main decisions are right and hidden traps, such as underpaid settlements and edition limits, are caught. The script and rehearsal faults are real but fixable before June, and most professionals would miss more. | The central decisions are right, and it catches hidden dangers most would miss, such as underpaid producers and unusable processors. The script and rehearsal faults need fixing, but three months of preparation and two rehearsals remain. | The main decisions are right, well evidenced and clearly explained, with hidden traps found that many professionals would miss. The rehearsal, cancellation and standby faults are real but fixable before June, and the scripts are openly declared untested. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Outage sums recalculated from rehearsal\_step\_timings.csv: 189/208/258 min for Tier 1, 371 min for all four, 186 for MilkTrack alone. All match.
- Weekend choice checked against the calendar, freeze codes and owners' limits: 21 June holds, Memorial Day fails as stated.
- Performance table recomputed from rehearsal2\_query\_compare.csv: 490.4, 442.7 and 351.7 h, warehouse estimate 262/221 h, 96 h and 60 h of the gain. All match.
- All 15 registered statements and their baselines checked: the five breaches at level 160 and the 1,229 of 3,697 settlement lines are right.
- Nightly load estimate (processor time divided by 2) recomputed at about 5.2 to 5.3 h. Agrees with 5 h 20.
- Edition traps checked against the code extract (cores by socket, NOEXPAND, online rebuild, Resource Governor, CLR trust, drivers, HistoryDb): all found by the plan.
- All 39 scripts read through and traced by hand. They were not run, as no SQL Server was available.
- tempdb size in script 03 compared with the T: volumes and the free-space test in script 10: the test fails on both new servers.
- Cancellation and early rollback path traced through scripts 13 and 33 and the original etl.usp\_CloseLoad: the dispatch plan is inserted twice.
- Rehearsal seeding added up from the runbook's own durations: the Amarillo copy cannot be ready by 08:00.
- Log backup retention in script 23 compared with DBS-07 6.2: 7 days against 35.
- Runbook formulas, dates and weekdays checked, and page images looked at: no formula or layout fault that matters.

Inspector 2:

- Recomputed query hours per database and run from the CSV: 670.6 / 582.8 / 427.4 / 453.0 h. The plan's 10%, 28%, 96 h, 60 h, 169.8 h, 163.4 h and 5 h 20 figures all reproduce.
- Checked all 15 registered statements against baseline. The five regressions at level 160 and the 1,229 of 3,697 settlement lines are right.
- Rebuilt the outage sum from the step timings: 189 + 18.9 + 50 = 258 min (4 h 18), all four databases 371 min (6 h 11), MilkTrack alone 3 h 06. All correct.
- Checked 21 June, the reserve date and the follow-up dates against the freezes, leave and on-call lists. The date choice is right and the 15-working-day deadline of 29 May is right.
- Checked Standard Edition limits (sockets, 128 GB, batch-mode DOP 2, NOEXPAND, online rebuild, Resource Governor, CHECKDB). Correct.
- Read all 39 scripts against the inventory, code extract, build record and DBS-07. There was no SQL Server to run them on. Faults found in scripts 10, 20/36, 23, 31 and 42.
- Compared tempdb sizes in script 03 with the T: volumes in the build record and the free-space test in script 10. The test fails on both new servers.
- Added up the rehearsal 3 and 4 steps from the runbook's own minutes. They do not fit the slots given.
- Looked at sample page images of the plan and runbook. The chart matches the figures and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCOPE AND DATE. Move MilkTrack, ProducerPay and LotTrace (with a copy of DBAdmin) on the night of Saturday 20 to Sunday 21 June 2026. These three must move together: LotTrace trigger trg\_SiloDraw\_ai writes to MilkTrack, and settlement and trace procedures read MilkTrack. Saturday-to-Sunday is the only time packaging is down (22:00-06:00). Nights free of freezes are 21 and 28 March, 18 April, 9 and 30 May, 20 June, then 18 July. All before June fall under the three-hour flush limit. SQL Server 2016 extended support ends 14 July 2026. Only 20-21 June is left. OUTAGE (minutes, rehearsal\_step\_timings.csv, R2). Common steps 20+15+15+20 = 70. Tail log 4+2+5 = 11. Recovery 3+2+4 = 9. CHECKDB PHYSICAL\_ONLY 22+8+39 = 69, in sequence because running side by side gained nothing. Validation 30, the slowest owner, because owners work in parallel. Sum 189; with 10% 207.9; with rollback 12+13+25 = 50, 257.9. Limit 270 from 1 June, 180 before. Four databases: 70+22+15+140+45 = 292, 321.2, 371.2. Taking a differential inside the outage adds 50 min and gives about 313, so it does not fit; full backups inside the outage take over 11 hours. START TIME. Nightly load averages 128 min (longest 141) and must finish by 05:30. Worst-case release is start + 258, so the latest safe start is about 23:00. At 22:00: planned release 01:09 to 01:28, worst case about 02:18, load finished about 04:26. Last decision to roll back is 270 - 50 = 220 min after stop, 01:40 for a 22:00 start. An earlier decision time is also acceptable. Another arrangement that still delivers the dispatch plan by 05:30, or is agreed with Andre Freeman in advance, is acceptable. FRIODW. Batch-mode steps of the nightly load (the etl.\* rows with last\_dop 8) use 43,000 CPU seconds in R0, 36,550 in R1 and 31,046 in R2. With two processors the elapsed time is at least CPU / 2. Adding the serial steps gives about 6.3 h, 5.4 h and 4.6 h, ending between about 06:05 and 07:50 against 05:30. This is a first-order estimate; any reasoned result that clearly misses 05:30 is right. Buffer pool use is 52.1+8.3+48.7 = 109 GB for the three, about 117 with system databases, against the 128 GB Standard cap; all four need about 201. Acceptable routes: Enterprise cores for the warehouse, Extended Security Updates for FRDSQL01 after 14 July, redesign and retest on Standard, or a written acceptance of risk to a later date. FRDSQL01 then cannot be retired 30 days after the move. A plan that moves FrioDW on a separate night on Enterprise cores is also acceptable. PERFORMANCE (weekly query hours = executions x average duration). R0/R1/R2/R3: MilkTrack 210.0/189.9/156.5/119.7; ProducerPay 20.4/18.6/13.8/14.3; LotTrace 260.0/234.2/137.0/180.1; FrioDW 180.2/140.2/120.1/138.8; all 670.6/582.8/427.4/453.0. First morning (R1, levels unchanged), three databases: 490.4 to 442.7, down 9.7%. Later: for statements whose R2 or R3 plan shows BatchModeOnRowStoreUsed, IsAdaptive or IsMemoryGrantFeedbackAdjusted, use the R1 time instead. MilkTrack at R3 becomes 169.8 (-19%), against 208.2 (-1%) at R2. LotTrace at R2 becomes 163.8 (-37%). ProducerPay stays at R1, 18.6. Total 352.1, down 28%. Leaving the discount out gives 44% for the same settings, which is the error being tested. Scalar UDF inlining and table variable deferred compilation are in Standard and may be counted. A worker who switches off the Enterprise features by database-scoped setting, or retests on Standard, as a proposed check is doing well. All figures assume the socket layout is fixed. TIER 1 STATEMENTS OVER 15% IN R2. MilkTrack: usp\_AssignSilo +286%, usp\_TankerQueue +171%, usp\_GetOpenTickets +124%, usp\_SiloLevels +62%; all about 6-10% faster than baseline in R3. LotTrace: usp\_TraceBack +61%; a Query Store hint, plan forcing or a query-level legacy estimation hint is acceptable. None exceeds the limit in R1. SETTLEMENT. SettlementTicket.WeighOutTime is datetime2(7); MilkTrack ScaleTicket.WeighOutTime is datetime, stored in 1/300 second ticks. Below level 130 a datetime such as .003 converts to .0030000, matching the stored values. From 130 it converts to .0033333, so only ticks ending in zero match, one in three (3,711 tickets: 1,229 matched and 2,482 unmatched at level 160, against 3,697 and 14). Remedy: compare t.WeighOutTime = CONVERT(datetime, st.WeighOutTime), or convert both sides to the same datetime2(3) form, in both usp\_BuildSettlement and usp\_ReconcileTickets. Storing the ticket number as the key is also acceptable. SPLIT. Objects crossing between the servers: rpt.usp\_IntakeVsForecast (MilkTrack), dbo.vw\_ProducerQuality13Mo and rpt.usp\_ProducerStatement (ProducerPay) read FrioDW; etl.usp\_LoadDimProducer, LoadDimLot, LoadFactIntake, LoadFactComponentTest, LoadFactLotMovement and LoadFactSettlement read the moved databases. Linked servers with synonyms or four-part names are suitable. New linked servers should use MSOLEDBSQL, because SQL Server 2022 does not include SQLNCLI11. FrioDW clients on frdsql-prod need a second alias pointing to FRDSQL01; the case label service uses the name FRDSQL01 directly and must be changed to the new server. DR. 171+204+322 = 697 GB; x 8 / 120 Mbit/s = about 12.9 hours before any restore. Restores from 2016 to 2022 for this purpose must use NORECOVERY, not STANDBY. Either continuing the log chain to FRDSQL12 or another method that has the copy ready within four hours is acceptable. PEOPLE. sysadmin holders are Frank Luna and Tamika Brooks. Mr. Luna is on approved leave 19-28 June. The plan must ask for his leave to be moved or a second qualified person to be arranged. The advance-payment run starts Tuesday 23 June, so a check with Producer Payroll on Monday 22 June is good practice but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Test edition differs from production. FRDSQLT1\_ERRORLOG.txt shows Developer Edition, which has every Enterprise feature; the license is Standard. The plan\_attributes column in rehearsal2\_query\_compare.csv marks plans that used batch mode on rowstore, adaptive joins and memory grant feedback. A professional discounts those gains rather than confirming 36 percent.
- FrioDW does not suit Standard Edition or the window. The feature check in the change request looks clean because it lists only stored features, not processor limits. The professional combines the DOP limit with CPU times in the CSV, the nightly job in the inventory, the 05:30 dispatch deadline in the email and the step timings, then defers FrioDW and asks for a decision.
- The settlement speed-up is a fault. Row counts in the CSV fall to a third at level 160; the cause is a datetime to datetime2 join in FRDSQL01\_modules\_extract.sql. Only someone who knows the level 130 conversion change can link the two.
- Enterprise-only behavior in daily use: indexed view matching without NOEXPAND, ONLINE index rebuilds and Resource Governor. None showed in rehearsal because the test edition supports them. The handheld lookups Ruth Munoz wants protected would suffer most.
- The virtual machine has 16 sockets of one core (VM build record and ERRORLOG). Standard Edition uses at most four sockets, so 12 licensed cores would sit idle.
- The move is one-way. DBS-07 clause 5.2 and Mr. Guzman's reversed log shipping assume a return path that does not exist once the database has been upgraded. The professional says so and requests an exception or builds a data copy-back. The old DR server is useless for the same reason.
- The date and start time. Freezes, the flush limit, the rollback allowance and the end of support leave one night before 14 July. The quiet hour suggested in the email is too late for the 05:30 dispatch plan. The DBA is on leave that night.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Sets the cutover for the night of Saturday 20 to Sunday 21 June 2026 and explains why. | Cutover is the night of 20-21 June 2026. Memorial Day weekend (23-25 May) is rejected because of the three-hour spring-flush limit (to 31 May) or the 23-26 May advance-payment freeze. Later dates, including the August shutdown, are rejected because Microsoft support for SQL Server 2016 ends on 14 July 2026. |
| c2 | 10 | Outage arithmetic follows DBS-07 4.1, and the start time still lets the dispatch plan be ready by 05:30. | For MilkTrack, ProducerPay and LotTrace moved by pre-loaded backups and logs: about 189 min of steps, 208 with 10% contingency, 258 with the 50-min rollback, inside the 270-min limit. Says four databases (about 371 min) do not fit. Starts between 22:00 and about 23:00 Saturday, and holds the 01:30 warehouse load (128 min) until release so that it still finishes before 05:30. |
| c3 | 10 | Keeps the FrioDW warehouse off the Standard Edition server for edition reasons and asks for a decision. | FrioDW stays on FRDSQL01 past this cutover. The reason includes that Standard Edition limits batch-mode (columnstore) queries to two processors, so the nightly load would grow from about 2 h to roughly 4.5-6.5 h and miss 05:30; the 128 GB buffer-pool cap (about 201 GB used by all four) may support it. Asks for a dated decision, such as Enterprise cores or Extended Security Updates, and notes that decisions D3, D4 or D5 change. |
| c4 | 9 | Replaces the 36 percent claim with figures the Standard Edition server can deliver. | States that the test server ran Developer Edition (ERRORLOG), so gains from batch mode on rowstore, adaptive joins and memory grant feedback will not appear on Standard. Gives about 10% less query time for the three moved databases on the first morning (490 to 443 h) and about 25-30% later (about 28%, 352 h). Equivalent whole-estate figures, about 7% and 21%, are also right. |
| c5 | 10 | Finds that producer settlement silently loses about two-thirds of its tickets at compatibility level 160, with cause and remedy. | Notes usp\_BuildSettlement falls from 3,697 to 1,229 rows (or usp\_ReconcileTickets rises from 14 to 2,482), so the 'faster' settlement is wrong. Traces it to joining datetime to datetime2 on WeighOutTime, which converts differently from level 130 upward. Keeps ProducerPay at 120 until the join is corrected with an explicit conversion, and proves pay matches line by line. |
| c6 | 6 | Cuts over at existing compatibility levels, then raises each database separately to the setting the evidence supports. | Cutover levels stay MilkTrack 110, ProducerPay 120, LotTrace 130, with Query Store on. Later: MilkTrack to 160 with legacy cardinality estimation on (without it four Tier 1 statements run 62% to 286% slower); LotTrace to 160 with a fix such as a hint for usp\_TraceBack (61% slower); ProducerPay only after the code fix. |
| c7 | 7 | Spots that the new server's processor layout would leave Standard Edition using only 4 of 16 cores. | Says FRDSQL11 is built as 16 sockets of 1 core, and Standard Edition uses at most 4 sockets (or 24 cores), so only 4 cores would work. Has it rebuilt as 4 or fewer sockets, such as 2 x 8, before installation and checks visible online schedulers. The DR server (8 x 1) has the same fault; mentioning it is expected for full points. |
| c8 | 8 | Finds that the lot-balance lookups depend on an indexed view that Standard Edition will not use without NOEXPAND. | Names dbo.vwLotBalance and both dbo.usp\_GetLotBalance (every handheld scan) and dbo.usp\_ReleaseLot. Explains that without WITH (NOEXPAND) Standard Edition reads the 413-million-row movement table instead. Scripts supply the changed procedures before cutover. Also listing rpt.usp\_HoldAging is a bonus, not required. |
| c9 | 5 | Deals with the two other Enterprise-only features in use: online index rebuilds and Resource Governor. | Says DBAdmin.dbo.usp\_IndexMaint fails on Standard because it rebuilds with ONLINE = ON, and changes it (reorganize, or offline rebuild in a quiet window). Says the Resource Governor limits that keep reports from slowing the scale house are lost, and offers a substitute such as lower MAXDOP, memory-grant hints or report timing. |
| c10 | 7 | States plainly that return to SQL Server 2016 without data loss ends once users write to the new server. | Says a 2022 database, backup or log cannot be restored to 2016, so Mr. Guzman's reversed log shipping cannot work and clause 5.2 (72 hours, 15 minutes' loss) cannot be met by normal means. Requests a written exception from Sharon Stone or sets up a tested way to copy new rows back. Puts the last go/no-go about 220 min after stop (01:40 for a 22:00 start). |
| c11 | 4 | Has a working SQL Server 2022 disaster recovery copy at Amarillo within four hours of release. | Says the old 2016 DR server cannot accept logs from 2022. Loads FRDSQL12 beforehand WITH NORECOVERY (by link or courier), because sending about 697 GB at 120 Mbit/s takes about 13 hours, beyond the four-hour rule in clause 6.1. |
| c12 | 5 | Repairs the links between databases that break when FrioDW and the other three are on different servers. | Covers the MilkTrack and ProducerPay objects that read FrioDW (rpt.usp\_IntakeVsForecast, dbo.vw\_ProducerQuality13Mo and rpt.usp\_ProducerStatement, whose reference is hidden in dynamic SQL and the HistoryDb setting), the six etl load procedures, and clients reaching FrioDW through the frdsql-prod name (dispatch board, reports, Power BI). If the plan moves all four, award none. |
| c13 | 4 | Scripts carry over the encryption keys and the scale-house code module correctly. | Restores certificate FRD\_TDE\_2021 on both new servers before ProducerPay; re-links the ProducerPay database master key to the new instance so bank numbers decrypt; and registers ScaleTicketParser through sys.sp\_add\_trusted\_assembly or signing, not by switching off 'clr strict security' or setting TRUSTWORTHY ON. |
| c14 | 7 | The runbook and scripts could be followed on the night by Mr. Luna's team without rewriting. | Scripts run in number order with real names: RESTORE ... MOVE for every file of the three databases to E: and L:, tail-log backup WITH NORECOVERY, recovery, PHYSICAL\_ONLY check, rollback. Runbook clock times add up, match the plan and name a person per step. It resolves Frank Luna's leave (19-28 June), since two sysadmin holders must attend and only he and Ms. Brooks qualify. |

Fatal mistakes:

- ProducerPay goes live at compatibility level 130 or higher with the settlement join uncorrected, so producers would be paid on about a third of their milk.
- The plan relies on restoring or log shipping a SQL Server 2022 database back to SQL Server 2016 as its way of undoing the move after users have been released.
- The cutover falls in a change freeze or outside the owners' limits without the plan recognising it and asking for approval.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
