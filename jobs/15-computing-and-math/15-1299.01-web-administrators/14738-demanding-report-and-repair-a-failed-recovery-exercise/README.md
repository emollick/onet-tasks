# Report and repair a failed recovery exercise

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14738

> **O\*NET task:** Test backup or recovery plans regularly and resolve any problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge a truck-parts website's disaster recovery exercise from its logs and data, write the formal report, and correct the recovery runbook and scripts. |
|:---|:---|
| Employer (invented) | Brasada Truck Centers, San Antonio, TX |
| To hand over | Word report, Excel evidence workbook, revised Word runbook and corrected shell scripts |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **1 hour 43 minutes**, so 95% of a person's time is saved (three judges: 1 hour 40 minutes, 1 hour 43 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-118264**  
> **Queue:** Digital Commerce / Web Administration  
> **Opened:** Tuesday, September 15, 2026, 8:05 AM Central  
> **Requested by:** Maria Russell, Director, Digital Commerce Platforms (maria.russell@brasadatruck.com)  
> **Copied:** Homer Rice, Internal Audit; Leilani Graham, Infrastructure Operations  
> **Due:** Friday, September 18, 2026, 5:00 PM Central  
> **Subject:** PartsCounter recovery exercise EX-2026-03, formal report and follow-up
>
> The third-quarter recovery exercise for PartsCounter was held on Saturday, September 12. Mr. Little ran it and has left a preliminary scorecard. The plan requires a formal result, prepared by someone who did not run the exercise. Please prepare it and resolve any problems the exercise brought to light.
>
> The following are required:
>
> 1. **Exercise report** (Word, no more than six pages). Give the formal result for each of the objectives R1 to R6 with the evidence for it, and state whether the plan can be relied upon today. Mr. Rice and I will both sign it, and Ms. Armstrong will read the first page.
> 2. **Evidence workbook** (Excel). It should support every figure in the report. Where another department has to act on particular orders or transactions, include the list that department will work from.
> 3. **Runbook RB-WEB-014, revision 8** (Word), complete and ready for use. The repeat exercise is set for Saturday, October 10, and will be run by a colleague who has not done it before.
> 4. **Any script you change**, as a complete file that can be installed in place of the present one.
>
> Where a problem cannot be resolved in the runbook or the scripts, state in the report what must be done, by whom and by when. No capital funds are available before January 2027. Equipment already in place at either site may be used.
>
> Please work from the attached files. You do not have access to the servers for this work, so say plainly what has been checked on paper only.
>
> Attached:
>
> - DR_Plan_BC-WEB-014_v3.2.docx
> - Runbook_RB-WEB-014_rev7.docx
> - exercise_scorecard_EX-2026-03.xlsx
> - exercise_session_2026-09-12.log
> - order_comparison_EX-2026-03.xlsx
> - gateway_transactions_2026-09-12_to_14.csv
> - backup_catalog_2026-09-12.csv
> - webops_backup_satdb02.log
> - webops_backup.sh
> - partsdb_restore.sh
> - bucket_lifecycle.json
> - brasadatruck.com.zone
>
> Maria Russell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DR\_Plan\_BC-WEB-014\_v3.2.docx](inputs/DR_Plan_BC-WEB-014_v3.2.docx) · Word document, 40 KB
- [Runbook\_RB-WEB-014\_rev7.docx](inputs/Runbook_RB-WEB-014_rev7.docx) · Word document, 39 KB
- [backup\_catalog\_2026-09-12.csv](inputs/backup_catalog_2026-09-12.csv) · CSV table, 95 KB
- [brasadatruck.com.zone](inputs/brasadatruck.com.zone) · ZONE file, 2 KB
- [bucket\_lifecycle.json](inputs/bucket_lifecycle.json) · JSON data, 1 KB
- [exercise\_scorecard\_EX-2026-03.xlsx](inputs/exercise_scorecard_EX-2026-03.xlsx) · Excel workbook, 12 KB
- [exercise\_session\_2026-09-12.log](inputs/exercise_session_2026-09-12.log) · log, 18 KB
- [gateway\_transactions\_2026-09-12\_to\_14.csv](inputs/gateway_transactions_2026-09-12_to_14.csv) · CSV table, 109 KB
- [order\_comparison\_EX-2026-03.xlsx](inputs/order_comparison_EX-2026-03.xlsx) · Excel workbook, 497 KB
- [partsdb\_restore.sh](inputs/partsdb_restore.sh) · shell script, 2 KB
- [webops\_backup.sh](inputs/webops_backup.sh) · shell script, 3 KB
- [webops\_backup\_satdb02.log](inputs/webops_backup_satdb02.log) · log, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bucket\_lifecycle.json](output/bucket_lifecycle.json) · JSON data, 1 KB
- [EX-2026-03\_evidence\_workbook.xlsx](output/EX-2026-03_evidence_workbook.xlsx) · Excel workbook, 122 KB
- [EX-2026-03\_formal\_report.docx](output/EX-2026-03_formal_report.docx) · Word document, 43 KB
- [partsdb\_restore.sh](output/partsdb_restore.sh) · shell script, 10 KB
- [Runbook\_RB-WEB-014\_rev8.docx](output/Runbook_RB-WEB-014_rev8.docx) · Word document, 55 KB
- [webops\_backup.sh](output/webops_backup.sh) · shell script, 7 KB

EX-2026-03\_formal\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EX-2026-03_formal_report.docx, page 1" width="300"></a>

Runbook\_RB-WEB-014\_rev8.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Runbook_RB-WEB-014_rev8.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Russell,
>
> The exercise report, evidence workbook, runbook revision 8 and corrected scripts for WO-118264 are ready. **None of the six objectives was met, and the plan cannot be relied upon today.** The preliminary scorecard showed six passes.
>
> **Please act on these before you read the rest**
> - **Customers' cards were really charged.** The exercise took 70 live charges totalling \$24,786.81. Customer Care has already refunded 7 of them.
> - **60 refunds are still owed, \$16,887.11.** Ms. Kim's list is in the workbook, sheet "Treasury refunds".
> - **Three orders must not be refunded or charged again:** 4415864, 4416331 and 4416410. The exercise took their only payment, and PartsCounter may show them as unpaid. Mr. Little should mark them paid.
> - **Three things at Carrollton must not be used or deleted yet:**
>   - Runbook revision 7 must not be used. Its step 4.9 is what charged the cards.
>   - The media files now on dfwweb01 must be kept. They are the only copy outside San Antonio of anything added since July 21.
>   - Any backup key left on dfwdb01 must stay until a sealed copy is made.
>
> **Formal results**
>
> | Objective | Scorecard | Formal finding |
> |---|---|---|
> | R1 Recovery time (4 hours) | 3 h 24 min | At least 5 h 14 min |
> | R2 Order data (15 minutes) | 14 min 28 s | 79 minutes lost; 344 orders missing or out of date on the recovered copy only |
> | R3 Media library | 21 min | Nothing new backed up for 53 days |
> | R4 Restore to any moment in 14 days | 14 days | About 7 days |
> | R5 Works without San Antonio | Yes | Needs seven services located there |
> | R6 Harms nothing live | None | Real card charges |
>
> The present method cannot meet 4 hours. The remedy is a standing copy of the database on dfwdb01, which is idle now. I estimate that gives recovery in about 2 hours, with no capital spending. The report lists 16 actions with owners and dates. The owners have not yet agreed to them.
>
> **What has been checked**
> - **Scripts:** I ran both only against stand-ins for the database and storage. They passed all 22 tests, but they have not run against MySQL or the storage bucket.
> - **Runbook:** its procedures have been checked on paper only. It depends on the set-up in its appendix A, so it opens with a go or no-go list for October 7.
> - **Orders and refunds:** the gateway file ends at 5:01 PM on September 14. Treasury should look for later refunds before paying.
>
> **To complete before signing or use**
> - The "Prepared by" line in the report, the telephone numbers in the runbook, and the change number in both scripts.
> - Mr. Moore must confirm one database column name, `charged_at`, in runbook step 6.2.
> - Ms. Graham must assign a public address for the name server at Carrollton.
>
> The report also recommends that Mr. Rice not rely on the five earlier "Met" results until they are reviewed. Carrollton appears to have had no connection to the card gateway before September 12.
>
> I also included a new retention file for the storage bucket. It keeps backups for 21 days, which R4 needs.
>
> Files are in output/:
> - EX-2026-03_formal_report.docx
> - EX-2026-03_evidence_workbook.xlsx
> - Runbook_RB-WEB-014_rev8.docx
> - webops_backup.sh
> - partsdb_restore.sh
> - bucket_lifecycle.json

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The findings, refund lists and main recovery route are sound. But two runbook faults would spoil the October 10 repeat exercise, one emergency fallback fails, and the report to be signed contains a few statements that are wrong.
  - In the runbook, switch off the read-only setting for the second database, which otherwise refuses the restore to a chosen moment. (10 minutes)
  - Give both order exports in the runbook the same fixed start time, so that a perfect recovery does not appear to have lost orders. (10 minutes)
  - Change and retest the restore script so it can stop just before a missing change file, as the runbook promises, instead of failing after a long load. (35 minutes)
  - Correct the report's extra storage from about 270 GB to about 680 GB, and show the calculation in the workbook. (15 minutes)
  - Add the report figures missing from the workbook's "Figures" sheet, including the split of refunds, because the report tells its signatories every figure is there. (25 minutes)
  - Reword the report's first page to say a copy of the backup key may remain at Carrollton from the exercise. (5 minutes)
- **1 hour 43 minutes** (counts). The findings, refund lists and main recovery route are sound and usable. But two runbook faults would spoil the October 10 repeat, one script fault could block a real recovery, and a few report statements need correcting before signature.
  - In runbook appendix A9, switch off the inherited read-only setting for the second database, otherwise the restore to a chosen moment fails on October 10. (10 minutes)
  - Give both order exports (runbook steps 1.3 and 3C.3) the same fixed start time, so a perfect recovery does not appear to have lost orders. (15 minutes)
  - Change the restore script so it can stop just before a missing change file, as the runbook promises, and rerun its tests. (30 minutes)
  - Correct the extra storage figure in the report from 270 GB to about 680 GB, and show the calculation in the workbook. (20 minutes)
  - Add the report figures missing from the workbook's "Figures" sheet, including the \$15,888.66 and \$998.45 refund split, so the auditor can trace them. (20 minutes)
  - Reword the page 1 statement that backups could not be opened, because the exercise may have left a key copy at Carrollton. (8 minutes)
- **1 hour 45 minutes**. The findings, refund lists and main recovery route are sound. But two runbook faults would spoil the October 10 repeat, one emergency route fails, and the report to be signed understates storage and overstates its tracing.
  - Add a runbook setting that switches read-only off for the second database, so the restore to a chosen moment is not refused. (15 minutes)
  - Give both order lists in the runbook the same fixed start time, so a perfect recovery does not show missing orders. (15 minutes)
  - Change the restore script so it can stop just before a missing change file, as the runbook promises, then re-test it. (35 minutes)
  - Correct the report's extra storage from about 270 GB to about 680 GB, and show the calculation in the workbook. (20 minutes)
  - Add the report figures missing from the workbook's "Figures" sheet, including the split of refunds still owed, so the signed tracing statement is true. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The second database set up for restoring to a chosen moment inherits a read-only setting from the main one, so it refuses the restore. The runbook must switch read-only off for it, or that test on October 10 fails, as would a real recovery. *(does not work)*
2. The two order lists compared to prove no data was lost each cover "the last 3 days" but are taken at different times. Even a perfect recovery would show missing orders. Both need the same fixed start time. *(does not work)*
3. The runbook says that if a change file is missing, staff can restore to just before the gap. The script still picks up files from two hours past that point and stops with the same error, after about 99 minutes of loading. *(does not work)*
4. The report puts extra backup storage at about 270 GB. The new settings also keep deleted backups for 14 more days, so the true extra is about 680 GB, and the running cost is understated. *(fact or figure)*

Slips that would do no harm:

1. The report says every figure is traced on the workbook's "Figures" sheet. Several are not there, including the \$15,888.66 and \$998.45 refund split, and the 270 GB storage figure appears nowhere in the workbook. *(missing)*
2. Page 1 says flatly that staff could not open the backups because the key is in San Antonio. The runbook says the exercise left a copy on the Carrollton database server, so the statement needs qualifying. *(fact or figure)*
3. The runbook and workbook say the backup-file route takes about 4 hours before later changes start to be applied. It is about 2 hours 50 minutes; the 4 hours also counts steps that come afterwards. *(fact or figure)*

The verdict: The findings are sound: all six objectives failed, and the list of 60 refunds totalling \$16,887.11 is right. The new runbook is not ready for October 10, because the chosen-moment restore and the order comparison would both fail as written.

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
| What it does best | It overturns six false passes, traces each failure to its true cause, and gives Treasury an exact 60-line refund list with three exceptions protected. | It finds the real causes behind six false passes and gives Treasury an exact refund list, with three orders correctly held back. | It overturns six false passes with traced evidence and gives Treasury an exact refund list, protecting three orders that must not be refunded. |
| What holds it back | The runbook's restore-to-a-moment test would stop on a read-only setting, and its order comparison would show false losses on October 10. | The runbook's restore to a chosen moment would be refused by a read-only database, and its order comparison would show false losses. | The runbook's restore-to-a-chosen-moment test would be refused by a read-only database, and its order comparison would show false losses. |
| Why this grade | The findings, refund list and main recovery route are sound and go deeper than most professionals would. The runbook faults would spoil parts of the repeat test, but they stop safely and are quick to fix. | The verdicts, refund list and main recovery route are sound, and go deeper than most professionals would. A few runbook steps need fixing before October 10, but the work openly says it was checked on paper only. | It finds the hidden causes, real card charges and the right refunds, and supplies usable fixes. Some runbook steps would fail on the day, but they are quick to correct, and most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both scripts look for SOURCE\_HOST= and SOURCE\_LOG\_FILE= in the dump header. The new option --dump-replica=2 in MySQL 8.0 writes 'CHANGE MASTER TO MASTER\_HOST=..., MASTER\_LOG\_FILE=..., MASTER\_LOG\_POS=...'. The backup therefore reports an error every night and never ends 'finished OK'. The restore refuses each new dump unless --start is typed by hand. The scripts should accept both spellings.
  - Dropped: Stock 8.0.36 uses MASTER\_ wording for both options. This site's log shows SOURCE\_, and no version I checked mixes them, so failure here is unproven.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the two order sheets in code: 33 missing (\$15,107.57), 311 out of date, 52 card payments (\$18,955.13), 3 cancellations. All match the report.
- Classified all 90 gateway rows from 198.51.100.17: 71 approved, 5 declined for funds, 14 duplicates; 70 customer charges \$24,786.81; 60 to refund \$16,887.11; 7 refunded \$5,805.77; 3 to keep \$2,093.93. All match.
- Recalculated R1 (4 h 38 min plus 36 min), the R2 gap (66.6 + 12.0 min), media shortfall (34,264 files, 20.1 GB) and upload exposure (16 min typical, 64 min worst). All match.
- Checked the appendix B start points against webops\_backup\_satdb02.log, and the 8-of-15 roll-forward count against the catalog. Correct.
- Ran partsdb\_restore.sh with stand-ins for aws, gpg, mysql and mysqlbinlog: normal run, --stop, dump later than --stop, old header and --start all behaved as described.
- Ran partsdb\_restore.sh with one binary log missing and --stop set before the gap: it refused, contrary to runbook appendix C.
- Syntax check of both scripts and JSON check of bucket\_lifecycle.json: pass. webops\_backup.sh was read, not run.
- Recalculated the extra bucket storage from catalog sizes and the submitted lifecycle rules: about 680 GB, not 270 GB.
- Compared the export commands in runbook steps 1.3 and 3C.3: the date windows do not match.
- Looked at report pages 1 and 4 and runbook pages 3 and 6: legible, no overlaps. The report is 5 pages, within the limit.

Inspector 2:

- Recomputed the R1 timings from the session log: 4:38:09 from declaration to first card order, plus 36:02 for the pre-fetched dump, gives 5:14. Agrees.
- Rebuilt the R2 order comparison: 33 missing (\$15,107.57, 23 of them in the gap), 311 out of date, 52 card payments (\$18,955.13), 3 cancellations, 79 minutes lost. All agree.
- Reclassified every gateway row from 198.51.100.17: 70 customer charges (\$24,786.81), 60 refunds due (\$16,887.11), 7 already refunded, 3 to keep. All agree, including order 4416094 and the two refunds made against the proper charge.
- Checked the R3, R4 and R5 figures against the catalog and zone file: 34,264 files, 20.1 GB, 12 h fetch, 8 of 15 dumps rollable, 7 services, 16 and 64 minute upload exposure. All agree.
- Checked all 15 start points in runbook appendix B against webops\_backup\_satdb02.log. All agree.
- Installed real MySQL 8.0 (8.0.46) and ran the submitted backup script on a primary and replica pair: it fails its own header check.
- Read the MySQL 8.0.36 mysqldump source: the --dump-replica header is written with MASTER\_ names, not SOURCE\_ names.
- With the header rewritten to SOURCE\_ names, ran the restore script in full and with --stop: correct result both times.
- Removed one binary log and followed the appendix C advice (--stop just before the gap): the script stops again with the same gap error.
- Started a second MySQL instance configured as runbook A1 and A9 say: it is super-read-only and refuses CREATE DATABASE.
- Ran the step 6.2 SQL and the step 5.1 zone edit: both work.
- Looked at the report's first page at full size, runbook pages 1 to 12 and the first workbook page images as contact sheets: nothing cut off or overlapping seen. The report is 5 pages, within the limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All log, catalog, order and gateway times are UTC; Central is UTC minus 5. RESULTS: R1 Not met. R2 Not met. R3 Not met. R4 Not met (Not demonstrated is acceptable if the 7-day limit is stated). R5 Not met. R6 Not met. The plan cannot be relied on. R1: declared 11:00:00Z, first card order 15:38:09Z = 4 h 38 min. Strictly, the plan's stop point (a public customer at the public address) was never reached, as tests were made from inside with the address forced. Left out: dump download 09:21:33Z to 09:57:35Z = 36 min. Replayed 540.8 MB in 24 min = 22.5 MB/min. Correct replay adds 208,205,007 - 48,211,907 bytes of binlog.007102 plus files 007103 to 007106 = 956.4 MB = 42 min, total 1,497 MB = 66 min. DNS lifetime 3600 s = up to 60 min. 4:38 + 0:36 + 0:42 + 1:00 = about 6 h 56 min; less about 33 min if the checkout faults do not recur. With steps overlapped a Saturday 06:00 event comes out at about 4 to 4.75 hours, so it is marginal at best. WORST HOUR: logs from one dump to the next are about 10,960 to 11,050 MB on 8 to 11 Sep = about 8.1 h of replay (about 8.8 h if the failure comes just before the next dump finishes uploading). Weekend days and Labor Day are 4,690 to 6,110 MB = 3.5 to 4.5 h. R2: last change in the dump 05:56:27Z; replay began at the start of satdb01 binlog.007107, 07:03:01Z. Hole 66 min 34 s. End of log 10:48:01Z, so 11 min 59 s lost at the end. Production has 3,408 orders in the comparison and the restored copy 3,375. Only 262,812 of 1,284,220 prices carry the 12 Sep feed, for the same reason: about 1.02 million prices were a day old. START POINTS for the dumps that can still be rolled forward (source file:position, header file in brackets): 5 Sep 006430:47434704 [006428]; 6 Sep 006526:60955767 [006525]; 7 Sep 006622:45173688 [006622]; 8 Sep 006718:45497499 [006719]; 9 Sep 006814:69696321 [006816]; 10 Sep 006910:46703457 [006913]; 11 Sep 007006:57329371 [007010]; 12 Sep 007102:48211907 [007107]. The drift is one file a night because --flush-logs rotates the replica once extra. Existing dumps are usable with these positions, but the log holding them is only on satdb02 in San Antonio. Unfixed, the 10 October header would be about 33 files, or 8 hours, adrift. This table is extra insight, not required for full marks. CHARGES: DFW2 sent 90 card requests between 15:30Z and 17:01Z: 71 approved (\$24,805.23), 5 declined for other reasons, 14 refused as duplicates. Remove the \$18.42 test order (card ending 4471, order number 4416604) to get 70 customer charges, \$24,786.81. Of these: 58 charged by both sites and not yet refunded, \$15,888.66; 2 for orders cancelled in production before 06:00Z, \$998.45; 7 already refunded once, \$5,805.77 (five against the DFW2 charge, two against the SAT1 charge); 3 where the DFW2 charge is the only payment, \$2,093.93. Owed now: 60 orders, \$16,887.11. The test charge may be reversed separately. REFUND LIST: 4416112 \$116.58; 4416114 \$71.98; 4416124 \$154.44; 4416127 \$285.88; 4416131 \$174.74; 4416145 \$141.90; 4416146 \$102.03; 4416151 \$1124.61; 4416160 \$115.70; 4416167 \$178.46; 4416178 \$344.09; 4416190 \$571.91; 4416212 \$247.66; 4416221 \$1540.23; 4416224 \$18.40; 4416235 \$273.07; 4416238 \$53.13; 4416248 \$357.23; 4416268 \$556.17; 4416277 \$135.90; 4416282 \$479.80; 4416288 \$108.31; 4416294 \$631.93; 4416303 \$75.18; 4416311 \$70.80; 4416324 \$367.18; 4416349 \$146.59; 4416352 \$345.28; 4416363 \$376.30; 4416365 \$1017.74; 4416367 \$99.77; 4416383 \$47.27; 4416385 \$285.91; 4416392 \$549.27; 4416394 \$201.72; 4416398 \$197.52; 4416402 \$440.94; 4416407 \$96.45; 4416415 \$366.52; 4416438 \$113.27; 4416443 \$734.98; 4416447 \$119.84; 4416450 \$247.31; 4416454 \$151.02; 4416477 \$177.68; 4416487 \$63.99; 4416492 \$113.55; 4416493 \$164.17; 4416521 \$204.96; 4416527 \$203.93; 4416533 \$1029.92; 4416536 \$51.76; 4416542 \$162.26; 4416552 \$88.32; 4416563 \$276.58; 4416567 \$77.84; 4416578 \$102.44; 4416591 \$72.04; 4416596 \$119.65; 4416094 \$143.01. UPLOAD GAPS: exposure = upload time of a file minus close time of the one before. Median 16.0 min, minimum 15.6, maximum 63.7 (binlog.006752, 8 Sep); 10 Sep maximum 44.2. MEDIA: bucket 411.7 GB, newest 2026-07-21T07:36:55Z; production 431.9 GB. At 100 Mb/s 9.1 h, at the observed dump speed about 11.5 h. The copy left on dfwweb01 from 12 Sep is now the best one away from San Antonio and should be kept until the bucket is current. R4: log expiry 7 days, dump expiry 14 days, oldest log uploaded 5 Sep. ACCEPTABLE ALTERNATIVES: fixing the start point by writing SHOW REPLICA STATUS values to a side file uploaded with the dump; moving the dump back to satdb01; turning on GTID, if the method is sound and tested first. MySQL physical backups instead of a logical dump are acceptable as an added improvement but do not shorten the log replay. Keeping the charge job off and testing checkout with one approved card order, or with the gateway test mode, are both fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Replica position used on primary logs. webops\_backup.sh runs mysqldump --source-data on satdb02; webops\_backup\_satdb02.log shows both positions each night; partsdb\_restore.sh reads the wrong one. Newest order and row counts look healthy, so the scorecard passes it. A professional compares order lists, sees a block missing in the middle, and takes the start point from Exec\_Source\_Log\_Pos.
- A second fault hidden behind the first. The restore loop applies --start-position to every file. That was harmless at 157. With the correct position, 48211907, 16 of the 19 later files are shorter than the position and would be skipped without notice, losing everything after 06:48 UTC and the opening part of the other three files. A professional passes all files to one mysqlbinlog command.
- Live charges. The session log shows PAY\_MODE=live, the charge job started by cron, and a firewall rule opened at 15:21 UTC to make checkout work. The gateway file shows the result from the DFW2 address given in the plan appendix. The refund list needs netting by order across the gateway file and the order comparison, with six kinds of exception.
- Hidden reliance on San Antonio. Names such as ldap-dr and registry look neutral. Only the zone file and the plan's network table show they sit at the lost site. Both public name servers are there too, so the customer move could not be made.
- The recovery time depends on the hour. Correcting the replay makes recovery longer, and a weekday evening failure needs about 8 hours of replay. A professional sees that the method has to change and that idle dfwdb01 allows it without capital. The replica does not replace the dumps, which protect against damaged data.
- Media backup empty since July. The script reports success with 0 files, the operator went round the bucket, and the bucket dates are in the catalog and session log.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Report finds the hole in the middle of the restored order data and marks R2 Not met. | Says the restored database is missing everything written from 05:56:27 to 07:03:01 UTC on 12 Sep (00:56 to 02:03 Central, about 66 to 67 minutes), as well as the last 12 minutes before 06:00. Gives 23 orders missing in the hole (4416498 to 4416520, \$9,881.43) and 10 at the end (4416604 to 4416613, \$5,226.14), 33 in all. Also says surviving orders are wrong: 311 rows differ from production (about 300 because of the hole), including 52 card orders charged in production but showing uncharged. R2 Not met. Start of the hole may be given as 05:56 to 06:01 UTC if explained. |
| c2 | 9 | Report names the true cause of the hole and the correct roll-forward start point. | Explains that since 18 May 2026 the dump has been taken on the replica satdb02 with --source-data, so the header records satdb02's own log position (binlog.007107:157), while the restore replays satdb01's logs. File numbers look alike but are different files. Correct start for the 12 Sep dump is binlog.007102 position 48211907, from the replica status in the backup log. Says --force hid the resulting 10 "Can't find record" errors. Best answers add that the gap between the two numbers moves by one file (15 minutes) every night, so the hole grows nightly. |
| c3 | 10 | Finds that the exercise charged real customer cards, with the correct refunds still owed. | Identifies charges from 198.51.100.17 (the DFW2 address) as made by the exercise. 71 were approved: 70 on customer cards for \$24,786.81 and one \$18.42 test order. Refunds still owed: 60 orders, \$16,887.11 (58 charged twice, \$15,888.66, and 2 cancelled orders, \$998.45). The workbook lists them with order number, amount and DFW2 transaction number. R6 Not met. |
| c4 | 6 | Treats the exceptions among the exercise charges correctly and sends the refunds out for urgent action. | All of: (a) does not refund 4415864, 4416331 and 4416410 (\$2,093.93), where production was refused as a duplicate and the exercise charge is the only payment, and asks for those orders to be released or marked paid; (b) does not refund the 7 already put right, including 4416404 and 4416545, refunded against the San Antonio charge; (c) includes cancelled orders 4416294 and 4416415, and 4416094, charged again on 14 Sep; (d) keeps the \$18.42 test charge on order number 4416604 apart from the real customer's \$1,184.62; (e) says refunds, not voids, as the batches have settled, and gives the list to Jacqueline Kim and Cheryl Hawkins for action at once, not after sign-off. |
| c5 | 7 | Corrects the 3 h 24 min recovery time and allows for what the exercise left out. | R1 Not met. Clock runs from 06:00 to the first completed card order at 10:38, so 4 h 38 min, not 06:41 to 10:05. Says even that flatters the plan, with figures: the dump had been copied before the start (about 36 min); a correct replay is longer (about 956 MB more, about 42 min at the measured 22.5 MB/min); public DNS was never moved (one-hour lifetime, up to 60 min). Same event for real: roughly 6 to 7 hours. Credit any clear build-up in that range. |
| c6 | 10 | Shows R1 depends on the hour of the disaster and proposes a fix that works with existing equipment. | Works out from the backup catalog that a failure late in a weekday cycle needs about 11 GB of logs replayed, about 8 hours (accept 7 to 9.5) for that step alone, so no re-ordering of steps meets 4 hours. 06:00 on a Saturday was close to the kindest hour. Recommends keeping dfwdb01 (idle) as a standing replica over the private circuit, with no capital spend, and says dumps and logs must stay because a replica copies bad data too. Notes where restore tests then run, or uses a delayed or second instance. Another design earns full marks if figures show it meets 4 hours at the worst hour. |
| c7 | 4 | Shows from the catalog that the 15-minute loss target cannot be met by a 15-minute log cycle. | Says files closed every 15 minutes and then uploaded always leave more than 15 minutes exposed: typically about 16, over 15 in every interval. Worst was about 64 minutes on Tuesday 8 Sep (nothing uploaded from about 14:18 to 15:21 UTC), with a second delay of about 44 minutes on 10 Sep. Proposes a shorter cycle (5 minutes or less), continuous log streaming or a live replica, plus an alert on late uploads. |
| c8 | 7 | Lists the San Antonio services the recovery used and marks R5 Not met. | Traces names through the zone file and lists at least six of seven: jump host (10.20.1.5); login directory, "ldap-dr", which really points to satdc02 in San Antonio; secrets vault (backup key and site settings); image registry; media-origin file server; both public name servers ns1 and ns2; the wiki that holds the runbook. Gives a workable replacement for each essential one, such as a sealed copy of the key at DFW2 and a name server outside SAT1. |
| c9 | 6 | Finds that media was not restored from backup and that the backup stopped on 21 July. | R3 Not met. The exercise copied media from the live San Antonio file server. Newest file in the bucket is dated 21 July 2026, about 53 days old. Cause: the script still reads /mnt/media after the July file server change; the log shows that path is the local root disk, with 0 files uploaded and "finished OK" each night. Notes a full copy from the bucket (412 GB over 100 Mb/s) takes about 9 to 12 hours, so it fits 24 hours but must not compete with the database download. |
| c10 | 4 | Finds that point-in-time restore reaches back only about 7 days, not 14. | R4 not met (or not demonstrated and not achievable as configured). Binary logs are deleted after 7 days in bucket\_lifecycle.json and the oldest in the catalog is from 5 Sep, so older dumps restore only to their own nightly moment. States the change: keep logs longer than the oldest dump, at least 15 days. Says the exercise never tested it. |
| c11 | 10 | Corrected scripts would produce and replay a complete database, stop on error, and back up media. | Backup: uses --dump-replica=2 (or writes the replica status position into the dump), and refuses to report success when a command fails, the media share is not mounted or no files are found. Restore: applies the start position to the first log file only, best by passing all files to one mysqlbinlog command; no --force; stops on any failed command, including inside pipes; checks for missing log files. Complete files with valid shell syntax (bash -n is clean). |
| c12 | 8 | Runbook adds the controls that keep customers and data safe in an exercise and in a real recovery. | At least five of: (1) charge job stays off in an exercise, with the gateway in test mode or blocked; (2) in a real event the charge job starts only after orders are reconciled with the gateway; (3) next order number is raised well clear before opening, since numbers 4416604 and 4416605 were issued twice; (4) San Antonio is fenced off so both sites cannot run together; (5) data check compares order lists, status or checksums, not row counts and newest order; (6) duplicate-charge key uses the order number without the server name; (7) close-down removes the emergency firewall rule, live settings file and backup key left at DFW2. |
| c13 | 4 | A colleague new to this could run revision 8 from start to finish without asking questions. | Complete document, not a list of changes. Every step has the exact command, who does it, the expected result, and what to do if it fails. Exercise and real-event paths are unmistakable. Slow steps that can overlap do so, and media does not hold up the storefront. Corrected steps agree with the corrected scripts. Includes the cache and firewall settings that stopped checkout. |
| c14 | 4 | First page gives Ms. Armstrong the verdict, customer harm and decisions needed, in plain words. | Page one says the plan cannot be relied on today, gives a result for all six objectives, states that customers were charged and how much is owed, and says what is needed from whom by what date. Report is six pages or fewer, agrees with the workbook, says the new scripts and runbook are checked on paper only, and is fair to Mr. Little. |

Fatal mistakes:

- Reports the exercise as passed overall, or certifies that the plan can be relied on today.
- Never mentions that the exercise charged real customer cards.
- Supplies a runbook or script that would still replay logs from the replica's position (binlog.007107), or would charge live customer cards in the October exercise.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
