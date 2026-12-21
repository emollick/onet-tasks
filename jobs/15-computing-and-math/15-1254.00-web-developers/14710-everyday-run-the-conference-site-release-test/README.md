# Run the conference site release test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14710

> **O\*NET task:** Perform Web site tests according to planned schedules, or after any Web site or product revision.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The workbook that the covering note found in the folder came from the AI's own first try, which had been cut off.

| What was asked | Test a veterinary technicians' conference website before registration opens, checking pages, prices and forms, logging every defect, and deciding whether it can launch. |
|:---|:---|
| Employer (invented) | Roberts Street Association Services, Fargo, ND |
| To hand over | Completed release test workbook (Excel) with results, added cases, defect log and go/no-go |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 85 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Nakamura, conference chair, Dakota Prairie Veterinary Technicians Association  
> **To:** Sean Hanson, Roberts Street Association Services  
> **Cc:** Sophia Gardner  
> **Date:** Thursday, February 12, 2026, 3:12 p.m.  
> **Subject:** Release test before registration opens Wednesday
>
> Sean,
>
> Registration for our spring conference opens Wednesday, February 18 at 9:00 a.m. Tunde finished the 2026 changes today and the build is on staging. Our agreement says every revision gets a full release test by someone who didn't build it. Sophia tells me that's you.
>
> I need you to:
>
> 1. Run the whole test script against the new build.
> 2. Add and run your own cases for what's new this year. The script doesn't cover the group rate or the wet labs at all. Be hard on the pricing. Last spring I had to refund eleven people by hand and I won't do that again.
> 3. Log every defect so Tunde can reproduce it and fix it from the sheet without calling you. Please don't fix anything yourself. He has the build open.
> 4. Put a go or no-go for Wednesday at the top of the Test run sheet, with what has to be fixed first.
>
> The board approved the change request and the final program. Where the site differs from them, the site is wrong.
>
> Send back the one test workbook (.xlsx), filled in, by end of day tomorrow, Friday. That leaves Tunde Monday and Tuesday.
>
> Attached:
> - The staging build (zip) and Tunde's note on how to run it
> - Change request CR-2026-02
> - Final program
> - Release test workbook, with last year's run in the back
>
> Nancy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-02\_DPVTA\_website\_change\_request.docx](inputs/CR-2026-02_DPVTA_website_change_request.docx) · Word document, 38 KB
- [DPVTA\_2026\_Program\_FINAL.xlsx](inputs/DPVTA_2026_Program_FINAL.xlsx) · Excel workbook, 8 KB
- [DPVTA\_2026\_Release\_Test\_Workbook.xlsx](inputs/DPVTA_2026_Release_Test_Workbook.xlsx) · Excel workbook, 20 KB
- [Staging\_build\_2026.02.12-2\_ready.eml](inputs/Staging_build_2026.02.12-2_ready.eml) · email, 2 KB
- [dpvta-spring-ce\_staging\_2026.02.12-2.zip](inputs/dpvta-spring-ce_staging_2026.02.12-2.zip) · ZIP archive, 75 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DPVTA\_2026\_Release\_Test\_Workbook.xlsx](output/DPVTA_2026_Release_Test_Workbook.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Nancy,
>
> It's a **no-go for Wednesday** as the build stands. The test workbook is filled in, with the decision at the top of the Test run sheet. I logged 16 defects. Six are Severity 1, and any one of those blocks launch under our release rule. If Tunde clears the list below by Tuesday and it passes a retest that day, Wednesday can still go ahead.
>
> **Severity 1, fix before launch**
> - **D-01, group rate:** The 10% comes off the whole order, including labs, dinners, proceedings, students and one-day fees. Four members with four dinner tickets pay \$817.20 instead of \$834.00.
> - **D-02, non-member one day:** The regular rate charges last year's \$165, not \$175.
> - **D-03, early rates:** They end at 7:00 p.m. on March 19, not at the end of March 20. Anyone registering on the last day is overcharged.
> - **D-04, labs:** If someone ticks a lab and then switches to student or to the other day, the lab disappears from the form but is still charged. A student pays \$135 instead of \$75.
> - **D-05, email addresses:** Real addresses ending in .clinic or .info are refused, so those people can't register.
> - **D-06, dietary needs:** The form asks but never saves the answer, so the caterer would get no count.
>
> **Also before launch**
> - **D-07, calendar file:** It saves April 2025. Once someone has saved it, we can't correct it.
> - **Q-01, lab seats:** I found nothing in the build that stops a 17th person buying a seat in a 16-seat lab, and staging can't show whether the live database would. Tunde needs to answer this. If nothing stops it, you'd be refunding by hand again.
>
> The other nine defects can be open at launch if they're fixed by Friday, February 20. They include wrong details for two Saturday sessions, a broken prospectus link and a footer phone link that dials the old number.
>
> **What I ran**
>
> | | Pass | Fail | Not run |
> |---|---|---|---|
> | Test script (41 lines) | 24 | 13 | 4, live site only |
> | Added cases (24) | 10 | 13 | 1, the lab seat limit |
>
> On pricing, I checked 30,864 order combinations against the change request. Every wrong total came from D-01 or D-02. I tested the early-rate date and the leftover lab charges separately.
>
> - **Browser:** I tested in Chrome only, using test scripts, with the phone size emulated.
> - **Dates:** Test lines are dated February 13, the day this is due.
> - **Earlier copy:** A filled-in workbook with the same name was already in the output folder. I moved it out and didn't use it. These results are all from my own run.
>
> I didn't change anything in the build.
>
> Sean
>
> The file is `output/DPVTA_2026_Release_Test_Workbook.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The no-go is right and the developer can reproduce and fix every fault from the sheet. One check overlooks last year's \$165 price, but that fault is fully logged elsewhere as a must-fix, so nothing changes.
- **Nothing** (counts). Every fault I found in the site's code and pages is logged with clear steps, and the no-go is right. The leftover \$165 price is missing from one check, but it is logged as a must-fix defect.
- **Nothing**. The no-go call is right, and the faults I checked against the site's code are real and clearly explained. The leftover price missing from one check is fully logged elsewhere as a must-fix, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The check for last year's leftovers (C-09) says no 2025 prices were found. The \$165 non-member one-day rate is last year's price, as the workbook's own defect D-02 says. C-09 should list it and the two entries should cite each other. *(fact or figure)*

The verdict: A thorough, accurate release test: the no-go is right, all six serious faults are found, and the developer can reproduce each defect from the sheet. The one slip is a line saying no 2025 prices remain, though the workbook logs one elsewhere.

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
| What it does best | It tests pricing exhaustively and traces each fault to one cause, with exact steps, expected totals and code lines the developer can fix from. | It tests pricing exhaustively and traces each fault to one cause, with exact steps, amounts and line numbers the developer can fix from. | It finds every pricing and data fault, pins each to a file and line, and gives exact steps and expected totals. |
| What holds it back | The leftovers check says no 2025 prices remain, though its own defect D-02 identifies the \$165 rate as last year's price. | The leftovers check says no 2025 prices remain, although its own defect D-02 identifies the \$165 rate as last year's price. | The leftovers check says no 2025 prices remain, though its own defect D-02 identifies \$165 as last year's price. |
| Why this grade | Every script line is answered, and the pricing, deadline, lab, email and dietary faults are all caught and reproducible. The no-go is clear and correctly prioritised. The one inconsistency changes nothing, because that price fault is logged anyway. | Every script line is accounted for, the new pricing is tested far harder than usual, and hidden faults such as early rates ending 29 hours early are caught. The no-go is clear; the one slip is harmless. | Every script line is answered with real observed results, pricing is tested far harder than most testers would, and the no-go is clear. The developer can fix everything from the sheet. The only slip is a harmless cross-reference. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The no-go decision is right, and the developer can repeat and fix every fault from the sheet. The one slip is a cross-reference: the old \$165 price is already logged as must-fix, so nobody would act differently.
- **Nothing** (counts). The no-go decision is sound, and the faults I checked against the site's code are real and clearly described. The one slip, a check overlooking last year's price, changes nothing because that price is already logged as must-fix.
- **Nothing**. The no-go decision is right, and the developer can fix every fault from the sheet. One check wrongly says no old prices remain, but that \$165 price is logged elsewhere as a must-fix, so nothing changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The check for last year's leftovers (C-09) says no 2025 prices were found. The \$165 non-member one-day rate is last year's price, as the workbook's own defect D-02 says. C-09 should list it and the two entries should refer to each other. *(fact or figure)*

The verdict: A thorough, accurate release test with the right no-go decision, correct pricing checks and defects the developer can reproduce from the sheet. The one slip is a line saying no 2025 prices remain, though the workbook logs one elsewhere as a launch blocker.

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
| What it does best | Pricing is tested exhaustively, and every fault is traced to a cause, with exact steps, expected and actual totals, and code line numbers. | It finds every pricing and data fault in the build and traces each to a file and line with steps the developer can follow alone. | It finds every serious pricing and registration fault, including hidden lab charges and the time-zone deadline error, with exact steps and totals the developer can repeat. |
| What holds it back | The check for last year's leftovers says no 2025 prices remain, although its own defect list identifies the \$165 rate as one. | The last-year leftovers check says no 2025 prices were found, though its own defect D-02 reports last year's \$165 rate. | The leftovers check says no 2025 prices were found, although the workbook's own D-02 identifies last year's \$165 rate still being charged. |
| Why this grade | It runs the whole script, finds subtle overcharging and lost-data faults many testers would miss, and gives a clear no-go with a fix list. The developer can work straight from the sheet. Its one slip is harmless. | Every script line is answered, the pricing was tested hard, and the no-go call is right and clearly explained. It also catches subtle time-zone and hidden-lab charges many testers would miss. The one slip is harmless. | Every script line is answered, new features are tested hard, and the no-go call is right. The developer can fix each fault from the sheet. Most testers would miss something here; the one slip is harmless. |

<details>
<summary>1 report that did not hold when checked</summary>

- D-15 is rated Severity 2 and cleared to be open at launch. Under the workbook's own rules it is Severity 1, because people in Eastern time can't register during the last hour. The reason given, that it affects only about an hour, is not an exception in those rules.
  - Dropped: The change request names Fargo time only for early rates. Severity 2 is a reasoned, openly explained judgement, with a fix due two months before closing day.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pricing: I ran all 30,864 order mixes through js/pricing.js against my own totals from the change request. 16,686 were wrong and none were too high, exactly as X-23 reports.
- Added-case arithmetic: I reworked the expected and actual totals for X-01 to X-11 and X-14 to X-16. All are correct.
- Early deadline: I ran the form in Chrome. Mar 19 7:00 p.m. gives \$185, and 7:01 p.m. and Mar 20 give \$225, so D-03 is right.
- Closing time: 11:30 p.m. Fargo time is already closed in New York, and 12:30 a.m. Apr 18 is still open in Denver. D-15's facts are right.
- Leftover labs: switching a member with the Friday lab to student gives \$135, so D-04 is right. Dietary needs are absent from the saved record, so D-06 is right.
- Phone width: at 375 px Register is 790 px wide, both price columns start off screen, and the other six pages fit. D-13 is right.
- Program data compared with the approved program: only S2, S4 and the 12.0 CE intro differ. D-10 to D-12 are right and nothing was missed.
- File and line references, email pattern, calendar file, prospectus link, footer phone links and copyright year in the Defects sheet all match the build.
- Pass/fail counts in the message (24/13/4 and 10/13/1) match the workbook. The original script text and the 2025 sheets are unchanged.
- Searched the whole build for last year's values: found the 2025 \$165 rate in js/pricing.js, which line C-09 says isn't there.

Inspector 2:

- Wrote my own defect list from the change request, the approved program and the build before opening the work. All my defects are logged, each as its own row.
- Re-ran the 30,864-order pricing comparison: 30,864 orders, 16,686 wrong, all too low. This matches X-23 exactly.
- Recalculated most of the expected and actual totals in the R and X lines, including X-07, X-08, X-09, X-11, X-15 and X-16. All are right.
- Ran the early-rate and closing-time cases in Chromium 158 in Central, Mountain and Eastern time. Results match R-04, R-05, X-20, X-22, D-03 and D-15.
- Measured every page at 375 px wide. Register is 790 px with both price columns off screen and the other six fit, as in P-02 and D-13.
- Submitted the empty form and tabbed through it by keyboard. Nine errors are listed, focus goes to the error box, every link reaches its field and focus is visible, as in R-11 and A-03.
- Compared the program data with the approved program. Only S2, S4 and the 12.0 CE intro differ, as in C-03 and D-10 to D-12.
- Checked the file and line references I could trace in the defect sheet (pricing.js, register.js, program-data.js, HTML, CSS). All are correct.
- Checked the calendar file, prospectus PDF, footer phone links, venue map and alt text. The findings match the build.
- Compared the workbook with the original. No script wording or 2025 sheets were changed, and the dropdowns are intact.
- Counted results: script 24 pass, 13 fail, 4 not run; added cases 10, 13 and 1. The message matches the workbook.
- Searched the build for last year's content. The 2025 price of \$165 is still in js/pricing.js line 6, which contradicts line C-09.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision is NO-GO for build 2026.02.12-2. The workbook's release rule makes any open Severity 1 a no-go, and six defects meet the Severity 1 definition (wrong charge, can't register, or details lost): early deadline, non-member one-day rate, group rate base, leftover lab charge, dietary needs not saved, and newer email endings refused.
   - The work **agrees**
2. Early rates stop too soon (R-04). At ?asof=2026-03-20T12:00 a full-conference member is charged \$225 instead of \$185. The change request runs early rates through the end of March 20. pricing.js compares with new Date('2026-03-20'), which is midnight UTC, or 7 p.m. on March 19 in Fargo. March 19 at noon (\$185) and March 21 (\$225) are right.
   - The work **agrees**
3. Non-member one-day regular rate is wrong (R-03). The form charges \$165, last year's rate; the change request and the page's own rate table say \$175. The other nine type and period prices are right: early 185, 265, 75, 115, 155; regular 225, 305, 75, 135.
   - The work **agrees**
4. Group rate discounts the whole order, not just full-conference member and non-member fees (added case). Example, early period: four full members, one Friday lab, four dinners. Fees 740 + 60 + 168 = 968. Right total is 968 - 74.00 = \$894.00; the site gives 968 - 96.80 = \$871.20. Four full members and one student should be \$741.00; the site gives \$733.50. Orders with only full-conference fees are right, as are the four-person threshold and the block on combining with NEWGRAD26.
   - The work **agrees**
5. A lab stays charged after it is no longer available (R-08 or added case). Full member with the Friday lab (\$245), changed to member one-day Saturday: the checkbox disappears but the total is \$175 instead of \$115, and labFri stays true in the record. Changing to student gives \$135 instead of \$75.
   - The work **agrees**
6. Registration details and access: dietary needs never reach the saved record (R-16), although the caterer's count depends on it. Email addresses with endings over three letters, such as .clinic and .info, are refused for contact and attendees (R-12); .vet and plus signs work.
   - The work **agrees**
7. Severity 2 content and function defects: prospectus link points to the missing DPVTA-2025-Exhibitor-Prospectus.pdf while the 2026 file is in downloads (N-02, C-06, C-09); calendar file is dated April 25-26, 2025 (C-08, C-09); Program page has S2 at 9:15-10:15 and 1.0 CE instead of 9:15-10:45 and 1.5, S4 in Room 110 instead of Ballroom B, and a 12.0 CE total instead of 12.5 (C-03); footer phone link dials the old 701-555-0124 on all pages while showing 555-0142 (N-04); Register page scrolls sideways at 375 px, about 790 px wide, because of the rate table's 680 px minimum width (P-02).
   - The work **agrees**
8. Minor defects: the license number label is tied to an id that doesn't exist, so clicking it does nothing (A-02, Severity 2 or 3); Policies page footer says 2025 (N-05, C-09, Severity 3). R-18, R-19, L-01 and L-02 are LIVE ONLY and should be Not run. The staging banner, noindex tag, robots.txt and STG- references are intended and are not defects. Remaining standing lines pass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
