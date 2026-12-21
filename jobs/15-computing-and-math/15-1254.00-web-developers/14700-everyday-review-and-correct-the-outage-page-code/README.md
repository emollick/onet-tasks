# Review and correct the outage page code

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14700

> **O\*NET task:** Evaluate code to ensure that it is valid, is properly structured, meets industry standards, and is compatible with browsers, devices, or operating systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a supplier's outage-reporting web page against the company's coding standard and browser list, correct its HTML, CSS and JavaScript, and record every finding. |
|:---|:---|
| Employer (invented) | Catoctin Potomac Energy, Washington, DC |
| To hand over | Corrected HTML, CSS and JavaScript files, and an Excel code review record |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **25 minutes**, so 97% of a person's time is saved (three judges: 21 minutes, 25 minutes, 28 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Web Release Review: notes and action item**
>
> **Date:** Tuesday, February 10, 2026, 10:00 a.m., Washington, DC  
> **Present:** Rosa Hamilton (chair), Jorge Rivera, Charlotte Rogers, Crystal Boyd, Josiah Vargas (Fenwick Row Digital)  
> **Notes by:** Yasmin Bell, yasmin.bell@catoctinpotomac.com
>
> **Item 4. Outage center page, build 0.9.3**
>
> Mr. Vargas presented the new page on which customers view current outages and report one. Ms. Boyd confirmed that the layout and wording approved on February 3 stand. Mr. Rivera noted that the code has not yet been reviewed and that the supplier has checked it only in current Chrome and Safari. Ms. Hamilton asked that it not be published until the review is complete. Publication is planned for Tuesday, February 17.
>
> **Action 4.1. Web Developer, Web Platform. Due Thursday, February 12, close of business.**
>
> Review the HTML, CSS and JavaScript of build 0.9.3 against the Web Front-End Coding Standard (WS-014) and the Browser Support Matrix (WS-014-B), and correct the code so that it can be published. Please hand over:
>
> 1. The corrected `report-outage.html`, `report-outage.css` and `report-outage.js`, under the same file names and ready to place on the static host.
> 2. The Code Review Record described in section 7 of WS-014, as an Excel workbook (.xlsx).
>
> Mr. Rivera will publish from the corrected files. The record will be sent to Mr. Vargas, whose team will carry the changes into its own source.
>
> The outage services are not open to us before publication. The supplier's handover note describes them, and a saved response from the areas feed is included.
>
> **Files attached:** the three page files, `cpe-logo.svg`, `areas-sample.json`, `handover-note.md`, WS-014 Rev. 6 and WS-014-B.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WS-014-B\_Browser\_Support\_Matrix.xlsx](inputs/WS-014-B_Browser_Support_Matrix.xlsx) · Excel workbook, 10 KB
- [WS-014\_Front-End\_Coding\_Standard\_Rev6.docx](inputs/WS-014_Front-End_Coding_Standard_Rev6.docx) · Word document, 41 KB
- [areas-sample.json](inputs/areas-sample.json) · JSON data, 5 KB
- [cpe-logo.svg](inputs/cpe-logo.svg) · drawing (SVG), 1 KB
- [handover-note.md](inputs/handover-note.md) · text, 3 KB
- [report-outage.css](inputs/report-outage.css) · style sheet, 7 KB
- [report-outage.html](inputs/report-outage.html) · web page, 6 KB
- [report-outage.js](inputs/report-outage.js) · JavaScript code, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Code-Review-Record\_outage-center\_0.9.3.xlsx](output/Code-Review-Record_outage-center_0.9.3.xlsx) · Excel workbook, 17 KB
- [report-outage.css](output/report-outage.css) · style sheet, 9 KB
- [report-outage.html](output/report-outage.html) · web page, 8 KB
- [report-outage.js](output/report-outage.js) · JavaScript code, 12 KB

report-outage.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="report-outage.html, page 1" width="300"></a>

Covering note. The graders had it too.

> I've corrected the three page files for build 0.9.3 and completed the Code Review Record. The disposition is **Accepted as corrected**: 14 Blocker, 30 Major and 16 Minor findings, all fixed.
>
> As delivered, the page would not have worked on our host. The security header blocked its scripts, so the outage list never loaded. Pressing Send report put the customer's details in the page address and sent nothing. In Firefox 115 the downed-wire warning never appeared. A report that the outage system refused still showed "Thank you. We have your report."
>
> I tested the corrected page in current Chrome only, under our security header, with your saved feed and simulated service replies. Chrome 109, Firefox 115, Safari 15.6 and the Nu Html Checker were not available to me. For those browsers I relied on published support data.
>
> **For Mr. Rivera to check before publishing on February 17**
> 1. **Links:** Storm safety, Privacy, Accessibility, Contact us and the logo all point to paths on the outages host. Unless that host redirects them, they will fail and need the main site's full address. I left them as delivered because the files don't say which is right.
> 2. **Older browsers:** open the page once on a kiosk, a storm center iPad and Firefox 115.
> 3. **Live services:** load the real outage feed, and send a test report if the outage system allows it.
> 4. **Brand font:** confirm that `brand-fonts.css` names the font "Source Sans 3".
>
> **Visible changes from the February 3 approval**
> - Amber buttons now have navy text, and the hint text is darker.
> - The report form sits below the outage panel instead of inside it.
> - The notes field has a proper label, with the examples as a hint below it.
> - On small screens, a navy bar keeps the sort buttons, and the table switches to its stacked layout at a wider width.
> - I wrote new error and failure messages. They are listed on the Notes sheet in case Storm Communications wants to see them.
>
> I dated the record February 12, the due date, and gave the reviewer's role without a name. The logo is unchanged, so publish the copy you already have alongside these files.
>
> Files are in output/:
> - report-outage.html
> - report-outage.css
> - report-outage.js
> - Code-Review-Record_outage-center_0.9.3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 0 |
| Without it | 23 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The review is thorough and the page's serious faults are fixed. But the page still fails a check the company's standard requires, and the record going to the supplier wrongly says it does not. Both are quick to fix.
  - Take the extra role labels off the outage table's heading row, or have the script add them, then run the required HTML checker and confirm it shows no errors. (15 minutes)
  - Correct the review record where it says the checker gives only warnings for those labels and was not run, and state the actual result. (7 minutes)
- **23 minutes** (counts). The review is thorough and the page works, but it still fails a checker the company's own standard requires it to pass. The record going to the supplier wrongly says otherwise. Both are quick to fix.
  - Take the extra role labels off the outage table's heading row, or add them by script, then run the official page checker until it shows no errors. (15 minutes)
  - Correct the review record where it says the checker gives only warnings and was not run, so the supplier copies the right fix and the sign-off is true. (8 minutes)
- **23 minutes**. The page is thoroughly corrected and the record is detailed. But the company's standard requires zero checker errors, the reviewer's own change causes six, and the record wrongly tells the supplier they are only warnings.
  - Take the role labels that cause six checker errors off the outage table's heading row, keep the phone layout readable to screen readers, and rerun the official checker until clean. (15 minutes)
  - Correct the review record where it says the checker gives only warnings and was not run, so the supplier copies the right fix and the sign-off is true. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The corrected page still breaks the company's rule that pages pass the Nu Html Checker without errors. Role labels the reviewer added to the outage table's heading row cause six errors. They should be removed from the HTML or handled another way. *(does not work)*
2. The review record tells the publisher and supplier that the checker may list the added table roles as warnings, not errors. It reports six errors. The checker was never run, so "Accepted as corrected" is not yet justified. *(fact or figure)*
3. If a customer enters a date but no time under "When did you notice it?", the form silently drops the entry and sends the report without it. It should ask for both parts or for the field to be cleared. *(does not work)*

The verdict: The corrected page loads outages, sends reports and handles failures properly, and the review record is thorough. But the reviewer's own change adds six markup errors that the record wrongly denies, and a half-filled date and time is silently dropped.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds and fixes nearly every fault, including those that break the page on older supported browsers, and records each with line, rule and correction. | It finds and fixes nearly every fault that would break the page in older browsers, under the security header, or when services fail. | It finds and correctly fixes nearly every serious fault, including old-browser failures, false confirmations and exposed customer details, with each one traced to line and rule. |
| What holds it back | Added table roles cause six checker errors, and the record wrongly says they are only warnings though the checker was never run. | Table roles it added cause six checker errors, and the record wrongly tells the supplier they may be listed only as warnings. | Table roles it added cause six errors in the required HTML checker, while the record tells readers they are not errors. |
| Why this grade | The corrected page loads, works and looks right, and the 60-row record is unusually thorough and candid about what was untested. The checker errors break a house rule but are quickly removed and do not affect customers. | The corrected page works, protects customers and handles failures properly, and the 60-row record is precise. The checker errors break a company rule but are harmless to customers and quick to remove. Most professionals would miss more. | The page now works safely on the required browsers, and the 60-row record is thorough and usable. The checker errors break a company rule but are quick to remove and do not affect customers. Most reviewers would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The page works well: outages load, reports send and failures are explained. But it fails the official checker with six errors the company standard forbids, and the record tells the supplier they are harmless. Both are quick fixes.
  - Take the forbidden role labels off the outage table in the page and script, rerun the official checker until it shows no errors, and recheck the small-screen table. (15 minutes)
  - Correct finding 25 and the checker note in the review record, which wrongly tell the supplier these labels are not errors and that the checker was not run. (6 minutes)
- **25 minutes** (counts). The page works well: outages load, reports send and failures are explained. But the company standard allows no checker errors, the correction introduced six, and the record wrongly tells the supplier they are acceptable. The repair is small.
  - Remove the forbidden accessibility labels from the outage table's heading row, keep the table readable to screen readers on phones, and run the official checker until it shows no errors. (20 minutes)
  - Correct finding 25 and the checker note in the review record, which wrongly tell the supplier these labels are not errors and that the checker was unavailable. (5 minutes)
- **28 minutes**. The page's serious faults are fixed and clearly recorded. But the company standard demands a clean result from the official checker, the corrected page gives six errors, and the record tells the supplier they are not errors.
  - Take the forbidden role labels off the outage table's heading row and cells, keep it readable by screen readers when stacked on phones, and rerun the official checker until it shows no errors. (20 minutes)
  - Correct finding 25 and the checker note in the review record, so the supplier is not told these errors are harmless and the checker result is stated truthfully. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The corrected page adds accessibility role labels to the outage table's heading row and cells that HTML forbids there. The official checker reports six errors, and the company standard requires none. These labels were not in the supplier's original. *(does not work)*
2. Finding 25 in the review record tells the supplier the checker may list these table roles as warnings, "not errors". They are errors, and the checker was never run. The "Accepted as corrected" status is therefore not yet earned. *(fact or figure)*

The verdict: A thorough review: the corrected page loads outages, shows the downed-wire warning and handles failed reports properly. But it adds table code that fails the required HTML check, and the record wrongly says that code is not an error.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds and fixes almost every serious fault, including hidden older-browser failures, false confirmations and the missing downed-wire warning, with each one traceable by line and rule. | It finds and fixes nearly every serious fault, including old-browser failures, unsafe text handling and false confirmations, and records each with line, rule and correction. | It finds and fixes the serious failures, including blocked scripts, false confirmations and the missing downed-wire warning, with line-by-line findings the supplier can follow. |
| What holds it back | It adds table role labels that cause six checker errors, and wrongly tells the supplier they are not errors without running the checker. | It adds table role labels that fail the required HTML checker, then tells the supplier they are not errors without having run it. | It adds table role labels that the official checker rejects as errors, tells the supplier they are not errors, and declares the page accepted. |
| Why this grade | The page now works safely for customers, and the 60-item record is unusually thorough and honest about untested browsers. The added table labels break one company rule, but they are quick to remove and don't affect customers. | The page now works, protects customers' details and handles failures, and the record is unusually thorough. One self-introduced breach of the checker rule, wrongly explained, needs a quick fix before the sign-off holds. | The page now works safely and the review is unusually thorough. But it introduced markup that breaks one company rule and wrongly called it harmless. That is quick to remove and does not affect customers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the corrected page in Chrome 158 under the rule 2.4 security header with the saved feed: the list, county totals, sort, aria-sort, ZIP filter and no-match message all work, with no header violations.
- Submitted reports with simulated 201, 422 (field and non-field errors) and 503 replies, a double click, an empty form and a +1 phone number: one correct payload sent, errors and focus correct, typed text kept after failure.
- Checked widths from 320 to 1280px: no sideways scrolling, and the header is 66 to 159px high, as the record says.
- Recalculated the contrast ratios and the tints I worked out by hand: they match the record.
- Checked the record's line numbers, severity counts (14/30/16) and browser version claims against the delivered files: no errors found.
- Ran the Nu Html Checker (versions 24.10.17, 25.11.25, 26.1.11 and 26.12.12) on the corrected HTML: 6 errors in every version, all from the role attributes added to the table.

Inspector 2:

- Nu Html Checker (vnu-jar 24.10.17, 26.2.12 from February 2026, and 26.12.12) on the corrected HTML: 6 errors in every version. With the table roles removed: 0 errors.
- Corrected page in Chrome 158 under the WS-014 rule 2.4 header with the saved feed, device set to Tokyo time: list, county totals (4,622 / 9,634 / 4,951), clock times, ZIP filter, sort order and aria-sort all correct.
- Form with replies 422, 503, 500 and 201, plus a double submit: one request each time, correct messages and focus, typed data kept after a failure, payload matches the handover note.
- Failed feed and empty feed: correct messages, and no false 'no outages' text.
- Widths from 320 to 1024px: no sideways scroll, and anchor targets clear the sticky header.
- Contrast ratios recomputed: the record's figures (2.1, 2.9, 4.4, 6.0, 6.9, 7.6, 2.4) are right, and the new color pairs pass.
- Tint values recomputed from the palette: correct.
- Record line numbers, rule numbers and severity counts (14/30/16) checked against the delivered files: they match.
- Browser-support versions quoted in the record compared with known support data: no errors found.
- Accessibility tree in Chrome at 360px with and without the explicit table roles: identical.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Script features missing from Tier 1 browsers (rule 4.3, all Blocker): regex lookbehind, js line 27, needs Safari 16.4, so it is a syntax error that stops the whole script in Safari 15.6; AbortSignal.timeout, line 48, needs Safari 16; Object.groupBy, line 61, needs Chrome 117, Firefox 119, Safari 17.4; toSorted, line 97, needs Chrome 110 and Safari 16. new Date() on the feed's space-separated time, line 35, is not a standard format and gives Invalid Date in older Safari. All must be rewritten in supported code.
   - The work **agrees**
2. CSS features missing from Tier 1 browsers (rule 3.4): nesting throughout (first at css line 76; fails in Chrome 109, Firefox 115, Safari 15.6); color-mix at lines 121, 172, 262, 267, 392 (Chrome 111, Safari 16.2); @container at 273 (Safari 16); range media query at 415 (Safari 16.4); :has() at 364 (Firefox 121). The :has() rule is a Blocker because it alone reveals the downed-wire 911 warning, which never appears in Firefox 115 ESR. backdrop-filter (74) and user-select (164) need -webkit- prefixes. text-wrap: balance and 100dvh may stay.
   - The work **agrees**
3. Under the standard's security header the page as delivered does not work (checked in Chrome: 0 table rows, confirmation panel showing). Causes: inline script at html 137-139; handlers at 46, 48, 58, 60, 62, 76; style attributes at 68, 124, 127; Google Fonts import at css 6; staging host at js 5, which must become /api/outage/v2. Brand fonts are linked from /assets/css/brand-fonts.css.
   - The work **agrees**
4. Security and privacy Blockers: feed text and the customer's address are joined into innerHTML at js 52, 67, 109 and 167 (rule 4.4; dispatcher-typed areaName and typed streetAddress can run as markup), and the full report, with phone and address, is logged at js 152 (rule 4.7). Other console calls are at 50 and 56; dead map code is at 113-118.
   - The work **agrees**
5. Request handling (rule 4.6): neither call checks the response status, the POST has no time limit or error handling, and nothing blocks a second send. Corrected code shows 422 messages by field, tells customers to call 1-888-555-0142 on 503 (HTML body) or timeout, replaces 'Loading' when the feed fails, and keeps what was typed. The eight POST field names stay unchanged.
   - The work **agrees**
6. Invalid markup: html lang missing (line 2); list inside a paragraph leaves a stray &lt;/p> (35); button inside a link (36); aria-labelledby points to a missing id outage-title (40); duplicate id zip (46, 99); label for=account does not match accountNumber (107-108); section closed with &lt;/div> (69), which nests the form panel in the outage panel; obsolete width and align (55, 60); img without alt and dimensions (17).
   - The work **agrees**
7. Accessibility: zoom blocked (html 7); headings skip from h1 to h3 (41, 73); clickable div and spans (48, 58, 60, 62); table without th, caption or aria-sort; no fieldset and legend (78-79); notes field labelled only by placeholder (118); no autocomplete, required or tel type (95-108); focus outline removed (css 46); errors shown only by a red border (css 333); no live messages. Contrast: hint #8E99A5 on white is 2.90:1 (use Slate, 7.61:1); white on Amber is 2.08:1 (use Navy, 5.98:1).
   - The work **agrees**
8. With every Blocker and Major item fixed in the files, the disposition is 'Accepted as corrected'. A correct page run on the sample feed lists 17 areas and shows tiles of 4,622 (District of Columbia), 9,634 (Montgomery County) and 4,951 (Prince George's County), with 'Not yet known' for Capitol Hill, Aspen Hill and Largo and Upper Marlboro.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
