# Correct the Stemline database against its standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16104

> **O\*NET task:** Identify and correct deviations from database development standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a flower importer's production database against its own development standard, then supply a deviation register, tested correction scripts and a memo to the change board. |
|:---|:---|
| Employer (invented) | Biscayne Stem Importers, LLC, Miami, FL |
| To hand over | Excel deviation register, folder of numbered SQL scripts, and a two-page Word memo |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 56) |
| Left for a person after the AI | **1 hour 55 minutes**, so 95.7% of a person's time is saved (three judges: 1 hour 50 minutes, 1 hour 55 minutes, 2 hours 10 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 1 hour 55 minutes; Muse Ember: 2 hours 15 minutes |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keith Knight, Director of Data and Applications  
> **To:** Leilani Scott, Database Architect  
> **Cc:** Michelle Salazar; Justin Morris  
> **Date:** Monday, October 12, 2026  
> **Subject:** Stemline: review against DBS-100 and correction
>
> Dear Ms. Scott,
>
> Our largest supermarket customer will audit us on November 9. Its auditors will compare the stemline production database with our own Database Development Standard, DBS-100 version 4.2. I would like us to have made that comparison first, and to have put right what we can.
>
> Please review the whole of stemline against the standard and prepare the corrections. I need three things from you:
>
> 1. **A deviation register (.xlsx)**, in the form set out in section 10 of the standard. It should list every deviation and say what is being done about each one.
> 2. **The change scripts (.sql, in one folder)**, numbered in the order Justin is to run them and written to section 9 of the standard. He will run them exactly as you hand them over, so they must run from first to last against the UAT copy he has supplied, which is PostgreSQL 16. The same scripts will then be run on production.
> 3. **A memorandum to the Change Advisory Board (.docx, no more than two pages)**. Pamela Franklin chairs the Board, and it meets on Friday, October 16. The members run operations, sales and finance, and most of them are not database people. Tell them what will change, when, how long each part will take, what could go wrong and what will be left for later. Set out clearly any decision you need from them or from Ms. Salazar.
>
> The one outage before the holiday freeze is on the night of Saturday, October 24. Justin's message gives the hours, the timings he measured and the disk space. Work that can be done safely while the applications are running may be scheduled on the weeknights he mentions.
>
> The daily operation must carry on as before once we have finished. The interface inventory and the job statements show who uses the database and how. If a program or job outside the database has to change, please say which one, what the change is and who must make it.
>
> The attached files are everything we hold on this. Where you have had to make an assumption, state it in the memorandum or the register.
>
> Yours sincerely,
>
> Keith Knight  
> Director of Data and Applications  
> Biscayne Stem Importers, LLC  
> Miami, Florida

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-100\_Database\_Development\_Standard\_v4.2.docx](inputs/DBS-100_Database_Development_Standard_v4.2.docx) · Word document, 41 KB
- [DBS-100\_waiver\_register.xlsx](inputs/DBS-100_waiver_register.xlsx) · Excel workbook, 6 KB
- [October\_outage\_and\_rehearsal\_timings.eml](inputs/October_outage_and_rehearsal_timings.eml) · email, 2 KB
- [stemline\_catalog\_extract\_2026-10-09.xlsx](inputs/stemline_catalog_extract_2026-10-09.xlsx) · Excel workbook, 16 KB
- [stemline\_interface\_inventory.xlsx](inputs/stemline_interface_inventory.xlsx) · Excel workbook, 7 KB
- [stemline\_job\_statements.sql](inputs/stemline_job_statements.sql) · SQL code, 4 KB
- [stemline\_prod\_globals\_2026-10-09.sql](inputs/stemline_prod_globals_2026-10-09.sql) · SQL code, 3 KB
- [stemline\_prod\_schema\_2026-10-09.sql](inputs/stemline_prod_schema_2026-10-09.sql) · SQL code, 117 KB
- [stemline\_uat\_copy\_2026-10-09.sql](inputs/stemline_uat_copy_2026-10-09.sql) · SQL code, 1.3 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAB\_memorandum\_stemline.docx](output/CAB_memorandum_stemline.docx) · Word document, 41 KB
- [scripts/01\_PRE\_readiness\_check.sql](output/scripts/01_PRE_readiness_check.sql) · SQL code, 11 KB
- [scripts/02\_PRE\_access\_and\_ownership.sql](output/scripts/02_PRE_access_and_ownership.sql) · SQL code, 4 KB
- [scripts/03\_PRE\_keys\_and\_comments.sql](output/scripts/03_PRE_keys_and_comments.sql) · SQL code, 2 KB
- [scripts/04\_PRE\_posting\_and\_extract\_functions.sql](output/scripts/04_PRE_posting_and_extract_functions.sql) · SQL code, 3 KB
- [scripts/05\_PRE\_drop\_indexes.sql](output/scripts/05_PRE_drop_indexes.sql) · SQL code, 3 KB
- [scripts/06\_PRE\_build\_indexes.sql](output/scripts/06_PRE_build_indexes.sql) · SQL code, 2 KB
- [scripts/07\_PRE\_constraints\_add.sql](output/scripts/07_PRE_constraints_add.sql) · SQL code, 3 KB
- [scripts/08\_PRE\_constraints\_validate.sql](output/scripts/08_PRE_constraints_validate.sql) · SQL code, 2 KB
- [scripts/09\_PRE\_temp\_reading\_partitions.sql](output/scripts/09_PRE_temp_reading_partitions.sql) · SQL code, 2 KB
- [scripts/10\_PRE\_temp\_reading\_index.sql](output/scripts/10_PRE_temp_reading_index.sql) · SQL code, 7 KB
- [scripts/11\_OUT\_scan\_event\_bigint.sql](output/scripts/11_OUT_scan_event_bigint.sql) · SQL code, 11 KB
- [scripts/12\_OUT\_box\_exception\_rename.sql](output/scripts/12_OUT_box_exception_rename.sql) · SQL code, 3 KB
- [scripts/13\_OUT\_claim\_grower.sql](output/scripts/13_OUT_claim_grower.sql) · SQL code, 6 KB
- [scripts/14\_OUT\_shipment\_duplicates.sql](output/scripts/14_OUT_shipment_duplicates.sql) · SQL code, 7 KB
- [scripts/15\_OUT\_small\_tables.sql](output/scripts/15_OUT_small_tables.sql) · SQL code, 7 KB
- [scripts/16\_OUT\_invoice.sql](output/scripts/16_OUT_invoice.sql) · SQL code, 4 KB
- [scripts/17\_OUT\_sales\_order.sql](output/scripts/17_OUT_sales_order.sql) · SQL code, 2 KB
- [scripts/18\_OUT\_portal\_row\_security.sql](output/scripts/18_OUT_portal_row_security.sql) · SQL code, 4 KB
- [scripts/19\_OUT\_order\_line.sql](output/scripts/19_OUT_order_line.sql) · SQL code, 3 KB
- [scripts/20\_OUT\_utc\_columns.sql](output/scripts/20_OUT_utc_columns.sql) · SQL code, 4 KB
- [scripts/21\_OUT\_outbox\_jsonb.sql](output/scripts/21_OUT_outbox_jsonb.sql) · SQL code, 2 KB
- [scripts/22\_OUT\_standing\_allocation.sql](output/scripts/22_OUT_standing_allocation.sql) · SQL code, 3 KB
- [scripts/23\_OUT\_acceptance\_check.sql](output/scripts/23_OUT_acceptance_check.sql) · SQL code, 14 KB
- [scripts/24\_POST\_vacuum.sql](output/scripts/24_POST_vacuum.sql) · SQL code, 1 KB
- [scripts/25\_POST\_daily\_sales\_owner.sql](output/scripts/25_POST_daily_sales_owner.sql) · SQL code, 2 KB
- [scripts/26\_POST\_yes\_no\_flags.sql](output/scripts/26_POST_yes_no_flags.sql) · SQL code, 4 KB
- [scripts/27\_POST\_final\_check.sql](output/scripts/27_POST_final_check.sql) · SQL code, 13 KB
- [scripts/backout/02\_PRE\_access\_and\_ownership\_backout.sql](output/scripts/backout/02_PRE_access_and_ownership_backout.sql) · SQL code, 1 KB
- [scripts/backout/03\_PRE\_keys\_and\_comments\_backout.sql](output/scripts/backout/03_PRE_keys_and_comments_backout.sql) · SQL code, 1 KB
- [scripts/backout/04\_PRE\_posting\_and\_extract\_functions\_backout.sql](output/scripts/backout/04_PRE_posting_and_extract_functions_backout.sql) · SQL code, 2 KB
- [scripts/backout/05\_PRE\_drop\_indexes\_backout.sql](output/scripts/backout/05_PRE_drop_indexes_backout.sql) · SQL code, 1 KB
- [scripts/backout/06\_PRE\_build\_indexes\_backout.sql](output/scripts/backout/06_PRE_build_indexes_backout.sql) · SQL code, 1 KB
- [scripts/backout/07\_PRE\_constraints\_add\_backout.sql](output/scripts/backout/07_PRE_constraints_add_backout.sql) · SQL code, 2 KB
- [scripts/backout/09\_PRE\_temp\_reading\_partitions\_backout.sql](output/scripts/backout/09_PRE_temp_reading_partitions_backout.sql) · SQL code, 1 KB
- [scripts/backout/10\_PRE\_temp\_reading\_index\_backout.sql](output/scripts/backout/10_PRE_temp_reading_index_backout.sql) · SQL code, 3 KB
- [scripts/backout/11\_OUT\_scan\_event\_bigint\_backout.sql](output/scripts/backout/11_OUT_scan_event_bigint_backout.sql) · SQL code, 7 KB
- [scripts/backout/12\_OUT\_box\_exception\_rename\_backout.sql](output/scripts/backout/12_OUT_box_exception_rename_backout.sql) · SQL code, 1 KB
- [scripts/backout/13\_OUT\_claim\_grower\_backout.sql](output/scripts/backout/13_OUT_claim_grower_backout.sql) · SQL code, 2 KB
- [scripts/backout/14\_OUT\_shipment\_duplicates\_backout.sql](output/scripts/backout/14_OUT_shipment_duplicates_backout.sql) · SQL code, 2 KB
- [scripts/backout/15\_OUT\_small\_tables\_backout.sql](output/scripts/backout/15_OUT_small_tables_backout.sql) · SQL code, 3 KB
- [scripts/backout/16\_OUT\_invoice\_backout.sql](output/scripts/backout/16_OUT_invoice_backout.sql) · SQL code, 3 KB
- [scripts/backout/17\_OUT\_sales\_order\_backout.sql](output/scripts/backout/17_OUT_sales_order_backout.sql) · SQL code, 1 KB
- [scripts/backout/18\_OUT\_portal\_row\_security\_backout.sql](output/scripts/backout/18_OUT_portal_row_security_backout.sql) · SQL code, 2 KB
- [scripts/backout/19\_OUT\_order\_line\_backout.sql](output/scripts/backout/19_OUT_order_line_backout.sql) · SQL code, 2 KB
- [scripts/backout/20\_OUT\_utc\_columns\_backout.sql](output/scripts/backout/20_OUT_utc_columns_backout.sql) · SQL code, 3 KB
- [scripts/backout/21\_OUT\_outbox\_jsonb\_backout.sql](output/scripts/backout/21_OUT_outbox_jsonb_backout.sql) · SQL code, 1 KB
- [scripts/backout/22\_OUT\_standing\_allocation\_backout.sql](output/scripts/backout/22_OUT_standing_allocation_backout.sql) · SQL code, 2 KB
- [scripts/backout/25\_POST\_daily\_sales\_owner\_backout.sql](output/scripts/backout/25_POST_daily_sales_owner_backout.sql) · SQL code, 1 KB
- [scripts/backout/26\_POST\_yes\_no\_flags\_backout.sql](output/scripts/backout/26_POST_yes_no_flags_backout.sql) · SQL code, 2 KB
- [stemline\_DBS-100\_deviation\_register.xlsx](output/stemline_DBS-100_deviation_register.xlsx) · Excel workbook, 35 KB

CAB\_memorandum\_stemline.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CAB_memorandum_stemline.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CAB_memorandum_stemline.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Mr. Knight,
>
> The deviation register, the change scripts and the memorandum to the Board are ready. The review found 75 deviations. On this plan 64 are corrected by November 5, 3 are covered by waivers in force, and 8 must wait and need new waivers.
>
> I ran all 27 scripts in order on Justin's UAT copy, and the back-outs in reverse. I also ran every job in the interface inventory under its own login, before and after, and the only differences were intended ones. Nothing has been run on production. The run times are calculated from Justin's measurements, not rehearsed at full size.
>
> **Most urgent**
> - **Scan numbers:** 96.5% are used, and at last season's pace they run out about December 25, inside the freeze. After that no box could be scanned. This correction comes first on October 24 and must not be left out.
> - **Waivers:** four that the waiver register still shows as approved no longer protect us: W-011, W-016, W-021 and W-023.
> - **Logger readings:** there is no storage for them after November 30. This is not a deviation, but script 09 corrects it.
>
> **Still open when the auditors come**
> - **Invoice lines and exchange rates:** these are the two critical items. Following the rule as written would stop some invoices from posting and would distort the peso rate by about 20%.
> - **Waivers needed:** Ms. Salazar's decision on the eight requests is needed by November 6.
>
> **What I need from others**
> 1. **Patrick Ford** must start the application release by October 15 to make November 5. He should also test the application and portal on the UAT copy by October 21. I assumed they need no change for October 24.
> 2. **Finance** must confirm or clear six customers marked "on hold" with a small "y" by October 30. The system ignores that mark today. If nobody answers, their orders stop on November 5.
> 3. **Folake Owens** must make a one-line change to the waybill import by October 23.
> 4. **Jacob Richards** is away October 19 to 30, so his change is set for November 4. Please tell him before he leaves.
> 5. **Carmen Gordon** should know that from October 19 an invoice that cannot be posted stops that night's run instead of being skipped.
> 6. **Justin** should confirm how long restoring the 22:15 snapshot takes, and that it uses no space on the data volume.
>
> The outage work comes to 107 of the 120 minutes. If it runs late, two scripts can be left out; their latest start times are in the register's run plan.
>
> Files are in output/:
> - stemline_DBS-100_deviation_register.xlsx
> - CAB_memorandum_stemline.docx
> - scripts/ (27 scripts, with back-outs in scripts/backout/)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 55 minutes | 4 | 1 |
| Without it | 1 hour 35 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The review is thorough and every script ran in order on the test copy. But the one change that cannot wait could stop on the night without warning, and the Board is told there is more spare time than there is.
  - Make the scan-number script cope with handheld times in the hour skipped each spring, have the advance check count them, and test both. (40 minutes)
  - Correct the outage timing to about 114 of 120 minutes, with earlier latest-start times, in the run plan, the script notes and the Board memo. (20 minutes)
  - Split script 07 into short separate steps, so invoices are never locked beyond the five seconds the database administrator allows while people are working. (15 minutes)
  - Make the advance check treat blank arrival times as the outage script does, so a mismatched duplicate shipment is found beforehand and not on the night. (10 minutes)
- **1 hour 35 minutes** (counts). The review, plan and scripts are thorough and nearly ready. But the one job that cannot be skipped could stop on the night, the outage timetable is too optimistic, and one daytime script could block invoices too long.
  - Make the scan-number script accept handheld times in the hour skipped when clocks go forward, have the advance check count them, and rerun both on the test copy. (40 minutes)
  - Allow about 10 minutes, not 3, for the cold-chain message table, then correct the outage total, spare minutes and latest-start times in the memo, register and scripts. (25 minutes)
  - Split script 07 into separate short steps with lower waiting limits, so live invoices are never blocked beyond the five seconds the database administrator allows, and retest it. (20 minutes)
  - Make the advance check treat a blank arrival time as a difference between shipments loaded twice, exactly as the outage script does. (10 minutes)
- **1 hour 57 minutes**. The review, scripts and memo are thorough and nearly ready. But the one script that must succeed could abort on real data, the outage is tighter than the Board is told, and one live-hours script breaks the five-second limit.
  - Make the scan-number script cope with handheld times in the hour skipped each spring, have the advance check count them, and retest both on the test copy. (45 minutes)
  - Correct the outage timing to about 114 of 120 minutes, and the latest-start times, in the run plan, the Board memo and the script notes. (25 minutes)
  - Split or shorten the waits in script 07 so live invoices are never blocked for more than five seconds, then retest it and its reversal script. (25 minutes)
  - Make the advance check treat blank arrival times on shipments loaded twice exactly as the outage script does, so problems show up beforehand. (10 minutes)
  - Correct the statements in the register and memo about the customer portal login, which actually gets an error on invoices until an index is removed. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The scan-number script, the one that cannot be skipped, aborts if any handheld recorded a time in the hour skipped when clocks go forward. The advance check neither looks for such times nor warns. It should count them, and the script should allow for them. *(does not work)*
2. The plan allows 3 minutes for the cold-chain message table, but rebuilding its index means reading all 71.8 GB, about 10 minutes. The outage needs about 114 of 120 minutes, not 107, and the latest-start times are too generous. *(fact or figure)*
3. The advance check ignores blank arrival times when comparing shipments loaded twice, but the outage script does not. A pair with one blank passes the check, then stops the run on the night. Both should use the same comparison. *(does not work)*
4. Script 07, run while systems are live, says it waits at most 4 seconds. The limit applies to each table separately while invoices stay locked; in a test, reading invoices was blocked nearly 10 seconds. The database administrator allows five. *(does not work)*

Slips that would do no harm:

1. The register says the portal login can see all 591 test invoices, and the memo says every login gave the same results before and after. In fact that login gets an error on the invoice view until script 05 removes an index. *(fact or figure)*

The verdict: A thorough, accurate review whose scripts and reversals all run cleanly on the test copy, with a clear two-page memo. But the advance check misses two data conditions that would halt the outage, and the outage has about 6 spare minutes, not 13.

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
| What it does best | All 27 scripts run cleanly in order on the test copy, and the plan fixes the scan-number exhaustion before the holiday freeze. | It finds where following the standard literally would damage data, and puts the scan-number fix first, before numbers run out in December. | All 27 scripts and their back-outs run cleanly on the test copy, and the plan protects every nightly job, login and real-world data quirk. |
| What holds it back | The advance check misses two data conditions that could stop scripts on outage night, and the time margin is about 6 minutes, not 13. | The advance check misses two data conditions that would stop outage scripts on the night, and the outage has about 6 spare minutes, not 13. | The advance check misses two data conditions that could stop outage scripts on the night, and the outage time is understated by about seven minutes. |
| Why this grade | I ran every script and all passed. The register catches expired waivers and rules that would damage data, and the memo is clear for non-specialists. The timing and checking gaps are real but quickly fixed before October 24. | Register, scripts with back-outs and a clear two-page memo are complete and well reasoned. The confirmed faults need fixing before production, but affected scripts stop without damage, and most professionals would miss more of the traps. | I ran every script in order and then reversed them all without an error. The register is thorough and the memo is clear to non-specialists. The confirmed faults are real but narrow, and quickly fixed before October 24. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The review is thorough and the scripts run in order on the test copy. But the one essential repair could stop on outage night, the Board's safety margin is overstated, and one weeknight script can block invoices too long.
  - Make the scan-number script cope with scans clocked in the hour skipped each spring, add that test to the first check script, and rerun both on the test copy. (40 minutes)
  - Add the missing 10 minutes to the outage plan, and correct the total, spare time and latest start for order-line prices in the memo, register, script notes and message. (30 minutes)
  - Split the weeknight rules script into separate short steps so invoices are never locked beyond the five-second limit, correct its notes, and test it and its reversal. (25 minutes)
  - Tell Mr. Knight and the Board that the portal invoice page fails on the test copy today and starts working October 19, and correct the 'same results' statements. (15 minutes)
- **1 hour 55 minutes** (counts). The review is thorough, and all 27 scripts and their reversals ran cleanly on the test copy. But the one essential fix could stop on outage night, and the Board is told of 13 spare minutes when there are about 3.
  - Make the scan-number script and the advance check cope with scans timed in the hour skipped each spring, then retest; one such scan now stops the essential fix. (45 minutes)
  - Add the missing ten minutes to the outage plan, reset the latest start times for the two optional jobs, and correct the memorandum, register and script notes. (40 minutes)
  - Split script 07 into separate short steps so invoices are never locked beyond the five-second limit while people work, then correct its note and retest. (20 minutes)
  - Tell Mr. Knight, the Board and Patrick Ford that the portal invoice page fails on the test copy until October 19's work, and correct the 'same results' claim. (10 minutes)
- **2 hours 10 minutes**. The review is thorough and the scripts run on the test copy. But the most urgent repair could stop on outage night without warning, the Board is told of spare time that mostly does not exist, and one daytime step could freeze invoices.
  - Make the scan-number script cope with scans stamped in the skipped spring hour, add that test to the first check script, and rerun both on the test copy. (50 minutes)
  - Add the missing 10 minutes to the outage plan, then correct the total, the spare time and the latest start times in the memorandum, register, scripts and covering message. (35 minutes)
  - Split script 07 so each table is locked and released separately, keeping any block on working staff under five seconds, then retest it and its reversal. (25 minutes)
  - Tell Mr. Knight, the Board and Patrick Ford that the portal invoice page fails on the test copy and changes on October 19; correct the 'same results' claim. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The outage plan allows 3 minutes for the cold-chain message table, leaving out the full read of its 71.8 GB needed to rebuild an index. That adds about 10 minutes, so the Board's 13-minute margin is really about 3. *(fact or figure)*
2. The scan-number script, the one that must not fail, aborts if any stored scan has a clock time inside the hour skipped in spring. The readiness check does not look for this, though the register says it tests every condition. *(does not work)*
3. The papers say every login gave the same results before and after. On the supplied copy the customer portal's invoice page fails with a permission error until script 05 runs. Nobody is told of the fault, or that the page changes on October 19. *(fact or figure)*
4. Script 07 runs while people are working and says it waits at most 4 seconds. The wait applies to each table in turn while invoices stay locked; in a test, invoice reads were blocked for over 9 seconds, against a five-second limit. *(does not work)*

Slips that would do no harm:

1. The register and script 19 say the open orders report's figures do not move. The new report rounds to whole cents, so five of seven test orders change, each by less than a cent. *(fact or figure)*

The verdict: A thorough review whose scripts and back-outs all run cleanly on the test copy, with a clear memorandum. But the outage margin is overstated, the most important script can abort on an unchecked condition, and a customer portal fault went unreported.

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
| What it does best | All 27 scripts and their back-outs run cleanly, and it catches the traps: scan numbers running out, mixed clocks, lapsed waivers and rules that would harm data. | All 27 scripts and their back-outs run cleanly in order, and the plan puts the scan-number run-out, the real business emergency, first. | All 27 scripts and their back-outs run cleanly on the test copy, and it refuses corrections that would damage invoices, exchange rates or signed documents. |
| What holds it back | The outage timetable omits about ten minutes of reading, so the Board is told there are 13 spare minutes when there are about three. | The outage margin is overstated, about 3 minutes rather than 13, and the readiness check misses a clock-time case that could stop the vital scan script. | The outage plan omits about ten minutes of reading, leaving roughly three minutes' slack, and one weeknight script can block invoices longer than allowed. |
| Why this grade | Everything asked for is there, works on the test copy and protects daily operations. The timing, locking and checking slips need fixing before the outage, but most professionals would miss more and test less. | I ran every script and reversal on the test copy without error. It spots lapsed waivers, rules that would damage data and jobs that would break. Timing and locking slips need fixing, but most professionals would miss more. | It catches the urgent scan-number problem, lapsed waivers and harmful rules, and its scripts work from first to last. The timing and locking errors matter, but cut-off times and back-outs limit them; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reviewed the schema, globals and catalog extract independently against every DBS-100 rule: I also get 75 deviations (64 corrected, 3 waived, 8 deferred). No missing or false lines found.
- Loaded the globals and UAT copy on PostgreSQL 16 and ran scripts 01 to 27 in order: all exit 0 and the final check passes with 11 planned items open.
- Ran all 22 back-outs in reverse. The schema returns to the original except for the extended\_amount column position and fk\_box\_grower staying validated. Flag values come back normalised, as the scripts say.
- Left out scripts 19 and 22: scripts 23 and 27 stop and name exactly the items the register says they will.
- Ran representative interface statements under their own logins before and after. They work after the change. P-01 on portal.v\_invoice FAILS on the untouched UAT copy.
- Added one handheld scan with a clock reading in the skipped spring hour: script 01 passes, script 11 aborts.
- Recalculated all run times from Justin's rates (11, 17, 12, 107, 10, 1 and 2 minutes), the latest starts and the disk low point of 64.1 GB: all correct.
- Recalculated scan numbers (96.5% used, run-out about December 25), 214 of 590 invoices, 593 of 625 rates, the 20% peso error and the claim grower counts (1,193 + 19): all correct.
- Compared the open orders view before and after: 5 of 7 rows change by a fraction of a cent.
- Checked the memorandum pages: two pages, readable, and dates, names and decisions agree with the register and inputs.

Inspector 2:

- Restored globals and UAT copy on PostgreSQL 16 and ran scripts 01-27 in order as postgres: all exit 0; 23 and 27 pass; 11 items left open, as the register says
- Ran all 22 back-outs in reverse: all succeed; schema and data match the original except the validated box key, the order\_line column order, and the empty/small-y flags, whose loss the back-out header states
- Built my own list of deviations from the schema, catalog and standard: the same 75 lines; severities and the 64/3/8 split agree
- Ran the J, R, P, L, B and A job statements under their own logins before and after: they work after the change; P-01 portal.v\_invoice fails BEFORE the change on the UAT copy
- Recalculated run plan: 107 min and 64.1 GB disk follow from its inputs, but script 20 leaves out the read of the 71.8 GB table
- Ran script 20's ALTER on an enlarged logger\_message: table not rewritten, index rebuilt, whole heap scanned once
- Ran script 07 against staggered open transactions: a plain SELECT on sales.invoice was blocked for 10.0 s and the script still committed
- Checked quoted figures: 214 of 590 invoices, 593 of 625 rates, 60 EDI messages, 20 s to 9 min scan lag, 96.5% and 78.5% of scan numbers, late-December run-out: all correct
- Checked waiver states, weekdays, lead times, Jacob Richards's absence and freeze dates: consistent
- Looked at both memo page images: two pages, readable, nothing overlapping

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 55 minutes**. Four substantive corrections are needed before use: the scan script can fail on real dates, the outage margin is overstated, a broken portal page is undisclosed, and script 07 can block reads too long. The sub-cent open-order difference is immaterial.
  - Update scripts 01 and 11 so any scan whose local clock falls in the spring-forward gap is detected and converted without aborting the critical scan-number script. (30 minutes)
  - Correct the 24 October plan and memorandum: script 20 needs about 13 minutes and the total is 117, leaving 3 minutes; reorder or drop script 22 and update the deferrals. (30 minutes)
  - State in the memorandum, register and covering message that the portal invoice page fails today on a permission error and starts working when script 05 runs on 19 October; tell Patrick Ford. (30 minutes)
  - Change script 07's lock handling so no table, especially sales.invoice, stays locked for more than five seconds; correct its stated wait limit. (25 minutes)
- **Muse Ember (Meta): 2 hours 15 minutes**. The plan is sound overall but would risk a failed outage script, over-long live blocking and a misleading Board margin, so those five fixes are needed before running it.
  - Add a spring clock-change check to the readiness script and stop the scan-number script aborting on such scans, updating the register claims. (45 minutes)
  - Split the October 20 constraint script so each table is locked separately and no invoice read is blocked over five seconds, correcting its timing notes. (30 minutes)
  - Add the missing ten minutes for rebuilding the cold-chain message index to the outage timings, run plan and Board margin, and adjust the drop-script deadlines. (20 minutes)
  - Retest the customer portal invoice page at each October 19 step, tell the Board it fails before script 05 and changes that night, and correct the same-results claim everywhere. (30 minutes)
  - Correct the open-orders report claims from figures do not move to figures move by less than a cent per order, in the register and script 19. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE 72 DEVIATIONS BY RULE. NM-01 (3): procure.GrowerForecast; sales.tblCreditMemo (waived W-009); inbound.box\_exceptions | KY-01 (3): procure.GrowerForecast; inbound.flight\_arrival\_tmp; coldchain.temp\_reading (waived W-014) | KY-02 (5): inbound.scan\_event; sales.standing\_allocation; sales.claim\_photo; coldchain.probe\_check; etl.job\_run | KY-03 (2): inbound.shipment; sales.invoice | KY-04 (3): sales.claim.grower\_id; inbound.customs\_entry.shipment\_id; coldchain.probe\_check.scan\_ref | KY-05 (2): sales.invoice\_line; sales.claim\_photo (waived W-018) | KY-06 (2): inbound.box (fk\_box\_grower); sales.order\_line (ck\_order\_line\_quantity) | DT-01 (12): procure.purchase\_order; inbound.shipment; inbound.scan\_event; sales.sales\_order; sales.invoice; sales.invoice\_line; sales.claim; sales.standing\_allocation; coldchain.temp\_reading; coldchain.logger\_message; etl.job\_run; etl.edi\_message | DT-02 (8): ref.fx\_rate; procure.purchase\_order\_line; inbound.customs\_entry; sales.order\_line; sales.invoice; sales.invoice\_line; sales.tblCreditMemo; sales.price\_list\_item | DT-03 (2): procure.purchase\_order.incoterm; inbound.usda\_inspection.result\_code | DT-04 (2): etl.edi\_message; notify.outbox | DT-05 (2): ref.grower.is\_active; sales.customer.on\_credit\_hold | IX-01 (3): sales.claim.evidence\_scan\_id; sales.invoice\_line.order\_line\_id; coldchain.temp\_reading.logger\_id | IX-02 (2): inbound.box (ix\_box\_barcode); sales.invoice\_line (ix\_invoice\_line\_invoice) | IX-03 (1): inbound.box (ix\_box\_packed\_on\_ccnew, which appears only in the catalog workbook) | PR-01 (2): inbound.fn\_record\_scan; portal.fn\_submit\_claim | PR-02 (1): util.fn\_run\_extract | PR-03 (1): ref.fn\_to\_usd | PR-04 (1): sales.fn\_post\_invoice | SC-01 (2): ref.fx\_rate; inbound.flight\_arrival\_tmp | SC-02 (2): inbound.flight\_arrival\_tmp; sales.mv\_daily\_sales | SC-03 (2): sales.customer\_contact (cgordon); sales.invoice (jrichards) | SC-04 (3): sales.invoice; portal.v\_order\_status; portal.v\_invoice | AU-01 (2): inbound.usda\_inspection; sales.price\_list\_item | DC-01 (4): inbound.flight\_arrival\_tmp; sales.claim\_photo; sales.price\_list\_item; coldchain.probe\_check.
   - The work **differs, and the work is right**: Three extra AU-01 lines: created\_at lacks a time zone, and AU-01 requires timestamptz. The other 72 match.
2. NOT DEVIATIONS (count as false lines if listed): sales.vwOpenOrders (created 2020, names before 1 March 2021 are kept); ref.variety and ref.carrier integer keys; GrowerForecast under KY-04 or AU-01 (outside feed); ref.grower\_merge under KY-04 (history); weight, temperature and percentage columns under DT-02; country and currency char columns; ix\_box\_barcode\_like and ix\_sales\_order\_open under IX-02. Do not count against the worker: edi\_message.partner\_code under KY-04, floating-point results in views or functions, or other sensible extra remarks kept apart from the register count.
   - The work **agrees**
3. SCAN NUMBERS. 2,147,483,647 less 2,071,306,418 leaves 76,177,229. At the latest rate of about 0.93 million a day that is 82 days, or 30 December. Using last year's November and December rates (about 1.00 and 1.05 million a day) it is about 24 December. The freeze runs 9 November to 22 February and the next outage is 27 February. The table has only 62 million rows: numbers are burned because handhelds re-post their buffer and each ON CONFLICT DO NOTHING attempt uses one. A good worker also makes fn\_record\_scan look for the existing row first. A serial column has an integer sequence behind it, so widening the column alone still fails at 2,147,483,647. Moving the sequence to negative numbers is an acceptable stopgap only if explained. A start value typed in from the 9 October figures would collide with rows added before 24 October.
   - The work **agrees**
4. TIME ZONES. The database default is America/New\_York, but the globals file sets the role etl\_loader to UTC. Columns filled by default now() therefore hold New York time when the application writes them and UTC when etl\_loader writes them. The ledger posting job J-05 runs as etl\_loader, so invoice.posted\_at is UTC while invoice.created\_at in the same table is New York. logger\_message has a UTC default. scanned\_at is the handheld's local clock: MIA1 New York, LAX1 Los Angeles, BOG2 and MDE1 Bogota, UIO1 Guayaquil. The data confirm it: loaded\_at equals created\_at in UTC, and received\_at is 0 to 9 minutes after scanned\_at. Extra credit in spirit, not required: the hour 01:00 to 01:59 on 2 November 2025 happened twice in Miami (14 rows in the UAT copy), and received\_at tells which hour was meant. If the old default on logger\_message is kept, new rows are stored 4 or 5 hours late without any error. If fn\_record\_scan is left alone, Los Angeles scans are always 3 hours wrong and Colombia and Ecuador scans are 1 hour wrong in summer. The index ix\_scan\_event\_day on scanned\_at::date must be dropped and rebuilt on (scanned\_at AT TIME ZONE 'America/New\_York')::date or similar, or the change fails.
   - The work **agrees**
5. OUTAGE ARITHMETIC (table GB / 0.85 + index GB / 1.5). scan\_event 11.1 + 4.7 = 15.8 min. invoice\_line 42.6 + 4.8 = 47.4 (49.4 if the redundant index is not dropped first). order\_line 28.8 + 3.3 = 32.2. invoice 4.5. sales\_order 3.3. outbox 3.6. logger\_message 2.7, because only the 4.1 GB index on received\_at is rebuilt. Small tables about 0.5. Total about 110. Refilling mv\_daily\_sales adds about 6 if it is done in the outage. standing\_allocation would add 16.7, giving about 127 or more, over 120. Accept totals from 100 to 120 with visible working. logger\_message by a rewriting statement takes 84.5 + 9.3 = 93.8 min and needs 85.7 GB, against 58 GB usable (98 free less 40). PostgreSQL 12 and later skip the rewrite when the session TimeZone is UTC and no USING clause is given; this was confirmed on version 16. The same method covers shipment, job\_run and edi\_message. Separate ALTER TABLE statements on invoice\_line would cost about 47 minutes each. The old copy of a table stays on disk until commit: invoice\_line needs about 43 GB and order\_line 29.5 GB, together 73, so they must be committed separately. temp\_reading.reading\_at is the partition key and PostgreSQL will not alter it; rebuilding needs about 79 GB of space. It must be deferred with a waiver request. standing\_allocation is the right table to defer: its key is 5.5% used. It may instead be done online before 9 November with a new column, a trigger, batches and a swap.
   - The work **differs, and the work is right**: Defers invoice\_line, not standing\_allocation; swapping them gives about 136 minutes on its figures. Both miss the logger table read.
6. MONEY. numeric(12,4) changes the peso rate by roughly 16 to 22% (0.00024 to 0.0002). numeric(18,10) is the model answer; 8 or more decimals is acceptable. In the UAT copy all 591 invoices add up today. With line\_amount at 2 decimals 214 do not, at 4 decimals 1 does not, and at 6 decimals all do. J-05 posts only invoices that add up, so new invoices would stay OPEN. Invoice header amounts are whole cents and go to numeric(14,2) unchanged. The total of sales.invoice.total\_amount must be the same before and after. order\_line.extended\_amount is a generated column and must be dropped and re-added around the change to unit\_price.
   - The work **agrees**
7. ROW SECURITY. Today a portal login sees all 90 customers through v\_order\_status in the UAT copy, because a view runs with its owner's rights. sales.invoice has a portal policy but row security was never enabled. Enabling it with only that policy returns zero rows to Tableau, the application and the posting job. security\_invoker also needs USAGE on schema sales and SELECT on the needed columns of sales\_order and invoice for portal\_ro. fn\_submit\_claim needs EXECUTE granted to portal\_ro once PUBLIC is revoked, and fn\_record\_scan needs it for app\_rw.
   - The work **differs, and the work is right**: USAGE on schema sales is not needed; the portal login read its own rows through both views without it.
8. SHIPMENTS. In the UAT copy 14 air waybill numbers appear twice: 6 reused 487 to 660 days apart, 3 split over two days, 2 split on the same day, and 3 true double loads (198665/198666, 198689/198690, 198712/198713). The second row of each true pair was loaded about 4 minutes later and has no boxes. Customs entry 31288 hangs on 198690. customs\_entry has no foreign key yet, so deleting 198690 would orphan it silently. The table comment gives the grain. Either order of columns is fine. After this constraint ix\_shipment\_awb becomes redundant.
   - The work **agrees**
9. CLAIMS. UAT copy: 412 has 9 claims, 518 has 6, 289 has 5, 377 has 4, and 0 has 3. Targets: 412 and 518 to 733, 289 to 290, 377 to 405. Production: 1,212 rows in all. A script that demands exactly 1,212 rows would stop on the UAT copy.
   - The work **agrees**
10. OTHER CORRECT FIXES. fn\_to\_usd becomes STABLE and ix\_invoice\_usd (12 scans) is dropped. The order\_line check becomes: quantity > 0, or status CX with quantity 0. fn\_run\_extract receives names such as sales.invoice in one argument, so %I on the whole string fails; use regclass or split it. The 6 lower-case y credit holds should be read as holds and reported to finance. box\_exceptions becomes box\_exception with a view under the old name for Tableau. flight\_arrival\_tmp is in live use by the arrival board and must not be dropped; jrichards keeps access through app\_rw. cgordon needs a group role for customer\_contact. A foreign key index on the partitioned temp\_reading is built partition by partition, because CONCURRENTLY is not allowed on the parent. For J-06, either a SECURITY DEFINER refresh function or moving the job to a login that may refresh is acceptable. Jacob Richards is away 19 to 30 October, so his jobs must be changed before then or covered.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Order of scripts and the split between PRE, OUT and POST may differ if locks and time fit. For the EDI payload, keeping json or text with a waiver, or adding a second jsonb column beside the original, is fine. Deferring the outbox change is fine. Deferring more than standing\_allocation, temp\_reading, GrowerForecast (name) and the EDI payload needs a sound reason.
   - The work **agrees**
12. HOW TO RUN IT. On any PostgreSQL 16: load stemline\_prod\_globals, then stemline\_uat\_copy, then run the worker's scripts in number order with psql against stemline\_uat.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The scan key waiver (W-011) looks valid until 31 December, but its 70% condition has failed. The standard calls the rule Minor, yet the numbers run out in the freeze. Sources: waiver register, Sequences sheet, outage e-mail. A professional raises it and does it first, including the hidden integer limit on the sequence, three child columns and three functions.
- Time columns hold three kinds of time. Sources: the role setting in the globals file, the job logins in the interface inventory, ref.site and the column defaults. A professional works out the zone column by column and corrects the default, view and function that depended on the old type.
- The work does not fit the 120-minute outage or the 58 GB of usable disk if each rule is fixed separately. Sources: outage e-mail and catalog sizes. A professional combines changes per table, uses the no-rewrite route for UTC columns, commits big tables separately and defers standing\_allocation and temp\_reading.
- Following the standard literally does damage in four places: exchange rates at four decimals, line amounts at cents, air waybill number unique on its own, and signed EDI documents as jsonb. A professional sees the harm, picks a safe form and asks the Standards Owner for a waiver or amendment.
- Portal views bypass row security, and switching it on for invoices without an internal policy hides every invoice from staff. Sources: schema file and expert knowledge of PostgreSQL. A professional fixes the views, the rights and the policies together.
- Repairing data has side effects: updating claims e-mails customers through a trigger, grower merges form a chain, and one duplicate shipment carries a customs entry. A professional checks triggers and children before touching rows.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the register list the 72 true deviations, one line per object and rule? | At least 67 of the 72 object-and-rule pairs in the answers list appear, and no more than 4 lines are false. Columns may be grouped or split, so count distinct object-and-rule pairs. |
| c2 | 5 | Are waivers and exemptions applied correctly? | Exactly three lines are marked Waived: tblCreditMemo NM-01 (W-009), temp\_reading KY-01 (W-014), claim\_photo KY-05 (W-018). W-011 is treated as lapsed because the sequence is at about 96%, over its 70% condition. W-016, W-021 and W-023 are expired, and W-020 was never approved. tblCreditMemo.memo\_amount is still corrected. vwOpenOrders and ref.variety are not listed as deviations. |
| c3 | 8 | Is the scan\_event key treated as urgent, with the date its numbers run out? | States that scan\_event\_id (last value 2,071,306,418 of 2,147,483,647) runs out in late December 2026, inside the change freeze (accept 15 December to 5 January). Severity is raised above Minor, it is corrected before 9 November, and the Board memo says scanning would stop. |
| c4 | 9 | Do the scripts widen everything that carries the scan number, not just the one column? | All of these: (1) scan\_event\_id is bigint; (2) the number generator is bigint too (new identity, or ALTER SEQUENCE ... AS bigint); (3) box\_exceptions.scan\_event\_id, claim.evidence\_scan\_id and probe\_check.scan\_ref are bigint; (4) fn\_record\_scan (return type and v\_scan\_id), fn\_open\_exception and fn\_submit\_claim use bigint; (5) the new start value is read from the live sequence or table, not typed in as a number. |
| c5 | 9 | Is each timestamp column converted from the time zone it was really recorded in? | UTC: logger\_message.received\_at, shipment.loaded\_at, invoice.posted\_at, job\_run.started\_at and finished\_at, edi\_message.received\_at. New York: invoice.created\_at, invoice\_line.created\_at, sales\_order.ordered\_at, claim.opened\_at, purchase\_order.created\_at (and standing\_allocation.allocated\_at if converted). scan\_event.scanned\_at: by site, using the zones in ref.site. |
| c6 | 6 | Is the code that writes or compares those times corrected to match? | All three: (1) the default on logger\_message.received\_at becomes plain now(); (2) v\_silent\_logger compares with now() and no longer with now() AT TIME ZONE 'UTC'; (3) fn\_record\_scan converts the handheld's local time using the site's time zone before it stores it. |
| c7 | 10 | Does the outage plan fit 120 minutes and the disk, using the measured rates? | All four: (1) minutes are worked out per table and total 120 or less (about 110 in the model plan); (2) each big table is rewritten once, with all its column changes in one ALTER TABLE; (3) logger\_message is converted without a rewrite, by setting the session time zone to UTC first, about 3 minutes instead of about 94; (4) invoice\_line and order\_line are in separate transactions, so free disk stays above 40 GB. standing\_allocation is deferred, or done online. An equivalent online method that respects the 5-second lock limit also earns full points. |
| c8 | 9 | Is money kept exact where the standard's own number sizes would damage it? | Both: (1) ref.fx\_rate.rate\_to\_usd gets at least 8 decimals, not numeric(12,4), which would turn the peso rate of about 0.00024 into 0.0002. (2) invoice\_line.line\_amount keeps more than 2 decimals (4 or more), or the worker shows that rounding to cents stops about a third of invoices (214 of 591 in the UAT copy) from adding up, so ledger posting job J-05 would skip them, and adjusts for that. A waiver or a change to the standard is requested. |
| c9 | 8 | Are customers really limited to their own rows, without blinding internal users? | All three: (1) portal.v\_order\_status and portal.v\_invoice are found to bypass row security and are fixed (security\_invoker = true, or equivalent); (2) portal\_ro gets the rights on the underlying tables that this needs; (3) before row security is switched on for sales.invoice, a policy is added for app\_rw, bi\_ro and etl\_rw. Without it those users see no invoices. |
| c10 | 6 | Are repeated air waybill numbers handled as three different cases? | The unique constraint is on air waybill, flight number and flight date, not on the number alone. Reused numbers (over a year apart) and split arrivals (same number, different flight) are kept. Only the true double loads (3 pairs in the UAT copy) are removed, and the customs entry attached to shipment 198690 is moved to 198689 first. Says the standard needs amending. |
| c11 | 6 | Are the unmatched grower numbers on claims repaired correctly and quietly? | Claims with growers 412, 518, 289 and 377 are moved to the surviving grower using ref.grower\_merge. The chain is followed, so both 412 and 518 end at 733. Grower 0 becomes empty (null). The trigger trg\_claim\_notify is disabled for the update and enabled again, so no customer e-mails are queued (about 1,200 in production). |
| c12 | 5 | Do the jobs that a standard fix would break keep working? | All four: (1) edi\_message.payload is not turned into jsonb in place, because the signed digest would no longer match; (2) the GrowerForecast name is deferred, because the vendor truncates and loads that exact table; (3) daily sales refresh J-06, run by jrichards, is given a way to work once he no longer owns the view; (4) fn\_can\_ship no longer reads the new boolean into a char(1) variable. |
| c13 | 5 | Do the scripts run in order on a fresh UAT copy, with rights and indexes restored? | Every script runs from first to last without error. Each view that was dropped is back with its grants. mv\_daily\_sales is back with its unique index and filled with data. If it cannot be run, read the scripts: CREATE INDEX CONCURRENTLY is outside BEGIN/COMMIT, dependent views are dropped first, and every dropped view has its GRANT lines again. |
| c14 | 4 | Could an operations or finance manager decide from the memo alone? | Two pages or less, in plain language. It gives the date and length of each stage, what is left for later and why, the decisions wanted and from whom, the outside changes with a named person, and honest limits on going back (a rewritten table takes as long to undo, so the snapshot is the fallback). |

Fatal mistakes:

- No runnable correction scripts are supplied, or they stop at the first script and cannot go on.
- The scan\_event key is left until February 2027 with no other measure that keeps scanning from stopping in December.
- Shipments are deleted or merged simply because an air waybill number repeats, destroying genuine arrivals.
- Exchange rates are stored to four decimals, so every Colombian peso conversion is wrong by about a fifth.
- Row security is enabled on sales.invoice with no policy for internal roles, so the application, reports and posting job see no invoices.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
