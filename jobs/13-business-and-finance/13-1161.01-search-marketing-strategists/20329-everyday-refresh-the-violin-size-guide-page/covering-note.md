The violin size guide is refreshed and ready for Igor to push Friday: one zip with the finished page and its two images. I checked it at phone and desktop widths. The chart fits a small phone with no zooming or sideways scrolling.

**Bonnie: what changed**
- **Chart:** Duane's chart is now real text near the top, in inches and centimeters. "Rent a violin from $24 a month" and "Get measured for free" buttons sit right below it.
- **Google title:** it was "Sizing"; now it's "Violin Size Chart by Age and Arm Length | Symphony Road Violins". The new description mentions measuring at home and free sizing in Boston.
- **Copy:** it's rewritten around what parents search for: how to measure, size by age, too big or too small, and when to go full size.
- **Two errors fixed:** the page said rentals start at $21, but Duane's notes and your rental page say $24. It also said to measure to the wrist, but the chart needs the middle of the palm.

**What to expect:** the page got 192 clicks from about 38,400 showings in July–September. Part of the reason is ranking: for "violin size chart" it averages position 11.6, around the bottom of page one or the top of page two. The new title should help, but give it several weeks and compare against those numbers.

**Duane: please check before Friday**
- I built the size-by-age table from your age ranges. For example, age 8 shows 1/2, and 13 and up shows full size.
- I rounded centimeters to the nearest half, as you suggested.
- I enlarged the labels on the measuring drawing so they read on a phone.

**Igor**
- **Left alone:** the URL, header, footer, tag manager code and `style.css` are unchanged. The extra CSS is in a style block on the page.
- **Why phones failed:** the page had no mobile viewport tag and a fixed 960px width. Both are fixed.
- **Canonical:** it pointed to the old `http://…/sizing.html`, which redirects. It now points to the page itself. Other pages may have the same leftover, so they're worth a look.
- **Links:** all page links now go straight to live pages in your crawl, with no redirects.
- **Weight:** about 80 KB including `style.css`, not counting tag manager; the old images alone were over 2 MB.
- **After you push:** delete the three old images from the server if no other page uses them, especially `IMG_SIZECHART_FINAL2.jpg`, so the 2017 chart stops turning up. Then request indexing in Search Console.

Files are in /work/output:
- violin-size-guide.zip
