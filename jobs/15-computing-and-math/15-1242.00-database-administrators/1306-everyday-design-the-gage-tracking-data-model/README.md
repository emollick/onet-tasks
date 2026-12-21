# Design the gage tracking data model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1306

> **O\*NET task:** Develop data models describing data elements and how they are used, following procedures and using pen, template, or computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a calibration lab's spreadsheet, paper form and walkthrough notes into a database model: a one-page diagram, a data dictionary and a table creation script. |
|:---|:---|
| Employer (invented) | Pequonnock Precision Components, Inc., Bridgeport, CT |
| To hand over | Entity relationship diagram (PDF), data dictionary (Excel) and SQL Server create script |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **5 minutes**, so 99.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **REQ-48213: Data model for gage tracking**  
> Opened: Fri 12/11/2026, 11:52 AM  
> Requested by: Glenda Cruz, Manager, Business Applications  
> Assigned to: Database Services  
> Priority: High  
> Needed by: Fri 12/18/2026
>
> Sorry, between meetings, so quick. We're getting the metrology lab and the tool crib off Bonnie's gage spreadsheet and into PlantOps. Gary starts on the screens right after New Year's and he can't until there are tables. I need the data model from you.
>
> It covers gages and their intervals, calibrations with the readings, the standards used, out of tolerance notices and the jobs they touch, and crib checkouts. Gary walked the floor with everybody Wednesday and his notes are attached. Go by those for how it works. Bonnie and Richard already corrected them.
>
> Please hand over the usual three files per DBA-STD-04:
> - ERD, one page (.pdf)
> - data dictionary on the DBA-F-11 template (.xlsx)
> - create script (.sql), SQL Server 2019, new schema called `gage`, tied into the dbo tables we already have
>
> Subject area for the file names is Gage. Soo-ah reviews, then it goes to Gary, who'll use the dictionary to map his load. So the Source column matters, please don't skimp on it.
>
> Bonnie's workbook is an extract, 250 gages plus the standards, with their cals from 2024 on and crib activity since October 1. The full one is too big to email. Same columns, and the full counts are in Gary's notes.
>
> Don't worry about permissions or loading data, those are separate tickets. If you have to make a call on something, make it and put it on the Assumptions tab. I'm in budget reviews through Wednesday.
>
> Thx  
> Glenda
>
> Attachments:
> - Gage_Walkthrough_Notes_2026-12-09.docx
> - Gage_Tracking_Master_extract.xlsx
> - MF-114_completed_examples.pdf
> - PlantOps_dbo_shared_tables.sql
> - DBA-STD-04_Data_Modeling_and_Naming_Rev5.pdf
> - DBA-F-11_Data_Dictionary_template.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBA-F-11\_Data\_Dictionary\_template.xlsx](inputs/DBA-F-11_Data_Dictionary_template.xlsx) · Excel workbook, 13 KB
- [DBA-STD-04\_Data\_Modeling\_and\_Naming\_Rev5.pdf](inputs/DBA-STD-04_Data_Modeling_and_Naming_Rev5.pdf) · PDF, 88 KB
- [Gage\_Tracking\_Master\_extract.xlsx](inputs/Gage_Tracking_Master_extract.xlsx) · Excel workbook, 99 KB
- [Gage\_Walkthrough\_Notes\_2026-12-09.docx](inputs/Gage_Walkthrough_Notes_2026-12-09.docx) · Word document, 39 KB
- [MF-114\_completed\_examples.pdf](inputs/MF-114_completed_examples.pdf) · PDF, 7 KB
- [PlantOps\_dbo\_shared\_tables.sql](inputs/PlantOps_dbo_shared_tables.sql) · SQL code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [REQ-48213\_Gage\_DataDictionary\_v1.0.xlsx](output/REQ-48213_Gage_DataDictionary_v1.0.xlsx) · Excel workbook, 33 KB
- [REQ-48213\_Gage\_DDL\_v1.0.sql](output/REQ-48213_Gage_DDL_v1.0.sql) · SQL code, 30 KB
- [REQ-48213\_Gage\_ERD\_v1.0.pdf](output/REQ-48213_Gage_ERD_v1.0.pdf) · PDF, 30 KB

REQ-48213\_Gage\_ERD\_v1.0.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="REQ-48213_Gage_ERD_v1.0.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> The three files for REQ-48213 are ready for Soo-ah to review. The model has 14 new tables in schema `gage`, tied to the existing department, location, employee, supplier and work order tables.
>
> **The create script has not been run on SQL Server 2019.** I didn't have an instance here, so I tested it on PostgreSQL with the data types and functions swapped:
> - It built cleanly, and Bonnie's whole extract loaded with no rejects.
> - Next due dates matched the sheet on all 262 gages and standards, and last good cal matched on all 20 out of tolerance notices.
> - Soo-ah should run it once on a clean copy of PlantOps before signing off.
>
> **Two things Gary should know first**
> - The etched gage ID is in a column called `GageNo`. `GageID` is the system key our standard requires.
> - For each source column in the workbook and on MF-114, the dictionary shows where it goes or why it isn't carried.
>
> **Needed before the load**
> 1. **Steven:** what are the badge numbers for the quality engineers? The notice log only has names.
> 2. **Bonnie:** who are any other techs or labs in the log back to 2019? The LISTS tab only has three techs.
> 3. **Bonnie:** is the list of 11 makers right, with the different spellings merged? The full sheet may have more.
> 4. **Gary:** do all the older outside-lab lines have a cert number, PO and cost? All 193 in the extract do, so I made them required. Lines missing any of these will be rejected.
>
> **Needed for the screens**
> 1. **Bonnie:** when is a brand-new gage due if it has never been calibrated? I left it with no due date and listed separately.
> 2. **Richard:** can someone review their own calibration? Bonnie both calibrates and reviews, so I allowed it.
> 3. **Logan:** should the crib block or only warn on an overdue gage, or a calibrate-before-use gage with no fresh cal? The notes don't say, so nothing in the model blocks it.
>
> My other calls, and the rules the screens must enforce, are on the Assumptions tab. I left "Prepared by" and the review lines on the dictionary cover blank for you to fill in.
>
> Files are in output/:
> - REQ-48213_Gage_ERD_v1.0.pdf
> - REQ-48213_Gage_DataDictionary_v1.0.xlsx
> - REQ-48213_Gage_DDL_v1.0.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 4 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The three files agree, follow the company standard and cover what the shop floor asked for. The faults are small wording slips and a blank name box. None changes the tables, and the planned review can proceed.
- **Nothing** (the middle answer). The three files agree, follow the house standard and cover the walkthrough notes. The faults are small wording gaps that mislead nobody. The script's untested state on SQL Server is openly flagged for the planned review.
- **18 minutes**. The design is complete, follows the house standard and covers what the shop floor asked for. The script has never run on the real database product, which the standard requires, and one loading instruction is missing.
  - Run the create script once on a clean SQL Server 2019 copy of the database and confirm it finishes without errors, because it was only tested on a different product. (15 minutes)
  - Add to the loading instructions that a label tolerance of "n/a" is to be loaded as empty, so Gary's load matches the dictionary. (3 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the dictionary's Source entry for the gage label tolerance, add that "n/a" in the spreadsheet's Tol column must be loaded as an empty value (NULL).
- **4 minutes** (counts). In the data dictionary's Source entry for the gage label tolerance (LabelToleranceText), add that "n/a" in the sheet's Tol column must be loaded as empty (NULL).
- **5 minutes**. In the dictionary's Columns tab, add to the label tolerance Source note (cell K45) that "n/a" on the GAGES tab must be loaded as empty (NULL).

**Confirmed mistakes**

Mistakes that matter:

1. The dictionary says a gage's label tolerance is empty for reference-only rules, but the spreadsheet holds the text "n/a" for all six. The loading instructions never say to turn "n/a" into an empty value, so the load would store it as a tolerance. *(missing)*

Slips that would do no harm:

1. The dictionary says the database ensures a gage is out to only one person at a time. It only blocks two open checkouts; overlapping checkouts already returned are accepted. That gap should be listed as a rule for the application, as it is for intervals. *(reasoning or advice)*
2. The dictionary entry for a gage's status says it is "Required when status is LTD" (limited use). That rule belongs to the restriction text. Status is always required, and the create script has this right. *(wording)*
3. The "Prepared by" box on the dictionary's cover form is blank and nothing points this out. It should name the preparer, or be flagged for filling in, before review. *(missing)*

The verdict: A sound, complete data model: the diagram, dictionary and script follow the walkthrough notes and fit the sample data. The flaws are small dictionary gaps, chiefly a missing instruction for \"n/a\" tolerances that the person loading the data would need.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The data dictionary traces every column to its exact sheet, tab and heading, with conversion rules the developer can load from directly. | The three files agree, follow the house standard closely, and give the developer exact column-by-column source mapping with lookups and data quirks already worked out. | The table design fits how the lab and crib work, and nearly every column is traced to its exact spreadsheet heading or form field with loading instructions. |
| What holds it back | The load notes miss that six reference-only rules hold the text "n/a" for tolerance, so it would load as a real value. | The load mapping misses that six reference rules hold "n/a" as tolerance, and the script was never run on SQL Server itself. | The loading instructions miss that "n/a" tolerances on six reference-only rules should load as empty, and the script was never run on SQL Server. |
| Why this grade | All three required files are complete, agree with each other and follow the house standard. The database enforces most of the shop's rules, and open questions are listed honestly with owners. The confirmed errors are small and quickly fixed. | All three files are complete, consistent and ready for review. The design handles the hard cases: interval history, standards as gages, and the renamed lab. The confirmed mistakes are small, quick fixes that don't affect the table structure. | All three files are complete, agree closely and follow the company standard. Awkward cases such as the renamed lab and missing history are handled, and open questions have owners. The confirmed mistakes are small and quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The three files agree, cover everything in the walkthrough notes and follow the house standard. The two dictionary slips are small and clear from neighbouring entries. The test run on SQL Server belongs to the planned review.
- **Nothing** (the middle answer). All three files are complete, agree with each other and follow the notes and the company standard. The two dictionary slips are harmless. The script's untested state on SQL Server is disclosed, and the planned review covers it.
- **Nothing**. The three files agree, cover everything asked for and follow the company standard. The two dictionary slips are harmless: one is plainly a misplaced note, the other leaves "n/a" on a few labels. Open questions are clearly flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the dictionary's Source entry for label tolerance, add that "n/a" in the gage sheet's Tol column must be loaded as blank (NULL).
- **5 minutes** (counts). In the dictionary's Source entry for label tolerance, add that "n/a" in the sheet loads as a blank, after checking which gages carry it.
- **5 minutes**. In the dictionary's Columns tab, add to the Source note for the gage's label tolerance that "n/a" on the GAGES sheet must be loaded as an empty value.

### Confirmed mistakes

Mistakes that matter:

1. The dictionary says label tolerance is blank for reference-only rules, but its loading instructions never say to turn the sheet's "n/a" into a blank. Followed as written, six gages in the extract would load the text "n/a". *(missing)*

Slips that would do no harm:

1. The dictionary's line for gage status says it is "Required when status is LTD". That rule belongs to the restriction text. Status is always required, and a limited-use status is what makes the restriction text required. The create script has it right. *(fact or figure)*

The verdict: A sound, complete data model: the script and dictionary agree, the business rules are covered, and it openly says the script is untested on SQL Server. Two dictionary entries need fixing: a missing \"n/a\" loading instruction and a rule copied onto the wrong line.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Turns the walkthrough notes into a sound, standard-compliant model with enforced business rules and a source given for nearly every column Gary must load. | The database enforces the shop's real rules, and the dictionary traces every source column closely enough for Gary to map his load. | Every workbook and form field is traced to a column or a stated reason for leaving it out, backed by a test load. |
| What holds it back | The loading notes miss that "n/a" tolerances should become blank, and the script was only tested on PostgreSQL, not SQL Server. | The loading instructions miss turning "n/a" label tolerances into blanks, and the script has not yet been run on SQL Server itself. | The create script was never run on SQL Server, and one loading instruction would put "n/a" text in a field meant to be blank. |
| Why this grade | All three files are complete, agree with each other and follow the house standard. The awkward cases are handled and open questions go to named people. The confirmed mistakes affect six label values and one dictionary line. | All three files follow the house standard and match each other. The design handles the hard cases, was tested against the real extract, and names who must answer each open question. The known errors are small and easily fixed. | All three files follow the company standard and agree with each other. The design enforces the shop's rules and raises the right open questions with named owners. The confirmed mistakes are small and quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted the shared dbo script and the create script to PostgreSQL types and ran them top to bottom: all 14 tables, constraints, indexes and code values built with no errors.
- Read every batch of the create script with a T-SQL parser: no failures. I had no SQL Server instance, which is the same limit the message discloses.
- Loaded the whole extract by following the dictionary's Source column: 262 gages and standards, 280 interval rows, 945 calibrations, 1,115 standards used, 58 out of tolerance jobs and 486 checkouts went in with no rejects.
- Recalculated Last Cal and Next Due by the Derived rules: all 262 match the sheet.
- Recalculated Last Good Cal by the Derived rule: all 20 notices match.
- Tried bad rows: LTD with no restriction, a second open checkout, a second current interval, MON with no months, tech and lab together, and a second notice on one calibration. All were refused.
- Entered MF-114 header data and a test point for C26-5615: accepted.
- Compared the script, dictionary and ERD column by column for name, type and nullability: all 14 tables agree.
- Checked against DBA-STD-04: names, data types, audit columns, unique natural keys, an index on every foreign key, no DROP or GRANT. All met.
- Checked the ERD: one 17 x 11 page, readable, shared tables shaded with keys only, and the optional or mandatory ends match the nullability.
- Checked the dictionary against the template: same tabs and headings, a reason for every nullable column, a source for every column, and every source column either mapped or on Not Carried.
- Checked the stated counts: 193 outside calibrations all with cert, PO and cost; 75 of 752 in-house by Bonnie; 11 makers; 5 gages and 7 standards off their type default; 3 standards at NMS; row estimates. All correct.

Inspector 2:

- Built the dbo extract plus the submitted DDL on PostgreSQL 16 with types and functions swapped: no errors. Read the T-SQL by eye for SQL Server 2019 and found nothing that would fail. Not run on SQL Server itself.
- Tried bad rows: LTD gage with no restriction, second current interval, calibration with both or neither performer, second open checkout. All were refused. Valid historic in-house and outside-lab rows were accepted.
- Compared DDL, dictionary and ERD by script: all 112 non-audit columns agree on name, order, type and nullability. Every nullable column has a reason and every column has a source.
- Recomputed next due dates for all 262 gages and standards: all match the sheet, including the blanks.
- Recomputed last good cal for all 20 OOT notices: all match. As-found OUT calibrations and notices match one to one.
- Checked stated counts: 193 outside lines with cert, PO and cost; 752 in-house, 75 by Bonnie; 1.48 standards per cal; 2.9 jobs per OOT; 5 gages and 7 standards off their type default. All correct.
- Checked the crib log: no overlapping checkouts and no unknown gage IDs, so the one-open-checkout rule loads cleanly.
- Checked foreign key indexes, unique keys, audit columns and names against DBA-STD-04: all foreign keys indexed, no DROP, GRANT or data load.
- Checked the ERD at 200 dpi: one 17 x 11 page, readable, and the relationship ends match the nullability of the foreign keys.
- Checked every workbook and MF-114 column against the Source and Not Carried entries: all are covered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Standards are gages: one Gage table holds STANDARDS tab rows too. Std 1/2/3 become a many-to-many table between Calibration and Gage (about two rows per in-house cal, no limit of three). In the extract: 262 gages (250 + 12), 945 cals, 1,115 standard-use rows.
   - The work **agrees**
2. Interval is an effective-dated history per gage (from/to dates, basis of months/CBU/REF, months only when basis is months, approver and reason nullable for old rows), with a filtered unique index for one current row. First row starts at acquisition date, or 1/1/2019 for T- tags. The extract gives 280 rows (262 current + 18 earlier from Prev Intvl / Intvl Chg).
   - The work **agrees**
3. Last Cal, Next Due, Last Good Cal, point P/F and current holder are derived, not stored. Next due = end of month of (last cal + current interval months), none for CBU, REF, retired or lost. Example: MIC-0142, calibrated 11/17/2026 on 12 months, is due 11/30/2027.
   - The work **agrees**
4. A calibration is done by exactly one of an employee or an outside lab, enforced with a CHECK on two nullable foreign keys. Lab cert no, PO no and cost apply to lab cals only. In the extract 752 are in house and 193 by labs. Temp, RH, procedure rev, reviewer and review date are nullable because migrated rows lack them.
   - The work **agrees**
5. Readings are a child table of Calibration: point no, characteristic, nominal, separate minus and plus tolerance (TPG-0317 is +.0002/-0 on GO and +0/-.0002 on NOGO), as found, and nullable as left (blank when not adjusted). decimal(12,6). About 31,000 rows a year (5,200 x 6), none at load.
   - The work **agrees**
6. Out of tolerance notice is zero-or-one per calibration (unique FK to Calibration). The Jobs Affected list becomes a table linking notice to dbo.WorkOrder with nullable disposition (NI/RI/RJ/CN) and disposition date. The extract has 20 notices and 58 notice-job rows, 3 of them undecided (two on OOT-26-061, one on OOT-26-062).
   - The work **agrees**
7. Crib checkout has separate out and return employee FKs to dbo.Employee, nullable dbo.WorkOrder FK, and a filtered unique index on gage where return date-time is NULL, so a gage is out to one person at a time. The extract has 486 checkouts, 18 open. Load about 92,000, then 48,000 a year.
   - The work **agrees**
8. Department, Location, Employee, Supplier and WorkOrder are reused from dbo. Labs are a one-to-one extension of dbo.Supplier holding the 17025 cert no and expiry: four labs, with BGC and NMS both mapping to V10482. Gage type, manufacturer and status (seven codes) are lookup tables. Gage number is unique, serial number is not and may be NULL.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
