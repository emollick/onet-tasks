# Write the April website technical record

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14728

> **O\*NET task:** Document technical factors such as server load, bandwidth, database performance, and browser and device types.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of server, traffic, database and browser exports into an auction house's technical record, covering one sale-day slowdown and what to buy before the next sale. |
|:---|:---|
| Employer (invented) | Halloran & Stern Philatelic Auctions, New York, NY |
| To hand over | Word document (monthly site technical record, STR-2026-04) |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **4 minutes**, so 99.5% of a person's time is saved (three judges: 4 minutes, 4 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WEB-0468**  
> **Opened:** Mon 4 May 2026, 10:52  
> **Requested by:** Karen Berry, Operations  
> **Assigned to:** Web Development  
> **Needed by:** Thu 7 May, noon  
> **Subject:** April site technical record
>
> I need the April technical record for the website. Brandon did these every month until he left, and his March one is attached. Same sections and same way of counting please, so April sits next to March in the binder. Word document.
>
> Larry reads the first page and stops there. Jin Weaver works from the rest of it when he does anything to the servers or the database.
>
> Two things on top of the usual this month:
>
> 1. The bid page crawled on the afternoon of April 14, first day of Sale 212. Lucas had the phones lit up. Give it its own short section: when it started and stopped, what the servers and the database were doing, what caused it, and whether what we changed since has actually fixed it.
>
> 2. Sale 214 is May 19 and 20 and it's the biggest of the year. In the watch items, say what April's numbers mean for it. Larry decides Friday whether we pay for anything before then, so if something needs buying (or doesn't), say so with the cost. Prices are in Brandon's environment section.
>
> All the April exports are in the folder, and the calendar has the sales, releases and everything else people logged. Server times are UTC.
>
> Number it STR-2026-04. I'm in the catalogue meeting until 1 and then at the printer, so just attach it here when it's done.
>
> KB
>
> **Attachments**
> - STR-2026-03_site-technical-record.docx
> - server_metrics_2026-04.csv
> - lb-01_requests_2026-04.csv
> - cdn_daily_2026-04.csv
> - db-01_mysql-slow_2026-04.log
> - mysql_status_daily_2026-04.csv
> - analytics_devices_2026-04.csv
> - site_calendar_2026-04.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [STR-2026-03\_site-technical-record.docx](inputs/STR-2026-03_site-technical-record.docx) · Word document, 127 KB
- [analytics\_devices\_2026-04.csv](inputs/analytics_devices_2026-04.csv) · CSV table, 39 KB
- [cdn\_daily\_2026-04.csv](inputs/cdn_daily_2026-04.csv) · CSV table, 3 KB
- [db-01\_mysql-slow\_2026-04.log](inputs/db-01_mysql-slow_2026-04.log) · log, 814 KB
- [lb-01\_requests\_2026-04.csv](inputs/lb-01_requests_2026-04.csv) · CSV table, 123 KB
- [mysql\_status\_daily\_2026-04.csv](inputs/mysql_status_daily_2026-04.csv) · CSV table, 2 KB
- [server\_metrics\_2026-04.csv](inputs/server_metrics_2026-04.csv) · CSV table, 511 KB
- [site\_calendar\_2026-04.xlsx](inputs/site_calendar_2026-04.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STR-2026-04\_site-technical-record.docx](output/STR-2026-04_site-technical-record.docx) · Word document, 165 KB

STR-2026-04\_site-technical-record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="STR-2026-04_site-technical-record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="STR-2026-04_site-technical-record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen, the April record (STR-2026-04) is done as a Word document. It keeps March's sections, numbering and way of counting. April 14 is a new section 8, so sections 1 to 7 line up with March in the binder. Larry's decision is on page 1.
>
> **Sale 214, for Larry on Friday (about \$77 extra in May)**
>
> | Item | Cost | Why |
> |---|---|---|
> | **Buy:** larger web servers, May 16–22 | \$22 | At the 540 bidders Lucas expects, the present ones would go over our act limit. |
> | **Buy:** 50 GB more disk on each web server, by May 12 | \$10 a month | The new zoom viewer's files are filling them. They pass our 90% act limit around May 13. |
> | **Expect:** extra CDN (content delivery) charge | \$45 | April used 95% of the allowance, and May will probably go over. |
> | **Don't buy:** anything more for the database | \$0 | It was doubled on April 14. Its connection limit does need raising before the sale, which is free. |
>
> **April 14**
> - **When:** the bid page slowed from about 1:45 to 3:30 pm.
> - **Cause:** every open bid page made the database read the entire bids table every 5 seconds, because an index was missing. The database ran flat out and began refusing connections.
> - **Is it fixed?** The cause is, since the index went in on April 22. But Sale 213 had only 186 bidders on the page at once, so it isn't proven at 540. I've put a rehearsal on May 16 or 17 in the work list to test it.
>
> **Please check before filing**
> - **"Prepared by" line:** it says [name]. Please fill that in.
> - **Jin's dates:** section 7 gives Jin tasks and dates from May 12 to 22. These are my proposals and nobody has agreed them with him.
> - **Brandon's watch items:** I moved these to Web Development, since he has left.
> - **The \$22:** this assumes Northmoor's daily rate is the monthly price divided by 31. Left in all month, the larger servers would cost \$96.
> - **The Sale 214 figures:** these are estimates scaled up from April's sales, using Lucas's 540.
>
> The record is in `output/STR-2026-04_site-technical-record.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 2 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The slowdown account, buying advice and costs are sound and ready for Friday's decision. Only an unfilled name on page 1 and one wrong traffic total, which affects no decision, need correcting before filing.
  - Replace the “[name]” left in the line under the title on page 1 with the preparer's name, or just the department. (1 minute)
  - Correct April's count of requests at the delivery network in Table 6 to 11,657,481, after adding up the daily export to confirm it. (4 minutes)
- **5 minutes** (counts). The incident account, the buying advice and the costs are sound and can be used for Friday's decision. One wrong traffic total and an unfilled name on page 1 need a quick correction before filing.
  - Correct April's total requests at the content delivery network in the traffic table, from 11,239,155 to 11,657,481, after re-adding the daily export. (4 minutes)
  - Replace the "[name]" placeholder under the title on page 1 with the preparer's name, or leave just the department. (1 minute)
- **5 minutes**. The slowdown account, the costed advice for the May sale and the monthly sections are all there and usable. Only one wrong total and an unfilled name need fixing before it is filed; neither affects Friday's decision.
  - Correct April's count of requests at the content delivery network in the traffic table, from 11,239,155 to 11,657,481, after re-adding the daily export. (4 minutes)
  - Replace the "[name]" placeholder under the title on page 1 with the preparer's name, or just the department. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The traffic table gives 11,239,155 requests at the content delivery network for April. The daily export adds up to 11,657,481, so the figure is 418,326 too low and does not fit the 58.0% cache rate printed above it. *(fact or figure)*

Slips that would do no harm:

1. The line under the title on page 1 still reads "Prepared by [name]". The preparer's name, or just the department, should be filled in before the record is filed. *(wording)*

The verdict: A thorough, dependable record: the slowdown is explained correctly and the buying advice for the May sale is costed and sound. One traffic total, requests at the content delivery network, is about 4% too low, and the preparer's name was left blank on page 1.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns April's numbers into a priced buy or don't-buy answer for Sale 214 on page one, with a dated work plan behind it. | It turns April's figures into a costed buy or don't-buy decision on page one, backed by a sound diagnosis of the slowdown. | Gives Larry a costed buy or don't-buy decision on page one, backed by a sound diagnosis of the 14 April slowdown. |
| What holds it back | April's request total at the content delivery network is about 418,000 too low, and the preparer's name is still a blank placeholder. | The April count of content delivery network requests is about 418,000 too low, and the preparer's name is still a blank placeholder. | The April count of content delivery network requests is 418,326 too low, and the preparer's name is still a placeholder. |
| Why this grade | It explains the slowdown, says honestly that the fix is unproven at Sale 214's size, and gives the owner clear costs. The one wrong total affects no decision, and both slips take a minute to correct. | It matches March's format, explains the April 14 slowdown correctly, admits the fix is unproven at Sale 214's size, and prices what to buy. The one wrong traffic count affects no decision and is quickly corrected. | It matches March's layout and counting, explains the slowdown, admits the fix is unproven at Sale 214's size, and prices what to buy. The one wrong traffic total affects no decision and is quickly corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The slowdown account, the buying advice and the costs are sound and ready for Friday's decision. Only a blank author name and one wrong traffic total need fixing before filing; the other slips change nothing.
  - Correct April's count of requests at the content delivery network in the traffic table to 11,657,481, since this record is filed and compared month to month. (3 minutes)
  - Replace the "[name]" placeholder at the top of page 1 with the name of whoever prepared the record. (1 minute)
- **4 minutes** (counts). The slowdown account, the buying advice and the costs are sound and ready for Friday's decision. Before filing, only a blank name and one wrong traffic total need fixing; the other slips change nothing anyone would do.
  - Correct April's total of requests at the content delivery network in the traffic table from 11,239,155 to 11,657,481, since next month's record will be compared with it. (3 minutes)
  - Replace the "[name]" placeholder at the top of page 1 with the name of whoever prepared the record. (1 minute)
- **5 minutes**. The purchase advice, costs and explanation of the April 14 slowdown are sound and clear. One monthly total is wrong in a permanent record, and the preparer's name is blank. Both are quick to fix.
  - Correct April's total of requests at the content delivery network in the traffic table to 11,657,481, since this filed figure will be compared month to month. (4 minutes)
  - Replace the "[name]" placeholder on the first page with the name of the person who prepared the record. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The traffic table gives 11,239,155 requests at the content delivery network for April. The daily export adds up to 11,657,481, so the figure is 3.6% too low and does not fit the 58.0% hit rate in the same table. *(fact or figure)*

Slips that would do no harm:

1. The record says the database's load at Sale 213 was "roughly a third lower" than on day 2 of Sale 212 at similar traffic. The exports show about 40% lower, so the benefit is understated. The advice does not change. *(fact or figure)*
2. The record blames 248 slow searches on the 24 April crawler, leaving 345 searches and 653 seconds. The log supports 247, leaving 346 and about 655 seconds. One ordinary visitor's search was counted as the crawler's. *(fact or figure)*

The verdict: A dependable record: it explains the 14 April slowdown correctly, says honestly that the fix is unproven at Sale 214's size, and gives clear, costed advice. One monthly traffic count is 3.6% too low and needs correcting before filing; two other slips are trivial.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns April's figures into a clear, costed decision for Sale 214 and says honestly that the database fix is unproven at that size. | Turns April's numbers into a costed page-one decision for Sale 214, and says plainly that the bid page fix is unproven at 540 bidders. | It turns April's figures into a costed, dated plan for the big May sale and says honestly that the fix is unproven at that size. |
| What holds it back | The April count of content delivery network requests is 3.6% too low and would sit wrongly beside March in the binder. | The April total of requests at the content delivery network is 3.6% too low and contradicts the hit rate in the same table. | The April count of requests at the delivery network is 3.6% too low, a wrong figure in a permanent monthly record. |
| Why this grade | It matches March's format, explains the April 14 slowdown convincingly, and gives Larry a costed page-one decision. One traffic total is wrong, but no conclusion or purchase depends on it. Most professionals would deliver less careful planning. | It matches March's format, explains the April 14 slowdown correctly, and gives Larry clear, cheap, well-reasoned purchases. One wrong traffic total needs correcting in the binder, but no decision depends on it. | It matches March's layout, explains the slowdown correctly, and gives Larry clear purchases with prices on page one. One traffic total is wrong, but no decision rests on it. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed host CPU, load, load per vCPU, memory and disk for all three servers from server\_metrics, cut to the Eastern month, with db-01 at 4 vCPU from 21:30 on 14 April: Tables 1 and 4 match.
- Recomputed requests, 5xx, p95 and slow queries for each sale window from the load balancer, MySQL status and slow log exports: every April figure in Table 5 matches.
- Rebuilt the 14 April quarter-hour timeline: Table 14, the 13:45 to 15:30 window, 3,435 errors, 1,873 refused connections and disk wait of 3% or less all match.
- Summed the CDN export: 1,897 GB, 258 GB fetched, hit rates 86.4% and 58.0%, file types, busiest days and the fall from 90.4% to 85.6% all match.
- Parsed and grouped the slow log (2,070 entries): Table 8 counts, totals, means, longest and rows read match. There are no bid history entries after the index went in. The only difference is one entry in the crawler count.
- Recomputed devices, browsers, systems, screen sizes and the support floor: 72,036 visits, 4,211 below the floor and 738 logins below the floor all match.
- Checked the Sale 214 estimates: web servers about 1.1, db-01 about 0.55, connections about 150 to 170, disk at 90% on about 13 May, and CDN about 2,100 GB all follow from the April data.
- Checked costs against March's price table: \$21.68 for seven days of two larger web servers, \$10 for disk and \$45 for a CDN block, about \$77 in all. The fixed cost of \$426 is right.
- Compared the changes table, dates and weekdays with the calendar workbook: they match.
- Checked sections and counting rules against the March record: all are kept, the incident section is added, and the buying decision is on page 1.
- Looked at all nine page images: nothing is cut off, overlapping or unreadable, and both charts match the data.

Inspector 2:

- Summed all 30 days of the CDN export: bytes, cache hit rates and file-type split match Tables 6 and 7. Total requests do not match (11,657,481 in the export, 11,239,155 in the record).
- Recomputed Table 4 and all sale-day figures from the host and load balancer exports, with UTC converted to Eastern and db-01 split at 2 and 4 vCPU: all match.
- Rebuilt Table 14 for 14 April by quarter hour: load, CPU, p95 and 5xx all match, as does the 13:45 to 15:30 window.
- Parsed the slow query log: 2,070 entries, the Table 8 counts, totals and means, the crawler's 248 entries and the 14 April count all match.
- Recomputed the MySQL daily status: queries, buffer pool hit rates, peak connections and 1,873 refusals all match.
- Recomputed device, browser, system and support-floor figures from analytics: all match (4,211 visits, 738 logins).
- Checked the Sale 214 scaling, disk fill date, CDN forecast and costs (\$21.68 + \$10 + \$45 = about \$77): they hold.
- Checked the calendar events, sale hours, lots and prices against the workbook and the March record: they match.
- Viewed all nine page images: readable, with no overlaps that hide content.
- Compared db-01 load at about 27,000 requests per 15 minutes on 15 and 29 April: the drop is about 43%, not a third.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Server load: db-01 peaked at load 9.46 on 2 vCPU = 4.73 per vCPU at 14:30 ET on 14 April (Act). Busiest web server web-01 peaked at 0.73 per vCPU (1.45 on 2 vCPU, 15:00 ET 14 April; web-02 0.72), just over the 0.70 watch limit. db-01 must be divided by 4 vCPU after the 21:30 resize on 14 April; its highest after that is 0.55. Highest memory 79.9% (web-02).
   - The work **agrees**
2. Traffic: CDN 1,897 GB = 94.9% of the 2,000 GB allowance (Watch), up from 1,104 GB; zoom tiles are 570 GB of it. Origin 258 GB, cache hit 86.4% by bytes and 58.0% by requests. Load balancer 4,944,905 requests, 4,595 5xx (0.09%), median p95 268 ms, worst 9,760 ms.
   - The work **agrees**
3. Database: 59.3 million queries, 2,070 slow statements (log matches daily status counters), peak connections 151 of 151 with 1,873 refused on 14 April, buffer pool hit 99.5% for the month. Top five by total time, backup left out: bid history 1,091 / about 4,671 s; lot search 593 / 1,128 s (247 of them, 473 s, from the scraper on 24 April); consignor report 30 / 444 s; prices realised 103 / 274 s; lot detail by id 74 / 182 s (only during the incident, a symptom).
   - The work **differs, and the work is wrong**: Only the crawler count differs: the work says 248, the log supports 247. All other database figures match.
4. Browsers: 72,036 visits. Desktop 45,814 (63.6%), Phone 18,222 (25.3%, phablets included), Tablet 8,000 (11.1%); sale days 74.3% desktop. Safari 29,743 (41.3%), Chrome 26,513 (36.8%), Edge 9,700 (13.5%), Firefox 4,125 (5.7%), Samsung 1,028 (1.4%), Other 927 (1.3%). Below the support floor 4,211 visits (5.8%) and 738 of 10,552 bidder logins (7.0%).
   - The work **agrees**
5. Incident, 14 April: about 13:45 to 15:30 ET (UTC 17:45 to 19:30). db-01 CPU about 95 to 99%, load 1.4 to 4.7 per vCPU, all 151 connections used, p95 2.1 to 9.8 s, 3,435 5xx; web servers were about 0.5 to 0.73 per vCPU and not the limit. Cause: the bid history query reading about 413,000 rows per call with no usable index, run on every bid page refresh; 981 slow entries in the window. It ended when the refresh went from 5 s to 15 s at 15:20.
   - The work **agrees**
6. Is it fixed: the resize halved relative load (0.55 per vCPU on 15 April with 342 bidders, still 38 slow bid history entries), and the index of 22 April removed the cause: no bid history entries after 15 April and db-01 at 0.19 per vCPU, 58 connections, at Sale 213. But Sale 213 had only 186 bidders at once, so it is not proven at 540. Scaled up, db-01 comes to roughly 0.55 per vCPU; no further database spend is needed.
   - The work **agrees**
7. Web disks: web-01 82.9% and web-02 82.3% at month end (March 58.0% and 57.3%), over the 80% watch limit. Zoom tiles add about 0.55 points (0.9 GB) a day, so 90% is reached about 13 to 14 May and about 91% when scanning ends on 15 May. Add disk before then: for example 100 GB on each server is \$20 a month in total.
   - The work **agrees**
8. Sale 214 web load: 540 bidders against 342 to 398 at Sale 212 puts each web server at about 1.0 per vCPU (0.72 x 540/398 = 0.98; 0.69 x 540/342 = 1.09), at the Act limit. Either go to 4 vCPU for the sale days (\$48 a month extra per server, billed by the day, so under \$25 for a week for both) or lengthen the refresh at no cost. CDN in May heads for about 2,080 to 2,190 GB at the post-zoom rate, so one \$45 overage block.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
