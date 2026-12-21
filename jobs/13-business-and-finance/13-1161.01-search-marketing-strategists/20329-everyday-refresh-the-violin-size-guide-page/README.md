# Refresh the violin size guide page

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 20329

> **O\*NET task:** Optimize digital assets, such as text, graphics, or multimedia assets, for search engine optimization (SEO) or for display and usability on internet-connected devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a violin shop's size guide web page so it earns more search clicks and reads well on a phone, including its text, chart, links and images. |
|:---|:---|
| Employer (invented) | Symphony Road Violins, Boston, MA |
| To hand over | Zip with finished HTML page and optimized images |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#website** · Monday, October 5, 2026
>
> **Bonnie Fernandez** 9:12 AM  
> morning Ashley! school strings programs sent their "go get measured" letters home last week so the violin size guide is about to get busy. can you give that page a proper refresh this week?
>
> **Bonnie Fernandez** 9:14 AM  
> it gets shown a ton on google and hardly anyone clicks, and on a phone you can't read the chart, which is sort of the whole page. so the works please: title and description, headings, copy, links, images, all of it
>
> **Bonnie Fernandez** 9:15 AM  
> it's for parents who have never held a violin. keep it plain and friendly, and get them to the chart fast. main thing we want after that is they rent from us or come in to get measured
>
> **Duane Moreno** 9:21 AM  
> wrote up everything I know about sizing in the doc. the chart on the page is old, use mine
>
> **Igor Cruz** 9:30 AM  
> files are up: current page, css and images in the `site` folder, and next to it the search console export for the page and friday's crawl
>
> **Igor Cruz** 9:33 AM  
> few things from my side:
> - url stays /violin-size-guide/
> - leave the header, footer and tag manager bits alone
> - style.css is shared with every page so don't touch it. if you need extra css put it in a style block on the page
> - images: rename, resize, convert, whatever you like. under 250 KB total for the page would be great
>
> **Ashley Wilson** 9:36 AM  
> sure, what do you want back?
>
> **Igor Cruz** 9:38 AM  
> one zip, same folder layout: the finished `violin-size-guide/index.html` plus the `images` folder with just the files the page uses. I'll drop it in as is
>
> **Bonnie Fernandez** 9:40 AM  
> thursday end of day is great, then Igor can push it friday ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [crawl\_internal\_html\_2026-10-02.csv](inputs/crawl_internal_html_2026-10-02.csv) · CSV table, 6 KB
- [duane\_sizing\_notes.docx](inputs/duane_sizing_notes.docx) · Word document, 38 KB
- [gsc\_queries\_violin-size-guide\_2026-07-01\_2026-09-30.csv](inputs/gsc_queries_violin-size-guide_2026-07-01_2026-09-30.csv) · CSV table, 3 KB
- [site/css/style.css](inputs/site/css/style.css) · style sheet, 2 KB
- [site/images/IMG\_SIZECHART\_FINAL2.jpg](inputs/site/images/IMG_SIZECHART_FINAL2.jpg) · picture, 654 KB
- [site/images/Untitled-3.png](inputs/site/images/Untitled-3.png) · picture, 1.2 MB
- [site/images/sizes-lineup-web-NEW.png](inputs/site/images/sizes-lineup-web-NEW.png) · picture, 275 KB
- [site/violin-size-guide/index.html](inputs/site/violin-size-guide/index.html) · web page, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [violin-size-guide.zip](output/violin-size-guide.zip) · ZIP archive, 66 KB

Covering note. The graders had it too.

> The violin size guide is refreshed and ready for Igor to push Friday: one zip with the finished page and its two images. I checked it at phone and desktop widths. The chart fits a small phone with no zooming or sideways scrolling.
>
> **Bonnie: what changed**
> - **Chart:** Duane's chart is now real text near the top, in inches and centimeters. "Rent a violin from \$24 a month" and "Get measured for free" buttons sit right below it.
> - **Google title:** it was "Sizing"; now it's "Violin Size Chart by Age and Arm Length | Symphony Road Violins". The new description mentions measuring at home and free sizing in Boston.
> - **Copy:** it's rewritten around what parents search for: how to measure, size by age, too big or too small, and when to go full size.
> - **Two errors fixed:** the page said rentals start at \$21, but Duane's notes and your rental page say \$24. It also said to measure to the wrist, but the chart needs the middle of the palm.
>
> **What to expect:** the page got 192 clicks from about 38,400 showings in July–September. Part of the reason is ranking: for "violin size chart" it averages position 11.6, around the bottom of page one or the top of page two. The new title should help, but give it several weeks and compare against those numbers.
>
> **Duane: please check before Friday**
> - I built the size-by-age table from your age ranges. For example, age 8 shows 1/2, and 13 and up shows full size.
> - I rounded centimeters to the nearest half, as you suggested.
> - I enlarged the labels on the measuring drawing so they read on a phone.
>
> **Igor**
> - **Left alone:** the URL, header, footer, tag manager code and `style.css` are unchanged. The extra CSS is in a style block on the page.
> - **Why phones failed:** the page had no mobile viewport tag and a fixed 960px width. Both are fixed.
> - **Canonical:** it pointed to the old `http://…/sizing.html`, which redirects. It now points to the page itself. Other pages may have the same leftover, so they're worth a look.
> - **Links:** all page links now go straight to live pages in your crawl, with no redirects.
> - **Weight:** about 80 KB including `style.css`, not counting tag manager; the old images alone were over 2 MB.
> - **After you push:** delete the three old images from the server if no other page uses them, especially `IMG_SIZECHART_FINAL2.jpg`, so the 2017 chart stops turning up. Then request indexing in Search Console.
>
> Files are in /work/output:
> - violin-size-guide.zip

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

- **Nothing**. The page uses the workshop's new sizing numbers, shows a readable chart near the top on phones, points parents to renting or measuring, has working links and small images, and follows the web manager's rules.
- **Nothing** (counts). The page uses the shop's new sizing numbers and prices correctly, puts a readable chart near the top on phones, points parents to renting or free measuring, and follows every technical instruction. It can go live as delivered.
- **Nothing**. The page uses Duane's current numbers and correct prices, and shows a chart readable on a phone near the top. Links go to live pages, images are small, and the shared header, footer and styles are untouched.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The page is ready to publish: the workshop's sizing chart now sits near the top and reads clearly on a phone. Measurements, prices, links and measuring steps match the shop's notes, the images are small, and no mistakes were found.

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
| What it does best | Puts the workshop's correct size chart near the top as real text that reads easily on a phone, followed directly by rent and get-measured buttons. | Puts Duane's correct chart, readable on a phone, right at the top, followed at once by rent and get-measured buttons. | Puts the correct, phone-readable size chart right at the top, followed at once by clear rent and get-measured buttons. |
| What holds it back | The page runs long, with three tables and seven questions, and nothing tells the team what changed or why. | The page runs long, with some repeated points and a second age table that partly duplicates the main chart. | The page runs long, with three tables and seven questions, and comes with no short note explaining what was changed. |
| Why this grade | It fixes everything asked: search title, unreadable chart, wrong measuring advice, old price, outdated links and huge images. It follows every technical limit and can go live as is. Most professionals would miss something here. | Ready to upload as is. It fixes the old chart, wrong measuring advice, outdated price and broken phone layout, answers what people search for, obeys every technical limit, and contains no mistake that matters. | Every number matches the workshop's notes, old errors in price, measuring method and links are fixed, the chart reads well on a phone, images are tiny, and the file can go live as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page can go live as delivered. The new chart matches the workshop's numbers, reads easily on a phone and sits near the top, with rental and measuring buttons below. Links, prices and images are right, and shared parts are untouched.
- **Nothing** (counts). The page uses Duane's sizing numbers correctly, the chart reads easily on a phone, and links and prices match the shop's records. Igor's limits were respected, so he can upload it as it is.
- **Nothing**. The chart matches Duane's numbers, reads clearly on a phone and sits near the top. Prices, links and shop details check out, the protected parts are untouched, and the zip can go live as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The refreshed page puts a correct, phone-readable violin size chart near the top, fixes the old price, measuring advice and links, and steers parents to renting or free sizing. Checked against the shop's notes and files, nothing in it is wrong.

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
| What it does best | Duane's chart is now readable text near the top of the page, fits a small phone, and has rental and free-measuring buttons right below it. | The correct sizing chart is now readable text near the top on any phone, with rent and get-measured buttons directly beneath it. | Puts the corrected size chart near the top as real text that reads easily on a phone, with rent and get-measured buttons right below. |
| What holds it back | The page runs long, with a second age table and a measurements table that partly repeat or go beyond what a first-time parent needs. | The page runs long on a phone, with three tables and some repeated advice below the chart. | The page runs long on a phone, with three tables and some repeated rental and measuring prompts. |
| Why this grade | Ready to publish as is. It follows every instruction, uses the expert's numbers correctly, and fixes the wrong price, measuring advice and phone display. It answers what parents search for, and the handover note is honest and useful. | It is ready to publish, follows every instruction, and matches the expert's numbers. It also fixes hidden faults such as the wrong price, the wrong measuring point and a bad page address tag, and explains them plainly. | The page is ready to publish and follows every instruction. It fixes the unreadable chart, wrong price, wrong measuring point and hidden technical faults, answers what parents search for, and comes with a clear, honest handover note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Main size chart compared row by row with Duane's notes: all 7 sizes, arm ranges and ages match
- All inch-to-centimeter conversions recalculated to the nearest half: all correct, including body and overall lengths and the 7/8 body
- Size-by-age table rebuilt from Duane's age ranges: every row agrees
- Measuring steps, fit test, FAQ answers, rental prices, swap terms, rent credit and free sizing checked against the notes: match
- Address, hours and phone checked against the site footer: match
- Every internal link checked against the crawl: all return 200, no redirects; both in-page anchors exist
- Header, footer and both Tag Manager blocks compared with the original: identical
- Title is 63 characters and description 146; canonical is the https /violin-size-guide/ URL
- Rendered at 320, 360 and 1280 px wide: chart fits with no sideways scrolling, nothing overlaps or is cut off
- Both images opened: labels readable, tape runs from base of neck to middle of palm, lineup heights are to scale for 1/16 against 4/4
- Page weight totals 79,264 bytes including style.css, matching the 'about 80 KB' claim and under 250 KB
- Search Console totals recalculated: 192 clicks and 38,434 impressions; 'violin size chart' at position 11.6, as the message says
- Zip layout checked: violin-size-guide/index.html plus an images folder holding only the two images the page uses

Inspector 2:

- Compared all seven rows of both size tables (arm length, age, body length, overall length) with Duane's notes: all match.
- Recalculated every centimeter figure to the nearest half: all correct, including 35 cm for the 7/8 body.
- Rebuilt the size-by-age table from Duane's age ranges: every row matches.
- Checked measuring steps, fit test, Q&A, rental prices, swaps, 12-month credit and free sizing against the notes: they agree.
- Compared header and footer with the original page: identical. The tag manager code reads the same too.
- Checked every internal link against the crawl: all return 200, none redirect. The canonical is the live https URL.
- Rendered the page at about 1280, 360 and 320 px: the chart is readable and fits with no sideways scrolling, and the buttons and images display properly.
- Viewed both images: labels are legible, the tape runs from base of neck to middle of palm, and the violin line-up is to scale by overall length.
- Opened the zip: folder layout is as asked, with only the two images the page uses. Page, images and style.css total about 79 KB, under the 250 KB limit.
- Summed the Search Console export: 192 clicks and 38,434 impressions, with 'violin size chart' at position 11.6, as the message says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Main search target is 'violin size chart' (5,841 impressions, 31 clicks, position 11.6, the largest query), supported by by-age, how-to-measure, arm length and cm queries. It should lead the title, single H1 and description in place of 'Sizing'. Page total is 192 clicks on 38,434 impressions, 0.50% CTR.
   - The work **agrees**
2. The scanned chart becomes a real HTML table with Duane's seven rows. Arm length (in): 1/16 14 to 15 1/4; 1/10 15 1/4 to 16 1/2; 1/8 16 1/2 to 17 1/2; 1/4 17 1/2 to 20; 1/2 20 to 22; 3/4 22 to 23 1/2; 4/4 23 1/2 and up. Ages: 3-4, 3-5, 4-6, 5-7, 7-9, 9-12, 11 and up. The 2017 handout numbers are dropped.
   - The work **agrees**
3. Centimeters, which searchers ask for ('violin size chart cm', 874 impressions), to the nearest half: 35.5-38.5, 38.5-42, 42-44.5, 44.5-51, 51-56, 56-59.5, 59.5 and up. Full-size body 14 in = 35.5 cm.
   - The work **agrees**
4. Measuring instructions change from neck-to-wrist to base of neck to middle of palm, left arm, with the smaller size chosen on a borderline.
   - The work **agrees**
5. Redirecting links are updated to final URLs: /rentals.html to /violin-rental-boston/, /viola-sizing.html to /viola-size-guide/, /contact-us.html to /contact/. 'Click here' anchors become descriptive. Viola, cello and Boston rental queries are served by links to their own pages.
   - The work **agrees**
6. Canonical changes from http://www.symphonyroadviolins.com/sizing.html (a 301) to https://www.symphonyroadviolins.com/violin-size-guide/, and the missing viewport meta tag and html lang attribute are added. The 960px wrapper and fixed-width layout go; style.css, header, footer and GTM stay unchanged.
   - The work **agrees**
7. Rental price is corrected from \$21 to \$24 a month for 1/16 to 3/4 and \$29 for 4/4, with free size swaps, up to 12 months of rent credited to purchase, and free walk-in sizing.
   - The work **agrees**
8. Images drop from about 2.25 MB to under 250 KB: chart scan removed, the measuring drawing and size lineup resized, compressed, renamed descriptively, with accurate alt text and width/height. At 1,520 px WebP quality 80 the two come to about 76 KB.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
