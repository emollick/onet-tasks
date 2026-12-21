# Test the customer history release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16116

> **O\*NET task:** Test software systems or applications for software enhancements or new products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a new build of a propane company's warehouse load program against its change request, log the defects, and tell the change board whether to release it. |
|:---|:---|
| Employer (invented) | Chisholm Plains Propane, LLC, Enid, OK |
| To hand over | Completed release test workbook (Excel) and the repeatable test script |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Morrison, IT Manager <mmorrison@chisholmplains.com>  
> **To:** Samir Khoury, Data Warehouse Analyst <skhoury@chisholmplains.com>  
> **Cc:** Brian Silva <bsilva@chisholmplains.com>  
> **Date:** Monday, June 15, 2026, 8:12 AM  
> **Subject:** Test dwload 2.6.0-rc1 before Thursday's change board
>
> Samir,
>
> Brian has the customer history build ready (CR-0417). I need it tested before it goes to the change board Thursday at 9:00. Please have it to me by noon Wednesday.
>
> Test the release candidate against every requirement in the CR, then check it against 2.5.3 so we know the existing reports still hold. The QA database has last week's five nights of extracts sitting in landing, ready to load. Last week won't cover every case, so add your own rows where you need them. Brian's release notes tell you how to run both versions.
>
> Send me two things:
>
> 1. The QA-07 test record, filled in (.xlsx). That means the summary with your recommendation, the test cases with actual results, the defect log and the coverage tab. The rules are in the workbook, along with an example from the 2.5.3 test.
> 2. The script you used to set up and run the tests (.py or .sql). If there's an rc2 I want the same tests run on it without starting over.
>
> Jerry Chavez chairs the board and will go by your summary tab, so make the recommendation plain. Brian will work straight from the defect log, so give him steps he can repeat and real account and ticket numbers. Don't patch the build yourself.
>
> Dana's pre-buy sign-up opens July 1 and she wants this live before then. If it isn't ready, say so.
>
> Margaret
>
> Attached:
> - CR-0417_customer_history.docx
> - release_notes_2.6.0-rc1.txt
> - dwload_2_6_0_rc1.py
> - dwload_2_5_3.py
> - dw_qa.db
> - QA-07_release_test_record.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-0417\_customer\_history.docx](inputs/CR-0417_customer_history.docx) · Word document, 39 KB
- [QA-07\_release\_test\_record.xlsx](inputs/QA-07_release_test_record.xlsx) · Excel workbook, 14 KB
- [dw\_qa.db](inputs/dw_qa.db) · SQLite database, 1.8 MB
- [dwload\_2\_5\_3.py](inputs/dwload_2_5_3.py) · Python code, 7 KB
- [dwload\_2\_6\_0\_rc1.py](inputs/dwload_2_6_0_rc1.py) · Python code, 10 KB
- [release\_notes\_2.6.0-rc1.txt](inputs/release_notes_2.6.0-rc1.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QA-07\_release\_test\_record\_2.6.0-rc1.xlsx](output/QA-07_release_test_record_2.6.0-rc1.xlsx) · Excel workbook, 28 KB
- [test\_cr0417.py](output/test_cr0417.py) · Python code, 60 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> 2.6.0-rc1 isn't ready. My recommendation to the board is **Return to development**. I ran 57 test cases: 36 passed and 21 failed, and the failures come down to six defects. Three are severity 2, and the QA-07 rules send a build back for even one. Every load finished without an error, so none of this shows on screen.
>
> **Severity 2**
> - **D-01:** The load misses a change to or from a blank plan or route. Last week 13 accounts ended up with the wrong plan or route; 2.5.3 gets all 13 right. One of them (43806) had just moved to pre-buy.
> - **D-02:** A delivery made on the last day of the old plan or route, but keyed after the change, goes to the unknown account. That hit 5 tickets last week, worth \$2,597.32. Later loads don't correct it.
> - **D-05:** The route accounts report counts a customer again after each plan or route change. It shows 1,252 active accounts where there are 1,201.
>
> **Severity 3**
> - **D-03:** Old names, phones and credit holds stay on the closed records.
> - **D-04:** The "customers updated" count in the load log is wrong.
> - **D-06:** An account's opening date can be overwritten. Last week's data didn't trigger this; I found it with a test row of my own.
>
> The upgrade, ordinary plan and route changes, reruns, refused dates and monthly sales totals all work.
>
> **For Dana:** 1 July is still possible, but only if rc2 passes and the board can meet again before then. If go-live slips past 1 July, plan changes made before it will have no history, because the CR rules out rebuilding it.
>
> **Not tested**
> - PostgreSQL, which Jerry checks on install night.
> - The other plants and full production volume, which aren't in the QA copy.
> - Going back to 2.5.3 after the upgrade. The release notes give no steps for it, so Brian should supply them before install night.
>
> **Retest:** The script takes the build as a setting, so rc2 gets the same 57 cases with one command. To check the script, I ran it on a throwaway copy with the six faults corrected, and all 57 passed. Brian's build is unchanged, and that copy isn't included here.
>
> **Please check the date:** I dated the record 15 June, the day of your request, because the test machine's clock is wrong. Correct it if you want a different date on file.
>
> Samir
>
> Files are in /work/output:
> - QA-07_release_test_record_2.6.0-rc1.xlsx
> - test_cr0417.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation to send the build back is right and plain. I re-ran the script and every recorded result matched. The developer can repeat each fault, and the two small wording slips change neither the fixes nor the decision.
- **Nothing** (counts). I reran the script: all 57 results match the record, and it also runs on a revised build. The recommendation is plain and correct. The two small wording slips change neither the fixes nor the board's decision.
- **Nothing**. Rerunning the script gave exactly the recorded results, and a trial corrected build passed all 57 cases. The send-back recommendation is right and plain. The two wording slips change neither the fixes nor the decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Defect D-02 says a customer version in effect for only one day can never receive a delivery ticket. It can, if the ticket is keyed that same day: real ticket 427840 did. Only tickets keyed after the version closes are lost. *(fact or figure)*
2. Test case TC-29 leaves a customer row for 25 June out of its set-up. Anyone repeating it by hand from the record has the last load refused. The script does add the row, so the recorded pass stands. *(missing)*

The verdict: A thorough, dependable release test: it rightly sends the build back, its figures hold up when rerun, and the script repeats all 57 cases. Its only faults are one overstated sentence in a defect entry and one test set-up missing a row.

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
| What it does best | It finds six separate faults, each with real account or ticket numbers and repeatable commands, backed by a script that reruns all 57 tests on any build. | It finds six separate faults, proves each with real account and ticket numbers, and gives a script that reruns all 57 tests on any build. | It finds six real faults, each traced to its cause with real accounts and tickets, and the script reproduces all 57 recorded results exactly. |
| What holds it back | The test tabs are dense, and one test's written set-up omits a row needed to repeat it by hand. | The test tab is dense, and one defect note and one test set-up contain small misstatements that would briefly puzzle someone repeating them by hand. | The test case and defect tabs are dense, and one set-up note omits a row needed to repeat that case by hand. |
| Why this grade | The "send it back" recommendation is plain and correct under the form's rules. I reran the script: results matched the record, and it worked on a partly fixed build. Most testers would miss a fault or two. | The script reran cleanly and reproduced the recorded results. It tests every requirement, catches faults that ordinary testers often miss, applies the form's rules correctly and tells the board plainly to send the build back. | The recommendation to send the build back is plain and correct under the form's rules. I reran the script: every recorded result matched, and it worked on a partly fixed build. Most testers would miss a fault or two. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the script and it reproduced all 57 recorded results exactly. The defect steps I tried work, and the send-back recommendation follows the rules. The set-up gap affects one passing test, which the script runs correctly.
- **Nothing** (counts). I reran the script and got the recorded results exactly, and every defect's steps reproduce the fault. The recommendation follows the form's rules. The missing set-up row affects one passing test, and the script includes it.
- **Nothing**. Re-running the script gave the same result: 57 tests, 21 failures. The "send it back" advice is plain and follows the rules. One passing test's written set-up omits a row, but the script includes it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The written set-up for test TC-29 leaves out the customer row needed for 25 June. Anyone repeating it by hand is refused at that date and never loads the ticket. The script includes the row, so the recorded pass is genuine. *(missing)*

The verdict: A thorough, reliable test record: the advice to return the build is right, the figures and defect steps reproduce, and the script reruns cleanly on a corrected build. The only fault found is one test's written set-up, which omits a row.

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
| What it does best | It finds six separate faults, proves each with real accounts and repeatable steps, and its script reruns every test on a new build. | It finds six separate faults, each with commands Brian can repeat, real account and ticket numbers, and a measured extent. | It finds six separate faults, each with repeatable steps, real account and ticket numbers, and a script that reran here with identical results. |
| What holds it back | The written set-up for one test omits a needed customer row, so someone repeating it by hand would be stopped. | The written set-up for one test (TC-29) leaves out a customer row, so repeating it by hand would stall. | The written set-up for one late-ticket test omits a needed customer row, so repeating it by hand would be refused. |
| Why this grade | I reran the script and every recorded result matched. The advice to send the build back is plain and follows the company's own rules. The developer can repeat each fault. Most professionals would test less thoroughly. | Every requirement was tested, and rerunning the script gave the same 36 passes and 21 failures. The "Return to development" advice is plain and follows the form's rules. Most testers would miss a fault or give thinner evidence. | Every requirement is tested, the "not ready" verdict is plain and follows the company's rules, and the developer can repeat each fault. The script reran cleanly with matching results. Few working testers would be this thorough. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read both loaders against CR-0417 before opening the work. I found the same six faults that are logged: null comparison, eff\_to boundary, overwrite fields written to the current row only, cust\_updated count, v\_route\_accounts not rebuilt, and open\_dt taken from the extract. I found no further fault.
- Ran test\_cr0417.py on rc1 with Python 3.13 and 3.9: 57 cases, 36 passed, 21 failed, as reported.
- Compared every cell of the results.csv it produced with the Test Cases tab (Run date column left out): no differences.
- Made my own corrected copy of the build with all six faults fixed and ran the script on it: 57 of 57 passed, which supports the claim in the message.
- Ran the steps to repeat for D-01 to D-06 from clean copies, with the 2.5.3 comparison for D-05: every key, count, date and amount matched the defect log.
- Checked the late tickets: 11 were keyed after the customer's version closed, and 5 of those were delivered on its last day (1,387.3 gal, \$2,597.32, margin \$1,317.25). This matches.
- Checked the Summary counts, severities, recommendation and Coverage tab against the QA-07 rules: they are consistent, and Return to development is correct. The Rules and example tabs are unchanged.
- Followed TC-29 by hand using only the rows its set-up lists: the 25 June load is refused.

Inspector 2:

- Read the loader against CR-0417 before judging the work and found six faults: &lt;> comparison on blanks, &lt; eff\_to on tickets, current-only overwrite, cust\_updated unfiltered, v\_route\_accounts not rebuilt, open\_dt taken from the extract. The defect log has the same six and no others.
- Ran test\_cr0417.py on rc1 from clean copies: 57 run, 36 passed, 21 failed. Every cell in columns A to K of the Test Cases tab matches the generated results.csv exactly.
- Built my own corrected rc2 and ran the same script on it: 57 of 57 pass, so the message's claim about the retest holds. --only also works.
- Followed the steps to repeat for D-01 to D-06 on clean copies: every key, count, date and amount in Expected and Actual came out as written.
- Checked the extents separately: 5 misplaced tickets, 1,387.3 gal, \$2,597.32 revenue, \$1,317.25 margin; 11 tickets keyed after a version closed; 8 stale values on 7 closed versions; 13 blank changes of 64; 8 customers with no plan and 77 with no route. All correct.
- Checked 2.5.3 against rc1 on v\_route\_accounts: 1,201 against 1,252 accounts, 661,290 against 687,930 gal. Correct.
- Checked severities and recommendation against the QA-07 Rules tab: three severity 2 defects, so Return to development is right. Summary counts match the tabs.
- Checked the Coverage tab: R1 to R13 plus the field table are covered, and case and defect IDs match the other tabs.
- Compared the workbook with the blank form: the original headings, rules, examples and drop-downs are intact. The three page images I opened (Summary and Defects) show no cut-off text.
- Checked the message against the workbook and the CR: figures, untested items and the note about the assumed 15 June date are consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: Return to development. Three severity 2 defects are open, and the QA-07 rules require return when any severity 1 or 2 is open. One defect per cause gives five defects in total.
   - The work **differs, and the work is right**: Same recommendation and three severity 2 defects; its sixth defect, opening date overwritten, is real and reproducible.
2. Defect, R4 (severity 2): plan or route changes to or from blank are never detected, because STAGE\_CHANGED compares with plain &lt;> and NULL gives no match. In the week 13 customers stay wrong on the current row: 8 routes (24845, 26361, 26521, 28671, 30380, 32033, 38149, 42668) and 5 plans (43727, 43733, 43770, 43806, 43830). v\_customer\_lookup therefore differs from 2.5.3 on 13 rows. The build opens 51 new versions (9, 5, 20, 7, 10 by night) where 64 are due (11, 8, 22, 10, 13).
   - The work **agrees**
3. Defect, R7 (severity 2): a ticket delivered on the last day of a closed version goes to customer\_key -1, because the join uses delivery\_dt &lt; eff\_to. Five tickets in the week, \$2,597.32 revenue: 427838 (acct 32438), 427880 (32067), 427881 (25232), 427922 (42298), 427965 (31555). 2.6.0-rc1 puts 7 of the week's tickets under -1, against 2 under 2.5.3 (427798 and 427888, account numbers truly not on file, correct under R8).
   - The work **agrees**
4. Defect, R13 (severity 2): v\_route\_accounts was not limited to current rows and counts closed versions too. After the five nights it totals 1,252 active accounts against 1,201 under 2.5.3, over by the 51 closed versions. Example: E04 shows 123 against 111.
   - The work **agrees**
5. Defect, R5 (severity 3): changes to overwrite fields reach only the current version. Seven closed versions hold old values at week end: 24744, 30861, 33927, 40321 (phone), 25988 (name and credit hold), 32972 (name), 33361 (credit hold).
   - The work **agrees**
6. Defect, R12 (severity 3): cust\_updated counts every customer in the extract, not those with a change: 1241, 1242, 1247, 1247, 1251 for the five nights, where 9, 13, 11, 12, 14 are right. updated\_dt is restamped on every current row for the same reason.
   - The work **differs, and the work is right**: Counting customers, as R12 says, gives 9, 12, 9, 11, 12; my own count from landing rows confirms it.
7. These pass: R1 (1,239 rows converted, keys kept, second upgrade refused with exit code 2), R2, R3 for changes between two filled values, including 28297 with three versions PB / CAP / FIX, R6, R8, R9, R10, R11 (rerun changes nothing, earlier date and missing extract refused with exit code 2).
   - The work **agrees**
8. Regression against 2.5.3: both versions end at 8,147 fact rows and v\_sales\_month\_plan matches for every month on tickets, gallons, revenue and margin (June 2026: 228 tickets, 61,579.3 gal, \$110,578.76 revenue, \$53,884.29 margin). v\_credit\_hold matches at 49 rows. The split by plan differs, partly as intended and partly from the R4 and R7 defects: June '(none)' is 11 tickets in rc1 and would be 6 in a correct build.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
