# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW\_Performance\_Test\_Plan.docx

[Open the file](output/DW_Performance_Test_Plan.docx) · Word document, 45 KB

Project IT-2611, DWSQL01 to DWSQL03 \| Plan owner: Minh Lopez \| April 22, 2026, for the April 24 project meeting

#### How we will know it is good enough

The new server is good enough if every report, the nightly load and Monday morning meet the times the departments already agreed to in Reporting Service Expectations, rev. 4. Where today's server misses one of those times, the new server must not be slower than today. **Each item passes or fails on its own. Nothing is averaged together.**

On May 30 and 31 we run the same work, on the same data, on DWSQL02 (a twin of today's server) and on DWSQL03 (the new one). The data is from Monday, May 25, at the height of the season.

| **Test**                      | **What we run**                                                                                                                            | **It passes if**                                                                                                                                   |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Reports, one at a time** | 30 items picked from what ran in March. They make up 77% of all report time and include every Tier 1 report (the ones work stops without). | Each one is inside its average limit and its slowest-run limit.                                                                                    |
| **2. Nightly load**           | The load for Monday, May 25. Monday is the biggest of the week.                                                                            | It finishes in 4 hours 15 minutes, which means data is ready by 5:30 am. If today's server cannot do that either, it must be no slower than today. |
| **3. Monday morning**         | One hour as busy as the busiest Monday last May, with 20 requests at once every five minutes.                                              | Each of the 19 items in the mix stays inside the same limits while the server is busy.                                                             |

##### Go or no-go

- **Go** if everything passes at one compatibility level, and that is the level we go live on. (It is a database setting. 130 keeps today's query behavior, 160 turns on the newer optimizer.) If both levels pass, we stay at 130 unless 160 is clearly better. Section 6 has the rule.

- **Retest once,** on June 13, if neither level passes everything.

- **No-go** if anything still fails, or was never tested, at the chosen level when we meet on June 17. We stay on DWSQL01 and buy the year of Extended Security Updates.

##### Two things to know before you sign

- **Monday data was late all last May.** The load finished between about 6:00 and 6:10 on all four Mondays, against 5:30. The Expectations allow one late morning a month. If today's server is late again on the test Monday, the new one can pass by being no slower, and Mondays could still be late. If you want 5:30 to be firm, tell us before you sign. It is one setting.

- **Two items are over their limit today and are not on the accepted list:** Daily Store Sell-Through (Tier 1, 11.4 seconds against 10) and one tile on the Shrink Dashboard (5.8 seconds against 5). This plan holds both to "no slower than today".

**Approved:** the tests, the limits and the rules, as written. After today they change only with my written OK, and not once testing starts.

Sean Simmons, Director of IT \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What we test, and why those

In 2021 the test set was nine favorites. This time it comes from Query Store, which recorded every query on production from March 2 to 29. We picked in this order:

| **Why it is in**                                                            | **Items**                                                                                                                                                                                                                                                                                                           | **Tests** |
|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| **Tier 1, work stops without it**                                           | Store Replenishment Worklist, Daily Store Sell-Through, Store On-Hand and Days of Supply, Truck Load Plan, Pick Ticket Summary, Merchandiser Daily Visit Sheet, Banner Sales Scorecard, Availability by Item and Zone, Pay-by-Scan Settlement, Monthly Gross Margin, and all 7 tiles of the Spring Season Dashboard | T01-T17   |
| **Already over its limit**                                                  | Promo Lift, Banner Business Review Packet, Scan-Based Inventory Valuation, Store Shrink Accrual, Market Basket Pairs, Shrink Dashboard (the tile that is over)                                                                                                                                                      | T18-T23   |
| **Biggest users of server time after those, 3 hours or more in four weeks** | Store Sell-Through Week over Week, Out-of-Stock Alerts, Comp Store Sales, Item Ranking, Merchandiser Coverage Dashboard (its heaviest tile), Store Sales Dataset refresh                                                                                                                                            | T24-T29   |
| **Longest scheduled extract**                                               | Forecast Vendor Feed                                                                                                                                                                                                                                                                                                | T30       |

**Left out on purpose.** The old Store Sell-Through Weekly report was one of the biggest users in March, but it was retired on March 13. Its replacement is T24. Four items did not run at all in March: the mum, poinsettia and holiday greens items are off season, and the sales tax listing is quarterly. The other 40 catalog items averaged 76% of their limit or less in March. The workbook lists every one with the reason.

**Not covered here:** row counts and dollar totals (Roy), and backup, failover and security (Frank). The load replay reads archived files, so it does not time the live pull from the ERP or a retailer sending a file late.

#### 2. What we measure, and what counts as a pass

We measure elapsed time at the database, from the request to the last row, the same way the Expectations do. A report with several statements counts as one time. CPU time and reads only help explain a slow result.

| **Limit**                                | **Average**                  | **Slowest single run** |
|------------------------------------------|------------------------------|------------------------|
| **Tier 1**                               | 10 seconds                   | 45 seconds             |
| **Tier 2**                               | 30 seconds                   | 2 minutes              |
| **Tier 3**                               | 2 minutes                    | No limit               |
| **Dashboard tile, any tier**             | 5 seconds                    | 20 seconds             |
| **Extract or dataset refresh, any tier** | 20 minutes                   | 30 minutes             |
| **Nightly load**                         | 4 h 15 min (1:15 to 5:30 am) | Same, it runs once     |

- **If DWSQL02 is inside the limit,** DWSQL03 must be inside it too.

- **If DWSQL02 is over the limit in the same test,** DWSQL03 must be no slower than DWSQL02. We allow 5% for reports and 2% for the load, because two runs of the same thing never take exactly the same time.

- **If DWSQL03 passes but is more than 25% and more than 1 second slower than DWSQL02,** it is marked "slower than today". It still passes, but it is listed by name in the write-up so its owner hears it from us first.

Example: the Truck Load Plan takes 4.3 seconds today. At 9 seconds it would pass and be marked. At 60 seconds it would fail, and the result would be no-go however fast everything else was.

Monday loads averaged 3 h 28 min this March and 4 h 52 min last May, so the March times in the workbook are only for information. "Today" in a test always means DWSQL02, on the same data, that weekend.

#### 3. Before the test weekend

| **By**         | **Who**      | **What**                                                                                                                                                                                                                                                                                                             |
|----------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Fri May 15** | Frank        | DWSQL03 built, patched and frozen.                                                                                                                                                                                                                                                                                   |
| **Mon May 18** | Frank        | Any recent backup restored to DWSQL03, so Peter can try his scripts.                                                                                                                                                                                                                                                 |
| **Fri May 22** | Peter        | 30 scripts built from the "Test items" sheet, one per item. The first line of each is its number as a comment, /\* T04 \*/. No GO inside a script, so each run is recorded as one time. Each script is run once on DWSQL03 to see that it works and returns rows. Those times are not written down and do not count. |
| **Fri May 22** | Minh         | Planner code, merchandiser, promo and full dashboard query text to Peter.                                                                                                                                                                                                                                            |
| **Tue May 26** | Frank        | **Copy the May 25 backup (12:20 am) and that night's load archive somewhere safe, and keep them until cutover.** Both are deleted after 14 days, which is June 8, before the retest. Do the same for May 18 as a spare.                                                                                              |
| **Wed May 27** | Minh         | Check the monitor for the Mondays of May 2026. If the busiest hour averaged more than 3.5 requests or peaked above 20, raise test 3 to match and tell Sean, before any test is run.                                                                                                                                  |
| **Fri May 29** | Peter, Frank | Walk through sections 4 and 5 together.                                                                                                                                                                                                                                                                              |

Why May 25: it is Memorial Day. Last year that Monday had the longest load of the four, and the reports were as busy as on the Monday before.

**Set-up check, on both servers, after every restore (Frank):**

- MAXDOP 4, cost threshold 50, and the same max server memory on both. DWSQL03 shows 16 CPUs in use. Standard Edition uses at most four sockets, so the VM must not present 16 one-core sockets.

- Compatibility level is right for the run: SELECT compatibility_level FROM sys.databases WHERE name = 'AlpineDW'

- The nightly job's schedule is off, so it does not start by itself at 1:15 am. So are backups and any other jobs.

- Vendor file transfers, report subscriptions and mail are off. Nothing from a test may leave the building.

- The transaction log and its drive are at least as big as production's. A full log stopped the load on May 22 last year.

- The Extended Events session is running and writing to a file.

#### 4. The weekend, hour by hour

Times assume a five-hour load, as on the Mondays last May. If a step finishes early, start the next one. Both servers are driven from the same workstation, so never run test 3 on one while reports are being timed on the other.

| **When**         | **DWSQL02 (today)**                           | **DWSQL03 (new)**                                         |
|------------------|-----------------------------------------------|-----------------------------------------------------------|
| **Sat 7:00 am**  | Restore May 25 backup (1 h 15 min)            | Restore May 25 backup (50 min). Set to **130**            |
| **Sat 8:05**     | Set-up check, start the load at 8:30          | Set-up check, start the load                              |
| **Sat 1:10 pm**  | Load finishes about 1:30. Wait                | **Test 3,** Monday morning (65 min)                       |
| **Sat 2:20**     | **Test 1,** reports one at a time (2 to 2¾ h) | **Test 1,** reports one at a time                         |
| **Sat 5:05**     | **Test 3,** Monday morning (65 min)           | Restore May 25 backup again. Set to **160**. Set-up check |
| **Sat 6:15**     | Done. Copy off the results files              | Start the load and leave it running overnight             |
| **Sun 8:00 am**  | Spare                                         | Check the load. **Test 3,** then **test 1**               |
| **Sun 12:15 pm** | Repeat anything that was not valid            | Type in results. Repeat anything that was not valid       |
| **Sun 4:00**     | Finish                                        | Finish                                                    |

After each load, every report runs against the same Monday morning: today is May 25, yesterday is May 24, last Saturday is May 23.

#### 5. How to run each test

##### Test 1: reports one at a time

1.  Make sure nothing else is running on the server.

2.  For each script, clear the buffer cache: CHECKPOINT; DBCC DROPCLEANBUFFERS;

3.  Run the script on one thread: once from cold, then the number of repeats on the "Test items" sheet (5, or 2 for the long ones: T22, T29 and T30). So -r6 or -r3:

> ostress -SDWSQL03 -E -dAlpineDW -iC:\Test\T04.sql -n1 -r6 -q -oC:\Test\Out\130\T04

4.  From the Extended Events file, take the **average of the repeats** (leave out the first run) and the **slowest of all the runs** (with the first). Type both into sheet 1.

##### Test 2: nightly load

1.  Start DW_NightlyLoad by hand in replay mode with the date May 25, 2026, on the freshly restored database. Run nothing else until it ends.

2.  Compare the rows staged in step 020 with production's job history for May 25. If they differ, the wrong night was replayed.

3.  Type the time for the whole job (step 0) into sheet 2. Steps 1 to 13 are optional.

##### Test 3: Monday morning

In the busiest hour last May, 3 requests were running on average and 20 at the worst moment. We copy both. Holding 20 the whole hour would be a far heavier day than any we have had, so it would fail servers that are fine. The exports count runs by week, not by hour, so the mix is our estimate: March run counts, with more weight on what people open on Mondays.

1.  **Steady load.** Paste the scripts into one list, with GO between them, as many times each as the "steady list" column says (46 runs). Make three copies that start at different points in the list. Run each on one thread, over and over, for 65 minutes. That keeps 3 requests running.

2.  **Bursts.** Put the 17 files from the "burst" column in a folder: two people opening the Spring dashboard (14 tiles) and three opening Tier 1 reports. From minute 5, and every 5 minutes after that, start all 17 at once, one thread and one run each. With the steady 3, that is 20 at once. Do it 12 times.

3.  Leave out the first 5 minutes. Count every run that started in the 60 minutes after that, up to minute 65.

4.  Type the bursts completed, the errors, and each item's average and slowest run into sheet 3. The run is valid with 12 bursts and no errors.

##### If something goes wrong

| **If**                                                                         | **Then**                                                                                                                                         |
|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **A script errors**                                                            | Fix it, run it again on every server already tested, and write it in the Log.                                                                    |
| **A report runs past 15 minutes, or a refresh or extract past 45, on DWSQL03** | Stop it. Type 9999 for both times. It is a fail. Go on to the next one.                                                                          |
| **The load stops with an error**                                               | Write down the step and message. Fix the cause, restore, and start the load again from the beginning. A restarted load does not count as a time. |
| **A test 3 run has an error or a missed burst**                                | Run it again. If one script fails every time on DWSQL03, type 9999 for it and keep the rest.                                                     |
| **A result looks wrong**                                                       | Do not delete it. Write it in the Log, run the item again once, and use the second result only if you found and wrote down a cause.              |
| **We fall behind, or the overnight load fails**                                | Finish DWSQL02 and the 130 run first. What is left of 160 moves to Sunday, then to June 13.                                                      |
| **The May 25 backup or archive is bad**                                        | Use May 18 on both servers and move every date back one week.                                                                                    |

#### 6. How it adds up

##### Compatibility level: 130 or 160

Frank prefers 130 and Peter prefers 160. Both levels get all three tests on DWSQL03, and the workbook then applies this rule. Nobody votes.

| **Result**                                                              | **We go live on**                                                                                                                                                                                                                                                                      |
|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Only one level passes everything**                                    | That level.                                                                                                                                                                                                                                                                            |
| **Both pass everything**                                                | **130, unless** 160 saves at least 10% of weekly run time on the 30 items (each item's average times its runs a week) **and** nothing in any test is clearly slower at 160 than at 130. Clearly slower means more than 10% and half a second on an item, or more than 10% on the load. |
| **Neither passes everything**                                           | Not settled yet. The level with fewer fails in Tier 1, the load and Monday morning goes to the retest. If those are equal, the one with fewer fails overall, then 130.                                                                                                                 |
| **160 is not finished by June 13, or that day is needed to retest 130** | 160 drops out and 130 decides. Set "160 dropped out" to Yes on the Summary sheet.                                                                                                                                                                                                      |

A tie goes to 130 because it keeps the query plans we know, and we can move to 160 later without another cutover. Moving later gets its own test.

##### The retest, Saturday, June 13

There is one retest, only if neither level passed. Fixes may be an index, a query hint, statistics or a server setting. Each one is written in the Log and goes into the cutover steps. Limits and test items do not change. We run all three tests again at the one level, not just the items that failed, because a fix for one report can slow another. The limits still come from the DWSQL02 times of May 30. The full set takes about 10 of the 12 hours.

##### From results to decision

| **Date**             | **Who**      | **What**                                                                                                      |
|----------------------|--------------|---------------------------------------------------------------------------------------------------------------|
| **Mon Jun 1**        | Minh         | Check the typed results against the Extended Events files.                                                    |
| **Wed Jun 3**        | Minh         | Results to Sean and Joyce: the Summary sheet, every fail, and every item marked slower than today.            |
| **Sat Jun 13**       | Peter, Frank | Retest, if needed.                                                                                            |
| **Mon Jun 15**       | Minh         | Final write-up.                                                                                               |
| **Wed Jun 17, 2 pm** | Sean         | Go or no-go. This plan answers only "is it fast enough". Roy's and Frank's checks have to be in hand as well. |

## DW\_Performance\_Test\_Workbook.xlsx

[Open the file](output/DW_Performance_Test_Workbook.xlsx) · Excel workbook, 56 KB

**Sheet: Summary**

| New warehouse server: performance test result |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Result |   |   |   |   |   |   |   |   |   |
| NOT COMPLETE: 100 results to enter |   |   |   |   |   |   |   |   |   |
| Counts | DWSQL03 at 130 |   |   | DWSQL03 at 160 |   |   | Retest, Jun 13 |   |   |
|   | Pass | Fail | To enter | Pass | Fail | To enter | Pass | Fail | To enter |
| Test 1: Tier 1 reports and tiles | 0 | 0 | 17 | 0 | 0 | 17 | 0 | 0 | 17 |
| Test 1: Tier 2 | 0 | 0 | 11 | 0 | 0 | 11 | 0 | 0 | 11 |
| Test 1: Tier 3 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 |
| Test 2: nightly load | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Test 3: Monday morning | 0 | 0 | 19 | 0 | 0 | 19 | 0 | 0 | 19 |
| All | 0 | 0 | 50 | 0 | 0 | 50 | 0 | 0 | 50 |
| Compatibility level | 130 |   |   | 160 |   |   |   |   |   |
| Everything passes? | Not complete |   |   | Not complete |   |   |   |   |   |
| Test 1 items, run time in a week (hours) |   |   |   |   |   |   |   |   |   |
| Items clearly slower at 160 than at 130 |   |   |   |   |   |   |   |   |   |
| Run time saved at 160 |   |   |   |   |   |   |   |   |   |
| Level the rule picks | Not complete |   |   |   |   |   |   |   |   |
| Both pass: 130, unless 160 has no item clearly slower and saves at least 10%. One passes: that one. Neither passes: the one with fewer Tier 1, load and Monday fails goes to the retest. |   |   |   |   |   |   |   |   |   |
| 160 dropped out? (Yes only if it cannot be finished) | No |   |   |   |   |   |   |   |   |
| Today's server ready by 5:30 am on the test Monday? |   |   |   |   |   |   |   |   |   |
| New server ready by 5:30 am, at 130 / at 160? |   |   |   |   |   |   |   |   |   |
| Items marked slower than today, at 130 / at 160 | 0 | 0 |   |   |   |   |   |   |   |
| How to use this workbook |   |   |   |   |   |   |   |   |   |
| 1.  Build the scripts from "Test items". Each row is one .sql file, named by its test number. |   |   |   |   |   |   |   |   |   |
| 2.  Type results into the yellow cells on sheets 1, 2 and 3. Everything else is worked out and locked (no password). |   |   |   |   |   |   |   |   |   |
| 3.  Green is a pass, red is a fail, amber needs a look. A blank result means a number is missing. An item with no result is not a pass. |   |   |   |   |   |   |   |   |   |
| 4.  Fill in the Retest columns only if this page says RETEST. The retest runs the full set at the one level shown here. |   |   |   |   |   |   |   |   |   |
| 5.  Write every problem, change and repeat in the Log. |   |   |   |   |   |   |   |   |   |

**Sheet: Test items**

| Test items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The 30 scripts to build, what today's server does, and the limit for each. Times are seconds. "Today" is DWSQL01, Mar 2-29, 2026, from Query Store. It is for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In the test, "today" means DWSQL02 running the same script on the same data. Take the full query text for dashboard tiles and the dataset from Query Store on DWSQL01, using the query ID. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Report ID | Name | Tier | Limit that applies | Why it is in the test | Source object | Query ID(s) in Query Store | Values on test day | Repeat runs after the first | Runs a week now | Hours in 4 weeks | Average today | Slowest today, at least | Slowest today, at most | Average limit |
| T01 | RPT-001 | Store Replenishment Worklist | 1 | Tier 1 | Tier 1 | rpt.usp\_ReplenWorklist | 20735, 53311, 54385 | @OrderDate = 5/25/2026; @Banner = ALL; @Planner = one planner code | 5 | 1184 | 9.52 | 7.74 | 13.6 | 28.1 | 10 |
| T02 | RPT-002 | Daily Store Sell-Through | 1 | Tier 1 | Tier 1; over its limit today, not on the known list | rpt.usp\_StoreSellThruDaily | 5613, 61236 | @SaleDate = 5/24/2026; @Banner = ALL | 5 | 997 | 12.01 | 11.37 | 29 | 46.1 | 10 |
| T03 | RPT-003 | Store On-Hand and Days of Supply | 1 | Tier 1 | Tier 1 | rpt.usp\_StoreOnHandDOS | 44355 | @AsOf = 5/24/2026; @Banner = LKW; @Category = ANNUALS | 5 | 806 | 5.09 | 6.04 | 19.7 | 19.7 | 10 |
| T04 | RPT-012 | Truck Load Plan by Route | 1 | Tier 1 | Tier 1 | rpt.usp\_TruckLoadPlan | 42203, 47819 | @ShipDate = 5/26/2026; @Depot = GR1 | 5 | 911 | 4.25 | 4.3 | 8.8 | 14.1 | 10 |
| T05 | RPT-013 | Pick Ticket Summary by Bay | 1 | Tier 1 | Tier 1 | rpt.usp\_PickTicketSummary | 15796 | @ShipDate = 5/25/2026; @Bay = ALL | 5 | 2111 | 5.06 | 2.33 | 9.3 | 9.3 | 10 |
| T06 | RPT-021 | Merchandiser Daily Visit Sheet | 1 | Tier 1 | Tier 1 | rpt.usp\_MerchVisitSheet | 28809, 44469 | @VisitDate = 5/25/2026; @MerchID = one merchandiser | 5 | 1534 | 5.88 | 3.72 | 10 | 15.3 | 10 |
| T07 | RPT-025 | Banner Sales Scorecard | 1 | Tier 1 | Tier 1 | rpt.usp\_BannerScorecard | 25830, 36317, 55477 | @SaleDate = 5/24/2026; @Compare = LY | 5 | 421 | 4.01 | 8.89 | 14.6 | 30.8 | 10 |
| T08 | RPT-035 | Availability by Item and Greenhouse Zone | 1 | Tier 1 | Tier 1 | rpt.usp\_AvailByZone | 15221 | @AsOf = 5/25/2026; @Zone = ALL | 5 | 1420 | 4.7 | 3.16 | 11.6 | 11.6 | 10 |
| T09 | RPT-043 | Pay-by-Scan Settlement | 1 | Tier 1 | Tier 1 | rpt.usp\_PBSSettlement | 11840, 52282 | @WeekEnding = 5/23/2026; @Banner = LKW | 5 | 60 | 0.54 | 8.49 | 11.7 | 18.5 | 10 |
| T10 | RPT-044 | Monthly Gross Margin by Banner | 1 | Tier 1 | Tier 1; known to be over | rpt.usp\_GrossMarginMonthly | 28995, 29003, 52148 | @Month = April 2026 | 5 | 7 | 0.33 | 42.04 | 34.4 | 68.3 | 10 |
| T11 | PBI-002 | Spring Season Dashboard: units by item | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 30044 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2436 | 12.34 | 4.7 | 18.7 | 18.7 | 5 |
| T12 | PBI-002 | Spring Season Dashboard: sell-through % by district | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 47975 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2435 | 10.29 | 3.93 | 17.1 | 17.1 | 5 |
| T13 | PBI-002 | Spring Season Dashboard: days of supply by store | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 32553 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2436 | 7.58 | 2.96 | 12.2 | 12.2 | 5 |
| T14 | PBI-002 | Spring Season Dashboard: units by category | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 6350 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2535 | 6.43 | 2.38 | 9.8 | 9.8 | 5 |
| T15 | PBI-002 | Spring Season Dashboard: sales by week | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 61203 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2452 | 5.06 | 1.93 | 7.1 | 7.1 | 5 |
| T16 | PBI-002 | Spring Season Dashboard: sales by banner | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 16314 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2446 | 4.39 | 1.69 | 7.4 | 7.4 | 5 |
| T17 | PBI-002 | Spring Season Dashboard: plan by week | 1 | Dashboard tile | Tier 1 | pbi.vw\_SpringSeason | 9504 | Slicers: Banner = ALL; Season Week = current. Full text from Query Store | 5 | 2401 | 2.31 | 0.9 | 3.9 | 3.9 | 5 |
| T18 | RPT-028 | Promo Lift Analysis | 2 | Tier 2 | Known to be over its limit | rpt.usp\_PromoLift | 28671, 42994, 61665 | @PromoID = last promo ended before 5/25/2026 | 5 | 34 | 2.83 | 75.44 | 122.4 | 256.4 | 30 |
| T19 | RPT-034 | Banner Business Review Packet | 2 | Tier 2 | Known to be over its limit | rpt.usp\_BannerReview | 24428, 38343, 50113 | @Month = April 2026; @Banner = LKW | 5 | 14 | 0.9 | 65.14 | 70.6 | 143.4 | 30 |
| T20 | RPT-046 | Scan-Based Inventory Valuation | 2 | Tier 2 | Known to be over its limit | rpt.usp\_SBTValuation | 44242, 60341 | @AsOf = 5/24/2026 | 5 | 20 | 1.22 | 60.02 | 80.5 | 126.9 | 30 |
| T21 | RPT-047 | Store Shrink Accrual | 2 | Tier 2 | Known to be over its limit | rpt.usp\_ShrinkAccrual | 1910, 54312 | @WeekEnding = 5/23/2026; @Banner = ALL | 5 | 34 | 1.59 | 45.44 | 72.2 | 112.4 | 30 |
| T22 | RPT-033 | Market Basket Pairs | 3 | Tier 3 | Known to be over its limit | rpt.usp\_BasketPairs | 14082, 28514 | @WeekEnding = 5/23/2026; @Banner = LKW | 2 | 4 | 1.57 | 314.63 | 371.1 | 569.5 | 120 |
| T23 | PBI-004 | Shrink Dashboard: shrink % by store | 3 | Dashboard tile | Over its limit today, not on the known list | pbi.vw\_Shrink | 25972 | Slicers: Banner = ALL; Month = current. Full text from Query Store | 5 | 88 | 0.54 | 5.76 | 16.7 | 16.7 | 5 |
| T24 | RPT-005 | Store Sell-Through Week over Week | 2 | Tier 2 | Top user of server time; took over from RPT-009 on 3/13 | rpt.usp\_StoreSellThruWoW | 7368, 14248 | @WeekEnding = 5/23/2026; @Banner = ALL | 5 | 274 | 4.14 | 24.78 | 56.4 | 88.2 | 30 |
| T25 | RPT-004 | Out-of-Stock Alerts by District | 2 | Tier 2 | Top user of server time | rpt.usp\_OOSAlerts | 41820 | @AsOf = 5/24/2026; @District = ALL | 5 | 307 | 5.1 | 15.3 | 42.2 | 42.2 | 30 |
| T26 | RPT-026 | Comp Store Sales by District | 2 | Tier 2 | Top user of server time | rpt.usp\_CompStoreDistrict | 23804, 35396 | @WeekEnding = 5/23/2026; @Banner = ALL | 5 | 144 | 4.32 | 27.65 | 57.4 | 89.5 | 30 |
| T27 | RPT-027 | Item Ranking by Banner | 2 | Tier 2 | Top user of server time | rpt.usp\_ItemRanking | 10126 | @WeekEnding = 5/23/2026; @Banner = ALL; @TopN = 200 | 5 | 130 | 3.08 | 22 | 63.9 | 63.9 | 30 |
| T28 | PBI-003 | Merchandiser Coverage Dashboard: sales per hour by district | 2 | Dashboard tile | Top user of server time; heaviest of its 5 tiles | pbi.vw\_MerchCoverage | 28362 | Slicer: Region = ALL. Full text from Query Store | 5 | 740 | 2.52 | 3.21 | 12.7 | 12.7 | 5 |
| T29 | PBI-006 | Store Sales Dataset (weekly grain) refresh | 2 | Extract or refresh | Top user of server time | pbi.vw\_StoreSalesWeekly | 44750 | Rolling 2 years: CalendarDate from 5/1/2024 | 2 | 7 | 3.23 | 415.47 | 593.5 | 593.5 | 1200 |
| T30 | EXT-001 | Forecast Vendor Feed | 2 | Extract or refresh | Longest of the scheduled extracts | ext.usp\_Extract\_ForecastFeed | 23269, 24635 | @LoadDate = 5/25/2026 | 2 | 7 | 2.15 | 276.1 | 272.9 | 428.2 | 1200 |
|   |   | Total |   |   |   |   |   |   |   |   | 132.98 |   |   |   |   |
| Slowest today: Query Store keeps the slowest run of each statement, not of the whole report. The true slowest run is between "at least" (slowest single statement) and "at most" (all the slowest statements added together). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Runs a week now: average of the weeks of Mar 16 and Mar 23, after RPT-009 was retired (RPT-044 is month-end, so all four weeks). Planner, merchandiser and promo: pick one value and use the same one on every server and every run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monday steady list: the 46 runs make one pass. Spread the repeats out. Monday burst: 17 one-run files started together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 1 One at a time**

| Test 1: reports one at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type into the yellow cells: seconds, from the Extended Events file. Average = the repeat runs, leaving out the first. Slowest = the slowest of all the runs, including the first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A script that will not finish on DWSQL03: type 9999 in both cells and write it in the Log. A script that will not finish on DWSQL02: fix it and run it again on every server. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Name | Tier | Limit (s) |   | DWSQL02 (today) |   | Limit used (s) |   | DWSQL03 at 130 |   |   | DWSQL03 at 160 |   |   | Retest, Jun 13 |
|   |   |   | Average | Slowest | Average | Slowest | Average | Slowest | Average | Slowest | Result | Average | Slowest | Result | Average |
| T01 | Store Replenishment Worklist | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T02 | Daily Store Sell-Through | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T03 | Store On-Hand and Days of Supply | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T04 | Truck Load Plan by Route | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T05 | Pick Ticket Summary by Bay | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T06 | Merchandiser Daily Visit Sheet | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T07 | Banner Sales Scorecard | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T08 | Availability by Item and Greenhouse Zone | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T09 | Pay-by-Scan Settlement | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T10 | Monthly Gross Margin by Banner | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T11 | Spring Season Dashboard: units by item | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T12 | Spring Season Dashboard: sell-through % by district | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T13 | Spring Season Dashboard: days of supply by store | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T14 | Spring Season Dashboard: units by category | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T15 | Spring Season Dashboard: sales by week | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T16 | Spring Season Dashboard: sales by banner | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T17 | Spring Season Dashboard: plan by week | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T18 | Promo Lift Analysis | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T19 | Banner Business Review Packet | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T20 | Scan-Based Inventory Valuation | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T21 | Store Shrink Accrual | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T22 | Market Basket Pairs | 3 | 120 | none |   |   |   | none |   |   |   |   |   |   |   |
| T23 | Shrink Dashboard: shrink % by store | 3 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T24 | Store Sell-Through Week over Week | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T25 | Out-of-Stock Alerts by District | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T26 | Comp Store Sales by District | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T27 | Item Ranking by Banner | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T28 | Merchandiser Coverage Dashboard: sales per hour by district | 2 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T29 | Store Sales Dataset (weekly grain) refresh | 2 | 1200 | 1800 |   |   |   |   |   |   |   |   |   |   |   |
| T30 | Forecast Vendor Feed | 2 | 1200 | 1800 |   |   |   |   |   |   |   |   |   |   |   |
| Limit used: the limit for the tier. If DWSQL02 is over that limit in this test, it is the DWSQL02 time plus 5%. CHECK means the slowest run is below the average, so one was mistyped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2 Nightly load**

| Test 2: nightly load for Monday, May 25, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type into the yellow cells as hours:minutes:seconds, for example 4:52:31. The whole-job time decides. The steps are optional and show where time went. |   |   |   |   |   |   |
| Whole job | DWSQL02 (today) | DWSQL03 at 130 | DWSQL03 at 160 | Retest, Jun 13 |   |   |
| Time for the whole job (step 0) |   |   |   |   |   |   |
| Finish time if it starts at 1:15 am |   |   |   |   |   |   |
| Ready by 5:30 am? |   |   |   |   |   |   |
| Limit used |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |
| Limit used: 4:15:00. If DWSQL02 takes longer than that on the same night, it is the DWSQL02 time plus 2%. If Settings says 5:30 is firm, it is always 4:15:00. |   |   |   |   |   |   |
| Step | Mondays, Mar 2026, average | Mondays, May 2025, average | DWSQL02 (today) | DWSQL03 at 130 | DWSQL03 at 160 | Retest, Jun 13 |
| 010 Land 852 files | 0:07:34 | 0:08:42 |   |   |   |   |
| 020 Stage POS and on-hand (852) | 0:32:20 | 0:54:40 |   |   |   |   |
| 030 Stage ERP orders and shipments | 0:11:36 | 0:13:26 |   |   |   |   |
| 040 Stage greenhouse production | 0:03:53 | 0:04:33 |   |   |   |   |
| 050 Load dimensions | 0:07:08 | 0:07:46 |   |   |   |   |
| 060 Load FactStoreSales | 0:54:28 | 1:21:26 |   |   |   |   |
| 070 Load FactStoreInventory | 0:32:35 | 0:47:54 |   |   |   |   |
| 080 Load FactOrderLine | 0:08:14 | 0:10:12 |   |   |   |   |
| 090 Load FactShipment | 0:07:19 | 0:09:16 |   |   |   |   |
| 100 Load FactShrinkCredit | 0:05:27 | 0:06:17 |   |   |   |   |
| 110 Build weekly and district aggregates | 0:20:03 | 0:27:38 |   |   |   |   |
| 120 Index and statistics maintenance | 0:13:29 | 0:16:24 |   |   |   |   |
| 130 Publish report snapshots | 0:03:56 | 0:04:10 |   |   |   |   |
| Whole job, average | 3:28:00 | 4:52:24 |   |   |   |   |
| Whole job, longest | 3:31:34 | 4:55:56 |   |   |   |   |
| Finish time, longest | 04:46 | 06:10 |   |   |   |   |
| March and May are DWSQL01, from the SQL Agent job history: four Mondays each (Mar 2-23, 2026 and May 5-26, 2025). All four Mondays in May 2025 finished after 5:30 am. |   |   |   |   |   |   |

**Sheet: 3 Monday morning**

| Test 3: Monday morning |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type into the yellow cells: bursts and errors first, then seconds for each item. Count every run that started in the measured hour, steady and burst together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A run counts only with all 12 bursts and no errors. Otherwise the results show REPEAT. If a script fails every time on DWSQL03, type 9999 for it and do not count its errors. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Is the run valid? |   |   |   |   | DWSQL02 (today) |   |   |   | DWSQL03 at 130 |   |   | DWSQL03 at 160 |   |   | Retest, Jun 13 |
| Bursts completed in the measured hour (12) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Errors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run valid? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Name | Tier | Limit (s) |   | DWSQL02 (today) |   | Limit used (s) |   | DWSQL03 at 130 |   |   | DWSQL03 at 160 |   |   | Retest, Jun 13 |
|   |   |   | Average | Slowest | Average | Slowest | Average | Slowest | Average | Slowest | Result | Average | Slowest | Result | Average |
| T01 | Store Replenishment Worklist | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T02 | Daily Store Sell-Through | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T03 | Store On-Hand and Days of Supply | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T04 | Truck Load Plan by Route | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T05 | Pick Ticket Summary by Bay | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T06 | Merchandiser Daily Visit Sheet | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T07 | Banner Sales Scorecard | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T08 | Availability by Item and Greenhouse Zone | 1 | 10 | 45 |   |   |   |   |   |   |   |   |   |   |   |
| T11 | Spring Season Dashboard: units by item | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T12 | Spring Season Dashboard: sell-through % by district | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T13 | Spring Season Dashboard: days of supply by store | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T14 | Spring Season Dashboard: units by category | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T15 | Spring Season Dashboard: sales by week | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T16 | Spring Season Dashboard: sales by banner | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T17 | Spring Season Dashboard: plan by week | 1 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| T24 | Store Sell-Through Week over Week | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T25 | Out-of-Stock Alerts by District | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T26 | Comp Store Sales by District | 2 | 30 | 120 |   |   |   |   |   |   |   |   |   |   |   |
| T28 | Merchandiser Coverage Dashboard: sales per hour by district | 2 | 5 | 20 |   |   |   |   |   |   |   |   |   |   |   |
| The slowest run is the slowest of the whole hour, so one bad run can fail an item. Look at the Extended Events file before calling it a fluke, and write the cause in the Log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the 3 and the 20 come from: Monday mornings on DWSQL01, 7 to 9 am, from the monitor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monday |   | Running at once, average of busiest hour |   |   | Running at once, most |   | Open sessions, most |   | CPU %, busiest hour |   |   |   |   |   |   |
| May 5, 2025 |   | 3.06 |   |   | 19 |   | 96 |   | 49.4 |   |   |   |   |   |   |
| May 12, 2025 |   | 2.98 |   |   | 20 |   | 96 |   | 55 |   |   |   |   |   |   |
| May 19, 2025 |   | 2.61 |   |   | 17 |   | 88 |   | 48.5 |   |   |   |   |   |   |
| May 26, 2025 |   | 2.59 |   |   | 16 |   | 80 |   | 45.3 |   |   |   |   |   |   |
| March 2, 2026 |   | 1.36 |   |   | 11 |   | 51 |   | 28.1 |   |   |   |   |   |   |
| March 9, 2026 |   | 1.71 |   |   | 12 |   | 60 |   | 27.9 |   |   |   |   |   |   |
| March 16, 2026 |   | 1.67 |   |   | 14 |   | 61 |   | 31.3 |   |   |   |   |   |   |
| March 23, 2026 |   | 1.71 |   |   | 14 |   | 64 |   | 29.3 |   |   |   |   |   |   |
| Open sessions are mostly idle, so they are not the number to copy. If May 2026 comes out busier, raise the 3 and the 20 to match before the test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: All reports**

| How the test items were picked |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every item in the Report Catalog, by time used on DWSQL01 in the four weeks Mar 2-29, 2026. Dashboards show the average of their slowest tile. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Report ID | Report | Type | Tier | Status | Runs | Hours | Share of report time | Average (s) | Average limit (s) | Average as % of limit | In the test? | Hours the test covers | Why, or why not |
| PBI-002 | Spring Season Dashboard | Power BI DirectQuery | 1 | Active | 9720 | 48.4 | 0.2677 | 4.7 | 5 | 0.94 | Yes | 48.4 | Tier 1. All 7 tiles, each its own test. T11-T17 |
| RPT-002 | Daily Store Sell-Through | SSRS | 1 | Active | 3804 | 12.01 | 0.0664 | 11.37 | 10 | 1.137 | Yes | 12.01 | Tier 1; over its limit today, not on the known list. T02 |
| RPT-001 | Store Replenishment Worklist | SSRS | 1 | Active | 4427 | 9.52 | 0.0527 | 7.74 | 10 | 0.774 | Yes | 9.52 | Tier 1. T01 |
| RPT-009 | Store Sell-Through Weekly (old) | SSRS | 2 | Retired 3/13/26 | 573 | 7.75 | 0.0429 | 48.66 | 30 | 1.622 | No |   | Retired Mar 13. RPT-005 took its place and is in the test |
| PBI-003 | Merchandiser Coverage Dashboard | Power BI DirectQuery | 2 | Active | 2827 | 7.19 | 0.0398 | 3.21 | 5 | 0.642 | Yes | 2.52 | Top user of server time; heaviest of its 5 tiles. T28 |
| RPT-021 | Merchandiser Daily Visit Sheet | SSRS | 1 | Active | 5696 | 5.88 | 0.0325 | 3.72 | 10 | 0.372 | Yes | 5.88 | Tier 1. T06 |
| RPT-004 | Out-of-Stock Alerts by District | SSRS | 2 | Active | 1199 | 5.1 | 0.0282 | 15.3 | 30 | 0.51 | Yes | 5.1 | Top user of server time. T25 |
| RPT-003 | Store On-Hand and Days of Supply | SSRS | 1 | Active | 3036 | 5.09 | 0.0282 | 6.04 | 10 | 0.604 | Yes | 5.09 | Tier 1. T03 |
| RPT-013 | Pick Ticket Summary by Bay | SSRS | 1 | Active | 7811 | 5.06 | 0.028 | 2.33 | 10 | 0.233 | Yes | 5.06 | Tier 1. T05 |
| RPT-035 | Availability by Item and Greenhouse Zone | SSRS | 1 | Active | 5349 | 4.7 | 0.026 | 3.16 | 10 | 0.316 | Yes | 4.7 | Tier 1. T08 |
| RPT-026 | Comp Store Sales by District | SSRS | 2 | Active | 563 | 4.32 | 0.0239 | 27.65 | 30 | 0.9217 | Yes | 4.32 | Top user of server time. T26 |
| RPT-012 | Truck Load Plan by Route | SSRS | 1 | Active | 3556 | 4.25 | 0.0235 | 4.3 | 10 | 0.43 | Yes | 4.25 | Tier 1. T04 |
| RPT-005 | Store Sell-Through Week over Week | SSRS | 2 | Active | 602 | 4.14 | 0.0229 | 24.78 | 30 | 0.826 | Yes | 4.14 | Top user of server time; took over from RPT-009 on 3/13. T24 |
| RPT-025 | Banner Sales Scorecard | SSRS | 1 | Active | 1624 | 4.01 | 0.0222 | 8.89 | 10 | 0.889 | Yes | 4.01 | Tier 1. T07 |
| PBI-006 | Store Sales Dataset (weekly grain) | Power BI import | 2 | Active | 28 | 3.23 | 0.0179 | 415.47 | 1200 | 0.3462 | Yes | 3.23 | Top user of server time. T29 |
| RPT-027 | Item Ranking by Banner | SSRS | 2 | Active | 504 | 3.08 | 0.017 | 22 | 30 | 0.7333 | Yes | 3.08 | Top user of server time. T27 |
| RPT-028 | Promo Lift Analysis | SSRS | 2 | Active | 135 | 2.83 | 0.0157 | 75.44 | 30 | 2.5147 | Yes | 2.83 | Known to be over its limit. T18 |
| PBI-005 | Shipments Dataset | Power BI import | 2 | Active | 56 | 2.72 | 0.015 | 174.63 | 1200 | 0.1455 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-052 | Order Fill Rate | SSRS | 2 | Active | 923 | 2.64 | 0.0146 | 10.31 | 30 | 0.3437 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-030 | Weather-Adjusted Sales | SSRS | 3 | Active | 100 | 2.52 | 0.0139 | 90.66 | 120 | 0.7555 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-029 | Season to Date vs Plan | SSRS | 2 | Active | 479 | 2.15 | 0.0119 | 16.17 | 30 | 0.539 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| EXT-001 | Forecast Vendor Feed | Extract | 2 | Active | 28 | 2.15 | 0.0119 | 276.1 | 1200 | 0.2301 | Yes | 2.15 | Longest of the scheduled extracts. T30 |
| RPT-022 | Merchandiser Hours vs Sales | SSRS | 2 | Active | 380 | 2.14 | 0.0118 | 20.26 | 30 | 0.6753 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-051 | Open Order Backlog | SSRS | 2 | Active | 1391 | 1.93 | 0.0107 | 4.99 | 30 | 0.1663 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-018 | Short Ship Report | SSRS | 2 | Active | 743 | 1.9 | 0.0105 | 9.2 | 30 | 0.3067 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-006 | Suggested Order vs Actual | SSRS | 2 | Active | 335 | 1.69 | 0.0093 | 18.21 | 30 | 0.607 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-010 | Store Profile | SSRS | 2 | Active | 9387 | 1.69 | 0.0093 | 0.65 | 30 | 0.0217 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-047 | Store Shrink Accrual | SSRS | 2 | Active | 126 | 1.59 | 0.0088 | 45.44 | 30 | 1.5147 | Yes | 1.59 | Known to be over its limit. T21 |
| RPT-017 | Route Stop Detail | SSRS | 2 | Active | 4825 | 1.58 | 0.0087 | 1.18 | 30 | 0.0393 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-033 | Market Basket Pairs | SSRS | 3 | Active | 18 | 1.57 | 0.0087 | 314.63 | 120 | 2.6219 | Yes | 1.57 | Known to be over its limit. T22 |
| RPT-011 | Aged Store Inventory | SSRS | 3 | Active | 86 | 1.29 | 0.0071 | 54.06 | 120 | 0.4505 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-046 | Scan-Based Inventory Valuation | SSRS | 2 | Active | 73 | 1.22 | 0.0067 | 60.02 | 30 | 2.0007 | Yes | 1.22 | Known to be over its limit. T20 |
| RPT-032 | New Item Performance | SSRS | 2 | Active | 212 | 1.2 | 0.0066 | 20.31 | 30 | 0.677 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| PBI-004 | Shrink Dashboard | Power BI DirectQuery | 3 | Active | 339 | 1.11 | 0.0061 | 5.76 | 5 | 1.152 | Yes | 0.54 | Over its limit today, not on the known list. T23 |
| RPT-015 | On-Time Delivery by Carrier | SSRS | 2 | Active | 299 | 1.05 | 0.0058 | 12.62 | 30 | 0.4207 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| PBI-008 | Orders Dataset | Power BI import | 2 | Active | 28 | 0.96 | 0.0053 | 122.92 | 1200 | 0.1024 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-016 | Freight Cost per Rack | SSRS | 2 | Active | 186 | 0.91 | 0.005 | 17.55 | 30 | 0.585 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-034 | Banner Business Review Packet | SSRS | 2 | Active | 50 | 0.9 | 0.005 | 65.14 | 30 | 2.1713 | Yes | 0.9 | Known to be over its limit. T19 |
| RPT-036 | Crop Schedule vs Actual | SSRS | 2 | Active | 298 | 0.85 | 0.0047 | 10.26 | 30 | 0.342 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-008 | UPC Cross-Reference Lookup | SSRS | 2 | Active | 14359 | 0.85 | 0.0047 | 0.21 | 30 | 0.007 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-045 | Credits and Deductions Aging | SSRS | 2 | Active | 236 | 0.78 | 0.0043 | 11.96 | 30 | 0.3987 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| EXT-002 | LKW Vendor Portal Extract | Extract | 2 | Active | 28 | 0.76 | 0.0042 | 98.06 | 1200 | 0.0817 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-042 | Lot Trace | SSRS | 2 | Active | 357 | 0.59 | 0.0033 | 5.9 | 30 | 0.1967 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-048 | Invoice Register | SSRS | 2 | Active | 402 | 0.57 | 0.0032 | 5.14 | 30 | 0.1713 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| EXT-003 | BRS Inventory Adjustment File | Extract | 2 | Active | 28 | 0.55 | 0.003 | 71.2 | 1200 | 0.0593 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-043 | Pay-by-Scan Settlement | SSRS | 1 | Active | 228 | 0.54 | 0.003 | 8.49 | 10 | 0.849 | Yes | 0.54 | Tier 1. T09 |
| RPT-040 | Labor Hours by Zone | SSRS | 2 | Active | 266 | 0.52 | 0.0029 | 6.98 | 30 | 0.2327 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-037 | Production Shrink by Crop | SSRS | 2 | Active | 195 | 0.46 | 0.0025 | 8.43 | 30 | 0.281 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-014 | Rack and Shelf Return Balance | SSRS | 3 | Active | 151 | 0.41 | 0.0023 | 9.72 | 120 | 0.081 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-044 | Monthly Gross Margin by Banner | SSRS | 1 | Active | 28 | 0.33 | 0.0018 | 42.04 | 10 | 4.204 | Yes | 0.33 | Tier 1; known to be over. T10 |
| RPT-038 | Space Utilization by Bay | SSRS | 3 | Active | 78 | 0.3 | 0.0017 | 13.8 | 120 | 0.115 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| PBI-007 | Greenhouse Labor Dataset | Power BI import | 3 | Active | 28 | 0.3 | 0.0017 | 38.12 | 1200 | 0.0318 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| EXT-004 | GL Summary Export | Extract | 2 | Active | 28 | 0.26 | 0.0014 | 33.48 | 1200 | 0.0279 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-007 | Store Reset Tracker | SSRS | 3 | Active | 43 | 0.26 | 0.0014 | 21.47 | 120 | 0.1789 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-019 | Dock Door Utilization | SSRS | 3 | Active | 22 | 0.2 | 0.0011 | 32.46 | 120 | 0.2705 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-023 | Store Photo Compliance | SSRS | 3 | Active | 70 | 0.12 | 0.0007 | 6.29 | 120 | 0.0524 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |
| RPT-031 | Price Change History | SSRS | 3 | Active | 235 | 0.12 | 0.0007 | 1.86 | 120 | 0.0155 | No |   | Not Tier 1, not known to be over, and under 3 hours in four weeks |

… (18 more rows in the original file)

**Sheet: Settings**

| Limits and rules |   |   |   |
|---|---|---|---|
| These are fixed when the plan is signed. Change one only with Sean's written OK, and only before the first test run. |   |   |   |
| Limit, from Reporting Service Expectations rev. 4 | Average (s) | Slowest single run (s) | Note |
| Tier 1 | 10 | 45 | Work stops without it |
| Tier 2 | 30 | 120 | Used every day or week to manage |
| Tier 3 | 120 | none | Occasional use. Type the slowest run anyway |
| Dashboard tile | 5 | 20 | Any tier, each tile |
| Extract or refresh | 1200 | 1800 | Any tier, from the start of the job |
| Nightly load | Value |   | Note |
| Load starts | 01:15 |   | Reporting Service Expectations, section 1 |
| Data ready by | 05:30 |   | Reporting Service Expectations, section 1 |
| Longest load that is on time | 4:15:00 |   | 5:30 less 1:15 |
| Rule | Value |   | Note |
| Allowance when held to today's server: reports | 0.05 |   | Two runs of the same thing never take exactly the same time |
| Allowance when held to today's server: nightly load | 0.02 |   | A five-hour job varies less than a ten-second one |
| Must the load make 5:30 even if today's server cannot? | No |   | Sean's choice. "No" follows Expectations section 5. "Yes" makes 4:15:00 a firm limit |
| Mark as "slower than today" when slower than DWSQL02 by more than | 0.25 |   | A mark, not a fail. Listed in the write-up |
| and by more than (seconds) | 1 |   | Keeps very short queries from being marked |
| Counts as slower at 160 than at 130 when slower by more than | 0.1 |   | Compatibility level rule |
| and by more than (seconds) | 0.5 |   | Compatibility level rule |
| Saving in total run time that 160 has to show | 0.1 |   | Compatibility level rule. Each item's average x runs per week, added up |
| Bursts in the measured hour of the Monday run | 12 |   | One every five minutes |

**Sheet: Log**

| Log |   |   |   |   |   |
|---|---|---|---|---|---|
| Anything that went wrong, anything that was changed, and any run that was repeated. |   |   |   |   |   |
| Date and time | Server | Test | What happened | What was changed or repeated | Who |
