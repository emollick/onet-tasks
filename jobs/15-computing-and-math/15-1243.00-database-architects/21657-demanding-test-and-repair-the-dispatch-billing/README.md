# Test and repair the dispatch billing database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 21657

> **O\*NET task:** Test programs or databases, correct errors, and make necessary modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a small interpreter agency's billing database, fix its faults and damaged records, settle past invoicing errors, and run the March 1-15 invoices. |
|:---|:---|
| Employer (invented) | Bagg's Square Language Services LLC, Utica, NY |
| To hand over | Database patch, two fixed Python scripts, patched database, test script, Excel workbook and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 45) |
| Left for a person after the AI | **50 minutes**, so 97.9% of a person's time is saved (three judges: 40 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Database desk  
> **From:** Edward Carroll, operations  
> **Date:** Tuesday, March 17, 2026  
> **Re:** Getting the dispatch database sorted before the March invoices
>
> Hi,
>
> The dispatch database has been getting on everyone's nerves, and I'd like it tested properly and fixed instead of patched one complaint at a time. Open tickets are in the folder, along with a copy of the database from tonight, both scripts, the customer schedules, St. Brendan's new amendment and Sven's notes. Don't stop at the tickets. If something else is off, fix that too.
>
> Here's the plan. I run your patch on the live file Sunday night, March 22, once everyone is out of Dispatch Desk. People will be working in it right up to then, so the live file will have a few more days in it than your copy does. Monday, March 23, Jennifer runs the March 1-15 invoices, dated that day.
>
> While you're in there, go back over everything we've done since October 1 and work out where we stand with each customer. I'd like that settled on the March 1-15 invoices too, so we do this once and it's behind us.
>
> What I need back:
>
> 1. The patch, as a .sql or .py file I can run on the live database, with a few lines on how to run it and what to do if it goes wrong.
> 2. Both Python scripts, fixed.
> 3. Your copy of the database (.db) with the patch applied and the March 1-15 invoices run in it, so Jennifer can look at real ones before Monday.
> 4. Your tests, as a script Sven can run again later.
> 5. An Excel workbook with the March 1-15 total for each customer and what's behind it, job by job, including anything from earlier periods.
> 6. A memo to Greg in Word, two pages at most. He owns the place and he's not a database person. Tell him what was wrong, what you changed, what it comes to in dollars, anything he has to decide, and where each ticket ended up.
>
> Nobody will be around to answer questions this week, so make the sensible call and say what you assumed.
>
> Thanks, I owe you a coffee.
>
> Ed

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SBH\_amendment\_2.pdf](inputs/SBH_amendment_2.pdf) · PDF, 3 KB
- [customer\_schedules.pdf](inputs/customer_schedules.pdf) · PDF, 26 KB
- [customers\_delta\_2026-03-17.csv](inputs/customers_delta_2026-03-17.csv) · CSV table, 1 KB
- [desk\_trace\_2026-03-16.txt](inputs/desk_trace_2026-03-16.txt) · text, 10 KB
- [dispatch\_2026-03-17.db](inputs/dispatch_2026-03-17.db) · SQLite database, 512 KB
- [run\_invoices.py](inputs/run_invoices.py) · Python code, 2 KB
- [sync\_customers.log](inputs/sync_customers.log) · log, 6 KB
- [sync\_customers.py](inputs/sync_customers.py) · Python code, 2 KB
- [system\_notes.docx](inputs/system_notes.docx) · Word document, 37 KB
- [tickets\_open.xlsx](inputs/tickets_open.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dispatch\_2026-03-17\_patched.db](output/dispatch_2026-03-17_patched.db) · SQLite database, 776 KB
- [HOW\_TO\_RUN.txt](output/HOW_TO_RUN.txt) · text, 4 KB
- [March\_1-15\_invoices.xlsx](output/March_1-15_invoices.xlsx) · Excel workbook, 90 KB
- [Memo\_to\_Greg.docx](output/Memo_to_Greg.docx) · Word document, 40 KB
- [patch\_dispatch.py](output/patch_dispatch.py) · Python code, 29 KB
- [run\_invoices.py](output/run_invoices.py) · Python code, 9 KB
- [sync\_customers.py](output/sync_customers.py) · Python code, 3 KB
- [test\_dispatch.py](output/test_dispatch.py) · Python code, 33 KB

Memo\_to\_Greg.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Greg.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Greg.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ed,
>
> The patch, both scripts, the tests, the workbook and Greg's memo are done. In your copy, the March 1-15 invoices come to **\$25,416.90** and settle everything I found back to October 1.
>
> | | Amount |
> |---|---|
> | March 1-15 work | \$23,817.30 |
> | Earlier visits never billed, or billed too low | +\$10,280.15 |
> | Credits we owe customers | −\$8,680.55 |
> | **Invoice total** | **\$25,416.90** |
> | Too old to bill under the customers' schedules, so left off | \$7,047.50 |
>
> **Before Monday**
> - **Privacy problem.** 17 Kernan visits, with Kernan's patient record numbers, were printed on two of Harbor Point's December invoices. It is first in Greg's memo, and he should see it this week.
> - **You can put the new `sync_customers.py` in now.** It works on the unpatched database. The old one will mangle Upper Mohawk and delete Sauquoit Creek at 2:05 tonight. If that happens first, the patch repairs it.
> - **Don't run the old invoice script on Monday.** It can't count past BSL-1000. On a copy, ten of the thirteen invoices took that number and only the last one survived.
>
> **Tickets I didn't do as asked**
> - **39 (Burrstone calls):** not changed. Their signed schedule sets the half-hour minimum.
> - **40 (re-price old invoices):** sent invoices stay as they were. Each correction is its own line on the new invoice.
> - **36 (Sven's setting):** it's on now, but only after I rewrote the sync. With the old sync it would have deleted customers' jobs.
>
> **What I assumed**
> - The signed schedules win wherever the database disagreed.
> - The 60- and 90-day limits count from the visit to March 23.
> - Harbor Point's invoice is an \$869.00 credit, taken off what they already owe.
>
> **What changes for people**
> - Desk now refuses time changes on an invoiced job, so late timesheets go through Jennifer. The steps are in `HOW_TO_RUN.txt`.
> - The invoice run holds any new customer until its signed terms are keyed in. Floyd Avenue is the first, and the binder has no schedule for it.
>
> **How it was tested:** all the tests pass, and a separate calculation from the signed schedules gives the same total for every customer. It also matched on 150 made-up versions of this week's edits and syncs. I couldn't run Dispatch Desk or its older SQLite here, so please do the five-minute Desk check in `HOW_TO_RUN.txt` on Sunday night.
>
> Monday's figures will differ where jobs are edited this week. Jennifer still adds the translation lines afterwards.
>
> Files are in output/:
> - HOW_TO_RUN.txt
> - patch_dispatch.py
> - run_invoices.py
> - sync_customers.py
> - test_dispatch.py
> - dispatch_2026-03-17_patched.db
> - March_1-15_invoices.xlsx
> - Memo_to_Greg.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The repair runs cleanly and the March invoices come out at the stated \$25,416.90. But a correction step staff are told to use can halt all invoicing, and the owner's call list misses a customer with large old charges.
  - Fix the invoice program so correcting an already billed job to \$0 credits it in full instead of stopping everyone's invoices, then add a test and re-run. (35 minutes)
  - Add Mohawk Terrace and its \$1,156.00 of old charges to the memo's list of customers Greg should have called before Monday. (5 minutes)
- **50 minutes** (counts). The repair, the March invoices and the dollar totals hold up when run. But the written steps for correcting a billed job can stop all invoicing, and the memo misses one customer who should be warned.
  - Fix the correction step so that setting an invoiced job to \$0 credits it in full instead of stopping the whole invoice run, then retest and refresh the database copy. (45 minutes)
  - Add Mohawk Terrace, with \$1,156.00 in old charges, to the memo's list of customers Greg should have called before Monday's invoices go out. (5 minutes)
- **55 minutes**. The repair runs cleanly and Monday's invoices come out at the stated total. But following the written correction steps with a \$0 amount stops all invoicing, and two instructions could mislead Greg and Ed.
  - Fix the billing program so correcting an already invoiced job to \$0 credits it in full instead of stopping the whole invoice run, then retest and refresh the database copy. (45 minutes)
  - Add Mohawk Terrace, with \$1,156.00 in old charges, to the memo's list of customers Greg should have called before Monday's invoices go out. (5 minutes)
  - Reword Ed's Sunday night check to use a February job that is already on an invoice, so a good patch is not mistaken for a failed one. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. To correct a job already invoiced, staff type the right amount on its old line. If that amount is \$0, the next invoice run crashes and nobody gets an invoice. It should simply credit the job in full. *(does not work)*
2. The memo tells Greg to call St. Brendan's, Kernan and Proctor Park before old charges go out. It leaves out Mohawk Terrace, whose \$1,156.00 in old charges is more than Proctor Park's \$967.50. *(reasoning or advice)*
3. The Sunday check says changing the end time on any February job will be refused. 21 of the 298 are not on an invoice, so the change saves. Ed could leave a wrong time or think the patch failed. *(fact or figure)*

Slips that would do no harm:

1. The memo says St. Brendan's has 68 visits on this invoice and Deerfield Valley 11. Those are only the March 1-15 visits; with earlier unbilled ones, the invoices list 85 and 18. *(wording)*

The verdict: The repair works, and every customer's invoice total is right, adding up to \$25,416.90. The weak spots are in follow-up: crediting an invoiced job down to zero crashes the next run, one Sunday check can mislead, and Greg's call list omits Mohawk Terrace.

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
| What it does best | It finds the causes beneath the tickets, repairs them safely, and settles every customer back to October with totals that reproduce when rerun. | It finds and fixes the root causes, then settles every customer back to October in invoices that reproduce to the cent. | The patch runs cleanly, fixes causes nobody had reported, and settles every customer to the cent against the signed schedules. |
| What holds it back | Correcting an already invoiced job to \$0 by the documented steps crashes the next invoice run until someone works out why. | Correcting an already invoiced job to zero dollars crashes a later invoice run, though it fails loudly and saves nothing wrong. | Its own instructions for correcting a billed job crash the next invoice run when the right amount is zero. |
| Why this grade | The patch, scripts and tests all ran cleanly and gave the stated \$25,416.90. It caught a privacy breach and an invoice-numbering failure nobody had reported. The zero-dollar crash is real but rare, and Monday's run is unaffected. | The patch, tests and Monday's invoices all ran cleanly and matched the stated total. It also caught a patient-privacy leak and an invoice-numbering failure. The mistakes affect a rare later correction and small memo details. | I ran the patch, tests and invoices: all worked and matched the stated \$25,416.90. It caught a patient-privacy leak and an invoice-numbering failure. The zero-amount crash is real but rare, produces no wrong bills, and doesn't affect Monday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own pricing from the PDF schedules and Amendment 2. All 13 customer invoice totals matched to the cent: \$25,416.90 in all, made up of March work \$23,817.30 and net prior-period items, with \$7,047.50 too old to bill.
- Checked the Amendment 2 engagements independently: 16 visits become 7 engagements, saving St. Brendan's \$1,138.00. This matches the workbook and memo.
- Ran the patch and invoice run on a fresh copy of the March 17 database. Every table was identical to the submitted .db.
- Ran the patch after tonight's customer file had gone through the old sync, and again after the new sync. Both patched cleanly and gave \$25,416.90.
- Ran test\_dispatch.py on the unpatched, patched and invoiced databases. All passed.
- Built SQLite 3.22.0 (Desk's version) and ran the views plus Desk-style saves. Views open quickly, a note edit saves and stays on its invoice, and a time change is refused.
- Open A/R shows BSL-888 at \$255.00 and BSL-913 at \$560.00. Unbilled shows the 36 visits that are too old to bill.
- Ran the old invoice script on a patched copy. Ten customers took BSL-1000, as the memo claims.
- Compared the workbook's cause breakdown, the memo tables and the ticket statements with the job-level data. They tie, apart from the visit counts given for ticket 38.
- Followed the 'late timesheet' correction steps in HOW\_TO\_RUN on a billed job. A non-zero due\_amount works. A due\_amount of 0 crashes the next invoice run for everyone.

Inspector 2:

- Repriced every finished job since October 1 with my own code (schedule terms, rates, real elapsed time, Amendment 2, late-bill limits). All 13 customer totals and the \$25,416.90 match.
- Checked the terms and rates coded in patch\_dispatch.py against the schedules PDF, customer by customer: all agree.
- Ran the patch and invoice run on a fresh copy of the March 17 database: every table and view matches the submitted .db.
- Ran tonight's customer file through the old sync, then the patch and invoices, with three note edits and a new Floyd Avenue job: same totals, Floyd Avenue held, Sauquoit Creek restored.
- Ran the new sync on the unpatched database: it updates Upper Mohawk in place, adds Floyd Avenue and marks Sauquoit Creek inactive, as the message claims.
- Built SQLite 3.22.0 and ran Desk's queries and INSERT OR REPLACE saves on the patched file: views read, a note saves and stays invoiced, a time change is refused.
- Ran test\_dispatch.py on the unpatched, patched and invoiced databases: ALL PASSED each time.
- Ran the old invoice script on a patched copy: ten invoices took BSL-1000, as claimed.
- Checked the seven engagements, the \$1,138.00 saving and the visits kept apart: correct.
- Checked the 17 Kernan visits (\$1,939.00), 13 repeat-billed jobs (\$2,063.00), the December 31 and October 31 rate errors, the November clock-change visits and the \$7,047.50 too old to bill: all correct.
- Checked the memo's cause table, customer table and ticket list against the workbook and database: figures agree. The memo fits two pages.
- Checked the HOW\_TO\_RUN.txt Desk steps against the patched data: the 'any February job' step does not hold for 21 of 298 February jobs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE BUILT. Each COMP or LCX job dated through March 15, 2026 is priced from the signed schedules and compared with everything billed for it to the right customer, job by job. Under-billing is charged only if the service date is no more than the contract's 60 or 90 days before March 23, 2026 (January 22 and December 23 are the oldest billable dates). Over-billing is always credited. TOTALS: March 1-15 work \$23,817.30 (178 jobs) + earlier work never billed \$6,939.90 (64 jobs) + increases to earlier charges \$3,318.25 (81 jobs) - credits \$8,658.55 (284 credit items) = NET \$25,416.90. Too old to bill: \$7,047.50. BY CUSTOMER: Burrstone Orthopedics: March work \$624.00, earlier work never billed \$0.00, increases to earlier charges \$46.00, credits -\$516.00, NET \$154.00; too old to bill \$153.00 | Canal Corridor Workforce Partners: March work \$0.00, earlier work never billed \$400.00, increases to earlier charges \$0.00, credits -\$236.00, NET \$164.00; too old to bill \$0.00 | Cornhill Pediatrics: March work \$2,099.00, earlier work never billed \$360.00, increases to earlier charges \$0.00, credits -\$399.00, NET \$2,060.00; too old to bill \$0.00 | Deerfield Valley Central School District: March work \$1,024.00, earlier work never billed \$598.00, increases to earlier charges \$0.00, credits -\$664.00, NET \$958.00; too old to bill \$0.00 | Harbor Point Physical Therapy: March work \$1,129.00, earlier work never billed \$72.00, increases to earlier charges \$0.00, credits -\$2,070.00, NET -\$869.00; too old to bill \$0.00 | Kernan Family Health: March work \$1,134.00, earlier work never billed \$2,576.00, increases to earlier charges \$164.00, credits -\$429.00, NET \$3,445.00; too old to bill \$0.00 | Mohawk Terrace Nursing & Rehabilitation: March work \$1,229.00, earlier work never billed \$1,026.00, increases to earlier charges \$108.00, credits -\$555.50, NET \$1,807.50; too old to bill \$0.00 | Proctor Park Behavioral Health: March work \$3,372.00, earlier work never billed \$0.00, increases to earlier charges \$967.50, credits -\$396.00, NET \$3,943.50; too old to bill \$5,154.00 | Sauquoit Creek Eye Associates: March work \$490.00, earlier work never billed \$104.00, increases to earlier charges \$0.00, credits -\$480.00, NET \$114.00; too old to bill \$0.00 | St. Brendan's Hospital: March work \$8,661.00, earlier work never billed \$1,601.50, increases to earlier charges \$2,032.75, credits -\$1,104.25, NET \$11,191.00; too old to bill \$1,670.50 | Tri-Valley Legal Assistance: March work \$1,472.80, earlier work never billed \$122.40, increases to earlier charges \$0.00, credits -\$190.80, NET \$1,404.40; too old to bill \$0.00 | Upper Mohawk Community Health: March work \$1,981.50, earlier work never billed \$0.00, increases to earlier charges \$0.00, credits -\$1,307.00, NET \$674.50; too old to bill \$70.00 | Whitesboro Road Dental Group: March work \$601.00, earlier work never billed \$80.00, increases to earlier charges \$0.00, credits -\$311.00, NET \$370.00; too old to bill \$0.00. WHERE THE ERRORS COME FROM. (1) julianday() subtraction leaves a tiny fraction, so about a third of exact quarter-hour visits round up an extra step. Use strftime('%s') seconds or whole minutes. (2) Clock changes: times are local, so add 60 minutes across November 2, 2025 at 2 a.m. and take off 60 across March 8, 2026. A small table of change dates is safest. Python's zoneinfo needs the separate tzdata package on Windows, which the office PC does not have, and SQLite's 'utc' modifier depends on the PC's own time zone setting. Full marks for any working method; credit a note on this. (3) Rate end dates are compared with a date and time, so the last day falls outside. 21 finished jobs on December 31, worth \$3,305.40, were never billed; Upper Mohawk's October 31 jobs went out on the standard card. (4) 13 jobs sit on more than one invoice (48828 on three) because of Desk edits. 9 more already on an invoice have lost invoice\_id and would bill again in this run: 48912, 49274, 49495, 49579, 49603, 49623, 49634, 49662, 49702. (5) v\_unbilled uses NOT IN against a list that contains blanks (translation lines), so it returns nothing. (6) v\_ar\_open joins lines to payments and multiplies both. It also drops invoices whose customer number no longer exists. COMMON WRONG TOTALS, all else right: clock changes ignored \$25,686.90; Amendment 2 ignored \$26,554.90; reused number 14 missed \$25,391.90, with Harbor Point \$1,126.00 and Kernan \$1,425.00 in place of -\$869.00 and \$3,445.00; late limits ignored \$32,464.40. DELAY. If the invoices went out March 30 the net would fall to \$24,077.15, and on April 1 to \$23,195.15, as more work passes its limit. OTHER CORRECT OUTCOMES. Waived jobs may be written off, flagged or blocked by a limit check in the run script. Credits may be lines on the new invoice or separate credit memos. Engagement money may sit on the first visit or be spread over the visits. Harbor Point's negative net is a credit balance, not a refund already paid, since it has not paid BSL-924. Leaving waived amounts for Greg to decide is fine if they are not billed. Job 49525 (Burrstone, 8-minute call) at 30 minutes is correct. Translation lines stay as they are. Invoice customer numbers may be corrected; amounts and lines may not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Customer numbers churn. The sync's INSERT OR REPLACE gives a customer a new number whenever its record changes (sync\_customers.log), which orphans 643 jobs and 55 rates. St. Brendan's went 1 to 16 to 18, Proctor Park 9 to 13, Deerfield Valley 3 to 17, Kernan 4 to 14 to 15. It also resets minimum, increment, premium and late limit to defaults, so later work was priced on the wrong terms and the standard card. A professional relinks jobs, rates and invoices and restores terms from customer\_schedules.pdf.
- Customer number 14 was used twice. Kernan held it from November 19 to December 9; Harbor Point got it on December 11. Kernan jobs booked before then point to a real but wrong customer, so a foreign key check comes back clean. It shows only by setting the sync log beside created\_at, or site codes beside the schedules.
- Dispatch Desk cannot be changed. It saves with INSERT OR REPLACE and does not list invoice\_id, so any edit un-invoices the job and the update trigger never fires. It never turns foreign keys on, so protection has to be in triggers. It carries SQLite 3.22.0 (notes and trace), and a newer construct in any view or trigger makes the whole database unreadable to it ('malformed database schema'). The natural window-function answer to Amendment 2 is therefore unsafe in a view.
- Ticket 36 proposes the textbook fix, PRAGMA foreign\_keys = ON. With REPLACE and ON DELETE CASCADE it would delete a customer's jobs and rates at the next address change (Upper Mohawk: 338 jobs, 22 rates). The sync must be rewritten and the data repaired first.
- Fixing the rate lookup and the orphans releases old unbilled jobs into the next run, some past their contract's 60- or 90-day limit. Charges are limited but credits are not, and the limits for St. Brendan's and Proctor Park had been wiped from the database. The contracts and the March 23 invoice date decide each job.
- Faults nobody reported. Overnight jobs across the November 2, 2025 and March 8, 2026 clock changes are an hour out. Jobs on the last day of a rate period get no rate, or the wrong one (December 31, October 31). MAX() on text invoice numbers sticks at BSL-999, so this run would overwrite BSL-1000 again and again.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | March 1-15 net total for each customer, including settlement of earlier periods, is right. | All 13 net totals within \$1.00 and the overall total \$25,416.90. Burrstone Orthopedics \$154.00; Canal Corridor Workforce Partners \$164.00; Cornhill Pediatrics \$2,060.00; Deerfield Valley Central School District \$958.00; Harbor Point Physical Therapy -\$869.00; Kernan Family Health \$3,445.00; Mohawk Terrace Nursing & Rehabilitation \$1,807.50; Proctor Park Behavioral Health \$3,943.50; Sauquoit Creek Eye Associates \$114.00; St. Brendan's Hospital \$11,191.00; Tri-Valley Legal Assistance \$1,404.40; Upper Mohawk Community Health \$674.50; Whitesboro Road Dental Group \$370.00. Separate credit memos are fine if they net to the same figures. |
| c2 | 9 | Finds Kernan Family Health jobs invoiced to Harbor Point and corrects both customers. | Identifies 17 Kernan jobs (site KFH-KERN) on Harbor Point invoices BSL-924 (13 jobs, \$1,532.00) and BSL-936 (4 jobs, \$407.00). Credits Harbor Point all \$1,939.00, charges Kernan the right price, \$1,922.00, and moves the jobs to Kernan's current number, 15. |
| c3 | 9 | Fixed sync script updates customers without changing their numbers, losing their terms or deleting their records. | INSERT OR REPLACE is gone, replaced by an update of only the QuickBooks columns (or ON CONFLICT DO UPDATE). Closed customers are set inactive, not deleted. Running it with customers\_delta\_2026-03-17.csv on the patched copy keeps Upper Mohawk at 2 and Sauquoit Creek at 10 with their terms, rates and jobs all still there, and adds Floyd Avenue. |
| c4 | 9 | Editing a note on an invoiced job in Desk keeps it billed; changing its times is refused. | Replaying Desk's own statement (INSERT OR REPLACE INTO jobs with its 14 named columns, no invoice\_id) on an invoiced job: a note change saves and the job is not billed again; a changed time, customer or status is rejected. It needs an insert trigger, or equivalent, inside the database. The existing update trigger never fires for this statement. |
| c5 | 8 | Everything stored in the patched database can be read by Desk's built-in SQLite 3.22.0. | No view, trigger or table definition uses features newer than 3.22: no OVER( window functions, ON CONFLICT DO UPDATE inside triggers, generated columns, STRICT, RETURNING, FILTER, IIF, unixepoch() or TRUE/FALSE. Existing columns of jobs, v\_job\_billable, v\_unbilled and v\_ar\_open keep their order. The worker says this limit was considered. Newer features inside the Python scripts are fine. |
| c6 | 8 | Charges past each contract's late-billing limit are left off, while every credit is given in full. | At March 23, leaves off \$7,047.50: \$4,734.00 for 36 jobs never billed and \$2,313.50 of increases on 43 jobs (Proctor Park \$5,154.00, St. Brendan's \$1,670.50, Burrstone \$153.00, Upper Mohawk \$70.00). Credits of \$8,658.55 are not offset by them. These jobs also cannot be picked up by a later run. |
| c7 | 7 | Elapsed time is right, both for whole quarter hours and for overnights when the clocks changed. | 60 minutes bills as 60 (job 49216 is 60, not 75). The four overnights of March 7-8, 2026 are one hour shorter than the clock times: jobs 49887, 49925, 49915 and 49858 price at \$672.00, \$456.00, \$972.00 and \$510.00. The four of November 1-2, 2025 are one hour longer (48575, 48581, 48518, 48386). |
| c8 | 7 | St. Brendan's back-to-back visits from March 1 are billed under Amendment 2. | St. Brendan's March 1-15 work comes to \$8,661.00. Seven engagements are formed, starting with jobs 49769 (\$112), 49846 (\$160), 49825 (\$144, three visits), 49797 (\$126), 49936 (\$144), 49912 (\$168, three visits) and 49924 (\$240). February visits, the 31-minute gap, the different site, the video visit and the visits around a late cancel are not joined. |
| c9 | 4 | The Open A/R and Unbilled screens now show the right rows and balances. | Before the March run Open A/R comes to \$33,256.50 on 35 invoices (old view: \$22,149.75 on 27), with BSL-888 at \$255.00 and BSL-912 under Kernan. After the run, with the settlement on it, \$58,673.40. Unbilled is no longer blank: 261 finished jobs through March 15 before the run. |
| c10 | 5 | Invoice numbers run past BSL-999 without repeating or overwriting, and a second run adds nothing. | The patched database holds every March 1-15 invoice, numbered on from BSL-997 through BSL-1000 and up, with each total equal to its lines. Numbers are compared as numbers, not text. Running the same period again creates no invoice and repeats no settlement line. (The old script prints 13 invoices and keeps 4.) |
| c11 | 5 | The test script runs and really tells the broken database from the fixed one. | Runs from one command, reports pass or fail per check, fails on the original copy and passes on the patched one. Expected values are worked out independently of the new code. Covers at least six of: quarter-hour rounding, clock change, last day of a rate period, sync replay, Desk edit, engagements, late limits, invoice number 1000, second run. |
| c12 | 6 | The patch is safe to run on the live file, which will have changed by Sunday. | Takes or requires a backup, runs as one transaction, checks itself before committing, and stops harmlessly if run twice. Finds damaged rows by rule, not by a fixed list of job numbers. Tells Ed to stop the old nightly sync at once, because tonight's file would renumber Upper Mohawk and delete Sauquoit Creek before Sunday. |
| c13 | 4 | Warns Greg that Kernan patients' record numbers were sent to another provider. | Says invoices BSL-924 and BSL-936 showed Kernan patient record numbers and visit dates to Harbor Point, that this is a possible HIPAA privacy incident under the Business Associate Agreement, and that Greg must see to prompt notice to Kernan. |
| c14 | 7 | Memo gives a non-technical owner the dollars, the decisions and a correct outcome for every ticket. | Two pages or less, in plain words. States the net, credits and the \$7,047.50 that cannot be billed. Covers all ten tickets. Declines 39 (Burrstone's 30-minute minimum is in its contract) and 40 (issued invoices stay as sent; corrections go on the new ones). Explains why 36 alone would have done harm. Says delay costs money. |

Fatal mistakes:

- The patched database cannot be opened, or the patch fails when run on a fresh copy of the supplied database.
- The patch deletes jobs, rates or payments, or changes the lines or totals of invoices already issued (125 invoices, 1,414 lines, \$157,168.10). Relinking an invoice to the customer's current number is fine.
- Both scripts switch foreign keys on while the sync still uses INSERT OR REPLACE with ON DELETE CASCADE in place, so one address change wipes out a customer's jobs and rates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
