# Rebuild the website's A–Z index

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21690

> **O\*NET task:** Create searchable indices for Web page content.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a new A–Z index page with a type-to-filter box for a water utility's website, using its content export, search terms and house rules. |
|:---|:---|
| Employer (invented) | Tar-Neuse Water, a regional water and sewer authority, Raleigh, NC |
| To hand over | One finished web page, a-z-index.html |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **12 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tyler Welch  
> **To:** Danielle West  
> **Date:** Tuesday, November 17, 2026, 9:12 a.m.  
> **Subject:** FW: the A to Z page
>
> Hey Danielle,
>
> Can you take this one? Judith's right, nobody has touched the A–Z index since 2022. I'd skip patching it and build a new one from what's on the site today.
>
> I ran a full content export yesterday, so you don't need to dig around in the CMS. Also attached: three months of site search terms, our content guide section on the index, the live page and the stylesheet. Use the live page as your shell.
>
> Judith's ask for something people can type into is a good one. Put a filter box above the list that narrows it as you type, matching on any part of an entry.
>
> Send me back one file, a-z-index.html, finished and ready to load, with the stylesheet link left as it is. Change the "Last reviewed" date to today while you're in there. Friday's fine. I'd like it up before everybody disappears for Thanksgiving.
>
> Thanks!  
> Tyler
>
> ---------- Forwarded message ----------  
> **From:** Judith Rios, Customer Care  
> **To:** Tyler Welch  
> **Date:** Monday, November 16, 2026, 2:40 p.m.  
> **Subject:** the A to Z page
>
> Hi Tyler,
>
> My folks spend a lot of the day walking callers to pages that are already on the website. Betty had a builder this morning who searched for "impact fees", got nothing and figured we didn't have it. The A to Z page ought to catch that, but it still has COVID updates on it and half of it reads like our org chart.
>
> Could we get a fresh one that uses the words people really say? A box to type in would be great too. A lot of them are on their phones.
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [a-z-index-live.html](inputs/a-z-index-live.html) · web page, 8 KB
- [site-content-export-2026-11-16.xlsx](inputs/site-content-export-2026-11-16.xlsx) · Excel workbook, 45 KB
- [site-search-terms-aug-oct-2026.csv](inputs/site-search-terms-aug-oct-2026.csv) · CSV table, 3 KB
- [site.css](inputs/site.css) · style sheet, 4 KB
- [web-content-guide-section-9.docx](inputs/web-content-guide-section-9.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [a-z-index.html](output/a-z-index.html) · web page, 72 KB

a-z-index.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="a-z-index.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Tyler,
>
> The new A–Z index is finished and ready to load: `output/a-z-index.html`. The header, navigation, footer and stylesheet link are unchanged. To preview it on your own machine, put it in the same folder as `site.css`.
>
> **What's in it**
> - It lists all 91 public pages and forms, including the five Spanish ones, and all 21 current PDFs. Sections people would look up by themselves are in there too.
> - Every address matches your November 16 export, and none of them goes through a redirect. I couldn't click through on the live site from here.
> - Entries start with the words callers use, with our name in parentheses, such as "Impact fees (system development fees)".
> - COVID-19, LIHWAP, winter averaging, the showerhead swap, the demonstration garden and the old strategic plan are gone. Those pages are archived.
>
> **The filter box**
> - It matches any part of an entry, and it also takes words in any order, so "pay my bill" works.
> - If nothing matches, it gives the Customer Care number.
> - With scripts turned off, the box disappears and the full list still works.
> - I tested it in Chrome at desktop and phone widths, but not in Safari or on an actual phone.
>
> **Search terms**  
> I ran all 145 terms from your report through the box. Of the 52 that get no results in site search, 46 now find something. The other six:
> - **"w9", "tax id" and "fleet auction":** there is nothing about these on the public site. A W-9 on the bids page would cover the first two.
> - **"timesheet":** this is staff-only, so I left it out.
> - **"irragation meter" and "asdf":** a misspelling and a keyboard mash.
>
> **For you to know**
> - "Last reviewed" says November 17, 2026, the date of your email. Change it if you load the page on a later date and want that shown.
> - This doesn't change the search box in the header. "Impact fees" will still come up empty there, and that may be where Judith's builder looked.
> - A few PDF links have a year or quarter in the file name, and the backflow tester list (2026 Q4) is replaced every quarter. Update the link on this page whenever a new file goes up.
>
> Danielle

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every public page and current PDF is listed, every link goes to a real current address, and the type-in box finds what callers search for, including "impact fees". It displays properly at phone and desktop widths.
- **Nothing** (counts). Every public page and current PDF is listed, links match the site export, and the order is right. The type-in box finds what customers search for, including "impact fees", and works at phone width. It can go live.
- **Nothing**. Every public page and current document is listed, and every link matches a current address. The type-in box works on phones and finds "impact fees". The standard header and footer are intact and the date is updated.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The index is ready to load. It links every current public page and PDF, uses the words customers search for, and is in correct order. The filter box works, and the page fits a phone screen. Checking turned up nothing wrong.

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
| What it does best | Every eligible page, form and current PDF is listed under everyday words, with no dead, redirected or private links, and nearly every real search term finds something. | Nearly every term customers really search for, including "impact fees", "cut off" and "pay my bill", now leads straight to a correct live page. | Every eligible page and current PDF is listed under words customers really type, with valid direct links and a filter that finds nearly every real search term. |
| What holds it back | With 647 entries the unfiltered list is very long on a phone, and some broad searches return loosely related or repeated results. | At about 650 entries the unfiltered list is very long on a phone, and misspellings such as "irragation" still find nothing. | At about 650 entries the unfiltered list is very long on a phone, and some topics repeat under several near-identical entries. |
| Why this grade | The page can go live as is. I found every link valid, the alphabetical order clean, and the filter working on desktop and phone. "Impact fees" now finds the right page. Most professionals would miss some pages or rules. | It lists every public page and current form, with no bad links and no retired pages. It uses callers' own words, follows the house guide, and the filter works on phones. It can be loaded as is. | It is ready to load. I found no broken or outdated links and no ordering errors, and the content guide is followed closely. Searches that used to fail, like "impact fees", now work on phones and desktops. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every public page and current PDF is listed, the addresses match the export, and the filter works. A few phrasings like "job openings" find nothing, but "jobs" works and a failed search shows Customer Care's number.
- **Nothing** (the middle answer). Every public page and current PDF is listed, links match the export, and the filter works. A few phrasings find nothing, but "customer", "job" and "high bill" find those pages, and a failed search shows Customer Care's number.
- **Nothing**. Every public page and form is listed, every link matches the site export, and the filter works. A few phrasings find nothing, but "jobs", "customer" and "high bill" do, and a failed search shows the Customer Care number.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add or reword index entries to say "Customer service", "Job openings" and "High water bill", link each to its existing page in alphabetical place, then retest the filter.
- **12 minutes** (counts). Add or reword entries to read "Customer service", "Job openings" and "High water bill", link them to the existing pages in alphabetical order, then test each phrase in the filter.
- **12 minutes**. Add or reword entries for “customer service”, “job openings” and “high water bill”, linked to the existing pages in alphabetical order, then type each phrase into the filter to check it.

### Confirmed mistakes

Mistakes that matter:

1. Typing "customer service", "job openings" or "high water bill" into the filter finds nothing, though pages for all three exist. The old index listed the first two. The request was for the words people really say, so these wordings should be entries. *(missing)*

The verdict: The index is complete and accurate: every public page and current PDF is listed, every link matches the site export, and the filter works. Its one gap is a few everyday phrases, such as \"customer service\" and \"job openings\", that find nothing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every public page, form and current PDF is listed under callers' own words, with no dead or redirected addresses, and the filter is fast and forgiving. | Every public page and current PDF is listed under callers' everyday words, with correct links and a forgiving filter box that works well on phones. | It lists every current public page and PDF with working addresses, and its filter answers nearly every real search term, including "impact fees". |
| What holds it back | A few everyday phrases, such as "customer service", "job openings" and "high water bill", return nothing in the filter although the pages exist. | Common phrases such as "customer service", "job openings" and "high water bill" find nothing in the filter, though pages for them exist. | Everyday phrases such as "customer service", "job openings" and "high water bill" find nothing in the filter, though pages for them exist. |
| Why this grade | The page can be loaded as it stands. Its links match the site export, it follows the house guide, and nearly all real search terms find something. The few missed phrases are quick additions, and most professionals would miss more. | The page could be loaded today: complete, correctly linked, easy on a phone, and tested against real search terms. A few everyday phrases were missed, but they are quick to add and most professionals would miss more. | The page is ready to load, complete, follows the house guide and works at phone width. A few common phrases are missed, but they are quick to add, and most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Link coverage against the export: all 91 public pages, landing pages and forms are linked, including the 5 Spanish pages, and so are all 21 current PDFs.
- Link targets: all 647 links go to a current page, section anchor or PDF. None goes to a redirect, draft, archived page, staff page or superseded file.
- Section anchors: every one is linked except /emergencies/no-water#check ('Check these first'), which nobody would look up by itself. Its parent page is listed.
- Content guide wording rules: no entry is over eight words or starts with 'the' or 'a', every PDF entry ends in '(PDF)', and abbreviations are listed both ways.
- Alphabetical order: word-by-word order holds in every group and sub-list. Q and X are plain text because they have no entries, and the 0–9 group comes first.
- Spanish entries: all carry lang="es" and sit in the same alphabetical run.
- Page shell compared with the live page: header, navigation, footer and stylesheet link are unchanged, and only the content and review date differ. The date reads November 17, 2026, as asked.
- Filter in Chrome with all 145 search terms: 52 had no results in site search and 46 of those now find entries. The six that still fail are the ones the message names.
- Filter with every entry's text and every prefix of it: the entry was always found. Capitals, accents, apostrophes, hyphens and joined words such as 'cutoff' and 'e-bill' also work.
- No-match message, Clear button and entry count: the Customer Care number shows when nothing matches. The count updates after a deliberate quarter-second delay.
- Layout at 320, 375, 768, 1024 and 1280 px: no sideways scrolling, and no overlaps in the 375 and 1280 px screenshots I viewed. No script errors.
- Scripts turned off: from the code, the filter panel is hidden by default and the full list is in the HTML.
- Entry labels read against the section text in the export: no entry was found pointing to the wrong topic.

Inspector 2:

- Coverage against the export: all 91 published public pages, landing pages and forms are linked, and so are all 21 current PDFs. No draft, archived, staff, news or superseded items are linked.
- All 647 links: every path and #anchor exists in the export, and none is an old redirect address.
- Section anchors: 185 of 186 are linked. The one left out is 'Check these first', which nobody would look up by itself.
- Content guide rules: word-by-word order, eight-word limit, (PDF) endings, lang=es on Spanish entries, Q and X as plain text, and the 0–9 group first all pass.
- Page shell: header, navigation, footer and stylesheet link are identical to the live page. The only change outside the content area is the style block and the reviewed date, now November 17, 2026.
- Filter in Chrome with all 145 search terms: 52 had no site-search results, 46 of those now match, and the six misses are the ones the message names.
- About 6,200 random fragments of entries typed into the filter: every fragment with letters or numbers found its entry. Only lone punctuation failed.
- Other everyday phrases typed into the filter: most work, but 'customer service', 'job openings' and 'high water bill' return nothing.
- Layout at 1280, 768, 390 and 320 px: no sideways scrolling, and the filter, Clear button and count display correctly.
- Scripts turned off: the filter box is hidden and the letter row still shows.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 91 pages must each be linked at least once: 70 pages, 11 landing pages and 10 forms that are Published and Public in the Nodes sheet, after leaving out Home, Search results and the A–Z index itself. The 91 include 5 Spanish pages (/es, /es/pagar-factura, /es/ayuda-para-pagar, /es/iniciar-servicio, /es/emergencias), whose entries carry lang="es".
   - The work **agrees**
2. 21 current PDFs must each be linked under /files/ with entries ending in (PDF). Three superseded PDFs stay out: the FY2026 rate schedule, the 2025 Consumer Confidence Report and the 2021 standard specifications.
   - The work **agrees**
3. Nothing links to the 16 news posts, 5 drafts, 8 archived pages or 5 staff pages. Of the 63 entries in the 2022 index, only /wastewater is still a current address; 56 use addresses that now redirect and must be replaced by their targets, and 6 have no current page (COVID-19, Demonstration Garden, LIHWAP, Showerhead Swap, Strategic Plan, Winter Averaging) and drop out.
   - The work **agrees**
4. Customers' words that return no search results get their own entries, each linked to the right page: impact fees to /development/system-development-fees; jobs or employment to /about/careers; forever chemicals to /water-quality/pfas; purple pipe to /at-home/reclaimed-water; landlord to /service/landlords; FOG to /at-home/fog and /business/grease-control; CCR to /water-quality/report; cancel service to /service/stop.
   - The work **agrees**
5. Topics that sit inside a page link to the section: AutoPay or bank draft to /billing/pay#autopay; trash to /about/other-services#trash; death of an account holder to /service/account-changes#death; brown water to /water-quality/discolored-water#brown; fences to /development/easements#structures; PRV to /emergencies/no-water#high-pressure; compost to /wastewater#biosolids. The export lists 186 anchors, and any fragment used must be one of them.
   - The work **agrees**
6. Topics with several destinations are grouped under one topic line. For example, grease covers the household page, the cooking oil drop-off and the food service program; pools cover filling, draining and the sewer credit at /billing/adjustments#pool-fill; meters cover reading, testing, hydrant meters, irrigation meters and the smart meter project at /projects/ami.
   - The work **agrees**
7. Order is word by word, ignoring capitals and punctuation, with 811 (to /development/locates) in a 0–9 group ahead of A. All 26 letters show in the letter row, and any letter with no entries, most likely X, is plain text.
   - The work **agrees**
8. The page keeps the supplied header, navigation, footer and site.css link, has a labeled filter box that matches any part of an entry, shows the whole index with scripts off, works at phone width and by keyboard, and reads Last reviewed: November 17, 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
