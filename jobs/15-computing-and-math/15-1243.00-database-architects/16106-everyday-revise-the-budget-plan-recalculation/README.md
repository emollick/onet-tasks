# Revise the budget plan recalculation function

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16106

> **O\*NET task:** Develop or maintain archived procedures, procedural codes, or queries for applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a PostgreSQL function that recalculates heating customers' monthly budget payments under new season rules, and supply its output on the client's test data. |
|:---|:---|
| Employer (invented) | Norumbega Systems Group, Bangor, ME (for client Sebec Valley Oil & Propane Co.) |
| To hand over | SQL deployment script and CSV of test results |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **2 minutes**, so 99.6% of a person's time is saved (three judges: 2 minutes, 2 minutes, 2 minutes) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Li, Director of Customer Accounts, Sebec Valley Oil & Propane Co.  
> **To:** Database Services, Norumbega Systems Group, Bangor (database.services@norumbegasystems.com)  
> **Cc:** Debra Yoshida, Norumbega Systems Group; Richard Berry, Sebec Valley  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** CR-2026-041: budget plan recalculation function for the 2026-27 season
>
> Good morning,
>
> Under our support agreement, I am writing to request a revision to the database function that recalculates our customers' budget plan payments each June, fuelops.budget_plan_recalc.
>
> Our rules have changed considerably for the coming season, and the approved rules are attached. The function has had only its prices updated for several years. It also clears reviews our branches have already approved, which caused some embarrassment with customers last June, and it has become too slow for the Budget Review screen. Mr. Berry's note sets out what the screen and the nightly job expect, including two new options for looking at a single account.
>
> Please provide the following:
>
> 1. The deployment script for the revised function, CR-2026-041_budget_plan_recalc.sql, ready for Mr. Berry to run in test and then in production. It should meet our change standard.
> 2. The list the function returns for plan year 2026, all branches, when run against the attached test copy, as CR-2026-041_test_results.csv with a header row. The branch managers will check it against their own figures before we approve the change.
>
> Attached are the table definitions, the current function, the test data, the 2026-27 rules, Mr. Berry's interface note and our change standard. The database is PostgreSQL 16.
>
> We would be grateful to have both files by the end of the day on Friday, June 12. Customer letters are to be printed on June 22, and the first payment falls due on July 15.
>
> Thank you for your assistance.
>
> Yours sincerely,
>
> Kavita Li  
> Director of Customer Accounts  
> Sebec Valley Oil & Propane Co.  
> Dover-Foxcroft, Maine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_fuelops\_schema.sql](inputs/01_fuelops_schema.sql) · SQL code, 7 KB
- [02\_budget\_plan\_recalc\_current.sql](inputs/02_budget_plan_recalc_current.sql) · SQL code, 4 KB
- [03\_fuelops\_test\_data.sql](inputs/03_fuelops_test_data.sql) · SQL code, 43 KB
- [04\_Budget\_Plan\_Rules\_2026-27.pdf](inputs/04_Budget_Plan_Rules_2026-27.pdf) · PDF, 7 KB
- [05\_Budget\_Review\_interface\_note.docx](inputs/05_Budget_Review_interface_note.docx) · Word document, 38 KB
- [06\_SVO-IT-07\_Database\_Change\_Standard.pdf](inputs/06_SVO-IT-07_Database_Change_Standard.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-2026-041\_budget\_plan\_recalc.sql](output/CR-2026-041_budget_plan_recalc.sql) · SQL code, 21 KB
- [CR-2026-041\_test\_results.csv](output/CR-2026-041_test_results.csv) · CSV table, 5 KB

Covering note. The graders had it too.

> **Subject: CR-2026-041: deployment script and test results**
>
> Dear Ms. Li,
>
> Both files are ready: the deployment script for Mr. Berry, and the 2026 list for the branch managers to check.
>
> **Please act on this first.** Ask Mr. Berry to keep the nightly job BUDGET_RECALC switched off in production until the new script is in. The old function still clears approved reviews. When I ran it on the test copy, it wiped both approvals already on file. If the job has run since June 5, please check that those approvals are still there.
>
> **The list**
>
> There are 55 accounts:
>
> | Branch | Approved | Held | Pending | Total |
> |---|---|---|---|---|
> | Bangor | 1 | 10 | 14 | 25 |
> | Dover-Foxcroft | 0 | 5 | 12 | 17 |
> | Millinocket | 1 | 3 | 9 | 13 |
>
> Of the 18 held accounts:
> - 11 are held for a change of more than 25 percent.
> - 3 are held for estimated gallons.
> - 2 are held for a balance over \$750.
> - 1 is held for a credit.
> - 1 is held because it has no automatic-delivery tank.
>
> **Points for the branch managers**
>
> - **B2-025197 (Bangor, approved at \$240):** this review was approved on May 27 using the April 30 balance. The rules would now give \$250. I left it as approved, as rule 6.2 requires.
> - **M3-025250 (Millinocket, approved at \$285):** this one also used the April balance, but the payment comes out the same.
> - **D5-025384 (Dover-Foxcroft):** the unapproved review keyed at \$290 is replaced by a calculated \$220.
> - **B1-025433 (Bangor):** the unapproved review keyed at \$210 is removed, because the plan is cancelled.
> - **B3-020513 and B4-024489 (Bangor):** each has a correction ticket of +22.5 gallons (885479 and 885552), but the table notes say corrections are negative. I counted them as recorded. If the sign is wrong, the payments fall from \$330 to \$315 and from \$450 to \$435.
>
> **Testing**
>
> - The function reproduces the worked example in section 7 of the rules. A separate calculation written from the rules matched all 55 accounts.
> - On a made-up database of about 9,400 accounts and 6.2 million tickets, a full run took about 2 seconds. Your server will differ, so Mr. Berry should time a full run in test.
> - Account previews, the four error messages, repeat runs and an approval made during a run all behaved as his note asks.
>
> **Where the rules left room, I assumed**
>
> - The 25 percent test uses the change as shown, to one decimal. No account here is affected.
> - Corrections that cancel out all of a tank's deliveries count as "no gallons delivered". No account here is affected.
> - From next season, a customer moving from a \$0 payment to any payment shows as 100 percent and is held.
>
> **Questions**
>
> 1. Will pending reviews be marked approved when the letters print on June 22? Only approved reviews are locked. A later nightly run could change a pending figure already mailed if a ticket or balance is corrected. Otherwise, please stop the nightly job that day.
> 2. Whose name should go in the script's history? Your standard asks for a person. I entered "Norumbega" dated June 12, so please have it completed before the script is archived.
>
> For Mr. Berry: the script replaces the function but does not run it. The steps for backing it out are at the top of the file.
>
> Files are in output/:
> - CR-2026-041_budget_plan_recalc.sql
> - CR-2026-041_test_results.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 minutes | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script installs cleanly, even twice, and its list matches the one handed in and my separate calculation from the rules. Approved reviews stay untouched. Naming the firm instead of a person in the history changes nothing in use.
- **Nothing** (counts). The script installs cleanly, runs fast and follows the new rules. An independent recalculation matched every customer, and approved reviews stayed untouched. The history line names the firm, not a person, which changes nothing in use.
- **Nothing**. The script installs cleanly, and its figures match an independent recalculation under the new rules. Approved reviews stay untouched and a company-sized run takes seconds. The firm's name in the history line, instead of a person's, changes nothing in use.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The new line in the script's change history gives the author as "Norumbega", the firm. The client's change standard asks for the name of the person who made the change, as the earlier lines show. *(missing)*

The verdict: The script installs cleanly, can be run twice, follows the new budget rules, protects approved reviews and runs fast at near-production customer numbers. The results list matches a fresh run exactly. The only slip is a history note naming the firm instead of a person.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Every payment matches an independent recalculation of the rules, approved reviews stay untouched, and a production-sized run finishes in under a second. | The script runs cleanly, applies every new rule correctly, keeps approved reviews untouched, and finishes a production-sized run in under a second. | The script applies every rule correctly, protects approved reviews, and reproduces the delivered results list exactly when run on the test copy. |
| What holds it back | The change history names the firm rather than the person who made the change, which the client's standard asks for. | The change history names the firm instead of the person who made the change, which the client's standard requires. | The change history names the firm instead of the person, and no short note points branch managers to held or unusual accounts. |
| Why this grade | The script installed cleanly twice, reproduced the results file exactly, and handled previews, errors and approved reviews as specified. Most professionals would miss at least one of the many traps in these rules; this has only a trivial naming slip. | I ran the script on the test data and got exactly the list supplied. Error messages, preview and repeat runs all work, and it is fast. Most professionals would miss at least one rule; this has only a trivial slip. | I ran it: it installs cleanly twice, matches the results file exactly, gives clear error messages and leaves approved reviews untouched. Most professionals would miss at least one rule or edge case; the only slip is trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The script installs cleanly, can be run twice, keeps approved reviews and reproduces the 55-account list exactly. Only the missing person's name breaks the client's standard. The brief double listing in previews is rare and saves nothing.
  - Replace the firm's name in the script's change history with the name of the person responsible, as the client's change standard requires. (2 minutes)
- **2 minutes** (counts). The script installs cleanly, runs twice safely, and its list matched my separate calculation from the rules. Only a person's name is missing from the history. The brief duplicate line in previews is rare, harmless and can stay.
  - Replace the firm's name with the responsible person's name in the script's change history, as the client's change standard requires. (2 minutes)
- **2 minutes**. The script installed cleanly twice, and its results matched the submitted list exactly. Approved reviews stayed untouched. Only a person's name is missing from the history; the brief duplicate in previews saves nothing and can stay.
  - Replace the firm's name in the script's change history with the name of the person responsible, as the client's change standard requires. (2 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If a branch approves a review while a preview is running, the preview lists that account twice, once approved and once recalculated. It should show only the approved row. The window is under about a second and nothing is saved. *(does not work)*
2. The script's change history names the firm, "Norumbega", where the client's change standard requires a person's name. The message admits this and asks for it to be completed. *(missing)*

The verdict: The script runs cleanly, follows the new rules, protects approved reviews and is fast; all 55 results check out. Only two small flaws remain: a rare duplicate line in previews, and a firm's name where a person's is required.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | The script installs cleanly, applies every rule correctly, protects approved reviews, and reproduces the delivered 55-account list exactly when run. | The script runs cleanly, can be run twice, protects approved reviews, and reproduces the delivered 55-account list exactly. | The script runs cleanly, can be run twice, applies every rule correctly, and reproduces the delivered 55-account list exactly. |
| What holds it back | The change history names the firm instead of a person, so someone must edit the script before it meets the client's standard. | The change history names the firm rather than a person, so someone must edit the script to meet the client's standard. | The change history names the firm instead of a person, so the client must complete it to meet its own standard. |
| Why this grade | I ran it: figures, error messages, permissions and previews all worked as asked. It also warns that the old job wipes approvals and flags doubtful records. Most professionals would miss at least one of these traps. | Both files work as requested, and I reproduced the results exactly. It also warns that the old nightly job wipes approvals and flags suspicious data for the branches. Only trivial slips remain, where most professionals would miss a rule or two. | I installed and ran it: it works, and its list matches the one delivered. Approved reviews stay protected. The message warns that the old nightly job wipes approvals and flags odd data. Only trivial slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a scratch PostgreSQL 16 database from inputs 01-03. The script ran cleanly twice and left one function version, owned by fuelops\_owner, SECURITY DEFINER, with execute granted only to fuelops\_app and fuelops\_batch.
- Ran the function for 2026, all branches: the output is identical to the submitted CSV (55 rows), and the preview gives the same list.
- Wrote a separate Python calculation from the rules: all 53 unapproved accounts match on every figure and reason code. The 2 approved rows come back exactly as keyed.
- Section 7 worked example: 779.9 gal, \$2,842.84, \$2,917.59, \$270, +3.1%, pending. Timestamps on the usage-year boundaries were handled correctly.
- Errors SV001 to SV004 are raised with readable messages. SV003 is raised only when the run needs the affected station.
- Single-account calls (saved, preview, approved, cancelled plan, wrong branch, unknown account) behave as the interface note asks, and previews write nothing.
- Changed the season settings (10 payments, usage end April 30): the function followed the tables with no code change.
- Back-out steps work, and the header's warning that three-argument calls become ambiguous is true.
- Loaded about 9,400 accounts and 1.2 million tickets: a full run took about 1.3 s and a single-account preview about 2 ms.
- Approved a review during a saved run: the approval survived. Approved a review during a full preview: the account came back twice.
- Message: branch and reason counts, the \$250 recalculation for B2-025197, the unchanged \$285 for M3-025250, and the \$315 and \$435 sign-flip figures are all correct.

Inspector 2:

- Built scratch PostgreSQL 16 copies from the three input scripts. The deployment script ran cleanly, ran a second time without error, and also ran with the old version put back. One function version was left each time.
- Ran the function for 2026, all branches. The output is identical to the submitted CSV (55 rows, same columns, same order), and a repeat run gives the same list.
- Wrote a separate calculation from the rules in Python. Gallons, fuel cost, balance, payment, percent change, service plan, total and reason code matched on all 53 recalculated accounts. The other two are approved reviews, correctly returned as saved.
- Put the section 7 worked example through the function: 779.9 gal, \$2,842.84, \$2,917.59, \$270, +3.1%, pending. This matches the rules.
- Checked the message's figures: branch and status table, hold-reason counts, \$250 for B2-025197, \$285 for M3-025250, and the \$315 and \$435 effect of the two +22.5 gallon correction tickets. All correct.
- Ran the old function on the test copy. It wiped both approved reviews, as the message says.
- Previews ran as fuelops\_app in a read-only transaction, wrote nothing and matched the saved run. Single account, branch and account mismatch, cancelled plan and approved account cases all behaved as the interface note asks.
- SV001 to SV004 were each raised with a readable message. SV003 and SV004 were raised only when the run needed the missing station or product.
- Approved a review in another session while a run was under way. The approval was kept and returned in the list.
- Loaded about 9,455 accounts and 4.1 million tickets. A full run took about 0.6 s, Bangor 0.24 s and one account 2 ms.
- Checked the change standard: owner, SECURITY DEFINER, fixed search\_path, no PUBLIC execute, same two roles granted, no floating point, seasonal values read from tables, set-based code. All met. The history line carries the firm's name instead of a person's, and the message openly asks for that to be completed.
- Tested the back-out note: with both versions present, a three-argument call does fail as ambiguous, as the script header states.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The test run for plan year 2026, all branches, returns 55 rows (BGR 25, DFX 17, MLK 13): active customers with an active 2025 plan. Cancelled, dropped, inactive and non-budget customers are absent. New payments total \$13,270.00.
   - The work **agrees**
2. Statuses: 35 pending (\$8,685.00), 18 held (\$4,060.00), 2 approved (\$525.00). Holds by reason: NOT 1, CRD 1, BAL 2, CHG 11, EST 3, using the first applicable reason in the order of rule 6.1.
   - The work **agrees**
3. Weather factors (normal / actual degree days, Jun 2025 to May 2026): KBGR 7303/7613 = 0.9593, DFXM 8011/8243 = 0.9719, KMLT 8494/8460 = 1.0040, applied only to the non-base-load share.
   - The work **agrees**
4. Approved reviews for customers 25197 (\$240.00) and 25250 (\$285.00) come back exactly as stored with status A. The unapproved row for 25384 is recalculated to \$220.00, and the leftover row for cancelled customer 25433 is deleted.
   - The work **agrees**
5. Customer 23637 (oil and propane tanks, two service plans): 686.6 gal, fuel \$2,514.63, service plans \$374.45, balance -\$212.40, total \$2,676.68, payment \$245.00, change -12.3%, pending. Joins must not multiply tanks by service plans.
   - The work **agrees**
6. Customer 23759 (two propane tanks): 653.3 gal combined, so the \$3.099 tier applies to all gallons; fuel \$2,024.58, payment \$200.00. Customer 24876 has a \$4.749 cap above the \$4.599 budget price and is priced at \$4.599: fuel \$3,368.77, payment \$310.00, CHG.
   - The work **agrees**
7. Customer 25057: the ticket stamped 31 May 2026 13:52 counts, giving 664.0 gal, fuel \$2,057.74, payment \$200.00, change 27.3%, CHG. Customer 24596: total -\$302.85, payment \$0, CRD. Customer 24632: \$50.00 minimum payment, CHG.
   - The work **agrees**
8. The script drops the old three-argument function (the returned columns change, so CREATE OR REPLACE alone fails or leaves an overload), creates one five-argument version with defaults for the last two, sets owner, SECURITY DEFINER and search\_path, revokes PUBLIC, grants to fuelops\_app and fuelops\_batch, keeps columns 1 to 10 in order with the four new ones after, raises SV001 to SV004, reads season values from tables, and can be run twice. Preview mode writes nothing.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
