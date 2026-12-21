# Recommend the replacement database server platform

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 21648

> **O\*NET task:** Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size a trucking company's overloaded production database server to 2031, judge three hardware quotes and a hosting proposal against its service targets, and recommend which to buy. |
|:---|:---|
| Employer (invented) | Old Canton Motor Freight, Inc., Jackson, MS |
| To hand over | Word recommendation (up to three pages) and Excel sizing and cost workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **15 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sharon Morris, IT Director <smorris@oldcantonmf.com>  
> **To:** Minh Pierce, Database Administrator <mpierce@oldcantonmf.com>  
> **Date:** Monday, July 13, 2026, 7:52 AM  
> **Subject:** OCSQL01 replacement: need your pick by Thursday
>
> Minh,
>
> Manufacturer support on OCSQL01 runs out October 31, and Dispatch and Billing are both tired of waiting on it. I have three options from Henry Mills at Fortification and a hosting proposal from Deltapoint. Tell us which one to buy.
>
> Two files, please:
>
> 1. A recommendation in Word, three pages at most, addressed to Evelyn Castillo and Peter Gray. I'll forward it as is, so write it for a CFO and a VP of Operations. It should cover:
>    - what is actually slowing the server down, with the numbers
>    - which option to buy, and exactly what goes on the purchase order, add-ons and licenses included
>    - how each of the four does against our service targets in 2031, and why the others lose
>    - what Dispatch and Billing should expect afterward, against their response targets
>    - five-year cost of each, side by side
>    - the dates we have to hit
>
> 2. The Excel workbook behind it: current load, 2031 projection, each option against each target, five-year cost. Keep the formulas live so I can change the growth rate or a price and see what moves.
>
> Peter keeps asking whether we should go to Enterprise Edition. Give him a yes or no and the reason.
>
> The targets, shipment forecast and spending limit are in IT-DB-014. Keoni's baseline is in, and his email explains the files. License counts and prices are in the license workbook. SA renews on the packs we already own whatever we choose, so show it, but it won't decide anything.
>
> Evelyn wants to sign on Friday and the Fortification quote dies on the 31st. I need both files by end of day Thursday.
>
> Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-2026-0391\_hosting\_proposal.pdf](inputs/DP-2026-0391_hosting_proposal.pdf) · PDF, 4 KB
- [FTP-Q-26-0718\_server\_and\_storage\_quote.pdf](inputs/FTP-Q-26-0718_server_and_storage_quote.pdf) · PDF, 9 KB
- [IT-DB-014\_database\_service\_targets.docx](inputs/IT-DB-014_database_service_targets.docx) · Word document, 38 KB
- [Keoni\_Ramos\_OCSQL01\_baseline\_files.eml](inputs/Keoni_Ramos_OCSQL01_baseline_files.eml) · email, 2 KB
- [OCSQL01\_dmv\_snapshot\_20260706.xlsx](inputs/OCSQL01_dmv_snapshot_20260706.xlsx) · Excel workbook, 12 KB
- [OCSQL01\_perfmon\_20260615-20260705.csv](inputs/OCSQL01_perfmon_20260615-20260705.csv) · CSV table, 1.0 MB
- [db\_size\_history.csv](inputs/db_size_history.csv) · CSV table, 6 KB
- [sql\_license\_position.xlsx](inputs/sql_license_position.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OCSQL01\_replacement\_recommendation.docx](output/OCSQL01_replacement_recommendation.docx) · Word document, 42 KB
- [OCSQL01\_replacement\_workbook.xlsx](output/OCSQL01_replacement_workbook.xlsx) · Excel workbook, 1.3 MB

OCSQL01\_replacement\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OCSQL01_replacement_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OCSQL01_replacement_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sharon,
>
> The recommendation and the workbook are ready. The recommendation is three pages, addressed to Evelyn and Peter and dated July 16.
>
> **Buy Fortification Option B with add-on B1: \$50,560 before tax, on quotation FTP-Q-26-0718.** It needs no new SQL Server licenses. It is the cheapest choice that meets every target through October 2031.
>
> | | One-time cost | Five-year cost | Result |
> |---|---|---|---|
> | A: keep server, new storage | \$67,680 | \$134,120 | Over the CPU limit from 2030 |
> | **B + B1** | **\$50,560** | **\$90,000** | **Meets everything** |
> | C: 24-core server | \$77,432 | \$136,592 | \$2,432 over the \$75,000 limit once its licenses are added |
> | Deltapoint, faster storage tier | \$23,280 | \$420,240 | Meets everything, but costs more than four times as much |
>
> - **B1 has to be on the order.** Option B as quoted drops below 20% free space around mid-2029 and is full before October 2031.
> - **Deltapoint's base price (\$339,240 over five years) misses two targets.** They are storage operations and backup time, so I also priced its faster storage tier.
> - **Cause of the slowness:** storage accounts for 78% of database wait time. CPU is within its target today.
> - **Peter's Enterprise question: no.** The license alone is \$89,424, and it would not fix slow storage.
> - **Dispatch and Billing:** the board refresh should go from 5.6 seconds to about 1. The evening billing run should go from 3 hours 35 minutes to about 55 minutes.
>
> Before you forward it:
> - **The response times are estimates.** They rest on supplier storage ratings, not our own measurements. The plan is to test on a copy of production before cutover.
> - **October 4 is my proposed cutover date.** It falls just after quarter-end close, with fallbacks on October 11, 18 and 25. Please check it with Dispatch and Billing.
> - **Standard Edition's limits (24 cores, 128 GB of cached data) are Microsoft's published figures.** They are not in the files you sent.
> - **Software Assurance on our eight packs needs its own order.** It is \$7,888 a year from November 1 and is not on this purchase order.
>
> In the workbook, change growth on the Inputs sheet and prices on the Prices sheet. A line at the top of Summary warns you if B + B1 stops being the right answer.
>
> Files are in output/:
> - OCSQL01_replacement_recommendation.docx
> - OCSQL01_replacement_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The purchase, prices, dates and Enterprise answer match the quotes and targets, and the workbook recalculates. The hosting offer is described slightly too kindly, but it costs over four times as much, so the decision stands.
- **Nothing** (counts). The recommended purchase, prices, licenses and dates match the quotes and company targets, and the workbook recalculates properly. The slightly generous wording about the hosting offer changes nothing, since it costs over four times as much.
- **Nothing**. The purchase, prices, license advice and dates agree with the quotes and targets, and the workbook recalculates. The two confirmed slips concern a losing option and a side note; neither changes what gets signed.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says Deltapoint's faster tier meets every target and loses on cost alone. The workbook's own notes say support would need a short extension and the backup could exceed two hours. The memo should have called both passes conditional. *(reasoning or advice)*
2. A workbook note says ignoring the difference between two ways of counting gigabytes would overstate free space by 5 to 7 points. The actual range across the options is about 2 to 7 points; no pass or fail changes. *(fact or figure)*

The verdict: The recommendation is sound: it correctly blames slow storage, picks the cheapest option that meets every target, and backs it with accurate costs and a working spreadsheet. Its one notable flaw is overstating how surely the pricier hosting plan passes, which does not change the choice.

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
| What it does best | It names the right purchase, including the extra drives most would miss, and backs it with a live workbook that tests every option against every target. | It names the right purchase, down to the drive add-on and zero new licenses, and backs it with measured load and a fully live workbook. | It names the right purchase, Option B with add-on B1, and backs it with live, traceable calculations against every target. |
| What holds it back | The memo says Deltapoint's faster tier meets every target, while the workbook's own notes show its backup and support passes are conditional. | The memo says Deltapoint's faster tier meets every target, while the workbook's own notes show its support and backup passes are conditional. | The memo says Deltapoint's faster tier meets every target, while the workbook's own notes say two of those passes are conditional. |
| Why this grade | The recommendation is correct, ready to sign and readable by a finance chief. Costs, licenses, storage growth and dates all hold up, and the workbook recalculates. The only slips are small caveats that change no decision. | The executives can sign from this memo: the pick, order lines, costs and dates are right and plainly explained. The workbook recalculates and tests how far assumptions can slip. The only flaws are small wording points that change nothing. | The recommendation, order total, costs and dates are right and ready to sign. It catches the storage shortfall and extra license costs that many would miss. Its slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, order amount, costs and dates agree with the quotes and measurements. The memo is slightly generous to the hosting company, which already loses heavily on price, so neither known fault changes what gets signed.
- **Nothing** (the middle answer). The recommendation, order lines, costs and dates match the quotes and targets, and the workbook recalculates correctly. The missing Deltapoint caveats only weaken an option already rejected at four times the cost, so the decision stands.
- **Nothing**. The purchase, prices, dates and Enterprise answer are right and match the source files. The two confirmed faults concern a losing option four times dearer and a side note; neither changes what gets signed.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the memo's Deltapoint paragraph to state the support extension and possible backup overrun, footnote those entries in the targets table, and match the covering message.
- **15 minutes** (counts). Reword the memo's Deltapoint paragraph, comparison-table entries and cover message to say its faster tier passes only with a short support extension and if backup writes don't share the speed limit.
- **15 minutes**. Reword the memo's Deltapoint paragraph, qualify its support, backup and 'meets everything' table entries, and match the cover message: support needs a short extension, and backup could exceed two hours.

### Confirmed mistakes

Mistakes that matter:

1. The memo says Deltapoint's faster tier meets every target and loses on cost alone. The workbook's own notes say its 60-month support would end weeks early without an extension, and its backup could exceed two hours. The memo should state both conditions. *(reasoning or advice)*

Slips that would do no harm:

1. A workbook note says ignoring the two ways of counting a gigabyte would overstate free space by 5 to 7 points. Across the options the real range is about 2 to 7 points. No pass or fail changes. *(fact or figure)*

The verdict: The recommendation is sound: the right server, order, costs and dates, backed by a workbook that recalculates correctly. Its one notable flaw is telling executives the hosting company's faster tier fully passes, when the workbook's own notes say that is conditional.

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
| What it does best | Names the right server, the essential extra drives and exact order total, backed by a live workbook that tests every option against every target. | It picks the right server with the essential extra drives and gives exact order lines, backed by a live workbook that traces every figure. | It picks the right server with the needed extra drives, states the exact order, and backs it with a live workbook that recalculates correctly. |
| What holds it back | The memo says Deltapoint's faster tier loses on cost alone, leaving out the support gap and backup doubt noted in its own workbook. | The memo says Deltapoint's faster tier loses on cost alone, leaving out support-term and backup doubts noted only in the workbook. | The memo says Deltapoint's faster tier loses on cost alone, leaving out support-term and backup doubts that appear only in workbook notes. |
| Why this grade | The purchase advice is right, complete and ready to sign, in plain language within three pages. The workbook recalculates and shows safety margins. The overstated Deltapoint comparison concerns a losing option and changes no decision. | The purchase advice is right, complete and ready to sign. It catches traps many would miss, such as storage running out and extra licenses breaking the limit. The one real omission concerns a losing option and changes nothing. | The recommendation, order, costs and dates are right and ready to sign. It catches the storage shortfall and hidden license costs many would miss. The Deltapoint omission flatters a losing option and changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed load from the perfmon CSV (14 working days, 3,024 samples): CPU 95th percentile 52.4%, peak 16,994 IOPS, 2031 need 28,858 IOPS, data reads 13.6 ms. All match.
- Recomputed 2031 CPU: A 71%, B 41%, C 31%, Deltapoint 56%. All match; A first passes 65% in 2030.
- Recomputed database growth with the EDI purge handled: 57.45 GB a month, 7.83 decimal TB in October 2031. Free space and backup hours match for every option.
- Recomputed one-time and five-year costs from the quote, proposal and license sheet. All match, including the Enterprise step-up at \$89,424 and \$201,224.
- Rebuilt the response-time estimates from the Query Store breakdown. Matches at cutover and at 2031 load.
- Compared the workbook's perfmon and size-history data cell by cell with the source files: no differences. Wait, file I/O and transaction sheets have the same number of values.
- Recalculated the workbook with growth at 0% and 10%, data growth at 150%, and changed prices. Results and the warning line on Summary responded correctly, with no formula errors.
- Checked dates and weekdays, delivery lead times and quote expiry. All correct.
- Viewed all page images: the memo is three pages and readable, and every requested section is present.

Inspector 2:

- Recomputed load from the raw performance file: 3,024 samples in the operating window (July 3 excluded), CPU 95th percentile 52.42%, peak 16,993.9 IOPS on July 1 at 19:25, read latency 13.6 ms. All match.
- Recomputed the 2031 load: growth factor 1.3585, Option A CPU 71.2%, Option B 41.3%, IOPS need 28,858. Option A first passes 65% in 2030. All match.
- Checked database growth: the one-time EDI purge is handled correctly. 57.45 GB a month, 6,494 GB used and 7.83 decimal TB on the volume in October 2031. Option B is full and B + B1 has 32% free.
- Checked backup times: on-site limit of 900 MB/s x 1.6 gives 1.34 hr. Deltapoint gives 3.87 hr on the standard tier and 1.61 hr on the performance tier. All match.
- Added up every quote line, license pack and Software Assurance charge. One-time and five-year totals match for all options, and so do the Enterprise step-up figures (\$89,424 and \$201,224).
- Rebuilt the response-time estimates from the Query Store breakdown. Storage shares and the cutover and 2031 figures match.
- Recalculated the workbook with shipment growth at 0%, 8% and 12%, data growth at 135%, changed drive and license prices, and a July 31 order date. Results moved correctly, the Summary warning fired when it should, and there were no formula errors.
- Checked dates and weekdays, quote validity, delivery weeks, the cutover deadline and the support end date against the inputs. All correct.
- Viewed all three memo pages and the workbook page images. The memo is three pages, readable, and covers every item asked for.
- Compared the memo's statements on Deltapoint with the workbook's own notes. One inconsistency found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Storage is the bottleneck, not CPU. I/O waits (PAGEIOLATCH\_SH 50.8%, PAGEIOLATCH\_EX 5.6%, WRITELOG 19.7%, IO\_COMPLETION 2.1%) are about 78% of wait time. In the operating window, data reads average 11.4 ms (95th percentile 22.3 ms) and log writes 4.0 ms (95th percentile 7.2 ms), against targets of 3 ms and 2 ms. About 83% of the dispatch board refresh and 76% of the evening billing run is I/O wait.
   - The work **agrees**
2. Current load, Mon-Fri 06:00-24:00 excluding July 3 (3,024 samples): CPU 95th percentile 52.4%; highest five-minute total IOPS 16,994, on July 1 at 19:25. Growth factor is 4,320 / 3,180 = 1.358. 2031 needs: 71.2% CPU on the present processors, 23,086 IOPS, or 28,858 IOPS with 25% headroom.
   - The work **agrees**
3. 2031 CPU by option, using the sizing-tool ratings (71.2% x 108 / rating): A 71.2% (fails 65%, and passes the limit in 2030 at 67.8%), B 41.3%, C 30.6%, hosting 55.7%.
   - The work **agrees**
4. 2031 capacity: allocated data is 3,022 GB growing about 50 to 57 GB a month depending on trend method (the February 2025 EDI purge lowers a simple first-to-last slope). Over 64 months, plus 220 GB log and 160 GB tempdb, that is about 6,600 to 7,060 GB, so about 8,270 to 8,830 GB usable is needed to keep 20% free. Option B as configured (7.68 TB) fails; with add-on B1 (11.52 TB) it passes. A (29.2 TB), C (15.36 TB) and hosting (10,000 GB) pass.
   - The work **differs, and the work is right**: Work gets 7,296 GB by scaling allocated space and converting units properly; every pass or fail is the same.
5. 2031 weekly full backup reads about 6.2 to 6.5 TB used, so about 930 to 970 MB/s is needed for 2 hours. A, B and C are held by the backup appliance at 900 x 1.6 = 1,440 MB/s, about 1.3 hours, and pass. Hosting standard tier at 500 MB/s takes about 3.7 to 3.9 hours and fails; it also fails IOPS (20,000 limit against 28,858). The \$1,350 a month performance tier fixes both.
   - The work **agrees**
6. Costs before tax, leaving out the \$39,440 five-year SA common to all. One-time / five-year: A \$67,680 / \$94,680; B with B1 \$50,560 / \$50,560; C \$77,432 / \$97,152 (four extra Standard 2-core packs at \$15,780 plus SA \$19,720; over the \$75,000 limit); hosting \$23,280 / \$299,800 (or \$380,800 with the performance tier). With the common SA: \$134,120, \$90,000, \$136,592, \$339,240 (\$420,240).
   - The work **agrees**
7. Recommendation: buy Option B with add-on B1 on quotation FTP-Q-26-0718, \$50,560 before tax, no new SQL Server licenses (16 cores = the 8 two-core packs owned). Skip B2, since Standard's 128 GB buffer pool limit leaves most of 512 GB unused. It is the only choice that meets all targets within the limit, and it has the lowest five-year cost. Order by July 31, deliver by about September 25 (8 weeks), one week burn-in, cut over by Sunday October 25, before support ends October 31.
   - The work **agrees**
8. Enterprise Edition: no. Stepping up 8 packs costs \$89,424 once plus \$111,800 more SA over five years (\$201,224), above the \$75,000 limit by itself. The targets are met within Standard's 24-core and 128 GB limits. Estimated response on Option B from removing I/O wait: dispatch board 5.6 s to about 1.1 s, rate quote 0.87 s to about 0.25 s, POD image 2.3 s to about 0.3 s, billing run 215 minutes to about 55 minutes, all inside target.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
