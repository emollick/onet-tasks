# Launch the Lakefront tile collection online

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14694

> **O\*NET task:** Design, build, or maintain Web sites, using authoring or scripting languages, content creation tools, management tools, and digital media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Add a new six-pattern tile collection to a small tile maker's website, remove two retired patterns, and return the whole updated site. |
|:---|:---|
| Employer (invented) | Muskego Avenue Tile Works, Milwaukee, WI |
| To hand over | Zip of the complete updated website |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Elijah Henderson  
> **From:** Lauren Phillips  
> **Date:** Tuesday, September 15, 2026  
> **Re:** Getting Lakefront on the website
>
> Hi Elijah,
>
> Lakefront is finally ready to go up. It's six patterns in 14 colorways, and we want it live first thing Thursday, October 1. Could you build it into the site and get it back to me by Wednesday the 23rd, so Abigail and I can click through it before it goes up?
>
> What we're after:
>
> - A Lakefront collection page and a page for each of the six patterns, done like the ones we have now. Gabriel's art is the flat tile only, so you'll need to make the laid-out pictures from it like you did for the others. We don't have any room photos yet.
> - Lakefront added everywhere we list collections or patterns, including the price list and the sample form. Put it first, ahead of Cream City and Valley.
> - The main feature on the home page switched from Valley to Lakefront. Breakwater can have Switchyard's spot in the favorites.
> - Chase and Switchyard taken off. They're done as of September 30, so nobody should be able to find them or order a sample once this is live.
> - The new announcement bar and the open house on the Visit page. Labor Day can finally come down.
>
> If anything else on the site goes out of date because of all this, just fix it while you're in there. Prices on the old patterns aren't changing.
>
> The words are in the Word doc and the numbers are in the spreadsheet. Please use the words as they are. I put in a copy of the site from yesterday and your own notes, so it's all in one place.
>
> Send me back one zip of the whole site, same folder setup as now, ready to upload.
>
> Thanks! The panels look great on the showroom floor, by the way. Come see them.
>
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [lakefront\_art.zip](inputs/lakefront_art.zip) · ZIP archive, 517 KB
- [lakefront\_specs.xlsx](inputs/lakefront_specs.xlsx) · Excel workbook, 8 KB
- [lakefront\_web\_copy.docx](inputs/lakefront_web_copy.docx) · Word document, 38 KB
- [site\_2026-09-14.zip](inputs/site_2026-09-14.zip) · ZIP archive, 857 KB
- [site\_notes.txt](inputs/site_notes.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [site\_2026-10-01.zip](output/site_2026-10-01.zip) · ZIP archive, 2.1 MB

Covering note. The graders had it too.

> Hi Lauren,
>
> Lakefront is built into the site and ready for you and Abigail to click through. Unzip the file and open `index.html` in the `site` folder. All the links and colorway buttons work from there. Only sending the sample form and the forwarding from the old pages need the live server, so I haven't tested those two.
>
> **What you asked for**
> - **Lakefront pages:** there's a collection page and six pattern pages, with your words exactly as written. I made the laid-out pictures from Gabriel's art in all 14 colorways, the same way as the old ones.
> - **Lists:** Lakefront comes first on Collections, the price list, the sample form, the layout lists on Install and care, and the footer.
> - **Home page:** Breakwater in Deep Water is the main feature. Breakwater in Fog, its main colorway, has Switchyard's spot in the favorites.
> - **Chase and Switchyard:** they're gone from every page, and their old addresses forward to Cream City and Valley. Their picture files stay on the server because old Houzz and Pinterest pins still use them.
> - **Announcements:** the new bar is on every page, and the open house replaces everything that was under "Coming up" on Visit.
>
> **Other things I updated**
> - Home and About now say twelve patterns in three collections.
> - Chase's picture on the Collections page is now Greenfield.
> - The picture that shows when someone shares the home page is now Lakefront.
> - The page list for Google is up to date.
>
> **Please check**
> - **South Shore in Fog** says "Taking orders now. Ships from October 26, 2026." Samples of it can be ordered now.
> - **Seawall's** spec table says "Walls only, indoors." Your text ends "It sits well next to Breakwater on the floor," which someone could read as Seawall being fine for floors. I left your wording alone.
> - **The open house** runs to 4, but the regular Saturday hours on the same page end at 3. If you're open late that day, it needs no change.
>
> **On October 1**
> - Please don't upload before that morning, because the new prices and the end of Switchyard both start then.
> - Upload everything inside the `site` folder, including `.htaccess`. Macs hide that file, and it does the forwarding.
> - Delete `tile/chase.html` and `tile/switchyard.html` from the server, since uploading won't remove them.
> - Then open both old addresses to make sure they forward, and send one test sample request.
>
> The file is `output/site_2026-10-01.zip`.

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

- **Nothing**. All six patterns and 14 colorways are in, with the right words, prices and pictures. The two retired patterns are gone from every page, old links redirect, and no links are broken. It is ready to upload.
- **Nothing** (counts). The zip is a complete site. Lakefront's pages, prices, pictures and sample boxes match what was supplied, the two retired patterns are gone and redirected, and every link works. It can be uploaded as it is.
- **Nothing**. All the new pages, pictures, prices, stock notes and wording match what was supplied. The two discontinued patterns are gone and their old addresses redirect. Every link works, and the zip is ready to upload.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The site is ready to upload. Lakefront appears everywhere it should with the right words, prices, availability and tile pictures, the two retired patterns are gone and redirected, and outdated text is fixed. Checks of links, pictures and figures found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every price, SKU, supplied sentence and tile layout is right, and knock-on details like pattern counts, redirects and layout lists were updated too. | Every place the launch touches was updated correctly, including pattern counts, layout lists, redirects, sitemap and accurately laid-out tile pictures. | Every place the launch touches is updated correctly, including layouts, counts, redirects, sitemap and sharing images, and all 42 tile pictures follow the house recipe. |
| What holds it back | It comes with no note telling Lauren what else was changed, or that the open house runs past the listed Saturday closing time. | The collections page still shares a Cream City picture on social media, though Lakefront now comes first. | The zip comes with no note on judgment calls, such as the open house running an hour past the posted Saturday closing time. |
| Why this grade | The site is ready to upload. New pages match the old ones, pictures are laid out correctly, and retired patterns are gone and redirected. Most professionals would miss at least one of the small follow-on updates caught here. | The site is ready to upload. Prices, stock messages, wording and pictures match the files supplied, retired patterns are gone with working redirects, and easily missed knock-on edits were caught. Most professionals would miss one or two of these. | The site is ready to upload. Prices, stock status, wording and tile layouts match the files, the retired patterns are gone, and no links are broken. Most professionals would miss at least one of these scattered details. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested page, picture, price and list is in place and matches the supplied words and numbers. Links work, the two retired patterns are gone, and the message clearly explains how to put it live.
- **Nothing** (counts). Every requested page, picture, price and list is in place and matches the supplied words and numbers. The two retired patterns are gone, links work, and the message clearly explains how to put it live.
- **Nothing**. Every requested page, picture, price and list is in place and matches the supplied words and numbers. The retired patterns are gone and their old addresses forward. Links work, and the upload steps are clearly explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated site is complete and ready to upload: the new collection's words, prices, stock notes and pictures all match what was supplied, and the two retired patterns are gone from every page. Checking turned up nothing wrong.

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
| What it does best | Every price, SKU, layout and supplied sentence checked is right, and knock-on changes such as pattern counts, redirects, sitemap and share picture were all caught. | Every price, availability note, layout picture, list and redirect is right, including stale spots the client never named, such as pattern counts and sharing images. | Every requested change, and the knock-on ones such as pattern counts, layout lists, redirects and share picture, is done correctly across the whole site. |
| What holds it back | The sample form and old-page forwarding are untested, and old pages must be deleted by hand, though the message says so plainly. | Form sending and old-page forwarding are untested, and the client must delete two old pages from the server by hand. | The sample form and the forwarding from old pages could not be tested, so Lauren must check them and delete two old files herself. |
| Why this grade | The whole site is ready to upload, with correct new pages, well-made pictures and no trace of the retired patterns on any page. Most professionals would miss at least one small follow-on change; this missed none that matters. | The site is ready to upload: new pages match the old ones, retired patterns are gone everywhere, and no broken links turned up. The note flags real questions and gives clear launch-day steps. Most professionals would miss something. | The site is ready to upload: prices, wording and tile pictures match what was supplied, and the discontinued patterns are gone everywhere. The message flags real questions and gives clear launch steps that many professionals would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 14 SKUs checked against the spreadsheet on the pattern pages, JSON-LD, price list and sample form: names, prices, box data, thickness, layout, use and availability all match, including South Shore Fog as PreOrder and Seawall as walls only
- Every line of web copy in the Word doc searched for in the built pages: all of it is there word for word; only the doc's own headings and instructions are absent
- Every relative link, image, canonical, og and JSON-LD URL resolved against the zip: none missing
- Searched for Chase, Switchyard, Labor Day, 'Eight patterns' and 'two collections': no leftovers except the two correct 301 lines in .htaccess; both pages deleted and their pictures kept, as the site notes require
- Compared old and new versions of the existing pages: only the intended changes, old prices untouched, CSS, JS and old pictures identical
- Compared the 14 tile pictures with Gabriel's art: exact match. Fields, cards and tiles have the right sizes, formats, grout colour and grid, and all are under 120 KB
- Viewed all 14 laid-out fields: straight, quarter-turn and running bond are each correct, and the Hoan wheels and South Shore rings close up
- Lakefront og picture is 1200 x 630, 219 KB, three patterns, no words; the Cream City and Valley og pictures do not show a retired pattern
- Clicked every colorway button and ran the box calculator at 100 sq ft in Chrome on all six new pages: picture, SKU, availability and totals all correct
- Rendered the home, collections, Lakefront and pattern pages at desktop width and Seawall at narrow width: no overlap or broken layout
- Sitemap lists every page with lastmod 2026-10-01; meta descriptions are all under 155 characters
- Checked the claims in the message against the files: they hold, and it says plainly that the form and the redirects were not tested

Inspector 2:

- Compared the old and new sites file by file: only the expected changes appear, and old pattern prices are untouched.
- Checked all 14 Lakefront rows against the spreadsheet (SKU, order, prices, colorway, availability, JSON-LD, box data, sample checkboxes, price list): all match.
- Checked Lauren's copy from the Word doc against the HTML: every supplied line appears word for word.
- Rebuilt all 14 field and tile pictures from Gabriel's art using the layout rules in the site notes: they match exactly, and the cards are the correct crop. Sizes, formats and file weights are within the limits.
- Viewed every Lakefront field and tile picture and the new og picture: rings and wheels close, and layouts are right.
- Checked every internal link, image path, and canonical and og URL: none are broken. Meta descriptions are all under 155 characters.
- Searched for Chase, Switchyard and Labor Day: only the .htaccess redirects remain. The sitemap lists all pages with lastmod 2026-10-01.
- Looked at the existing Cream City and Valley og pictures: neither shows a retired pattern.
- Ran the colorway buttons and box calculator on the South Shore page in Chrome: SKU, availability and picture switch correctly, and 100 sq ft gives 21 boxes, \$2,352.
- Rendered the home page (desktop and narrow), Collections and Seawall: no overlap or broken layout.
- Checked the claims in the message against the files: they hold, and the untested server parts are disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Site ends with 22 HTML pages and 22 sitemap URLs: 17 existing, plus 1 collection page and 6 pattern pages, minus chase.html and switchyard.html. Changed and new sitemap entries carry lastmod 2026-10-01.
   - The work **agrees**
2. 42 new tile pictures (14 colorways x field, card, tile) as WebP named &lt;pattern>-&lt;colorway>-&lt;kind>: field 1600x1000, card 600x600, tile 600x600 (Seawall 600x300), plus img/og/lakefront-og.jpg at 1200x630. Hoan and South Shore fields use the quarter-turn block, so Hoan closes into full wheels; Seawall is in running bond on a 200x100 grid; Breakwater, North Point and McKinley are straight.
   - The work **agrees**
3. Price list has 26 colorway rows and the sample form 26 checkboxes: 16 old, minus 4 for Chase and Switchyard, plus 14 Lakefront. Lakefront comes first in each.
   - The work **agrees**
4. Prices per sq ft / per box: Breakwater \$21.00/\$112, Hoan \$22.50/\$120, North Point \$24.00/\$128, McKinley \$19.50/\$104, South Shore \$21.00/\$112, Seawall \$18.00/\$96. These match in cards, pattern pages, box calculator attributes, JSON-LD and the price list.
   - The work **agrees**
5. Availability: 9 colorways in stock (InStock), 4 made to order (Breakwater Beacon, Hoan Beacon, North Point Fog, North Point Sandbar: BackOrder), and South Shore Fog taking orders, ships from October 26, 2026 (PreOrder). Seawall is 1/2 in thick, 24 per box, 32 lb, walls only.
   - The work **agrees**
6. Chase and Switchyard are gone from every page (home favorites, collections page, both collection pages, More from lists, install-care layouts, price list, samples, sitemap). .htaccess gains 301s from /tile/chase.html to /collections/cream-city.html and /tile/switchyard.html to /collections/valley.html. Their pictures stay in img/tile.
   - The work **agrees**
7. Text that went out of date: 'Eight patterns in two collections' on the home and About pages becomes twelve patterns in three collections (8 - 2 + 6), and the collections page meta description no longer says two collections. Install-care layout lists gain the six new patterns.
   - The work **agrees**
8. All 22 pages carry the new announcement bar and a Lakefront link in the footer. Home feature is Breakwater in Deep Water linking to Lakefront, Breakwater takes Switchyard's favorites spot, and the Visit page lists only the October 10 open house.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
