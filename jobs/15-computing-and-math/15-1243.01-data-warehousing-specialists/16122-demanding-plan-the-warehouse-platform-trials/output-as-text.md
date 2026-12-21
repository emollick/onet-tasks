# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Warehouse\_Evaluation\_Plan.docx

[Open the file](output/Warehouse_Evaluation_Plan.docx) · Word document, 83 KB

Evaluation plan, capital project 26-118. For the committee meeting of Tuesday, July 28, 2026.  
Prepared by Yuki Brown for Janice Walsh, July 23, 2026.

#### What we need from you on July 28

Please approve this plan. Approving it settles three things:

1.  The must-haves and the weights in the table below.

2.  One size for each platform, the size its vendor quoted.

3.  Kestrel's trial opens only after Kestrel agrees in writing that we may give our results to Commission Staff. Its standard trial agreement forbids that.

Nothing has been tested yet, and nothing here says who is ahead.

#### How a platform gets chosen

[TABLE]

We then compare the platforms that passed, two at a time. Speeds within 20 percent of each other count as the same, as you agreed on July 1. The choice is the one that comes out ahead of each of the others. If two are less than half a point apart out of ten, the cheaper one goes ahead.

#### Cost: the three quotes do not measure the same thing

| **Average a year over five years**          | **Tri-River** | **Kestrel**     | **Harborline** |
|---------------------------------------------|---------------|-----------------|----------------|
| As quoted                                   | \$110,172     | \$43,448        | \$98,371       |
| For our own use, on paper, before any trial | \$110,172     | about \$102,000 | about \$98,400 |

Kestrel bills by the second and its quote assumes six working hours a day. Our control-room board asks for data every ten minutes, all night. Set up the way Kestrel proposes, it would never go to sleep, and would cost **\$223,496** a year against the \$140,000 ceiling. Giving the board its own small warehouse fixes that, so that is how we will test it.

#### When

Trials run August 3 to 28. You get results on Tuesday, September 8, and decide on Tuesday, September 15.

#### 1. What we will run

The trials have to answer a winter question in August. Our detailed log keeps only twelve weeks, April to June, when the server has an easy time. The monthly counts go back two winters. On January 27 people made 952 requests in a day. The busiest day in the log had 299. So we built the busy-hour test from the winter counts, not from the log alone.

| **Run**      | **On each platform**            | **What happens**                                                                                                          | **What it tells us**                          |
|--------------|---------------------------------|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Sitting      | 8, on 8 different days          | Clear the platform's memory, run 18 everyday queries, run them again                                                      | Everyday speed, fairly compared               |
| January hour | 3                               | 200 requests in an hour, as busy as 8 to 9 am on January 27, with the design-day run and the wall board going too         | Whether phone screens hold up when it matters |
| Growth hour  | 1                               | The same with 300 requests. The busiest day grew 8.6 percent last year, and five more years of that is half as many again | Room to grow                                  |
| Night load   | 2                               | A full winter night's load with people's queries running, then the send-out pack                                          | Whether the pack makes 7:30                   |
| Long queries | 2                               | Design-day, 36-month bill frequency and segment imbalance, one at a time                                                  | Whether they finish at all                    |
| Wall board   | Every 10 minutes, day and night | The control-room query, for as long as the trial is up                                                                    | Whether the board ever goes stale             |

##### The queries

There are 21, in the workbook with the reason for each. Anything behind a must-have or a request from one of you is in, however rarely it runs. The rest are each department's busiest queries and the ones that work our server hardest. Simply taking the 15 most-run would have missed the send-out pack, the design-day run, the bill frequency and the imbalance. Every sitting uses new dates and accounts, the same ones on all three platforms.

| **Department**     | **Timed in every sitting**                                                       | **Timed on its own**                   |
|--------------------|----------------------------------------------------------------------------------|----------------------------------------|
| Customer Service   | Account lookup, high-bill comparison, usage letter                               |                                        |
| Gas Supply         | Send-out pack, hourly load by gate, nomination against actual, degree-day use    | Design-day run, five seasons           |
| Field Operations   | Open work orders, low-pressure events, meters not reading, station trend         | Segment imbalance (and the wall board) |
| Rates & Regulatory | Weather-normal sales, lost and unaccounted-for gas, bill frequency for one month | Bill frequency, 36 months              |
| Finance            | Revenue tie-out, receivables aging, unbilled estimate, budget against actual     |                                        |

##### The data

We load every row of the years these queries read: 671 GB of our 2,774, which fits inside both cloud trials. A tenth of the rows, which Kestrel's guide suggests, would be quicker to load, but a time on a tenth cannot be multiplied up to the whole. Names, service addresses, phone numbers and account numbers are replaced with made-up ones before anything leaves our network. Call transcripts and the old customer archive stay home. All three platforms, the loaner included, get the same masked data, so their answers can be compared.

#### 2. Putting the three on the same footing

Each platform is tested as it would be bought. Left as delivered, each trial would flatter its platform in a different way.

| **Platform** | **What would mislead us**                                                                                                                                                                                                                       | **What we do**                                                                                                                               |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Tri-River    | The loaner has 64 processor cores and 1,024 GB of memory. The machine quoted has 24 and 384.                                                                                                                                                    | Hold the loaner to 24 cores, the quoted memory and half its drives.                                                                          |
| Kestrel      | Repeated questions are answered from a saved copy in under a second, and this comes switched on. The trial has 360 credits and stops at zero.                                                                                                   | Switch saved answers off. Test size L only, the size quoted. The plan uses 328 credits. Three sizes, as first drafted, would need about 455. |
| Harborline   | A big report may borrow from the capacity of later hours and look fast. Once too much is owed, people wait 20 seconds, then are refused. Running a few slow reports one after another, as its paper suggests, shows the speed and not the bill. | Run it under a full January hour with the night's load still being paid back. Record what is owed, minute by minute.                         |

Every platform gets up to eight hours of tuning before its first sitting, with vendor advice welcome, and then the settings are frozen. Dakota and I run every test. Times are taken on our own network, from the click to the last row back, so waiting in line counts. A query that does not finish counts as a failure and is never left out of an average.

#### 3. What counts as good enough

These are your own limits, from your replies to Janice and from the charter. No score can make up for missing one.

| **Must-have**      | **Limit**                                                                                                | **From** | **How we will know**                             |
|--------------------|----------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------|
| Control-room board | Refresh every 10 minutes. Never more than 20 minutes between good ones                                   | Roy      | Board query runs day and night through the trial |
| Phone screens      | Account lookup and high-bill comparison: 95 in 100 back within 10 seconds of the click                   | Alexis   | Each of the three January hours must pass        |
| Send-out pack      | In hand by 7:30, with the load starting at 3:30                                                          | Brandon  | Slowest load plus slowest pack                   |
| Design-day run     | Started when the night's load is done, back by 10:00                                                     | Brandon  | Slowest load plus slowest of five runs           |
| Same figures       | Revenue to the cent, volume to the hundredth of an Mcf, and the same again when rerun                    | Janet    | 21 queries, checked twice against our own server |
| Security           | Single sign-on, row-level security, and a current SOC 2 Type II report for anything outside the building | Michael  | Tried with test users. Report read by Michael    |
| Upkeep             | 10 hours a week of our staff at most                                                                     | Michael  | Task list, backed by a time log from the trial   |
| Cost               | \$140,000 a year, averaged over five years                                                               | Charter  | Section 6                                        |
| Open file          | We may give results to Commission Staff                                                                  | Charter  | Signed permission before the trial opens         |
| On time            | Live by June 30, 2027, nothing changed November 1 to March 31                                            | Charter  | Written plan from each vendor                    |

These limits are not easy ones. Even this spring, 47 percent of our high-bill comparisons took more than ten seconds from the click, and the board once went 21 minutes between refreshes (May 5). In January and February the night load finished after 7:00 on 36 mornings out of 59, and as late as 8:02.

If no platform passes, we bring back what each one missed and by how much. We will not ease a limit ourselves. If only one passes, that is the one we recommend.

#### 4. How often we run things, and why

The same ten queries, run five times in a row on our own server in June, came back within about 4 percent of each other. A few days later the whole set had moved. The slowest day was 37 percent slower than the fastest.

(picture: Five repeats of ten queries on each of six days in June. Repeats on a day sit close together. Days range from 62 to 84 seconds.)

June pilot on our own server. Each dot is one pass through ten queries. Dots on the same day sit together. The days do not.

Ten repeats on one day would tell us a lot about that day. With one day each, two identical platforms would look 20 percent apart more than one time in four. With eight days each, that drops to about one in 500, and a real 20 percent gap would show up about four times in five. Eight is also the most the loaner allows: ten working days, less two to restore our data.

So each platform gets eight sittings on eight days, half in the morning and half in the afternoon. We will check the day-to-day swing on each platform as we go, and tell you if it is worse than June's.

#### 5. The weights, and how scores work

Your points added up to 195. Most of them were for things you cannot do without, such as ten seconds, 7:30 and the ceiling. Those became must-haves. Points are for what comes after that: how much better than good enough. I started from your points scaled to 100 and moved them where a must-have already does the job.

| **Scored on**                  | **Weight** | **0 points at**              | **10 points at** | **Why this weight**                                                                                  |
|--------------------------------|------------|------------------------------|------------------|------------------------------------------------------------------------------------------------------|
| Cost a year                    | 30         | \$140,000                    | \$70,000         | Donald's 50 scales to 26. Raised a little, because a dollar saved is always worth having             |
| Phone screens, January hour    | 20         | 10 seconds                   | 2 seconds        | Alexis's 40 scales to 21. The most people, the most often, with a customer waiting                   |
| Upkeep                         | 15         | 10 hours a week              | 2 hours          | Michael's 30 scales to 15                                                                            |
| Send-out pack, from load start | 8          | 4 hours                      | 1 hour           | Brandon's 50 scales to 26. His two deadlines are must-haves, so he gets 20 here: 8 for this          |
| Design-day run                 | 7          | 2 hours                      | 15 minutes       | 7 for this, also time to spare                                                                       |
| Everyday reports               | 5          | 50 seconds                   | 10 seconds       | The other 5, though it serves every department. Our server's typical time this spring was 52 seconds |
| Record of how we got a number  | 5          | None of five checks          | All five         | Janet's 25 scales to 13. Matching figures is a must-have, so she gets 9 here: 5 for this             |
| 36-month bill frequency        | 4          | Not done                     | Done by 6 am     | 4 for this. It saves her team most of a day                                                          |
| Room to grow                   | 4          | 75% of phone screens in time | 95%              | Charter: at least five years                                                                         |
| Segment imbalance              | 2          | Not same day                 | Same day         | Roy gave no points and called it nice to have                                                        |

For speed, halving the time earns the same number of points wherever you start. The marks are fixed now, before anyone has a result. The workbook also shows totals using your points as sent in and with every line equal, so you can see whether the weights decided it.

##### What we kept from the 2021 scorecard, and what we changed

The layout is the same: criteria, weights, results, scores out of 10, a weighted total. Two things are different.

- **Must-haves come first.** In 2021 a tool could score 2 out of 10 on row-level security and make it up elsewhere. The winner did.

- **Marks are fixed.** In 2021 the best tool on each line got 10 and the worst got 0, so every score depended on who else was on the sheet. Ostara pulled out but stayed in the arithmetic, and Lumenary won 7.8 to 7.3. With Ostara's column removed, Vantree leads 7.3 to 6.8. I do not suggest reopening 2021. But this choice may be read by Commission Staff, and it should not turn on a vendor that has left.

#### 6. How we will compare cost

We price one year of our own use, winter included, for each of five years, and average it. Hardware or compute, licenses, storage and vendor support are in. Our own time and the one-time move are out, as the charter says.

|                            | **Tri-River**                                              | **Kestrel**                                                                                                       | **Harborline**                        |
|----------------------------|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| What drives the bill       | One large purchase, then a yearly fee                      | Hours awake, by size                                                                                              | A fixed monthly capacity              |
| Quoted, a year             | \$110,172                                                  | \$43,448                                                                                                          | \$98,371                              |
| On paper for our use       | \$110,172                                                  | about \$102,000                                                                                                   | about \$98,400                        |
| Why they differ            | They do not. Second host and installation are in the quote | Screens keep the main warehouse awake about 10 hours a weekday, 11 in winter. Night load and wall board are extra | Storage grows a little                |
| What the trial will settle | Whether 24 cores are enough                                | Load time, winter second cluster, true cost of the board                                                          | Whether the quoted capacity is enough |

The paper figures are close together, so they should not sway anybody yet. The trial replaces the planning figures, and the workbook adds it up again.

We judge each platform at the size quoted. If Harborline's capacity falls short, doubling it from November to March would bring the bill to about \$138,960, just under the ceiling, but the trial does not let us test that. Doubling it all year would cost about \$196,500. We would tell you so and leave it out of the score.

#### 7. From results to a choice

1.  Any platform that misses a must-have is out.

2.  Each platform still in is scored on the ten lines in section 5.

3.  We compare them two at a time, line by line. On the four speed lines (phone screens, pack, design-day and everyday reports) a gap under 20 percent counts as no gap.

4.  The platform that comes out ahead of each of the others is the choice.

5.  A margin under half a point is a tie, and the lower five-year cost goes ahead. Half a point is roughly what test noise and a \$10,000 change in cost could move. The same goes if no platform beats both others.

Nothing in this plan changes after July 28 unless the committee votes to change it. Every run is kept, good or bad. A run is done over only if our network, power or script failed or a setting was wrong, and the reason is written down before anyone looks at the time.

#### 8. Calendar, and what we need from people

| **Week**        | **Tri-River (loaner)**                                                              | **Kestrel (21 days)**                        | **Harborline (30 days)**           |
|-----------------|-------------------------------------------------------------------------------------|----------------------------------------------|------------------------------------|
| July 24 to 31   | Mask the data, write the queries, get today's answers from our own server, rehearse | Permission letter goes July 28               | Read its online terms, then accept |
| August 3 to 7   |                                                                                     | Permission due by August 7                   | Load, then sittings 1 to 3         |
| August 10 to 14 | Arrives. Restore, then sittings 1 to 3                                              | Opens August 10. Load, then sittings 1 and 2 | Sittings 4 to 6                    |
| August 17 to 21 | Sittings 4 to 8. Wiped and returned August 21                                       | Sittings 3 to 5                              | Sitting 7                          |
| August 24 to 28 |                                                                                     | Sittings 6 to 8. Two spare days              | Sitting 8. Four spare days         |
| After           | Results paper to Janice September 4. Committee September 8. Decision September 15   |                                              |                                    |

The other runs fit in around the sittings, never more than two platforms on one day. The day-by-day version is in the workbook. The loaner is the tight one. It has no spare days. Tri-River's quote holds until October 27, so it is still good on decision day.

If something slips: a lost Tri-River sitting is made up the next day, morning and afternoon. The cloud trials have spare days. Kestrel has 32 credits in hand, enough to repeat one sitting and one January hour. If credits run short we drop the growth hour first and never a sitting.

| **Who** | **What we need**                                                                                                                       | **By**  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------|---------|
| Janice  | Send Kestrel the permission letter below, after our lawyer has read it                                                                 | July 28 |
| Michael | Room to restore a backup and hold about 670 GB of masked files. An internet line that can send it in two nights. The two SOC 2 reports | July 29 |
| Alexis  | Is 95 in 100 within ten seconds what you meant? Half an hour at an agent's desk with a stopwatch                                       | July 27 |
| Roy     | Is the same working day eight hours?                                                                                                   | July 31 |
| Janet   | Someone to agree the figures we check against                                                                                          | July 31 |

#### 9. The file for the rate case

Commission Staff may ask how we chose. The evaluation file will hold this plan as approved, the workbook, every raw time, settings screens, invoices and the results paper. Tri-River lets us share results with anyone. Harborline does too, if the method goes with them. Kestrel does not: clause 3.5 bars giving results to any third party without its written consent, and clause 3.4 makes its prices and security report confidential. We suggest this wording, for our lawyer to settle:

> "Kestrel consents to Boone Creek Gas Company giving the results of its tests of the Service, the test method, Kestrel's pricing and Kestrel's security reports to the Kentucky Public Service Commission, its Staff, and the parties to any proceeding before it. Boone Creek will ask for confidential treatment of pricing and security reports."

If it comes by August 7 we open on August 10. The last day that still leaves room for eight sittings is Monday, August 17, so we need it by Friday, August 14. Without it Kestrel is not tested, and we would tell you then.

#### What we assumed

- A January morning spreads across departments the way a spring morning does. No detail survives from last winter to check this.

- "Once the night's reads are in" means once the whole load is done. This is the stricter reading of Brandon's note.

- The night load still starts at 3:30 am.

- Drawing the phone screen adds little to the query time. We will time it on July 27, and add it to all three if it is more than half a second.

- Commission Staff is a third party under Kestrel's agreement.

- The loaner runs about 7 percent slower per core than the machine quoted. We will note it and not adjust for it.

## Warehouse\_Trial\_Workbook.xlsx

[Open the file](output/Warehouse_Trial_Workbook.xlsx) · Excel workbook, 94 KB

**Sheet: Start here**

| Warehouse trials, August 2026: workbook |   |   |
|---|---|---|
| Capital project 26-118. Goes with the evaluation plan for the July 28, 2026 committee meeting. No results have been entered. |   |   |
| What to do with it |   |   |
| Before August 3 | Work down the Schedule from Friday, July 24. Tick off every line of Settings for a platform before its first sitting. |   |
| Every trial day | Open Schedule for the day, then Run log for the run numbers. Queries run in the order on Order and values. |   |
| After each run | Type times into Timed results or Other results, and fill in the line in Run log. Yellow cells are for typing. Everything else works itself out. |   |
| Any time | Scorecard shows where each platform stands. A must-have reads Open until every figure it needs is in, then Pass. It turns to FAIL the moment one figure breaks the limit. |   |
| If something goes wrong | Keep the run. Write what happened in Run log before looking at the time. A run is done over only if our network, our power or our own script failed, or if it was started with the wrong settings. |   |
| Sheets |   |   |
| Sheet | What it holds | Who types in it |
| Scorecard | Must-haves, scores, totals, and the head-to-head that gives the choice | Nobody. It fills itself in. |
| Schedule | Day by day for all three platforms, July 24 to September 15 | Nobody |
| Queries | The 18 timed queries, the 3 long ones, the board and the load, with the reason for each, and what was left out | Nobody |
| Run log | All 48 runs, with times, people and notes | Dakota and Yuki, after every run |
| Timed results | Seconds for each query, two passes, eight sittings, three platforms | Dakota |
| Other results | January hour, growth hour, night load, long queries, control-room board, yes or no checks | Dakota and Yuki |
| Answer check | Whether the figures match today's, query by query | Yuki, with Janet's team |
| Upkeep | Hours a week to look after each platform | Michael's team and Yuki |
| Cost | Five-year cost of each platform on our own workload | Yuki |
| Weights | The points people sent in, the weights proposed, and totals under other weights | Nobody, once the committee has voted |
| Settings | How each platform is set up, to check before the first sitting | Yuki |
| Data and credits | Tables and years to load; how the Kestrel credits are spent | Yuki, each evening |
| January hour | How 66 requests became 200, and the request list the script plays | Nobody |
| Order and values | Query order for each pass, and the dates and accounts for each sitting | Nobody |
| Why 8 sittings | What the June pilot says about how often to run things | Nobody |
| Assumptions | What was assumed, who can confirm it, and what changed from the July 9 draft | Anyone who has an answer |
| Words used here |   |   |
| Sitting | One timed session: clear the platform's memory, run the 18 queries once, then run them again. About 85 minutes. |   |
| First pass, second pass | First pass is straight after memory is cleared. Second pass is the working-day speed, and is the one scored. Both are recorded. |   |
| January hour | One hour of requests as busy as 8 to 9 on our busiest recent winter morning, with the design-day run and the wall board going at the same time. |   |
| Seconds from the click | From the moment the request leaves our desk to the last row back. Waiting in line counts. |   |
| Did not finish | In Timed results type 1800. In Other results type 999 for minutes. Never leave it blank, or the platform gets away with it. |   |

**Sheet: Scorecard**

| Warehouse selection: scorecard |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laid out like the 2021 report tool scorecard. Nothing is typed here. Numbers arrive from the other sheets. |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Must-haves |   |   |   |   |   |   |   |   |   |   |   |
| Must-have | Limit | Asked for by | Tri-River | Kestrel | Harborline | Tri-River | Kestrel | Harborline |   |   |   |
| Control-room board keeps refreshing | No gap over 20 minutes | Roy |   |   |   | Open | Open | Open |   |   |   |
| Phone screens while a customer waits | 95 in 100 within 10 seconds, each January hour | Alexis |   |   |   | Open | Open | Open |   |   |   |
| Send-out pack in hand | 7:30, load starting 3:30 | Brandon |   |   |   | Open | Open | Open |   |   |   |
| Design-day run back | 10:00, started when the load is done | Brandon |   |   |   | Open | Open | Open |   |   |   |
| Figures agree with today's, twice | None different | Janet |   |   |   | Open | Open | Open |   |   |   |
| Single sign-on, row-level security, SOC 2 | All three shown | Michael | 0 | 0 | 0 | Open | Open | Open |   |   |   |
| Upkeep | 10 hours a week | Michael |   |   |   | Open | Open | Open |   |   |   |
| Cost | \$140,000 a year | Charter |   |   |   | Open | Open | Open |   |   |   |
| Results can go in the rate case file | Written permission | Charter |   |   |   | Open | Open | Open |   |   |   |
| Live on time, no winter changes | June 30, 2027 | Charter |   |   |   | Open | Open | Open |   |   |   |
| In or out |   |   |   |   |   | Still open | Still open | Still open |   |   |   |
| One FAIL and the platform is out, whatever its score. Open means figures are still missing. A platform can show FAIL before its trial is over. |   |   |   |   |   |   |   |   |   |   |   |
| Pack and design-day times use the slowest load with the slowest run, so a pass holds on a bad morning. |   |   |   |   |   |   |   |   |   |   |   |
| Step 2. Score |   |   |   |   |   |   |   |   |   |   |   |
| Scores run from 0 to 10 between two marks fixed before the trial. A platform's score does not depend on the other two. |   |   |   |   |   |   |   |   |   |   |   |
| Criterion | Unit | Weight % | Tri-River | Kestrel | Harborline | Tri-River score | Kestrel score | Harborline score | 0 points at | 10 points at | Scale |
| Cost a year, averaged over five years | dollars | 30 |   |   |   |   |   |   | 140000 | 70000 | Even |
| Phone screens in the January hour (95 in 100 beat this) | seconds | 20 |   |   |   |   |   |   | 10 | 2 | Speed |
| Upkeep by our own staff | hours a week | 15 |   |   |   |   |   |   | 10 | 2 | Even |
| Send-out pack ready, from the start of the night load | minutes | 8 |   |   |   |   |   |   | 240 | 60 | Speed |
| Design-day run | minutes | 7 |   |   |   |   |   |   | 120 | 15 | Speed |
| Record of how we got a number | 0-10 | 5 |   |   |   |   |   |   | 0 | 10 | As is |
| Everyday reports, typical time | seconds | 5 |   |   |   |   |   |   | 50 | 10 | Speed |
| Room to grow: phone screens within 10 seconds at 300 requests | % | 4 |   |   |   |   |   |   | 0.75 | 0.95 | Even |
| 36-month bill frequency done overnight, 6 to 6 | minutes | 4 |   |   |   |   |   |   | Not done | 12 hours or less | Done or not |
| Segment imbalance back the same working day | minutes | 2 |   |   |   |   |   |   | Not done | 8 hours or less | Done or not |
| Weighted total so far, out of 10 |   | 100 |   |   |   |   |   |   |   |   |   |
| Share of the weight that has a result |   |   |   |   |   | 0 | 0 | 0 |   |   |   |
| Rank, among platforms that are in |   |   |   |   |   | Not yet | Not yet | Not yet |   |   |   |
| Step 3. Head to head, two at a time |   |   |   |   |   |   |   |   |   |   |   |
| Points of margin, first platform minus second. On the four speed rows, if the two are within 20 percent of each other the margin is zero, which is the rule the committee set on July 1. |   |   |   |   |   |   |   |   |   |   |   |
| Criterion | Speed row? |   | Tri-River against Kestrel | Tri-River against Harborline | Kestrel against Harborline |   |   |   |   |   |   |
| Cost a year, averaged over five years |   |   |   |   |   |   |   |   |   |   |   |
| Phone screens in the January hour (95 in 100 beat this) | 20 percent rule |   |   |   |   |   |   |   |   |   |   |
| Upkeep by our own staff |   |   |   |   |   |   |   |   |   |   |   |
| Send-out pack ready, from the start of the night load | 20 percent rule |   |   |   |   |   |   |   |   |   |   |
| Design-day run | 20 percent rule |   |   |   |   |   |   |   |   |   |   |
| Record of how we got a number |   |   |   |   |   |   |   |   |   |   |   |
| Everyday reports, typical time | 20 percent rule |   |   |   |   |   |   |   |   |   |   |
| Room to grow: phone screens within 10 seconds at 300 requests |   |   |   |   |   |   |   |   |   |   |   |
| 36-month bill frequency done overnight, 6 to 6 |   |   |   |   |   |   |   |   |   |   |   |
| Segment imbalance back the same working day |   |   |   |   |   |   |   |   |   |   |   |
| Margin |   |   |   |   |   |   |   |   |   |   |   |
| Ahead |   |   | Not yet | Not yet | Not yet |   |   |   |   |   |   |
| What the rule says | Not yet. Must-haves still open. |   |   |   |   |   |   |   |   |   |   |
| A margin under half a point counts as a tie, and the lower five-year cost goes ahead. Half a point is about what test noise and a \$10,000 swing in cost could move between them. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Day by day, all three platforms |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Morning runs start at 9:00 and afternoon runs at 1:00. Dakota runs the sittings and Yuki runs the rest, so each half-day has one of each at most. |   |   |   |   |   |   |   |   |   |
| Date | Day | Tri-River, morning | Tri-River, afternoon | Kestrel, morning | Kestrel, afternoon | Harborline, morning | Harborline, afternoon | Also that day | Kestrel credits left, planned |
| 2026-07-24 | Fri |   |   |   |   |   |   | Work that touches no vendor starts: cut the trial data from a backup, put made-up values over the customer fields, write the 18 and 3 queries for each platform. |   |
| 2026-07-27 | Mon |   |   |   |   |   |   | Desk check with Alexis's team: stopwatch the two phone screens, so we know what the desktop adds to the query time. |   |
| 2026-07-28 | Tue |   |   |   |   |   |   | Committee votes on the plan. Permission letter goes to Kestrel the same day. |   |
| 2026-07-29 | Wed |   |   |   |   |   |   | Harborline: read online terms version 14, then accept. Ask its three questions (see Settings). |   |
| 2026-07-30 | Thu |   |   |   |   |   |   | Rehearse the January hour script on our own server after 6 pm. |   |
| 2026-07-31 | Fri |   |   |   |   |   |   | Go or no-go: masked data scanned, queries written, today's answers saved for the 18. |   |
| 2026-08-01 | Sat |   |   |   |   |   |   | Weekend: Q31, Q37 and Q44 run on our own server with the 30-minute stop lifted for our sign-on, to get the answers to check against. Q37 is also built from 36 runs of Q38. |   |
| 2026-08-03 | Mon |   |   |   |   | Open, start load (12.2 hours) | Load | Harborline switched on. Board script on once its tables are in. |   |
| 2026-08-04 | Tue |   |   |   |   | Finish load | Checks | Finish load. Row counts and totals against our own. Settings sheet, Harborline. |   |
| 2026-08-05 | Wed |   |   |   |   | Sitting 1 | L1: Long queries: Q31, Q37, Q44 | From today the board script runs on Harborline day and night through August 28. |   |
| 2026-08-06 | Thu |   |   |   |   | J1: January hour, 200 requests | Sitting 2 | Harborline night load also runs at 3:30 am. |   |
| 2026-08-07 | Fri |   |   |   |   | Sitting 3 | N1: Night load with queries running, then the pack |   |   |
| 2026-08-10 | Mon | Rack and cable | Restore backup | Open, start load (11.2 hours) | Load | J2: January hour, 200 requests | Sitting 4 | Kestrel opened if permission is in hand. Loaner arrives. Harborline night load also runs at 3:30 am. | 311.247 |
| 2026-08-11 | Tue | Rebuild indexes | Trim to the trial data, put in the masked tables | Finish load | Checks | Sitting 5 | L2: Long queries: Q31, Q37, Q44 | Settings sheet, Kestrel. Load should be done by evening. | 311.247 |
| 2026-08-12 | Wed | Sitting 1 | N1: Night load with queries running, then the pack | L1: Long queries: Q31, Q37, Q44 | Sitting 1 |   |   | Settings sheet, Tri-River, before 9:00. Board script on for Tri-River and Kestrel from today. | 289.273 |
| 2026-08-13 | Thu | J1: January hour, 200 requests | Sitting 2 | Sitting 2 | J1: January hour, 200 requests |   |   |   | 255.3 |
| 2026-08-14 | Fri | Sitting 3 | L1: Long queries: Q31, Q37, Q44 |   |   | N2: Night load with queries running, then the pack | Sitting 6 | Last day for Kestrel's permission to arrive and still leave time for a fair test. | 252.66 |
| 2026-08-15 | Sat |   |   |   |   |   |   | Weekend. Board scripts keep running on all three. Read the monitor once a day. | 250.02 |
| 2026-08-17 | Mon | J2: January hour, 200 requests | Sitting 4 | Sitting 3 | N1: Night load with queries running, then the pack |   |   | Last day Kestrel can be opened. If it opens today, use the late-start dates under the table. | 209.407 |
| 2026-08-18 | Tue | Sitting 5 | N2: Night load with queries running, then the pack | J2: January hour, 200 requests | Sitting 4 |   |   |   | 175.433 |
| 2026-08-19 | Wed | J3: January hour, 200 requests | Sitting 6 |   |   | Sitting 7 | J3: January hour, 200 requests | Harborline night load also runs at 3:30 am. | 172.793 |
| 2026-08-20 | Thu | G: Growth hour, 300 requests | Sitting 7 | Sitting 5 | L2: Long queries: Q31, Q37, Q44 | Spare | Spare | Copy all loaner results and logs off the machine tonight. | 150.82 |
| 2026-08-21 | Fri | Sitting 8, then L2: Long queries: Q31, Q37, Q44 | Wipe drives, hand back |   |   | Spare | Spare | L2 starts at 10:45. Copy results, then wipe the drives from 1:00. Loaner collected at end of day. | 148.18 |
| 2026-08-22 | Sat |   |   |   |   |   |   | Weekend. Board scripts keep running on Kestrel and Harborline. | 145.54 |
| 2026-08-24 | Mon |   |   | N2: Night load with queries running, then the pack | Sitting 6 | Spare | Spare |   | 104.927 |
| 2026-08-25 | Tue |   |   | Sitting 7 | J3: January hour, 200 requests | Spare | Spare |   | 70.9533 |
| 2026-08-26 | Wed |   |   | Spare | Spare | G: Growth hour, 300 requests | Sitting 8 | Harborline night load also runs at 3:30 am. Kestrel spare day. | 68.3133 |
| 2026-08-27 | Thu |   |   | G: Growth hour, 300 requests | Sitting 8 | Spare | Spare |   | 34.34 |
| 2026-08-28 | Fri |   |   | Spare | Spare | Spare | Spare | Spare day for both cloud platforms. Export every log and bill. Trials end. | 31.7 |
| 2026-08-31 | Mon |   |   |   |   |   |   | Finish Answer check, Upkeep and Cost. Kestrel's 21 days ended August 30. Close Harborline. |   |
| 2026-09-02 | Wed |   |   |   |   |   |   | Draft results paper. Someone who did not run the tests retypes ten results from the raw logs. |   |
| 2026-09-04 | Fri |   |   |   |   |   |   | Results paper to Janice. |   |
| 2026-09-07 | Mon |   |   |   |   |   |   | Labor Day. |   |
| 2026-09-08 | Tue |   |   |   |   |   |   | Results to the committee. |   |
| 2026-09-15 | Tue |   |   |   |   |   |   | Decision. Tri-River's quotation runs to October 27. |   |
| Purple is a timed sitting, green is one of the other runs, orange is setting up or packing up. At most two platforms a day have runs on them. |   |   |   |   |   |   |   |   |   |
| Harborline: start a sitting only when its Capacity page shows under 10 minutes carried forward. If it shows more, move the sitting to a spare day and say so in Run log. |   |   |   |   |   |   |   |   |   |
| Late start for Kestrel: opened Monday, August 17, load 17 and 18, sittings on August 19, 20, 21, 24, 25, 26, 27 and 28, same order of runs, no spare days. Any later and eight sittings do not fit before August 28. |   |   |   |   |   |   |   |   |   |
| The loaner has no spare days. If a Tri-River sitting is lost, run two that day or the next, morning and afternoon, with memory cleared in between, and note it. |   |   |   |   |   |   |   |   |   |

**Sheet: Queries**

| The queries we are timing, and why those |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts and times are from our own log, April 6 to June 28, 2026. Seconds are the middle value for finished runs in the spring, when the server is at its best. |   |   |   |   |   |   |   |
| Timed in every sitting: 18 queries |   |   |   |   |   |   |   |
| No. | Name | Department | Times asked for | Seconds, spring | Months read | Why it is in | What gets checked or scored |
| Q02 | Account lookup | Customer Service | 2061 | 1.9 | 13 | Alexis's first screen. Most-run request in the log. Must-have: 10 seconds. | Phone must-have and score. Everyday reports score. Answers checked. |
| Q03 | High-bill comparison, one account | Customer Service | 975 | 9.2 | 25 | Alexis's second screen. 25 months of hourly reads for one account. Must-have: 10 seconds. | Phone must-have and score. Everyday reports score. Answers checked. |
| Q05 | Usage letter for customer | Customer Service | 295 | 16.2 | 13 | Asked for in winter. Same hourly reads, and the result is printed. | Everyday reports score. Answers checked. |
| Q12 | Morning send-out pack | Gas Supply | 172 | 207.8 | 14 | Brandon's pack. Must-have: in hand by 7:30. | Pack must-have and score. Everyday reports score. Answers checked. |
| Q13 | Hourly load by city gate | Gas Supply | 304 | 73.2 | 3 | Gas Supply's most-run page. Joins gate flows to meter reads. | Everyday reports score. Answers checked. |
| Q14 | Nomination against actual | Gas Supply | 245 | 25.8 | 2 | Quick nomination page, open at the same time of day as the pack. | Everyday reports score. Answers checked. |
| Q15 | Degree-day use per customer | Gas Supply | 185 | 143 | 25 | Winter report, 25 months of hourly reads against weather. | Everyday reports score. Answers checked. |
| Q21 | Open work orders by crew | Field Operations | 1014 | 5.3 | 3 | Field Operations' most-run page. Small and quick, so it shows the cost of starting up. | Everyday reports score. Answers checked. |
| Q23 | Low-pressure events | Field Operations | 309 | 109.1 | 1 | Heavy read of pressure history. Third-largest user of our server's time. | Everyday reports score. Answers checked. |
| Q24 | Meter not reading, 3 days | Field Operations | 326 | 56.7 | 1 | Run every working morning against the newest reads. | Everyday reports score. Answers checked. |
| Q27 | Regulator station trend | Field Operations | 268 | 139.8 | 13 | 13 months of station history. Second-largest user of our server's time. | Everyday reports score. Answers checked. |
| Q33 | Weather-normal sales | Rates &amp; Regulatory | 148 | 176.6 | 36 | Reads the daily summary, 36 months. A different kind of table from the rest. | Everyday reports score. Answers checked. |
| Q36 | Lost and unaccounted-for gas | Rates &amp; Regulatory | 70 | 256.9 | 14 | Joins pressure history, meter reads and billing over 14 months. Hard on any platform. | Everyday reports score. Answers checked. |
| Q38 | Bill frequency by block, single month | Rates &amp; Regulatory | 185 | 348.3 | 1 | Largest user of our server's time. Today's workaround for Q37. | Everyday reports score. Answers checked. |
| Q41 | Month-end revenue tie-out | Finance | 215 | 94.7 | 2 | Revenue tie-out. Answers checked to the cent. | Everyday reports score. Answers checked. |
| Q42 | Receivables aging | Finance | 425 | 35.6 | 12 | Finance's most-run report that reaches the server without a saved copy. | Everyday reports score. Answers checked. |
| Q43 | Unbilled revenue estimate | Finance | 104 | 251.4 | 2 | Month-end estimate from hourly reads. Slowest finance report. | Everyday reports score. Answers checked. |
| Q46 | Budget against actual | Finance | 676 | 9.5 | 24 | Budget page. Small, and often open during the morning rush. | Everyday reports score. Answers checked. |
| Timed on their own: 3 long queries that have not finished here |   |   |   |   |   |   |   |
| No. | Name | Department | Times asked for | Seconds, spring | Months read | Why it is in | What gets checked or scored |
| Q31 | Design-day regression, five heating seasons | Gas Supply | 7 | Stopped at 1,800 | 60 | Brandon's design-day run. Must-have: back by 10:00. | Design-day must-have and score. Also runs inside every January hour. |
| Q37 | Bill frequency by block, 36 months | Rates &amp; Regulatory | 16 | Stopped at 1,800 | 36 | Janet's 36-month bill frequency in one piece. | Overnight, 12 hours. Scored. |
| Q44 | Pressure and use imbalance by pipe segment | Field Operations | 16 | Stopped at 1,800 | 13 | Roy's pipe segment imbalance. | Same working day, 8 hours. Scored. |
| Running in the background |   |   |   |   |   |   |   |
| No. | Name | Department | Times asked for | Seconds, spring | Months read | Why it is in | What gets checked or scored |
| Q01 | Control room wall board | Wall board | 12096 | 1.9 |   | Every 10 minutes, day and night. It also decides whether a platform billed by the second ever gets to sleep. | Board must-have: never more than 20 minutes between good refreshes. |
| Q51-54 | Night load: meter reads, SCADA, billing and payments, summaries | Nightly load | 336 | 119 minutes a night in spring, 213 in January and February |   | Nothing else in the morning can start until it is done. Played with one night's files made up to winter size, 2.3 million meter reads. | Part of the pack and design-day must-haves. |
| How they were picked |   |   |   |   |   |   |   |
| Every query behind a must-have or a committee member's request is in, however rarely it runs. After that come each department's busiest queries and the ones that use most of our server's time. The 21 together are 63% of what people ask for and 73% of the server time they use. |   |   |   |   |   |   |   |
| We did not take the 15 most-run. That list leaves out the send-out pack and all three long queries, and covers only 28% of the server time people use. The log runs April to June, so it counts winter work at its quietest. |   |   |   |   |   |   |   |
| All ten queries from the June pilot are in the 18, so the pilot gives us today's speed for those on a like basis. |   |   |   |   |   |   |   |
| Left out, and why |   |   |   |   |   |   |   |
| No. | Name | Department | Times asked for | Seconds, spring | Months read | Why it is out |   |
| Q04 | Payment arrangement history | Customer Service | 583 | 3.7 | 24 | Like Q02, reads the same tables. Its share of the January hour is given to Q02. |   |
| Q06 | Agent queue and handle time board | Customer Service | 900 | 6.6 | 1 | Needs the call table, which names customers. Served from a saved copy a quarter of the time. |   |
| Q07 | Budget billing true-up list | Customer Service | 130 | 116 | 12 | August and September list. Reads the same tables as Q42 and Q33. |   |
| Q08 | Disconnect eligibility list | Customer Service | 171 | 75.3 | 6 | Reads the same tables as Q42. |   |
| Q09 | Call transcript keyword search | Customer Service | 93 | 154.9 | 3 | Searches call transcripts, which name customers and cannot leave. |   |
| Q10 | Landlord and tenant turn-on list | Customer Service | 126 | 25.3 | 3 | Short seasonal list. |   |
| Q16 | Storage withdrawal plan | Gas Supply | 83 | 55.3 | 14 | Small winter report. Q14 reads much the same. |   |
| Q17 | Transport customer imbalance | Gas Supply | 153 | 76 | 2 | Like Q13 and Q15 over fewer months. |   |
| Q18 | Interruptible customer call list | Gas Supply | 67 | 44.2 | 2 | Like Q15 over two months. |   |
| Q22 | Leak survey progress | Field Operations | 526 | 12.6 | 15 | Like Q21. Served from a saved copy a fifth of the time. |   |
| Q25 | Locate tickets and dig-ins | Field Operations | 306 | 7.5 | 12 | Like Q21. |   |
| Q26 | Truck idle and route report | Field Operations | 69 | 246.6 | 3 | Needs 520 GB of truck positions for 69 runs in 12 weeks. With it the Kestrel trial's data limit would be broken. |   |
| Q28 | Crew overtime by week | Field Operations | 121 | 10.5 | 12 | Small, rare. |   |
| Q32 | Revenue by rate class | Rates &amp; Regulatory | 242 | 38.7 | 24 | Like Q42 and Q41. |   |
| Q34 | Gas cost adjustment support | Rates &amp; Regulatory | 118 | 75.7 | 14 | Quarterly. |   |
| Q35 | Customer count by county and class | Rates &amp; Regulatory | 201 | 13.2 | 60 | Small count. |   |
| Q45 | Capital spend by project | Finance | 414 | 6.5 | 24 | Like Q46. |   |
| Q47 | Uncollectible forecast | Finance | 73 | 106.8 | 36 | Like Q42 over more months. |   |
| Q48 | Vendor spend | Finance | 176 | 5.7 | 12 | Small, one table. |   |
| Q49 | Analyst ad hoc, hourly reads | Rates &amp; Regulatory | 148 | 190.6 | 14 | Text changes every time, so two platforms would not be running the same thing. |   |

**Sheet: Run log**

| Run log: 48 runs, 16 on each platform |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for every run, good or bad. Write the note before you look at the time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Platform | Date | Start | What | Values | Order | Minutes planned | Kestrel credits planned | Done (Y) | Started | Finished | Run by | Carried forward (min) or credits left | What happened |
| HA-S1 | Harborline | 2026-08-05 | 9:00 am | Sitting 1: clear memory, 18 queries twice | Set 1 | S1 | 85 |   |   |   |   |   |   |   |
| HA-L1 | Harborline | 2026-08-05 | 1:00 pm | L1: Long queries: Q31, Q37, Q44 | Fixed |   | 60 |   |   |   |   |   |   |   |
| HA-J1 | Harborline | 2026-08-06 | 9:00 am | J1: January hour, 200 requests | J1 |   | 75 |   |   |   |   |   |   |   |
| HA-S2 | Harborline | 2026-08-06 | 1:00 pm | Sitting 2: clear memory, 18 queries twice | Set 2 | S2 | 85 |   |   |   |   |   |   |   |
| HA-S3 | Harborline | 2026-08-07 | 9:00 am | Sitting 3: clear memory, 18 queries twice | Set 3 | S3 | 85 |   |   |   |   |   |   |   |
| HA-N1 | Harborline | 2026-08-07 | 1:00 pm | N1: Night load with queries running, then the pack | Fixed |   | 120 |   |   |   |   |   |   |   |
| HA-J2 | Harborline | 2026-08-10 | 9:00 am | J2: January hour, 200 requests | J2 |   | 75 |   |   |   |   |   |   |   |
| HA-S4 | Harborline | 2026-08-10 | 1:00 pm | Sitting 4: clear memory, 18 queries twice | Set 4 | S4 | 85 |   |   |   |   |   |   |   |
| HA-S5 | Harborline | 2026-08-11 | 9:00 am | Sitting 5: clear memory, 18 queries twice | Set 5 | S5 | 85 |   |   |   |   |   |   |   |
| HA-L2 | Harborline | 2026-08-11 | 1:00 pm | L2: Long queries: Q31, Q37, Q44 | Fixed |   | 60 |   |   |   |   |   |   |   |
| TR-S1 | Tri-River | 2026-08-12 | 9:00 am | Sitting 1: clear memory, 18 queries twice | Set 1 | S1 | 85 |   |   |   |   |   |   |   |
| TR-N1 | Tri-River | 2026-08-12 | 1:00 pm | N1: Night load with queries running, then the pack | Fixed |   | 120 |   |   |   |   |   |   |   |
| KW-L1 | Kestrel | 2026-08-12 | 9:00 am | L1: Long queries: Q31, Q37, Q44 | Fixed |   | 60 | 8 |   |   |   |   |   |   |
| KW-S1 | Kestrel | 2026-08-12 | 1:00 pm | Sitting 1: clear memory, 18 queries twice | Set 1 | S1 | 85 | 11.3333 |   |   |   |   |   |   |
| TR-J1 | Tri-River | 2026-08-13 | 9:00 am | J1: January hour, 200 requests | J1 |   | 75 |   |   |   |   |   |   |   |
| TR-S2 | Tri-River | 2026-08-13 | 1:00 pm | Sitting 2: clear memory, 18 queries twice | Set 2 | S2 | 85 |   |   |   |   |   |   |   |
| KW-S2 | Kestrel | 2026-08-13 | 9:00 am | Sitting 2: clear memory, 18 queries twice | Set 2 | S2 | 85 | 11.3333 |   |   |   |   |   |   |
| KW-J1 | Kestrel | 2026-08-13 | 1:00 pm | J1: January hour, 200 requests | J1 |   | 75 | 20 |   |   |   |   |   |   |
| TR-S3 | Tri-River | 2026-08-14 | 9:00 am | Sitting 3: clear memory, 18 queries twice | Set 3 | S3 | 85 |   |   |   |   |   |   |   |
| TR-L1 | Tri-River | 2026-08-14 | 1:00 pm | L1: Long queries: Q31, Q37, Q44 | Fixed |   | 60 |   |   |   |   |   |   |   |
| HA-N2 | Harborline | 2026-08-14 | 9:00 am | N2: Night load with queries running, then the pack | Fixed |   | 120 |   |   |   |   |   |   |   |
| HA-S6 | Harborline | 2026-08-14 | 1:00 pm | Sitting 6: clear memory, 18 queries twice | Set 6 | S6 | 85 |   |   |   |   |   |   |   |
| TR-J2 | Tri-River | 2026-08-17 | 9:00 am | J2: January hour, 200 requests | J2 |   | 75 |   |   |   |   |   |   |   |
| TR-S4 | Tri-River | 2026-08-17 | 1:00 pm | Sitting 4: clear memory, 18 queries twice | Set 4 | S4 | 85 |   |   |   |   |   |   |   |
| KW-S3 | Kestrel | 2026-08-17 | 9:00 am | Sitting 3: clear memory, 18 queries twice | Set 3 | S3 | 85 | 11.3333 |   |   |   |   |   |   |
| KW-N1 | Kestrel | 2026-08-17 | 1:00 pm | N1: Night load with queries running, then the pack | Fixed |   | 120 | 24 |   |   |   |   |   |   |
| TR-S5 | Tri-River | 2026-08-18 | 9:00 am | Sitting 5: clear memory, 18 queries twice | Set 5 | S5 | 85 |   |   |   |   |   |   |   |
| TR-N2 | Tri-River | 2026-08-18 | 1:00 pm | N2: Night load with queries running, then the pack | Fixed |   | 120 |   |   |   |   |   |   |   |
| KW-J2 | Kestrel | 2026-08-18 | 9:00 am | J2: January hour, 200 requests | J2 |   | 75 | 20 |   |   |   |   |   |   |
| KW-S4 | Kestrel | 2026-08-18 | 1:00 pm | Sitting 4: clear memory, 18 queries twice | Set 4 | S4 | 85 | 11.3333 |   |   |   |   |   |   |
| TR-J3 | Tri-River | 2026-08-19 | 9:00 am | J3: January hour, 200 requests | J3 |   | 75 |   |   |   |   |   |   |   |
| TR-S6 | Tri-River | 2026-08-19 | 1:00 pm | Sitting 6: clear memory, 18 queries twice | Set 6 | S6 | 85 |   |   |   |   |   |   |   |
| HA-S7 | Harborline | 2026-08-19 | 9:00 am | Sitting 7: clear memory, 18 queries twice | Set 7 | S7 | 85 |   |   |   |   |   |   |   |
| HA-J3 | Harborline | 2026-08-19 | 1:00 pm | J3: January hour, 200 requests | J3 |   | 75 |   |   |   |   |   |   |   |
| TR-G | Tri-River | 2026-08-20 | 9:00 am | G: Growth hour, 300 requests | G |   | 75 |   |   |   |   |   |   |   |
| TR-S7 | Tri-River | 2026-08-20 | 1:00 pm | Sitting 7: clear memory, 18 queries twice | Set 7 | S7 | 85 |   |   |   |   |   |   |   |
| KW-S5 | Kestrel | 2026-08-20 | 9:00 am | Sitting 5: clear memory, 18 queries twice | Set 5 | S5 | 85 | 11.3333 |   |   |   |   |   |   |
| KW-L2 | Kestrel | 2026-08-20 | 1:00 pm | L2: Long queries: Q31, Q37, Q44 | Fixed |   | 60 | 8 |   |   |   |   |   |   |
| TR-S8 | Tri-River | 2026-08-21 | 9:00 am | Sitting 8: clear memory, 18 queries twice | Set 8 | S8 | 85 |   |   |   |   |   |   |   |
| TR-L2 | Tri-River | 2026-08-21 | 10:45 am | L2: Long queries: Q31, Q37, Q44 | Fixed |   | 60 |   |   |   |   |   |   |   |
| KW-N2 | Kestrel | 2026-08-24 | 9:00 am | N2: Night load with queries running, then the pack | Fixed |   | 120 | 24 |   |   |   |   |   |   |
| KW-S6 | Kestrel | 2026-08-24 | 1:00 pm | Sitting 6: clear memory, 18 queries twice | Set 6 | S6 | 85 | 11.3333 |   |   |   |   |   |   |
| KW-S7 | Kestrel | 2026-08-25 | 9:00 am | Sitting 7: clear memory, 18 queries twice | Set 7 | S7 | 85 | 11.3333 |   |   |   |   |   |   |
| KW-J3 | Kestrel | 2026-08-25 | 1:00 pm | J3: January hour, 200 requests | J3 |   | 75 | 20 |   |   |   |   |   |   |
| HA-G | Harborline | 2026-08-26 | 9:00 am | G: Growth hour, 300 requests | G |   | 75 |   |   |   |   |   |   |   |
| HA-S8 | Harborline | 2026-08-26 | 1:00 pm | Sitting 8: clear memory, 18 queries twice | Set 8 | S8 | 85 |   |   |   |   |   |   |   |
| KW-G | Kestrel | 2026-08-27 | 9:00 am | G: Growth hour, 300 requests | G |   | 75 | 20 |   |   |   |   |   |   |
| KW-S8 | Kestrel | 2026-08-27 | 1:00 pm | Sitting 8: clear memory, 18 queries twice | Set 8 | S8 | 85 | 11.3333 |   |   |   |   |   |   |
|   |   |   |   | Runs done |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Tri-River | 0 of 16 |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Kestrel | 0 of 16 |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Harborline | 0 of 16 |   |   |   |   |   |   |   |   |   |

**Sheet: Timed results**

| Timed results: seconds from the click, 18 queries, 8 sittings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type seconds in the yellow cells. Did not finish in 30 minutes: type 1800. First pass is after memory is cleared. Second pass is the one scored. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where it stands |   |   | Sittings complete | Typical second pass | Typical first pass | Sitting to sitting spread |   | Pair |   |   | Slower is slower by | At least | At most | Same, by the July 1 rule? |   |
| Tri-River |   |   | 0 |   |   |   |   | Tri-River and Kestrel |   |   |   |   |   |   |   |
| Kestrel |   |   | 0 |   |   |   |   | Tri-River and Harborline |   |   |   |   |   |   |   |
| Harborline |   |   | 0 |   |   |   |   | Kestrel and Harborline |   |   |   |   |   |   |   |
| Typical time is the geometric mean: every query counts the same, so a three-minute report cannot drown out a two-second screen. "At least" and "At most" are the 95 percent range. "At least" below zero means the order itself is not settled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| After the fourth sitting, look at the spread. June on our own server was 13 percent. If a platform is well above that, its figures are less sure than the plan expects, and the results paper must say so. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Platform | No. | Query | Pass 1, S1 | Pass 1, S2 | Pass 1, S3 | Pass 1, S4 | Pass 1, S5 | Pass 1, S6 | Pass 1, S7 | Pass 1, S8 | Pass 2, S1 | Pass 2, S2 | Pass 2, S3 | Pass 2, S4 | Pass 2, S5 |
| Tri-River | Q02 | Account lookup |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q03 | High-bill comparison, one account |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q05 | Usage letter for customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q12 | Morning send-out pack |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q13 | Hourly load by city gate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q14 | Nomination against actual |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q15 | Degree-day use per customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q21 | Open work orders by crew |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q23 | Low-pressure events |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q24 | Meter not reading, 3 days |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q27 | Regulator station trend |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q33 | Weather-normal sales |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q36 | Lost and unaccounted-for gas |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q38 | Bill frequency by block, single month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q41 | Month-end revenue tie-out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q42 | Receivables aging |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q43 | Unbilled revenue estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Q46 | Budget against actual |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Typical time for the sitting (shows when all 18 are in) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Used for the spread |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Platform | No. | Query | Pass 1, S1 | Pass 1, S2 | Pass 1, S3 | Pass 1, S4 | Pass 1, S5 | Pass 1, S6 | Pass 1, S7 | Pass 1, S8 | Pass 2, S1 | Pass 2, S2 | Pass 2, S3 | Pass 2, S4 | Pass 2, S5 |
| Kestrel | Q02 | Account lookup |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q03 | High-bill comparison, one account |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q05 | Usage letter for customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q12 | Morning send-out pack |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q13 | Hourly load by city gate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q14 | Nomination against actual |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q15 | Degree-day use per customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q21 | Open work orders by crew |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q23 | Low-pressure events |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q24 | Meter not reading, 3 days |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q27 | Regulator station trend |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q33 | Weather-normal sales |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q36 | Lost and unaccounted-for gas |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q38 | Bill frequency by block, single month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q41 | Month-end revenue tie-out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q42 | Receivables aging |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q43 | Unbilled revenue estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel | Q46 | Budget against actual |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Typical time for the sitting (shows when all 18 are in) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Used for the spread |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Platform | No. | Query | Pass 1, S1 | Pass 1, S2 | Pass 1, S3 | Pass 1, S4 | Pass 1, S5 | Pass 1, S6 | Pass 1, S7 | Pass 1, S8 | Pass 2, S1 | Pass 2, S2 | Pass 2, S3 | Pass 2, S4 | Pass 2, S5 |
| Harborline | Q02 | Account lookup |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q03 | High-bill comparison, one account |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q05 | Usage letter for customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q12 | Morning send-out pack |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q13 | Hourly load by city gate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q14 | Nomination against actual |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q15 | Degree-day use per customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q21 | Open work orders by crew |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline | Q23 | Low-pressure events |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (11 more rows and more columns in the original file)

**Sheet: Other results**

| Other results |   |   |   |   |   |
|---|---|---|---|---|---|
| Type in the yellow cells. Grey cells do not apply. Did not finish: type 999 minutes. |   |   |   |   |   |
| Line | What | Unit | Tri-River | Kestrel | Harborline |
| J1: January hour, 200 requests |   |   |   |   |   |
| 1 | Phone screens sent (Q02 and Q03) | count | 103 | 103 | 103 |
| 2 | Phone screens over 10 seconds, or that failed or were refused | count |   |   |   |
| 3 | Phone screens back within 10 seconds | % |   |   |   |
| 4 | Phone screens: time that 95 in 100 beat | seconds |   |   |   |
| 5 | Send-out pack, slowest of the six | minutes |   |   |   |
| 6 | Design-day run (Q31) | minutes |   |   |   |
| 7 | Harborline only: highest carried-forward capacity | minutes |   |   |   |
| 8 | Kestrel only: minutes the second cluster was on | minutes |   |   |   |
| J2: January hour, 200 requests |   |   |   |   |   |
| 9 | Phone screens sent (Q02 and Q03) | count | 103 | 103 | 103 |
| 10 | Phone screens over 10 seconds, or that failed or were refused | count |   |   |   |
| 11 | Phone screens back within 10 seconds | % |   |   |   |
| 12 | Phone screens: time that 95 in 100 beat | seconds |   |   |   |
| 13 | Send-out pack, slowest of the six | minutes |   |   |   |
| 14 | Design-day run (Q31) | minutes |   |   |   |
| 15 | Harborline only: highest carried-forward capacity | minutes |   |   |   |
| 16 | Kestrel only: minutes the second cluster was on | minutes |   |   |   |
| J3: January hour, 200 requests |   |   |   |   |   |
| 17 | Phone screens sent (Q02 and Q03) | count | 103 | 103 | 103 |
| 18 | Phone screens over 10 seconds, or that failed or were refused | count |   |   |   |
| 19 | Phone screens back within 10 seconds | % |   |   |   |
| 20 | Phone screens: time that 95 in 100 beat | seconds |   |   |   |
| 21 | Send-out pack, slowest of the six | minutes |   |   |   |
| 22 | Design-day run (Q31) | minutes |   |   |   |
| 23 | Harborline only: highest carried-forward capacity | minutes |   |   |   |
| 24 | Kestrel only: minutes the second cluster was on | minutes |   |   |   |
| G: growth hour, 300 requests |   |   |   |   |   |
| 25 | Phone screens sent (Q02 and Q03) | count | 155 | 155 | 155 |
| 26 | Phone screens over 10 seconds, or that failed or were refused | count |   |   |   |
| 27 | Phone screens back within 10 seconds | % |   |   |   |
| N1: full night load with queries running, then the pack |   |   |   |   |   |
| 28 | Night load, first file to last summary | minutes |   |   |   |
| 29 | Send-out pack, started when the load finished | minutes |   |   |   |
| N2: full night load with queries running, then the pack |   |   |   |   |   |
| 30 | Night load, first file to last summary | minutes |   |   |   |
| 31 | Send-out pack, started when the load finished | minutes |   |   |   |
| L1: long queries, one at a time |   |   |   |   |   |
| 32 | Q31 Design-day regression, five seasons | minutes |   |   |   |
| 33 | Q37 Bill frequency, 36 months | minutes |   |   |   |
| 34 | Q44 Imbalance by pipe segment | minutes |   |   |   |
| L2: long queries, one at a time |   |   |   |   |   |
| 35 | Q31 Design-day regression, five seasons | minutes |   |   |   |
| 36 | Q37 Bill frequency, 36 months | minutes |   |   |   |
| 37 | Q44 Imbalance by pipe segment | minutes |   |   |   |
| Control-room board (Q01), whole trial, nights and weekends included |   |   |   |   |   |
| 38 | Longest gap between two good refreshes | minutes |   |   |   |
| 39 | Refreshes that failed or were refused | count |   |   |   |
| Yes or no checks |   |   |   |   |   |
| 40 | Single sign-on works with our own sign-ons, tried with a test user | Yes / No |   |   |   |
| 41 | Row-level security works: two test users run Q02 and Q42 and each sees only the rows allowed | Yes / No |   |   |   |
| 42 | Current SOC 2 Type II report read by Michael (Tri-River stays in our building, so Not needed) | Yes / No / Not needed |   |   |   |
| 43 | We may give the results to Commission Staff and parties to the rate case, in writing | Yes / No |   |   |   |
| 44 | Written plan shows it live by June 30, 2027 with no production change November 1 to March 31 | Yes / No |   |   |   |
| Record of how we got a number, 0, 1 or 2 points each (0 = cannot, 1 = with work, 2 = built in) |   |   |   |   |   |
| 45 | Shows who ran a query, when, and its full text | 0-2 |   |   |   |
| 46 | Keeps that history at least 13 months, or exports it to us | 0-2 |   |   |   |

… (15 more rows in the original file)

**Sheet: Answer check**

| Answer check: how many figures do not match today's |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Type the number of figures that differ from our own server on the same data. Zero is a pass. Revenue to the cent, volume to the hundredth of an Mcf, counts exactly. |   |   |   |   |   |   |   |   |
| No. | Query | Today's answer comes from | Tri-River, first | Tri-River, again | Kestrel, first | Kestrel, again | Harborline, first | Harborline, again |
| Q02 | Account lookup | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q03 | High-bill comparison, one account | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q05 | Usage letter for customer | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q12 | Morning send-out pack | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q13 | Hourly load by city gate | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q14 | Nomination against actual | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q15 | Degree-day use per customer | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q21 | Open work orders by crew | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q23 | Low-pressure events | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q24 | Meter not reading, 3 days | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q27 | Regulator station trend | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q33 | Weather-normal sales | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q36 | Lost and unaccounted-for gas | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q38 | Bill frequency by block, single month | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q41 | Month-end revenue tie-out | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q42 | Receivables aging | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q43 | Unbilled revenue estimate | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q46 | Budget against actual | Our server, same masked data, set 1 and set 8 |   |   |   |   |   |   |
| Q31 | Design-day regression, five heating seasons | Our server, weekend of August 1, 30-minute stop lifted |   |   |   |   |   |   |
| Q37 | Bill frequency by block, 36 months | 36 runs of Q38 joined up, and our server overnight August 1 |   |   |   |   |   |   |
| Q44 | Pressure and use imbalance by pipe segment | Our server, weekend of August 1, 30-minute stop lifted |   |   |   |   |   |   |
|   | Figures that do not match |   |   | 0 of 42 |   | 0 of 42 |   | 0 of 42 |
| First: the saved output of sitting 1, first pass (long queries: run L1). Again: sitting 8, second pass (long queries: run L2). Together they show the same answer twice and the same answer as today. |   |   |   |   |   |   |   |   |
| If a figure differs, find out why before you type it. If our own rewrite of the query was wrong, fix it, run the check again, time it again, and say so in Run log. If the platform is the cause, the count stands. |   |   |   |   |   |   |   |   |
| Row order does not matter. Compare sorted files. Compare the design-day run on its predicted hourly volumes, to the hundredth of an Mcf. |   |   |   |   |   |   |   |   |

**Sheet: Upkeep**

| Upkeep: hours a week of our own staff time |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fill in for the platform as we would buy it, not for the trial. Type 0 where a job does not arise. Michael's limit is 10 hours a week. |   |   |   |   |   |   |   |
| Job | Tri-River, hours each time | Tri-River, times a year | Kestrel, hours each time | Kestrel, times a year | Harborline, hours each time | Harborline, times a year | Where to get it |
| Operating system and database patches |   |   |   |   |   |   | Michael's team; vendor release notes |
| Backups, and a test restore |   |   |   |   |   |   | Michael's team |
| Adding, changing and removing users |   |   |   |   |   |   | Trial, plus how many changes we made last year |
| Watching the night load and fixing it |   |   |   |   |   |   | Trial log below |
| Finding and tuning slow queries |   |   |   |   |   |   | Trial log below |
| Index and statistics work |   |   |   |   |   |   | Trial log below |
| Watching capacity, credits or disk |   |   |   |   |   |   | Trial log below |
| Hardware, failover test |   |   |   |   |   |   | Michael's team |
| New versions of the platform |   |   |   |   |   |   | Vendor, asked in writing |
| Support calls |   |   |   |   |   |   | Trial log below |
| Hours a week |   | 0 of 20 in |   | 0 of 20 in |   | 0 of 20 in |   |
| Trial time log |   |   |   |   |   |   |   |
| What was done | Date | Platform | Hours | Person |   | Logged so far | Hours |
|   |   |   |   |   |   | Tri-River | 0 |
|   |   |   |   |   |   | Kestrel | 0 |
|   |   |   |   |   |   | Harborline | 0 |
| Log only work that looking after the platform would need. Loading the trial, rewriting queries and running the tests do not count. |   |   |   |   |   |   |   |

**Sheet: Cost**

| Five-year cost on our own workload |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ceiling \$140,000 a year, averaged over five years: hardware or compute, licenses, storage and vendor support. Our own time and the one-time move are kept out, per the charter. |   |   |   |   |   |   |   |
| Figures used. Type a measured figure in yellow and it replaces the planning figure. |   |   |   |   |   |   |   |
| Figure | Unit | Planning | Measured | Used | Where it comes from |   |   |
| Kestrel price of a credit | dollars | 3.1 |   | 3.1 | Proposal KW-20418 |   |   |
| People's warehouse (L) awake, weekday, April to October | hours a day | 9.8 |   | 9.8 | Our log, with suspend at 10 minutes as proposed |   |   |
| Same, weekend day, April to October | hours a day | 2.5 |   | 2.5 | Our log |   |   |
| Same, weekday, November to March | hours a day | 11 |   | 11 | Our log with two days laid over each other: winter months run at twice spring |   |   |
| Same, weekend day, November to March | hours a day | 4.3 |   | 4.3 | Same |   |   |
| Second cluster on, winter weekdays | hours a day | 2 |   | 2 | Assumed until the January hours are run. Scale up from the minutes in Other results. |   |   |
| Growth in the busiest winter day, each year | percent | 0.0855 |   | 0.0855 | Usage history: 877 on January 22, 2025 to 952 on January 27, 2026 |   |   |
| Night load on its own size M warehouse | hours a night | 2.4 |   | 2.4 | Load history on our own server, year-round average. Measured = runs N1 and N2. |   |   |
| Control-room board on its own size XS warehouse | hours a day | 2.64 |   | 2.64 | 144 refreshes a day, each kept awake about 66 seconds with suspend at 1 minute |   |   |
| 36-month bill frequency, overnight on L | hours a year | 24 |   | 24 | Twice a month, an hour each |   |   |
| Storage in the first year, compressed | TB | 0.9 |   | 0.9 | Both cloud quotes |   |   |
| Storage added each year | TB | 0.11 |   | 0.11 | 2025 data on our disks, 113 GB |   |   |
| Harborline price of HC-64 | dollars an hour | 11.2 |   | 11.2 | Quotation HA-Q-77310 |   |   |
| Cost by year |   |   |   |   |   |   |   |
| Item |   | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Note |
| Host, second host, installation |   | 124800 | 0 | 0 | 0 | 0 | Quotation 26-0583 |
| SQL Server 2025 Enterprise licenses, 24 cores |   | 177360 | 0 | 0 | 0 | 0 | 12 packs at \$14,780 |
| Software Assurance |   | 44340 | 44340 | 44340 | 44340 | 44340 | 25 percent of license price |
| Tri-River support |   | 5400 | 5400 | 5400 | 5400 | 5400 |   |
| Tri-River, total |   | 351900 | 49740 | 49740 | 49740 | 49740 |   |
| Tri-River, average a year |   | 110172 | Under the ceiling |   |   |   |   |
| People's warehouse, size L, 8 credits an hour |   | 75015 | 75015 | 75015 | 75015 | 75015 | 153 weekdays and 61 weekend days April to October, 108 and 43 November to March |
| Second cluster on winter mornings |   | 5356.8 | 5814.91 | 6312.19 | 6852 | 7437.98 | Grows with the busiest day |
| Night load, size M, 4 credits an hour |   | 10862.4 | 10862.4 | 10862.4 | 10862.4 | 10862.4 |   |
| Control-room board, size XS, 1 credit an hour |   | 2987.16 | 2987.16 | 2987.16 | 2987.16 | 2987.16 |   |
| 36-month bill frequency, size L |   | 595.2 | 595.2 | 595.2 | 595.2 | 595.2 |   |
| Storage |   | 248.4 | 278.76 | 309.12 | 339.48 | 369.84 | \$23 a TB a month |
| Support, Business level |   | 6000 | 6000 | 6000 | 6000 | 6000 |   |
| Kestrel, total |   | 101065 | 101553 | 102081 | 102651 | 103268 |   |
| Kestrel, average a year |   | 102124 | Under the ceiling |   |   |   |   |
| Capacity HC-64, all year |   | 98112 | 98112 | 98112 | 98112 | 98112 | Does not change with use |
| Storage |   | 259.2 | 290.88 | 322.56 | 354.24 | 385.92 | \$24 a TB a month |
| Support, Standard |   | 0 | 0 | 0 | 0 | 0 | Included |
| Harborline, total |   | 98371.2 | 98402.9 | 98434.6 | 98466.2 | 98497.9 |   |
| Harborline, average a year |   | 98434.6 | Under the ceiling |   |   |   |   |
| Is the cost figure final? |   |   |   |   |   |   |   |
| Tri-River: measured figures in and checked |   |   |   |   |   |   |   |
| Kestrel: measured figures in and checked |   |   |   |   |   |   |   |
| Harborline: measured figures in and checked |   |   |   |   |   |   |   |
| The Scorecard leaves cost blank until this says Yes. Everything above is paper figures until then. |   |   |   |   |   |   |   |
| For comparison |   |   |   |   |   |   |   |
| Way of looking at it |   | Yearly | Note |   |   |   |   |
| Kestrel as quoted |   | 43448 | Six awake hours a day, 250 days. Their estimate, not ours. |   |   |   |   |
| Kestrel as proposed, one size L, with our wall board on it |   | 223496 | The board asks every 10 minutes and the warehouse goes to sleep after 10 idle minutes, so it would never sleep. |   |   |   |   |
| Harborline with HC-128 from November to March |   | 138960 | One step up doubles the hourly price. Cannot be tried in the trial, so it is not scored. |   |   |   |   |
| Harborline with HC-128 all year |   | 196483 | Over the ceiling. |   |   |   |   |

**Sheet: Weights**

| Weights |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| What people sent in, what is proposed, and whether other weights would change the picture. |   |   |   |   |   |   |   |
| Points people sent in, July 9 to 14 |   |   |   |   |   |   |   |
| Who | What for | Points | Share of 195 | Where it went |   |   |   |
| Brandon Lawson | Speed | 50 | 0.2564 | Two must-haves with clock times, then 15 of pack and design-day, 5 everyday reports |   |   |   |
| Alexis Wheeler | Phone screens | 40 | 0.2051 | Must-have at 10 seconds, then 20 |   |   |   |
| Janet Morris | Same answers, record | 25 | 0.1282 | Same answers is a must-have. Then 5 for the record and 4 for the 36-month run |   |   |   |
| Roy Chapman | None given | 0 | 0 | Must-have on the board, then 2 for the segment imbalance |   |   |   |
| Michael Carpenter | Security, upkeep | 30 | 0.1538 | Security and the 10-hour limit are must-haves, then 15 for less upkeep |   |   |   |
| Donald Estrada | Cost | 50 | 0.2564 | Ceiling is a must-have, then 30 for paying less |   |   |   |
| Total |   | 195 | 1 |   |   |   |   |
| Weights, and totals under other weights |   |   |   |   |   |   |   |
| Criterion | Tri-River score | Kestrel score | Harborline score | Proposed weight % | As sent in, scaled to 100 | All the same | What each weight is for |
| Cost a year, averaged over five years |   |   |   | 30 | 26 | 10 | Under the ceiling, Donald would still rather pay less |
| Phone screens in the January hour (95 in 100 beat this) |   |   |   | 20 | 20 | 10 | Most people touched, most often, with a customer waiting |
| Upkeep by our own staff |   |   |   | 15 | 15 | 10 | Michael has one and a half people |
| Send-out pack ready, from the start of the night load |   |   |   | 8 | 13 | 10 | Margin before 7:30 |
| Design-day run |   |   |   | 7 | 13 | 10 | Margin before 10:00 |
| Record of how we got a number |   |   |   | 5 | 9 | 10 | Data requests in the 2027 rate case |
| Everyday reports, typical time |   |   |   | 5 | 0 | 10 | Everything else people run |
| Room to grow: phone screens within 10 seconds at 300 requests |   |   |   | 4 | 0 | 10 | Charter: should last at least five years |
| 36-month bill frequency done overnight, 6 to 6 |   |   |   | 4 | 4 | 10 | Saves Janet's team most of a day |
| Segment imbalance back the same working day |   |   |   | 2 | 0 | 10 | Roy: nice to have |
| Adds up to |   |   |   | 100 | 100 | 100 |   |
| Total out of 10 | Tri-River | Kestrel | Harborline |   |   |   |   |
| With the proposed weights |   |   |   |   |   |   |   |
| With the points as sent in |   |   |   |   |   |   |   |
| With every row the same |   |   |   |   |   |   |   |
| If the same platform leads on all three lines, the weights did not decide it. If not, the results paper says so. The weights the committee votes on July 28 are the ones that count. |   |   |   |   |   |   |   |

**Sheet: Settings**

| Settings: how each platform is set up |   |   |   |   |   |
|---|---|---|---|---|---|
| Check every line before the first sitting, then leave it alone. A change after that means a note in Run log and a word with Janice. |   |   |   |   |   |
| Platform | Setting | Set to | Why | Checked (Y) | Date |
| All three | Data | The same masked tables and years (Data and credits), through June 30, 2026 | Different data gives different answers and different speeds |   |   |
| All three | Size | The one size in the quote. No others. | It is the one we would pay for. Three Kestrel sizes would need about 455 credits and we have 360. |   |   |
| All three | Tuning | Up to 8 hours of tuning on each, before its first sitting, vendor advice welcome. Then frozen. Our hands on the keys. | Charter: vendors may advise but do not run the tests |   |   |
| All three | Clock | Started by the script on one PC on our network. From sending the request to the last row back. | Includes waiting in line and the trip to the cloud and back |   |   |
| All three | Saved answers | Off. Every sitting also uses new dates and accounts. | Otherwise the second pass times a copy, not the platform |   |   |
| All three | 30-minute stop | Off for Q31, Q37 and Q44. 1,800 seconds for the 18. | We want to know how long the long ones take |   |   |
| Tri-River | Processors | SQL Server held to 24 cores, 12 on each processor | Loaner has 64. The quote is for 24. |   |   |
| Tri-River | Memory | SQL Server held to 352 GB | Loaner has 1,024 GB. The quote is for 384 GB, less 32 for Windows. |   |   |
| Tri-River | Disks | Database on 8 of the 16 drives | The quote has 8 of the same drive |   |   |
| Tri-River | Not corrected | Loaner runs at 2.9 GHz, the quote at 3.1 GHz | About 7 percent in the quoted host's favor. Noted in the results, not adjusted. |   |   |
| Tri-River | Clear memory | Checkpoint, then empty the buffer and plan caches | Same as June |   |   |
| Tri-River | Customer fields | After the restore, the masked customer tables replace the real ones, and tables and years outside the trial are dropped | So the answers match the other two |   |   |
| Kestrel | Before opening | Written permission on results is signed | Clause 3.5. The 21 days cannot be paused, so nothing starts without it. |   |   |
| Kestrel | Result reuse | OFF. It comes switched on. Account, Defaults. | A repeat would come back in under a second and tell us nothing |   |   |
| Kestrel | Warehouse PEOPLE | Size L, suspend at 10 minutes, up to 2 clusters | Size and suspend as proposed. Clusters come switched off. We allow one extra and count its cost. |   |   |
| Kestrel | Warehouse BOARD | Size XS, suspend at 1 minute | On the size L it would keep the L awake all year, \$217,248 in compute alone |   |   |
| Kestrel | Warehouse LOAD | Size M, suspend at 1 minute | Size from their guide |   |   |
| Kestrel | Clear memory | Suspend PEOPLE by hand, wait a minute, wake it with a one-line query, note the seconds it took | Local memory empties on suspend |   |   |
| Kestrel | After every run | Suspend PEOPLE by hand | Ten idle minutes cost 1.3 credits |   |   |
| Harborline | Capacity | HC-64 | Cannot be changed in the trial |   |   |
| Harborline | Saved results | Check they are off | Off as delivered |   |   |
| Harborline | How requests are sent | Sittings, January hours and Q31 as requests from people. Night load as scheduled work. | They are paid back over different lengths of time: 1 hour and 24 hours |   |   |
| Harborline | Capacity page | Read it before and after every run and save it by the minute | A big run borrows from later hours. Over 10 minutes carried, people wait 20 seconds. Over 60, they are refused. |   |   |
| Harborline | Start of a sitting | Under 10 minutes carried forward | Otherwise we time yesterday's debt |   |   |
| Harborline | Night load | Also at 3:30 am on days with a January hour or the growth hour | It is paid back all the next day, which is when people are working |   |   |
| Harborline | Ask them, July 29 | 1. Is the wall board a person or scheduled work? 2. What happens to it when people are refused? 3. How do we empty memory before a sitting? | Roy's limit depends on the first two |   |   |

… (5 more sheets in the original file: Data and credits, January hour, Order and values, Why 8 sittings, Assumptions)
