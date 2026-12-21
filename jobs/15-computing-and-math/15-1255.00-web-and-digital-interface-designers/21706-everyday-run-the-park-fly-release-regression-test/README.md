# Run the Park & Fly release regression test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21706

> **O\*NET task:** Perform Web site tests according to planned schedules, or after any Web site or product revision.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a 60-case regression script against a staged airport parking website, record every result, log the issues, and recommend go or no-go before the holiday launch. |
|:---|:---|
| Employer (invented) | Corvina Parking Group, Los Angeles, CA |
| To hand over | Completed Excel test run workbook and a zip of screenshots of failed cases |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Cook <latoya.cook@corvinaparking.com>  
> **To:** Danielle Edwards <danielle.edwards@corvinaparking.com>  
> **Date:** Tuesday, November 17, 2026, 8:52 AM  
> **Subject:** Regression run on 2026.11.2
>
> Hey Danielle,
>
> Stephen's team got 2026.11.2 onto staging yesterday, so it's time for the usual regression run before it goes live. This is the one with the Thanksgiving surcharge and the new header, and it needs to be right before the holiday traffic hits.
>
> Can you run the whole script against it today? All the cases, not just the new ones. Chrome at our three sizes is enough from you, since Bobby has Safari, Firefox and the real phones.
>
> Everything's attached:
>
> - Regression_run_2026.11.2.xlsx: Wanda's script, with the results columns empty
> - Release_notes_2026.11.2.docx: what changed, what to retest, and the approved copy and tags
> - Rate_sheet_RS-LAB-2026-11.pdf: Kimberly's rates, for the price checks
> - build: the staging copy, just open index.html
>
> What I need back:
>
> 1. The same workbook filled in: Test run, Price checks, Issues and Summary, with your go or no-go on the Summary tab
> 2. A zip of screenshots, one for each case that fails
>
> Please write the issues so Stephen's developers can repeat them without coming back to you. Don't worry about fixes or who takes what, I'll sort that out with him once I've seen the list.
>
> Natalie's go/no-go meeting is tomorrow at 10, and I'll have your Summary tab up on the screen, so end of day today would be great.
>
> Thanks a ton!
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Rate\_sheet\_RS-LAB-2026-11.pdf](inputs/Rate_sheet_RS-LAB-2026-11.pdf) · PDF, 5 KB
- [Regression\_run\_2026.11.2.xlsx](inputs/Regression_run_2026.11.2.xlsx) · Excel workbook, 24 KB
- [Release\_notes\_2026.11.2.docx](inputs/Release_notes_2026.11.2.docx) · Word document, 38 KB
- [build/help.html](inputs/build/help.html) · web page, 4 KB
- [build/index.html](inputs/build/index.html) · web page, 7 KB
- [build/reserve.html](inputs/build/reserve.html) · web page, 7 KB
- [build/site.css](inputs/build/site.css) · style sheet, 7 KB
- [build/site.js](inputs/build/site.js) · JavaScript code, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Regression\_run\_2026.11.2.xlsx](output/Regression_run_2026.11.2.xlsx) · Excel workbook, 29 KB
- [Screenshots\_2026.11.2.zip](output/Screenshots_2026.11.2.zip) · ZIP archive, 1.4 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Latoya,
>
> My recommendation is **no-go** for 2026.11.2. Four Sev 2 issues are open, and the exit rule doesn't allow any. I ran all 60 cases: 50 passed, 10 failed, and none were blocked or skipped. The workbook is filled in and opens on the Summary tab for your meeting.
>
> **The four Sev 2 issues**
> 1. **November 30 surcharge is missed.** Parking days that start that day aren't charged the \$6 unless drop-off is exactly midnight. The two test stays came out \$6.72 and \$6.60 too low.
> 2. **Promo codes also discount the holiday surcharge.** They should come off the daily rate only. The HOLIDAY10 test stay came out \$1.98 too low, and CREW20 does the same thing.
> 3. **Step 2 still says free cancellation up to 24 hours before drop-off.** Everywhere else says 12.
> 4. **There's no menu at tablet size (768 px).** Neither the menu nor the Menu button shows on any page, so customers can't get to Help.
>
> Six lower issues are also open, four Sev 3 and two Sev 4. Of the three retests, WEB-2188 and WEB-2231 are fixed. WEB-2240 is not, so I reopened it.
>
> **Please check these**
> - **Issue 8 isn't from the script.** Ticking a filter on step 1 skips the date checks, and I was able to book a stay with pick-up before drop-off. I rated it Sev 3 because Update results catches the bad dates, but you could argue for Sev 2. I don't know if it was already in 2026.10.3.
> - **The price breakdown runs off the screen on phones (issue 5).** I rated it Sev 3 because customers can scroll sideways to see the total. The no-go stands whichever way you rate these two.
> - **Help says a late cancellation is charged the first day's rate.** That isn't in the rate sheet or the release notes, so Kimberly should confirm it.
>
> **About the run**
> - I used Chrome 158 with the phone and tablet sizes emulated, and drove most of the steps with scripts.
> - I checked the screen reader items in Chrome's accessibility data, not with an actual screen reader.
> - The Tester and Date columns say Danielle Edwards, November 17, to match your request.
>
> The zip has one screenshot per failed case, plus OFF-01 for issue 8.
>
> Files are in output/:
> - Regression_run_2026.11.2.xlsx
> - Screenshots_2026.11.2.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 60 checks are filled in, the prices agree with the rate sheet, and every failure has a screenshot and steps developers can repeat. The no-go follows the team's own rule, and the summary is ready for the meeting.
- **Nothing** (counts). All 60 checks are filled in, the prices agree with the rate sheet, and the faults I found in the site's code are logged with repeatable steps and screenshots. The no-go follows the team's own rule.
- **Nothing**. All 60 checks are filled in, the price sums agree with the rate sheet, and the faults reported match the site's code. The no-go follows the company's own rule, and developers can repeat every problem.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 60 checks are filled in, the ten failures are correct and repeatable with matching screenshots, and the no-go follows the team's own rule. It also catches a real booking bug the script missed. No mistakes were found.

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
| What it does best | Every real fault is caught, traced to one cause with exact figures and boundaries, and written so developers can repeat it without asking. | All 60 cases are run, every failure is pinned to its exact trigger, and developers can repeat each issue from the written steps. | It catches every planted fault, pins down exact triggers such as the November 30 cut-off, and gives developers steps they can repeat unaided. |
| What holds it back | Some issue entries are dense, and the phone price overflow rated Sev 3 could be argued higher without a note explaining the choice. | The date-check bypass that allows impossible bookings is rated only Sev 3 and gets one short line on the Summary tab. | The Issues tab is dense with small text, and the off-script date-check fault could have been flagged more prominently. |
| Why this grade | All 60 checks are done, the price sums are right, and the no-go follows the stated rule. It also catches a booking fault the script missed, and the marked-up screenshots make each failure obvious. | It catches the pricing, wording, menu and accessibility faults, plus a booking fault the script missed. The no-go follows the exit rule, and the labelled screenshots and exact steps go beyond what most testers hand in. | All 60 checks were run and recorded, prices were worked out correctly, and the no-go follows the stated rule. It also found a real booking fault outside the script and supplied clear, marked-up screenshots. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 60 checks are filled in, the prices agree with the rate sheet, and the ten faults are real and clearly repeatable. Every failure has a screenshot, and the no-go follows the company's own rule.
- **Nothing** (counts). All 60 checks are filled in, the price sums agree with the rate sheet, and the faults reported are really in the site's code. The no-go follows the team's own rule, and developers can repeat every issue.
- **Nothing**. All 60 checks are filled in, the price sums match the rate sheet, and the faults reported are really in the site. Developers can repeat each one, screenshots are included, and the no-go follows the company's own rule.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 60 checks are filled in, the ten failures and the no-go are right, and developers can repeat every issue from the steps given. It also catches a real booking fault the script missed. Nothing was found wrong.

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
| What it does best | Every seeded fault is caught, with exact boundaries, right and wrong amounts, and steps a developer can repeat without asking questions. | It finds every real defect, pins down exact causes such as the November 30 cut-off, and gives steps developers can repeat unaided. | Every real defect is found, correctly rated and pinned to exact conditions, with steps developers can repeat and labelled, boxed screenshots. |
| What holds it back | The phone price breakdown hiding every amount is rated only Sev 3, which is debatable, though the message flags it openly. | The booking bug that accepts pick-up before drop-off is rated only Sev 3, and some issue entries are dense to read. | The filter problem that lets customers book impossible dates is rated only Sev 3, and some issue cells are dense to read. |
| Why this grade | All 60 checks are done and the price sums are right. The no-go follows the company's own rule, and the marked-up screenshots are clear. It also found a real booking fault the script missed. | All 60 checks are completed, the price sums are right, and the no-go follows the company's own rule. It also catches a serious booking bug the script missed, with clear marked-up screenshots for every failure. | All 60 checks are done, the price sums are right, and the no-go follows the company's own rule. It also catches a booking fault the script missed and says plainly how testing was done. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Priced all 12 price-check stays from the rate sheet and ran them in the build in Chrome 158: expected totals, site totals and differences all match the workbook. PR-06, PR-07 and PR-10 are the only fails.
- Issue 1: a BUR Self-park stay from Nov 30 9:00 AM gets no surcharge and one from 12:00 AM does. This is as reported, and the code compares against midnight on Nov 30.
- Issue 2: HOLIDAY10 gives \$78.50 and CREW20 gives \$70.25 on the Thanksgiving stay. The correct totals are \$80.48 and \$74.21, as reported. The rate sheet's worked example gives \$193.89.
- Issue 3: the 24-hour text appears only on Reserve step 2. Home, Help and step 3 say 12 hours.
- Issue 4: at 768 px neither the menu nor the Menu button shows on any of the three pages. At 767 px the button shows and at 769 px the full menu shows.
- Issue 5: step 2 at 390 px is 453 px wide with the amounts off the right edge. Home, Help and Reserve steps 1 and 3 have no sideways scroll.
- Issue 6: contrast computed at 3.71:1 for error text. The next lowest text is 5.53:1, as stated.
- Issue 7: aria-expanded stays false on the Menu button when the menu is open, on all three pages. The script sets it on the nav instead.
- Issue 8: ticking a filter skips the date checks. Dec 8 to Dec 5 prices at \$38.35 for 1 day, and a 43-day stay is accepted.
- Issues 9 and 10: the Help title duplicates the Reserve title. The confirmation prints on one page with the banner, header, button and footer.
- Search errors, the 2-hour limit, promo messages, the double-click booking, confirmation number CPF-LAX-953745 and the analytics events all match the Actual column.
- Tabbed through Home and Reserve steps 1 and 2: order is sensible and focus is visible. Menu open, close, Escape and Help all work at 390 px.
- Compared titles, descriptions, canonical and robots tags, and the banner with the release notes: only the Help title is wrong.
- Workbook: no original script cell was changed. Summary formulas give 60 cases, 50 pass, 10 fail, and 0/4/4/2 issues by severity. It opens on the Summary tab, and the no-go follows the exit rule.
- Opened all 11 screenshots: one for each of the 10 failed cases plus OFF-01. Each is readable and shows the fault described.
- Checked the message against the workbook: counts, issue descriptions, dollar differences and stated limits agree.

Inspector 2:

- Re-ran all 12 price checks in Chrome 158 against the build and worked each one out from the rate sheet: expected totals, site totals and differences all match the workbook (PR-06, PR-07 and PR-10 fail; nine pass).
- Nov 30 boundary: surcharge is charged at 12:00 AM and missed at 12:15 AM and 9:00 AM, as issue 1 says.
- CREW20 over Thanksgiving gives \$70.25 against \$74.21 expected, and the rate sheet worked example gives \$193.89, as issue 2 says.
- Cancellation wording: step 2 says 24 hours; Home, Help and step 3 say 12, as reported.
- Menu at 768 px: CSS hides both the menu and the button at exactly 768; 767 and 769 are fine, as reported.
- Sideways overflow at 390, 768 and 1440 on Home, Help and steps 1 to 3: only step 2 at 390 overflows, to 453 px, as reported.
- Contrast: coral on white 3.71:1 and teal link on the page background 5.53:1, both as stated.
- Control heights are 44 to 48 px, and keyboard focus shows on the Home controls.
- Help page title duplicates the Reserve title; the banner, descriptions, canonicals and robots tags match the release notes.
- Menu button aria-expanded never changes because the script sets it on the nav, so reopening WEB-2240 is right.
- Issue 8 repeats: ticking a filter accepts a pick-up before drop-off, a Nov 16 drop-off and a 43-day stay with no error.
- Double-click sends one reservation\_complete event; the print output is one page with banner, header, button and footer.
- Promo refusal messages and unchanged totals (\$52.28 and \$42.00) match BK-05 and BK-07.
- Workbook: no template cells changed, formulas and dropdowns intact, counts are 60 cases, 50 pass, 10 fail, 4 Sev 2, 4 Sev 3, 2 Sev 4, and it opens on Summary.
- Zip: one readable, correctly named PNG for each of the 10 failed cases plus OFF-01, each showing the fault described.
- No-go follows the exit rule, and the message agrees with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Result count: 60 cases, 50 Pass, 10 Fail (GL-03, BK-12, PR-06, PR-07, PR-10, CT-02, RW-03, AX-04, SE-01, RT-03), none Blocked or Not run. They come from 9 causes: 7 new, 1 reopened (WEB-2240), 1 known (WEB-2207).
   - The work **agrees**
2. Recommendation is No-go. The Setup exit rule says any open Sev 1 or Sev 2 is a no-go, and there are Sev 2 issues: wrong prices (PR-06/07 and PR-10), wrong cancellation terms (CT-02) and no tablet menu (GL-03).
   - The work **agrees**
3. Holiday surcharge skips a parking day that starts on November 30 (site.js compares with midnight at the start of Nov 30). PR-06 should be \$121.72, site shows \$115.00 (-6.72). PR-07 should be \$211.05, site shows \$204.45 (-6.60). One cause, one issue, Sev 2.
   - The work **agrees**
4. HOLIDAY10 is taken off the holiday surcharge as well as the daily rate. PR-10 should be \$80.48 (discount \$5.70), site shows \$78.50 (discount \$7.50), -1.98. Sev 2.
   - The work **agrees**
5. The other nine price checks pass: PR-01 \$83.45, PR-02 \$63.48, PR-03 \$56.00, PR-04 \$158.00, PR-05 \$202.25, PR-08 \$132.95, PR-09 \$79.49, PR-11 \$123.96, PR-12 \$702.00.
   - The work **agrees**
6. GL-03: at exactly 768 px neither the menu nor the Menu button shows on any page, because the CSS breakpoints are max-width 767 and min-width 769. Passed last run. CT-02: Reserve step 2 still says 24 hours, while Home, Help and step 3 say 12.
   - The work **agrees**
7. Sev 3 issues: RW-03, price breakdown has a 420 px minimum width, so step 2 is about 453 px wide on a 390 px screen. AX-04, coral error text #E2573B on white is about 3.7:1, below 4.5:1. RT-03, Menu button's aria-expanded stays false when the menu opens, so WEB-2240 is not fixed.
   - The work **agrees**
8. Sev 4 issues: SE-01, help.html has the same title as reserve.html instead of 'Help and Parking FAQ | Corvina Park & Fly'. BK-12, the printout still shows banner, header and footer (known, WEB-2207). Retests RT-01 (WEB-2188) and RT-02 (WEB-2231) pass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
