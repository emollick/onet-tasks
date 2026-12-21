# Measure outage intake capacity against storm requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 21682

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load test, storm and production data into a database, judge a utility's outage reporting system against nine capacity requirements, and recommend what to buy. |
|:---|:---|
| Employer (invented) | Rouge Valley Power & Light, Detroit, MI |
| To hand over | Two-page Word memo, SQLite database, and one SQL or Python script |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 50 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kimberly Contreras, Manager, Software Quality Assurance  
> **To:** Linh Lopez, Senior QA Analyst  
> **Date:** Monday, September 14, 2026, 7:48 AM  
> **Subject:** OIP capacity against requirements, for Hannah's committee
>
> Linh,
>
> Hannah Larson's Storm Readiness Committee meets Tuesday the 22nd. They have to decide what to spend on the Outage Intake Platform before spring, and they want it from the data. This one is yours. I need it Thursday end of day.
>
> Everything we have is in the folder: Keith's requirements, the July capacity runs (Piotr's summary and the raw extracts), the storm of record, production settings, and Terry's list of options with prices and dates.
>
> Three things to answer:
>
> 1. For each of the nine CAP requirements, with production set up as it is today: met, not met, or not shown. One number behind each, and where it came from.
> 2. How big a storm can we carry, as a percent of the design storm, before customer reports stop getting tickets on time? Give me today's figure. Then give me the size we could carry with every capacity limit still respected once the changes you recommend are in, and say what gives out first.
> 3. What should we buy from Terry's list? There is \$250,000, and it has to be live by March 1. Tell them where each requirement stands afterward.
>
> Send me:
>
> - **A memo, Word, two pages at most.** It goes to the committee as is, under your name. Most of them run line crews and control rooms, not servers.
> - **A SQLite database (.db)** with all of the run, storm and production data loaded, so we can go back to it when somebody asks a new question.
> - **One script (.sql or .py)** that gets every number in the memo out of that database. Keith will run it.
>
> If you have to assume something, say what and move on. I'm in the rate case hearings through Thursday and won't be answering mail.
>
> Kimberly
>
> Kimberly Contreras  
> Manager, Software Quality Assurance  
> Rouge Valley Power & Light, Detroit  
> kimberly.contreras@rougevalleypl.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OIP-REQ-014\_Capacity\_Requirements\_v3.2.docx](inputs/OIP-REQ-014_Capacity_Requirements_v3.2.docx) · Word document, 38 KB
- [PE-2026-31\_July\_capacity\_runs\_summary.pdf](inputs/PE-2026-31_July_capacity_runs_summary.pdf) · PDF, 42 KB
- [T\_Hill\_capacity\_options.eml](inputs/T_Hill_capacity_options.eml) · email, 2 KB
- [data\_notes.txt](inputs/data_notes.txt) · text, 2 KB
- [perf\_metrics\_1min.csv](inputs/perf_metrics_1min.csv) · CSV table, 14 KB
- [prod\_config\_export.json](inputs/prod_config_export.json) · JSON data, 3 KB
- [prod\_topic\_partitions.csv](inputs/prod_topic_partitions.csv) · CSV table, 1 KB
- [r104\_gateway.csv.gz](inputs/r104_gateway.csv.gz) · GZ file, 316 KB
- [r104\_loadtest.yaml](inputs/r104_loadtest.yaml) · YAML, 1 KB
- [r104\_lookups\_inj3.csv.gz](inputs/r104_lookups_inj3.csv.gz) · GZ file, 203 KB
- [r104\_worker.csv.gz](inputs/r104_worker.csv.gz) · GZ file, 464 KB
- [storm\_RV-2025-0723\_intake.xlsx](inputs/storm_RV-2025-0723_intake.xlsx) · Excel workbook, 145 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [oip\_capacity.db](output/oip_capacity.db) · SQLite database, 10.2 MB
- [oip\_memo\_numbers.py](output/oip_memo_numbers.py) · Python code, 25 KB
- [OIP\_storm\_readiness\_memo.docx](output/OIP_storm_readiness_memo.docx) · Word document, 72 KB

OIP\_storm\_readiness\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OIP_storm_readiness_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OIP_storm_readiness_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kimberly,
>
> The memo (two pages), the database and the script are ready. The script reads only the database and agrees with the memo on all 79 figures it checks.
>
> **What the memo tells the committee**
> - **Today:** production meets one of the nine requirements (CAP-06, order within a feeder) and misses six. CAP-04 (last gasp) and CAP-09 (lookup errors) are not shown.
> - **Storm size:** we can carry about 23 percent of the design storm today. With the purchases it is about 109 percent, and the database gives out first.
> - **Buy:** options B, C, D, F and H for \$216,000, all live by January 4. No other combination on Terry's list fits the money and the date and meets CAP-01, 02, 03, 06, 07 and 08.
> - **Afterward:** those six are met by calculation, not by test. CAP-04 and CAP-09 stay not shown until a retest, and CAP-05 (no lost reports) stays not met.
>
> **Before the 22nd**
> 1. **This contradicts Piotr's July summary, which found all nine met.** The memo says why in one paragraph. He should hear it from us before the committee does.
> 2. **Terry needs to price two things that aren't on his list.** One is the fix for CAP-05, because the July run lost 12 reports when a server was shut off. The other is a full retest. I don't know whether the remaining \$34,000 covers both.
> 3. **Terry should confirm the gateway limit.** I assumed 12 reports a second covers all four gateways together. If it is 12 each, CAP-01 is already met and option H isn't needed. The 23 and 109 percent don't change.
>
> **Judgment calls you may be asked about**
> - **CAP-07 (processor load):** I called it not met because the database would reach 76 percent if tickets kept up. As set up today it would sit at about 66 percent, but only because tickets fall behind.
> - **CAP-04:** it passed easily when last gasp ran alone, and I expect it to pass. It has never been tested at full rate with the other traffic running.
> - **The 109 percent is a thin margin.** It relies on two measurements I couldn't check: crew dispatch's database load from the June drill, and Deepa's figure for option F.
>
> The other assumptions are at the end of the memo. For Keith: the script needs Python 3.8 or later and nothing else, and runs in under a minute with the database in the same folder.
>
> Files are in output/:
> - OIP_storm_readiness_memo.docx
> - oip_capacity.db
> - oip_memo_numbers.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all three questions, and the script reproduces its figures. Results after the purchase are labelled calculated, with a retest requested. The loose wording, rounding and stray comma would not change the verdicts or the spending decision.
- **Nothing** (the middle answer). The findings, storm sizes and \$216,000 purchase hold up, and the script reproduces the memo's figures from the database. The loose sentence on July's equipment, slight rounding and stray comma would not change the committee's decision.
- **Nothing**. It answers all three questions. The script runs and reproduces the memo's figures, and the recommended purchase fits the budget and date. The faults are small wording, rounding and labelling points that would not change the committee's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Say July's equipment reached half rate only with all traffic combined, add the full-rate lookup-only result (about 0.2% errors) to the CAP-09 row, and have the script calculate it. (20 minutes)
  - Relabel the 0.6 seconds as July's half-rate speed on the old database, calculate the new copy's processor load at full storm rate, and state that its response time is assumed until retested. (30 minutes)
- **50 minutes** (counts)
  - Reword the equipment sentence to say half rate applied only to combined traffic, add the full-rate lookup-only result to the lookup-failure row, and have the script calculate it. (20 minutes)
  - Remove the 0.6-second promise or label it July's half-rate speed, estimate the new copy's load, and state that its speed is assumed until the retest, updating script and message. (30 minutes)
- **50 minutes**
  - Reword the retest paragraph to say only the combined run was at half rate, add the full-rate lookup run's 0.2% errors to the lookup-failure row, and have the script calculate it. (20 minutes)
  - Relabel the 0.6 seconds as July's half-rate, old-database speed, estimate the new copy's load at full storm rate, and state the untested assumption in the memo, script and retest list. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says July's equipment reached only half the storm's lookup and last-gasp rates. That was true only with all traffic combined. Run alone, each reached full storm rate, and the lookup-failure row omits the full-rate lookup run, which had about 0.2% errors. *(fact or figure)*
2. The memo promises 95% of status lookups within 0.6 seconds after the purchase, as a calculated result. It is really July's speed at half the storm's lookup rate on the old database, freezes removed. The new database copy was never modelled, and the memo does not say so. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says today's system carries about 23% of the design storm with tickets on time. At 23% the busiest lane is already full, and the script's own replays usually miss the 95% target. The dependable figure is nearer 22%. *(fact or figure)*
2. The script labels its comparison column as figures printed in the memo, and the message claims 79 match. Several, such as 783, 600, 13.9 / 14.0 and Mar 12, are not in the memo, so the count is overstated. *(fact or figure)*
3. The assumptions paragraph has a stray comma: 'Crew dispatch, uses 4.8 processors' should read 'Crew dispatch uses 4.8 processors'. *(wording)*

The verdict: A sound, plainly written memo: the purchase advice, costs, dates and main storm figures hold up, and the script reproduces them. It misdescribes what July's tests reached and presents one after-purchase response time as calculated when it was not.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real bottleneck, overturns the flawed July "all met" summary with evidence, and recommends the one affordable purchase that works. | It overturns the flawed July "all met" finding with traceable numbers and picks the one purchase package that fits money, date and limits. | It looks past the July "all met" summary, finds the real bottleneck and lost reports, and picks the one purchase mix that works. |
| What holds it back | It presents the 0.6-second lookup result after purchase as calculated, though the new database copy was never modelled, and misstates what July's equipment reached. | It misdescribes what July's separate full-rate runs proved, and presents the 0.6-second lookup speed after purchase as calculated when nobody modelled it. | It misdescribes what July's separate tests reached, and presents the 0.6-second lookup result as calculated when the new database copy was never modelled. |
| Why this grade | It answers all three questions in two readable pages, and the script ran cleanly against the database. It catches hidden test flaws most analysts would miss. Its errors are overstated evidence and would not change the purchase decision. | All three questions get clear, usable answers, and the script runs and reproduces the memo's numbers. It catches hidden test flaws most testers would miss. The evidence misstatements need correcting but do not change what to buy. | The committee gets a sound purchase decision, clear storm-size figures and honest open items, backed by a script that runs cleanly. Most professionals would miss several of the hidden test flaws it caught; its errors don't change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on the submitted database: it finished in 22 s, with 79 checks and 0 differences. It reads only the database.
- Compared database row counts with the inputs: every run, storm and production row is loaded (25,812 gateway, 25,718 worker, 32,771 lookups, 198 per-minute, 4,992 storm).
- Recomputed the design storm from the workbook without resends and with growth: 14.56/s reports, 150.6/s lookups and 912.7/s last gasp in the busiest 15 minutes. All match the memo.
- Wrote my own murmur2 hash: hottest lane fills at 22.9% today, 70% with C only and 116% with B and C. All match.
- Wrote my own storm replay: 13% on time in the peak hour, 5.7 h wait at the 30-minute point, and database at 66% with tickets held back. All match.
- Fitted the processor model myself: database 76% today, 66% after, 80% without D and 74% with G in place of D. The limit is reached at 109%, and application servers sit at 33%. All match.
- Checked the R-104 logs: 49 reports without tickets, of which 12 were lost at the node kill and 37 were still queued. 90% of lookups were within 2 s once hidden ones are added back, and errors were 0.195%. All match.
- Checked dates and money: F Oct 23, C Nov 20, B and D Jan 4, E Mar 12, total \$216,000. All are right, and BCDFH is the only combination that qualifies.
- Looked at both memo page images: two pages, readable, and the chart matches the text.
- Replayed storms of 20 to 24% to test the headline: at 23% the on-time test fails more often than it passes.

Inspector 2:

- Rebuilt the design storm from the workbook (resends removed, growth applied): 14.56 reports/s, 150.6 lookups/s and 912.7 last gasps/s in the busiest 15 minutes. Matches the memo.
- Compared the five CSV extracts and the 5-minute report sheet with the database, cell by cell: 0 differences. Config, options, requirements and notes are loaded.
- Ran the script on a copy: 25 seconds, exit clean, 79 checks, 0 differ, database unchanged.
- Checked the script's murmur2 hash against known Kafka test values and the production key map: correct. Busiest lane is Downriver plus Detroit West at 2.63/s against 0.60/s capacity, or 22.9%.
- Recalculated lanes after the purchase: 116% with B and C, 70% with C alone, 23% with B alone. All match.
- Refitted database CPU on R-101 to R-103: 76.2% today, 80.0% with F, 74.3% with F and G, 65.8% with D and F. Limits are about 90% today and 109% after. All match.
- Re-ran the storm replay with new random seeds: about 13% on time today. After the changes at 109%, over 99% on time, longest late wait under 30 seconds. Holds.
- Recounted R-104: 49 accepted reports without tickets, 12 lost for good and 37 still queued; 0 tickets out of order within a lane. Matches.
- Checked prices, team sequencing, the holiday freeze and go-live dates against Terry's email: \$216,000, Oct 23, Nov 20, Jan 4 and mid-March for E are right. BCDFH is the only combination that passes.
- Viewed both memo pages: two pages, readable, chart bars agree with the text.
- Searched the memo for each figure the script labels as a memo figure: several are not there.
- Compared the memo's statements about the July tests with Piotr's summary and the per-minute file: one is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. A partition is one lane of a queue, worked by one thread in order. Figures come from code run on the supplied files. Queue figures were checked two ways, with a simple flow calculation and a full simulation, so small differences in method give answers inside the ranges shown.
   - The work **does not give this**: A note on method, not an answer the request needed.
2. DESIGN PEAKS (busiest 15 minutes, storm of record times growth). Customer reports: received minus resends 12.13 a second x 1.20 = 14.6, starting 17:05. Wrong versions: accepted 8.99 x 1.20 = 10.8, received 24.9 x 1.20 = 29.9. Lookups 100.4 x 1.50 = 150.6, starting 17:50. Last gasp 869 x 1.05 = 913, starting 16:20. Busiest 60 minutes for reports 16:55 to 17:55, 14.2 a second, 50,951 reports.
   - The work **agrees**
3. VERDICTS AS PRODUCTION IS TODAY<br>CAP-01 Not met. Limit 12 a second, need 14.6. Demand is over the limit in nineteen 5-minute intervals from 16:45 to 18:20, about 8,950 reports over.<br>CAP-02 Not met. Time to make one ticket averages 1.60 s (R-101, 24 / 15.0) to 1.66 s (R-104 worker log), so one partition clears 0.60 to 0.625 a second. Peak-hour load by partition: p17 (Downriver + Detroit West) 2.63, p7 (Dearborn + Troy) 1.78, p16 1.72, p22 1.52, p11 1.45, p13 1.15, p21 1.10, p14 0.95, p0 0.59, others lower, nine get nothing. Eight partitions are over capacity for the hour. About 11 to 13 percent of peak-hour reports are ticketed in 60 s. The 95th percentile wait is about 3 to 4 hours, the longest 9 to 11 hours. Applying the 12 a second limit first barely changes this. The R-104 figure of 12.4 s is right for that run but not for production.<br>CAP-03 Not met. Injector 3 raw: 32,771 lookups, 95th percentile 0.63 s, 99th 29 s, 361 over 2 s (1.1 percent). 36,000 were due (45 threads, 2,400 s, 3 s apart). Adding back missing requests (for each slow answer of length L add L-3, L-6 and so on) gives about 36,150 lookups, 95th percentile 16.3 s, 9.9 percent over 2 s. Eight freezes of about 30 s, one every 300 s, match the refresh\_outage\_status job, a plain REFRESH MATERIALIZED VIEW, which blocks readers. Production runs the same job.<br>CAP-04 Met. Worst minute 21.9 s at about 900 a second, about 43 s at 1,200, 18.5 s in the mix at 450. The limit is 300 s. A worker who says "not shown at the full rate in the mix" but cites these figures should not lose points.<br>CAP-05 Not met. 25,812 sent, 25,767 accepted (45 malformed), 25,718 ticketed, 49 without a ticket. 12 have an offset below the highest ticketed offset on their partition, so they are lost. 37 are above it, so they were queued. Lost by partition: p12 1, p13 5, p14 2, p15 1, p16 1, p17 2.<br>CAP-06 Not shown by the July runs. Production's district key keeps each feeder on one partition, so order holds by design. In R-104 all 657 feeders were spread over several partitions, and 745 to 783 reports, depending on how pairs are counted, were ticketed out of order within their feeder. A random key is therefore not a fix for CAP-02.<br>CAP-07 Not met, because of the database. Per-message cost by regression on the per-minute file: 0.58 vCPU-seconds per report, 0.042 per lookup, 0.0095 per last gasp, 0.6 vCPU idle. Add 4.8 vCPU for crew dispatch in a storm. Highest 15 minutes 24.4 of 32 vCPU = 76.3 percent at 17:05. With today's stuck queue it would read about 66 percent. A worker who says it is met today only because the queue is stuck, and gives the 76 percent, earns full points. Application tier: 0.9, 0.03 and 0.008 vCPU-seconds, about 33 percent on nine nodes.<br>CAP-08 Not met. The queue on several partitions has not cleared by 05:00, when 11,000 to 15,000 reports are still waiting.<br>CAP-09 Met. 0.20 percent for all injectors in R-104. Injector 3 alone also gives 0.20 percent (64 of 32,771).
   - The work **differs, and the work is right**: Six misses match. CAP-04 and CAP-09 'not shown', CAP-06 'met' are defensible: combined run was half rate; production key keeps order.
4. STORM SIZE TODAY. The busiest partition carries about 19 percent of all reports, so it must stay within about 0.6 a second: 0.60 / 2.63 = 23 percent. Simulation crosses 95 percent on time at 22 to 23 percent.
   - The work **agrees**
5. OPTIONS<br>A does nothing useful: CPU was under 50 percent when R-101 levelled off, and the limit is the number of busy partitions.<br>B alone: about 16 percent on time, since one district cannot be split over partitions. C alone (24 partitions): about 60 to 67 percent on time. B and C together: over 99 percent within 60 s. The busiest partition runs at about 83 to 86 percent in the peak hour, using the default murmur2 placement. Random placement gives 95 percent or better in nearly all cases, so the real placement should be checked before go-live.<br>Database at full demand: F only 80.1 percent. D only 62.1. D and F 65.8. G only 70.7. G and F 74.4. E and F 53.4. Adding separate peaks gives 90 percent today and 74 for D and F, which is wrong. The replica would run at about 40 percent.<br>Cost: B 18 + C 64 + D 112 + F 22 + H 0 = \$216,000, with \$34,000 left. From 28 September the intake team needs 11 weeks (to 14 December, inside the freeze) and the DBA team 14 weeks (to 4 January). Live in the first days of January. E takes 24 weeks, to 15 March, and costs \$395,000.
   - The work **agrees**
6. AFTER THE CHANGES. CAP-01, 02, 03, 07 and 08 expected to be met (projected, to be confirmed by a run with the production key). CAP-04 and 09 still met. CAP-06 holds by design with the feeder key. CAP-05 still not met: each thread can lose up to 5 reports when a node dies. The fix is to mark reports as done after the ticket is made, with a check that stops duplicate tickets.<br>STORM SIZE AFTER. Database 70 percent is reached at about 109 percent of the design storm. Ticketing on time lasts to about 120 to 125 percent, and the gateway limit of 18 to 124 percent.
   - The work **differs, and the work is right**: 109 percent and database first agree. Holding CAP-04 and CAP-09 as not shown until a full-rate combined retest is defensible.
7. GOOD EXTRAS, not needed for full points: put D live before or together with B and C. Empty the topic before changing the key or partition count, because reports already queued would otherwise lose their order. Leave the gateway limit alone until B and C are live, since raising it first only lengthens the queue. Do F first and have it live before the November freeze.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The July test did not use production's message key. r104\_loadtest.yaml has a random key, while prod\_config\_export.json has district\_code, and prod\_topic\_partitions.csv shows only 15 of 24 partitions get any reports. One consumer thread works each partition at about 1.6 seconds a report, so a partition clears about 0.6 a second however many nodes there are. A professional replays the storm district by district through the real partition map. The 15 a second seen in R-101 does not exist in production.
- The lookup load generator waits for each answer before it sends the next request (looping threads, 3-second pacing, schedule moves with an overrun). During each 30-second freeze it stops asking, so the log has one slow lookup per thread where about ten were due. This is known as coordinated omission. The sign is 32,771 logged lookups against 36,000 due, and starts missing every 5 minutes. A professional adds back the missing requests. The raw 95th percentile of 0.63 seconds is wrong as a customer measure.
- The storm of record was throttled. Accepted reports flatten at 9 a second, and received reports are swollen by automatic resends. Demand is received minus resends. The July summary used accepted, and so tested at 10.8 a second, not 14.6.
- The limits interact. While reports are stuck in the queue, the database looks fine. Clear the queue and the database goes over 70 percent. Option F adds 1.2 vCPU to that. The three streams peak at different times, so adding their separate peaks overstates the load (90 percent today, 74 percent after D and F) and would wrongly rule out the affordable set. Crew dispatch shares the production database, and appears only in the production settings file.
- A physical streaming replica in PostgreSQL replays exclusive locks, so the plain view refresh would freeze lookups on the replica too. Option D alone looks like a cure and is not. This is expert knowledge and is not in the files.
- The 49 unticketed reports are two different things: 37 still in the queue and 12 lost when the node died. Position in the partition tells them apart. The cause is the on\_poll setting, which production shares, and no option on the list changes it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Works out the true design peak for customer reports and compares it with the gateway limit (CAP-01). | Design peak is about 14.6 reports a second over the busiest 15 minutes (accept 14.4 to 15.0), from received minus resends (12.1) times 1.20. CAP-01 is NOT MET because production is limited to 12 a second. |
| c2 | 12 | Finds that production spreads reports by district, so a few overloaded partitions break the ticketing time (CAP-02). | CAP-02 NOT MET. Says the July run used a random key while production uses the district. Shows the busiest partition (17, Downriver plus Detroit West) gets about 2.6 a second in the peak hour against about 0.6 it can clear. Roughly 10 to 20 percent of peak-hour reports are ticketed within 60 seconds, with waits of hours. |
| c3 | 12 | Corrects the lookup times for requests the load generator never sent while it was stuck (CAP-03). | CAP-03 NOT MET. Explains that each thread waits for its answer, so a 30-second freeze every 5 minutes is logged once per thread where about ten lookups were due. Corrected 95th percentile is about 16 seconds (accept 13 to 19), or about 9 to 11 percent of lookups take over 2 seconds. Ties the freeze to the 5-minute status view refresh. |
| c4 | 8 | Separates reports lost in R-104 from reports still queued when logging stopped (CAP-05). | CAP-05 NOT MET. Of 49 accepted reports with no ticket, 12 were lost and 37 were still queued. The 12 sit on partitions 12 to 17 (node PERF-APP-03) just before it was killed, and later reports on those partitions were ticketed. Cause: the consumer marks reports as done when it picks them up (offset\_commit on\_poll), and production has the same setting. |
| c5 | 8 | Projects production database CPU at the design storm from cost per message, including crew dispatch (CAP-07). | Database peaks at about 76 percent (accept 74 to 79) against the 70 percent limit, around 17:05 to 17:20. Uses per-message cost from the runs, the three streams at the same moment, and 4.8 vCPU for crew dispatch. Application tier passes at about 33 percent with nine nodes (accept 30 to 40). |
| c6 | 5 | Sees that clearing the report queue puts more load on the database. | Says today's database figure would look lower in a real storm (about 66 percent) only because reports are stuck in the queue, and that fixing the queue takes the database over 70 percent (76 percent, or about 80 with option F), so relief for the database must come with the queue fix. |
| c7 | 5 | Judges whether the July run says anything about ticketing order (CAP-06). | Says R-104 does not show CAP-06, because its random key scattered each feeder over many partitions, and reports for the same feeder were ticketed out of order (about 745 to 785 cases). Says production's district key does keep a feeder in order. Verdict of "not shown" or "met by design, not shown by test" both earn full. |
| c8 | 5 | Gets recovery, last gasp and lookup errors right (CAP-08, CAP-04, CAP-09). | CAP-08 NOT MET: the queue is still not clear when the storm data ends at 05:00, about 11 hours after the peak hour, with roughly 11,000 to 15,000 reports waiting. CAP-04 MET: 21.9 seconds at 900 a second and about 43 at 1,200, against 300 (a caveat that the full rate was never run in the mix is fine). CAP-09 MET: about 0.2 percent. |
| c9 | 7 | Gives the storm size that can be carried today and after the changes. | Today about 23 percent of the design storm (accept 20 to 26). After the changes about 109 percent (accept 105 to 113), and the database 70 percent limit gives out first. Ticketing on its own would last to about 120 to 125 percent, and the 18 a second gateway limit to about 124. |
| c10 | 11 | Recommends the set of options that meets the requirements within budget and date. | Recommends B, C, D, F and H: \$216,000, live in early January 2027. Shows B and C are only enough together, that A adds nothing because CPU is not the limit, that E is over budget and late (mid March), and that G in place of D leaves the database at about 74 percent. |
| c11 | 6 | Explains why the read replica alone does not cure the lookup freezes. | Says option F is still needed with D, because a physical streaming replica replays the primary's exclusive lock during the plain view refresh, so lookups on the replica freeze too. Plain words to that effect are enough. |
| c12 | 5 | Tells the committee that nothing on the list fixes lost reports, and says what would. | Says CAP-05 is still not met after the purchase. Asks for a price for marking reports as done only after the ticket is made, with protection against making the same ticket twice. Notes there is \$34,000 left. |
| c13 | 5 | Database holds all the data and the script reproduces the memo numbers. | Script runs on the .db without error and prints the memo's figures, labelled. Row counts match: gateway 25,812; worker 25,718; lookups 32,771; per-minute metrics 198; storm reports 4,992; storm lookups and last gasp 192; feeders 657; partitions 24. Production settings are in the database too. |
| c14 | 5 | Memo works for committee members who run line crews and control rooms. | Two pages or fewer. Opens with the decision and the money. All nine verdicts can be found at a glance, before and after the changes. Terms such as partition or percentile are put in everyday words. Says plainly that the results differ from the July summary, and which figures are projections rather than tests. |

Fatal mistakes:

- Repeats the July summary's conclusion that the platform meets all or nearly all nine requirements, or tells the committee that ticketing time (CAP-02) is met in production today.
- Recommends spending that leaves ticketing time (CAP-02) failing in the design storm, for example more application nodes without both B and C.
- No memo is handed over, or the memo gives no recommendation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
