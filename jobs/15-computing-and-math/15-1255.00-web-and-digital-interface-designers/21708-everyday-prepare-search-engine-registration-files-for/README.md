# Prepare search engine registration files for launch

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21708

> **O\*NET task:** Register Web sites with search engines to increase Web site traffic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the robots file, sitemaps and search titles and descriptions needed to register a salvage yard's new website with Google and Bing. |
|:---|:---|
| Employer (invented) | Compton Hill Architectural Salvage, St. Louis, MO |
| To hand over | Zip file with web root files (robots.txt, three XML sitemaps, two ownership files) and a CSV of titles and descriptions |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Duncan <laura.duncan@comptonhillsalvage.com>  
> **To:** Ravi Jones <ravi.jones@comptonhillsalvage.com>  
> **Cc:** Joe Le <joe.le@comptonhillsalvage.com>  
> **Date:** Wednesday, May 13, 2026, 8:50 AM  
> **Subject:** Registering the new website with Google and Bing
>
> Dear Ravi,
>
> The new website should now be registered with Google and Bing. Please prepare everything Mr. Le needs in order to submit it on Monday morning. His message of yesterday is attached and sets out the files, their names and the layout of the site.
>
> I should be grateful to have the following by the end of Friday:
>
> 1. The files for the web root: robots.txt, the sitemap index, the two sitemaps and the two ownership files.
> 2. The CSV of search titles and descriptions, with one row for every main page and category page.
>
> Please send them together as one zip file, with the web root files in a folder of their own.
>
> As to stock, please submit every piece that has a page on the website and is available or on hold. Holds fall through often enough that I want those pieces found. Sold pieces remain on the website as a record, but they are not to be submitted. Work from Mrs. Spencer's export as it stood on Tuesday.
>
> The titles and descriptions are what a stranger will read before deciding whether to visit us, so please write each one for its own page. Mr. Holmes's keyword figures for the St. Louis area show the words people use when they search, and I would like you to be guided by them where they suit the page. Please say nothing in a description that the page itself does not say. Mrs. Spencer's document has the full text of each page.
>
> Mr. Le will load the files as he receives them, so they should be ready to use.
>
> Yours sincerely,
>
> Laura Duncan  
> Owner, Compton Hill Architectural Salvage  
> 2247 Papin Street, St. Louis, MO 63103

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BingSiteAuth.xml](inputs/BingSiteAuth.xml) · XML, 1 KB
- [crawl\_internal\_2026-05-12.csv](inputs/crawl_internal_2026-05-12.csv) · CSV table, 115 KB
- [google7c1e94b0d52fa836.html](inputs/google7c1e94b0d52fa836.html) · web page, 1 KB
- [joe\_le\_2026-05-12.eml](inputs/joe_le_2026-05-12.eml) · email, 3 KB
- [keyword\_stats\_st\_louis\_metro\_2026-04-21.csv](inputs/keyword_stats_st_louis_metro_2026-04-21.csv) · CSV table, 5 KB
- [robots\_live\_now.txt](inputs/robots_live_now.txt) · text, 1 KB
- [stock\_export\_2026-05-12.xlsx](inputs/stock_export_2026-05-12.xlsx) · Excel workbook, 24 KB
- [website\_copy\_2026-05-12.docx](inputs/website_copy_2026-05-12.docx) · Word document, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [compton-hill-search-registration.zip](output/compton-hill-search-registration.zip) · ZIP archive, 9 KB

Covering note. The graders had it too.

> The zip is ready for Mr. Le to load on Monday. It has the six web root files in a folder called `web-root`, with the titles and descriptions CSV beside it.
>
> **What is submitted**
> - **Pages:** 14 main pages and 12 category pages.
> - **Stock:** 99 pieces (91 available, 8 on hold), with their 301 photographs. I checked every page and stock address against Mr. Le's crawl.
> - **Left out:** the 33 sold pieces that have pages. They can still turn up in a search, because the pages remain open and linked.
> - **Not yet possible:** 12 available pieces have no page, most of them waiting for photographs. They include a 4 ft 6 in clawfoot tub (CH-1370) and an oak mantel with mirror (CH-0770).
>
> **For Mrs. Duncan to look over: titles and descriptions**
> - **Name:** your full name takes 34 of the 60 characters, so most titles end in "Compton Hill Salvage". Home and About carry the full name.
> - **Popular searches I did not use:** "salvage yard st louis" mostly means car parts, and you are not a demolition company. The Doors page never says "antique", so I wrote "salvaged".
> - **Pieces not mentioned:** chandeliers, iron gates and stained glass transoms are on the category pages, but every one online is sold.
>
> **For Mr. Le**
> - **Load `robots.txt` first.** The staging file blocks the whole site, and Google can hold an old copy for about a day. If the sitemap is refused on Monday, ask for a recrawl of `robots.txt` in Search Console and resubmit.
> - **What it blocks:** only the cart, checkout, account and search pages. The sorted and print views stay open so that Google can read their canonicals. The noindex pages stay open so that the noindex is seen.
> - **Photographs:** the crawl did not cover them, so their addresses are built from your pattern and not tested. Please open a few, especially these three with spaces or "&" in the file name:
>   - `/media/stock/ch-0464/edge%20view.jpg`
>   - `/media/stock/ch-0436/knob%20%26%20plate.jpg`
>   - `/media/stock/ch-0426/hinge%20side%202.jpg`
> - **Broken links:** the site links to two pages that do not exist, `/guides/refinishing-a-clawfoot-tub/` and `/stock/garden/`. Neither is in the sitemap.
>
> **For Mrs. Spencer:** the Reclaimed Brick page says the brick is cleaned by hand, but CH-0514 is sold uncleaned. I left "cleaned" out of that description.
>
> The file is `/work/output/compton-hill-search-registration.zip`.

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

- **Nothing**. All six website files and the titles list are complete. The 99 available or held pieces, their dates and photographs match the stock export, sold pieces are left out, and descriptions fit the limits and the page text.
- **Nothing** (counts). All six website files are correct and list exactly the 99 available or held pieces, with right dates and photographs. The 26 titles and descriptions fit the length limits and match what each page says.
- **Nothing**. All six website files and the titles spreadsheet are ready to load. The 99 available or held pieces, dates and photographs match the stock export, sold pieces are left out, and descriptions fit the limits and match the pages.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The package is ready to load: it lists exactly the right 26 pages and 99 stock items, with correct dates and all 301 photographs. The search titles and descriptions are distinct, within the length limits and true to each page. No mistakes found.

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
| What it does best | The sitemaps list exactly the 99 available or on-hold pieces with web pages, with correct dates, main addresses and photograph links. | All 99 available or held pieces with web pages are listed with correct addresses, dates and photographs, and no sold pieces are included. | The stock sitemap lists exactly the 99 eligible pieces, with correct addresses, dates and photographs, including file names with awkward characters. |
| What holds it back | No short covering note explains the choices made, and several category titles leave out St. Louis, where local searchers would look for it. | No note explains choices, such as leaving chandeliers, gates and glass knobs out of descriptions although the pages and popular searches mention them. | No short covering note tells Mr. Le what was included or left out, and a few titles are plain keyword labels. |
| Why this grade | Every file can be loaded as it stands. Stock, dates and photo links match the records, the old blocking file is properly replaced, and all 26 titles and descriptions fit the limits and stay true to their pages. | Every file can be loaded as it stands. Stock, dates and photo links match the records, awkward file names are handled, and all 26 titles and descriptions fit the limits, suit their pages and use real search terms. | Every file can be loaded as it stands. Sold and unpublished pieces are left out, dates come from the right source, and all 26 titles and descriptions fit the limits and stay true to their pages. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six website files and the titles list are correct, complete and in the requested format. The right 99 pieces are submitted, sold ones are left out, and every title and description fits the limits and matches its page.
- **Nothing** (counts). All the requested files are there and correctly named. The 99 stock addresses, dates and photographs match the export, and page addresses match the crawl. Every title and description fits the limits and reflects its page, so Mr. Le can load them.
- **Nothing**. All six website files and the titles list are complete and correctly named. The 99 unsold pieces match the stock export and site crawl, every title and description fits the limits, and the wording follows the pages.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The files are ready to load: the right 26 pages, 99 unsold pieces and 301 photographs are listed with correct dates. Every title and description fits the limits and matches its page. Nothing was found wrong, and the message flags what still needs checking.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | All 99 unsold pieces, their dates and 301 photo addresses match the stock export exactly, so the files can be loaded as they are. | All 99 available or held pieces and their 301 photographs are listed correctly, with the right dates and no sold, duplicate or missing pages. | The sitemaps list exactly the 99 eligible pieces, with correct addresses, dates and all 301 photograph links, ready to load without edits. |
| What holds it back | Some descriptions read as compressed lists, and the covering message is dense for an owner who is not technical. | Most titles repeat one shortened-name formula, and some descriptions read as plain lists rather than inviting a stranger to visit. | Some descriptions read as compressed lists of facts, and the covering message packs many technical notes together for a non-technical owner. |
| Why this grade | Every file is correct and ready to load. Titles and descriptions fit the limits, follow each page's text and use real search terms sensibly. The message flags broken links, untested photo addresses and sold-out items most people would miss. | The files can be loaded as they are, and my checks of addresses, dates, photographs and length limits found no errors. Descriptions stay true to each page and current stock, and the note flags real problems most people would miss. | Every file can be loaded as it stands. The right stock is listed, private pages are handled properly, and each page has its own truthful, search-guided description within the limits. The message also flags real problems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Stock sitemap rebuilt independently from the export: 99 addresses (91 available, 8 on hold), 301 photo addresses and every lastmod match exactly. No sold or no-page items are included.
- All 99 stock and 26 page addresses checked against the crawl: every one returns 200, is indexable, and stock addresses are self-canonical. No redirects, 404s, or sort, print or second-category copies are listed.
- Page sitemap dates compared with the last edited dates in the copy document: all 26 match.
- All XML parses, the index points to the two right sitemaps, and the namespaces and image tags are correct. The only three photo names with spaces or '&' are encoded properly.
- robots.txt: the staging block is gone, only cart, checkout, account and search are disallowed, assets, media, sort and print views are left open, and the sitemap line is correct.
- Both ownership files are byte-identical to the inputs.
- CSV: correct headings, 26 rows matching the page sitemap, valid UTF-8, longest title 60 characters, longest description 155, every title and description distinct.
- Each description read against its page's text: prices, hours, distances, percentages and claims are supported. Pieces named on category pages have stock online.
- Message claims checked: 33 sold pieces with pages, 12 available without pages, CH-1370, CH-0770, CH-0514, the two broken links, and chandeliers, iron gates and stained glass transoms all sold. All are true.
- Zip contents: six web root files in their own folder with the CSV beside it, as asked.

Inspector 2:

- Zip contents: the six web root files are in web-root/ and the CSV sits beside it. Both ownership files are byte-identical to the inputs.
- robots.txt: parsed it with test addresses. It blocks only cart, checkout, account and search. Assets, photographs, sorted views and the sitemap stay open, and the Sitemap line is correct.
- sitemap.xml: valid index pointing to both child sitemaps at the correct host.
- sitemap-pages.xml: 14 main and 12 category pages. All are indexable and self-canonical in the crawl, and all 26 lastmod dates match the copy document.
- sitemap-stock.xml: rebuilt from the export. The same 99 addresses result (91 available, 8 on hold), with no sold or unpublished pieces and no second-category duplicates.
- Stock dates and photographs: all 99 lastmod dates match the Updated column. All 301 image addresses match the Photos column, including the three names with spaces or '&'.
- Stock addresses against the crawl: all 99 return 200, are indexable and are self-canonical.
- CSV: correct headings, UTF-8 safe, 26 unique rows matching the pages sitemap. The longest title is 60 characters and the longest description is 155.
- Descriptions: read each against its page text. Prices, hours, percentages, distances and other claims are all supported by the page.
- Message claims: 33 sold pieces with pages, 12 available without pages, two 404 links, and the sold-out chandeliers, gates and stained glass transoms all agree with the export and crawl.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. sitemap-pages.xml lists exactly 26 URLs: the 14 main pages and 12 category pages in the website copy document, each at https://www.comptonhillsalvage.com with trailing slash. Privacy, terms, thank-you, cart, account, search and the price list PDF are noindex and left out.
   - The work **agrees**
2. sitemap-stock.xml lists exactly 99 item URLs: rows in the stock export with Web = Y and Status Available (91) or On Hold (8). Left out: 33 sold items with pages, and 16 items with no page (12 available, 4 sold). All 99 return 200 and are self-canonical in the crawl.
   - The work **agrees**
3. Only each item's own Web Path is listed, never its second-category address, ?view=print or ?sort= version (81 canonicalised URLs in the crawl), nor the 8 redirects or 2 not-found pages.
   - The work **agrees**
4. sitemap-stock.xml carries 301 image entries in the Google image sitemap namespace, built as /media/stock/&lt;lower-case stock no>/&lt;file name>. Three names need encoding: 'hinge side 2.jpg' (CH-0426), 'knob & plate.jpg' (CH-0436) and 'edge view.jpg' (CH-0464): spaces as %20, ampersand as &amp; or %26.
   - The work **agrees**
5. lastmod comes from Updated in the stock export for items (range 2025-09-17 to 2026-05-12) and from the last edited dates in the copy document for pages (2026-04-21 to 2026-05-11, home page 2026-05-11), not the server's 8 May 2026 stamp.
   - The work **agrees**
6. robots.txt drops the staging 'Disallow: /', applies to all user agents, blocks /cart/, /checkout/, /account/ and /search/ (blocking ?sort= and ?view=print is also reasonable), keeps /stock/, /media/ and /assets/ (including ?v= versions) crawlable, and gives Sitemap: https://www.comptonhillsalvage.com/sitemap.xml.
   - The work **agrees**
7. sitemap.xml is a valid sitemapindex with two absolute locs, sitemap-pages.xml and sitemap-stock.xml. Both ownership files are included unchanged with original names, making six files in the web root folder.
   - The work **agrees**
8. The CSV is UTF-8 with headings path,seo\_title,meta\_description and 26 rows matching sitemap-pages.xml. Every title is unique and at most 60 characters, every description is unique and at most 155, wording reflects suitable local search terms (such as 'architectural salvage st louis', 'reclaimed brick st louis', 'clawfoot tub') and every claim is found in that page's copy.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
