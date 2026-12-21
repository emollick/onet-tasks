# Document May's changes to the strain database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17714

> **O\*NET task:** Document all database changes, modifications, or problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a probiotic company's database record up to date with May's changes and problems, and write the one-page notice telling users what changed. |
|:---|:---|
| Employer (invented) | Tierra Blanca Feed Microbials, Amarillo, TX |
| To hand over | Updated Excel database record and one-page Word change notice |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Tuesday, June 2, 2026
>
> StrainDB is yours from today. I am on leave until the 15th and then I start with the fermentation group. One thing is left over: May is not written up yet. I made the changes and kept my work log, but nothing after April 30 is in the database record.
>
> Please do two things.
>
> 1. Bring `StrainDB_database_record_2026.xlsx` up to date to May 31. That means the Change Log, the Problem Log, and the three tabs that describe the database as it is now (Data Dictionary, Views and Indexes, Access). The rules for what gets an entry and how to write it are on the Read Me tab. Keep the same file, the same columns and the same numbering, and leave the January to April entries as they are, except PRB-26-005, which is fixed now. Put the name of whoever really made each change under Made by. Change "Kept by" to Bioinformatics.
>
> 2. Write the May change notice for everyone who uses StrainDB, one page, Word, set up like the April one. Most people have only heard bits of this, and some of their saved queries will have stopped working or will give different answers. Put it out as from Bioinformatics, dated June 3.
>
> What you have:
>
> - the record, complete to the end of April
> - the database structure on April 30 and on May 31
> - the scripts I ran in May
> - the audit log for May
> - the tickets
> - my work log
> - the April notice
>
> Jacqueline Drummond reviews the record on Friday, June 5. She checks it against the audit log and the tickets, so the counts and ticket numbers have to agree. The notice goes out on Wednesday.
>
> TB-0198 is still open and it comes to you with the rest. You don't need to fix it for this, just record where it stands.
>
> Linh Knight

Files that came with it ([all of them as text](inputs-as-text.md)):

- [StrainDB\_change\_notice\_2026-04.docx](inputs/StrainDB_change_notice_2026-04.docx) · Word document, 36 KB
- [StrainDB\_database\_record\_2026.xlsx](inputs/StrainDB_database_record_2026.xlsx) · Excel workbook, 21 KB
- [audit\_log\_2026-05.csv](inputs/audit_log_2026-05.csv) · CSV table, 198 KB
- [schema\_2026-04-30\_v4.2.3.sql](inputs/schema_2026-04-30_v4.2.3.sql) · SQL code, 20 KB
- [schema\_2026-05-31\_v4.3.3.sql](inputs/schema_2026-05-31_v4.3.3.sql) · SQL code, 23 KB
- [straindb\_scripts\_2026-05.sql](inputs/straindb_scripts_2026-05.sql) · SQL code, 10 KB
- [tickets\_SDB\_2026-05.csv](inputs/tickets_SDB_2026-05.csv) · CSV table, 4 KB
- [work\_log\_2026-05.txt](inputs/work_log_2026-05.txt) · text, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [StrainDB\_change\_notice\_2026-05.docx](output/StrainDB_change_notice_2026-05.docx) · Word document, 37 KB
- [StrainDB\_database\_record\_2026.xlsx](output/StrainDB_database_record_2026.xlsx) · Excel workbook, 27 KB

StrainDB\_change\_notice\_2026-05.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="StrainDB_change_notice_2026-05.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Linh, the record is up to date to May 31, and the May notice is ready to go out Wednesday.
>
> **The record**
> - **Change Log:** I added CHG-26-018 to CHG-26-027. The counts match the audit log and the ticket numbers match the tickets. SDB-215 (on hold) and SDB-221 (query only) have no entry.
> - **Made by:** This is you, except TB-0163 (Chidi, in the front end) and the audit log index (Paul).
> - **Problem Log:** PRB-26-005 is closed, and PRB-26-006 to PRB-26-011 are new. TB-0198 is PRB-26-011, still open, with your to-do list in it.
> - **The other tabs:** The Data Dictionary columns, types and null settings match the May 31 structure. Views and Indexes, Access and the Read Me header are updated too.
>
> **For Jacqueline's review on Friday**
> - The index has no ticket. Deepa's approval is recorded only in your work log.
> - The audit log skips from 88677 to 88870. Those 192 numbers match what the failed AMR script would have used on May 14. I explained this in PRB-26-007.
> - I logged the wrong TB-0094 deposit number and the History tab time-out as problems, because the Read Me rule covers anything that went wrong. Your February index for the slow MIC tab had no problem entry.
>
> **The notice**
> - It is one page, set up like April's, with slightly smaller type and tighter spacing.
> - It corrects one piece of April advice: a plain "is_current" now gives an error when a query joins `amr_hit` to `assembly`.
> - It leaves out the missed backups and Miguel's new access. Both are in the record.
>
> **Loose ends I found (nothing changed in the database)**
> - **Shared freezer place:** TB-0035 and TB-0384 are both listed at F3-R5-B14-G7, entered May 4 and 5. Marvin needs to check which is right.
> - **TB-0288:** It still has its own freezer position, F2-R3-B07-C7. You cleared TB-0340's when you merged it in January. Should this one be cleared too?
> - **TB-0340:** Your log says it never had a freezer location, but CHG-26-005 says it was cleared in January. I left that remark out of the record.
> - **Marvin's four tubes:** TB-0026 and TB-0208 have liquid nitrogen places. Only TB-0274 and TB-0306 have no usable location.
> - **TB-0198:** The May 24 backup copy must not be overwritten before the comparison is done.
> - **Your admin access:** You are still listed under `straindb_admin`, which was true on May 31. Deepa should decide whether that stays after the 15th.
>
> Files are in output/:
> - StrainDB_database_record_2026.xlsx
> - StrainDB_change_notice_2026-05.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The May entries agree with the audit log, tickets, scripts and database structure. Earlier entries are untouched, and the one-page notice tells users correctly what breaks and what to do instead. It can go to review and out as is.
- **Nothing** (counts). All ten May changes and six new problems are recorded, and the counts, names, tickets and backups match the audit log and tickets. The one-page notice correctly tells users which queries break and what to do.
- **Nothing**. The May entries match the audit log, tickets, scripts and database structure, earlier entries are untouched, and the one-page notice tells users correctly which queries break and what to do. It can go out and be reviewed as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The record is complete for May, and its counts, ticket numbers, names, backups and table descriptions match the audit log, tickets and database structure. The one-page notice tells users plainly which saved queries break or change and what to do. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Record counts, tickets, backups and who made each change all agree with the audit log, so the Friday review should pass cleanly. | All ten May changes and six new problems are logged under the house rules, with counts, approvers and backups that match the audit log and tickets. | All ten May changes and six new problems are logged with counts, tickets, approvers and backups that match the audit log and scripts. |
| What holds it back | The one-page notice is dense, with several query warnings packed into one bullet that casual users may struggle to follow. | The one-page notice is dense, packing several separate query failures into one bullet that non-technical users may struggle to follow. | The one-page notice is dense; the resistance-gene bullet packs several separate query warnings into one hard-to-scan paragraph. |
| Why this grade | All ten May changes and the six new problems are logged correctly under the house rules. The notice tells users which queries break and how to fix them, including a clash with April's advice that most would miss. | The record would pass the reviewer's check against the audit log and tickets, earlier entries are untouched, and the notice warns users about broken queries, including a clash with April's advice that most people would miss. | The record should pass the reviewer's check: every count and ticket agrees with the sources and earlier entries are untouched. The notice tells users which queries break and how to fix them, including traps many would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Counts, ticket numbers and names agree with the audit log and tickets, older entries are untouched, and the one-page notice correctly tells users what to change. The backup problem's closing date is a day early, which affects nobody.
- **Nothing** (counts). Counts, ticket numbers, names and database descriptions agree with the source files, and the one-page notice is accurate and ready to send. One backup problem's closing date is arguably a day early, which changes nothing anyone does.
- **Nothing**. Counts, ticket numbers, names and dates match the audit log, tickets and scripts. The one-page notice correctly tells users what breaks. The one-day oddity in a closing date changes nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Problem Log closes the missed-backups problem on May 19 but lists a check of that night's 11:30 pm backup, which was only done on May 20. The closing date should be May 20, or the check should carry its own date. *(fact or figure)*

The verdict: The record is complete, and its counts, tickets, approvals and backups match the source files. The one-page notice tells users correctly what will break and what to do. The only flaw is a closing date one day too early on the missed-backups entry.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every May change is logged with record counts, tickets, approvers and makers that agree with the audit log, including the two changes without simple ticketed scripts. | All ten May changes are logged with counts, names, approvals and backups that match the audit log and tickets. | Every May change is logged with counts, tickets and real makers that match the audit log, and the notice warns precisely which saved queries break. |
| What holds it back | The one-page notice is dense, and the backup problem's closing date is a day earlier than its last recorded check. | The one-page notice is dense, and the backup problem's closing date is a day earlier than the last check it lists. | The one-page notice is dense, and the missed-backups problem is closed a day before its last listed check was done. |
| Why this grade | The record should pass Friday's review: counts, tickets and names match the sources, and old entries are untouched. The notice tells users which queries break and how to fix them. It also catches conflicts most people would miss. | The record should pass Friday's review without corrections. The notice tells users which queries break and how to fix them. It also catches details most people would miss, such as outdated April advice and a double-booked freezer place. | The record can go straight to Friday's review because its counts and tickets agree with the sources. It also catches things most would miss, such as April's query advice now causing errors. Only one trivial date slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted every May change in the audit log by script, table and distinct record: organism 12; strain 14, assembly 14 and source 2 added; MIC 177; amr\_run 2; amr\_hit 95 edited and 114 added; strain 272; merge 1/9/1; single edits for TB-0163 and TB-0094. All match CHG-26-018 to 027.
- MIC corrections by value (1, 4, 16, 54, 102) match the audit log and the work log.
- Audit number gap: last line before it is 88677, next is 88870, so 192 are missing. That equals 2 inserts plus 95 x 2 edits in the rolled-back run. The explanation holds.
- Ticket numbers, requesters, approvers, dates, backups, versions and Made by checked against the tickets, work log, scripts and audit log users. All agree. SDB-215 and SDB-221 are rightly left out.
- January to April Change Log and Problem Log rows compared with the original file cell by cell. Only PRB-26-005 changed, as asked.
- Data Dictionary compared by code with the May 31 schema: every column is present, and types and null settings match. The dropped columns are kept with the right status.
- Views and Indexes and Access compared with the May 31 view definitions, indexes and grants. All match.
- Backup outage: the audit log shows exactly 4 edits between 15 May 23:30 and 19 May 10:12, all on 18 May, as stated.
- Freezer positions rebuilt from the audit log: TB-0035 and TB-0384 do share F3-R5-B14-G7, and TB-0288 is still at F2-R3-B07-C7, as the message says.
- Notice: one page, same sections as April, dated June 3 and from Bioinformatics. The query advice (freezer\_loc, db\_version, ambiguous is\_current, v\_amr\_current) is right against the new schema, and the names and numbers are right.
- Workbook layout: date formats, wrapping, row heights, filters and frozen panes carry through to the new rows. Nothing is cut off.

Inspector 2:

- Audit log regrouped by transaction, table and record: every 'Records affected' count in CHG-26-018 to 027 agrees (12; 14/14/2; 1; 177; 2/95/114; none; 272; 1/9/1; 1; none).
- MIC corrections by value from the audit log: 102, 54, 16, 4 and 1, total 177, as stated in CHG-26-021.
- Ticket numbers, requesters, approvers, live dates, backup files and versions checked against the tickets, work log and scripts: all agree. SDB-215 and SDB-221 rightly have no entry.
- Made by checked against audit log logins and the work log: Chidi for TB-0163, Paul for the index, Linh for the rest. Correct.
- Change Log rules applied to the front-end edits in May: only TB-0163 needed an entry. None missed.
- January to April rows compared cell by cell with the original: unchanged except PRB-26-005, as asked.
- Data Dictionary compared by code with the May 31 schema: no missing or extra columns, and no type or null mismatches. Both dropped columns are kept and marked.
- Views and Indexes and Access compared with the May 31 schema and grants: column lists, the new index and reg\_ro are right.
- Audit number gap 88677 to 88870 is 192 numbers, which equals 2 amr\_run inserts plus 95 x 2 amr\_hit edits in the rolled-back run. The explanation holds.
- Backup gap: exactly 4 audit lines fall between 15 May 23:30 and 19 May 10:12, all on 18 May, as PRB-26-009 says.
- Claims in the message checked: TB-0035 and TB-0384 share F3-R5-B14-G7, TB-0288 is still at F2-R3-B07-C7, and the TB-0340 conflict is real. All true.
- Notice advice tested against the schema: freezer\_loc and db\_version errors, the ambiguous is\_current join, v\_amr\_current, the genus names and the MIC examples are all correct.
- Notice layout: one page, same sections as April, from Bioinformatics, dated June 3, nothing cut off.
- Workbook rendered at high resolution: Change Log rows to CHG-26-023 and the whole Problem Log show in full. Print areas and frozen panes extend to the new rows.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Change Log gains ten entries in go-live order, CHG-26-018 to CHG-26-027: 018 current genus names (7 May, SDB-212, v4.3.0); 019 14 isolates TB-0412 to TB-0425 (8 May, SDB-217, v4.3.0); 020 TB-0163 to discontinued (12 May, SDB-218, made by Chidi Welch in the front end, v4.3.0); 021 MIC precision (14 May, SDB-216, v4.3.1); 022 AMR runs (15 May, SDB-213, v4.3.2); 023 index idx\_audit\_table\_record (20 May, ticket none, asked for by Jacqueline Drummond, made by Paul Jordan, v4.3.2); 024 freezer location split (21 May, SDB-214, v4.3.3); 025 TB-0288 merged into TB-0231 (22 May, SDB-211); 026 TB-0094 deposit number (26 May, SDB-219); 027 read role reg\_ro (28 May, SDB-220); last three stay v4.3.3. SDB-215 (on hold), SDB-221 (query only), SDB-222 (file problem) and the ordinary front-end edits get no change entry.
   - The work **agrees**
2. Records affected, counted as distinct records in the audit log: 018 organism 12 edited; 019 isolation\_source 2, strain 14, assembly 14 added; 020 strain 1 edited; 021 mic\_result 177 edited; 022 amr\_run 2 added, amr\_hit 95 edited and 114 added; 023 none; 024 strain 272 edited (266 split, 6 kept as text), not the 1,070 or so audit lines; 025 mic\_result 9, assembly 1, strain 1 edited; 026 strain 1 edited (NRRL B-68214 to B-68241); 027 none.
   - The work **agrees**
3. Backups to go back to: pre-change dumps 20260507\_1719 (018), 20260514\_1721 (021), 20260515\_1248 (022), 20260521\_1718 (024), 20260522\_0906 (025); last nightly for the others: 7 May (019), 11 May (020), 19 May (023), 25 May (026), 27 May (027).
   - The work **agrees**
4. Approvals: Jacqueline Drummond for 020, 025 and 026 (controlled fields and merge); Deepa Tesfaye for the other seven, the index by word of mouth on 20 May.
   - The work **agrees**
5. Problem Log: PRB-26-005 closed 22 May through CHG-26-025 (ANI 99.99, 2 SNPs, one tube with two labels). Four new rows in order found: 006 MIC rounding by numeric(6,2), found 5 May, 177 results on 99 strains, closed by CHG-26-021; 007 AMR load failed 14 May on uq\_amr\_hit and rolled back with nothing changed, fixed 15 May, CHG-26-022; 008 no nightly backup 16, 17 and 18 May because /backup was full, found 19 May, last good backup 15 May 23:30, nothing lost, closed 19 May (or 20 May when the next nightly was seen); 009 TB-0198 assembly file failed its checksum 28 May, SDB-222, Open.
   - The work **differs, and the work is right**: Adds rows for the wrong deposit number and History tab time-out; the Read Me rule covers anything that went wrong.
6. Data Dictionary: 15 columns added (organism.legacy\_name, name\_updated\_on; amr\_hit.run\_id, is\_current; all six amr\_run columns; strain.freezer, rack, box, box\_pos, storage\_note). mic\_result.mic\_ug\_ml becomes numeric(8,3), three decimals. amr\_hit.db\_version is marked Dropped in 4.3.2 and strain.freezer\_loc Dropped in 4.3.3. uq\_amr\_hit now includes run\_id.
   - The work **agrees**
7. Views, indexes and access: v\_amr\_current and idx\_audit\_table\_record are new; v\_label\_strains gains legacy\_name; v\_strain\_summary has freezer, rack, box, box\_pos in place of freezer\_loc and counts current AMR hits only. Role reg\_ro (Miguel Tidwell) reads v\_label\_strains, v\_amr\_current, amr\_run and mic\_result. Read Me shows version 4.3.3, complete to 2026-05-31, kept by Bioinformatics.
   - The work **agrees**
8. The notice (4.3.3, was 4.2.3) must tell users: freezer\_loc is gone; amr\_hit returns old and new calls together unless filtered on is\_current or read through v\_amr\_current, and its db\_version moved to amr\_run; searches on Lactobacillus miss 11 renamed species, and P. acidipropionici is now Acidipropionibacterium; low MICs now read 0.008, 0.016, 0.032, 0.063, 0.125; use TB-0231 in place of TB-0288; TB-0094 is NRRL B-68241; do not use the TB-0198 assembly file. Four strains still lack a box position to sort out (TB-0026, TB-0208, TB-0274, TB-0306).
   - The work **differs, and the work is right**: Notice omits the four unplaced strains, which are Marvin's follow-up, not a user action; the message covers them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
