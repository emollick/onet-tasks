# Choose web servers for a hosting renewal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14757

> **O\*NET task:** Evaluate or recommend server hardware or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review an auction house's 17 hosted web servers and recommend what to order for a two-year renewal, with a recommendation to the CFO and a supporting workbook. |
|:---|:---|
| Employer (invented) | Blagden Row Auctioneers, Washington, DC |
| To hand over | Two-page Word recommendation and Excel workbook with order list |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **55 minutes**, so 93.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Hunt, Director of Digital Operations  
> **To:** Brandon Young, Web Administrator  
> **Date:** Thursday, July 9, 2026  
> **Subject:** Dulles Ridge renewal: what servers should we order?
>
> Brandon,
>
> The Dulles Ridge quote is in. It renews all 17 web servers at the sizes they are now, and it comes to \$87,858 a year. The budget is \$72,000. Nobody has checked those sizes in years and I don't want to sign for them again unless we need them.
>
> Go through every server and tell us what to order: plan, number in each pool, data disk and operating system. If we can drop one, say so. Follow our server standard. The term is 24 months from October 1. That's agreed, so don't reopen it.
>
> Debra expects the November Americana sale to be our biggest ever. Tell us whether to carry it on permanent servers or rent extra ones for the week.
>
> I need two things by noon Tuesday, July 14:
>
> 1. A recommendation to Harold Castillo in Word, two pages at most. He's the CFO and signs the order. He doesn't know server terms. He'll want to know what we're ordering, what it costs against the quote and the budget, how we handle November, what could go wrong, and the dates he has to meet.
>
> 2. An Excel workbook behind it. For each server, show what we have, what it uses at its busiest, what to order and why, and the monthly price against the quote. Put the order list on its own sheet, with nothing internal on it, because I'll send that sheet to Scott Schmidt at Dulles Ridge.
>
> Attached:
>
> - DRH-Q-26-0718_renewal_quote.pdf
> - web_server_inventory.xlsx
> - zabbix_daily_2026-04-01_2026-06-30.csv
> - web_server_standard_v3.docx
> - sale_calendar_2026-27.xlsx
> - tiffany_cox_server_answers.eml
>
> Janet

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DRH-Q-26-0718\_renewal\_quote.pdf](inputs/DRH-Q-26-0718_renewal_quote.pdf) · PDF, 8 KB
- [sale\_calendar\_2026-27.xlsx](inputs/sale_calendar_2026-27.xlsx) · Excel workbook, 8 KB
- [tiffany\_cox\_server\_answers.eml](inputs/tiffany_cox_server_answers.eml) · email, 2 KB
- [web\_server\_inventory.xlsx](inputs/web_server_inventory.xlsx) · Excel workbook, 7 KB
- [web\_server\_standard\_v3.docx](inputs/web_server_standard_v3.docx) · Word document, 37 KB
- [zabbix\_daily\_2026-04-01\_2026-06-30.csv](inputs/zabbix_daily_2026-04-01_2026-06-30.csv) · CSV table, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dulles\_Ridge\_recommendation.docx](output/Dulles_Ridge_recommendation.docx) · Word document, 39 KB
- [Dulles\_Ridge\_server\_review.xlsx](output/Dulles_Ridge_server_review.xlsx) · Excel workbook, 124 KB

Dulles\_Ridge\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dulles_Ridge_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dulles_Ridge_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janet,
>
> The two-page Word recommendation for Harold and the Excel workbook behind it are ready. I recommend ordering 15 servers instead of 17, at \$5,685.50 a month.
>
> | | Quote | Our order | Budget |
> |---|---|---|---|
> | Servers, per year | \$87,858 | \$68,226 | \$72,000 |
> | Two rented servers, November | – | \$189 | – |
> | First year | \$87,858 | \$68,415 | \$72,000 |
>
> **What we can drop:** `brw-arch-01`, the old results site, because Tiffany confirmed in writing that nothing uses it. We can also drop the fourth bidding server, because three are enough for every sale except November.
>
> **November:** rent one web server and one bidding server for November 9 to 15. Keeping both permanently would cost \$5,826 a year and put us over budget at \$74,052.
>
> **The deadline is July 31, not the quote's August 7 expiry date.** If Dulles Ridge doesn't have our list by then, all 17 servers renew at their present sizes for 24 months. The July 24 approval and July 27 sending dates in the recommendation are my suggestions, to leave a few days' margin.
>
> **Before you send the order list**
> - Copy only the "Order list" sheet into a new workbook (right-click the tab, then Move or Copy). The other sheets show our budget and usage. This sheet has no links to them.
> - It books the November servers now, so there is no separate deadline to remember. Otherwise they must be ordered by October 26.
> - It asks Scott to confirm the network speed. By my estimate the image server could reach about 730 Mbps in November, and the quote gives no limit.
>
> **Where it is tight**
> - **November bidders:** the order has room for about 3,800 against a forecast of 3,600. The database sets that limit, and it is already on their largest plan. Please ask Debra to recheck the forecast around October 19.
> - **May 13, 2027 sale:** it is forecast at 2,600 bidders, and three bidding servers can carry about 2,740. If the two unsigned estates push it higher, we rent one more for that week.
>
> **What I assumed**
> - The \$72,000 covers the same things as the quote: before tax, and without backup, firewall and bandwidth.
> - I set aside the June 9 staging reading, because Tiffany says it was a one-off load test.
>
> **Still to settle:** where to keep the final copy of `brw-arch-01` for 12 months. It is 287 GB, none of the new disks has room for it, and any storage cost is not in these figures.
>
> Brandon
>
> Files are in output/:
> - Dulles_Ridge_recommendation.docx
> - Dulles_Ridge_server_review.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 0 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The order, prices, dates and November plan match the quote, readings and company standard. The memo slightly oversells pausing reports and omits a small storage cut, but neither changes what gets ordered, paid or signed.
- **Nothing** (the middle answer). The order, prices, budget comparison, November rental and deadlines are right, and the supplier's sheet is ready to send. The loose wording about pausing reports and bidding storage would not change what is ordered or approved.
- **Nothing**. The order, prices, deadlines and November rental are right and follow the company's standard. Pausing reports helps less than the memo implies, and one storage cut goes unmentioned there, but neither changes what gets signed or ordered.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Rewrite both risk points and the workbook note: pausing reports doesn't relieve the main database, and a lone survivor still runs near 86%; name a measure that helps or state the risk.
- **30 minutes** (counts). Rewrite the memo's two November database risks and the matching workbook note: pausing reports won't relieve the main server, a survivor still runs near 86%, and name a workable safeguard.
- **40 minutes**. Rewrite both memo risks and the matching workbook note: name a safeguard that relieves the main database, such as capping bidder registrations, and state the 86% failure load.

**Confirmed mistakes**

Mistakes that matter:

1. The memo offers pausing reports as the November safeguard for the database. Reports run on the second server, not the main one that hits its limit first. If one fails, the survivor would still run at about 86%, over the 70% limit. *(reasoning or advice)*

Slips that would do no harm:

1. The memo's order table describes the live bidding change as "One fewer, same size". Storage on each bidding server is also halved, from 100 GB to 50 GB, as the order list shows. The price is correct. *(wording)*

The verdict: The order, costs, November rental plan and dates are correct, and the workbook backs them up. The one real weakness is the memo's database safeguard for the November sale: pausing reports would help far less than the CFO is led to believe.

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
| What it does best | Every server is correctly sized against the company standard, with the cheapest passing plan shown and a clean order list ready to send. | Every server is sized correctly against the company standard, giving a ready-to-send order that lands \$3,585 under budget with November covered. | Every server is sized correctly to the company standard, giving a clean, sendable 15-server order that comes in under budget. |
| What holds it back | Pausing reports is offered as the November database safeguard, but reports run on the second server, so it barely helps the main one. | Pausing reports is offered as the November database safeguard, but reports run on the second server, so it barely helps the one that fills first. | It offers pausing reports as the November database safeguard, but reports run on the second server, so this barely relieves the main one. |
| Why this grade | The order, prices, November rental and deadlines are right and under budget, and the finance chief can sign from two clear pages. One November safeguard is weaker than stated, but it changes nothing in the order. | The order, prices, dates and November rental are right and traceable, and the finance chief gets a plain two-page memo. One database safeguard is oversold, but it does not change what should be ordered. | The order, prices, dates and November rental all check out against the source files, and the finance chief can sign from a clear two-page memo. The weak database safeguard does not change what should be ordered. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The order, prices, November rental and deadlines are right and follow the company's standard. The memo overstates how much pausing reports would help in November, but it admits the risk, and the order and approval would not change.
- **Nothing** (the middle answer). The order, prices, deadlines and November plan check out against the quote and company standard. The memo overstates how much pausing reports helps, but the database is already the largest sold, so the decision stays the same.
- **Nothing**. The order, prices and dates are right and follow the company's standard. The memo oversells pausing reports as a November safeguard, but the database is already on the largest plan, so the order and approval stay the same.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Work out the surviving database server's load without reports (about 86%), then correct the memo and workbook note: pausing reports helps slightly, but the limit is still exceeded, with a realistic fallback. (35 minutes)
  - Replace the pause-reports answer in the memo with steps that ease the main database, such as capping registrations or pausing its non-sale jobs, agreed with the lead developer. (20 minutes)
- **55 minutes** (counts)
  - Split the second server's load into bidder-driven work and reports, then state about 86% after pausing reports, over the limit, with a realistic fallback, in memo and workbook. (35 minutes)
  - Replace pausing reports with something that eases the main database, such as moving catalogue lookups off it or capping registrations near 3,800, agreed before the October 19 check. (20 minutes)
- **55 minutes**
  - Separate bidder-driven load from reports, then correct the memo and sizing sheet: the surviving server runs near 86% even without reports, over the 70% limit, with a realistic fallback. (35 minutes)
  - Replace pausing reports in the memo with steps that relieve the main database server or hold bidder numbers near 3,800, and say who decides after the October 19 check. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If one database server fails during the November sale, the memo blames the 94% load on reports and says to pause them. Most of the second server's sale-night load follows bidders, so the survivor would still run near 86%, above the 70% limit. *(reasoning or advice)*
2. If November draws more than about 3,800 bidders, the memo's answer is to pause reports. Reports run on the second database server, while the main one sets that limit, so pausing them makes no room for extra bidders. *(reasoning or advice)*

The verdict: The order, prices, November rental and deadlines are all correct, clearly explained and ready to act on. The weak spot is the database risk on sale night: pausing reports is offered as the safeguard, but it would do much less than the CFO is told.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every server is correctly sized against the company standard, with traceable formulas, giving a correctly priced order under budget and a clean supplier sheet. | Every server is sized correctly against the company standard, giving a ready-to-send order at \$68,226 a year, under budget, with November rentals priced. | Every server is sized correctly to the company standard, giving a ready-to-send order that comes in under budget with sound November rentals. |
| What holds it back | Its fallback for a database failure or extra November bidders is pausing reports, which would free far less capacity than the memo implies. | The memo says pausing reports will relieve the database in November, but that barely helps if a server fails or more bidders come. | The memo tells the CFO that pausing reports will relieve the database in November, when most of that load comes from bidders. |
| Why this grade | The order, prices, November rental and deadlines are all right and ready to sign. The faulty advice about pausing reports affects only a backup plan, not what is bought, and most professionals would slip on sizing somewhere. | The order, prices, deadlines and November plan are right and usable as they stand. The database fallback advice is weak, but it changes nothing ordered, since the largest available plan is already chosen. Most professionals would slip somewhere costlier. | The order, prices, disks, systems and deadlines check out against the files, and both documents are ready to use. The database fallback advice is wrong, but it does not change what should be ordered. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt peak CPU, memory and disk growth for all 17 servers from the Zabbix file: every plan, quantity and disk size in the order matches the standard.
- Repriced all 15 servers and both rentals from quote sections 2 to 4: \$5,685.50 a month, \$68,226 a year and \$188.80 rental are correct, as are the comparisons with the quote and budget.
- Recalculated the workbook: no cell changed from its saved value and all the checks are sound.
- Compared the Readings sheet with the CSV: all 1,547 rows match. The June 9 and April 21 exceptions are handled correctly.
- Checked operating systems against support end dates and Tiffany Cox's email: all are valid to September 30, 2028.
- Checked pool limits at 2,600 and 3,600 bidders, the maximum-bidder figures, and the rent-or-keep costs: correct.
- Checked weekdays, the July 31 deadline, the August 7 expiry and the 10-business-day cutoff of October 26: correct.
- Checked the Order list sheet: no budget, usage or links to other sheets. The memo is two pages and readable.
- Tested the claim that pausing reports deals with the 94% database failover load against the replica's readings on sale and non-sale days: the readings do not support it.

Inspector 2:

- Re-derived peak CPU, memory and disk for all 17 servers from the Zabbix CSV: all match the Server review sheet. The Readings sheet matches the export row for row, with only June 9 staging and April 21 web-03 flagged.
- Recalculated pool CPU with one server out at 2,600 and 3,600 bidders: web 68.3% / 94.5%, bidding 75.8% / 105%, search 74.4% at 3,600, database 66% at 3,600. All match. With one rented server, web is 63% and bidding 70%, which pass.
- Projected disk use to September 30, 2027 by end-point growth and by straight-line fit: both give the ordered sizes, including 2,450 GB for images and 700 GB for the database.
- Checked plan choices against production minimums, the fixed bidding size, the 70% / 80% limits and the cheapest passing plan: the order is right for every group.
- Rebuilt every price from the quote's plan, disk, Windows and short-term rates: \$5,685.50 a month, \$68,226 a year, \$188.80 rental, \$68,414.80 first year, \$74,052 if the extra servers were permanent. All correct.
- Checked operating systems against support dates and Tiffany Cox's email: all are supported past September 30, 2028 and confirmed as tested or vendor-supported.
- Checked dates and weekdays: July 31 list deadline, August 7 expiry, August 17 availability, and October 26 as 10 business days before November 9. All correct.
- Checked bidder capacities: database 3,818, search 3,870, bidding 2,742 on permanent servers. These match the Word document and message.
- Recalculated the workbook in LibreOffice: no values changed, no errors, and all five checks show OK.
- Read the Order list sheet for internal information: no budget, usage or links to other sheets.
- Viewed the Word page images: two pages, readable, all requested topics covered, and totals agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order 15 servers: web 3 x G4-16, bidding 3 x C8-16, database 2 x M16-128, search 2 x G8-32, image C8-16, cache C4-8, portal G4-16 with Windows license, staging G4-16, util C2-4. Drop brw-arch-01 (Tiffany Cox confirms nothing depends on it) and one bidding server. These are the cheapest plans that meet the server standard.
   - The work **agrees**
2. Recommended cost is \$5,685.50 a month, \$68,226 a year, before short-term servers. The quote is \$7,321.50 a month, \$87,858 a year. The saving is \$1,636.00 a month, \$19,632 a year (22%). That is \$3,774 under the \$72,000 budget, or about \$3,585 under after short-term servers. The Windows license of \$44 a month is in both totals.
   - The work **agrees**
3. November: rent one C8-16 and one G4-16 for seven days, 40% x (\$288 + \$184) = \$188.80. Keeping both permanently would cost \$5,826 a year with disks (\$5,664 without). The forecast is 3,600 bidders against 2,400 on May 14, a factor of 1.5. Bidding needs 16.8 vCPU: with one server out, 3 servers reach 105% and 4 reach 70%. Web needs 7.56 vCPU: with one out, 3 reach 94.5% and 4 reach 63%. The next largest sale, 2,600 bidders, fits on 3 and 3 (75.8% and 68.3%).
   - The work **agrees**
4. The database stays at 16 vCPU / 128 GB: 44% busiest hour x 1.5 = 66%, and memory of 84.6 GB is 66%. M12-96 would reach 88% CPU and fail the 70% limit. Search stays at G8-32: 3.97 vCPU x 1.5 = 5.95, which is 74% of one server with the other out. The image server keeps 8 vCPU (4 would reach 84%) but drops to 16 GB.
   - The work **agrees**
5. Data disks, no more than 80% full on September 30, 2027 (June 30 use plus 15 months of growth): web 100 GB each, bidding 50 each, database 700 NVMe each, search 250 NVMe each, image 2,450, cache 50, portal 200, staging 300, util 100.
   - The work **agrees**
6. Operating systems: Ubuntu 24.04 for web, bidding, database, image, cache, staging and util; Rocky Linux 9 for search; Windows Server 2022 for the portal. Ubuntu 22.04 (April 2027) and Debian 12 (June 2028) lose support before the term ends on September 30, 2028.
   - The work **agrees**
7. The staging reading of 58.3% on June 9 is set aside as a one-off load test. The next highest is 18.4% (1.47 vCPU), which is 37% of a G4-16. Memory of 11.1 GB is 69%.
   - The work **agrees**
8. Dates: server list to Dulles Ridge by July 31, or all 17 renew for 24 months at present sizes. The quote is valid to August 7. New servers are ready from August 17. Old servers go off September 30 and are erased 7 days later, so the arch-01 disk must be copied first. For a rental week starting Monday, November 9, order by October 26. Sizes cannot be reduced during the term.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
