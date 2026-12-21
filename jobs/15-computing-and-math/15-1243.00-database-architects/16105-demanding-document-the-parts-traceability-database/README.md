# Document the parts traceability database schema

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16105

> **O\*NET task:** Document and communicate database schemas, using accepted notations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Document an existing rail-parts database, with diagrams, a data dictionary and a cover note, for outside developers and for field inspectors who have never seen a schema. |
|:---|:---|
| Employer (invented) | Brinton Rail Technologies, Pittsburgh, PA |
| To hand over | PDF diagram set, Excel data dictionary and two-page Word cover note |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 60) |
| Left for a person after the AI | **40 minutes**, so 98.9% of a person's time is saved (three judges: 32 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **REQ0048813  TRACE schema documentation for Corliss**  
> Opened by: Randy Williams, Enterprise Applications  
> Date: Wed, July 8, 2026  
> Assigned to: Data Architecture  
> Priority: 3  
> Site: Turtle Creek Works, Pittsburgh
>
> Hi there! So, the short version: we need TRACE written down properly, and nobody has done it since Marisol's drawing in 2019.
>
> TRACE is the parts traceability database (every valve, wheelset and bearing we make, what went into it, which rail car it ended up on). Corliss Data Services starts August 3 building the parts history feed off it. They will NOT get a login. What you give them is all they'll have to write their queries from, so please make it something a stranger can trust.
>
> The other audience is Crystal Morales and her field inspectors. Her email is attached, it's worth reading. Page one is really for them. She also wants a worked example and I said yes, sorry, or you're welcome.
>
> What I need back:
>
> 1. The diagrams, one PDF. Overview first, then the detailed sheets.
> 2. The data dictionary, one Excel workbook, all the tables in production today. Put Crystal's car list on a tab in there too.
> 3. A cover note to the Corliss developers, Word, two pages at most. What they need to know before they write their first query, plus the recall example worked through: how you got from the heats to the cars, how many cars, whose.
>
> Olga's standard (DM-STD-014) applies to the lot. She will check, she always does.
>
> Attached: the schema and code scripts Danielle pulled in June, the 7.4 release script that went in at the end of June, a copy of the data you can open on your own machine plus Brenda's notes on it, the standard, the 2019 drawing, and the two emails. Please use July 6 as the as-of date, since that's when the copy was taken.
>
> You can't get onto production from where you are and Wei's on the Salt Lake cutover now, so work from what's here. If you have to make a call on something, make it and say so in the note.
>
> Oh, and please document it, don't redesign it! I know it's tempting. There's a 7.5 coming and that's a different ticket.
>
> I'm out from Thursday, back on the 20th. Just attach everything to this ticket when you're done.
>
> Thank you!!  
> Randy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DM-STD-014\_Documenting\_Database\_Schemas\_rev3.docx](inputs/DM-STD-014_Documenting_Database_Schemas_rev3.docx) · Word document, 39 KB
- [QA\_copy\_readme.txt](inputs/QA_copy_readme.txt) · text, 1 KB
- [TRACE\_ERD\_2019\_v3.1.pdf](inputs/TRACE_ERD_2019_v3.1.pdf) · PDF, 4 KB
- [TRACE\_QA\_copy\_20260706.sqlite](inputs/TRACE_QA_copy_20260706.sqlite) · SQLite database, 3.2 MB
- [TRACE\_prod\_code\_20260612.sql](inputs/TRACE_prod_code_20260612.sql) · SQL code, 14 KB
- [TRACE\_prod\_schema\_20260612.sql](inputs/TRACE_prod_schema_20260612.sql) · SQL code, 56 KB
- [TRACE\_release\_7.4.0\_deploy.sql](inputs/TRACE_release_7.4.0_deploy.sql) · SQL code, 4 KB
- [email\_Crystal\_recall\_example.eml](inputs/email_Crystal_recall_example.eml) · email, 2 KB
- [email\_Wei\_TRACE\_handover.eml](inputs/email_Wei_TRACE_handover.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TRACE\_Cover\_Note\_Corliss.docx](output/TRACE_Cover_Note_Corliss.docx) · Word document, 40 KB
- [TRACE\_Data\_Dictionary\_2026-07-06.xlsx](output/TRACE_Data_Dictionary_2026-07-06.xlsx) · Excel workbook, 73 KB
- [TRACE\_Data\_Model\_2026-07-06.pdf](output/TRACE_Data_Model_2026-07-06.pdf) · PDF, 139 KB

TRACE\_Data\_Model\_2026-07-06.pdf (the first 1 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="TRACE_Data_Model_2026-07-06.pdf, page 1" width="420"></a>

TRACE\_Cover\_Note\_Corliss.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TRACE_Cover_Note_Corliss.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Randy,
>
> The TRACE documentation is finished: the diagrams, the data dictionary and the two-page note to Corliss. I worked from the scripts and the July 6 copy, and ran nothing on the production server.
>
> **Crystal's answer:** 28 cars have metal from the RC-2026-004 heats on them today, and they belong to 8 owners. 26 are clear and 2 are doubtful, **GBKX 1518 and OBTY 7941**. The same emergency portion is recorded in the valves of both cars, so both need looking at. Her full list is the "Cars RC-2026-004" tab. Two more tabs cover 19 cars I left off and why, and seven recalled parts not on any car.
>
> **Two production problems shouldn't wait until you're back on the 20th.** I documented both and fixed neither.
> 1. **The one-assembly check is off.** Release 7.4 switched off the trigger that stops a part being recorded in two assemblies, and never switched it back on. Nine parts were double-recorded between June 29 and July 2, all at Altoona, including the one behind the two doubtful cars. It will keep happening until the trigger is back on.
> 2. **The nightly recall job still reads the old single-heat column.** TRACE's own recall list is missing 39 of the 60 recalled units for RC-2026-004, and is empty for RC-2026-005. Nobody should work from it.
>
> **Calls I made**
> - Heat 235717 was withdrawn from the recall on July 2, so I didn't count it. Twelve cars carry metal from that heat and no recalled one. They are on the "Cars left off" tab if Crystal wants them back.
> - Where Wei's email and the scripts disagreed, I followed the scripts. The main cases are the foreign keys, the one-assembly rule, time zones, and whether a unit can have more than one side table.
> - The meanings of three code columns aren't written down anywhere, so I worked them out from the data. HR's employee table wasn't scripted, so its keys are shown as not known. The note to Corliss says both.
>
> **Limits**
> - Row counts come from the cut-down copy (6,687 of about 2.3 million units). They show that a problem exists, not how common it is.
> - I tested the recall query on the copy in SQLite form. The SQL Server version needs one run before anyone relies on it.
>
> **Before it goes to Corliss**
> - Fill in "Author" on the seven sheets and "Prepared by" in the workbook. I left both blank because Olga's standard makes whoever signs answerable for the contents.
> - Is it all right for Corliss to see the recall cars and owners by name? They are in the workbook, in the note and, for one car, on sheet 1.
> - The note names you for questions. If someone else is covering while you're out, change the name.
>
> Crystal's inspectors only need sheet 1 of the diagrams, which follows one real heat to one real car in five steps.
>
> Files are in /work/output:
> - TRACE_Data_Model_2026-07-06.pdf
> - TRACE_Data_Dictionary_2026-07-06.xlsx
> - TRACE_Cover_Note_Corliss.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The diagrams, dictionary and recall answer are sound, and the 28 cars and 8 owners check out. But the outside developers have only these files, and a few lines in their note would mislead them. The required author name is missing.
  - Correct what zero means in the note, diagram sheet 5 and dictionary: the part was never itself fitted to a car, and no replacement was recorded. (15 minutes)
  - Put the responsible person's name in the empty Author box on all seven diagram sheets and on the workbook's "Prepared by" line, as the company standard requires. (12 minutes)
  - Add to the developer note that every old Greensburg claim's link to a part is unconfirmed, not only the 24 that match nothing. (5 minutes)
- **40 minutes** (counts). The diagrams, dictionary and recall answer are sound and thorough. But the outside developers have only these files, and three statements in their note would lead them to wrong results. The required author names are also missing.
  - Correct what customer 0 means in the note, diagram sheet 7 and dictionary: the part itself was never fitted to a car, though it may be inside something that was. (15 minutes)
  - Say in the note and on diagram sheet 5 that a replacement number of 0 means none was recorded, not that no replacement was made. (10 minutes)
  - Put the author's name on all seven diagram sheets and in the workbook, as the company standard requires, and reissue the PDF. (10 minutes)
  - Warn in the note that every old Greensburg claim is unconfirmed, including the 94 that appear to match a part. (5 minutes)
- **40 minutes**. The diagrams, dictionary and recall answer are sound; I recounted 28 cars and 8 owners. But outside developers rely on these pages alone, and a few statements would mislead their queries. The required author names are also missing.
  - Correct what zero means for customer and replacement part, in the developer note, diagram sheets 5 and 7, and the dictionary: never fitted to a car, and none recorded. (25 minutes)
  - Put the responsible person's name in the empty Author box on all seven diagram sheets and the Prepared by line in the workbook, as the company standard requires. (10 minutes)
  - Add to the developer note that all 118 old Greensburg claims have unconfirmed part links, not only the 24 that match nothing. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The developer note says customer 0 means nobody has the part yet. Castings, wheels, axles and bearings inside assemblies stay at 0 even while on a customer's car: 4,230 in the copy. It really means the part was never itself fitted to a car. *(fact or figure)*
2. The note and sheet 5 say a replacement number of 0 means no replacement. It means none was recorded: 356 of the 443 'Replaced' jobs hold 0, so developers would miss most replacements. *(fact or figure)*
3. The cover note warns only of 24 old Greensburg claims that match no part. The 94 that do match are also unreliable: 15 predate the part's manufacture. The dictionary says to treat them all as unconfirmed; the note does not. *(missing)*
4. The Author box is blank on all seven diagram sheets, though the company standard requires it. The message admits this, but the client received only a finished PDF to fill in. *(missing)*

Slips that would do no harm:

1. The sheet 6 legend says exactly one of the linked lines applies to every hold. Six old 'kit' holds match none, and the database still accepts that type, so it should say at most one. *(fact or figure)*
2. The dictionary says out-of-date status dates affect valve portions removed in 2026. They affect removals in every year since 2018: 38 of the 56 cases are from before 2026. *(fact or figure)*
3. The link from test runs to work order steps (R045) is marked fully guaranteed. The database skips the check if either of its two columns is empty, so it should be marked 'partly', like the similar link R044. *(fact or figure)*

The verdict: Thorough, clear documentation with the right recall answer: 28 cars, 8 owners, doubtful ones flagged. The developer note misstates what zero means for customers and replacements and underplays unreliable old claims. The required author name is also blank on every sheet.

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
| What it does best | The recall trace is right: 28 cars and 8 owners, with the two doubtful cars flagged, the cars left off explained, and the query supplied. | It gets the recall answer right, 28 cars and 8 owners with two flagged doubtful, and shows non-database people how to trace it. | It gets the recall right, 28 cars and 8 owners, traces it plainly from heat to car, and catches a disabled safeguard in production. |
| What holds it back | The developer note gives the wrong meaning for two zero values and under-warns about old Greensburg claims, though the dictionary has all three right. | The developer note misstates what zero means for customers and replacement parts, and does not warn that the matching old Greensburg claims are unreliable. | The developer note misstates what zero means for customers and replacement parts, so Corliss could misread stock and miss most replacements. |
| Why this grade | My own check of the data gave the same 28 cars and 8 owners. The diagrams are clear and follow the standard, and it found two live production faults. The wrong lines in the note are quick to fix. | All three documents are complete and usable, and the recall count checks out against the data. It caught hidden traps most would miss, including a disabled safeguard. A few wrong sentences and blank author boxes are quick fixes. | The car count checks out against the data, all three documents are complete and readable, and hidden database faults are flagged. A few misleading notes and blank author boxes need quick fixes; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 7.4 schema from the June script plus the release script and compared it with the Columns tab: 46 tables and 294 columns (plus 7 for hr.Employee) match on type, empty rule, key role and default
- Compared all 66 foreign keys with the Relationships tab: parent, child, join columns, minimum, identifying or not, and delete rule all agree; disabled, untrusted and re-enabled keys are described correctly
- Re-ran the recall trace for RC-2026-004 in my own query: 3 live heats, 60 units, 35 top items, 28 cars, 8 owners, 2 doubtful. All match
- Ran the submitted query logic in SQLite form: 28 cars, 2 doubtful
- Checked every row of the car tab (valve, owner, fitted date, castings, heats) against the data: all correct
- Checked the 19 cars left off and the 7 parts not on a car: correct. The shortcut counts of 9, 17 and 31 are also correct
- Recalculated about 60 counts quoted in the notes (1,178 purged orders, 37 lost heats, 24 and 15 legacy claims, 58 inspection misses, 440 readings, 187 of 291 claims, inches/mm cutoff, badge join): all correct
- Checked what customer 0 means in the data: 4,230 components inside units now on cars carry customer 0, so the note's explanation is wrong
- Checked ReplacementUnitId 0 against the action codes: 356 of 443 'Replaced' actions hold 0, so the note's explanation is wrong
- Looked at all 7 diagram sheets: 11 x 17, vector, smallest text 7 pt, no lines through boxes, table limit kept, legend on every sheet; the Author box is empty on all of them
- Cover note is two pages and contains the worked example; the codes tab (108 rows) and the table row counts match the copy

Inspector 2:

- Rebuilt the RC-2026-004 trace from the SQLite copy: 3 live heats, 60 units, 35 top-level items, 28 cars, 8 owners, 2 doubtful (GBKX 1518, OBTY 7941). All match the cover note, the tab and sheet 1.
- Checked the wrong-count shortcuts (9, 17, 31 cars), the 12 withdrawn-heat cars, the 19 cars left off and the 7 parts not on a car: all reproduce.
- Applied the 7.4 script to the June schema and compared it with the Columns tab: all 46 tables agree on column, type, nullability and default.
- Compared all 66 foreign keys in the Relationships tab with the scripts for parent, child, delete rule, minimum and identifying status: no differences.
- Recounted table rows, codes and the orphan and quirk figures (1,178; 37; 24; 185/41; 440; 58; 62 of 1,108; 187 of 291; 176 of 448): all match.
- Read the T-SQL recall query line by line and ran the same logic in SQLite: it gives the same 28 cars. Not run on SQL Server.
- Viewed all 7 PDF sheets: 11x17, vector, smallest text 7.0 pt, crow's-foot ends match the dictionary. Found one false arc on sheet 6.
- Tested the 'customer 0' statement against units inside assemblies now on cars: it fails for 4,230 components.
- Tested the UnitStatus note about removed portions by year of removal: stale dates go back to 2018, not only 2026.
- Cover note is two pages, as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCOPE. 41 tables are drawn: 40 tables in TRACE after release 7.4 plus hr.Employee, which is a synonym for a table in another database. Six are listed but not drawn: core.UnitStatusHistory, stg.EdiInspectionRaw, stg.LegacyClaim, dbo.Unit\_bak\_20240311, dbo.tmpHeatFix, ops.JobLog. Drawing hr.Employee as an external table is fine, and so is leaving ref.CodeValue off the lines and recording code sets in the dictionary. After 7.4 there are 66 declared foreign keys. Business rules narrower than the database, such as "one open installation per unit", belong in notes: two filtered unique indexes enforce one open row per unit and one per car position, but a unit has many installations over time (up to 5 in the copy).
   - The work **agrees**
2. READING THE LINE ENDS. The house standard says to draw what production will accept. A column that may be empty gives zero or one at the parent end. A child that may have no rows gives zero at the child end. A unique constraint on the linking column makes the child end zero or one. For links that are not enforced, either "zero or one" or "exactly one" at the parent end is acceptable when the column is required, provided the line is marked as not enforced. ReturnAuth to WarrantyClaim is one to one because ReturnAuthId carries a plain unique constraint. In SQL Server that also allows only a single empty value in the whole table, and one claim already uses it, which is why usp\_ClaimCreate invents placeholder return authorizations (176 in the copy: 118 from the legacy load, 58 from the application). Nonconformance points at exactly one of a unit or a heat lot, enforced by a check constraint. IE has no symbol for that, so a note is right.
   - The work **agrees**
3. UNDECLARED LINKS, rows that fail to match. InspectionReport to Car: 58 of 1,260 after trimming and converting (828 fail if the text is compared as it stands). InspectionReport to Nonconformance: 2 of 14. ReturnAuth to Unit on part and serial: 7 of 234; another 38 have a serial and no part number and cannot be matched safely, because serials repeat across parts. Hold: all U, L and S rows match; 6 K rows point at a retired kit table. TestRun to Employee.BadgeNo: 0. NcrAction to AppUser: 0. AppUser to Employee: 0, with 3 service accounts empty. ReplacementUnitId: 724 of 811 are 0, the rest all match. hr.Employee cannot have a foreign key because it is in another database. Employee.SiteCd to Site may also be listed and is not an error.
   - The work **agrees**
4. ENFORCEMENT. FK\_Unit\_WorkOrder disabled, 1,178 bad rows, caused by the seven-year purge. FK\_LotConsumption\_HeatLot enabled, not trusted, 37. FK\_WarrantyClaim\_Unit enabled, not trusted after 7.4, 24. FK\_TestRun\_TestProcedure enabled and trusted, 185 rows skipped, 41 of them naming unknown procedures. The other foreign keys have no bad rows. Because production cannot be reached, it is reasonable for the work to say that these states come from the scripts and to suggest a check of sys.foreign\_keys and sys.triggers.
   - The work **agrees**
5. SUBTYPES. Some modelling tools draw IE subtypes as boxes inside the Unit box instead of a half-circle; accept that if it is clear that the subtypes may overlap. Counts in the copy: bearing and sensor 110, valve and wheelset 2, no subtype row 3,099 of 6,687.
   - The work **agrees**
6. RECALL RC-2026-004 (RecallId 5). Lots in RecallHeatLot: 5358 (heat 235215), 5505 (231005), 5584 (235504) are live. 5641 (235717) was withdrawn on 2 July 2026 and is left out. Units that used those lots, plus every assembly above them through rows with no RemovedDt, come to 115. Of these, 28 are on cars now, each on a different car. Casting to portion to valve is two levels, and 11 of the 28 cars are found only that way. The cars, by owner: Blue Ridge Aggregate Lines: BRAX 2051, BRAX 690698. Cardinal Hopper Trust: CHTX 174444, TFKX 407790. Delmar Coastal Railroad: DLC 4627, DLC 5791, DLC 90939. Great Basin Car Company: BRAX 5723, GBKX 1518, GBKX 345896, GBKX 65346, GBKX 8340. Lake & Mon Valley Railroad: LMVR 6660, LMVR 83739. Ohio Bend Terminal Railway: DLC 7137, OBTY 7941. Prairie Union Grain Cars: PUGX 55035, PUGX 593698. Three Forks Car Leasing: TFKX 161696, 190868, 193703, 343016, 34403, 346459, 438980, 47495, 7027, 94614. The doubtful car is OBTY 7941: portion EP-4100-1 serial 2300329 was fitted to valve 2100158 (on OBTY 7941) on 14 February 2024 and to valve 1600001 (on GBKX 1518) on 30 June 2026, with the first row never closed.<br>Wrong answers and what causes them: 17 lots joined straight to installations, or only one level climbed; 9 only the old Recall.HeatLotId; 6 the old column without assemblies, or the RecallUnit table; 31 closed assembly rows included; 34 closed installations included; 37 both included; 40 withdrawn lot included. Counting owners by reporting mark is wrong for TFKX 407790 (Cardinal Hopper Trust), BRAX 5723 (Great Basin) and DLC 7137 (Ohio Bend). Using Unit.CurrentCustomerId is wrong for TFKX 94614.
   - The work **agrees**
7. OTHER COLUMN FACTS. BackToBackMm: 288 wheelsets pressed before 1 March 2021 read 53.101 to 53.369 (inches), and 272 after read 1348.8 to 1355.6 (mm). FailureDt equals ReceivedDt on 187 of the 291 claims entered through the application. The SysStartTime and SysEndTime columns of a system-versioned table are always UTC in SQL Server; in the copy they run 4 or 5 hours ahead of ChangedDt. Customer 0 is a real row meaning unassigned, and 5,476 units carry it. Any clear wording of these points earns the credit, wherever in the three files it appears, unless the criterion names a place.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Constraints that exist but do not guarantee anything. FK\_Unit\_WorkOrder is scripted as disabled in the June schema. FK\_LotConsumption\_HeatLot is scripted WITH NOCHECK and then enabled. FK\_WarrantyClaim\_Unit looks sound in June, but release 7.4 step 5 turns it off and back on without WITH CHECK, which leaves old rows unverified. A professional reads both scripts, knows the difference between disabled and not trusted, counts the bad rows in the data copy and tells the reader to use outer joins.
- A two-column foreign key with one optional column. FK\_TestRun\_TestProcedure is enabled and trusted, but SQL Server skips the check when RevNo is empty, and usp\_ServiceTestPost leaves it empty. A professional knows the rule, looks for rows that slipped through and finds 41.
- Subtypes that overlap. Wei's email and the 2019 drawing both say a unit is only one kind of thing. usp\_UnitCreate and 110 rows show that bearings with sensors are two. A professional draws inclusive subtypes and treats the two valve-and-wheelset units as errors.
- The recall path. The answer needs the new RecallHeatLot table from release 7.4 (not Recall.HeatLotId and not RecallUnit, whose nightly job still reads the old column), leaves out the withdrawn lot, climbs assemblies level by level through open rows only, then uses open installations and the car's owner. Joining lots straight to installations gives a believable but wrong 17.
- The disabled trigger. The June code script shows the one-parent trigger enabled, release 7.4 step 6 disables it, and nothing turns it back on. Nine components now have two open parents. One of them is in the recall and makes one car doubtful.
- Links nobody declared, one of which is a lure. TesterId is described as an employee id and matches EmployeeId about 93% of the time, but the code scans a badge and the view joins on BadgeNo, where every row matches. Railroad car numbers match only after trimming and converting.
- A clash in notation. In IE, dashes already mean non-identifying, so dashes cannot also mean "not enforced", and colour does not survive the plotter. A professional adds a tag or symbol of their own and explains it in the legend.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Twelve listed relationships show the right minimum and maximum at both ends on the diagram. | Find these lines on the detailed sheets. Each end carries two marks: bar = one, circle = zero, crow's foot = many. Written below as parent end / child end. (1) Unit-Installation: exactly one / zero or many. (2) Site-Installation: zero or one / zero or many. (3) ReturnAuth-WarrantyClaim: zero or one / zero or one. (4) and (5) Unit-UnitGenealogy, two lines with roles parent and child: exactly one / zero or many. (6) WorkOrder-Unit: zero or one / zero or many. (7) TestProcedure-TestRun: zero or one / zero or many. (8) Unit-Nonconformance: zero or one / zero or many. (9) HeatLot-RecallHeatLot: exactly one / zero or many. (10) Customer-Customer (parent customer): zero or one / zero or many. (11) Unit-UnitStatus: exactly one / zero or one (exactly one is also accepted at the child end if the insert trigger is cited). (12) Unit-ShipmentUnit: exactly one / zero or many. At least 11 right. |
| c2 | 7 | Line styles separate identifying from non-identifying, and unenforced relationships carry a different mark that survives black-and-white printing. | Solid lines where the parent's key is part of the child's primary key (HeatLot-LotConsumption, Shipment-ShipmentUnit, Recall-RecallHeatLot, Unit-UnitGenealogy). Dashed where it is not (Site-WorkCenter, Car-Installation, PartRevision-Unit), even though WorkCenter and Unit have unique keys containing those columns. Relationships the database does not guarantee carry something else, such as a text tag or a symbol defined in the legend. Neither plain dashes nor colour alone is used for that. |
| c3 | 6 | Diagram and dictionary describe production after release 7.4, not the June script. | All six: ref.Carrier is gone and Shipment has CarrierNm instead of CarrierId; qa.RecallHeatLot is present; Installation.InstalledSiteCd may be empty; Unit.SerialNo is varchar(30); Part.LegacyPartNo is gone and InspectionReport.NcrNo is present; Recall.HeatLotId is still there (its removal was pulled from the release) and may be empty. |
| c4 | 10 | Relationships with no declared foreign key are found, joined correctly and marked as not enforced. | At least 10 of these 11 appear in the relationship list with the right join: Hold to Unit, to HeatLot and to Shipment (SubjectId, chosen by SubjectTypeCd U, L, S); InspectionReport to Car (trimmed CarInitial = ReportingMark and CarNo converted to a number = CarNumber); InspectionReport.NcrNo to Nonconformance.NcrNo; TestRun.TesterId to Employee; AppUser.EmployeeId to Employee; NcrAction.OwnerId to AppUser.UserId; ShopVisitAction.ReplacementUnitId to Unit (0 means none); ReturnAuth PartNo plus SerialNo to Unit; TestReading.CharSeq to TestCharacteristic through the procedure and revision on TestRun. |
| c5 | 5 | TestRun.TesterId is documented as the badge number, joining to Employee.BadgeNo and not EmployeeId. | Dictionary and relationship list both say badge number and join to BadgeNo. The work says that the stored description ("Employee id of the tester") is wrong. Evidence: the view vw\_TestRunDetail joins on BadgeNo, and all 3,036 tests match a badge, while 214 match no EmployeeId. |
| c6 | 8 | Three foreign keys production does not fully guarantee are identified, with correct state and bad-row count. | FK\_Unit\_WorkOrder is switched off: 1,178 units point at work orders that no longer exist. FK\_LotConsumption\_HeatLot is on for new rows but was never checked against old ones: 37 bad rows. FK\_WarrantyClaim\_Unit is in the same state, because release 7.4 turned it off and back on without rechecking: 24 bad rows. "Enabled but not trusted" is the trade term. |
| c7 | 7 | The work explains that the TestRun to TestProcedure foreign key is skipped whenever RevNo is empty. | Says that SQL Server does not check a two-column foreign key when either column is empty, so this constraint, though on and trusted, lets any procedure number in if RevNo is empty. Gives the size of the gap: 185 test runs have no revision, and 41 of them name a procedure that does not exist (for example TP-118, SHOP-STD). |
| c8 | 5 | The one-assembly-at-a-time rule is reported as not enforced in production today. | Release 7.4 step 6 disables trigger trg\_UnitGenealogy\_OneParent and never enables it, so a component can now have two open parents. Nine components do, all with a second row dated 29 June 2026 or later. The work warns the reader not to assume one parent and does not repeat Wei's statement that the trigger stops it. |
| c9 | 7 | Valve, wheelset, bearing and sensor are drawn as overlapping, incomplete subtypes of Unit. | Uses the IE subtype symbol in its inclusive form, without the X that means "only one of". Notes say a unit may have more than one: 110 bearings with built-in sensors have both a bearing and a sensor row, and usp\_UnitCreate does this on purpose for smart parts. Notes also say many units have none (3,099 here). The two units with both valve and wheelset rows are called data errors, not a pattern. |
| c10 | 10 | The recall example gives 28 cars for RC-2026-004, counted by car owner. | 28 cars, or 27 plus one named as doubtful. By owner: Three Forks Car Leasing 10, Great Basin Car Company 5, Delmar Coastal Railroad 3, and 2 each for Lake & Mon Valley Railroad, Prairie Union Grain Cars, Cardinal Hopper Trust, Ohio Bend Terminal Railway and Blue Ridge Aggregate Lines. Owner comes from Car.OwnerCustomerId. The path shown is recall, heat lots not withdrawn, units that used them, up through every level of open assembly rows, open installations, car, owner. |
| c11 | 4 | The doubtful car in the recall list is kept on the list and explained. | OBTY 7941 and GBKX 1518 both trace to the same emergency portion (part EP-4100-1, serial 2300329), which has two open parent assemblies. Both cars stay on the list with a note that the part can only be on one of them. The later row (30 June 2026) points to GBKX 1518, so OBTY 7941 is the doubtful one. |
| c12 | 8 | The detailed sheets can be read and followed at printed size. | Open the detailed sheets at 11 x 17 inches. Text is sharp and at least about 7 point. Every line can be followed from one table to the other without guessing. No line runs through a box or over text. The end marks can be told apart, and related tables sit near each other. It looks like something a professional data modeller would hand over. |
| c13 | 5 | The overview page lets a field inspector see how a heat number leads to a rail car. | One page in business words (heat, part or unit, assembly, car, owner, recall). It has no table names, column names or data types. The route from heat to car stands out, including the fact that a part may be built into a bigger assembly. The relationship ends are still shown correctly, with a plain key or sentences that explain them. Roughly 8 to 18 boxes. |
| c14 | 7 | The dictionary warns about six columns whose stored meaning or obvious reading is wrong. | At least five of: WheelsetUnit.BackToBackMm holds inches (about 53) for the 288 wheelsets pressed before March 2021 and millimetres after; WarrantyClaim.FailureDt is filled with the received date when the failure date is unknown; UnitStatus.SysStartTime and SysEndTime are in UTC, not Eastern; Recall.HeatLotId is superseded, holds at most the first lot and is empty on new recalls; ReturnAuth contains 176 placeholder rows (status PH) that are not real returns; RecallUnit lists only units that used the first lot directly, so it is not the full affected list. |

Fatal mistakes:

- The diagrams or the dictionary describe only the June script and ignore release 7.4, so the reader is given a table that no longer exists (Carrier) and is missing one that does (RecallHeatLot).
- The work presents a redesigned or corrected schema as if it were the one in production.
- The diagrams are missing, cannot be opened, or are too small or tangled to read.
- The detailed diagrams leave out the marks at the line ends, so nobody can tell one from many.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
