# Choose the used equipment listing tool

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21712

> **O\*NET task:** Select programming languages, design tools, or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare four ways to run a farm equipment dealer's used inventory page, pick one, and write up the choice, cost, fixes and dates for sign-off. |
|:---|:---|
| Employer (invented) | Bogue Phalia Implement Co., Leland, MS |
| To hand over | Excel comparison workbook and two-page Word recommendation |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **10 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-used-equipment** · Monday, November 16, 2026
>
> **Patricia Hart** 9:12 AM  
> morning Emma! ok so the used page. we've kicked this around long enough, time to just pick something
>
> **Tyrone Daniels** 9:14 AM  
> amen. fella in Shaw told me Saturday he gave up trying to look at my 7760s on his phone
>
> **Patricia Hart** 9:17 AM  
> so it's stay with IronRow, Gearlot, Headland, or you and Homer build it. quotes are all in the one PDF, and what we agreed we need is in the Word doc. can you pick one and write it up for Deborah? she's the one signing for it. Thursday at 2
>
> **Patricia Hart** 9:19 AM  
> two things please:
> 1. an Excel comparison. all the choices against the must haves and nice to haves, plus the three year cost. leave the math live so she can poke at it, she will
> 2. a Word write-up, two pages tops. what we're going with, which plan, what it costs, why not the others, and what has to happen by when. she doesn't speak web so keep it plain
>
> **Tyrone Daniels** 9:21 AM  
> I put this morning's file out of the dealer system in there too so you can see what we're feeding it
>
> **Patricia Hart** 9:24 AM  
> oh and IronRow has to hear from us by Dec 1 if we're leaving, so put that in there
>
> **Patricia Hart** 9:26 AM  
> Homer's email has the hosting stuff and the hours y'all worked out. he saved the trial pages too. if you go with one that needs fixing before it goes live, list the fixes so he can get going. put them on their own tab in the Excel, he doesn't need to be in Deborah's two pages. and he wants to know what y'all are writing the custom parts in
>
> **Tyrone Daniels** 9:27 AM  
> whatever it is just make it work on a phone

Files that came with it ([all of them as text](inputs-as-text.md)):

- [dms\_used\_export\_20261116.csv](inputs/dms_used_export_20261116.csv) · CSV table, 137 KB
- [gearlot-trial-search-page.html](inputs/gearlot-trial-search-page.html) · web page, 20 KB
- [gearlot-trial-unit-page.html](inputs/gearlot-trial-unit-page.html) · web page, 11 KB
- [headland-trial-view-source.html](inputs/headland-trial-view-source.html) · web page, 1 KB
- [homer-hosting-and-hours.eml](inputs/homer-hosting-and-hours.eml) · email, 3 KB
- [site-numbers.xlsx](inputs/site-numbers.xlsx) · Excel workbook, 7 KB
- [tool-quotes-nov-2026.pdf](inputs/tool-quotes-nov-2026.pdf) · PDF, 11 KB
- [used-equipment-page-needs.docx](inputs/used-equipment-page-needs.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [used-page-comparison.xlsx](output/used-page-comparison.xlsx) · Excel workbook, 33 KB
- [used-page-recommendation.docx](output/used-page-recommendation.docx) · Word document, 39 KB

used-page-recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="used-page-recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="used-page-recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Patricia, the pick is **Gearlot, on the Dealer Plus plan with the nightly loading add-on**. The software is \$928 a year. With Emma's and Homer's hours counted, it comes to \$4,566 in 2027 and \$8,570 over three years. The Excel comparison and the two-page write-up for Deborah are done.
>
> Gearlot Dealer Plus is the only choice that meets all nine must haves, once four accessibility problems in the trial pages are fixed. Those fixes fit in the hours already counted.
>
> | Choice | Three years | Why it's out |
> |---|---|---|
> | Stay with IronRow | \$13,518 | Over the limit, and misses four other must haves |
> | Gearlot Dealer | \$7,820 | Stops at 250 units; we need room for 295 |
> | Headland Standard | \$11,852 | Google can't list units one by one |
> | Headland Premier | \$21,322 | Needs a bigger server; over both limits |
> | Build it ourselves | \$14,200 | Over both limits, and not done until about Feb 19 |
>
> **Dates**
> - **IronRow:** the write-up has the notice going out Friday, Nov 20, right after Deborah signs. They must have it by Dec 1, or we renew for a year at \$3,420.
> - **Go-live:** planned for Tuesday, Jan 26. If we aren't ready by Jan 22, we can order February from IronRow for \$340.
>
> **For Tyrone:** the new page fits a phone with no sideways dragging. I checked the trial pages at phone size, but photos were off and they need a test on real phones. Homer also needs the inquiry email address for each of the six stores.
>
> **For Homer:** custom parts are PHP templates with CSS and a little JavaScript, not React. His tab has 22 fixes and checks with hours and dates, plus code for most of the trial-page fixes. I tried that code on a copy of the search page, except the sorting fix, which needs the live plugin.
>
> **Please check**
> - The hours on each fix are my estimates. They fit inside the hours Homer gave.
> - I put Emma down to send the IronRow notice. Change that if it should be you.
> - I only had Deborah's first name, so add her last name and title if you want them. There's an approval line at the bottom for her to sign.
>
> Files are in output/:
> - used-page-comparison.xlsx
> - used-page-recommendation.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation is right, the costs and dates match the quotes and emails, the spreadsheet recalculates, the write-up fits two plain pages, and Homer has a usable fix list. It can go to Deborah as is.
- **Nothing** (counts). The pick is right, and the costs, dates and unit counts match the quotes and files. The write-up is plain and fits two pages, the spreadsheet math is live, and Homer has a usable fix list.
- **Nothing**. The pick is right, and the costs, dates and unit counts match the quotes and files. Deborah gets two plain pages to sign, the spreadsheet recalculates, and Homer has a clear, dated fix list.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work picks the right tool and plan, and its costs, unit counts and dates match the source files. The spreadsheet recalculates, the two-page write-up is plain, and the fix list is specific enough to start on. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It picks the right plan for sound reasons, backs it with live cost math, and gives Homer a tested, hour-by-hour fix list. | It picks the one plan that truly meets every must have, with correct live costs and specific, tested fixes Homer can start on. | It picks the right plan, proves it with live costs, and gives Homer a tested, dated fix list drawn from the trial pages and dealer file. |
| What holds it back | The Excel comparison and fix tabs are dense with small text, and a technical coding note sits in Deborah's plain-language memo. | The fixes tab is dense, with 22 items and raw code lines in small cells, so Homer must dig for his own part. | The fixes tab is dense with small text, and most template fixes go to Emma although Homer was the one waiting to start. |
| Why this grade | The recommendation is correct, the costs follow the agreed rules, and the deadlines are clear. It catches the busy-season unit limit and the web-address problem, and its fix list goes deeper than most professionals would manage. | The choice, plan, costs and dates all check out against the source files. Deborah gets a plain two-page decision, and Homer gets a fix list that catches problems most professionals would miss. | Deborah gets a plain two-page case with correct costs, deadlines and reasons against each alternative. The spreadsheet recalculates when she changes numbers, and the fix list catches problems most professionals would miss. No mistake that matters was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The pick, costs, dates and unit counts match the quotes and files, and the write-up is plain and fits two pages. The one spreadsheet weakness appears only if someone enters unusual answers; it changes no result or decision.
- **Nothing** (the middle answer). The pick, costs and dates agree with the quotes and Homer's email. The write-up is plain and fits two pages, and Homer's fix list is ready. One scoring quirk appears only if someone changes certain answers; it doesn't alter the decision.
- **Nothing**. The choice, costs, dates and fix list match the quotes and the agreed needs. One result line misreads unusual answers someone might type in later, but everything shown now is right and the decision would not change.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the Result formula for all seven choices so only "Yes", "Fix first" and "Adds cost" pass and anything else, including blank, counts as a miss; then test it.
- **10 minutes** (counts). Rewrite the Result formula for all seven choices so only "Yes", "Fix first" or "Adds cost" passes a must-have and anything else, including blank, counts as a miss; then test it.
- **12 minutes**. Rewrite the Result formula for all seven choices so only "Yes", "Fix first" and "Adds cost" pass and anything else, including blank, counts as a miss; then test it.

### Confirmed mistakes

Mistakes that matter:

1. In the comparison sheet, changing a must-have answer to "Partly" or "Later", or clearing it, makes that choice show "Meets all". Only "No" counts as a miss, though anything short of meeting a must have should rule the choice out. The results as delivered are correct. *(does not work)*

The verdict: The recommendation is sound: the pick, costs, dates and reasons against the others all match the source files, and the fix list is thorough. One flaw: the spreadsheet wrongly passes a choice if a must-have answer is changed to \"Partly\", \"Later\" or blank.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It picks the right plan with correct costs, explains it plainly in two pages, and gives Homer a precise, checkable fix list. | Picks the right tool and plan, proves it with correct live costs, and gives Homer a specific, dated fix list with working code. | It picks the right plan, proves it with correct live costs, and gives Homer a dated, tested fix list with code. |
| What holds it back | In the live comparison sheet, changing a must-have answer to "Partly", "Later" or blank still shows "Meets all", which could mislead Deborah. | The comparison sheet counts only "No" as a miss, so changing a must have to "Partly" or blank still shows "Meets all". | In the spreadsheet, changing a must-have answer to "Partly", "Later" or blank still shows "Meets all", which could mislead Deborah when she experiments. |
| Why this grade | The choice, costs and dates match the source files, and the write-up is ready to sign. The fix list goes deeper than most professionals would. The spreadsheet flaw appears only if someone enters certain answers. | The choice, costs and dates are right, and the two-page write-up is plain enough to sign from. The fix list goes deeper than most would. One spreadsheet formula misreads partial answers, but the delivered results are correct. | The recommendation, costs and dates are right, and the two pages are plain enough to sign. The fix list goes deeper than most would. One spreadsheet formula is too lenient, but the delivered results are correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 2027 and three-year cost of all seven choices from the quotes, hours and counting rules: every total matches (\$8,570, \$7,820, \$7,220, \$13,518, \$11,852, \$21,322, \$14,200)
- Busiest month 268 plus 10% gives 294.8, so 295 units: correct, and it rules out Gearlot Dealer (250) but not Headland Standard (300)
- Checked each choice against M1 to M9 using the quotes, Homer's email and the trial pages: the same result, only Gearlot Dealer Plus passes
- Laid out the hours by week with two weeks out: Gearlot finishes Jan 8 and the build finishes Feb 19, as stated
- Counted the dealer file: 254 rows, 231 live, 9 sold, 14 wholesale; the store counts, 6 zero prices, 8 machines without hours, 22 units without photos, 17 pending and 2,403 photos all match the fix list
- Read the trial markup: the four accessibility failures are real; contrast is 2.0 to 1 now and 7.9 to 1 after the fix; the sort order is oldest first as stated
- Opened the trial pages in Chrome at 320, 360, 390 and 1280 px: no sideways scroll, sort controls 19 and 21 px high, about 9,800 px tall at 390, all as stated
- Built the supplied code for fixes 1, 2, 3, 4 and 6 into a copy of the search page and ran it with scripts on and off: the button works from the keyboard, the filters show without scripts, and the sort box is 44 px high
- Changed inputs in the workbook and recalculated: costs, room needed and verdicts follow; the one weak spot is the must-have answer list
- Checked dates, weekdays, notice terms, quote validity and the month-to-month price in the Word write-up and message: all correct; the write-up is two pages and covers everything asked for
- Looked at all page images: nothing cut off or overlapping that stops it being read

Inspector 2:

- Rebuilt 2027 and three-year costs for all seven options from the quotes, rates and hours: every total matches, including Dealer Plus at \$4,566 and \$8,570
- Capacity: 268 busiest month plus 10% = 295. Dealer (250) fails; Dealer Plus (500) and Headland Standard (300) pass, as stated
- Checked every must-have and nice-to-have answer against the quotes PDF, Homer's email and the needs document: all supported
- Schedule: 7 working weeks give Emma 84 hours and Homer 42. Gearlot finishes Jan 8 and the in-house build Feb 19, as stated
- Recalculated the workbook with changed inputs (IronRow months, cushion, weeks out, build hours, start date): results updated correctly with no formula errors
- Dealer file: 254 rows, 231 live, 9 sold, 14 wholesale; store counts, 6 zero-price units, 8 machines without hours, 22 without photos, 17 pending and 2,403 photos all match the fix list
- Trial pages: confirmed the div filter button, unlabeled price and hours boxes, removed focus outline, 2.0:1 badge contrast (7.9:1 after the fix) and oldest-first sort order
- Measured the trial pages in Chrome: no sideways scroll at 320 or 390 pixels, and the sort controls are 19 and 21 pixels high, as stated
- Applied the supplied code for fixes 1, 2, 3, 4 and 6 to a copy of the search page: it works at 320, 390 and 1280 pixels, the button toggles aria-expanded and the focus outline shows
- Read the PHP for fix 7: it escapes its values and looks sound, and the work openly says it is untested
- Write-up: two pages, and dates, weekdays, the Dec 1 notice, the quote expiry and the \$340 month-to-month rate match the sources
- Fix tab hours: 9.5, 4 and 9 sum correctly and fit the 38 and 12 hours; the \$257 swap figure is right
- Page images: no clipped, overlapping or unreadable text found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pick: Gearlot on the Dealer Plus license with the Feed Import add-on. It is the only choice that meets all nine must-haves, provided its accessibility gaps are fixed in child-theme templates before launch.
   - The work **agrees**
2. Capacity (M5): busiest month is January 2026 at 268 live units; plus 10% is 294.8, so 295. Gearlot Dealer (250) is too small and Dealer Plus (500) is needed; Headland Standard (300) just fits. The November 16 file has 254 rows, of which 231 are live (214 A + 17 P).
   - The work **agrees**
3. Gearlot Dealer Plus cost: software \$749 + \$179 = \$928 a year; setup 38 x \$38 + 12 x \$65 = \$2,224; upkeep 18 x \$38 + 6 x \$65 = \$1,074 a year; January IronRow \$340. 2027 = \$4,566; three years = \$8,570. Inside both limits (\$6,000 and \$12,000).
   - The work **agrees**
4. Other three-year costs (2027 in brackets): IronRow \$13,517.55 (\$4,332); Headland Standard \$11,852 (\$5,356); Headland Premier with the VPS move \$21,322 (\$8,946); in-house build \$14,200 (\$9,840). Only Gearlot and Headland Standard are inside both limits.
   - The work **agrees**
5. Why the others are out: IronRow puts unit pages on its own domain (M2), has no price or hours filter and a fixed 980 px frame (M3), has no accessibility report or way to fix the code (M4), sends all inquiries to one address (M6), and is over the three-year limit (M8). Headland Standard fails M2 because units sit at /used/#/unit/ addresses drawn in the browser, so search engines do not see separate pages. Headland Premier fixes that but needs a proxy rule the hosting does not allow, and with the VPS it breaks both cost limits. The build breaks both cost limits (M8) and misses the date (M9).
   - The work **agrees**
6. Schedule: seven working weeks from November 30 to January 29, leaving out the weeks of December 21 and 28, gives Emma 84 hours and Homer 42. Gearlot needs 38 and 12, so it fits. The build needs 90 and 60, so it does not; Homer's 60 hours alone run to about February 19.
   - The work **agrees**
7. Gearlot fixes visible in the trial markup: price and hours min/max inputs have placeholders but no labels (1.3.1, 3.3.2, 4.1.2); the phone Filters toggle is a div with onclick, so it cannot be reached by keyboard and has no button role or expanded state (2.1.1, 4.1.2); focus outline is removed on filters, unit links and the inquiry form (2.4.7); white on #F2A900 Reduced badge is about 2.0:1 against 4.5:1 (1.4.3). The fixes are made in filters.php and child-theme CSS. Gearlot has no outside audit, so a WCAG 2.2 AA check is needed before launch.
   - The work **agrees**
8. Custom parts: PHP template overrides and CSS in the bpi-child theme with a little plain JavaScript, not React, because Gearlot templates are PHP, the server has no Node.js, and Emma maintains it. Dates: written non-renewal to IronRow by December 1, 2026; order January month-to-month at \$340; start November 30; live by February 1, 2027.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
