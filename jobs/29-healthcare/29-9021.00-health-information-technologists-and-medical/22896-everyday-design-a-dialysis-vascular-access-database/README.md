# Design a dialysis vascular access database

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › everyday assignment for O\*NET task 22896

> **O\*NET task:** Design databases to support healthcare applications, ensuring security, performance and reliability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the PostgreSQL database behind a dialysis chain's new vascular access tracking application, delivering the build script, design document and data dictionary for review. |
|:---|:---|
| Employer (invented) | Pacheco Renal Care, San Jose, CA |
| To hand over | SQL build script, design document and data dictionary |
| Time a person needs from scratch | **64 hours** (three estimates: 64, 64, 64) |
| Left for a person after the AI | **2 hours**, so 96.9% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours, 2 hours 15 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Cheyenne Brooks  
> **From:** Benjamin Rice, Health Data Architecture  
> **Date:** Thursday, July 9, 2026  
> **Subject:** AccessTrack database is yours
>
> Hi Cheyenne,
>
> As of Monday I'm on the lab interface project full time, so AccessTrack moves to you. I'm so glad it's you. The requirements are finished and nothing has been built yet. What's left is the part I was looking forward to: designing the database.
>
> AccessTrack replaces the vascular access spreadsheets in our 212 dialysis clinics. Astrid Powell's developers start on the screens in August and need a database to build on. Before that, Kathleen Elliott takes the design through review on Wednesday, July 22, and she'd like the package by end of day Monday, July 20.
>
> Please put together the three files the design standard asks for:
>
> - **vat_build.sql**, the complete PostgreSQL 16 build script
> - **AccessTrack_database_design.docx**, the design document with the diagram
> - **AccessTrack_data_dictionary.xlsx**, the data dictionary
>
> Everything is in the folder:
>
> - AccessTrack_requirements_v1.2.docx: what the database has to hold and do
> - RE_AccessTrack_five_questions.eml: Evelyn Soto's answers to the open items. They count as part of the requirements
> - DPS-014_database_design_standard_rev6.pdf: Kathleen's standard. Section 10 lists what goes in each file
> - RenalPath_interface_layout.xlsx, with an excerpt of each feed (PATCEN and TXFEED)
> - HD_access_log_0147.xlsx: the Blossom Hill clinic's log, which Grace Richards kindly scrambled for us. The other clinics use the same columns
> - facility_list.csv: our clinics and access centers
>
> You don't need to write the load programs. Astrid's team has those, and they'll work from the source sheet in your dictionary.
>
> Thank you for taking this on. The nurses have been asking for it for two years, and it's in very good hands.
>
> Warmly,  
> Benjamin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AccessTrack\_requirements\_v1.2.docx](inputs/AccessTrack_requirements_v1.2.docx) · Word document, 45 KB
- [DPS-014\_database\_design\_standard\_rev6.pdf](inputs/DPS-014_database_design_standard_rev6.pdf) · PDF, 86 KB
- [HD\_access\_log\_0147.xlsx](inputs/HD_access_log_0147.xlsx) · Excel workbook, 19 KB
- [PATCEN\_20260708\_excerpt.txt](inputs/PATCEN_20260708_excerpt.txt) · text, 9 KB
- [RE\_AccessTrack\_five\_questions.eml](inputs/RE_AccessTrack_five_questions.eml) · email, 3 KB
- [RenalPath\_interface\_layout.xlsx](inputs/RenalPath_interface_layout.xlsx) · Excel workbook, 8 KB
- [TXFEED\_20260708\_1105\_excerpt.txt](inputs/TXFEED_20260708_1105_excerpt.txt) · text, 2 KB
- [facility\_list.csv](inputs/facility_list.csv) · CSV table, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AccessTrack\_data\_dictionary.xlsx](output/AccessTrack_data_dictionary.xlsx) · Excel workbook, 75 KB
- [AccessTrack\_database\_design.docx](output/AccessTrack_database_design.docx) · Word document, 1.8 MB
- [vat\_build.sql](output/vat_build.sql) · SQL code, 261 KB

AccessTrack\_database\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AccessTrack_database_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AccessTrack_database_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Cheyenne,
>
> The three files are ready for Kathleen, who wants them by end of day Monday, July 20:
>
> - **`vat_build.sql`** builds the whole database in one run. Its header lists what the DBAs do afterwards: passwords, facility list, first administrator.
> - **`AccessTrack_database_design.docx`** is 13 pages and covers everything in section 10 of the standard.
> - **`AccessTrack_data_dictionary.xlsx`** has the four sheets the standard asks for. I added a fifth, "Source values", which shows how the words in the old spreadsheets become codes.
>
> **What I checked**
> - **Build:** the script runs without an error on an empty PostgreSQL 16 database.
> - **Sample data:** I loaded both feed excerpts, the facility list and the Blossom Hill log. Catheter days match Grace's own count for all 16 catheters, and the low-flow flags match her yellow cells for all 52 flows.
> - **Rules and rights:** all 110 tests of the rules and of who can see or change what passed.
> - **Speed:** with five years of made-up data, the slowest screen took 1.2 seconds against a 3-second target. That was one user at a time; a test with 320 users still has to be done before the pilot.
>
> **Worth settling before the review** (full list in section 11 of the design document)
> 1. **Evelyn and Pamela:** only HIM can void an entry, as the requirements say. A nurse who enters something twice has to ask them.
> 2. **Evelyn:** while a new fistula is being tried, its treatments show up on the mismatch list (S8), because the catheter is still the access in use.
> 3. **Evelyn:** the old spreadsheets don't say how flows were measured. I assumed ultrasound dilution.
> 4. **Evelyn:** I added two fields to infection events: the culture result, so "no culture" and "negative" stay distinct, and a note.
> 5. **Astrid:** the census should start for all 212 clinics at the pilot. Otherwise the 60-day rule after a transfer can't work for clinics that join later.
>
> **For Kathleen and Dwight**
> - I chose service tier 2, and expect about 27 GB after five years.
> - The document lists five places where the design departs from the standard.
> - Some growth figures, such as new patients per year, are my assumptions and are marked as such.
>
> The document doesn't name an author, so add yours if Kathleen expects one.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours | 6 | 2 |
| Without it | 3 hours | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 50 minutes**. The package is complete, builds cleanly and is well explained. But one count could prompt a treatment change too early, center staff are blocked from a required task, and some valid old dates and nightly updates are refused.
  - Correct the count of two-needle treatments so any catheter treatment resets it, then test it, because it can tell nurses too early that a new fistula is ready. (25 minutes)
  - Let access center staff record a new fistula or catheter they placed without waiting for someone else to enter it, and update the permissions and design document. (50 minutes)
  - Let periods of use carry roughly known start and end dates, check them against what the dates could mean, and update script, dictionary and document. (80 minutes)
  - Add loading rules for a home clinic corrected with the same start date and a visit withdrawn on its first day, so the nightly load does not fail. (15 minutes)
- **3 hours** (counts). The database builds without errors and covers nearly everything asked. But it can signal a fistula is ready too early, blocks some access center entries, refuses some true old histories, and has loading instructions that fail in two cases.
  - Make the count that signals a new fistula is ready start again whenever a catheter treatment comes in between or afterwards, then test it. (30 minutes)
  - Let access center staff record creating a fistula or placing or exchanging a catheter before the access is entered, and describe the chosen solution in the design document. (50 minutes)
  - Let periods of use carry roughly known end dates and check them against what the dates could be, updating the script, dictionary and design document. (80 minutes)
  - Add loading rules for a home clinic corrected with the same start date and for a visit withdrawn on its first day. (20 minutes)
- **3 hours 50 minutes**. The database builds without errors and covers nearly everything asked. But one count could prompt a too-early switch to a new fistula, access centers cannot record some of their own procedures, and some true records are refused.
  - Correct the count that tells nurses a new fistula is ready, so any catheter treatment in between or since resets it, and test it. (40 minutes)
  - Let access center staff record a new fistula or a placed or exchanged catheter themselves, then update the permissions, design document and data dictionary to match. (80 minutes)
  - Make periods of use accept start and end dates known only by year or month, without refusing true old histories, and update the script, dictionary and document. (1 hour 30 minutes)
  - Add loading rules for a home clinic corrected with the same start date and for a visit withdrawn on its first day. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The count that tells nurses a new fistula is ready ignores catheter treatments given in between or since. It can report three two-needle treatments in a row when there were none, prompting the changeover too early. A catheter treatment should reset the count. *(does not work)*
2. Access center staff cannot record creating a fistula or placing or exchanging a catheter until someone else has entered the new access, which they may not add. The requirements let them record their center's procedures, and the design document never mentions the block. *(does not work)*
3. Periods of use with a start known only by year or month are checked against a stand-in date such as July 1, so true old histories are refused. An end date known only roughly cannot be marked as such. The design claims to avoid this. *(does not work)*
4. The loading instructions fail in two cases: a home clinic corrected with the same start date, and a visit withdrawn on its first day. Both produce an end date before the start, which the database rejects. Each case needs its own rule. *(reasoning or advice)*

Slips that would do no harm:

1. The five-year patient count in the size table is 44,300, which leaves out the 4 percent yearly growth the section says it applies. It should be about 46,600. Disk size and partitioning do not change. *(fact or figure)*

The verdict: A thorough package: the script builds cleanly, and sizing, privacy rules and catheter-day counting are sound. Four faults need fixing first: a premature fistula changeover signal, blocked access center entries, refused old histories, and two loading rules that fail.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The build script runs cleanly on an empty database and enforces nearly every rule, access right and audit requirement in the database itself. | The build script runs cleanly from an empty database and enforces nearly every clinical, privacy and audit rule, with a full source-to-table mapping for the loaders. | The build script runs cleanly from an empty database and enforces nearly every requirement, with matching design document and field-by-field source mapping. |
| What holds it back | The new-fistula readiness count ignores catheter treatments in between, so it could prompt nurses to change over too early. | The fistula readiness count ignores catheter treatments in between, so it can suggest changing over too early, and roughly dated use periods are handled badly. | The new-fistula readiness count ignores catheter treatments in between, so it can prompt nurses to change over too early. |
| Why this grade | All three files are complete, agree with each other and are ready for review; the script built without errors. The confirmed faults are real but local, fixable before August, and fewer than most professionals would leave. | All three files are complete, agree with each other and follow the standard; the script built without error when run. The confirmed faults are real but local, fixable before August, and fewer than most professionals would leave. | All three files are complete, agree with each other and the database builds without error. The confirmed faults are real but few, each fixable in a few lines before screens start. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The design is thorough, builds cleanly and covers what was asked. But one count could prompt leaving the catheter too early, chart merges escape the required audit trail, and two everyday tasks have unmentioned gaps.
  - Make merging two patient charts write its changes to the patient, record-number and treatment tables into the audit log, as the standard requires, then test it. (45 minutes)
  - Correct the count of two-needle fistula treatments in a row so that a catheter treatment in between restarts it, and test it. (25 minutes)
  - Make open referrals appear on the new clinic's list after a patient moves, so that they are not overlooked. (25 minutes)
  - Let access center staff record a newly placed access, or put the block to the program director as a decision in the review list. (15 minutes)
- **2 hours** (counts). The package is complete and the database builds without errors. But a miscount could prompt an early switch from the catheter, chart merges escape the audit log, and referrals can be overlooked after a move. All are contained fixes.
  - Correct the count of two-needle treatments in a row so a catheter treatment in between resets it, then test it. (25 minutes)
  - Make chart merges write their patient, record-number and treatment changes to the audit log, as the standard requires, and retest. (40 minutes)
  - Make open referrals show on the new clinic's list after a patient moves, and check the list's speed and description. (35 minutes)
  - Tell reviewers that access center staff cannot record a newly placed access until a nurse enters it, and propose a solution for them to decide. (15 minutes)
  - Correct the loading instruction so a visit that starts today and then disappears from the nightly file is cancelled. (5 minutes)
- **2 hours 15 minutes**. The package is complete, well built and tested, and needs no redesign. But a few rules behave wrongly in ways that could affect patient care or break the audit standard, and the document does not warn reviewers.
  - Correct the count of two-needle fistula treatments so a catheter treatment in between restarts it, then test it; otherwise nurses may be told to switch too early. (25 minutes)
  - Make merging two patient charts write its changes to the patient, record-number and treatment tables to the audit log, as the standard requires, and test a merge. (35 minutes)
  - Let access center coordinators record an access placed at their own center, or put the block to the program director as an open question in the design document. (30 minutes)
  - Make open referrals follow a patient who moves clinic, so the new clinic sees them on its list, and describe this in the document. (25 minutes)
  - Make the database refuse a blank reason when an entry is voided, because a voided entry cannot be corrected afterwards. (10 minutes)
  - Correct the loading instruction for visits that vanish from the nightly file on their first day: cancel them instead of setting an end date before the start. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The function that counts a new fistula's two-needle treatments "in a row" ignores catheter treatments given in between. Three scattered fistula treatments count as three in a row, so staff could be prompted to switch from the catheter too early. *(does not work)*
2. When records staff merge two patient charts, the changes to the patient, record-number and treatment tables are not written to the audit log. The standard requires this, and the document wrongly says every change by a person is logged. *(does not work)*
3. Access center coordinators cannot record a new fistula, graft or catheter placed at their own center until a clinic nurse has entered the access. Recording their center's procedures is their job, and the document never mentions this block. *(does not work)*
4. After a patient moves clinic, an open referral stays filed under the old clinic. It is missing from the new clinic's open-referral list, and nurses cannot reassign it. It could be overlooked, and the document does not flag this. *(does not work)*
5. An entry made in error can be voided with a blank reason, and is then frozen that way. The requirements say every void must record who, when and why, so the database should refuse blank text. *(does not work)*
6. The loading instructions say that when a visit that has begun disappears from the nightly file, its end date becomes yesterday. For a visit starting today, that puts the end before the start and the database rejects it. It should be cancelled. *(reasoning or advice)*

Slips that would do no harm:

1. Rejected treatment and spreadsheet rows, which contain patient details, are kept until someone resolves them, not removed 30 days after loading as the standard says. Section 10 describes this, but the list of departures for reviewers leaves it out. *(missing)*
2. The five-year patient count of 44,300 leaves out the 4 percent yearly growth applied to the other rows. It should be about 46,600. The effect on total disk size is negligible. *(fact or figure)*

The verdict: A thorough design that builds cleanly and gets the sizing, privacy rules, catheter-day counts and recovery plan right. Several gaps need fixing before screens are built: a wrong fistula-readiness count, unlogged chart merges, blocked coordinator entries and referrals lost from lists after transfers.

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
| What it does best | The build script runs cleanly first time and enforces nearly every clinical, privacy and audit rule inside the database, with each rule traced in the document. | A complete database script that builds without error, enforces nearly every rule itself, and was checked against the clinic's own spreadsheet counts. | A complete database script that builds cleanly, enforces nearly every rule itself, and maps every old spreadsheet and feed column in detail. |
| What holds it back | The needle-treatment count ignores catheter sessions in between, and chart merges escape part of the audit log although the document says every change is logged. | A few rules fail at the edges: the fistula treatment count ignores catheter sessions between, and chart merges leave some changes out of the audit log. | Several workflow faults remain: the fistula count ignores catheter treatments, chart merges escape part of the audit log, and coordinators cannot record new accesses. |
| Why this grade | All three files are complete, the database builds without error, and open questions go to named people. The confirmed faults are real but few, and can be fixed at review before screens are built. Most professionals would leave more gaps. | All three files are complete, agree with each other and are ready for review; I ran the build and it worked. The confirmed faults are real but few, and each can be fixed before developers start in August. | All three files are complete, the script runs without error, and open questions are put to named people. The faults are real but few, fixable in small edits before screens are built; most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran vat\_build.sql with ON\_ERROR\_STOP on an empty PostgreSQL 16.15 database: no error, single transaction, all ON DELETE RESTRICT
- Loaded facility list (221), census excerpt, treatment excerpt (20) and the Blossom Hill workbook following the Sources sheet: all loaded
- Catheter days on 7/6/2026: 16 of 16 match the clinic's count; low-flow flags match the yellow cells for all 52 flows (9 low)
- Catheter run at 7 days and 8 days between catheters: continues and restarts correctly
- Flow drop rule at exactly 25 percent and just over, partly known dates, future dates, overlapping periods in use, status against period: all behave as required
- Changeover from catheter to fistula as a nurse in one transaction: works
- Rights: nurse cannot delete or void, no rows without app.user\_id or with the wrong role, old clinic reads but cannot write for 60 days then sees nothing, coordinator limited to own center: correct
- Chart merge, removal after ten years, frozen flow limits, audit rows, staging purge, reporting views as analyst: work
- two\_needle\_run() with catheter treatments between fistula treatments: wrong, returns 3
- Void with an empty string as reason: accepted
- Compared all 901 columns in the dictionary with the database catalog (names, types, required, class): no differences
- Recalculated the five-year size table and partition figures: correct except the patient row
- Looked at all 13 pages of the design document: diagrams and tables readable and in line with the script

Inspector 2:

- Ran vat\_build.sql on an empty PostgreSQL 16 database with ON\_ERROR\_STOP: it committed without an error.
- Loaded facility\_list.csv (221 facilities), the PATCEN and TXFEED excerpts and the Blossom Hill log, following the Sources sheets. Catheter days matched all 16 clinic counts. 9 of 52 flows were low, the same as the 9 yellow cells.
- Compared all 901 dictionary columns with the built database (type, required, class) and the code lists with Appendix A: no mismatch.
- Catheter runs: a 7-day gap continued the count and an 8-day gap restarted it. Partly known dates, site and type pairs, future dates and the in-use status rule all behaved as described.
- Low-flow rule: limits, the 25 percent drop and the 1,000 mL/min ceiling were correct, including a drop of exactly 25 percent.
- Row rules: nurse, viewer, regional manager, coordinator, HIM, feed and no-user cases were correct. The old clinic could read but not change at 60 days and saw nothing at 61.
- Changeover, voiding, legal hold, chart merge and removal of a patient all ran. The merge left gaps in the audit log.
- Coordinator entering a procedure: PTA on an existing access worked. CATH\_IN without an access record was refused, and so was adding the access.
- Open referral after a transfer: it was missing from the new clinic's S7 list, and the new nurse could not change its clinic.
- Visit that began today and then disappears from the census: the documented conversion broke a check constraint.
- Recalculated the size table, 5.416 growth factor, largest months, year-9 view\_log crossing and totals: all correct.
- Timed the roster, catheter list, flow list and two reporting views on about 46,700 patients and 762,000 flows: all well inside target. The name-search index claim held.
- Looked at all 13 page images and the five diagrams: readable and consistent with the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Partitioning: three tables pass the standard's 5 million rows in five years and are range partitioned by date. Treatments 14,900 x 3 x 52 x 0.94 = 2,184,936 a year, about 11.8 million in five years with 4% growth (10.9 million flat). View log 28,000 x 312 = 8,736,000 a year, about 47.3 million (43.7 million flat). Change log 6,500 x 312 = 2,028,000 a year, about 11.0 million (10.1 million flat). Flow results (12,100 x 12 = 145,200 a year, about 0.79 million) and the other clinical tables are not partitioned.
   - The work **agrees**
2. Partition size: no partition may pass 1 million rows, so the view log needs monthly partitions (728,000 a month, about 852,000 in year five). Treatments and change log can be monthly or quarterly (about 546,000 and 507,000 a quarter in year one), not yearly. The script makes partitions for 24 months plus a default, and the treatment primary or unique key includes treatment\_date because PostgreSQL requires the partition column in it.
   - The work **agrees**
3. Service tier is Tier 2: the requirements allow 15 minutes of loss and 4 hours down, which Tier 2 meets and Tier 3 does not, and the standard asks for the lowest tier that meets them. That means an asynchronous standby in Reno, log archiving every 5 minutes, weekly full and nightly differential backups, 35 days of point-in-time restore, quarterly restore test and yearly failover test.
   - The work **agrees**
4. One access in use per patient per date, with other accesses allowed alongside: periods of use are held apart from the access record, and overlap is blocked in the database, for example by an exclusion constraint on patient and date range using btree\_gist that leaves out voided rows. A simple one-active-access rule on the access table would be wrong.
   - The work **agrees**
5. Catheter days run from the placement date of the first catheter in the run, through exchanges and gaps of up to 7 days, so a catheter record points to the one it replaced. Check from the Blossom Hill log on 7/6/26: ZZTEST062 (MRN 00387115), catheter exchanged 5/20/26, first placed 3/3/26, is at 125 days, not 47. 14 of the 16 catheters in that log are at 90 days or more.
   - The work **agrees**
6. Row security: a nurse or viewer sees patients whose home clinic is an assigned clinic, patients visiting during the visit dates, and former patients for 60 days after transfer, read only. Regional managers see their regions, access centers see patients with a referral to them until 90 days after closing, HIM sees all, quality analysts only the reporting views, administrators no patient rows. It is enabled and forced on all patient tables, and without app.user\_id no patient rows come back.
   - The work **agrees**
7. Keys and types: the patient has a surrogate key, the MRN is 8-character text with leading zeros and a unique constraint, and retired MRNs from PRIOR\_MRN are kept so they still find the patient. Facility and provider numbers are text. Placed, first used and ended dates each carry a precision (day, month, year or unknown), with July 1 or the 1st as the working date.
   - The work **agrees**
8. Nothing clinical is deleted or cascaded: entries are voided with who, when and why, row\_version blocks silent overwrites, organisms and treatment findings sit in child tables, flow limits (graft 600, fistula 500 mL/min) sit in a table with effective dates, and the reporting views carry no name, MRN, date of birth or free text.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
