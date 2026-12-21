# Build the Heating Help website section

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 21049

> **O\*NET task:** Develop Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a five-page heating assistance website section for a community action agency, with an income checker, a last-name day finder and a date-driven banner. |
|:---|:---|
| Employer (invented) | Cumberland Knobs Community Action Partnership (about 780 staff), Liberty, KY |
| To hand over | Zipped five-page website section (HTML, CSS, JavaScript) |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elijah Hernandez <elijah.hernandez@cumberlandknobs.org>  
> **To:** Wei Morales <wei.morales@cumberlandknobs.org>  
> **Cc:** Beverly Ford <beverly.ford@cumberlandknobs.org>  
> **Date:** Wednesday, September 16, 2026, 10:52 AM  
> **Subject:** FW: Heating help pages for this winter
>
> Hey Wei,
>
> This one's yours if you've got room this week. The heating page we have now is one long scroll and nobody can find their day on it, so I'd like to swap it for a proper five-page section at /heating/.
>
> Brenda's copy and Tim's workbook are attached. I wrote up some build notes with the page list, a few rough sketches, and how the banner and the two lookups should behave. The template, stylesheet and logo are the live ones.
>
> What I need back is the finished section as one zip, heating-2026.zip. Lay it out like the site root (css/, img/, heating/) so I can unzip it, open it on my laptop and click around. The links out to the rest of the site won't go anywhere from there, and that's fine.
>
> Friday the 25th would be great. Brenda gets a week to poke at it and we go live Monday, October 5.
>
> Thanks!  
> Elijah
>
> ---
>
> **From:** Brenda Garcia  
> **Sent:** Tuesday, September 15, 2026, 4:18 PM  
> **To:** Elijah Hernandez  
> **Cc:** Timothy Jordan  
> **Subject:** Heating help pages for this winter
>
> Hi Elijah,
>
> Here's everything for the heating pages. The wording has been through our state contact, so please use it as is. Tim called every office last week, so his addresses and hours are good.
>
> The big thing is the phones. Last November the front desks mostly answered "what day do I come" and "do I make too much." If folks can get those two off the website, I'll be happy.
>
> The No Income Statement is the new version, so please take the old one down.
>
> Thanks a bunch,  
> Brenda
>
> *Attached: heating-copy-2026.docx, heating-sites-and-dates-2026.xlsx, no-income-statement.pdf, build-notes.pdf, page-template.html, site.css, logo.svg*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [build-notes.pdf](inputs/build-notes.pdf) · PDF, 9 KB
- [heating-copy-2026.docx](inputs/heating-copy-2026.docx) · Word document, 40 KB
- [heating-sites-and-dates-2026.xlsx](inputs/heating-sites-and-dates-2026.xlsx) · Excel workbook, 11 KB
- [logo.svg](inputs/logo.svg) · drawing (SVG), 1 KB
- [no-income-statement.pdf](inputs/no-income-statement.pdf) · PDF, 3 KB
- [page-template.html](inputs/page-template.html) · web page, 3 KB
- [site.css](inputs/site.css) · style sheet, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [heating-2026.zip](output/heating-2026.zip) · ZIP archive, 24 KB

Covering note. The graders had it too.

> Hi Elijah,
>
> The five-page heating section is finished and zipped as heating-2026.zip. Unzip it and open `heating/index.html`. `site.css`, the logo and Brenda's form are unchanged.
>
> I tested it in Chrome only:
> - **Banner:** every day from mid-September to mid-April.
> - **Day finder:** every county and letter on eight sample dates.
> - **Income checker:** at the limit and one cent over it, for households of 1 to 12.
> - **Layout:** no sideways scrolling from 320 pixels up, and the checklist prints on one sheet.
>
> I haven't tried Safari, Firefox, Edge, a real phone or a screen reader. Please have someone try those during Brenda's week.
>
> **Before October 5**
> - **Old form:** Brenda wants the old No Income Statement taken down. I can't reach the live server, so you'll need to delete it and fix any links to it.
> - **New form:** The PDF isn't tagged for screen readers, so it probably falls short of WCAG AA. The page says paper copies are at every office, but Brenda may want an accessible version.
>
> **Where I made a call**
> - **After December 11:** the day finder drops the "Missed your day?" line and the outreach sites. Your notes say always include that line, but by then it would send people to dates that have passed.
> - **Outreach dates:** the finder shows only dates still to come. The full list stays further down the page.
> - **Added to the finder:** Tim's office notes and Brenda's "arrive at least 45 minutes before closing" line, since some Fridays end at noon.
> - **Front page title:** it says "Heating Help" once, for the same reason you dropped the breadcrumb step.
>
> **For Brenda**
> - **Her wording:** it's as she sent it, with links added. The PDF label and the paper copies line follow her notes.
> - **Small bits I wrote:** she should look these over:
>   - the error messages next to the boxes
>   - the "Within the limit" and "Over the limit" headings
>   - the labels on the office and outreach listings
>   - one scripts-off line each on the qualify and apply pages
>   - the print button, and an agency line on the printed checklist
>   - the page descriptions
> - **Previewing a date:** with `?date=` on the address, a dashed box shows the pretend day, and links within the section keep it. These dates show all seven banners: 2026-10-06, 2026-10-20, 2026-11-12, 2026-11-24, 2026-12-20, 2027-01-15 and 2027-04-02.
>
> The list of what to change next year is at the top of `heating/heating.js`, with a short note at the top of each page. The checker and finder read the tables on the pages, so you only update those once.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five pages work, and the dates, offices, limits and wording match what was supplied. Both lookups gave right answers when tried. The unannounced error affects one narrow keyboard case; using the Check button moves visitors to the problem box.
- **Nothing** (the middle answer). All five pages work on a phone-width screen, and the dates, limits, offices and messages I checked match what was supplied. One error message may go unspoken for some blind visitors, but the box is still marked wrong.
- **Nothing**. All five pages match the supplied wording, dates and offices. The banner and both lookups gave right answers in my tests, on a phone-width screen too. The screen-reader gap is narrow: errors are still tied to their boxes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Mark the error messages beside the boxes as live alerts so screen readers speak them when they appear, then check by pressing Enter in blank and wrong boxes.
- **15 minutes** (counts). Mark the error messages under the boxes so screen readers speak them when they appear, do the same in the matching day finder, then test with a screen reader.
- **20 minutes**. Mark the error messages beside the income checker's boxes as live alerts so screen readers speak them when they appear, then test by pressing Enter with a screen reader on.

**Confirmed mistakes**

Mistakes that matter:

1. In the income checker, pressing Enter inside a blank or wrong box shows an error on screen, but nothing prompts a screen reader to read it. A blind visitor may hear nothing. The brief asked for accessible, announced results, so errors should be announced too. *(does not work)*

The verdict: The five pages are complete and accurate: dates, offices, income limits, banner and both lookups all work as asked, on phones and in print. The one fault is that income checker errors can go unannounced to blind visitors who press Enter.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Both lookups and the date banner gave correct answers on every case tried, reading from the same tables visitors see on the page. | The income checker, day finder and dated banner gave correct answers in every case tried, including exact limits, short Fridays and missed days. | Both lookups and the dated banner gave correct answers in every case tried, including limit-edge incomes, short Fridays and passed days. |
| What holds it back | Pressing Enter in a blank or wrong income box shows an error that a screen reader may never read out. | Error messages in the income checker are not announced to screen readers when someone presses Enter inside a blank or wrong box. | Pressing Enter in a blank or wrong income box shows an error that a screen reader may never read aloud. |
| Why this grade | All five pages are complete, match the supplied wording and data, fit small phones and print cleanly. The one confirmed fault affects some screen reader users after a typing error and is a quick fix. | All five pages are complete, match the supplied wording and data, fit small phones and print cleanly. Both lookups work. The unannounced error is a real but small accessibility gap, fixable in minutes during the review week. | All five pages work as asked, match the supplied wording and dates, fit a small phone and print cleanly. The unannounced error is a real accessibility gap but a small fix before launch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five pages match the supplied wording, dates, offices and limits, and the banner and lookups work. The one faulty menu link affects only staff previewing a pretend date, and the preview box visibly disappears when it happens.
- **Nothing** (counts). All five pages work, and the dates, offices, limits and wording match what was supplied. The one confirmed fault affects only staff previewing a pretend date through the main menu, and the missing preview box makes it obvious.
- **Nothing**. All five pages match the supplied wording, dates, offices and limits, and the day finder and income checker gave correct answers. The one faulty menu link affects only staff previewing a pretend date, never the public.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says links within the section keep the pretend date used for previewing. The Heating Help link in the main site menu drops it on all five pages, so the front page shows the real day's banner. It should keep the date. *(does not work)*

The verdict: The five-page section is complete and accurate: the income checker, day finder, banner dates, office details and one-page checklist all work as asked. The only fault is that one menu link loses the pretend date when staff preview the site; the public is unaffected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The day finder and income checker give correct answers on every case tried, reading from the same tables visitors see on the page. | The day finder and income checker work correctly, reading dates, hours and limits straight from the page tables, so staff update each figure only once. | Both lookups give correct answers in the cases I ran, including short Fridays, missed days and large households, reading straight from the page tables. |
| What holds it back | The main menu's Heating Help link drops the preview date, though the message says links within the section keep it. | The main menu's Heating Help link loses the preview date, contrary to the message, and only Chrome was tested. | The main menu's Heating Help link drops the pretend preview date, contrary to the message, which could briefly confuse Brenda while she checks banners. |
| Why this grade | All five pages work, match the supplied wording and data, fit a small phone and print cleanly. Awkward dates are handled sensibly and untested browsers are admitted. The only confirmed fault is a minor preview link. | All five pages work as asked, with the offices, dates and limits matching the supplied files. It fits small phones, prints on one sheet, and explains its choices honestly. The only confirmed slip affects previewing, not the public. | All five pages work, match the supplied wording and data, fit small phones and print cleanly. The message openly lists judgment calls and untested browsers. The only confirmed slip affects previewing, not the public. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Zip contents: css/, img/ and heating/ sit at the root, with all five pages present. site.css, logo.svg and the PDF are byte-identical to the inputs.
- Brenda's copy compared line by line with the pages and script: wording matches apart from her bracketed notes.
- Offices, outreach sites, outreach dates and last name days checked by script against Tim's workbook: all match, and every weekday is right. Income limits and closed days also match on reading.
- Banner run in Chromium for every day from 2026-09-15 to 2027-04-19: all seven messages change on the right dates.
- Income checker run at the limit and one cent over for households of 4, 9 and 12, plus \$2,400.50, 2400, 0, blank, text and negative entries: all correct, and nothing is stored or put in the address.
- Day finder run on eight date, county and letter combinations, including short Fridays, the day itself, a missed day, December 11, December 12 and January: all correct.
- Layout checked at seven widths from 320 to 1300 pixels on all five pages, with results showing on the checker and finder pages: no sideways scrolling.
- Checklist printed to PDF: one page on both Letter and A4, with check boxes showing.
- Scripts off: the fallback banner text matches the build notes and the tables are still there.
- Page descriptions are 108 to 127 characters, under the 155 limit. Titles follow the template.
- Preview date followed through the links: the section menu and breadcrumb keep it, but the Heating Help link in the main site menu drops it.

Inspector 2:

- Text check: page copy matched Brenda's document by script. The checker messages and all seven banner messages matched when read against it.
- Workbook check: office details, outreach sites and dates, last name days, closed days and income limits all match, and every weekday is right.
- Banner: ran every date from September 10, 2026 into April 2027. The message changes on exactly the right days.
- Income checker: ran \$2,400.50, 2400, blank, 0, letters, negatives, at the limit and one cent over, and households of 9 and 12. All correct, and nothing goes in the address.
- Day finder: ran four counties and four letters on ten dates and read a sample in full. Friday hours, missed day, outreach and after December 11 were right.
- Layout: no sideways scrolling at 320 pixels on any of the five pages, or with results showing.
- Print: What to Bring comes out on one Letter page with boxes to check off.
- Scripts off: the fallback banner line, tables and listings are real HTML in the pages.
- Files: site.css, logo.svg and the PDF are byte-identical to the inputs. Page titles are right, descriptions are 127 characters or less, and the zip is laid out like the site root.
- Preview links: section menu and in-page links keep ?date=. The Heating Help link in the main site menu does not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Income limits (monthly, gross) from the Income limits tab: 1 \$1,995; 2 \$2,705; 3 \$3,415; 4 \$4,125; 5 \$4,835; 6 \$5,545; 7 \$6,255; 8 \$6,965; each person over 8 adds \$710. So a household of 10 has a limit of \$8,385 (6,965 + 2 x 710).
   - The work **agrees**
2. Income checker: household of 4 with \$4,125 is within the limit (at the limit counts as within); \$4,125.01 is over. '\$2,400.50', '2400' and '0' are accepted; blank or non-numeric input gives an error message next to the box.
   - The work **agrees**
3. Last name days: A-B Mon Nov 2; C Wed Nov 4; D-E Thu Nov 5; F-G Fri Nov 6; H Mon Nov 9; I-K Tue Nov 10; L Thu Nov 12; M Fri Nov 13; N-P Mon Nov 16; Q-R Tue Nov 17; S Wed Nov 18; T-V Thu Nov 19; W-Z Fri Nov 20, 2026.
   - The work **agrees**
4. Day finder, Adair + M: Friday, November 13, 402 Burkesville Street, Columbia, 270-555-0112, 8:00 to 12:00 Central (the short Friday hours), plus Knifley Community Center on November 5, November 19 and December 3, 9:00 to 2:00 Central.
   - The work **agrees**
5. Day finder, Washington + W: Friday, November 20, 8:00 to 12:00 Eastern, 140 Cross Main Street, Springfield, with no outreach block. Outreach sites exist only in Adair, Casey, Lincoln, Marion, Russell and Taylor (6 sites, 17 visits).
   - The work **agrees**
6. Day finder by date: with ?date=2026-11-12, letter C (Nov 4) has passed, so the result leads with the Monday, November 23 to Friday, December 11 line; letter L is that same day and still shows November 12. From December 12 on, the banner message for that date replaces the day.
   - The work **agrees**
7. Banner changes on these dates, end dates inclusive: through Oct 18; Oct 19 to Nov 1; Nov 2 to 20; Nov 21 to Dec 11; Dec 12 to Jan 10, 2027; Jan 11 to Mar 31; Apr 1 on. Seven messages, using Brenda's wording, plus Elijah's fixed sentence when scripts are off.
   - The work **agrees**
8. The zip heating-2026.zip holds css/site.css (unchanged), img/logo.svg, and heating/ with index, qualify, bring, apply and questions .html, heating.css, the script(s) and files/no-income-statement.pdf. All nine offices, six outreach sites, tables and closed days are in the HTML with scripts off.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
