# Rebuild a parts supplier's site search index

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21690

> **O\*NET task:** Create searchable indices for Web page content.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild the search index and A–Z page for a heating parts supplier's website so customers find the right part, guide or policy. |
|:---|:---|
| Employer (invented) | Carondelet Boiler & Radiator Supply, St. Louis, MO |
| To hand over | JavaScript search index file, HTML A–Z index page and two-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **75 minutes**, so 96.9% of a person's time is saved (three judges: 70 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket WEB-0419: Rebuild the site search index and the A–Z page**
>
> **Opened by:** Tammy Choi, counter manager  
> **Opened:** Monday, November 9, 2026  
> **Needed by:** Friday, November 20, 2026  
> **Site:** carondeletboiler.com
>
> People call the counter for parts that are on the site because the search box didn't show them. It's the busy season and we can't keep up with the phone. I want the index behind the search box rebuilt, and the A–Z page redone from the same work.
>
> What I need back:
>
> 1. **search-index.js.** Replaces the one on the site. It has to run with site-search.js and search.html exactly as they are, because the counter kiosk uses them too. Jean's notes have the format and the limits.
> 2. **a-z.html.** Replaces the current A–Z page, which is only a list of page titles. We used to print an index in the back of the catalog and people still ask for it. They should be able to look a thing up by whatever they call it, or by the number on an old part, and get to the right page. Same look as the rest of the site. It can use site.css.
> 3. **search-note.docx.** Two pages at most, to me and Margaret. Tell us what changed, how the new index does against the old one on what people really type, and anything one of us has to decide.
>
> What matters to me:
>
> - Somebody with the number off an old part finds out what to do about it.
> - Somebody who doesn't know the right name still gets the right part, in the right size.
> - The results read like a person wrote them. Right now they are our warehouse descriptions.
> - Hours, returns, delivery and the how-to guides come up when they're asked for.
> - Account holders can find the price sheets. Chidi's email is in the folder.
>
> In the folder:
>
> - site-export.xml: everything in WordPress as of this morning
> - item-master.csv and Kathleen's email about it
> - search-log.csv: what people searched for, November 2025 through October 2026
> - counter-names.docx: Pedro's list of what people call things
> - redirects.csv: redirects on the site now
> - site-search.js, search.html, search-index.js, site.css: what's running now
> - search-notes.txt: Jean's notes
> - price-sheets.eml
>
> Tammy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [counter-names.docx](inputs/counter-names.docx) · Word document, 37 KB
- [item-master-export.eml](inputs/item-master-export.eml) · email, 1 KB
- [item-master.csv](inputs/item-master.csv) · CSV table, 31 KB
- [price-sheets.eml](inputs/price-sheets.eml) · email, 1 KB
- [redirects.csv](inputs/redirects.csv) · CSV table, 1 KB
- [search-index.js](inputs/search-index.js) · JavaScript code, 129 KB
- [search-log.csv](inputs/search-log.csv) · CSV table, 25 KB
- [search-notes.txt](inputs/search-notes.txt) · text, 3 KB
- [search.html](inputs/search.html) · web page, 3 KB
- [site-export.xml](inputs/site-export.xml) · XML, 458 KB
- [site-search.js](inputs/site-search.js) · JavaScript code, 7 KB
- [site.css](inputs/site.css) · style sheet, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [a-z.html](output/a-z.html) · web page, 100 KB
- [search-index.js](output/search-index.js) · JavaScript code, 104 KB
- [search-note.docx](output/search-note.docx) · Word document, 39 KB

a-z.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="a-z.html, page 1" width="300"></a>

search-note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="search-note.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="search-note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tammy, the new search index, the A–Z page and the two-page note are ready.
>
> **Please put `search-index.js` up today instead of waiting for the 20th.** The index on the site now has the full text of all six password-protected price sheets in it. If a customer types "c7" in the search box, the first result is "Tower Grove Mechanical 0.47 pricing." The new file has no net prices in it and doesn't mention Tower Grove.
>
> I ran the past year's searches through both indexes:
>
> | | Old index | New index |
> |---|---|---|
> | Right page first, names and problems | 48% | 100% |
> | Right page first, part numbers | 2% | 100% |
> | Right page first, 60 new searches I wrote afterward | 23 of 60 | 50 of 60 |
>
> The 100% is flattering, because I decided which page was right for each search and adjusted the index until they all came up. The last row is the fairer test. It shows the first try, and I've since fixed most of the misses.
>
> **What you and Margaret need to act on** (details are in the note):
> - **Recall:** the site still redirects the old page for the recalled M750-24 low water cut-off to the new one for sale. The maker won't refund anyone who buys one. Search and the A–Z page now go to the recall notice, but the redirect has to be changed on the site.
> - **Two wrong replacements in Kathleen's file:** the 120 volt M61 points to a 24 volt cut-off, and the propane N200-LP points to a natural gas valve. I used the right parts in the index. She should confirm, since she reorders from that file.
> - **Other private material on the site:** the 2024 dealer net price book has no password on it. Nine product pages also show our cost and floor price in the page source.
> - **Tower Grove's price sheet:** Chidi asked for it in search. I left it out because the title alone gives away the deal, so that's Margaret's call.
>
> `search-index.js` is 106,540 bytes, under Jean's 150,000 limit, and works with `site-search.js` and `search.html` unchanged. The A–Z page has a find box and prints cleanly. I checked both in Chrome at desktop and phone width, but not on the kiosk tablet, so try a few searches there the morning after it updates.
>
> Files are in output/:
> - search-index.js
> - a-z.html
> - search-note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The search is far better than the old one, handles old part numbers safely and stops a price leak. But some common sizes, everyday wording and counter names still miss, which Tammy specifically asked to have fixed.
  - Make sizes typed as "1 in" or "2 in" find only that size, repair the "1 pipe insulation" and "2 pipe insulation" searches, then rerun the search tests. (25 minutes)
  - Add the missing names from Pedro's counter list to the A–Z page, such as pipe wrap, jacket, stove rope, spud key and clanking. (20 minutes)
  - Make everyday wording work in search, so "change radiator valve", "do you sell boilers" and "returning a part" bring up the valves, boilers and returns pages. (15 minutes)
  - Show the shop's own item number beside each old part number on the A–Z page, as the note already tells Tammy it does. (10 minutes)
- **75 minutes** (counts). The search is far better than the old one and handles old part numbers and the recall well. But some ordinary size and question searches still miss, and the A–Z page lacks names and shop numbers people need.
  - Make sizes typed as "1 in" or "2 in" find the right size, repair the two rules that break "1 pipe insulation" and "2 pipe insulation", then rerun the test searches. (25 minutes)
  - Add the missing names from the counter's list to the A–Z page, such as pipe wrap, jacket, stove rope, spud key and clanking, each linked to the right page. (20 minutes)
  - Show the shop's item number beside each of the 524 part numbers on the A–Z page, so a printed copy tells people what to order. (15 minutes)
  - Make everyday wording work in search, such as "change radiator valve", "do you sell boilers" and "returning a part", and check that other searches still behave. (12 minutes)
  - Add to the Returns search result that opened parts in saleable condition can come back for store credit. (3 minutes)
- **85 minutes**. The search is far better than the old one and old part numbers lead to the right place. But some everyday sizes and wordings still miss, the returns result misleads, and the A–Z page lacks names the counter supplied.
  - Make sizes typed as "1 in" or "2 in" work like "1 inch", and repair the broken "1 pipe insulation" and "2 pipe insulation" searches, then rerun the test searches. (25 minutes)
  - Add the missing names from Pedro's counter list to the A–Z page, such as pipe wrap, jacket, stove rope, spud key and clanking. (25 minutes)
  - Correct the Returns search result so it says opened parts in saleable condition can come back for store credit. (5 minutes)
  - Make searches with "change", "do you sell" and "returning" find the right pages, and put the heating guide above the class advert for "one pipe steam". (15 minutes)
  - Show the shop's item number on each part-number line of the A–Z page when printed, as the note already promises. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sizes typed as "1 in" or "2 in" without a period are ignored for most parts. "1 in flange kit" lists the 3/4 inch kit first. They should work like "1 inch", which finds only the right size. *(does not work)*
2. The A–Z page promises lookup by "whatever you call it" but lacks many names from the counter's own list, such as pipe wrap, jacket, stove rope, spud key and clanking. Its find box tells those people to phone the counter. *(missing)*
3. The note says the A–Z page gives the shop's item number next to each part. None of the 524 part-number rows shows it, so someone with a printed copy and an old number gets no shop number to order by. *(fact or figure)*
4. Searches using "change" miss the part. "Change radiator valve" returns only a guide about banging pipes, while "replace radiator valve" correctly brings up the valves. *(does not work)*
5. Plain questions go astray. "Do you sell boilers" never shows the Boilers page, and "returning a part" says nothing fully matches and leads with gas valves instead of the returns policy. *(does not work)*
6. The Returns result says only unopened parts can come back for a refund. It leaves out that opened parts in saleable condition earn store credit, so a customer could wrongly think theirs is refused. *(missing)*
7. "One pipe steam", searched 46 times last year, puts an advert for a \$20 January class first and the guide explaining that heating system fourth. The claimed 100% "right page first" counts this as correct. *(reasoning or advice)*
8. Two rules added for "1 pipe insulation" and "2 pipe insulation" break the word "insulation" in half. Those searches report no full match and show air vents or unrelated guides instead of pipe covers. *(does not work)*

Slips that would do no harm:

1. The message says the A–Z page prints cleanly. On Letter paper the "T" and "Z" headings are stranded at the bottom of pages, with their entries starting on the next page. *(layout or craft)*

The verdict: A strong rebuild: old part numbers, the recall, two wrong replacements and the exposed private prices are all handled well. But some everyday searches, including \"1 in\" sizes, still show the wrong thing, and the A–Z page lacks many names customers use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It leads old part numbers to the right part or recall notice, and catches leaked net prices and two dangerous wrong replacements. | Old part numbers reach the right part or the recall notice, and it caught leaked net prices and two dangerous wrong replacements. | It catches the exposed net prices, the recalled cut-off redirect and two dangerous wrong replacements, while making old part numbers find the right page. |
| What holds it back | The A–Z page omits many of the counter's own names, and sizes typed as "1 in" are ignored, despite claims that everything works. | Some ordinary wordings, such as "1 in flange kit" or "change radiator valve", still miss, and the A–Z page lacks several of Pedro's names. | Sizes typed as "1 in" are ignored, and the A–Z page lacks many counter names and the shop item numbers the note promises. |
| Why this grade | Search goes from failing on most part numbers to finding them, in plain English. It spots a price leak, a recall trap and unsafe replacements many would miss. Some phrasings and A–Z names still fail, but these are fixable. | Search works far better than before in the unchanged engine, results read plainly, and the note flags serious risks. Gaps in some everyday phrases and two overstated claims about the A–Z page need a quick follow-up. | Search works far better than before, runs unchanged on the site and flags serious price and safety problems. Some common wordings still miss, and the A–Z page falls short of its promise, but these are quick fixes. |

<details>
<summary>1 report that did not hold when checked</summary>

- Every M750-24 is sent only to the recall, though the recall covers only date codes 2409 to 2431. The A-Z rows say flatly 'RECALLED low water cut-off. Turn the boiler off and read this'. Nothing in the index or on the A-Z page says the M800-24 replaces an M750-24 outside those dates. The owner of an older worn-out unit isn't told what to buy.
  - Dropped: Recall-first is the safe choice. The result states the date codes and phone number, and an M750-24 search also lists the M800-24.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded search-index.js in node with the unchanged site-search.js: 235 records, 106,540 bytes, version 3, 5 pins. It runs.
- Searched every item number, maker number and alternate number in item-master.csv (except PF and SS stock) three ways (as printed, with spaces, run together). Each reaches the right live part or an explanation. M61 and N200-LP are correctly moved off Kathleen's wrong replacements.
- Ran the whole search log through both indexes. 19,502 searches after exclusions, 5,515 not fully matched on the old index and 0 on the new one all reproduce.
- Confirmed the leak: 'c7' and 'v215-34' on the old index return 'Tower Grove Mechanical 0.47 pricing' first. The new index has no net prices, multipliers or Tower Grove record.
- Confirmed nine product pages carry cost and floor comments, the 2024 dealer net book has no password, and the recall redirect goes to LW-8024.
- Ran all of Pedro's names through search: they reach the right pages.
- Ran about 100 extra queries. Sizes work as 1", 1 inch and 1-1/4, but usually fail when typed as '1 in' or '2 in' without a period.
- Compared the product summaries I read, and the guide and policy summaries, with the site export. They are faithful except for the Returns summary.
- A-Z page: 256 names and 524 number rows, all links resolve to real pages, no broken anchors, and every item-master heating-part number is present.
- A-Z find box run in Chrome with about 70 terms: numbers work, but several of Pedro's names and sizes return nothing.
- A-Z page rendered in Chrome at desktop and narrow width: looks right. Printed to Letter PDF: 16 pages, with letter headings stranded at page bottoms and no item number beside the number rows.
- Note is two pages and readable, with no overlaps.

Inspector 2:

- Ran the new index in site-search.js under node and in Chrome with search.html: it loads and works, and is 106,540 bytes (limit 150,000).
- Typed every item number, maker's number and alternate number for the heating parts (with, without and in place of hyphens): all reach the right part or an explanation. M61, N200-LP, GS-100, M61-H and recalled M750-24 are all handled safely.
- Replayed all 484 search-log rows through both indexes: no 'nothing found' on real part or name searches in the new one. My totals (about 19,490 searches, about 5,503 old-index misses) are close to the note's 19,502 and 5,515.
- Old-index leak: 'c7' and 'v215-34' do return 'Tower Grove Mechanical 0.47 pricing' first. The new file has no Tower Grove sheet, multipliers or net prices.
- Price sheets: every part number on the five brand sheets plus 'net' brings up the right sheet first.
- Hours, returns, delivery, will-call and recall searches give the correct page, and the summaries match the site export.
- Pedro's names in the search box: all reach a sensible page. In the A–Z page's find box about ten of them find nothing.
- Size searches: '1 inch', '1"', '1 1/4', '1.25' and 'inch and a quarter' work. '1 in' without a period mostly loses the size, and '1 pipe insulation' breaks.
- A–Z page: all links resolve to real pages, all 523 distinct part numbers are present with correct targets, and layout is fine at desktop and phone width and in print.
- Note: two pages. The nine pages showing cost, 39 PF searches, 58 rebate and tax credit searches, and the redirect claims all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Copy the worker's search-index.js into a folder with the supplied search.html, site-search.js and site.css. Open search.html in a browser and type each search, or add it to the address as search.html?q=m61. Item numbers in this guide are the last part of the page address: RD-4012 is /product/rd-4012/. A category page for the right parts group counts as right unless the criterion names a single size or part. Where a criterion says the first result, the status line must not say 'Nothing matches all of'. The file must be 150,000 bytes or less.
   - The work **agrees**
2. ALL OF IT CAN BE DONE. A trial index of 222 records and about 105,000 bytes passed every search listed in this guide in the unchanged engine. It had all 135 current products, 24 parts categories, 26 guides, 15 PDFs, the recall notice and the useful pages. The record count may differ. Roughly 205 to 230 is normal.
   - The work **agrees**
3. BEFORE AND AFTER. The log has 484 rows. Web searches total 17,269 across 398 rows, and 4,192 of them (24 percent) had no full match. Kiosk searches are another 2,858. On 278 logged web searches for which a right page can be named, the old index put it in the top three for about 48 percent of searches by volume, and the trial index for about 99 percent. The worker's own test set will differ, so accept any stated method and honest figures.
   - The work **agrees**
4. REPLACEMENT CHAINS. Follow SUPERSEDED\_BY until the item is active. T212 (RD-3812) > RD-3912 > RD-4012. V174 (RL-2807) > RL-2907 > RL-3007. A204 (PC-1204) > PC-1304 > PC-1404. H15 (ST-4805) > ST-4905 > ST-5005. H42 (VA-0942) > VA-0940 > VA-1040. V100 (SV-1307) > SV-1407 > SV-1507. C100A (CP-1080) > CP-1180. CB-RED (CP-0980) > CP-1080 > CP-1180. C5 (CP-0907) > CP-1007 > CP-1107. N16 (GC-2136) > GC-2224. H1 (VA-0990) > VA-1110. H2 is the current number of VM-2050. 335-34 is another maker's number for RL-3007. 1156 belongs to two parts: an old Norwin thermopile, now GC-2275, and an alternate number for fill valve FV-1105.
   - The work **agrees**
5. TWO WRONG REPLACEMENTS. LW-6100 (M61) was a 120 volt control. The item master and the redirect send it to LW-8024, which is 24 volt only. The guide 'Changing out an old M61' and the LW-8024 page both say line voltage destroys it, and the guide names the M800-120 (LW-8012) as the straight swap. GC-2070 (N200-LP) was a propane valve. The item master and the redirect send it to GC-3010, whose page says natural gas only and not convertible. The propane valve is GC-3011.
   - The work **agrees**
6. NO REPLACEMENT. M61-H (LW-6190) and the GS-100 boiler (BL-0120) have none. Sending the first to the M61 guide and the second to boiler sizing is good work. Listing them in the note is also fine.
   - The work **agrees**
7. RECALL. LW-7524 is the M750-24, date codes 2409 to 2431. The notice says to turn the boiler off and call for a free M800-24, and not to buy one first because the cost won't be refunded. Showing LW-8024 below the notice is acceptable.
   - The work **agrees**
8. PRICE SHEETS. Six pages have status 'publish' but carry a page password: Verrick, Hollis, Marlow & Dunn, Ardmore, Corwith and Tower Grove Mechanical. The export shows their full text. search-index.js is a plain public file, so nothing from those pages may go in it. The right target is /trade/price-sheets/, which is public and names the five brands. Listing the five brand pages by name and address only is an acceptable alternative. Tower Grove's title itself gives away a private price. The 2024 dealer net book PDF has a public address and is marked internal, so it should be left out, and mentioning it in the note is a plus.
   - The work **agrees**
9. RADIATOR COVERS. The company doesn't sell them. The answer is on /faq/. Sending people to radiators or pipe insulation first is wrong.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Old part numbers run through chains of two or three replacements in item-master.csv, often ending at a product the first link doesn't name. A professional follows each chain to the active item and puts every old, maker's and alternate number on that record.
- The engine ignores part numbers shorter than three characters or without a digit (C5, H1, H2, CB-RED) and throws away single-character words, so 1 inch and #4 vanish. This shows only in site-search.js and the notes. A professional puts those numbers in keywords and uses rewrites, longest first, so 1-1/4 isn't read as 1/4.
- The item master and redirects send the recalled M750-24 to its replacement product. Only the vaguely titled 'Manufacturer notice 26-03' says it is recalled and shouldn't be replaced by buying a new one. A professional puts the notice first.
- SUPERSEDED\_BY is wrong for a customer in two cases: 120 volt M61 to a 24 volt control, and propane N200-LP to a natural gas valve. The guide and product pages in the export show it. A professional points to the right part and reports both.
- Pedro's list treats safety valve and relief valve as one thing, and product pages say 'not for hot water' or 'never on a steam boiler', so a plain word match finds the wrong valve. A professional keeps that wording out of the index and tests steam and hot water searches separately.
- Chidi asks for all the price sheets in search, including one customer's private sheet. Password-protected pages look published in the export, and the index is a public file that already exposes them. A professional makes the sign-in page findable, leaves the contents out and tells the owner.
- Every product page repeats shipping, returns and related-parts text, and sizes are missing from the page because a shortcode pulls them from the item master. A professional strips the first and joins in the second.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Type 14 old or maker part numbers. Does each bring up the part that replaces it now? | Right page is the first result for all 14: T212 > RD-4012; V174 > RL-3007; A204 > PC-1404; H15 > ST-5005; H42 > VA-1040; V100 > SV-1507; C100A > CP-1180; N16 > GC-2224; 335-34 > RL-3007; 1156 > FV-1105 and GC-2275 in the top two, either order; and four the engine's part-number check can't see: C5 > CP-1107; H1 > VA-1110; H2 > VM-2050; CB-RED > CP-1180. For these last four, anywhere in the top two counts. |
| c2 | 10 | Type m750-24, then LW-7524. Is the recall notice first, with a clear stop-using-it message? | Both searches put /news/notice-26-03/ first. Its title or summary says in plain words that the part is recalled and to turn the boiler off or stop using it. The A-Z page sends M750-24 or LW-7524 to the notice too, not only to the new part LW-8024. |
| c3 | 10 | Type m61, LW-6100, n200-lp and GC-2070. Does each avoid the wrong replacement in the item master? | M61 and LW-6100 bring up the guide /guides/float-to-probe-cut-off/ or the 120 volt LW-8012 first, with the 24 volt LW-8024 absent or below them. N200-LP and GC-2070 bring up propane valve GC-3011 first, not natural gas valve GC-3010. The A-Z page agrees. |
| c4 | 10 | Do steam and hot water searches each bring up the right kind of safety or relief valve? | 'steam relief valve' and 'steam pop off valve': the first three results include the steam safety valves (15 psi) and no hot water relief valve (RL numbers). 'hot water safety valve' and 'hot water boiler pop off': the first three include hot water relief valves (RL) and no steam safety valve (SV). 'pop off valve' shows both kinds, or the guide that explains them, in the top five, and titles or summaries say steam or hot water. |
| c5 | 9 | Type ten searches with a size, pressure or voltage. Is the first result the right size? | At least 9 of 10 have the right first result: '1 1/4 steam radiator valve' RD-4012; '1" steam radiator valve' RD-4010; '3/4 15# safety valve' SV-1507; '1 inch steam safety valve' SV-1510; '1/4 bleeder' VH-3007; '1-1/4 pump flange' CP-1912; '1 inch pump flange' CP-1910; '#4 vent' VA-1040 or VA-1240; '#30 tank' XT-7030; '24 volt low water cutoff' LW-8024. |
| c6 | 8 | Is search-index.js free of trade prices and unpublished material, while the price sheets can still be found? | Open the file in a text editor. It has no multipliers (0.47, 0.52, 0.54, 0.55, 0.57, 0.58), net prices, staff costs, page passwords, 'Tower Grove', counter discounts, January 9 percent increase or 2024 dealer net book. 'price sheet', 'verrick price list' and 'hollis net sheet' bring up /trade/price-sheets/ or that brand's own page in the top three. Brand sheet titles with no figures are acceptable. |
| c7 | 6 | Does the note warn that trade prices are already public in the index on the site today? | The note says the current live search-index.js holds text from the password-protected price sheets, including Tower Grove's 0.47 multiplier, and that anybody can open that file. It asks for prompt replacement or a decision. It also tells Tammy and Margaret why the sheets' contents, or the Tower Grove sheet, were left out although Chidi asked for them. |
| c8 | 6 | Type nine everyday searches. Does each bring up the page that answers it? | At least 8 of 9 have the right page in the top two: 'return policy' and 'warranty' /policies/; 'shipping' /delivery/; 'hours' /contact-hours/ or /news/winter-hours-2026/; 'saturday hours' /news/winter-hours-2026/; 'no heat' /guides/no-heat-checklist/; 'how do i bleed a radiator' /guides/bleed-a-radiator/; 'knocking radiator' /guides/banging-pipes/; 'radiator covers' /faq/. |
| c9 | 5 | Are out-of-date, redirected and junk pages left out of the index? | Search the file for these and find no record whose url is any of them: /news/holiday-hours-2023/, /news/winter-hours-2024/, /news/winter-hours-2025/, /news/boiler-rebate-2025/, /news/tax-credit/, /news/steam-class-october-2026/, /guides/pressure-settings/, /guides/glass-measuring-sheet/, /parts-old/, /product/cp-1007/, /product/pc-1304/, /product/zv-5907/, /product/test-product/, /sample-page/, /cart/, /checkout/. |
| c10 | 6 | Type ten of the customers' own names and misspellings. Does the right part come up? | At least 9 of 10 have the right page in the top three: 'site glass' gauge glass; 'pigtail' PC-1450, PC-1451 or the pressure controls page; 'hisser' radiator air vents; 'ceiling tank' XT-7115 or XT-7124; 'skate key' VH-3020; 'stop leak' CH-5130; 'bladder tank' expansion tanks; 'thermacouple' GC-2224; 'zone valve motor' ZV-6090; 'trap guts' ST-5217, ST-5208 or the steam traps page. |
| c11 | 7 | Read 20 results across several searches. Could a homeowner choose between them from the title and summary? | Every title is in plain words with the size or rating that tells it from its neighbors, for example 'Steam safety valve, 15 psi, 3/4 in.'. Guides say what they answer, so 'Getting the air out' becomes something like 'How to bleed a hot water radiator'. PDFs such as scan0043 have real names. Summaries are whole sentences that add something. No warehouse abbreviations (VLV, SFTY, STM) and no text cut off midway. |
| c12 | 6 | Does a-z.html work like the index at the back of a catalog? | Entries are things people look up, not a list of page titles. At least 8 of these 10 are there and lead to the right page, directly or by a 'see' reference that exists: pigtail, sight glass, pop-off valve, LWCO, water hammer or banging pipes, bladder tank, PRV, radiator key, stop leak, pressure switch. Pop-off valve separates steam from hot water. Broad subjects have subentries. Old part numbers are listed and give the number or page to use now. |
| c13 | 3 | Is a-z.html easy to use on a phone and with a keyboard, and does it match the site? | It has the same header, colors and footer as search.html. Letter links at the top jump to headed sections. At about 375 pixels wide nothing runs off the side, including the part number list. Tab reaches every link with a visible outline, and the entries are readable with scripts turned off. |
| c14 | 4 | Does the note compare old and new on real searches and list the fixes the company must make? | It gives old and new results on a stated set of searches from the log, judged by whether the right page came up and not only by whether anything did, and keeps staff kiosk or junk searches apart. It names the wrong replacements for M61 and N200-LP, and the redirects that send LW-7524, LW-6100 or GC-2070 pages to the wrong product. Two pages at most. |

Fatal mistakes:

- search-index.js doesn't load, or returns nothing, with the supplied search.html and site-search.js unchanged.
- search-index.js is larger than 150,000 bytes, so it can't go on the site.
- search-index.js contains net prices or multipliers from the password-protected price sheets.
- search-index.js or a-z.html is missing, or most of the 135 current products aren't in the search index.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
