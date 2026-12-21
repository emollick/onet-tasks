# Review twelve weeks of nightly test history

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14664

> **O\*NET task:** Conduct historical analyses of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze twelve weeks of nightly software test results to show why tests failed, whether things are worsening, and what two borrowed engineers should fix first. |
|:---|:---|
| Employer (invented) | Alafia Utility Systems, Tampa, FL |
| To hand over | Excel analysis workbook and two-page Word readout |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **12 minutes**, so 98.6% of a person's time is saved (three judges: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Soto <csoto@alafiautility.com>  
> **To:** Dmitri Medina <dmedina@alafiautility.com>  
> **Date:** Friday, December 11, 2026, 11:52 AM  
> **Subject:** FW: the nightly
>
> Dmitri, between meetings so this is quick. See Lawrence below. The quarterly history review is due anyway, so do it now and make it answer him.
>
> Period is Sep 14 to Dec 4. Everything's attached: results, run log, catalog, tickets, what went into each build, and our wiki page with how we count. Please stick to the wiki so it lines up with the earlier quarters.
>
> I need two things by end of day Monday:
>
> 1. Excel workbook with the analysis. Every test that failed in the period, how often, when it started and stopped, why, and what we should do about it. Plus the night-by-night view. The leads will filter it for their own tests.
> 2. Word readout for Lawrence, two pages at most. He'll read it on his phone walking into the leads' meeting Tuesday at 10, and he won't open the workbook.
>
> Liam, Martha, Jerry and Shirley will be in the room, so be sure of anything with their name next to it.
>
> Thanks, running  
> Christine
>
> Christine Soto, QA Manager  
> Alafia Utility Systems, Tampa
>
> ---------- Forwarded message ----------  
> **From:** Lawrence Reid <lreid@alafiautility.com>  
> **To:** Christine Soto <csoto@alafiautility.com>  
> **Date:** Friday, December 11, 2026, 8:17 AM  
> **Subject:** the nightly
>
> Christine,
>
> The nightly has been red every morning for weeks and my teams have stopped opening it. Everybody tells me it's flaky tests. Maybe, but 8.5 freezes January 15 and I need to know well before then.
>
> What does the history say? How much of the red is flaky tests, how much is us breaking things, how much is QA2 falling over? Is it getting worse?
>
> I can lend you two engineers January 4 to 15 to clean it up. Tell me what they should work on, in order, and what we'd get for it. If something shouldn't wait for January, say so.
>
> Lawrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HCIS\_tickets\_export.csv](inputs/HCIS_tickets_export.csv) · CSV table, 3 KB
- [builds\_and\_qa2\_changes.xlsx](inputs/builds_and_qa2_changes.xlsx) · Excel workbook, 10 KB
- [nightly\_results\_0914-1204.csv](inputs/nightly_results_0914-1204.csv) · CSV table, 338 KB
- [nightly\_run\_log.csv](inputs/nightly_run_log.csv) · CSV table, 5 KB
- [test\_catalog.xlsx](inputs/test_catalog.xlsx) · Excel workbook, 16 KB
- [wiki\_history\_review.docx](inputs/wiki_history_review.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Nightly\_history\_review\_2026-09-14\_to\_12-04.xlsx](output/Nightly_history_review_2026-09-14_to_12-04.xlsx) · Excel workbook, 98 KB
- [Nightly\_readout\_for\_Lawrence\_2026-12-15.docx](output/Nightly_readout_for_Lawrence_2026-12-15.docx) · Word document, 127 KB

Nightly\_readout\_for\_Lawrence\_2026-12-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Nightly_readout_for_Lawrence_2026-12-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Nightly_readout_for_Lawrence_2026-12-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine, I've finished the analysis workbook and the two-page Word readout for Lawrence.
>
> **What the history says:** flaky tests are part of the red, but the bigger part is us breaking things. 47 of 56 valid nights were red, and 38 of those would still have been red without a single flaky test.
>
> | Reason | Red nights it was in | Only reason |
> |---|---|---|
> | We broke something | 32 | 15 |
> | Flaky tests | 22 | 9 |
> | QA2 | 13 | 5 |
>
> It is getting worse: 84% of nights were red, against 44% last quarter. Flaky failures per night went down, though.
>
> **Before Tuesday at 10**
> - **Martha:** autopay enrolment (PORT-627) has failed every night since Nov 19 and has no ticket. It looks like the old portal flake, but the error is different. The readout says there is no ticket, so she should hear it from you first. Draft ticket text is in the workbook.
> - **Liam:** the billing journal ticket, HCIS-4527, is still unassigned. The readout cites his Nov 13 note that he'd look after the stormwater work.
> - **Shirley:** batch tests have timed out every Friday since the QA2 backup moved to 9:45 PM. The timing fits exactly, but nobody has confirmed it.
> - **Nights since Dec 4:** the results stop there. Please check this week's runs before anyone says "still failing."
>
> **Please check these calls**
> - **First-try pass rate:** I used 97.2%, which leaves out the two partial outages. Counting them gives 96.8%. The wiki doesn't say how earlier quarters did it.
> - **BILL-231, wrong month at month end:** I counted it as environment because QA2 runs on UTC. If production does too, it is a product bug and real reads may be affected. Liam should check before Dec 31.
> - **Six portal tests:** I counted them as flaky, though a deliberate change on Oct 13 set them off.
> - **Quarantine:** three tests meet the wiki rule: PORT-611 and PORT-614 (Martha), and SVC-409 (Jerry). Each lead has to agree.
>
> The January list is ordered by how many red nights each fix would remove. Nothing in the files shows effort, so the leads need to size the work.
>
> Files are in output/:
> - Nightly_history_review_2026-09-14_to_12-04.xlsx
> - Nightly_readout_for_Lawrence_2026-12-15.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The main findings, counts and priorities hold up and answer the director. But the readout tells him a security sign-out runs minutes late when it is seconds, beside Jerry's name, so that must be fixed first.
  - Correct the automatic sign-out delay from 3 to 4 minutes to 3 to 4 seconds in the readout and throughout the workbook, and reword the decision it asks for. (10 minutes)
- **12 minutes** (counts). The main findings, counts and priorities hold up and answer the director. But he would be told a security sign-out runs minutes late when it is seconds, in front of the lead responsible. That must be corrected first.
  - Correct the idle sign-out delay from 3 to 4 minutes to 3 to 4 seconds in the director's readout and throughout the workbook, and reword the decision it asks for. (12 minutes)
- **12 minutes**. The main answers, counts and priorities hold up. But the director would be told a security sign-out runs minutes late when it is only seconds, in front of the lead responsible. The other slips change no decision.
  - Correct the idle sign-out delay from 3 to 4 minutes to 3 to 4 seconds, and reword the related advice, in the director's readout and throughout the workbook. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The readout tells the director that idle sign-out can run 3 to 4 minutes late, and the workbook repeats it. The test errors show 3 to 4 seconds. This overstates a security fault about 60 times and asks for the wrong decision. *(fact or figure)*

Slips that would do no harm:

1. For three tests, the "% since it began" rate counts from the test's own first failure, not the start date given in the same row. The rates should be 18.6%, 17.1% and 14.3%, not 21.1%, 18.8% and 16.7%. *(fact or figure)*
2. The draft autopay ticket says the cancel-autopay test "has passed throughout." It failed on November 17, when the portal certificate expired. It should say it has passed every night since the autopay bug appeared on November 19. *(fact or figure)*

The verdict: The counts, causes and fix order hold up against the test results, and the readout answers the director clearly. One error needs correcting before the meeting: it says idle sign-out runs 3 to 4 minutes late, when the results show seconds.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It separates real bugs from flaky tests, catching the autopay bug hidden behind an old flake, and ranks fixes by red nights removed. | It answers the director directly, finds the hidden autopay bug and the Friday backup clash, and shows what each fix would gain. | It finds the real causes behind the red nights, including an autopay bug hidden by an old flaky test, and ranks fixes by measured gain. |
| What holds it back | It tells the director idle sign-out runs 3 to 4 minutes late when the test errors show seconds, beside Jerry's name. | It tells the director idle sign-out runs 3 to 4 minutes late when the errors show seconds, beside Jerry's name. | It tells the director idle sign-out runs 3 to 4 minutes late when the errors show seconds, beside Jerry's name. |
| Why this grade | It answers every question the director asked in two readable pages, backed by a traceable workbook. The minutes-for-seconds error is embarrassing, but it affects one low-priority item and leaves the main findings and priorities intact. | The main counts, causes and priorities are sound, and the two-page readout is ready to use. The minutes-for-seconds mistake is embarrassing and needs correcting, but it affects only the fifth of six January items. | It answers every question the director asked, with sound counts and a practical order of work. The minutes-for-seconds error is embarrassing and needs correcting, but it affects one low-ranked item and not the main conclusions. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The counts, causes and priorities hold up and answer Lawrence's questions. But one line beside Jerry's name overstates a security delay sixtyfold, and would embarrass Christine in the meeting. It is quick to correct.
  - Correct the idle sign-out item in the readout and workbook: sign-out runs 3 to 4 seconds late, not minutes, so the fix is a small allowance in the test. (10 minutes)
- **12 minutes** (counts). The main answers, counts and priorities hold up. But the director would be told staff sign-out runs minutes late, a security worry against Jerry's name, when it is only seconds. That needs a quick correction first.
  - Correct the idle sign-out delay from 3 to 4 minutes to 3 to 4 seconds in the readout and workbook, and reword the decision asked for. (12 minutes)
- **12 minutes**. The main counts, causes and priorities hold up and answer Lawrence. But one line tells him a security sign-out runs minutes late when it is seconds, beside Jerry's name, so it must be corrected before the meeting.
  - Correct the idle sign-out delay from minutes to 3 to 4 seconds, and reword the decision asked for, in the readout and throughout the workbook. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The readout and workbook say idle staff sign-out runs 3 to 4 minutes late and ask Lawrence to decide if that is acceptable. The log shows 15:03 and 15:04 against a 15-minute limit, so it is 3 to 4 seconds late. *(fact or figure)*

The verdict: The counts, causes and priorities hold up against the raw results, and the readout answers Lawrence clearly. One error needs fixing before the meeting: it says a security sign-out runs 3 to 4 minutes late when the overrun is only seconds.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It separates real product bugs from flaky tests, catching the unticketed autopay bug hidden behind an old flake, and shows what each fix would gain. | It separates real product bugs from flaky tests, catches the unticketed autopay bug hidden behind an old flake, and shows what each fix gains. | It finds the hidden autopay bug behind an old flaky test and shows, fix by fix, how many red nights would remain. |
| What holds it back | It tells the executive idle sign-out runs 3 to 4 minutes late when the log shows seconds, raising a false question beside Jerry's name. | It says idle sign-out runs 3 to 4 minutes late when the log shows seconds, raising a false security question beside Jerry's name. | It tells Lawrence idle sign-out runs 3 to 4 minutes late when the log shows seconds, raising a false security question for Jerry. |
| Why this grade | It answers every question the executive asked in two readable pages, follows the team's counting rules and finds hidden causes most would miss. The minutes-for-seconds slip is embarrassing but affects only a low-ranked item. | It answers every question the executive asked in two pages, backed by a traceable, filterable workbook. The minutes-for-seconds slip is embarrassing but touches one low-priority item and changes neither the main findings nor the order of work. | It answers every question the director asked in two clear pages, backed by a careful, filterable workbook. The minutes-for-seconds slip is embarrassing but affects only a low-priority item, not the main findings or the order of work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the counts from the raw results and run log: 58 scheduled nights, 2 invalid, 56 valid, 47 red. All match.
- Reclassified every first-try failure by error text. 'We broke something' 32 nights (15 only), flaky 22 (9), QA2 13 (5), and 38 red without flakes. All match.
- Recomputed first-try pass rate: 97.2% without the outage results, 96.8% with them. Both match.
- Recomputed flake rates, the 16 tests at 5% or more, and flakes in the last 20 valid nights. Quarantine proposals PORT-611, PORT-614 and SVC-409 are correct.
- Replayed the last 21 nights fix by fix: 9, 5, 4, 3, 2, 1, 1 red nights left, and 18 with the January work alone. All match.
- Compared all 469 Failure log rows with the source file (test, second-try result, error text). No differences.
- Checked nights failed and first and last failure dates for every row on the Tests sheet. All agree with the Failure log.
- Checked start dates, builds, tickets, owners and QA2 changes against the build list, ticket export and catalog. The ones I traced agree.
- Checked the four-week trend figures (7 of the first 19, 17 of the last 18, 2.5 to 1.9 flaky failures a night). Correct.
- Looked at both readout pages: two pages, legible, and the calendar colours match the night-by-night results.
- Read the ADM-921 error text against the test title and run times. The readout and workbook have the unit wrong.

Inspector 2:

- Rebuilt the night counts from the results CSV using the wiki rules: 58 scheduled, 2 invalid, 56 valid, 47 red, and 38 red without any flakes. All match.
- Recomputed the reason split: we broke something 32/15, flaky 22/9, environment 13/5, and 18 nights with more than one reason. All match.
- Recomputed the first-try pass rate: 9,199 of 9,505 is 96.8%, and 97.2% with the 44 outage results left out. Both match.
- Recomputed the trend thirds: 2.5, 2.4 and 1.9 flakes a night, and product or out-of-date-test failures on 7 of the first 19 and 17 of the last 18 nights. All match.
- Replayed the last 21 red nights fix by fix: 19, 13, 10, 9, 5, 4, 3, 2, 1, 1, and 18 left with the January work alone. All match.
- Checked the flaky tests at 5% or more (16) and the quarantine candidates on their last 20 valid nights (PORT-611, PORT-614 and SVC-409 at 4 each). All correct.
- Checked build and ticket causes, owners, dates, renamed IDs and outage test lists against the catalog, builds and tickets files. No errors found.
- Looked at both readout pages, the calendar chart and the workbook's Nights, Grid, Actions, Tickets and Trend data. The readout is two pages and legible, and the chart colours match the night counts.
- Read the raw error text behind each named problem. The ADM-921 idle sign-out error has been misread.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nights: 58 scheduled, 2 invalid (Sep 24, QA2 database down, 157 of 171 failed; Nov 3, aborted), 56 valid, 47 red and 9 green. The 4 manual runs are left out of counts. Every one of the 17 nights from Nov 10 to Dec 4 is red.
   - The work **agrees**
2. First-try pass rate is 97.2% (9,199 of 9,461 after removing the 44 results lost to the Oct 21 SFTP and Nov 17 certificate outages), down from 98.6% last quarter and 99.2% three quarters ago. Red nights rose to 47 of 56 (84%) from 27 of 61 (44%). Flakes per night did not rise within the period (about 2.4 in the first six weeks, 2.1 in the second).
   - The work **agrees**
3. Red nights by cause (a night can have several): product failures on 28, flaky tests on 22, environment on 11 (9 Friday backup, 2 outages), out-of-date tests on 5. Flaky tests alone explain only 9 of the 47; product failures alone explain 15. So 'it's flaky tests' is mostly wrong, above all since Nov 10.
   - The work **differs, and the work is right**: Only BILL-231's label differs. Environment fits the wiki definition, and the work discloses the alternative 28 and 11 counts.
4. Product failures still open, not to wait for January: GL-803 and GL-805 (journal out of balance) have failed all 17 nights since build 8.5.0.2178 on Nov 10, after the stormwater department split HCIS-4509; ticket HCIS-4527 is Medium and unassigned. PORT-627 (autopay stays PENDING) has failed all 10 nights since build 8.5.0.2184 on Nov 19, after the HCIS-4531 refactor, and has no ticket; its earlier banner flake hides it.
   - The work **agrees**
5. BILL-231 failed both tries only on Sep 30 and Nov 30, the month-end nights: at 22:00 Eastern the UTC servers are already in the next month, so the service period comes out a month late. It has no ticket, first showed before the 8.4 branch cut so may be in the released version, and should recur on Dec 31. Fixed product failures: PAY-315 (Sep 21-23, HCIS-4402) and RATE-153/154/158/165 (Oct 6-14, HCIS-4438).
   - The work **agrees**
6. BILL-204, BILL-209, COLL-530 and RPT-872 time out only on Fridays from Oct 2 (9, 8, 6 and 5 of 9 Fridays; 28 failures, 18 on both tries), after the QA2 full backup moved to Friday 21:45 on Sep 28. This is environment, not flaky tests: moving the backup clears it without using the engineers, and it touched all 9 red Fridays since then.
   - The work **agrees**
7. Flaky at 5% or more: 16 tests, 15 for the fix list because MTR-112 (9 of 55) was fixed on Oct 29. Group by cause: late confirmation banner since build 8.4.0.2158 on Oct 13 (PORT-611 9, PORT-614 8, PORT-627 7, PORT-630 6, PORT-619 5, ACCT-709 5; 40 flakes); shared account 100482 lock (SVC-409 11 of 56, SVC-422 8 of 56, SVC-415 6 of 17 before quarantine; 25 flakes); payment sandbox timeouts (PAY-301 8, PAY-305 6, PAY-303 5; 19 flakes); then ACCT-712 7 of 55 (3 of them under its old ID, PORT-651), RPT-858 5 of 56, ADM-921 4 of 56. Banner and account lock come first for January.
   - The work **agrees**
8. New quarantine proposals (4 or more flakes in the last 20 valid nights): SVC-409, PORT-611 and PORT-614, 4 each. Since Nov 10, fixing GL and autopay alone would leave 9 of 17 nights red; also moving the backup leaves 7; also fixing the flaky tests leaves 2 (the Nov 17 certificate outage and Nov 30 BILL-231).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
