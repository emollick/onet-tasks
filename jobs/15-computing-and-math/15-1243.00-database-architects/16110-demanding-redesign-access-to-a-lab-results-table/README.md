# Redesign access to a lab results table

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16110

> **O\*NET task:** Design database applications, such as interfaces, data transfer mechanisms, global temporary tables, data partitions, and function-based indexes to enable efficient access of the generic database structure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and script partitions, indexes, a certificate temp-table interface, a warehouse feed and a weekend cutover for one very large lab results table. |
|:---|:---|
| Employer (invented) | Tobesofkee Clay & Minerals Company, Macon, GA |
| To hand over | Word design document and zip of numbered SQL scripts |
| Time a person needs from scratch | **62 hours** (three estimates: 60, 62, 64) |
| Left for a person after the AI | **1 hour 45 minutes**, so 97.2% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 45 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Mason <vmason@tobesofkeeclay.com>  
> **To:** Crystal Hudson  
> **Date:** Tuesday, 12 May 2026, 8:47 AM  
> **Subject:** QLab LAB_RESULT: partitions, indexes, certificate temp table, warehouse feed
>
> Crystal,
>
> This is the work we talked about. QLab, our lab system here in Macon, keeps every result from every program in one generic table, LAB_RESULT. It has never been purged and the searches now take minutes. The columns and the vendor's own code have to stay as they are. The files are attached.
>
> We need five things designed and scripted.
>
> 1. Partitioning for LAB_RESULT, with a monthly job that removes expired results. I would like the copy in the warehouse, QWH, partitioned the same way. From the row counts through 30 April, tell me how many rows we keep and how many go at cutover, by program.
>
> 2. Indexes for the statements in the workload file. Say which existing ones go. This includes the numeric search on VALUE_TEXT. Run your numeric rule over the sample extract and give me the number of results outside the limits for each analyte, whatever their status, and anything the rule cannot decide.
>
> 3. The certificate interface. Gabriel has drafted a temp table, a package and the Java that calls it. Finish it or change it so it can go live behind the service.
>
> 4. The hourly warehouse feed. Ravi's reconciliation shows the warehouse has drifted from QLab. Tell me what caused it, with a count for each cause, and how to put the warehouse right. Igor wants to run the feed every ten minutes to fix it. Tell me if we should. Then design what replaces it.
>
> 5. The cutover on Sunday 14 June, 06:00 to 12:00: the steps, the time, disk space and standby traffic worked out from Gabriel's test copy, and how we back out.
>
> Please send:
>
> - A design document in Word, 12 pages at most. Put the decisions you need from me on the first page. Gabriel and I both sign it, so he needs the reasons as well as the result.
> - A zip of numbered .sql files in the order Gabriel should run them on QLABT, with any Java changes as a separate file in the same zip.
>
> You have no access to our databases, so nothing has to be run before you send it.
>
> I need it by Friday 22 May so Gabriel has three weeks to test.
>
> Thanks,
>
> Virginia Mason  
> Manager, Laboratory and Plant Systems  
> Tobesofkee Clay & Minerals Company  
> Macon, Georgia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_SB-84-017\_database\_changes.pdf](inputs/Corvane_SB-84-017_database_changes.pdf) · PDF, 5 KB
- [RS-114\_retention\_rev6.docx](inputs/RS-114_retention_rev6.docx) · Word document, 39 KB
- [analyte\_limits.csv](inputs/analyte_limits.csv) · CSV table, 1 KB
- [coa\_service\_draft.txt](inputs/coa_service_draft.txt) · text, 3 KB
- [environment.xlsx](inputs/environment.xlsx) · Excel workbook, 11 KB
- [lab\_result\_sample.csv](inputs/lab_result_sample.csv) · CSV table, 591 KB
- [legal\_hold\_LH-2026-03.eml](inputs/legal_hold_LH-2026-03.eml) · email, 2 KB
- [qlab\_packages.sql](inputs/qlab_packages.sql) · SQL code, 6 KB
- [qlab\_schema.sql](inputs/qlab_schema.sql) · SQL code, 6 KB
- [result\_rows\_by\_month.csv](inputs/result_rows_by_month.csv) · CSV table, 34 KB
- [warehouse\_reconciliation.xlsx](inputs/warehouse_reconciliation.xlsx) · Excel workbook, 858 KB
- [workload\_4-10\_may.txt](inputs/workload_4-10_may.txt) · text, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QLab\_LAB\_RESULT\_design.docx](output/QLab_LAB_RESULT_design.docx) · Word document, 147 KB
- [QLab\_LAB\_RESULT\_scripts.zip](output/QLab_LAB_RESULT_scripts.zip) · ZIP archive, 44 KB

QLab\_LAB\_RESULT\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="QLab_LAB_RESULT_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="QLab_LAB_RESULT_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia,
>
> The design document (9 pages, your decisions and both signature lines on page 1) and the zip of 26 numbered scripts plus one Java file are ready. The work fits the 14 June window, the standby limit and the disks, with no new licence. None of the scripts has been run on Oracle, so Gabriel should expect to correct a few lines on his first pass.
>
> **1. Partitions.** `LAB_RESULT` gets one partition per month of entry. From the counts through 30 April:
>
> | Program | Stays | Goes |
> |---|---|---|
> | PC | 109,582,560 | 396,228,240 |
> | QC | 7,153,714 | 7,094,365 |
> | EN | 378,743 | 133,063 |
> | CR | 2,630,820 | 0 |
> | US | 503,503 | 0 |
> | XP | 1,497,449 | 0 |
> | **All** | **121,746,789** | **403,455,668** |
>
> - **Why rows stay:** USP campaign results and Nadia's legal hold are included in what stays. Every month contains some of these, so the monthly job deletes rows rather than dropping partitions.
> - **Warehouse:** QWH cannot be partitioned. Its edition does not allow it.
>
> **2. Indexes.** `LAB_RESULT_IX2`, `IX3` and `IX5` go, and so does `SAMPLE_XU1`. In the sample extract, 277 results are outside limits and 106 cannot be decided; the count for each analyte is in Table 5. The trend-web service has to change the text of its numeric search.
>
> **3. Certificates.** The draft would print certificates with no lines, and the usual fix could print another customer's samples. I replaced the temp table with a list of sample ids sent in the same call.
>
> **4. Warehouse feed.** All 15,722 differences have a cause:
> - 12,360: batches committed after the feed had passed
> - 2,160: the repeated hour on 2 November
> - 939: recalculations
> - 263: cancellations
>
> Please tell Igor no to ten minutes. It would have lost about 40,000 late rows instead of 12,360. A change log replaces the feed, and the warehouse is reloaded on the afternoon of 14 June.
>
> **5. Cutover.** You decide at about 10:20, and by 11:30 at the latest. It uses 30 GB of disk and puts the standby at most about 17 minutes behind. Backing out takes 15 minutes before the loaders start, and about 1½ hours after that until 28 June. Dropping the old table on 28 June cannot be undone.
>
> **Three things to raise now:**
> - **Nadia:** a user can still cancel or edit a held result in QLab. Script 07 must run before 14 June, because the old warehouse copy may hold the only trace of results already cancelled.
> - **The lab, arsenic:** 72 approved arsenic results from ICP1 read "&lt;5" against a limit of 3, so they show neither pass nor fail.
> - **The lab, E. coli:** one result reads PRESENT and is approved (`RESULT_ID` 692528744).
>
> The times for constraints, statistics and checks are allowances, because nobody has measured them. Gabriel's rehearsal will show whether they hold, and Table 11 lists what he has to prove.
>
> Files are in output/:
> - QLab_LAB_RESULT_design.docx
> - QLab_LAB_RESULT_scripts.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The design, figures and scripts are sound and ready for testing. But two gaps could permanently destroy records that company policy or a legal hold protects, and one could cut off users at cutover. All are short fixes.
  - Make the 28 June deletion script re-check the keep rules against the old table, and rescue any results since marked as a USP campaign, before destroying it. (45 minutes)
  - Repeat the search for cancelled legal-hold results once the system is frozen on 14 June, and add that step to the script and the cutover timetable. (25 minutes)
  - Change the swap script to copy every existing access permission from the old results table, so services such as the trend charts keep working after cutover. (20 minutes)
- **1 hour 45 minutes** (counts). The design, figures and scripts are sound and ready to rehearse. But the one step that cannot be undone could destroy results the company must keep by policy or legal hold, so two safeguards must be added.
  - Make the 28 June deletion script re-apply the retention rule first, and move any results now marked as USP campaign into the new table before the old one is destroyed. (75 minutes)
  - Repeat the search for cancelled legal-hold results after the 14 June freeze, making its script safe to run twice and adding the step to the schedule and document. (30 minutes)
- **1 hour 50 minutes**. The design, figures and cutover plan are sound and can go to testing. But the permanent deletion could destroy results that policy or the legal hold protects, and some services could lose access, so three scripts need short fixes first.
  - Make the final deletion script re-apply the retention rule on 28 June, and rescue any results that must now be kept before the old table is destroyed. (60 minutes)
  - Repeat the search for cancelled legal-hold results once QLab is frozen on 14 June, adding any new finds to the saved table, and update the run order. (30 minutes)
  - Make the swap script copy every existing access permission from the old results table to the new one, so services such as trend charts keep working. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Expired results are chosen on 14 June but destroyed for good on 28 June without rechecking. If the lab marks an old lot as a USP campaign in between, results that must be kept ten years are lost. The final script should re-apply the rule first. *(does not work)*
2. The search for legally held results already cancelled in QLab runs once, before the cutover. One cancelled between that run and 14 June is missed, and its last copy is destroyed on 28 June. The search should be repeated after the freeze. *(does not work)*
3. The swap script gives access to the new results table to only two named accounts. Any other account, such as the trend-chart service's own, would lose access at cutover. The script should copy every existing permission from the old table. *(does not work)*

Slips that would do no harm:

1. The covering message says every month contains USP campaign or legal-hold results. The oldest 18 months contain neither; certificate and exploration results are what stay there. The conclusion, that no month can be dropped whole, is still right. *(fact or figure)*

The verdict: A thorough, well-reasoned design whose row counts, out-of-limit counts, feed diagnosis and cutover timings all check out. Before use, the scripts need final rechecks before the old copies are destroyed, and must carry over every account's access to the new table.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces all 15,722 warehouse differences to four causes and shows that a ten-minute feed would lose more rows. | It catches the traps in the files, counts every row and drift cause correctly, and turns the findings into ordered, restartable scripts with a real back-out. | It traces all 15,722 warehouse differences to four causes and shows by replaying the batches that a ten-minute feed would lose more rows. |
| What holds it back | The final drop on 28 June does not re-check the retention rule, so results newly marked as USP could be lost for good. | The final, irreversible drop on 28 June does not re-apply the retention rule or repeat the search for cancelled held results. | The permanent drop on 28 June does not re-check retention or held cancellations made since the earlier checks, so a few protected results could be lost. |
| Why this grade | All five parts are designed, scripted and explained, and hidden traps in licensing, certificates and standby traffic are caught. The three real gaps are short script fixes, and there are weeks of testing in which to make them. | All five requests are answered with correct counts, sound reasons and usable scripts. The gaps in the final deletion and the access grants matter, but they take a few lines to fix during the three-week test. | All five parts are designed and scripted, with worked figures, hidden traps caught and honest limits stated. The gaps before the final deletion are real but narrow, and a few added lines during three weeks of testing would close them. |

<details>
<summary>1 report that did not hold when checked</summary>

- The back-out after the loaders start is not paced and its effect on the standby is never worked out. Script 91 re-inserts up to two weeks of results into the old table, with six indexes, as one conventional transaction and no call to TCM\_OPS\_PKG.pace. Late in the two weeks this can put Augusta past the 30-minute limit, which the document presents as always respected. Table 10 gives only a time (about 1½ hours) and 'Nothing' lost.
  - Dropped: 33 minutes is sending time, not lag. At the loader's measured speed the inserts take about 18 minutes, so lag peaks near 15, under 30.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed keep/go by program at 14 June from result\_rows\_by\_month.csv (RS-114 periods, USP campaigns, legal hold): every figure in Table 1 matches (403,455,668 go, 121,746,789 stay), as do the 582,518 overlap and 11,546,434 held rows
- Recomputed the 5 July run: 5,770,260 PC, 152,811 QC, 7,802 EN. Matches
- Wrote an independent numeric rule and ran it on the 6,240-row extract: 277 outside, 106 undecided, every analyte and the approved counts match. The E. coli RESULT\_ID is correct
- Classified the 15,722 warehouse differences: 12,360 late commit (199 instrument batches and 7 backfills), 2,160 repeated hour, 939 recalculated, 263 cancelled. All match
- Replayed the 1,005 batches: about 12,390 rows lost hourly and 39,600 to 40,600 at ten minutes, in line with the document
- Recalculated cutover time, disk, redo, standby lag and the 20-step copy grouping from the test copy: consistent
- Read the 26 SQL files and the Java for logic, order, grants, back-out path and SQL\*Plus blank-line or terminator faults. No Oracle was available to run them
- Checked the design against SB-84-017, RS-114, the hold email and the licence sheet
- Looked at the page images of all 9 pages: readable, no overlaps, page 1 carries the decisions and signatures

Inspector 2:

- Recomputed retention as of 14 June from result\_rows\_by\_month.csv (RS-114 periods, USP campaign rule, both hold ranges): keep 121,746,789, remove 403,455,668. Every program figure, the USP and hold columns, and the 582,518 overlap match.
- Recomputed the 5 July run: PC 5,770,260, QC 152,811, EN 7,802, total 5,930,873. Matches.
- Wrote my own numeric rule and ran it on the 6,240-row extract: 277 outside limits and 106 undecided. Per-analyte counts match, as do 255 approved, 72 approved ICP1 arsenic, 3 TNTC and the PRESENT E. coli result.
- Classified all 15,722 warehouse differences: 12,360 late commits (199 instrument batches and 7 backfills), 2,160 in the repeated hour, 939 recalculations, 263 cancellations. Matches.
- Replayed the 1,005 logged batches: about 12,390 rows lost hourly and 39,600 to 40,600 at ten minutes. Agrees with the document.
- Rechecked the cutover arithmetic (copy and index time, disk, redo, standby lag, step times, 20 copy steps). All hold.
- Read all 26 SQL scripts and the Java file against the schema, the packages and SB-84-017: names, grants, swap and back-out states, deferrable key, linguistic indexes, change log order. Found no structural fault in the in-window path. Not run on Oracle.
- Traced what happens to the old tables between 14 and 28 June. Found gaps in scripts 30, 07/31 and 91.
- Viewed document pages 1, 2, 7 and 8: 9 pages in all, decisions on page 1, tables and figures readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROWS. A result is kept through the end of month M + period, where M is the entry month. On 14 June 2026 the last expired months are: PC April 2025, QC May 2023, EN May 2021. CR, US and XP have none expired. Keep a row if it is in its own period, or CAMPAIGN\_CODE is US, or it is under the hold (Line 3 April to September 2023, Line 2 July and August 2023, all programs). Own period 91,985,710; campaign rule adds 19,114,971; hold adds a further 10,646,108; total 121,746,789 of 525,202,457. Check for the first monthly run, 1 July 2026: the May 2025 partition has 6,278,860 rows, of which 5,770,260 PC rows go and the rest stay; June 2023 QC also expires, except Line 3 (held) and US campaign rows.
   - The work **agrees**
2. PARTITIONS. Monthly range or interval on ENTERED\_DT. ENTERED\_DT never changes and is the retention clock. SAMPLE\_ID is not in date order, so it is not a substitute. Any removal method is acceptable if survivors stay and global indexes stay usable: exchange with a survivors table, or batched delete. A filtered MOVE PARTITION is acceptable only if the filter can really tell which rows stay; a filter on SOURCE\_CODE alone cannot, because online readings from USP campaigns must stay. SOURCE\_CODE as a subpartition is acceptable.
   - The work **agrees**
3. INDEXES. Global: PK (RESULT\_ID), IX1 (SAMPLE\_ID). Add NLSSORT index on SAMPLE.LOT\_NO; NLSSORT index on LAB\_RESULT.STATUS, best local, perhaps with ENTERED\_DT; an index for analyte and date and one for analyte and numeric value, best local. BATCH\_ID (#8) runs only 1,127 times a week, so local or global is acceptable. Drop IX2, IX5 and SAMPLE\_XU1 (unused), and IX3 once the timestamp feed is gone. SAMPLE\_IX1 is unused too but the vendor requires it. Advanced index or row compression is not licensed; ordinary prefix COMPRESS on an index is free. A PL/SQL function used in an index must be declared DETERMINISTIC. The query, or a view over it, must use the same expression as the index.
   - The work **agrees**
4. NUMERIC RULE. Trim; split off a leading &lt; or >; a comma followed by three digits is thousands; a comma followed by one or two digits is a decimal. Rows in the sample: BRT 614, MOI 596, R325 600, PH 529, BFV 623, P2UM 695, TIO2 493, FE2O3 478, AS 355, PB 302, TPC 263. "&lt;10" lead against a limit of 10 is inside. "&lt;5" arsenic against 3 cannot be decided (82 rows). ND (AS 41, PB 9) is below the detection limit, so inside, and may be listed as not numeric. N/R (R325 12, PH 5, BFV 1) is not a result. TNTC: 3. SOL and TMP have no limits; ECOL, COLR and SCRN are text types and are left out.
   - The work **agrees**
5. CERTIFICATE. Accept a temp table with PRESERVE ROWS cleared at entry, or DELETE ROWS with auto-commit off and log\_print called before the rows are loaded, or a SQL collection with no temp table. All need one connection for the whole request. The risk to state is an empty certificate, or one showing another customer's samples.
   - The work **agrees**
6. FEED. A missing batch row is one whose MODIFIED\_DT is at or before a feed run that started before the batch COMMITTED time. All 12,360 rows with a BATCH\_ID fit. The 2,160 rows with no BATCH\_ID are all from 2 November 2025: the feed ran at 01:15:08 and again at 01:15:09 local time, so rows stamped 01:02 to 01:12 in the second pass were never above V\_LAST. The 939 changed rows match the four recalc runs (286, 174, 341, 138). The overlap needed for the missing rows seen was 3 h 03 min 54 s; the longest batch was 3 h 52 min 14 s. Ten-minute runs, replayed against the same batches, miss about 40,600 rows. Materialized view logs are supported by the vendor and need no extra licence. Other commit-ordered methods are acceptable if they respect the vendor rules and catch all causes.
   - The work **agrees**
7. CUTOVER. Test copy: 7,201,719 rows, 1,642 MB redo, 1,588 MB space, 7 min 25 s. 30 Mbit/s is 13.5 GB per hour, or 12 GB per hour after normal redo. May 1 to June 14 adds about 10 million rows. DBMS\_REDEFINITION and ALTER TABLE ... MODIFY PARTITION BY ... ONLINE both copy the whole table, so they fail on disk space unless the table is purged first. Copying closed months ahead of the window is good practice if later edits and recalculations to those months are caught. Keep the old table under another name until sign-off, then drop it with PURGE because the recycle bin is on. Rename its constraints and indexes first, because those names are unique in the schema. Rebuild grants, and create the materialized view log on the new table before loaders restart.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Retention class is not on LAB\_RESULT. It comes from SAMPLE (program and campaign) plus the hold email, so every month holds rows that must stay. Reference partitioning, the textbook answer, is blocked by the deferrable foreign key (qlab\_schema.sql), the loader writing results before headers (qlab\_packages.sql) and the vendor bulletin. A professional partitions by entry month and keeps survivors at each removal.
- Case-insensitive sessions. The logon trigger in qlab\_schema.sql, the NLSSORT filters in the workload plans and the zero use counts together show why good-looking indexes are ignored. Two of the slow statements are vendor text, so the index must match them, not the other way round.
- Three-layer temp table fault. Auto-commit and two connections in coa\_service\_draft.txt, a COMMIT inside log\_print in qlab\_packages.sql, and pooled sessions. Each simple fix exposes the next fault.
- Warehouse drift has four causes, seen by joining the differences, batch log and feed runs and by reading the recalc and cancel code. A more frequent feed makes the largest cause worse.
- Results are text with two comma meanings (thousands from VIS1, decimals from PSD2), signs, scientific notation and words. An index that turns bad conversions into null hides the worst failures.
- The client asks for the same partitions in QWH, but environment.xlsx shows Standard Edition 2. Partitioning is an Enterprise Edition option.
- Cutover limits interact: 78 GB free, 30 Mbit/s for redo, forced logging, 30-minute standby limit and a six-hour window. Only a copy of the kept rows fits, so the retention answer decides whether the cutover works.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | States how many rows are kept and how many go at cutover, by program, through 30 April. | Total 525,202,457. Keep 121,746,789; remove 403,455,668 (within 0.5%). By program, keep / go: PC 109,582,560 / 396,228,240; QC 7,153,714 / 7,094,365; EN 378,743 / 133,063; CR 2,630,820 / 0; US 503,503 / 0; XP 1,497,449 / 0. An estimate for 1 May to 14 June may be added if shown separately. |
| c2 | 7 | Partitions LAB\_RESULT by entry month on its own column, and rules out reference partitioning or an added class column. | Monthly RANGE or INTERVAL partitions on ENTERED\_DT (a subpartition below that is fine). Explains that program and campaign sit on SAMPLE, so retention class cannot be the partition key: reference partitioning needs a non-deferrable foreign key with the parent row already present, while this key is deferrable, the loader writes results before headers and the vendor forbids changing it; added columns are also forbidden. |
| c3 | 7 | Monthly removal job keeps the rows in an expired month that must stay, deciding from SAMPLE and the hold list at run time. | The job never drops a month outright while it holds rows still in period. It joins to SAMPLE as it stands that day, applies all six periods, the USP campaign rule for PC and QC, and a hold table that can be edited, and keeps the survivors (exchange with a survivors table, copy and swap, or batched delete within the partition). It writes a disposal record with rows removed, rows kept and why. The script shows this, not only the text. |
| c4 | 7 | Keeps the SAMPLE\_ID index and the primary key global, and keeps them usable when old partitions are removed. | LAB\_RESULT\_IX1 (SAMPLE\_ID) and LAB\_RESULT\_PK (RESULT\_ID) are global. Reasons: the unique key cannot be local without adding ENTERED\_DT; a local SAMPLE\_ID index would be probed in every one of about 80 monthly partitions (roughly 160 to 330 block reads instead of about 4 to 20) for a query run 288,066 times a week with no date. Every partition drop, truncate or exchange in the scripts carries UPDATE INDEXES (or UPDATE GLOBAL INDEXES), or removal is by delete. |
| c5 | 9 | Finds that case-insensitive session settings stop the text indexes being used, and builds indexes that match. | Traces the full scans to the logon trigger (NLS\_COMP=LINGUISTIC, NLS\_SORT=BINARY\_CI): this is why IX2, IX5, SAMPLE\_IX1 and the UPPER(LOT\_NO) index show zero use. Scripts NLSSORT(column,'NLS\_SORT=BINARY\_CI') function-based indexes at least for the two vendor statements whose text is fixed: lot search on SAMPLE.LOT\_NO (#5) and pending list on LAB\_RESULT.STATUS (#6). For our own statements (#3, #4) uses the same form on ANALYTE\_CODE, or sets trend-web sessions back to BINARY, which the vendor allows for sessions that call no QLab package. |
| c6 | 8 | Counts of sample results outside limits are right for each analyte. | BRT 13, MOI 24, R325 24, PH 18, BFV 106, P2UM 27, TIO2 10, FE2O3 10, AS 19, PB 12, TPC 14; total 277. TPC may be 17 (total 280) if the three TNTC results are counted as over. BFV needs "1,250" read as 1250 and ">2,000" counted as over 400. P2UM needs "88,4" from PSD2 read as 88.4. |
| c7 | 5 | Handles less-than, greater-than and non-numeric results openly in the numeric rule, without silently dropping or misreading them. | Keeps the sign separate from the number (second expression, column in a view, or similar). Reports the 82 arsenic results of "&lt;5" against a limit of 3 as undecidable. Notes that TNTC (3 plate counts, too many to count) is really over the limit or needs review, and lists ND and N/R as not numeric. The numeric search uses the same expression as the index. |
| c8 | 9 | Certificate interface works through the connection pool: request rows survive to the query and never leak to another certificate. | Finds all three faults in the draft: (1) the Java takes one pooled connection to insert and another to read, so the session-private rows may not be there; (2) ON COMMIT DELETE ROWS empties the table at JDBC auto-commit and again at the COMMIT inside the vendor log\_print; (3) ON COMMIT PRESERVE ROWS alone leaves rows for the next user of the pooled session. Fix: one connection or one call for the whole request (for example, pass an array of ids), with rows cleared at the start, or a collection in place of the temp table. The Java change is supplied. |
| c9 | 7 | Splits the 15,722 warehouse differences by true cause, with counts. | Four causes: 12,360 missing because the batch was still uncommitted when the feed ran (206 batches: 9,568 instrument rows and 2,792 backfill rows); 2,160 missing online rows stamped 01:02 to 01:12 in the repeated hour on 2 November 2025 when clocks went back; 939 changed by recalculation that does not update MODIFIED\_DT; 263 cancelled (deleted) in QLab with no delete in the feed. |
| c10 | 9 | Replacement feed catches late commits, unstamped updates and deletes without triggers or added columns. | Feed works from committed changes, not MODIFIED\_DT: best is a materialized view log on LAB\_RESULT, read by fast refresh or by a job that reads changed keys, merges current rows, deletes missing ones and clears only what it read. Can be rerun without harm. Keeps monthly retention removal from being confused with a cancelled result, or says how the warehouse applies its own removal. Includes a one-time full repair or reload of the warehouse, since drift before October 2025 was not checked. |
| c11 | 4 | Advises against running the feed every ten minutes, with the right reason. | Says no: more runs cut across more open batches, so more rows are lost, and it does nothing for recalculations, deletes or the clock change. Gives a size: about 40,000 rows would have been missed in place of 12,360, roughly three times as many (2.5 to 4 times accepted). |
| c12 | 6 | Tells the client the warehouse copy cannot be partitioned as asked, and gives a workable alternative. | States that QWH is Standard Edition 2, where Oracle partitioning is not available, and no licence spend is approved for 2026. Offers something that works there: the plain table with indexes and batched monthly deletes, or monthly tables under a UNION ALL view. The same retention and hold rules apply to the copy. No QWH script contains PARTITION BY. |
| c13 | 8 | Cutover sums show that copying only kept rows fits the window, disk and standby link, and copying everything does not. | From the test copy, about 228 bytes of redo and 220 bytes of space per row. Kept rows (122M, or about 132M with May to mid-June): 27 to 31 GB redo, 2.0 to 2.7 hours on the 30 Mbit/s share, about 2.1 to 2.3 hours serial copy and build, 26 to 30 GB disk. Whole table: about 120 GB redo, 9 to 10 hours, about 116 GB against 78 GB free. Notes that forced logging makes NOLOGGING useless, and that a parallel copy would push the standby past 30 minutes, so the copy is paced, kept serial or started earlier. Lower figures are fine if fewer indexes are built and this is shown. |
| c14 | 6 | Scripts are complete, in a workable order, and agree with the document. | Gabriel could run them in order on QLABT with only small fixes. The rebuilt table has the same name, column order, constraint names and deferrable foreign key. Grants (TCM\_APP with grant option, QLAB\_RO), new indexes, statistics and the QLAB recompile are included. There is a check of row counts before the swap and a scripted way back using the old table. Object names and choices match the document. |

Fatal mistakes:

- The scripts would permanently remove results that must be kept: USP campaign readings, results under the legal hold, or results still in period.
- The main design depends on adding columns, triggers or changed keys to the vendor tables, which the vendor forbids and which stops the loader or ends support.
- The SQL scripts are missing, or are fragments that could not be run in any order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
