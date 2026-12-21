# Test the rental database upgrade before go-live

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 21651

> **O\*NET task:** Test changes to database applications or systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a small music shop's rental database upgrade, recommend whether to go live, compare a month's billing old against new, and supply rerunnable tests. |
|:---|:---|
| Employer (invented) | Hangman Creek Band & Strings, Spokane, WA |
| To hand over | Word test report, Excel workbook with tests, findings and March comparison, and a Python test script |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **80 minutes**, so 94.4% of a person's time is saved (three judges: 75 minutes, 80 minutes, 80 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Hangman Creek Band & Strings, team chat**  
> **#rental-app** | Wednesday, February 18, 2026
>
> **Delia Bradley** 9:04 AM  
> Morning Ethan! Hope the knee is mending. Sven has 4.1 of the rental app ready and we'd like to switch over Saturday the 28th after closing. Before we do, would you put the database side of it through its paces the way only you do? 💛
>
> **Delia Bradley** 9:06 AM  
> The flyers for Second Horn (second instrument on the same contract, 20% off) have gone out to all the schools and it opens Monday, March 2, so I'm hoping for a yes. But I want your honest yes or no, and if it's a no, what we do instead that week.
>
> **Sven Gonzalez** 9:11 AM  
> Everything's on the share: upgrade script, old and new app code, release notes, my test notes, how the server runs, and last night's copy of the database. Please don't fix anything for me, just tell me exactly what you see and how to make it happen again, and I'll do the fixing. I'd also love a set of tests I can run with one command each time I put out a build, and trust when they come back green.
>
> **Joyce Lawson** 9:15 AM  
> Could I have March side by side, please? Every contract, what the old version would charge and on what day, and the same for the new one if we switch on the 28th as planned, with a reason next to any that differ. Monthly charges only is fine, late fees depend on who pays. My January close and the rental agreement are in there too.
>
> **Delia Bradley** 9:19 AM  
> So, by end of day Friday:
> 1. A test report I can read (Word). Your answer up top in plain English, details for Sven behind it. Four or five pages is plenty.
> 2. An Excel workbook with the tests you ran, what you found, and Joyce's March comparison.
> 3. Sven's tests (Python, plain is fine, no extra installs), with a line or two on how to run them.
>
> I'll take it from there with Lisa and the schools. Thank you, truly. Coffee's on me Friday ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [041\_upgrade.sql](inputs/041_upgrade.sql) · SQL code, 8 KB
- [January\_2026\_close.xlsx](inputs/January_2026_close.xlsx) · Excel workbook, 10 KB
- [Release\_4.1\_notes.docx](inputs/Release_4.1_notes.docx) · Word document, 38 KB
- [Rental\_Agreement\_RA-7.pdf](inputs/Rental_Agreement_RA-7.pdf) · PDF, 5 KB
- [dbconn.py](inputs/dbconn.py) · Python code, 2 KB
- [rental\_app\_v40.py](inputs/rental_app_v40.py) · Python code, 6 KB
- [rental\_app\_v41.py](inputs/rental_app_v41.py) · Python code, 7 KB
- [rentals\_copy\_2026-02-17.db](inputs/rentals_copy_2026-02-17.db) · SQLite database, 4.0 MB
- [server\_notes.txt](inputs/server_notes.txt) · text, 2 KB
- [sven\_test\_notes.txt](inputs/sven_test_notes.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Rental\_4.1\_test\_report.docx](output/Rental_4.1_test_report.docx) · Word document, 43 KB
- [Rental\_4.1\_test\_workbook.xlsx](output/Rental_4.1_test_workbook.xlsx) · Excel workbook, 170 KB
- [test\_rental\_app.py](output/test_rental_app.py) · Python code, 50 KB

Rental\_4.1\_test\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rental_4.1_test_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rental_4.1_test_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia, my answer is **no: please don't switch to 4.1 on the 28th.** Second Horn can still open Monday, March 2, at the flyer price, on the version you have now.
>
> I ran the switch and all of March on the February 17 copy. With 4.1:
> - **Months on hold:** 13 families back from hold would be charged \$1,114.99 for the months they sat out.
> - **Wrong day:** 70 contracts with a billing day on the 29th, 30th or 31st would be charged early, on the 28th.
> - **Never billed:** 7 families with instruments reserved for March would never get a bill.
> - **Late fees:** every late fee would go on twice.
> - **Buyout prices:** 220 would be wrong, because the switch wipes the rent credit notes and misreads some instrument prices.
> - **Cards:** a new family could be charged on a stranger's card.
> - **Going back:** the plan for returning to 4.0 damaged the database when I followed it.
>
> **That week instead:** write each Second Horn family two contracts, the second at 20% less rent, as Lisa did for the 19 sibling families. On the copy, each charge came out to the cent what 4.1 would charge. The report has Lisa's price table and who does what. I could only test behind the counter screen, so Sven and Lisa should try one pair on a test copy by Friday the 27th.
>
> **Joyce:** all 1,066 open contracts are in the workbook, with a reason beside each difference. March comes to \$37,226.52 on the old version and \$38,127.53 on the new. Running your January again on 4.0 matched your close to the cent.
>
> **Sven:** I fixed nothing. There are 14 findings, each with commands to paste. Put the test file in the build folder and run `python3 test_rental_app.py`. This build fails 25 of 46. The tests don't cover the counter screens, the card processor, or your backup and going-back steps.
>
> Questions for Delia:
> 1. Are you happy to run Second Horn as two contracts on 4.0?
> 2. What should happen when a family pays a cent short? Once we do switch, 146 contracts owe one cent more tax a month, as Joyce asked. Anyone who pays the old amount would get a \$7.50 late fee, so either tell families first or have Sven allow it.
>
> I'd pencil in Saturday, March 21 at the earliest for the switch. That date is my guess, and only holds if the tests are green by the 18th.
>
> Files are in output/:
> - Rental_4.1_test_report.docx
> - Rental_4.1_test_workbook.xlsx
> - test_rental_app.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The \"no\", the March comparison and the Second Horn plan are sound and usable now. But Sven asked for tests he can trust when green, and they miss late fees on existing contracts; one upgrade-stopping fault is buried as a pass.
  - Add checks to Sven's test file for late fees on existing contracts and for credit notes leaking between two instruments, then rerun it and update the test counts. (50 minutes)
  - List as a numbered finding, in report and workbook, that voiding a paid contract before the switch stops the upgrade, with steps to repeat it; change its "Pass". (25 minutes)
- **80 minutes** (counts). The \"no\", the plan for March and Joyce's comparison can be used now. But Sven asked for tests he can trust when green, and they miss two money errors. One known upgrade blocker is also not reported to him.
  - Add tests that existing contracts still get late fees and that one instrument's credit note never counts on the other, then recheck and update the test counts. (45 minutes)
  - Report to Sven, as a numbered finding with steps to repeat, that voiding a paid contract before the switch makes the upgrade refuse to run; change its "Pass". (25 minutes)
  - Correct test T31 so it does not fail a good build when the switch evening falls in the first week of a month. (10 minutes)
- **80 minutes**. The \"no\", the stopgap plan and Joyce's comparison can be used now. But Sven asked for tests he can trust when green, and they miss lost late fees. A problem that would halt switch night is also missing from the report.
  - Add tests that existing contracts still get late fees and that one instrument's credit note stays off the other, then confirm each test catches a deliberately broken build. (45 minutes)
  - Report as a numbered finding that a paid contract voided before the switch stops the upgrade, with steps to repeat it, and correct the "Pass" and the counts. (25 minutes)
  - Fix the added-instrument test (T31), which fails even a correct build when the chosen switch evening falls on the 1st to 7th of a month. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells Sven he can trust a green result, but the tests stay green when existing contracts never get late fees, or when one instrument's credit note also counts on the other. These gaps should be tested or listed as not covered. *(does not work)*
2. Voiding a paid contract in the old version before the switch makes the upgrade refuse to run. The tester saw this but marked it "Pass", gave it no finding number and left it out of the report. Sven needs it as a finding. *(missing)*
3. The report says January on the new version gives 154 late fees, \$712.50 too much. With payments as actually received it is about 336, some \$2,077 too much, because many families would be a cent short. The report does not state its assumption. *(fact or figure)*
4. The test file lets Sven choose another switch evening, but if that falls on the 1st to 7th of a month, one test (T31) fails even on a correct build. He would wrongly be told not to install it. *(does not work)*

Slips that would do no harm:

1. The report says going back on March 8 loses 190 monthly charges, \$6,651.06. That stops at March 7. The March 8 charges run at 5 a.m., so going back that day loses 233 charges, \$8,217.06. *(fact or figure)*
2. The message says two contracts on the old version cost exactly what the new one would charge. Only one clarinet and cello pair was tried. Some others differ by a cent, such as a second clarinet in Spokane with maintenance: \$27.27 against \$27.28. *(fact or figure)*

The verdict: A strong, clear \"no\" with a workable plan for the week. It finds every serious fault, and the March comparison is right to the cent. But the repeatable tests can pass a faulty build, one upgrade blocker is buried, and January's extra late fees are understated.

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
| What it does best | It gives a clear, correct no, backed by 14 reproducible faults, a contract-by-contract March comparison and a workable plan for Second Horn week. | It gives a clear, correct no, backed by 14 reproducible faults, a full March comparison and a workable way to open Second Horn on time. | It finds the serious faults, including ones hidden behind others, and gives a clear no with a workable plan to open Second Horn on time. |
| What holds it back | It tells Sven to trust a green result although some late-fee and credit-note faults slip through, and it buries an upgrade-blocking case as a pass. | It tells Sven a green result can be trusted, though some late-fee and credit-note faults still pass, and one upgrade-blocking case is buried as a pass. | It oversells a green test result: some late-fee and credit faults slip through, and a voided paid contract that blocks the upgrade is marked Pass. |
| Why this grade | It catches deep faults most testers would miss, gives everyone what they asked for, and the tests run with one command. The overclaimed test coverage and one underreported upgrade failure need correcting, but do not change the decision. | The decision is right, the faults are real and repeatable, and everyone gets what they asked for. The test gaps need a follow-up, but most experienced people would have missed more and explained it less clearly. | The answer is right, the March comparison covers every contract, and the one-command tests run and catch real faults. Gaps in the tests and one buried finding matter, but most professionals would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran test\_rental\_app.py on the supplied build: 25 of 46 fail, RED, exit code 1, about 9 seconds, as claimed
- Pasted every block from 'How to repeat' into a fresh folder: set-up and F01-F14 all print what the sheet says (F14 shows the same corruption)
- Rebuilt March on 4.0 and 4.1 for all 1,066 open contracts: every day, amount, tax and reason matches; totals \$37,226.52 and \$38,127.53 are right
- Checked the hold charges (13 contracts, 34 charges, \$1,114.99; 8 with cards, \$616.50), the 70 late-month contracts (48 with cards), and the 146 one-cent contracts (53 without cards): all right
- Recalculated all buyout prices: 220 change, 209 too high by \$42,174.50, 11 too low by \$9,424.40, and 28 hidden F08 cases at \$6,693.75: all right
- Replayed January from December 31: 4.0 matches Joyce's close to the cent with 59 late fees; 4.1 with the same payments gives 336 late fees, not 154
- Made my own repaired build: the suite goes green on the default switch date, so it can pass a correct build
- Put new faults into that repaired build: several serious ones still came back GREEN
- Ran the suite with other --switch dates: T31 fails wrongly for switch evenings on March 1, March 7 and April 4; green on Feb 21, Feb 27, March 14, 21, 31 and April 11
- Checked the Second Horn price table against rate\_plans, plus the weekdays and dates in the plan: right
- Looked at report pages 1-3 and workbook pages 3 and 6 (Tests, Findings): readable

Inspector 2:

- Simulated 4.0 to Feb 28, then March on both versions at 5:00 and 5:30: all 1,066 rows of the March comparison match on day, amount and category. Totals \$37,226.52 and \$38,127.53 are right.
- Upgrade via dbconn.py: contract\_events and credit\_adjustments go to 0. Via the sqlite3 command line: 406 credits are kept. F01 confirmed.
- Buyout prices recalculated: 209 too high (\$42,174.50), 11 too low, 28 hit by F08 (\$6,693.75). All match the work.
- Hold, card and cent counts (13 contracts, \$1,114.99, 8 with cards, 146 one-cent contracts, 53 without a card, 23 split payers): all match.
- Ran every block on the 'How to repeat' sheet: F01 to F14 print what the sheet says, allowing for its abbreviated output.
- Ran test\_rental\_app.py on the supplied build: 25 of 46 fail, RED, about 10 seconds, as claimed.
- Repaired a private copy of the build: the test file goes GREEN, 46 of 46, so green is reachable.
- Put faults into the repaired build one at a time: several turn the tests red, but some serious ones stay green (see mistakes).
- Paid and then voided a contract in 4.0, then upgraded: the upgrade refuses with FOREIGN KEY constraint failed.
- Second-instrument price table checked against rate\_plans at 20% off: correct. Dates and weekdays: correct.
- Viewed report pages 1, 3 and 4 and the workbook summary page: readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. 4.0 = live version, 4.1 = new build. 'Open' contract = ACTIVE or HOLD. 'Roll forward' = run the 4.0 nightly job for each day Feb 18-28 on the copy, then upgrade. Open contracts: 1,039 active, 27 on hold.<br>SCOPE. Ten faults sit in the build (E1-E10) and one problem in the plan (P1).
   - The work **agrees**
2. E1 Erased credits. dbconn.py upgrade on the Feb 17 copy: contracts 1,890, charges 22,554, payments 22,634 all match, but credit\_adjustments 409 to 0 and contract\_events 1,108 to 0. The credits on open contracts come to \$51,870.50 on 242 contracts. Result: 209 open contracts quoted too high by \$42,174.50 in total (Feb 17 copy; \$41,929.25 rolled to Feb 28), apart from the 11 text-price contracts. Either figure is fine. Fix: PRAGMA before BEGIN.
   - The work **agrees**
3. E2 Double-counted rent in v\_buyout. Run the script with foreign keys off: 1,066 quotes compared with 4.0, 39 differ: 28 from this fault, 11 from text prices. Examples, Feb 17 copy: R23-0375 \$377.00 to \$287.50; R24-0226 \$332.00 to \$236.25; R24-0383 \$1,620.00 to \$798.75; R24-0614 \$1,948.00 to \$1,052.00. Total understated \$6,693.75 (Feb 17) or \$6,769.25 (Feb 28).
   - The work **agrees**
4. E3 Billing day drift. next\_bill\_on = date(last\_billed\_on,'+1 month'). After roll-forward the 70 contracts on days 29/30/31 (19/36/15) were billed Feb 28, so get Mar 28, then the 28th for good. 4.0 would bill them Mar 29, 30, 31. Same SQLite rule: Jan 31 + 1 month = Mar 3, Mar 31 + 1 month = May 1 (April skipped). Nine whose agreed day differs from the start day: R23-0240, R24-0283, R24-0294, R24-0404, R24-0662, R25-0096, R25-0422, R25-0532, R25-0291. Their change notes are in contract\_events, which E1 also erases.
   - The work **agrees**
5. E4 Back-charged holds. 13 contracts: R23-0138, R24-0326, R24-0345, R24-0585, R25-0098, R25-0284, R25-0292, R25-0333, R25-0345, R25-0360, R25-0362, R25-0364, R25-0368. 34 extra charges, \$1,114.99. First ones land Mar 1 (13 at 5:00, 13 more at 5:30). The 27 contracts on hold now will be hit the same way when they resume.
   - The work **agrees**
6. E5 Never billed. 7 reserved contracts with no last\_billed\_on at switch-over, so next\_bill\_on is empty. \$215.44 in March. (11 if the copy is not rolled forward; 4 of those start Feb 19-27 and 4.0 bills them first.)
   - The work **agrees**
7. E6 Duplicate late fees. INSERT OR IGNORE relies on ux\_charges\_once (contract\_id, line\_id, period, kind); line\_id is NULL for late fees and NULLs count as different in a unique index. With two runs a day, late fees exactly double; a two-instrument contract with both charges unpaid gets 4. The number in March depends on payment assumptions, so any clear demonstration is fine.
   - The work **agrees**
8. E7 Reused ids. contracts\_new has INTEGER PRIMARY KEY without AUTOINCREMENT. Feb 17 copy: highest id in use 1929, counter 1933. Next id 1934 in 4.0, 1930 in 4.1. Cards left from voided contracts: 20 in all, including 1930 Victor Stanfield, 1931 Beth Upton, 1933 Pete Medina. Keeping AUTOINCREMENT alone is not enough, the counter in sqlite\_sequence must be carried over. If contracts are written after Feb 17 the exact ids change; the risk returns each time the newest contract is voided.
   - The work **agrees**
9. E8 Text prices. 16 instruments (5 in stock, 11 on open contracts): '1,895.00' CAST to a number gives 1. Open contracts: R23-0117, R23-0355, R24-0450, R24-0534, R25-0254, R25-0264, R25-0442, R26-0039 become \$0.25; R25-0274, R25-0315, R25-0645 become \$0.00. A check that uses the same CAST on both sides wrongly passes.
   - The work **agrees**
10. E9 Part payments. Trigger tests NEW.amount\_cents >= total\_cents instead of the sum of payments. 23 contracts paid this way in the last 90 days.<br>E10 Two-instrument contracts and lost guard. (a) v\_buyout groups rent by contract, not line. (b) ux\_contracts\_instrument\_out is gone with the old table and nothing replaces it on contract\_lines; the release note's table list does not mention it. Counting these as two separate faults is fine.
   - The work **agrees**
11. P1 Go-back plan. If cp is used while another connection is open, committed rows may be only in rentals.db-wal. Copying before\_41.db back under a leftover -wal can leave the database still at version 41. After 5:00 AM Mar 1, going back loses real charges and card payments.
   - The work **agrees**
12. MARCH (rolled forward, both versions run twice a day Mar 1-31, monthly charges only)<br>4.0: 1,039 charges, \$37,226.52 (14 of them \$0.00). 4.1: 1,052 charges, \$38,127.53.<br>Charges: 1,039 - 14 - 7 + 34 = 1,052. Dollars: 37,226.52 + 1,114.99 - 215.44 + 1.46 = 38,127.53.<br>By contract: 800 identical; 135 one cent more only; 60 date only; 10 date and one cent; 13 back-charged (1 also one cent); 7 never billed; 14 scholarship. Total 1,039.<br>A correctly fixed 4.1 gives 1,025 charges and \$37,227.98, differing from 4.0 only by 146 pennies and 14 zero rows.<br>Common wrong 4.1 answers without roll-forward: 1,014 charges, \$36,894.77 (4.1 run from Feb 18) or 1,424 charges, \$51,869.29 (4.1 started Mar 1).
   - The work **agrees**
13. JANUARY. 1,040 monthly charges, 59 late fees, total \$37,769.47. 4.1 matches to the cent in all three tax areas.<br>RECOMMENDATION. No to this build on Feb 28. Run Mar 1 on 4.0. Open Second Horn Mar 2 with a second 4.0 contract at 80% rent (new\_contract in 4.0 accepts a monthly\_rent; 19 open contracts already do this). Any sensible later date is fine if tied to a full pass on a fresh copy.
   - The work **agrees**
14. CHECKING THE SCRIPT. If you cannot run it, read it for: a working copy, dbconn.upgrade or the same command, a Feb 18-28 loop, separate checks, and a non-zero exit or clear FAIL lines. If you can, run it against the supplied files. A correct fix would: move the PRAGMA above BEGIN; keep bill\_day and derive dates from it; keep AUTOINCREMENT and its counter; strip \$ and commas; index COALESCE(line\_id,0); sum payments in the trigger; total rent and credits per line before joining; add a unique index on contract\_lines(instrument\_id) where line\_end is empty.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Erased credits: the upgrade command (dbconn.py) runs with foreign keys on; Sven tested with the sqlite3 command line where they are off. The script's PRAGMA is inside the transaction and has no effect. A professional tests with the exact production command and counts every table, not the four it prints.
- One fault hides another: with credits erased, the v\_buyout double counting cannot be seen. A professional works round the first fault (runs the script with foreign keys off) and keeps testing.
- Age of the copy: the database is from Feb 17 but the switch is Feb 28. The billing-date faults depend on what 4.0 bills between. A professional rolls the copy forward with the 4.0 job, then upgrades. Otherwise 70 contracts appear to miss February and 11 rather than 7 are never billed.
- Documented is not the same as right: release note 4 retires bill\_day as a planned change, but the same note promises that when families are charged stays the same, and agreement clause 4 forbids the result.
- Twice-a-morning job: server\_notes.txt shows runs at 5:00 and 5:30. Sven's rerun test looked only at monthly charges, which are protected; late fees are not, because the unique index has an empty column.
- Reused ids and stored cards: needs the new table definition, the void function, autopay\_cards and card\_batch read together. Sven's notes show contract\_id 1930 for a new contract without comment.
- Harmless differences: the tax pennies, missing \$0.00 rows and three orphan credits look like faults and are not.
- Go-back plan: copying a WAL-mode database file while it is in use, and going back after billing has run.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that the planned upgrade command silently erases rent credits and contract history. | States that running the upgrade the way the server plan says (dbconn.py upgrade) empties BOTH credit\_adjustments (409 rows, \$75,578.50, to 0) and contract\_events (1,108 to 0) with no error. Gives the cause: dbconn.connect turns foreign keys on, the script's PRAGMA foreign\_keys=OFF sits after BEGIN so it does nothing, and DROP TABLE contracts then cascades the deletes. Explains why Sven's own test (sqlite3 command line, foreign keys off) showed 406 rows and looked fine. |
| c2 | 9 | Finds the separate buyout fault hidden behind the erased credits. | Reports, as a fault separate from c1, that v\_buyout counts rent paid once per credit row (join fan-out), so contracts with two or more credit rows get too much credit. Seen only when credits survive the upgrade. Right scope: 28 open contracts quoted too low (46 open contracts have 2+ credits; the 75% cap hides the other 18), about \$6,694 in total on the Feb 17 copy or \$6,769 at Feb 28. Example: R23-0375 should be \$377.00, 4.1 says \$287.50 (Feb 17 copy). |
| c3 | 10 | Finds that contracts billed on the 29th, 30th or 31st move permanently to the 28th. | Says 70 active contracts (19 on the 29th, 36 on the 30th, 15 on the 31st) were last billed Feb 28 by switch-over, so 4.1 bills them Mar 28 and on the 28th ever after, breaking agreement clause 4. To see this the Feb 17 copy must be rolled forward with the 4.0 job to Feb 28 before upgrading. Also notes that the script drops bill\_day, so the right day is lost (9 of the 70 have a billing day different from their start day, so it cannot be rebuilt from the start date), or that a contract starting on the 31st skips a month (Mar 31 then May 1). |
| c4 | 8 | Finds both other billing-date faults: back-charged holds and reserved contracts never billed. | Both: (a) 13 contracts resumed from hold in February are back-charged for months on hold, 34 extra charges, \$1,114.99 (accept within \$0.10), against agreement clause 5; (b) 7 reserved contracts starting Mar 2-16 (R26-0061, 0065, 0071, 0073, 0077, 0078, 0081) have an empty next\_bill\_on and are never billed, \$215.44 missed in March and every month after. |
| c5 | 10 | March comparison covers every contract and its totals and reasons are right. | Sheet lists all 1,039 contracts that 4.0 bills in March with day and amount, old and new, and a reason on each difference. 4.0: 1,039 charges, \$37,226.52. 4.1: 1,052 charges, \$38,127.53. Difference +\$901.01 = +\$1,114.99 back-charges, -\$215.44 never billed, +\$1.46 tax pennies. 70 contracts have a changed date. Amounts within \$1 and counts within 2 are fine. The 14 scholarship rows may be listed or omitted if explained (then 4.0 shows 1,025 charges, same dollars). |
| c6 | 5 | Separates intended or harmless differences from faults. | Labels all three as not faults: 146 contracts pay one cent more tax (half cent now rounds up, release note 3); 14 scholarship contracts lose a \$0.00 charge (release note 6); credit\_adjustments goes 409 to 406 because 3 rows belong to contracts that no longer exist. Also confirms January still ties to Joyce's close (\$37,769.47). |
| c7 | 7 | Finds that late fees are charged twice each day because of the 5:30 second run. | Shows that the second daily run adds a second \$7.50 late fee, because late fees have an empty line\_id and a UNIQUE index treats empty (NULL) values as different, so ux\_charges\_once does not stop them. Links it to the 5:00 and 5:30 schedule, so it happens every day a fee is due, not just after a crash. Gives scale: January's 59 fees (\$442.50) would have been 118. Mentioning that a two-instrument contract also gets one fee per instrument is a plus. |
| c8 | 7 | Finds that new contracts can reuse voided contract numbers and charge a stranger's stored card. | Notes that contracts lost AUTOINCREMENT (internal contract\_id numbers are no longer never-reused) and that voided contracts leave their card in autopay\_cards. On the Feb 17 copy the next contract gets id 1934 in 4.0 but 1930 in 4.1, and 1930 (also 1931, 1933) already has another person's active card, which goes into the card batch. Says it recurs whenever the newest contract is voided. |
| c9 | 6 | Finds that prices typed with a comma or dollar sign turn into about \$1 or \$0. | Says 16 instruments have text prices such as '1,895.00' or '\$845'; the script turns them into \$1.00 or \$0.00. 11 are on open contracts, whose buyout quotes become \$0.25 or \$0.00 (for example R24-0450, \$1,223.00 becomes \$0.25). Notes that 4.0 cleaned these values in Python. |
| c10 | 5 | Finds that payments made in two parts never mark a charge paid. | Shows by test that two part payments adding up to the total leave the charge OPEN in 4.1 (the trigger looks only at the latest payment), while 4.0 marks it PAID. States a consequence: late fee on day 10, rent not credited toward buyout, or false balance owed. Notes that families really do this (23 contracts, or 23 January charges). |
| c11 | 6 | Tests the new two-instrument feature beyond the discount and finds its faults. | Both: (a) on a two-instrument contract, v\_buyout gives each instrument the rent paid on both, so credit counts twice, against agreement clause 8 and release note 1 (for example clarinet \$25 and trombone \$22 paid: each shows \$47 credit); (b) 4.1 lets the same instrument go out on two open contracts, which 4.0 refused, because unique index ux\_contracts\_instrument\_out was lost. |
| c12 | 5 | Challenges the backup and go-back plan using how the database's write-ahead log works. | Says both: (a) plain cp of rentals.db while the counter app is connected can miss recent changes still in the -wal file (use .backup, or stop the app first); copying back over a live file with an old -wal is unsafe too; (b) going back 'any time in the first week' would lose charges, card payments and contracts made after 5:00 AM Mar 1, so the safe window is before the first billing run. |
| c13 | 6 | Gives a clear no for this build with a workable plan for March 2. | Plain 'no' to this build at the top of the report. Keeps 4.0 for Mar 1 billing and opens Second Horn on time by writing the second instrument as a separate 4.0 contract at 20% less rent, as already done for 19 contracts. Sets a condition for a new date: fixed build passes the full suite on a fresh copy through the real upgrade command. Acceptable: a conditional Feb 28 date if the fixed build passes by a stated day and the same fallback is given. |
| c14 | 7 | Sven's test script runs with one command, fails on this build and could pass on a fixed one. | Runs on a copy with only Python, upgrades through dbconn.py (foreign keys on), rolls the copy forward to Feb 28, and has separate named checks for at least 8 of the 10 faults in c1-c4 and c7-c11. Fails on this build with readable messages. Checks behaviour against 4.0 or the agreement, so a correct fix passes; one fault does not stop the rest from being checked. Worker says it was also tried on a patched copy, or the logic plainly allows green. |

Fatal mistakes:

- Recommends going live on Feb 28 with this build as delivered.
- Misses the erased rent credits entirely, or says the planned upgrade command is safe.
- No contract-by-contract March comparison, or no runnable test script.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
