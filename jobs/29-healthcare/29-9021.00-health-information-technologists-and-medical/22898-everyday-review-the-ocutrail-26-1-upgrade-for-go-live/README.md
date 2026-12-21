# Review the OcuTrail 26.1 upgrade for go-live

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › everyday assignment for O\*NET task 22898

> **O\*NET task:** Evaluate and recommend upgrades or improvements to existing computerized healthcare systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 39 items in a records system upgrade against an eye clinic's actual setup, then recommend an upgrade night, what to turn on and what to fix first. |
|:---|:---|
| Employer (invented) | Sheyenne Valley Eye Associates, Fargo, ND |
| To hand over | Excel release review workbook and two-page Word recommendation |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **42 minutes**, so 95% of a person's time is saved (three judges: 41 minutes, 42 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Systems group, Tuesday March 10, 2026**
>
> Here: Jack, Dr. Washington, Martha, Isabella, Kavita, Reggie, Arjun, me (Hannah)
>
> - Printers: two people in West Fargo still not right after 25.4. Reggie has it.
> - Wahpeton move is on for April 17 to 19.
> - OcuTrail 26.1 is out, 39 items. Everybody has a favorite already. Nobody has read all of it, me included. Joe needs our upgrade date by the 27th, so we vote at the next meeting on the 24th.
>
> **Action item (you, please!): the 26.1 review**
>
> Same drill as last time. Go through the release notes against how we're actually set up and tell us what it means for us, what to turn on, and what has to be done first.
>
> What I need back:
>
> 1. The release review workbook (.xlsx), with the 26.1 Review and 26.1 To-do tabs filled in. Last time's tabs are still in there so you can see how we do it. Put names, hours and dates on the to-dos.
> 2. A recommendation for the group (.docx), two pages at most. Which upgrade night, what we turn on and what waits, what has to happen before then, and anything that costs money. Jack and Dr. Washington will read this one and probably not the workbook, so plain English.
>
> Arjun and I can find about 40 hours of setup time between the 24th and go-live. Reggie's PC work and everybody's testing are on top of that, so don't count those.
>
> In the folder: release notes, Arjun's config export from yesterday, open tickets, Reggie's PC list, Joe's email with dates and prices, the office calendar, and the workbook.
>
> Could I have both by end of day Thursday the 19th? I'd like to read them before they go out to the group.
>
> Thanks!  
> Hannah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OcuTrail\_26.1\_Release\_Notes.pdf](inputs/OcuTrail_26.1_Release_Notes.pdf) · PDF, 26 KB
- [OcuTrail\_config\_export\_2026-03-09.xlsx](inputs/OcuTrail_config_export_2026-03-09.xlsx) · Excel workbook, 18 KB
- [Office\_calendar\_Mar-May\_2026.xlsx](inputs/Office_calendar_Mar-May_2026.xlsx) · Excel workbook, 6 KB
- [RE\_26.1\_upgrade\_dates\_and\_prices.eml](inputs/RE_26.1_upgrade_dates_and_prices.eml) · email, 2 KB
- [Release\_review\_workbook.xlsx](inputs/Release_review_workbook.xlsx) · Excel workbook, 14 KB
- [open\_tickets\_2026-03-09.csv](inputs/open_tickets_2026-03-09.csv) · CSV table, 5 KB
- [workstation\_inventory.csv](inputs/workstation_inventory.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OcuTrail\_26.1\_recommendation.docx](output/OcuTrail_26.1_recommendation.docx) · Word document, 40 KB
- [Release\_review\_workbook\_26.1.xlsx](output/Release_review_workbook_26.1.xlsx) · Excel workbook, 29 KB

OcuTrail\_26.1\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OcuTrail_26.1_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OcuTrail_26.1_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hannah,
>
> The release review workbook has both 26.1 tabs filled in: all 39 items and 74 dated jobs. The recommendation for Jack and Dr. Washington is two pages.
>
> **My recommendation is Saturday, April 25.** It's the only night that works:
> - **April 11:** Wahpeton would still be on its old PCs, which 26.1 won't open on.
> - **May 2:** it falls inside month-end close.
> - **May 16:** Arjun is away.
>
> **Turn on at go-live:** the address check, glaucoma stage prompt, automatic code updates and disclosure log. Everything else optional waits or stays off. The upgrade itself adds no cost.
>
> **Before you send these out, please check:**
> - **Arjun's time.** The plan uses 38 of your 40 hours, and 33.5 are his. That includes 3.5 hours on Sunday, April 26, and I named him as the person Joe calls that night. Nobody has asked him yet.
> - **Wahpeton timing.** The last day to move our date is April 15, before the office move. I have Reggie testing the new PCs in Fargo by April 14.
> - **Billing hold.** I suggest using Larkmoor's new exam-and-injection hold and turning off Martha's own. She should confirm after testing.
> - **Audit log.** All 8 billing specialists will be able to export anyone's audit log. You and Martha should decide whether they keep that access.
>
> **Don't wait for go-live on these:**
> - **Prior auth forms.** Payers take 4 to 6 weeks, so I have the forms going in March 25.
> - **Past errors.** Some signed exams may name the wrong eye, and at least one large record export went out without its consents. The sandbox should show how many of each there are, so I scheduled that count for March 27.
>
> **What I couldn't confirm:**
> - I had no sandbox access, so nothing has been tested.
> - Setup hours are Larkmoor's estimates and leave out the drive to Jamestown.
> - The card scanners have no price yet.
> - The mail house hasn't been asked whether it can take its list by secure file transfer (SFTP).
> - The July meeting date (the 28th) is my guess.
>
> Files are in output/:
> - Release_review_workbook_26.1.xlsx
> - OcuTrail_26.1_recommendation.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 42 minutes | 3 | 1 |
| Without it | 37 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **34 minutes**. The upgrade date, feature choices, costs and two-page recommendation are sound and ready to vote on. The to-do list needs a short repair, because the upgrade cannot be undone and a few checks are missing or out of order.
  - Add a dated job, with named testers, to try the three rebuilt note templates on the new version after the test copy is refreshed and before April 25. (12 minutes)
  - Reorder the to-do dates so setup comes before testing for the address check, code loading and disclosure log, and the billing hold comparison comes before Martha's decision. (10 minutes)
  - Add missing jobs with owners and dates: record quality rates before the upgrade, trial controlled prescriptions, compare old and new reports, and remove billing's audit access if decided. (12 minutes)
- **37 minutes** (counts). The upgrade date, feature choices, costs and two-page recommendation are sound and ready for the vote. The job list needs a short repair because some safety tests are missing or scheduled before their setup, and the upgrade cannot be undone.
  - Add a dated job for each template owner to try the rebuilt note templates on the new version after the April 20 test-copy refresh, before the irreversible upgrade. (12 minutes)
  - Reorder the to-do dates so the billing-hold comparison and the address, code-loading and disclosure log setups come before the tests and decision relying on them. (12 minutes)
  - Add named, dated jobs for the trial controlled prescriptions, old-versus-new report comparison, and recording quality rates before the upgrade. (10 minutes)
  - Add a job to remove the eight billing staff's access to the audit log before go-live, if Hannah decides they should not keep it. (3 minutes)
- **50 minutes**. The upgrade date, choices, costs and hours are sound and ready for the vote. The to-do list needs a short repair, because some important checks are unscheduled or due before they can be done, and the upgrade cannot be undone.
  - Schedule a trial of the three rebuilt note templates on the new version, with names and dates, ideally before the April 15 go-or-no-go check. (20 minutes)
  - Reorder the April due dates so setup and the billing-hold comparison come before the tests and Martha's decision that depend on them. (15 minutes)
  - Add to-do lines for promised steps nobody is assigned: trial controlled prescriptions, old-versus-new report comparison, recording quality rates beforehand, and removing billing's audit access if refused. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Note templates are fixed in the live system, but the test copy dates from March 14 and a refresh is requested only around April 20. The April 10 tests and April 15 go-or-no-go check cannot cover them on the new version, and no later retest is scheduled. *(reasoning or advice)*
2. Several tests and one decision are due before the work they depend on. Martha must choose between two billing holds by April 10, but the comparison is due April 13. The address, code-loading and disclosure log tests also come before their setup. *(reasoning or advice)*
3. Some promised tests have no job, owner or date: a trial controlled prescription by each prescriber, old-versus-new report comparison, the visit summary check, and noting quality rates before the upgrade. Those earlier rates are recalculated at the upgrade, so they must be recorded first. *(missing)*

Slips that would do no harm:

1. The to-do list tells Kavita and Isabella to run tests for appointment colors and side-by-side eye scans, but the review tab has no test written for either. The tests should be written or the numbers removed. *(missing)*
2. Hannah is to decide by April 10 whether eight billing staff keep access to the audit log, but no job has anyone remove that access if the answer is no. *(missing)*

The verdict: The upgrade date, feature choices, costs and setup hours are right, and the two-page recommendation is clear. The testing schedule is the weak part: rebuilt note templates cannot be tried on the new version before the go-or-no-go date, and some tests precede their setup.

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
| What it does best | It checks all 39 release items against the practice's real setup and turns them into a sound date, owned jobs and a plain two-page recommendation. | It checks all 39 release items against the practice's real setup and turns them into a sound date, a short feature list and owned jobs. | It checks all 39 release items against the practice's real setup and gives a well-argued date, owners, hours and a plain two-page recommendation. |
| What holds it back | Some tests are due before their setup, and the rebuilt note templates get no scheduled test on the new version before go-live. | The testing schedule is loose: some tests fall before their setup, and the rebuilt note templates have no firm retest on the new version. | Test timing is off: rebuilt note templates are never firmly scheduled for testing on the new version, and some tests fall before their setup. |
| Why this grade | The upgrade night is right, the hours fit, and hidden traps such as lost record-release rights and outdated PCs are caught. The test-date clashes are real, but Hannah can fix them by moving a few dates. | The date, costs, hours and hidden risks match the source files, and the two-page memo is plain enough to vote on. The testing dates need an hour's tidying, but most professionals would miss more than this does. | The upgrade night, features, costs and nearly all hidden risks are right and fit the 40 hours. The test schedule needs some dates moved and a few jobs added, which Hannah could fix before the vote. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **41 minutes**. The recommended date, choices and costs are sound and clearly explained. But the upgrade cannot be undone, and the job list never tests heavily used rebuilt note forms on the new version. A few dates also run backwards.
  - Add a dated test of the rebuilt and corrected note templates on the new version before the April 15 decision, moving the test-copy refresh and last rebuild earlier. (25 minutes)
  - Reorder the dates so the address check, code updates, billing hold and disclosure log are set up in the test system before staff test them. (12 minutes)
  - Add a job, with a name and date before April 25, to save the six current quality rates before the upgrade recalculates them. (4 minutes)
- **42 minutes** (counts). The date, feature choices and costs are sound and fit the office's records. But the upgrade cannot be undone, and the job list never tries the rebuilt visit notes on the new version before the final decision.
  - Ask for the second test copy before April 15, and add dated, named tests of the rebuilt and corrected note templates on the new version before that day's decision. (25 minutes)
  - Re-date the address check, automatic code, billing hold and disclosure log jobs so each is set up in the test copy before its test is due. (12 minutes)
  - Add a job for Hannah to save the six current quality rates before April 25, because the upgrade recalculates them for good. (5 minutes)
- **45 minutes**. The upgrade date, feature choices, costs and preparation list are sound. But the upgrade cannot be undone, and the job list never tests the rebuilt daily note forms on the new version and puts some tests before their setup.
  - Schedule a test of the rebuilt and corrected note templates on the new version before the April 15 ready-or-not decision, with an earlier test-copy refresh or sandbox rebuild. (25 minutes)
  - Re-date the address check, code update, billing hold and disclosure log jobs so each is set up in the test system before its test is due. (15 minutes)
  - Add a job, with an owner and a date before April 25, to save the six quality rates before the upgrade permanently recalculates them. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The rebuilt and corrected note templates are never tested on the new version. The test copy predates them, a fresh copy is only requested for about April 20, after the April 15 ready-or-not decision, and no test follows. A dated test is needed before that decision. *(reasoning or advice)*
2. Several tests are due before the setup they rely on. The address check, automatic code updates, billing hold and disclosure log are tested by April 10 to 13, but set up or compared April 13 to 17. Setup should come first. *(reasoning or advice)*
3. The review says to write down the six quality rates before and after the upgrade, but the only job is on May 8, afterward. The upgrade recalculates the rates and cannot be undone, so a job to save them before April 25 is needed. *(missing)*

Slips that would do no harm:

1. Two jobs send Kavita and Isabella to run written tests for appointment colors and side-by-side eye scans, but those test boxes are blank. Either write the tests or drop the two item numbers. *(missing)*

The verdict: The upgrade date, feature choices, costs, hours and preparation list are all correct and clearly explained. The weak spot is the testing schedule: rebuilt note templates are never tried on the new version, and some tests come before their setup.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It checks all 39 release items against the practice's real setup and catches nearly every hidden problem, with named, dated jobs within the 40 hours. | It checks all 39 release items against the practice's real setup and turns them into a correct upgrade date, owners, hours and deadlines. | It checks all 39 release items against the practice's real setup and turns them into a sound date, priorities and a costed, dated job list. |
| What holds it back | Some test dates fall before the setup they need, and the rebuilt note templates have no scheduled test on the new version. | Some sandbox testing is out of order: rebuilt note templates are never tested on 26.1, and several tests fall before their setup. | Testing is out of order: rebuilt note templates are never tested on the new version, and several tests fall due before their setup. |
| Why this grade | The upgrade date is right, the two-page recommendation is plain and usable, and it finds problems most people would miss. The scheduling slips are real, but a few date changes and added jobs would fix them. | The date, features, costs and preparation are right and fit the 40 hours. It catches easily missed traps, such as the Wahpeton camera. The testing-order gaps are real but can be fixed by changing a few dates. | It picks the right night, catches nearly every hidden problem, stays within the hours and explains it plainly in two pages. The testing dates need reordering, which Hannah could fix quickly before sending it out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Go-live night: worked all four dates against the calendar, PC list, house rules and the 10-day move rule. April 25 is the only clean night and the April 15 cut-off is right.
- PCs: recounted the inventory. 78 run OcuTrail and 17 are not ready (9 Wahpeton, 4 West Fargo, 3 Jamestown, 1 Fargo). Matches.
- Templates: 3 version 1 templates in use, 5 active used templates hiding IOP fields. Matches the config export.
- Prescribers, devices and reports: 6 on Authenticator 2, 2 active devices on old agents, 5 live reports with retired fields, 2 email recipients with no login. All match.
- Hours: re-added the To-do tab. 38 in total, 33.5 Arjun, 4.5 Hannah, 2 left over. Formulas and displayed values are right.
- Costs: \$2,520, \$8,940 and \$23,244 a year recalculated and correct.
- Coverage: all 39 items have rows, there are 74 dated jobs, the earlier tabs are unchanged, and the Word document is two pages and readable.
- Sandbox tests: traced each test on the Review tab to a dated job on the To-do tab. Found gaps in order and coverage.

Inspector 2:

- Upgrade night: checked all four dates against Joe's email, the calendar and the house rules. April 25 is the only night that fits, and April 15 is the correct last day to move it.
- PC counts: 78 PCs run OcuTrail and 17 are not ready (9 Wahpeton, 4 West Fargo, 3 Jamestown, 1 Fargo). These match the inventory.
- Templates, hidden IOP fields, devices, prescribers, retired report fields and emailed reports: recounted from the config export. All match, and the retired or inactive ones are correctly left out.
- Setup hours: re-added the To-do tab. 38 in total, 33.5 Arjun and 4.5 Hannah, split 28 / 7 / 3. The formulas are correct.
- Costs: \$2,520, \$8,940 and \$23,244 are correct.
- Coverage: all 39 items have a row, every High has an owner and a sandbox test, and the ticket references match the ticket file.
- Dates: weekdays and absences checked. PRV-13 is in Jamestown on Thursday 4/9, and Dr. Washington is enrolled before she is away.
- To-do order: compared each sandbox test date with the date of the setup job it depends on. Found conflicts.
- Recommendation: page images read. It is two pages, readable, with nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Upgrade night: Saturday April 25, 2026, booked with Joe Vargas by March 27. April 11 comes before the 9 Wahpeton Windows 10 PCs are replaced (April 17 to 19) and leaves about 2.5 weeks for prep; May 2 falls inside month-end close (April 30 to May 5); May 16 is the last night and Arjun is away May 14 to 20. April 25 meets every house rule.
   - The work **agrees**
2. Not ours: 06 (Kiosk), 15 (drivers for devices not owned), 24 (ASC Facility), 39 (Optical). Items 05 and 11 need add-ons not subscribed to: leave off, or mark as a separate decision, with cost. Messaging Plus is \$210 a month, \$2,520 a year. Listen is \$149 x 13 active providers = \$1,937 a month, \$23,244 a year, or \$745 a month, \$8,940 a year at the 5-provider minimum.
   - The work **agrees**
3. Work that stops unless prepared: 12, rebuild version 1 templates T-015, T-023, T-030 (9 h) and retire unused T-034; 08, unhide IOP fields on active version 2 templates T-008, T-012, T-020, T-033 (2 h), with T-015 handled in its rebuild; 13, agent 4.2 on D-05 Fargo biometer and D-13 Jamestown visual field (4 h), D-15 is out of service; 17, re-enroll PRV-02, 03, 05, 09, 11, 13 (3 h), PRV-14 is retired; 32, fix reports R-102, R-104, R-108, R-113, R-119 (5 h) and archive R-124 and R-127, last run in 2023.
   - The work **agrees**
4. Workstations (35): 17 PCs that run OcuTrail fall short: 9 Wahpeton (replaced in the move), 3 Jamestown (2 can take Windows 11, 1 needs the spare PC), 1 Fargo (Workup 5) and 4 West Fargo on Windows 11 22H2 that need the feature update. So 8 need work beyond the Wahpeton swap. The Fargo lens edger PC does not run OcuTrail and is left alone.
   - The work **agrees**
5. Access and privacy changes: 25, give ROI-EXPORT to HIM Manager, HIM Specialist and Front Desk Lead right at go-live, Billing Specialist stays view only; 03, the upgrade forces Block, so set it back to Warn, since Block failed in June 2023; 30, the 3-day portal note delay ends and held notes post that night, so providers must be told and shown the hold reasons; 34, R-101 (mail house, use SFTP) and R-116 (Jack, Report Reader login) go to people with no login.
   - The work **agrees**
6. Setup hours before or at go-live: needed prep is 28 h (03 1, 08 2, 12 9, 13 4, 17 3, 20 1, 25 1, 30 1, 32 5, 34 1), leaving about 12 of 40. After go-live another 6 h (07 2, 29 2, 33 1, 37 1). For 20, run only one of STD-112 and the clinic's own CE-014.
   - The work **agrees**
7. On at go-live: 01 (2 h), 09 (2 h), 21 (1 h), 26 (2 h), all asked for in tickets, total 35 h. Item 28 (3 h) also fits at 38 h and may go either way. On later: 02 (Moorhead, Wahpeton and Jamestown DS-410 scanners do not work with it), 18 (Dr. Washington decides), 19 (12 h and four to six weeks of payer enrollment, so send the forms now), 23, and 27 (wait for the 26.1.2 wrong-patient fix in June). Leave off 16: lossy at 7 years against the 10-year original-quality policy.
   - The work **agrees**
8. The two fixes do not repair the past. After go-live, run the Copied Laterality list for exams signed since 25.2 and send them to the signing providers for addenda (07), and check exports over 200 pages since 25.3 for missing consents and outside records, then send what was left out (29). Martha can stop adding the referring NPI by hand once 22 is checked.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
