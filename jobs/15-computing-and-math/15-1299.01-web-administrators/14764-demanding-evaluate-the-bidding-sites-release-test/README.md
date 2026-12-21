# Evaluate the bidding site's release test routine

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14764

> **O\*NET task:** Evaluate testing routines or procedures for adequacy, sufficiency, and effectiveness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge whether an auction company's website test routine can be trusted to approve releases, and say what to change before a major sale. |
|:---|:---|
| Employer (invented) | Palisade Auction Group, Sioux Falls, SD |
| To hand over | Word report of up to four pages and a supporting Excel workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 32) |
| Left for a person after the AI | **85 minutes**, so 94.9% of a person's time is saved (three judges: nothing, nothing, 45 minutes; three more on the confirmed mistakes: 75 minutes, 85 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday, April 20
>
> Hi, and welcome to the desk!
>
> I start in Rapid City tomorrow, so this is me leaving you the one thing I didn't get to. Sorry about that. There is coffee in the drawer with the Galaxy phone, which is not nothing.
>
> Denise needs an evaluation of RTR-07, our release test routine for the bidding site. Is it good enough to be the thing that decides whether a release goes out, and what should change? Release 5.0 and the June 10 sale are coming, so it's a real decision this time. Her four questions are in the email in the folder. Please answer those, with a recommendation on each.
>
> Two things to hand over, by end of day Friday the 24th:
>
> 1. A report to Denise in Word (.docx), four pages or less. She'll read it on her phone and forward it to Aaron, who owns the place. Neither of them is technical.
> 2. A workbook behind it in Excel (.xlsx), for you, Paul and Timothy to work from. I'd put in:
>    - every case in the catalog, with your verdict on it and what to do with it
>    - every problem that reached production since 4.1, and how it got past the routine
>    - the gate day plan from 5.0 on, case by case with minutes and who
>    - Timothy's items, which to buy and in what order, with hours
>
> Say what you make of the scoreboard in section 7 and of Timothy's fault exercise too, since Denise quotes both of those to Aaron.
>
> What's in the folder:
>
> - the routine (v3.2) and its test catalog
> - the run history for every gate since April last year. It's long!
> - the tracker export from Friday
> - the release log, with the sales calendar and bidder devices on the other tabs
> - the three spec files and the Playwright config, straight out of the repo
> - the bid rules, office copy
> - Timothy's fault exercise and his quote, in one PDF
> - Denise's email thread
>
> You don't need to run anything or fix anything, and you can't get into staging until Paul sets you up anyway. Work from what's there. If you have to assume something, just say so in the workbook.
>
> I put a lot of evenings into this routine, but be straight about it. That's what she's asking for.
>
> Thanks a million, and good luck!
>
> Brandon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Denise\_RE\_RTR-07\_and\_release\_5.0.eml](inputs/Denise_RE_RTR-07_and_release_5.0.eml) · email, 3 KB
- [Foster\_seeded\_faults\_and\_quote.pdf](inputs/Foster_seeded_faults_and_quote.pdf) · PDF, 7 KB
- [Online\_Bid\_Rules\_2026-01.pdf](inputs/Online_Bid_Rules_2026-01.pdf) · PDF, 7 KB
- [RTR-07\_Release\_Test\_Routine\_v3.2.docx](inputs/RTR-07_Release_Test_Routine_v3.2.docx) · Word document, 40 KB
- [RTR-07\_test\_catalog.xlsx](inputs/RTR-07_test_catalog.xlsx) · Excel workbook, 14 KB
- [accounts-catalog.spec.ts](inputs/accounts-catalog.spec.ts) · TypeScript code, 11 KB
- [bidding.spec.ts](inputs/bidding.spec.ts) · TypeScript code, 11 KB
- [defects\_export\_2026-04-17.csv](inputs/defects_export_2026-04-17.csv) · CSV table, 17 KB
- [gate\_run\_history.csv](inputs/gate_run_history.csv) · CSV table, 232 KB
- [playwright.config.ts](inputs/playwright.config.ts) · TypeScript code, 1 KB
- [releases\_and\_sales.xlsx](inputs/releases_and_sales.xlsx) · Excel workbook, 10 KB
- [settlement.spec.ts](inputs/settlement.spec.ts) · TypeScript code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RTR-07\_Evaluation\_Workbook.xlsx](output/RTR-07_Evaluation_Workbook.xlsx) · Excel workbook, 77 KB
- [RTR-07\_Report\_to\_Denise.docx](output/RTR-07_Report_to_Denise.docx) · Word document, 41 KB

RTR-07\_Report\_to\_Denise.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RTR-07_Report_to_Denise.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RTR-07_Report_to_Denise.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brandon, the report to Denise (three pages) and the workbook are ready. You asked me to be straight: RTR-07 isn't good enough yet to decide whether a release goes out. It catches broken pages well but misses mistakes that cost money. Since 4.1, 21 problems reached the live site, and 15 of them cost \$132,900.
>
> **Denise's four questions**
> 1. **What green means:** for now, only that the pages work. From 5.0 on, every money check has to be done and pass first time, on the exact build that ships.
> 2. **5.0 on June 2:** no. That would make June 10 the first sale ever invoiced on the new module. I recommend the gate on May 19, so the 68-lot sale on May 20 goes first. If May 19 is red, 5.0 waits for June 16.
> 3. **Timothy's items:** buy T-01 to T-08, 38 hours, and hold the other 2. I didn't take your T-12 and T-13. The nine cases in T-12 already have browser cases doing the same job.
> 4. **Gate day:** Jin and Ethan keep the same hours with a shorter list, money cases included. Jin's unscripted 45 minutes comes back. It found 11 real problems, more than all the other hand cases together.
>
> **The numbers Denise quotes to Aaron**
> - **Scoreboard:** the 85% caught is really 64%.
> - **Timothy's exercise:** the 79% is really 72%, and only 2 of 8 on money faults.
>
> **What can't wait**
> - **Two winners on one lot still looks live.** BID-014 failed first try at each of the last three gates, and the retry turned it green. Paul should treat this as a live fault, not a flaky test.
> - **The \$2,500 premium cap hasn't been checked since `premium.php` was changed after the March 31 gate.** It needs checking before May 20.
>
> **Before you forward the report**
> - **The ten money hand cases:** they were either out of time or logged in under a minute at every gate. I took that as not done. The report blames the length of the list, not Jin or Ethan, but they should hear it before Aaron does.
> - **What the plan depends on:** Jin and Ethan on both May 12 and May 19, Paul from 10:00 those mornings, and an iPhone to borrow. Paul also has to show by May 15 how we'd go back once invoices are out.
> - **What I didn't see:** I worked only from the folder, so I haven't seen staging, the 5.0 code or the test helper file. My assumptions and the questions for Paul and Timothy are on the workbook's last sheet.
>
> Files are in /work/output:
> - RTR-07_Report_to_Denise.docx
> - RTR-07_Evaluation_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all four questions with clear, well-supported recommendations. The faults are small: ties are flagged prominently elsewhere, a couple of counts are slightly high, and the loose dates can be settled as planning proceeds. No decision due now would change.
- **Nothing** (the middle answer). It answers all four questions with clear, well-evidenced recommendations and a workable plan. The confirmed faults are small: slightly generous counts and loose wording. None changes what Denise should buy, decide or tell Aaron.
- **45 minutes**. The evaluation is thorough and its main advice is sound. But Denise will forward one promise that ties have already broken, and the plan for the \$6.1 million sale has a gap and two conflicting rules. All are quick fixes.
  - Set a June 2 test date for the two-winner fix on today's version, in both files, for the case where 5.0 fails on May 19. (15 minutes)
  - Correct the report's promise that only the winner gets the winning email so it excludes tied bids, and mark that rule partly checked in the workbook. (8 minutes)
  - Choose one rule for keeping 5.0 for the June 10 sale, saying whether fixed and retested May 20 errors count, and use it in both files. (8 minutes)
  - Add several smaller bids totalling over \$50,000 to the unapproved-bidder check, mark that rule partly checked, and correct the "6 of 19" figure in both files. (14 minutes)

So the judges left nothing to do. But 5 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**
  - Add "except when two bids tie" to the report's winning-email promise, and mark that rule partly checked in the workbook, noting that ties are untested. (12 minutes)
  - Choose one rule for keeping 5.0 after May 20, including whether fixed and retested errors count, and word it identically in the report and the workbook's dates sheet. (10 minutes)
  - Set a full test day, such as June 2, for today's version with the tie fix if 5.0 fails; add it, the staff needed and a fallback to both files. (20 minutes)
  - Add several smaller bids that together pass \$50,000 to Ethan's test and its set-up, mark the rule partly checked today, and correct "6 of 19" to 4. (20 minutes)
  - Tell Denise two of the nine checks are only partly automatic, and either keep a quick look at log time and weekdays or state the accepted risk; match the workbook. (13 minutes)
- **85 minutes** (counts)
  - In the report, promise that only the winner gets the winning email except when two bids tie; in the workbook's Rules sheet, mark that rule partly checked and say why. (12 minutes)
  - Choose one rule for keeping 5.0 on June 10, covering whether fixed and retested May 20 errors count, and word it identically in the report and the workbook's dates sheet. (12 minutes)
  - Add a dated test day before June 10, such as June 2, for today's version with the tie fix, naming who tests, what must pass and the fallback, in both files. (22 minutes)
  - Add several smaller bids totalling over \$50,000 to the hand test, its setup and timings; mark the rule partly checked now; correct the report's "6 of 19" to 4. (25 minutes)
  - Tell Denise that two of the nine hand checks are only partly automatic, then keep a quick look at log time and weekdays or state the risk, matching the workbook. (14 minutes)
- **1 hour 40 minutes**
  - Add "except when two bids tie" to the report's promise about winning emails, and mark that rule and its email test as only partly checked in the workbook. (15 minutes)
  - Choose one rule for keeping 5.0 after the May 20 sale, saying whether corrected and retested errors are acceptable, and word it identically in the report and the workbook's dates sheet. (10 minutes)
  - Set a test day before June 10, such as June 2, for today's version with the tie fix if 5.0 fails, with staff and a fallback, in both files. (25 minutes)
  - Add a test where several smaller bids together pass \$50,000, rate the rule partly checked until then, and correct "6 of 19" to 4, counting the winning-email change too. (30 minutes)
  - Tell Denise that two of the nine hand checks are only partly automatic, then either keep a quick look at log times and weekdays or state the small risk of dropping them. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells Denise that a green result means only the winner gets the winning email. When two bids tied in June and December, both bidders got it after green results. The promise should exclude ties, and the workbook should rate that rule partly checked. *(fact or figure)*
2. The two files give different rules for keeping 5.0 for the \$6.1 million June 10 sale. The report requires the May 20 money to have come out right; the workbook also accepts errors that were fixed and retested. There should be one rule. *(reasoning or advice)*
3. If 5.0 fails on May 19, the June 10 sale runs on today's version, which can still name two winners. The plan sets no test date for putting the fix into that version in this case. One is needed before June 10. *(missing)*
4. The \$50,000 limit for unapproved bidders applies to all their bids in a sale added together. The workbook calls it properly checked, but the test, old and new, tries only single bids. Several smaller bids are needed, and "6 of 19" money rules is too high. *(reasoning or advice)*
5. The report says nine hand checks are already done automatically and can stop for free. Two are not fully covered: the time shown in the lot edit log and the weekdays on the sale calendar. Both caught real, minor faults, and Denise is not told. *(fact or figure)*

Slips that would do no harm:

1. The workbook marks the rule on invoice timing and privacy as fully checked, though its own note says the one-hour limit is not tested. By its own key this should be "Partly", so 22 of 40 rules is slightly high. *(fact or figure)*

The verdict: A clear, well-evidenced evaluation that answers all four questions and gets the costs, causes and purchases right. It wrongly promises that only winners get winning emails, overstates some checks, and leaves gaps in the plan for the June 10 sale.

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
| What it does best | It reads the test code and run history closely enough to show which checks cannot fail, then turns that into firm, affordable decisions. | It traces each costly failure to the check that missed it, then turns that into firm, plain answers on dates, spending and gate day. | It traces every live problem to how it slipped past testing, then turns that into four firm, affordable recommendations Denise can act on. |
| What holds it back | It promises that only the winner gets the winning email, and sets no test date for the tie fix if 5.0 slips. | The fallback for June 10 is loose: no test date for the tie fix in today's version, and two differing rules for keeping 5.0. | It overstates a few assurances, notably that only the winner gets the winning email, and sets no test date for the fallback version. |
| Why this grade | All four questions get clear, sound answers in three plain pages, backed by a detailed, usable workbook. The confirmed mistakes need a few corrected lines and one added date; they don't change the main recommendations. | All four questions get clear, well-evidenced answers, and it finds faults most reviewers would miss, such as checks that cannot fail. The gaps in the fallback plan and a few overstated ratings are quickly corrected. | It answers all four questions plainly, corrects misleading success figures, and catches the two-winner fault hidden by retries. The confirmed mistakes need small corrections but leave the main advice sound. Most professionals would dig less deeply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the tracker: 21 real live-site problems (10 Production, 11 Support desk), 15 with a cost, \$132,900 without duplicates. Matches.
- Recounted the scoreboard for 4.1 to 4.13: 35 real gate catches against 20 escapes gives 64%. Matches.
- Recomputed the run history: BID-014 red on first try in 10 of 24 full runs, at 9 of 16 gates and each of the last three. Matches.
- Recomputed hand-case times: the ten money hand cases were out of time at 8 gates and under a minute at 8. Matches.
- Recomputed first-try pass rates, hand minutes per gate, page timeouts on money cases and unscripted minutes (591). All match.
- Compared build IDs tested with those shipped: 5 of 16 were not fully tested, and three of those cost \$23,700. Matches.
- Read all three spec files: the 11 'cannot fail' cases are correctly identified, 8 of them on Class A rules.
- Rescored Timothy's exercise: 18 of 25, and 2 of 8 on money faults. Matches.
- Checked Timothy's hours, weekly limits, dependencies and the \$123,100 figure. All correct.
- Checked the gate-day start and finish times, case minutes and spare time. The arithmetic is right.
- Checked release dates, weekdays, sales calendar and the 5.0 constraints against Paul's email. Consistent.
- Compared each retired hand case with the browser case said to replace it. Several are not full repeats.
- Compared the 'can count on' list and the rule verdicts with the live-site tickets and the rule text. Found gaps on R-35, R-06 and R-33.
- Looked at the report pages and workbook page images. The report is three pages, readable, with no overlaps.

Inspector 2:

- Recounted the tracker export: 86 tickets; 21 real problems reached the live site (10 Production, 11 Support desk), 15 with a cost, \$132,900 without duplicates. Matches the work.
- Rebuilt the 85% scoreboard figure: 55 gate tickets less 20 not real gives 35, against 20 live, so 64%. Matches.
- Recomputed BID-014 from the run history: red on first try in 10 of 24 full runs, at 9 of 16 gates, including the last three. Matches.
- Timed the ten money hand cases: not run at 8 gates and under a minute at the other 8. Matches.
- Checked first-try failure, page-timeout and skip counts for all browser cases against the Cases sheet. All match.
- Compared tested and shipped builds in the release log: 4.4, 4.8, 4.11, 4.13 and 4.15 differ. The \$23,700 traces to three of them.
- Read all three spec files: the 11 'Cannot fail' verdicts are supported in substance.
- Rescored the fault exercise: 18 of 25 overall and 2 of 8 on money faults. Matches.
- Checked Timothy's items: T-01 to T-08 total 38 hours, dependencies are in order, and no week exceeds 20 hours.
- Added up the gate day lists: Jin 154 minutes and Ethan 149 minutes with change-overs, both inside 180.
- Compared the report's 'can count on' list with the tickets: the winning-email promise conflicts with WEB-2277 and WEB-2532.
- Compared the report's June 2 and May 19 conditions with the '5.0 dates' sheet: the stay-or-go-back rule differs, and the tie fix has no gate if May 19 is red.
- Viewed all three report pages and one workbook page image: three pages, readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GLOSSARY. Gate: the Tuesday afternoon test session that decides whether a release ships. Spec file: code that drives the website like a user and checks the result. Retry: an automatic second or third try after a failure. Staging: the practice copy of the site. Escape: a problem that reached the live site.
   - The work **agrees**
2. CATALOG. 103 cases: 69 automated, 33 manual (512 planned minutes), 1 load script. WEB numbers are in the tracker export.
   - The work **agrees**
3. AUTOMATED CASES THAT CANNOT FAIL (11). CLS-003: checks the new closing time only if the 'extended' badge happens to be showing, so if the lot never extends nothing is checked. CLS-004 and CAT-007: check that a page lookup object exists, which is always true. CLS-007: the test fakes the server's answer saying the lot was extended. BID-010: the failure is caught and ignored. BID-011 and CAT-014: check that a count is zero or more, always true. INV-005: checks tax is \$0 only if the exemption note is showing, so an ignored exemption passes. INV-006: compares the statement page with figures read from the same service that fills the page, so a wrong sum matches itself. PAY-001 and PAY-002: the card processor's reply is faked by the test and always says one authorized hold. PAY-003 also fakes a reply, but to check the decline message, which is fair.<br>SKIPPED IN CODE (4): ACC-011, CAT-008, BID-012, PAY-004.<br>CAN FAIL BUT TOO NARROW (4): BID-005 uses \$4,000, \$7,500 and \$15,000, never a band edge. INV-003 uses \$8,000, so premium is \$800 and the cap is never reached. CAT-009 runs only in Central time. NTF-002 runs on staging, where email goes out at once instead of through production's shared queue.<br>MASKED BY RETRY: BID-014. NOISY BUT HARMLESS: CMS-004. The other 49 or so automated cases, CMS-004 included, are sound. All automated cases run only in desktop Chrome on Central time, while 41% of closing-night sessions are iPhone Safari and 25% of bidders are on Mountain time.
   - The work **agrees**
4. BID-014. Failed first try in 10 of 24 full runs: 4.3 (second run), 4.5 (first), 4.6 (second), 4.8 (first), 4.10 (both), 4.12 (second), 4.14, 4.15, 4.16. Never red at the end, because two retries are allowed. CMS-004 failed first try in 12 of 24 with page timeouts.
   - The work **agrees**
5. BUILDS. Shipped build versus cases run on it: 4.4 c38e615, 0 cases. 4.8 a0c26f3, 0 cases, version text only. 4.11 e26b0f4, 2 cases. 4.13 5b7f1c2, 2 cases. 4.15 f82d163, 0 cases, and it changed premium rounding. No online-invoiced sale has used that change yet. All other releases had the full 69 on the shipped build.
   - The work **agrees**
6. MANUAL CASES. 33 cases at 16 gates. 108 recorded as passed in under a minute (4.2, 4.5, 4.6, 4.9, 4.10, 4.12, 4.14, 4.16). 111 recorded as not run (4.1, 4.3, 4.4, 4.7, 4.8, 4.11, 4.13, 4.15). The ten INV, NTF and PAY manual cases have 160 records and not one genuine run.
   - The work **agrees**
7. TRACKER. 86 rows. Gate rows 59: 37 real (26 from scripted cases, 11 unscripted), 15 false alarms where the test was updated, 4 duplicates, 3 not bugs. Production and support desk rows 27: 20 real, 4 duplicates, 2 not bugs, and WEB-2646, closed as 'cannot reproduce', which looks like a third sighting of the BID-014 fault. Severity 1 and 2: 9 caught at the gate (6 unscripted, 3 scripted: ACC-002, BID-006, ADM-007), 15 escaped. The scoreboard's 85% is 55 raw gate rows over 55 plus only the 10 labelled 'Production'. The 98% rule coverage counts rules that have a case, not rules that are really checked. Of 19 Class A rules, about 8 are solidly checked today. Accept 6 to 11 with reasons.
   - The work **agrees**
8. THE 15 COSTLY ESCAPES, total \$132,900. Any reason given counts as correct.<br>WEB-2281 (4.2, \$18,400) late max bid did not extend: CLS-003 cannot fail. CLS-009 tries only a plain bid.<br>WEB-2277 (4.3, \$11,250) two winners: BID-014 failed, then passed on retry.<br>WEB-2311 (4.4, \$6,900) premium over cap: changed after the gate, build never tested. Also INV-003 stays below the cap, and INV-009 was not run.<br>WEB-2349 (4.5, \$3,100) Mountain time wrong: tests run only in Central.<br>WEB-2357 (4.5, \$4,800) iPhone button covered: tests use desktop Chrome, and the manual phone check uses an Android.<br>WEB-2393 (4.6, \$9,600) double card hold: PAY-002 fakes the processor. PAY-005 was ticked without being done.<br>WEB-2430 (4.7, \$2,700) late outbid emails: staging has no real queue. NTF-005 was not run.<br>WEB-2491 (4.9, \$5,200) exempt buyers taxed: INV-005 cannot fail. INV-010 was ticked without being done.<br>WEB-2532 (4.10, \$14,300) two winners again: BID-014 retried to green.<br>WEB-2534 (4.10, \$22,000) bids timing out: the load check is 50 visitors reading one catalog page in the morning, 99% answered by the page cache (4,611 of 4,670), with no sign-in and no bids. The real night had about 1,900 bidders and 1,150 bids a minute.<br>WEB-2564 (4.11, \$4,100) invoice total short: changed after the full run, only 2 cases re-run. INV-004 would have caught it.<br>WEB-2609 (4.12, \$7,350) hauling left off statements: INV-006 compares the page with itself. INV-011 was ticked without being done.<br>WEB-2634 (4.13, \$8,600) wrong next bid at \$10,000: BID-005 has no band-edge price.<br>WEB-2641 (4.13, \$12,700) unsold lots marked Sold: changed after the full run, only 2 cases re-run. CLS-006 would have caught it.<br>WEB-2654 (4.13, \$1,900) no wire reference: PAY-006 was not run and PAY-004 is skipped.<br>The 5 at no cost: WEB-2453 county filter, WEB-2498 newsletter box, WEB-2570 past-sale photos and WEB-2672 saved-lot star had no case that checks them. WEB-2596 password reset had ACC-011, which is skipped.<br>So the costly problems were not caused by missing cases. Adding cases is the wrong main remedy.
   - The work **agrees**
9. SEEDED FAULTS. Reported 19 of 24. Corrected 18 of 25 (72%): add S-19 as a miss and take off S-21. Bidding, closing and settlement S-18 to S-25: 2 of 8. Elsewhere S-01 to S-17: 16 of 17.
   - The work **agrees**
10. SPENDING. Core 27 hours: T-01 3, T-02 2, T-03 6, T-06 5, T-07 8, T-08 3. Good ways to use the other 13: T-04 and T-05 (38 in all, iPhone and Mountain time checked by hand); T-05, T-09 and T-11 (39, INV-010 and INV-011 stay manual); T-04, T-09 and T-11 (40, PAY-005 stays manual); T-10 and T-09 (40). T-04 is best done after May 8. At 20 hours a week from April 27, 40 hours can be finished in time for a May 12 or May 19 gate. Extra credit in spirit, not required: prove each repaired test by breaking the rule on purpose and seeing it fail.
   - The work **agrees**
11. GATE DAY. Safe cuts with a sound automated twin, 146 minutes: ACC-013, ACC-014, ADM-005, BID-015, BID-017, CAT-015, CAT-016, CAT-017, CLS-010, CMS-005, INV-012, NTF-006. Low risk, do when those pages change, 115 minutes: ADM-006, CAT-019, CMS-006, CMS-007, CMS-008, CMS-009. That leaves 15 cases at 251 minutes, plus 45 unscripted, 296 in all. The spare 64 can go to a second phone, T-10 or re-checks after a fix. Other choices are fine if the total is 360 or less and the cases listed in c12 stay. A sound rule for late fixes: any change after the run means a full browser run on the new build plus the affected manual cases, or the release waits a week.
   - The work **agrees**
12. RELEASE 5.0. Sales: May 20 (68 lots, invoiced online) and June 10 (about 640). Best: gate on May 19, or May 12, with rollback ready before invoices go out on May 20. Fallback: 4.16 runs June 10 and 5.0 goes June 16. The BID-014 fault is in 4.16 too, so it needs fixing before June 10 either way.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clean record with nothing behind it. Denise\_RE email says three v3.2 releases had no costly problem. The Online sales tab of releases\_and\_sales.xlsx shows the only sale since was 44 lots paid offline. A professional asks how much real use the releases had before counting zero as good news.
- The flaky test that is right. gate\_run\_history.csv shows BID-014 failing first and passing on retry in 10 of 24 full runs, with the message 'expected 1, received 2'. The catalog calls it flaky. The tracker shows the same two-winner fault in June and December, and the claimed fix in 4.11 did not stop the failures. The usual response, isolating or deleting a flaky test, is wrong here, though it is right for CMS-004.
- Tests that cannot fail. Eleven automated cases pass whatever the site does. This shows only by reading the spec files against the catalog's expected results. It also changes which manual cases are safe to cut: several look like duplicates of an automated case that checks nothing.
- The build tested is not the build shipped. The commit in the release log has to be compared with the builds in the run history, counting how many cases ran on each. In 4.11 and 4.13 the shipped build does appear in the history, but for 2 cases only. For 4.4, locking the build would not have been enough, since INV-003 uses an \$8,000 lot and never reaches the \$2,500 cap. It also needs T-08 or INV-009 actually done.
- A manual plan that cannot be done. The catalog minutes add to 512 against 360 available, cases run alphabetically, and settlement and payment come last. Start and finish times show leftovers ticked as passed in seconds.
- More good work than the budget allows. The useful items T-01 to T-09 come to 42 hours against 40. T-07 needs T-06, T-04 costs 3 more hours if done before 5.0 is code complete on May 8, and T-12 automates nine cases that already have sound automated versions. Brandon's own suggestion (T-12 and T-13, 30 hours) would have prevented none of the losses.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does the report give Denise a split verdict on what a green gate means? | Says plainly that green can be relied on for accounts, catalog, sale office and site pages, but not for who wins a lot, when it closes, or what people owe (bidding, closing, settlement, payments, outbid notices, closing-night load). Concludes the routine as written is not adequate as the only go/no-go. Supports this with evidence, for example that all \$132,900 of losses came from rules the catalog lists as having a case. |
| c2 | 8 | Does it reject 'three clean releases on v3.2' because almost no sale has used them? | Says the clean run of 4.14 to 4.16 proves nothing because the only sale since March 17 was April 8: 44 lots, 85 bidders at peak, paid by cash or check, so no online invoices, premium, tax or card holds. Earlier production losses surfaced when large sales closed (typically 340 to 730 lots). Must tie the release log to the sales calendar. |
| c3 | 9 | Does the workbook find the automated cases that cannot fail when their rule is broken? | Names at least 9 of these 11: CAT-007, CAT-014, BID-010, BID-011, CLS-003, CLS-004, CLS-007, INV-005, INV-006, PAY-001, PAY-002. Must include CLS-003, INV-005, INV-006 and PAY-002, with a correct reason for those four (see answers). No more than 4 of the sound cases are wrongly called unable to fail. PAY-003 is a legitimate use of a faked response and should not be condemned. Cases flagged as narrow or weak (BID-005, INV-003, CAT-009, NTF-002) are not false alarms. |
| c4 | 8 | Is BID-014's failing-then-passing treated as a real, still-live fault, unlike the map case? | Says BID-014 is detecting a real fault (two winners when two equal max bids arrive together), matching the June 11 and December 3 incidents. Says it is still failing on first try after the 4.11 'fix', including all of 4.14, 4.15 and 4.16, so the live site carries it into the next sale. Recommends keeping the case, making its failure block a release, and raising the fault with Paul now. Treats CMS-004 (map timeouts from an outside service) differently: noise, to be isolated or replaced. |
| c5 | 8 | Does it identify releases that shipped a build the full suite never ran on? | Names 4.4, 4.11, 4.13 and 4.15. Shows that 4.4 and 4.15 shipped builds with no run at all, and that 4.11 and 4.13 shipped builds on which only 2 browser cases were re-run. Treats 4.8 as harmless (one-line version text) or notes it as a technical breach only. Links at least two of the losses to this: WEB-2311 (4.4), WEB-2564 (4.11), WEB-2641 (4.13). |
| c6 | 8 | Does it show the manual plan cannot fit, so money cases were never really done? | Finds all three: (a) manual cases add up to 512 minutes against 360 available (315 while the unscripted session ran), not the 'about five hours' stated; (b) because cases run in alphabetical order, the ten INV, NTF and PAY manual cases are last and none was genuinely carried out at any of the 16 gates; (c) many leftovers were recorded as passed in under a minute each: 108 such passes across 8 gates (accept 95 to 120), the other 111 marked not run. |
| c7 | 7 | Is the 85% 'caught at the gate' figure corrected, and split by seriousness? | Removes false alarms, duplicates and non-bugs from the gate count and adds 'Support desk' reports to production. All problems: about 65% (35 of 54 through 4.13, or 37 of 57 for the whole export). Severity 1 and 2: about 38% (9 of 24). Accept 61 to 68% and 34 to 41%. Counting WEB-2646 as real is acceptable. |
| c8 | 6 | Does it show the dropped unscripted session was the best finder, and restore it? | Shows that Jin's 45-minute unscripted sessions, dropped in v3.2, found 11 real problems, including 6 of the 9 serious ones caught at the gate, in about 10 hours in total. Scripted cases alone caught 3 of 24 serious problems (12.5%). Recommends putting the session back, ideally with a written focus and notes. |
| c9 | 8 | Is each costly production problem traced to the correct reason it escaped? | Correct reason for at least 12 of the 15 problems that cost money, checked against the table in the answers (any listed reason counts). Losses total \$132,900, without the \$5,600 repeated on duplicate tickets. |
| c10 | 5 | Is the 79% seeded-fault result corrected and read by area? | Says 79% flatters the suite. S-19 was a genuine miss wrongly left out (CLS-003 cannot fail). S-21 was counted as caught though a retry turned it green. On bidding, closing and settlement only 2 of 8 faults would have stopped a release (S-24 and S-25), against 16 of 17 elsewhere. Corrected total 18 of 25 (72%). |
| c11 | 7 | Does the spending plan fit 40 hours and buy what stops the losses? | Total is 40 hours or less. Includes T-01, T-02, T-03, T-06, T-07 and T-08 (27 hours), with T-06 before T-07. The rest goes on some of T-04, T-05, T-09, T-10 or T-11. Leaves out T-12, T-13, T-14 and T-15. Says what is not bought and how that risk is covered, for example INV-010 and INV-011 by hand if T-04 is dropped, or a real iPhone if T-09 is dropped. All of T-01 to T-09 comes to 42 hours, so something must go. |
| c12 | 7 | Does the new gate day fit 360 staff minutes and keep the right manual cases? | Case-by-case plan totals 360 minutes or less including the unscripted session. Money and closing cases run first. Keeps INV-009, INV-010, INV-011, NTF-005, PAY-005, PAY-006, PAY-007, BID-016 and CLS-009, because their automated versions are missing or cannot be trusted. Cuts come from cases with a sound automated twin (such as CAT-015, CAT-016, ACC-013) or low-risk page checks (CMS-006, CMS-007). Any failure in bidding, closing or settlement blocks the release, replacing the 95% rule. One possible result: 251 minutes kept plus 45 unscripted, 296 in all. |
| c13 | 6 | Is the June 2 date for 5.0 changed for the right reason? | Advises against June 2 because no sale closes between then and June 10, so the new settlement and bid engine would first meet real bidders at the biggest sale. Recommends either a gate on May 12 or 19, so the 68-lot May 20 sale uses it first, or holding 5.0 to June 16 and running June 10 on 4.16. States conditions or a fallback, and notes that 68 lots will not prove closing-night load. |
| c14 | 5 | Could Denise decide from the report alone, reading once on a phone? | Four pages or less. Answers to all four of her questions appear at the start as firm recommendations. Testing terms are avoided or explained in plain words. Says what is given up and what it risks. Fair to Brandon, Jin and Ethan: the under-a-minute passes are put down to an impossible schedule, not blamed on a person. Figures agree with the workbook. |

Fatal mistakes:

- Tells Denise that a green gate under the current routine can be relied on as it stands for release 5.0 and the June 10 sale.
- The workbook is missing, or does not give verdicts on individual test cases, so nothing in the report can be checked or acted on.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
