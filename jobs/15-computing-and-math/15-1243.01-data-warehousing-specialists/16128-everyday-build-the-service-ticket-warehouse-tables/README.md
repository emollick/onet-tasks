# Build the service ticket warehouse tables

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16128

> **O\*NET task:** Design and implement warehouse database structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a new service area for an elevator company's PostgreSQL data warehouse and write the SQL scripts that create it and remove it. |
|:---|:---|
| Employer (invented) | Kinzie Elevator Company, Chicago, IL |
| To hand over | Two PostgreSQL scripts: deploy and rollback |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anita Alvarez <aalvarez@kinzie-elevator.com>  
> **To:** Adam Maldonado <amaldonado@kinzie-elevator.com>  
> **Cc:** Cynthia Begay <cbegay@kinzie-elevator.com>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** KEDW-0042, service tables for LiftLog
>
> Adam,
>
> Samuel and Aisha have signed off on what they want to report from LiftLog. Please design the service area of the warehouse and write the scripts to build it. This is change KEDW-0042; use `service` as the short name.
>
> I need two files by end of day Friday:
>
> - `KEDW-0042_service_deploy.sql`
> - `KEDW-0042_service_rollback.sql`
>
> The deploy script should create everything the ten reports in Samuel's document need: new dimensions, facts, keys, constraints, indexes, fixed rows, comments, grants and the `rpt` views. Use the dimensions we already have where they fit. The existing tables and views stay as they are.
>
> Cynthia runs it on the test server Monday morning and starts writing the loads against your tables that day, so leave the load code to her. The landing tables are already in place from 0041. She will work from the comments in your script, so you don't need to write a separate document.
>
> Attached:
>
> - `kedw_baseline.sql`: the warehouse as it stands, PostgreSQL 16. It builds an empty copy if you want one to test on.
> - `KEDW_conventions_v2.3.docx`: our conventions, same version as last time.
> - `service_reporting_requirements.docx`: Samuel and Aisha's list, with their definitions and what has to keep its history.
> - `liftlog_data_dictionary.xlsx`: LiftLog tables, columns, codes and volumes, plus the route and fault code lists in full.
> - `liftlog_units.csv`, `liftlog_tickets.csv`, `liftlog_ticket_labor.csv`, `liftlog_ticket_faults.csv`: all units, and every ticket touched in June.
>
> Thanks,  
> Anita
>
> Anita Alvarez  
> Data & Reporting Manager  
> Kinzie Elevator Company, Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KEDW\_conventions\_v2.3.docx](inputs/KEDW_conventions_v2.3.docx) · Word document, 39 KB
- [kedw\_baseline.sql](inputs/kedw_baseline.sql) · SQL code, 26 KB
- [liftlog\_data\_dictionary.xlsx](inputs/liftlog_data_dictionary.xlsx) · Excel workbook, 17 KB
- [liftlog\_ticket\_faults.csv](inputs/liftlog_ticket_faults.csv) · CSV table, 19 KB
- [liftlog\_ticket\_labor.csv](inputs/liftlog_ticket_labor.csv) · CSV table, 272 KB
- [liftlog\_tickets.csv](inputs/liftlog_tickets.csv) · CSV table, 564 KB
- [liftlog\_units.csv](inputs/liftlog_units.csv) · CSV table, 278 KB
- [service\_reporting\_requirements.docx](inputs/service_reporting_requirements.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KEDW-0042\_service\_deploy.sql](output/KEDW-0042_service_deploy.sql) · SQL code, 48 KB
- [KEDW-0042\_service\_rollback.sql](output/KEDW-0042_service_rollback.sql) · SQL code, 2 KB

Covering note. The graders had it too.

> Anita,
>
> The deploy and rollback scripts for KEDW-0042 are ready for Cynthia to run on the test server Monday.
>
> **What it adds**
> - **Dimensions:** unit, route, fault, ticket profile, ticket text and time of day. The existing date, branch, customer, building, contract, employee and pay type dimensions are reused.
> - **Facts:** tickets, labor lines, faults listed on tickets, and units under contract at each month end.
> - **Views:** 14 new `rpt` views. Contract review reads the existing invoice lines alongside the new tables.
>
> The load rules are in the script comments. The header lists which tables feed each report.
>
> **How I tested it**
> - I ran it on an empty PostgreSQL 16 copy built from your baseline, then loaded the June files with throwaway load code that isn't in the scripts.
> - All ten reports ran as `kedw_reader`. I checked callbacks, response time, time out of service, repeats, faults and hours against a separate calculation from the files, and they matched.
> - Deploying twice, or without 0041, stops with a clear message. Rollback returned the copy to exactly where it started.
> - The accounting and payroll dimensions held stand-in rows, so matching to real customers, contracts and employees is untested.
>
> **History LiftLog can't give us**
>
> LiftLog keeps only current values, so please ask Samuel for these before Cynthia loads the old tickets:
> - **Routes:** who was mechanic and superintendent on each route since January 2024. Without it, old calls show today's people.
> - **Modernized units:** what was there before. 64 units have a modernization year of 2024 or 2025, and their earlier calls would show the new equipment.
> - **Month-end unit lists, July 2025 on:** the callback rate needs them, and there is no landing table for them.
>
> **Questions for Samuel and Aisha**
> 1. If a second call comes in while the first is still open, is it a repeat? I assumed not, unless an earlier callback on that unit closed within the past 30 days. Four June calls came in this way.
> 2. Do voided PM tickets count as visits due? I assumed not, since LiftLog voids only duplicates and mistakes.
> 3. Should calls on out-of-contract units count in the callback rate? Their definition includes them, so I kept them. June's files have 11. They have no contract, so in the contract type breakdown they have no units to divide by.
> 4. Do PM tickets from the old board have scheduled dates? The three old-board tickets in the sample, all repairs, don't. If the PMs don't either, PM completion can only start in March 2025.
>
> The first two answers change only the repeat-callback load rule or one column definition.
>
> After go-live, save the unit, route and month-end tables before any rollback, because that history can't be reloaded.
>
> Files are in output/:
> - KEDW-0042_service_deploy.sql
> - KEDW-0042_service_rollback.sql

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

- **Nothing**. Both scripts ran cleanly on a test copy, and the undo script restored the original structure. All ten reports are covered, the house rules are followed, and the comments tell Cynthia what she needs to write the loads.
- **Nothing** (counts). Both scripts ran cleanly on a test copy, the undo script restored it exactly, and the June sample data loaded. All ten reports are covered, and the comments tell Cynthia what she needs to write the loads.
- **Nothing**. Both scripts ran cleanly on a test copy, and the undo script restored it exactly. The tables cover all ten reports, follow the house rules, and carry clear notes for Cynthia to write the loads from.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both scripts run cleanly, and the rollback returns the warehouse to exactly its earlier state. The tables cover all ten reports, follow the house conventions and gave the expected June figures on the sample data. No mistakes found.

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
| What it does best | The comments give Cynthia exact, correct load rules for every tricky case, so she can start writing loads without asking questions. | Every business definition and awkward data case is settled in comments right beside the column, so Cynthia can write the loads without asking questions. | Both scripts run cleanly, and the comments turn Service's definitions and history rules into precise instructions the load developer can work from directly. |
| What holds it back | Comments are dense, and a few harder loads, such as recalculating repeat callbacks and refreshing copied keys, are left as prose for Cynthia to work out. | Unit and route history before go-live depends on versions added by hand, and this is mentioned only in comments, not raised as a decision. | Comments are dense, and labor start and end times and office correction notes are dropped without saying so. |
| Why this grade | Both scripts ran cleanly in my test, and rollback restored the original structure exactly. All ten reports are supported, history is kept as Service asked, house rules are followed, and the notes head off mistakes most professionals would leave in. | Both scripts ran cleanly on a test copy, and the rollback restored the original structure exactly. All ten reports are supported, house rules are followed, and the load guidance is more careful than most professionals would give. | I ran both scripts: they install, refuse a repeat run and undo cleanly. All ten reports are supported, house rules are followed, and subtle traps such as blank units, reopened tickets and repeat calls are handled. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both scripts ran cleanly on a test copy, and the undo script restored it exactly. The tables cover all ten reports, follow the house rules and explain the loading rules. Open questions are clearly flagged and don't block Monday.
- **Nothing** (counts). Both scripts ran cleanly on a test copy, and the rollback restored it exactly. The tables cover all ten reports and follow house rules. The comments tell Cynthia how to load them, and open questions are flagged.
- **Nothing**. Both scripts ran cleanly on a test copy, and the rollback restored the original exactly. The tables cover all ten reports, and the comments give Cynthia the loading rules. The open questions don't block Monday.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both scripts run cleanly, and rollback restores the warehouse exactly. The tables support all ten reports, keep the history asked for, and reproduce June's callback and response figures. The comments give clear loading rules, and the message is honest about gaps. Nothing wrong was found.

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
| What it does best | Every table and tricky column carries a precise load rule, so Cynthia can write the loads directly from the script's comments. | The comments settle nearly every loading rule, including history, repeat callbacks and stamped targets, so Cynthia can write her loads straight from the script. | Every business definition and history rule is built into the tables or spelled out in comments the load developer can follow directly. |
| What holds it back | Some business rules, such as repeat callbacks and recalculating later tickets, rest only on comments and still need Samuel's answers. | The comments are dense, and some report rules, such as the callback rate calculation, rely on people reading them carefully. | Comments are dense, and some hard rules, such as recalculating repeat callbacks, rest on the load developer reading them closely. |
| Why this grade | The scripts ran cleanly, refused a second deployment, and rolled back to exactly the starting point. The design supports all ten reports, follows the house rules, and warns early about history the source system cannot supply. | Both scripts ran cleanly on a test copy, follow the house rules and support all ten reports. The message also flags missing history and unclear definitions that many professionals would only discover after loading began. | Both scripts ran cleanly in my test, and rollback restored the original structure. All ten reports are supported, house conventions are followed, and the message flags missing history and sensible questions most professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the baseline on PostgreSQL 16 and ran the deploy script: it completed cleanly. A second deploy stopped with a clear message.
- Read the KEDW-0041 check in the deploy script: the logic is correct. I did not run it on a database without 0041.
- Ran the rollback and compared schema and data dumps from before and after: identical apart from pg\_dump's random token.
- Checked the time-of-day table: 1,440 minutes plus 2 fixed rows. Shift bands break at 07:30, 16:00 and midnight, as the requirements define.
- Loaded all four June files into staging. As kedw\_etl, loaded the unit, profile, text, ticket and unit-month tables with throwaway SQL: generated columns, sequences and grants all worked.
- Queried the ticket, profile, unit-month and route views as kedw\_reader: all readable. Response averages and percent inside target calculated correctly by priority.
- Tried a unit-month row dated the 29th: rejected by the month-end check constraint, as intended.
- Checked the message's counts against the files: 31 profile combinations, 64 units modernized in 2024 or 2025, 11 out-of-contract callbacks, 4 overlapping calls not otherwise repeats, 14 new views. All correct.
- Checked data against the column rules: one primary fault per ticket with faults, unique labor\_id, no times before received, blank controllers only on wheelchair lifts, blank capacity only on escalators. The comments match.
- Traced each of the ten reports and its slices to columns, and the definitions (callback, target, repeat, shutdown time, PM due and done, open) to the load rules: all covered.
- Compared names, keys, fixed rows, constraints, audit columns, comments, grants and views with conventions v2.3: no breach found.

Inspector 2:

- Deploy on a PostgreSQL 16 copy built from the baseline: ran clean
- Deploy a second time, and deploy without KEDW-0041: both stopped with a clear message and no changes
- Rollback: pg\_dump before deploy and after rollback were identical; rollback also ran clean with data loaded
- Loaded the June sample as kedw\_etl following the script's comments: every constraint held and the grants were enough
- Read the new views as kedw\_reader: all had select granted, and every dw table has a comment
- Shift bands checked by minute: Overnight 00:00-07:29, Day 07:30-15:59, Evening 16:00-23:59, as Service defined them
- Report figures from the views: 557 callbacks, 556 with a response time, 505 inside target, 115 repeats, 2,054 PM visits due and 1,931 done, 163 open tickets, 1,997 units under contract; the callback, repeat, PM, open-ticket and unit counts agree with separate counts from the CSV files
- Labor totals match the CSV: 4,911.25 on site, 529.00 travel, 903.25 billable, reversals included
- Fault ranking by main cause and by distinct ticket works, and the warning about counting rows is correct (Doors 246 tickets, 291 rows)
- Message and comment figures checked: 31 profile combinations, 64 units modernized in 2024 or 2025, 11 callbacks on out-of-contract units, 4 overlapping calls, 3 old-board repairs without scheduled dates, 14 views; all correct
- Code lists, null rules and history rules (type 1 and type 2 columns) compared with the data dictionary and the requirements: they agree
- Conventions v2.3 checked for names, fixed rows, audit columns, keys, indexes, role views, grants and version row: no breach that matters

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Facts needed, each with one enforced grain: (a) service ticket, one row per ticket, updated as it moves from received to closed, unique on ticket\_no; (b) ticket labor, one row per LiftLog labor line, unique on labor\_id; (c) ticket fault, one row per ticket and fault line (bridge or factless fact), with an is\_primary flag; (d) unit-month snapshot, one row per unit per month end, for the average units-under-contract denominator in report 1. PM due and done can sit on the snapshot or be counted from the PM tickets by scheduled date. Equivalent table names are fine.
   - The work **agrees**
2. Labor cannot be unique on ticket, employee, work date and pay code: 7 such groups repeat in the June sample because corrections are entered as negative reversal lines. Hours measures must therefore allow negatives. The sample has 3,092 lines totaling 4,911.25 hours.
   - The work **agrees**
3. Existing dim\_date, dim\_branch, dim\_customer, dim\_building, dim\_contract, dim\_employee and dim\_pay\_type are reused. They are not rebuilt or altered, and rpt.work\_date is reused for the labor work date. Report 10 works because tickets, labor and fact\_invoice\_line share the contract, customer and building dimensions.
   - The work **agrees**
4. New dimensions: unit (type 2), route (type 2 on mechanic, superintendent and branch), fault (type 1, system > component > fault), time of day, ticket profile (type, priority, status, hold reason, shutdown, entrapment, billable, with descriptions) and ticket text (resolution\_text is up to 500 and problem\_text up to 250 characters, and the conventions bar text over 100 from facts). Each has -1 Unknown and -2 Not applicable rows.
   - The work **agrees**
5. Unit history: type 2 on unit type, manufacturer, controller, capacity, speed, landings, modernized year, PM frequency, status, and route and contract if held on the unit. Type 1 on city number, serial number, installed year and unit name. The unit table needs valid\_from, valid\_to, is\_current, row\_hash and a partial unique index on the current row.
   - The work **agrees**
6. The shift bands break at 7:30 am, so an hourly clock is too coarse. A one-minute clock has 1,440 rows plus the 2 fixed rows: Overnight 450, Day 510 and Evening 480 minutes. A half-hour clock with 48 rows also works. It is filled in the deploy script.
   - The work **agrees**
7. Ticket fact holds response minutes, the response target stamped on the ticket (not looked up by priority), out-of-service minutes (callbacks marked shutdown only), a repeat-callback flag, and the event timestamps plus date keys. Ticket columns that are empty in the source (dispatch, arrival, back in service, closed) use key -2 or -1 and null measures. In the sample, 11 tickets have no unit and 11 have no contract. A correct load of the sample gives 546 callbacks received in June 2026, 29 entrapments, average response about 99 minutes and 91.2 percent inside target.
   - The work **agrees**
8. No partitioning: about 2,600 tickets, 3,000 labor lines, 800 faults and 2,000 unit-months a month is under 200,000 rows per fact in five years, against the 20 million row threshold. Deploy checks etl.schema\_version for KEDW-0041 present and KEDW-0042 absent, runs in one transaction and adds its version row. Rollback drops only the new objects and that row, leaving the baseline unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
