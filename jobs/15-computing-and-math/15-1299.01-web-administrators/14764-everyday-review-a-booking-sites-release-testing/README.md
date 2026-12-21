# Review a booking site's release testing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14764

> **O\*NET task:** Evaluate testing routines or procedures for adequacy, sufficiency, and effectiveness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge whether a campground booking site's monthly release testing is good enough, explain why faults slipped through, and rewrite the test cases to fit the same afternoon. |
|:---|:---|
| Employer (invented) | Boxelder Reservation Systems, LLC, Rapid City, SD |
| To hand over | Written review in Word and an Excel workbook with the revised test cases |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: nothing, 35 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Zhou, General Manager, Slate Prairie RV Park & Cabins, Hill City  
> **To:** Web Administrator, webadmin@boxelderreservations.com  
> **Cc:** Matthew Russell; Julia Drummond  
> **Date:** Thursday, December 10, 2026  
> **Subject:** Review of your release testing, needed by Friday, December 18
>
> Nine faults from your monthly releases reached my park this year, and five of them were Severity 1. Every one of those releases was signed off as tested. We open 2027 dates on Friday, January 15 at 8:00 a.m., three days after R27.1 goes live. Before then I want to know whether your testing is good enough, and I want it fixed where it isn't.
>
> Julia confirmed our agreement entitles us to this review, and Matthew says you are the one to do it. He has put everything in the folder: the test procedure, the test cases, this year's test log, the ticket export for all parks, the function list, the release notes and the guest device counts. We are SLP in the tickets.
>
> Please send me two things.
>
> 1. **A written review, Word, three pages at most.** Is the testing adequate, yes or no, and why? What does it cover and what does it miss? How much does it catch? Why did the faults that reached parks get through? Then the changes to the procedure itself, worded so Matthew can paste them in. Our owner, Henry Coleman, will read this too. Neither of us is technical.
>
> 2. **An Excel workbook** with:
>    - the revised test cases, same columns as now, complete enough for Alice and Bradley to run on Monday, January 11
>    - every function on the list against the cases that test it, now and after your changes
>    - every fault that reached a park this year, all parks, with why testing missed it and which case would catch it now
>    - what you did with each current case: kept, changed, merged or dropped
>
> There is no extra staff or time, so the new set has to fit the same two testers and the same afternoon, within the minutes the procedure allows.
>
> Teresa Zhou  
> 605-555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [guest\_devices\_jun-nov\_2026.csv](inputs/guest_devices_jun-nov_2026.csv) · CSV table, 1 KB
- [release\_notes\_2026.pdf](inputs/release_notes_2026.pdf) · PDF, 5 KB
- [release\_test\_cases\_v3.2.xlsx](inputs/release_test_cases_v3.2.xlsx) · Excel workbook, 12 KB
- [release\_test\_log\_2026.xlsx](inputs/release_test_log_2026.xlsx) · Excel workbook, 29 KB
- [release\_test\_procedure\_v3.2.docx](inputs/release_test_procedure_v3.2.docx) · Word document, 37 KB
- [site\_functions.xlsx](inputs/site_functions.xlsx) · Excel workbook, 9 KB
- [ticket\_export\_2026.csv](inputs/ticket_export_2026.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Release\_Test\_Cases\_v4.0.xlsx](output/Release_Test_Cases_v4.0.xlsx) · Excel workbook, 55 KB
- [Release\_Testing\_Review.docx](output/Release_Testing_Review.docx) · Word document, 41 KB

Release\_Testing\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Release_Testing_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Release_Testing_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Teresa,
>
> I've finished the written review (three pages) and the workbook.
>
> **The testing is not good enough.** Of the 21 serious faults (Severity 1 or 2) that came with this year's releases, testing caught 4. The other 17 reached parks, including your five at Severity 1. Four of those five were in functions that had no test at all. The fifth happened only on iPhones, and nothing is tested on a phone.
>
> **It can be fixed with the same two testers and the same afternoon.** The new set is 43 test cases and 375 planned minutes, against the 380 allowed. Each of the 24 faults parks reported this year now has a case that looks for it. Four functions are still tested only in part, and the review names them. The procedure changes are worded for Matthew to paste in. They also take some of his time: an hour before each test, and a check of the release notes each month.
>
> **Nobody has run the new cases yet.** The minutes are my estimates from this year's log, and January 11 will be their first real use.
>
> **Please act on these before January 15:**
> 1. **The 8:00 a.m. rush.** Two testers cannot show whether the rebuilt opening page will hold up under a crowd. Ask Matthew for load test results before January 11; there were none in the folder.
> 2. **Your own rates.** We test on a made-up park, not yours. Confirm your 2027 rates and taxes have been sent. From January 12, have someone check your rates, taxes, minimum stays, deposits and opening date on the live site.
> 3. **A fallback.** Agree one with Matthew now. I recommend moving your opening date if the release has not passed by noon on Thursday, January 14.
>
> **Matthew needs to confirm my assumptions before January 11.** They are on the workbook's first tab. The main ones are that the test park can be given its own opening date, that its clock keeps running once set, and how the deposit on a group booking is worked out. If any is wrong, some cases will need changing.
>
> You asked for every fault that reached a park. Besides the 24 that parks reported, five minor ones were found in testing and released anyway. They are listed separately on the Faults tab.
>
> Files are in output/:
> - Release_Testing_Review.docx
> - Release_Test_Cases_v4.0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 4 | 1 |
| Without it | 40 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The review's verdict is sound and the tests are detailed enough to run. But the priority rule contradicts the rankings, and the season-opening test could miss its purpose. Both are quick to fix before January 11.
  - Make the new top-priority rule, the case rankings, the list of tests to drop when late and the one-tester time claim agree with each other. (30 minutes)
  - Start the season-opening test's clock well before 7:55, in both the test case and the run plan, so the staff booking really happens before 8:00. (5 minutes)
  - Add to the arrivals list test what testers should see if the earlier cancellation test was dropped, so a correct list is not marked as a failure. (5 minutes)
- **40 minutes** (counts). The verdict, evidence and tests are sound and nearly ready to use. But the new never-skip rule contradicts the drop list, and two must-run tests, one for opening day, could give misleading results.
  - Make the top-priority rule and the test rankings agree, so refund, group price and full-payment tests are not dropped when late, and correct the one-tester time claim. (30 minutes)
  - Start the season-opening test's clock well before 7:55, in the test and the run plan, so the early staff booking is really made before 8:00. (5 minutes)
  - Add to the arrivals list test what testers should see if the earlier late-cancellation test was skipped, so a correct list is not marked as a failure. (5 minutes)
- **50 minutes**. The verdict, evidence and new tests are sound and answer the request. But the new rules contradict the rankings on money tests, and two must-run tests could mislead on the day. The small miscounts change nothing.
  - Make the top-priority rule and test rankings agree, so refund, group price and full-payment tests are not dropped when late; then correct the late-running list and one-tester time claim. (40 minutes)
  - Start the season-opening test's clock earlier than 7:55, in both the test and the timed plan, so the staff early-booking check finishes before 8:00. (5 minutes)
  - Tell testers what the arrivals list should show if the earlier cancellation test was skipped, so a correct list is not marked as a failure. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The new procedure says any test guarding against wrong money or blocked bookings is top priority and never skipped. Nine such tests, including refunds, group prices and full payment, are ranked second, and four are listed to drop when late. Ranking them properly breaks the one-tester time claim. *(reasoning or advice)*
2. The season-opening test sets the clock to 7:55 and lets it run. Two searches, a sign-in and a staff card booking must then finish before 8:00. They probably will not, so the check that staff can book early would prove nothing. The clock should start earlier. *(does not work)*
3. Some phone payment tests are planned at 7 or 8 minutes, though plain bookings in this year's log never took under 8 and averaged over 9. Allowing 10 minutes for just three of them takes the plan to 382, over the 380 limit. *(fact or figure)*

Slips that would do no harm:

1. The review says no card payment worked in May and 45 of 49 tests still passed, 92%. Five of those passes came after the fix, and one gift card and card payment did work. The figure should be 40 of 44, 91%; the conclusion still holds. *(fact or figure)*
2. The arrivals list test, which must always run, expects two bookings to be missing because an earlier test cancelled them. The plan lets testers drop that earlier test when late, and gives no alternative result, so a correct list could be marked as a failure. *(does not work)*
3. The review says 10 faults were in functions no test looked at. One, the RV length filter, was in a function whose test ran and passed but did not check length. The count should be nine, with eight under "checked too little". *(fact or figure)*

The verdict: A clear, well-evidenced review with a detailed, nearly ready test plan; its main counts and expected prices are right. Before January 11 it needs money tests ranked as must-run, more time in the season-opening test, and more realistic minutes for phone payments.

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
| What it does best | Every fault that reached a park is traced to a plain cause and to a runnable new test with exact dollars, dates and messages. | It traces every fault to its cause and gives two testers exact, timed, runnable cases with dollar amounts, devices and dates. | It traces all 24 faults to a cause and a specific new test, with exact dollar amounts, devices and a timed plan for two testers. |
| What holds it back | Several money tests are ranked second against its own priority rule, and the time plan is too tight for the phone payment tests. | Nine money or booking tests are ranked below the procedure's own top priority, and the timing is too tight, especially for the season-opening test. | Its own top-priority rule is not applied to several money tests, and the season-opening test's five-minute clock window is probably too short. |
| Why this grade | It answers plainly, explains all 24 faults, and supplies detailed tests, a timed plan and paste-in rules. The priority, timing and season-opening clock errors need correcting, but are quick fixes; most professionals would deliver far less usable tests. | It answers plainly, explains all 24 faults, and supplies usable tests and paste-in rules within the limits. The ranking and timing errors need correcting before January 11, but most professionals would deliver less exact, less complete work. | It answers plainly, explains every fault, and supplies tests and procedure wording ready to use. The priority labels, clock setting and tight minutes need correcting before January 11, but most professionals would deliver less exact, less complete work. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The review answers every question clearly, the counts match the records, and the testers have exact steps and a timed plan that fits. The remaining wording conflicts and small test gaps are ordinary and can be settled in use.
- **35 minutes** (counts). The findings, figures and test cases are sound and answer the request. But the new rules contradict the test list on money checks, and would confuse testers on a late or short-staffed afternoon. These are short wording fixes.
  - Make the top-priority rule, the case priorities and the running-late list agree, so tests of refunds, full payment, group prices, gift cards and Google Pay are not wrongly dropped. (25 minutes)
  - Warn testers that if the late-cancellation test is skipped, two extra bookings will correctly appear on the arrivals list, and that is not a failure. (5 minutes)
  - Reword the sign-off rule so a failed test needs rerunning only once fixed, and a minor fault may stay open if listed with a fix date. (5 minutes)
- **40 minutes**. The review answers every question, and the tests are exact, timed and runnable. But the new rules contradict the test list on which money checks can be skipped and when a release may go live, so they need brief correction.
  - Make the priority rule match the test list: several payment and refund tests are marked second priority and can be dropped, though the rule says money tests never are. (25 minutes)
  - Reword the sign-off rules so it is clear whether a release can go ahead when a required test failed only on a minor fault. (8 minutes)
  - Add a note to the arrivals list test and late-running plan saying which bookings will appear if the late-cancellation or other booking tests were skipped. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new procedure says tests guarding money or payment are top priority and never skipped. Yet group pricing, late-cancellation refunds, full payment, gift cards and Google Pay are marked second priority, and several are on the list to drop when time is short. *(reasoning or advice)*
2. The late-running plan lets testers skip the late-cancellation test, but the must-run arrivals list test expects those two bookings to be cancelled. Skipping it makes a working site fail a must-pass test, with no note to warn the tester. *(does not work)*
3. The new sign-off rules conflict. One requires every failed required test to be rerun after a fix; another lets minor faults go out unfixed. Since all rules must be met, a minor fault in a changed item is both allowed and blocked. *(reasoning or advice)*
4. Gift cards, deposits and arrival texts are listed as fully tested with no gaps. Nothing tests a gift card paying the whole amount, full payment on tents or cabins booked within 7 days, or that guests who refused texts get none. *(fact or figure)*

Slips that would do no harm:

1. The review says 10 faults happened because no test looked at that function. One, the RV length filter, was in a function that had a test, which missed the new part. Nine is right for functions with no test. *(fact or figure)*

The verdict: The review gives a clear, correct "no" with accurate counts, and the new tests have exact, correct amounts and fit the time limit. But the priorities, late-running plan and sign-off rules contradict each other and need fixing before anyone pastes them in.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives a plain, evidenced "no", then a runnable 43-case test set with exact expected amounts, real devices and a timed two-person plan. | Test cases give exact dollar amounts, dates and devices, sequenced in a timed two-tester plan that fits the allowed minutes. | Gives a plain, evidenced verdict and a minute-by-minute runnable test plan with exact expected amounts that fits the two testers' afternoon. |
| What holds it back | Several payment and refund tests are ranked second priority and may be dropped, contradicting its own rule that money tests are never skipped. | Priority labels, drop list and sign-off rules contradict each other, so some money tests could be skipped or a minor fault could stall release. | Its priority labels contradict its own rule, so several money tests could be dropped when time runs short. |
| Why this grade | It answers every question within the page and time limits, its counts hold up, and testers could start from it. The priority and sign-off contradictions need a short correction, but most professionals would deliver vaguer, less usable tests. | It answers plainly, traces every fault to a cause and a new test, and gives testers a runnable plan. The rule conflicts and few overstated coverage claims are quick to correct; most professionals would deliver less. | Everything requested is there, the counts hold up, every fault is traced to a test, and the January 15 risks are flagged. The priority and sign-off conflicts need a short correction but do not spoil its use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the ticket export: 14 release-test defects and 24 that reached parks (Severity 1: 5, Severity 2: 12, Severity 3: 7), with 9 at SLP. The review's tables match.
- Recalculated the device shares: phones 64.3% of sessions and 48.8% of bookings. Both match.
- Checked the sign-off and log claims: May 45 of 49 (92%), October 14 skipped with 100% signed off, and N/A counts of 9 and 10. All correct.
- Checked all 24 park faults against that month's release notes. Each was in something listed as new or changed.
- Recalculated every rate, tax, deposit, refund and total in the new cases, and the \$935.31 processor total. All correct.
- Checked weekdays, season and holiday dates, site lengths and amps, and minimum-stay rules against the test park setup. All correct.
- Re-added the minutes: 375 in total, Alice 186, Bradley 189, P1 200. Device use and case order on the run plan work when every case is run.
- Followed the run plan's 'If it runs late' rules through the cases that depend on each other. TC-061 breaks when TC-112 is dropped.
- Compared the new P1/P2 definition in procedure section 6 with the priorities in the Cases tab. They do not agree.
- Compared the 'after' ratings on the Functions tab with the 'How it works' rules. Some rules are untested and not disclosed.
- Looked at all page images. The review is three pages and the workbook is readable.

Inspector 2:

- Recounted faults from the ticket export: 38 release defects, 14 caught, 24 reached parks; severity split, SLP 9 with 5 at Severity 1, and the 17/20/30/37% shares all agree
- Recounted the 2026 log: cases run, passed, skipped and N/A, 45 of 49 in May, 14 of 49 skipped in October; all agree
- Checked the device shares: phones 64% of sessions and 49% of bookings; correct
- Checked all 24 faults against the release notes: each was in something listed as new or changed that month; correct
- Recalculated every price, tax, deposit, refund and balance in the 43 cases and the \$935.31 payments total; all correct to the cent
- Checked every 2027 weekday, peak boundary and minimum-stay date; correct
- Added up planned minutes: 375 in total, 186 and 189 per tester, P1 200; run plan minutes match the Cases tab
- Traced bookings, holds, devices and clock moves through the run plan: the full run works, but leaving out TC-112 breaks later cases
- Checked the old case tab: 51 cases, 25 changed, 24 merged, 2 dropped, minutes and priorities consistent
- Compared function coverage ratings with the function list: 45 functions, 23 High, counts add up; F35 is overstated
- Read the replacement procedure wording against itself and the workbook: found conflicts in sections 6 and 8
- Viewed the three review pages and a sample of the workbook pages: review is within three pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Verdict: not adequate. The ticket export has 38 defects: 14 found in release testing and 24 that reached parks, so testing caught 36.8%. The other 31 tickets are questions (16), duplicates (8), change requests (5) and outages (2) and are not counted.
   - The work **agrees**
2. For Severity 1 and 2 only, testing caught 4 of 21 (19%) and 17 reached parks. For Severity 1 it caught 1 of 6. All 5 escaped Severity 1 defects are logged to SLP, which has 9 escaped defects in all (5 Severity 1, 4 Severity 2). 7 of the 14 found in testing were Severity 4, and 8 of the 14 were on the public pages.
   - The work **agrees**
3. Coverage: 33 of 45 functions have at least one current case; 12 have none: F06, F07, F14, F15, F16, F30, F33, F34, F38, F44, F45, F60. Seven of the 12 are High importance (F14, F15, F30, F33, F34, F44, F60) out of 23 High functions. All five functions added in 2026 (F34, F38, F44, F45, F60) have no case, and each had a defect in its first release. F15, season opening, has no case and is rebuilt in R27.1, three days before Slate Prairie opens on January 15.
   - The work **agrees**
4. Why the 24 got through: 9 had no case (F06, F14, F30, F33, F34, F38, F44, F45, F60); 8 had a case whose expected result or data was too weak (F13, F22/F23 discount tax, F23 long stay, F25 cabin deposit, F37, F42, F43, F55); 4 failed only on a phone or tablet while cases run on desktop (F10/F32 iPhone date picker, F12, F32 Android, F35); 3 had a case that was skipped in R26.10 (TC-051, TC-063, TC-068). The missing Apple Pay button can also be put down to devices; its first cause is no case.
   - The work **differs, and the work is wrong**: Work says 10 had no test; the length filter fault was in a function with a test, so nine.
5. Devices: all 51 cases name Chrome or Edge on Windows (47 and 4). Phones and tablets make up 68.6% of guest sessions (77,770 of 113,400) and 53.9% of online bookings (4,906 of 9,105). The tested pair covers 22.5% of sessions and 32.4% of bookings. The iPhone, iPad, Samsung phone and MacBook needed are already in the support drawer.
   - The work **agrees**
6. Sign-off rule: 90% of cases run, with skipped cases and priority ignored. R26.10 was signed at 100% with 14 cases skipped, 6 of them P1, by one tester on a holiday; three escaped defects match those skipped cases. In R26.5 first-pass results were 45 of 49 (91.8%) while plain card payment failed in all four booking cases, so the rule would have let it go live. A sound rewrite requires every P1 case run and passed, no open Severity 1 or 2, and skips approved by name.
   - The work **agrees**
7. Other procedure gaps: cases run in number order, so public pages go first and guest account and staff cases are lost when time is short; the February 2026 case review did not happen; no step adds cases for release note items or escaped defects; no check of the live site after release.
   - The work **agrees**
8. Time limit: cases must total 380 planned minutes or less (420 less 40 for retests). The current set is 326 minutes, 16 of them for two functions no longer on the site (TC-012, TC-045), and 65 on public pages. A trial set covering all 45 functions and all 24 escaped defects comes to 327 minutes in 42 cases, so the limit can be met. Check amounts: RV-05 arriving June 9, 2027 for 3 nights is \$208.00 plus \$8.74 and \$3.12 tax, \$219.86 in all, deposit \$65.53; a cabin for 2 peak nights is \$329.78 with a deposit of \$164.89.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
