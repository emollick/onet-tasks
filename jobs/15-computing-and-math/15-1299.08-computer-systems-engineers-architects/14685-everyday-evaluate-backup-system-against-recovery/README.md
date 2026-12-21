# Evaluate backup system against recovery requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14685

> **O\*NET task:** Evaluate existing systems to determine effectiveness, and suggest changes to meet organizational requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assess a property manager's backup system against newly approved recovery requirements, recommend changes with a ready-to-load job plan, and advise whether to buy more storage. |
|:---|:---|
| Employer (invented) | Barrow & Crane Residential Management Corp., New York, NY |
| To hand over | Evaluation report (Word) and supporting workbook (Excel) |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **45 minutes**, so 98.1% of a person's time is saved (three judges: 30 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Vikram Diaz, Senior Systems Engineer  
> **From:** Denise Hunt, Director of Information Technology  
> **Date:** July 6, 2026  
> **Subject:** Evaluation of the backup and recovery system
>
> On June 9 the Operations Committee approved new Business Recovery Requirements (BRR-2026, attached). Our backup jobs were built in 2022 and have never been measured against them. Please evaluate the system as it stands, using June 2026 as the test month, and recommend the changes needed to meet the requirements.
>
> The Committee meets on July 21. Robert Maldonado has asked for three things:
>
> 1. Whether the present system meets each requirement, and which applications are exposed where it does not.
> 2. What we should change, in what order, and what result to expect. Please rely on equipment and licenses we already own wherever that will do the job. If anything cannot be met that way, say so.
> 3. Whether to approve the attached storage quotation, KP-26-20417, which expires on July 31.
>
> Please prepare:
>
> - **An evaluation report (Word, .docx)** of no more than eight pages, addressed to the Committee. Most members are not technical, so the conclusions should be clear from the first page.
> - **A supporting workbook (Excel, .xlsx)** containing the assessment of every server against the requirements, the proposed job settings and schedule, and the projected use of both repositories through June 2028. Nadia Alexander will set up the jobs from this workbook beginning July 27, so it must be complete enough for her to work from directly.
>
> Paul Henderson and Nadia have assembled the attached records: the server inventory, the job configuration, the June session history, daily repository capacity for May and June, the restore test log, and a description of the environment.
>
> Please send both documents to me at dhunt@barrowcranemgmt.com by Friday, July 17.
>
> Denise Hunt  
> Director of Information Technology  
> Barrow & Crane Residential Management Corp.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRR-2026\_business\_recovery\_requirements.docx](inputs/BRR-2026_business_recovery_requirements.docx) · Word document, 39 KB
- [backup\_configuration\_2026-07-01.xlsx](inputs/backup_configuration_2026-07-01.xlsx) · Excel workbook, 9 KB
- [backup\_environment\_sheet.pdf](inputs/backup_environment_sheet.pdf) · PDF, 6 KB
- [backup\_sessions\_2026-06.csv](inputs/backup_sessions_2026-06.csv) · CSV table, 42 KB
- [quote\_KP-26-20417\_storage\_expansion.pdf](inputs/quote_KP-26-20417_storage_expansion.pdf) · PDF, 3 KB
- [repository\_capacity\_daily.csv](inputs/repository_capacity_daily.csv) · CSV table, 6 KB
- [restore\_test\_log.xlsx](inputs/restore_test_log.xlsx) · Excel workbook, 7 KB
- [server\_inventory\_2026-06-30.xlsx](inputs/server_inventory_2026-06-30.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Backup\_Evaluation\_Report\_2026-07-17.docx](output/Backup_Evaluation_Report_2026-07-17.docx) · Word document, 104 KB
- [Backup\_Evaluation\_Workbook\_2026-07-17.xlsx](output/Backup_Evaluation_Workbook_2026-07-17.xlsx) · Excel workbook, 119 KB

Backup\_Evaluation\_Report\_2026-07-17.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Backup_Evaluation_Report_2026-07-17.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Backup_Evaluation_Report_2026-07-17.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Hunt,
>
> The evaluation report (six pages) and the supporting workbook are ready for the July 21 meeting.
>
> **The three answers**
> 1. **The present system does not meet the requirements.** In June it fell short of all ten, each in at least one place.
>    - Board portal and Energy benchmarking have no backup at all.
>    - Document management has no copy at Long Island City and would take about 16 hours to restore, against a limit of 8.
>    - Accounting and payments can lose a day of work, against a limit of 1 hour.
>    - No backup is locked against deletion, which the insurance policy renewing October 1 requires.
> 2. **We can meet the requirements by the end of September with what we own.** It takes about 14 days of staff time. Recovery times are planning figures until tested. If Document management fails its test in the week of August 3, its 8-hour limit will need a purchase.
> 3. **Let quotation KP-26-20417 (\$24,317.23) expire.** Changing the settings brings 38th Street from 98% full to about 34% at no cost. If we need more disk later, it will probably be at Long Island City. That site reaches 77% by June 2028, or 80.4%, just over the limit, if growth compounds.
>
> **What I need from you or others**
> - **May Paul do step 1 by July 24, before Nadia starts?** It cuts the old accounting and test history to 14 days and puts the two unprotected servers into backup. I estimate the Shared files weekly backup will start failing for lack of space about July 26. Deleted history cannot be recovered; Ms. Jimenez confirmed on June 11 that it is not needed.
> - **Will Ms. Jimenez agree to drop the Long Island City copy of the old accounting and test servers?** Her June confirmation covered only the extra history. The plan needs that space for Document management.
> - **Will Mr. Maldonado hold the sealed main password for the Long Island City backup server?** I suggested him in the report without asking him.
>
> **Assumptions to know about**
> - I had no July records. The setup steps tell Nadia what to check on the console first.
> - I counted payments as overdue for a restore test because its database is on the accounting server, which was last tested in November.
> - Storage growth repeats last year's amount. Run times and staff days are estimates.
>
> Nadia should begin with the "Setup steps" sheet.
>
> Files are in output/:
> - Backup_Evaluation_Report_2026-07-17.docx
> - Backup_Evaluation_Workbook_2026-07-17.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 3 |
| Without it | 30 minutes | 1 | 6 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three Committee questions clearly, and the technician can set up the jobs from the workbook. The slips, such as a slightly optimistic data-loss promise, stay within the required limits and change no decision or setting.
- **30 minutes** (counts). The findings, plan and advice on the quotation are sound and detailed enough to act on. But the Committee is promised two results for its money systems that the written recovery method does not deliver together.
  - Correct the promise on accounting and payments: the two-hour switchover can lose about an hour of entries, unless a step restoring the 15-minute saves is added to report and workbook. (30 minutes)
- **35 minutes**. The findings, purchase advice and setup instructions are sound and complete enough to use. But the Committee would be approving a promise about its most important systems that the written recovery steps do not deliver.
  - Correct the promise that accounting and payments lose at most 15 minutes: either add the step that reloads the 15-minute saves after switching to standby, or state about an hour. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report promises accounting and payments will lose at most 15 minutes of entries and be running again in about 2 hours. The 2-hour method uses a standby copy refreshed hourly, so about an hour could be lost. No step adds the 15-minute log backups. *(reasoning or advice)*

Slips that would do no harm:

1. Step 4 says one missed run will not break the limit for Tier 1 or Tier 2. For hourly Tier 1 backups, one miss leaves a 2-hour gap against a 1-hour limit, until the standby copies start a week later. *(reasoning or advice)*
2. The workbook's worst case for Long Island City storage omits 0.5 TB, so 83% should be about 86%. It says only that this 'still fits', not that it would break the 80% limit for up to three weeks. *(fact or figure)*
3. Recovery times are said to be proven by tests ending August 28. Board portal and Energy benchmarking, two of the five applications that fail this requirement, are first tested in the week of August 31. *(fact or figure)*
4. The workbook gives two settled levels for 38th Street storage after the changes: 38.6% on the changeover sheet and about 34% in the projection and report. Its note explains only part of the gap. Both are well under the 80% limit. *(fact or figure)*
5. The list of restore tests about to lapse names three, on July 21 and 22. It leaves out the document management application server, whose test lapses first, on July 20. *(missing)*
6. The report says the Shared files backup overran on 'all four Mondays' in June. June 2026 had five Mondays, and storage readings show the June 1 run was also a full backup, just outside the session records. *(fact or figure)*

The verdict: A thorough, clear evaluation that judges every requirement correctly, rightly advises declining the quotation, and gives workable setup instructions. Its main fault is promising 15-minute data loss and 2-hour recovery together for accounting, when the fast method can lose about an hour.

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
| What it does best | It answers all three Committee questions on page one and gives the engineer exact settings, schedule, checks and fallback for every step. | It answers all three Committee questions on page one and backs them with a step-by-step setup workbook that includes checks and fallbacks. | It gives the Committee clear first-page answers and gives Nadia job settings, schedules, checks and fallback steps she can work from directly. |
| What holds it back | It promises both 15-minute loss and two-hour recovery for accounting, but the standby copy used can be an hour old. | It promises accounting at most 15 minutes of loss and a two-hour recovery, but the standby method could lose about an hour. | It promises 15-minute data loss and two-hour recovery together, but the fast recovery route uses hourly copies and could lose about an hour. |
| Why this grade | It finds the hidden failures, shows settings changes can replace a \$24,317 purchase, and says what is unproven. The accounting promise is overstated, but an hour's loss still roughly meets the company's limit. | The findings, plan and advice to decline the purchase are sound and usable. The overstated accounting promise needs correcting, but the one-hour limit is still roughly met. Few professionals would deliver this much checked, practical detail. | It answers all three questions, rightly declines the purchase, and provides a detailed, workable setup plan. The overstated accounting promise needs correcting, but the hourly copies still roughly match the one-hour limit. Most professionals would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The findings, plan and advice against buying storage are sound and detailed enough to act on. But the Committee would be promised 15-minute loss and two-hour recovery together, which the planned recovery method does not deliver.
  - Correct the accounting and payments promise in both files: switching to the standby copy takes about two hours but can lose about an hour of entries, not 15 minutes. (30 minutes)
- **45 minutes** (counts). The findings, purchase advice and setup instructions are sound and thorough. But the Committee is promised at most 15 minutes of lost money records, while the recovery procedure as written could lose about an hour.
  - Make the promised 15-minute loss of accounting and payment entries match the hourly standby copies: add, time and test a step applying the 15-minute saves, or state one hour. (45 minutes)
- **45 minutes**. The findings, purchase advice and setup instructions are sound and usable. But the Committee is promised 15-minute loss and two-hour recovery together for its most important systems, and the written recovery steps do not deliver both.
  - Correct the 15-minute loss promise for accounting and payments: either say switching to the standby can lose an hour, or add and time a step applying the 15-minute saves. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report promises at most 15 minutes of lost accounting and payment entries, and recovery in about 2 hours. The planned switch to a standby copy refreshed hourly can lose about an hour. No recovery step, test or time allowance applies the 15-minute saves. *(reasoning or advice)*

Slips that would do no harm:

1. Step 4 says one missed run will not break the limit for Tier 1 or Tier 2. For hourly Tier 1 backups with a 1-hour limit, one miss leaves a 2-hour gap until the standby copies start in step 5. *(reasoning or advice)*
2. The report says the Shared files backup overran on "all four Mondays" in June. June 2026 had five Mondays; the records show overruns on four of them and do not cover the run ending June 1. *(wording)*
3. The server assessment says the accounting database server would take about 5.6 hours to bring back. The workbook's own restore speed gives 5.7 hours. The conclusion that it misses the 4-hour limit is unchanged. *(fact or figure)*

The verdict: The assessment is accurate, the setup plan is detailed and the advice to decline the quotation is sound. The main fault is promising at most 15 minutes of lost accounting entries when the planned recovery method can lose about an hour.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It turns the June records into a clear verdict on every requirement and an ordered, checkable setup plan using equipment already owned. | It turns a careful server-by-server assessment into an ordered, checked setup plan that uses owned equipment and gives a clear reason to decline the quotation. | It answers all three Committee questions on page one and backs them with job settings, steps, checks and fallbacks the engineer can follow directly. |
| What holds it back | It promises 15-minute data loss together with two-hour recovery for accounting, but the hourly standby switch can lose about an hour. | It promises 15-minute data loss together with two-hour recovery for accounting, but switching to the hourly standby copy can lose about an hour. | It promises at most 15 minutes of lost accounting entries alongside two-hour recovery, but the standby switch described could lose about an hour. |
| Why this grade | It answers all three Committee questions on page one, with sound evidence and a workbook the technician can follow. The overstated 15-minute promise needs correcting, but the hourly standby still roughly meets the one-hour limit. | It answers all three Committee questions on page one and gives the technician settings, schedule and fallback steps. The overstated 15-minute promise needs correcting, but the planned hourly copies still broadly fit the one-hour limit. | The findings, plan and advice to decline the purchase are sound and usable. The overstated 15-minute promise needs correcting, but the plan is still designed around the one-hour limit. Few professionals would deliver setup instructions this complete. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted all 330 June sessions by job: usable-point rates (DMS 90%, others 96.7% or 100%), gaps of 24/48/96 hours and the five working-hours overruns all agree with the work
- Compared the 'June sessions' sheet with the source CSV cell by cell: no differences
- Re-judged BR-1 to BR-10 by server and application: 15/24, 5/16, 4/21, 20/24, 21/21, 3/24, 1/11, 8/14, 1/2 and 2/24 all agree
- Checked the restore-speed fit (5.58 GB/min plus 2 min) and the restore times of 6.8, 6.2 and 16.3 hours: correct
- Checked the capacity model against the configuration export (38th Street 34% to 41%, Long Island City 62% to 77%, 80.4% if compounding, 113% if nothing changes): the arithmetic holds
- Checked the estimates that Shared files fulls fail about July 26 and storage is full in September against the Sunday free-space trend and the 25% margin in the space script: supported
- Checked quotation arithmetic, tax, RAID 6 capacity and the 53% and 61% figures with the shelf: correct
- Checked standby host memory, CPU and disk, circuit rates, license count and staff days by week: correct
- Checked restore test due dates and intervals through July 2027: correct
- Traced the Tier 1 recovery method through 'Server to job', 'Job settings', 'Setup steps', 'Restore tests' and 'Recovery sequence': no step applies the 15-minute log backups after failover
- Checked Tier 1 job intervals against the BR-1 definition of recovery point: the report's missed-run claim fails for Tier 1 at step 4
- Looked at report pages 1 to 5 and a rendering of most workbook sheets: readable, within the eight-page limit, nothing significant cut off

Inspector 2:

- Recomputed June success rates, longest gaps and working-hours overruns from the session CSV: all match (DMS 90%, 96-hour gap, 5 overruns)
- Compared the workbook's June sessions sheet with the CSV: 330 rows, no differences
- Recalculated the whole workbook in LibreOffice: no formula result differs from the saved values
- Rechecked tiers, recovery limits, retention, test due dates and 5-business-day coverage dates against BRR-2026, the inventory and the test log: correct
- Re-derived restore times from the nine whole-server tests (5.58 GB/min): application totals correct, one server remark mis-rounded
- Rebuilt the capacity model for both sites, including growth and the compounding case: 34%/41% and 62%/77% (80.4% compounding) hold
- Checked the late-July failure estimate for Shared files: space needed is about 3.21 TB, and the free-space trend falls below that about July 26, as stated
- Checked standby host memory, CPU and disk, circuit hours, licence count and quotation arithmetic: correct
- Traced the recovery method for the accounting database through job settings, setup steps, tests and recovery sequence: does not deliver the stated 15-minute loss
- Checked calendar dates and staff-day totals: dates valid, 13.75 days, no week from July 27 over two days
- Viewed report pages 1, 3, 4 and 5 and two workbook pages: readable, chart matches the figures

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recovery point (BR-1): 9 of 24 servers met their objective in June. All 4 Tier 1 servers (1 h) and all 7 Tier 2 servers (4 h) fail because jobs run only nightly or, for BCBRD01, not at all. Longest gaps between usable points: DMS 96 h (18 to 22 June, three failed fulls), PROD-SQL 48 h (24 June failure), PROD-APP 48 h (10 June failure, so Tier 3 servers BCHR01, BCCMP01 and BCRPT01 also fail). BCNRG01 has no backup. Passing: BCFS01, BCRDS01/02, BCPRT01, BCVC01, BCMON01 and the three Tier 4 servers.
   - The work **agrees**
2. Coverage (BR-10) and offsite copy (BR-3): BCBRD01 (board portal, in service 14 April 2026) and BCNRG01 (energy benchmarking, 6 May 2026) are in the inventory but in no job. DMS (BCDMS01, BCDMSFS01) is backed up but has no COPY job, so document management has no copy at Long Island City. No copy is immutable (BR-5), which is also an insurance condition from 1 October 2026.
   - The work **agrees**
3. Recovery time (BR-2): tests show about 335 GB/h for a full restore. BCSQL01 at 1,640 GB needs about 4.9 h plus 45 min of checks, about 5.6 h, against 4 h; the November 2025 test already took 5 h 21 min. Both Tier 1 applications depend on it, so both fail. Document management at 5,140 GB needs about 15 h against 8 h. Board portal cannot be restored. Other backed-up applications fit, for example shared files at about 10.5 h against 24 h.
   - The work **agrees**
4. Retention (BR-4), hours (BR-6) and reliability (BR-7): PROD-SQL, PROD-APP, INFRA and DMS keep 14 points against 35 or 30 days; FILE at 30 complies; LEGACY-TEST keeps 60 against 14 needed. FILE's Sunday active full ended after 06:00 on all four Mondays (07:05 to 07:33), and the DMS full of 22 June ended at 11:45 on Tuesday 23 June. DMS reliability was 27 of 30, 90%, below 95%; FILE and INFRA 100%, the other three 96.7%.
   - The work **agrees**
5. Restore tests (BR-8): overdue or missing at 30 June for BCSQL01 (last 18 November 2025), BCWO01/BCWOSQL01 (16 September 2025), BCDMSFS01, BCBRD01, BCNRG01, BCRPT01, BCVC01 and BCMON01 (never in the log). BCPRT01 and BCFS01 are in date but fall due on 22 July and 19 August 2026.
   - The work **agrees**
6. Capacity (BR-9) and quotation: REPO-NYC01 was 93.6% full on 30 June (52.79 of 56.4 TB) and peaked near 99% in June. LEGACY-TEST, the least important data, holds 21.86 TB, 41% of the space used, and repeated active fulls inflate DMS (14.37 TB) and FILE (13.76 TB). Cutting LEGACY-TEST to 14 days and moving DMS, FILE and LEGACY-TEST to synthetic fulls with fast clone brings the repository to about 17 TB (about 31%) with full required retention, and about 21 TB (about 37%) by June 2028. Do not approve KP-26-20417 (\$24,317.23); it would fix capacity only.
   - The work **agrees**
7. Workable changes with owned equipment: SQL log backups every 15 minutes on BCSQL01 and at least hourly replication of the four Tier 1 servers to BCESX-LIC01 (2.01 TB against 5.6 TB free, 208 GB RAM against 256 GB); Tier 2 incrementals every 4 hours or less, with domain controllers split from INFRA; Instant Recovery for document management, since 5.14 TB more does not fit on LIC-DS01; automatic retry; selection by tag or folder; immutability of 14 days or more on REPO-LIC01. BCWOSQL01 is in SIMPLE recovery, so it needs 4-hourly images or a change to FULL before log backups. 24 licences are needed against 30 owned.
   - The work **agrees**
8. REPO-LIC01: adding DMS, BCBRD01 and BCNRG01 at 14 days and dropping the unneeded LEGACY-TEST copy gives about 11.5 TB (about 57%) now and about 14 TB (about 71%) by June 2028. Keeping the LEGACY-TEST copy would take it to about 84%, over the 80% limit. The first DMS copy, about 4.6 TB, takes roughly 25 hours at 450 Mbps, so it fits in a weekend. Legacy space should be released before retention is raised on the other jobs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
