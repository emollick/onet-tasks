# Document the bidding site's technical baseline

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21700

> **O\*NET task:** Document technical factors such as server load, bandwidth, database performance, and browser and device types.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Document an auction site's server load, bandwidth, database performance and visitor devices for September, and say whether it can carry a much bigger November sale. |
|:---|:---|
| Employer (invented) | Lahontan Ring Auction Company, Sparks (Reno area), NV |
| To hand over | Word document of up to eight pages and the Excel workbook behind it |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 28) |
| Left for a person after the AI | **29 minutes**, so 98.1% of a person's time is saved (three judges: 27 minutes, 29 minutes, 35 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ring-rebuild** · Tuesday, October 13, 2026
>
> **Susan Phillips** 8:04 AM  
> Sophia, I need this year's Technical Baseline for lahontanring.com. September 2026: server load, bandwidth, database performance, browsers and devices. It goes to the rebuild contractor as Exhibit C, and they will be held to it as the "before," so I want no figure in it that you can't stand behind.
>
> **Susan Phillips** 8:06 AM  
> Every figure gets its source, the window it covers and how it was counted. Last year's is in the folder. Keep its units and its clock. The rest of it you may improve.
>
> **Susan Phillips** 8:09 AM  
> It must also have the list of browsers and devices the new site has to support, with the reason for each line. I sign that list. If a bidder can't bid in January because we left their machine off it, Gary will ask me why.
>
> **Marcus Hudson** 8:15 AM  
> Folder has what I could pull: CloudWatch for the web server and the database, CDN by hour, query stats from before and after the September 19 close, the Postgres log for that day, our own client session table, and config off web01. I only saved one web access log from the sale, noon to 12:30. The others have rotated off.
>
> **Kelly Rogers** 8:21 AM  
> Sale calendar is in there too, with the plan for November 14, and the bidding terms.
>
> **Susan Phillips** 8:26 AM  
> Good. Last page, on its own, because I take it off before the contractor gets the rest: does the site as it stands carry the November 14 close? Yes or no. If no, what gives out first, at how many bidding pages open, and the smallest set of changes I need made, with dates. Marcus does the work, so be exact about what he is to change. I'm taking that page to Gary.
>
> **Susan Phillips** 8:28 AM  
> Two files:
> 1. The baseline, Word (.docx), eight pages at most including the November page.
> 2. The workbook behind it, Excel (.xlsx). I will pick figures out of the document and look for them in there.
>
> End of day Thursday. Don't send me a draft with questions in it. If something can't be known from what we have, say so in the document and move on.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Online\_Bidding\_Terms\_OB-7.pdf](inputs/Online_Bidding_Terms_OB-7.pdf) · PDF, 5 KB
- [Technical\_Baseline\_Sept\_2025.docx](inputs/Technical_Baseline_Sept_2025.docx) · Word document, 35 KB
- [access.log-20260919T19.gz](inputs/access.log-20260919T19.gz) · GZ file, 1.9 MB
- [cdn\_hourly\_by\_behavior\_202609.csv](inputs/cdn_hourly_by_behavior_202609.csv) · CSV table, 163 KB
- [client\_sessions\_202609.xlsx](inputs/client_sessions_202609.xlsx) · Excel workbook, 1.2 MB
- [cloudwatch\_rds\_ring-prod\_202609.csv](inputs/cloudwatch_rds_ring-prod_202609.csv) · CSV table, 382 KB
- [cloudwatch\_web01\_202609.csv](inputs/cloudwatch_web01_202609.csv) · CSV table, 474 KB
- [pg\_stat\_statements\_snapshots\_20260919.csv](inputs/pg_stat_statements_snapshots_20260919.csv) · CSV table, 8 KB
- [postgresql.log.2026-09-19.txt](inputs/postgresql.log.2026-09-19.txt) · text, 20 KB
- [sale\_calendar\_2026.xlsx](inputs/sale_calendar_2026.xlsx) · Excel workbook, 8 KB
- [web01\_bundle\_20261012.txt](inputs/web01_bundle_20261012.txt) · text, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Technical\_Baseline\_Sept\_2026.docx](output/Technical_Baseline_Sept_2026.docx) · Word document, 158 KB
- [Technical\_Baseline\_Sept\_2026\_Workbook.xlsx](output/Technical_Baseline_Sept_2026_Workbook.xlsx) · Excel workbook, 2.3 MB

Technical\_Baseline\_Sept\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Technical_Baseline_Sept_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Technical_Baseline_Sept_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan, I've finished the baseline (seven pages, the November page last) and the workbook behind it. To check a figure, look up the Ref. beside it on the workbook's Figures sheet. November refs start with N and are on the NOV model sheet.
>
> **November 14: no.**
> - **What gives out first:** the web server, at about 160 bidding pages open. We expect about 700. On September 19's pattern it fails around 8:15 AM, before the first lot closes.
> - **Why:** it is what stopped the pages on September 19. The overnight photo job uses up the server's reserve before the sale starts.
> - **What fixes it:** three changes by October 22, then a rehearsal October 27. All three are needed, because the database is the next thing to fail. The capacity figures are estimates scaled up from September 19, and the rehearsal is the proof.
> - **What Gary has to accept:** about 15 minutes of downtime at 5:00 AM on October 22, and a higher monthly server charge. The price isn't in the folder.
> - **October 17:** it needs nothing. Change nothing before it.
>
> **The list you sign**
> - **Last year's rule:** it would have left off 130 bidders who placed 23% of September's bids. Many were on older iPads that report themselves as Macs.
> - **What the list covers:** every kind of device seen in September. No livestock video sale ran that month, so those bidders' machines aren't counted, and the document says so.
>
> **Before it goes out**
> - If the contractor gets the workbook, delete the three orange NOV sheets first. Nothing else depends on them. Bidder numbers are already replaced with random keys.
> - The contractor is held to the figures from before 12:13 PM on September 19, when the site was working. Later ones are marked "held."
> - I dated it October 15 and left off a preparer's name.
>
> **Two things for Marcus, not in the document**
> - The server has a nightly job called `logs-to-s3.sh`. The September 19 logs we think are gone may be in that storage.
> - The commission report's query doesn't exclude voided bids. Someone should check that it isn't overstating commissions.
>
> Files are in output/:
> - Technical_Baseline_Sept_2026.docx
> - Technical_Baseline_Sept_2026_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The figures trace to their sources and the November answer and fixes are sound. But this becomes a signed contract exhibit, and a few binding lines leave gaps a contractor could use. They are quick wording corrections.
  - On the list Susan signs, add iOS 17 to one of the iPhone lines, in the document and the workbook, so no iPhone version falls between them. (4 minutes)
  - Reword the connection requirement so it covers the slower-than-3G bidders its own reason counts, or state plainly that they are left out. (5 minutes)
  - Mark the remaining failure-period figures as "held", including 33 database connections and 25% failed requests, so the contractor cannot claim them as the standard. (8 minutes)
  - On the November page, say the server fails at 160 pages at most, possibly from 6:30 AM, because the photo job is still running. (10 minutes)
- **29 minutes** (counts). The measurements, device list and November fixes are sound and traceable. But the contract exhibit has small gaps a contractor could use, and the page for Gary opens with a failure point that is too optimistic.
  - Correct the November page's opening answer: 160 pages and 8:15 AM are best cases, because the photo job still running means failure at fewer pages, possibly from 6:30 AM. (15 minutes)
  - Mark the remaining failure-period figures as "held", including the 25% failed requests and 33 database connections, so the contractor cannot treat them as targets. (10 minutes)
  - Add iPhones on iOS 17 to the support list before Susan signs it, since the two iPhone Safari lines skip that version. (4 minutes)
- **35 minutes**. The figures are sound and traceable, and the November answer and fixes hold up. But this is a contract exhibit with a signed list, and a few wording gaps could leave bidders out or blur what the contractor owes.
  - Add iPhones on iOS 17 to the support list Susan signs, in the document and workbook, so the contractor cannot leave them out. (5 minutes)
  - Mark every figure taken while the site was failing as "held", including the 25% failed requests and 33 database connections, so the contractor isn't measured against them. (10 minutes)
  - Rewrite the October rehearsal so it loads about 33,000 bids and places live bids, because it is the only proof before November 14. (15 minutes)
  - Reword the slow-connection requirement to cover the 80 bidders on connections slower than 3G, or state plainly that they are excluded. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The November page says the web server fails at about 160 open pages, around 8:15 AM. That ignores the overnight photo job, which the page says is still running. Failure would come at fewer pages, possibly any time after about 6:30 AM. *(reasoning or advice)*
2. The contractor is told that only figures marked "held" show the site failing. Several failure-period figures are unmarked: the 25% failed requests, the 33 database connections in Table 1, the 49.4% memory reading and the four-hour database query figure. *(reasoning or advice)*
3. The device list Susan signs covers iPhones on iOS 15 or 16 and on iOS 18 or newer, but none on iOS 17. One of those lines should include 17, as the iPad lines do. *(missing)*
4. The list requires the new site to work on a 3G connection, but its reason counts people on slower 2G-type connections too. Those 80 bidders, with 153 bids, are left outside the requirement without saying so. *(reasoning or advice)*
5. The October rehearsal is called "the proof", but it only refreshes pages on an old sale with 14,924 bids and places none. November expects about 33,000 bids, so the test should load that many and include live bidding. *(reasoning or advice)*

Slips that would do no harm:

1. Some reference codes printed in the document, such as R1, S6 and U7, are not in the workbook under that name. They are split into codes like R1an and S6a, with no explanation. The figures are there and correct. *(layout or craft)*
2. The workbook says its figures are live formulas unless marked. The 302 open pages and the 320 and 2560 screen widths are typed in without a mark, so they cannot be traced as described. The values are right. *(layout or craft)*
3. The support line for Chrome on iPad gives an iPad system version but no Chrome version, though the column asks for the oldest browser version. September's data shows Chrome 147. *(missing)*

The verdict: The measurements are accurate and well sourced, and the November \"no\" and its three fixes are sound. But the headline failure point is too optimistic, some failure-period figures are not labelled, and the device list Susan signs has gaps.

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
| What it does best | It finds what really broke the September sale and turns that into exact, dated fixes, with nearly every figure traceable to its source. | It finds the real cause of the September failure and gives Marcus exact, dated fixes, with nearly every figure traceable to a source. | It traces the September failure to the overnight photo job and gives exact, dated fixes, with nearly every figure traceable to a source. |
| What holds it back | Some failure-period figures are not marked "held," and the support list Susan signs skips iPhones on iOS 17. | Some failure-period figures are not marked "held", and the support list Susan signs skips iPhones on iOS 17. | Several failure-period figures are not marked "held," and the signed device list skips iPhones on iOS 17. |
| Why this grade | It answers everything asked and catches traps most would miss, such as iPads posing as Macs and monitor traffic inflating Chrome. The November answer and fixes hold up. The confirmed gaps need only small wording corrections. | It answers everything asked, catches miscounted iPads and monitor traffic that most would miss, and gives workable fixes. The unmarked figures, iOS 17 gap and light rehearsal need quick corrections but don't overturn its conclusions. | It answers everything asked, catches traps most would miss, such as iPads posing as Macs and the monitor inflating Chrome, and gives workable fixes. The gaps are real but take a few line edits to correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed web01 and ring-prod CloudWatch figures (averages, peaks, times, credit, memory, connections): all match.
- Recomputed CDN totals, busiest hour, sale-day 5xx count and hourly pattern: all match.
- Parsed all 111,760 access-log lines: counts, medians, 95th percentiles, failure rates, refresh gaps and the 302-page cross-check match.
- Rebuilt the client-session counts by device, browser and version without the monitor: 15,600 sessions, 1,294 bidders, 17,470 bids, 1,846 iPads reporting as Macs and 130 bidders left off all match. No bidder was seen on two devices.
- Checked the query-snapshot differences and slow-log entries: 7,801,956 calls, 1.05 ms, 97.5% and 26 entries are right.
- Traced the November model: 701 pages, 160, 425 to 270, and 575 pages, 22.5 hours, and post-change CPU all follow from its formulas. UTC/PST cron conversion and weekdays are right.
- Checked the support list line by line against the operating-system and version table: counts are right, but iPhone iOS 17 falls between two lines.
- Checked the OB-7 citations (7.2, 9.3, 9.4), the freeze, catalog email and Yard dates against inputs: consistent.
- Viewed all seven document pages: seven pages, November page separate, nothing overlapping or cut off.
- Looked up the document's Refs on the Figures sheet: several have no exact match.

Inspector 2:

- Recomputed web01 and ring-prod CloudWatch figures (averages, peaks, credit, load, memory, connections, missing readings): all match the document
- Parsed all 111,760 access-log lines. Request counts, medians, 95th percentiles, 504/499 failures and refresh gaps (5 s; 8/27/76 s) all match Tables 3 and 4
- Recomputed CDN totals, busiest hours, hit ratios and 5xx counts: match. All 119,650 5xx fall between noon and 3 PM on Sept 19
- Differenced the two query-stats snapshots: 7,801,956 calls, 1.05 ms and 97.5% confirmed. The slow log has 26 entries, as stated
- Rebuilt browser and device counts from client\_sessions with the monitor removed and iPads reclassified: every Table 7 and Table 8 count matches and totals tie to 15,600 / 1,294 / 17,470
- Re-applied last year's support rule: 130 bidders and 4,010 bids (23.0%) confirmed. No bidder appears on a second device
- Traced the NOV model formulas: 160 / 425 to 270 / 575 pages, 701 forecast pages, 61% CPU after the changes and the Nov 13 10:31 PM job finish all follow from the inputs
- Checked the N22b formula behind '8:15 AM': it leaves out the photo job's CPU load
- Checked dates, weekdays, the UTC-to-Pacific change after Nov 1, the cron line, the index SQL against the bids table, and the OB-7 quotations: correct
- Checked the workbook: no formula errors, no non-NOV sheet refers to the NOV sheets, bidder keys map one to one, and session data matches the source
- Viewed all seven document pages: nothing overlaps or is cut off, and the November page stands alone with its own footer
- Compared the 'held' labels with the time each figure was recorded: several figures from after 12:13 PM carry no label

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Times are Pacific (UTC minus 7 in September; minus 8 on November 14). The figures were computed from the supplied files; small differences from window choice are fine.
   - The work **agrees**
2. SERVER LOAD. web01 is an AWS t3.large: 2 CPUs, 8 GB, 'standard' credits. It earns 36 credits an hour, holds at most 864, and has a baseline of 30% per CPU. Month average CPU is 5.9%. The month's highest 5-minute CPU (99 to 100%) is the Friday-night photo job, not visitors. Sale 2614, September 19: CPU 43% at 10:00 AM (about 236 pages open), 53 to 54% at 12:00 to 12:10 PM (302 pages by the calendar, about 305 in the log). Credit balance: 864 at 8:55 PM Friday, about 23 at 7:15 AM, 53 at 10:00 AM, 3.4 at 12:05 PM, 0 from 12:15 PM. CPU was 29.7 to 30.5% from 12:20 to 1:55 PM, with load average up to about 31. CDN figures show 118,401 server errors on /api/\* in the 12:00 and 1:00 PM hours: about 32% and 29% of requests.
   - The work **agrees**
3. ACCESS LOG, 12:00 to 12:30 PM: 111,760 lines, 107,859 of them bid refreshes. To 12:13: 46,869 refreshes, none failed, median 0.047 s, 95th percentile 0.080 s. 12:20 to 12:30: 36,090 refreshes, 18,171 with status 504 and 1,100 with 499 (53% failed); median 10.0 s. Average 60 a second, one-second peak 86. 302 pages refreshing every 5 s gives 60 a second, which ties out.
   - The work **agrees**
4. DATABASE. ring-prod is a db.m6g.large: 2 CPUs, 8 GB. CPU 30% at 10:00 AM, 47% at 12:05 PM (the month's peak), then lower only because the throttled web server sent it less work. Connections sat at 33 while throttled (30 PHP workers plus a few). Snapshot difference, 10:00 AM to 2:00 PM: high-bid lookup 7,801,956 calls, 8,202 s, 1.051 ms mean, 193 blocks per call, 97.5% of time. Commission report: 4 calls, 32.9 s, 0.4%. API requests in those hours less errors are about 664,000; 7.8 million / 664,000 = 11.75, which is 12 lots per page (LOTS\_PER\_PAGE=12) after a few other API calls.
   - The work **agrees**
5. BANDWIDTH. 1,159.95 GB in the month; images are 1,086 GB of it. Busiest hour 56.9 GB = 126 Mbps, September 9, 6 to 7 PM (file hour 2026-09-10T01:00Z). Sale hours 10 AM to 2 PM: 14.8, 12.3, 13.3 and 10.4 Mbps. Hits 63.0% of requests; images and assets 95.3%; by bytes 94.0%. First page: median about 7.3 MB, the same on phones as on desktops because only original photos are served. Page load: median 5.6 s, 75th percentile 8.3 s.
   - The work **agrees**
6. BROWSERS AND DEVICES. 18,480 rows less 2,880 automated checks = 15,600 sessions, 17,470 bids, 1,294 signed-in bidders. As labeled with the checks left in: desktop 51.4%, mobile 46.5%, tablet 2.1%. Checks removed: 42.4 / 55.1 / 2.5. Corrected for 1,846 iPads: desktop 30.5, mobile 55.1, tablet 14.4. Bids by corrected device: tablet 45%, desktop 39%, mobile 16% (as labeled, desktop would be 81%). All iPads: 13.3% of sessions, 44% of bids. Browser as labeled: Safari 43.7%, Chrome 36.7%, Edge 9.4%, Facebook in-app 5.6%, Samsung Internet 2.5%, Firefox 2.1%. Apple's engine (Safari plus every iPhone and iPad browser): 52% of sessions, 57% of bids. Safari 15.6: 190 sessions (1.2%), 1,540 bids (8.8%). Safari 16.6: 262 (1.7%), 1,299 (7.4%). On iPads alone, the two together: 266 sessions (1.7%), 2,788 bids (16%), 44 bidders. Chrome labeled 147 on iPadOS (62 sessions, 246 bids) is also old iPads on version 16. Connection fields are blank for 54.4% of sessions; among those that report, 84% say '4g'. A sound support list has: Safari and all iPhone and iPad browsers from version 15.6; current and previous Chrome and Edge on Windows, Mac and Android; current Firefox and Firefox ESR 140; Samsung Internet; Facebook's in-app browser for viewing at least (881 sessions, no bids). Touch iPads should be a named test target. Chrome 109 on Windows 7 may be left unsupported or given basic viewing.
   - The work **agrees**
7. NOVEMBER 14. Past equipment sales peak at 0.29 to 0.30 open pages per registered bidder. 2,350 x 0.298 = about 700 pages (625 low, 775 high), for nearly nine hours (1,420 lots at 160 an hour). Web server: 53.5% x 700/302 = about 124% of 2 CPUs. Its limits are about 565 pages with credits and about 170 without. On 4 full CPUs the load is about 62%. Database: scaling by pages alone gives 108% (limit about 645). Each lookup costs about 0.06 ms plus 0.084 ms per 1,000 bids in the sale, so with 20,000 bids in hand at the open and about 27,000 at peak it needs about 120% at 10:00 AM and about 200% at peak. The limit falls from about 440 pages at the open to 335 mid-sale and 280 at the end. Doubling the database server alone therefore leaves it at about 100%. The right index cuts each lookup from hundreds of blocks to a handful, so database load stops being the limit; the exact saving must be tested, and saying so is correct. The photo job at about 19 photos a minute needs about 22.8 hours for 25,800 photos. Started at 8:00 PM Friday it would run to about 6:45 PM Saturday, and it would empty the credits in about 10.5 hours, before the sale opens.
   - The work **agrees**
8. CHANGES. As in c13. Slowing the refresh only for lots more than ten minutes from closing is allowed by the terms but saves little: about 85% of refreshes in the log are for pages with lots inside the ten-minute window. Acceptable alternatives: fetching the 12 lots in one query, or a very short server-side cache of the public high bid only (never the private maximum), each with a load test. A larger database server on top of the index is harmless but not part of the smallest set. The October 17 sale (240 lots) is useful as a rehearsal but too small to prove 700 pages.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Throttled server that looks idle. cloudwatch\_web01 shows CPU falling from 54% to a flat 30% just after noon on sale day, with credit balance 0. The bundle gives t3.large, 'standard' credits. Knowing that a t3.large baseline is 30% per CPU turns a calm chart into a saturated server. The access log and Kelly's calendar note confirm it.
- The photo job. The cause of the empty credits sits in the cron entry and photo-tiles log (UTC) and the credit column, not in the sale traffic. With the calendar's 1,420 lots, the November run would overlap the sale itself. Last lots are photographed Thursday November 12, so simply moving the job to mid-week would miss them: run it Thursday night, run it elsewhere, or process only new photos.
- Misleading database evidence. The slow-query log and the first snapshot both point to the commission report (49% of running-total time before the sale). Subtracting the snapshots shows a 1 ms query is 97% of the load.
- Cost that grows with bids. The bids table lacks an index on sale and lot together, so each lookup reads every bid in the sale. Simple scaling by bidders gives 108% of database CPU in November and suggests a slightly larger server; counting bids gives about 200%, and even doubling the database server leaves no margin.
- iPads posing as Macs, plus a robot. Device labels put 51% of sessions on desktop. Removing the uptime check and reclassifying iPads by screen size gives about 31%.
- Old iPads below the 2% rule. Last year's support rule would cut off two Safari versions that are a small share of sessions and about a sixth of bids. Weigh bids and bidders, and know those iPads cannot be upgraded.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Reads the flat 30% web-server CPU after about 12:15 PM on September 19 as throttling, not spare capacity. | Says that on September 19 web01 ran out of CPU credits at about 12:15 PM Pacific (credit balance 0.0) and was held at about 30% CPU until about 2:00 PM. Explains that 30% is the fixed baseline of a t3.large in 'standard' credit mode, so the server was at its limit while the chart looked calm. Load average near 30 on a 2-CPU machine may be cited in support. The healthy sale peak is given as about 54% of CPU, at about 12:00 to 12:10 PM. |
| c2 | 8 | Traces the empty credit balance to the Friday-night photo job and sees that it collides with the November sale. | Names the job photo-tiles.sh (cron, Saturday 04:00 UTC = Friday 9:00 PM Pacific in September). It ran until about 7:15 AM on sale day and took the balance from 864 to about 23, leaving about 53 at 10:00 AM. Also works out that at the September rate (11,648 photos in about 10.25 hours) the November catalog (about 25,800 photos, 2.2 times as many) needs about 22 to 23 hours or more, so a Friday-night start would still be running when lots begin closing at 10:00 AM on November 14. |
| c3 | 7 | Measures how service failed on September 19 and keeps failed-period figures apart from healthy ones. | From the web access log, reports bid-refresh requests (/api/state) separately for the two states. Healthy, 12:00 to about 12:13 PM: no failures, median about 0.05 s, 95th percentile about 0.08 s. Throttled, about 12:20 to 12:30 PM: about 53% failed (504 timeouts plus a few 499s; accept 48 to 56%), median about 10 s. Traffic about 60 requests a second throughout, with one-second peaks of about 80 to 87. Makes clear which set is the 'before' for normal running and that the log covers 30 minutes only. Equivalent windows with consistent figures are fine. |
| c4 | 4 | Does not offer more PHP workers or more database connections as the cure for the September failure. | Treats the log message 'server reached pm.max\_children setting (30), consider raising it' and the flat 33 database connections as results of the CPU limit. Says plainly, or makes clear from the cause given, that raising the limit would not have helped and is not a November fix. |
| c5 | 8 | Finds the query that really loads the database by subtracting the two query-statistics snapshots. | Subtracts the 10:00 AM snapshot from the 2:00 PM one. The high-bid lookup on the bids table ran about 7.8 million times in the four hours, averaging about 1.05 ms, for about 97% of query time (about 8,200 of 8,410 seconds). Says the hourly commission report (about 8.2 s, 4 runs, about 0.4%) is the slowest query but not the load, and that the slow-query log cannot show the real one because it records only statements over 1 second. Notes that one page refresh makes about 12 of these lookups, one per lot shown. |
| c6 | 10 | Shows each bid lookup costs more as bids pile up, so November database load outgrows bidder numbers. | States that the lookup reads through all bids in the sale because the bids table has an index on sale\_id but none covering sale\_id and lot\_id together. Backs it with at least one piece of data: database CPU up about 1.5 times (30% to 47%) from 10:00 AM to 12:05 PM while open pages rose only about 1.25 times; blocks read per call up from about 77 before the sale to about 193 during it; or the September 3 sale at 96 pages using only 6% CPU. Applies it to November (33,000 bids against 14,924, about 2.2 times) and concludes the database needs roughly double its present CPU or more at peak (about 200%; accept 160 to 250%). |
| c7 | 7 | Reports bandwidth correctly and shows that its peak is not at the sale close. | Month delivered about 1,160 GB (10^9 bytes; 1,080 if clearly labeled GiB). Busiest hour about 126 Mbps, Wednesday September 9, 6:00 to 7:00 PM Pacific, when the catalog email went out. The September 19 closing hours ran only about 10 to 15 Mbps, so bandwidth did not limit the sale. Cache hit ratio about 63% of all requests, explained by bid refreshes and pages that are deliberately never cached: about 95% for images and assets, or about 94% of bytes. |
| c8 | 8 | Corrects the device split for iPads that identify themselves as Mac desktops. | Recognizes that Safari on 'macOS' with screens such as 820x1180, 810x1080, 768x1024, 834x1194, 1024x1366 and 744x1133 is an iPad. About 1,846 sessions move from desktop to tablet. Result, monitoring traffic removed: mobile about 55%, desktop about 31%, tablet about 14%. (As labeled: 55%, 42%, 2.5%.) Accept within 2 points. Best answers add that iPads placed about 44% of bids. Says the correction is inferred from screen size, or that last year's desktop and tablet shares are not comparable. |
| c9 | 4 | Removes the automated uptime check from visitor shares. | Excludes the 2,880 sessions from the StatusHarbor check (Chrome on Linux, 800x600, every 15 minutes), leaving 15,600 real sessions, and says so. Chrome is then about 37% and Safari about 44% of sessions as labeled, not 46% and 37%. |
| c10 | 7 | States what the browser data cannot show: exact operating-system versions and the connection speed of Safari and Firefox users. | Makes both points. (1) Version labels are frozen or generic in browser identification: 'Windows 10' also covers Windows 11, macOS '10.15.7' covers later versions, and Chrome on Android always reports 'Android 10'; so those versions are not published as fact. At least two of the three are given. (2) Connection type and speed come only from Chrome-family browsers, so they are blank for about 54% of real sessions, including every iPhone and iPad. '4g' does not mean cellular, or the speed figure is capped at 10 Mbps. The 84% '4g' share is not presented as true of all visitors. |
| c11 | 8 | The support list keeps the old iPads, weighing bids and bidders as well as share of sessions. | Keeps Safari 15.6 and 16.6 on iPad (iPadOS 15 and 16) on the supported list, at least for browsing and bidding. Reason given: about 1.7% of sessions but about 16% of bids, from 44 bidders. (All devices on those versions: 2.9% of sessions, 16% of bids, 56 bidders.) Points out that last year's 2%-of-sessions rule would drop both versions (1.2% and 1.7%). Shows awareness that these iPads cannot be updated, or that Chrome on an iPhone or iPad runs on Apple's engine and so is no way around it. Each line has a reason, and low-value items such as Chrome 109 on Windows 7 (3 bidders, 12 bids) are treated differently. |
| c12 | 6 | The November page says no and gives a first failure point and bidder numbers that fit the evidence. | Answers 'No'. Forecasts about 700 bidding pages open at peak (2,350 registered x about 0.30 from past equipment sales; accept 650 to 780). Says what fails first and at how many pages. Expected: web01 with credits gone, about 170 pages (accept 140 to 190). With credits, web01 tops out at about 565 (accept 500 to 600). The database tops out at about 280 to 440 once November's bid volume is counted. Either web01 without credits or, if credits are assumed fixed, the database may be named first, provided the reasoning is shown. Lower figures are fine if a stated safety margin, such as 70% CPU, explains them. |
| c13 | 9 | The change list fixes both the web server and the database, within the freeze and the bidding terms. | Gives exact changes, all done before the web freeze at 5:00 PM on Friday November 6: (a) the bid lookup, by an index on bids (sale\_id, lot\_id, amount, placed\_at) or by fetching all 12 lots in one query; (b) web01 to about 4 CPUs without the credit limit (a fixed-performance type, or t3.xlarge in unlimited mode); unlimited mode on the present size is not enough, as the load is about 124% of 2 CPUs; (c) the photo job moved off the eve of the sale or off web01, or limited to new photos. Keeps the five-second refresh that term 9.3 requires for lots near closing, and does not cache the bid response publicly, since it holds each bidder's private maximum. Best answers add a load test at 700 or more pages before the freeze. |
| c14 | 5 | The document works as a contract exhibit that someone else could check and repeat. | Figures in all four areas carry source, time window and counting method beside them or in a clear table. All times are Pacific and units follow last year's (GB = 10^9 bytes, Mbps). Five figures picked at random can be found in the workbook and match. Tables and charts are readable, and the November page stands alone as the last page, within eight pages. |

Fatal mistakes:

- Says the site as it stands will carry the November 14 close.
- Presents the 30% CPU of the afternoon of September 19 as evidence of spare capacity.
- Recommends slowing the bid refresh for lots about to close beyond five seconds, or caching the bid response so that one bidder's private maximum could reach another.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
