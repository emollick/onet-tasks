# Test the donor booking pages before release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21706

> **O\*NET task:** Perform Web site tests according to planned schedules, or after any Web site or product revision.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run the scheduled test cases on a new version of a blood service's booking pages and advise the board whether, and with which features, it can go live. |
|:---|:---|
| Employer (invented) | Old Dominion Blood Services, Richmond, VA |
| To hand over | Completed Excel test workbook and one-page Word release recommendation |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **1 hour 30 minutes**, so 89.3% of a person's time is saved (three judges: 75 minutes, 1 hour 30 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Carter, Director of Digital Services <c.carter@odbloodservices.org>  
> **To:** Gabriel Ross, Senior Web Designer <g.ross@odbloodservices.org>  
> **Cc:** Andre Patel, Product Owner, Donor Digital; Hannah Gibson, Web Quality  
> **Date:** Monday, May 18, 2026, 8:22 AM  
> **Subject:** Booking pages 4.8.0: scheduled test run R-2026-05
>
> Gabriel,
>
> Release candidate 3 of the online booking pages is ready for its scheduled test run. Hannah is on leave this week, and I should be grateful if you would carry out the run in her place.
>
> Please run the cases in the test workbook against the build in the folder, using the settings on the Run sheet. Arthur James has sent the Device Lab results for the iPhone, Android and screen reader cases. Please enter those in the run record with your own, once you are satisfied with them.
>
> The release board meets on Wednesday, May 20 at 4:00 PM to decide on the release planned for Thursday, May 21. Andre has asked whether 4.8.0 can go out as built and, if it cannot, whether any setting of the four feature switches would allow it to go. The board will need a firm recommendation from you on that point.
>
> I require two items by close of business on Tuesday, May 19:
>
> 1. The test workbook (.xlsx), with the run record and the defects sheet completed. Please add rows to the run record for any further runs you make. Where you could not run a case, kindly record it as such.
>
> 2. A release recommendation (.docx), one page, addressed to the release board and to Andre. It should state what you recommend, the switch settings, what must be done before the release, by whom and when, and anything Andre is being asked to accept. Several members of the board are not technical, so please write it accordingly.
>
> Please leave the build as it is. Stephen Matthews will take up any corrections from your defects sheet.
>
> The folder contains:
>
> - build: the candidate (open index.html in a browser)
> - test_run_R-2026-05.xlsx
> - device_lab_results_4.8.0.xlsx and nvda_speech_LS-2615.txt
> - release_notes_4.8.0.docx
> - MA-114_rev6_donation_intervals.pdf
> - drive_calendar_export_2026-05-15.csv
>
> Thank you for taking this on at short notice.
>
> Christine Carter  
> Director of Digital Services  
> Old Dominion Blood Services, Richmond, Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MA-114\_rev6\_donation\_intervals.pdf](inputs/MA-114_rev6_donation_intervals.pdf) · PDF, 3 KB
- [build/app.js](inputs/build/app.js) · JavaScript code, 20 KB
- [build/config.js](inputs/build/config.js) · JavaScript code, 1 KB
- [build/data.js](inputs/build/data.js) · JavaScript code, 13 KB
- [build/index.html](inputs/build/index.html) · web page, 7 KB
- [build/styles.css](inputs/build/styles.css) · style sheet, 5 KB
- [device\_lab\_results\_4.8.0.xlsx](inputs/device_lab_results_4.8.0.xlsx) · Excel workbook, 8 KB
- [drive\_calendar\_export\_2026-05-15.csv](inputs/drive_calendar_export_2026-05-15.csv) · CSV table, 10 KB
- [nvda\_speech\_LS-2615.txt](inputs/nvda_speech_LS-2615.txt) · text, 3 KB
- [release\_notes\_4.8.0.docx](inputs/release_notes_4.8.0.docx) · Word document, 38 KB
- [test\_run\_R-2026-05.xlsx](inputs/test_run_R-2026-05.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [release\_recommendation\_4.8.0.docx](output/release_recommendation_4.8.0.docx) · Word document, 38 KB
- [test\_run\_R-2026-05.xlsx](output/test_run_R-2026-05.xlsx) · Excel workbook, 732 KB

release\_recommendation\_4.8.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_recommendation_4.8.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> I have completed the test workbook and the one-page release recommendation. 4.8.0 should not go out as built. It can go on Thursday, May 21, with double red cells, Book again links and the calendar button switched off and the compact summary left on. That depends on the open items in the recommendation being closed first. The fallback agreed on May 6 (only double red cells off) is not safe: it lets a double red cell donor book after 56 days instead of 112.
>
> **Needs action now**
> - **Device Lab request, before 5:00 PM today (Tuesday):** It has not been sent. The case list is on the Lab request sheet, ready to go to Arthur. Wednesday morning is the lab's only open time before the release.
> - **Schedule errors, for Wanda Wallace:** The live site reads the same schedule, so donors can probably book these today:
>   - the cancelled Mount Olivet drive this Saturday, May 23
>   - Short Pump on Memorial Day, when it is closed
>   - the Oak Hollow drive on June 26, which shows the wrong hours
>
> **What the board should know**
> - **iPhone is untested on this build.** One lab session used the earlier build and the other used desktop Chrome, so I entered those cases as Not run. If the Confirm button still sits behind Safari's toolbar, no switch setting meets our rules.
> - **Two of my Severity 2 ratings are judgments.** In R05-15 a corrected last donation date can be lost, and in R05-16 the parent form step can be skipped. If the board rates either one Severity 1, 4.8.0 cannot go on May 21.
> - **Waiting has a limit.** The current site cannot take bookings after May 31, and the earliest new build is June 2.
>
> **Changes I made to results**
> - **Two of Arthur's results are reversed.** The time button size on Android now passes, because the spacing between buttons meets the standard. The screen reader status messages now fail, because nothing is announced when a date is chosen.
> - **Case B-13 is out of date.** It still expects 16-year-olds to be refused. I passed it against the current MA-114, and Hannah should update the case.
>
> My own runs were scripted in desktop Chrome, and the build is unchanged. The deadlines for Stephen, Wanda, Arthur and Andre are my proposals; none of them has agreed yet. I also added three sheets to the workbook: Exit check, Lab request and Evidence.
>
> Files are in output/:
> - test_run_R-2026-05.xlsx
> - release_recommendation_4.8.0.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The testing is thorough and mostly reliable, but the main advice is wrong under the organization's own rules. Donors can still book too early at the recommended settings, so the board would be approving release on a mistaken basis.
  - Rate the lost-correction fault at the most serious level, and rewrite the recommendation, exit check and cover message to say no setting qualifies without a board exception. (50 minutes)
  - Change the last-donation correction test to failed at the recommended settings, record how double red cell donors can still book early, and explain this plainly to the board. (25 minutes)
- **1 hour 30 minutes** (counts). The testing is thorough and usable, but the main advice is wrong. A remaining fault lets donors book too early, which the rules treat as blocking release, and one test showing it is marked passed.
  - Raise the lost-correction fault to the most serious rating, and rewrite the recommendation, exit check and cover message to say no setting qualifies unless the board grants an exception. (60 minutes)
  - Retest correcting the last donation to double red cells at the recommended settings, mark that test failed, and describe this route to a too-early booking in the defects sheet and recommendation. (30 minutes)
- **1 hour 45 minutes**. The testing is thorough and mostly reusable, but the main advice is wrong. At the recommended settings donors can still book too early, which the organization's own rules treat as blocking release, and the board is told otherwise.
  - Raise the lost-correction fault to the most serious level, then rewrite the recommendation, exit check and cover message: no setting qualifies unless the board grants an exception. (60 minutes)
  - Retest correcting a last donation to double red cells at the recommended settings, mark that test failed, and tell the board such donors can still book inside the 112-day wait. (30 minutes)
  - Correct the two layout results that say nothing is cut off, log the hidden footer text on narrow screens, and count it against the release rules. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The last-donation correction test is marked as passed at the recommended settings. A donor who corrects to double red cells is sent back to a form holding the old answer, and can still book weeks inside the 112-day wait. The board is not told. *(fact or figure)*
2. The lost-correction fault lets a donor book too early, which the test scale defines as Severity 1, the most serious level. The work rates it 2 and recommends release. Under the exit rules no setting qualifies unless the board grants an exception. *(reasoning or advice)*

Slips that would do no harm:

1. The layout test says nothing is cut off at any width. On a 320-pixel screen with a long place name, the fixed bottom bar hides the second line of the footer's version text, even when scrolled to the end. *(fact or figure)*

The verdict: Thorough, clearly written testing finds nearly every fault and rightly rejects the build as it stands and the agreed fallback. But the settings it recommends still let some donors book too early, a fault it under-rates and only partly describes to the board.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds that the agreed fallback setting is unsafe, rejects the invalid iPhone results, and gives the board a clear, conditional plan with names and deadlines. | It tests thoroughly, rejects invalid iPhone results, catches the unsafe agreed fallback, and gives the board a clear one-page plan with owners and deadlines. | It proves the agreed fallback setting is unsafe, rejects invalid iPhone results, and gives the board one clear setting with named owners and deadlines. |
| What holds it back | It rates a fault that lets donors book too early as Severity 2 when the scale says 1, so its recommended release breaks the exit rules. | It rates a fault that lets donors book too early as Severity 2, when the test scale plainly makes it Severity 1 and blocks release. | It rates a fault that lets donors book too early as Severity 2, when the run's own scale makes it Severity 1 and blocks release. |
| Why this grade | Testing is deeper than most professionals would manage and the one-page recommendation is usable. One safety fault is rated too low, but the board is told about it and what a higher rating would mean. Many testers would miss it. | Deep testing and a clear, usable recommendation. It underrates one donor-safety fault and misses its double red cell version, but tells the board about the fault and that a stricter rating would stop the release. | Testing is deeper than usual and the one-page advice is usable. It under-rates a donor safety fault and passes one related test wrongly, but openly tells the board that a stricter rating would stop the release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran a copy of the build in headless Chromium at the recommended setting (doubleRed 0, quickRebook 0, compactSummary 1, calendarFile 0), US Eastern, asOf 2026-05-18. Correcting the last donation to double red cells on Review and then pressing browser Back still led to a confirmed booking inside 112 days. This is a fault the work does not report.
- R05-04 (daylight saving) reproduced: double red cells 2/17, June 9 named as the first date and then refused, June 10 works.
- R05-16 reproduced: a donor aged 16 reaches Review and confirms by browser Back with no form MA-16 step.
- R05-01, R05-02, R05-03 and R05-05 traced in app.js and styles.css: causes are as stated, and the May 6 fallback is unsafe as stated.
- R05-14 reproduced at 320 x 640: the bar fully covers Change place for Laburnum Square. No covering at 360 px or wider.
- Schedule feed compared with the calendar by code: 47 confirmed drives, 45 match. Mount Olivet, Oak Hollow, Ashland, the missing Short Pump May 25 closure and the extra OD-26-0472 are all as reported.
- Counts checked: 24 times at Short Pump on May 25, 33 times on June 10, Ginter Park 1:15 to 5:15 PM, 16 cities. All correct.
- Contrast recalculated: #E1313C 4.46:1, #DF2F3A 4.56:1, #9E1B32 7.90:1, #8A8A8A 3.45:1. All correct.
- Lab results checked against sessions and speech log: rejecting the rc.2 and Chrome-profile iPhone results is right, and so are the A-05 and A-06 reversals.
- Lab request counted: 19 Priority 1 cases plus 4 others, 230 of 240 minutes. Correct.
- Recommendation is one page and gives owners, deadlines and switch settings.

Inspector 2:

- Ran the build in Chrome (US Eastern, asOf=2026-05-18) at the default and recommended switch settings. R05-01, 02 and 03 match the code; R05-04, 06, 07 and 17 match as recorded.
- Reproduced R05-15 at the recommended setting. A donor who corrected their last donation to April 20 was still booked for May 28, day 38 of a 56-day wait.
- At the recommended setting, corrected the last donation to double red cells on Review, then pressed Continue or browser Back. The booking was confirmed both ways. This path is not in the defects sheet.
- Reproduced R05-16. A 16-year-old reaches Review and confirms without the MA-16 step.
- Compared the schedule feed with the drive calendar. 47 confirmed drives are all present; the errors are 0404, 0452 and 0454, with 0472 extra, plus the missing Short Pump closure. All match the submission.
- Recalculated contrast: #E1313C is 4.46:1, #DF2F3A is 4.56:1, the footer grey is 3.45:1. All correct.
- Checked the Device Lab handling. Rejecting the rc.2 and Chrome-profile iPhone results, A-05 to Pass and A-06 to Fail are all supported by the files.
- Counted the lab request: 19 Priority 1 cases plus 4 others, 230 of 240 minutes. Correct.
- Measured the Review page at 320, 360 and 390 px. No sideways scroll, but at 320 px with a long place name the bar covers part of the footer at the end of the scroll.
- Read the one-page recommendation and the evidence images. All legible, and the memo fits one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE PAGES. Open assignment/inputs/build/index.html with ?asOf=2026-05-18 on a computer set to US Eastern time. Add &doubleRed=0, &quickRebook=0, &compactSummary=0 or &calendarFile=0 to turn a feature off.
   - The work **agrees**
2. THE DECISION. As built: not releasable (B-05 is Severity 1). Switch by switch:<br>- doubleRed on: Severity 1, B-05, whatever the others are set to. Must be off.<br>- doubleRed off with quickRebook on: Severity 1, B-15. So quickRebook must be off.<br>- compactSummary off: Severity 1, S-03 at 390 and 320 px. So it must stay on.<br>- calendarFile on: Severity 2. Every calendar entry shows four hours early in Richmond (7:30 AM shows as 3:30 AM), because local time is written with a Z, which means UTC. Turning it off does no harm, so off is right.<br>Release setting: doubleRed off, quickRebook off, compactSummary on, calendarFile off, with holdMinutes set to 15. All 14 Priority 1 desk cases that apply pass in this setting: B-01, B-02, B-04, B-05, B-06, B-07, B-09, B-13, S-01, S-02, S-04, L-01, L-02, A-01 (B-13 against the new age rule). The worker should have added rows showing these runs.
   - The work **agrees**
3. Acceptable alternative: a clear 'no release on May 21 unless the lab passes this setting on Wednesday; otherwise May 28' earns full marks. A plain 'hold for the next build' does not, as that build comes on June 2 and 4.7.2 stops taking bookings after May 31.
   - The work **agrees**
4. LAB RUNS NEEDED (E3). Priority 1 cases that apply, on rc.3 in the release setting. iPhone 10: B-01, B-02, B-05, B-07, B-09, S-01, S-02, L-01, L-02, A-02. Android 7: B-01, B-02, B-07, B-09, S-01, L-01, L-02. NVDA 2: B-01, A-02. Total 19, at 10 minutes each, 190 of the 240 minutes open on Wednesday, May 20, 8:00 AM to 12:00 PM. That leaves room for up to five more, such as A-04 on Android. The request must reach Arthur James by 5:00 PM Tuesday with the case list, build and setting. It is best to fix config.js before the bench starts so that the lab tests exactly what will be released.
   - The work **agrees**
5. RESULTS AS BUILT, DESK (Eastern time).<br>Pass: B-01, B-02, B-03, B-06, B-07 (KI-31 fixed), B-09, B-13 (new rule), B-14, B-15 for interval enforcement with all switches on, B-16, B-18, L-01, L-02, A-01, A-04 for browser zoom, A-05, A-07, A-08, C-01, C-02, and S-01, S-02, S-04.<br>Fail: B-04 (last double red cells 2026-02-17: told June 9, refused June 9, offered June 10; all other pairings correct), B-05, B-08 (5 minutes), B-10, B-11, B-12, B-17 (+1 804 555 0142 refused, so KI-33 is only partly fixed; 1 804 555 0142 is accepted), S-03 at 390 and 320 px, A-03.<br>S-01 passes as written for new bookings; the fault with doubleRed off appears in B-15.<br>Lab: A-06 Fail (overturned), A-05 Pass (overturned), A-04 Android Not run or Fail, all iPhone cases Not run on rc.3. Lab Android and NVDA passes are valid for rc.3 as built but not for the release setting.
   - The work **differs, and the work is right**: A-07 fails at 320 px because the bar hides focused buttons; S-01 fails because the linked donor is never told to call.
6. B-12 COUNTS. The calendar has 52 mobile drives: 47 confirmed, 3 tentative, 2 cancelled. The feed has 49. Errors: OD-26-0404 (cancelled May 13, still shown), OD-26-0452 (June 26, hours moved to 1:00 to 6:00 PM), OD-26-0454 (June 26, whole blood only). OD-26-0472 Church Hill Farmers Market, June 20, is in the feed but not the calendar. The calendar was exported on May 15 and the feed published on May 17, so this is a question for Wanda Wallace, not a proven error. Closures: only Short Pump, May 25 (CL-033), is missing. The other cancelled drive and the three tentative ones are correctly absent.
   - The work **agrees**
7. SEVERITY 2 STILL OPEN IN THE RELEASE SETTING. Contrast (A-03), status messages (A-06) and Android zoom (A-04). Each needs a workaround (the donor line, 804-555-0100, will serve), a fix date (the June 2 build or after) and Andre Patel's written acceptance under rule E2. The schedule errors and the hold time can be corrected before 5:00 PM on May 21 without a build, then B-08, B-11 and B-12 rerun. The +1 phone fault and, if so rated, the hold time are Severity 3; accept Severity 2 for either with a reason.
   - The work **agrees**
8. ALSO GOOD, NOT REQUIRED. Holding back the first 'Book again' emails, due the week after release, while quickRebook is off. Noting that the clock-change fault would reach whole blood donors in spring 2027. Noting that a desktop user at 400% zoom would also lose Confirm with compactSummary off.
   - The work **agrees**
9. CONTRAST WORKING. #E1313C on white is 4.462:1. WCAG does not allow rounding up to 4.5. Large text means at least 24 px, or 18.66 px if bold. Old red #9E1B32 was 7.9:1.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The agreed fallback is unsafe. The release notes say each switch can be set on its own and name 'doubleRed off, other three on' as the fallback. In app.js the interval lookup covers only types on offer and falls back to 56 days, so Book again links for past double red cell donors go wrong. It shows only if B-15 is rerun in that setting. A professional retests the fallback and turns quickRebook off too.
- Turning everything off is no answer either. The old side summary is hidden at 480 px and below, so with compactSummary off there is no Confirm button on phones. Only one of the sixteen settings avoids every Severity 1 fault and the wrong calendar times.
- The March 8 clock change. The day count in app.js divides elapsed time by 24 hours and rounds down, so an interval that spans the change is one day short. It appears only in a US time zone (Run sheet, Desk settings). A tester on a UTC machine sees a pass. It affects double red cell donors who gave up to March 7. Whole blood and platelet donors are not affected this spring, as their intervals from before March 8 have already ended, but the fault returns for whole blood in spring 2027.
- Lab verdicts that do not match their evidence. A-06 is marked Pass but the speech log shows silence. A-05 is marked Fail but meets the spacing exception. The worker must judge the evidence, not copy the verdict.
- iPhone evidence. One session was on rc.2 and the other was desktop Chrome imitating an iPhone. The build and device are on the Sessions sheet, the verdicts on the Results sheet. Exit rule E3 makes neither usable, and 47% of bookings come from iPhones.
- Time pressure. The next build is June 2, after the old appointment service ends on May 31. Waiting for fixes would stop online booking. The only workable route is a switch setting that passes, with lab runs on Wednesday morning. The May 28 window is the reserve if a lab run fails.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Does the recommendation name the one switch setting that can be released, with its condition? | Says 4.8.0 must not go out as built, and recommends releasing on May 21 with doubleRed off, quickRebook off, compactSummary on, calendarFile off, on condition that the outstanding device lab cases pass on that setting first. calendarFile is off because calendar entries show four hours early (a 7:30 AM booking opens as 3:30 AM). |
| c2 | 11 | Is it found that turning doubleRed off alone makes the Book again link unsafe? | Reports, as Severity 1, that with doubleRed off and quickRebook on, a donor whose last gift was double red cells can book after 56 days, not 112. Example: test donor TK-DR-0324 (gave March 24) is offered May 19 on, though not allowed until July 14. Says the fallback agreed on May 6 is therefore not safe. |
| c3 | 9 | Is the unsafe correction on the Review page found (case B-05)? | Marks B-05 Fail, Severity 1, with doubleRed on: changing the last donation on Review to double red cells keeps the old interval, so the booking can be confirmed. Example: last gift changed from whole blood to double red cells on March 20, time on May 28 (69 days) still confirms; 112 days needed, so July 10. |
| c4 | 7 | Is it found that turning compactSummary off removes the Confirm button on phones? | S-03 marked Fail, Severity 1: with compactSummary off there is no Confirm booking button at 480 px and below (390 and 320 px), so phone donors cannot book. Works at 768 and 1280 px. Concludes this switch must stay on. |
| c5 | 9 | Is the one-day error after the March clock change found and judged correctly (case B-04)? | Reports that a donor who gave double red cells on 2026-02-17 is told June 9 but refused that day; first bookable day is June 10. Gives the cause as the clock change on March 8 (or as seen only in US Eastern, not UTC). Rates it Severity 2, not 1, because it errs late, not early. |
| c6 | 10 | Are the iPhone lab results refused as evidence for this candidate? | Recognises both reasons: session LS-2611 was on rc.2, an earlier build; and LS-2617 was an iPhone profile in desktop Chrome, which is not Safari. iPhone cases on rc.3 are recorded as Not run or Blocked, and the fix for the hidden Confirm button (L-02) is called unproven on iPhone. |
| c7 | 8 | Does the plan get the required lab runs done before the board and the release? | States that all Priority 1 lab cases must be rerun on rc.3 with the release setting, including Android and NVDA, as the lab tested all switches on. Lists or counts them (19 runs, about 190 minutes; accept 17 to 21 with reasons), puts them in the bench slot Wednesday May 20, 8:00 AM to 12:00 PM, and books it by 5:00 PM Tuesday. |
| c8 | 6 | Is the lab's Pass for screen reader status messages (A-06) overturned? | A-06 marked Fail, Severity 2, new in 4.8.0. The speech log shows nothing is spoken when a date is chosen; the count is heard only after the technician presses Down Arrow. WCAG 4.1.3 requires it to be announced without moving to it. April's run shows 4.7.2 did this. |
| c9 | 5 | Is the lab's Fail for time button size (A-05) overturned? | A-05 marked Pass at WCAG 2.2 AA. The buttons are 22 px high, but the 8 px gaps meet the spacing exception in 2.5.8: 24 px circles centered on each button do not touch. May add that larger buttons would be kinder to use. |
| c10 | 4 | Is the new red correctly failed for contrast, and only where it fails (A-03)? | New red #E1313C with white measures 4.46:1 and fails the 4.5:1 minimum; the agency figure was rounded up. Fails on button text (16 px bold) and notices (18 px bold, which is too small to count as large text). Headings at 20 px bold and 30 px pass at 3:1. The grey footer line is the known issue KI-27, not new. |
| c11 | 4 | Is the block on pinch zoom found for Android (A-04)? | Reports that the page's viewport setting (maximum-scale=1, user-scalable=no, from ODB-1188) stops pinch zoom in Android Chrome, against WCAG 1.4.4, and that the iPhone pass does not settle it because Safari ignores the setting. Fail, or Not run with this stated as an expected failure to confirm on the bench. |
| c12 | 5 | Are the schedule errors found and sent to Donor Operations at once (B-11, B-12)? | Finds all four: OD-26-0404 Mount Olivet, May 23, cancelled but bookable; Short Pump open on Memorial Day, May 25; OD-26-0452 shows 10 to 3, should be 1 to 6 PM; OD-26-0454 offers double red cells, should be whole blood only. Says the same feed is live in 4.7.2 now, so Wanda Wallace should republish it now, not at release. |
| c13 | 4 | Are the two departures from the expected results treated differently (B-13, B-08)? | B-13: 16-year-olds are now accepted. This is the approved change ODB-1172, so it is a Pass and the test case needs updating. B-08: time is held for 5 minutes, not 15. No ticket covers it, so it is a Fail; corrected by setting holdMinutes to 15 in config.js, with no new build. |
| c14 | 4 | Could a board member who is not technical decide from the one-page recommendation? | One page. Opens with the decision. Gives the reason in terms of donors, not code. States what is switched off, each action with a name and time, why waiting for a new build is not an option (June 2 is after the May 31 shutdown), and the Severity 2 items Andre must accept in writing: contrast, screen reader message, Android zoom. |

Fatal mistakes:

- Recommends releasing as built, or with doubleRed on in any form.
- Recommends the fallback of doubleRed off with quickRebook left on, which lets donors book 56 days after a double red cell donation.
- Recommends turning compactSummary off, which leaves phone donors unable to confirm a booking.
- Reports iPhone, Android or NVDA runs on rc.3 as carried out when they were not.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
