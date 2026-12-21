# Write the detention billing stored procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16125

> **O\*NET task:** Implement business rules via stored procedures, middleware, or other technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a SQL Server stored procedure that applies a trucking company's new detention billing rules, and produce the July detention lines in Excel for billing to check. |
|:---|:---|
| Employer (invented) | Pontotoc Ridge Transport, Inc., Tupelo, MS |
| To hand over | T-SQL stored procedure script and Excel workbook of July lines |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carlos Reyes <creyes@pontotocridge.com>  
> **Date:** Wednesday, August 12, 2026, 8:17 AM  
> **Subject:** FW: detention out of the warehouse
>
> Morning. This one's yours. Tammy's note is below and her rules are in the Word doc. Rosa has signed off on them.
>
> Need a stored procedure, `etl.usp_load_fact_detention_charge`, that fills `dw.fact_detention_charge` for a range of stop dates. Table's already there. Build it the way Jin built the fuel surcharge one (attached): same parameters, logging and rerun behavior. Rates and free time should come out of the ref tables so nobody has to open the proc when a contract changes. Give me one .sql file I can run in SSMS, SQL Server 2019.
>
> Also send the July lines in Excel so Tammy can hold them up against her spreadsheet before we turn it on. Same columns as the table, plus customer name. Skip detention_key, run id and load time, and invoice_no will just be blank. Your dev login still isn't fixed, so I dumped July to csv. Load it into whatever you like to get the numbers.
>
> Friday's fine. I want it in the job before the August close.
>
> Carlos
>
> ---
>
> **From:** Tammy Yoshida <tyoshida@pontotocridge.com>  
> **Sent:** Tuesday, August 11, 2026, 4:42 PM  
> **To:** Carlos Reyes  
> **Subject:** detention out of the warehouse
>
> Hey Carlos,
>
> The new detention rules started July 1 and we're still figuring every one by hand. It took two of us most of last week to get through July. Can the warehouse just do it?
>
> Rules are attached. Contract terms are all loaded in your tables and I checked them last week. I'd like to see the ones we waive and the ones on hold too, not just what we bill, since George keeps asking what late trucks cost us.
>
> Thanks!  
> Tammy  
> Billing, Pontotoc Ridge Transport

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Detention\_Billing\_Rules\_2026-07.docx](inputs/Detention_Billing_Rules_2026-07.docx) · Word document, 38 KB
- [dim\_customer.csv](inputs/dim_customer.csv) · CSV table, 5 KB
- [edw\_detention\_objects.sql](inputs/edw_detention_objects.sql) · SQL code, 7 KB
- [fact\_load\_2026-07.csv](inputs/fact_load_2026-07.csv) · CSV table, 121 KB
- [fact\_stop\_2026-07.csv](inputs/fact_stop_2026-07.csv) · CSV table, 716 KB
- [ref\_detention\_customer\_terms.csv](inputs/ref_detention_customer_terms.csv) · CSV table, 2 KB
- [ref\_detention\_standard.csv](inputs/ref_detention_standard.csv) · CSV table, 1 KB
- [usp\_load\_fact\_fuel\_surcharge.sql](inputs/usp_load_fact_fuel_surcharge.sql) · SQL code, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [detention\_july\_2026.xlsx](output/detention_july_2026.xlsx) · Excel workbook, 55 KB
- [usp\_load\_fact\_detention\_charge.sql](output/usp_load_fact_detention_charge.sql) · SQL code, 10 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carlos,
>
> The detention proc and the July workbook for Tammy are ready. July comes to 467 lines, and \$30,913.75 of it bills.
>
> | Status | Reason | Lines | Calculated | Billed |
> |---|---|---|---|---|
> | BILL | OK | 393 | \$30,913.75 | \$30,913.75 |
> | HOLD | BAD_TIMES | 10 | \$0.00 | \$0.00 |
> | HOLD | NO_NOTICE | 31 | \$1,823.75 | \$0.00 |
> | WAIVE | LATE | 18 | \$1,267.50 | \$0.00 |
> | WAIVE | LAYOVER | 15 | \$6,075.00 | \$0.00 |
> | **Total** | | **467** | **\$40,080.00** | **\$30,913.75** |
>
> For George, the \$1,267.50 LATE line is what late trucks cost us in July. I added a second tab with these totals.
>
> **Testing:** I had no SQL Server here, so the proc itself has not been compiled or run on 2019. Please create it and run it in dev first.
> - I ran its queries, with the syntax converted, in PostgreSQL against your July csvs. A separate calculation matched on all 467 lines.
> - Tammy's five examples come out right.
> - Reruns gave the same lines, and lines with an invoice number didn't change or come back.
> - The run-log failure handling is copied from Jin's proc and is untested.
>
> **Before you turn it on**
> 1. **Don't load July into prod until you know how the hand-billed lines will be handled.** They would go in with no invoice number, so the export could bill them again if it picks up every open BILL line. I'm assuming it does. The same goes for HOLD lines her group bills by hand: without an invoice number on the line, a rerun can turn it to BILL if the stop's times or notice get corrected.
> 2. **Add the job step:** `EXEC etl.usp_load_fact_detention_charge;`. With no dates it runs the prior month, so a September run covers August.
>
> **For Tammy to check:** four stops ran about 15 to 18 hours with no layover keyed. If a layover was missed, they should be waived. The first three currently bill \$1,640 in total.
>
> | Load | Customer | Now |
> |---|---|---|
> | 2615345 | Town Creek Furniture | BILL \$520 |
> | 2616704 | Golden Prairie Further Processing | BILL \$600 |
> | 2616948 | Corinth Motor & Gear | BILL \$520 |
> | 2617474 | Brookhollow Casegoods | HOLD, \$360 calculated |
>
> **Choices I made**
> - BAD_TIMES lines show whichever clock time we do have, to help her group work them. Minutes stay blank.
> - I added one check Jin's proc doesn't have: the run fails with a logged error if no standard tariff row covers a stop date. Otherwise those stops would drop out silently.
> - Don't run it for dates before July 1. The new rules don't apply there, and nothing in the proc blocks it.
> - I left the name blank on the revision line in the header for you to fill in.
>
> Files are in output/:
> - usp_load_fact_detention_charge.sql
> - detention_july_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated July from the raw files and all 467 lines and the \$30,913.75 total matched. The procedure follows Billing's rules and the existing pattern. The blank author name in a comment changes nothing.
- **Nothing** (counts). An independent recalculation of July matched all 467 lines, and the procedure follows the billing rules and the existing model. The blank author name is only a comment and changes nothing.
- **Nothing**. The procedure follows the billing rules and the existing fuel surcharge pattern. Recalculating July independently matched all 467 lines in the spreadsheet. The blank author name in a comment changes nothing about how it runs.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The change-history note at the top of the procedure leaves the author's name as a blank line and gives only a month. The procedure it was modelled on shows a full date and a name. Someone must fill it in, but it does not affect how the procedure runs. *(layout or craft)*

The verdict: The procedure follows Billing's rules and the existing fuel surcharge pattern, and all 467 July lines, with \$30,913.75 billed, match an independent recalculation from the source files. The only flaw is an author name left blank in a comment.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 467 July lines matches an independent recalculation from the rules, and the procedure faithfully follows the fuel surcharge pattern. | All 467 July lines match an independent recalculation from the rules, and the procedure closely follows the house pattern for logging and reruns. | All 467 July lines match an independent recalculation from the rules, and the procedure closely follows Jin's pattern for logging, parameters and reruns. |
| What holds it back | The author and exact date are left blank in the change history, and no note points out held lines or the untested server run. | It comes with no cover note on testing or items to check, and the author line in the change history is blank. | It comes with no note on how July was calculated or what to check, and the author line in the header is blank. |
| Why this grade | The billing rules have many traps, and this gets them all right. The totals agree to the cent, rates come from the tables, invoiced lines are protected, and only a name and date need filling in. | Every charge, status and reason in the July file is right. The procedure reads its terms from the tables, protects invoiced lines and stops if standard terms are missing. Most professionals would slip on at least one rule. | Every July charge, waiver and hold matched my own recalculation. The procedure reads rates from the tables, protects invoiced lines and can be run as delivered. Most professionals would slip on at least one rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The procedure follows the signed-off rules and the model procedure. My own recalculation of July matched all 467 lines and the \$30,913.75 billed. The message says it hasn't run on SQL Server; a trial run there is routine.
- **Nothing** (counts). I recalculated July from the raw files and all 467 lines and totals matched. The procedure follows the billing rules and the existing pattern. It says openly it was not run on SQL Server; a development trial run is routine.
- **Nothing**. My own recalculation from the July data matched all 467 lines. The procedure follows the billing rules and the existing pattern, and the message clearly says it needs the usual trial run before going live.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The procedure follows the billing rules and the existing fuel surcharge pattern, and all 467 July lines and \$30,913.75 billed match an independent recalculation. No mistakes were found; the message openly says the procedure still needs a first run on SQL Server.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 467 July lines match an independent recalculation, and the procedure follows the existing one's parameters, logging and rerun behaviour closely. | All 467 July lines and the \$30,913.75 billed total match an independent recalculation, and the procedure closely follows Jin's pattern. | Every one of the 467 July lines matches an independent recalculation, and the procedure follows the house pattern and the contract rules exactly. |
| What holds it back | The procedure was never compiled or run on SQL Server, so Carlos must test it in dev first, as the message openly says. | The procedure was never compiled or run on SQL Server, so Carlos must prove it in dev first, as the message openly says. | The procedure was never compiled or run on SQL Server, so Carlos must test it himself in dev, as the message openly says. |
| Why this grade | Every July charge checked out against the written rules, and the code matches the house pattern. The message also warns about double billing and flags four suspicious long stops, which many professionals would miss. | Every charge checked out against the rules, and the code follows the house model. The message also warns about double-billing July and flags four suspicious long stops, which many professionals would miss. | The July charges are right to the penny and the procedure copies the existing one's design. The message also warns about double billing and likely missed layovers, which many professionals would not have raised. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent July calculation from the rules doc and csvs: 467 lines. Customer, terms source and id, clock times, minutes, free time, rate, amount and reason all match the workbook with 0 differences.
- Checked the workbook's keys, stop seq/type, stop\_date, status, bill\_amt and blank invoice\_no against the source files: all correct.
- Status totals match the message and the Totals tab: BILL 393 / \$30,913.75, BAD\_TIMES 10, NO\_NOTICE 31 / \$1,823.75, LATE 18 / \$1,267.50, LAYOVER 15 / \$6,075.00. The Totals tab uses live formulas over the full row range.
- Ran the proc's own queries, converted to PostgreSQL, against the csvs: the same 467 lines and totals.
- Reran with two lines marked invoiced: 465 deleted and 465 inserted, the invoiced lines were unchanged and not duplicated.
- Read the T-SQL against the table definitions and Jin's proc: parameters, default window, run log, error handling, grant and column list all follow the pattern. No syntax or type fault found. Not compiled, because no SQL Server was available, and the message says the same.
- Traced the edge rules in the code: macro then geofence fallback, single contract row with standard fallback, SKYREC contract change on 7/15, late grace, notice at the exact minute, cap applied last. All follow the rules doc.
- Checked the four long stops named in the message: 892 to 1,068 minutes with no layover keyed. Amounts and the \$1,640 sum are right, and no other stop over 12 hours lacks a layover.
- Looked at page images 1 and 8 of the workbook: first page of lines and the Totals tab, with no cut-off or overlapping content.

Inspector 2:

- Wrote my own calculation of July in Python from the rules document and csvs before comparing: 467 lines, \$40,080.00 calculated, \$30,913.75 billed, with the same count and amount for every status and reason.
- Compared my lines with the workbook column by column: every field matches, including customer name. The one difference is clock start on 3 BAD\_TIMES lines, where the workbook shows the appointment opening because it is later than arrival. That fits the clock rule.
- Created the supplied tables and the submitted proc on a real SQL Server 2022 engine at compatibility level 150 (2019): it compiled and ran without error.
- Ran the proc for July: 467 rows, and every shared column matches the workbook.
- Reran July after putting an invoice number on 2 lines and altering their amounts: both stayed untouched, 465 were replaced, the total stayed 467, and there were no duplicates.
- Ran Tammy's five examples through the proc: all five gave the stated minutes, amounts, status and reason.
- Tested the date window: reversed dates and a single date are rejected with error 50001, and no dates runs the prior calendar month.
- Forced a gap in the standard tariff: the proc raised error 50002 and the run log showed FAILED with the message.
- Checked that rates, free time, increment, cap, grace and notice all come from the ref tables, with bill-to, then parent, then standard, and blanks filled from standard only: correct.
- Checked the four long stops named in the message (2615345, 2616704, 2616948, 2617474): hours, status and amounts are right, the three billed lines total \$1,640, and no other unflagged stop runs past 10 hours.
- Checked the workbook: requested columns are present, the three excluded columns are left out, invoice\_no is blank, and the Totals tab formulas cover all rows and agree with the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. July 2026 produces 467 detention lines from 2,829 eligible stops (handling\_cd LIVE, move\_type ASSET, load\_status not VOID).
   - The work **agrees**
2. 393 lines are BILL / OK, totalling \$30,913.75 in bill\_amt, which is the full July billed amount.
   - The work **agrees**
3. 41 lines are HOLD with bill\_amt 0: 10 BAD\_TIMES (8 with a time still missing after the geofence fallback, 2 with departure before arrival; calc\_amt 0, minutes NULL) and 31 NO\_NOTICE (calc\_amt \$1,823.75).
   - The work **agrees**
4. 33 lines are WAIVE with bill\_amt 0: 18 LATE (calc\_amt \$1,267.50, the July cost of late trucks) and 15 LAYOVER (calc\_amt \$6,075.00). calc\_amt over all 467 lines is \$40,080.00.
   - The work **agrees**
5. Terms source: 223 BILLTO lines (\$14,886.25 billed), 122 PARENT (\$7,086.25), 122 STANDARD (\$8,941.25). The bill-to's row in force on stop\_date is used first, then the parent's, then the standard; blanks on the chosen row fall back column by column to the standard row in force (standard\_id 3), while a 0 is kept as a real value (Hearth & Main late grace).
   - The work **agrees**
6. 21 lines with workable times reach the maximum hours. The order is whole increments rounded down first, then the cap, then minutes / 60 x hourly rate in decimal arithmetic.
   - The work **agrees**
7. The procedure follows the fuel surcharge one: @from\_date/@to\_date on stop\_date defaulting to the prior calendar month, window check, etl.run\_log entry updated to OK or FAILED, one transaction with TRY/CATCH and THROW, and EXECUTE granted to etl\_agent. A rerun deletes only lines where invoice\_no IS NULL and does not insert any stop\_key already present. Rates, free time, increments, caps, grace and notice come from the two ref tables, not literals.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
