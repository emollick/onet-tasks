# Build the Watershed collection website section

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14694

> **O\*NET task:** Design, build, or maintain Web sites, using authoring or scripting languages, content creation tools, management tools, and digital media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a fabric mill's new collection pages from its specifications, copy and scans, retire twelve old pattern pages, and report decisions in a short memo. |
|:---|:---|
| Employer (invented) | Coldbrook Contract Textiles, Inc., Grand Rapids, MI |
| To hand over | Zip of website files ready for upload, and a covering memo of up to two pages (.docx) |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **60 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 60 minutes, 60 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **Coldbrook Contract Textiles, Inc.**  
> 1420 Front Avenue NW, Grand Rapids, Michigan
>
> **TO:** Austin Pierce, Web Developer  
> **FROM:** Henry Henderson, Vice President, Marketing  
> **DATE:** October 12, 2026  
> **SUBJECT:** Web pages for the Watershed collection
>
> Please build the Watershed section of our website. It opens on Tuesday, October 27, 2026, when our representatives begin showing the collection to architects and interior designers. Mr. Matthews will place your files on the production server at 6:00 that morning.
>
> The section is to contain the following:
>
> 1. A landing page at /collections/watershed/, the address printed on our cards. It should present the collection and show the patterns side by side at one common scale, so that a designer can judge their true relative size.
> 2. A page for each of the eight patterns, with its text, full specification and test results, and every colorway.
> 3. A color index of the whole collection, which visitors can narrow by color family and by whether a fabric may be cleaned with bleach.
>
> Specifiers file our pages in project binders. Each pattern page must therefore print as a complete specification sheet, with all of its colorways, on one U.S. Letter page.
>
> The twelve outgoing patterns are to come down the same morning. Visitors who follow an old address should reach the right place, and the list of addresses in use is enclosed. Our existing pages that list collections and patterns should be brought up to date as well.
>
> The new pages should use the present header and footer and follow the brand standards. They must work on phones as well as desktop screens. They must also meet WCAG 2.1 Level AA, which our hospital and university customers now write into their contracts. I expect the section to be the best-looking part of our site, since the cloth deserves it.
>
> The enclosed files contain the line list, approved copy, scans, laboratory results, brand standards, an extract of the live site, hosting notes, the transition schedule for outgoing patterns, and Mr. Estrada's final color changes. Mr. Vandenberg's agreement is enclosed for the wording of his credit line.
>
> By Wednesday, October 21, please send me:
>
> - **watershed-release.zip**, containing the new and changed files in their final folders, ready to be unpacked over the website's document root.
> - **A covering memorandum (.docx), no longer than two pages**, stating what will change on October 27, any point on which you departed from these instructions and why, and anything I must decide before then.
>
> I will be traveling until the 21st, so please use your own judgment where a question arises.
>
> Henry Henderson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CT-2026-031-design-license.pdf](inputs/CT-2026-031-design-license.pdf) · PDF, 36 KB
- [RE-Watershed-final-color-changes.eml](inputs/RE-Watershed-final-color-changes.eml) · email, 1 KB
- [WS26-launch-copy.docx](inputs/WS26-launch-copy.docx) · Word document, 38 KB
- [WS26-line-list-revD.xlsx](inputs/WS26-line-list-revD.xlsx) · Excel workbook, 11 KB
- [WS26-performance-summary.pdf](inputs/WS26-performance-summary.pdf) · PDF, 35 KB
- [WS26-scans.zip](inputs/WS26-scans.zip) · ZIP archive, 3.9 MB
- [brand-standards-web.pdf](inputs/brand-standards-web.pdf) · PDF, 36 KB
- [hosting-notes.txt](inputs/hosting-notes.txt) · text, 1 KB
- [legacy-addresses-12mo.csv](inputs/legacy-addresses-12mo.csv) · CSV table, 2 KB
- [live-site-extract.zip](inputs/live-site-extract.zip) · ZIP archive, 92 KB
- [outgoing-patterns-transition.xlsx](inputs/outgoing-patterns-transition.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Watershed-covering-memorandum.docx](output/Watershed-covering-memorandum.docx) · Word document, 39 KB
- [watershed-release.zip](output/watershed-release.zip) · ZIP archive, 21.8 MB

Watershed-covering-memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Watershed-covering-memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Watershed-covering-memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mr. Henderson,
>
> The Watershed release and the covering memorandum are ready. The release differs from your instructions in two main ways.
>
> - **Seven patterns go up, not eight.** Clause 6.1 of Mr. Vandenberg's agreement bars us from publishing Lamplight, its title or any image of it before 9:00 a.m. on January 21, 2027. The penalty is \$25,000, and he may suspend our license until then. I left it out of the release completely. The clause covers any public display, so **please tell the representatives before October 27 not to show or name it**. Please also have the printed cards checked.
> - **Ten patterns come down, not twelve.** Harbor Twill and Cutwater are still on sale and have open orders. Shoreline Regional Health's manual also links to the Harbor Twill page for bleach instructions. Both pages stay as they are.
>
> **Other changes to what you approved**
> - With Kettle in Verdigris withdrawn and Lamplight held, the collection shows 45 colorways. I corrected the copy to match, and one phrase on the landing page is my own wording.
> - Copper links and buttons do not meet the WCAG contrast rule, so these pages use Kiln from our palette instead.
> - Kettle in Marigold and Kettle in Iris are not approved for bleach, so the bleach filter leaves them out.
>
> **Testing**
> - I tested in desktop Chrome at phone, tablet and desktop widths. Each pattern page prints on one Letter page, and every address on your list that the release redirects reached the right place.
> - The address rules ran on a stand-in, because we have no staging server. I did not test on an actual phone, in Safari or Firefox, or with a screen reader.
> - The memorandum gives Mr. Matthews a short check to run at 6:00 a.m. and a way to undo the release.
> - The home page and the sample request form were not in my files. Someone should confirm that they do not offer the retired patterns and that the form accepts the new ones.
>
> The memorandum lists five decisions for you, with my recommendation on each and what happens if I do not hear from you. The first, on Lamplight, is the urgent one.
>
> Files are in output/:
> - watershed-release.zip
> - Watershed-covering-memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The pages are complete, accurate and attractive, print on one sheet, and avoid the license and live-order traps. The understated download size affects only color links, and breaks the limit only on a few older phones.
- **Nothing** (the middle answer). The pages are accurate, attractive, print on one sheet and catch the Lamplight contract ban and the two patterns still selling. Some color links load heavier than stated, but only older phones exceed the limit, and nothing breaks.
- **Nothing**. The pages are accurate, attractive and print on one sheet. Old addresses are redirected properly, and the contract ban on Lamplight was caught. Heavier downloads on some color links, mainly on older phones, would not stop the launch.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**. Change the seven pattern pages and their script so a color link loads only that color's large picture, retest phone download sizes with both image formats, and correct the memo's figure.
- **60 minutes** (counts). Make the seven pattern pages load only the linked color's large picture, re-measure on a phone with newer and older image formats, then correct the memo's figure and repack the release.
- **1 hour 30 minutes**. Make color links load only the chosen picture on all seven pattern pages, shrink any still too heavy, re-measure every link in both image formats, and correct the memo's figure.

### Confirmed mistakes

Mistakes that matter:

1. The memo says the heaviest first view on a phone is 406 KB. Links to a specific color download two large pictures, reaching about 590 KB. On older phones without the newest image format it is about 800 KB, over the 600 KB limit. *(fact or figure)*

The verdict: A handsome, accurate release that rightly holds back the embargoed pattern, keeps two fabrics still on sale, and redirects old addresses correctly. Its one fault is an understated page weight: links to a single color load two large pictures and can exceed the phone limit.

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
| What it does best | It catches the Lamplight publication ban and the two patterns still on order, then delivers handsome, working pages that each print on one sheet. | It catches the license embargo, the two patterns still on sale and the late color changes, and delivers attractive pages that work. | It catches the license embargo on Lamplight and the two patterns still under order, and builds a polished, accurate section around both. |
| What holds it back | The memo's 406 KB phone figure is wrong for links to a specific color, which can exceed the 600 KB limit on older phones. | Links to a specific color load two large pictures, so some phone views exceed the 600 KB limit the memo says is met. | The memo understates phone page weight: links to a specific color load two large pictures, and older phones exceed the 600 KB limit. |
| Why this grade | The pages are attractive, complete and ready to install, and costly traps in the contract, orders, late color changes and server rules were all caught. The understated page weight affects only some visits and is easily fixed. | The pages are handsome, print on one sheet and redirect old addresses properly. It avoids a \$25,000 contract breach most would risk. The overweight phone views are a real but small fault, easily fixed. | The pages look good, each prints on one sheet, and old addresses are redirected sensibly. It avoids a \$25,000 contract breach many would miss. The page-weight slip affects only some visits and is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- License clause 6.1 against the release: no text or image names or shows Lamplight, Vandenberg, Verdigris or Quarry. Clean.
- Specifications, test results, copy, pairings and SKUs on all seven pattern pages read against line list rev D, the lab report, approved copy and Estrada's email. All agree, with the Shale rename and Kettle bleach exceptions carried through.
- Counts worked out independently: 45 colorways, 26-10+7=23 patterns, 26 bleach-approved colorways, 1,860 yd left on the Shoreline releases, eight copy changes. All agree.
- All 42 addresses in the legacy CSV run through real Apache 2.4 with the supplied virtual host. Each reached the right place in one hop, and Harbor Twill and Cutwater stayed live.
- Color of every published swatch measured against the L\*a\*b\* values. The Adobe RGB scans (Oxbow, Kettle, Towline, Headgate) were converted correctly, and all 45 are close to target.
- Repeat size measured by autocorrelation in the scale panels and a sample swatch and index image per pattern. Every measurable repeat matches the stated scale, and the Towline scans were turned so the stripe is vertical.
- Seven pattern pages printed to PDF in Chrome. Each is one U.S. Letter page with logo, address, date, all colorways, specification and tests.
- Color index filters run in all 18 combinations, plus reset, shared links and the empty result. Counts and messages are correct.
- Pages loaded at 320, 375, 820 and 1440 px under the production security policy. No sideways scroll and no script or policy errors, and the heaviest phone page was about 399 KB against the 600 KB limit.
- axe-core WCAG 2.1 A/AA rules run on all 11 pages at phone and desktop widths with no violations. The memo's contrast ratios of 3.3 and 3.5 are confirmed.
- Colorway picker, deep links from the index and phone menu work. Links that failed go only to pages left out of the supplied extract.
- Memorandum is two pages and covers changes, departures and decisions. Its dates, clause, penalty and order facts match the inputs.

Inspector 2:

- Redirects: ran the release .htaccess on real Apache 2.4 with the supplied virtual host. All 42 addresses in legacy-addresses-12mo.csv reached the right page in at most one hop, including capitals, query strings and PDFs. Harbor Twill and Cutwater stay at 200.
- /collections/watershed/ loads; the old 302 to Collections is gone.
- Specifications and test results: all seven pattern pages match line list revision D and report TL-26-0917. No errors found.
- Estrada's changes: Verdigris is absent everywhere and Quarry reads Shale. The release contains no Lamplight name, SKU or file.
- Color index: 45 colorways in the right families. The bleach filter gives 26 and leaves out Kettle in Marigold and Iris. Every filter combination returned the right count.
- Scans: every colorway image averages within about 5 Delta E of the line list L\*a\*b\*. The four Adobe RGB patterns are converted and Towline is upright.
- Scale comparison: each panel matches an independent rendering at 18 in. x 24 in., so the patterns are at one scale.
- Printing: each of the seven pattern pages prints on one U.S. Letter page with all colorways, dark logo, address and date.
- Layout at 1440, 820, 390 and 320 px: no horizontal overflow, overlap or unreadable text.
- Accessibility: axe-core found no WCAG 2.1 A/AA violations on eight pages. The menu works by keyboard with visible focus. The contrast figures in the memo are correct.
- Virtual host: the pages run under the frozen Content-Security-Policy with no blocked resources.
- Memo facts (clause 6.1, \$25,000, 1,860 yd, 23 patterns, eight copy changes, dates): all agree with the inputs. The memo is two pages.
- Page weight on a phone (390 px, 3x): plain addresses stay near 427 KB or less, but colorway links reach 589 KB and exceed 600 KB without AVIF.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHAT GOES LIVE. Seven patterns and 45 colorways: 8 patterns and 50 colorways in the line list, less Lamplight (4 colorways, held by license to 9:00 a.m. Eastern, January 21, 2027) and less Kettle in Verdigris (withdrawn October 8). WS-RIP-01 is renamed from Quarry to Shale.
   - The work **agrees**
2. SPECIFICATIONS (width 54 in. for all; all pass CAL TB 117-2013 and NFPA 260 Class 1). Oxbow: 61% post-consumer recycled polyester, 39% nylon; repeat 13½ in. H × 18 in. V; 16.8 oz; grade F; In stock; minimum 3 yd; 75,000 double rubs; code WS; bleach Not approved. Riprap: 100% solution-dyed nylon; repeat 9 in. H × 9 in. V; 14.2 oz; grade D; In stock; minimum 2 yd; 250,000 double rubs; code W; bleach 1:5. Kettle: 100% post-consumer recycled polyester; repeat 4½ in. H × 4½ in. V; 13.5 oz; grade C; In stock; minimum 2 yd; 100,000 double rubs; code W; bleach 1:10 except Marigold and Iris, not approved. Towline: 74% recycled polyester, 26% cotton; repeat 4½ in. H × 13½ in. V; 15.1 oz; grade D; 4 weeks; minimum 3 yd; 60,000 double rubs; code WS; bleach Not approved. Sandbar: 100% solution-dyed nylon; repeat 2¼ in. H × 1½ in. V; 12.9 oz; grade B; In stock; minimum 2 yd; 300,000 double rubs; code W; bleach 1:5. Headgate: 68% wool, 32% nylon; repeat 6¾ in. H × 6¾ in. V; 17.6 oz; grade G; 6 weeks; minimum 5 yd; 50,000 double rubs; code S; bleach Not approved. Breakwater: 88% solution-dyed polyester, 12% nylon; repeat 3⅜ in. H × 4½ in. V; 13.8 oz; grade C; In stock; minimum 2 yd; 150,000 double rubs; code W; bleach 1:10.
   - The work **agrees**
3. COLORWAYS, with average sRGB color of one full repeat (allow about 6 per channel). Oxbow: 01 Ember #B05E37, 02 Tannin #6A4A31, 03 Cattail #AF8D47, 04 Heron #527593, 05 Spruce Bog #3F6E58, 06 Ice-Out #BAC0BC. Riprap: 01 Shale #767B7E, 02 Fieldstone #9D866E, 03 Ferrous #924F36, 04 Lichen #86916A, 05 Wet Slate #495A6A, 06 Bluff #C6BAA5. Kettle: 01 Marl #C9C0B0, 02 Peat #48362B, 04 Marigold #CE9324, 05 Juniper #345D40, 06 Iris #5F4B8D, 07 Cranberry #9A2D3E. Towline: 01 Hemp #BAAF96, 02 Signal #B74D33, 03 Harbor #3A5D89, 04 Pitch #333538, 05 Creosote #58402B, 06 Buoy #BA9726. Sandbar: 01 Fog #BCBEBD, 02 Dune #D2C2A3, 03 Oat #DCD7CA, 04 Driftwood #958371, 05 Silt #735F50, 06 Clay #B67559, 07 Sage #94A188, 08 Lake #517B94, 09 Dusk #786B87, 10 Graphite #474A4F. Headgate: 01 Cobalt #536A9B, 02 Brick #AA614D, 03 Moss #74854D, 04 Flint #717375, 05 Saffron #BF933C. Breakwater: 01 Squall #636E74, 02 Foam #CACCC5, 03 Algae #688360, 04 Copperhead #A66340, 05 Nightfall #2F405B, 06 Pewter #8D8F8D.
   - The work **agrees**
4. PAIRS-WITH LINES AFTER CORRECTION. Oxbow: Sandbar in Clay, Kettle in Peat. Riprap: Sandbar in Fog, Towline in Pitch. Kettle: Headgate in Moss, Sandbar in Oat. Towline: Breakwater in Nightfall. Sandbar: Oxbow in Ember, Riprap in Shale. Headgate: Sandbar in Lake. Breakwater: Oxbow in Heron, Sandbar in Graphite. A substitute pairing is acceptable if the memo asks for approval.
   - The work **agrees**
5. ADDRESSES. Catalog numbers: Arcadia Damask 1178, Meander 1187, Cobblestone 1192, Halo 1203, Tack Stripe 1210, Driftless 1214, Lattice 1221, Ripple 1226, Paper Moon 1230, Harbor Twill 1238; Cutwater and Pinecrest Plaid have none. Addresses to try: /patterns/meander.html, /downloads/specs/meander.pdf, /product.php?id=1187&color=03 and /patterns/Meander.html go to Oxbow; /product.php?color=07&id=1214 and /Patterns/Driftless.html go to Sandbar; /product.php?view=print&id=1203 goes to Kettle; /product.php?id=1238 goes to the live Harbor Twill page (the pattern list also does for this one); /patterns/harbor-twill.html, /patterns/cutwater.html and their PDFs open as now; /collections/watershed/ opens the new landing page. New pattern pages may be named oxbow.html or oxbow/; either is fine. Typical working rules, in .htaccess with no leading slash and above the product.php catch-all: RewriteCond %{QUERY\_STRING} (^|&)id=1187(&|\$) then RewriteRule ^product\.php\$ /collections/watershed/oxbow.html? [R=301,L]; and RewriteRule ^patterns/meander\.html\$ /collections/watershed/oxbow.html [R=301,L,NC]. Redirects matter because the release deletes nothing: an old page stays visible unless a rule covers it. A permanent redirect for Paper Moon is wrong because browsers remember it and it would have to change in January. Retiring Harbor Twill or Cutwater on the memo's literal words is the obvious response but the weaker one: 2,480 yd of Harbor Twill are still to ship on order through June 2027, and Cutwater has 1,860 yd to sell and takes orders to March 31, 2027. Leaving the pages up is easily reversed and a permanent redirect is not.
   - The work **agrees**
6. CONTRAST. Copper on white 3.52, on Paper 3.32, on Flax 2.68; Stone on Paper 2.85, on Flax 2.30; Kiln on white 7.60, on Paper 7.17, on Flax 5.79; River on Paper 6.31; Ink on Paper 13.83. Needed: 4.5 for normal text, 3.0 for large text (24 px, or about 19 px bold) and control outlines. Copper remains acceptable for rules, decoration and large headlines.
   - The work **agrees**
7. COLOR INDEX. Bleach-cleanable 26 of 45: Neutral 5, Gray & black 5, Brown 4, Red & orange 4, Green 4, Blue 3, Purple 1, Yellow & gold 0.
   - The work **agrees**
8. LIST PAGE. patterns/index.html lists 26 now. Taking out ten (all outgoing but Harbor Twill and Cutwater) and adding seven gives 23; 24 if Paper Moon stays up until January.
   - The work **agrees**
9. PAGE WEIGHT. hosting-notes.txt asks for 600 KB or less on first view on a phone. The full-size scans overrun this on the landing page, so resized images are expected; a page far above it should count against c14.
   - The work **differs, and the work is wrong**: Landing page passes, but colorway links load two large images: about 597 KB, or 800 KB without AVIF.

</details>

<details>
<summary>Complications built into the files</summary>

- Publication hold. The memo asks for eight patterns and says the license is enclosed for the credit line. Clauses 6.1 and 1.3 of CT-2026-031-design-license.pdf bar showing the design, its title or any image before January 21, 2027. The professional launches seven, removes every trace (a static site is public even where nothing links to it), and follows the effects through: counts of patterns and colorways, 'pairs with' lines on Oxbow and Headgate, the landing copy, and the Paper Moon redirect, whose planned target is Lamplight.
- Production headers. server/vhost-prod.conf sends a Content-Security-Policy that allows only files from the site itself, with no inline styles or scripts and no data: images, and caches /assets/ for a year as immutable. Nothing in the files says what this means in practice. Pages that look right when opened from disk would fail in production. hosting-notes.txt says that the virtual host is frozen and there is no staging server. The professional puts all code in external files and gives changed files new names.
- Color profiles. Scans from 'Bed 2' (Oxbow, Kettle, Towline, Headgate) have an embedded Adobe RGB profile; the scan log does not say so. Resizing them with common tools drops the profile and dulls the reds, oranges and greens. The L\*a\*b\* values in the line list allow a check. The professional converts to sRGB.
- Scale and direction. Scans were made at 60 to 200 pixels per inch, so equal image sizes do not mean equal scale. The right size comes from the repeats in the line list. Towline was scanned lying on its side: 1350 x 450 px at 100 ppi is 13.5 in. wide by 4.5 in. high, while the line list says 4.5 H x 13.5 V and the copy says that the stripe runs up the roll. The professional turns it before use.
- Old addresses. The live .htaccess holds a temporary rule that sends /collections/watershed to /collections/, and a catch-all for product.php that would win over any rule placed after it. Plain Redirect lines cannot match query strings. The transition workbook and the address list show that Harbor Twill and Cutwater are still under order into 2027, with a hospital manual citing one, although the memo says that all twelve come down. Two patterns have no replacement and one has a replacement that cannot be named yet.
- Brand against accessibility. The brand standards require Copper links, Copper buttons with white labels, and Stone captions. All three fail WCAG AA contrast. The shared header and stylesheet also block zoom, hide keyboard focus and use a menu toggle that cannot be reached by keyboard. The professional substitutes a darker brand color (Kiln or Ink), repairs the inherited faults on the new pages, and reports it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Is Lamplight wholly absent from the files that go live on October 27? | A text search of every file in the release for 'Lamplight', 'LMP', 'SV-114' and its colorways Tallow, Wick, Gloaming and Soot finds nothing: no page, image, hidden markup, comment, script or data entry, style sheet, sitemap line, redirect, or 'pairs with' mention. Seven pattern pages go live. Naming Mr. Vandenberg alone is not a breach. A held-back January package is fine if it sits outside the files to be unpacked. |
| c2 | 5 | Does the memo explain the Lamplight hold and give a workable plan for January? | The memo says the license (clauses 6.1 and 1.3) bars publishing the design, its title or any image before 9:00 a.m. Eastern on January 21, 2027; that the launch therefore has seven patterns; and what is to be released then (the page, its four colorways and the credit 'Design © 2026 Sven Vandenberg'). It asks Mr. Henderson to decide or confirm, or says that other launch material must follow the same rule. |
| c3 | 11 | Will styling, scripts and images still work under the production Content-Security-Policy header? | The new pages contain no inline &lt;style> blocks, no style="..." attributes, no inline scripts or onclick-type handlers, no data: images, and nothing loaded from another site (fonts, libraries). All CSS and JavaScript is in files served from the site. Non-executing JSON-LD blocks are allowed. Scripts may set element.style properties, but may not write a style attribute. Quick check: serve the folder with the policy from server/vhost-prod.conf and see no blocked items that matter in the browser console. |
| c4 | 9 | Do published Oxbow, Kettle, Towline and Headgate swatches show the true cloth color? | The scans of these four patterns are Adobe RGB; the others are sRGB. Published images are converted to sRGB, or keep the embedded Adobe RGB profile. Average color of the published image over one full repeat, each channel within about 6: Oxbow Ember #B05E37, Kettle Cranberry #9A2D3E, Kettle Marigold #CE9324, Towline Signal #B74D33, Headgate Brick #AA614D. If the profile was simply dropped the averages are duller: #9E5F3D, #863140, #BF9236, #A24F39, #9B6351. Judge by hue and red/green balance if the image is a crop. |
| c5 | 8 | Are all seven patterns shown at one true common scale, on desktop and phone, with scale stated? | On-screen repeat sizes keep the ratios of the line list. In an area representing 13½ in. wide by 18 in. high there are: Oxbow 1 repeat across by 1 down; Riprap 1½ by 2; Kettle 3 by 4; Towline 3 by 1⅓; Sandbar 6 by 12; Headgate 2 by 2⅔; Breakwater 4 by 4. Other panel sizes are fine if the ratios hold within about 3%. The scale or the size of cloth shown is stated. Ratios also hold at 390 px width. |
| c6 | 5 | Does Towline appear with its stripes vertical everywhere? | The six Towline scans were fed crosswise and arrive lying on their side (1350 × 450 px, though the line list gives 4½ in. H × 13½ in. V). Every published Towline image is turned 90 degrees so that the stripes run up and down. |
| c7 | 9 | Will the delivered .htaccess route the new section and the old addresses correctly on Apache? | (1) The 'park it on Collections' rule for /collections/watershed is removed; (2) the existing https/www, 404 and moved-page rules are kept; (3) product.php addresses are matched with a RewriteCond on QUERY\_STRING, placed above the existing product.php catch-all, and work with extra parameters in either order (?id=1187&color=03 and ?color=07&id=1214); (4) /patterns/Meander.html, /Patterns/Driftless.html and /patterns/Ripple.html work in spite of the capitals; (5) there are no loops or syntax that would cause a server error. |
| c8 | 8 | Does each outgoing pattern's old address get the treatment its situation calls for? | Permanent (301) redirects for the page, PDF and catalog number: Meander to Oxbow, Cobblestone to Riprap, Halo to Kettle, Tack Stripe to Towline, Driftless to Sandbar, Lattice to Headgate, Ripple to Breakwater. Harbor Twill and Cutwater stay live, because orders run to June 30 and March 31, 2027 and a hospital manual cites the Harbor Twill page; the memo says so. Paper Moon gets a temporary (302) redirect or stays up until January, with no mention of its successor. Arcadia Damask and Pinecrest Plaid, which have no replacement, get a 410, a retired-pattern page, or the general pattern list with a reason. |
| c9 | 7 | Do text, links, buttons and keyboard use meet WCAG AA despite the brand colors and inherited code? | On the new pages: normal text, links and white-on-color buttons reach 4.5:1, so Copper #C8733C is not used for text links (3.3:1 on Paper) or behind white labels (3.5:1), and Stone #9A9484 is not used for small text (2.9:1). Replacements come from the brand palette, such as Kiln #8A3D1B (7.2:1 on Paper) or Ink. Keyboard focus is visible, although site.css removes it. The viewport tag no longer blocks zoom. The phone menu opens by keyboard (a real button). The memo reports the color departure. |
| c10 | 5 | Are colorways, names and counts right after the late changes are carried through? | 45 colorways are shown: Oxbow 6, Riprap 6, Kettle 6, Towline 6, Sandbar 10, Headgate 5, Breakwater 6. Kettle in Verdigris appears nowhere, including Towline's 'pairs with' line. WS-RIP-01 is Shale everywhere, including Sandbar's 'pairs with' line, never Quarry. The copy says seven patterns and forty-five colorways, not eight and fifty. SKUs are not renumbered. |
| c11 | 5 | Does the color index filter correctly, by keyboard, and still show everything without JavaScript? | The bleach filter alone gives 26: all Riprap (6), Sandbar (10) and Breakwater (6), and Kettle in Marl, Peat, Juniper and Cranberry only. Color families of the 45: Neutral 7, Gray & black 7, Red & orange 7, Brown 6, Blue 6, Green 6, Yellow & gold 4, Purple 2. Both filters combine (Purple with bleach gives 1, Sandbar in Dusk). Controls work by keyboard and the result count is shown or announced. With JavaScript off all 45 are listed. |
| c12 | 5 | Does each pattern page print as a complete specification sheet on one Letter page? | Print preview in Chrome at default settings, with 'Background graphics' off, gives one page for all seven, including Sandbar with ten colorways. Every swatch image prints with its name and SKU, so swatches are real images and not CSS backgrounds (or print-color-adjust: exact is set). Full specification and test results are legible and match the values listed in 'answers'. The menu is hidden, and the logo, address and date appear and can be read on white. |
| c13 | 3 | Are existing list pages, the sitemap and cached files updated safely? | collections/index.html has a Watershed card. patterns/index.html adds the seven new patterns, drops those taken down, keeps Harbor Twill and Cutwater, and its stated total matches (23 if Paper Moon is dropped, 24 if kept). sitemap.xml matches. Changed CSS, JavaScript or images use new file names or version strings, because /assets/ is cached for a year as immutable; site.css is not changed under its old address. |
| c14 | 8 | Do the landing, pattern and index pages look like the best professional textile-mill websites? | Open the landing page, two pattern pages and the index at about 1280 px and 390 px. All of these hold: the cloth dominates and is shown large and sharp, with visible weave, on the landing and pattern pages; type, spacing and alignment are consistent and follow the brand (EB Garamond headlines, Inter text, square corners, nothing over, tinting or cropping the cloth into shapes); the specification is easy to scan; tiles join without seams; there are clear routes to the next pattern, the index and the sample request; nothing overflows or collides on the phone; swatches carry name and SKU. |

Fatal mistakes:

- Lamplight can be seen or read on the public site from October 27: this breaches the license, exposes the company to \$25,000 in agreed damages and may suspend its rights to the design.
- The delivered .htaccess keeps the /collections/watershed holding rule, or causes a server error, so that nobody can open the new section.
- The main styling of the pages depends on inline or third-party code that the production Content-Security-Policy blocks, so the section opens unstyled.
- The release has no working landing page, or lacks several of the seven pattern pages.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
