# Write the branch finder script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21714

> **O\*NET task:** Write supporting code for Web applications or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the JavaScript that lists a supply company's branches, shows which are open now with holiday hours applied, and lets visitors filter the list. |
|:---|:---|
| Employer (invented) | Hollins-Reade Supply Company, Atlanta, GA |
| To hand over | JavaScript file and updated HTML page |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita McDonald <kmcdonald@hollinsreade.com>  
> **To:** Jin Vargas <jvargas@hollinsreade.com>  
> **Cc:** Theresa Reed, Cynthia Murphy  
> **Date:** Tuesday, November 10, 2026, 8:42 AM  
> **Subject:** Branch finder script, due Thursday
>
> Jin,
>
> I need the script for the Southeast branch finder. Cynthia's page template and the CSS are finished, but the page does nothing yet. Contractors need to see which counters are open right now, and what changes over Thanksgiving, Christmas and New Year's.
>
> Theresa's spec covers the behavior. Arthur's spreadsheet has the final holiday hours.
>
> Please send me:
>
> 1. `branch-locator.js`, the finished script.
> 2. `locations.html`, with the script linked and the holiday hours filled in.
>
> You decide how the holiday block is laid out. Cynthia will be updating it by hand for Memorial Day and July 4, and she doesn't write code, so keep it easy to read and put a short how-to comment above it. Otherwise leave the template markup and the branch feed as they are. Don't touch `site.css`; other pages use it.
>
> The page should run when I open `locations.html` from a folder with the script and `site.css` beside it.
>
> I need both files by end of day Thursday, November 12. Theresa reviews Friday and it goes live Monday the 16th, so it has to be production code, not a first pass.
>
> Attached:
>
> - `locations.html`
> - `site.css`
> - `branch-finder-spec.docx`
> - `branch-card-states.png`
> - `holiday-hours-2026-27.xlsx`
>
> Kavita
>
> Kavita McDonald  
> Manager, Web Experience  
> Hollins-Reade Supply Company, Atlanta

Files that came with it ([all of them as text](inputs-as-text.md)):

- [branch-card-states.png](inputs/branch-card-states.png) · picture, 272 KB
- [branch-finder-spec.docx](inputs/branch-finder-spec.docx) · Word document, 39 KB
- [holiday-hours-2026-27.xlsx](inputs/holiday-hours-2026-27.xlsx) · Excel workbook, 7 KB
- [locations.html](inputs/locations.html) · web page, 32 KB
- [site.css](inputs/site.css) · style sheet, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [branch-locator.js](output/branch-locator.js) · JavaScript code, 26 KB
- [locations.html](output/locations.html) · web page, 35 KB
- [site.css](output/site.css) · style sheet, 6 KB

locations.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="locations.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> The branch finder is ready for Theresa's Friday review. The script is finished, and `locations.html` has it linked and Arthur's holiday hours filled in. I included an unchanged copy of `site.css`, so the page opens straight from the folder.
>
> **Template changes:** I added the script link, the how-to comment and the holiday hours. The rest of the markup and the branch feed are untouched.
>
> **Testing**
> - **Hours:** I worked out the expected status and holiday box for all 67 branches separately from the spreadsheet. The page matched at Theresa's five review times and about 100 others through early January.
> - **Behavior:** Filters, shared links, the Back button, the minute-by-minute update and a 320 px phone width all work. The page also ran under a security policy that blocks inline scripts and styles.
> - **Not tested:** I only had Chrome. Please have someone open it in Safari (Mac and iPhone), Firefox, Edge and Samsung Internet before Monday. A screen reader check of the branch count would also help.
>
> **For Cynthia**
> - Each holiday date is its own section, worded like Arthur's spreadsheet: "Closed", "Early close 3:00 PM", "Regular hours" or a time range.
> - The script tolerates a missing or extra comma at the end of a line, and curly quotes.
> - If a mistake makes the whole block unreadable, the page shows regular hours, and the only warning is in the browser console. She should always do the preview check in step 5 of the how-to before publishing.
>
> **For Theresa: cases the spec doesn't cover**
> - If a branch's next opening or closing is a week or more away, the status gives the date instead of the weekday.
> - If a branch's hours in the feed can't be read, its card shows without a status or hours.
> - If the whole feed can't be read, the page gives the customer service number. That sentence is my wording, so please approve or change it.
>
> **Rock Hill:** its card says "Reopens Tuesday, December 1." It will keep showing as temporarily closed until someone changes its status in the CMS feed. Once that changes, its hours and the December holidays apply automatically.
>
> Files are in output/:
> - branch-locator.js
> - locations.html
> - site.css

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page runs, shows correct open, closed and holiday hours at all five review times, and its filters and links work. Holiday hours match the spreadsheet, and the editing instructions are clear for a non-programmer.
- **Nothing** (counts). The page runs from a folder, shows correct open and closed status at all five review times, matches the holiday spreadsheet, and filters properly. The holiday section is readable, with clear instructions for Cynthia.
- **Nothing**. I ran the page at all five review times. Branch statuses, holiday hours, filters and links behaved as the spec asks, holiday hours match the spreadsheet, and the instructions for the non-coder are clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The branch finder runs straight from a folder and shows correct open, closed and holiday hours at all five review times. Filters, shareable links and the hand-edited holiday block work as requested, and testing turned up no mistakes.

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
| What it does best | Open, closed and holiday statuses come out right at all five review times, including overnight, lunch-break and Central time branches. | Open, closed and holiday statuses came out right at all five review times, including the round-the-clock Atlanta branch and Central time branches. | Open, closed and holiday status is right at all five review times, including overnight, lunch-break, Central time and exception branches. |
| What holds it back | The holiday block is still strict punctuation-sensitive data, and mistakes are reported only in the browser console, which a non-coder won't see. | Mistakes in the hand-edited holiday block are reported only in the browser console, which a non-coder like Cynthia is unlikely to see. | The holiday block is still comma-and-quote-sensitive JSON, and its warnings appear only in the browser console, where a non-coder would not look. |
| Why this grade | The page works as specified at every review time I ran, holiday hours match the spreadsheet, and the editable block reads in plain English. It also handles awkward cases most professionals would miss. | The page works as specified at every review time, and the holiday hours match the spreadsheet. A non-coder can edit the holiday block in plain English. It handles awkward cases most professionals would miss. | I ran the page at all five review times and the branches I checked showed correct hours. Holiday data matches the spreadsheet, the editing guide is plain, and it handles awkward cases most developers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The holiday hours match the spreadsheet, and sampled branches showed the right status at all five review times. Filters and links work. The doubled-comma slip is minor, and the instructions already include a check that catches it.
- **Nothing** (counts). The page runs and shows correct statuses and holiday hours at all five review times. Holiday entries match the spreadsheet. The overstated comma claim is minor, because the how-to's preview check catches that mistake.
- **Nothing**. The page showed correct opening status and holiday hours on the branches I checked at all five review times, and the filters worked. The comma claim is slightly overstated, but the how-to's preview check catches that mistake.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the script tolerates an extra comma at the end of a line. A doubled comma actually makes all holiday hours vanish; only an extra comma after a section's last line is repaired. The advised preview check would catch it. *(fact or figure)*

The verdict: The branch finder works as specified: opening status, holiday hours, filters and shared links were all correct at the five review times. The one slip is in the message, which overstates how well the script copes with stray commas in the holiday block.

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
| What it does best | Every branch I spot-checked showed the right status and holiday hours, including the tricky midnight, lunch-break and Central time cases. | Open, closed and holiday statuses come out right at the review times I ran, including overnight hours, Central time branches and branch exceptions. | Open, closed and holiday status follows the spec across time zones, lunch breaks and overnight hours, and the holiday block reads like the spreadsheet. |
| What holds it back | The holiday block is still comma-sensitive; a doubled comma silently drops all holiday hours, though the message slightly overstates how forgiving it is. | The message overstates how forgiving the holiday block is: a doubled comma silently removes all holiday hours, with only a console warning. | A doubled comma in the hand-edited block silently drops all holiday hours, and the message slightly overstates how forgiving the script is. |
| Why this grade | The page works as specified, the holiday hours match the spreadsheet, and a non-coder can update them. The message is honest about untested browsers. Most professionals would miss several edge cases handled here. | The page works as specified, the holiday hours match the spreadsheet, and a non-coder can edit them in plain words. Tricky cases most developers would miss are handled, and the message admits what was not tested. | It does everything the spec asks, with every holiday entry correct and a block a non-coder can edit. Testing found only one harmless slip, and the message is honest about untested browsers. Most professionals would miss some edge cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate hours calculation from the spreadsheet and feed. Compared status text and holiday box for all 67 branches at 359 times, Nov 16 to Jan 5, including Theresa's five review times: 24,053 checks, 0 mismatches.
- Compared the holiday-data block with both spreadsheet tabs: every date, exception and time is present and correct.
- Diffed locations.html against the original: only the script tag, how-to comment and holiday data changed. The branch feed is untouched and site.css is byte-identical.
- Checked cards: sort order, phone format, PU shown as Will call pickup, lunch ranges, midnight and Open 24 hours, today's row, and TEMP cards with the note and no hours. All match the spec.
- Checked filters and URL: combined filters, invalid values dropped, campaign tag and at= kept as written, no added history entries, Back restores filters, no-match block shows, the Clear filters button in the no-match block resets and moves focus to search. All pass.
- Checked the live clock with simulated time: at 3:00 PM on Nov 25 the Georgia branches close and leave the Open now list. Passes.
- Checked at= values: offset, Z and seconds forms work, and unreadable values fall back to real time.
- Ran under a Content-Security-Policy of default-src 'self': no violations or script errors. No sideways scroll at 320 px.
- Put typing slips into the holiday block. A missing comma, a trailing comma on a last line, curly quotes and long dashes are all tolerated. A doubled comma is not: all holiday hours disappear.

Inspector 2:

- Rebuilt the status text, status class, holiday box and today's row for all 67 branches from the spreadsheet and feed in separate code, then compared them with the page in Chrome at 422 moments (the five review times, every 179 minutes from Nov 16 to Jan 5, and edge minutes): 0 mismatches. Sort order also matched.
- Compared the submitted locations.html with the template: only the script tag, how-to comment and holiday block changed. The branch feed is identical and site.css is byte-identical.
- Filters and URL: search by name, city, ZIP and branch number, state, combined services, open now, old PU code, invalid values dropped, and utm and at values kept as typed. All correct, with no added Back button history.
- Both no-match behaviour and Clear filters work: the list hides, the empty block shows, filters reset and focus moves to the search box.
- Live clock: with a simulated clock, Savannah changed from 'Closing soon: open until 3:00 PM ET' to 'Closed until Friday at 7:00 AM ET' as 3:00 PM passed.
- Layout at 320 px has no sideways scroll. Desktop cards match the card-states picture.
- Ran under a security policy blocking inline scripts and styles: no errors.
- Hand-edit slips in the holiday block: a missing comma, a comma after the last line and curly quotes are all repaired. A doubled comma is not, and the whole block is dropped.
- Added a Memorial Day 2027 section following the how-to and previewed it: displayed correctly.
- Broken feed: the customer service message appears as the cover message describes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 67 branches show, out of 70 feed records: 65 ACTIVE and 2 TEMP (305 Panama City, 407 Rock Hill). 106 (CLOSED), 122 and 511 (PLANNED) never show or count. By state: GA 20, FL 17, AL 11, TN 10, SC 9. The first card is Birmingham – Oxmoor.
   - The work **agrees**
2. Open now counts (open plus closing soon) at the five review times: Nov 17 10:00 AM ET = 65; Nov 25 2:30 PM = 65 (45 Eastern branches closing soon, 20 Central branches open); Nov 26 11:00 AM = 0; Nov 27 7:30 AM = 8 (101, 102, 112, 301, 309, 310, 316, 401); Dec 31 3:15 PM = 22 (20 Central branches closing soon at 3:00 PM CT, plus 309 and 311 on regular hours).
   - The work **agrees**
3. Branch 101 (round the clock on weekdays) is one continuous open period across midnight: Nov 17 'Open until Saturday at 5:00 PM ET'; Nov 25 'Closing soon: open until 3:00 PM ET'; Nov 26 'Closed until tomorrow at 5:00 AM ET'; Nov 27 'Open until tomorrow at 5:00 PM ET'; Dec 31 'Closed until Saturday at 5:00 AM ET', from the Jan 2 exception.
   - The work **agrees**
4. Next opening skips holidays and weekends. Nov 26 11:00 AM: 113 'Closed until Monday at 7:00 AM ET', 311 'Closed until Saturday at 8:00 AM ET', 204 'Closed until tomorrow at 7:00 AM CT'. Nov 27 7:30 AM ET: 204 'Closed until 7:00 AM CT', because it is 6:30 AM there. Nov 17 10:00 AM: 113 'Open until 12:00 PM ET', because the lunch break counts as closed.
   - The work **agrees**
5. Holiday hours box: none on any card on Nov 17 (Nov 25 is eight days away); on all 65 ACTIVE cards at the other four review times; never on the 2 TEMP cards. Nov 25 for 113: 'Wed, Nov 25: 7:00 AM – 12:00 PM, 1:00 PM – 3:00 PM', 'Thu, Nov 26: Closed', 'Fri, Nov 27: Closed'. Dec 31 for 311 lists only 'Fri, Jan 1: Closed', because Dec 31 is regular hours there.
   - The work **agrees**
6. Filter results, with PU treated as WC: services=HV,LK gives 13 of 67; services=WC gives 67; q=florence gives 2 (AL and SC); q=303 gives 3 (101 and 102 by ZIP, 303 by number); state=TN&open=1 on Dec 31 3:15 PM ET gives 7; state=ZZ&services=QQ is ignored and gives 67.
   - The work **agrees**
7. The holiday-data block holds 7 company-wide dates and all 25 branch exception lines from the spreadsheet, including Dec 26 and Jan 2 for branch 101, which have no company-wide entry. The script contains no holiday dates or hours. The how-to comment sits outside the JSON so the block still parses.
   - The work **agrees**
8. Filter changes use replaceState, leave at= and campaign parameters in place, and drop filters that are not set. The script file is external, with no inline script or style.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
