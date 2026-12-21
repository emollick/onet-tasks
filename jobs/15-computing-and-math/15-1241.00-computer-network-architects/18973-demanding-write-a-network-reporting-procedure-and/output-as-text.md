# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WAN\_report\_FY26Q1.pdf

[Open the file](output/WAN_report_FY26Q1.pdf) · PDF, 45 KB

```
Delta Division WAN report: FY26 Q1 (November 2025 to January 2026)
 5 February 2026   |   To: Abebe West, Judy Bradley, Samuel Rodriguez   |   Copy: Beverly Brooks   |   From: Network Engineering
This replaces the scorecard sent on 2 February. Please discard that one. Its numbers were wrong.
29 of 40
Data centers 1 of 2.  River terminals 3 of 6.  Mills 3 of 4.  Elevators 10 of 14.  Farm stores 12 of 14.
sites met their commitment
Sites that missed: 11 (minutes down in agreed hours)
Site
Allowed
Down  What happened
Hollandale HQ / Data Center 1
13
54  19 Nov: both edge routers reloaded on one software fault. Sites ran from Memphis.
Rosedale river terminal
13
72  11 Jan: router swap ran to 05:12. We had announced 04:00.
Helena river terminal
13
19  30 Dec: one carrier shelf dropped both circuits.
Osceola river terminal
13
17  20 Nov and 6 Jan: carrier ring faults, 8 and 9 min. Our monitor missed both.
Greenwood cottonseed oil mill
133
195  24 Nov: plant breaker tripped and the network room lost power.
Marks elevator
53
266  17 Dec: one pole line carried both circuits.
Anguilla elevator
53
160  10 Nov: carrier cabinet lost power.
Tallulah elevator
53
490  21 Jan: fiber cut by a ditch crew.
Dumas elevator
53
64  14 Jan: emergency router power supply swap in working hours.
Clarksdale farm store
251
290  9 Dec: carrier power supply (our monitor was down). 7 Jan: line cut.
Batesville farm store
251
380  26-28 Nov: cable cut. Store shut until 11:30 the day after Thanksgiving.
Four-nines sites, minutes used of 13:  Hollandale 54,  Memphis 0,  Greenville 0,  Rosedale 72,  Helena 19,  Lake Providence 0,  Osceola 17,  Vicksburg 0
Why the numbers moved
•  The old 99.69% averaged 62 circuits around the clock. One bad site disappeared in the average.
Circuits to order: 15 August harvest, and spring at the stores
Site
Path
Mbps, now to new
Sign by
Last one arrives
Busiest month if we do nothing
Greenwood cottonseed oil mill
A, then B
50 to 100 each
Now (late)
9 Jul
104% of one path in Oct
Lexington farm store
A
10 to 25
Now (late)
9 Jun
151% of the circuit in Apr
Wynne farm store
A
20 to 50
Now (late)
10 May
97% of the circuit in Apr
Portageville elevator
A
20 to 30
Now (late)
7 Sep
90% of the circuit in Sep
Charleston farm store
A
15 to 25
Now (late)
10 Apr
97% of the circuit in Apr
Forrest City farm store
A
20 to 50
15 Feb
1 Apr
98% of the circuit in Apr
Rosedale river terminal
B, then A
50 to 100 each
16 Feb / 18 Mar
15 Aug
111% of one path in Oct
Ruleville elevator
A
30 to 50
16 Feb
15 Aug
85% of the circuit in Sep
Osceola river terminal
B, then A
100 to 200 each
18 Mar / 17 Apr
15 Aug
98% of one path in Oct
Drew elevator
A
20 to 50
18 Mar
15 Aug
142% of the circuit in Sep
Greenville river terminal
B, then A
200 to 500 each
17 Apr / 17 May
15 Aug
150% of one path in Oct
McGehee elevator
A
50 to 100
17 Apr
15 Aug
90% of the circuit in Sep
Blytheville elevator
A
30 to 100
17 May
15 Aug
138% of the circuit in Sep
Hollandale HQ / Data Center 1
B
500 to 1000
16 Jun
15 Aug
108% of one path in Oct
What we need from you
Abebe
Take the site count to the board, not a percentage. Back the order list.
Judy
Samuel
Beverly
What you asked for and will not get
Abebe
Abebe
Judy
A report with no circuits in it. Your results are by site. Beverly can only buy circuits, so the order list stays.
Samuel
Lexington fixed for spring. The carrier needs 120 days. (A store down at 2 a.m. no longer counts. You do get that one.)
Abebe: this is your one number for the March board. It counts each site in the hours we promised it, and 
only when no path worked.
Was there a capacity problem? Yes. Judy is right. Drew and Blytheville ran full last September and 
October and dropped 7 to 10% of their traffic.
Will the sites be able to work this harvest? Yes for bandwidth, if the orders below are signed on time. 
Portageville will be three weeks late whatever we do.
Two cautions. Shaw was in and out on 20 January. We counted the 155 minutes it was down. Count the whole spell and it misses too, which makes 28 of 40. And we 
found no outage at Memphis, Greenville, Lake Providence or Vicksburg, but our checks are too slow to prove 99.99%.
•  The monitor sits in the Hollandale data center. When that dropped off on 19 November, it marked every site down. On 9 December it stopped for five hours and 
missed Clarksdale with its registers down. We corrected both from carrier tickets.
•  Use was measured against the port, not the bandwidth we buy. Drew buys 20 Mbps on a 100 Mbps port. The scorecard would have shown 17% in September. The 
circuit was full.
Greenwood is over the limit already. "Of one path" means the other path has failed and this one carries the site. Late rows assume we sign on 9 February. Hollandale 
and Greenville are estimates until their counters are fixed. Bandwidth does not stop cable cuts: eight elevators have only one path.
Confirm 15 August, and your nine sites on the list, by 13 February. Portageville cannot arrive before 7 September. Until then it will run near its 
limit, and we will put scale tickets first.
Approve the four store orders by 13 February. Only Forrest City can land by 1 April. At the other three we will put card payments ahead of 
everything else until then. Tell us your busiest weeks.
Operations money for this list, in date order. We have no prices yet. We are asking Amber Perry for quotes. Also: the monitoring license ends 31 
October, the day before your new money.
Everything checked once a minute. That is 57,000 readings per five minutes on a system that silently drops them past 12,000. We will check all 62 
WAN circuits once a minute instead, at no cost.
Pass or fail on four nines every month. The promise is 13 minutes a quarter. Each month you will see minutes used. A miss is reported in the 
month it happens, a pass only at quarter close.
```

## WAN\_reporting\_procedure.docx

[Open the file](output/WAN_reporting_procedure.docx) · Word document, 48 KB

Procedure for Delta Division: availability, reliability, capacity and utilization, every month and at quarter close

| Date          | 5 February 2026                                                                         |
|---------------|-----------------------------------------------------------------------------------------|
| In force from | The February 2026 numbers, reported in March                                            |
| Answers to    | NSC-07, Network Services Commitment, revision C (section 6 asks for this procedure)     |
| Run by        | Natalie Ellis, Network Operations Center                                                |
| Owner         | Regina Schultz, Network Engineering. Approval: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Works with    | WAN_workbook_FY26Q1.xlsx                                                                |

#### 1. What changes

Natalie, this replaces your notes of 30 January. You still use the NMS, Amber's tickets and the ITSM export. You stop pairing events by hand, because the workbook does it. You start opening the tickets every month, because the NMS alone gets sites wrong.

| **Before**                                 | **Now**                                                            |
|--------------------------------------------|--------------------------------------------------------------------|
| One average of 62 circuits                 | A count of sites that met NSC-07, out of 40                        |
| All hours, every circuit                   | Each site in its own agreed hours, down only when no path works    |
| Times in UTC, from the NMS only            | Times in Central. Carrier ticket and change record first, NMS last |
| Tickets opened when somebody argues        | Tickets, changes and incidents loaded before you publish           |
| Use as a share of the port                 | Use as a share of the bandwidth we buy                             |
| Red box if a circuit passes 80% this month | 12-month projection, with the date each order must be signed       |
| About 4 hours, more in a bad month         | About 5 hours. 6 at quarter close                                  |

**Before your first live run, rehearse.** Open the workbook as delivered. It holds FY26 Q1 already. Site_Results should say 29 of 40 and Checks should show no "Fix". Then change nothing but Settings and watch what moves. Close without saving.

#### 2. Who does what, and when

Workday 1 is the first weekday of the month. For February's numbers, workday 1 is Monday 2 March and the report goes out on Friday 6 March.

| **When**        | **Who**             | **What**                                                                                                                    |
|-----------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Workday 1       | Wei                 | Exports land on the file share (Appendix A, item 6). Until that is set up, you run them yourself with your read-only login. |
| Workday 1       | Amber               | Sends tickets for the quarter to date, and says what changed in the inventory.                                              |
| Workdays 1 to 3 | Natalie             | Runs sections 4 and 5. Asks Amber about outages with no ticket.                                                             |
| Workday 4       | Regina              | Reads the page and the Checks tab. Approves it. Emeka if she is away.                                                       |
| Workday 5       | Natalie             | Sends the page to Abebe, Judy and Samuel, copy to Beverly. Files the month.                                                 |
| Quarter close   | Network Engineering | Checks the growth and season settings and the order list with you. Judges near misses.                                      |

##### Your time

Emeka can spare you six hours a month. These are estimates. Time the first two runs and tell Emeka if they are wrong.

| **Step**                                 | **Month**  | **Quarter close** |
|------------------------------------------|------------|-------------------|
| Copy the file, change Settings           | 10 min     | 10 min            |
| Export and paste                         | 35         | 35                |
| Inventory with Amber                     | 15         | 15                |
| Blind periods and Checks                 | 40         | 40                |
| Read Site_Outages, chase missing tickets | 75         | 75                |
| Capacity and orders                      | 40         | 50                |
| Write the page                           | 60         | 75                |
| Review, send, file                       | 30         | 50                |
| **Total**                                | **5 h 05** | **5 h 50**        |

If you run out of time, skip the wording on capacity and say so on the page. Never skip Checks or Site_Outages.

#### 3. What we measure

| **Word**              | **What it means here**                                                                                                                                                                                                       |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Site down             | No path reaches business systems in either data center. If one path works, the site is up. A data center is down when the WAN cannot reach it on any path.                                                                   |
| Availability          | 1 minus (minutes down in agreed hours / agreed minutes), for the quarter. Cause does not matter. Announced work is left out (section 5, rule 4).                                                                             |
| Allowed minutes       | What the target leaves for the quarter. In a 92-day quarter: 13 for data centers and terminals, 133 for mills. In FY26 Q1, 53 for elevators and 251 for stores. They change with the calendar, so read them in Site_Results. |
| Missed, met, on track | **Missed** as soon as the allowed minutes are gone. **Met** only at quarter close. Until then, **on track**.                                                                                                                 |
| Reliability           | Number of site outages, mean time to restore, and open hours between outages. For circuits: faults, repair time by carrier, and repeat faults (6 or more in a quarter). NSC-07 sets no target for these.                     |
| Utilization           | The 95th percentile of 5-minute readings in the month, higher of in and out, divided by **purchased** bandwidth. We call this busy-period use. NSC-07 does not define the term.                                              |
| Capacity              | Busy-period use at or below 80%. Where two paths share load (data centers, terminals, mills), both loads added together must fit in 80% of the smaller path.                                                                 |
| Full circuit          | Shaper drop of 1% or more in a month. The reading is then too low to show true demand.                                                                                                                                       |

#### 4. The monthly run

Yellow cells are yours. White cells are formulas.

##### Set up

1.  Open last month's file. Save As **WAN_workbook_FY26Q2_Feb.xlsx**, with the right quarter and month.

2.  On **Settings**, change Report through, Report date, Last month with a p95 reading, and Earliest realistic signature. For February: 1 Mar 2026, the day you send, 202602, and the next date Beverly could sign.

3.  First month of a quarter only: change Quarter starts (1 Feb 2026) and the label (FY26 Q2). Clear column T of Site_Results.

##### Export and paste

Export the quarter so far every time, not only the month. Late tickets then correct earlier months by themselves.

1.  **In_Events.** NMS status events from 7 days before the quarter starts until now. Clear A6:G, then paste. Do not convert UTC. The workbook does it.

2.  **In_P95.** Run the saved report WAN monthly p95 for the month just ended. Add its 62 rows under the last row. Run it within the month: after 100 days the NMS only has averages and the figure comes out about 20% low.

3.  **In_Tickets, In_Changes, In_Incidents.** Clear the yellow rows from row 6 down and paste the quarter to date there, without the heading rows. Leave the formula columns on the right alone.

4.  **Inv_Circuits and Inv_BW_Changes.** Type in any bandwidth change Amber reports, in both tabs. Type the signing date of any order in column S of Calc_Orders.

##### Find the times the monitor was blind

1.  Filter In_Events for SERVICE_STARTED. Each one means the monitor stopped. Add a "Collector stopped" row on Settings. The start is the last heartbeat in the event detail, changed to Central.

2.  Look in In_Incidents for any loss of the Hollandale data center. Add a "DC1 isolated" row with the incident's times.

##### Clear the Checks

1.  Every **Fix** must go. The tab says how.

2.  Every **Look** needs you to read something and decide. Write what you decided under the list.

##### Read the outages

1.  Go down **Site_Outages** line by line. FY26 Q1 has 37 lines. Ask: did this site really lose service then? Use section 5.

2.  Send Amber the lines marked "no ticket". They count whether or not she finds one.

3.  In **Site_Results**, column T, type one line for each missed site: the date and what failed. Plain words.

##### Capacity and orders

1.  On **Capacity** and **Two_Path**, look for new orange or red since last month.

2.  On **Orders**, see what must be signed before the next report. Send Amber and Beverly those lines the same day. Do not wait for the report.

##### Write the page and send it

1.  On **Report**, the numbers and both tables fill themselves. Retype the text (section 8).

2.  Print the Report tab to PDF. It must be one page. Read it as Judy would.

3.  Regina approves. Send it. File it (section 7).

#### 5. Rules for deciding what counts

The workbook applies rules 1 to 5 and 7 to 9. You check them. Each has a case from Q1.

| **Rule**                                                                                                                                                                                                                        | **Case from FY26 Q1**                                                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **1. Which time to believe.** In this order: your override, the change record, the carrier ticket, the NMS. For a data center outage, the incident. With the NMS alone, start at the first failed check, not at the DOWN event. | Marks, 17 December. The NMS says both down from 09:27 to 13:42. The tickets say 09:14 to 13:40. We count 266 minutes.            |
| **2. Sites, not circuits.** With two paths, only the time both were out counts.                                                                                                                                                 | Belzoni, 22 December. One path was out 245 minutes, the other 184. Together, 61.                                                 |
| **3. Agreed hours only.** Elevators run all hours from 15 August to 15 November, holidays included.                                                                                                                             | Batesville was down 43 hours over Thanksgiving. 380 of those minutes were open hours.                                            |
| **4. Announced work is left out** if the site was told five business days ahead, and only inside the window. Emergency work counts.                                                                                             | Rosedale, 11 January. Window to 04:00, back at 05:12. We count 72 minutes. Dumas, 14 January, was an emergency. All 64 count.    |
| **5. When the monitor was blind,** use tickets and incidents. Ignore DOWN events while DC1 is cut off, unless a ticket shows a real fault.                                                                                      | Tunica, 19 November. A technician opened the wrong tray while DC1 was down. Its 42 minutes are real. The other 38 sites were up. |
| **6. On-and-off faults.** Count the drops the NMS measured, not the whole spell. If counting the whole spell would turn met into missed, say so on the page.                                                                    | Shaw, 20 January. Seven drops, 155 minutes: met. The whole spell, 410 minutes, would be a miss.                                  |
| **7. Cause does not matter.** Site power and our own mistakes count.                                                                                                                                                            | Greenwood, 24 November. The plant lost power. 195 minutes.                                                                       |
| **8. No ticket still counts.**                                                                                                                                                                                                  | Wynne, 19 December. 55 minutes, no ticket. Traffic stopped, so it was real.                                                      |
| **9. Outages across a boundary** are split at midnight on the first.                                                                                                                                                            | Lexington went down on 31 January. 150 minutes are in Q1. 25 more belong to Q2.                                                  |
| **10. Overrides need evidence.** Name the record on the Overrides tab. A phone call is not enough.                                                                                                                              | None in Q1.                                                                                                                      |

#### 6. Capacity and projection

##### How the projection works

- **Start** with the same month last year, so harvest and spring are built in.

- **Multiply** by that circuit's own growth: its last 12 months against the 12 before.

- **Correct** full months. A full circuit cannot show what it was asked to carry. We take the rise that similar sites had that month, if it is higher.

- **Old months** came from hourly averages and are raised to match 5-minute readings. Without this, every circuit seems to jump about 20% in November 2025. It did not.

We tested it on August to October 2025, using only data up to July. Over 39 circuits with clean readings the average miss was 3%. Nine in ten were within 6%. It has not been tested on a circuit that was full, and those are the ones we are ordering, so treat their peaks as approximate.

##### DC1 and Greenville

Their four circuits use counters that start again at zero above 114.5 Mbps. Until Wei changes the template, the workbook estimates them. DC1 comes from DC2, because the two move together: 1.5 times for path A and 1.0 for path B. Greenville comes from the other five terminals. After the change, type the first full month in Settings (First month with corrected counters).

##### When to raise an order

When the projection passes 80%, the circuit goes on the Orders tab. The sign-by date is the date we need it, less the carrier's lead time. Lead times run from signature. The date we need it is:

- 15 August for data centers, terminals and elevators. Move this forward each year.

- The first month over 80% for mills and stores.

The size allows one more year of growth plus 10%. For DC1 and Greenville, wait for one month of true readings before we sign. The dates leave room for that.

##### Once a year

In March, move the low-season reference on Settings to the December just past. In September, add the new fiscal year's holidays.

#### 7. Quarter close

Do the monthly run with Report through set to the first day of the next quarter. Then:

1.  Check that Settings now says "Is this a quarter close? Yes". On track becomes met.

2.  List every site within 25% of its allowed minutes, either side. Go through them with Network Engineering. In Q1 that was Dumas, Clarksdale, Eudora and Tunica.

3.  Compare reliability with the last quarter: outages, repair time by carrier, repeat circuits.

4.  Confirm the 5-minute detail for the whole quarter is on the file share, and open one file to be sure.

5.  File the set below.

##### What to file, for 24 months (NSC-07 section 6)

The five exports as received, the 5-minute traffic detail for 62 circuits, the workbook, and the PDF. One folder a month on the share Wei sets up. The NMS deletes detail after 100 days, so the files are the only copy. **The first deadline is now:** 1 November starts to disappear in the early hours of 9 February.

#### 8. Writing the page

- Keep it to one page and keep the order: the count, who missed, what to sign, what we need.

- Lead with sites. Name a circuit only where money must be spent.

- Give Beverly a circuit, a date and a reason. Never "bandwidth is tight."

- For data centers and terminals, show minutes used out of 13 each month. Pass is for quarter close.

- Do not print an average percentage for the division. If someone asks for one, send the site count.

- If a figure is an estimate or a close call, say so beside it.

- If an earlier month changed, say which site and why.

The Q1 page has two sections for one use only. After that, retype **Why the numbers moved** as **What changed since last month**, and **What you asked for and will not get** as **Orders signed and orders late**. Delete the red line at the top.

#### 9. When something goes wrong

| **If**                               | **Then**                                                                                                                                                                            |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Someone disputes a result            | Find the site in Site_Outages and send them the line: times, source, ticket. If they have a better record, use Overrides and reissue. Regina decides ties, because she owns NSC-07. |
| You find a mistake after sending     | Tell Regina the same day. Send a corrected page that says what changed at the top.                                                                                                  |
| The NMS stopped during the month     | Section 5, rule 5. Say on the page how long we could not see.                                                                                                                       |
| Cells show \#N/A or \#REF            | Close without saving and start again from last month's file. The usual cause is pasting over a formula column.                                                                      |
| A site or circuit is added or closed | Ask Network Engineering to change the tabs. They are built for 40 and 62.                                                                                                           |
| You are away                         | Emeka's cover follows this document with last month's file. Everything needed is in the two.                                                                                        |

#### Appendix A. NMS and router changes for Wei

No cost in any of these. Please do them in this order. Item 2 must come before item 3, or the engine goes over its limit. Aim to finish by 27 February, so that March is the first month measured properly.

**First, by Friday 6 February: copy the Q1 detail.** Export 5-minute traffic for the 62 WAN circuits, 1 November to 31 January, to a file share. The nightly job starts deleting it on 9 February.

[TABLE]

##### The load, in polls per 5 minutes

|                                             | **Polls**    | **Against 12,000**             |
|---------------------------------------------|--------------|--------------------------------|
| Today                                       | 11,832       | 168 to spare                   |
| Item 2: 380 elements, from 380 polls to 127 | \- 253       | 11,579                         |
| Item 3: 62 elements, from 62 polls to 310   | \+ 248       | **11,827. 173 to spare**       |
| If item 3 went first                        | 11,832 + 248 | 12,080. Over                   |
| If all WAN groups went to one minute        | 11,832 + 744 | 12,576. Over                   |
| If everything went to one minute            | 11,456 x 5   | 57,280. Nearly five times over |

##### Check it worked

- Item 1: next working day, HLD1-A shows more than 114.5 Mbps in busy hours. Expect about 170 in a winter month. Ignore the first reading after the change.

- Item 3: the engine reports about 11,827 polls and no skipped polls. Tell Natalie the date and time. She types it in Settings (Path check in force).

- To back out, put the old values back. If polls are skipped, undo item 3 first.

##### Please leave these alone

- **Suppress on maintenance: false.** If it were on, we would not have seen Rosedale run past its window.

- **Retention: 100 days.** Keeping 24 months of detail would take about 1,390 GB. The limit is 500 and 463 is used. Files do the job.

- **ACCESS-PORTS and WIRELESS-AP.** Locked until 30 September for the port audit.

##### Two questions

- Detail grows 1.9 GB a day and 37 GB is free. Is that net of deletions? If not, the database is full around 21 February.

- Can the Memphis edge routers test the path to each site themselves? That would give us a view when DC1 is down, with no license.

#### Appendix B. Where each NSC-07 clause is met

| **NSC-07** | **What it asks**                                                            | **Where**                                                                                                           |
|------------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| 1          | 40 sites, WAN only                                                          | Inv_Sites. Section 3                                                                                                |
| 2          | Three tiers, target per fiscal quarter, per site, in operating hours        | Settings, Site_Results. Section 3                                                                                   |
| 3          | Operating hours, holidays, elevator harvest calendar                        | Calendar tab. Section 5, rule 3                                                                                     |
| 4          | Up if any path reaches either data center                                   | Circuit_Log. Section 5, rules 2 and 5. The NMS tests only from DC1, so a fault on the DC2 side alone would not show |
| 4          | Cause does not matter, may be shown                                         | Section 5, rule 7. Reliability tab                                                                                  |
| 4          | Planned work: five business days, inside the window only, emergencies count | In_Changes. Section 5, rule 4                                                                                       |
| 5          | Busy-period use at or below 80% of bandwidth bought                         | Capacity tab. Section 6                                                                                             |
| 5          | One path must carry a data center, terminal or mill                         | Two_Path tab, part A                                                                                                |
| 5          | Standby only for scale tickets, card payments and voice                     | Two_Path tab, part B. Appendix A, item 5                                                                            |
| 6          | Monthly report, quarter close, written method                               | This document                                                                                                       |
| 6          | Raw data kept 24 months                                                     | Section 7. Detail before late October 2025 is already gone                                                          |

#### Appendix C. Decisions and assumptions

##### What each person asked for, and the answer

| **Who** | **Asked for**                          | **Answer**                                                                                                                                |
|---------|----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Abebe   | Poll everything once a minute          | No. The engine would need 57,280 polls and has 12,000. It drops the rest without saying. All 62 WAN path checks go to one minute instead. |
| Abebe   | Pass or fail on four nines every month | No. NSC-07 sets it per quarter: 13 minutes. He gets minutes used each month, a miss when it happens, and a pass at close.                 |
| Abebe   | One number                             | Yes, but not a percentage. Sites that met, out of 40.                                                                                     |
| Judy    | Nothing about circuits                 | Partly. Results are by site. The order list names circuits because Finance needs them.                                                    |
| Judy    | Every elevator ready for harvest       | Not Portageville. The carrier quotes 210 days. Signed on 9 February, it arrives on 7 September.                                           |
| Samuel  | No reports of stores down at night     | Yes. Agreed hours only. We still log them, because repeat faults start at night.                                                          |
| Samuel  | Ready for spring                       | Only Forrest City, if signed by 15 February. Charleston, Wynne and Lexington arrive after April begins.                                   |
| Beverly | Nothing that needs tool money          | Yes. Everything here is free except the circuits. The NMS license ends 31 October, a day before her money.                                |

##### What we assumed

- "Busy period" is the 95th percentile of all hours in the month. At stores, counting open hours only would read about 9% higher. No order depends on it. The 10% sizing margin covers it.

- "Five business days" counts weekdays after the day the site was told, leaving out company holidays.

- Carrier ticket times are right when they fit the NMS. They did, within minutes, in Q1.

- When DC1 dropped on 19 November, sites were up through DC2 within a minute, as the incident says. That minute is not counted.

- Harvest bandwidth is needed by 15 August. Judy said mid August.

- Orders can be signed from 9 February. Every late arrival date depends on it. Prices are not known.

- The 1% shaper drop, the six-fault repeat mark and the 10% margin are our choices, not NSC-07's.

##### For the next NSC-07 revision

- Define "busy period".

- Say how an on-and-off fault counts.

- Decide whether reliability should have a target.

## WAN\_workbook\_FY26Q1.xlsx

[Open the file](output/WAN_workbook_FY26Q1.xlsx) · Excel workbook, 2.6 MB

**Sheet: Start**

| WAN reporting workbook, Delta Division |   |
|---|---|
| Holds FY26 Q1 (November 2025 to January 2026), run from the exports of 2 February 2026. Follow the procedure. This page is the short version. |   |
| Sites that met | 29 of 40 |
| Checks to fix | 0 |
| Checks to look at | 4 |
| Each month |   |
| 1. Copy | Open last month's file and Save As with the new month in the name. |
| 2. Settings | Change Report through, Report date, Last month with a p95 reading. New quarter: change Quarter starts and the label too. |
| 3. Paste | In\_Events, In\_Tickets, In\_Changes, In\_Incidents: quarter to date, replacing what was there. In\_P95: add 62 rows at the bottom. |
| 4. Inventory | Ask Amber what changed. Update Inv\_Circuits and Inv\_BW\_Changes. |
| 5. Checks | Clear every Fix. Read every Look. |
| 6. Read | Site\_Outages, line by line. Type the one-line reason in Site\_Results column T for each missed site. |
| 7. Report | Retype the text on the Report tab (the numbers fill themselves). Print that tab to PDF. |
| Colors |   |
| Yellow | You type or paste here. |
| White | Formula. Leave it alone. |
| Tabs |   |
| Report | The one page that goes out. |
| Settings | Dates, targets, check interval, times the monitor was blind. |
| Site\_Results | 40 sites against NSC-07. |
| Site\_Outages | Every outage that counted, in time order. |
| Circuit\_Results | 62 circuits: faults, repair times, use. |
| Reliability | How often, how long, which carrier. |
| Capacity | 62 circuits: use and 12-month projection. |
| Two\_Path | Can one path carry the site? Can the standby? |
| Orders | Circuit, date, reason, for Finance. |
| Old\_vs\_New | Why the Q1 numbers changed. Record only. |
| Checks | Must be clear before you publish. |
| Actions | Who owes what. |
| In\_ and Inv\_ tabs | Exports and inventory, pasted as they come. |
| Overrides | Corrections you can prove. |
| Calendar, Circuit\_Log, Calc\_ tabs | Working. Nothing to type, except on Calc\_Orders: column J to overrule a need-by date, column S when an order is signed. |

**Sheet: Report**

| Delta Division WAN report: FY26 Q1 (November 2025 to January 2026) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 5 February 2026   \|   To: Abebe West, Judy Bradley, Samuel Rodriguez   \|   Copy: Beverly Brooks   \|   From: Network Engineering |   |   |   |   |   |   |   |   |   |
| This replaces the scorecard sent on 2 February. Please discard that one. Its numbers were wrong. |   |   |   |   |   |   |   |   |   |
| 29 of 40 |   |   |   | Data centers 1 of 2.  River terminals 3 of 6.  Mills 3 of 4.  Elevators 10 of 14.  Farm stores 12 of 14. |   |   |   |   |   |
|   |   |   |   | Abebe: this is your one number for the March board. It counts each site in the hours we promised it, and only when no path worked. |   |   |   |   |   |
|   |   |   |   | Was there a capacity problem? Yes. Judy is right. Drew and Blytheville ran full last September and October and dropped 7 to 10% of their traffic. |   |   |   |   |   |
| sites met their commitment |   |   |   | Will the sites be able to work this harvest? Yes for bandwidth, if the orders below are signed on time. Portageville will be three weeks late whatever we do. |   |   |   |   |   |
| Sites that missed: 11 (minutes down in agreed hours) |   |   |   |   |   |   |   |   |   |
| Site |   |   | Allowed |   | Down | What happened |   |   |   |
| Hollandale HQ / Data Center 1 |   |   | 13.254 |   | 54 | 19 Nov: both edge routers reloaded on one software fault. Sites ran from Memphis. |   |   |   |
| Rosedale river terminal |   |   | 13.254 |   | 72 | 11 Jan: router swap ran to 05:12. We had announced 04:00. |   |   |   |
| Helena river terminal |   |   | 13.254 |   | 19 | 30 Dec: one carrier shelf dropped both circuits. |   |   |   |
| Osceola river terminal |   |   | 13.254 |   | 17 | 20 Nov and 6 Jan: carrier ring faults, 8 and 9 min. Our monitor missed both. |   |   |   |
| Greenwood cottonseed oil mill |   |   | 132.54 |   | 195 | 24 Nov: plant breaker tripped and the network room lost power. |   |   |   |
| Marks elevator |   |   | 52.86 |   | 266 | 17 Dec: one pole line carried both circuits. |   |   |   |
| Anguilla elevator |   |   | 52.86 |   | 160 | 10 Nov: carrier cabinet lost power. |   |   |   |
| Tallulah elevator |   |   | 52.86 |   | 490 | 21 Jan: fiber cut by a ditch crew. |   |   |   |
| Dumas elevator |   |   | 52.86 |   | 64 | 14 Jan: emergency router power supply swap in working hours. |   |   |   |
| Clarksdale farm store |   |   | 250.8 |   | 290 | 9 Dec: carrier power supply (our monitor was down). 7 Jan: line cut. |   |   |   |
| Batesville farm store |   |   | 250.8 |   | 380 | 26-28 Nov: cable cut. Store shut until 11:30 the day after Thanksgiving. |   |   |   |
| Four-nines sites, minutes used of 13:  Hollandale 54,  Memphis 0,  Greenville 0,  Rosedale 72,  Helena 19,  Lake Providence 0,  Osceola 17,  Vicksburg 0 |   |   |   |   |   |   |   |   |   |
| Two cautions. Shaw was in and out on 20 January. We counted the 155 minutes it was down. Count the whole spell and it misses too, which makes 28 of 40. And we found no outage at Memphis, Greenville, Lake Providence or Vicksburg, but our checks are too slow to prove 99.99%. |   |   |   |   |   |   |   |   |   |
| Why the numbers moved |   |   |   |   |   |   |   |   |   |
| •  The old 99.69% averaged 62 circuits around the clock. One bad site disappeared in the average. |   |   |   |   |   |   |   |   |   |
| •  The monitor sits in the Hollandale data center. When that dropped off on 19 November, it marked every site down. On 9 December it stopped for five hours and missed Clarksdale with its registers down. We corrected both from carrier tickets. |   |   |   |   |   |   |   |   |   |
| •  Use was measured against the port, not the bandwidth we buy. Drew buys 20 Mbps on a 100 Mbps port. The scorecard would have shown 17% in September. The circuit was full. |   |   |   |   |   |   |   |   |   |
| Circuits to order: 15 August harvest, and spring at the stores |   |   |   |   |   |   |   |   |   |
| Site |   | Path |   |   | Mbps, now to new |   | Sign by | Last one arrives | Busiest month if we do nothing |
| Greenwood cottonseed oil mill |   | A, then B |   |   | 50 to 100 each |   | Now (late) | 9 Jul | 104% of one path in Oct |
| Lexington farm store |   | A |   |   | 10 to 25 |   | Now (late) | 9 Jun | 151% of the circuit in Apr |
| Wynne farm store |   | A |   |   | 20 to 50 |   | Now (late) | 10 May | 97% of the circuit in Apr |
| Portageville elevator |   | A |   |   | 20 to 30 |   | Now (late) | 7 Sep | 90% of the circuit in Sep |
| Charleston farm store |   | A |   |   | 15 to 25 |   | Now (late) | 10 Apr | 97% of the circuit in Apr |
| Forrest City farm store |   | A |   |   | 20 to 50 |   | 15 Feb | 1 Apr | 98% of the circuit in Apr |
| Rosedale river terminal |   | B, then A |   |   | 50 to 100 each |   | 16 Feb / 18 Mar | 15 Aug | 111% of one path in Oct |
| Ruleville elevator |   | A |   |   | 30 to 50 |   | 16 Feb | 15 Aug | 85% of the circuit in Sep |
| Osceola river terminal |   | B, then A |   |   | 100 to 200 each |   | 18 Mar / 17 Apr | 15 Aug | 98% of one path in Oct |
| Drew elevator |   | A |   |   | 20 to 50 |   | 18 Mar | 15 Aug | 142% of the circuit in Sep |
| Greenville river terminal |   | B, then A |   |   | 200 to 500 each |   | 17 Apr / 17 May | 15 Aug | 150% of one path in Oct |
| McGehee elevator |   | A |   |   | 50 to 100 |   | 17 Apr | 15 Aug | 90% of the circuit in Sep |
| Blytheville elevator |   | A |   |   | 30 to 100 |   | 17 May | 15 Aug | 138% of the circuit in Sep |
| Hollandale HQ / Data Center 1 |   | B |   |   | 500 to 1000 |   | 16 Jun | 15 Aug | 108% of one path in Oct |
| Greenwood is over the limit already. "Of one path" means the other path has failed and this one carries the site. Late rows assume we sign on 9 February. Hollandale and Greenville are estimates until their counters are fixed. Bandwidth does not stop cable cuts: eight elevators have only one path. |   |   |   |   |   |   |   |   |   |
| What we need from you |   |   |   |   |   |   |   |   |   |
| Abebe | Take the site count to the board, not a percentage. Back the order list. |   |   |   |   |   |   |   |   |
| Judy | Confirm 15 August, and your nine sites on the list, by 13 February. Portageville cannot arrive before 7 September. Until then it will run near its limit, and we will put scale tickets first. |   |   |   |   |   |   |   |   |
| Samuel | Approve the four store orders by 13 February. Only Forrest City can land by 1 April. At the other three we will put card payments ahead of everything else until then. Tell us your busiest weeks. |   |   |   |   |   |   |   |   |
| Beverly | Operations money for this list, in date order. We have no prices yet. We are asking Amber Perry for quotes. Also: the monitoring license ends 31 October, the day before your new money. |   |   |   |   |   |   |   |   |
| What you asked for and will not get |   |   |   |   |   |   |   |   |   |
| Abebe | Everything checked once a minute. That is 57,000 readings per five minutes on a system that silently drops them past 12,000. We will check all 62 WAN circuits once a minute instead, at no cost. |   |   |   |   |   |   |   |   |
| Abebe | Pass or fail on four nines every month. The promise is 13 minutes a quarter. Each month you will see minutes used. A miss is reported in the month it happens, a pass only at quarter close. |   |   |   |   |   |   |   |   |
| Judy | A report with no circuits in it. Your results are by site. Beverly can only buy circuits, so the order list stays. |   |   |   |   |   |   |   |   |
| Samuel | Lexington fixed for spring. The carrier needs 120 days. (A store down at 2 a.m. no longer counts. You do get that one.) |   |   |   |   |   |   |   |   |
| Not printed. Text on this page is typed. Numbers, the missed-site table and the order table fill themselves. Widen a row if your text runs over. |   |   |   |   |   |   |   |   |   |

**Sheet: Settings**

| Settings |   |   |   |
|---|---|---|---|
| Yellow cells are the only ones you type in. Change these first every month. |   |   |   |
| Period |   |   |   |
| Quarter starts | 2025-11-01 | First day of the fiscal quarter: 1 Nov, 1 Feb, 1 May or 1 Aug. |   |
| Report through (first day NOT included) | 2026-02-01 | Monthly run: first day of the next month. At quarter close it equals the next quarter start. |   |
| Quarter ends (first day not included) | 2026-02-01 | Formula. |   |
| Second month starts | 2025-12-01 | Formula. |   |
| Third month starts | 2026-01-01 | Formula. |   |
| Is this a quarter close? | Yes | Formula. "Met" is only declared at close. "Missed" is declared as soon as the allowance is gone. |   |
| Report date | 2026-02-05 | Printed on the report. |   |
| Fiscal quarter label | FY26 Q1 | Printed on the report. |   |
| Capacity |   |   |   |
| Last month with a p95 reading | 202601 | Year and month as a number, for example 202602. |   |
| First month measured from 5-minute samples | 202511 | Do not change. Older months came from hourly averages and are converted (tab Calc\_RF). |   |
| Low-season reference starts (Dec to Feb) | 202412 | Move forward one year each March, once the new February is in. |   |
| First month with corrected DC1/Greenville counters | 209901 | Type the first FULL month after Wei changes the WAN-EDGE-A template. Until then the four circuits are estimated. |   |
| Most we plan to use of purchased bandwidth | 0.8 | NSC-07 section 5. |   |
| Shaper drop that marks a full circuit (%) | 1 | Assumption. At 1% or more the reading is treated as held down by the circuit. |   |
| Sizing margin on new orders | 0.1 | Assumption. Covers projection error and the busier open hours at stores. |   |
| Harvest bandwidth needed by | 2026-08-15 | First corn in mid August (J. Bradley, 2 Feb). Applies to data centers, terminals and elevators. Move forward each year. |   |
| Earliest realistic signature | 2026-02-09 | Assumption. Used to work out when a late order would arrive. Keep it current. |   |
| DC1 path A load, times both DC2 paths | 1.5 | From overnight and inbound readings, when the counter does not wrap (Calc\_RF, right-hand table). |   |
| DC1 path B load, times both DC2 paths | 1 | Same source. |   |
| Highest rate a 32-bit counter can show at 5 minutes (Mbps) | 114.532 | Formula. Above this the WAN-EDGE-A readings are wrong. |   |
| Targets (NSC-07 section 2) |   |   |   |
| Tier | Target | Sites |   |
| 1 | 0.9999 | Data centers, river terminals |   |
| 2 | 0.999 | Mills, country elevators |   |
| 3 | 0.995 | Farm stores |   |
| Path check in force |   |   |   |
| From (Central) | Minutes between checks | Failed checks before DOWN |   |
| 2020-01-01 | 5 | 3 |   |
| 2099-01-01 | 1 | 3 | Replace 2099 with the date and time Wei makes the one-minute change. |
| Times the monitor could not see (type these in from In\_Events and In\_Incidents) |   |   |   |
| Start (Central) | End (Central) | Type | Evidence |
| 2025-11-19 13:37 | 2025-11-19 14:31 | DC1 isolated | INC0318344. Both DC1 edge routers reloaded. The monitor sits in DC1, so it marked every site down. |
| 2025-12-09 09:20 | 2025-12-09 14:05 | Collector stopped | INC0319655 and event 8816363. Nothing was recorded. |
| Company holidays (NSC-07 section 3) |   |   |   |
| 2025-11-27 | Add the FY27 holidays when NSC-07 is updated. |   |   |
| 2025-12-25 |   |   |   |
| 2026-01-01 |   |   |   |
| 2026-05-25 |   |   |   |
| 2026-07-03 |   |   |   |
| 2026-09-07 |   |   |   |
| Clock changes (UTC) |   |   |   |
| From (UTC) | Hours to add to UTC |   |   |
| 2025-03-09 08:00 | -5 |   |   |
| 2025-11-02 07:00 | -6 |   |   |
| 2026-03-08 08:00 | -5 |   |   |
| 2026-11-01 07:00 | -6 |   |   |
| 2027-03-14 08:00 | -5 |   |   |
| 2027-11-07 07:00 | -6 |   |   |
| Circuit sizes we already buy (Mbps) |   |   |   |
| 5 |   |   |   |
| 10 |   |   |   |
| 15 |   |   |   |
| 20 |   |   |   |
| 25 |   |   |   |
| 30 |   |   |   |
| 50 |   |   |   |

… (4 more rows in the original file)

**Sheet: Site\_Results**

| Site results against NSC-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per site. Down minutes count only inside the site's agreed hours, only when no path was up, and leave out announced windows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites that met: |   | 29 | of 40 | Missed: | 11 |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Type | Tier | Target | Open minutes to date | Allowed down, full quarter (min) | Nov down (min) | Dec down (min) | Jan down (min) | Down, total (min) | Available | Minutes left | Status | Outages | Longest (min) |
| HLD1 | Hollandale HQ / Data Center 1 | Data center | 1 | 0.9999 | 132540 | 13.254 | 54 | 0 | 0 | 54 | 0.9996 | -40.746 | Missed | 1 | 54 |
| MEM2 | Memphis colocation / Data Center 2 | Data center | 1 | 0.9999 | 132540 | 13.254 | 0 | 0 | 0 | 0 | 1 | 13.254 | Met | 0 | 0 |
| GVL | Greenville river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 0 | 0 | 0 | 0 | 1 | 13.254 | Met | 0 | 0 |
| ROS | Rosedale river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 0 | 0 | 72 | 72 | 0.9995 | -58.746 | Missed | 1 | 72 |
| HEL | Helena river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 0 | 19 | 0 | 19 | 0.9999 | -5.746 | Missed | 1 | 19 |
| LKP | Lake Providence river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 0 | 0 | 0 | 0 | 1 | 13.254 | Met | 0 | 0 |
| OSC | Osceola river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 8 | 0 | 9 | 17 | 0.9999 | -3.746 | Missed | 2 | 9 |
| VKS | Vicksburg river terminal | River terminal | 1 | 0.9999 | 132540 | 13.254 | 0 | 0 | 0 | 0 | 1 | 13.254 | Met | 0 | 0 |
| STG | Stuttgart rice mill | Mill | 2 | 0.999 | 132540 | 132.54 | 0 | 0 | 0 | 0 | 1 | 132.54 | Met | 0 | 0 |
| GWD | Greenwood cottonseed oil mill | Mill | 2 | 0.999 | 132540 | 132.54 | 195 | 0 | 0 | 195 | 0.9985 | -62.46 | Missed | 1 | 195 |
| BLZ | Belzoni feed mill | Mill | 2 | 0.999 | 132540 | 132.54 | 0 | 61 | 0 | 61 | 0.9995 | 71.54 | Met | 1 | 61 |
| CLV | Cleveland rice mill | Mill | 2 | 0.999 | 132540 | 132.54 | 0 | 0 | 0 | 0 | 1 | 132.54 | Met | 0 | 0 |
| IND | Indianola elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| DRW | Drew elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| RUL | Ruleville elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 25 | 25 | 0.9995 | 27.86 | Met | 1 | 25.0167 |
| TUN | Tunica elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 42 | 0 | 0 | 42 | 0.9992 | 10.86 | Met | 1 | 42 |
| MRK | Marks elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 266 | 0 | 266 | 0.995 | -213.14 | Missed | 1 | 266 |
| LOU | Louise elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 20 | 0 | 20 | 0.9996 | 32.86 | Met | 1 | 20 |
| ANG | Anguilla elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 160 | 0 | 0 | 160 | 0.997 | -107.14 | Missed | 1 | 160 |
| TAL | Tallulah elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 490 | 490 | 0.9907 | -437.14 | Missed | 1 | 490 |
| EUD | Eudora elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 46 | 0 | 46 | 0.9991 | 6.86 | Met | 1 | 46 |
| DUM | Dumas elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 64 | 64 | 0.9988 | -11.14 | Missed | 1 | 64 |
| MCG | McGehee elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| BTV | Blytheville elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| HYT | Hayti elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| PRT | Portageville elevator | Elevator | 2 | 0.999 | 52860 | 52.86 | 0 | 0 | 0 | 0 | 1 | 52.86 | Met | 0 | 0 |
| CLK | Clarksdale farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 165 | 125 | 290 | 0.9942 | -39.2 | Missed | 2 | 165 |
| BAT | Batesville farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 380 | 0 | 0 | 380 | 0.9924 | -129.2 | Missed | 1 | 380 |
| YAZ | Yazoo City farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 135 | 135 | 0.9973 | 115.8 | Met | 1 | 135 |
| RFK | Rolling Fork farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 0 | 0 | 1 | 250.8 | Met | 0 | 0 |
| LEL | Leland farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 29 | 0 | 65 | 94 | 0.9981 | 156.8 | Met | 2 | 65 |
| SHA | Shaw farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 154.9 | 154.9 | 0.9969 | 95.9 | Met | 7 | 25 |
| CHA | Charleston farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 50 | 16 | 0 | 66 | 0.9987 | 184.8 | Met | 3 | 50 |
| LEX | Lexington farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 150 | 150 | 0.997 | 100.8 | Met | 1 | 150 |
| FOR | Forrest City farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 0 | 0 | 1 | 250.8 | Met | 0 | 0 |
| WYN | Wynne farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 55 | 0 | 55 | 0.9989 | 195.8 | Met | 1 | 55 |
| BRK | Brinkley farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 0 | 0 | 1 | 250.8 | Met | 0 | 0 |
| MON | Monticello farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 0 | 0 | 1 | 250.8 | Met | 0 | 0 |
| RAY | Rayville farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 110 | 20 | 0 | 130 | 0.9974 | 120.8 | Met | 2 | 110 |
| DYE | Dyersburg farm store | Farm store | 3 | 0.995 | 50160 | 250.8 | 0 | 0 | 0 | 0 | 1 | 250.8 | Met | 0 | 0 |
| By type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Type | Sites | Met |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Data center | 2 | 1 |   |   |   |   |   |   |   |   |   |   |   |
|   |   | River terminal | 6 | 3 |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Mill | 4 | 3 |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Elevator | 14 | 10 |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Farm store | 14 | 12 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Site\_Outages**

| Site outages in agreed hours, in time order |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas. Every outage that cost a site open-hours minutes, and planned work that was left out. Read this list line by line before you publish. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Site | Name | Out from (Central) | Back (Central) | Counted, min | Planned, not counted, min | Cause | Time taken from | Circuit | Carrier ticket | Change | Check this? |
| 1 | RAY | Rayville farm store | 2025-10-31 20:40 | 2025-11-01 08:50 | 110 | 0 | Carrier | Carrier ticket | RAY-A | MSF880186 |   |   |
| 2 | LEL | Leland farm store | 2025-11-07 16:18 | 2025-11-07 16:47 | 29 | 0 | Carrier | Carrier ticket | LEL-A | CSB559337 |   |   |
| 3 | ANG | Anguilla elevator | 2025-11-10 19:30 | 2025-11-10 22:10 | 160 | 0 | Carrier | Carrier ticket | ANG-A | TRTC40243 |   |   |
| 4 | HLD1 | Hollandale HQ / Data Center 1 | 2025-11-19 13:37 | 2025-11-19 14:31 | 54 | 0 | Network Engineering | Incident (Settings) | HLD1-A |   |   |   |
| 5 | TUN | Tunica elevator | 2025-11-19 14:02 | 2025-11-19 14:44 | 42 | 0 | Carrier | Carrier ticket | TUN-A | LUM7314768 |   |   |
| 6 | OSC | Osceola river terminal | 2025-11-20 03:14 | 2025-11-20 03:22 | 8 | 0 | Carrier | Carrier ticket | OSC-A | LUM7314849 |   |   |
| 7 | CHA | Charleston farm store | 2025-11-20 10:45 | 2025-11-20 11:35 | 50 | 0 | Carrier | Carrier ticket | CHA-A | CSB559563 |   |   |
| 8 | GWD | Greenwood cottonseed oil mill | 2025-11-24 13:05 | 2025-11-24 16:20 | 195 | 0 | Site power | Carrier ticket | GWD-A | LUM7314942 |   |   |
| 9 | BAT | Batesville farm store | 2025-11-26 16:10 | 2025-11-28 11:30 | 380 | 0 | Carrier | Carrier ticket | BAT-A | CSB559670 |   |   |
| 10 | CHA | Charleston farm store | 2025-12-04 17:59 | 2025-12-04 19:45 | 1 | 0 | Carrier | Carrier ticket | CHA-A | CSB559844 |   |   |
| 11 | EUD | Eudora elevator | 2025-12-09 08:41 | 2025-12-09 09:27 | 46 | 0 | Carrier | Carrier ticket | EUD-A | TRTC40884 |   |   |
| 12 | CLK | Clarksdale farm store | 2025-12-09 10:02 | 2025-12-09 12:47 | 165 | 0 | Carrier | Carrier ticket | CLK-A | CSB559924 |   |   |
| 13 | RAY | Rayville farm store | 2025-12-11 16:16 | 2025-12-11 16:36 | 20.0167 | 0 | No ticket | NMS, from first failed check | RAY-A |   |   | Ask Amber: no ticket |
| 14 | VKS | Vicksburg river terminal | 2025-12-14 01:12 | 2025-12-14 02:34 | 0 | 82 | Network Engineering | Change record | VKS-A |   | CHG0049018 |   |
| 15 | MRK | Marks elevator | 2025-12-17 09:14 | 2025-12-17 13:40 | 266 | 0 | Carrier | Carrier ticket | MRK-A | TRTC40991 |   |   |
| 16 | LOU | Louise elevator | 2025-12-18 07:59 | 2025-12-18 08:19 | 20 | 0 | No ticket | NMS, from first failed check | LOU-A |   |   | Ask Amber: no ticket |
| 17 | CHA | Charleston farm store | 2025-12-19 11:26 | 2025-12-19 11:41 | 14.9667 | 0 | No ticket | NMS, from first failed check | CHA-A |   |   | Ask Amber: no ticket |
| 18 | WYN | Wynne farm store | 2025-12-19 14:22 | 2025-12-19 15:17 | 55 | 0 | No ticket | NMS, from first failed check | WYN-A |   |   | Ask Amber: no ticket |
| 19 | BLZ | Belzoni feed mill | 2025-12-22 08:06 | 2025-12-22 09:07 | 61 | 0 | Carrier | Carrier ticket | BLZ-A | CSB560241 |   |   |
| 20 | HEL | Helena river terminal | 2025-12-30 10:42 | 2025-12-30 11:01 | 19 | 0 | Carrier | Carrier ticket | HEL-A | LUM7315351 |   |   |
| 21 | OSC | Osceola river terminal | 2026-01-06 16:41 | 2026-01-06 16:50 | 9 | 0 | Carrier | Carrier ticket | OSC-A | LUM7315473 |   |   |
| 22 | CLK | Clarksdale farm store | 2026-01-07 13:05 | 2026-01-07 15:10 | 125 | 0 | Carrier | Carrier ticket | CLK-A | CSB560409 |   |   |
| 23 | ROS | Rosedale river terminal | 2026-01-11 00:14 | 2026-01-11 05:12 | 72 | 226 | Network Engineering | Change record | ROS-A |   | CHG0049177 |   |
| 24 | DUM | Dumas elevator | 2026-01-14 10:05 | 2026-01-14 11:09 | 64 | 0 | Network Engineering | Change record | DUM-A |   | CHG0049233 |   |
| 25 | STG | Stuttgart rice mill | 2026-01-18 02:08 | 2026-01-18 04:41 | 0 | 153 | Network Engineering | Change record | STG-A |   | CHG0049240 |   |
| 26 | SHA | Shaw farm store | 2026-01-20 08:41 | 2026-01-20 09:01 | 19.9667 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 27 | SHA | Shaw farm store | 2026-01-20 09:26 | 2026-01-20 09:51 | 24.9667 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 28 | SHA | Shaw farm store | 2026-01-20 10:06 | 2026-01-20 10:26 | 19.9833 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 29 | SHA | Shaw farm store | 2026-01-20 10:46 | 2026-01-20 11:11 | 25 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 30 | SHA | Shaw farm store | 2026-01-20 11:31 | 2026-01-20 11:51 | 19.9833 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 31 | SHA | Shaw farm store | 2026-01-20 12:16 | 2026-01-20 12:36 | 19.9667 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 32 | SHA | Shaw farm store | 2026-01-20 13:01 | 2026-01-20 13:26 | 25 | 0 | Carrier | NMS, from first failed check | SHA-A | TRTC41550 |   | Read the ticket: on and off |
| 33 | TAL | Tallulah elevator | 2026-01-21 06:20 | 2026-01-21 15:10 | 490 | 0 | Carrier | Carrier ticket | TAL-A | MSF881392 |   |   |
| 34 | RUL | Ruleville elevator | 2026-01-21 12:03 | 2026-01-21 12:28 | 25.0167 | 0 | No ticket | NMS, from first failed check | RUL-A |   |   | Ask Amber: no ticket |
| 35 | YAZ | Yazoo City farm store | 2026-01-24 17:00 | 2026-01-26 08:15 | 135 | 0 | Carrier | Carrier ticket | YAZ-A | CSB560511 |   |   |
| 36 | LEL | Leland farm store | 2026-01-30 09:47 | 2026-01-30 10:52 | 65 | 0 | Carrier | Carrier ticket | LEL-A | CSB560545 |   |   |
| 37 | LEX | Lexington farm store | 2026-01-31 15:30 | 2026-02-02 07:25 | 150 | 0 | Carrier | Carrier ticket | LEX-A | TRTC41713 |   |   |

**Sheet: Circuit\_Results**

| Circuit results, all 62 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For carriers and repairs. Clock time, all hours. These do not decide whether a site met NSC-07. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Site | Role | Carrier | Last-mile carrier | Faults | Minutes down | Up, all hours | Mean time to restore, min | Longest, min | No ticket found | Repeat fault? | NMS alone: minutes down | NMS alone: up | Last month p95, % of purchased | Peak next 12 months, % |
| HLD1-A | HLD1 | Path A | Lumenor Business | Lumenor Business | 3 | 533.983 | 0.996 | 177.994 | 439.983 | 2 |   | 504.967 | 0.9962 | 0.1712 | 0.3246 |
| HLD1-B | HLD1 | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | 6 | 306 | 0.9977 | 51 | 80 | 1 | Repeat | 249.967 | 0.9981 | 0.2282 | 0.4327 |
| MEM2-A | MEM2 | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | 4 | 179.983 | 0.9986 | 44.9958 | 97 | 1 |   | 174.95 | 0.9987 | 0.0684 | 0.1299 |
| MEM2-B | MEM2 | Path B | Lumenor Business | Lumenor Business | 2 | 152 | 0.9989 | 76 | 137 | 1 |   | 169.983 | 0.9987 | 0.0915 | 0.1729 |
| GVL-A | GVL | Path A | Lumenor Business | Lumenor Business | 2 | 189 | 0.9986 | 94.5 | 99 | 1 |   | 215 | 0.9984 | 0.4026 | 0.7775 |
| GVL-B | GVL | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | 4 | 265.983 | 0.998 | 66.4958 | 111 | 1 |   | 274.9 | 0.9979 | 0.3749 | 0.7199 |
| ROS-A | ROS | Path A | Lumenor Business | Lumenor Business | 3 | 444 | 0.9966 | 148 | 298 | 1 |   | 459.967 | 0.9965 | 0.2772 | 0.5506 |
| ROS-B | ROS | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 4 | 545.967 | 0.9959 | 136.492 | 298 | 1 |   | 549.85 | 0.9958 | 0.2886 | 0.5581 |
| HEL-A | HEL | Path A | Lumenor Business | Lumenor Business | 4 | 174.967 | 0.9987 | 43.7417 | 54.9667 | 1 |   | 184.9 | 0.9986 | 0.1679 | 0.3188 |
| HEL-B | HEL | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | 4 | 144.967 | 0.9989 | 36.2417 | 61 | 1 |   | 154.883 | 0.9988 | 0.1586 | 0.3061 |
| LKP-A | LKP | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | 2 | 200.967 | 0.9985 | 100.483 | 111 | 1 |   | 224.967 | 0.9983 | 0.153 | 0.3093 |
| LKP-B | LKP | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 3 | 138.967 | 0.999 | 46.3222 | 79 | 2 |   | 154.95 | 0.9988 | 0.1552 | 0.3087 |
| OSC-A | OSC | Path A | Lumenor Business | TriRivers Telephone Cooperative | 6 | 273.967 | 0.9979 | 45.6611 | 123 | 2 | Repeat | 259.867 | 0.998 | 0.2648 | 0.4942 |
| OSC-B | OSC | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 4 | 56.9667 | 0.9996 | 14.2417 | 24.9667 | 2 |   | 64.95 | 0.9995 | 0.2721 | 0.4886 |
| VKS-A | VKS | Path A | Lumenor Business | Lumenor Business | 3 | 214.967 | 0.9984 | 71.6556 | 99.9667 | 1 |   | 224.95 | 0.9983 | 0.1474 | 0.2937 |
| VKS-B | VKS | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | 5 | 238.933 | 0.9982 | 47.7867 | 82 | 2 |   | 239.917 | 0.9982 | 0.15 | 0.2853 |
| STG-A | STG | Path A | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 3 | 366.983 | 0.9972 | 122.328 | 159 | 1 |   | 374.95 | 0.9972 | 0.2461 | 0.2952 |
| STG-B | STG | Path B | Lumenor Business | Lumenor Business | 5 | 618 | 0.9953 | 123.6 | 249 | 1 |   | 609.933 | 0.9954 | 0.2736 | 0.3132 |
| GWD-A | GWD | Path A | Lumenor Business | Lumenor Business | 3 | 452 | 0.9966 | 150.667 | 196 | 0 |   | 469.917 | 0.9965 | 0.463 | 0.525 |
| GWD-B | GWD | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | 5 | 423.933 | 0.9968 | 84.7867 | 195 | 2 |   | 414.783 | 0.9969 | 0.462 | 0.5279 |
| BLZ-A | BLZ | Path A | Cablestream Business | Cablestream Business | 3 | 360 | 0.9973 | 120 | 245 | 0 |   | 374.967 | 0.9972 | 0.2114 | 0.2602 |
| BLZ-B | BLZ | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 6 | 445 | 0.9966 | 74.1667 | 184 | 1 | Repeat | 429.917 | 0.9968 | 0.219 | 0.2549 |
| CLV-A | CLV | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | 2 | 162.983 | 0.9988 | 81.4917 | 143 | 1 |   | 189.967 | 0.9986 | 0.2045 | 0.2361 |
| CLV-B | CLV | Path B | Lumenor Business | Lumenor Business | 4 | 193.983 | 0.9985 | 48.4958 | 88 | 1 |   | 199.95 | 0.9985 | 0.1914 | 0.2428 |
| IND-A | IND | Primary | Lumenor Business | Lumenor Business | 4 | 169.95 | 0.9987 | 42.4875 | 70 | 1 |   | 169.9 | 0.9987 | 0.1466 | 0.5266 |
| IND-B | IND | Standby | Cablestream Business | Cablestream Business | 2 | 60 | 0.9995 | 30 | 33 | 0 |   | 84.9833 | 0.9994 | 0.0165 | 0.0165 |
| DRW-A | DRW | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 3 | 204.983 | 0.9985 | 68.3278 | 80 | 1 |   | 214.9 | 0.9984 | 0.381 | 1.4199 |
| RUL-A | RUL | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 4 | 180 | 0.9986 | 45 | 85 | 4 |   | 184.967 | 0.9986 | 0.2483 | 0.8534 |
| TUN-A | TUN | Primary | Lumenor Business | Lumenor Business | 5 | 263.9 | 0.998 | 52.78 | 105 | 2 |   | 239.817 | 0.9982 | 0.144 | 0.5034 |
| MRK-A | MRK | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 5 | 982 | 0.9926 | 196.4 | 381 | 0 |   | 979.883 | 0.9926 | 0.1623 | 0.5197 |
| MRK-B | MRK | Standby | Cablestream Business | TriRivers Telephone Cooperative | 4 | 397 | 0.997 | 99.25 | 266 | 1 |   | 404.9 | 0.9969 | 0.0233 | 0.0233 |
| LOU-A | LOU | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 5 | 374.983 | 0.9972 | 74.9967 | 129.983 | 3 |   | 369.9 | 0.9972 | 0.1295 | 0.4875 |
| ANG-A | ANG | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 6 | 622.95 | 0.9953 | 103.825 | 254 | 3 | Repeat | 599.933 | 0.9955 | 0.108 | 0.4027 |
| TAL-A | TAL | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | 3 | 668 | 0.995 | 222.667 | 530 | 0 |   | 674.933 | 0.9949 | 0.1455 | 0.5203 |
| EUD-A | EUD | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 5 | 391.967 | 0.997 | 78.3933 | 131 | 2 |   | 664.95 | 0.995 | 0.133 | 0.4728 |
| DUM-A | DUM | Primary | Lumenor Business | Lumenor Business | 4 | 364.967 | 0.9972 | 91.2417 | 176 | 2 |   | 369.9 | 0.9972 | 0.1557 | 0.535 |
| DUM-B | DUM | Standby | Northgate Wireless | Northgate Wireless | 2 | 343.967 | 0.9974 | 171.983 | 279.967 | 1 |   | 369.883 | 0.9972 | 0.024 | 0.024 |
| MCG-A | MCG | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | 2 | 258 | 0.9981 | 129 | 229 | 0 |   | 284.983 | 0.9978 | 0.2584 | 0.9035 |
| MCG-B | MCG | Standby | Cablestream Business | Cablestream Business | 4 | 559.983 | 0.9958 | 139.996 | 252 | 1 |   | 569.917 | 0.9957 | 0.007 | 0.007 |
| BTV-A | BTV | Primary | Lumenor Business | Lumenor Business | 2 | 68.9833 | 0.9995 | 34.4917 | 44 | 1 |   | 89.9667 | 0.9993 | 0.3773 | 1.3752 |
| BTV-B | BTV | Standby | Northgate Wireless | Northgate Wireless | 2 | 64.9833 | 0.9995 | 32.4917 | 45 | 1 |   | 84.95 | 0.9994 | 0.018 | 0.018 |
| HYT-A | HYT | Primary | Lumenor Business | Lumenor Business | 3 | 350 | 0.9974 | 116.667 | 245 | 0 |   | 359.95 | 0.9973 | 0.1273 | 0.4446 |
| HYT-B | HYT | Standby | Cablestream Business | Cablestream Business | 5 | 515.95 | 0.9961 | 103.19 | 245 | 2 |   | 514.883 | 0.9961 | 0.012 | 0.012 |
| PRT-A | PRT | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 2 | 159 | 0.9988 | 79.5 | 102 | 0 |   | 179.933 | 0.9986 | 0.269 | 0.8975 |
| CLK-A | CLK | Primary | Cablestream Business | Cablestream Business | 4 | 447.017 | 0.9966 | 111.754 | 165 | 1 |   | 294.967 | 0.9978 | 0.2215 | 0.5724 |
| BAT-A | BAT | Primary | Cablestream Business | Cablestream Business | 6 | 2883.92 | 0.9782 | 480.653 | 2600 | 4 | Repeat | 2869.85 | 0.9783 | 0.1948 | 0.5036 |
| YAZ-A | YAZ | Primary | Cablestream Business | Cablestream Business | 5 | 2644.02 | 0.98 | 528.803 | 2355 | 1 |   | 2635 | 0.9801 | 0.2024 | 0.5362 |
| RFK-A | RFK | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 2 | 59.0167 | 0.9996 | 29.5083 | 34 | 1 |   | 85.0167 | 0.9994 | 0.1953 | 0.5116 |
| LEL-A | LEL | Primary | Cablestream Business | Cablestream Business | 4 | 198.95 | 0.9985 | 49.7375 | 89.9667 | 2 |   | 204.833 | 0.9985 | 0.19 | 0.4936 |
| SHA-A | SHA | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 12 | 554.833 | 0.9958 | 46.2361 | 160 | 3 | Repeat | 474.817 | 0.9964 | 0.219 | 0.5677 |
| CHA-A | CHA | Primary | Cablestream Business | Cablestream Business | 5 | 405.967 | 0.9969 | 81.1933 | 180 | 1 |   | 394.817 | 0.997 | 0.3607 | 0.9697 |
| LEX-A | LEX | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | 4 | 881.017 | 0.9933 | 220.254 | 510 | 2 |   | 880.533 | 0.9934 | 0.58 | 1.5087 |
| FOR-A | FOR | Primary | Cablestream Business | Cablestream Business | 2 | 70 | 0.9995 | 35 | 50 | 1 |   | 95.0167 | 0.9993 | 0.3695 | 0.9778 |
| FOR-B | FOR | Standby | Northgate Wireless | Northgate Wireless | 1 | 111 | 0.9992 | 111 | 111 | 0 |   | 144.967 | 0.9989 | 0.06 | 0.0625 |
| WYN-A | WYN | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | 4 | 201.967 | 0.9985 | 50.4917 | 112 | 3 |   | 209.933 | 0.9984 | 0.338 | 0.9683 |
| BRK-A | BRK | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | 3 | 437 | 0.9967 | 145.667 | 220 | 1 |   | 455 | 0.9966 | 0.179 | 0.435 |
| BRK-B | BRK | Standby | Northgate Wireless | Northgate Wireless | 1 | 85.0167 | 0.9994 | 85.0167 | 85.0167 | 1 |   | 120.017 | 0.9991 | 0.044 | 0.044 |

… (5 more rows in the original file)

**Sheet: Reliability**

| Reliability: how often, how long, whose fault |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| NSC-07 sets no reliability target. These are the measures this procedure adds. Site figures count agreed hours. Carrier figures count all hours. |   |   |   |   |   |   |
| A. Sites |   |   |   |   |   |   |
| Type | Sites | Outages | Open-hours minutes lost | Mean time to restore, min | Open hours between outages, per site | Sites with 2 or more |
| Data center | 2 | 1 | 54 | 54 | 4417.1 | 0 |
| River terminal | 6 | 4 | 108 | 27 | 3313.05 | 1 |
| Mill | 4 | 2 | 256 | 128 | 4415.87 | 0 |
| Elevator | 14 | 8 | 1113 | 139.125 | 1539.43 | 0 |
| Farm store | 14 | 20 | 1454.9 | 72.745 | 583.988 | 5 |
| Shaw's seven drops on 20 January count as seven outages here. |   |   |   |   |   |   |
| B. Cause of lost site minutes |   |   |   |   |   |   |
| Cause | Outages | Open-hours minutes lost | Share |   |   |   |
| Carrier | 26 | 2465.87 | 0.8258 |   |   |   |
| Network Engineering | 3 | 190 | 0.0636 |   |   |   |
| Site power | 1 | 195 | 0.0653 |   |   |   |
| No ticket | 5 | 135 | 0.0452 |   |   |   |
| C. Carriers (by carrier of record) |   |   |   |   |   |   |
| Carrier of record | Circuits | Faults | Hours down | Mean hours to restore | Faults per circuit | Faults with no ticket |
| Lumenor Business | 15 | 53 | 74.4111 | 1.404 | 3.5333 | 17 |
| MidSouth Fiber Partners | 13 | 49 | 68.9119 | 1.4064 | 3.7692 | 17 |
| TriRivers Telephone Cooperative | 15 | 68 | 99.4106 | 1.4619 | 4.5333 | 26 |
| Cablestream Business | 13 | 53 | 149.495 | 2.8207 | 4.0769 | 18 |
| Northgate Wireless | 6 | 9 | 18.1494 | 2.0166 | 1.5 | 3 |
| D. Carriers (by who owns the last mile) |   |   |   |   |   |   |
| Last-mile carrier | Circuits | Faults | Hours down | Mean hours to restore | Faults per circuit | Faults with no ticket |
| Lumenor Business | 14 | 47 | 69.845 | 1.4861 | 3.3571 | 15 |
| MidSouth Fiber Partners | 13 | 49 | 68.9119 | 1.4064 | 3.7692 | 17 |
| TriRivers Telephone Cooperative | 17 | 78 | 110.593 | 1.4179 | 4.5882 | 29 |
| Cablestream Business | 12 | 49 | 142.879 | 2.9159 | 4.0833 | 17 |
| Northgate Wireless | 6 | 9 | 18.1494 | 2.0166 | 1.5 | 3 |
| Fault counts in C and D include outages caused by site power and our own work (see Circuit\_Log, column S). |   |   |   |   |   |   |
| E. Two circuits, one road. These sites pay for two paths that can fail together |   |   |   |   |   |   |
| Site |   | What we know |   |   |   |   |
| Osceola |   | Both last miles are TriRivers, on one ring. Down together twice in Q1. |   |   |   |   |
| Marks |   | Both last miles are TriRivers, on one pole line. Down together 17 December. |   |   |   |   |
| Helena |   | Lumenor and MidSouth share a shelf at the Helena POP. Down together 30 December. |   |   |   |   |

**Sheet: Capacity**

| Capacity and 12-month projection, all 62 circuits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Busy-period use (95th percentile) as a share of the bandwidth we BUY. Projection starts the month after the last reading. Orange = over 80%. Red = over 100%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Projections use demand. Where a circuit was full, demand is estimated from similar sites, so it can pass 100%. Backtest on Aug-Oct 2025: average miss 3%, nine in ten within 6% (39 circuits with clean readings). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Site | Role | Purchased Mbps | Port Mbps | Last month p95, Mbps | Last month, % of purchased | NMS report said (% of port) | Highest in last 12 months, % of purchased | In month | Growth a year | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 |
| HLD1-A | Hollandale HQ / Data Center 1 | Path A | 1000 | 1000 | 171.18 | 0.1712 | 0.108 | 0.2992 | 2025-10-01 | 0.0846 | 0.178 | 0.1979 | 0.2133 | 0.2096 | 0.1981 |
| HLD1-B | Hollandale HQ / Data Center 1 | Path B | 500 | 1000 | 114.12 | 0.2282 | 0.108 | 0.399 | 2025-10-01 | 0.0846 | 0.2374 | 0.2639 | 0.2844 | 0.2795 | 0.2641 |
| MEM2-A | Memphis colocation / Data Center 2 | Path A | 1000 | 1000 | 68.36 | 0.0684 | 0.068 | 0.1198 | 2025-10-01 | 0.0844 | 0.0713 | 0.0793 | 0.0853 | 0.0839 | 0.0794 |
| MEM2-B | Memphis colocation / Data Center 2 | Path B | 500 | 1000 | 45.76 | 0.0915 | 0.046 | 0.1594 | 2025-10-01 | 0.0848 | 0.0948 | 0.1052 | 0.1139 | 0.1118 | 0.1053 |
| GVL-A | Greenville river terminal | Path A | 200 | 1000 | 80.51 | 0.4026 | 0.081 | 0.7207 | 2025-10-01 | 0.0787 | 0.4215 | 0.4512 | 0.4639 | 0.4551 | 0.4496 |
| GVL-B | Greenville river terminal | Path B | 200 | 1000 | 74.97 | 0.3749 | 0.075 | 0.6743 | 2025-10-01 | 0.0677 | 0.3841 | 0.4181 | 0.4235 | 0.4196 | 0.4226 |
| ROS-A | Rosedale river terminal | Path A | 50 | 1000 | 13.86 | 0.2772 | 0.014 | 0.4947 | 2025-10-01 | 0.113 | 0.2894 | 0.3159 | 0.3209 | 0.3091 | 0.31 |
| ROS-B | Rosedale river terminal | Path B | 50 | 1000 | 14.43 | 0.2886 | 0.014 | 0.5122 | 2025-10-01 | 0.0895 | 0.2732 | 0.3088 | 0.3188 | 0.3121 | 0.3074 |
| HEL-A | Helena river terminal | Path A | 100 | 1000 | 16.79 | 0.1679 | 0.017 | 0.2917 | 2025-10-01 | 0.0928 | 0.1724 | 0.1871 | 0.1891 | 0.1819 | 0.1851 |
| HEL-B | Helena river terminal | Path B | 100 | 1000 | 15.86 | 0.1586 | 0.016 | 0.2868 | 2025-10-01 | 0.0671 | 0.1548 | 0.1716 | 0.1804 | 0.1781 | 0.1718 |
| LKP-A | Lake Providence river terminal | Path A | 50 | 1000 | 7.65 | 0.153 | 0.008 | 0.2836 | 2025-10-01 | 0.0909 | 0.162 | 0.1824 | 0.1766 | 0.1766 | 0.1761 |
| LKP-B | Lake Providence river terminal | Path B | 50 | 1000 | 7.76 | 0.1552 | 0.008 | 0.2869 | 2025-10-01 | 0.0758 | 0.1587 | 0.1644 | 0.1749 | 0.166 | 0.1752 |
| OSC-A | Osceola river terminal | Path A | 100 | 1000 | 26.48 | 0.2648 | 0.026 | 0.4511 | 2025-09-01 | 0.0957 | 0.2583 | 0.2829 | 0.2924 | 0.2835 | 0.2971 |
| OSC-B | Osceola river terminal | Path B | 100 | 1000 | 27.21 | 0.2721 | 0.027 | 0.4515 | 2025-10-01 | 0.0823 | 0.2587 | 0.2861 | 0.2948 | 0.291 | 0.2805 |
| VKS-A | Vicksburg river terminal | Path A | 200 | 1000 | 29.47 | 0.1474 | 0.029 | 0.2747 | 2025-10-01 | 0.0693 | 0.1577 | 0.1741 | 0.1739 | 0.1759 | 0.1698 |
| VKS-B | Vicksburg river terminal | Path B | 200 | 1000 | 30.01 | 0.15 | 0.03 | 0.27 | 2025-09-01 | 0.0568 | 0.1531 | 0.1708 | 0.166 | 0.1717 | 0.1687 |
| STG-A | Stuttgart rice mill | Path A | 100 | 1000 | 24.61 | 0.2461 | 0.025 | 0.2843 | 2025-10-01 | 0.0381 | 0.242 | 0.2409 | 0.235 | 0.2272 | 0.234 |
| STG-B | Stuttgart rice mill | Path B | 100 | 1000 | 27.36 | 0.2736 | 0.027 | 0.2943 | 2025-11-01 | 0.0643 | 0.2624 | 0.2741 | 0.2579 | 0.2643 | 0.2636 |
| GWD-A | Greenwood cottonseed oil mill | Path A | 50 | 1000 | 23.15 | 0.463 | 0.023 | 0.4904 | 2025-11-01 | 0.0705 | 0.4188 | 0.4165 | 0.4509 | 0.4124 | 0.4305 |
| GWD-B | Greenwood cottonseed oil mill | Path B | 50 | 1000 | 23.1 | 0.462 | 0.023 | 0.4829 | 2025-10-01 | 0.0931 | 0.4186 | 0.4429 | 0.4196 | 0.4235 | 0.4398 |
| BLZ-A | Belzoni feed mill | Path A | 50 | 1000 | 10.57 | 0.2114 | 0.011 | 0.2502 | 2025-10-01 | 0.0398 | 0.1994 | 0.2149 | 0.2002 | 0.2022 | 0.2038 |
| BLZ-B | Belzoni feed mill | Path B | 50 | 1000 | 10.95 | 0.219 | 0.011 | 0.2396 | 2025-10-01 | 0.0636 | 0.2228 | 0.2223 | 0.2124 | 0.2158 | 0.2031 |
| CLV-A | Cleveland rice mill | Path A | 100 | 1000 | 20.45 | 0.2045 | 0.02 | 0.2158 | 2025-11-01 | 0.0941 | 0.1935 | 0.2048 | 0.1915 | 0.1942 | 0.1988 |
| CLV-B | Cleveland rice mill | Path B | 100 | 1000 | 19.14 | 0.1914 | 0.019 | 0.2176 | 2025-10-01 | 0.116 | 0.1926 | 0.2081 | 0.1992 | 0.1894 | 0.1994 |
| IND-A | Indianola elevator | Primary | 50 | 1000 | 7.33 | 0.1466 | 0.007 | 0.4877 | 2025-09-01 | 0.0796 | 0.1483 | 0.1564 | 0.167 | 0.164 | 0.1754 |
| IND-B | Indianola elevator | Standby | 20 | 100 | 0.33 | 0.0165 | 0.003 | 0.0165 | 2025-02-01 | 0 | 0.0165 | 0.0165 | 0.0165 | 0.0165 | 0.0165 |
| DRW-A | Drew elevator | Primary | 20 | 100 | 7.62 | 0.381 | 0.076 | 1.1787 | 2025-09-01 | 0.2046 | 0.3959 | 0.4101 | 0.4491 | 0.4611 | 0.4838 |
| RUL-A | Ruleville elevator | Primary | 30 | 1000 | 7.45 | 0.2483 | 0.007 | 0.7415 | 2025-09-01 | 0.1508 | 0.2334 | 0.2513 | 0.2818 | 0.2757 | 0.2959 |
| TUN-A | Tunica elevator | Primary | 30 | 100 | 4.32 | 0.144 | 0.043 | 0.4612 | 2025-09-01 | 0.0916 | 0.141 | 0.15 | 0.1568 | 0.1614 | 0.167 |
| MRK-A | Marks elevator | Primary | 30 | 100 | 4.87 | 0.1623 | 0.049 | 0.491 | 2025-09-01 | 0.0586 | 0.1563 | 0.1605 | 0.1773 | 0.1706 | 0.1844 |
| MRK-B | Marks elevator | Standby | 15 | 100 | 0.35 | 0.0233 | 0.004 | 0.0233 | 2025-02-01 | 0 | 0.0233 | 0.0233 | 0.0233 | 0.0233 | 0.0233 |
| LOU-A | Louise elevator | Primary | 20 | 100 | 2.59 | 0.1295 | 0.026 | 0.4383 | 2025-09-01 | 0.1121 | 0.1332 | 0.1428 | 0.1552 | 0.1586 | 0.171 |
| ANG-A | Anguilla elevator | Primary | 20 | 100 | 2.16 | 0.108 | 0.022 | 0.3744 | 2025-09-01 | 0.0755 | 0.1142 | 0.1097 | 0.1226 | 0.1271 | 0.1329 |
| TAL-A | Tallulah elevator | Primary | 20 | 1000 | 2.91 | 0.1455 | 0.003 | 0.4758 | 2025-09-01 | 0.0936 | 0.1444 | 0.1522 | 0.1588 | 0.1686 | 0.1706 |
| EUD-A | Eudora elevator | Primary | 20 | 100 | 2.66 | 0.133 | 0.027 | 0.4527 | 2025-09-01 | 0.0444 | 0.1324 | 0.1411 | 0.1474 | 0.1636 | 0.1674 |
| DUM-A | Dumas elevator | Primary | 30 | 100 | 4.67 | 0.1557 | 0.047 | 0.4846 | 2025-09-01 | 0.1039 | 0.1496 | 0.1582 | 0.1646 | 0.1783 | 0.1848 |
| DUM-B | Dumas elevator | Standby | 10 | 100 | 0.24 | 0.024 | 0.002 | 0.024 | 2025-02-01 | 0 | 0.024 | 0.024 | 0.024 | 0.024 | 0.024 |
| MCG-A | McGehee elevator | Primary | 50 | 1000 | 12.92 | 0.2584 | 0.013 | 0.7674 | 2025-09-01 | 0.1774 | 0.264 | 0.2755 | 0.2957 | 0.302 | 0.3288 |
| MCG-B | McGehee elevator | Standby | 20 | 100 | 0.14 | 0.007 | 0.001 | 0.007 | 2025-02-01 | 0 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 |
| BTV-A | Blytheville elevator | Primary | 30 | 100 | 11.32 | 0.3773 | 0.113 | 1.172 | 2025-09-01 | 0.1734 | 0.4005 | 0.4159 | 0.45 | 0.4565 | 0.4803 |
| BTV-B | Blytheville elevator | Standby | 10 | 100 | 0.18 | 0.018 | 0.002 | 0.018 | 2025-02-01 | 0 | 0.018 | 0.018 | 0.018 | 0.018 | 0.018 |
| HYT-A | Hayti elevator | Primary | 30 | 100 | 3.82 | 0.1273 | 0.038 | 0.4108 | 2025-10-01 | 0.0825 | 0.1201 | 0.1298 | 0.1325 | 0.1392 | 0.149 |
| HYT-B | Hayti elevator | Standby | 15 | 100 | 0.18 | 0.012 | 0.002 | 0.012 | 2025-02-01 | 0 | 0.012 | 0.012 | 0.012 | 0.012 | 0.012 |
| PRT-A | Portageville elevator | Primary | 20 | 100 | 5.38 | 0.269 | 0.054 | 0.8133 | 2025-09-01 | 0.1035 | 0.2495 | 0.2867 | 0.3063 | 0.3044 | 0.3107 |
| CLK-A | Clarksdale farm store | Primary | 20 | 100 | 4.43 | 0.2215 | 0.044 | 0.5403 | 2025-04-01 | 0.0595 | 0.2752 | 0.4009 | 0.5724 | 0.5618 | 0.3909 |
| BAT-A | Batesville farm store | Primary | 25 | 1000 | 4.87 | 0.1948 | 0.005 | 0.471 | 2025-04-01 | 0.0691 | 0.235 | 0.3514 | 0.5036 | 0.4886 | 0.3476 |
| YAZ-A | Yazoo City farm store | Primary | 25 | 1000 | 5.06 | 0.2024 | 0.005 | 0.5073 | 2025-04-01 | 0.0568 | 0.2683 | 0.3597 | 0.5362 | 0.4978 | 0.366 |
| RFK-A | Rolling Fork farm store | Primary | 15 | 100 | 2.93 | 0.1953 | 0.029 | 0.495 | 2025-04-01 | 0.0336 | 0.2405 | 0.351 | 0.5116 | 0.4768 | 0.3391 |
| LEL-A | Leland farm store | Primary | 20 | 100 | 3.8 | 0.19 | 0.038 | 0.4461 | 2025-04-01 | 0.1064 | 0.2302 | 0.3429 | 0.4936 | 0.4528 | 0.3313 |
| SHA-A | Shaw farm store | Primary | 10 | 100 | 2.19 | 0.219 | 0.022 | 0.5526 | 2025-04-01 | 0.0272 | 0.2741 | 0.3866 | 0.5677 | 0.5327 | 0.4073 |
| CHA-A | Charleston farm store | Primary | 15 | 100 | 5.41 | 0.3607 | 0.054 | 0.8405 | 2025-04-01 | 0.1537 | 0.4582 | 0.6654 | 0.9697 | 0.9272 | 0.6982 |
| LEX-A | Lexington farm store | Primary | 10 | 100 | 5.8 | 0.58 | 0.058 | 1.3326 | 2025-04-01 | 0.1322 | 0.7247 | 1.0404 | 1.5087 | 1.4425 | 1.0362 |
| FOR-A | Forrest City farm store | Primary | 20 | 1000 | 7.39 | 0.3695 | 0.007 | 0.8399 | 2025-04-01 | 0.1642 | 0.4658 | 0.6732 | 0.9778 | 0.9349 | 0.6715 |
| FOR-B | Forrest City farm store | Standby | 5 | 100 | 0.3 | 0.06 | 0.003 | 0.0625 | 2025-02-01 | -0.0001 | 0.0625 | 0.0625 | 0.0625 | 0.0625 | 0.06 |
| WYN-A | Wynne farm store | Primary | 20 | 1000 | 6.76 | 0.338 | 0.007 | 0.8198 | 2025-04-01 | 0.1811 | 0.4677 | 0.6781 | 0.9683 | 0.9259 | 0.6705 |
| BRK-A | Brinkley farm store | Primary | 20 | 100 | 3.58 | 0.179 | 0.036 | 0.3981 | 2025-04-01 | 0.0927 | 0.2125 | 0.2968 | 0.435 | 0.433 | 0.2934 |

… (6 more rows and more columns in the original file)

**Sheet: Two\_Path**

| Sites with two paths: can one path carry the site? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NSC-07 section 5. Data centers, terminals and mills must not slow down on one path. At the other sites the standby is for scale tickets, card payments and voice only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Data centers, terminals and mills: both paths' busy load / the smaller path we buy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Smaller path, Mbps | Last month | Highest in last 12 months | Growth | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 |
| HLD1 | Hollandale HQ / Data Center 1 | 500 | 0.5706 | 0.9975 | 0.0846 | 0.5935 | 0.6598 | 0.7111 | 0.6987 | 0.6603 | 0.665 | 0.7319 | 1.051 | 1.0819 | 0.8856 |
| MEM2 | Memphis colocation / Data Center 2 | 500 | 0.2282 | 0.399 | 0.0846 | 0.2374 | 0.2639 | 0.2844 | 0.2795 | 0.2641 | 0.266 | 0.2928 | 0.4204 | 0.4327 | 0.3542 |
| GVL | Greenville river terminal | 200 | 0.7774 | 1.395 | 0.0734 | 0.8056 | 0.8693 | 0.8874 | 0.8747 | 0.8722 | 0.8933 | 1.0056 | 1.4492 | 1.4974 | 1.2952 |
| ROS | Rosedale river terminal | 50 | 0.5658 | 1.0069 | 0.1012 | 0.5626 | 0.6247 | 0.6398 | 0.6212 | 0.6174 | 0.6675 | 0.7114 | 1.0226 | 1.1087 | 0.9209 |
| HEL | Helena river terminal | 100 | 0.3265 | 0.5786 | 0.0802 | 0.3272 | 0.3587 | 0.3695 | 0.3601 | 0.357 | 0.3687 | 0.4139 | 0.5961 | 0.6249 | 0.5434 |
| LKP | Lake Providence river terminal | 50 | 0.3082 | 0.5705 | 0.0834 | 0.3207 | 0.3468 | 0.3515 | 0.3426 | 0.3513 | 0.3559 | 0.3913 | 0.5815 | 0.618 | 0.5118 |
| OSC | Osceola river terminal | 100 | 0.5369 | 0.8987 | 0.0891 | 0.517 | 0.569 | 0.5872 | 0.5744 | 0.5775 | 0.5858 | 0.6676 | 0.9652 | 0.9786 | 0.8811 |
| VKS | Vicksburg river terminal | 200 | 0.2974 | 0.5443 | 0.063 | 0.3108 | 0.3448 | 0.3399 | 0.3476 | 0.3384 | 0.3452 | 0.4002 | 0.5719 | 0.5787 | 0.4971 |
| STG | Stuttgart rice mill | 100 | 0.5197 | 0.5575 | 0.0518 | 0.5044 | 0.515 | 0.4929 | 0.4914 | 0.4977 | 0.4834 | 0.5166 | 0.5452 | 0.5859 | 0.5778 |
| GWD | Greenwood cottonseed oil mill | 50 | 0.925 | 0.9571 | 0.0817 | 0.8374 | 0.8594 | 0.8705 | 0.8359 | 0.8703 | 0.8693 | 0.9021 | 0.9986 | 1.0355 | 1.0237 |
| BLZ | Belzoni feed mill | 50 | 0.4304 | 0.4898 | 0.0519 | 0.4221 | 0.4371 | 0.4126 | 0.418 | 0.4069 | 0.4237 | 0.4167 | 0.4951 | 0.515 | 0.4724 |
| CLV | Cleveland rice mill | 100 | 0.3959 | 0.433 | 0.105 | 0.3861 | 0.4129 | 0.3906 | 0.3836 | 0.3982 | 0.3852 | 0.3864 | 0.4502 | 0.4786 | 0.4617 |
| Adding the two p95 figures runs up to about 5% high, because the two paths do not peak in the same five minutes. No verdict above turns on that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Sites with a standby: what happens if ALL traffic moves to it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Standby, Mbps | Primary peak, next 12 months, Mbps | All traffic / standby | Same last-mile carrier on both? | What Q1 showed |   |   |   |   |   |   |   |   |   |
| IND | Indianola elevator | 20 | 26.328 | 1.3164 | No |   |   |   |   |   |   |   |   |   |   |
| MRK | Marks elevator | 15 | 15.5924 | 1.0395 | YES | 17 Dec: one pole line carried both circuits. 13 Nov: about 6 Mbps moved to the standby, the whole load. |   |   |   |   |   |   |   |   |   |
| DUM | Dumas elevator | 10 | 16.0501 | 1.605 | No |   |   |   |   |   |   |   |   |   |   |
| MCG | McGehee elevator | 20 | 45.1736 | 2.2587 | No | 15 Nov: primary down 12:33 to 16:22. Standby carried about 16 Mbps of 20 and dropped 5.3% for the month. Everything moved over, not just scale tickets. |   |   |   |   |   |   |   |   |   |
| BTV | Blytheville elevator | 10 | 41.2571 | 4.1257 | No | SIM swapped 11 Dec, same plan. No daytime failover in Q1, so untested. |   |   |   |   |   |   |   |   |   |
| HYT | Hayti elevator | 15 | 13.339 | 0.8893 | No | 10 Nov: about 4.6 Mbps moved to the standby, the whole load. |   |   |   |   |   |   |   |   |   |
| FOR | Forrest City farm store | 5 | 19.5557 | 3.9111 | No |   |   |   |   |   |   |   |   |   |   |
| BRK | Brinkley farm store | 5 | 8.7009 | 1.7402 | No |   |   |   |   |   |   |   |   |   |   |
| MON | Monticello farm store | 5 | 11.1081 | 2.2216 | No |   |   |   |   |   |   |   |   |   |   |
| DYE | Dyersburg farm store | 5 | 8.7831 | 1.7566 | No |   |   |   |   |   |   |   |   |   |   |
| The fix for B is not more standby bandwidth. It is a rule on the router that lets only scale tickets, card payments and voice use the standby (procedure, Appendix A, item 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Orders**

| Order list: circuit, date, reason |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For Finance. Sorted by the date we must sign. Sizes allow one more year of growth plus the sizing margin. No prices are in hand: Amber Perry gets the quotes. |   |   |   |   |   |   |   |   |   |   |
| Circuit | Site | Carrier | Now, Mbps | Order, Mbps | Sign by | Need by | Lead time, days | Arrives | Status | Reason |
| GWD-A | Greenwood cottonseed oil mill | Lumenor Business | 50 | 100 | 2025-09-04 | 2026-02-01 | 150 | 2026-07-09 | LATE: sign now | If the other path fails, this one must carry the site: 104% of its size in Oct 2026 |
| LEX-A | Lexington farm store | TriRivers Telephone Cooperative | 10 | 25 | 2025-11-01 | 2026-03-01 | 120 | 2026-06-09 | LATE: sign now | Would run at 151% of its size in Apr 2026 |
| GWD-B | Greenwood cottonseed oil mill | MidSouth Fiber Partners | 50 | 100 | 2025-11-03 | 2026-02-01 | 90 | 2026-05-10 | LATE: sign now | If the other path fails, this one must carry the site: 104% of its size in Oct 2026 |
| WYN-A | Wynne farm store | MidSouth Fiber Partners | 20 | 50 | 2026-01-01 | 2026-04-01 | 90 | 2026-05-10 | LATE: sign now | Would run at 97% of its size in Apr 2026 |
| PRT-A | Portageville elevator | TriRivers Telephone Cooperative | 20 | 30 | 2026-01-17 | 2026-08-15 | 210 | 2026-09-07 | LATE: sign now | Would run at 90% of its size in Sep 2026 |
| CHA-A | Charleston farm store | Cablestream Business | 15 | 25 | 2026-01-31 | 2026-04-01 | 60 | 2026-04-10 | LATE: sign now | Would run at 97% of its size in Apr 2026 |
| FOR-A | Forrest City farm store | Cablestream Business | 20 | 50 | 2026-02-15 | 2026-04-01 | 45 | 2026-04-01 | On time if signed by the date | Would run at 98% of its size in Apr 2026 |
| ROS-B | Rosedale river terminal | TriRivers Telephone Cooperative | 50 | 100 | 2026-02-16 | 2026-08-15 | 180 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 111% of its size in Oct 2026 |
| RUL-A | Ruleville elevator | TriRivers Telephone Cooperative | 30 | 50 | 2026-02-16 | 2026-08-15 | 180 | 2026-08-15 | On time if signed by the date | Would run at 85% of its size in Sep 2026 |
| ROS-A | Rosedale river terminal | Lumenor Business | 50 | 100 | 2026-03-18 | 2026-08-15 | 150 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 111% of its size in Oct 2026 |
| OSC-B | Osceola river terminal | TriRivers Telephone Cooperative | 100 | 200 | 2026-03-18 | 2026-08-15 | 150 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 98% of its size in Oct 2026 |
| DRW-A | Drew elevator | TriRivers Telephone Cooperative | 20 | 50 | 2026-03-18 | 2026-08-15 | 150 | 2026-08-15 | On time if signed by the date | Would run at 142% of its size in Sep 2026 |
| GVL-B | Greenville river terminal | MidSouth Fiber Partners | 200 | 500 | 2026-04-17 | 2026-08-15 | 120 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 150% of its size in Oct 2026 |
| OSC-A | Osceola river terminal | Lumenor Business | 100 | 200 | 2026-04-17 | 2026-08-15 | 120 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 98% of its size in Oct 2026 |
| MCG-A | McGehee elevator | MidSouth Fiber Partners | 50 | 100 | 2026-04-17 | 2026-08-15 | 120 | 2026-08-15 | On time if signed by the date | Would run at 90% of its size in Sep 2026 |
| GVL-A | Greenville river terminal | Lumenor Business | 200 | 500 | 2026-05-17 | 2026-08-15 | 90 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 150% of its size in Oct 2026 |
| BTV-A | Blytheville elevator | Lumenor Business | 30 | 100 | 2026-05-17 | 2026-08-15 | 90 | 2026-08-15 | On time if signed by the date | Would run at 138% of its size in Sep 2026 |
| HLD1-B | Hollandale HQ / Data Center 1 | MidSouth Fiber Partners | 500 | 1000 | 2026-06-16 | 2026-08-15 | 60 | 2026-08-15 | On time if signed by the date | If the other path fails, this one must carry the site: 108% of its size in Oct 2026 |
| By site (feeds the report) |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Circuits | Now to order, Mbps | First sign-by | Second sign-by | Arrives (last circuit) | Late? | Reason |   |   |
| GWD | Greenwood cottonseed oil mill | A, then B | 50 to 100 each | 2025-09-04 | 2025-11-03 | 2026-07-09 | Late | 104% of one path in Oct |   |   |
| LEX | Lexington farm store | A | 10 to 25 | 2025-11-01 |   | 2026-06-09 | Late | 151% of the circuit in Apr |   |   |
| WYN | Wynne farm store | A | 20 to 50 | 2026-01-01 |   | 2026-05-10 | Late | 97% of the circuit in Apr |   |   |
| PRT | Portageville elevator | A | 20 to 30 | 2026-01-17 |   | 2026-09-07 | Late | 90% of the circuit in Sep |   |   |
| CHA | Charleston farm store | A | 15 to 25 | 2026-01-31 |   | 2026-04-10 | Late | 97% of the circuit in Apr |   |   |
| FOR | Forrest City farm store | A | 20 to 50 | 2026-02-15 |   | 2026-04-01 |   | 98% of the circuit in Apr |   |   |
| ROS | Rosedale river terminal | B, then A | 50 to 100 each | 2026-02-16 | 2026-03-18 | 2026-08-15 |   | 111% of one path in Oct |   |   |
| RUL | Ruleville elevator | A | 30 to 50 | 2026-02-16 |   | 2026-08-15 |   | 85% of the circuit in Sep |   |   |
| OSC | Osceola river terminal | B, then A | 100 to 200 each | 2026-03-18 | 2026-04-17 | 2026-08-15 |   | 98% of one path in Oct |   |   |
| DRW | Drew elevator | A | 20 to 50 | 2026-03-18 |   | 2026-08-15 |   | 142% of the circuit in Sep |   |   |
| GVL | Greenville river terminal | B, then A | 200 to 500 each | 2026-04-17 | 2026-05-17 | 2026-08-15 |   | 150% of one path in Oct |   |   |
| MCG | McGehee elevator | A | 50 to 100 | 2026-04-17 |   | 2026-08-15 |   | 90% of the circuit in Sep |   |   |
| BTV | Blytheville elevator | A | 30 to 100 | 2026-05-17 |   | 2026-08-15 |   | 138% of the circuit in Sep |   |   |
| HLD1 | Hollandale HQ / Data Center 1 | B | 500 to 1000 | 2026-06-16 |   | 2026-08-15 |   | 108% of one path in Oct |   |   |

**Sheet: Old\_vs\_New**

| Why the FY26 Q1 numbers moved |   |   |   |
|---|---|---|---|
| The old method rebuilt from the same export, then each correction. This tab is for Q1. It stays in the file as the record. |   |   |   |
| Scorecard sent 2 February: WAN availability | 0.9969 |   |   |
| Same method rebuilt here (average of 62 circuits, all hours, NMS only) | 0.9969 |   |   |
| Sites that met NSC-07 | 29 | of 40 |   |
| Sites that would have "met" if we had trusted the NMS alone | 21 | of 40. Right rules, uncorrected data. It fails sites that were fine and passes sites that were not. |   |
| What was wrong | Size of it | What we do now | Evidence |
| It averaged circuits. The commitment is per site, in that site's hours. | One number hid 11 misses. | Count a site down only when no path works and it is open. | NSC-07 sections 2 to 4 |
| The monitor sits in DC1. When DC1 dropped on 19 November it marked every site down. | 59 circuit outages that did not happen, 43 hours | Ignore DOWN events while DC1 is cut off, unless a ticket shows a real fault. Tunica was real. | INC0318344, INC0318351, and 11 carrier tickets opened that day and closed "no trouble found" |
| The monitor itself stopped on 9 December, 09:20 to 14:05. | Eudora shown down for 282 minutes after it was back. Clarksdale's 165 minutes missed altogether. | Take the times from the carrier ticket. | INC0319655, TRTC40884, CSB559924 |
| It checks every 5 minutes and needs 3 failures, so it cannot see an outage shorter than about 10 to 15 minutes. | 2 Osceola outages missed, 17 minutes. Allowed: 13. | Add outages that only a carrier ticket shows. Move checks to once a minute. | TRTC40495, TRTC41419, INC0321930 |
| The NMS writes DOWN at the third failure, about 12 minutes after the fault began, and UP about 2 minutes after it ended. | About 10 minutes short on every outage | Use the ticket times. With no ticket, start from the first failed check. | 136 NMS events matched to tickets |
| Announced work was counted the same as a fault. | 461 planned minutes now left out. Rosedale's 72 minutes past the window are counted | Leave out only the time inside an announced window. | CHG0049018, CHG0049177, CHG0049240 |
| Utilization was divided by the port (100 or 1,000 Mbps), not by what we buy. | Drew in September 2025: NMS said 17%. It was 97% of what we buy and dropped 9.6% of traffic | Divide by purchased bandwidth. | Inv\_Circuits columns G and H |
| Counters on DC1 and Greenville wrap at 114.5 Mbps, so busy readings come out low. | 4 circuits. DC1 has read about 90 Mbps every month for two years. | Estimate until Wei changes the template (Appendix A, item 1). | NMS config: WAN-EDGE-A reads 32-bit counters |
| Old months come from hourly averages, new ones from 5-minute samples. | New months read about 20% higher for the same traffic. That is not growth. | Convert the old months (Calc\_RF). | NMS config: 100 days of detail, then averages |
| FY25 Q4 (99.58% on the old scorecard) cannot be restated: the 5-minute detail is gone and we hold no tickets or changes for it. |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| All of these should say OK before you publish. "Look" is not an error. It means read it and decide. |   |   |   |
| Check | Result | Found | What to do if it is not OK |
| Every DOWN has an UP | OK | 0 | Still down at the export, or the export stopped early. The workbook counts it to the end of the period. |
| Every circuit in the events is in the inventory | OK | 0 | Ask Amber. Add the circuit to Inv\_Circuits. |
| 40 sites and 62 circuits | OK | 62 | If the network has grown, ask Network Engineering to extend the tabs. |
| Event export starts at least 3 days before the quarter | OK | 2025-10-30 15:09 | Export again from 7 days before the quarter start. Otherwise you miss outages already running. |
| Event export runs past the report date | OK | 2026-02-02 07:29 | Export again through today. |
| Monitor restarts are all listed in Settings | OK | 1 | Add a "Collector stopped" row. The start is the last heartbeat in the event detail, changed to Central. |
| DC1 outages are all listed in Settings | OK | 0 | DC1 lost both paths. Add a "DC1 isolated" row with the times from the incident. |
| Outages across a monitor stop have ticket times | OK | 0 | The UP time is only when the monitor came back. Find the real time and use Overrides. |
| Site outages with no ticket | Look | 5 | Ask Amber whether the carrier has a record. They count either way. |
| On-and-off faults | Look | 7 | Read the procedure, section 5, rule 6. |
| Two overlapping faults on one site | OK | 0 | The log joins only one pair. Add the second on Overrides, part B. |
| Site incidents with no outage beside them | Look | 1 | Read each one. If people could not work, add it on Overrides, part B. |
| 62 readings in the last p95 month | OK | 62 | Run the saved report for the month and paste the 62 rows. |
| Last p95 month matches the period | OK | 202601 | Change it on Settings. |
| Every missed site has a line for the report | OK | 0 | Type the line in Site\_Results, column T. |
| Bandwidth changes agree with the inventory | OK | 0 | Ask Amber which is right. (A circuit changed twice will show here: keep the latest row only.) |
| Circuits still on wrapping counters | Look | 4 | Their figures are estimates until the template is changed. |
| Q1 items marked Look, and what was decided |   |   |   |
| Site outages with no ticket: all counted. None of them decides a result. |   |   |   |
| Shaw, 20 January: the seven measured drops are counted (155 minutes). The carrier's whole spell, 08:40 to 15:30, would be 410 minutes and a miss. The store had traffic between drops. |   |   |   |
| Incident INC0319655 is the monitor failing, not a site outage. |   |   |   |
| DC1 and Greenville utilization is estimated. See Old\_vs\_New. |   |   |   |

… (21 more sheets in the original file: Actions, In\_Events, In\_Tickets, In\_Changes, In\_Incidents, In\_P95, In\_Hourly\_Q1, Overrides, Inv\_Sites, Inv\_Circuits, Inv\_BW\_Changes, Calendar, Circuit\_Log, Calc\_Minutes, Calc\_RF, Calc\_Raw, Calc\_Flags, Calc\_Demand, Calc\_Adj, Calc\_Proj, Calc\_Orders)
