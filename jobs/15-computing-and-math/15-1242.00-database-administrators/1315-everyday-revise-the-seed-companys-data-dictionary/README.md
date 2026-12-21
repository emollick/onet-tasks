# Revise the seed company's data dictionary

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1315

> **O\*NET task:** Revise company definition of data as defined in data dictionary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a seed company's data dictionary to match new council decisions and a database release, and write the script that loads the revised column descriptions. |
|:---|:---|
| Employer (invented) | Kuna Bench Seed Company, Boise, ID |
| To hand over | Excel data dictionary (version 3.7) and T-SQL description script |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, January 16, 2026
>
> SEEDOPS data dictionary: handover
>
> I start on the Caldwell warehouse project Monday, so version 3.7 of the dictionary is yours. Nothing has been drafted. The January 6 council decisions and release R2026.01 both have to go into it. Noah Santos reviews it on Thursday, January 22, and it is published on Monday, January 26. The stewards and the report writers work from it that morning.
>
> Two files go to Noah:
>
> 1. `SEEDOPS_Data_Dictionary_v3.7.xlsx`, the complete dictionary. Same sheets, same columns, same order as 3.6, with the change log carried on from where I stopped.
> 2. `SEEDOPS_descriptions_v3.7.sql`, the script that brings the column descriptions in the database into line with 3.7.
>
> What you have:
>
> - `SEEDOPS_Data_Dictionary_v3.6.xlsx`, the published version
> - `DGC_Minutes_2026-01-06.docx`, the council's decisions
> - `R2026.01_deploy.sql`, what Jin deployed on January 10, with the November hotfix at the end
> - `catalog_columns_2026-01-15.csv` and `code_values_2026-01-15.csv`, pulled from production yesterday
> - `DG-STD-02_Data_Dictionary_Standard_rev3.pdf`, the standard
>
> How I want it done:
>
> - The council decided what things mean. The wording is yours, and it has to meet the standard. Do not paste in the minutes or Jin's comments.
> - Carry each decision through every term, column and code it touches, not only the ones the minutes name.
> - Types and nullability come from the catalog extract, not from the deploy script.
> - Leave every other entry exactly as it is. Some of the old definitions are poor. They have their own cleanup in the spring.
> - Every change is in the log with its authority. Noah checks the log against the sheets line by line.
> - Some columns in production have no description or an old one, because I fell behind. The script has to put those right too.
>
> Put "Database Administration" under Prepared by.
>
> Lars Sanchez

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DG-STD-02\_Data\_Dictionary\_Standard\_rev3.pdf](inputs/DG-STD-02_Data_Dictionary_Standard_rev3.pdf) · PDF, 6 KB
- [DGC\_Minutes\_2026-01-06.docx](inputs/DGC_Minutes_2026-01-06.docx) · Word document, 40 KB
- [R2026.01\_deploy.sql](inputs/R2026.01_deploy.sql) · SQL code, 10 KB
- [SEEDOPS\_Data\_Dictionary\_v3.6.xlsx](inputs/SEEDOPS_Data_Dictionary_v3.6.xlsx) · Excel workbook, 32 KB
- [catalog\_columns\_2026-01-15.csv](inputs/catalog_columns_2026-01-15.csv) · CSV table, 16 KB
- [code\_values\_2026-01-15.csv](inputs/code_values_2026-01-15.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEEDOPS\_Data\_Dictionary\_v3.7.xlsx](output/SEEDOPS_Data_Dictionary_v3.7.xlsx) · Excel workbook, 43 KB
- [SEEDOPS\_descriptions\_v3.7.sql](output/SEEDOPS_descriptions_v3.7.sql) · SQL code, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lars, version 3.7 and the description script are both finished and ready for Noah's review on Thursday. I had no SQL Server here, so **the script has not been run**. Please have it run once against a test copy before Monday the 26th.
>
> **Dictionary**
> - It now has 22 terms, 16 tables, 158 elements and 53 codes. Every entry from 3.6 is still there, in the same order.
> - The log continues from CHG-0207 to CHG-0306, 100 rows. I replayed it against 3.6, and it accounts for every difference in the sheets. Types and nullability match the January 15 extract.
> - `BinNo`, `FaxNo` and lot status OLD are Retired. `IsOrganic` is Deprecated until R2026.07.
> - Layla's 33 entries move to Abebe, with one log row per sheet.
> - Approved by is blank until Noah signs off.
>
> **Script**
> - It covers 42 columns: 21 with no description and 21 with an old one. Eight of the 42 are your backlog, where 3.6 was already right.
> - The other 112 columns already match and are not listed.
> - It compares each description with the live database first, so a second run changes nothing.
>
> **Assumptions to confirm**
> - **`IsCreditHold`:** the steward is Lauren Padilla, because it sits in the Sales area. Accounting sets the value, and the council named no one.
> - **`ReleasedDtm`:** I described it as Mountain time. Jin's script says so only for `PlacedDtm`.
> - **Crop year columns:** Derivation Rule is blank on all three. The release shows a one-time recalculation, not how new rows are set.
>
> **Questions**
> 1. For Noah: should "Contract year" stay as a synonym for Crop year? The council said the signing date makes no difference, but it did not remove the synonym, so I left it.
> 2. For Jin: what moves an Available lot to Awaiting test once its retest date passes? The release did this once, and I found nothing in it that repeats. Without a regular job, some lots will stop matching the new definition of Available.
>
> **For the report writers:** `IsOnTime` is 0 for orders that have not shipped as well as for late ones. Late-order counts need to filter on `ShipDate`.
>
> Files are in output/:
> - SEEDOPS_Data_Dictionary_v3.7.xlsx
> - SEEDOPS_descriptions_v3.7.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every council decision and database change is carried through and logged. Data types match production, and the script corrects exactly the 42 descriptions that need it. One definition closely echoes the minutes, but it is accurate and harms nothing.
- **Nothing** (counts). Every council decision and database change is carried through correctly, the log matches the sheets, and the script covers exactly the columns needing it. One definition stays close to the minutes' wording, but its meaning is right.
- **Nothing**. Every council decision and database change is carried through correctly and logged. The script covers exactly the 42 descriptions that need fixing. One definition stays close to the minutes' wording, but it is accurate and misleads nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The definition of an active grower, in both the term and the column entry, copies the council minutes' sentence almost word for word. The request said to write fresh wording and not paste in the minutes. The meaning is still correct. *(wording)*

The verdict: The dictionary and script are complete and accurate: every council decision is carried through, types match production, the log matches the sheets, and the script covers exactly the 42 columns needing it. The only slip is one definition copied from the minutes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every council decision is carried through all affected terms, columns and codes, and the script updates exactly the 42 database descriptions that needed it. | Every council decision and schema change reaches all affected terms, columns and codes, and the script covers exactly the 42 descriptions needing repair. | Every council decision is carried through all affected terms, columns and codes, with log and script matching the sheets exactly. |
| What holds it back | The active grower definition follows the council minutes almost word for word, although the request asked for fresh wording. | The active grower definition repeats the council minutes almost word for word, though the request asked for fresh wording. | The active grower definition repeats the council minutes almost word for word, though the request asked for fresh wording. |
| Why this grade | Types match production, untouched entries stayed untouched, and the log accounts for each change with its authority. The script is safe to run twice. Most experienced people would miss a few knock-on changes in a job this detailed. | My checks found the dictionary, change log and database script agreeing with each other and with the production extract. Most professionals would miss a few knock-on changes or log rows; this missed none that matter. | Checked against the production extracts, the dictionary, its 100 log rows and the 42-column script all agree. Most professionals would miss a few knock-on changes or log lines. The one slip is borrowed wording that is still correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dictionary carries every council decision and database change, its log matches the sheets, and the script covers exactly the right 42 columns. The two slips are only in the covering message. The trial run is routine.
- **Nothing** (the middle answer). The dictionary carries every council decision and database change correctly, its log matches the sheets, and the script lists exactly the right 42 columns. The two slips are only in the covering message; the planned test run is routine.
- **Nothing**. The dictionary and script match the council's decisions, the release and the production extract, and the log accounts for the changes. The two slips are only in the covering message. The script's test run is normal release routine.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. Reword the message's note to report writers: count late orders only where both ship date and promise date are filled in, because a blank in either also gives 0.
- **5 minutes** (counts). Reword the message's note to report writers: count an order as late only when ship date and promise date are both filled in and the on-time flag is 0.
- **5 minutes**. Reword the message's note to report writers: count an order as late only when ship date and promise date are both filled in and the on-time flag is 0.

### Confirmed mistakes

Mistakes that matter:

1. The message tells report writers that filtering on ship date is enough to count late orders. Promise date can also be blank, and a shipped order without one is marked 0 too, so it would be counted as late. Both dates must be present. *(reasoning or advice)*

Slips that would do no harm:

1. The message says eight of the 42 script columns were old backlog where version 3.6 was already right. The number is seven; the customer credit hold column was never in 3.6. The script itself is correct. *(fact or figure)*

The verdict: The dictionary and script are complete and accurate: every council decision and database change is carried through and logged. The only faults are in the cover message: incomplete advice on counting late orders, and a harmless miscount of backlog columns.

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
| What it does best | Every council decision is carried through all affected terms, columns and codes, and the script covers exactly the 42 columns that need fixing. | Every council decision is carried through all the terms, columns and codes it touches, and the log and script match the sheets exactly. | Carries every council decision through all affected terms, columns and codes, with a log and script that match the sheets and production extract exactly. |
| What holds it back | The message tells report writers that filtering on ship date is enough for late-order counts, ignoring orders with no promise date. | The message's advice on counting late orders omits blank promise dates, so a report writer following it could overcount late shipments. | The message's late-order advice ignores blank promise dates, so report writers following it could count some shipped orders as late. |
| Why this grade | Both files are complete, consistent and ready for review, with a log that matches the sheets line by line. The errors found are in the covering message, not the dictionary or script, and are easily corrected. | The dictionary and script are complete, consistent and ready for review, including knock-on changes most people would miss. The errors found sit in the covering message, not the files, and are quickly corrected. | Both files are complete and agree with each other and with production, which few people manage across 100 logged changes. The errors sit in the covering message, not in the dictionary or script, and are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Types, nullability and keys for all 154 live columns compared with the catalog extract: all match. The 4 dictionary columns not in the catalog are all Retired.
- All 120 change log rows checked. CHG-0207 to CHG-0306 replayed against 3.6: old and new values match the sheets, and no change is unlogged.
- Last Changed is 3.7 on every changed entry and untouched on every unchanged entry. The 3.6 order and the old log rows are intact.
- Stewardship handover: 5 terms, 2 tables, 23 elements and 3 codes make 33. No entry still shows Layla Bell.
- Definitions: all are 300 characters or fewer and end with a period. No replaced weight name or fiscal-year meaning remains, except as synonyms or in the retired OLD code.
- Council decisions 01 to 10 traced through terms, elements and codes: the meanings are carried correctly.
- Code Sets compared with the production code extract: all 53 codes, labels and Used By entries match.
- Script: its 42 columns and texts are exactly those that differ from the catalog extract (21 missing, 21 old), word for word with the dictionary.
- Script logic read through, not run (no SQL Server here): no syntax or second-run problem found.
- Counts in the message recomputed: 22 terms, 16 tables, 158 elements, 53 codes and 100 log rows are right. The backlog count of eight is not.

Inspector 2:

- Compared all 154 production columns with the Elements sheet: types, nullability and keys all match. The 4 columns not in the catalog are all marked Retired.
- Compared all 53 code values with the code extract: labels and used-by columns match, and none are missing or extra.
- Compared 3.6 with 3.7 cell by cell: no rows lost, original order kept, and every Last Changed value is right.
- Replayed the 100 log rows (CHG-0207 to CHG-0306) against the differences between versions: exact match. Layla's 33 entries (5, 2, 23, 3) are all reassigned.
- Checked all ten council decisions against the terms, columns and codes they touch: all carried through. No replaced weight name remains outside synonyms, and no old fiscal-year or invoice meaning remains in an active entry.
- Checked definitions: all are 300 characters or fewer, two sentences at most, and end with a period. Business names are unique within each table.
- Compared the script's 42 columns with the catalog descriptions: exactly the 42 that are missing (21) or different (21), and the text matches the dictionary word for word.
- Read through the T-SQL for existence check, exact comparison, add or update, transaction and second run: found no fault. Not run, as no SQL Server was available.
- Checked workbook layout: filters, frozen panes, column widths, print titles and grey retired rows carried on from 3.6.
- Checked the message's counts and advice against the files: two slips, listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Elements sheet ends with 158 rows: the 143 in v3.6 plus 15 new (E-0144 to E-0158): 8 LotHold columns, HardSeedPct, DormantPct, TotalViablePct, AvailableLb, OrganicCertCd, BolNo, and IsCreditHold from hotfix H2025.11. The 154 Current or Deprecated rows match the 154 catalog columns one for one; 153 Current, 1 Deprecated (IsOrganic), 4 Retired (BinNo and FaxNo join PagerNo and SalesRegionCd).
   - The work **agrees**
2. 20 existing column definitions change: ref.Crop.MinGermPct; Grower.IsActive; ProductionContract.CropYear, PricePerCleanLb, TargetYieldLbAcre; HarvestReceipt.CropYear, NetLb, MoisturePct; SeedLot.CropYear, CleanLb, OnHandLb, PlsPct, IsOrganic, RetestDueDate, IsCarryover; GermTest.GermPct; SalesOrder.ShipDate, IsOnTime; SalesOrderLine.ShippedLb, RequiredPlsPct. These follow from decisions 01 to 05 and 07 to 09. IsOrganic could arguably keep its wording if still right, but the code now means certified organic only.
   - The work **agrees**
3. 13 business terms are revised (BT-002 to BT-011, BT-014, BT-016, BT-018), three of them renamed: Usable weight to Clean weight, Dirt weight to Net received weight, Organic lot to Organic certification status. Two are added: BT-021 and BT-022 (Available weight, Total viable percentage). 'Invoice date' is removed as a synonym of Ship date. Account class is untouched because it was deferred.
   - The work **agrees**
4. Technical attributes change on 12 existing columns to match the catalog: decimal(5,2) for MinGermPct, GermPct, AbnormalPct, DeadPct; decimal(12,2) for CleanLb, OnHandLb, CommittedLb, QtyLb, OrderedLb, ShippedLb; nvarchar(80) for GrowerName (catalog max\_length 160 is bytes). The twelfth, FsaTractNo, changes only in nullability, to N.
   - The work **agrees**
5. Code Sets goes from 44 to 53 rows: 9 new (TREAT.BIOL, five HOLDRSN, three ORGCERT). Definitions change for LOTSTAT.AVL, TST and HLD, ORDSTAT.SHP, TXNTYPE.SHP and TXNTYPE.CND (it said 'usable weight'). LOTSTAT.OLD is Retired, not deleted.
   - The work **agrees**
6. Layla Bell to Abebe Duncan on 33 existing entries: 5 terms, 2 tables, 23 elements (including MinGermPct, MinPurityPct, PlsPct and RetestDueDate outside the Quality area) and 3 GERMTYPE codes. Logged as one row per sheet, four rows in all.
   - The work **agrees**
7. The script touches 42 of the 154 columns: 15 new, 20 with revised definitions, 5 never described (CodeValue.SortOrder, Field.FsaTractNo, PurityTest.InertPct, Customer.SalesRepName, SalesOrder.CustomerPoNo) and 2 stale (Location.CapacityLb, SeedLot.TreatmentCd). 21 have no property now and need sp\_addextendedproperty, including IsCarryover and IsOnTime, which lost theirs when dropped and recreated; 21 need sp\_updateextendedproperty, including IsCreditHold with its developer note.
   - The work **agrees**
8. Derivation rules change for Grower.IsActive (EXE or CMP contract, CropYear >= current year - 2), PlsPct (PurePct x TotalViablePct / 100), RetestDueDate (EOMONTH(CompletedDate, 6)), IsCarryover (CropYear &lt;= current year - 2 and OnHandLb > 0) and IsOnTime (ShipDate &lt;= PromiseDate). Change Log continues from CHG-0207, dated 2026-01-26; about 100 rows at one row per attribute.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [1315-everyday](../../../../grader-tests/1315-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
