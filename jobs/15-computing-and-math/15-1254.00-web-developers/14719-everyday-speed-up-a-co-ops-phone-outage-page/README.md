# Speed up a co-op's phone outage page

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14719

> **O\*NET task:** Recommend and implement performance improvements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why an electric cooperative's outage page takes 20 seconds on phones, fix it to meet set limits, and explain the results on one page. |
|:---|:---|
| Employer (invented) | Crossbranch Utility Technologies Cooperative, Springfield, MO (client: Finley Valley Electric Cooperative) |
| To hand over | Zip of the rebuilt, release-ready web page with server settings, and a one-page before-and-after summary (PDF or Word) |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Torres, Member Services Manager, Finley Valley Electric Cooperative <dtorres@finleyvalleyec.com>  
> **To:** Yuki Singh, Web Development, Crossbranch Utility Technologies Cooperative, Springfield <ysingh@crossbranchutc.com>  
> **Cc:** Terry Wong <twong@crossbranchutc.com>  
> **Date:** Monday, March 16, 2026, 8:12 AM  
> **Subject:** Outage page too slow on phones, need it fixed this week
>
> Yuki,
>
> Terry says you're the one to fix our outage page. On March 6 members sat looking at "Loading" for 20 seconds or more, gave up and called us. The phones were jammed until midnight.
>
> Our board's storm plan sets two limits for a first visit, on the phone profile Terry used:
>
> - outage numbers and list on screen within 3 seconds
> - no more than 500 KB for the whole first load
>
> Please work out what's slowing it down and fix it.
>
> What has to stay: the map, area tap, search, sorting, Español, the printed list, the red notice and the page counts for my monthly report. It should look the same to members. The rotating photos can go if that helps, but keep the lineworker. When the outage feed changes, an open page should show it within about a minute.
>
> Send me two things by Thursday, March 19:
>
> 1. A zip of the finished page, same folders as now, ready for Terry's team to put live. Include the server settings file if you change it.
> 2. One page (PDF or Word) I can hand to Maxine Dean, our general manager. She isn't technical. Show before and after, what you changed, what the page was sending on storm night, and anything else you recommend that needs our OK or someone else's work.
>
> Terry pulled these for you:
>
> - fvec-outage-page_2026-03-12.zip: the page as it is now, with Curtis Nelson's notes in the README
> - phone-trace_2026-03-12.har and phone-filmstrip_2026-03-12.png: his phone test, run with the March 6 outage numbers
> - storm-night-access_2026-03-06_2000-2010.log: ten minutes of the server log, one visitor in 40, with addresses swapped for visitor numbers
> - browser-report_2026-02.csv: what members use
>
> Denise Torres  
> Finley Valley Electric Cooperative  
> 417-555-0100

Files that came with it ([all of them as text](inputs-as-text.md)):

- [browser-report\_2026-02.csv](inputs/browser-report_2026-02.csv) · CSV table, 1 KB
- [fvec-outage-page\_2026-03-12.zip](inputs/fvec-outage-page_2026-03-12.zip) · ZIP archive, 1.9 MB
- [phone-filmstrip\_2026-03-12.png](inputs/phone-filmstrip_2026-03-12.png) · picture, 172 KB
- [phone-trace\_2026-03-12.har](inputs/phone-trace_2026-03-12.har) · HAR file, 89 KB
- [storm-night-access\_2026-03-06\_2000-2010.log](inputs/storm-night-access_2026-03-06_2000-2010.log) · log, 394 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fvec-outage-page\_2026-03-19.zip](output/fvec-outage-page_2026-03-19.zip) · ZIP archive, 1.7 MB
- [outage-page-before-and-after.pdf](output/outage-page-before-and-after.pdf) · PDF, 160 KB

outage-page-before-and-after.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="outage-page-before-and-after.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> **To:** Denise Torres  
> **Cc:** Terry Wong  
> **Subject:** Outage page: finished files for March 19
>
> Denise,
>
> The new outage page is ready for Terry's team to put live, and the one-page summary for Maxine is attached. In my tests it meets both storm plan limits. Those tests ran on a copy of your server setup, so the live server still has to confirm them.
>
> | First visit, Terry's phone profile, March 6 numbers | Limit | Before | Now |
> |---|---|---|---|
> | Numbers and list on screen | 3 sec | about 20 sec | 1.3 sec (1.8 at worst in a stricter test) |
> | Whole first load | 500 KB | 3,515 KB | 153 KB (up to about 285 KB on the oldest iPads) |
>
> **What was wrong:** The page waited for every photo and the map before it asked for the outage numbers. Almost nothing was compressed. Every open page also downloaded the map and outage list again every 15 seconds.
>
> **What stays the same:** I compared the old and new pages side by side on phone, tablet and desktop sizes, in English and Spanish. Search, sorting, area tap, the red notice and the printed list all match. The lineworker photo stays, and the storm and spring photos are gone. An open page shows a feed change within about a minute.
>
> **Your monthly report:** Page counts may rise slightly. The old page didn't count a phone visit until about 6 seconds in, so people who gave up sooner were missed.
>
> **Terry, before this goes live** (full steps are in the README):
> 1. **Copy the live red notice into the new folder first.** The zip holds the March 6 notice, and it would reappear on the page.
> 2. **Install the new server settings file with the page.** With the old settings the page misses both limits (3.5 sec, 577 KB). I had no nginx here to test the file on, so run `nginx -t` before you reload.
> 3. **Check what I couldn't.** Try a real old iPhone or iPad, the phone app and the dispatch wallboard, then rerun the speed test on the live address.
>
> **Two things need Finley Valley's OK.** Neither holds up the launch:
> - **A shorter outage list for the web page.** This means a request to your outage system vendor. The current public file also carries 90 days of history, crew log entries and equipment numbers.
> - **A safer way to post the red notice.** Today one typing slip in that file keeps the new text from showing.
>
> The storm-night totals in Maxine's page are estimates, scaled up from the log's one visitor in 40.
>
> Yuki
>
> Files are in output/:
> - fvec-outage-page_2026-03-19.zip
> - outage-page-before-and-after.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 35 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The page works, looks the same and, in the maker's tests, beats both storm limits. The one-page summary is clear and honest. Old numbers after pressing Back correct themselves within the minute Denise allowed.
- **Nothing** (the middle answer). The page looks the same, keeps every required feature and, in its own tests, beats both storm limits. Old numbers after pressing Back are time-stamped and correct themselves within a minute, the delay the request allows.
- **Nothing**. The page looks and works as before, and its reported test results are well inside both storm limits. The Back-button flaw corrects itself within a minute, the delay Denise accepts. The manager's page is clear and complete.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Make the page's first request for outage numbers and the notice demand a fresh copy from the server, correct the notes claiming this already happens, then retest the Back button.
- **35 minutes** (counts). Make the page's opening request for outage numbers and notice always fetch fresh copies, test the Back button in the main browsers, correct the notes, and re-zip.
- **35 minutes**. Make the page's first request for outage numbers and notice always fetch fresh copies, correct the notes claiming this already happens, test the Back button, and re-zip.

**Confirmed mistakes**

Mistakes that matter:

1. When a member returns with the Back button and the browser rebuilds the page from its stored copy, old outage numbers and notice can show for a full minute. The notes wrongly say the server is checked every time; the first request should force a fresh copy. *(does not work)*

The verdict: The new page comfortably meets both storm limits, looks and works like the old one, and comes with a clear, accurate one-page summary. One fault needs fixing: returning with the Back button can show out-of-date outage numbers for up to a minute.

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
| What it does best | It beats both storm limits by a wide margin while the page looks the same, works on old iPhones and comes with careful go-live steps. | It reports cutting the wait from about 20 seconds to 1.3 and the download to 153 KB while the page looks and works the same. | It beats both board limits by a wide margin, at 1.3 seconds and 153 KB, while the page looks and works the same for members. |
| What holds it back | A member returning with the Back button can see old outage numbers for up to a minute, though the notes say every load is checked. | After using the Back button, a member can briefly see old outage numbers for up to a minute, though the notes say this cannot happen. | Members returning with the Back button can see old outage numbers for up to a minute, though the notes say every load is checked. |
| Why this grade | By its own tests, numbers appear in about 1.3 seconds and the download falls to 153 KB. Everything asked to stay is kept, and the manager's page is plain and honest. The Back-button flaw is brief and corrects itself. | Its tests show both storm limits met with wide room, every required feature is kept, and old phones and safe release are handled. The manager's page is clear. The Back-button slip is narrow and corrects itself within a minute. | The page is fast, small, looks unchanged and comes with careful release steps and a clear one-page summary for the manager. The Back button flaw is real but brief and corrects itself within a minute. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new page works, looks the same and beat both storm limits when I tested it. Every feature I tried still worked. The manager's one-page summary is clear, and the go-live steps are routine and spelled out.
- **Nothing** (counts). The page loads correctly with its features kept, its file sizes fit well under the limit, and the manager's one-pager is clear and matches the server log. Remaining live-server checks are normal launch steps, clearly written out.
- **Nothing**. The new page looks the same apart from the dropped photos, keeps every feature asked for, and its reported test results are well inside both limits. The one-page summary is clear, and the go-live steps are spelled out.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The rebuilt outage page shows the numbers and list in just over a second, at about 155 KB, with every required feature matching the old page. The server settings work, and the manager's summary is clear and accurate. No real mistakes were found.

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
| What it does best | It fixes the real causes of the delay, beats both limits comfortably, and keeps every feature, including support for old iPhones. | It cuts the first visit to about 1.3 seconds and 153 KB while the page looks and works the same for members. | It fixes every real cause of the delay, lands far under both limits, and keeps the page looking and working the same. |
| What holds it back | The server settings file was never run on real nginx, so Terry's team must check it before launch, as the message openly says. | The server settings file was never run on real nginx, so Terry's team must test it before going live. | The server settings file was never run on real nginx, so Terry's team must check it and confirm the speeds live. |
| Why this grade | The page now loads in about 1.3 seconds and 153 KB with everything kept. The manager's page is plain and honest, and the launch notes catch traps, such as the old red notice reappearing, that many developers would miss. | Both storm limits are met with wide margin in testing, every required feature stays, and old iPhones still work. It also catches launch traps, such as the old red notice reappearing, and the manager's page is plain and honest. | The page now loads in about 1.3 seconds and 153 KB, with every feature kept. Old iPads are covered, launch traps are flagged, and the manager's page is clear and honest about what remains untested. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Installed nginx 1.24.0 and loaded the submitted outage.conf: nginx -t passes. gzip, no-cache, 30-day and no-store headers come out as the README says, and src/, conf/ and README.md return 403.
- Ran the phone profile (1.6 Mbps down, 150 ms round trip, CPU slowed 4x): numbers and list showed in about 1.2 s. First load was 155 to 172 KB depending on screen density. Both board limits are met and the claims hold.
- Ran the old page on the same setup: 19.0 s and 3,515 KB, matching the HAR and filmstrip. The new page with the old server settings took 3.3 s and 585 KB, so it misses both limits as stated.
- Compared old and new pages at 412, 820 and 1366 px in English and Spanish: text and styles are identical, and visible layout positions match within 0.1 px. The slider dots and extra photos are gone, as disclosed.
- Sorted all six columns both ways, filtered by all 12 areas, ran searches and switched language in both starting languages: 0 of 30 results differed from the old page.
- Compared the printed list, old and new, in English: same content, same layout, 4 pages each.
- Changed the feed and the red notice while a page was open: the page showed both after about 60 s. Unchanged files return 304 on refresh and on a repeat visit.
- Failure cases: the list still shows if the map file fails, the page recovers by itself after a feed error, an empty outage list is handled, and a typing slip in the notice does not break the page.
- Page counter: one count.gif hit per visit with p, l and w filled in, sent no-store.
- Recalculated the storm log without phone-app requests: 13.3 GB total, map 5.9, outage list 4.9, rest 2.5. About 73% was repeat downloads, and the median phone wait was 17 s. The 0.2 GB estimate for the new page is reasonable.
- Reran make-territory.py: its output is identical to the shipped map file. The cut-down fonts cover all the Spanish letters and punctuation checked.
- Checked the PDF: one page, readable, figures agree with the message and README, and it covers every item the brief asked for.

Inspector 2:

- Ran the submitted outage.conf on real nginx 1.24.0 (only ports and paths changed): nginx -t passes, HTTP/2 is on, gzip and cache headers match the README, and src/, conf/ and README.md return 403
- First load on the phone profile (412x823, 1.6 Mbps, 150 ms, 4x CPU slowdown): numbers and list at about 1.1-1.2 s, and about 155 KB without the favicon (172 KB on the sharpest screen). This agrees with the claimed 1.3 s, 153 KB and 170 KB
- Old page re-run: about 19 s and 3,520 KB. The HAR first load sums to 3,515 KB, as stated
- New page with the old server settings: 3.3 s and 583 KB, so it fails both limits as the message warns
- Old and new pages compared at 6 widths in English and Spanish: no layout, text, colour or font differences, and page heights are identical
- Sorting on all 6 columns, search, area tap, show all and the language switch: list output identical to the old page in every case
- Printed list in English and Spanish: same text and same 4 pages as the old page
- Feed change on an open page showed within 57 s; notice change and notice clearing within 60 s; a broken notice.json left the old notice up; the page recovered from a missing feed in 3 s
- Unchanged feed and notice return 304 on the one-minute check. The map file is not fetched again while the page is open
- count.gif: one hit per page view, with p, l and w filled in and the correct language
- Storm log recalculated x40: 13.35 GB total, map 5.94 GB, outage list 4.90 GB, 74% repeat downloads, and a median phone wait of 17 s before the numbers were requested. All match the one-page summary
- make-territory.py run on the full engineering file reproduces the shipped territory.geojson exactly
- Cut-down fonts cover every character in the page wording, feed and notice that the old fonts covered. The only loss is the sort arrows in Montserrat, which the page does not draw in that font
- Scripts read for browser support: plain ES5 with JPG fallbacks, which suits Safari 12.1 (1.39% of sessions). Not run on a real device
- PDF is one letter-size page, readable, with nothing overlapping. It covers before and after, the changes, storm-night sending and the recommendations with who must act

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Before, first load: 28 requests and about 3.51 MB (3,507,286 bytes of bodies in the HAR up to the first outages.json; 3,514,996 with headers). By type: images 1.24 MB, fonts 0.94 MB, data 0.85 MB, scripts 0.37 MB, CSS 0.10 MB. Later entries in the HAR are the first 15-second refresh.
   - The work **agrees**
2. Before, time to numbers and list: about 20 s. The HAR shows DOMContentLoaded 5.9 s, load 14.3 s, and the first outages.json finishing at about 19.3 s; the filmstrip still shows the Loading cover at 18 s and the list at 20 s.
   - The work **agrees**
3. Main cause of the wait: outage.js starts only on window load, after every picture and font, then fetches territory.geojson (463,912 bytes) and notice.json with synchronous requests before outages.json (385,653 bytes), all behind a full-page Loading cover. Blocking head scripts and the chained CSS @imports keep the screen blank for the first 6 s.
   - The work **agrees**
4. Server causes in conf/outage.conf: gzip is on but with no gzip\_types, so only HTML is compressed; Cache-Control no-store applies to every file; HTTP/2 is off. On nginx 1.24 it is enabled with 'listen 443 ssl http2', not 'http2 on' (1.25.1 and later). Gzip alone takes outages.json from 385,653 to about 26,000 bytes.
   - The work **agrees**
5. Both limits can be met with every required function kept. A trial rebuild came to about 0.19 MB on first load, with the list on screen at 1.5 to 1.8 s on the same phone profile (limits: 500 KB and 3 s). The rebuilt page must still show 2,527 members out, 38 active outages, 89.2% with power and 21 restored in 24 hours from the sample feed.
   - The work **agrees**
6. Storm-night log, 10 minutes, 1 visitor in 40: 1,565 requests, about 337.6 MB, 24 page views by count.gif. territory.geojson (320 requests, 148.5 MB, 44%) and the page's outages.json (320 requests, 122.4 MB, 36%) make up about 80% of the bytes. Scaled by 40 that is about 13.5 GB in ten minutes, roughly 180 Mbps.
   - The work **differs, and the work is right**: Work says 13.3 GB because it leaves out phone app and wallboard requests; the log confirms that for the page alone.
7. Refresh: the feed changes only every 5 minutes, yet the page refetches the feed and the unchanging map every 15 s with cache-busting addresses. Checking about every 60 s with conditional requests (304 when unchanged) and loading the map once meets the one-minute rule and removes most of the storm traffic. outages.json and notice.json must still be revalidated, not cached for long.
   - The work **agrees**
8. Browser support at the 1% line includes Safari 12.1 on iOS (566 of 40,742 sessions, 1.39%) and Chrome 109 (1.07%). Safari 12.1 cannot show WebP or AVIF, so pictures need a JPEG or PNG fallback and scripts must avoid newer syntax. Needs others' work: ask the OMS vendor for an active-only feed (about 2.6 KB gzipped against 26 KB), since the app and wallboard share the present file.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
