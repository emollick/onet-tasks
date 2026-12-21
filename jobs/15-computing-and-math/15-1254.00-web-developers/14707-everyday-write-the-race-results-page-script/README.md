# Write the race results page script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14707

> **O\*NET task:** Write supporting code for Web applications or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the JavaScript that scores a race from its timing data and runs a searchable, sortable results page for a small Denver race timing company. |
|:---|:---|
| Employer (invented) | Split Rail Race Timing, Denver, CO |
| To hand over | Zipped site folder with the results script and two working race pages |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Gardner <regina@splitrailtiming.com>  
> **To:** Sean Hudson <sean@splitrailtiming.com>  
> **Cc:** Alejandra Ryan <alejandra@splitrailtiming.com>  
> **Date:** Monday, January 12, 2026, 8:52 AM  
> **Subject:** Script for the new results page
>
> Sean,
>
> Alejandra has finished the layout for the new results page. It needs the JavaScript behind it. I want Cold Feet up on it by Thursday in place of the PDF.
>
> Write js/results.js. It should read the race's data file, score the race by our scoring sheet, and fill in the page, including the award winners.
>
> What people need to be able to do:
>
> - Switch distance.
> - Find a runner by name or bib. Part of a name should work, and so should Nunez for Nuñez.
> - Narrow the list by division and age group, together with the search. Places stay the runner's real places.
> - Sort by any column heading, both directions. DNF and DQ stay at the bottom.
> - Copy the address and send it to someone who then sees the same distance, filters, search and sort.
>
> The same script has to run every race we do, so nothing about Cold Feet goes in it. Make a copy of results.html for each race, pointed at its data file: cold-feet-2026.html and berkeley-4mile-2025.html. Berkeley has one distance and different age groups. Nancy's award list from that day is attached, and the page should match it.
>
> Kelly opens these pages straight from the folder on the finish line laptop, with no internet, so they have to work by double-clicking the file. Plain JavaScript, no libraries and nothing to build. Most runners will be on their phones.
>
> Leave the data files alone. If you need to change the HTML or CSS, keep it small and tell Alejandra what you changed.
>
> Send me the whole site folder as a zip, ready to upload.
>
> Attached: site folder (results.html, css, data), Scoring and Posting Sheet, Berkeley award list
>
> Regina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Berkeley award list 2025-12-13.pdf](inputs/Berkeley%20award%20list%202025-12-13.pdf) · PDF, 35 KB
- [Scoring and Posting Sheet.docx](inputs/Scoring%20and%20Posting%20Sheet.docx) · Word document, 38 KB
- [site/css/results.css](inputs/site/css/results.css) · style sheet, 5 KB
- [site/data/berkeley-4mile-2025.js](inputs/site/data/berkeley-4mile-2025.js) · JavaScript code, 27 KB
- [site/data/cold-feet-2026.js](inputs/site/data/cold-feet-2026.js) · JavaScript code, 52 KB
- [site/results.html](inputs/site/results.html) · web page, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [split-rail-site.zip](output/split-rail-site.zip) · ZIP archive, 26 KB

Covering note. The graders had it too.

> Regina,
>
> The site folder is zipped and ready to upload. Cold Feet and Berkeley both run on the same `js/results.js`, and nothing about either race is in the script.
>
> **Checks**
> - **Berkeley:** the award winners match Nancy's list on all 24 names, places and times.
> - **Cold Feet:** I had no award list to compare against. I scored both distances a second time with separate code, and every row and award agreed. Please have Nancy look over the winners before Thursday.
> - **Browsers:** I opened the pages straight from the folder in Chrome, at desktop and phone screen sizes. I had no iPhone or Safari here, so please try one real iPhone before you post it.
>
> **Before Thursday**
> - **Names to fix:** six Cold Feet names came through in all lower case or all capitals. The page shows them as exported, so fix them on the timing laptop and re-export:
>   - 10K: 120 rachel bennett (first in Women 60-69, so she's on the awards list) and 200 MARISOL NELSON
>   - 5K: 329 CRAIG HARRIS, 430 priya graves, 450 KEVIN MADDOX and 476 zoe becker
>   - Berkeley has two as well: 20 patrick lindqvist and 122 LEAH SULLIVAN
> - **Kelly:** unzip the folder first. The pages won't work from inside the zip.
>
> **How it behaves where the request left room**
> - **Bib search:** it shows the exact bib if someone has it. Otherwise it shows bibs starting with those digits.
> - **Name sort:** it goes by last name, with "Name withheld" after the named finishers.
> - **Clear:** it resets the search and filters but keeps the distance and sort.
> - **Award ties:** the sheet doesn't say what to do with a tie for the last award. The page lists both runners. It hasn't come up in either race.
>
> **For Alejandra**
> - **One HTML change, no CSS change:** `<body>` is now `<body hidden>`, with a short comment, in `results.html` and both race pages. The script shows the page once the real results are in. Without it, a slow phone shows "Sample Race" and the sample runners first.
> - **Seeing your sample layout:** `results.html` now says the results could not be loaded, because it has no data file. To see the sample layout again, take out `hidden` and the `results.js` line.
> - **Phone columns:** your layout hides Bib, Age, Town, Gun and Pace on phones, so people can't sort by those there. A shared link sorted by one of them opens in the right order but shows no arrow. I left that as you designed it.
>
> **Next race:** put its export in `data/`, copy `results.html`, and change `RACE-FILE` near the bottom to the new file's name.
>
> Files are in output/:
> - split-rail-site.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both race pages open by double-click, score correctly and match Nancy's award list. Search, filters, sorting and shared links all work. The missing note to Alejandra concerns a one-word change, explained in the file itself.
- **Nothing** (the middle answer). Both race pages open by double-click. Every place, time and award matched my own scoring and Nancy's list, and search, filters, sorting and shared links work. The unannounced layout change is one commented word and stops nobody uploading.
- **Nothing**. Both race pages open by double-click, score correctly, match Nancy's award list, and search, filter, sort and share as asked. The missing note about a one-word layout change doesn't stop the site being uploaded.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Send Alejandra a short note saying the page now starts hidden until the script runs, why, and how to see her sample layout again in results.html.
- **10 minutes** (counts). Write Alejandra a short note saying the page now starts hidden and why, that her template shows the error message without race data, and how to see her sample layout.
- **12 minutes**. Make results.html show Alejandra's sample layout again, check both race pages still work, re-zip the site, and send her a short note listing the page changes and why.

**Confirmed mistakes**

Mistakes that matter:

1. The page layout file was changed so the page stays hidden until the script runs, but no note tells Alejandra, as the request required. Her template now opens to a "could not be loaded" message instead of her sample layout. *(missing)*

The verdict: The results pages work when opened straight from the folder: places, times and award winners are correct, Berkeley matches the award list, and search, filters, sorting and shared links work. The one gap is that Alejandra is not told about a small HTML change.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Scores both races by the sheet, matches Nancy's award list line for line, and handles search, filters, sorting and shareable links reliably. | Scoring follows the sheet exactly, and the Berkeley page reproduces Nancy's award list name for name and second for second. | Scoring follows the sheet to the hundredth, and the Berkeley page matches Nancy's award list exactly while search, filters, sorting and shared links all work. |
| What holds it back | It changed the shared page template without telling Alejandra, whose sample layout now opens to a "could not be loaded" message. | No note tells Alejandra the page is now hidden until the script runs, so her template opens to an error message. | The page template was changed to start hidden and nobody told Alejandra, so her sample layout now opens to an error message. |
| Why this grade | Both race pages work by double-clicking, the awards match the official list, and every requested feature worked when tried. The missing note about a one-line template change is a real lapse, but one email fixes it. | Both race pages open by double-click, score correctly, and search, filter, sort and share as asked, including on phones. The missing note about a one-line HTML change is a real slip but takes one email to fix. | Both race pages open by double-click, score correctly and do everything runners need, with care for phones and shared links. The missing note about a one-line template change is a real but quickly fixed lapse. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both race pages open by double-clicking, follow the scoring sheet, and match Nancy's Berkeley award list. Search, filters, sorting and shared links worked when tried. The zip is ready to upload.
- **Nothing** (counts). Both race pages open straight from the folder and look right. Berkeley's winners match Nancy's list, and the search, filters, sorting and shared links I tried worked. The zip is complete and ready to upload.
- **Nothing**. Both race pages open straight from the folder. Berkeley's winners match Nancy's list, and search, filters, sorting and shareable links are all there. The scoring follows the company's sheet, and the one small layout change is explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The results pages work as asked. Every place, time and award matches an independent rescoring, and Berkeley matches the attached award list. Search, filters, sorting and shared links all work when opened straight from the folder. No mistakes were found.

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
| What it does best | Scores both races exactly by the scoring sheet, matches Nancy's award list in full, and runs any race from one script. | Scoring follows the sheet to the hundredth, and the Berkeley page matches Nancy's award list on every name, place and time. | It scores both races exactly by the scoring sheet, matches Nancy's award list, and runs by double-click with every view shareable by link. |
| What holds it back | It was not tried on an iPhone or in Safari, though most runners will open it on phones; the message says so. | It was never tried on an iPhone or in Safari, though most runners will use phones; the message says so openly. | It was not tried on an iPhone or Safari, and phone users get no arrow when a shared link sorts by a hidden column. |
| Why this grade | Everything requested works when the page is opened from the folder: scoring, awards, search, filters, sorting and shareable links. Tricky timing rules are handled correctly, page changes are tiny, and the message flags names to fix before posting. | Everything asked for works by double-clicking the file: correct places and awards, forgiving search, sorting and shareable links. It also flags badly typed names and states its one small page change. Most professionals would miss some detail. | Everything asked for works, and the tricky timing, tie and award rules are handled correctly. The changes to Alejandra's layout are tiny and explained, and the message flags misspelled-case names and untested phones before posting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scored both races independently from the raw exports. All 380 posted rows in Chrome matched on order and places; finishers also matched on chip, gun, pace, division, age group and town. No differences.
- Berkeley awards: all 24 names, places and times match Nancy's list in the PDF.
- Cold Feet awards: 15 groups for the 10K and 18 for the 5K match my own scoring, including overall winners being removed from age group awards and 'Name withheld' winners.
- Scoring edge cases all handled per the sheet: missing start reads, a start before the gun (bib 474), a tie to the hundredth (bibs 418 and 454), no age (bib 359), missing towns, withheld names, DNS left out, DNF and DQ in bib order.
- Search: Nunez, NUÑEZ, partial names, O'Brien with straight or curly apostrophe or none, Van Dyke, Hart-Lewis, exact bib and bib prefix all work as the message describes.
- Division and age group filters combine with the search, and runners keep their real places.
- Sorted all 10 columns in both directions. DNF and DQ stayed at the bottom each time.
- Opened a copied address in a new page: distance, filters, search and sort were all restored. Reload, Back, Clear and special characters also work.
- Opened the pages by file:// at 1200 px and 375 px wide: no script errors, and the distance bar is hidden for Berkeley.
- Compared the site folder with the inputs: data and CSS are unchanged, the only HTML edits are the disclosed body change and the data file name, and nothing about a race is in results.js.
- Message claims checked: the six Cold Feet and two Berkeley names with wrong capitals are correct and complete, rachel bennett is on the awards list, and results.html shows the load message as stated.

Inspector 2:

- Rescored both races from the raw exports with my own code and compared every cell in Chrome opened from file://: 10K 104 rows, 5K 146 rows and Berkeley 130 rows, with no mismatches.
- Compared the award blocks: Cold Feet 10K and 5K match my scoring, and Berkeley matches all 24 names, places and times on Nancy's list.
- Edge cases in the data came out per the scoring sheet: start read before the gun, no start read, tie at 128, missing age, missing town, withheld names, DNF/DQ last and DNS omitted.
- Clicked all ten column headings in both directions at each distance: order is correct, aria-sort is correct, and DNF/DQ stay at the bottom.
- Ran about 40 searches: Nunez finds Nuñez, and partial names, O'Brien with straight or curly apostrophe, Hart-Lewis, Van Dyke, exact bib and bib prefix all work. Real places are kept.
- Set distance, search, division, age group and descending sort together, then opened the copied address in a new page: same rows and same controls.
- Clear, reload, distance switching, the empty message and the hidden distance bar for Berkeley all behave as described.
- Compared the site folder with inputs: data files and CSS are unchanged, and the only HTML edits are the disclosed body hidden line and the data file name in each race page.
- Checked the script for race-specific content, libraries and network calls: none found.
- Checked the message's list of badly capitalised names against the exports: six in Cold Feet and two in Berkeley, all correct.
- Viewed desktop and phone screenshots: readable, with Alejandra's phone columns. On narrow phones the table scrolls slightly inside its own scroll box.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row counts: Cold Feet 10K lists 104 runners (100 finishers, 3 DNF, 1 DQ; 8 DNS left out); 5K lists 146 (145 finishers, 1 DNF; 12 DNS left out); Berkeley 4 Mile lists 130 (128 finishers, 2 DNF; 9 DNS left out). From status in the data files and the posting rules.
   - The work **agrees**
2. 10K winners: bib 181 Miguel Stewart is 1st at 36:08 chip, 36:09 gun, pace 5:49. First woman is bib 227 Erin Larsen, 10th place, 39:31 chip, 39:35 gun, pace 6:22. Times round up to the next second.
   - The work **agrees**
3. 10K Women Overall awards go by gun time: 227 Erin Larsen 39:35, 140 Daniela Sandoval 42:11, 176 Veronica Sandoval 43:37. Bib 189 Priya Castellanos is 3rd woman by chip (43:32) but 4th by gun, so she wins Women 20-29 instead.
   - The work **agrees**
4. 5K overall awards: Women 347 Camille Stewart 20:36, 469 Kristin White 20:58, 411 Stephanie Dunn 21:06. Men by gun time are 401 Trevor Larsen 17:53, 377 Trevor Graves 17:59, 426 Travis Kelley 18:00, although Kelley is 2nd and Graves 3rd by chip (17:57 and 17:59).
   - The work **agrees**
5. 5K bibs 418 Sarah White and 454 Laura Rogers match to the hundredth on chip time and share place 128; the next runner is 130.
   - The work **agrees**
6. Start rule: runners with no start read (10K bibs 149 and 175; 5K 307 and 369; Berkeley 64 and 93) and 5K bib 474, whose start read of 09:19:57.24 is before the 09:20 gun, have chip time equal to gun time. Bib 474 posts 27:57 for both and wins Women 14 & under.
   - The work **agrees**
7. Privacy and missing age: bibs 153 (10K), 308 and 358 (5K) and 33 (Berkeley) post as Name withheld with no town. Bib 308 still wins Men 15-19 in the 5K at 27:57. 5K bib 359 Ava Walker has no age, so she is 78th with a division place and no age group.
   - The work **agrees**
8. Berkeley page matches the attached award list: Women Overall 35 Erin Larsen 26:13, 160 Daniela Trujillo 26:19, 142 Veronica Wilson 27:13; Men Overall 86 Marcus Lindqvist 23:06, 38 Trevor Larsen 23:17, 50 William Barrett 23:19; age groups two deep; no distance buttons.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
