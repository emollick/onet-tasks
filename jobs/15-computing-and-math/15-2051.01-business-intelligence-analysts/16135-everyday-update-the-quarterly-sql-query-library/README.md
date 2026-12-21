# Update the quarterly SQL query library

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16135

> **O\*NET task:** Maintain library of model documents, templates, or other reusable knowledge assets.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a uniform rental company's shared library of SQL queries up to date after a system upgrade, adding, fixing and retiring queries and updating its catalog. |
|:---|:---|
| Employer (invented) | Grandview Linen & Uniform Service, Peoria, IL |
| To hand over | Updated SQL query library file and Excel catalog |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#bi-team** | Thursday, July 9, 2026
>
> **Helen Guzman** 9:04 AM  
> Morning Jerry! The quarterly query library review is yours this time. It's meatier than usual, sorry. TexRoute 8 went in on June 20 and nothing in the book runs any more 😅
>
> **Helen Guzman** 9:06 AM  
> So I need the whole thing done for Q2. Get every query we're keeping running on v8, work through the submissions inbox, clear out anything dead or doubled up, and bring the catalog in line with all of it. Same rules as always, they're in the standards doc.
>
> **Jerry James** 9:09 AM  
> Can do. Is there something safe to test on?
>
> **Helen Guzman** 9:10 AM  
> Yep, Curtis made a sample copy on v8, 96 accounts through June 30. His change notes have a little tie-out table at the end, so you can tell if any numbers moved. The run log for the last 12 months is in the folder too.
>
> **Kyle Ivanova** 9:12 AM  
> heads up, my revenue per stop one in the inbox isn't right yet. I put a note on it
>
> **Helen Guzman** 9:13 AM  
> Also Charles left in May, so anything of his that stays goes to Omar now.
>
> **Omar Barnes** 9:14 AM  
> happy to take em 👍
>
> **Helen Guzman** 9:17 AM  
> Just send me back `query_library.sql` and `library_catalog.xlsx`, same names, with today's date as the review date. I'll put them on the share first thing Monday, before accounting and the plant managers go in for their weekly stuff. No write-up needed, the Change Log tab covers it.
>
> **Jerry James** 9:18 AM  
> Sounds good, you'll have both before Monday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [library\_catalog.xlsx](inputs/library_catalog.xlsx) · Excel workbook, 11 KB
- [library\_standards.docx](inputs/library_standards.docx) · Word document, 40 KB
- [query\_library.sql](inputs/query_library.sql) · SQL code, 23 KB
- [query\_run\_log\_2025-07\_to\_2026-06.csv](inputs/query_run_log_2025-07_to_2026-06.csv) · CSV table, 27 KB
- [rptcopy\_v8\_sample.db](inputs/rptcopy_v8_sample.db) · SQLite database, 1.3 MB
- [submissions\_inbox.sql](inputs/submissions_inbox.sql) · SQL code, 5 KB
- [texroute8\_reporting\_copy\_changes.pdf](inputs/texroute8_reporting_copy_changes.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [library\_catalog.xlsx](output/library_catalog.xlsx) · Excel workbook, 13 KB
- [query\_library.sql](output/query_library.sql) · SQL code, 30 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Both files are ready: `query_library.sql` and `library_catalog.xlsx`, with 2026-07-09 as the review date. The book goes from 17 queries to 19, and all of them run on TexRoute 8.
>
> I ran every query on Curtis's sample with Q2 dates. The three tie-out queries match his table exactly. For the 15 queries we kept, I also rebuilt the old layout from the sample and ran the Q1 versions against it, and the numbers match. Nothing has been run on the full reporting copy, so try one or two there before the files go on the share.
>
> **What changed**
> - **Retired:**
>   - REV-005, because it had no successful runs in 12 months. REV-002 shows the same surcharge total.
>   - RTE-004, because it doubled up REV-007, which is run more (71 runs to 9).
> - **Added:**
>   - ACT-006, accounts down on last year (Brittany)
>   - ACT-007, new accounts and early revenue (Omar)
>   - RTE-005, net revenue per delivered stop (Kyle)
>   - AR-002, past due invoices (Brittany)
> - **Kyle's revenue per stop:** this is fixed. His draft counted each invoice once for every stop on the route. It now agrees with REV-007 and RTE-001.
> - **Kyle's Decatur missed stops:** RTE-003 now takes a plant, so this isn't a separate query. He should pick DEC and set the minimum missed to 1.
> - **Charles's queries:** ACT-002, RTE-002 and GAR-001 now belong to Omar.
> - **ACT-004:** it had no runs in the log, but it stays because it is marked Annual.
>
> **Tell people before Monday**
> - **Plant codes:** plants are now PEO, DEC and QCY. Anyone who still enters 01, 02 or 03 will get an empty result, not an error.
> - **REV-003 months:** these now read 2026-05 instead of 202605. Column names haven't changed, but spreadsheets that match on the old plant codes or months will need updating.
>
> **My choices**
> - Omar's 90 days is a setting, because the standards don't allow fixed thresholds.
> - Brittany's year-on-year query takes credits off, as the standard says.
>
> I haven't cleared the submissions inbox. Everything in it has been dealt with, so it can be emptied.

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

- **Nothing**. All 19 queries run on the new system, match IT's check figures and return the row counts stated. The inbox requests, retirements, ownership changes and catalog follow the house rules, so both files can go on the share.
- **Nothing** (counts). All 19 queries run on the new system, match IT's check figures and return the row counts stated. The inbox, retirements, owners and catalog follow the house rules, so both files can go on the share.
- **Nothing**. All 19 queries run on the new system and return the row counts stated. Revenue figures I compared match IT's check table. Inbox requests, retirements, owners, run counts and the change log all follow the house rules.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 19 queries run on the new system, return the row counts they state and match IT's check figures exactly. Retirements, additions, owners, versions, run counts and the change log follow the library's rules. No mistakes found; it is ready to share.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 19 queries run on the new system, match IT's check figures, and return exactly the row counts stated in their headers. | All 19 queries run on the new system, return the row counts stated, and match IT's monthly revenue check figures to the cent. | All 19 queries run on the new system, match IT's tie-out figures, and return exactly the row counts stated in their headers. |
| What holds it back | Some change log lines are repetitive, and a few wrapped cells in the workbook are slightly tight when printed. | Many change log lines repeat the same long plant-code wording, so the few real changes are harder to spot. | Change log entries repeat the same plant-code wording on most lines, so the few changes that really matter stand out less. |
| Why this grade | I ran every query: all work and match IT's figures. Submissions, retirements, owners, versions and run counts follow the house rules, and Kyle's broken query is properly fixed. Helen can post both files unchanged. | Every query runs and revenue matches IT's figures. Submissions, retirements, ownership changes and version numbers follow the house rules, and the broken revenue-per-stop query is properly fixed. Most professionals would slip somewhere; this can be published as is. | I ran every query and the numbers matched IT's check figures. Inbox requests, retirements, ownership, run counts and version numbers all follow the house rules, and Kyle's faulty query is properly fixed. It can be posted Monday unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 19 queries run on the new system's sample, the check figures match, and the catalog agrees with the book. Decatur now lists before Peoria without a warning, but every row still names its plant.
- **Nothing** (counts). All 19 queries run on the new system, match IT's check figures and follow the house rules. The catalog agrees with them. The changed plant order is visible in the results, and people are already warned about the new codes.
- **Nothing**. All 19 reports run on the new system, match IT's check figures, and follow the house rules. The catalog agrees with them. Decatur now listing before Peoria is harmless, because every row names its plant.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Seven reports now list Decatur before Peoria because the new plant codes sort differently. The change log and message mention the new codes but not the new row order, which could catch anyone pasting results by position. *(missing)*

The verdict: All 19 queries run on the new system, the kept ones give the same numbers as before, and the catalog follows the house rules. The one gap is that users are not told seven reports now list plants in a different order.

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
| What it does best | All 19 queries run on the new system, match IT's tie-out figures, and follow the library's retirement, numbering and versioning rules correctly. | All 19 queries run on the new system, match IT's check figures, and follow the library's detailed rules on versions, retirements and submissions. | All 19 queries run on the new system, match IT's tie-out figures, and return exactly the row counts the headers claim. |
| What holds it back | It does not warn that the new plant codes change row order, so Decatur now lists before Peoria in several reports. | It never warns that Decatur now lists before Peoria in several reports, which could catch people who paste results by position. | It never warns that Decatur now lists before Peoria, which could catch people who paste results by position. |
| Why this grade | I ran every query: row counts and IT's check totals match. Duplicates, unused queries, submissions and ownership were all handled by the rules. Most professionals would slip somewhere in a job with this many traps. | I ran every query: all work, with row counts as stated. Retirements, run counts, new owners and the broken submission were all handled correctly. Most professionals would slip on at least one of these rules. | Every query works, the right two were retired, all five submissions were handled by the rules, and the catalog agrees with the book. Most professionals would slip on a version number, a count or a rule somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 19 queries on the v8 sample with the header example values: all run, and every 'Checked' row count matches
- Tie-out: REV-001 Apr and May, RTE-001 scheduled and delivered stops, and GAR-002 wearers match Curtis's table for all three plants
- Rebuilt the old layout from the sample (positive credits, TX lines, 9999 dates, old codes) and ran the Q1 SQL against the new SQL for 4 date ranges and each plant option: same column names and same values in all 15 kept queries. Only row order differs, in seven of them
- ACT-006: an independent calculation gives the same 35 accounts. Credits are netted, closed accounts show at -100%, and last year's dates come from the one pair of dates
- ACT-007: the unbilled account (21087) shows at 0, and the plant and day-count parameters work
- RTE-005: revenue equals REV-007 for every route, and the stop fan-out and missing stop dates in the draft are fixed
- AR-002: returns the fields Brittany asked for, oldest first, with credits excluded and the day threshold and plant as parameters
- Run counts recomputed from the log (OK results only): all catalog figures match. REV-005 has 0 runs, RTE-004 has 9 and REV-007 has 71
- Retirements: only energy lines have no item, so REV-002's surcharge row does replace REV-005. REV-007 covers RTE-004
- Catalog compared with SQL headers by code (title, question, grain, parameters, tables, owner, version): no mismatches
- Version bumps, new IDs, the Charles to Omar owner changes, Retired tab, Change Log coverage and message counts checked against the standards: correct

Inspector 2:

- Ran all 19 queries on the v8 sample with their header example values: every one runs and every Checked row count matches
- Compared with Curtis's tie-out table: REV-001 for April and May, RTE-001 scheduled and delivered stops, and GAR-002 wearers at May 31 all match by plant
- Rebuilt the old layout from the sample and ran the 15 kept Q1 queries against the new versions for Q1, Q2 and 12 months, with ALL and DEC: same numbers and column names. RTE-003 with DEC differs only because it now has a plant filter
- Recounted OK runs from the log: all catalog run counts are right. REV-005 and ACT-004 have none, and RTE-004 has 9 against 71 for REV-007
- Checked the retirements: surcharge lines are the only lines with no item, so REV-002 does show the REV-005 total. RTE-004 asks the same question at the same grain as REV-007
- ACT-006: an independent recalculation with credits netted gives the same 35 accounts. Closed accounts show at -100 and accounts with no revenue last year are left out
- ACT-007: the unbilled account (Tremont Implement) shows at 0, the 90-day window is right, and the plant filter works
- RTE-005: revenue equals REV-007 and delivered stops equal RTE-001 on all 12 routes for three date ranges
- AR-002: columns, order, exclusion of credits, and the 45, 60 and 90 day settings all work as Brittany asked
- RTE-003 with DEC and a minimum of 1 for May returns the Decatur missed-stop list Kyle asked for
- Compared the SQL headers, contents list and catalog field by field: titles, questions, grains, parameters, tables, owners, versions, dates and order all agree
- Checked IDs, version steps, owner moves from Charles to Omar, the Retired tab and the Change Log against the standards: all follow the rules
- Looked at every workbook page image: all text is readable, and filters, frozen panes and date formats carry through to the new rows
- Checked the message's counts and claims (17 to 19 queries, 15 kept, 4 added, 2 retired, tie-out, plant code warning): all hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The new edition (2026 Q2, reviewed 2026-07-09) holds 19 live queries: 17 old, minus 2 retired, plus 4 added. They are REV-001, 002, 003, 004, 007, 008; ACT-001, 002, 003, 004, 006; RTE-001, 002, 003, 005; GAR-001, 002; AR-001, 002.
   - The work **differs, and the work is right**: Same 19 queries; the year-on-year one is filed as ACT-006, not REV-008. Standards allow either area.
2. Two are retired. REV-005 has no runs in the 12-month log and is 'As needed' (replacement: none). RTE-004 answers the same question at the same grain as REV-007 and has 9 OK runs against 71 (use REV-007). ACT-004 also has 0 runs but is Annual, so it stays.
   - The work **differs, and the work is right**: Same two retired; it points REV-005 users to REV-002, which does show the surcharge total.
3. Four of the five submissions are added at version 1.0 with 0 runs: REV-008 year-on-year revenue decline and AR-002 past-due invoices (Brittany Martin), ACT-006 new accounts' first 90 days (Omar Barnes), RTE-005 net revenue per delivered stop (Kyle Ivanova). ACT-005 was used and retired, so the next ACT number is 006.
   - The work **differs, and the work is right**: Same four added at 1.0 with 0 runs; numbered ACT-006 and ACT-007 because of the area chosen.
4. Kyle's Decatur missed-stops query is not added as a new query. It is RTE-003 with a plant filter, so :plant\_code is added to RTE-003 and its version goes from 1.2 to 2.0. The other 14 surviving queries move up by 0.1: REV-001 1.4, REV-002 1.2, REV-003 2.1, REV-004 1.3, REV-007 1.2, ACT-001 1.5, ACT-002 2.2, ACT-003 1.2, ACT-004 1.1, RTE-001 1.3, RTE-002 1.1, GAR-001 1.2, GAR-002 1.1, AR-001 2.1.
   - The work **agrees**
5. Besides renames, the v8 conversion must stop flipping the sign of credits, drop the TX filter, treat NULL close\_date and end\_date as still open (ACT-003, ACT-004, GAR-002), and use YYYY-MM for the budget month (REV-003). Output column names stay the same. Tie-out on the sample: REV-001 April 2026 total 37,069.58 and May 34,817.19; RTE-001 592 scheduled and 566 delivered for Apr-May; GAR-002 870 wearers at May 31.
   - The work **agrees**
6. Rows on the sample with Q2 example values (2026-04-01 to 2026-06-30, as of 2026-06-30, plant ALL, top 25, 90 days ahead, 2 missed, 10%, 60 days): REV-001 9, REV-002 5, REV-003 9, REV-004 25, REV-007 12, REV-008 35, ACT-001 83, ACT-002 4, ACT-003 7, ACT-004 8, ACT-006 6, RTE-001 36, RTE-002 12, RTE-003 9, RTE-005 12, GAR-001 51, GAR-002 66, AR-001 84, AR-002 15.
   - The work **agrees**
7. RTE-005 totals revenue and delivered stops by route separately before joining, and limits both to the dates. For Q2 the total is 110,376.97 over 872 delivered stops, matching REV-007; route 101 is 7,198.64 over 63 stops, or 114.26. ACT-006 moves the invoice date test into the join, so Tremont Implement (started 2026-06-29) shows 0. REV-008 includes credits.
   - The work **agrees**
8. Catalog: OK runs in the last 12 months are REV-001 62, REV-002 27, REV-003 44, REV-004 21, REV-007 71, ACT-001 83, ACT-002 26, ACT-003 17, ACT-004 0, RTE-001 58, RTE-002 6, RTE-003 49, GAR-001 24, GAR-002 14, AR-001 56. Charles Garrett's surviving queries ACT-002, RTE-002 and GAR-001 move to Omar Barnes. The Change Log gains 21 lines: 15 revised, 2 retired, 4 added.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
