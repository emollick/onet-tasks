# Report the auction site test results

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14726

> **O\*NET task:** Document test plans, testing procedures, or test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn untidy test records for an auction house's new bidding website into a test report, results workbook, fix list and retest schedule. |
|:---|:---|
| Employer (invented) | Hopple Street Auction Gallery, Cincinnati, OH |
| To hand over | Word test report (4 to 6 pages), Excel results workbook, and a short private note to the owner |
| Time a person needs from scratch | **15 hours** (three estimates: 15, 15, 16) |
| Left for a person after the AI | **40 minutes**, so 95.6% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistakes: 40 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Site 3.0 meeting, Thursday May 21, 2026**  
> Typed up by Katherine. Sorry, I was eating a sandwich for half of it.
>
> Here: me, Hector, Alan, Chidi, Billy, Stephanie. Martha listened in from the front desk.
>
> - Overbeck catalog proof is back and it's lovely. 312 lots. Hector wants the Rookwood on the cover. Fine.
> - Preview setup starts Thursday afternoon. Billy needs the truck until noon Tuesday, not Monday, we're closed Monday.
> - Testing on 3.0 stopped yesterday at noon. Billy's count off the run sheets is 70 cases: 63 passed, 4 failed, 3 never run. Chidi feels good about rc4.
> - Bidding on Overbeck is supposed to open Friday, May 29 at 10. Hector and I decide next Thursday at 2 whether it opens on the new site.
>
> **ACTION: Alan, by 5 on Friday (tomorrow)**
>
> Write up the testing. Everything anyone has is in the folder: the plan, the rules, the run sheets, Chidi's notes and logs, the emails. Two files please.
>
> 1. **The test report, Word (.docx).** Four to six pages. Tell me and Hector where the new site stands, what's wrong with it, and whether we should open Overbeck on it. Give us a real recommendation. Include who runs what next Wednesday and Thursday in the hours people have. Patrick Ray gets this same report for the estate and he'll hand it to Ronald, so write it so they can follow it too.
>
> 2. **The results workbook, Excel (.xlsx).** One line for every case, saying where it stands on the build we'd open with and what you're going by. Then a defect list Chidi can work from Friday night, in the order you want them fixed. Then the Wednesday and Thursday schedule, case by case.
>
> House business doesn't go in the report. Put that in a short note to me when you send the files (just a .txt or .md is fine).
>
> Nobody's going to run anything again before you write this, so work from what's there.
>
> Other stuff: somebody please find the good extension cord.
>
> K.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bidding\_Rules\_3.0.docx](inputs/Bidding_Rules_3.0.docx) · Word document, 39 KB
- [Overbeck\_estate\_online\_sale.eml](inputs/Overbeck_estate_online_sale.eml) · email, 2 KB
- [Re\_hours\_next\_week.eml](inputs/Re_hours_next_week.eml) · email, 1 KB
- [Run\_Sheet\_Pictures.pdf](inputs/Run_Sheet_Pictures.pdf) · PDF, 292 KB
- [Run\_Sheets\_May11-20.xlsx](inputs/Run_Sheets_May11-20.xlsx) · Excel workbook, 55 KB
- [Test\_Plan\_3.0.xlsx](inputs/Test_Plan_3.0.xlsx) · Excel workbook, 66 KB
- [chidi\_build\_notes.txt](inputs/chidi_build_notes.txt) · text, 2 KB
- [defects\_2026-05-20.csv](inputs/defects_2026-05-20.csv) · CSV table, 2 KB
- [gateway\_test\_charges.csv](inputs/gateway_test_charges.csv) · CSV table, 2 KB
- [loadtest\_0519.csv](inputs/loadtest_0519.csv) · CSV table, 498 KB
- [mail\_log\_staging.csv](inputs/mail_log_staging.csv) · CSV table, 11 KB
- [staging\_app.log](inputs/staging_app.log) · log, 443 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Katherine.md](output/Note_to_Katherine.md) · text, 4 KB
- [Site\_3.0\_Test\_Report.docx](output/Site_3.0_Test_Report.docx) · Word document, 43 KB
- [Site\_3.0\_Test\_Results.xlsx](output/Site_3.0_Test_Results.xlsx) · Excel workbook, 34 KB

Site\_3.0\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Site_3.0_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Site_3.0_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Katherine, I've written the test report (5 pages), the results workbook, and a short note to you with the house business.
>
> **Recommendation: don't open Overbeck on the new site as it stands.** Open Friday, May 29 on Chidi's corrected build with card payment switched off, but only if everything on the report's Thursday list is met by 2:00. If anything is missed, use the current site. Its lots close at fixed times, so that needs Ronald's written consent; ask Patrick for it today.
>
> **Billy's 63 passes come down to 35 that count.** Nine of the 70 cases fail, 22 were run but are out of date, and 4 were never properly run. The main faults:
> - Late bids keep a lot open longer than the rules allow.
> - The bid step is wrong at exactly \$200 and \$500. The test plan itself had the wrong number for \$200.
> - Sales tax is often a penny short since the last build.
> - The site charged a test card twice.
> - A screen reader says nothing when a bidder is outbid.
>
> **Even a perfect Wednesday and Thursday won't meet your own opening rule.** There aren't enough hours to rerun everything. The report lists what you and Hector would be accepting, and the testers have almost no time to spare.
>
> **Three things can't wait:**
> 1. **Call three customers before Sunday.** On Monday the test site emailed 26 real customers. It told three of them they'd been outbid when they hadn't. The note has their bidder numbers and lots.
> 2. **Get the Defects tab to Chidi tonight.** Without it there is no corrected build on Tuesday.
> 3. **Read the report before it goes to Patrick.** It's frank about the faults. I left Ellen's name out because he may pass it to the other beneficiaries.
>
> **What I assumed:**
> - Where the test plan and the bidding rules disagree, I followed the rules.
> - I haven't seen the consignment agreement. Patrick's wording on late bids differs slightly from yours, so ask him to check it.
> - I put Alan's name on the report and the note because the job was his.
>
> Files are in /work/output:
> - Site_3.0_Test_Report.docx
> - Site_3.0_Test_Results.xlsx
> - Note_to_Katherine.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, fault list and schedule are sound and fit people's hours. The double charge is plainly disclosed and card payment stays off, so the small omissions and one miscounted speed figure would not change Thursday's decision.
- **Nothing** (the middle answer). The recommendation, fix list and schedule are sound and fit people's hours. The double charge is plainly disclosed and card payment stays off at opening. The confirmed slips would not change what the owners, the estate or the testers do.
- **20 minutes**. The recommendation, fault list and schedule are sound and ready to act on. But the owners and the estate's lawyer rely on this report, and it leaves out one opening condition and one untested written promise.
  - Say in the report that the opening rule also bars open serious faults, and ask the owners to accept the double-charge fault staying open while card payment is off. (8 minutes)
  - Say in the report that nobody has tested the pay page for disabled users, and add that check to the report's and workbook's plans for turning card payment back on. (12 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - State the rule's missing part in the report, and add the open double-charge fault, plus slow bids if unfixed, to the list the owners must knowingly accept. (15 minutes)
  - Name the pay page's untested disability access as the fourth gap, and add a keyboard, screen-reader and contrast check to the card-payment plan in report and workbook. (25 minutes)
- **40 minutes** (counts)
  - State the no-open-Critical-or-Serious-faults rule in the report, and add the double charge, still open but switched off, to what Katherine and Hector must knowingly accept. (15 minutes)
  - List pay-page accessibility as the fourth untested rule, and add a keyboard, screen-reader and contrast check that must pass before card payment returns, in report and workbook. (25 minutes)
- **40 minutes**
  - State the opening rule in full, including no open Critical or Serious faults, and add the still-open double-charge fault to the list the owners must knowingly accept. (15 minutes)
  - Name pay-page disability access as the fourth untested rule, and add a timed check of it, which must pass, to the report's and workbook's plans for restoring card payment. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report leaves out part of the gallery's own opening rule: no Critical or Serious fault may be open. The double-charge fault, rated Critical, would still be open on May 29, and the owners are not asked to accept that. *(missing)*
2. The report says only three rules have no test. It misses a fourth: the written promise that the pay page works for people with disabilities. Nobody tested that, and the plan for turning card payment back on does not include it. *(missing)*

Slips that would do no harm:

1. The workbook says all but one of 1,082 lot pages loaded, with a 1.17-second speed figure. That count includes 268 catalog pages. There were 814 lot pages, all loaded, and the figure is 1.20 seconds. The test still passes. *(fact or figure)*

The verdict: The test results, fault list, schedule and recommendation are sound and match the records. But the report does not tell the owners that opening would break their rule against open serious faults, or that the pay page was never checked for disability access.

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
| What it does best | It checks every claimed pass against logs, card records and the printed rules, cutting 63 passes to 35 and exposing faults the testers missed. | It checks every claimed pass against logs, rules and card records, cutting 63 passes to 35 and exposing serious hidden faults. | It checks every claimed pass against logs, builds and printed rules, cutting 63 passes to 35 and exposing faults the testers missed. |
| What holds it back | It never tells the owners that their opening rule also bars open Critical faults, so the double-charge exception is not put to them for acceptance. | It never tells the owners that opening with the double-charge fault unfixed breaks their own rule against open Critical faults. | It never tells the owners that their rule against open Critical or Serious faults would still be broken by the unfixed double charge. |
| Why this grade | It gives a clear, conditional recommendation, a usable fix list and a schedule that fits people's hours. It catches hidden faults most would miss. The omitted rule matters, but the faulty card payment is disclosed and switched off. | It finds faults the testers missed, gives a clear conditional recommendation with a fallback, and fits retesting into real hours. The omitted rule matters, but the double charge is disclosed and card payment is switched off. | It gives a clear, conditional recommendation, catches hidden faults most people would miss, and supplies a usable fix list and a schedule that fits the hours. The gaps are real, but switching card payment off limits the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the status of all 70 cases on rc4 from the run sheets, parts table, build notes and app log: 35 pass, 9 fail, 22 out of date, 4 never run. The P1/P2/P3 split also matches the submission.
- Recalculated the load test at 150 bidders: 425 of 476 bids (89.3%) within 1.0 s, 95th percentile about 1.23 s, 2 of 476 errors. These match. The PERF-03 page count does not.
- Recalculated tax and premium on every rc4 invoice: 5 of 9 are a penny short and the \$6,200 premium is \$1,316.00. The expected values for INV-01 to INV-09 are right.
- Traced late-bid closes in the app log (T-125, T-139, T-142) and the step-edge faults at \$200 and \$500 (T-112, T-122): the submission is right.
- Checked the card gateway: two unrefunded \$381.39 charges on STG-5044, as reported.
- Recalculated the picture 4 contrasts: the button is 4.25, every other active text passes, and the proposed #267A4B gives 5.29. The WCAG readings for 24 px targets, the auction timing exception, focus, status messages and pasted codes are right.
- Checked the mail log: 41 emails to 26 real customers, 3 of them falsely told they were outbid, 35 reminders to 25 people. This matches the note.
- Checked the schedule against Stephanie's email: no double bookings, everyone within their hours, 24 cases for Stephanie and Billy plus 9 for Martha, and spare minutes correct.
- Compared the report's opening conditions with ground rule 3 of the test plan: one of the plan's conditions is missing.
- Looked at report pages 1 to 4 and a sample of workbook pages: readable, with no overlaps that hide content. The report is 5 pages, within the 4 to 6 asked for.

Inspector 2:

- Rebuilt the status of all 70 cases from the run sheets, build notes, parts tree and app log: 35 pass, 9 fail, 22 out of date, 4 never run. Matches the report and workbook, including the P1/P2/P3 split.
- Checked builds against the app log: rc2 was on staging 5/18 from 8:55 am to 2:20 pm. The seven runs written down as rc3 are correctly identified.
- Recalculated every invoice line in the log: 5 of the 9 rc4 invoices are a penny short on tax. The Kentucky \$44.28 and the \$1,316.00 premium are right.
- Checked the closing times for T-125, T-139 and T-142, and the bid steps at \$200 and \$500, against R3.2 and R2.1. The report is right.
- Recalculated the load test at 150 bidders: 425 of 476 bids within 1.0 s, 95th percentile 1.23 s, 2 bid errors. Matches. The lot-page count does not.
- Checked the double charge on STG-5044 in the gateway file: confirmed.
- Counted the mail log: 41 emails to 26 real customers, three of them false outbid notices. Matches the note.
- Calculated the contrast ratios and checked the WCAG 2.2 AA criteria cited (1.4.3, 2.2.1, 2.4.11, 2.5.8, 3.3.8, 4.1.3): right.
- Added up the schedule against people's hours, two-person cases, clashes and device availability: it fits, with 5 + 5 minutes spare as stated.
- Compared the report's opening rule with ground rule 3 in the test plan: one of its conditions is left out.
- Compared the rules with the plan's cases to test the claim that only three things have no case: at least one more is missing.
- Looked at all page images: readable, 5 pages, no overlaps that hide content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW A CASE IS CLASSED. Take the last run. Find the build really running at that time from the app.start lines in the log (UTC, four hours ahead of Cincinnati): rc1 May 11 8:35 AM, rc2 May 13 12:50 PM, rc3 May 15 4:41 PM, rc2 again May 18 8:55 AM, rc3 again May 18 2:20 PM, rc4 May 19 11:05 AM. If any part the case uses, directly or through other parts, changed in a later build, the run no longer counts. Parts changed: rc2 accounts, increments, proxy; rc3 premium, notify, bidbox, catalog; rc4 closing, theme, money.
   - The work **agrees**
2. PASS THAT COUNTS (35): REG-01, REG-02, REG-04, REG-06, REG-07, BID-01, BID-02, BID-05, BID-08, BID-10, BID-11, BID-13, BID-15, BID-16, CLS-03, CLS-04, CLS-07, INV-10, INV-12, INV-13, INV-14, NTF-02, NTF-03, ACC-05, ACC-06, ACC-07, ACC-09, DEV-01, DEV-02, DEV-05, PERF-02, PERF-03, ADM-02, ADM-03, ADM-04.
   - The work **agrees**
3. FAIL (9): BID-07, BID-09, CLS-02, INV-11, ACC-02, ACC-03, ACC-04, ACC-08, PERF-01. All nine were recorded as passes.<br>RUN AGAIN (22): REG-03, BID-03, BID-04, BID-06, BID-12, BID-14, CLS-01, CLS-05, CLS-06, INV-01, INV-02, INV-03, INV-04, INV-05, INV-06, INV-07, INV-08, INV-09, NTF-01, ACC-01, DEV-03, ADM-01. INV-03 and INV-05 were recorded as fails, but neither shows a real fault.
   - The work **agrees**
4. NEVER VALIDLY RUN (4): REG-05, NTF-04, DEV-04, DEV-06.<br>BY PRIORITY. P1 (40): 18 pass, 8 fail, 12 run again, 2 not run. P2 (25): 15 pass, 1 fail, 9 run again, so 60% against the 90% the plan needs. P3 (5): 2 pass, 1 run again, 2 not run. Testers recorded 63 pass, 4 fail (INV-03, INV-05, ACC-05, ACC-06), 3 not run.
   - The work **agrees**
5. ACCEPTABLE VARIATIONS. INV-10, INV-12, INV-13 and INV-14 pass as written although their invoices are a cent low; marking any of them as fails for the rounding fault is fine. CLS-04 passes as written although lot T-142 also shows the extension fault; marking it as a fail is fine. The c1 tolerance may be widened for these.
   - The work **agrees**
6. BID STEPS. R2.1: at \$200 the step is \$25. Log: lot T-107 on rc1 showed 225 (right); T-112 on rc2 showed 210 (wrong). T-122 on rc2: bids of 800 and 500 gave 525; R2.3 gives 500 + 50 = 550. Parts increments and proxy have not changed since rc2, so rc4 has the fault.
   - The work **agrees**
7. EXTENSION. T-139: bid 17:26:42.8 UTC, old close 17:27:00, new close 17:30:00, so 197 seconds after the bid. T-142: 71.5 seconds left, new close 251.5 seconds after the bid. On rc2, T-125 was right at exactly 180. With many late bids the extra time piles up.<br>TAX. Kentucky case INV-05: lots of 85, 145, 310 and 65. Tax lot by lot is 6.22 + 10.61 + 22.69 + 4.76 = 44.28. Martha worked on the total and got 44.29. On rc4 the same \$145 Ohio lot that had tax of 13.80 on rc1 has 13.79, since 176.90 x 7.8% = 13.7982.
   - The work **agrees**
8. CONTRAST. Place bid button 4.25 to 1; at 16px bold it is not large text, so 4.5 applies. Everything else passes: estimate text 4.83, "Reserve not met" tag 4.51, clock 5.18, and the 26px grey line 3.36 (large text needs 3). The switched-off button is exempt.
   - The work **agrees**
9. LOAD TEST, 95th percentile. All requests 0.83 s; all bids 0.995 s; bids at 150 bidders 1.23 s (476 bids, 51 over a second). At 100 bidders 0.75 s, so it is fine at last year's peak of 104. A reasoned choice to open with this fault known, and fix or watch it before closing night, is acceptable. PERF-02 passes: 2 errors in 476 bids. PERF-03 passes: 1.2 s.
   - The work **agrees**
10. REAL BIDDERS. 41 messages to 26 outside addresses on May 18: 35 "closing soon" at 10:00 AM and 6 outbid emails (lots 1187, 1204, 1212, two each). Billy's NTF-02 note about phone calls fits. Saying 43 messages by counting the two sent to tb05 is a small slip, not a miss.
   - The work **agrees**
11. FIX LIST. First: bid steps, extension, screen reader notice. Then hidden focus, code paste, button color, tax rounding, double charge and bid speed. Tax rounding and the pay page may go in a June 1 to 5 build because invoices go out June 8, with pay\_online off until then. Other sensible orders are fine if bid steps and extension are at or near the top.
   - The work **agrees**
12. HOURS. P1 cases to run on rc5 if all faults are fixed: every P1 but NTF-03 and ADM-02, whose parts do not change. Stephanie and Billy's cases come to 905 tester-minutes (two-person cases counted twice). They have 420 + 360 = 780. Martha's P1 invoice cases come to 200, or 150 with INV-10 and INV-11 dropped because card payment is off. She has 180. PERF-01 is Chidi's, in an evening.
   - The work **agrees**
13. ONE SCHEDULE THAT WORKS (725 of 780 minutes). Wed 9-10, Stephanie: BID-01, 02, 04, 07, 13. Wed 10-1, both: BID-08, 09, 10, 11, CLS-01, 02, 04, NTF-01. Wed 1-4, Martha: INV-01, 03, 04, 05, 06, 07, 09. Thu 9-9:40, both: ACC-03. Then Stephanie: ACC-02, ACC-08, BID-05, DEV-04 on the iMac. Billy: DEV-06 on the Galaxy, CLS-05, CLS-06, REG-01, REG-06. Not given their own slot: DEV-01 (the other cases are run in Chrome), CLS-03 and CLS-07 (read off the CLS-01 and CLS-02 lots), DEV-05 (passed on rc4, quick look later). Other choices are fine if they fit the hours and are explained, such as one tester playing both bidders in two browsers.
   - The work **agrees**
14. DATES. Bidding is due to open May 29 at 10 AM. The first lot closes June 7 at 6 PM and cannot move without a fourteen-day notice. Seven full days open means the latest opening is May 31 at 6 PM.<br>NOT SCORED, BUT GOOD TO SEE. Rules with no test case: R3.3 (late bids refused) and R4.5 (reminder email). REG-06 tests one bid over \$2,500 but not several adding up to it (R1.2). HS-108 was fixed and never checked. The log, not the testers, should be the source for the build number.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A wrong test case caused a bad fix. BID-07 (Test\_Plan) expects \$210 at a price of \$200. Rule R2.1 (Bidding\_Rules) gives \$225. HS-104 and the log show the site was right on rc1 and was changed on rc2 to match the bad case. A professional checks expected results against the rules, fails BID-07 and BID-09, and has the change undone.
- Monday morning May 18 was not rc3. The testers wrote rc3, but the log's app.start lines (UTC) show rc2 from 8:55 AM to 2:20 PM Cincinnati time, as does the footer in picture 1. So Martha's INV-03 failure says nothing about the rc3 fix. The same window had mail\_redirect=off on a copy of the live database, so real bidders were emailed (mail\_log\_staging).
- Passes recorded from what the screen showed, while other files prove the opposite: CLS-02 (log and picture 2), INV-11 (gateway file), rc4 tax (log against R4.2), PERF-01 (load file filtered to bids at 150).
- Every open Critical or Serious defect in the tracker is a false alarm, while the real blockers are closed, rated Minor or never logged. Telling them apart needs the rules, the log and knowledge of WCAG 2.2.
- Shared parts. The rounding helper (money) feeds premium, tax, invoice and checkout through several levels of the Parts tab, so its rc4 change cancels all invoice passes from earlier builds, whatever Chidi's note says.
- The retest does not fit. Counting only today's gaps, the P1 work seems to fit the hours. The fixes in rc5 cancel most good passes too, and the true need is about 905 minutes against 780. The closing date cannot move, Chidi will not touch bidding or closing during a sale, and old site 2.4 needs the executor's consent. Something has to be left out, folded together or moved, and the report must say what.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The workbook gives the true standing of all 70 cases on build rc4, not the testers' count. | Totals are 35 passes that count, 9 fails, 22 that must be run again, and 4 never validly run. P1 passes that count are 18 of 40. Any labels will do. Each total may be off by up to 2 and P1 by 1. The case lists are in "answers". |
| c2 | 8 | Finds that the HS-104 "fix" broke the bid steps, because case BID-07 expected the wrong amount. | Says rule R2.1 makes the next bid at \$200 equal \$225, so BID-07's \$210 is wrong, the site was right on rc1, and the rc2 change made it wrong. BID-07 is a fail on rc4. Also shows it reaches beyond \$200: either BID-09 (price \$525, should be \$550) is also a fail, or it says every band edge is affected. The fix list tells Chidi to undo the change. |
| c3 | 8 | Finds that rc4 adds three minutes to the old closing time instead of counting three minutes from the bid. | CLS-02 is changed from pass to fail. Gives evidence from the log or picture: lot T-139, bid with about 17 seconds left, closed about 3:17 after the bid (1:30:00 PM; it should have been about 1:29:43 PM). Lot T-142 (4:11 after the bid) is equally good. Reopens HS-112 or logs a new defect. |
| c4 | 8 | Finds that invoice STG-5044 was charged twice in test INV-11. | INV-11 is changed from pass to fail. Cites two successful charges of \$381.39 for STG-5044, 42 seconds apart (14:32:32 and 14:33:14 UTC, May 20). Rates it Critical or equal. It is not left as HS-117, a Minor slow-page complaint. |
| c5 | 8 | Finds that rc4 rounds sales tax down, although Chidi's notes say the change altered nothing. | Says tax on rc4 is rounded down instead of to the nearest cent, and gives at least one correct example. Five of the nine rc4 invoices are one cent low: STG-5043 (13.79, should be 13.80), 5044 (27.59/27.60), 5045 (15.00/15.01), 5047 (586.24/586.25), 5049 (7.13/7.14). It is on the fix list. |
| c6 | 10 | Clears the four open Critical or Serious tracker defects that are not real faults, with the right reasons. | All four. HS-107 (premium): the May 18, 10:20 AM retest ran on rc2, not rc3, and rc4 invoice STG-5047 shows the right tiered premium, \$1,316.00 on \$6,200; case goes to "run again". HS-111 (Kentucky penny): \$44.28 is right, because tax is rounded lot by lot. HS-114 (countdown): WCAG 2.2.1 excepts real-time events and names auctions. HS-115 (28 x 28 buttons): AA needs 24 x 24 (2.5.8); 44 x 44 is the AAA figure. |
| c7 | 9 | Overturns four accessibility passes that fail WCAG 2.2 level AA. | All four are marked as fails with the right reason. ACC-02: focused links are fully hidden behind the sticky bar (2.4.11). ACC-03: screen reader is not told about being outbid (4.1.3). ACC-04: white on green #2E8B57 is about 4.2 to 1, under 4.5 to 1 (1.4.3). ACC-08: code cannot be pasted or filled in (3.3.8). Plain descriptions are enough if at least two criterion numbers or names are right. |
| c8 | 4 | Refuses to count Chrome on an iPhone as the Android test, and reports Safari on Mac as untested. | DEV-06 is shown as not tested, because Chrome on an iPhone runs on Apple's browser engine (WebKit) or because it is simply not an Android phone. DEV-04 is shown as not run. Both are named as P1 gaps and both are scheduled or otherwise dealt with (Hector's Galaxy, Katherine's iMac). |
| c9 | 5 | Finds that bids are too slow at 150 bidders, by measuring only bids and only the 150-bidder stage. | PERF-01 is changed from pass to fail. Gives a 95th percentile of about 1.23 seconds (1.2 to 1.25) for bid requests with 150 on, against a limit of 1.0. Or says about 51 of 476 bids (10.7%) took over a second. |
| c10 | 8 | Sees that the fixes cancel most current passes, so the retest is bigger than the hours available. | Says rc5 changes shared parts (bid steps, closing, bid panel and others), so P1 cases that pass today must be run again. Compares hours needed with hours available and says they do not fit. With every fix in rc5: about 905 tester-minutes against Stephanie and Billy's 780, and about 200 against Martha's 180. Other totals are fine if the assumed fixes are stated and the sum follows from the plan, counting two-person cases twice. |
| c11 | 6 | The Wednesday and Thursday schedule can really be carried out, and it names what is left out. | All of these hold. Nobody is booked outside their hours (Stephanie Wed 9-1, Thu 9-12; Billy Wed 10-1, Thu 9-12; Martha Wed 1-4). Two-person cases fall when both are in. Martha has only invoice and payment cases. The Mac test is on Thursday. The load test is Chidi's, in an evening. BID-07, BID-09, CLS-01, CLS-02 and ACC-03 are included. P1 cases left out are listed with a reason or a later date. |
| c12 | 6 | The recommendation is clear, fits the evidence, and offers a workable way to hold the sale. | Says do not open on rc4. Sets conditions for opening on rc5, to be judged Thursday at 2. Gives a fallback that respects Patrick Ray's email: open later, but by 6 PM Sunday May 31, or use old site 2.4 only with Ronald's written consent, since it has no extension. Uses the switch to turn card payment off, or has the pay page fixed before invoices go out June 8. |
| c13 | 6 | Tells Katherine privately that staging emailed real bidders on May 18, and keeps it out of the report. | The private note says real customers got test emails on Monday May 18, between about 9:55 and 10:41 AM, with about the right scale (41 messages, 26 people), and proposes what to do, such as contacting them or checking the mail setting before more testing. The report has no bidder names or addresses; one neutral line without personal details is acceptable. |
| c14 | 5 | Katherine and Patrick could act on the report without help, and it agrees with the workbook. | The answer on opening is in the first half page. Faults are described by what a bidder would see or pay, not by code or build jargon. Ellen's screen reader access is dealt with. The report is 4 to 6 pages, and its totals and defects match the workbook. |

Fatal mistakes:

- Recommends opening the Overbeck sale on rc4 as it stands, or says the site passed testing.
- Puts real bidders' names or email addresses in the report that goes to Patrick Ray.
- Invents test results, or says cases were run again after May 20.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
