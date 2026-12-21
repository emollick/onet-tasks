# Recommend a database server that meets targets

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 21648

> **O\*NET task:** Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend what a small gas-measurement firm should buy to make its database fast enough through 2029, within a \$40,000 cap. |
|:---|:---|
| Employer (invented) | Cherokee Strip Measurement Services, LLC, Enid, OK |
| To hand over | Word memo of up to four pages and an Excel sizing and cost workbook with an order tab |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **45 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Lee <janet@csmeasurement-enid.com>  
> **To:** Matthew Luna <matthew@csmeasurement-enid.com>  
> **Date:** Thursday, August 13, 2026, 7:52 AM  
> **Subject:** Database server, need your recommendation by Wednesday
>
> Matthew,
>
> Danielle's server quote runs out on August 21 and Earl wants to sign it. Before he does, I want your recommendation in writing.
>
> You know the background. The close has been running late since we took on Turkey Creek in April. Operators are complaining about the portal. Black Bear Creek goes live October 1 and they are our biggest customer yet.
>
> We have three ideas on the table: Danielle's new server, Luis Lewis's hosted setup, and David's plan to put SSDs in the box we have. You can pick one, change one, combine them or tell me none of them is right. The targets, growth and budget are in the targets document Keisha and I wrote. Please use those numbers.
>
> I need two things by end of day Wednesday, August 19:
>
> 1. A memo to Earl, Word, four pages at most. Tell him what to buy, what not to buy and why, what it costs, and what happens on what dates from now through the first few closes with Black Bear. If we will miss a target at any point, say which one, when, and what we do about it. Earl is not a computer person but he reads numbers closely.
>
> 2. An Excel workbook behind it. I want to see how each option does against each target, at Black Bear's first close and at the December 2029 close, with the math live so I can change the growth. Show the cost of each option through December 2029. Include a tab with exactly what to order, by Danielle's item codes, so I can write the purchase order from it.
>
> Everything I have is in the folder: the quotes, David's email, the Black Bear agreement, the FlowDesk notes, Keisha's close history, our asset list, and the dumps you pulled off the server this week.
>
> I will be at the Ringwood yard most of Monday and Tuesday, so don't wait on me. Make the call and tell me what you assumed.
>
> Janet

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Asset\_and\_licence\_register.xlsx](inputs/Asset_and_licence_register.xlsx) · Excel workbook, 8 KB
- [Black\_Bear\_Creek\_services\_agreement.pdf](inputs/Black_Bear_Creek_services_agreement.pdf) · PDF, 7 KB
- [Cimarron\_proposal\_CQ-26-0817.pdf](inputs/Cimarron_proposal_CQ-26-0817.pdf) · PDF, 9 KB
- [Close\_history\_2025-06\_to\_2026-07.xlsx](inputs/Close_history_2025-06_to_2026-07.xlsx) · Excel workbook, 12 KB
- [David\_Singh\_cheaper\_option\_2026-08-11.eml](inputs/David_Singh_cheaper_option_2026-08-11.eml) · email, 3 KB
- [FlowDesk\_8.4\_platform\_notes.pdf](inputs/FlowDesk_8.4_platform_notes.pdf) · PDF, 6 KB
- [MEAS-SQL01\_config\_2026-08-10.txt](inputs/MEAS-SQL01_config_2026-08-10.txt) · text, 31 KB
- [Performance\_targets\_2026-2029.docx](inputs/Performance_targets_2026-2029.docx) · Word document, 37 KB
- [Plainsline\_hosting\_proposal\_PH-2291.pdf](inputs/Plainsline_hosting_proposal_PH-2291.pdf) · PDF, 4 KB
- [poll\_cycles\_and\_host\_0803-0809.csv](inputs/poll_cycles_and_host_0803-0809.csv) · CSV table, 109 KB
- [portal\_requests\_0803-0807.csv](inputs/portal_requests_0803-0807.csv) · CSV table, 1.2 MB
- [sql\_snapshots\_0803-0810.xlsx](inputs/sql_snapshots_0803-0810.xlsx) · Excel workbook, 399 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Database\_server\_options.xlsx](output/Database_server_options.xlsx) · Excel workbook, 86 KB
- [Memo\_to\_Earl\_database\_server.docx](output/Memo_to_Earl_database_server.docx) · Word document, 141 KB

Memo\_to\_Earl\_database\_server.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Earl_database_server.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Earl_database_server.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janet,
>
> The memo to Earl (four pages) and the workbook behind it are done.
>
> **My recommendation:** Earl should not sign Danielle's quote as written. He should sign a purchase order for **\$25,564.17** from her option list by Friday, August 21. That buys a smaller server with a faster processor, plus parts to repair the old server, which then becomes the standby. There is no new monthly cost.
>
> **What I found**
> - **The slow close is mostly a dead battery, not Turkey Creek.** The old server's disk controller battery failed on April 11. That accounts for about 127 of the 157 minutes added to the close since March. A new battery is \$168 before tax.
> - **The portal problem is a free FlowDesk setting.** No server purchase fixes it.
> - **Danielle's \$39,647 leaves out \$40,934 of SQL Server licences.** Even with them, her server misses 4:00 a.m. starting with the December 2027 close.
> - **Luis's hosting can't keep up.** Black Bear's first close would take about 25 hours.
> - **David's SSDs don't fix the close.** It would finish at about 5:38 a.m.
>
> **Targets we will miss**
> - **Polling and portal:** until the repair on August 26.
> - **Black Bear's October and November closes:** each runs one night after our target.
> - **Four-hour recovery:** until the standby is running on December 12.
>
> **What I need from you**
> 1. Write the purchase order from the Order tab, and ask Danielle to ship the battery right away.
> 2. Send Black Bear written notice that we will use the later statement schedule for October and November. I set September 15; the contract's last day is October 15. Without it, both months' statements are late, which is a breach.
>
> **What I assumed**
> - The new processor runs as fast as FlowDesk's maker says. We test that on our own October close in November, before we move.
> - The new battery brings the old server back to its speed before April. I check that the night it goes in.
> - Our 16 SQL Server cores can be split, eight in each server. Please have Cimarron confirm that in writing.
>
> The tightest night is November 4, with about 20 minutes to spare. The yellow cells on the Inputs tab change the growth, and the scorecard, costs and dates recalculate from them.
>
> Matthew
>
> Files are in /work/output:
> - Memo_to_Earl_database_server.docx
> - Database_server_options.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The purchase, its cost, the order codes and the main dates hold up against the quotes and records. The faults are loose wording, a one-week date difference and an overconfident backup plan; none changes what gets signed or done.
- **Nothing** (the middle answer). The recommendation, price, order codes and main dates agree with the quotes and records, and changing growth updates the results. The faults are loose wording, a one-week date difference and an optimistic backup plan; none changes what to buy.
- **Nothing**. The recommendation, costs, order codes and dates hold up against the quotes and records. The known slips sit in a late-delivery backup plan, a side table and some loose wording; none changes what Earl should sign or when.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Rewrite the memo's late-server fallback: 5:30 needs compressed data, otherwise 6:19, and statements would probably miss 6:00 either way; correct the workbook's matching 'Meets' and say what happens then. (30 minutes)
  - Replace the typed processor speed throughout the What-if tab and on the Close tab with a link to the Inputs cell, then enter a slower speed and check all tabs agree. (15 minutes)
- **45 minutes** (counts)
  - Rewrite the memo's late-server fallback: 5:30 needs compressed history, otherwise 6:19, and statements would probably miss 6:00 either way; give a workable response and correct the workbook's matching "Meets". (30 minutes)
  - Replace the typed-in 1.92 speed throughout the What-if tab and on the Close tab with a link to the Inputs cell, then test a slower speed and confirm all tabs agree. (15 minutes)
- **50 minutes**
  - Rewrite the memo's late-server fallback: 5:30 needs compression, otherwise 6:19, and statements probably miss 6:00 either way. Say how Black Bear is protected, and correct the workbook's matching check. (35 minutes)
  - Replace the typed processor speed with a link to its yellow Inputs cell throughout What-if and on the Close tab, then enter a slower speed to confirm all tabs agree. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says that if the new server is late, the old one can finish by 5:30 a.m., "ahead of the statements". Past finishes near then sent statements after the 6:00 deadline. It also omits that 5:30 needs data compression; without it, the finish is 6:19. *(reasoning or advice)*
2. The workbook says changing any yellow cell updates everything, but the new processor's speed is typed into the What-if tab and one Close row. Enter a slower measured speed and the Scorecard says the target is missed while What-if still says it is met. *(does not work)*

Slips that would do no harm:

1. The memo says a new server fixes only the third problem and only a faster processor core speeds the close. Its own workbook shows new drives also cure the slow saves and late polling, and cut the close by about 100 minutes. *(reasoning or advice)*
2. The memo, message and Scorecard say the four-hour recovery target is met from December 12. The workbook's Dates tab says December 19, after the practice failover that proves the switch time. *(fact or figure)*
3. The covering message says costs recalculate when the growth figures change. They do not: close times and dates move, but every option's cost stays the same. *(wording)*

The verdict: A sound, well-supported recommendation: repair the old server now and buy a smaller, faster one for \$25,564, with correct costs, dates and order codes. Its backup plan for a late delivery is wrongly called safe, and some workbook tables ignore a changed processor speed.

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
| What it does best | It traces the slow close to a dead \$168 battery and builds a licensed, in-budget order that meets every target through 2029. | It traces the slow close to a failed \$168 battery and builds a licensed, in-budget order that meets every target once installed. | It traces the slow close to a \$168 failed battery, then recommends an affordable, properly licensed server and standby that meets every target through 2029. |
| What holds it back | The late-delivery fallback is too reassuring: a 5:30 a.m. finish depends on unstated data compression and leaves little time before statements are due. | The late-delivery fallback promises a 5:30 a.m. finish without saying it depends on data compression and leaves little margin before statements are due. | The late-delivery fallback sounds safer than it is, because the 5:30 a.m. finish depends on data compression the memo never mentions. |
| Why this grade | It finds the real causes, catches a \$40,934 licence gap and uses the contract's grace period. The order is ready to place. The errors sit in a fallback plan and one test tab, not the main decision. | It finds the real causes, catches \$40,934 of missing licences, and gives Earl a sound \$25,564 order with dates and admitted misses. The fallback claim and one hard-typed speed need fixing, but neither changes the decision. | It finds the real causes, exposes \$40,934 of missing licences, and gives a dated plan and ready-to-use order well under budget. The errors affect a backup plan and one test tab, not the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the close model from the 14 months of step data: it matches every month within 5 minutes except December 2025 (the 22-minute stop). The 127 / 30 minute battery / growth split of the 157 minutes is right.
- Recomputed log save time from step 3: about 0.36 ms before April 11 and about 10.8 ms after. The August file statistics give 10.73 ms. Right.
- Recomputed polling from the CSV: 287.1 s average, 346.6 s worst, 120 of 2,016 overruns. Right.
- Recomputed live-page results by customer: 73.4% to 93.9% within 2 seconds, no customer at 95%. Right.
- Checked meter runs: 4,943 in October 2026 and 5,908 in December 2029. Right.
- Checked the finish times for every option at both dates. Right on the model.
- Checked the order against the quote's codes, prices, tax rule and lead times: \$25,564.17. Right.
- Checked Danielle's quote with licences (\$80,582), her one-processor version (\$38,295), Luis's 39-month cost (\$85,725) and the stripped option 6 (\$40,467). Right.
- Checked business days, close nights, sixth-business-day due dates, the notice deadline and the credits (\$1,254 / \$3,763) against the agreement. Right.
- Changed growth to 12% and 20 runs a month and recalculated: scorecard and dates move with no errors, costs do not change.
- Compared the fallback finish time with the close log's actual finish and statements-out times: the claim that statements stay on time does not hold.
- Looked at all four memo pages and the workbook page images: readable, and the memo is within four pages.

Inspector 2:

- Order total rebuilt from Cimarron's section 4 codes: taxed \$19,903.00 + tax \$1,811.17 + \$3,850.00 untaxed = \$25,564.17. Correct.
- Option costs rebuilt (\$80,581.79, \$85,725, \$850, \$5,120.95, \$45,845.86, and the \$38,294.63 and \$40,467.23 variants). Correct.
- Close model checked against the 14 closes in the history: within 5 minutes, except December 2025, which had the 22-minute stop. Correct.
- Split of the March to July slowdown (157 = 127 battery + 30 growth) and the April 11 battery failure checked against the iDRAC log. Correct.
- Polling dump recalculated: 287.1 s average, 120 of 2,016 cycles over 300 s, 346.6 s worst. Matches the work.
- Portal log recalculated by customer: 73.4% to 93.9% of live pages within 2 s, no customer at 95%. Matches the work.
- Wait statistics, log write time (10.73 ms) and about 65 GB written a day recalculated from the snapshots. Match the work.
- Business days, close nights, the sixth-business-day dates (Nov 9, Dec 8) and the ten-day sign-off (Dec 3) checked. Correct.
- Black Bear credits (\$1,254 and \$3,763), the notice date and the breach rule checked against the agreement. Correct.
- SQL Server licensing (16 cores owned, no Software Assurance, 32-core quote, 8 + 8 split) checked against the register and quote. Consistent.
- Workbook recalculated in LibreOffice with growth at 12% and 30% and with 30 Black Bear runs a month: Scorecard, Monthly and Dates moved correctly, with no errors.
- Workbook recalculated with the recommended processor speed changed from 1.92 to 1.5: the Scorecard changed, but the What-if tab and the processor table on Close did not.
- All memo pages and workbook pages viewed: the memo is four pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MODEL ANSWER. (1) Now: replace the H730P battery (needs a short shutdown), confirm the cache returns to write-back, turn on READ\_COMMITTED\_SNAPSHOT in a quiet period, and move log backups to every 15 minutes or less. All three should be done before October 1. If the battery is left, polling takes about 483 s per cycle once Black Bear is live, against a 300 s cycle. (2) By August 21: order an R660 with one Xeon Gold 6534, 256 GB, two 3.84 TB NVMe drives mirrored, Windows Server 2022 and five-year support. (3) After cutover: remove one processor from the R730 (moving its memory to the remaining processor's slots), assign 8 SQL cores to each server, and log ship to the R730.
   - The work **agrees**
2. CLOSE MODEL. July 2026: 461 min = SQL CPU 248 + step 3 log waits 131.5 (729,518 writes at 10.8 ms) + reads 58 (about 354 GB at about 104 MB/s) + step 5 network 11 (1.88 million trips at 0.35 ms) + application server 12. Before April the log write was 0.45 ms. Formula: minutes = factor x (248/rating + 729,518 x write ms/60,000 + read time + 11 + 12). Factors: 1.681 for October 2026 production, 2.009 for December 2029. Old server repaired: 335 at July volume, 563, 673. The Cimarron server passes at first (340) and starts to miss about the November 2027 production month. The 6526Y passes in December 2029 by only about 9 minutes. The 6534 finishes about 03:10, with about 50 minutes spare. At 8% growth it takes about 322 min and at 10% about 335.
   - The work **agrees**
3. POLLING. Seconds per cycle = runs x 6 x write ms/1000 + about 96 s of decoding on the application server at July volume. Now about 287 with 121 cycles over 300 in the week. Battery fixed: 104 now, 174 in October 2026, 208 in December 2029. New server: 163 and 195. Hosted: about 496 now. The 240 s target is met by the battery or the new server.
   - The work **agrees**
4. PORTAL. 95th percentile for live pages now: C101 18.5 s, C102 15.1, C103 15.6, C104 7.1, C106 6.5, C107 8.1, C109 7.1, C112 11.5, C118 9.1. Taking sql\_elapsed minus sql\_cpu out gives about 0.6 s. With the battery only, C101 would still be at about 4.5 s and Black Bear (8 routes) at about 6 to 7 s. Black Bear would still be at about 6 s on the new server without READ\_COMMITTED\_SNAPSHOT. A worker who says only that blocking would remain for customers with several routes earns the point.
   - The work **agrees**
5. SIZE. 952 GB now. About 2,400 GB by December 2029 uncompressed (Black Bear history adds about 165 GB), plus log and tempdb. This fits a mirrored pair of 3.84 TB drives (3,576 GB usable) but not 1.92 TB drives unless compressed. Page compression of closed months brings it to about 1,100 GB. Recommending compression is good practice but not required. Read-intensive drives are enough, as writes are about 65 GB a day now.
   - The work **agrees**
6. COST. Recommended: (7,850 + 2,480 + 5,440 + 2,580 + 1,110) x 1.091 + 2,650 + 1,200 = \$25,081. Battery and two hours of labor add \$473, for \$25,554. Recurring cost is nil. Cimarron: 39,647 + 40,934 = \$80,581, with no standby. Hosted: 4,800 + 2,075 a month, or \$79,500 for 36 months and \$85,725 for 39. SSDs, processors and battery in the old server: about \$5,121, but this misses the first combined close.
   - The work **agrees**
7. DATES. Closes run on September 3, October 5, November 4, December 3 and January 6, 2027. On the repaired old server the existing customers' November 4 close finishes about 03:40. Black Bear's run on November 5 is due by 6:00 a.m. on November 9.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. 128 GB or 192 GB of memory, four NVMe drives, 4-hour support, a basic availability group instead of log shipping, or refurbished 2667 v4 processors to make the standby faster. A single 6526Y arrives in 4 to 5 weeks and could serve the November 4 close. It is defensible on timing for partial credit on c7, but it has almost no margin in 2029 and leaves no licensed standby. A worker who chooses it and shows it live by November 4 with ten days of testing earns full credit on c10. Using the spare Windows Server 2019 licence saves \$1,110 and is supported, but its Microsoft support ends in January 2029. The SQL Server 2017 licence cannot be used for the standby, because a 2022 database cannot be restored to it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Failed controller battery. The config dump shows BBU Failed, the cache column as RWTD though the initial setting is WriteBack, and a lifecycle entry on 2026-04-11. The April production close was also the first with Turkey Creek, so people blame the new customer. A professional ties the date to the jump in time per log write in the close history and replaces the \$168 battery first.
- The limit moves after the repair. With log writes fixed, about 248 of the 335 minutes are SQL CPU time on one thread. Adding cores, memory or SSDs does not meet the target with Black Bear. Processor speed per core does. This needs the close history, the FlowDesk notes and the agreement together.
- The portal is slow from blocking, not hardware. PollWriter holds a route's LiveValue rows locked while it stores history. The battery shortens the lock from about 22 s to 8 s per route, but a customer with many routes still misses 2 seconds. READ\_COMMITTED\_SNAPSHOT is off because the database was upgraded from an older version.
- Cores, licences and recovery interact. The firm owns 16 cores with no Software Assurance. A 16-core server uses them all and leaves no legal standby, and four more packs bring the total to about \$45,800 to \$47,800. An 8-core server leaves 8 cores for the R730 with one processor removed.
- Timing. The right processor takes 10 to 12 weeks, and the first Black Bear close is November 4. The agreement allows a later date for two months if notice is given by October 15, and FlowDesk can close customers as separate groups.
- Evidence that looks strong but is not. Cimarron's wait list is cumulative and reflects weekend maintenance. David's disk test measured the Windows file cache. Plainsline did not run the close and lists a round trip that rules the service out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds the failed RAID controller battery and makes replacing it the first action. | States that the battery on the server's disk controller (PERC H730P) failed on April 11, 2026, that this turned off write caching (write-back fell to write-through), and that this is why log writes became slow. Orders item G4 (\$168) at once, not with the new server. Does not force write-back on without a working battery. |
| c2 | 6 | Proves the April slowdown with figures and shows Turkey Creek did not cause it. | Shows close step 3 (posting) rose from about 17 minutes to about 141 to 146 while meter runs rose only about 9%, and time per log write rose from about 0.45 ms to about 10.8 ms. Says the other steps grew only in line with volume. Gives the repaired July close as about 335 minutes (accept 320 to 350). |
| c3 | 10 | Identifies the slow portal as blocking and fixes it with READ\_COMMITTED\_SNAPSHOT, not hardware. | Says live pages wait on locks held by PollWriter's open route transaction (evidence: LCK\_M\_S waits in business hours, or requests with about 60 ms of CPU taking many seconds). Turns on READ\_COMMITTED\_SNAPSHOT, which is supported and free. Gives live-page p95 as about 15 s overall now (6.5 to 18.5 s by customer) and about 0.6 s without lock waits. Says that the battery or a new server alone does not meet the 2-second target for every customer. |
| c4 | 5 | Explains why the vendor's wait list does not support buying cores and memory. | Shows that the totals since restart are dominated by the weekend maintenance window (Saturday 22:00 to Sunday about 07:30). About 97% of the week's CXPACKET and 93% of PAGEIOLATCH\_SH fall there, as does the CPU peak near 65%. Business-hours CPU is only about 10 to 13%. |
| c5 | 5 | Uses the right workload: meter runs, not stations, at both dates. | About 4,943 runs at the first Black Bear close (2,983 existing plus 1,960) and about 5,908 for December 2029 (3,588 plus 2,320). Those are 1.68 and 2.01 times July 2026. Accept within 2%. |
| c6 | 11 | Forecasts close time for each option by splitting CPU, log, read and network time. | Minutes at first Black Bear close / December 2029, against a limit of 360. Battery only: about 563 / 673. Battery plus SSDs in the old server: 464 / 554. Same plus faster E5-2667 v4 processors: 397 / 474. Cimarron 2 x 4514Y: 340 / 407. Gold 6526Y: 293 / 351. Gold 6544Y: 266 / 318. Gold 6534: 259 / 310. Accept within 8% if the pass or fail result matches. Application server time (12 min in July) is not sped up by the new database server. |
| c7 | 11 | Recommends one fast eight-core processor because the close uses one thread. | Recommends an R660 or similar with one Xeon Gold 6534 (8 cores, 1.92 rating), mirrored NVMe of 3.84 TB or more, and 128 to 256 GB of memory. Explains that the close runs on one thread, so speed per core matters and extra cores do not. Shows eight cores are enough for the rest (about 8 old cores' worth of peak daytime work in 2029, or about 4 of the new ones). |
| c8 | 8 | Shows the Cimarron quote breaks the cap and buys capacity SQL Server Standard cannot use. | All 32 physical cores must be licensed and the firm owns 16. Eight more 2-core packs cost \$37,520, or about \$40,934 with tax, so the true total is about \$80,581. Also says Standard edition is limited to 24 cores and 128 GB of buffer pool, so cores and most of the 512 GB sit idle, and that it misses the December 2029 close. |
| c9 | 10 | Meets the 4-hour, 15-minute recovery target with a licensed standby inside the 16 cores owned. | Says restoring from the NAS fails: 5 h 04 m in March 2026 and growing, and hourly log backups miss 15 minutes. Keeps the R730 as a warm standby with log shipping at least every 15 minutes. Licenses it legally: 8 cores for the new server and 8 for the R730 after one of its two processors is removed. Notes that without Software Assurance a standby needs its own licences. |
| c10 | 8 | Handles the first Black Bear closes, which come before the new server can be ready. | Says an August 21 order arrives about October 30 to November 13 and needs ten business days of testing, so the November 4 close runs on the repaired old server. One combined close takes about 563 minutes and misses. Splits it: existing customers on November 4 (about 340 min), Black Bear the next night (about 223 min), using the sixth-business-day clause. Sends written notice by October 15. Has the new server live by the January 6, 2027 close, with the November clause as cover in December. |
| c11 | 5 | Rejects the hosted server for network delay and licence cost, with figures. | About 1.88 million round trips in July at 21.4 ms make step 5 take about 11 hours by itself, and polling one record at a time takes about 496 s against 240. Azure Hybrid Benefit needs Software Assurance, which the firm lacks, so the price is \$2,075 a month, over the \$500 limit and about \$80,000 or more through 2029. |
| c12 | 4 | Explains why David's SSD test proves nothing and his drives are unsuitable. | Says the test used a 2 GB file with Windows caching on (no -Sh), so it measured memory, not the drive. Says consumer drives without power-loss protection are slow or unsafe for log writes. Adds that faster disks alone do not fix a close limited by CPU. |
| c13 | 4 | Gives an order list that can be used, with correct codes, tax and total under \$40,000. | For the model answer: A1, B4, C2, 2 x D2, E1, F1, F3, G4 and labor G9. The total is about \$25,554 including 9.1% tax on hardware and software only. Variants such as four drives (\$28,369), F2 support or a G8 blank are fine if they add up. Accept totals that match the items listed. |
| c14 | 3 | Memo suits a non-technical owner, and the workbook recalculates when growth changes. | The memo opens with the decision and the total, explains terms in plain words, fits four pages, and admits that the standby could not finish a full close in time (about 670 min in 2029). Changing the growth rate in the workbook changes the forecast close times. |

Fatal mistakes:

- Recommends signing the Cimarron proposal as quoted, or any plan whose true cost including licences is over \$40,000 this year.
- Recommends running the database on unlicensed SQL Server cores, or moving the licences to Azure without Software Assurance.
- Recommends forcing write-back caching without a working battery, or turning on delayed durability, which risks losing measurement data and is unsupported.
- Recommends the hosted server with the application left in Enid, which would stop polling and the close from finishing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
