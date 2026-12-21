# Document the grower settlement data mart

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16129

> **O\*NET task:** Create supporting documentation, such as metadata and diagrams of entity relationships, business processes, and process flow.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The growers in this assignment, their telephone numbers and their bank details are invented.

| What was asked | Produce diagrams, a write-up and a data dictionary describing how a produce distributor's grower settlement data mart works today, for a new analyst and an outside auditor. |
|:---|:---|
| Employer (invented) | Llano Grande Fresh Distributors, McAllen, TX |
| To hand over | Word or PDF documentation (up to 15 pages, with three diagrams) and an Excel data dictionary |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 45) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 20 minutes, 25 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dwight Hernandez <dhernandez@llanograndeproduce.com>  
> **Date:** Tuesday, October 13, 2026, 8:12 AM  
> **Subject:** Docs for the grower settlement mart
>
> Morning,
>
> So Priya's gone as of the 2nd, and the only documentation we have on the grower mart is her guide from 2024. I need a proper set. Take whatever's useful out of the old one, but I want this to describe the mart as it runs today.
>
> Two people are waiting on it. Jin starts building reports off the mart as soon as he has it. Janice Webb, our outside auditor, needs it before fieldwork starts on the 26th. They both get the same copy, and I'd rather not have to sit next to either of them to explain it.
>
> Two files please:
>
> 1. **The documentation, Word or PDF.** In it:
>    - an ERD of the whole mart schema, on one 11x17 page. That's what the plotter prints, and I don't want to tape pages together.
>    - a business process diagram, truck arrival to grower paid
>    - a process flow of the load
>    - whatever write-up goes with those. Jin's and Janice's emails say what they need to get out of it, so make sure it answers them.
>
>    Keep it to 15 pages counting the diagrams. Nobody reads 40.
>
> 2. **A data dictionary in Excel.** Every table and every column in the mart schema, and the two views.
>
> I scripted everything out yesterday: tables and views, the load procs, the Agent jobs, a profile of the data, and the rows for the two lots Janice picked. The PackTrak extract layout, my notes from walking through the process with everybody, and the sample grower statements are in there too.
>
> Don't change anything in the database, we're mid-season and I'm not touching it until we've hired somebody. Just the docs.
>
> If I can have it by next Wednesday, I'll get it over to both of them that afternoon.
>
> Thanks,  
> Dwight
>
> Dwight Hernandez  
> IT & Data Manager, Llano Grande Fresh Distributors  
> McAllen, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GrowerMart\_Guide\_2024.docx](inputs/GrowerMart_Guide_2024.docx) · Word document, 78 KB
- [grower\_statements\_2\_lots.pdf](inputs/grower_statements_2_lots.pdf) · PDF, 44 KB
- [janice\_walkthrough\_request.eml](inputs/janice_walkthrough_request.eml) · email, 2 KB
- [jin\_first\_reports.eml](inputs/jin_first_reports.eml) · email, 1 KB
- [mart\_ddl\_2026-10-12.sql](inputs/mart_ddl_2026-10-12.sql) · SQL code, 14 KB
- [mart\_load\_procs\_2026-10-12.sql](inputs/mart_load_procs_2026-10-12.sql) · SQL code, 21 KB
- [mart\_profile\_2026-10-12.xlsx](inputs/mart_profile_2026-10-12.xlsx) · Excel workbook, 20 KB
- [mart\_rows\_two\_lots.xlsx](inputs/mart_rows_two_lots.xlsx) · Excel workbook, 20 KB
- [packtrak\_extract\_layout.csv](inputs/packtrak_extract_layout.csv) · CSV table, 9 KB
- [sqlagent\_jobs\_2026-10-12.xlsx](inputs/sqlagent_jobs_2026-10-12.xlsx) · Excel workbook, 11 KB
- [walkthrough\_notes.docx](inputs/walkthrough_notes.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Grower\_Mart\_Data\_Dictionary.xlsx](output/Grower_Mart_Data_Dictionary.xlsx) · Excel workbook, 42 KB
- [Grower\_Mart\_Documentation.docx](output/Grower_Mart_Documentation.docx) · Word document, 2.4 MB

Grower\_Mart\_Documentation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Grower_Mart_Documentation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Grower_Mart_Documentation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dwight,
>
> The documentation and the data dictionary are ready. The documentation is a Word file of 13 pages, with the ERD on one 11x17 page. The dictionary covers all 16 tables and both views, 191 columns in total. Nothing in the database was touched.
>
> **Read this before you forward it.** Jin and Janice get the same copy, and it says plainly where the mart is wrong today. I'd show Denise first.
>
> - **Receipts are incomplete.** 3,376 of 24,845 received lots are missing from the receipts table. A March 2025 change meant to drop voided inspections also drops every lot QC didn't inspect. One of Janice's two lots is missing for this reason. Settlements are not affected.
> - **Receipt times are stored in UTC.** Evening trucks carry the next day's date, and 99.4% of lots are marked late. Alexander's late-truck report can't be built from the mart.
> - **The commission % in the view Jin planned to use can be wrong.** It can show the new contract's rate instead of the one charged. The documentation gives him the right source.
> - **Barbara's peso complaint is explained.** The load uses the exchange rate from the banking day before.
> - **The Grower Returns report won't match the ledger by month** when a lot has been restated. Section 6 gives Janice both sets of figures she asked for.
> - **Load failures can go unnoticed.** A failed fact load can still report success, and the failure emails go only to Priya's address. Having someone watch her mailbox would cover the emails without touching the database.
>
> In Janice's two traces, every dollar amount agrees to the statements. The peso amounts don't, and the reason is explained.
>
> **Please check:**
> 1. **Who approves settlements?** Barbara told you Denise signs off on every one. Denise said that since August 1 she approves only those over \$25,000, plus all restatements. I used Denise's version, and both statements fit it.
> 2. **What does Janice mean by "as they stand today"?** I took it as the current amounts for lots first settled in that month. She should confirm.
> 3. **Can you run two lookups?** Nine load runs never finished, and two settlements have a version 3 but no version 2. Your export doesn't show which ones. Sections 4 and 6 say how to find them.
>
> I couldn't run the sample SQL on your server. I checked the main report queries against the rows for the two lots, so Jin should test them before relying on the results. Tax IDs, bank accounts and grower contact details are left out of the dictionary.
>
> Files are in output/:
> - Grower_Mart_Documentation.docx
> - Grower_Mart_Data_Dictionary.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question the analyst and auditor asked, and both traced lots match the statements in dollars. The faults found concern rare load failures, two settlements, a label and diagram details; they don't change today's figures.
- **20 minutes** (counts). The documents answer nearly everything both readers asked, and the dollar traces agree. But the auditor asked what happens when a load fails, and the table wrongly says some lasting errors repair themselves.
  - Correct the failure table and October 5 note: some stock counts, customer names and peso amounts stay wrong after a failed or late load, rather than fixing themselves. (20 minutes)
- **25 minutes**. Diagrams, dictionary, traced lots and report guidance are sound and answer both readers. But the auditor asked what happens when a load fails, and several answers wrongly say it fixes itself. That needs a short correction first.
  - Correct the load-failure table and October 5 note: stock counts, "Unknown" customers and peso amounts saved on a bad night do not repair themselves. (20 minutes)
  - Tell the auditor that, for the two settlements missing version 2, version 3's month may also disagree with the ledger, and why. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The failure table says a failed staging or dimension load fixes itself, and that October 5 gaps were picked up the next night. The nightly inventory snapshot is never rebuilt, so that night's stock count stays wrong, possibly at a month end. *(fact or figure)*
2. The failure table says a failed dimension step is repaired the next night. Shipments to a customer not yet loaded are stored as "Unknown" customer, and no later run corrects them. *(fact or figure)*
3. For two settlements missing version 2, the auditor is told only that version 2's month may not match the ledger. Version 3's month can be off too, because the mart reverses version 1 there instead of version 2. *(reasoning or advice)*

Slips that would do no harm:

1. The failure table says a missed exchange-rate load fixes itself. The rate table catches up, but peso settlements loaded meanwhile keep an even older rate for good. The document does tell readers elsewhere to recalculate pesos. *(fact or figure)*
2. The sample query for sales by grower is said to label untraced repacks "not traced yet". The database will cut the label to "not traced", so a filter on the documented wording finds nothing. Amounts are unaffected. *(does not work)*
3. On the table diagram, overlapping dashed lines merge and look solid, which the legend says means a database-enforced link. Several links from the date and lot tables are not enforced. The small key labels are correct. *(layout or craft)*
4. In the business process diagram, a lot that fails inspection can be repacked, dumped or sold as is, but only repack has an arrow onward. The other two outcomes stop dead. *(layout or craft)*

The verdict: A thorough, accurate set that answers both readers, finds the missing receipts and traces both lots correctly. Its main weakness is the load-failure table, which says some failures repair themselves when they leave permanent errors, notably in nightly inventory.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds where the mart is wrong today, explains why, and gives the auditor and report builder the right tables and filters. | It finds where the mart is wrong today, such as 3,376 missing receipts, and gives Jin and Janice a working alternative for each. | It finds where the mart is wrong today and gives the auditor and the report builder the exact tables, filters and traced amounts they asked for. |
| What holds it back | The load-failure table is too reassuring: some failed loads leave wrong stock counts or "Unknown" customers that no later run corrects. | The failure table overstates self-repair: a failed staging or dimension load can leave a wrong inventory night or an "Unknown" customer for good. | The load failure table wrongly says some failures repair themselves, when that night's inventory count and shipments marked "Unknown" customer stay wrong. |
| Why this grade | Every question from both readers is answered within the page limit, with clear diagrams, a full dictionary and traces matching the statements. It catches faults most would miss. The errors concern rare load failures and two settlements. | It answers every question from the auditor and report builder within 13 pages, and traces both lots to the statements. It also exposes faults most people would miss. The failure-recovery errors are real but narrow and quickly corrected. | Everything requested is there, within the page limit. It answers both readers point by point and uncovers serious faults most people would miss, such as 3,376 missing receipts. The mistakes concern rare load failures and two settlements. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 166 table columns in the dictionary with the DDL and profile (order, type, nullability, % blank, distinct, min/max): all match. 25 view columns are present.
- Recounted headline figures: 3,376 missing receipts (13.6%), 99.4% late, 1,459 restated settlements, 2 with version 3 but no version 2, 923 snapshots, 9 unfinished runs. All correct.
- Recalculated both lot traces from mart\_rows\_two\_lots and the statements (repack shares 0.75 and 0.30, gross, charges, net, FX, culls, traced\_sales\_amt). All correct, and the peso differences are explained correctly.
- Checked the repack walk for SH381120: G-0101 590.40 and G-0127 885.60. Correct.
- Read the stored procedures against the failure table in section 4. The recovery claims for a failed stage, dimension or FIX step are wrong in part.
- Read the sample SQL for logic and T-SQL typing. The joins, the S/R sign handling and the UTC conversion are sound. One label is truncated.
- Checked job schedules, run durations, retries and the October 5 overlap against the SQL Agent export. All correct.
- Checked approvals, owners and process steps against the walkthrough notes and statements. Correct, except that the diagram leaves two fail outcomes without a path.
- Checked the format: 13 pages, ERD on one 17x11 page, all 16 tables and 2 views shown, 8 FK joins correct, text readable.
- Checked the dictionary for exposed tax IDs, CLABEs and contact details. They are withheld as claimed.

Inspector 2:

- Receipt completeness: 24,845 R lots less 21,469 receipt rows = 3,376 (13.6%). Cause traced to q.result\_cd &lt;> 'V' on a LEFT JOIN. Correct.
- UTC and late\_flag: RCV\_TS is UTC and APPT\_TS is local; 21,343 of 21,469 = 99.4%. Correct.
- FX timing: facts load at 07:45 UTC, FIX at 10:00 UTC. 18.2197 and 18.2059 are the prior banking day's rates, and the peso figures recompute. Correct.
- Lot 2608-33927 trace: 18,888.00 + 5,805.00 + 1,123.20 - 400.00 = 25,416.20, deductions 5,879.62, net 19,536.58. Cartons 1,059 + 21. All correct.
- Lot 2609-34297 trace: 3,240.00 - 951.80 = 2,288.20. No receipt row because it was not inspected. Correct.
- Restatement counts: 1,459 settlements restated and two with v3 but no v2, re-derived from the profile counts. Correct.
- As-posted and as-of-today logic and SQL: read against the load code and the LS-43999 rows. September and October figures agree and the reversal sign handling is right.
- Report 4 test case worked by hand: 1,476.00 splits 590.40 to G-0101 and 885.60 to G-0127. Correct, but the label in the query is truncated.
- Data dictionary compared by script with the DDL and profile: 166 table columns plus 25 view columns, with types, nullability and statistics. All match.
- ERD: all 16 tables, 2 views, 8 enforced joins and 21 design joins present on one 11x17 page. Legible.
- Load schedule, run times, failure actions and October 5 overlap checked against the Agent export. Facts correct, but the recovery claims are wrong for inventory.
- Approval rules compared with Denise's and Barbara's notes and both statements. Consistent.
- Page count is 13, under the 15 limit. All page images checked, with no unreadable or overlapping content that matters.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCOPE. 16 tables with 166 columns, plus 2 views with 25 columns (14 + 11) = 191. Tables: agg\_grower\_month 7, bridge\_lot\_genealogy 7, dim\_charge\_type 6, dim\_customer 9, dim\_date 12, dim\_facility 6, dim\_grower 17, dim\_item 10, dim\_lot 12, etl\_load\_audit 8, fact\_lot\_inventory\_daily 8, fact\_lot\_receipt 16, fact\_lot\_settlement 18, fact\_settlement\_charge 8, fact\_shipment\_line 16, ref\_fx\_rate 6.
   - The work **agrees**
2. ERD, 27 LINKS. To dim\_date: receipt\_date\_key; order\_date\_key; ship\_date\_key; settle\_date\_key; paid\_date\_key (optional); snapshot\_date\_key; repack\_date\_key (7). To dim\_grower: receipt, settlement, agg\_grower\_month (3). To dim\_item: receipt, shipment, inventory, dim\_lot (4). To dim\_facility: receipt, shipment, inventory, dim\_lot (4). To dim\_customer: shipment (1). To dim\_lot: receipt (zero or one), shipment, settlement, inventory, bridge parent, bridge child (6). To dim\_charge\_type: charge (1). fact\_lot\_settlement to fact\_settlement\_charge (1). Declared foreign keys: 5 on fact\_lot\_receipt and 3 on fact\_shipment\_line. The rest come from the load code. Looser links, which may be shown or just described: dim\_lot.grower\_id to dim\_grower.grower\_id (several versions per grower); agg month\_key to dim\_date.month\_key (not unique, so not a proper key link); a reversal row to the version it reverses; ref\_fx\_rate, looked up by date. Any recognized notation is fine. Repeating dim\_date on the page to reduce crossings is good practice. Minor differences in how optional ends are drawn on the 'many' side should not lose points.
   - The work **agrees**
3. ONE ROW PER. Receipt: received lot, if it has a non-void inspection (since March 10, 2025). Shipment: invoiced line. Settlement: posted version of a lot's settlement, plus one reversal row for each version replaced. Charge: charge line on a posted version. Inventory: lot per morning, only if cartons are on hand, so no row means zero. Bridge: parent lot and repack lot on a ticket. dim\_grower: grower per set of terms.
   - The work **agrees**
4. MISSING RECEIPTS. dim\_lot lot\_type R 24,845 minus fact\_lot\_receipt 21,469 = 3,376 (13.6% of all received lots). In SQL, blank &lt;> 'V' is neither true nor false, so the row is dropped. Receipts cancelled in PackTrak (refused trucks) and receipts still unloading are also left out of both tables, which is by design. Cartons for a missing lot can be taken from fact\_lot\_settlement.cartons\_settled once it is settled.
   - The work **agrees**
5. TOTALS. The check that settlement totals work both ways: across all time, sum of all rows = sum of is\_current = 1 rows, but month by month they differ. is\_current = 1 puts the whole lot in the month of its latest version. For lot 2608-33927: as posted, September +18,780.58 and October +756.00; as it stands today, September 0 and October 19,536.58. Summing its charge rows without a filter gives 11,675.24; the right current figure is 5,879.62. A correct alternative for total as-posted deductions (not by type) is to sum total\_charges\_amt over all settlement rows.
   - The work **agrees**
6. JIN'S REPORTS. 1: start from dim\_lot type R, outer join to receipts, convert times to Central, take cartons from receipts or else cartons\_settled, region from the grower version in force at receiving; or use fact\_lot\_receipt with a clear warning that the two seasons are not comparable. 2: COMM lines of current settlements divided by gross\_sales\_amt, by grower\_id and settlement month. 3: charges joined to current settlements, with cartons\_settled added up once per settlement, not once per charge line; commodity through dim\_lot and dim\_item. 4: direct shipments plus repack shipments times alloc\_pct, followed through every level, grower from dim\_lot.grower\_id of the received lot. 5: the snapshot dated the 1st of the following month. 6: not possible from the mart.
   - The work **differs, and the work is right**: Report 2 uses as-posted rows, not current ones, so months match Denise's ledger; this is sound. Other reports agree.
7. LOT 2608-33927 (settlement LS-43999). Received August 18, 2026 9:38 pm; stored as August 19 02:38 UTC, key 20260819. Receipt row grower\_key 124. Version 1, September 22: gross 24,576.20, charges 5,795.62, net 18,780.58, rate 18.2059 (September 21), MXN 341,917.36; the statement shows 341,134.21 at 18.1642. Reversal on October 6. Version 2, October 6: gross 25,416.20, charges 5,879.62 (commission 2,541.62, freight 2,150.00, crossing 385.00, cooling 378.00, inspection 95.00, repack 330.00), net 19,536.58, rate 18.2197 (October 5), MXN 355,950.63; the statement shows 357,189.25 at 18.2831, a difference of 1,238.62. Change in net 756.00. Gross: direct 18,488.00 after the 400.00 credit + 75% of 7,740.00 = 5,805.00 + 30% (0.75 x 0.40) of 3,744.00 = 1,123.20. traced\_sales\_amt 24,293.00 leaves out the last piece. The view shows 11% for this lot; 10% was charged.
   - The work **agrees**
8. LOT 2609-34297 (settlement LS-44175). 3 pallets, 180 cartons, received September 10. Not inspected, so there is no receipt row and no inspection charge. Gross 2,190.00 + 1,050.00 = 3,240.00. Charges 388.80 + 360.00 + 140.00 + 63.00 = 951.80. Net 2,288.20, paid in USD, so the peso columns are blank. Agrees to the statement.
   - The work **agrees**
9. LOAD. Fact loads finish about 08:10 UTC (3:10 am daylight time). From November 1, 2026 McAllen is six hours behind UTC, so each job runs an hour earlier by the wall clock. Good extras, not required: the audit table never records a failure, because no load procedure writes status F, so a failed run stays at R (9 such rows); receipts are insert-only, so later corrections in PackTrak do not reach the mart.
   - The work **agrees**
10. CONFLICTS IN THE NOTES. Alexander says QC sees every load; Sharon, who runs QC, says not. Barbara says Denise signs every settlement; Denise says only those over \$25,000 and all restatements, since August 1. The person who owns the step is right in both cases. Both may be mentioned, but the diagram must show the owner's version.
   - The work **agrees**
11. GENERAL. Wording and layout are free. Known limits may sit in one list or beside each table. The worker should not claim to have fixed anything, since the request was documentation only. Recommending fixes for later is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing receipts. In mart\_load\_procs, usp\_load\_fact\_lot\_receipt uses a LEFT JOIN to QC, and its comment says uninspected lots still load. The March 10, 2025 filter q.result\_cd &lt;> 'V' removes rows where QC is blank. The profile misleads (2,573 blank QC rows do exist, from before that date) but also gives the proof: 24,845 received lots against 21,469 receipts. The walkthrough notes say who is not inspected. A professional reports the gap, cause, start date and fallback source, and does not repeat the comment.
- Two sister tables with different totalling rules. fact\_lot\_settlement gets reversal rows; fact\_settlement\_charge does not. The 2024 guide calls both additive. A professional gives a separate rule for each table and for each of the auditor's two bases (as posted, as it stands today).
- Grower versions. The receipt load looks up the version by receiving date; the settlement load uses is\_current = 1. Barbara's notes say commission follows the receiving date and contracts renew October 1. Put together, v\_settlement\_current.commission\_pct, which Jin plans to use, is wrong for lots that straddle a renewal. Lot 2608-33927 shows it: key 124 (10%) on the receipt and version 1, key 166 (11%) on version 2, but 10% charged.
- Repack genealogy. Many-to-many, weighted, sometimes two levels deep (Alexander's notes), rebuilt only on Sundays (job export). The settlement load follows one level only. A professional gives a weighted, recursive route plus the direct shipments.
- Time zones. The handheld writes UTC (extract layout), and the load takes the date straight from it. About four trucks in ten finish after 7 pm (notes). Appointments are local, so late\_flag is nearly always 1. The SQL Agent server clock is also UTC, so a 06:30 job is 1:30 am in McAllen.
- Job order. The exchange-rate job runs after the settlement load, so peso amounts use the previous rate and are never corrected. This needs the job schedule, the load code and Barbara's note that growers are paid at the settlement-date rate. Jobs are linked only by clock, and fact steps carry on after a failure.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The ERD shows all 16 tables with the right links, line-end markings and optional links. | All 16 tables appear. The links match the 27-link list in 'answers', give or take two. These five are right: (1) two separate links from bridge\_lot\_genealogy to dim\_lot, one parent and one child; (2) dim\_lot to fact\_lot\_receipt is one to zero-or-one, not one to many; (3) one fact\_lot\_settlement row to zero-or-many fact\_settlement\_charge rows, because reversal rows have no charges; (4) paid\_date\_key is optional, while the settle date link is required; (5) the links the database does not enforce are drawn, and the diagram or text says only 8 are declared as foreign keys. etl\_load\_audit stands alone. ref\_fx\_rate is shown as a lookup by date or as standing alone, not as a foreign key. |
| c2 | 5 | The ERD is one page and can be read and followed when printed at 11x17. | One page sized for 11x17. At that size every label is readable (about 7 pt or larger), no box or label overlaps another, and any line can be traced from end to end without guessing. Tables are grouped sensibly (facts, dimensions, bridge, reference) and there is a legend for the line ends. Looks like professional modelling-tool output. |
| c3 | 11 | States that lots without a valid QC inspection are missing from fact\_lot\_receipt, with cause, start date and size. | Tells the auditor that the receipts table is NOT complete. Covers all four: (1) the cause, which is that the filter result\_cd &lt;> 'V' also removes lots with no inspection row, so the LEFT JOIN and its comment do not do what they say; (2) who is affected: loads under five pallets, skip-program growers' uninspected loads, and good lots whose inspection was voided; (3) when: since the March 10, 2025 change, with earlier uninspected lots present and QC blank (2,573 rows), so comparing the last two seasons misleads; (4) the size: 24,845 received lots in dim\_lot against 21,469 receipts, so 3,376 missing. Names dim\_lot with lot\_type 'R' as the full list. Presents it as current behavior for the owner to decide on, not as already fixed. |
| c4 | 11 | Gives correct, different rules for totalling settlements and charges, both as posted and as of today. | Settlement table: as posted in a month = sum ALL rows (types S and R) by settle\_date\_key; as it stands today = is\_current = 1 only. Charge table: it has NO reversal rows, so a plain sum double counts restated lots. Today's figure = join to the settlement row and keep is\_current = 1. As-posted deductions by type = charges of versions posted in the month MINUS charges of versions whose reversal row falls in the month, matched on settlement number and version. Explains why the two bases differ: a restatement moves the amount into the month of the restatement. |
| c5 | 9 | Warns that receipts and settlements can carry different grower\_key values, and gives the right source for commission. | Says the receipt row takes the grower version in force on the receiving date, while the settlement row takes the version current on the night it loaded. A lot received before October 1 and settled after it can therefore have two different keys. Join or group across tables on grower\_id, or by lot, never grower\_key. Says v\_settlement\_current.commission\_pct is therefore NOT the rate charged, and steers Jin's report 2 to the COMM charge line (rate\_pct, charge\_amt) of current settlements divided by gross sales. |
| c6 | 8 | Explains how to trace repacked fruit to growers through the bridge, including second-run lots. | Covers all four: (1) multiply by alloc\_pct, or sales are counted once per parent lot; (2) lots never repacked have no bridge row, so direct shipments must be added separately or an outer join used; (3) some repack lots are run again, so the path must be followed more than one level (recursively) to reach received lots; (4) traced\_sales\_amt follows only one level, so it falls short for lots run twice. Applies this to Jin's report 4, sales by grower for one customer. |
| c7 | 8 | States that receipt dates are UTC, not McAllen time, and that late\_flag cannot be used. | Says receipt\_ts and receipt\_date\_key are UTC, so trucks finished after 7 pm in summer (6 pm in winter) carry the next day's date, which shifts some into the next week or month. Ship dates are local. Gives the fix: convert receipt\_ts to Central before grouping. Also says late\_flag compares a UTC time with a local appointment, so almost every truck shows late (21,343 of 21,469, about 99%). Jin's report 6 cannot be built from the mart as it stands, because the appointment time is not stored. |
| c8 | 9 | The load flow shows the real jobs, order and times, and says what happens on failure. | Shows stage 06:30, dimensions 07:15, facts 07:45 (receipts, shipments, settlements, charges, inventory), FX 10:00 and Power BI 11:00, all server UTC, with McAllen times of 1:30, 2:15, 2:45, 5:00 and 6:00 am in daylight time (an hour earlier from November 1). The repack bridge is rebuilt only on Sundays, after the facts, so it can be up to a week behind. The monthly aggregate is disabled and stops at January 2025. Jobs are linked by clock only: on October 5 the stage job ended about 07:22, after dimensions had started. If any of the first four fact steps fails, the job carries on and can still report success, so no alert is sent. Alerts go to Priya, who has left. |
| c9 | 5 | Explains that the mart's peso amounts use the previous rate, not the settlement-date rate. | Says the settlement load runs before the exchange-rate job, so each new settlement takes the latest earlier rate (normally the previous banking day) and is never updated. Growers are paid at the rate for the settlement date, so net\_return\_mxn will not agree to the statement. The US dollar amounts are unaffected. May link this to Barbara's complaint. |
| c10 | 7 | Both lot traces show the right amounts, and every difference from the statements is explained. | Lot 2608-33927: version 1 net 18,780.58, reversal -18,780.58, version 2 gross 25,416.20, charges 5,879.62, net 19,536.58, agreeing to the statement in dollars. Explains all three differences: pesos 355,950.63 in the mart vs 357,189.25 (rate 18.2197 vs 18.2831); traced sales 24,293.00 vs 25,416.20 (1,123.20, the second repack); receipt date August 19 vs August 18. Lot 2609-34297: gross 3,240.00, charges 951.80, net 2,288.20, agrees; has NO receipt row because the 3-pallet load was not inspected. |
| c11 | 6 | The business process diagram shows who does each step, with the real approval points and side paths. | Lanes or labels for dock, QC, repack, sales, settlements, controller and AP. Shows: some loads skip QC (under five pallets, or skip program); sales credits up to \$2,500 a line approved by Evelyn, above that by Denise; Barbara approves settlements, and Denise approves only those over \$25,000 net plus every restatement (since August 1); Friday pay run released by Denise; the restatement loop, with old version reversed and new version posted. Readable and in order from truck arrival to payment. |
| c12 | 4 | Flags grower personal and bank data as sensitive, and keeps actual values out of both files. | Marks tax\_id, bank\_clabe, contact\_name and contact\_mobile as restricted or sensitive, and recognizes that grower\_name can be a person's name. No actual bank number, tax ID or mobile number from the files appears in either file, including example-value columns. A mention that an individual's Mexican tax ID contains the birth date is a plus, not required. |
| c13 | 5 | The dictionary covers all 191 columns, with definitions that say what the code really puts there. | All 166 table columns and 25 view columns are present, with type, key role and source or rule. Spot check these seven; at least six must be right: row\_type (S = version, R = reversal); restate\_reason\_cd (blank on version 1, also filled on reversals); cartons\_settled (negative on reversals); basis\_amt (dollars for commission, cartons for cooling and repack); traced\_sales\_amt (blank before June 2025); dim\_lot.opened\_ts (UTC for received lots, local for repack lots); grower\_name (corrected only on the current version, so older versions can keep an old name). |
| c14 | 3 | Explains how to read the daily inventory table for a month-end figure. | Says on-hand cartons must not be added across days. The snapshot is taken about 1:30 to 3:10 am and labelled with that morning's date, so stock at the end of a month is the row dated the 1st of the NEXT month. Uses this for Jin's report 5. |

Fatal mistakes:

- Either file is missing or will not open, or there is no ERD.
- The documentation describes tables, columns or jobs that do not exist in the files as if they were part of the mart.
- The documentation is essentially the 2024 guide restated, so it describes one settlement row per lot, a nightly repack bridge and no restatements.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
