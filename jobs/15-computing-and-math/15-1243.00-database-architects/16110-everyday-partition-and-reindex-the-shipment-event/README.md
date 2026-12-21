# Partition and reindex the shipment event table

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16110

> **O\*NET task:** Design database applications, such as interfaces, data transfer mechanisms, global temporary tables, data partitions, and function-based indexes to enable efficient access of the generic database structure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write Oracle scripts and a design sheet that partition a 278-million-row freight event table, fix its indexes, and replace a work table with a temporary one. |
|:---|:---|
| Employer (invented) | Sheyenne Valley Freight Lines, Fargo, ND |
| To hand over | Deploy and backout SQL scripts and a 2-3 page Word design sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **50 minutes**, so 95.8% of a person's time is saved (three judges: 45 minutes, 50 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Cole  
> **To:** Ethan Arnold  
> **Date:** Monday, August 17, 2026, 8:52 AM  
> **Subject:** FW: SHIPMENT_EVENT, slow lookups and the purge
>
> Ethan,
>
> Please take this one. I need the physical design and scripts for SHIPMENT_EVENT by end of day Wednesday. Homer will run them in FRTTST on Thursday, and the production change is September 13 (CHG0048817).
>
> Please send:
>
> 1. Deploy script or numbered set (.sql): partitions, indexes, a temporary table in place of WRK_TERM_BOARD, the new purge, and the package changes that go with them.
> 2. Backout script (.sql).
> 3. Design sheet (.docx), two to three pages. Section 8 of DBS-014 lists what goes in it. The design review reads the sheet, not the code.
>
> We can't change LoadPoint's SQL. We can change anything in our own packages, but keep the procedure names and parameters, because the router and the dock board client aren't being rebuilt.
>
> Agnieszka
>
> ---
>
> **From:** Homer Nguyen  
> **To:** Agnieszka Cole  
> **Date:** Saturday, August 15, 2026, 7:10 AM  
> **Subject:** SHIPMENT_EVENT, slow lookups and the purge
>
> Agnieszka,
>
> Three problems, one table:
>
> - Since LoadPoint 8.2 went in on July 11, a portal trace takes 12 seconds and a customer reference search nearly 40.
> - The terminals want the dock board every 5 minutes. A refresh takes about 85 seconds, so we hold them to once an hour.
> - The March 1 purge ran 19 hours. I turned it off, and we are now past the retention schedule.
>
> I'd like the table partitioned so the purge becomes a drop. EVT_DATA and EVT_IDX are created and empty.
>
> The window is Sunday, September 13, 1 to 7 a.m. Handhelds and the portal stay up, so the table has to keep taking inserts.
>
> Attached: current DDL, our two packages, statistics and top SQL, some sample rows, DBS-014 and the retention schedule.
>
> Homer Nguyen  
> Lead DBA, Sheyenne Valley Freight Lines, Fargo

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-014\_Oracle\_Physical\_Design\_Standard.docx](inputs/DBS-014_Oracle_Physical_Design_Standard.docx) · Word document, 40 KB
- [Records\_Retention\_Schedule\_Operations.pdf](inputs/Records_Retention_Schedule_Operations.pdf) · PDF, 3 KB
- [ops\_packages.sql](inputs/ops_packages.sql) · SQL code, 4 KB
- [shipment\_event\_ddl.sql](inputs/shipment_event_ddl.sql) · SQL code, 4 KB
- [shipment\_event\_sample.csv](inputs/shipment_event_sample.csv) · CSV table, 59 KB
- [shipment\_event\_stats.xlsx](inputs/shipment_event_stats.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0048817\_01\_precheck.sql](output/CHG0048817_01_precheck.sql) · SQL code, 8 KB
- [CHG0048817\_02\_partition.sql](output/CHG0048817_02_partition.sql) · SQL code, 7 KB
- [CHG0048817\_03\_purge\_indexes.sql](output/CHG0048817_03_purge_indexes.sql) · SQL code, 7 KB
- [CHG0048817\_04\_packages.sql](output/CHG0048817_04_packages.sql) · SQL code, 11 KB
- [CHG0048817\_05\_checks.sql](output/CHG0048817_05_checks.sql) · SQL code, 12 KB
- [CHG0048817\_06\_test\_FRTTST.sql](output/CHG0048817_06_test_FRTTST.sql) · SQL code, 8 KB
- [CHG0048817\_90\_backout.sql](output/CHG0048817_90_backout.sql) · SQL code, 20 KB
- [CHG0048817\_design\_sheet.docx](output/CHG0048817_design_sheet.docx) · Word document, 43 KB

CHG0048817\_design\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG0048817_design_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHG0048817_design_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the numbered deploy scripts, the backout and the design sheet (three pages) for SHIPMENT_EVENT. I had no Oracle here, so none of the scripts has been run or compiled. Homer's run on Thursday is the first real test.
>
> I did check the rewritten dock board and router queries in PostgreSQL, on Homer's sample rows plus generated data. They returned the same rows as the old ones.
>
> **Design**
> - **Partitions:** the table gets one partition per month of EVENT_DTM, converted online. The first purge removes March to August 2024: 56.2 million rows, leaving about 221 million.
> - **Indexes:** six are dropped and six added, for a total of eight, which is the DBS-014 limit. By the DBS-014 formula they take 26 GB, against 37.8 GB today.
> - **Portal and dock board:** neither scans the whole table any more. My estimates are about 20 buffer gets for a portal search and 10,000 for a dock board refresh, against millions today. Homer's timings will show whether the terminals can go to 5 minutes.
>
> **For Homer on Thursday**
> - Run 01 to 05, then 06 (tests, FRTTST only), then 90 (the backout).
> - FRTTST needs EVT_DATA and EVT_IDX; script 01 stops if they are missing.
> - The first partition will be P_202407 in August and P_202408 in September. The scripts work out the cutoff from the run date.
>
> **Before September 13**
> - **Deleted rows do not come back.** Script 03 removes them, and the backout does not restore them. Someone should first confirm that March to August 2024 is in the warehouse copy.
> - **Hold the 02:15 warehouse extract that night.** Run it later the same Sunday, after script 05.
> - **Recycle the dock board client's connection pool after script 04.** Otherwise old connections get one error each.
> - **Keep the freed space in OPS_DATA and OPS_IDX.** The backout needs it. I proposed keeping it until October 2.
>
> **Questions**
> 1. Does any quarterly or yearly job look up by terminal, customer reference or event type? I dropped those three indexes because they show no use, but the counts only go back to July 11.
> 2. Does LoadPoint send the trailer history dates as DATE? If it sends TIMESTAMP, that screen will search all 26 partitions. Script 01 is read-only and will show this if Homer runs it in FRTPRD.
> 3. Is 04:00 the right time to give up on the conversion? That is my placeholder until Thursday's timings are in.
>
> I put you down as author and dated everything August 19.
>
> Files are in /work/output:
> - CHG0048817_01_precheck.sql
> - CHG0048817_02_partition.sql
> - CHG0048817_03_purge_indexes.sql
> - CHG0048817_04_packages.sql
> - CHG0048817_05_checks.sql
> - CHG0048817_06_test_FRTTST.sql
> - CHG0048817_90_backout.sql
> - CHG0048817_design_sheet.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 1 | 1 |
| Without it | 55 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The design and deployment scripts are sound and complete. But the undo script refuses to run just after the table is converted, the likeliest moment to need it, and the planned test would not reveal that.
  - Make the undo script work right after the table conversion, by first moving two indexes to the empty storage area, then test it there and correct the design sheet's promise. (40 minutes)
- **55 minutes** (counts). The design and deployment scripts are sound and ready for testing. But if trouble appears just after the table is converted, the undo script refuses to run, exactly when the overnight team would need it.
  - Make the undo script work straight after the table is converted, by giving it enough index space or using the new storage area, and correct its space check. (45 minutes)
  - Correct the design sheet and script notes on when the undo works and how much free space it needs at each stage. (10 minutes)
- **60 minutes**. The design is sound and answers all three problems. But the undo script would refuse to run just after the main conversion, a likely moment to need it, during a live overnight change. The other faults change nothing.
  - Rework the undo script so it runs right after the table is converted, when index space is short, then retest it from that point and correct the design sheet's space figures. (60 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The backout script and design sheet promise the change can be undone after any step. After the table is converted but before both kept indexes move, only about 28 to 33 GB of index space is free; the script demands 35 and stops. *(does not work)*

Slips that would do no harm:

1. The design sheet says the router's "mark processed" statement is not rewritten. The new package adds the schema name to it, so it will get a new SQL\_ID. How it runs does not change. *(fact or figure)*
2. The test script's header lists the production database and change window as a target. The script is for the test database only, and its own guard refuses to run in production. *(wording)*

The verdict: The partitioning, indexes, package changes and purge are sound, and the design sheet is clear and well reasoned. The serious fault is the backout: it refuses to run just after the table is converted, though the sheet promises it works then.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the hidden traps: appointments stored by booking date, pooled connections, time corrections that cross months, and tight index space during conversion. | It speeds up every slow lookup within the eight-index limit, handles booking dates and pooled connections correctly, and supplies guarded, runnable scripts with real tests. | It catches the traps in the files: appointments booked weeks ahead, pooled connections, tight index space and the eight-index limit, with staged, self-checking scripts. |
| What holds it back | The backout promises to work after any step, but stops for lack of index space if needed just after the table conversion. | The backout is promised after any step, but midway through the change it stops because too little index space is free. | The backout is promised after any step, but stops for lack of index space if needed between the table conversion and the index moves. |
| Why this grade | Everything requested is here, follows the company standard and can be run, with extra prechecks and tests most people would skip. One backout gap midway needs fixing, but it stops safely and loses no data. | It solves all three problems, follows the house standard and catches traps many would miss. The backout gap is real, but the script stops safely, and adding space or finishing the index step gets round it. | It fixes all three problems, follows the house standard and keeps the table live. The backout has a real mid-change gap, but the table keeps working and added space cures it. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The design and deploy scripts are sound and fit the request. But the undo script refuses to run at one likely stopping point, and the planned test only tries it after everything has finished, so nobody would notice beforehand.
  - Make the undo script work when the change stops after script 02 or early in 03, where index space runs short, and correct the design sheet's space figures and promise. (45 minutes)
- **50 minutes** (counts). The design and deployment scripts are sound and honest about being untested. But if the change stops midway, the undo script refuses to run for lack of space, although reviewers are told it works then.
  - Make the undo script work when the change stops after script 02 or early in 03, by freeing index space first, and correct its notes and the design sheet. (50 minutes)
- **60 minutes**. The design and deploy scripts are sound and fit the request. But the undo script refuses to run if the change stops midway, though reviewers are told it works, and Thursday's planned test would not reveal this.
  - Make the undo script work after script 02 or an early stop in 03, by freeing index space first, and correct its space check and the design sheet. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The undo script and design sheet say the change can be reversed after any of scripts 02 to 04. After script 02, or a early stop in 03, only about 28 GB of index space is free, so its own 35 GB check stops it. *(does not work)*

Slips that would do no harm:

1. The header of the test-only script lists the production database and the September 13 window as a target. It should name only the test database; a built-in check stops it running anywhere else. *(wording)*

The verdict: The design is sound and complete: monthly partitions, eight well-chosen indexes, a correct temporary table and a fast purge. The serious flaw is the undo script, which would refuse to run if the change stopped midway, though the sheet promises it works then.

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
| What it does best | It solves all three problems within the house rules and catches hidden traps, such as appointments booked weeks ahead and event dates corrected across months. | It catches the traps in the files: booking dates on appointments, pooled connections, time corrections across months, the index limit and tight disk space. | It catches the traps in the files: appointments dated by booking, pooled connections, tight index space and rows that change month. |
| What holds it back | The backout is said to work after any step, but straight after partitioning its own space check would stop it. | The backout is promised after any script, but its own space check stops it after script 02 or an early failure in 03. | The undo script is promised to work after any step, but its own space check stops it after script 02 or an early halt in 03. |
| Why this grade | Complete, careful scripts and a clear three-page sheet, with checks most people would leave out. The undo script fails at one stage, but it stops safely with a clear message, and Thursday's test comes before production. | A complete, well-reasoned set that fixes all three problems and is honest that nothing was run in Oracle. The undo script fails at one mid-change stage, but the table still works then and more space fixes it. | The design fixes all three problems, follows the company standard and comes with careful checks and tests. The undo script's false promise partway through is a real gap, but it stops safely and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed row counts from the stats workbook: 56,240,082 removed, 221,326,283 kept, 37,503,405 for March to June 2024, about 231 million by September 13, 26 partitions. All agree.
- Recomputed all index sizes with the DBS-014 section 7 formula (14 bytes for global, 10 for local): 4.81, 4.65, 4.65, under 0.01, 0.96, 5.73, 5.04, 0.16, total 26.0 GB. All agree, and so does today's 37.8 GB.
- Worked out free space in OPS\_IDX after each script and compared it with the backout's 35 GB gate: 27.9 GB after 02, 38.4 after 03, 46.8 after 04. The gate fails after 02, and after a 03 that stops before its rebuild step.
- Compared the backout's package bodies with inputs/ops\_packages.sql: the code is the same.
- Traced the rewritten router and dock board queries against the originals: same rows, given the 45-day appointment limit. The CASE expressions match the index definitions.
- Checked the 16 APPT rows in the sample: booked 2 to 6 days ahead, all inside the 46-day look-back.
- Checked the retention cutoff, the first-partition name and the purge logic for August, September and October run dates: correct. Oracle 19c documentation confirms the highest range partition cannot be dropped.
- Read the Oracle syntax, dictionary views, pooled-connection handling and the test script by eye. No Oracle was available to run them.
- Looked at all three design sheet pages: legible, three pages, and every DBS-014 section 8 item is present.

Inspector 2:

- Nothing was run in Oracle, because none was available here. All scripts were checked by reading them and against the Oracle 19c documentation.
- Row counts recalculated from the statistics workbook: total 277,566,365; removed (March to August 2024) 56,240,082; kept 221,326,283; March to June 37,503,405; about 231 million by September 13. All match the sheet.
- Retention cutoff worked out from OPS-114 for a September 13 run, an August 20 test run and the October 1 purge: P\_202408, P\_202407, and September 2024 dropped. All match.
- Index sizes recalculated with the DBS-014 section 7 formula: 4.81, 4.65, 4.65, 0.96, 5.73, 5.04 and 0.16 GB, total 26.0. They match, and today's 37.8 GB matches the segments sheet.
- Space and partition figures checked: 26 partitions at go-live, 1.3 to 1.6 GB a month, about 73 and 47 GB free for the backout, about 19 GB for the index copies in script 02, about 90 GB of redo. All hold.
- All 15 workload SQL\_IDs traced to an access path. Each LoadPoint predicate matches its index expression exactly, and the rewritten router and dock board predicates match their index expressions.
- Dock board rewrite compared with the original: same grouping, same latest-event logic and same output columns. The 46-day look-back covers the 45-day booking limit. The sample's active appointments were booked 1 to 6 days ahead.
- Temporary table checked: PRESERVE ROWS is needed because BUILD\_BOARD commits before OPEN\_BOARD, and the clear-and-commit at the start handles pooled connections.
- Purge logic checked: it finds partitions by HIGH\_VALUE, drops interval partitions and empties the first range partition. The 19c documentation confirms the highest range partition cannot be dropped.
- Online conversion syntax and the result for non-prefixed indexes checked against the 19c documentation. Both are correct.
- Backout traced after a cancelled 02, a finished 02, a partial 03 and a finished 04. It restores the eight indexes, constraints, grants, comments, packages and WRK\_TERM\_BOARD and keeps rows written since the deploy.
- Package names, procedure names and parameters are unchanged, because only the package bodies are replaced.
- SQL\*Plus hazards searched for (stray ampersands, line-continuation hyphens, non-ASCII characters). None found.
- Design sheet checked against the DBS-014 section 8 list: all seven items are present, it is three pages, and the page images are readable with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Partition SHIPMENT\_EVENT by RANGE on EVENT\_DTM with a one-month INTERVAL. 42.4 GB over 277,566,365 rows gives about 9.4M rows and 1.4-1.5 GB a month, inside the 0.5-10 GB rule. At the September 13, 2026 go-live there are 25 live partitions (September 2024 to September 2026), plus an empty or boundary first partition if the script keeps one. ENABLE ROW MOVEMENT is needed because LoadPoint statement 9xg4b2kdw7tpu updates EVENT\_DTM.
   - The work **agrees**
2. Retention (OPS-114, current month plus 24 full months) gives a cutoff of 2024-09-01 at go-live. March to August 2024 goes: 56,240,082 rows. 221,326,283 rows on the August 15 count stay, and roughly 9-10M more arrive by go-live. A rehearsal in August, if computed from SYSDATE, has a cutoff of 2024-08-01.
   - The work **agrees**
3. Both PRO lookups carry no date and belong to the vendor, so both need a global index: plain PRO\_NBR (3fhz8n0pru5ca, 88,400/day; keep IX\_SHIPMENT\_EVENT\_01) and a function-based index on exactly REPLACE(UPPER(PRO\_NBR),'-','') (7kq2m9xw4vd1t, 2,340/day). Local indexes would be probed in about 25 partitions each time. The primary key on EVENT\_ID is also global, because it lacks the partition key and may not be changed.
   - The work **agrees**
4. Local indexes: UPPER(CUST\_REF\_NBR) as a function-based index (b5w1yt6gj93kx, prunes to 4 partitions or so for 90 days), (TRAILER\_NBR, EVENT\_DTM) for 0mv7c4rzq8s2n, and TERMINAL\_CD with EVENT\_DTM for the dock board 5hj0w7zs3yk9r. The board's TRUNC(event\_dtm) = :d must become event\_dtm >= :d AND event\_dtm &lt; :d + 1 to prune and use the index cleanly.
   - The work **agrees**
5. Our own statements get small expression indexes with matching package rewrites. Router queue: for example CASE WHEN process\_flg = 'N' THEN event\_id END, which holds about 1,412 entries (under 1 MB) in place of the 4.3 GB index on PROCESS\_FLG. Appointments: an index over APPT rows only on terminal and SUBSTR(attr\_txt1,1,8), about 8.6M rows before purge and about 0.2 GB; global, or local if the query adds an EVENT\_DTM bound from the 45-day booking limit.
   - The work **agrees**
6. That makes eight indexes including the primary key, the DBS-014 limit. IX\_SHIPMENT\_EVENT\_02, 03, 04, 05, 06 and 07 are dropped or replaced (03, 05 and 07 show no use since July 11; 02 serves only the daily extract and the purge, both covered by partition pruning or drop). By the DBS-014 formula on retained rows the new set is about 25 GB (PK 4.8, two PRO indexes 4.65 each, terminal and date 5.0, trailer and date 4.4, customer reference 1.0, appointments 0.2), against 37.8 GB today. The daily extract av2f7h1wk8p5t and exception report 6cw4v9ysx2zgn need no index and scan one or two partitions.
   - The work **differs, and the work is right**: Same eight indexes. Trailer index is 5.7 GB, not 4.4: EVENT\_DTM is never null, so every row is indexed.
7. WRK\_TERM\_BOARD becomes a global temporary table with ON COMMIT PRESERVE ROWS, without SESSION\_ID. BUILD\_BOARD commits before OPEN\_BOARD reads, so DELETE ROWS would return an empty board. Connections are pooled, so BUILD\_BOARD must clear the table first. Package procedure names and parameters stay the same.
   - The work **agrees**
8. PURGE\_EVENTS finds partitions wholly older than the cutoff by HIGH\_VALUE and drops them with UPDATE INDEXES (or UPDATE GLOBAL INDEXES), on a re-enabled monthly job. The conversion runs online (ALTER TABLE ... MODIFY ... ONLINE or DBMS\_REDEFINITION), since inserts continue through the window. Backout returns the table to unpartitioned form with the original eight indexes and packages and keeps rows written since the deploy, for example by a DBMS\_REDEFINITION back; an ALTER TABLE cannot simply undo partitioning.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16110-everyday](../../../../grader-tests/16110-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
