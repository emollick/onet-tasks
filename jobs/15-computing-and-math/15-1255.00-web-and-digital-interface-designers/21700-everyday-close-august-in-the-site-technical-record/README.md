# Close August in the site technical record

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21700

> **O\*NET task:** Document technical factors such as server load, bandwidth, database performance, and browser and device types.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a nursery's website technical record with August server, bandwidth, database and browser figures, and issue the revised browser and device support matrix. |
|:---|:---|
| Employer (invented) | Unaweep Seed & Nursery, Grand Junction, CO |
| To hand over | Updated Excel workbook and one-page PDF support matrix |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Emma Tanaka, Web Designer  
> **From:** Harold Goldberg, Operations Manager (hgoldberg@unaweepseed.com)  
> **Cc:** Wanda Wang, Juan Espinoza  
> **Date:** Wednesday, September 2, 2026  
> **Re:** Site technical record, August close
>
> Emma,
>
> Please close August in the site technical record. I need it by end of day Friday, September 4. Wanda and I go through it on Tuesday, before we sit down with Rimrock about renewing the hosting, and Juan starts testing from the new support matrix on the 14th.
>
> What I want back:
>
> 1. `site_technical_record_2026.xlsx`, updated:
>    - a new 2026-08 tab, complete, with the same sections, measures and charts as July
>    - the August row on Trend
>    - the Support matrix tab brought up to Revision 8, in force from September 14, including the test devices and the screen widths
> 2. The Support matrix tab as a one-page landscape PDF, for the test bench.
>
> The August exports are with this memo: server metrics, CDN by day and by content type, database status and slow query log, and the two Analytics files. The change log in the workbook is up to date through the end of the month.
>
> Work to the definitions on the Read me tab, without exception. August will be set beside July and April, and I do not want to find that a figure was counted differently. Leave the closed months as they are.
>
> August was not a quiet month. We had the crawler, the fall catalog page and the opening of fall orders, and the observations should let Wanda see which of them did what. Keep to what the figures and the change log support. If the cause of something isn't known, write that it isn't known.
>
> Check the totals against the exports before you send it. I will.
>
> Harold

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cdn\_content\_types\_2026-08.csv](inputs/cdn_content_types_2026-08.csv) · CSV table, 1 KB
- [cdn\_daily\_2026-08.csv](inputs/cdn_daily_2026-08.csv) · CSV table, 2 KB
- [ga4\_browser\_version\_2026-08.csv](inputs/ga4_browser_version_2026-08.csv) · CSV table, 10 KB
- [ga4\_screen\_resolution\_2026-08.csv](inputs/ga4_screen_resolution_2026-08.csv) · CSV table, 1 KB
- [mariadb\_slow\_2026-08.log](inputs/mariadb_slow_2026-08.log) · log, 232 KB
- [mariadb\_status\_2026-08.txt](inputs/mariadb_status_2026-08.txt) · text, 3 KB
- [server\_metrics\_2026-08.csv](inputs/server_metrics_2026-08.csv) · CSV table, 43 KB
- [site\_technical\_record\_2026.xlsx](inputs/site_technical_record_2026.xlsx) · Excel workbook, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [site\_technical\_record\_2026.xlsx](output/site_technical_record_2026.xlsx) · Excel workbook, 55 KB
- [support\_matrix\_revision\_8.pdf](output/support_matrix_revision_8.pdf) · PDF, 62 KB

support\_matrix\_revision\_8.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="support_matrix_revision_8.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Harold,
>
> August is closed. I've updated the workbook and made the one-page PDF of the Support matrix tab for the test bench. The 2026-07 and 2026-06 tabs, Limits, Read me, Change log and the earlier Trend rows are unchanged.
>
> **Status against the limits**
> - **Over:** peak hourly CPU (95.1%), peak 5-minute load (8.75) and PHP workers (all 40 busy). All three were on 25 August.
> - **Watch:** hours at or above 70% CPU (19), peak memory (80.1%), 5xx errors (0.124%), origin transfer (151.7 GB), cache hit ratio by bytes (75.4%) and slow queries (406).
>
> **Which event did what**
> - **Crawler:** it caused 13 of the 19 high-CPU hours and added little transfer. It ended with the rate limit on the 17th.
> - **Fall catalog page:** PNG files account for 68.8 GB of the 103.0 GB rise in origin transfer since July. Only 29.6% of PNG came from cache, against 93.0% in July, and the cause is not known.
> - **Fall orders:** 1,642 of the month's 1,781 errors came between 09:00 and 12:00 on the 25th. The figures don't separate the opening, the mailing and the ads, and what held the workers is not known.
>
> **Before you meet Rimrock**
> - At the pace of 28 to 31 August, 30 days would come to about 215 GB of origin transfer, over the 200 GB allowance. That is my projection.
> - With PNG cached at July's rate, August would have been about 89 GB. I would fix the plates before buying more allowance.
> - April had 112,846 sessions and never went above 78.4% CPU. The August figures alone do not show that the server is too small.
>
> **For Juan, Revision 8**
> - The iPhone 12 replaces the iPhone 8 as the oldest phone tested.
> - Android Webview moves up to Tier A. Samsung Internet drops to B and Opera on Windows to C.
> - Firefox on Windows stays in A, in its first month under the line.
> - The reference screen for 390 to 429 px is now 393 x 852.
>
> **Checks against the exports**
> - The two CDN files agree on requests, total and cached bytes.
> - Both Analytics files come to 78,366 sessions, and purchases to 2,581.
> - The slow log has 437 entries, the same as the database counter. Less 31 backups, that is 406.
> - The server metrics cover 741 of 744 hours; the missing three are the patching on the 12th.
>
> **My choices, please check**
> - The tab is dated as closed on 4 September.
> - I added Instagram to the Android Webview test, because the ads run there too.
> - The matrix now notes changes in oldest version, which Revision 7 did not.
> - July called August the first fair reading of the revised cart. Too much else changed in August to judge it, so I suggest October.
>
> Files are in /work/output:
> - site_technical_record_2026.xlsx
> - support_matrix_revision_8.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The August figures I recalculated match the exports, closed months are untouched, and the test chart follows the record's rules. The remark that errors did not rise overlooks a few extra errors a day, which changes no decision.
- **Nothing** (counts). The August totals I recomputed match the exports, closed months are untouched, and the test matrix follows the house rules. Saying errors "did not rise" during the crawler overlooks about ten a day, which changes no decision.
- **Nothing**. The August totals, browser versions and slow query counts I recomputed match the exports, closed months are untouched, and the test matrix follows the rules. The crawler error wording is slightly off, but the numbers are tiny and change no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The first observation says errors did not rise while the crawler was running. They rose slightly, to 11, 11 and 8 a day from 0 to 4 a day before, though still only about 0.01% of requests. *(fact or figure)*

The verdict: The August record is complete and its tables, charts, trend row and support matrix match the exports and the house definitions. The observations are careful about unknown causes. The one slip is saying errors did not rise during the crawler, when they rose very slightly.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every August figure follows the record's own definitions, and the observations separate the crawler, catalog page and order opening without overclaiming causes. | Every August figure follows the Read me definitions, and the observations separate the crawler, catalog page and order opening while admitting unknown causes. | Every August figure follows the record's own counting rules, and the observations separate crawler, catalog page and fall orders while saying plainly what is unknown. |
| What holds it back | Observations are dense paragraphs packed with figures, and the first wrongly says errors did not rise during the crawler. | The observations are dense paragraphs packed with figures, and one wrongly says errors did not rise while the crawler was running. | Observations are dense paragraphs packed with figures, and one says errors did not rise during the crawler when they rose very slightly. |
| Why this grade | Totals match the exports, the time-zone, tier and version rules are applied correctly, and the one-page test sheet is ready to use. Most professionals would slip on at least one counting rule; the only error here is trivial. | The August tab, Trend row, Revision 8 matrix and one-page PDF are all complete. Close testing found only one harmless slip, where most professionals would miscount something in time zones, tiers or version rules. | The totals match the exports, closed months are untouched, and the tier and test-device rules are applied correctly. It warns that the hosting allowance will be exceeded, which matters for the renewal. The one slip is trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main totals match the exports, closed months are untouched, and the test matrix follows the house rules on one page. The crawler error remark is slightly off, but the error rate stayed normal and no decision changes.
- **Nothing** (counts). The August figures I recalculated match the exports, the new tab mirrors July, closed months are untouched, and the test matrix follows the rules. One phrase about errors during the crawler is slightly off but changes no decision.
- **Nothing**. The figures I recomputed match the exports, the house definitions were followed, closed months are untouched and the test-bench page fits one sheet. The crawler's few extra errors were trivial and change no status or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The first August observation says errors did not rise while the crawler ran. They did, slightly: 22 in its 22 hours, against 3 in 109 comparable night hours earlier in August. They stayed far below the 0.1% warning line. *(fact or figure)*

The verdict: The August record, Trend row and one-page support matrix match the exports and follow the record's own rules, and the observations separate the month's events clearly. One slip: it says errors did not rise during the crawler, when they rose slightly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It applies every record definition correctly and separates what the crawler, catalog page and orders opening each did, admitting where the cause is unknown. | August is counted exactly to the house definitions, and each event's effect is separated with unknown causes plainly marked as unknown. | Every August figure follows the Read me definitions and ties to the exports, and each event's effect is separated without guessing at causes. |
| What holds it back | The observations are dense blocks of figures, and one wrongly says errors did not rise at all during the crawler. | Observations are dense paragraphs packed with figures, and one wrongly says errors did not rise at all during the crawler's run. | The observations are dense paragraphs, and one says errors did not rise during the crawler when they rose slightly. |
| Why this grade | Everything asked for is there, and testing found no mistake that matters. The tricky counting and tier rules were followed, closed months were left alone, and the covering message gives the manager usable points for the hosting talks. | Everything requested is there and no mistake that matters was found. Closed months are untouched, the test matrix follows the rules, and the message gives managers useful points for the hosting talks. The one slip is harmless. | The month is closed correctly, earlier months are untouched, and the test matrix follows the house rules. It also gives the manager useful points for the hosting talks. The only slip is trivial; most professionals would make more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Server metrics: recalculated all figures from the 741 hourly rows in Mountain time (average, 95th percentile, peaks with times, hours at or above 70%, memory, workers, connections, 5xx, disk, hour-of-day table). All match.
- CDN: total, origin, both hit ratios, MB per session, content-type table and 31 daily rows all match. The two CDN files agree exactly.
- Database: counter differences, queries per second, buffer pool hit rate, temporary tables to disk and size (2.563 GB) all match.
- Slow log: 437 entries parsed and grouped. Counts, totals, averages, longest, rows examined and order all match, with 406 excluding backup. No ship-week entry after 07:00 on 27 August.
- Analytics: 78,366 sessions and 2,581 purchases. Device, browser and screen tables, changes in points and the oldest version at 95% all match for every line.
- Tiers, in-force date, test devices and reference screens checked against the Read me rules. Revision 8 is right, including Webview up, Samsung Internet and Opera down, and iPhone 12 for iPhone 8.
- Statuses checked against the Limits tab. All are right.
- Trend row matches the August tab, and the Trend charts pick up August. The two new August charts point to the August data.
- The sheet files for July, June, Limits, Read me and Change log are identical to the input workbook.
- The PDF is one landscape page, legible, and matches the Support matrix tab.
- Figures in the observations and message recalculated: 13 of 19 hours, 68.8 of 103.0 GB, 215 GB projection, 89 GB with PNG cached, 1,642 of 1,781, 312 slow queries, 29 and 24 plant finder queries. All hold.
- The claim that errors did not rise during the crawler, tested on the hourly 5xx counts, fails.

Inspector 2:

- Server metrics: shifted UTC to Mountain and recalculated every section 1 figure (741 hours, average, 95th percentile, peaks, 19 hours at 70% or above, 5xx rate, hourly averages). All match.
- CDN: daily and content-type files agree on requests, total bytes and cached bytes. 617.1 GB total, 151.7 GB origin, both hit ratios, content shares and daily chart data match.
- Database: month-end less month-start counters give 55.78 queries per second, 99.874% buffer hit rate, 11.7% disk temporary tables and 2.563 GB. All match.
- Slow log: parsed all 437 entries. Group counts, totals, averages, longest, rows examined and order match. 406 without the 31 backups.
- Slow log timing: last ship-week entry is 00:02 on 27 August. 29 plant finder entries fall in crawler hours and 24 on 25 August, as stated.
- Analytics: sessions 78,366 and purchases 2,581. Device, browser and screen groups, changes in points and all oldest versions at 95% recalculated and match.
- Tier rules: Android Webview up, Samsung Internet and Opera down after two months, Firefox on Windows held for its first month under. All correct, as is the in-force date of 14 September.
- Test devices and reference screens: iPhone 12 for iOS 17 and 393 x 852 for 390 to 429 px are correct.
- Statuses against the Limits tab: all correct, including values equal to a line.
- Closed July and June tabs, Read me, Limits, Change log and earlier Trend rows: cell contents unchanged.
- Charts: the August tab has both charts pointing to its own data, and the Trend charts include August.
- PDF: one landscape letter page, readable, and matches the Support matrix tab.
- Observations and message: recalculated the 215 GB projection, the 89 GB PNG case, the 68.8 of 103.0 GB rise and the 1,642 errors. All hold. The crawler error claim does not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Server load (UTC stamps shifted to Mountain, 741 of 744 hours, 3 lost 12 Aug 02:00-05:00): average CPU 26.5%, 95th percentile 61.3%, peak 95.1% on 25 Aug at 10:00 (Over), 19 hours at or above 70% (Watch; 4 on 15 Aug, 6 on 16 Aug, 3 on 17 Aug, 6 on 25 Aug), peak load 8.75 (Over), memory average 58.5% and peak 80.1% (Watch), PHP workers 40 of 40 at 09:00, 10:00 and 11:00 on 25 Aug (Over), disk 100.7 GB (OK), 1,431,901 requests, 1,781 5xx = 0.124% (Watch).
   - The work **agrees**
2. Bandwidth: total 617.1 GB, origin 151.7 GB = 76% of the 200 GB allowance (Watch), hit ratio 75.4% by bytes (Watch) and 82.7% by requests, 8,318,511 requests, 7.87 MB per session, busiest day 25 Aug at 91.3 GB total and 27.3 GB origin. PNG rose from 7.1 GB in July to 98.5 GB with only 29.6% from cache, about 69 GB of the origin transfer, matching the catalog page plates of 20 Aug.
   - The work **agrees**
3. Database (month-end less month-start counters): 149,407,656 queries, 55.8 per second, buffer pool hit rate 99.87% (OK), 11.7% of temporary tables on disk (OK), peak 57 connections (OK), size 2.56 GB, 406 slow queries excluding the backup (Watch; the log and counter show 437 including 31 backups).
   - The work **agrees**
4. Slow queries by total time: plant finder 163 / 730.1 s; admin order search 61 / 321.7 s; ship-week picker 94 / 320.7 s; sales report 18 / 118.9 s; related plants 37 / 108.2 s; settings load 22 / 52.7 s; stock sync 11 / 29.7 s; backup 31 / 596.1 s on the last line. Ship-week entries run only from 11 Aug to early 27 Aug, when the index was added.
   - The work **agrees**
5. Browsers and devices: 78,366 sessions; phone 56.2%, desktop 40.1%, tablet 3.7%; purchase rates 1.94%, 5.11%, 4.26%. Safari iOS 33.53%, Chrome Windows 17.94%, Chrome Android 16.28%, Safari (in-app) 4.02% (July 2.87%), Android Webview 2.41% (July 1.59%).
   - The work **agrees**
6. Support matrix Revision 8 tier results: Android Webview moves up B to A (2.41%); Samsung Internet drops A to B (1.81% then 1.65%, second month under 2.0%); Opera Windows drops B to C (0.44% then 0.38%, second month under 0.5%); Firefox Windows stays A at 1.75%, first month under. No other tier changes.
   - The work **agrees**
7. Oldest versions at 95%: Safari iOS rises from 16 to 17, so the oldest iOS test device changes from iPhone 8 (iOS 16.7) to iPhone 12 (iOS 17.6); Chrome Windows 144, Chrome Android 145, Chrome macOS 145, Safari macOS 16, Edge Windows 146, Android Webview 146, Firefox 136, Samsung Internet 25, Chrome iOS 138, ChromeOS 126.
   - The work **agrees**
8. Screen widths: 390 to 429 px is 36.0% of sessions and its reference screen changes from 390 x 844 to 393 x 852 (7,844 sessions). Others unchanged: 360 x 800, 430 x 932, 820 x 1180, 1366 x 768, 1920 x 1080; under 360 is 0.2% and gets none.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
