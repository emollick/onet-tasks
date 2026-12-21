# Reissue LabTrack schema diagram and data dictionary

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16105

> **O\*NET task:** Document and communicate database schemas, using accepted notations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Document a soil-testing lab's production database after a release, as a crow's foot schema diagram and a matching data dictionary for two newcomers. |
|:---|:---|
| Employer (invented) | Sheyenne Agronomic Laboratories, Inc., Fargo, ND |
| To hand over | Multi-sheet schema diagram (PDF) and data dictionary (Excel workbook) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen King  
> **To:** Nancy Vasquez  
> **Date:** Friday, December 11, 2026, 8:20 AM  
> **Subject:** LabTrack 7.4 schema diagram and data dictionary
>
> Nancy,
>
> LabTrack 7.4 went in Sunday and our schema documentation stops at 6.2. I need both documents reissued for 7.4:
>
> 1. LabTrack_ERD_v7.4.pdf, the crow's foot schema diagram
> 2. LabTrack_Data_Dictionary_v7.4.xlsx, the data dictionary
>
> Two people will be working from them. Stephanie Jimenez starts January 4 writing reports against the database. Christopher Owens, the contractor on the dealer data feed, starts the same week. Neither has seen LabTrack. They should be able to get their joins right from the documents without coming to Liam.
>
> Attached:
> - production schema script, row counts and code counts, all from Monday
> - the 6.2 dictionary Henry Evans did in 2022
> - Liam's release notes, 6.3 through 7.4
> - Liam's email on what the script doesn't show
> - IT-07, our documentation standard. Follow it.
>
> The script is the truth. Where the old dictionary disagrees with it, the script wins. Keep Henry's descriptions where they still hold, fix the ones that don't, and write the missing ones from Liam's notes. There is no earlier diagram to work from. The last one was drawn before the sample tables were split and I've pulled it.
>
> Document what's there. If you think something should be designed differently, save it for another day.
>
> I want both files by end of day Thursday, December 17. They go to Stephanie and Christopher as is, so they need to be finished copies.
>
> Helen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-07\_Database\_Documentation\_Standard.docx](inputs/IT-07_Database_Documentation_Standard.docx) · Word document, 38 KB
- [LabTrack\_Data\_Dictionary\_v6.2.xlsx](inputs/LabTrack_Data_Dictionary_v6.2.xlsx) · Excel workbook, 18 KB
- [LabTrack\_Release\_Notes\_6.3-7.4.docx](inputs/LabTrack_Release_Notes_6.3-7.4.docx) · Word document, 39 KB
- [RE\_LabTrack\_docs\_what\_wont\_show\_in\_the\_script.eml](inputs/RE_LabTrack_docs_what_wont_show_in_the_script.eml) · email, 2 KB
- [labtrack\_code\_values\_20261207.csv](inputs/labtrack_code_values_20261207.csv) · CSV table, 2 KB
- [labtrack\_rowcounts\_20261207.csv](inputs/labtrack_rowcounts_20261207.csv) · CSV table, 1 KB
- [labtrack\_schema\_20261207.sql](inputs/labtrack_schema_20261207.sql) · SQL code, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LabTrack\_Data\_Dictionary\_v7.4.xlsx](output/LabTrack_Data_Dictionary_v7.4.xlsx) · Excel workbook, 29 KB
- [LabTrack\_ERD\_v7.4.pdf](output/LabTrack_ERD_v7.4.pdf) · PDF, 108 KB

LabTrack\_ERD\_v7.4.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LabTrack_ERD_v7.4.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LabTrack_ERD_v7.4.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Helen,
>
> The LabTrack 7.4 schema diagram and data dictionary are finished and follow IT-07 rev 4. I checked the tables, columns, keys and codes against Monday's production script and counts, and they match.
>
> **Diagram:** six 11 x 17 sheets: an overview, then one sheet per subject area. It shows 28 tables and 44 relationships. Liam's three joins with no foreign key are tagged NE, with the join columns written on the area sheets.
>
> **Dictionary:** 31 tables, including the three left off the diagram, and 189 columns.
> - **Henry's descriptions:** I kept 122 as written and reworded 24. Most of those 24 had changed or moved since 6.2. A few only repeated the column name, which IT-07 doesn't allow.
> - **New descriptions:** I wrote 43, mostly from Liam's notes.
>
> **My choices to check:**
> - I put the seven new tables in Henry's five subject areas, following Liam's notes where he named one.
> - The three unenforced columns are marked "FK NE" in the Key column, so nobody takes them for real foreign keys.
> - "Drawn by" and the new revision line say N. Vasquez, dated December 11.
>
> **Questions for Liam:** the sources don't answer these, and all three affect Stephanie's reports. The joins are right as documented. I'd get the answers before January 4.
> 1. Were invoice lines from before 7.3 (January 12, 2026) given a `submission_no`? If not, joining older invoices to submissions will drop rows. The dictionary says only that the column was added in 7.3.
> 2. When a sample and method have more than one run, which run goes on the customer's report? The documents warn that there can be several rows, but not which to use.
> 3. What unit are the `sufficiency_range` values in? The table doesn't store one, and an analyte can have several methods with different units.
>
> Files are in output/:
> - LabTrack_ERD_v7.4.pdf
> - LabTrack_Data_Dictionary_v7.4.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every table, column, link, count and code agrees with the live database script. The three hidden links are clearly marked, the house standard is followed, and newcomers could work from both documents as they stand.
- **Nothing** (counts). Every table, column and link matches the live database script. The three hidden links, old codes and leftover tables are clearly explained, and the house standard is followed. Both newcomers can work from it as it stands.
- **Nothing**. Every table, column and link matches the production script. The three hidden links are clearly flagged, the company standard is followed, and the diagrams are clean. Both newcomers can work from it as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The diagram and dictionary match the production database on every table, column, key, link and code, and follow the house standard. They also flag the traps a newcomer would hit when joining tables. No mistakes were found; both are ready to hand over.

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
| What it does best | Every table, key and join matches the production script, including the three unenforced joins, with the exact join columns written on the diagram. | Every table, column and join matches the production script, and the three unenforced joins are drawn, tagged and spelled out on both documents. | Every table, column and foreign key matches the production script, and the three unenforced joins are tagged with their exact join columns. |
| What holds it back | The overview sheet has long, winding connector lines that take some effort to trace between distant tables. | A few relationship labels are vague, and some join warnings appear only in small notes or individual column descriptions. | The overview sheet has long, winding connector lines that take some effort to trace between subject areas. |
| Why this grade | Both documents follow the house standard closely, match the live database, and warn newcomers about the traps that would spoil their reports. Most professionals would miss some of these details or draw a messier diagram. | Both documents follow the house standard closely and match the live database. They warn newcomers about the traps that cause wrong joins. They can go out as they are, which most professionals' first issue could not. | Both documents match the live database and follow the company standard closely. They warn newcomers about the traps that would break their queries, such as reruns, badge-number joins and old codes. They can go out unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every table, column, key and link matches the production script, the three hidden joins are clearly marked, and the house standard is followed. The open questions for Liam are honestly flagged and don't stop the documents going out.
- **Nothing** (counts). Every table, column, data type and enforced link matches the production script. The three hidden links are clearly marked, and the company standard is followed. The questions for Liam concern the data, and the documents are right without the answers.
- **Nothing**. Tables, columns, links and codes match the production script, the three hidden joins are clearly marked, and the layout follows the house standard. The questions for Liam are helpful follow-ups and don't hold up handing it over.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The diagram and dictionary match the production script on every table, column, key and link, follow the house standard, and warn newcomers about the tricky joins. No mistakes were found, and the cover message raises the open questions for Liam.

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
| What it does best | Every table, key and join matches the production script, and the three unenforced joins are clearly tagged with the exact columns to use. | Every table, column, key and join matches the production script, and the three unenforced joins are clearly tagged with their join columns. | Every table, column, key and join matches the production script, and the three joins the database does not enforce are plainly marked with their join columns. |
| What holds it back | Three open questions that affect reports, such as which rerun counts, appear only in the message, not in full in the documents. | Three open questions affecting reports, such as which rerun counts, are raised only in the message, so the two readers won't see them in full. | Three questions that affect reports, such as which repeat run to use, go in the message, and only partly reach the two newcomers' documents. |
| Why this grade | Both documents are finished, follow the house standard closely and match the live database. Newcomers are warned about the joins that would trip them up. Most professionals would leave a few errors or untidy diagrams. | Both documents match the live database, follow the company standard closely and warn newcomers about the joins likely to trip them. They could be issued as they are; most professionals would leave several slips. | Both documents match the live database, follow the company standard closely and warn newcomers about the joins likely to trip them. Most professionals would slip on a few line symbols, outdated descriptions or odd codes; this did not. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the production script (31 tables, 41 foreign keys, 211 columns) and compared it with the dictionary Columns sheet: all 189 columns of the 28 drawn tables match on name, order, type, null, key and default.
- Compared the ERD text on sheets 2-6 with the script: all 189 columns match on type, required flag and PK/FK/AK marks, including AK1/AK2 on portal\_user and the unique index on employee.badge\_no.
- Relationships sheet: all 41 foreign keys are present with correct constraint names and columns, plus Liam's 3 unenforced joins. Parent end, child end and identifying flag were recomputed from keys and nullability, and all 44 agree.
- Minimum-one child ends appear only on submission-sample and invoice-invoice\_line, as Liam's email says.
- Viewed all six ERD sheets: each line's ends, solid or dashed style, NE tags, labels, stubs and subtype symbol (sample\_type, X) are correct. The overview has 28 tables and 44 lines. Nothing overlaps or is unreadable.
- ERD format: 11 x 17 landscape, vector, searchable text, smallest text 7 pt, title block and legend on every sheet, as IT-07 requires.
- Tables sheet: all 31 row counts and primary keys match the CSV and script. The three undrawn tables are listed as Not modeled with correct explanations.
- Codes sheet: every code in the code-count file is present with a meaning that matches the 6.2 dictionary, the release notes or Liam's email, including sample status H and X. No extra codes.
- Compared descriptions with 6.2 and the release notes: outdated ones were corrected and new ones agree with Liam's notes.
- Checked the message's counts: 122 descriptions kept, 24 reworded or moved and 43 new add up to 189 and match my own comparison.
- Revisions sheet keeps the three earlier lines and adds 7.4. Workbook sheets and column headings follow IT-07 section 3.

Inspector 2:

- Parsed the production script: 31 tables, 211 columns (189 in the 28 modeled tables), 41 foreign keys. These totals match the dictionary, the diagram and the message.
- Checked all 189 rows of the Columns sheet against the script for order, type, length, null, PK/FK/AK (including numbered AKs on portal\_user) and default. No differences.
- Checked row counts and primary keys for all 31 tables against the count file and script. All match.
- Derived parent end, child end, identifying, enforced and constraint name for all 44 relationships from the keys and nullability. All match the Relationships sheet, including one-or-many on submission to sample and invoice to invoice\_line.
- Checked the three NE joins against Liam's email. Columns, tags and zero-or-one parent ends are right in both documents.
- Checked the Codes sheet against the code-count file. Every code is present, none are extra, and the meanings agree with the 6.2 dictionary, the release notes and the email (including H and OR).
- Compared descriptions with the 6.2 dictionary and release notes. Retained ones still hold and new ones follow Liam's notes. The message's 122 kept, 24 reworded and 43 new is consistent.
- Compared every column, type, key mark and NN on PDF sheets 2 to 6 with the script by text position. No differences.
- Viewed all six diagram sheets. Line ends, solid and dashed lines, subtype symbol with X and discriminator, stubs, title blocks and legends are correct and readable, with no overlaps.
- Checked against IT-07: file names, 11 x 17 landscape, searchable vector text, 7 pt minimum, sheet set, dictionary columns, 'Not modeled' tables and preserved revision lines. All comply.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: the script creates 31 tables. 28 are modeled, with 189 columns in all. Three (result\_bak\_20251103, tmp\_county\_2023, instr\_load\_stage) are left off the diagram and listed in the Tables sheet as 'Not modeled', per IT-07 and Liam's email.
   - The work **agrees**
2. Relationships: 44 in all. 41 are foreign keys in the script and 3 are unenforced joins tagged NE: result.batch\_id to batch.batch\_id, invoice\_line.submission\_no to submission.submission\_no, recommendation.approved\_by\_badge to employee.badge\_no (all optional at the parent end).
   - The work **agrees**
3. Identifying (solid) lines: 11, where the foreign key is within the child's primary key: sample to soil\_sample, plant\_sample and manure\_sample; soil\_sample to sample\_crop\_plan; sample and test\_package to sample\_package; test\_package and method to package\_method; crop and analyte to sufficiency\_range; invoice to invoice\_line. The other 33 are dashed.
   - The work **agrees**
4. Parent end zero-or-one: 11 of the enforced keys are nullable (account.parent\_account\_id, field.county\_fips, submission.grower\_account\_id, submission.contact\_id, sample.field\_id, sample.parent\_sample\_id, soil\_sample.previous\_crop\_id, batch.instrument\_id, result.reviewed\_by\_employee\_id, qc\_result.ref\_material\_id, invoice\_line.package\_id), plus the 3 NE joins = 14. The other 30 are one and only one.
   - The work **agrees**
5. Child end: one-or-many only for submission to sample and invoice to invoice\_line (application guarantees a row). Zero-or-one for account\_contact to portal\_user (unique contact\_id) and sample to each of its three subtypes. All the rest are zero-or-many.
   - The work **agrees**
6. Subtypes: sample is the supertype, discriminator sample\_type, exclusive (X), subtypes soil\_sample (S), plant\_sample (P), manure\_sample (M). Water (W) has no detail table. Row counts match: 2,688,940 + 164,218 + 21,907 + 39,311 water = 2,914,376.
   - The work **agrees**
7. Keys easily missed: recommendation to sample\_crop\_plan is a two-column key (sample\_id, plan\_seq); sample\_crop\_plan's parent is soil\_sample, not sample; employee.badge\_no is an AK through a unique index; composite AKs are sample (lab\_year, lab\_no), result (sample\_id, method\_id, run\_no), report (submission\_id, revision\_no), recommendation (sample\_id, plan\_seq, analyte\_id); portal\_user has two AKs. Self-references are account.parent\_account\_id and sample.parent\_sample\_id.
   - The work **agrees**
8. Dictionary changes from 6.2: price\_code table and account.fax\_no, result.units, test\_package.price\_code\_id, sample.next\_crop\_id and sample.yield\_goal are gone; submission.courier\_code is now carrier\_code; soil and tissue columns moved from sample to soil\_sample and plant\_sample; account\_name is varchar(80), client\_sample\_ref varchar(30), result\_value decimal(12,4). New codes include account type R, sample type M, sample status X and legacy H (14 rows, on hold), QC type R, and the portal status, manure source, recommendation basis and report reason codes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
