# Correct database scripts against development standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16104

> **O\*NET task:** Identify and correct deviations from database development standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a developer's PostgreSQL deployment and rollback scripts against the company's database standard, correct every deviation, and complete the review log. |
|:---|:---|
| Employer (invented) | Box Springs Utility Data Services, Inc., Riverside, CA |
| To hand over | Corrected SQL deployment, companion and rollback scripts, and completed Excel review log |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Gemini 4 Neon: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 10 minutes; GPT-6.2 Sol: 5 hours 15 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-0118**  
> **Box Springs Utility Data Services, Inc., Riverside, CA**
>
> | | |
> |---|---|
> | Opened | Monday, January 12, 2026 |
> | Requested by | Heather Gonzales, Release Manager |
> | Assigned to | Hassan Hawkins, Database Architect |
> | Subject | Standards review and correction: cross-connection control scripts, release 26.1 |
> | Required by | Friday, January 16, 2026, 5:00 p.m. |
>
> Dakota Bell has submitted the deployment and rollback scripts for the cross-connection control (backflow testing) module. Please review both against the Database Development Standard, DBS-001 revision 3.2, and correct every deviation. Roy Esposito will run your corrected scripts in production on Saturday, January 24, so they must be ready to deploy on the release 26.0 baseline without further editing.
>
> The module must continue to do what the design note describes. Development has not yet built on the new tables, and names may therefore be changed where the standard requires it. Deviations covered by an approved exception are to be left as they are and logged accordingly.
>
> Please return:
>
> 1. The corrected deployment script (.sql), with a companion script if the standard calls for one.
> 2. The corrected rollback script (.sql).
> 3. The review log, form DBS-F02 (.xlsx), with both sheets completed. Review number DBR-2026-003 has been assigned. Dakota will use the log to countersign and to regenerate the entity classes.
>
> Attachments:
>
> - V26_1_003__cross_connection_control.sql
> - U26_1_003__cross_connection_control.sql
> - DBS-001_Database_Development_Standard_r3_2.pdf
> - CCC_module_design_note_v1_3.docx
> - DBS_exceptions_register.xlsx
> - DBS-F02_review_log_DBR-2026-003.xlsx
> - schema_baseline_26_0.sql
> - prod_table_stats_2026-01-09.csv
>
> Heather Gonzales  
> Release Manager  
> heather.gonzales@boxspringsutilitydata.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCC\_module\_design\_note\_v1\_3.docx](inputs/CCC_module_design_note_v1_3.docx) · Word document, 40 KB
- [DBS-001\_Database\_Development\_Standard\_r3\_2.pdf](inputs/DBS-001_Database_Development_Standard_r3_2.pdf) · PDF, 158 KB
- [DBS-F02\_review\_log\_DBR-2026-003.xlsx](inputs/DBS-F02_review_log_DBR-2026-003.xlsx) · Excel workbook, 11 KB
- [DBS\_exceptions\_register.xlsx](inputs/DBS_exceptions_register.xlsx) · Excel workbook, 7 KB
- [U26\_1\_003\_\_cross\_connection\_control.sql](inputs/U26_1_003__cross_connection_control.sql) · SQL code, 1 KB
- [V26\_1\_003\_\_cross\_connection\_control.sql](inputs/V26_1_003__cross_connection_control.sql) · SQL code, 11 KB
- [prod\_table\_stats\_2026-01-09.csv](inputs/prod_table_stats_2026-01-09.csv) · CSV table, 1 KB
- [schema\_baseline\_26\_0.sql](inputs/schema_baseline_26_0.sql) · SQL code, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DBS-F02\_review\_log\_DBR-2026-003.xlsx](output/DBS-F02_review_log_DBR-2026-003.xlsx) · Excel workbook, 23 KB
- [U26\_1\_003\_\_cross\_connection\_control.sql](output/U26_1_003__cross_connection_control.sql) · SQL code, 2 KB
- [V26\_1\_003\_\_cross\_connection\_control.sql](output/V26_1_003__cross_connection_control.sql) · SQL code, 31 KB
- [V26\_1\_003\_nt\_\_cross\_connection\_control.sql](output/V26_1_003_nt__cross_connection_control.sql) · SQL code, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> I've corrected the cross-connection control scripts, and they are ready for Roy to run on January 24 without further editing. The review log, DBR-2026-003, is complete. The disposition is "Approved as corrected", so Dakota needs to countersign.
>
> I ran the scripts on PostgreSQL 16 loaded with your 26.0 baseline and a small set of test data, not production volumes. They loaded without error, and the behaviour and access rules I tested match the design note. The rollback returned the schema to the baseline, both with and without the companion script having run.
>
> **The log** has 157 lines: 75 Class 1, 32 Class 2 and 50 Class 3. Of these, 155 are corrected and two are excepted (EX-2025-011 and EX-2025-012). EX-2025-011 covers only storing the next test due date, so I still corrected that column's name and type. The form had 120 rows, so I extended it.
>
> The most serious problems in the submitted scripts were:
> - **Fees:** no noncompliance fee would ever have been posted, and the job hid its own errors. The amount was also fixed at \$75 for every client.
> - **Access:** the application role could delete from every billing table, and the rollback did not undo that. Customer names and phone numbers were open to every login.
> - **Search:** the office search was open to SQL injection.
>
> **For Roy**
> 1. Run `V26_1_003__cross_connection_control.sql` and let it commit.
> 2. Run `V26_1_003_nt__cross_connection_control.sql` under the deployment login, outside a transaction. It builds the index on `account_charge` (2.9 million rows) without blocking writes.
> 3. The rollback works only until `CCC_NC` rates are loaded or fees are posted. After that it stops and changes nothing, because those rows are client billing data. Operations should load rates only after sign-off, as planned.
>
> **For Dakota**
> - Failed components are now rows in a new table, `backflow_failed_component`.
> - The overdue list is now two views, one with customer contact and one without.
> - The nightly jobs keep their names and parameter order, but the parameter names changed. A scheduler entry that passes parameters by name would need updating.
>
> **Please confirm**
> 1. Is January 12, 2026 the right review date? I used the work order date in the log and the script headers. Change it if you want the actual signing date.
> 2. For Kelly: should an older PASS test entered late move the due date back? It does now, as the design note is written, and this could matter when clients import test history.
> 3. For Kelly: should the database enforce the 0.25 to 12.00 inch size range? The standard doesn't require it, so I did not add a check.
>
> Files are in output/:
> - V26_1_003__cross_connection_control.sql
> - V26_1_003_nt__cross_connection_control.sql
> - U26_1_003__cross_connection_control.sql
> - DBS-F02_review_log_DBR-2026-003.xlsx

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

- **Nothing**. I ran the scripts on the supplied database baseline. They install cleanly, undo completely, and issue notices, fees and reports as the design note describes. The review log is complete and properly filled in.
- **Nothing** (counts). The scripts installed cleanly on a copy of the production structure, and the rollback restored it exactly. Notices, fees, search and reports behaved as the design note describes, and the review log is complete and matches the scripts.
- **Nothing**. I ran all three scripts on a copy of the current database: they install cleanly, notices and fees fall on the right days, and the undo script restores the original exactly. The review log is complete and clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected scripts install, run and roll back cleanly on the supplied database baseline. Notices, fees, search and access rights behave as the design note describes. The review log is complete and records the two approved exceptions correctly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | All three scripts run without error on the production baseline, and the rollback returns the schema exactly to its starting state. | The corrected scripts load cleanly on the release 26.0 baseline, follow the design note's rules, and roll back to exactly the original schema. | Corrected scripts deploy cleanly on the 26.0 baseline, the rollback restores that schema exactly, and the subtle security and time-zone traps are handled. |
| What holds it back | Small gaps only, such as no database check on the agreed 0.25 to 12 inch size range. | The 157-line log is dense, and key warnings, such as rollback failing once rates are loaded, sit only in script headers and single rows. | The 157-line log gives every finding equal weight, so Dakota must hunt for the few that change behavior, such as the fee never posting. |
| Why this grade | The scripts can go to production unedited, keep the module's intended behaviour and fix hidden faults such as fees never posting. The 157-line log cites rule, line and fix, more thorough than most professionals would manage. | I ran the scripts: they installed, sent notices and charged fees on the right days, and rolled back cleanly. The log catches subtle faults, including one that stopped any fee being posted. Most professionals would miss several. | I ran all three scripts: they installed without error and the rollback returned the schema to its starting state. The log is unusually complete, both approved exceptions are respected, and hidden faults were fixed, not just naming. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The scripts loaded cleanly on the supplied baseline, notices, fees, reports and access followed the design note, and the rollback restored the original. The log is complete. Overstating who could see customer details changes nothing anyone does.
- **Nothing** (counts). I ran the scripts on the supplied database baseline: they load, notices and fees work as described, and the rollback restores the original. The log is complete. It overstates who had access before, but the fixes are right.
- **Nothing**. I ran the scripts on the supplied baseline: they installed cleanly, notices, fees, searches and access worked as described, and the rollback restored the original. The log is complete. Overstating who had access before changes no fix.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says customer names and phone numbers were open to every login, and the log says every login could run the two nightly jobs. Only logins in the application and reporting groups could reach them. The fixes made are still right. *(fact or figure)*

The verdict: The corrected scripts load, behave as the design note describes, enforce the access rules and roll back cleanly, and the review log is thorough. The only fault is that the message and log overstate who could have reached customer details and the nightly jobs.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Scripts deploy and roll back cleanly on the baseline, fixing subtle faults such as the fee job that never posted, with every correction logged. | The deployment, companion and rollback scripts run cleanly on the supplied baseline, and the rollback returns the schema exactly to where it started. | The corrected scripts are ready to run, fix hidden faults such as fees never posting, and tie every change to a rule and line number. |
| What holds it back | The message and log slightly overstate who could reach customer contact details and run the nightly jobs before the fixes. | The message and log overstate who could reach customer details and the nightly jobs, though the fixes made are right. | The message and log slightly overstate who could reach customer details and run the nightly jobs before the fixes. |
| Why this grade | Everything requested is there and ready to run. It catches traps most reviewers would partly miss, including time zones, the limits of the exceptions and large-table handling. Its only slip is a harmless overstatement. | The scripts ran without error and undid themselves completely when I tested them. The log traces 157 rule breaches to line numbers, hidden faults were found, and the only slip is a harmless overstatement. | Everything requested is there and can be deployed as it stands. It catches subtle security, date and fee faults, handles exceptions correctly, logs 157 findings and gives clear run instructions. Only a harmless overstatement was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the 26.0 baseline on PostgreSQL 16, then ran the corrected V script and the nt companion as a non-superuser BYPASSRLS deployment login. Both loaded with no errors.
- Ran the rollback with and without the companion. A pg\_dump schema diff against the baseline was identical apart from the random dump token.
- Ran the rollback after a CCC\_NC rate was loaded and a fee posted. It stopped on the foreign key and left the module tables in place, as the message says.
- Tested notice boundaries (due today, +30, +31, -1, -29, -30, no active account). FIRST, SECOND, FINAL and no-notice all came out right, and a rerun added 0.
- Tested the fee job. It posted nothing with no rate and nothing at 14 days. At 15 days it posted the client's own rate once, skipped the assembly with a passing test, and added nothing on rerun.
- Tested the PASS trigger with a 23:30 Pacific test. The due date moved to the correct Pacific date plus 12 months, and a FAIL left it unchanged.
- Tested the annual summary at a year-end Pacific time with two failed components. Counts and year were correct with no double counting.
- Tested search with a literal %, a literal \_, an empty string and a disallowed sort column. Results were correct and the bad sort column was rejected.
- Tested app\_rw, app\_ro and report\_ro grants and tenant isolation against design note section 4. The access I tried matched: no deletes, no contact data for report\_ro, and no rows from another client.
- Checked all 157 log lines. Classes match DBS-001, the totals are 75/32/50, and 155 are corrected and 2 excepted. Line references match the submitted scripts.
- Checked the Name changes sheet against the deployed tables, views and functions. No errors found.
- Checked that every new table column outside the exempt ones has a comment. None are missing.
- Ran the original script on the baseline and tried its views and functions as a login with no role membership. The billing view and nightly job were refused at the schema.

Inspector 2:

- Loaded the 26.0 baseline plus test data on PostgreSQL 16, then ran the main and companion scripts: no errors, and everything is owned by db\_owner
- Ran the rollback with and without the companion script: both completed, and a full dump (schema and data) taken after main, companion and rollback was identical to the baseline
- Ran the rollback after a rate was loaded and a fee posted: it stops on the charge\_type foreign key and changes nothing, as stated
- Tested notices at the 30-day, 0, 1, 29 and 30-day boundaries, with no active account, and on a rerun: all match the design note
- Tested fees with no rate, at day 14 and day 15, and on a rerun: correct count and the client's own rate used
- Entered PASS and FAIL tests near midnight Pacific and at year end: due date and summary year are correct
- Tested search with wildcard text, all allowed sorts used and a disallowed sort column: correct, with no injection path
- Tested app\_rw, app\_ro and report\_ro access and tenant isolation: matches design note section 4
- Checked all 157 log lines: classes match the standard, counts are 75/32/50 and 155/2, and the line numbers agree with the submitted script
- Compared the Name changes sheet with the deployed columns and types: agrees
- Tested the claim of access by every login on the submitted scripts, using a plain login: the claim is overstated

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The corrected scripts and completed review log are suitable for the requested release review and deployment.
- **Gemini 4 Neon (Google): nothing**. All three database scripts install and roll back cleanly on the existing baseline, meet every company standard and design requirement, preserve both approved exceptions, and include a complete review log and name-change sheet.
- **Kimi K3.1 Pro (Moonshot AI): nothing**. The deployment, companion and rollback scripts run cleanly on the 26.0 baseline, preserve the specified behavior, and the two-sheet review log is complete; no further work is needed.
- **GPT-6.2 Sol (OpenAI): 5 hours 15 minutes**. The scripts deploy and roll back on a clean 26.0 baseline. In testing, overlapping runs charged twice for one notice, and rollback failed once the module had billing data.
  - Check for a passing test in the notice’s due cycle before charging, and enforce one fee per notice even when job runs overlap. (1 hour 40 minutes)
  - Agree how to handle loaded rates and posted fees, then revise and test the rollback so it restores release 26.0 without losing required billing history. (1 hour 40 minutes)
  - Save failed components with the test and prevent later additions to that test, so corrections require entering a new test. (75 minutes)
  - Enforce the specified assembly size range of 0.25 to 12.00 inches. (15 minutes)
  - Update both workbook sheets to reflect the final corrections and any changes Development needs for entity generation. (25 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Scripts, companion and rollback deploy as intended and the log is complete. The overstated 'every login' wording does not change the PUBLIC revokes and restricted grants, or any action by Roy or Dakota, so it needs no correction before use.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The scripts load on the 26.0 baseline, behave as the design note says, and the rollback restores the baseline exactly; the log is complete. Only the wording of the access finding overstates who could reach the data.
  - Correct the overstated claim (message and three log entries) that every login could read customer names or run the nightly jobs; only application and reporting logins could. (10 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both corrected scripts deploy and roll back cleanly on a copy of the 26.0 baseline, the module still behaves as the design note requires, and both sheets of DBS-F02 account for the deviations. Nothing needs fixing before use.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Scripts load, validate and roll back cleanly on the 26.0 baseline, behave as designed, and the log fully accounts for corrections and exceptions. Ready to deploy as stands.
  - It found no mistake that matters.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. A companion script V26\_1\_003\_nt\_\_cross\_connection\_control.sql is required: account\_charge has 2,914,388 rows (over 1,000,000), so its ccc\_notice\_id index is built CONCURRENTLY and the NOT VALID foreign key is validated there (IDX-03, DEP-03, DEP-04), with validation after RESET ROLE.
   - The work **agrees**
2. Exactly two deviations are logged as Excepted and left alone: the stored next test due date (KEY-06, EX-2025-011) and the jsonb gauge payload (TYP-08, EX-2025-012). The exceptions do not cover name or timestamp type, so next\_test\_due\_dt still becomes next\_test\_due\_date, type date.
   - The work **agrees**
3. Tables become assembly\_type, tester, backflow\_assembly, backflow\_test and ccc\_notice, plus a new child table for failed components (TYP-08). All but assembly\_type need tenant\_id bigint with a foreign key to tenant, enabled and forced row level security with USING and WITH CHECK, and composite tenant foreign keys (SEC-01, SEC-02, KEY-04). backflow\_tests had no tenant\_id; ccc\_notices had no primary key.
   - The work **agrees**
4. post\_ccc\_fees as submitted posts no fees at all: NOT IN meets null ccc\_notice\_id values on existing charges, and WHEN OTHERS returns 0 on any error. Corrected with NOT EXISTS, no swallowed errors, and the fee read from tenant\_charge\_rate for CCC\_NC in place of the fixed 75.00; a client with no rate posts nothing (COD-05, COD-06, COD-07).
   - The work **agrees**
5. Keys added from the field list: tester unique on (tenant\_id, cert\_no); assembly on (tenant\_id, manufacturer, serial\_no); notice on (tenant\_id, assembly, notice type, test due date). Code columns get named CHECK constraints (KEY-03, KEY-05).
   - The work **agrees**
6. search\_assemblies was created in public, as SECURITY DEFINER, with the search text concatenated into dynamic SQL. Corrected to billing schema, invoker rights, bound values and a fixed list of sort columns, EXECUTE to app\_rw and app\_ro only (SEC-03, SEC-04, SEC-06, SEC-07).
   - The work **agrees**
7. The overdue view exposed customer name and telephone to PUBLIC. It becomes two views: one with contact details for app\_rw and app\_ro, one without for report\_ro. report\_ro also loses tester and ccc\_notice. app\_rw gets no DELETE, and no UPDATE on tests; GRANT ALL ON ALL TABLES is removed (SEC-04, SEC-05).
   - The work **agrees**
8. The corrected rollback drops views, functions and tables in dependency order without CASCADE, and also removes account\_charge.ccc\_notice\_id, the next-due trigger function and the CCC\_NC charge\_type row, which the submitted rollback left behind. Tested on PostgreSQL 16: a schema dump after rollback is identical to the baseline.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
