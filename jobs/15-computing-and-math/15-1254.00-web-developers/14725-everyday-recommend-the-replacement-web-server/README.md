# Recommend the replacement web server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14725

> **O\*NET task:** Evaluate or recommend server hardware or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare five hosting offers against a year of server metrics, a growth forecast and company requirements, then recommend one server and the software to run on it. |
|:---|:---|
| Employer (invented) | Hueco Irrigation Supply, El Paso, TX |
| To hand over | Word recommendation with build spec, and Excel sizing and cost workbook |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **55 minutes**, so 93.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Howell <lhowell@huecoirrigation.com>  
> **To:** Sven Guerrero <sguerrero@huecoirrigation.com>  
> **Date:** Tuesday, February 10, 2026, 11:52 AM  
> **Subject:** Replacement for HSW01, need your pick by Thursday
>
> Sven,
>
> Between meetings so this is quick. The agreement on HSW01 is up March 31 and I am not going through another April of contractors calling because the portal hung at 7 am.
>
> I have a quote from Franklin Peak with three options and one from Caprock with two sizes. Tell me which one we buy and what goes on it: OS, web server, PHP, database. 36-month term. It has to meet our hosting requirements and still hold up in the last spring of the term, using Roger's order forecast.
>
> Barbara has \$650 a month for this, everything in, plus up to \$1,000 one time. She will ask why not just add memory to what we have, so answer that. Alan wants us to go to nginx while we're at it. Yes or no, and why.
>
> What I need from you:
>
> 1. Recommendation in Word, two or three pages, written so I can forward it to Barbara as is. Include the dates we have to hit.
> 2. At the back of it, a one-page build spec I can paste into the order: hardware, services, software versions, and starting settings for the web server, PHP and database.
> 3. Excel workbook with the sizing and the 36-month cost for all five, so Alan can check your math.
>
> Alan pulled the inventory Friday and exported the metrics through the end of January. It's all attached, along with the connector vendor's support page and the version dates he looked up last week.
>
> End of day Thursday please. I see Barbara Friday morning.
>
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BranchLink\_System\_Requirements\_Jan2026.pdf](inputs/BranchLink_System_Requirements_Jan2026.pdf) · PDF, 4 KB
- [Caprock\_Cloud\_Proposal\_26-1140.pdf](inputs/Caprock_Cloud_Proposal_26-1140.pdf) · PDF, 4 KB
- [FranklinPeak\_Quote\_FP-26-0217.pdf](inputs/FranklinPeak_Quote_FP-26-0217.pdf) · PDF, 6 KB
- [Web\_Hosting\_Requirements\_v1.3.docx](inputs/Web_Hosting_Requirements_v1.3.docx) · Word document, 37 KB
- [hsw01\_inventory\_2026-02-06.txt](inputs/hsw01_inventory_2026-02-06.txt) · text, 7 KB
- [hsw01\_metrics\_hourly\_2025-01\_to\_2026-01.csv](inputs/hsw01_metrics_hourly_2025-01_to_2026-01.csv) · CSV table, 624 KB
- [portal\_order\_forecast\_2026-2028.xlsx](inputs/portal_order_forecast_2026-2028.xlsx) · Excel workbook, 12 KB
- [version\_support\_dates.csv](inputs/version_support_dates.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HSW01\_Replacement\_Recommendation.docx](output/HSW01_Replacement_Recommendation.docx) · Word document, 96 KB
- [HSW01\_Replacement\_Sizing\_and\_Cost.xlsx](output/HSW01_Replacement_Sizing_and_Cost.xlsx) · Excel workbook, 914 KB

HSW01\_Replacement\_Recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HSW01_Replacement_Recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HSW01_Replacement_Recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> I've attached the recommendation, with the build spec as its last page, and the workbook with the sizing and 36-month cost for all five offers.
>
> **Buy Option B, the FP-R8 from Franklin Peak.** It is \$570 a month with patching, backup, firewall and VPN, plus \$250 one time. Over 36 months that is \$20,770. It is the only one of the five that carries spring 2028, stays in Barbara's budget and can be live before the March 16 freeze.
>
> - **Software:** Ubuntu 24.04, Apache 2.4, PHP 8.3 and MySQL 8.4, with BranchLink 5.3. PHP has to be upgraded once during the term, by December 31, 2027.
> - **Why not just add memory:** the sites need about 36 GB this April, so 32 GB is still short. The processor would also be about 85% busy at the peak, against our 65% limit.
> - **nginx:** no, not in this move. Images and files are only about 4% of the processing, so it would not fix the hang. It would also mean rewriting nine Apache rule files during a two-week build.
>
> **What you need to do**
> 1. Sign the order Friday, February 13. That puts handover at February 23 and the move on the weekend of March 7–8, with March 14–15 as the fallback.
> 2. Send Franklin Peak a separate notice that we are not renewing HSW01, by February 27. Ordering Option B does not cancel it, and without notice it renews for 12 months.
>
> **What Barbara may ask about**
> - February and March carry two bills. Together they run about \$470 over \$650 a month, setup included, which fits in her \$1,000.
> - The quotes exclude sales tax. At the full 8.25% local rate, which is my figure, Option B would be \$617 a month.
> - BranchLink maintenance ends October 31. We have no renewal price, and it is not in the \$570.
> - If orders keep growing at last year's 20% instead of slowing as Roger forecasts, Option B would reach 66% in spring 2028, just over our limit.
>
> **What I assumed**
> - Franklin Peak does not count Presidents Day as a business day.
> - The new server is named HSW02.
> - Some memory allowances are my estimates. They are marked in the workbook's Inputs sheet for Alan.
>
> The spec also asks Franklin Peak for a month-to-month price on HSW01, in case both March weekends are missed.
>
> Files are in output/:
> - HSW01_Replacement_Recommendation.docx
> - HSW01_Replacement_Sizing_and_Cost.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 3 |
| Without it | 45 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The right server is picked, the costs match the quotes, and every question is answered with workable dates and an order page. The slips are small; none changes the purchase, and the memo already prices extra memory.
- **Nothing** (the middle answer). The right server is chosen, costs and deadlines match the quotes, every question is answered and the order page is usable. The known slips are small and would not change the purchase, the budget or the dates.
- **Nothing**. The server choice, costs, dates and order page are sound and answer every question asked. The overstated spare room and other slips change no decision, and the memo already shows memory near its limit and prices the upgrade.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Work out memory headroom in the workbook, then rewrite the memo's 18% paragraph: memory runs out first, at about 11%, reaching 82% if growth holds, with the \$48 upgrade as remedy. (25 minutes)
  - Check Ubuntu's support policy, then correct the memo's PHP table row, upgrade paragraph and confirmation list, and the workbook's deadline, to show Ubuntu's 8.3 package as fallback to April 2029. (20 minutes)
- **45 minutes** (counts)
  - Add memory's 11% headroom and 82% no-slowdown result to the workbook, then rewrite the memo's headroom paragraph to say memory runs out first and when the \$48 upgrade is needed. (25 minutes)
  - Rewrite the memo's PHP table row and upgrade paragraph to include Ubuntu's own 8.3 fixes to April 2029 as fallback, ask Franklin Peak to confirm, and align the workbook's deadline notes. (20 minutes)
- **45 minutes**
  - Rewrite the headroom paragraph: memory runs out first, at about 11% extra traffic, reaching 82% if growth holds; present the \$48 upgrade as the remedy and add the workbook check. (25 minutes)
  - Correct the PHP table row and upgrade paragraph: Ubuntu's own 8.3 package is patched to April 2029, so staying on it is the fallback; ask Franklin Peak to confirm. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says the recommended server has room for 18% more traffic than forecast. That is true only of the processor. Memory passes the company's 80% limit at about 11% more, and reaches about 82% if growth does not slow, which the memo never says. *(reasoning or advice)*
2. The memo says PHP 8.3 must be replaced by December 31, 2027. The workbook says Ubuntu patches its own 8.3 package to April 2029, past the end of the term. The memo leaves out that safer fallback. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says Franklin Peak must confirm it will patch PHP 8.4, which its quote may not cover. The order page's "Please confirm in writing" list does not ask for this. *(missing)*
2. The memo says the old server's disk passes 75% full this August and fills in late 2027. Counting only usable space, those dates are about May 2026 and August 2027. The case against keeping it only gets stronger. *(fact or figure)*
3. The workbook says changing a yellow input cell updates everything. The "can go live before the freeze" answers behind the BUY result are typed in, as are a few other figures, so a later handover date would still show BUY. Current figures are right. *(does not work)*

The verdict: The server choice, costs, dates and build spec are sound and well supported by the files. However, the memo overstates the new server's spare room by ignoring memory, and presents a 2027 PHP upgrade as compulsory when its own workbook describes a safer fallback.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks the one offer that meets load, budget and dates, and catches the separate cancellation notice that would otherwise trigger a 12-month renewal. | Picks the right server and backs it with traceable sizing, full five-way costs, firm dates and a build spec ready to paste into the order. | It picks the right server with checkable sizing and cost, and catches the separate non-renewal notice, the March freeze and the connector's version limits. |
| What holds it back | It says there is 18% spare room, which is true only of the processor; memory passes the company limit at about 11%. | The memo claims 18% spare room, true only of the processor; memory crosses the company limit sooner, and the memo does not say so. | It quotes 18% spare room, which is true only of the processor; memory runs out sooner and the memo does not say so. |
| Why this grade | The choice, costs, deadlines and software versions are right, and the memo can be forwarded as is. The order page is ready to paste. The overstated headroom and missing PHP fallback do not change the decision. | It makes the right purchase, answers both the memory and nginx questions, and catches traps such as the separate cancellation notice and the March freeze. The overstated headroom and omitted PHP fallback do not change the decision. | The choice, costs, dates and software are right, and every question is answered in a memo Lauren can forward. Overstated headroom and an unmentioned PHP fallback are real gaps, but neither changes what to buy. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The server choice, costs, dates and order page are sound and answer every question asked. The overstated spare room and slightly late disk dates do not change the purchase, and the memo already flags the later PHP upgrade.
- **Nothing** (the middle answer). The right server is chosen, within budget, with correct costs, order dates and a usable build spec. The slips concern spare capacity, old-disk dates and a 2027 upgrade the memo already flags. None changes the purchase or the build.
- **Nothing**. The server choice, costs, dates and order page are sound and match the quotes. The slips, such as overstated spare capacity and slightly late disk dates, do not change what is bought, when, or at what price.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Add a memory growth check to the workbook, then correct the memo and cover message: about 11% room, memory runs out first, about 82% if growth does not slow. (30 minutes)
  - Add to the order's confirmation list who would patch PHP 8.4, and put the fallback of staying on Ubuntu's own PHP 8.3 in the memo's upgrade paragraph. (15 minutes)
- **55 minutes** (counts)
  - Add memory headroom and unslowed-growth checks to the workbook, then restate the memo and cover message: about 11% room, 82% memory without slowdown, and when to buy the \$48 upgrade. (35 minutes)
  - Add to the order's written confirmations who would patch PHP 8.4, and state in the memo the fallback of staying on Ubuntu's own PHP 8.3, also to be confirmed. (20 minutes)
- **60 minutes**
  - Add memory room and faster-growth memory checks to the workbook, then correct the memo and cover message: about 11% room, 82% without slowdown, and when the \$48 upgrade is needed. (40 minutes)
  - Add who will patch PHP 8.4 to the order's written confirmations, and state in the memo the fallback of staying on Ubuntu's own PHP 8.3, with Franklin Peak confirming it. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the new server has room for 18% more traffic than forecast, but that counts only the processor. Memory reaches the company's 80% limit first, at about 11% above forecast, and would be about 82% if growth does not slow. *(reasoning or advice)*
2. The planned 2027 move to PHP 8.4 falls outside the host's quoted patching terms, yet the order's list of written confirmations omits it. The memo also leaves out the workbook's safer fallback: staying on Ubuntu's own PHP 8.3. *(missing)*

Slips that would do no harm:

1. The memo's heading and the message say PHP needs one upgrade during the term. PHP 8.4 also loses security fixes on December 31, 2028, eight weeks before the term ends, so there are two deadlines. The memo's text does mention the second. *(wording)*
2. The memo says the old server's disks pass the 75% limit in August 2026 and fill in late 2027. It ignores space the system reserves; the dates are nearer May 2026 and August 2027. The recommendation is unchanged. *(fact or figure)*
3. The memo says the page-building processes and the database alone need about 18 GB. They need about 15.5 GB; the 18 GB in the workbook also includes the ERP connector, cache and operating system. *(fact or figure)*

The verdict: The work picks the right server, with sound costs, dates, software choices and a usable build spec. It overstates room for growth by ignoring memory, which runs short before the processor, and leaves patching of the later PHP version out of the order's confirmations.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It picks the right server and catches the traps: the separate cancellation notice, the March freeze, connector version limits and the overlapping bills. | It picks the right server and backs it with traceable sizing, exact contract dates and a build spec ready to paste into the order. | It picks the right server, backs it with live, checkable math, and catches the separate cancellation notice and the March freeze dates. |
| What holds it back | It overstates spare capacity by quoting only the processor margin, and omits PHP 8.4 patching from the written confirmations in the order. | It overstates spare capacity by ignoring memory, and leaves the 2027 PHP patching question off the order's written confirmations. | It overstates spare room by ignoring memory, and omits from the order the confirmation that the host will patch PHP 8.4 in 2027. |
| Why this grade | The recommendation, dates, costs and build spec are right and ready to forward, with a traceable workbook. The overstated headroom and missing PHP confirmation are real but don't change the purchase. Most professionals would miss more. | The purchase, software choices, costs and deadlines are right, and the memo can go to finance as is. It catches the separate cancellation notice and the March freeze. The errors affect safety margins and a 2027 upgrade, not the decision. | The choice, costs, dates and software are right, and every question is answered in a memo ready to forward. The errors concern spare room and a 2027 upgrade; neither changes what to buy now. |

<details>
<summary>1 report that did not hold when checked</summary>

- The sheet tests 180 PHP processes, described as "the trend with no limit and images still counted", gets 82%, and labels it "Same conclusion". It is not the same conclusion: 82% is over the 80% memory limit, so Option B fails requirement 1.3 in that case. The note should say it fails, and the memo should warn that the 78% pass depends on image requests no longer using PHP processes.
  - Dropped: "Same conclusion" refers to the row above, "Over 80% but under 100%: no swapping", so the sheet admits the breach. The image assumption is disclosed and reasonable.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Busiest weekday hour from the CSV: April 21, 2025 6 am, 119,019 requests, 73.7% CPU. Matches the memo. The August scraper is correctly excluded.
- Hours at the 100-process limit: 95 weekday hours, split 8/34/31/20/2. Matches the Apache log and the memo.
- Forecast rebuilt: April 2028 factor 1.495, annual totals match Roger's file. CPU is 55% on 16 threads and 110% on 8.
- Costs of all five offers checked against both quotes: \$15,339, \$20,770, \$27,450, \$18,942 and \$26,718 are right. So are the overlap (\$470) and tax (\$617 and \$669) figures.
- Full workbook recalculated in LibreOffice: no cached value differs.
- Dates checked: weekdays, the 30-day notice, five business days, Option C's 5 to 6 weeks, the clock change and the freeze. All right.
- BranchLink, OS, PHP and MySQL combination checked against BL-SR-31 and the support dates: supported. The new licence key and the account plugin change are handled.
- Build spec settings checked for consistency: Apache 16 x 25 = 400, PHP pools 130 + 20 = 150, spare-server ranges valid, buffer pool larger than the daily tables. No fault found.
- Memory headroom recalculated with the workbook's own inputs: 80% is reached at about 166 PHP processes, against 150 planned. The 18% headroom claim fails.
- Page images of the memo checked: the chart matches the text, nothing is cut off, and the spec fits on one page.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: every cell outside Metrics matched the saved values, with no errors.
- Compared the Metrics sheet with the source CSV: all readings match.
- Re-derived the peaks from the CSV: April 21, 2025 at 6 am, 119,019 requests, 73.7% CPU, and 95 weekday hours at the 100-process limit (8/34/31/20/2). All match.
- Rebuilt Roger's forecast: the totals and the April 2028 factor of 1.495 are correct.
- Checked prices, discounts, 36-month totals, the two-bill overlap and the sales tax figures against both quotes. All correct.
- Checked weekdays, the five-business-day handover, the 30-day notice deadline, the freeze and the Option C build window. All correct.
- Checked software versions against the BranchLink support page and the version dates file. The chosen go-live versions are supported.
- Tested the growth headroom claims against the memory limit as well as the CPU limit. The memory limit breaks first, and the memo does not say so.
- Checked the PHP 8.4 upgrade plan against quote section 4.4 and the spec's confirmation list. The plan has a gap.
- Checked disk-full dates against the df output in the inventory. The dates are later than df implies.
- Looked at all four memo pages: readable, no overlaps, and the spec fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Buy Franklin Peak Option B (FP-R8: 8 cores/16 threads, 64 GB, 2 x 960 GB NVMe). It is the only one of the five that meets capacity, timing and budget: A and CV-8 fail capacity, C fails budget and timing, CV-16 fails budget.
   - The work **agrees**
2. CPU: the busiest real weekday hour is Mon 04/21/2025 6 am, 73.7% of 8 threads = 5.9 threads (the 08/16-17 scraper hours at 94-96% are excluded). April orders grow from 11,568 (2025) to 17,296 (2028), x1.495, giving about 8.8 threads in spring 2028: 110% on 8 threads (A, CV-8), 55% on 16 (B, CV-16), 28% on 32 (C). Limit is 65%.
   - The work **agrees**
3. Memory: daily-read tables are 17.5 GB now (14.8 a year ago), roughly 24-29 GB by the end of the term, so a buffer pool of about 28-32 GB. With PHP workers at 88 MB each, connector 1.2 GB, memcached 1 GB and OS, the total is about 38-50 GB: within 80% of 64 GB (51.2), over 80% of 32 GB (25.6).
   - The work **agrees**
4. Disk: 281 GiB used now, growing 65 GiB a year and faster with orders, so about 475 (flat) to 550 GiB (scaled) at the end of the term. That is over the 434 GiB on Option A and about 53-61% of the roughly 894 GiB on Option B. Caprock needs roughly 650-730 GB of block storage by the end to stay under 75%.
   - The work **agrees**
5. 36-month cost all in. A: \$424/mo, \$15,339. B: \$570/mo + \$250 setup, \$20,770. C: \$750/mo + \$450, \$27,450. CV-8: about \$485 rising to \$540/mo, about \$17,500-\$19,500. CV-16: about \$700 rising to \$757/mo, about \$25,200-\$27,300. Franklin Peak figures include managed OS \$95, firewall/VPN \$25 and the 1 TB backup tier \$65. Only A, B and CV-8 are under \$650/mo. Traffic stays inside every allowance (about 1.6 TB in the April 2028 peak month).
   - The work **agrees**
6. Why not just add memory: more RAM would stop the swapping that causes the 7 am hangs (100-worker cap reached, up to 3 GB swapped, page times to 8 seconds), but Option A still runs out of CPU (110%) and disk, stays on SATA drives from 2019 at 71% wear, and 32 GB is still short.
   - The work **agrees**
7. Software: Ubuntu 24.04 LTS, PHP 8.3, MySQL 8.4 LTS and BranchLink 5.3 (up from 5.2.1) with ionCube 13.3 or later, all on one supported vendor row. PHP 8.2 ends 12/31/2026 and MySQL 8.0 ends 04/2026, both under 12 months; PHP 8.4 and MariaDB are not supported by the connector. PHP 8.3 ends 12/31/2027, so plan the move to 8.4 with BranchLink 5.4 outside the March 16-July 31 freeze, for example August-December 2027. The connector's MySQL account moves to caching\_sha2\_password.
   - The work **agrees**
8. Web server and dates: the expected answer on nginx is no for now. Stay on Apache 2.4 but switch from prefork/mod\_php to the event MPM with PHP-FPM, because 69% of requests are static files holding 88 MB PHP processes and there are 9 .htaccess files to convert; a well-argued yes is defensible. Order B by about Feb 20 (quote expires Feb 27, 5 business days to hand over), cut over the weekend of March 7-8 with March 14-15 as the last fallback before the March 16 freeze, and send separate written notice on FP-19-0388 by March 1 (a Sunday, so Friday Feb 27). Option C's 5-6 weeks lands inside the freeze.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
