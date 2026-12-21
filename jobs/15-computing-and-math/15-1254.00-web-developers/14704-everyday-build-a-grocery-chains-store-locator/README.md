# Build a grocery chain's store locator database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14704

> **O\*NET task:** Develop databases that support Web applications and Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design, load and deliver the SQLite database, build script and queries behind a supermarket chain's new store pages, including department and holiday hours. |
|:---|:---|
| Employer (invented) | Tolliver Markets, Inc. (regional supermarket chain, about 9,000 employees), Asheville, NC |
| To hand over | Zip with SQL schema, Python build script, SQL query file and built SQLite database |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WEB-4187: Build the store locator database**
>
> Tolliver Markets, Inc., Asheville, NC
>
> | | |
> |---|---|
> | Requested by | Jacqueline Dunn, Manager, Web Applications |
> | Assigned to | Web Development |
> | Priority | High |
> | Opened | Fri 11 Dec 2026 |
> | Due | Wed 16 Dec 2026, noon |
>
> The new store pages on tollivermarkets.com go live on Friday the 18th, ahead of the Christmas hours. They need a database behind them. The old site had holiday hours typed into page text, and last year eleven stores showed the wrong ones. That will not happen again.
>
> Build that database in SQLite, with the build script and the queries the app will call.
>
> Attached:
>
> - `store_master_2026-12-04.xlsx`: Real Estate's store list, plus department hours
> - `pharmacy_hours_export.csv`: pharmacy hours and phone lines
> - `holiday_hours_2026-27.xlsx`: Store Operations' final holiday schedule
> - `legacy_store_urls.csv`: addresses from the old site that must redirect
> - `locator_query_contract.md`: what the pages ask for. Query names, parameters and columns are fixed.
> - `WDS-07_published_sqlite_files.docx`: our database standard. Follow all of it.
>
> The source data is final. Load it as it stands. New exports will come in the same layout, and the same script must rebuild from them.
>
> Hand over one zip, `locator-db.zip`, containing:
>
> 1. `schema.sql`
> 2. `build.py`, run as `python build.py --src <folder> --out locator.db`
> 3. `queries.sql`, all eight queries in the contract
> 4. `locator.db`, built from the attached files
>
> Thuy Hussain's team drops `locator.db` and `queries.sql` straight into the app, so the names must match exactly. Abebe Cunningham reviews the schema against WDS-07 before release.
>
> No separate documentation. Put what a maintainer needs to know in comments in the files. Close the ticket with a short note giving row counts by table and anything in the sources you had to interpret.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WDS-07\_published\_sqlite\_files.docx](inputs/WDS-07_published_sqlite_files.docx) · Word document, 37 KB
- [holiday\_hours\_2026-27.xlsx](inputs/holiday_hours_2026-27.xlsx) · Excel workbook, 7 KB
- [legacy\_store\_urls.csv](inputs/legacy_store_urls.csv) · CSV table, 10 KB
- [locator\_query\_contract.md](inputs/locator_query_contract.md) · text, 6 KB
- [pharmacy\_hours\_export.csv](inputs/pharmacy_hours_export.csv) · CSV table, 5 KB
- [store\_master\_2026-12-04.xlsx](inputs/store_master_2026-12-04.xlsx) · Excel workbook, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [locator-db.zip](output/locator-db.zip) · ZIP archive, 47 KB

Covering note. The graders had it too.

> **WEB-4187: ready to close. `locator-db.zip` has the four files, and `locator.db` is built from the attached sources.**
>
> **Row counts**
>
> | Table | Rows |
> |---|---|
> | department | 5 |
> | service | 8 |
> | store | 76 (70 open, 1 temporarily closed, 2 coming soon, 3 closed) |
> | store_department | 289 |
> | store_service | 301 |
> | weekly_open_period | 2,272 |
> | holiday | 6 |
> | holiday_chain_rule | 20 |
> | holiday_store_rule | 24 |
> | legacy_path | 196 |
> | build_source | 7 |
>
> **Testing**
> - **Queries:** All eight return the contract's columns, and the contract's samples match exactly. I also checked results against a separate reading of the raw sources: every store's hours for Dec 11 to Jan 7, "open now" through the holidays, and every redirect. There were no differences.
> - **SQLite version:** I ran the queries on 3.45 and 3.53, read-only. I did not have 3.50, which the web servers run.
>
> **What I interpreted in the sources**
> - **Coming soon (204, 206):** Hours, phone and services are TBD, so these stores have a page but no departments or services yet. They will load when an export has them.
> - **Departments:** A store has a department only if the sources give hours for it. Stores 57, 161 and 179 therefore show no deli, and 13 stores show no curbside.
> - **24-hour stores (31, 116, 134):** On "Close" days they open at 00:00 and shut at the stated time.
> - **Dec 26 and Jan 2:** These dates appear only as exceptions for the store department at the three 24-hour stores. Only that department carries the "Reopening" note.
> - **Closing times before 5 AM:** These are read as the next day. The only ones in the files are the 1 AM fuel closings at nine stores.
> - **Redirects:** The list has 209 lines, and 13 repeat another path in different case, which leaves 196. Closed stores 12 and 52 go to stores 5 and 158. Store 64 has no replacement and goes to `/stores`.
> - **"Open now" closing time:** For a pharmacy before lunch, `closes` is 13:30, when lunch starts, not the end of the day.
>
> **For future exports**
> - The build stops if two sources disagree, for example a store marked RX = Y with no pharmacy hours, or one date with two holiday names.
> - It also stops if the folder holds two versions of the same export, so remove the old one first.
>
> **For Abebe:** Two UNIQUE constraints, on `department.sort_order` and `build_source`, create indexes no query uses. I kept them as data rules under WDS-07 section 1, and `schema.sql` says so.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database rebuilds identically from the supplied files, and its answers match the samples and the holiday schedule. The two known faults don't affect Friday's launch; the script one stops with a clear message and publishes nothing wrong.
- **Nothing** (the middle answer). The database rebuilds cleanly, matches the sample answers and shows correct holiday hours and redirects. The two known faults don't affect the delivered data; one would only stop a future build, with a clear message.
- **Nothing**. The database rebuilds identically from the supplied files, and the queries I ran match the agreed examples, including holiday hours. The two known faults don't affect the delivered data; one would only stop a future rebuild, with a clear message.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Change the build script to accept a Store Exceptions sheet with headings but no rows, keep the empty-sheet stop for other sources, and test with an emptied copy.
- **15 minutes** (counts). Change the build script's sheet reader to accept an empty Store Exceptions sheet as zero rows, still rejecting other empty sources, then test with an emptied sheet and re-zip.
- **15 minutes**. Let the build script accept a store exceptions sheet with headings but no rows, still rejecting other empty sheets, then test with such a workbook and re-zip.

**Confirmed mistakes**

Mistakes that matter:

1. The build script stops and produces no database if a future holiday workbook lists no store exceptions. That is a valid schedule, meaning every store follows the chain hours, so it should load as zero rows. *(does not work)*

Slips that would do no harm:

1. The table recording which source files were loaded is meant to refuse duplicates, but it accepts the same CSV file twice because the sheet name is blank. The rule should cover CSV files too. The delivered data has no duplicates. *(does not work)*

The verdict: The database rebuilds cleanly from the supplied files, and its store, hours, holiday, distance and redirect results checked out correct. The one real weakness is that a future holiday file with no store exceptions would stop the rebuild.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All eight queries return correct hours, including holidays, pharmacy lunch breaks and after-midnight closings, and they match the contract's published samples. | Holiday rules, lunch closures and after-midnight hours all come out right, matching the contract's samples, from a database that rebuilds identically. | Every query I ran returned correct hours, including holidays, lunch closures and after-midnight closings, and matched the contract's sample results. |
| What holds it back | The rebuild script stops if a future holiday workbook has no store exceptions, though that is a valid schedule. | The build script refuses a valid future holiday workbook with no store exceptions, so someone must patch it before that rebuild works. | The build script refuses a future holiday workbook that lists no store exceptions, so a valid schedule would stop the rebuild. |
| Why this grade | The database rebuilds identically from the sources, gives correct holiday hours and follows the house standard closely. Its one real fault affects only a future file, fails with a clear message and is quick to fix. | The database can go live now: store hours, holidays, search and redirects returned correct answers when run. The one real fault affects a possible future rebuild, and it stops with a clear message instead of publishing wrong hours. | The database is ready to drop in for Friday's launch, gives correct holiday hours and follows the company standard closely. Its one real fault affects an unusual future file, stops with a clear message and is quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database rebuilds from the sources, and its answers match the agreed samples and holiday schedule. The two faults don't affect this release: one would stop a future build with a clear message, the other changes no data.
- **Nothing** (the middle answer). The database rebuilds identically from the sources, and the sample pages I ran match the contract. The two known faults don't affect this release: one stops a future rebuild with a clear message, the other duplicates nothing.
- **Nothing**. I rebuilt the database and got the same contents. The sample hours, distances and redirects I ran match the request. The two known faults don't affect this release; one only stops an unusual future rebuild, with a clear message.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Let the build script accept an empty store exceptions sheet as zero exceptions, keep the empty-table stop for every other source, and test with and without exceptions.
- **15 minutes** (counts). Let the build script accept an exceptions sheet with headings but no rows as zero exceptions, keep the empty check for other sources, note this in the comments, and test a build.
- **15 minutes**. Change the build script to accept an exceptions sheet with headings but no rows, still rejecting other empty sources, note this in its comments, then test and re-zip.

### Confirmed mistakes

Mistakes that matter:

1. The build script refuses a holiday workbook that lists no store exceptions and writes no database. A schedule where every store follows the chain hours is valid, so it should load as zero exceptions. The handover note does not mention this limit. *(does not work)*

Slips that would do no harm:

1. The schema and the note to the reviewer say a uniqueness rule stops a source file being recorded twice. It does not work for CSV files, because their sheet name is blank and SQLite allows repeats. The delivered data has no duplicates. *(does not work)*

The verdict: The database rebuilds exactly from the sources, and the holiday hours, open-now results, store searches and redirects checked were all correct. The main weakness is that the build script will reject a future holiday schedule that has no store exceptions.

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
| What it does best | Holiday, lunch-break and after-midnight hours come out right in the live queries, with the contract's samples matched exactly. | Holiday, lunch-break and after-midnight hours came out right in every check I ran, and the delivered database rebuilds identically from the attached files. | Every store's holiday hours come out right, from dated rules applied to usual hours, and the results match the contract's samples. |
| What holds it back | The build script rejects a valid future holiday workbook that has no store exceptions, and the handover note does not say so. | The build script refuses a valid holiday workbook with no store exceptions, and neither the note nor the comments warn of it. | The build refuses a valid future holiday workbook that has no store exceptions, and the handover note does not warn about it. |
| Why this grade | The database rebuilds cleanly, every query I ran gave the right hours and redirects, and the house standard is followed closely. The one real fault affects an unusual future file and stops loudly rather than publishing wrong hours. | The database can go live as delivered: it matches the contract's samples, closely follows the house standard and stops on bad data. The one real fault affects an unusual future file and fails with a clear message. | The database is ready for launch: it rebuilds cleanly, and the holiday hours, searches and redirects I ran were right. The one real fault stops a future rebuild with a clear message and never shows wrong hours. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt from inputs/ with build.py: exit 0, and every table matches the shipped locator.db (build\_source compared without id and load time)
- Row counts in the message (76/289/301/2,272/6/20/24/196/7, and 70/1/2/3 by status) all match the database
- week\_hours against my own reading of the sources: all 76 stores, 7 start dates including Christmas, New Year and 2027, no differences
- open\_at against my own calculation: 25 days x 22 times x 5 departments (2,750 calls), including after midnight, lunch and holidays, no differences
- redirect: all 209 listed paths, each as given, upper case and lower case, correct; closed stores 12, 52 and 64 go to store 5, store 158 and /stores; unknown path returns no row
- store\_by\_slug, store\_departments and store\_services for every store, and the store\_index order and row count: all correct
- stores\_near: the contract sample matches, and 5 other searches with filters match a separate distance formula
- Ran week\_hours, stores\_near, open\_at and redirect read-only on SQLite 3.50.4 (the web servers' 3.50 line): they run and give the expected results
- EXPLAIN QUERY PLAN: every store, slug and path lookup uses a primary key or the slug index
- user\_version 1, journal\_mode delete, integrity\_check ok, foreign\_key\_check empty, no internal columns or reason codes found in the file
- About 20 broken-source builds (bad hours, phone, date, store number, duplicates, conflicting redirects): each stopped with exit code 1 and the file, row and value, and left no partial file
- Renamed sources with new dates, a reopened store 26 and a newly closed store: all build cleanly
- Message claims on stores with no deli (57, 161, 179), 13 with no curbside, nine 1 AM fuel centers and 13 case-duplicate paths: all true

Inspector 2:

- Read the brief, contract, WDS-07 and all source files, then wrote a separate parser of the raw sources to compare against.
- Rebuilt with build.py on SQLite 3.53.1: all tables match the shipped locator.db, apart from load times.
- Row counts in the message all match: 289 store\_department, 301 store\_service, 2,272 weekly\_open\_period, 196 legacy\_path and the rest.
- week\_hours: 3,420 store and start-date combinations from 5 Dec to late January, including holidays, lunch closures, store 26 and the coming-soon and closed stores. 0 differences.
- open\_at: 3,180 date, time and department combinations, including after midnight, 13:29 and the holidays. 0 differences.
- redirect: every listed path, as written and in upper case. 0 differences; an unknown path returns no row.
- stores\_near: 216 combinations of point, radius, department and service against my own haversine. 0 differences, and the contract sample matches.
- store\_by\_slug, store\_departments, store\_services and store\_index: values, order, phone fallback and column names are correct.
- EXPLAIN QUERY PLAN: single-store, slug and path queries all use keys. All queries run on a read-only connection.
- WDS-07 file checks: user\_version 1, journal\_mode delete, integrity\_check ok, foreign\_key\_check empty. No internal columns or text found in the file.
- About 30 altered-source builds: unreadable values stop with file, row and value and leave no partial file. Renamed exports, a newly opened store and a newly closed store all build.
- Altered source with a header-only Store Exceptions sheet: the build fails with exit code 1.
- Constraint probes on a copy of the database: bad phones, dates and case-only duplicate paths are rejected. A duplicate CSV row in build\_source is accepted.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stores: 76 rows in the master = 70 open, 1 temp closed (#26), 2 coming soon (#204, #206), 3 closed (#12, #52, #64). store\_index returns 73 rows (all but the closed ones).
   - The work **agrees**
2. Departments: 289 store-department pairs = 71 store, 68 deli, 58 curb, 48 rx, 44 fuel. The 71 are the open and temp-closed stores; rx comes from the pharmacy CSV and matches RX = Y in the master. There are 301 store-service pairs. If lunch closures are stored as split intervals there are 2,272 regular-hours rows.
   - The work **agrees**
3. Redirects: 209 lines in legacy\_store\_urls.csv collapse to 196 distinct paths ignoring case. /store-details.aspx?id=12 goes to /stores/black-mountain-nc-5, id=52 to /stores/asheville-nc-158, id=64 to /stores (no replacement), each in any letter case.
   - The work **agrees**
4. open\_at on 2026-12-24 for rx: 45 at 15:30 (48 less temp-closed #26, less #78 and #131, which close at 3p), 0 at 13:45 (lunch closure still applies), 0 at 16:00 (chain close 4p). Store at 17:00: 68 (70 less #78 and #131).
   - The work **agrees**
5. open\_at on 2027-01-01: rx at 11:00 = 7 stores (8, 31, 55, 116, 134, 170, 176), all from store exceptions; store at 09:00 = 69 (all 70 open stores except #125).
   - The work **agrees**
6. Past midnight: fuel at 00:30 on 2026-12-19 (Saturday) = 9 stores (8, 72, 83, 99, 110, 116, 143, 164, 170), closes 01:00, from Friday's 5a-1a hours. Fuel at 00:30 on 2026-12-21 (after a Sunday) and 2027-01-01 (after the 11p holiday close) = 0.
   - The work **agrees**
7. week\_hours for store 31 from 2026-12-21 = 40 rows. Dec 24: store 00:00-18:00, rx 08:00-13:30 and 14:00-16:00, fuel 05:00-20:00. Dec 25: all five departments closed. Dec 26: store 06:00-24:00, note 'Reopening after Christmas'. Dec 27: store 00:00-24:00. Store 26 returns every department closed; store 204 returns no rows.
   - The work **agrees**
8. stores\_near 35.5951, -82.5515, 10 miles, rx, no service: stores 31 (1.6), 3 (2.2), 158 (2.8), 110 (4.5), 188 (5.6), 72 (7.0), 85 (8.2), 170 (10.0; unrounded 9.968). With 25 miles, fuel and ev: 31, 72, 134, 42.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
