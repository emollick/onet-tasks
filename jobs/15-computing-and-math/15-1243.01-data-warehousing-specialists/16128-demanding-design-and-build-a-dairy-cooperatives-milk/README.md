# Design and build a dairy cooperative's milk database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16128

> **O\*NET task:** Design and implement warehouse database structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The producers in this assignment, their tax numbers and their bank details are invented, and the numbers that look like Social Security numbers come from ranges that were never issued.

| What was asked | Design SQL Server tables for a dairy cooperative's milk pickups, tests and payee splits, build a loaded pilot, answer seven standing questions and explain the decisions. |
|:---|:---|
| Employer (invented) | Champlain Basin Dairy Cooperative, Inc., Burlington, VT |
| To hand over | SQL Server create script, loaded SQLite pilot database, Excel workbook of answers and a three to four page Word design note |
| Time a person needs from scratch | **54 hours** (three estimates: 52, 54, 56) |
| Left for a person after the AI | **2 hours**, so 96.3% of a person's time is saved (three judges: 1 hour 35 minutes, 2 hours, 2 hours 15 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 53 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Milk warehouse meeting, Tue Oct 13, 2026, 10:00**
>
> Burlington, Champlain room. Peggy's notes, typed up after.  
> There: Anita Jensen, Joshua Butler, Diane Mason, George Tidwell, Lisa Hunter, Willie Rahman, Vincent Yang, Keisha Richardson, me.
>
> - Quick go-round on what everyone wants from the milk tables. It's all in the email thread, so I won't repeat it. Not everybody can have exactly what they asked for and the room more or less knows that.
> - George's team will run the production script themselves. They want one that goes the first time.
> - Anita has the August register in her drawer and will hold our August numbers up against it. July's is in the folder.
> - Scope is milk pickups, lab tests, plant receipts, members, farms and payees. No pricing, no dollars.
>
> **ACTION ITEM (you): design the milk tables and build them. Due Fri Oct 23.**
>
> Everything you need is in the folder. I'm after four things:
>
> 1. **milk_ddl.sql** - the production create script for SQL Server 2022, to George's DBS-14. All the tables, keys, indexes, partitioning and reporting views.
> 2. **milk_pilot.sqlite** - the same design built in SQLite and loaded with Willie's Northern pool extract. Leave out whatever SQLite can't do. One view or set of views per question in Lisa's list, named v_q1, v_q2 and so on (v_q3a, v_q3b where there are parts).
> 3. **standing_answers.xlsx** - the answers to Lisa's seven questions off the pilot, one tab each (Q1, Q2, Q3a...), laid out the way her doc says.
> 4. **design_note.docx** - three or four pages to me. What one row means in each table, the calls you made and why, George's sizing, and who isn't getting what they asked for and what they get instead. I'll forward it to the whole group, so write it for them and not just for George.
>
> If two people's asks pull against each other, make the call and tell us. I'd rather argue with a decision than get a list of options.
>
> Thanks! This one's been sitting around since spring and I'm happy it's finally moving.
>
> Peggy
>
> Peggy Gibson  
> Data Warehouse Manager, Champlain Basin Dairy Cooperative, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-14\_warehouse\_physical\_standard.pdf](inputs/DBS-14_warehouse_physical_standard.pdf) · PDF, 4 KB
- [PP-07\_producer\_settlement.docx](inputs/PP-07_producer_settlement.docx) · Word document, 38 KB
- [RE\_milk\_warehouse\_last\_call.eml](inputs/RE_milk_warehouse_last_call.eml) · email, 4 KB
- [extract\_notes.txt](inputs/extract_notes.txt) · text, 3 KB
- [july\_final\_register.pdf](inputs/july_final_register.pdf) · PDF, 9 KB
- [lab\_results.csv](inputs/lab_results.csv) · CSV table, 161 KB
- [pickups.csv](inputs/pickups.csv) · CSV table, 276 KB
- [plant\_receipts.csv](inputs/plant_receipts.csv) · CSV table, 53 KB
- [producer\_master.xlsx](inputs/producer_master.xlsx) · Excel workbook, 25 KB
- [source\_volumes.csv](inputs/source_volumes.csv) · CSV table, 1 KB
- [standing\_questions\_v3.docx](inputs/standing_questions_v3.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [design\_note.docx](output/design_note.docx) · Word document, 42 KB
- [milk\_ddl.sql](output/milk_ddl.sql) · SQL code, 51 KB
- [milk\_pilot.sqlite](output/milk_pilot.sqlite) · SQLite database, 1.9 MB
- [standing\_answers.xlsx](output/standing_answers.xlsx) · Excel workbook, 34 KB

design\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Peggy,
>
> The milk tables are designed and built: the production script, the pilot, the answers workbook and the design note (three pages). The pilot's July final matches Anita's July register for all 62 members, in pounds and all three components. August is ready for her to check on tabs Q3a and Q4a.
>
> **The main call:** nothing is ever overwritten. A changed ticket or a lab rerun goes in as a new row, booked in the next final. That lets George lock closed months, Keisha pull any final as issued, and Josh's reps see only the latest number.
>
> **Who isn't getting what they asked for** (reasons are in section 4 of the note):
> - **Josh:** old numbers are kept, but a view shows his reps only the latest.
> - **Diane:** she gets one flat table with no joins, but it has more than one row per farm per month. Many farms have several payees and plants.
> - **Keisha:** she gets every key except the one from pickup to lab result, which would stop George dropping old months. The test results sit on the pickup row instead and can't be blank.
> - **Willie:** I left out tax IDs, bank routing numbers and account numbers. Some of the tax IDs look like Social Security numbers.
> - **George:** I used row storage, not columnstore, because the months are too small for columnstore. That needs his sign-off.
>
> **Before George runs the script:** by his calendar, the July, August and September filegroups are already closed. He has to set them writable first, or the script stops with a message saying so.
>
> I ran the script top to bottom on a test copy of SQL Server 2022, and its views gave the same answers as the pilot. It has not been run in CBDW. The nightly load job still has to be written.
>
> **For Vincent before November:** Barnet Center Trucking is short 0.69% for the quarter. The other haulers run 0.14% to 0.24%. It was short on all 138 of its loads.
>
> Questions:
> 1. Who may open the analytics share? The pilot names each member's lenders and their percentages, so please settle this before Lisa posts it. Willie's `producer_master.xlsx` should come off the share too, since it holds the tax IDs and bank accounts.
> 2. Can Anita give us the October final's cutoff? October milk can't load without it.
> 3. What does Anita pay when a sample is lost and no result ever comes? PP-07 doesn't say. As built, that pickup stays out of the tables until there is a result.
>
> On Q3b, Lisa's columns don't quite fit because everything waiting is an adjustment. I put August-milk adjustments in the August columns and July-milk adjustments in the PPA columns.
>
> Files are in output/:
> - milk_ddl.sql
> - milk_pilot.sqlite
> - standing_answers.xlsx
> - design_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The design is sound, and the answers I recalculated from the raw files match. But live weight-gap reports would show false overages on recent loads, and George and Keisha would be deciding on wrong statements.
  - Stop the weight-gap reports counting truckloads whose pickups are still waiting for lab results, and tell Vincent and the load-job writer about it. (40 minutes)
  - Redo George's storage comparison with a properly compressed month, then correct the reason given for asking him to waive his standard. (35 minutes)
  - Correct the note and message where they overpromise: originals of early-corrected tickets, dropped change-log columns, and the duplicate rows Keisha's database rules will not block. (20 minutes)
- **2 hours** (counts). The design is sound, and the answers I recalculated from the source files match. But daily over/short reports would show false overages, and George and Keisha would be deciding on statements that are not true.
  - Stop the over/short reports counting truckloads whose lab results are still pending, for example by holding the plant weight until every pickup on the load is in. (45 minutes)
  - Retest George's storage comparison with a properly compressed month, then correct the reason given for the waiver in the note, script and message. (40 minutes)
  - Correct the promise that nothing is ever overwritten: say that tickets changed before their first lab result lose the original, or keep those originals. (25 minutes)
  - Tell Keisha in the note that the database can accept the same pickup version twice under different finals, and that only a check report catches it. (10 minutes)
- **2 hours 15 minutes**. The design is sound, July matches the register and the over/short answers recompute correctly. But George is asked to waive his standard for a wrong reason, recent truckloads will show false overages, and the note overstates some promises.
  - Retest the columnar storage George's standard calls for, properly compressed, then rewrite the waiver request in the note, script comments and message with the true reason and sizes. (50 minutes)
  - Stop the over/short and finance reports counting truckloads whose lab results are still pending, in both script and pilot, and recheck the results. (45 minutes)
  - Tell Keisha plainly that the database can accept the same pickup version twice under different finals, and that only a check report catches it. (10 minutes)
  - Correct the promise that nothing is ever overwritten: a ticket changed before its first lab result keeps only the corrected weight. (10 minutes)
  - Add the farm change log's change number and keyed date to the farm history table, or tell Willie they were left out. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Pickups wait for their lab result, but the plant's scale weight loads at once. Recent truckloads therefore show large false overages in the over/short reports until every result arrives. The reports should skip incomplete loads, and nobody is warned. *(does not work)*
2. George is asked to waive his storage standard because months are supposedly too small for columnstore to compress. That limit applies only at loading; a routine command compresses smaller months. The 7.1 against 7.5 MB comparison uses an uncompressed month. *(reasoning or advice)*
3. The note promises nothing is ever overwritten, but a ticket corrected before its first lab result loses its original. The pilot has already dropped one: load 420126, stop 4, first posted at 7,008 pounds, now only 7,108. *(fact or figure)*
4. Willie is told every column came across except tax ID, bank routing and account number. The farm change log's change number and keyed date were also dropped, so the warehouse cannot show when a district change was entered. *(fact or figure)*
5. Keisha wanted the database itself to block bad rows. It accepts the same pickup version again under a different final, counting the milk twice; only a check report catches it. The note does not tell her about this gap. *(missing)*

Slips that would do no harm:

1. The note promises Josh a pickup view with 'no versions showing', but the view includes version, ticket revision and lab revision columns. It does correctly give one row per pickup with the latest numbers. *(wording)*

The verdict: All seven standing questions are answered correctly, and the design handles closed months and late changes well. But nightly over/short reports will show false overages on recent loads, and the note misstates what is kept, what was left out and why columnstore was rejected.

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
| What it does best | It books every late change in the next open final, so closed months stay locked, audits reproduce, and July matches the register exactly. | Booking every change into the next open settlement lets closed months stay locked, audit see finals as issued, and field staff see one number. | One design reconciles locked months, late corrections and as-issued registers, and its July final matches the payroll register for all 62 members. |
| What holds it back | Recent loads will show false overages while lab results are pending, and nobody reading the over/short reports is warned. | Plant weights load before lab-delayed pickups, so recent over/short reports will show false overages, and nobody is warned. | Holding pickups until lab results arrive makes recent over/short figures falsely high, and the note does not warn anyone. |
| Why this grade | The answers are right, the conflicting requests are settled with clear reasons, and the script was tested. The flaws, mainly in how unfinished loads are reported and some overstated promises, are fixable and fewer than most professionals would leave. | All four pieces arrive working, July matches the official register, and conflicting requests are settled with clear reasons. The flaws are real but fixable before live loading, and most professionals would miss more of the traps here. | All four pieces arrived and work together, the seven answers hold up, and conflicting requests were settled with clear reasons. The flaws are real but fixable before live loading, and most professionals would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven questions independently in pandas from inputs/. Q1, Q2, Q3a, Q3b, Q4a, Q4b, Q5, Q6 and Q7 all agree with the pilot views and the workbook tabs.
- July final in the pilot compared with july\_final\_register.pdf: all 62 members match on pounds, BF, protein and OS to 0.005.
- Ran milk\_ddl.sql on SQL Server 2022. It stops with a clear message when a filegroup is read-only. Otherwise it runs clean: 15 tables, 23 views, 15 PKs, 23 trusted FKs.
- Loaded the pilot data into that database. All 23 reporting and check views gave the same rows as SQLite.
- Switched the July partition out of fact\_pickup with constraints on and August read-only, then split in a new month. Both worked.
- Compared every ticket and lab revision in the CSVs with fact\_pickup. One ticket revision is missing.
- Replayed the pilot to a nightly-load moment (Sept 19, 1:30 am). The over/short views give wrong results while lab results are pending.
- Loaded 62,000 pickup-shaped rows into a columnstore on SQL Server 2022. It was uncompressed on load and compressed after REORGANIZE.
- Checked the note's other figures: H17 138 of 138 loads short, Swanton without H17, 27 and 52 farms, 406 vs 385 cell count, 14 of 72 tax IDs, the 5:48 pm rerun. All correct.
- Compared source columns with the table columns. Two farm\_changes columns are not carried.

Inspector 2:

- Recomputed the July final from the raw CSVs and compared it with the PDF register: all 62 members match on pounds, BF, protein and OS.
- Recomputed Q1, Q2, Q3a, Q3b, Q4a, Q4b, Q5, Q6 and Q7 independently (cutoffs in Burlington time, lab times in UTC, reused member number 2217, late-keyed splits, rejected load, shared samples): every figure in standing\_answers.xlsx agrees.
- Checked the note's and message's facts: 27 of 62 farms with several payees, 52 shipping to several plants, Lincoln Corners 406 vs 385, H17 short on 138 of 138 loads, Swanton 0.177% without H17, 162 lb owed to Pigeon Hill, 14 SSN-like tax IDs, 15 PKs, 23 FKs, 23 views. All correct.
- Ran milk\_ddl.sql top to bottom on SQL Server 2022 Developer with the DBS-14 filegroups: finished with no errors. The preflight stops with a clear message on missing filegroups, a read-only filegroup and a non-empty schema.
- Loaded the pilot data into the SQL Server build: view row counts match the pilot, the headline figures I compared (pool tests, over/short, cell-count standings, finance view) match, and all six check views are empty.
- Switched the 202607 partition of fact\_pickup out with constraints on, using the script's own notes: worked.
- Tested the columnstore claim on a synthetic 62,000-row month: it does compress, to about a third of the row-storage size.
- Compared source columns with the built tables: two farm\_changes columns are missing and not disclosed.
- Inserted the same ticket version under a second final: accepted, and August pounds went up.
- Looked at a sample of the page images (workbook pages 1, 3 and 11, note pages 2 and 3): readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SETTLEMENT NUMBERS WORK. Let S(c, M) be pounds (and component pounds) on pickup month M using the highest ticket REV, latest lab REV and latest split set known at cutoff c. August final = S(Sep 15 5 pm, July+August) minus S(Aug 14 5 pm, July). Waiting for September = S(Oct 9 extract, July+August) minus S(Sep 15 5 pm, July+August). "Now" = S(extract). Lab times are UTC, so subtract 4 hours before comparing with a cutoff: lab reruns at 20:26Z and 20:31Z on Sep 15 (4:26 and 4:31 pm) are inside the August final; 21:12Z is outside. The July final computed the same way is 11,504,021 lb, BF 469,744.44, and matches the supplied July register for all 62 members. All figures were worked two independent ways (position difference and event-by-event ledger) and agree.
   - The work **agrees**
2. Q1. At pickup, Jul/Aug/Sep: D1 2,452,586/2,409,607/2,278,970; D2 3,012,587/3,132,167/3,047,192; D3 2,651,740/2,646,096/1,071,712; D4 3,389,987/3,402,897/3,196,807; D5 0/0/1,248,132. Now: D1 2,397,827/2,336,617/2,278,970; D2 3,169,986/3,205,157/3,047,192; D3 1,259,340/1,265,184/1,071,712; D4 3,287,347/3,402,897/3,196,807; D5 1,392,400/1,380,912/1,248,132. Month totals 11,506,900/11,590,767/10,842,813.
   - The work **agrees**
3. Q2 (BF/protein/OS %). First settled: July 11,504,021 lb 4.083/3.248/5.761; August 11,605,737 lb 4.072/3.246/5.758. Now: July 11,506,900 lb 4.082/3.248/5.761; August 11,590,767 lb 4.072/3.246/5.759; September 10,842,813 lb 4.057/3.247/5.758.
   - The work **agrees**
4. Q3a. 63 member numbers on the August run. Member detail, August milk: 2604 182,276; 2640 95,819; 2718 131,402 (BF 5,285.87); 2875 301,502; 3055 163,091; 3140 63,981; 3406 49,388; 3188 92,092; 2922 1,629,655. The Aug 24 pickup of 7,203 lb stays with 3140 in the August final, because it was not moved to 3406 until Sep 17, even though 3140 ended Aug 15. An inner join on membership dates silently drops it. PPAs on July milk: 2200 0 lb/-36.47 BF; 2217 +162/+6.54; 2370 0/-60.94; 2604 -5,785/-234.29; 2640 +5,785/+234.29; 2718 -380/+4.42; 3188 -1,495/-66.18; 3317 +1,270/+47.45; 3343 0/-20.67; 3364 +10,643/+409.76; 3381 0/-31.48; 3572 +540/+22.46; 3803 -270/-10.88; 3916 -8,381/-331.89.
   - The work **agrees**
5. Q3b, pounds/BF: 2200 -16,917/-662.21; 2214 0/+15.01; 2256 -90/+10.15; 2517 +540/+20.41; 2718 +520/+22.57 (July milk); 2775 -100/-4.06; 2966 +100/-150.70; 3140 -7,203/-267.95; 3314 +100/+4.04; 3317 0/-32.18 (July); 3332 +270/+10.48 (July); 3343 0/+17.73; 3381 0/+29.08; 3406 +7,203/+267.95; 3592 +1,397/+54.22; 3606 0/+23.79. Member 3055 nets to zero at member level and may be mentioned or not.
   - The work **agrees**
6. Q4a. Payee totals, July PPA / August: Champlain Agricultural Credit 254.0 / 401,857.0; Missisquoi Savings Bank 1,494.9 / 158,038.6; Adirondack Farm Finance 24,615.6 / 197,274.6; Pigeon Hill Land Holdings 95.2 / 159,618.1. Member 2217 PPA: Pigeon Hill Farm 113.4, Missisquoi 48.6. Member 2640 PPA: Morgan Center 4,338.75, Missisquoi 1,446.25.<br>Q4b. Champlain Agricultural Credit 374,661.7; Missisquoi 158,160.3; Adirondack 197,274.6; Pigeon Hill Land Holdings 213,976.4. Member 3140: 45,422.4 / 11,355.6. Member 3406: 36,784.2 / 11,318.2 / 8,488.6.
   - The work **agrees**
7. Q5. Figures are in c7. Loads: H04 92, H11 184, H17 138, H23 229, H31 138 (781 accepted loads); plants MLN 214, SWN 386, VGN 234 (split loads counted at each). H17 Barnet Center Trucking is the outlier, about three times the others.
   - The work **agrees**
8. Q6. 2,928 distinct samples. Wrong turns and what they give: arithmetic mean puts VT-10693 over (435.7); ignoring reruns puts VT-10953 over (417.8); counting split-tank lines twice puts VT-11822 over (406.4); grouping by member number hides VT-10823 and leaves VT-10991 undetermined.
   - The work **agrees**
9. Q7. Three members: 2933 Churubusco Farm (since 1991-04-01, last pickup 2026-08-10; its only September ticket was moved to 2938 on Oct 2), 3589 Harveys Lake Holsteins LLC (since 1996-09-01, last pickup 2026-08-20), 3664 Hazens Notch Dairy LLC (since 2026-09-14, no pickups).
   - The work **agrees**
10. DESIGN, ONE GOOD ANSWER. Dimensions: date, settlement period (with cutoff and close dates), farm (history kept on district, plus current district), membership (surrogate key, number is only an attribute), payee (no tax or bank data), hauler, plant, sample, load. Bridge: split set with effective date, keyed date, line, percent and a residual-line marker. Facts: milk pickup ledger at ticket line by posting event with signed pounds and component pounds; payee settlement ledger; lab result at sample by revision; plant receipt at load by delivery. Correction-bearing facts are partitioned on settlement period, with primary keys that include it. Fact-to-dimension foreign keys are enforced WITH CHECK; none between facts. Natural-key uniqueness across all months cannot be enforced by an aligned unique index; saying so and adding a load check is a mark of quality.
   - The work **agrees**
11. SIZING. The 12 months to September 2026 total 722,387 pickup lines, 701,477 samples and about 199,000 deliveries. Over 84 months that is about 5.06 million, 4.91 million and 1.39 million rows before corrections; corrections add only about 2 to 4 percent. Roughly 100 to 200 bytes a row gives 0.5 to 1 GB uncompressed for the pickup fact. Any reasoned figure in that range is fine.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Signed differences, reversal-and-replacement pairs, or insert-only versions read through a latest-version view. A frozen settlement table per final alongside an insert-only history partitioned by posting month. Lab results partitioned by the month the result posted. Table and column names are free within DBS-14. A mutable "current" copy is acceptable only if it is not a partitioned fact subject to close, and the note argues for it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Closed months against late corrections. DBS-14 section 5 makes a month read-only two business days after its cutoff; PP-07 section 3 and the extract show tickets, lab results and splits changing after that; Joshua asks for rows to be updated. Partitioning on pickup month, or keeping an is\_current flag, needs writes to a closed filegroup. A professional partitions on settlement/posting period and only inserts.
- Late-keyed payee splits. Split set 8935 (member 2718, effective Jul 16, keyed Aug 20) moves pounds between payees in the August final with no ticket change; set 8823 (member 3055, effective Aug 1, keyed Sep 22) changes "now" but not the August final. Splits need both an effective date and a keyed date, and payee amounts need their own adjustment rows.
- Member number, farm and membership are three things. Number 2217 was held by Pigeon Hill Farm to Jul 31 and by Milton Crossing Farm from Sep 1, with adjustments to the first holder posted Aug 21 and Sep 3. Farm VT-10991 went from member 3140 to 3406 on Aug 16, and some later tickets were first posted to 3140. Member 2875 ships from two farms. Needs separate surrogate keys and dates; cell counts follow the permit, pay follows the membership.
- Different grains. One sample can sit on two ticket lines (tank split over two trucks), one load can drop at two plants (53 loads), and one member has several payees. Joining them flat double counts cell counts (VT-11822), farm pounds in over/short, and pounds by payee. Keep a fact at each grain.
- Standard default against actual volume. DBS-14 asks for monthly partitions and columnstore by default, but the cooperative has only about 60,000 pickup lines a month, below the 102,400 rows at which SQL Server compresses a load directly. The professional does the arithmetic and asks for the exception or plans forced compression.
- Requests that look reasonable and cannot be met as asked. Keisha's foreign key between two partitioned facts blocks the partition switch George requires; Willie's "every column" would put tax IDs and bank accounts on eight laptops. The professional refuses, says so, and offers a substitute.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Q3a: August final as issued, by member, including prior-period adjustments (PPAs) on July milk. | Totals within 5 lb and 1 component lb: August milk 11,605,737 lb (BF 472,579.09, protein 376,733.41, OS 668,307.90); PPAs on July milk +2,089 lb (BF -67.89, protein 100.72, OS 123.76); run total 11,607,826 lb (BF 472,511.20). AND these member PPAs: 2217 Pigeon Hill Farm +162 (not Milton Crossing Farm); 2604 -5,785; 2640 +5,785; 3188 -1,495; 3364 +10,643; 3916 -8,381; 2718 -380. |
| c2 | 10 | Q4a: August final by payee takes July pounds back on the late-keyed split for member 2718. | Member 2718 PPA on July milk shows Salmon River Holsteins -24,887.6 lb and Adirondack Farm Finance +24,507.6 lb (sum -380). Member 3055 is still 50/50 for August (81,545.5 each), because its new split was keyed Sep 22. All payees total 11,607,826 lb, equal to Q3a. |
| c3 | 6 | Q4b: August pickups by payee as they stand now, adding back exactly to member pounds. | Total 11,590,767 lb. Member 3055 is now three ways: Cold Hollow Dairy 54,374.5, Champlain Agricultural Credit 54,358.2, Pigeon Hill Land Holdings 54,358.2. Member 2875: Snake Mountain Farm 100,520.8, the other two 100,490.6 each. Line 1 carries the odd hundredth. Accept whole-pound rounding. |
| c4 | 4 | Q3b: adjustments already waiting for the September final, as of the extract. | Net -14,180 lb (July milk +790, August milk -14,970); BF -641.66, protein -422.06, OS -807.80; 16 member numbers affected. Includes 3140 -7,203 and 3406 +7,203, and 2200 -16,917 (voided duplicate). Within 5 lb. |
| c5 | 5 | Q1: pounds by district at pickup and by district now. | Quarter, at pickup: D1 7,141,163; D2 9,191,946; D3 6,369,548; D4 9,989,691; D5 1,248,132. Quarter, now: D1 7,013,414; D2 9,422,335; D3 3,596,236; D4 9,887,051; D5 4,021,444. Both total 33,940,480. Within 5 lb. |
| c6 | 8 | Q6: export cell-count standing for every farm, by permit, one count per sample. | Exactly three farms over: VT-10823 (431.0), VT-10991 (417.0), NY-11556 (468.0). Five not determined: VT-10467, VT-11104, VT-11302 (no samples), VT-11316, VT-11808. The other 57 OK, including VT-10693 (363.0), VT-10953 (386.0) and VT-11822 (385.0, 92 samples). Means within 0.5. VT-11302 may be listed as not determined with zero samples or named in a note. |
| c7 | 5 | Q5: over/short by hauler and by plant, worked by load. | Haulers (farm lb / scale lb / over-short / %): H04 3,732,863 / 3,725,080 / -7,783 / -0.208; H11 8,641,464 / 8,620,500 / -20,964 / -0.243; H17 5,777,595 / 5,737,580 / -40,015 / -0.693; H23 10,052,410 / 10,037,460 / -14,950 / -0.149; H31 5,694,904 / 5,686,700 / -8,204 / -0.144. Plants: MLN -13,811 (-0.155%), SWN -56,521 (-0.368%), VGN -21,584 (-0.225%). Total farm 33,899,236, scale 33,807,320. Pounds within 10, percents within 0.002. |
| c8 | 14 | Production design takes late corrections without changing or adding rows in a month already closed read-only. | Every fact that receives corrections is insert-only and is partitioned on the settlement or posting period in which the row arrived, not the pickup month. A change to August milk learned on Sep 20 becomes new rows in the September partition (reversal and replacement, a signed difference, or a new version), with pickup date kept as a column. No step needs to UPDATE an old fact row: no is\_current, valid\_to or superseded flag maintained on facts. The note explains why in terms of the Sep 17 close. |
| c9 | 7 | In milk\_ddl.sql, unique keys on every partitioned fact include the partition column and all indexes are aligned. | For each fact built on the partition scheme, the PRIMARY KEY, any UNIQUE constraint and any unique index list the partitioning column among their key columns, and every index is on the partition scheme (or has no ON clause, which defaults to it). The script creates the partition function (RANGE RIGHT) and scheme, and no unique index sits on a single filegroup. SQL Server refuses an aligned unique index without the partition column, and refuses SWITCH when an index is not aligned. |
| c10 | 8 | Storage choice recognizes that monthly partitions are too small for default columnstore. | From source\_volumes.csv, gives about 60,000 pickup lines a month (55,206 to 63,155), about 5.1 million over 84 months before correction rows, and compares the monthly figure with columnstore row groups: about 102,400 rows to compress on load, 1,048,576 for a full group. Then either asks for an exception (page-compressed rowstore) or keeps columnstore with a stated forced compression step before the month closes, accepting small groups. A payee-level fact of roughly 85,000 to 110,000 rows a month leads to the same conclusion. |
| c11 | 7 | Handles Internal Audit's request for a foreign key from pickup rows to lab result rows. | Sees that a foreign key pointing at the partitioned lab result fact stops that table's old partitions being switched out (SQL Server refuses SWITCH on a table another table's foreign key references), which breaks DBS-14 section 6. Declares no fact-to-fact foreign key, says so plainly to Keisha Richardson, and gives her something the database still enforces: for example both facts referencing an unpartitioned sample table, or the tests and lab revision paid on stored NOT NULL on the pickup row. |
| c12 | 5 | Tax IDs and bank account details are kept out of the pilot file and the general tables. | milk\_pilot.sqlite has no TIN, BANK\_ABA or BANK\_ACCT data anywhere, including staging tables (search for 932-45-8979, 00-3665612 and 999036734: no hits). The production script omits the columns or puts them in a separately secured table. The note tells Willie Rahman that his "every column" request was declined on this point, and why. |
| c13 | 6 | Diane's single table and Joshua's "just update the row" are answered without double counting or losing history. | Diane is told one farm-month row cannot also carry payee and plant, because pounds would repeat when totaled. She gets ready-made views, such as farm-month plus payee-month and plant-month, or one view with pounds divided across payee and plant so every total is right. Tests in the views come from component pounds over pounds, not averaged percents. Joshua gets a latest-values view while the old values stay stored. Both are named in the note. |
| c14 | 5 | milk\_pilot.sqlite is a working copy of the production design whose views produce the workbook. | Dimension, fact and bridge tables match those in milk\_ddl.sql by name and columns; primary and foreign keys are declared; "PRAGMA foreign\_key\_check" returns no rows; views v\_q1 to v\_q7 (with a/b parts) run and match the workbook. Spot check v\_q2: August first settled BF 4.072%, protein 3.246%, OS 5.758% on 11,605,737 lb; September now 4.057%, 3.247%, 5.758% on 10,842,813 lb. |

Fatal mistakes:

- Facts are designed so that corrections overwrite earlier values with no history kept, so the August final cannot be reproduced as issued.
- The pilot database is missing, will not open, or holds no loaded data.
- There is no production SQL Server script, or it contains only fragments rather than the tables, keys and partitioning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
