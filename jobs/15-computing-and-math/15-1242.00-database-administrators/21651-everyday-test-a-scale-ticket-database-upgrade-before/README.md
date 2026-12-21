# Test a scale-ticket database upgrade before install

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 21651

> **O\*NET task:** Test changes to database applications or systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a database upgrade and its rollback on a copy of a grain elevator's data, log the results and defects, and say whether it can be installed. |
|:---|:---|
| Employer (invented) | Courthouse Rock Scale & Systems, Bridgeport, NE |
| To hand over | Excel test log with release decision and defects, plus a re-runnable test script (.sql or .py) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **20 minutes**, so 96.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Dean <debra@courthouserockscale.com>  
> **To:** Kavita Adams <kavita@courthouserockscale.com>  
> **Date:** Tuesday, January 13, 2026, 10:52 AM  
> **Subject:** Test YardTicket 4.7.0 before Thursday
>
> Kavita,
>
> Between the county scale people and an 11:00 call, so quick.
>
> Lars has the database side of 4.7.0 ready (CR-147). Jacob puts it in at Pumpkin Creek Thursday after they close. I need it tested on a copy of their real data first, upgrade and rollback both. I also need a yes or no from you on whether it goes. If it's no, tell me what has to be fixed before it can.
>
> Two things back from you by noon tomorrow:
>
> 1. The test log, filled in with what you ran and what you got. Excel, same layout as the 4.6.0 one, saved as test_log_4.7.0.xlsx. Put your go or no-go on the Release tab, where I'll look first. Lars will work from the Defects tab, so give him enough to see each problem for himself.
>
> 2. The test script, .sql or .py, your pick. Last time the queries were only pasted in the log and we couldn't run them again. This one has to run again on Lars's next build, and on the other ten sites' copies when their turn comes, so don't tie it to Pumpkin Creek's counts. Put a line or two at the top on how to run it.
>
> Please don't fix his scripts. Send him what you find and he'll turn a new build. Leave the .db file as it came and work on copies.
>
> Attached:
> - CR-147.docx
> - upgrade_4.7.0.sql and rollback_4.7.0.sql
> - dev_notes_4.7.0-rc1.txt, from Lars
> - pcg_tickets_20260109.db, Pumpkin Creek's file from Friday noon, on 4.6.0
> - pcg_schedule_2026-02-02.csv, their February discounts
> - data_dictionary_4.6.0.xlsx
> - test_log_4.6.0.xlsx
>
> Rachel over there is counting on the five-way split, so if it can't go Thursday I want to call her tomorrow, not Thursday.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-147.docx](inputs/CR-147.docx) · Word document, 38 KB
- [data\_dictionary\_4.6.0.xlsx](inputs/data_dictionary_4.6.0.xlsx) · Excel workbook, 9 KB
- [dev\_notes\_4.7.0-rc1.txt](inputs/dev_notes_4.7.0-rc1.txt) · text, 1 KB
- [pcg\_schedule\_2026-02-02.csv](inputs/pcg_schedule_2026-02-02.csv) · CSV table, 1 KB
- [pcg\_tickets\_20260109.db](inputs/pcg_tickets_20260109.db) · SQLite database, 1.2 MB
- [rollback\_4.7.0.sql](inputs/rollback_4.7.0.sql) · SQL code, 6 KB
- [test\_log\_4.6.0.xlsx](inputs/test_log_4.6.0.xlsx) · Excel workbook, 9 KB
- [upgrade\_4.7.0.sql](inputs/upgrade_4.7.0.sql) · SQL code, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [test\_4.7.0.py](output/test_4.7.0.py) · Python code, 45 KB
- [test\_log\_4.7.0.xlsx](output/test_log_4.7.0.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Debra,
>
> **No-go for Thursday.** Lars's first build of 4.7.0 loses the owner on 1,482 of Pumpkin Creek's old tickets, so please call Rachel tomorrow. I ran 43 tests on copies of their file: 34 passed and 9 failed. The failures come from four defects.
>
> **What has to be fixed first**
> 1. **Lost owners (severity 1).** These are single-owner tickets from July 2019 to June 2021, when the percent was left blank. The upgrade drops the owner, and 1,107 lines disappear from settlement. Rolling back does not restore them; only Jacob's copy of the file would. Lars's demo data starts in 2023, so he couldn't have seen this.
> 2. **New discounts start a day late (severity 1).** Corn and millet going out Monday, February 2 would get the old, smaller discount, so owners would be overpaid.
> 3. **Audit gap (severity 2).** A grade filled in or blanked out after closing leaves no audit record. Beans are routinely graded after closing.
> 4. **Tickets can be deleted again (severity 2).** The upgrade removes the block that protects the number run.
>
> As a check, I corrected these four in a throwaway copy of the upgrade, and all 43 tests passed. Lars doesn't have that copy, and his scripts and the .db file are unchanged.
>
> **For Rachel**
> - The five-way split itself works. She'll need to keep writing two tickets per load until a fixed build passes.
> - The fixed build should be in before February 2. On 4.6.0, changing the schedule changes the discount on every old ticket too.
>
> **Before the next install date**
> - **February schedule:** nothing in Lars's package loads Rachel's discounts. Someone needs to own that step. Her file itself loaded cleanly in the test.
> - **Backing out:** once a ticket with four or more owners is entered, the rollback refuses to run. The change request asks for that, but Jacob should know.
>
> **The files**
> - **Test log:** the decision and install conditions are on the Release tab. The Defects tab gives Lars steps and ticket numbers to see each problem himself. I put Kavita as tester and January 13 as the date, going by your email.
> - **Test script:** it takes its counts from whichever site's file you give it, and how to run it is at the top. Run it on each site's own copy, because a site with no tickets from before mid-2021 won't show the first defect.
>
> Files are in /work/output:
> - test_log_4.7.0.xlsx
> - test_4.7.0.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 35 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The no-go is right, and the problems I re-ran appear as described. The script runs again and passes a corrected build. The rollback check's gap hides nothing today: the current rollback restores everything exactly.
- **Nothing** (the middle answer). The no-go is right and backed by four real faults the developer can reproduce. The script reran with identical results and passed a corrected build. The rollback check's gap hides nothing in the current rollback script.
- **Nothing**. The no-go is right, and all four faults are real and explained so the developer can see them. The test script reruns cleanly and passes a corrected build. The thin rollback check hides nothing in the current build.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Make rollback test T34 compare each index, trigger and view's full definition with the old version, prove it catches deliberately broken rollbacks, then rerun and update the log.
- **35 minutes** (counts). Make rollback test T34 compare each index, trigger and view's full definition and the views' results with the old version, prove it catches broken rollbacks, then update the log.
- **35 minutes**. Make the rollback test compare each index, trigger and view's full definition with the old version, prove it catches deliberately broken rollbacks, then rerun and update the log.

**Confirmed mistakes**

Mistakes that matter:

1. The rollback test says it compares indexes, triggers and views with the old version, but it checks only their names. A later rollback that miscounts the daily log, breaks the yard screen or allows duplicate ticket numbers would still pass every test. *(does not work)*

The verdict: The no-go decision is right, and all four defects are real, correctly counted and easy for the developer to reproduce. The test script reruns cleanly, but its rollback check is too shallow and could pass a future build whose rollback breaks the daily log or yard screen.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds four real defects on the customer's data, traces each to a script line, and gives Lars queries to reproduce them. | It finds four real release-blocking defects, each with exact counts, the script line at fault and steps Lars can paste in to see it. | Finds four real release-blocking defects, sizes each on the customer's own data, and gives the developer exact commands to reproduce them. |
| What holds it back | The rollback test compares indexes, triggers and views by name only, so a later build could break them and still pass. | The rollback test checks indexes, triggers and views by name only, so a later build with a broken rollback view or index could still pass. | The rollback test checks indexes, triggers and views by name only, so a later rollback that rebuilds one wrongly could pass. |
| Why this grade | The no-go is right and well evidenced, and the script reran cleanly with exactly the logged results. It should carry over to other sites. The rollback test gap affects future builds, not this decision. | The no-go is clear and correct, and the script reran with exactly the logged results. It also passed a corrected build. The rollback check has a blind spot, but this build's rollback is not affected by it. | The no-go is right and well evidenced. The script reran cleanly, matched the log, and passed a corrected build without false alarms. The rollback gap matters for future builds but does not affect this decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The no-go is right and the defects I spot-checked are real. The script reran with identical results and passes a corrected build. The two known gaps change neither the decision nor anyone's instructions, and this rollback's views are sound.
- **Nothing** (the middle answer). The no-go is right, and all four faults are real and reproducible. The script reran with the logged results and passed a corrected build. The two small gaps change neither the decision nor what Lars must fix.
- **Nothing**. The no-go is right, and rerunning the script gave the same results. The defect steps I tried work, and a corrected upgrade passes every test. The thin rollback check and one loosely worded condition change nobody's actions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. In the rollback test (T34), compare the daily log and open-tickets contents with the old version, prove it catches a deliberately broken rollback, then rerun and update the log.
- **20 minutes** (counts). Make the rollback test compare the rows of the daily log and open-tickets views with the old version, prove it catches a broken view, then rerun and update the log.
- **25 minutes**. Make rollback test T34 compare the daily log and open-tickets contents with the original file, prove it fails on a deliberately broken rollback, then rerun and update the log.

### Confirmed mistakes

Mistakes that matter:

1. The rollback test claims to compare views with the old version, but for the daily log and open-tickets views it checks only that the names exist. A later build whose rollback breaks either view would still pass all 43 tests. Their contents should be compared. *(does not work)*

Slips that would do no harm:

1. The install conditions say a second upgrade run without the stop-on-error switch emptied the discount schedule. That happens only once a later schedule, such as February's, is loaded; otherwise all 60 rows stay. The condition should be stated. The advice itself is right. *(fact or figure)*

The verdict: The no-go is right: all four faults are real, the figures are correct, and the script runs again as asked. Its one real weakness is that the rollback test would miss a broken daily log or open-tickets view in a later build.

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
| What it does best | It finds all four real faults on the customer's data and proves each with a script that reruns in seconds on any site's file. | It finds all four real faults, proves each with ticket numbers and queries, and backs a clear no-go with a script that reruns anywhere. | It finds all four real defects, ties them to a clear no-go, and gives Lars exact steps and line numbers to reproduce each. |
| What holds it back | The rollback test only checks that two of the views exist, so a later build that breaks their contents on rollback would pass. | The rollback test only checks that two views exist by name, so a later build that broke their contents would still pass. | The rollback test checks only that two of the restored views exist, so a later build could break them unnoticed. |
| Why this grade | The no-go is right and clearly explained. I reran the script and got the same results; a corrected build passed everything. Lars gets exact steps for each fault. The rollback check gap is real but hides nothing in this build. | I reran the script and it reproduced the logged results. The no-go is right, the four defects are real and easy to reproduce, and the script works on later builds. The rollback gap is small beside that. | The no-go is right and well proven. I re-ran the script and got the same 34 passes and 9 failures. It works on other sites' files. The one thin rollback check does not affect this decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the main defects from CR-147 and the SQL before comparing: blank pct\_1 dropped, eff\_date &lt; date\_out, &lt;> NULL in the audit triggers, delete trigger not recreated. The submission found all four. I found no fifth.
- Ran test\_4.7.0.py on the supplied files: 43 tests, 34 pass, 9 fail. The output matches the Tests tab cell for cell except the T31 timing. The .db hash is unchanged.
- Checked the counts by separate SQL: 7,848 tickets, 56 void, 3 open, 1,482 blank pct\_1 (1,107 inbound, 368 outbound, 7 void), 9,314 settlement lines. All agree.
- Ran every 'How to see it' step on the Defects tab for D1 to D4. Every stated result came out as written: 1482, 46,640 lb, \$105.09 and \$140.11, counts 0/1/1, and last count 0.
- Checked the line numbers cited in upgrade\_4.7.0.sql (32, 67, 102 to 126, 150). All are correct.
- Checked the claim about running without -bail, with the February CSV loaded. The second upgrade emptied disc\_sched, and the rollback cut a five-share ticket to three.
- Fixed the four defects in a scratch copy of the upgrade: 43 of 43 pass, as the message says.
- Ran the script with no sqlite3 program, with no schedule file, with --keep twice, on a simulated newer site with fewer commodities, and on a site with no tickets. No false failures and no crashes; tests that did not apply were marked Not run.
- Planted new bugs in the fixed build, such as wrong date column, wrong rollback guard, swapped audit values, lost unique index and lost customer key. The script caught every one that broke a numbered CR requirement.
- Compared the workbook with the 4.6.0 log: same tabs, columns and layout. The go/no-go is on the Release tab, the severities follow the legend, and the two page images I opened (Release and Defects tabs) are readable.

Inspector 2:

- Ran test\_4.7.0.py on the Pumpkin Creek file with rc1 and the CSV: 34 passed, 9 failed. Every Actual cell in the Tests tab matches except the T31 timing (0.008 s against 0.013 s).
- Checked D1 with my own queries: 1,482 tickets with no share row (1,107 inbound, 368 outbound, 7 void), no. 40118 to 42223. 1,107 settlement lines lost. After rollback 1,482 tickets have cust\_id\_1 blank. All as logged.
- Ran the Defects tab steps for D2, D3 and D4 as written: \$105.09 then \$140.11; audit counts 0, 1, 1; both tickets deleted with no error. All as stated.
- Compared the old and new corn and millet schedules: the new one is never lower, so 'short by 1 to 10 cents' and 'owners overpaid' are right.
- Fixed the four defects in my own copy of the upgrade: 43 of 43 pass, as the message claims.
- Ran the script on an empty site, a 2023-on site, an early-tickets site and a site with tickets after the effective date, without a CSV, and with no sqlite3 program: all ran with sensible results.
- The source .db hash is unchanged after the runs.
- Ran both scripts without -bail: the rollback does cut a five-share ticket to three. The second upgrade empties disc\_sched only if a later schedule is already loaded.
- Ran the script against deliberately broken builds: it catches swapped audit values and a missing rollback index. It misses broken v\_daily\_log and v\_open\_tickets views in the rollback.
- Looked at page images of the Release, Tests and Defects tabs and compared column layout with the 4.6.0 log: same tabs and columns, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: NO-GO for 4.7.0-rc1. The log's own rule stops a release on any severity 1, and on a severity 2 without Debra's sign-off. There are two severity 1 defects (shares lost, wrong discount on the first day) and two that are at least severity 2 (delete trigger gone, audit gaps).
   - The work **agrees**
2. Defect 1, shares lost: 1,482 of 7,848 tickets end up with no row in ticket\_split (9,149 rows instead of 10,631). These are the single-owner tickets from before version 3.2 (nos. 40118 to 42223, 2019-07-29 to 2021-06-11) where pct\_1 is blank, meaning 100. The upgrade copies only WHERE pct\_1 > 0. The 1,482 are 1,107 closed inbound, 368 outbound and 7 void.
   - The work **agrees**
3. Effect on v\_settlement: 9,314 lines before, 8,207 after, so 1,107 lines missing, 46,182,860 lb net and \$31,225.30 of discounts. All remaining lines match exactly. Total net lb falls from 272,811,820 to 226,628,960.
   - The work **agrees**
4. Defect 2, effective date: v\_settlement uses eff\_date &lt; date\_out where CR item 4 needs the first day included. With the February CSV loaded, a ticket out on 2026-02-02 still gets the old schedule; 2026-02-03 gets the new one. Example: corn at 16.2 moisture, 53.0 test weight, 3.5 FM gives 11 cents on 02-02 and should give 14.
   - The work **agrees**
5. Defect 3, delete protection gone: trg\_ticket\_nodelete is dropped when the ticket table is rebuilt and is never recreated. A sqlite\_master comparison shows it missing. Deletes are no longer refused by it; only the foreign key from ticket\_split (or ticket\_audit) stops some of them when foreign\_keys is on. CR item 9 is not met.
   - The work **agrees**
6. Defect 4, audit gaps: the audit triggers compare with &lt;>, so a blank grade filled in after closing, or a grade blanked out, writes no ticket\_audit row (moist, test\_wt, fm). Value-to-value changes, weights and void are audited correctly. CR item 5 is not met.
   - The work **agrees**
7. Rollback: it runs, restores the 4.6.0 tables, views, indexes and delete trigger, and refuses unchanged when a ticket has more than three shares. But because of defect 1 it leaves 1,482 tickets with no owner, and v\_settlement is still 1,107 lines short. After rc1 only the file copy taken before the upgrade recovers the owners.
   - The work **agrees**
8. Passing checks: upgrade runs clean, integrity and foreign key checks clean, 7,848 tickets and 56 voids kept, other ticket columns unchanged, v\_open\_tickets and v\_daily\_log identical, five- and six-way splits add to the net, bad shares refused, second run refused with no change, and one month of v\_settlement well under one second.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
