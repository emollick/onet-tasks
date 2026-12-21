# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_to\_Rosa\_warehouse\_loads.docx

[Open the file](output/Memo_to_Rosa_warehouse_loads.docx) · Word document, 39 KB

**Memo**

**To:** Rosa Butler, Controller **From:** Data Warehouse **Date:** May 12, 2026  
**Subject:** Replacing the nightly warehouse loads

I recommend three lanes of work side by side in place of Sean's one chain, and the credit file cut on the fourth business day instead of the 1st. It uses the same server and sources and costs nothing new. **Please do not go with the 7-day reload.** It would have stopped 4 of Evelyn's 64 corrections and made Eric's board late on 90 more mornings.

**One thing needs your OK by Friday.** We throw away telemetry messages after adding them up. Exhibit C says we keep the data behind an invoice for 90 days after its date. The vendor holds 45 days, so April 1 starts to go on Saturday. Copying what they still have takes about 9 hours and costs nothing. Data from before about March 28, behind the February and March invoices, is already gone except for our daily totals.

##### What changes, on this year's logs (January 2 to May 11)

|                                                                 | **Were**      | **Would have been** | **With only the 7-day reload** |
|-----------------------------------------------------------------|---------------|---------------------|--------------------------------|
| Board up by 5:30, of 130 mornings                               | 101           | **130**             | 11                             |
| Board by 5:30 with tickets as of 4:00 or later                  | 0             | **130**             | 0                              |
| Finance cube up by 6:00, of 130 mornings                        | 101           | **124**             | 35                             |
| Credits fixed after billing that would have been stopped, of 64 | \-            | **59**              | 4                              |
| Wednesday, April 15: board / cube                               | 4:51 / 5:14   | **4:35 / 2:17**     | \-                             |
| Friday, May 1 (close): board / cube                             | 10:56 / 11:25 | **4:36 / 7:06**     | \-                             |

The board stops waiting for the ERP, because nothing on it comes from accounting. The six mornings the cube still misses are the four closes and two nights the ERP hung. Sundays and the five job failures stop being late mornings.

##### What the 64 corrections really were

| **Cause**                               | **Credits** | **7-day reload stops** | **Process stops** | **What fixes it**                                                                |
|-----------------------------------------|-------------|------------------------|-------------------|----------------------------------------------------------------------------------|
| Office changed the service record later | 29          | 0                      | 26                | ServiceTrail does not flag these edits. We re-read the lines every evening       |
| Signal came in late                     | 15          | 4                      | 15                | Exhibit C says missing readings are not downtime. We bill them as downtime today |
| Unit move keyed late                    | 11          | 0                      | 9                 | Recount every day back to when the unit really moved                             |
| Last day of the month not over          | 9           | 0                      | 9                 | It ends at 9:00 AM on the 1st for most. Cut after it is in                       |
| **Total**                               | **64**      | **4**                  | **59**            |                                                                                  |

Evelyn's notes put 47 of these down to telemetry. Fifteen were. In all, the corrections took back a net \$75,473 of credit we should not have given. The five we would still miss were changed on business day 6 or later, and they would show as a correction line on the next invoice. The billed number itself never moves again.

##### Who is not getting what they asked for

| **Who**   | **Asked for**                                       | **Gets instead**                                                                                                        | **Why**                                                                                                                               |
|-----------|-----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Evelyn    | Credit file at 8:00 on the 1st, invoices on the 2nd | Drafts from 10:15 on the 1st. Final at 8:00 on business day 4, invoices on day 5. A list of anything that changes later | The month is not over at 8:00 on the 1st. That file would stop 39 of the 64. Day 2 stops 50, day 4 stops 59, and day 5 or 6 adds none |
| Peggy     | Cube at 6:00 on close mornings                      | Between 6:46 and 7:40 on this year's four, against about 11:00 to noon now. Yesterday's cube stays up until then        | The close posts until 4:30 to 5:25 and nobody may read the ERP before that. Loading and building takes 2 h 20                         |
| Amy       | Late moves handled, however late                    | Handled back to the real date. Keyed after 5:30 PM on day 3, they miss that invoice                                     | The bill has to close sometime                                                                                                        |
| Telemetry | 7-day reload                                        | We pull whatever is new since the last pull, however old                                                                | Catches every late message, not just the last week's, without 48 more minutes a night                                                 |

Eric gets everything he asked for. Our calls to ServiceTrail are capped so April 18 cannot happen again. The three customers' files go out about 10:10 on their own day. Every one of Oscar's rules holds on all 130 nights. The bank certificate makes its noon deadline on day 5.

##### Decisions I need from you

1.  **Copy the vendor's 45 days of messages now.** Yes or no by Friday, May 15.

2.  **Bill on business day 5.** Cash comes in about three business days later. It stays inside the contract's 10th. If that is too slow, invoices on day 3 would stop 50 of the 64.

3.  **Set a day 3 deadline:** moves by 5:30 PM, service line edits by 8:00 PM. It covers Amy, Mora and Langley for moves, and Langley, Tiger, Mora and Hall for edits. It has to come from you.

4.  **Stop charging ourselves for missing readings,** as Exhibit C reads. This is your call as a contract matter. Without it the process stops 57, not 59.

5.  **Name who gets called at night.** Five jobs failed this year, and each sat 3 to 6 hours until someone came in.

**For Peggy:** the certificate and the invoices disagreed because they were cut on different days from numbers that kept moving. From here both read one locked copy. I have not measured how far off the February and March certificates were. She should decide what to tell Mr. Abebe about those, and ask how he wants later corrections shown. Utilization in her morning cube will stop at the last finished contract day, so for most customers it will run a day behind what she sees now. If she must have the cube by 6:00 on close mornings, the close would have to finish by about 3:40. Oscar can say whether posting could start earlier that night.

**How sure I am:** the times come from this year's logs, replayed, not from a running system. The counts hold with every step 25% slower. They assume a failed job works on the automatic second try, as all five did when rerun by hand. I would run the new process beside Sean's through one full month end before we turn his off. Oscar also needs to confirm we may read the ERP in the daytime. If not, the counts do not change.

## Warehouse\_load\_flow\_wall\_drawing.pdf

[Open the file](output/Warehouse_load_flow_wall_drawing.pdf) · PDF, 15 KB

```
Red Fork warehouse loads: the whole flow
Three lanes side by side instead of one chain. All times Central. Step numbers match the workbook, tab 3.
Lane C: field side. Never waits for the ERP
Lane B: ERP connection 2
Lane A: ERP connection 1, GL and cube
One job at a time in each lane, so never more than three on the server and two in the ERP.
WHERE IT COMES FROM
PULL: when it starts
LOAD
WHAT GOES OUT
TO WHOM, BY WHEN
LANDING SHARE: every pull leaves a file and a receipt here first
Stays up Sunday 00:00 to 04:00 while the database is closed
Telemetry feed
Asked by RECEIVED time.
Vendor keeps 45 days
ServiceTrail
900 calls an hour for everyone. We
take 400 at night, about 100 around
04:05, none from 05:30 to 20:00
ERP
Read only with Oscar's flag up. Two
connections, no more
P10 Messages
00:30, 04:00 and 09:20. Everything new since the
last pull, however old the day
P07 Work order list
20:00 and 04:05. Orders changed since the last list
P08 Lines, changed orders
After the board, about 04:35
P09 Evening line re-read
After P07 at 20:00. Every order that can still
change a bill. Catches office edits ServiceTrail
does not flag
P01 P02 P03 Units, contracts, moves
17:30 and 08:45
P04 Invoices
ERP flag up
P06 Parts
After P04
P05 GL
ERP flag up
L04 Messages
Kept 13 months. Repeats dropped.
Latest running / not running
L05 Run hours
By each customer's contract day:
midnight, 7:00 or 9:00
L07 Availability
No data is not downtime (Exhibit C-1)
L06 Work orders
Headers first, for the board. Lines after.
Replaces all lines on an order
L11 Unit month
Hours, utilization, revenue per unit
L01 L02 L03 Unit assignments
Who had each unit, by the time it
moved
L08 Invoices
By batch. Safe to rerun
L10 Parts
By batch. Safe to rerun
L09 GL
Debits = credits first, then by batch
O2 Customer daily files
About 10:10. Changed days go again, marked
REVISION
O1 Dispatch board
About 04:35. Tickets as of 04:05, locations as of
17:30
O4 to O7 Month end
Drafts from the 1st. Cut on business day 4. Lock
when billed. Certificate from the lock. See the
strip below
O3 Finance cube
About 02:15 to 02:55. Sunday 05:10. Close 2 h
20 after the flag
moves
running or not
open tickets
The cube starts only when L08, L09, L10 and L11 are all in.
Yesterday's cube stays up until then.
11:00
Nellie Creek, Kiowa Flats, Hominy Creek
By SFTP, on the customer's own day
05:30
Eric Mason, dispatch
Seven days a week. Call is at 05:45
Day 4
Evelyn Lucas
Credit file at 08:00. Invoices on day 5
Day 5
Peggy Sanders, then the bank
Certificate to Nicholas Abebe by noon
06:00
Peggy Sanders, finance cube
Every day but close mornings, then about 06:45
to 07:40
What every load does
1. Starts on a clock, the ERP flag, or the step it needs.
2. Goes in whole or not at all.
3. Replaces a batch, an order or a unit-day. Never adds twice.
4. Passes on the days it changed, so later steps redo only those.
5. Old signal, late moves and line edits all come in this way.
THREE REAL NIGHTS, REPLAYED FROM THE LOGS
17:00
18:00
19:00
20:00
21:00
22:00
23:00
00:00
01:00
02:00
03:00
04:00
05:00
06:00
07:00
08:00
09:00
10:00
11:00
Ordinary night
into Wed, April 15
ERP flag 00:15
C
B
A
ERP posting and backup. Nobody reads
P01-L03
P07, P09 evening line re-read
P10 L04 L06 L05 L07 L11
P05, L09 GL
P04 L08 P06 L10
Board
P08 L06
O3
P01-L03
L05 L07
Board
04:35
was 04:51
Cube
02:17
was 05:14
Files
10:11
was 04:55, wrong day
Sunday
April 12
ERP flag 00:58
C
B
A
ERP posting and backup. Nobody reads
Database closed. Pulls only
P01-L03
P07, P09 evening line re-read
P10
P05
P04 P06
L09
L08 L10
Board
L11 P08 L06
O3
P01-L03
L05 L07
Board
04:35
was 08:25
Cube
05:08
was 08:47
Files
10:13
was 08:29, wrong day
Close night
into Fri, May 1
ERP flag 04:47
C
B
A
ERP posting and backup. Nobody reads
P01-L03
P07, P09 evening line re-read
P10 L04 L06 L05 L07
P05, L09 GL
P04 L08 P06 L10
Board
P08 L06
L11
O3
P01-L03
L05 L07
Board
04:36
was 10:56
Cube
07:06
was 11:25
Files
10:13
was 11:01, wrong day
Black = the output itself (board, cube or customer files). Red lines = due times 05:30 board, 06:00 cube, 11:00 customer files. "Wrong day" = files cut on the UTC day, not the customer's.
MONTH END: CREDITS, INVOICES, BANK CERTIFICATE
The 1st, 09:00
Last contract day ends for
nine o'clock customers. A
file at 08:00 cannot have it
The 1st, 10:15
O4 first draft to Evelyn.
New draft at 08:00 each
business day
Day 3, 17:30
Last moves keyed (Amy
and others)
Day 3, 20:00
Last service line edits
(office). P09 re-reads
every order
Day 4, 06:00
O5 BILLING CUT. Credit
file out by 08:00. Evelyn
proofs all day
Day 5, morning
Evelyn bills. Month
LOCKS. O6 certificate
built from the lock
Day 5, noon
Peggy sends the
certificate to Cherokee
Plains Bank
Next 90 days
O7 lists anything that
changed. Goes on the
next invoice as a line
Days are business days. Invoices and certificate read the same locked numbers, so they agree. Both go out by the 10th, as Exhibit C-4.1 asks.
Day 4 and not sooner: of this year's 64 corrections, a day 4 cut stops 59. Day 2 stops 50. The 1st stops 39. Reloading 7 days of telemetry in the old chain stops 4.
Mornings on time since January 2, of 130:   Board 101, would be 130.   Cube 101, would be 124.
WHEN SOMETHING IS LATE OR DIES
Any step fails
Two retries, 5 minutes apart, then a page to the person on call. Only the steps that need it stop.
Dies halfway
The half load undoes itself. Rerun puts the whole batch in. Nobody deletes by hand.
ERP flag late
Board is not touched. Yesterday's cube stays up. Peggy gets the new time at 05:30.
ServiceTrail down
Retry to 04:55. At 05:05 the board goes out on the 20:00 tickets, time in red. Text to Eric.
ServiceTrail limit hit
Our calls stop for an hour. The crews come first.
Signal missing
Hours show as "no data", not down. They fill in when the signal comes.
Customer file short
Goes at 10:30 with what is in. Revision next day.
GL out of balance
Nothing loads. Oscar and Rosa told. Yesterday's cube stays up.
```

## Warehouse\_load\_process\_model.xlsx

[Open the file](output/Warehouse_load_process_model.xlsx) · Excel workbook, 93 KB

**Sheet: 1 Start here**

| Warehouse loads: process model and counts |   |   |   |   |
|---|---|---|---|---|
| Red Fork Compression Rentals, LLC. Data through May 11, 2026. All times Central. |   |   |   |   |
| The answers | Were | Would have been | With 7-day reload only | Where |
| Mornings the dispatch board was up by 05:30, of 130 | 101 | 130 | 11 | Tab 10. Reload shown as added to Sean's chain |
| Mornings the board was up by 05:30 with tickets as of 04:00 or later | 0 | 130 | - | Tab 10 |
| Mornings the finance cube was up by 06:00, of 130 | 101 | 124 | 35 | Tab 10 |
| Credits fixed after billing that would have been stopped, of 64 | - | 59 | 4 | Tab 11, and tab 12 by billing day |
| Board, Wednesday April 15 | 2026-04-15 04:51 | 2026-04-15 04:35 | - | Tab 8 |
| Cube, Wednesday April 15 | 2026-04-15 05:14 | 2026-04-15 02:17 | - | Tab 8 |
| Board, Friday May 1 (close) | 2026-05-01 10:56 | 2026-05-01 04:36 | - | Tab 9 |
| Cube, Friday May 1 (close) | 2026-05-01 11:25 | 2026-05-01 07:06 | - | Tab 9 |
| The idea in five lines |   |   |   |   |
| 1. Three lanes instead of one chain. Lanes A and B are the two ERP connections. Lane C is the field side and never waits for the ERP. |   |   |   |   |
| 2. Each step starts on a clock, a flag or the step it needs. A failure stops only what depends on it. |   |   |   |   |
| 3. Pick up changes by when they reached us, not by when they happened. Then redo exactly the days they touch, however old. |   |   |   |   |
| 4. Nothing is added twice. Every load replaces a whole batch, order or unit-day, so a rerun is always safe. |   |   |   |   |
| 5. The month is cut once, on business day 4. Invoices and the bank certificate both read that cut. Later changes become a line on the next invoice. |   |   |   |   |
| Tabs |   |   |   |   |
| 2 Clock | Ordinary night, Sunday, close night and daytime, by the clock |   |   |   |
| 3 Steps | Every step: source, trigger, what it waits on, how it loads, what if it is late or dies. Oscar builds from this |   |   |   |
| 4 Month end | Credit, invoice and certificate cycle, with dates |   |   |   |
| 5 Who gets what | Asked for, gets, does not get, why |   |   |   |
| 6 Late or failed | Twenty-two things that go wrong and what happens |   |   |   |
| 7 Rules | Contract day, downtime, no data, call limits |   |   |   |
| 8 and 9 | The two nights, step by step, against what happened |   |   |   |
| 10 Mornings | All 130, with the counts |   |   |   |
| 11 The 64 credits | Cause, evidence and what would have stopped each |   |   |   |
| 12 Which day to cut | Why business day 4 |   |   |   |
| 13 Stress tests | What happens to the counts if timings are off |   |   |   |
| 14 Sean's jobs | Where J01 to J24 went |   |   |   |
| 15 Before and at cut-over | One-time work, with one item due this week, and the tests |   |   |   |
| 16 Assumptions, questions | What I assumed and who can confirm it |   |   |   |

**Sheet: 2 Clock**

| The day by the clock |   |   |   |
|---|---|---|---|
| All times Central. Ordinary times are typical for January 2 to May 11. Steps are on tab 3. |   |   |   |
| When | Starts | What runs | What people see |
| ORDINARY NIGHT |   |   |   |
| 17:30 | Clock, ERP flag still up | Lane B: P01, P02, P03, then L01, L02, L03. Done about 18:05 | Moves keyed by 17:30 are on the morning board |
| 20:00 | Clock | Lane C: P07, then P09 for 1 to 5 hours at no more than 400 calls an hour | Crews keep at least 168 of the 900 calls free in the busiest evening hour we have on record |
| 00:30 | Clock, after P09 | Lane C: P10, L04, L06, L05, L07, then L11. Done about 01:55 to 02:35 |   |
| About 00:00 to 01:10 | ERP flag | Lane A: P05, L09. Lane B: P04, L08, P06, L10. O3 when all four inputs are in | Cube ready about 02:15 to 02:55. Due 06:00 |
| 04:00 / 04:05 | Clock. No ERP needed | Lane C: P10, P07, L04, L06 (headers), O1 | Board up about 04:35, tickets as of 04:05. Due 05:30 |
| 04:35 | After O1 | Lane C: P08, L06 (lines) |   |
| 05:35 | Clock | O8 morning note | One message: what is up, what is late |
| SUNDAY (database closed midnight to 04:00) |   |   |   |
| Before 04:00 | Same clocks and flag | P09, P10, P05, P04, P06 write to the landing share. No loads | Those pulls would not count against Oscar's three, but the plan stays inside three anyway |
| 04:00 | Database opens | Lane A: L09. Lane B: L08, L10. Lane C: board first, then L11, P08, L06 | Board about 04:35. Cube about 05:10 |
| 09:20 | Clock | As every day. Picks up the late signal, moves and line edits the night run would have done | Sunday cube shows utilization as of Saturday's 10:10 run |
| CLOSE NIGHT (last night of the month) |   |   |   |
| 00:30 to 02:00 | Clock | Lane C as usual. Nothing in it waits for the ERP |   |
| 04:00 | Clock | Board as usual | Board about 04:35 |
| 04:29 to 05:24 this year | ERP flag | Lane A: P05 55 min, L09 58 min. Lane B: P04, L08, P06, L10. L11 in lane C. O3 last | Cube 2 h 16 to 2 h 21 after the flag: 06:46 to 07:40. Yesterday's cube stays up, marked, until then |
| 10:15 on the 1st | After O2 | O4 first credit draft. The last contract day of the month ended at 09:00 | Evelyn can start proofing |
| DAYTIME, EVERY DAY |   |   |   |
| 08:45 | Clock, ERP flag up | Lane B: P01 to P03, L01 to L03 |   |
| 09:20 | Clock. Last contract day ends 09:00, a message can take 20 minutes to show | Lane C: P10, L04, L05, L07, O2, O7 | Customer files sent about 10:10. Due 11:00 |
| 05:30 to 20:00 | - | No ServiceTrail calls at all | On weekdays the crews alone reach 800 to 929 calls an hour between 06:00 and 17:00 |

**Sheet: 3 Steps**

| Process model, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lane = one of the three jobs the server may run at once. A and B are also the two ERP connections. Steps in a lane run one after another, so a fourth job or a third connection cannot happen. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Name | Replaces | What it does | Read from | How it is read | Starts when | Waits for | Lane | How it loads | Minutes, ordinary | Minutes, close night | If it is late | If it dies halfway | Sunday |
| PULLS. Each pull writes a file and a short receipt (from, to, row count, finished) to the landing share. No load starts without a finished receipt. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P01 | Unit master | J01 | Copies the list of 268 units | ERP | Full copy, every time | Clock 17:30 and 08:45, only if the ERP flag is up | Nothing | B | File only. L01 loads it | 4 | 4 | 17:30 run not finished by 18:45: stop it, ERP posting starts at 19:00. The night uses the 08:45 copy | Drop the part file, pull again from the start | Same |
| P02 | Contracts, customers and terms | J02 | Copies contract headers, customers, and the Attachment C-1 terms: contract day start, guarantee, daily file yes/no | ERP. If the ERP does not hold the C-1 terms, a one-page terms file Amy keeps on the landing share | Full copy, every time | After P01 | Nothing | B | File only. L02 loads it | 4 | 4 | As P01 | As P01 | Same |
| P03 | Unit moves | J03 | Brings in moves keyed since the last pull, with the effective time Amy typed | ERP | Changed only, by entered\_at, starting one day before the last good pull | After P02 | Nothing | B | File only. L03 loads it | 5 | 5 | As P01. On business day 3 the 17:30 run is the last one that counts for billing | As P01. The one-day overlap makes a repeat harmless | Same |
| P04 | Invoices | J04 | Invoices posted that night | ERP | Changed only, by posting batch since the last batch loaded | ERP flag up | Nothing | B | File only. L08 loads it | 13 | 32 | Flag not up by 03:30 (05:30 on a close night): page Oscar | Drop the part file, pull the same batches again | Runs behind the flag before 04:00. Goes to the landing share and waits |
| P05 | GL lines | J05 | GL lines posted that night | ERP | Changed only, by posting batch. The last batch is not taken until every batch before it is in | ERP flag up | Nothing | A | File only. L09 loads it | 22 | 55 | As P04 | As P04. Jan 14 deadlock was this step | As P04 |
| P06 | Parts issues and receipts | J06 | Parts transactions posted that night | ERP | Changed only, by posting batch | After P04 and L08 on a weekday | P04 done, so lane B never holds two ERP connections | B | File only. L10 loads it | 16 | 24 | As P04 | As P04 | Runs straight after P04, before 04:00 |
| P07 | Work order list | J07 | Order headers changed since the last good list: unit, status, completed time | ServiceTrail, list call | Changed only, modifiedSince = start of the last good list less 10 minutes. UTC. Keep asking for pages until one comes back short | Clock 20:00 and 04:05 | Nothing. Never waits on the ERP | C | File only. L06 loads it | 9 | 9 | 04:05 run: try again on failure until 04:55. Then O1 goes out on the last good list | Pull again from the same start time. 1 or 2 calls | Same. At 04:05 the database is open again |
| P08 | Lines for orders changed overnight | J08 | Full set of lines for each order P07 returned at 04:05 | ServiceTrail, one call per order | Whole order each time | After O1 | P07 (04:05). Must start by 05:30 or it waits for P09 that evening | C | File only. L06 loads it | 16 | 16 | Customer files go with the lines we hold. Late lines go out next day as a revision | Carry on from the last order finished | After L11 |
| P09 | Evening line re-read | New | Re-reads the lines on every order that could still change a bill, because an office edit to a line does not move the order's modified time (900 of the 944 office line edits since Dec 24 left it alone) | ServiceTrail, one call per order | Whole order. In this order: (1) changed since 04:05, (2) open now or completed in a month not yet billed, (3) one seventh of the billed orders still inside 90 days, so each is checked weekly | After P07 at 20:00 | P07 (20:00) | C | File only. L06 loads it | 55 to 300 | 265 on April 30 | Stop at 03:30 whatever is left. On the night before the billing cut, groups 1 and 2 must finish or the cut is held | Carry on from the last order finished. Order not found (404): mark it deleted, do not retry | Same. Files wait for 04:00 |
| P10 | Telemetry messages | J09 | Every message that arrived since the last pull, whatever day it is about | Telemetry feed | Changed only, by RECEIVED time, from 20 minutes before the end of the last pull up to now. The feed can run 10 minutes behind its own received time, so the overlap is needed | Clock 00:30, 04:00 and 09:20 | Nothing | C | File only. L04 loads it | 8 / 2 / 3 | 8 / 2 / 3 | Retry every 5 minutes. Board goes at 05:05 and customer files at 10:30 with what is in, marked with the time | Pull the same window again. L04 drops the repeats | 00:30 file waits for 04:00 |
| LOADS. Each load is one piece of work: it all goes in or none of it does. The "pulled up to" marks move only after the load finishes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L01 | Units | J10 | Keeps unit history: horsepower, model, segment, yard, status. Running or not comes OFF this list and goes to L04 | P01 file | - | After P01-P03 finish | P01 | B | Match on unit. New version only when one of those five changes. This stops the 31,524 rows growing | 10 | 11 | Next loads use the last good list | Undo is automatic. Run it again | 17:30 and 08:45 as usual |
| L02 | Contracts and terms | J11 | Contract, customer, and terms with from and to dates, so an old month keeps the terms it was billed on | P02 file | - | After L01 | P02 | B | Match on contract. Names overwrite. Terms add a dated version | 5 | 5 | As L01 | As L01 | Same |
| L03 | Unit assignments | J12 | Works out which contract each unit was on, minute by minute, from the effective times | All moves held | - | After L02 | P03, L01, L02 | B | Rebuild the whole list from every move, swap it in, and write out the unit-days that changed so L05 and L07 redo them | 6 | 6 | L05 goes ahead with the last good list | As L01 | Same |
| L04 | Messages and running status | J09 | Keeps every message. Sets the latest running / not running for each unit | P10 file | - | After P10 | P10 | C | Add if new. Match on unit + device sequence number, so resent messages drop out. Writes out the unit-days touched, however old | 8 / 3 / 3 | 8 / 3 / 3 | See P10 | As L01. Repeats are harmless | 00:30 file loads with the 04:00 one |
| L05 | Run hours by contract day | J13 | Cuts messages into each customer's contract day: midnight, 7:00 or 9:00 Central. Splits the day at the set or release time. Four buckets: running, not running, excused later by L07, no data | Messages, assignments | - | After L06 at night, after L04 at 09:20 | L04, L03 | C | Replace whole unit-days, only those touched. Contract comes from L03 every time, never stamped once and left | 25 | 26 | 09:20 run must end by 10:15 for the files | Run again. Same days, same answer | Night run skipped. The 09:20 run does it |
| L06 | Work orders and lines | J15 | Orders, lines and downtime hours by code | P07, P08, P09 files | - | Headers: after P07 at 04:05. Lines: after P08, and at night after P09 and L04 | The matching pull | C | Headers: match on order number. Lines: take out every line held for the order and put in what ServiceTrail sent, so a deleted line goes too. List the unit-days touched | 13 to 17 | 13 to 17 | Board needs headers only. Lines wait | Run again | Night run moves to after P08 |
| L07 | Availability | J14 | Down hours by unit and contract day, by the Exhibit C rules on the Rules tab | L05, L06, L02 | - | After L05 | L05, L06 | C | Replace whole unit-days, only those touched. Billed months update here but the locked copy does not | 15 | 15 | See O2 and O5 | Run again | 09:20 run only |
| L08 | Invoices | J16 | Invoice lines | P04 file | - | After P04 | P04 | B | Take out the batch if any of it is there, then put the whole batch in. This is the cure for April 7 | 15 | 32 | Cube waits | Run again. No deleting by hand | Starts 04:00 |
| L09 | GL | J17 | GL lines | P05 file | - | After P05 | P05, all batches | A | Check debits = credits on the whole night first. Then by batch, as L08 | 25 | 58 | Cube waits. If it does not balance: hold, tell Oscar and Rosa | Run again | Starts 04:00 |
| L10 | Parts | J18 | Parts transactions | P06 file | - | After P06 | P06 | B | By batch, as L08 | 14 | 21 | Cube waits | Run again | After L08 |
| L11 | Unit month | J19 | Hours, availability, utilization and revenue by unit, for this month and last, through the last contract day finished | L05, L07, L08 | - | After L07 if L08 is done and it is before 03:40. Otherwise after O1 | L07, L08 | C | Build beside the old one and swap. Months already locked come from the locked copy | 14 | 14 | Not in by 05:15 on an ordinary morning: cube goes with the last good one, marked | Run again | After O1 |
| OUTPUTS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O1 | Dispatch board | J20 | Unit, where it is, running or not, open tickets. Prints "tickets as of 04:05" and "locations as of 17:30" on it | L06 headers, L04 status, L03, L01 | - | After L06 and L04 at 04:05 | L04, L06 (headers) | C | Build beside and swap, so the old board stays up until the new one is ready | 5 | 5 | 05:05: goes with the last good tickets, with the time in red. Text to Eric | Old board stays. Run again | Same time, same board |
| O2 | Customer daily files | J21 | Run hours and downtime by unit for the contract day that just ended. Any earlier day that changed goes in too, marked REVISION | L05, L07 | - | After L07 at about 10:10 | L07 (09:20 run) | C | New file each day, never overwritten. NELC, KIOW, HOMC by SFTP. Due 11:00 | 4 | 4 | 10:30: goes with what is in. Units without data are marked "no data", and the revision follows next day | Send again under the same name. Check receipt before and after | Same |
| O3 | Finance cube | J22 | Full process of the cube | L08, L09, L10, L11 | - | When all four are done | L08, L09, L10, L11 | A | Full process. Yesterday's cube stays up until this one finishes. Due 06:00 | 18 | 24 | 05:30 and not started: message to Peggy with the expected time (flag + 1 h 20, or + 2 h 20 on a close) | Yesterday's stays up. Run again | Starts about 04:50 |
| O4 | Credit draft | J23 | Credits so far, marked DRAFT, with what changed since the last draft. Lets Evelyn proof early | L07 | - | 10:15 on the 1st, then 08:00 each business day through day 3 | L07 | C on the 1st, then A | New file each time | 3 | 3 | Skip it. Next draft carries the changes | Run again | Goes out, read Monday |
| O5 | Billing cut | J23 | Freezes the closed month for all 268 units: contract hours, run, down, excused, no data, terms, credit. Credit file to Evelyn, draft certificate to Peggy | L07, L05, L03, L02 | - | 06:00 on business day 4 | Night run of L07, P09 groups 1 and 2, P03 of 17:30 on day 3 | A | Writes version 1 of the month. A recut makes version 2. Nothing is overwritten. Due 08:00 | 5 | - | Inputs missing at 07:30: hold, tell Evelyn and Rosa. No part file | Throw the version away and cut again | Never falls on one |
| O6 | Lock and bank certificate | J24 | Evelyn says billed. The month locks. The certificate is built from the locked copy and nothing else | Locked copy from O5 | - | Evelyn's "billed" flag, 08:00 on business day 5 at the earliest | O5, the flag | A | Locked copy is never written again. Certificate to Peggy, who sends it to Cherokee Plains Bank. Due noon | 4 | - | No flag by 10:30: call Evelyn and Rosa | Build again from the lock. Same numbers | Never falls on one |
| O7 | Changes since billed | New | Compares each locked month with the live hours for 90 days after its invoice date. Unit, contract days, original and corrected hours, reason, credit effect: what Exhibit C-4.3 asks for on the next invoice | Locked copies, L07 | - | After O2 each day. Full list with the billing cut | O5, L07 | C | New file only if something changed. Evelyn decides, the lock does not move | 3 | 3 | Next day | Run again | Same |
| O8 | Morning note | New | One message at 05:35: what is done, what is late, when it is expected. A page goes out at once when a step has failed three times | Run records | - | 05:35, and on any third failure | Nothing | None | - | - | - | If the note itself does not arrive by 05:45, treat that as a failure | - | Same |
| H1 | Keep and clear | New | Clears messages, service record versions and landing files older than 13 months. Exhibit C-4.2 needs 90 days after the invoice date, about 130 days from the first day of the contract month | Messages, files | - | Second Sunday, 13:00 | Nothing | B | Delete by day. Never a month with an open correction | - | - | Next month | Run again | Runs on one |
| Retry rule for every step: if it fails, try again after 5 minutes, then once more. If that fails, page the person on call and stop only the steps that need it. The other lanes keep going. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nothing runs outside the lanes. A test or a one-off load takes a free lane in daytime and follows the same ServiceTrail call limit. April 18 could not happen under that rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From 03:40, no night step starts in lane C until the board is out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From Saturday 23:55 to Sunday 04:00 no load starts. Pulls carry on to the landing share. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Month end**

| Credit, invoice and bank certificate cycle |   |   |   |
|---|---|---|---|
| Business days are Monday to Friday less New Year, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas. That matches all five certificates this year. |   |   |   |
| Day | Who | What | Rule |
| The 1st, 09:00 | - | Last contract day of the month ends for nine o'clock customers (07:00 and midnight for the others) | Exhibit C-1. A file at 08:00 on the 1st can never have this day in it |
| The 1st, 10:15 | O4 to Evelyn | First draft credit file | Marked DRAFT. Not for billing |
| Business days 1 to 3, 08:00 | O4 to Evelyn | Fresh draft with the changes since the last one | Evelyn proofs as it firms up |
| Business day 3, 17:30 | Amy, J. Mora, P. Langley | Last time to key a move for the closed month | Later moves go on the next invoice as a correction line |
| Business day 3, 20:00 | Office staff who edit orders (P. Langley, D. Tiger, J. Mora, B. Hall in the log) | Last time to change downtime lines on the closed month's orders | P09 starts at 20:00 and re-reads every one of them |
| Business day 4, 06:00 | O5 | Billing cut. Credit file to Evelyn, draft certificate to Peggy, by 08:00 | Version 1 of the month |
| Business day 4 | Evelyn | Proofs and prints. Her one full working day | An error is fixed in the ERP or ServiceTrail, never in the file. Recut at 06:00 next day |
| Business day 5, morning | Evelyn | Issues the invoices and marks the month billed. The month locks | Exhibit C-4.1: by the 10th. Business day 5 is never later than the 10th through 2031 |
| Business day 5, by 10:00 | O6 to Peggy | Final certificate, built from the locked copy | Same hours as the invoices because it is the same record |
| Business day 5, by noon | Peggy to Nicholas Abebe | Certificate to Cherokee Plains Bank | Loan agreement |
| Every day for 90 days after the invoice date | O7 to Evelyn | Tells her if anything in a billed month changed, with the line wording | Exhibit C-4.2 and C-4.3. The invoice and the certificate do not change |
| Next billing cut | O7 to Evelyn | Full correction list for the next invoice |   |
| Dates |   |   |   |
| Month billed | Moves by 17:30, edits by 20:00 (day 3) | Credit file 08:00 (day 4) | Invoices and certificate (day 5) |
| May 2026 | Wed, Jun 3, 2026 | Thu, Jun 4, 2026 | Fri, Jun 5, 2026 |
| June 2026 | Mon, Jul 6, 2026 | Tue, Jul 7, 2026 | Wed, Jul 8, 2026 |
| July 2026 | Wed, Aug 5, 2026 | Thu, Aug 6, 2026 | Fri, Aug 7, 2026 |
| August 2026 | Thu, Sep 3, 2026 | Fri, Sep 4, 2026 | Tue, Sep 8, 2026 |
| September 2026 | Mon, Oct 5, 2026 | Tue, Oct 6, 2026 | Wed, Oct 7, 2026 |
| October 2026 | Wed, Nov 4, 2026 | Thu, Nov 5, 2026 | Fri, Nov 6, 2026 |
| November 2026 | Thu, Dec 3, 2026 | Fri, Dec 4, 2026 | Mon, Dec 7, 2026 |
| December 2026 | Wed, Jan 6, 2027 | Thu, Jan 7, 2027 | Fri, Jan 8, 2027 |
| These are the dates the cycle would fall on. The first month to use it depends on the build. |   |   |   |

**Sheet: 5 Who gets what**

| What each person asked for and what they get |   |   |   |   |
|---|---|---|---|---|
| Who | Asked for | Gets | Does not get | Why |
| Eric Mason | Board by 05:30, seven days, tickets as of 04:00 or later. No repeat of April 18 | All of it. Board about 04:35 every day, tickets as of 04:05. Warehouse calls to ServiceTrail capped at 400 an hour from 20:00 to 03:30, about 100 between 04:05 and 05:30, none from 05:30 to 20:00 | Nothing held back. Locations are as of 17:30 the evening before | The board needs nothing the ERP does at night, so it no longer waits for it |
| Evelyn Lucas | Credit file at 08:00 on the 1st, invoices on the 2nd | Final file at 08:00 on business day 4. Drafts from 10:15 on the 1st. Billed numbers locked. A list of what changed, worded for the next invoice | The file on the 1st. Invoices go out on business day 5, three business days later than now | For five of the eight customers with a guarantee, the last day of the month ends at 09:00 on the 1st, after she wants the file. A cut on business day 2 would have stopped 50 of the 64, on day 4 it stops 59. Contract allows to the 10th |
| Peggy Sanders (cube) | Cube at 06:00 every day, above all on close mornings | 06:00 every ordinary day and Sunday, usually ready by 03:00 (05:10 Sunday). On close mornings, between 06:46 and 07:40 on this year's four, against 10:57 to 11:54 now | 06:00 on close mornings, or on a night the ERP hangs. Utilization stops at the last finished contract day, so for the 9:00 customers it is a day behind what the cube shows now | The close posts until 04:30 to 05:24. After that the GL alone needs 2 h 16 to 2 h 21 to pull, check, load and build. The cube tool has no partial option, and nobody may read the ERP early |
| Peggy Sanders (bank) | Certificate by noon on business day 5, agreeing to the invoices | Both | - | One frozen record feeds both. Today the certificate reads a table that has moved since the credits were cut |
| Amy Fields | Daily files that match the customer's day. Late moves handled | Files about 10:10 on the customer's own contract day, changed days resent as revisions. A back-dated move corrects every day it touches | A move keyed after 17:30 on business day 3 misses that month's invoice | The bill has to close at some point. Two of the 64 were moves keyed after that |
| Thuy Petrov's team | Reload 7 days instead of 3 | Pull by received time. A message is picked up whenever it arrives, a day late or three weeks late | The 7-day reload | It stops 4 of the 64 and, in the present chain, makes the board late on 90 more mornings |
| Oscar Hollis | Flag, two connections, three jobs, Sunday window | All kept, on every one of the 130 nights replayed | - | Not negotiable, and the plan does not need them to be |
| Customers NELC, KIOW, HOMC | File by 11:00 on their day | About 10:10 | Service codes saved after 04:05 show up next day as a revision | The crews use every ServiceTrail call there is on a weekday morning |

**Sheet: 6 Late or failed**

| What happens when something is late or dies |   |   |   |   |
|---|---|---|---|---|
| What goes wrong | How we know, and when | What the process does | What people see | Who is told |
| ERP flag late, ordinary night | Not up by 03:30 | Board, telemetry and service orders carry on. A and B wait. Cube starts when the flag comes | Board on time. Flag by about 04:40 still makes a 06:00 cube. Later than that, yesterday's cube stays up, marked | On call, Oscar. Peggy at 05:30 with a time |
| Close night | Expected | Same, but nobody is paged until 05:30 | Cube 2 h 20 after the flag | Peggy gets the expected time at 05:30 |
| GL does not balance | L09 check | Nothing from that night is loaded. Cube is not processed | Yesterday's cube | Oscar, Rosa |
| An ERP pull dies | No finished receipt | Two retries, 5 minutes apart, same batches | Usually nothing | On call after the third try |
| ServiceTrail says limit reached (429) | Error on any warehouse call | P09 stops for a full hour, then carries on. P07 waits the Retry-After time and tries again. Two in one night: halve the hourly cap and look into it | Nothing | On call in the morning note |
| ServiceTrail down at 04:05 | P07 fails | Retries until 04:55. At 05:05 the board goes out on the 20:00 list | Board by 05:15, "tickets as of 20:00" in red. Eric phones the on-call hands | Eric by text |
| Telemetry feed down | P10 fails | Retries every 5 minutes. Next good pull covers the whole gap by received time | Running status shows its time. Files mark "no data", and revisions follow | Thuy. Page if out 12 hours |
| A unit loses signal | No message for 2 hours | Nothing to rerun. Hours go to "no data", not to downtime, unless a service record shows it down | Board shows "no signal since ..." | Nobody |
| A unit's backlog arrives days later | L04 sees old event days | Redoes those unit-days wherever they fall | Revision with the next customer file. O7 if the month is billed | Evelyn if billed |
| Feed out more than 40 days for us | Last good pull older than 40 days | The vendor drops messages at 45 days. Pull by hand to the landing share now | - | Thuy, Rosa |
| A move is keyed late | L03 compares with the last list | Redoes every unit-day between the effective time and now | As above | Evelyn if billed |
| Office edits a service line | P09 finds the lines differ | Replaces the order's lines, redoes its unit-days | As above | Evelyn if billed |
| A load dies halfway | Step fails | The half load undoes itself. Retry puts the whole batch in. Nobody deletes by hand | Usually nothing | On call after the third try |
| Server goes down in the night | No step finishes for 60 minutes | On restart each lane looks at finished steps and starts at the first one not finished. If it is after 03:40, lane C does the board first | Whatever has not finished stays on the last good version | On call |
| Landing share down | Pulls cannot write | Pulls wait, retry every 5 minutes | Board at risk after 04:55 | On call, Oscar |
| SFTP to a customer fails | No receipt from their side | Retry every 5 minutes to 10:50, then e-mail the file | File by e-mail | Amy |
| Cube process dies | O3 fails | Old cube stays up. Two retries | Late cube or yesterday's | Peggy if past 06:00 |
| Billing cut inputs missing | 07:30 on business day 4 | No file. Finish the missing step, cut, send | File later that morning | Evelyn, Rosa |
| Evelyn finds an error on day 4 | She says so | Fixed at the source by 17:30 (moves) or 20:00 (orders). Recut at 06:00 on day 5 as version 2, and the certificate follows it | New file at 08:00 on day 5. Invoices still go that day | Rosa |
| Something changes after billing | O7 | Locked copy stays. Correction line for the next invoice | Invoice, system and certificate still agree | Evelyn. Peggy if it moves utilization |
| A posting names a unit or contract we do not have | L08 to L10 | Loads under "unknown", listed in the note, fixed after the next 08:45 pull | Totals right, one line unassigned | On call in the morning note |
| Clocks change | Second Sunday in March, first Sunday in November | Everything is stored in UTC and cut by Central clock. The contract month is 743 hours in March and 745 in October | Nothing | - |

**Sheet: 7 Rules**

| Rules the loads follow |   |   |
|---|---|---|
| Definitions Oscar should build to. Source in the last column. |   |   |
| Rule | What it says | From |
| Contract day | Starts at the customer's hour, ends the same clock hour next day, carries the date it starts. NELC, BARK, SAND, LCAN, SALT and the six without a guarantee: 9:00. KIOW, TURK: 7:00. HOMC: midnight. Units in the yard: midnight, for want of anything better | Exhibit C-1 and Attachment C-1. Yard is my assumption |
| Contract month | From the start of the contract day dated the 1st to the start of the one dated the next 1st. Real elapsed hours, so 743 in March and 745 in October | Exhibit C-1 |
| Set or release | Hours count from or to the minute the unit was set or released | Exhibit C-1 |
| Run hours | From the messages, after dropping repeats. Each message stands for the 15 minutes up to it | Thuy Petrov. Confirm the 15-minute reading with her |
| No data | Hours with no message. Not downtime. They count as downtime only where a service record shows the unit was down | Exhibit C-1, Downtime. J14 does the opposite today |
| Excused | Hours under DT-110, 120, 130 or 140 | Exhibit C-5 |
| Downtime | Contract hours not running, less excused, less no data not covered by a service record | Exhibit C-1 |
| Credit | Availability = (contract hours - downtime) / contract hours. 2% of monthly rent for each 1% under the guarantee, prorated | Exhibit C-2. Reproduces every figure on Evelyn's list to within 12 cents |
| Terms by date | A month uses the terms in force on its contract days, even if C-1 changes later | Exhibit C |
| Utilization | Same formula the unit month uses today. Only the hours behind it change: contract day, deduplicated, from the locked copy for a billed month | J19. Peggy to confirm it against the loan agreement |
| Keep run data | Messages and service record versions 13 months. At about 26,000 messages a day, room is no issue on a 600 GB disk | Exhibit C-4.2 asks for 90 days after the invoice date |
| Pulled-up-to marks | Kept on the landing share, not in the database, so Sunday pulls can read them. They move only when the load is in | Design |
| Clocks | ERP and Oscar's log are Central. ServiceTrail and telemetry are UTC. Store UTC, show Central | Source notes |
| ServiceTrail calls | 400 in any 60 minutes from 20:00 to 03:30. About 100 from 04:05 to 05:30. None from 05:30 to 20:00. Any 429 stops P09 for an hour | Limit is 900 for the whole account, crews included |
| ERP reads | Only while ok\_to\_read is up, and never after 18:45. Lanes A and B only, one connection each | Oscar Hollis, rules 1 and 2 |
| Three jobs | Three lanes, every pull counted | Oscar Hollis, rule 3 |
| ServiceTrail calls by hour, April 1 to May 10 |   |   |
| Hour (Central) | Most calls the mobile app made in that hour | Warehouse allowed |
| 00:00 | 122 | 400 |
| 01:00 | 102 | 400 |
| 02:00 | 98 | 400 |
| 03:00 (to 03:30) | 140 | 400 |
| 04:00 (from 04:05) | 370 | 100 |
| 05:00 (to 05:30) | 626 | 100 |
| 06:00 | 809 | 0 |
| 07:00 | 894 | 0 |
| 08:00 | 924 | 0 |
| 09:00 | 929 | 0 |
| 10:00 | 911 | 0 |
| 11:00 | 871 | 0 |
| 12:00 | 828 | 0 |
| 13:00 | 879 | 0 |
| 14:00 | 900 | 0 |
| 15:00 | 875 | 0 |
| 16:00 | 834 | 0 |
| 17:00 | 721 | 0 |
| 18:00 | 547 | 0 |
| 19:00 | 430 | 0 |
| 20:00 | 332 | 400 |
| 21:00 | 249 | 400 |
| 22:00 | 192 | 400 |
| 23:00 | 157 | 400 |
| Seven weekday hours show more than 900 app calls with no rejections, so the limit is not counted exactly by the clock hour. I treat 900 as hard. |   |   |

**Sheet: 8 Night Apr 15**

| The night into Wednesday, April 15, 2026 (ordinary) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ERP flag up at 00:15. Start and finish are worked out from that night's own log: its flag, its job times, its order counts. Right-hand columns are what Sean's chain did. |   |   |   |   |   |   |   |   |   |   |
|   | Output |   | Process finish | Actual finish |   | Due |   |   |   |   |
|   | Dispatch board |   | 2026-04-15 04:35 | 2026-04-15 04:51 |   | 05:30 |   |   |   |   |
|   | Finance cube |   | 2026-04-15 02:17 | 2026-04-15 05:14 |   | 06:00 |   |   |   |   |
|   | Customer files |   | 2026-04-15 10:11 | 2026-04-15 04:55 |   | 11:00 |   |   |   |   |
|   | Actual customer files went out at 04:55 for the UTC day, before the 09:00 and 07:00 contract days had ended. |   |   |   |   |   |   |   |   |   |
| Step | What | Lane | Start | Finish | Minutes | Started because | Minutes come from | Sean's job | Actual start | Actual finish |
| P01 | Pull unit master | B | 2026-04-14 17:30 | 2026-04-14 17:33 | 3.8333 | Clock 17:30 | J01 that night | J01 | 2026-04-15 00:30 | 2026-04-15 00:33 |
| P02 | Pull contracts and customers | B | 2026-04-14 17:34 | 2026-04-14 17:38 | 4.4833 | Step before it in the lane finished | J02 that night | J02 | 2026-04-15 00:34 | 2026-04-15 00:38 |
| P03 | Pull unit moves | B | 2026-04-14 17:39 | 2026-04-14 17:44 | 5.3 | Step before it in the lane finished | J03 that night | J03 | 2026-04-15 00:38 | 2026-04-15 00:44 |
| L01 | Load units | B | 2026-04-14 17:45 | 2026-04-14 17:55 | 10.3167 | Step before it in the lane finished | J10 that night plus a quarter of its pull | J10 | 2026-04-15 02:38 | 2026-04-15 02:48 |
| L02 | Load contracts | B | 2026-04-14 17:55 | 2026-04-14 18:00 | 4.8333 | Step before it in the lane finished | J11 that night plus a quarter of its pull | J11 | 2026-04-15 02:48 | 2026-04-15 02:52 |
| L03 | Load unit assignments | B | 2026-04-14 18:01 | 2026-04-14 18:07 | 6.1 | Step before it in the lane finished | J12 that night plus a quarter of its pull | J12 | 2026-04-15 02:52 | 2026-04-15 02:57 |
| P07 | Pull work order list | C | 2026-04-14 20:00 | 2026-04-14 20:09 | 9.1667 | Clock 20:00 | J07 that night | J07 | 2026-04-15 01:35 | 2026-04-15 01:44 |
| P09 | Evening line re-read (1084 orders) | C | 2026-04-14 20:09 | 2026-04-14 22:52 | 162.6 | Step before it in the lane finished | Orders that night at 400 an hour |   |   |   |
| P05 | Pull GL | A | 2026-04-15 00:16 | 2026-04-15 00:37 | 21.1333 | ERP flag 00:15 | J05 that night | J05 | 2026-04-15 00:58 | 2026-04-15 01:19 |
| P04 | Pull invoices | B | 2026-04-15 00:16 | 2026-04-15 00:29 | 13.2 | ERP flag 00:15 | J04 that night | J04 | 2026-04-15 00:44 | 2026-04-15 00:57 |
| L08 | Load invoices | B | 2026-04-15 00:29 | 2026-04-15 00:44 | 15.0333 | Step before it in the lane finished | J16 that night plus a quarter of its pull | J16 | 2026-04-15 03:50 | 2026-04-15 04:02 |
| P10 | Pull messages by received time (09:20 to 00:30) | C | 2026-04-15 00:30 | 2026-04-15 00:37 | 7.6 | Clock 00:30 | 12 min per day of messages, by hours covered | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| L09 | Load GL (debits = credits check) | A | 2026-04-15 00:37 | 2026-04-15 01:01 | 23.55 | Step before it in the lane finished | J17 that night plus a quarter of its pull | J17 | 2026-04-15 04:02 | 2026-04-15 04:20 |
| L04 | Load messages, drop repeats | C | 2026-04-15 00:38 | 2026-04-15 00:45 | 7.6 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| P06 | Pull parts | B | 2026-04-15 00:45 | 2026-04-15 01:00 | 15.5667 | Step before it in the lane finished | J06 that night | J06 | 2026-04-15 01:19 | 2026-04-15 01:35 |
| L06 | Load work orders and lines | C | 2026-04-15 00:46 | 2026-04-15 01:02 | 16.4167 | Step before it in the lane finished | J15 that night plus a quarter of its pull | J15 | 2026-04-15 03:38 | 2026-04-15 03:50 |
| L10 | Load parts | B | 2026-04-15 01:01 | 2026-04-15 01:15 | 13.75 | Step before it in the lane finished | J18 that night plus a quarter of its pull | J18 | 2026-04-15 04:21 | 2026-04-15 04:31 |
| L05 | Run hours by contract day, changed days | C | 2026-04-15 01:03 | 2026-04-15 01:29 | 26.5333 | Step before it in the lane finished | J13 that night | J13 | 2026-04-15 02:57 | 2026-04-15 03:23 |
| L07 | Availability, changed days | C | 2026-04-15 01:30 | 2026-04-15 01:43 | 13.6667 | Step before it in the lane finished | J14 that night | J14 | 2026-04-15 03:24 | 2026-04-15 03:37 |
| L11 | Build unit month | C | 2026-04-15 01:44 | 2026-04-15 01:59 | 14.6833 | Step before it in the lane finished | J19 that night | J19 | 2026-04-15 04:31 | 2026-04-15 04:46 |
| O3 | Finance cube | A | 2026-04-15 01:59 | 2026-04-15 02:17 | 18.2333 | L11 finished | J22 that night | J22 | 2026-04-15 04:55 | 2026-04-15 05:14 |
| P10 | Pull messages (since 00:30) | C | 2026-04-15 04:00 | 2026-04-15 04:02 | 2 | Clock 04:00 | 12 min per day of messages, by hours covered | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| P07 | Pull work order list as of 04:05 | C | 2026-04-15 04:05 | 2026-04-15 04:14 | 9.1667 | Clock 04:05 | J07 that night | J07 | 2026-04-15 01:35 | 2026-04-15 01:44 |
| L04 | Load messages, latest running status | C | 2026-04-15 04:14 | 2026-04-15 04:17 | 3 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| L06 | Load work order headers | C | 2026-04-15 04:18 | 2026-04-15 04:30 | 12.35 | Step before it in the lane finished | J15 that night | J15 | 2026-04-15 03:38 | 2026-04-15 03:50 |
| O1 | Dispatch board | C | 2026-04-15 04:31 | 2026-04-15 04:35 | 4.6167 | Step before it in the lane finished | J20 that night | J20 | 2026-04-15 04:46 | 2026-04-15 04:51 |
| P08 | Pull lines for changed orders | C | 2026-04-15 04:36 | 2026-04-15 04:52 | 16.2833 | Step before it in the lane finished | J08 that night | J08 | 2026-04-15 01:44 | 2026-04-15 02:01 |
| L06 | Load work order lines | C | 2026-04-15 04:52 | 2026-04-15 05:09 | 16.4167 | Step before it in the lane finished | J15 that night plus a quarter of its pull | J15 | 2026-04-15 03:38 | 2026-04-15 03:50 |
| P01 | Pull unit master | B | 2026-04-15 08:45 | 2026-04-15 08:48 | 3.8333 | Clock 08:45 | J01 that night | J01 | 2026-04-15 00:30 | 2026-04-15 00:33 |
| P02 | Pull contracts and customers | B | 2026-04-15 08:49 | 2026-04-15 08:53 | 4.4833 | Step before it in the lane finished | J02 that night | J02 | 2026-04-15 00:34 | 2026-04-15 00:38 |
| P03 | Pull unit moves | B | 2026-04-15 08:54 | 2026-04-15 08:59 | 5.3 | Step before it in the lane finished | J03 that night | J03 | 2026-04-15 00:38 | 2026-04-15 00:44 |
| L01 | Load units | B | 2026-04-15 09:00 | 2026-04-15 09:10 | 10.3167 | Step before it in the lane finished | J10 that night plus a quarter of its pull | J10 | 2026-04-15 02:38 | 2026-04-15 02:48 |
| L02 | Load contracts | B | 2026-04-15 09:10 | 2026-04-15 09:15 | 4.8333 | Step before it in the lane finished | J11 that night plus a quarter of its pull | J11 | 2026-04-15 02:48 | 2026-04-15 02:52 |
| L03 | Load unit assignments | B | 2026-04-15 09:16 | 2026-04-15 09:22 | 6.1 | Step before it in the lane finished | J12 that night plus a quarter of its pull | J12 | 2026-04-15 02:52 | 2026-04-15 02:57 |
| P10 | Pull messages (since 04:00) | C | 2026-04-15 09:20 | 2026-04-15 09:22 | 2.6667 | Clock 09:20 | 12 min per day of messages, by hours covered | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| L04 | Load messages | C | 2026-04-15 09:23 | 2026-04-15 09:26 | 3 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-04-15 02:01 | 2026-04-15 02:38 |
| L05 | Run hours by contract day | C | 2026-04-15 09:26 | 2026-04-15 09:53 | 26.5333 | Step before it in the lane finished | J13 that night | J13 | 2026-04-15 02:57 | 2026-04-15 03:23 |
| L07 | Availability | C | 2026-04-15 09:53 | 2026-04-15 10:07 | 13.6667 | Step before it in the lane finished | J14 that night | J14 | 2026-04-15 03:24 | 2026-04-15 03:37 |
| O2 | Customer daily files | C | 2026-04-15 10:07 | 2026-04-15 10:11 | 4.0167 | Step before it in the lane finished | J21 that night | J21 | 2026-04-15 04:51 | 2026-04-15 04:55 |

**Sheet: 9 Night May 1**

| The close night into Friday, May 1, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ERP flag up at 04:47. Start and finish are worked out from that night's own log: its flag, its job times, its order counts. Right-hand columns are what Sean's chain did. |   |   |   |   |   |   |   |   |   |   |
|   | Output |   | Process finish | Actual finish |   | Due |   |   |   |   |
|   | Dispatch board |   | 2026-05-01 04:36 | 2026-05-01 10:56 |   | 05:30 |   |   |   |   |
|   | Finance cube |   | 2026-05-01 07:06 | 2026-05-01 11:25 |   | 06:00 |   |   |   |   |
|   | Customer files |   | 2026-05-01 10:13 | 2026-05-01 11:01 |   | 11:00 |   |   |   |   |
|   | Credit file |   | 2026-05-01 10:17 | 2026-05-01 11:28 |   | Draft on the 1st, final day 4 |   |   |   |   |
|   | Actual customer files missed 11:00 by a minute, and were for the UTC day. Actual credit file had no data for the last contract day. |   |   |   |   |   |   |   |   |   |
| Step | What | Lane | Start | Finish | Minutes | Started because | Minutes come from | Sean's job | Actual start | Actual finish |
| P01 | Pull unit master | B | 2026-04-30 17:30 | 2026-04-30 17:33 | 3.6833 | Clock 17:30 | J01 that night | J01 | 2026-05-01 04:48 | 2026-05-01 04:51 |
| P02 | Pull contracts and customers | B | 2026-04-30 17:34 | 2026-04-30 17:38 | 4.3833 | Step before it in the lane finished | J02 that night | J02 | 2026-05-01 04:51 | 2026-05-01 04:56 |
| P03 | Pull unit moves | B | 2026-04-30 17:39 | 2026-04-30 17:43 | 4.75 | Step before it in the lane finished | J03 that night | J03 | 2026-05-01 04:56 | 2026-05-01 05:01 |
| L01 | Load units | B | 2026-04-30 17:44 | 2026-04-30 17:55 | 11.45 | Step before it in the lane finished | J10 that night plus a quarter of its pull | J10 | 2026-05-01 07:59 | 2026-05-01 08:09 |
| L02 | Load contracts | B | 2026-04-30 17:56 | 2026-04-30 18:00 | 4.6667 | Step before it in the lane finished | J11 that night plus a quarter of its pull | J11 | 2026-05-01 08:10 | 2026-05-01 08:13 |
| L03 | Load unit assignments | B | 2026-04-30 18:01 | 2026-04-30 18:07 | 6.0667 | Step before it in the lane finished | J12 that night plus a quarter of its pull | J12 | 2026-05-01 08:14 | 2026-05-01 08:19 |
| P07 | Pull work order list | C | 2026-04-30 20:00 | 2026-04-30 20:08 | 8.5333 | Clock 20:00 | J07 that night | J07 | 2026-05-01 06:55 | 2026-05-01 07:03 |
| P09 | Evening line re-read (1768 orders) | C | 2026-04-30 20:09 | 2026-05-01 00:34 | 265.2 | Step before it in the lane finished | Orders that night at 400 an hour |   |   |   |
| P10 | Pull messages by received time (09:20 to 00:30) | C | 2026-05-01 00:34 | 2026-05-01 00:42 | 7.6 | Step before it in the lane finished | 12 min per day of messages, by hours covered | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| L04 | Load messages, drop repeats | C | 2026-05-01 00:42 | 2026-05-01 00:50 | 7.6 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| L06 | Load work orders and lines | C | 2026-05-01 00:50 | 2026-05-01 01:08 | 17.1333 | Step before it in the lane finished | J15 that night plus a quarter of its pull | J15 | 2026-05-01 09:01 | 2026-05-01 09:14 |
| L05 | Run hours by contract day, changed days | C | 2026-05-01 01:08 | 2026-05-01 01:35 | 26.8333 | Step before it in the lane finished | J13 that night | J13 | 2026-05-01 08:19 | 2026-05-01 08:46 |
| L07 | Availability, changed days | C | 2026-05-01 01:35 | 2026-05-01 01:51 | 15.2333 | Step before it in the lane finished | J14 that night | J14 | 2026-05-01 08:46 | 2026-05-01 09:01 |
| P10 | Pull messages (since 00:30) | C | 2026-05-01 04:00 | 2026-05-01 04:02 | 2 | Clock 04:00 | 12 min per day of messages, by hours covered | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| P07 | Pull work order list as of 04:05 | C | 2026-05-01 04:05 | 2026-05-01 04:13 | 8.5333 | Clock 04:05 | J07 that night | J07 | 2026-05-01 06:55 | 2026-05-01 07:03 |
| L04 | Load messages, latest running status | C | 2026-05-01 04:14 | 2026-05-01 04:17 | 3 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| L06 | Load work order headers | C | 2026-05-01 04:17 | 2026-05-01 04:30 | 13.2 | Step before it in the lane finished | J15 that night | J15 | 2026-05-01 09:01 | 2026-05-01 09:14 |
| O1 | Dispatch board | C | 2026-05-01 04:31 | 2026-05-01 04:36 | 4.8667 | Step before it in the lane finished | J20 that night | J20 | 2026-05-01 10:51 | 2026-05-01 10:56 |
| P08 | Pull lines for changed orders | C | 2026-05-01 04:36 | 2026-05-01 04:52 | 15.7333 | Step before it in the lane finished | J08 that night | J08 | 2026-05-01 07:04 | 2026-05-01 07:19 |
| P05 | Pull GL | A | 2026-05-01 04:48 | 2026-05-01 05:44 | 56 | ERP flag 04:47 | J05 that night | J05 | 2026-05-01 05:34 | 2026-05-01 06:30 |
| P04 | Pull invoices | B | 2026-05-01 04:48 | 2026-05-01 05:19 | 31.7 | ERP flag 04:47 | J04 that night | J04 | 2026-05-01 05:01 | 2026-05-01 05:33 |
| L06 | Load work order lines | C | 2026-05-01 04:52 | 2026-05-01 05:09 | 17.1333 | Step before it in the lane finished | J15 that night plus a quarter of its pull | J15 | 2026-05-01 09:01 | 2026-05-01 09:14 |
| L08 | Load invoices | B | 2026-05-01 05:20 | 2026-05-01 05:53 | 33.1667 | Step before it in the lane finished | J16 that night plus a quarter of its pull | J16 | 2026-05-01 09:15 | 2026-05-01 09:40 |
| L09 | Load GL (debits = credits check) | A | 2026-05-01 05:44 | 2026-05-01 06:41 | 57 | Step before it in the lane finished | J17 that night plus a quarter of its pull | J17 | 2026-05-01 09:40 | 2026-05-01 10:23 |
| P06 | Pull parts | B | 2026-05-01 05:53 | 2026-05-01 06:18 | 24.6 | Step before it in the lane finished | J06 that night | J06 | 2026-05-01 06:30 | 2026-05-01 06:54 |
| L11 | Build unit month | C | 2026-05-01 05:53 | 2026-05-01 06:07 | 13.1667 | L08 finished | J19 that night | J19 | 2026-05-01 10:38 | 2026-05-01 10:51 |
| L10 | Load parts | B | 2026-05-01 06:18 | 2026-05-01 06:39 | 20.2333 | Step before it in the lane finished | J18 that night plus a quarter of its pull | J18 | 2026-05-01 10:23 | 2026-05-01 10:38 |
| O3 | Finance cube | A | 2026-05-01 06:42 | 2026-05-01 07:06 | 24 | Step before it in the lane finished | J22 that night | J22 | 2026-05-01 11:01 | 2026-05-01 11:25 |
| P01 | Pull unit master | B | 2026-05-01 08:45 | 2026-05-01 08:48 | 3.6833 | Clock 08:45 | J01 that night | J01 | 2026-05-01 04:48 | 2026-05-01 04:51 |
| P02 | Pull contracts and customers | B | 2026-05-01 08:49 | 2026-05-01 08:53 | 4.3833 | Step before it in the lane finished | J02 that night | J02 | 2026-05-01 04:51 | 2026-05-01 04:56 |
| P03 | Pull unit moves | B | 2026-05-01 08:54 | 2026-05-01 08:58 | 4.75 | Step before it in the lane finished | J03 that night | J03 | 2026-05-01 04:56 | 2026-05-01 05:01 |
| L01 | Load units | B | 2026-05-01 08:59 | 2026-05-01 09:10 | 11.45 | Step before it in the lane finished | J10 that night plus a quarter of its pull | J10 | 2026-05-01 07:59 | 2026-05-01 08:09 |
| L02 | Load contracts | B | 2026-05-01 09:11 | 2026-05-01 09:15 | 4.6667 | Step before it in the lane finished | J11 that night plus a quarter of its pull | J11 | 2026-05-01 08:10 | 2026-05-01 08:13 |
| L03 | Load unit assignments | B | 2026-05-01 09:16 | 2026-05-01 09:22 | 6.0667 | Step before it in the lane finished | J12 that night plus a quarter of its pull | J12 | 2026-05-01 08:14 | 2026-05-01 08:19 |
| P10 | Pull messages (since 04:00) | C | 2026-05-01 09:20 | 2026-05-01 09:22 | 2.6667 | Clock 09:20 | 12 min per day of messages, by hours covered | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| L04 | Load messages | C | 2026-05-01 09:23 | 2026-05-01 09:26 | 3 | Step before it in the lane finished | Same as its pull, 3 min at least (allowance) | J09 | 2026-05-01 07:20 | 2026-05-01 07:59 |
| L05 | Run hours by contract day | C | 2026-05-01 09:26 | 2026-05-01 09:53 | 26.8333 | Step before it in the lane finished | J13 that night | J13 | 2026-05-01 08:19 | 2026-05-01 08:46 |
| L07 | Availability | C | 2026-05-01 09:54 | 2026-05-01 10:09 | 15.2333 | Step before it in the lane finished | J14 that night | J14 | 2026-05-01 08:46 | 2026-05-01 09:01 |
| O2 | Customer daily files | C | 2026-05-01 10:09 | 2026-05-01 10:13 | 4.1833 | Step before it in the lane finished | J21 that night | J21 | 2026-05-01 10:57 | 2026-05-01 11:01 |
| O4 | Credit draft | C | 2026-05-01 10:14 | 2026-05-01 10:17 | 3.1 | Step before it in the lane finished | J23, May 1 | J23 | 2026-05-01 11:25 | 2026-05-01 11:28 |

**Sheet: 10 Mornings**

| 130 mornings, January 2 to May 11, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = on time. Actual times from Sean's run log. Process times from replaying each night with its own ERP flag, job times, order counts and failures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mornings |   |   | 130 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Were |   |   | Would have been |   |   | Sean's chain with the 7-day reload |   |   |   |   |   |   |
| Board up by 05:30 |   |   | 101 |   |   | 130 |   |   | 11 |   |   |   |   |   |   |
| Cube up by 06:00 |   |   | 101 |   |   | 124 |   |   | 35 |   |   |   |   |   |   |
| On time, tickets 04:00 or later |   |   | 0 |   |   | 130 |   |   |   |   |   |   |   |   |   |
| Morning | Day | Kind | ERP flag | Board, actual | Tickets as of, actual | Cube, actual | Board on time | Board on time and tickets 04:00+ | Cube on time | Board, process | Cube, process | Board on time | Cube on time | Customer files, process | Board with 7-day reload |
| 2026-01-02 | Fri | Ordinary | 2026-01-02 00:22 | 2026-01-02 04:45 | 2026-01-02 01:34 | 2026-01-02 05:07 | 1 | 0 | 1 | 2026-01-02 04:36 | 2026-01-02 02:16 | 1 | 1 | 2026-01-02 10:12 | 2026-01-02 05:35 |
| 2026-01-03 | Sat | Ordinary | 2026-01-03 00:26 | 2026-01-03 04:43 | 2026-01-03 01:37 | 2026-01-03 05:04 | 1 | 0 | 1 | 2026-01-03 04:35 | 2026-01-03 02:17 | 1 | 1 | 2026-01-03 10:13 | 2026-01-03 05:28 |
| 2026-01-04 | Sun | Sunday | 2026-01-04 00:33 | 2026-01-04 08:17 | 2026-01-04 05:08 | 2026-01-04 08:39 | 0 | 0 | 0 | 2026-01-04 04:36 | 2026-01-04 05:08 | 1 | 1 | 2026-01-04 10:10 | 2026-01-04 09:08 |
| 2026-01-05 | Mon | Ordinary | 2026-01-05 00:41 | 2026-01-05 04:55 | 2026-01-05 01:47 | 2026-01-05 05:16 | 1 | 0 | 1 | 2026-01-05 04:34 | 2026-01-05 02:17 | 1 | 1 | 2026-01-05 10:13 | 2026-01-05 05:40 |
| 2026-01-06 | Tue | Ordinary | 2026-01-06 01:08 | 2026-01-06 05:28 | 2026-01-06 02:15 | 2026-01-06 05:51 | 1 | 0 | 1 | 2026-01-06 04:36 | 2026-01-06 02:28 | 1 | 1 | 2026-01-06 10:14 | 2026-01-06 06:19 |
| 2026-01-07 | Wed | Ordinary | 2026-01-07 00:44 | 2026-01-07 04:58 | 2026-01-07 01:51 | 2026-01-07 05:21 | 1 | 0 | 1 | 2026-01-07 04:36 | 2026-01-07 02:17 | 1 | 1 | 2026-01-07 10:12 | 2026-01-07 05:47 |
| 2026-01-08 | Thu | Ordinary | 2026-01-08 00:49 | 2026-01-08 05:05 | 2026-01-08 01:58 | 2026-01-08 05:27 | 1 | 0 | 1 | 2026-01-08 04:36 | 2026-01-08 02:16 | 1 | 1 | 2026-01-08 10:11 | 2026-01-08 05:50 |
| 2026-01-09 | Fri | Ordinary | 2026-01-09 00:32 | 2026-01-09 04:39 | 2026-01-09 01:37 | 2026-01-09 05:02 | 1 | 0 | 1 | 2026-01-09 04:35 | 2026-01-09 02:17 | 1 | 1 | 2026-01-09 10:12 | 2026-01-09 05:24 |
| 2026-01-10 | Sat | Ordinary | 2026-01-10 00:49 | 2026-01-10 05:07 | 2026-01-10 01:59 | 2026-01-10 05:28 | 1 | 0 | 1 | 2026-01-10 04:34 | 2026-01-10 02:13 | 1 | 1 | 2026-01-10 10:10 | 2026-01-10 05:57 |
| 2026-01-11 | Sun | Sunday | 2026-01-11 00:31 | 2026-01-11 08:14 | 2026-01-11 05:05 | 2026-01-11 08:35 | 0 | 0 | 0 | 2026-01-11 04:34 | 2026-01-11 05:05 | 1 | 1 | 2026-01-11 10:13 | 2026-01-11 09:02 |
| 2026-01-12 | Mon | Ordinary | 2026-01-12 00:21 | 2026-01-12 04:45 | 2026-01-12 01:36 | 2026-01-12 05:08 | 1 | 0 | 1 | 2026-01-12 04:35 | 2026-01-12 02:16 | 1 | 1 | 2026-01-12 10:11 | 2026-01-12 05:35 |
| 2026-01-13 | Tue | Ordinary | 2026-01-13 00:31 | 2026-01-13 04:45 | 2026-01-13 01:37 | 2026-01-13 05:06 | 1 | 0 | 1 | 2026-01-13 04:34 | 2026-01-13 02:15 | 1 | 1 | 2026-01-13 10:12 | 2026-01-13 05:35 |
| 2026-01-14 | Wed | Ordinary | 2026-01-14 00:39 | 2026-01-14 11:19 | 2026-01-14 08:13 | 2026-01-14 11:43 | 0 | 0 | 0 | 2026-01-14 04:35 | 2026-01-14 02:15 | 1 | 1 | 2026-01-14 10:09 | 2026-01-14 12:08 |
| 2026-01-15 | Thu | Ordinary | 2026-01-15 00:06 | 2026-01-15 04:45 | 2026-01-15 01:38 | 2026-01-15 05:08 | 1 | 0 | 1 | 2026-01-15 04:35 | 2026-01-15 02:18 | 1 | 1 | 2026-01-15 10:12 | 2026-01-15 05:32 |
| 2026-01-16 | Fri | Ordinary | 2026-01-16 00:20 | 2026-01-16 04:43 | 2026-01-16 01:37 | 2026-01-16 05:07 | 1 | 0 | 1 | 2026-01-16 04:35 | 2026-01-16 02:16 | 1 | 1 | 2026-01-16 10:11 | 2026-01-16 05:34 |
| 2026-01-17 | Sat | Ordinary | 2026-01-17 00:36 | 2026-01-17 04:56 | 2026-01-17 01:45 | 2026-01-17 05:19 | 1 | 0 | 1 | 2026-01-17 04:35 | 2026-01-17 02:17 | 1 | 1 | 2026-01-17 10:10 | 2026-01-17 05:46 |
| 2026-01-18 | Sun | Sunday | 2026-01-18 00:24 | 2026-01-18 08:14 | 2026-01-18 05:05 | 2026-01-18 08:37 | 0 | 0 | 0 | 2026-01-18 04:35 | 2026-01-18 05:08 | 1 | 1 | 2026-01-18 10:12 | 2026-01-18 09:00 |
| 2026-01-19 | Mon | Ordinary | 2026-01-19 00:11 | 2026-01-19 04:43 | 2026-01-19 01:36 | 2026-01-19 05:06 | 1 | 0 | 1 | 2026-01-19 04:35 | 2026-01-19 02:15 | 1 | 1 | 2026-01-19 10:10 | 2026-01-19 05:30 |
| 2026-01-20 | Tue | Ordinary | 2026-01-19 23:59 | 2026-01-20 04:46 | 2026-01-20 01:38 | 2026-01-20 05:09 | 1 | 0 | 1 | 2026-01-20 04:35 | 2026-01-20 02:18 | 1 | 1 | 2026-01-20 10:12 | 2026-01-20 05:32 |
| 2026-01-21 | Wed | Ordinary | 2026-01-21 00:13 | 2026-01-21 04:41 | 2026-01-21 01:36 | 2026-01-21 05:03 | 1 | 0 | 1 | 2026-01-21 04:35 | 2026-01-21 02:14 | 1 | 1 | 2026-01-21 10:11 | 2026-01-21 05:28 |
| 2026-01-22 | Thu | Ordinary | 2026-01-22 00:15 | 2026-01-22 04:46 | 2026-01-22 01:38 | 2026-01-22 05:08 | 1 | 0 | 1 | 2026-01-22 04:36 | 2026-01-22 02:18 | 1 | 1 | 2026-01-22 10:12 | 2026-01-22 05:31 |
| 2026-01-23 | Fri | Ordinary | 2026-01-23 00:49 | 2026-01-23 05:00 | 2026-01-23 01:55 | 2026-01-23 05:21 | 1 | 0 | 1 | 2026-01-23 04:35 | 2026-01-23 02:16 | 1 | 1 | 2026-01-23 10:11 | 2026-01-23 05:46 |
| 2026-01-24 | Sat | Ordinary | 2026-01-24 00:07 | 2026-01-24 04:41 | 2026-01-24 01:36 | 2026-01-24 05:04 | 1 | 0 | 1 | 2026-01-24 04:35 | 2026-01-24 02:15 | 1 | 1 | 2026-01-24 10:10 | 2026-01-24 05:27 |
| 2026-01-25 | Sun | Sunday | 2026-01-25 00:39 | 2026-01-25 08:13 | 2026-01-25 05:08 | 2026-01-25 08:37 | 0 | 0 | 0 | 2026-01-25 04:34 | 2026-01-25 05:07 | 1 | 1 | 2026-01-25 10:10 | 2026-01-25 09:00 |
| 2026-01-26 | Mon | Ordinary | 2026-01-26 01:06 | 2026-01-26 05:23 | 2026-01-26 02:13 | 2026-01-26 05:47 | 1 | 0 | 1 | 2026-01-26 04:37 | 2026-01-26 02:26 | 1 | 1 | 2026-01-26 10:10 | 2026-01-26 06:13 |
| 2026-01-27 | Tue | Ordinary | 2026-01-27 00:04 | 2026-01-27 04:48 | 2026-01-27 01:37 | 2026-01-27 05:10 | 1 | 0 | 1 | 2026-01-27 04:35 | 2026-01-27 02:16 | 1 | 1 | 2026-01-27 10:10 | 2026-01-27 05:37 |
| 2026-01-28 | Wed | Ordinary | 2026-01-28 00:55 | 2026-01-28 05:10 | 2026-01-28 02:04 | 2026-01-28 05:34 | 1 | 0 | 1 | 2026-01-28 04:35 | 2026-01-28 02:16 | 1 | 1 | 2026-01-28 10:12 | 2026-01-28 05:59 |
| 2026-01-29 | Thu | Ordinary | 2026-01-29 00:58 | 2026-01-29 05:11 | 2026-01-29 02:04 | 2026-01-29 05:33 | 1 | 0 | 1 | 2026-01-29 04:36 | 2026-01-29 02:16 | 1 | 1 | 2026-01-29 10:09 | 2026-01-29 05:59 |
| 2026-01-30 | Fri | Ordinary | 2026-01-30 00:06 | 2026-01-30 04:40 | 2026-01-30 01:33 | 2026-01-30 05:02 | 1 | 0 | 1 | 2026-01-30 04:34 | 2026-01-30 02:16 | 1 | 1 | 2026-01-30 10:13 | 2026-01-30 05:27 |
| 2026-01-31 | Sat | Ordinary | 2026-01-31 01:02 | 2026-01-31 05:16 | 2026-01-31 02:09 | 2026-01-31 05:38 | 1 | 0 | 1 | 2026-01-31 04:34 | 2026-01-31 02:20 | 1 | 1 | 2026-01-31 10:12 | 2026-01-31 06:07 |
| 2026-02-01 | Sun | Close + Sunday | 2026-02-01 04:36 | 2026-02-01 10:33 | 2026-02-01 06:43 | 2026-02-01 11:02 | 0 | 0 | 0 | 2026-02-01 04:35 | 2026-02-01 06:57 | 1 | 0 | 2026-02-01 10:09 | 2026-02-01 11:20 |
| 2026-02-02 | Mon | Ordinary | 2026-02-02 01:09 | 2026-02-02 05:24 | 2026-02-02 02:14 | 2026-02-02 05:46 | 1 | 0 | 1 | 2026-02-02 04:35 | 2026-02-02 02:26 | 1 | 1 | 2026-02-02 10:11 | 2026-02-02 06:15 |
| 2026-02-03 | Tue | Ordinary | 2026-02-03 00:39 | 2026-02-03 04:54 | 2026-02-03 01:46 | 2026-02-03 05:17 | 1 | 0 | 1 | 2026-02-03 04:34 | 2026-02-03 02:16 | 1 | 1 | 2026-02-03 10:11 | 2026-02-03 05:43 |
| 2026-02-04 | Wed | Ordinary | 2026-02-04 00:58 | 2026-02-04 05:11 | 2026-02-04 02:04 | 2026-02-04 05:34 | 1 | 0 | 1 | 2026-02-04 04:35 | 2026-02-04 02:18 | 1 | 1 | 2026-02-04 10:13 | 2026-02-04 05:57 |
| 2026-02-05 | Thu | Ordinary | 2026-02-05 00:26 | 2026-02-05 04:46 | 2026-02-05 01:36 | 2026-02-05 05:10 | 1 | 0 | 1 | 2026-02-05 04:36 | 2026-02-05 02:18 | 1 | 1 | 2026-02-05 10:11 | 2026-02-05 05:35 |
| 2026-02-06 | Fri | Ordinary | 2026-02-06 00:20 | 2026-02-06 04:47 | 2026-02-06 01:36 | 2026-02-06 05:11 | 1 | 0 | 1 | 2026-02-06 04:37 | 2026-02-06 02:16 | 1 | 1 | 2026-02-06 10:10 | 2026-02-06 05:36 |
| 2026-02-07 | Sat | Ordinary | 2026-02-07 00:26 | 2026-02-07 04:42 | 2026-02-07 01:36 | 2026-02-07 05:04 | 1 | 0 | 1 | 2026-02-07 04:35 | 2026-02-07 02:14 | 1 | 1 | 2026-02-07 10:11 | 2026-02-07 05:28 |
| 2026-02-08 | Sun | Sunday | 2026-02-08 00:55 | 2026-02-08 08:14 | 2026-02-08 05:06 | 2026-02-08 08:37 | 0 | 0 | 0 | 2026-02-08 04:34 | 2026-02-08 05:07 | 1 | 1 | 2026-02-08 10:12 | 2026-02-08 08:59 |
| 2026-02-09 | Mon | Ordinary | 2026-02-09 00:42 | 2026-02-09 04:59 | 2026-02-09 01:50 | 2026-02-09 05:23 | 1 | 0 | 1 | 2026-02-09 04:35 | 2026-02-09 02:17 | 1 | 1 | 2026-02-09 10:12 | 2026-02-09 05:46 |
| 2026-02-10 | Tue | Ordinary | 2026-02-10 00:17 | 2026-02-10 04:41 | 2026-02-10 01:34 | 2026-02-10 05:05 | 1 | 0 | 1 | 2026-02-10 04:35 | 2026-02-10 02:16 | 1 | 1 | 2026-02-10 10:10 | 2026-02-10 05:27 |
| 2026-02-11 | Wed | Ordinary | 2026-02-11 00:45 | 2026-02-11 09:37 | 2026-02-11 01:53 | 2026-02-11 09:59 | 0 | 0 | 0 | 2026-02-11 04:34 | 2026-02-11 02:13 | 1 | 1 | 2026-02-11 10:11 | 2026-02-11 10:25 |
| 2026-02-12 | Thu | Ordinary | 2026-02-12 00:07 | 2026-02-12 04:46 | 2026-02-12 01:37 | 2026-02-12 05:07 | 1 | 0 | 1 | 2026-02-12 04:35 | 2026-02-12 02:13 | 1 | 1 | 2026-02-12 10:09 | 2026-02-12 05:37 |
| 2026-02-13 | Fri | Ordinary | 2026-02-13 01:10 | 2026-02-13 05:24 | 2026-02-13 02:18 | 2026-02-13 05:47 | 1 | 0 | 1 | 2026-02-13 04:35 | 2026-02-13 02:30 | 1 | 1 | 2026-02-13 10:10 | 2026-02-13 06:09 |
| 2026-02-14 | Sat | Ordinary | 2026-02-14 00:42 | 2026-02-14 04:57 | 2026-02-14 01:48 | 2026-02-14 05:19 | 1 | 0 | 1 | 2026-02-14 04:34 | 2026-02-14 02:14 | 1 | 1 | 2026-02-14 10:11 | 2026-02-14 05:45 |
| 2026-02-15 | Sun | Sunday | 2026-02-15 00:45 | 2026-02-15 08:10 | 2026-02-15 05:06 | 2026-02-15 08:32 | 0 | 0 | 0 | 2026-02-15 04:34 | 2026-02-15 05:06 | 1 | 1 | 2026-02-15 10:10 | 2026-02-15 08:56 |
| 2026-02-16 | Mon | Ordinary | 2026-02-16 00:40 | 2026-02-16 04:58 | 2026-02-16 01:46 | 2026-02-16 05:20 | 1 | 0 | 1 | 2026-02-16 04:35 | 2026-02-16 02:17 | 1 | 1 | 2026-02-16 10:13 | 2026-02-16 05:50 |
| 2026-02-17 | Tue | Ordinary | 2026-02-17 00:32 | 2026-02-17 04:54 | 2026-02-17 01:41 | 2026-02-17 05:17 | 1 | 0 | 1 | 2026-02-17 04:36 | 2026-02-17 02:18 | 1 | 1 | 2026-02-17 10:13 | 2026-02-17 05:43 |
| 2026-02-18 | Wed | Ordinary | 2026-02-18 05:31 | 2026-02-18 09:46 | 2026-02-18 06:37 | 2026-02-18 10:10 | 0 | 0 | 0 | 2026-02-18 04:36 | 2026-02-18 06:50 | 1 | 0 | 2026-02-18 10:13 | 2026-02-18 10:33 |
| 2026-02-19 | Thu | Ordinary | 2026-02-19 00:23 | 2026-02-19 04:45 | 2026-02-19 01:36 | 2026-02-19 05:08 | 1 | 0 | 1 | 2026-02-19 04:36 | 2026-02-19 02:16 | 1 | 1 | 2026-02-19 10:10 | 2026-02-19 05:33 |
| 2026-02-20 | Fri | Ordinary | 2026-02-20 01:08 | 2026-02-20 05:23 | 2026-02-20 02:14 | 2026-02-20 05:46 | 1 | 0 | 1 | 2026-02-20 04:35 | 2026-02-20 02:26 | 1 | 1 | 2026-02-20 10:11 | 2026-02-20 06:11 |
| 2026-02-21 | Sat | Ordinary | 2026-02-21 00:15 | 2026-02-21 04:49 | 2026-02-21 01:36 | 2026-02-21 05:11 | 1 | 0 | 1 | 2026-02-21 04:35 | 2026-02-21 02:15 | 1 | 1 | 2026-02-21 10:10 | 2026-02-21 05:40 |
| 2026-02-22 | Sun | Sunday | 2026-02-22 00:37 | 2026-02-22 08:13 | 2026-02-22 05:06 | 2026-02-22 08:35 | 0 | 0 | 0 | 2026-02-22 04:35 | 2026-02-22 05:06 | 1 | 1 | 2026-02-22 10:11 | 2026-02-22 09:02 |

… (81 more rows and more columns in the original file)

**Sheet: 11 The 64 credits**

| Why each of the 64 credits changed, and what would have stopped it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cause found by matching each unit and contract day to the telemetry arrivals, the ServiceTrail line audit and the ERP moves. Every one matched exactly one cause. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause |   |   | Credits | Net change | Stopped by 7-day reload | Stopped by the process | Not stopped |   |   |   |   |   |   |   |   |
| Signal came late |   |   | 15 | -37400.7 | 4 | 15 | 0 |   |   |   |   |   |   |   |   |
| Office changed the service record |   |   | 29 | -8247.57 | 0 | 26 | 3 |   |   |   |   |   |   |   |   |
| Move keyed late |   |   | 11 | -31217.2 | 0 | 9 | 2 |   |   |   |   |   |   |   |   |
| Last day not over yet |   |   | 9 | 1392.75 | 0 | 9 | 0 |   |   |   |   |   |   |   |   |
| Total |   |   | 64 | -75472.7 | 4 | 59 | 5 |   |   |   |   |   |   |   |   |
| Evelyn's own note puts 47 of the 64 down to telemetry or missing readings. 15 were. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net change is negative because the credits were billed too high. Customers were over-credited and the correction takes it back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corr no | Month | Customer | Unit | Contract day from | Contract day to | Credit as billed | Credit corrected | Change | Evelyn's note | What really happened | Evidence | When we could have known (Central) | Credit file actually cut | Inputs close for a day 4 cut | Late days |
| CR-26-101 | Jan | Nellie Creek Petroleum LLC | RF-1555 | 2026-01-09 | 2026-01-15 | 1715.53 | 0 | -1715.53 | per Amy | Move keyed late | Move 20867 to the yard effective Jan 9 10:30, keyed Jan 16 14:48 by jmora | 2026-01-16 14:48 | 2026-02-01 11:05 | 2026-02-04 17:30 |   |
| CR-26-102 | Jan | Salt Fork Gathering LLC | RF-1279 | 2026-01-19 | 2026-01-21 | 342.97 | 0 | -342.97 | telemetry | Office changed the service record | WO-62527 line 3: line DT-240 / 37.50 h deleted by jmora. Order's modified time stayed Jan 20 | 2026-01-26 09:00 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-103 | Jan | Nellie Creek Petroleum LLC | RF-1362 | 2026-01-10 | 2026-01-11 | 0 | 237.04 | 237.04 | shows down, customer says not our fault | Office changed the service record | WO-62125 line 1: code DT-110 changed to DT-240 by plangley. Order's modified time stayed Jan 11 | 2026-02-03 16:56 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-104 | Jan | Nellie Creek Petroleum LLC | RF-1150 | 2026-01-12 | 2026-01-14 | 778.45 | 0 | -778.45 | hours changed after we billed | Office changed the service record | WO-62195 line 1: code DT-220 changed to DT-110 by bhall. Order's modified time stayed Jan 14 | 2026-01-20 10:25 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-105 | Jan | Bar-K Resources LLC | RF-1197 | 2026-01-31 | 2026-01-31 | 6.95 | 130.2 | 123.25 | telemetry | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-02-01 09:20 | 2026-02-01 11:05 | 2026-02-05 00:30 |   |
| CR-26-106 | Jan | Sandstone Draw Energy LP | RF-1438 | 2026-01-27 | 2026-01-31 | 1104.05 | 0 | -1104.05 | unit was not even there | Move keyed late | Move 20903 to the yard effective Jan 27 09:00, keyed Feb 4 13:01 by plangley | 2026-02-04 13:01 | 2026-02-01 11:05 | 2026-02-04 17:30 |   |
| CR-26-107 | Jan | Turkey Mountain Exploration | RF-1303 | 2026-01-10 | 2026-01-18 | 3198.41 | 0 | -3198.41 | telemetry - showed down, was in yard | Move keyed late | Move 20869 to the yard effective Jan 10 09:15, keyed Jan 19 08:30 by plangley | 2026-01-19 08:30 | 2026-02-01 11:05 | 2026-02-04 17:30 |   |
| CR-26-108 | Jan | Nellie Creek Petroleum LLC | RF-1426 | 2026-01-18 | 2026-01-20 | 892.64 | 0 | -892.64 | telemetry | Office changed the service record | WO-62493 line 5: line DT-220 / 59.42 h deleted by plangley. Order's modified time stayed Jan 20 | 2026-01-26 08:04 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-109 | Jan | Hominy Creek Gas Co. | RF-1698 | 2026-01-24 | 2026-01-31 | 4730.53 | 0 | -4730.53 | telemetry - no data | Signal came late | 8 day(s) of messages arrived Feb 2 16:24, up to 9 days late. Billed as down | 2026-02-02 16:24 | 2026-02-01 11:05 | 2026-02-05 00:30 | 8 |
| CR-26-110 | Jan | Hominy Creek Gas Co. | RF-1567 | 2026-01-10 | 2026-01-16 | 3474.22 | 0 | -3474.22 | missing readings | Signal came late | 7 day(s) of messages arrived Jan 20 03:36, up to 9 days late. Billed as down | 2026-01-20 03:36 | 2026-02-01 11:05 | 2026-02-05 00:30 | 7 |
| CR-26-111 | Jan | Nellie Creek Petroleum LLC | RF-1559 | 2026-01-11 | 2026-01-13 | 171.08 | 0 | -171.08 | telemetry | Office changed the service record | WO-62155 line 4: line DT-220 / 27.93 h deleted by plangley. Order's modified time stayed Jan 12 | 2026-01-19 13:22 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-112 | Jan | Sandstone Draw Energy LP | RF-1063 | 2026-01-22 | 2026-01-23 | 467.2 | 0 | -467.2 | telemetry late | Office changed the service record | WO-62713 line 2: line DT-240 / 40.40 h deleted by plangley. Order's modified time stayed Jan 23 | 2026-02-04 13:16 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-113 | Jan | Little Caney Operating Inc. | RF-1156 | 2026-01-11 | 2026-01-13 | 400.46 | 0 | -400.46 | telemetry | Signal came late | 3 day(s) of messages arrived Jan 17 10:58, up to 6 days late. Billed as down | 2026-01-17 10:58 | 2026-02-01 11:05 | 2026-02-05 00:30 | 3 |
| CR-26-114 | Jan | Hominy Creek Gas Co. | RF-1181 | 2026-01-08 | 2026-01-13 | 1555.62 | 0 | -1555.62 | telemetry | Signal came late | 6 day(s) of messages arrived Jan 17 13:53, up to 9 days late. Billed as down | 2026-01-17 13:53 | 2026-02-01 11:05 | 2026-02-05 00:30 | 6 |
| CR-26-115 | Jan | Salt Fork Gathering LLC | RF-1351 | 2026-01-19 | 2026-01-20 | 0 | 134.41 | 134.41 | hours changed after we billed | Office changed the service record | WO-62518 line 8: code DT-120 changed to DT-220 by jmora. Order's modified time stayed Jan 20 | 2026-01-26 12:55 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-116 | Jan | Salt Fork Gathering LLC | RF-1565 | 2026-01-31 | 2026-01-31 | 0.19 | 165.04 | 164.85 | telemetry missed the last night | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-02-01 09:20 | 2026-02-01 11:05 | 2026-02-05 00:30 |   |
| CR-26-117 | Jan | Nellie Creek Petroleum LLC | RF-1652 | 2026-01-23 | 2026-01-24 | 304.32 | 0 | -304.32 | telemetry | Office changed the service record | WO-62758 line 3: code DT-210 changed to DT-120 by bhall. Order's modified time stayed Jan 24 | 2026-02-11 13:47 | 2026-02-01 11:05 | 2026-02-04 20:00 |   |
| CR-26-118 | Feb | Turkey Mountain Exploration | RF-1474 | 2026-02-14 | 2026-02-22 | 2385.44 | 0 | -2385.44 | per Amy | Move keyed late | Move 20937 to the yard effective Feb 14 10:15, keyed Feb 23 10:04 by plangley | 2026-02-23 10:04 | 2026-03-01 11:01 | 2026-03-04 17:30 |   |
| CR-26-119 | Feb | Salt Fork Gathering LLC | RF-1051 | 2026-02-28 | 2026-02-28 | 19.71 | 168.99 | 149.28 | telemetry late | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-03-01 09:20 | 2026-03-01 11:01 | 2026-03-05 00:30 |   |
| CR-26-120 | Feb | Hominy Creek Gas Co. | RF-1182 | 2026-02-11 | 2026-02-20 | 4383.94 | 0 | -4383.94 | missing readings | Signal came late | 10 day(s) of messages arrived Feb 24 17:07, up to 13 days late. Billed as down | 2026-02-24 17:07 | 2026-03-01 11:01 | 2026-03-05 00:30 | 10 |
| CR-26-121 | Feb | Hominy Creek Gas Co. | RF-1646 | 2026-02-17 | 2026-02-19 | 832.58 | 0 | -832.58 | telemetry late | Signal came late | 3 day(s) of messages arrived Feb 23 04:17, up to 5 days late. Billed as down | 2026-02-23 04:17 | 2026-03-01 11:01 | 2026-03-05 00:30 | 3 |
| CR-26-122 | Feb | Sandstone Draw Energy LP | RF-1661 | 2026-02-28 | 2026-02-28 | 19.67 | 159.62 | 139.95 | telemetry missed the last night | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-03-01 09:20 | 2026-03-01 11:01 | 2026-03-05 00:30 |   |
| CR-26-123 | Feb | Salt Fork Gathering LLC | RF-1323 | 2026-02-23 | 2026-02-28 | 1903.44 | 0 | -1903.44 | telemetry - showed down, was in yard | Move keyed late | Move 20958 to the yard effective Feb 23 09:15, keyed Mar 2 15:07 by jmora | 2026-03-02 15:07 | 2026-03-01 11:01 | 2026-03-04 17:30 |   |
| CR-26-124 | Feb | Sandstone Draw Energy LP | RF-1434 | 2026-02-15 | 2026-02-17 | 299.15 | 0 | -299.15 | telemetry | Office changed the service record | WO-63932 line 1: code DT-210 changed to DT-110 by dtiger. Order's modified time stayed Feb 16 | 2026-03-04 14:50 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-125 | Feb | Salt Fork Gathering LLC | RF-1057 | 2026-02-09 | 2026-02-10 | 286.3 | 0 | -286.3 | hours changed after we billed | Office changed the service record | WO-63614 line 1: code DT-220 changed to DT-140 by jmora. Order's modified time stayed Feb 10 | 2026-02-16 09:53 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-126 | Feb | Bar-K Resources LLC | RF-1343 | 2026-02-10 | 2026-02-12 | 731.83 | 0 | -731.83 | telemetry | Office changed the service record | WO-63680 line 2: code DT-230 changed to DT-110 by bhall. Order's modified time stayed Feb 11 | 2026-02-18 12:41 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-127 | Feb | Turkey Mountain Exploration | RF-1441 | 2026-02-20 | 2026-02-22 | 0 | 432.72 | 432.72 | hours changed after we billed | Office changed the service record | WO-64241 line 2: code DT-130 changed to DT-240 by dtiger. Order's modified time stayed Feb 22 | 2026-03-03 13:24 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-128 | Feb | Hominy Creek Gas Co. | RF-1691 | 2026-02-20 | 2026-02-22 | 275.78 | 0 | -275.78 | telemetry | Office changed the service record | WO-64253 line 6: line DT-220 / 30.64 h deleted by bhall. Order's modified time stayed Feb 21 | 2026-03-04 10:26 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-129 | Feb | Sandstone Draw Energy LP | RF-1500 | 2026-02-18 | 2026-02-20 | 854.26 | 0 | -854.26 | telemetry wrong on downtime | Office changed the service record | WO-64098 line 1: line DT-210 / 55.03 h deleted by plangley. Order's modified time stayed Feb 20 | 2026-02-25 09:21 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-130 | Feb | Nellie Creek Petroleum LLC | RF-1681 | 2026-02-14 | 2026-02-15 | 312.1 | 0 | -312.1 | telemetry | Office changed the service record | WO-63907 line 3: code DT-210 changed to DT-120 by jmora. Order's modified time stayed Feb 15 | 2026-02-20 08:46 | 2026-03-01 11:01 | 2026-03-04 20:00 |   |
| CR-26-131 | Feb | Hominy Creek Gas Co. | RF-1313 | 2026-02-22 | 2026-02-28 | 3870.89 | 0 | -3870.89 | telemetry - no data | Signal came late | 7 day(s) of messages arrived Mar 13 11:42, up to 19 days late. Billed as down | 2026-03-13 11:42 | 2026-03-01 11:01 | 2026-03-05 00:30 | 7 |
| CR-26-132 | Mar | Bar-K Resources LLC | RF-1128 | 2026-03-31 | 2026-03-31 | 38.05 | 256.01 | 217.96 | telemetry | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-04-01 09:20 | 2026-04-01 11:57 | 2026-04-04 00:30 |   |
| CR-26-133 | Mar | Bar-K Resources LLC | RF-1129 | 2026-03-31 | 2026-03-31 | 17.71 | 175.48 | 157.77 | telemetry missed the last night | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-04-01 09:20 | 2026-04-01 11:57 | 2026-04-04 00:30 |   |
| CR-26-134 | Mar | Little Caney Operating Inc. | RF-1617 | 2026-03-24 | 2026-03-31 | 3618.99 | 0 | -3618.99 | telemetry - no data | Signal came late | 8 day(s) of messages arrived Apr 2 15:50, up to 9 days late. Billed as down | 2026-04-02 15:50 | 2026-04-01 11:57 | 2026-04-04 00:30 | 8 |
| CR-26-135 | Mar | Salt Fork Gathering LLC | RF-1119 | 2026-03-04 | 2026-03-06 | 513.96 | 0 | -513.96 | telemetry | Office changed the service record | WO-64829 line 3: line DT-240 / 48.28 h deleted by plangley. Order's modified time stayed Mar 6 | 2026-03-10 10:05 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-136 | Mar | Salt Fork Gathering LLC | RF-1352 | 2026-03-15 | 2026-03-17 | 712.86 | 0 | -712.86 | shows down, customer says not our fault | Office changed the service record | WO-65377 line 2: line DT-210 / 68.18 h deleted by jmora. Order's modified time stayed Mar 17 | 2026-03-23 12:31 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-137 | Mar | Sandstone Draw Energy LP | RF-1680 | 2026-03-31 | 2026-03-31 | 12.55 | 245.4 | 232.85 | telemetry missed the last night | Last day not over yet | One day, the last of the month. It ended 09:00 on the 1st, after the pull of run data. Signal was on time | 2026-04-01 09:20 | 2026-04-01 11:57 | 2026-04-04 00:30 |   |
| CR-26-138 | Mar | Kiowa Flats Production Co. | RF-1383 | 2026-03-11 | 2026-03-18 | 2981.75 | 0 | -2981.75 | telemetry late | Signal came late | 8 day(s) of messages arrived Mar 22 15:42, up to 11 days late. Billed as down | 2026-03-22 15:42 | 2026-04-01 11:57 | 2026-04-04 00:30 | 8 |
| CR-26-139 | Mar | Nellie Creek Petroleum LLC | RF-1277 | 2026-03-11 | 2026-03-17 | 1817.04 | 0 | -1817.04 | missing readings | Signal came late | 7 day(s) of messages arrived Mar 21 03:48, up to 9 days late. Billed as down | 2026-03-21 03:48 | 2026-04-01 11:57 | 2026-04-04 00:30 | 7 |
| CR-26-140 | Mar | Salt Fork Gathering LLC | RF-1308 | 2026-03-16 | 2026-03-18 | 0 | 112.69 | 112.69 | telemetry wrong on downtime | Office changed the service record | WO-65414 line 7: code DT-140 changed to DT-240 by bhall. Order's modified time stayed Mar 17 | 2026-03-24 13:35 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-141 | Mar | Hominy Creek Gas Co. | RF-1488 | 2026-03-24 | 2026-03-31 | 2495.63 | 0 | -2495.63 | telemetry | Signal came late | 8 day(s) of messages arrived Apr 3 13:32, up to 10 days late. Billed as down | 2026-04-03 13:32 | 2026-04-01 11:57 | 2026-04-04 00:30 | 8 |
| CR-26-142 | Mar | Hominy Creek Gas Co. | RF-1548 | 2026-03-07 | 2026-03-11 | 1292.24 | 0 | -1292.24 | per Amy | Move keyed late | Move 20978 to the yard effective Mar 7 11:15, keyed Mar 12 13:47 by afields | 2026-03-12 13:47 | 2026-04-01 11:57 | 2026-04-03 17:30 |   |
| CR-26-143 | Mar | Nellie Creek Petroleum LLC | RF-1097 | 2026-03-05 | 2026-03-06 | 523.39 | 0 | -523.39 | shows down, customer says not our fault | Office changed the service record | WO-64898 line 3: code DT-220 changed to DT-120 by plangley. Order's modified time stayed Mar 6 | 2026-03-11 15:29 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-144 | Mar | Bar-K Resources LLC | RF-1672 | 2026-03-07 | 2026-03-15 | 4501.09 | 0 | -4501.09 | telemetry - showed down, was in yard | Move keyed late | Move 20986 to the yard effective Mar 7 09:00, keyed Mar 16 08:32 by plangley | 2026-03-16 08:32 | 2026-04-01 11:57 | 2026-04-03 17:30 |   |
| CR-26-145 | Mar | Kiowa Flats Production Co. | RF-1052 | 2026-03-26 | 2026-03-27 | 144.71 | 0 | -144.71 | hours changed after we billed | Office changed the service record | WO-65908 line 4: line DT-240 / 33.52 h deleted by bhall. Order's modified time stayed Mar 27 | 2026-04-01 16:07 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-146 | Mar | Nellie Creek Petroleum LLC | RF-1254 | 2026-03-19 | 2026-03-20 | 0 | 314.27 | 314.27 | shows down, customer says not our fault | Office changed the service record | WO-65586 line 3: code DT-140 changed to DT-230 by dtiger. Order's modified time stayed Mar 20 | 2026-04-03 15:26 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-147 | Mar | Little Caney Operating Inc. | RF-1430 | 2026-03-13 | 2026-03-15 | 1095.14 | 0 | -1095.14 | telemetry - no data | Signal came late | 3 day(s) of messages arrived Mar 19 05:46, up to 5 days late. Billed as down | 2026-03-19 05:46 | 2026-04-01 11:57 | 2026-04-04 00:30 | 3 |
| CR-26-148 | Mar | Bar-K Resources LLC | RF-1505 | 2026-03-10 | 2026-03-12 | 192.93 | 0 | -192.93 | hours changed after we billed | Office changed the service record | WO-65118 line 1: code DT-210 changed to DT-130 by bhall. Order's modified time stayed Mar 11 | 2026-03-18 08:57 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |
| CR-26-149 | Mar | Kiowa Flats Production Co. | RF-1185 | 2026-03-20 | 2026-03-22 | 0 | 444.08 | 444.08 | telemetry late | Office changed the service record | WO-65657 line 4: code DT-120 changed to DT-220 by bhall. Order's modified time stayed Mar 22 | 2026-04-13 10:59 | 2026-04-01 11:57 | 2026-04-03 20:00 |   |

… (15 more rows and more columns in the original file)

**Sheet: 12 Which day to cut**

| How many of the 64 stop, by the day the credits are cut |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counted from the last columns of tab 11. The process is the same in every row. Only the day changes. |   |   |   |   |   |   |   |
| Credit file at 08:00 on | Signal late | Service record | Move keyed late | Last day | Stopped, of 64 | Invoices go out | What to know |
| The 1st (what Evelyn asked) | 15 | 17 | 7 | 0 | 39 | The 2nd | Last contract day is not over. Nine wrong by design |
| Business day 1 | 15 | 17 | 7 | 4 | 43 | Day 2 | When day 1 is the 1st, same problem |
| Business day 2 | 15 | 18 | 8 | 9 | 50 | Day 3 |   |
| Business day 3 | 15 | 21 | 8 | 9 | 53 | Day 4 |   |
| Business day 4 (recommended) | 15 | 26 | 9 | 9 | 59 | Day 5 | Same day the certificate is due. Evelyn still gets her full day |
| Business day 5 | 15 | 26 | 9 | 9 | 59 | Day 6 | Stops no more than day 4, and the certificate would go before she has proofed |

… (the rest is in the original file)
