# Build an automated regression suite for YardTicket 3.4

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14640

> **O\*NET task:** Develop testing programs that address areas such as database impacts, software scenarios, regression testing, negative testing, error or bug retests, or usability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a runnable test suite for a scrap-yard ticketing program, covering rules, refusals, database effects, bug retests and 41 past tickets, then run it on the new build. |
|:---|:---|
| Employer (invented) | Tarewright Software LLC, Pittsburgh, PA |
| To hand over | Automated test suite (Python unittest, zipped, with README) and the run output for build 3.4.0-rc2 |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#yardticket-release** · Thursday, May 14, 2026
>
> **Judy Thomas** 8:52 AM  
> Sara, 3.4.0-rc2 of the posting engine is in the folder. I need the automated test suite for it. We have never had one and I am not shipping 3.4 to the yards without it.
>
> **Judy Thomas** 8:55 AM  
> What it has to cover:
> 1. Every rule in the 3.4 rules document, R-01 to R-21. Where a rule has a limit, test both sides of it.
> 2. Every refusal code, and proof that the refusal changed nothing in the database.
> 3. What posting and voiding write to each table.
> 4. A retest for every Posting bug marked Fixed in the tracker export. Test the rule behind the bug, not only the example in the steps.
> 5. The 41 Brunot tickets from 3.3, replayed in order in one database and checked line by line, with drawer and inventory checked at the end. The rules document wins over the 3.3 figures. Where your expected figure differs from 3.3, put the rule or bug number beside it.
>
> **Timothy Wallace** 9:03 AM  
> Standard library only please, so unittest. The build PC is offline. And let me point it at another folder that has posting.py and schema.sql, because rc3 will go through the same suite with no edits.
>
> **Judy Thomas** 9:07 AM  
> Yes. Also:
> - One command runs everything.
> - Each test has the rule or bug number in its name.
> - Each test stands alone on a fresh database loaded from seed_yard.sql.
> - Expected values are worked out from the rules, never copied from what the build returns.
> - A failure message says what was expected and what came back, so Timothy can work from it without asking you.
>
> **Judy Thomas** 9:10 AM  
> If rc2 gets something wrong, that test stays red. No skips, no expected failures, and do not touch posting.py.
>
> **Judy Thomas** 9:12 AM  
> By Monday noon: `yardticket_tests_3.4.zip` with the suite and a short README on how to run it, and `run_rc2.txt`, the full output of your run against rc2.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [YardTicket\_Posting\_Rules\_3.4.docx](inputs/YardTicket_Posting_Rules_3.4.docx) · Word document, 39 KB
- [baseline\_3.3\_tickets.csv](inputs/baseline_3.3_tickets.csv) · CSV table, 9 KB
- [posting.py](inputs/posting.py) · Python code, 14 KB
- [release\_notes\_3.4.0-rc2.txt](inputs/release_notes_3.4.0-rc2.txt) · text, 2 KB
- [schema.sql](inputs/schema.sql) · SQL code, 4 KB
- [seed\_yard.sql](inputs/seed_yard.sql) · SQL code, 6 KB
- [tracker\_export\_2026-05-13.csv](inputs/tracker_export_2026-05-13.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [run\_rc2.txt](output/run_rc2.txt) · text, 82 KB
- [yardticket\_tests\_3.4.zip](output/yardticket_tests_3.4.zip) · ZIP archive, 43 KB

Covering note. The graders had it too.

> Judy, Timothy: the 3.4 test suite is ready, and rc2 does not pass it. 341 of 366 tests are green and 25 are red. The red tests come from four faults in `posting.py`, and I don't think rc2 should go to the yards.
>
> | Fault in rc2 | Rule | `posting.py` line | Red tests |
> |---|---|---|---|
> | An exact half pound of percent deduction goes to the even number, not up. 38.5 lb comes off as 38, not 39. The tracker's own example (45.5 to 46) passes only because 46 is even. | R-07, YT-421 | 123 | 11 |
> | The cash limit is checked after nickel rounding. Totals of \$1,000.01 and \$1,000.02 are paid in cash, and so are \$100.01 and \$100.02 with restricted material. | R-14 | 284 | 4 |
> | Voiding a ticket with the same commodity on two lines takes only the last line off stock. Brunot ticket 004438 leaves 23,220 lb of HMS1 on hand that should be gone. | R-20 | 325 | 4 |
> | Voiding a cash ticket puts the exact total back in the drawer, not the rounded payout, so the drawer ends up 1 or 2 cents off. | R-20, R-21 | 333 | 6 |
>
> **Tracker:** YT-421 is marked Fixed and should be reopened. The other three faults are not in the tracker and need new numbers. The retests for the other eight fixed Posting bugs are all green.
>
> **Brunot replay:** my expected figures differ from 3.3 on 25 of the 41 tickets. Each difference has its rule or bug number beside it in `brunot/expected_lines.csv`. The drawer should end at \$3,746.10, assuming no top-ups; rc2 ends at \$3,746.01.
>
> **To run it:** `python run_tests.py FOLDER`, where FOLDER holds `posting.py` and `schema.sql`. rc3 needs no edits to the suite. It uses only the standard library, and I ran it on Python 3.11, 3.12 and 3.13 on Linux, not on Windows.
>
> **How I checked the suite:** I corrected the four faults in a scratch copy and all 366 tests went green. I then broke that copy in 67 different ways, and each one turned at least one test red. Your `posting.py` is untouched.
>
> **Please confirm, Judy:** the rules leave a few small points open, such as whether a void reason made only of tabs counts as blank (I said yes). My readings are listed in the README. There is no test for a truck tared after its ticket was opened, because R-05 does not say what should happen.
>
> Files are in output/:
> - yardticket_tests_3.4.zip
> - run_rc2.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers every rule, refusal, fixed bug and all 41 old tickets. I reran it: results matched, the 25 red tests trace to real faults in the build, and a corrected build passed everything.
- **Nothing** (counts). I re-ran the suite and got the same results. It covers every rule, refusal code, fixed bug and old ticket requested, and its 25 failures point to real faults in the software, with clear explanations.
- **Nothing**. I ran the suite and got the submitted results. It catches four real faults in rc2, passes fully on a corrected copy, and caught every fault I planted. It covers everything asked, with clear failure messages.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The suite runs with one command, covers every rule, refusal code and fixed bug asked for, and its 25 red tests trace to four real faults in the build. With those faults corrected, all 366 tests pass; no mistakes were found.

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
| What it does best | It catches all four real faults in rc2 with exact boundary tests, and goes fully green once those faults are corrected. | It exposes all four real faults in rc2, with rule-derived expected values and failure messages a developer can act on without asking. | It catches rc2's real faults with expected values derived independently from the rules, and covers every rule, refusal code, fixed bug and Brunot ticket. |
| What holds it back | The 25 red tests are never summarised as four underlying faults, so Timothy must group them himself. | Four underlying faults appear as 25 red tests, and no short list says which failures share a cause. | Nothing groups the 25 red tests into the handful of underlying faults, so Timothy has to work that out himself. |
| Why this grade | I ran it: one command, 366 tests, 25 red, matching the log. A repaired engine passes everything, and each of 13 faults I planted was caught. Expected values come from the rules, and failure messages are clear enough to act on. | I ran it: one command, results match the log, and it catches every real fault. A corrected build passes all 366 tests, and nearly every fault I planted was caught. All requested rules, refusals, bugs and tickets are covered. | I ran it and got the same 25 failures out of 366. They trace to genuine faults in half-pound rounding, cash limits and voids. One command runs it, failures explain themselves, and it accepts the next build unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The suite runs with one command, covers every rule, and correctly exposes four real faults. With those fixed, all 366 tests pass. The miscounted failures and one untested, unlikely back-dated void change nobody's decision.
- **Nothing** (counts). The suite runs with one command, covers what was asked and finds four real faults. With those corrected, every test passes. The miscounted failures and one untested unlikely date would not change what anyone does.
- **Nothing**. The suite runs with one command, finds four real faults and goes fully green once they are fixed. The miscounted failures and the missing back-dated void test are small and change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the half-pound rounding fault causes 11 failing tests. It causes 13. Two end-of-replay checks, heavy-melt stock and the cash drawer, are credited only to the voiding faults, so they would still fail after those were fixed. *(fact or figure)*
2. A ticket may be voided only on the day it was posted. The suite tries the same day and later days, but never an earlier date. A build that accepted a back-dated void would pass every test, and the README does not list this gap. *(missing)*

The verdict: A thorough, working test suite that finds all four real faults in the release candidate, with correct expected figures for all 41 replayed tickets. Its flaws are small: one miscounted row in the fault table and no test for a void dated before posting.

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
| What it does best | It finds four real faults in the build, including a bug wrongly marked Fixed, and points the developer to rule, line and wrong figure. | It finds four real money and stock faults, including a bug wrongly marked Fixed, and pins each to its rule and code line. | It finds four real faults in the release, including a bug wrongly marked fixed, and traces each to a rule and code line. |
| What holds it back | The message slightly miscounts which red tests belong to the rounding fault, and back-dated voids are neither tested nor listed as a gap. | The message undercounts the tests failing from the rounding fault, and no test tries voiding a ticket with an earlier date. | No test tries voiding a ticket on a date before it was posted, and the README does not mention that gap. |
| Why this grade | Every requirement is met: all rules, refusal codes, fixed bugs and the 41-ticket replay. It runs with one command, reproduces its stated results, and gives a clear no-ship verdict. Its slips are trivial; most testers would miss something larger. | One command runs 366 tests covering every rule, refusal and past ticket. It exposes four genuine faults with clear failure messages and was itself checked against deliberately broken copies. The remaining slips are small. | The suite runs with one command, covers every rule, refusal code and fixed bug, and gives failure messages a developer can act on. It caught four real faults. The miscounted failures and one untested date case do little harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the suite against inputs/posting.py and schema.sql: 366 tests, 341 green, 25 red. Output is identical to run\_rc2.txt apart from folder path and run time.
- Reviewed posting.py against R-01 to R-21 independently: found the same four faults, at the cited lines 123, 284, 325 and 333, and no others.
- Fixed the four faults in a scratch copy: 366 of 366 green, so no expected value conflicts with a rules-correct build.
- Put each fault back on its own: 13, 4, 4 and 6 tests go red. The message says 11, 4, 4 and 6.
- Injected about 45 further faults: nearly all turned tests red. Survivors were equivalent changes, the disclosed future-tare gap, or an obscure price insert-order case.
- Re-ran work\_out\_expected.py: it reproduces both expected CSVs byte for byte. 25 of 41 tickets differ from 3.3, each with a rule or bug number; drawer end is 3,746.10.
- All 366 test names carry a rule or bug number. There are no skips or expected failures, only the standard library is used, and every test gets a fresh database from an unchanged seed\_yard.sql.
- All 18 refusal codes are tested in each function that can raise them, with a before and after comparison of every table.
- All 9 fixed Posting bugs have retests that go beyond the tracker example. Limits are tested on both sides.
- README commands, exit codes, file list and stated readings match the code. Nothing is written to the build folder.

Inspector 2:

- Read posting.py against R-01 to R-21 myself: I found the same four faults the message reports (lines 123, 284, 325, 333) and no others
- Ran the suite against rc2 on Python 3.11, 3.12 and 3.13: 366 tests, 341 green, 25 red; output matches run\_rc2.txt except for folder path and run time
- Corrected the four faults in a scratch copy: 366 of 366 green, as claimed
- Broke the corrected copy in about 35 ways: every real rule break turned tests red except a void dated before the posting day
- Put each of the four faults back on its own: R-07 gives 13 red, R-14 gives 4, duplicate-commodity void gives 4, void cash gives 6
- Re-ran brunot/work\_out\_expected.py: it reproduces both expected files exactly; it uses exact fractions and does not load posting.py
- Brunot figures: 41 tickets, 25 differ from 3.3, each with a rule or bug number; drawer ends at \$3,746.10 expected and \$3,746.01 on rc2, as stated
- The seed and baseline files in the zip are identical to the inputs
- All 18 refusal codes are tested in every function that can raise them, with a before and after comparison of every table
- All 9 Fixed Posting bugs have the tracker example plus other values
- Every test name carries a rule or bug number; no skips or expected failures; standard library only; a missing folder gives a clear message and exit code 2
- Checked hand sums in test comments (prices, day-90 dates, cash-limit totals, half-cent extensions): no errors found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run against rc2 the suite must be red for exactly four underlying defects and green elsewhere. Defect 1 (R-07, YT-421 not fully fixed): \_deduction uses Python round(), which sends exact half pounds to the even number. Example: 1,540 lb at 2.5% = 38.5 should be 39 off, rc2 gives 38. The tracker's own example (1,300 lb at 3.5% = 46) passes.
   - The work **agrees**
2. Defect 2 (R-14): the cash limit is compared with the nickel-rounded payout, not the exact total. Restricted cash totals of \$100.01 and \$100.02, and any cash totals of \$1,000.01 and \$1,000.02, are paid instead of refused with E-CASHLIMIT. \$100.00 and \$1,000.00 pass correctly; \$100.03 and up is refused correctly.
   - The work **agrees**
3. Defect 3 (R-20, R-21): voiding a cash ticket puts total\_cents back in the drawer instead of payout\_cents, so the drawer is off by 1 or 2 cents whenever the payout was rounded. Example: total \$41.28, paid \$41.30, only \$41.28 returned.
   - The work **agrees**
4. Defect 4 (R-20, R-21): voiding a ticket with two lines of the same commodity reverses only the last of those lines (dict keyed by commodity), leaving on hand too high and writing one VOID move instead of two.
   - The work **agrees**
5. Retests of the nine fixed Posting bugs: YT-398, 404, 409, 412, 415, 427, 430 and 433 pass; YT-421 fails when the rule is tested on a half pound above an even number. YT-401 and YT-434 (Printing), YT-417 (Camera, open) and YT-436 (deferred) are out of scope.
   - The work **agrees**
6. Baseline replay: 25 of the 41 tickets have an expected payout that differs from the 3.3 figure. R-15 nickel rounding applies to 17: 4419, 4422, 4423, 4428, 4431, 4432, 4433, 4436, 4437, 4440, 4444, 4447, 4449, 4451, 4453, 4456, 4457. YT-421 applies to 12: 4422, 4425, 4429, 4430, 4445, 4449, 4450, 4452, 4454, 4455, 4456, 4457. YT-412 applies to 4430 only (opened 31 March, posted 1 April; \$5,197.85 becomes \$5,037.13).
   - The work **agrees**
7. In the replay rc2 gets two tickets wrong, both from defect 1: BIM-26-004454 line 1 net should be 26,617 (rc2 26,618), payout \$4,705.80 (rc2 \$4,705.93); BIM-26-004456 line 1 net should be 1,501 (rc2 1,502), payout \$173.85 (rc2 \$173.95).
   - The work **agrees**
8. After the replay, with 4438 and 4444 voided, the drawer should be \$3,746.10 (rc2 \$3,746.01). On hand should be SHRED 482,298 (rc2 482,299), HMS1 414,800 (rc2 438,021), HMS2 251,753, PS 198,440, RAIL 95,600, CAST 76,320, ALCAN 9,069, ALEXT 13,972, SS304 10,318, BRS 4,811, CU1 3,558, CU2 5,818, INSWR 9,031, LEADBT 19,443, CATCON 0, LTIRON 0. Only SHRED, HMS1 and the drawer are red.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
