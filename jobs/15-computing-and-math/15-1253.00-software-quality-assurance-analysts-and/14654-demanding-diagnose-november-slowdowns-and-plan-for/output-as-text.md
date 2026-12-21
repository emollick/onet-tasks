# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SlotBoard\_memo.docx

[Open the file](output/SlotBoard_memo.docx) · Word document, 157 KB

To Cynthia Young, for the meeting at 9:00 am on Wednesday, December 9. Monday, December 7, 2026. Sheet numbers refer to the workbook. All times are Eastern.

#### Do today: this cannot wait for Wednesday

On the customers' forecasts we go slow again **tomorrow, Tuesday, at about 2:30 pm**, and by Wednesday morning even if traffic is 10% lighter. Four small jobs today prevent it. None takes the site down.

1.  **Benjamin:** in the AWS console, switch the database server (db-1) from "standard" to "unlimited" CPU credits. It takes minutes and needs no restart. This is not on the Fix list. It would cost under \$10 for the rest of December even if we did nothing else.

2.  **Jerry, then Amber:** Jerry tells Olga, then Amber changes the display boards from 15 seconds to 30. Thirty is what you signed with Tradeport in October. Going back to 60 would break that contract.

3.  **Benjamin:** un-mute the "site down" and "memory" alerts. Every alert since 12:25 pm on November 18 has been muted. If the site died tonight, no phone would ring.

4.  **Jerry:** do not send the dashboard to anyone, now or on Thursday (section 1).

#### The answers

1.  **November:** we missed both contract commitments for all four customers. We owe them **\$3,040**.

2.  **Cause:** the display boards went from a 60 to a 15 second refresh on November 3. That pushed db-1 past what Amazon lets this type of machine use all day. It was not release 4.18 and it was not web workers. The crash on the 30th is a separate fault, and that one did come in with 4.18.

3.  **The week of December 21:** as we are today, **no**. With four fixes, **yes**, with about 14% to spare in the busiest hour. They fit the hours we have and the \$50 hosting limit.

4.  **Alerts:** six rules replace seven. In November they would have sent 11 pages and 5 messages instead of 76 alerts, with at least a day's notice before each run of slow days.

#### Decide on Wednesday

- Approve the November figures and the \$3,040, so Jerry can send them Thursday. The contract deadline is Monday the 14th.

- Approve the plan in section 3.

- Agree a reserve in advance: a database server twice the size, \$79 a month, which is over the \$50 limit. We use it only if the forecast grows (section 3).

- Replace the alert rules with the set in section 4.

#### 1. November against the contract

| **Customer** | **Availability (promised 99.5%)** | **Answered in 2 seconds (promised 95%)** | **Credit**                          | **We owe**     |
|--------------|-----------------------------------|------------------------------------------|-------------------------------------|----------------|
| Tradeport    | 93.32%                            | 82.79%                                   | 10% + 10% = 20% of \$5,400          | \$1,080.00     |
| Halcyon      | 90.82%                            | 80.73%                                   | 15% + 10% = 25% of \$3,850          | \$962.50       |
| Dogwood      | 91.09%                            | 79.75%                                   | 15% + 15%, capped at 25% of \$2,700 | \$675.00       |
| Camp Creek   | 93.78%                            | 87.20%                                   | 10% + 5% = 15% of \$2,150           | \$322.50       |
| **Total**    |                                   |                                          |                                     | **\$3,040.00** |

These count only what the contract counts: requests from people, in each customer's service hours. Display boards are left out. A person who gives up waiting counts as a failure, because no answer came back. That happened 137,179 times and is most of the result.

**The dashboard is green because it measures the wrong things.** "Uptime" asks a page that never touches the database. The median includes the wall screens, three quarters of all traffic. The error rate does not see people who gave up. Sent beside the figures above, it would do us harm.

**December is already costing us.** After last week we owe about \$2,115 for December even if it is never slow again. If it goes on, the most we can owe is \$3,525 (sheet 6a).

#### 2. What makes it slow

db-1 is a cheaper type of server (t3.large) that Amazon lets run at 30% of its processor all day. Anything above that comes out of a saved allowance, at most one day's worth (864 of what Amazon calls credits). When the allowance is gone, Amazon holds the machine at 30% until demand drops. That is why the graph says 30% and looks idle while customers wait.

Before November 3 a weekday used about 660 credits of the 864 it earns back each day. With four times as many board refreshes it uses about 1,030. The weekend refills the allowance, Monday and Tuesday run it down, and by midweek it is gone. The 2 am rollup job uses up the last of it, which is why the night crews were hit at 3 am.

(picture: Saved CPU allowance on db-1 from November 1 to December 6, with slow periods shaded. Every slow period begins when the allowance reaches zero.)

*Top: the saved allowance, rebuilt from our own CPU readings and Amazon's rules. Bottom: user requests answered in 2 seconds. Red: when Amazon was withholding CPU.*

- **It predicts every case.** Twelve slow periods since November 1. The allowance hits zero within five minutes of the start of all twelve, and at no other time (sheet 2).

- **The boards tip it over.** Run November again with boards at 30 seconds and nothing else changed, and it never goes slow (calculated, sheet 3).

- **You can check it in two minutes.** AWS console, db-1, "CPU credit balance", November 13. It should be at zero from about 10:25 am to 6:30 pm. If it is not, I am wrong. Please have Benjamin bring that graph on Wednesday.

##### Who was right

| **What was said**                                       | **Verdict**                                        | **Why**                                                                                                                                                                                                                                                                                                  |
|---------------------------------------------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Andre:** it is 4.18, roll it back                     | Wrong on slowness. Right that 4.18 broke something | The same traffic costs db-1 the same before and after 4.18 (Mondays: 33.2% and 33.6% CPU). The allowance was already more than half gone four days before 4.18. It was slow on November 25 with no release. Rolling back also takes away the customs hold screen, which is part of Tradeport's contract. |
| **Benjamin:** it is workers                             | Wrong                                              | 8 workers on the 19th: 2.5% of requests answered in 2 seconds. 12 workers on the 20th: 2.2%. They are busy waiting for the database.                                                                                                                                                                     |
| **Benjamin:** web-1 is too small                        | Wrong                                              | It averaged 25% CPU while we were slow and never passed 52%.                                                                                                                                                                                                                                             |
| **Benjamin, Andre:** the November 13 restart cleared it | Coincidence                                        | Amazon was still withholding CPU half an hour after the restart, and it was slow again at 3 am. It clears every evening as demand drops.                                                                                                                                                                 |
| **Samir:** the October test says we have room           | Good test, wrong conclusion                        | It ran one hour on a full allowance, so it never met the limit. His numbers are sound and I use them below. His idea of a different server type (item 4) was also right.                                                                                                                                 |

##### The crash on the 30th

web-1 ran out of memory. Since the night 4.18 went in, the web app keeps about 5 KB for every user request and never gives it back. Before 4.18 memory was flat for two weeks. Each release restarts the app and clears it, which hid the problem until we skipped Thanksgiving week. After 12 and a half days it hit the top. The database was fine: over half its allowance was left. The memory alert went off at 8:45 am, two hours ahead, but it was muted.

**It will happen again in the freeze.** With Andre's release this Thursday, the next crash falls on about Friday the 18th, then again on the 24th. Without that release it is the 14th, then the morning of the 21st (sheet 4).

#### 3. Getting through Christmas

On December 21 the forecast is 6,120 appointments, 79% more than our busiest day so far, and 24 more boards are up by then. October's test shows answers pass 2 seconds once db-1 goes over 81% CPU. This is the busiest hour, with the 30% limit already lifted:

| **Option**                                   | **db-1 CPU, busiest hour** | **Result**                                                                               |
|----------------------------------------------|----------------------------|------------------------------------------------------------------------------------------|
| Boards at 15 seconds, as now                 | 92%                        | Fails. Most people still get an answer, but too many wait over 2 seconds                 |
| Boards at 30 seconds                         | 80%                        | On the line, nothing to spare                                                            |
| Boards at 60 seconds                         | 73%                        | Fits, but breaks Tradeport's contract                                                    |
| **Boards at 30 seconds, plus Andre's index** | **72%**                    | **Fits. About 1.6 seconds for the slowest 1 in 20, and room for 14% more than forecast** |

If the limit stays on, today's settings leave us slow nearly all day, every working day, from December 15 to the 24th (sheet 6).

| **When**           | **Who**  | **What**                                                                                                                                             | **Hours** |
|--------------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| Today              | Benjamin | Unlimited CPU credits on db-1, and the same change in the Terraform file or the next run undoes it                                                   | 0.5       |
| Today              | Amber    | Boards to 30 seconds                                                                                                                                 | 0.25      |
| Wed 9, 9:00 pm     | Andre    | Build the index for the board query, live. Check the query takes about 35 ms                                                                         | 3         |
| Wed 9, 11:15 pm    | Benjamin | Have the web app replace each worker after 20,000 requests (gunicorn max_requests). Caps the memory growth, no errors for users. Not on the Fix list | 0.5       |
| Thu 10, 10:00 pm   | Samir    | Repeat the October test at 6, 7 and 7.5 requests a second. Pass: 95% under 2 seconds at 7                                                            | \-        |
| Thu 10, 11:15 pm   | Andre    | Release 4.18.3. It is planned for 10:00 pm, inside the hours when nothing may interrupt the site                                                     | \-        |
| By Fri 11, 6:00 pm | Benjamin | New alert rules                                                                                                                                      | 3         |

Benjamin uses 4 of his 5 hours and Andre 3 of his 8, before his own release work. New hosting is about \$0. The 0.5 and 3 hour figures for Benjamin are my estimates; he should confirm them.

**If "unlimited" cannot be switched on,** move db-1 to the m6i.large at 12:15 am on Thursday (item 4: \$9 a month, about 20 minutes down, 4 hours). Andre then takes the alert rules. The 20 minutes would count against us with Tradeport only, and would not change what we owe. Benjamin asked what that would buy with the same processor and memory. The answer is no allowance to run out of. I would still do it in January, not the week before our biggest day.

**The reserve** is item 5, the m6i.xlarge. Decide at noon on Friday the 18th. Use it if the forecast for the 21st to 23rd has risen more than 10%, or if db-1 went over 62% in the busiest hour that week. I expect 54%. It would go in on Saturday night, the 19th. If Jerry gives Tradeport written notice by this Friday, the 20 minutes will not count against us.

**Not now:** rollback, 20 workers, bigger web-1, replica, caching, stopping the rollup. Each does not help, or does not fit the hours or the money (sheet 7). Andre's 20 hours to find the memory leak belong in January.

#### 4. New alert rules

All 76 alerts fired, but only 38 reached Benjamin's phone. The rest were muted. 47 were web-1 busy on a working morning, 19 the nightly rollup and 8 a disk that empties itself on Sundays. Only two were real, and both came on the 30th, muted. None of them can see a customer waiting.

| **Rule**                           | **Goes off when**                                                  | **Run back over November**                                                                                                                                   |
|------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CustomersSlow** (page)           | Any customer gets under 85% of answers in 2 seconds for 10 minutes | Nine times, no false alarms: 13th 10:30 am, 14th 3:10 am, 18th 9:40 am, 19th 3:00 am, 20th 3:00 am, 21st 3:10 am, 25th 10:00 am, 26th 3:30 am, 30th 10:40 am |
| **SiteDown** (page)                | No answer from outside for 2 minutes                               | Once: 30th 10:42 am                                                                                                                                          |
| **WebMemory** (message, then page) | web-1 memory over 75%, then over 90%                               | Message 17th 1:45 pm and 24th 1:40 pm. Page 27th 10:45 pm, two and a half days before the crash                                                              |
| **DBAllowanceLow** (message)       | db-1 has under 200 credits saved                                   | 12th 8:55 am, 17th 3:20 am, 24th 3:25 am. Each 25 to 30 hours before it went slow                                                                            |
| **DBBusy** (page)                  | db-1 over 80% for 15 minutes, 4 am to 11 pm                        | Never. It is there for the 21st                                                                                                                              |
| **DiskFilling** (message)          | Database disk over 90%                                             | Never                                                                                                                                                        |

CustomersSlow beats the first report from a customer or our own staff in every slow period that anyone reported, by 4 minutes on the 18th and by hours at night. On the 30th it is a minute behind Jerry, which is why the memory warning matters. Pages go to the phone at any hour; messages go to \#ops for the same day. DBAllowanceLow needs one figure pulled from AWS. Once db-1 is on "unlimited" it means we are about to pay extra, not that we are about to go slow.

##### What I could not check

I have no access to AWS, so the allowance is calculated and not read from Amazon, and Amazon's limits and prices are its published ones as I know them. The index result is from staging. The forecasts are the customers' own, and Halcyon says theirs may rise. Wednesday night's check and Thursday's test cover the index and the load. Benjamin's graph covers the first.

## SlotBoard\_November\_workbook.xlsx

[Open the file](output/SlotBoard_November_workbook.xlsx) · Excel workbook, 2.9 MB

**Sheet: Start here**

| SlotBoard, November 2026: the numbers behind the memo |   |   |
|---|---|---|
| Prepared Monday, December 7, 2026. Logs and metrics run to midnight Sunday, December 6. All times are Eastern. |   |   |
| The answers |   |   |
| Question | Answer | Where |
| What we owe for November | 3040 | 1 Customer figures |
| What makes it slow | Display boards went from a 60 to a 15 second refresh on Nov 3. That pushed db-1 past what Amazon lets this type of machine use all day, so it is held to 30% CPU until demand drops. | 2 Slow periods, 3 Theories tested |
| What crashed it on Nov 30 | web-1 ran out of memory. Release 4.18 leaks about 5 KB per user request. | 4 Crash on Nov 30 |
| Do we hold the week of Dec 21 | As we are: no. With the plan: yes, with about 14% to spare in the busiest hour. | 5 Dec 21 capacity, 6 December day by day |
| Which fixes | Unlimited CPU credits, 30 second boards, board index, worker recycling, new alerts. Inside the limits. | 7 Fix list, 7a Who does what |
| Alerts | Six rules. 11 pages and 5 messages in November, against 76 alerts. | 8 Alert rules, 8a Alert replay |
| How to check it |   |   |
| - Blue = input or copied figure. Black = formula or text. Yellow = result. The two "Data" sheets at the end hold the five-minute figures that sheets 1, 1a and 2 rest on. |   |   |
| - Sheet 1: change nothing, filter "Data SLA intervals" by customer and count. The credit scale is on the sheet. |   |   |
| - Sheet 2: the saved allowance is one formula copied down 12,108 rows on "Data db-1 allowance". Start, earn rate and ceiling are in row 3. |   |   |
| - Sheet 5: change the forecast, the board timer or the CPU cost and read the result. |   |   |
| Assumptions |   |   |
| - The saved allowance was full (864) on Oct 26. The machine was using well under its 30% on average before then, and any start value is forgotten by Nov 1. |   |   |
| - Amazon's t3.large figures (36 credits an hour, 864 at most, 30% a CPU) and the \$0.05 charge are from the published terms as I know them. There was no internet to check the page. |   |   |
| - Export times are UTC, as Benjamin's notes say. Converted to Eastern throughout, including the clock change on Nov 1. |   |   |
| - Customer forecasts are taken as given. Traffic per appointment and the shape of the day are as measured on fast days. |   |   |
| - The board index works in production as it did on staging. The check on Wednesday night tests that. |   |   |
| - Hours for items not on the Fix list (A, B, C) are my estimates, for Benjamin to confirm. |   |   |
| Not confirmed |   |   |
| - Nobody has looked at the CPU credit graph in the AWS console. Everything here says it will show zero during the slow periods. It is the first check on sheet 7a. |   |   |
| - Which part of 4.18 leaks. The timing is clear, the line of code is not. |   |   |
| - How the rollup behaves the night after 6,000 appointments. |   |   |

**Sheet: 1 Customer figures**

| November 2026 against Schedule B, and what we owe |   |   |   |   |   |
|---|---|---|---|---|---|
| Live formulas. Counts come from the "Data SLA intervals" sheet, rules from Schedule B rev. 4. |   |   |   |   |   |
|   | Tradeport Cargo Services | Halcyon Air Freight | Dogwood Ground Handling | Camp Creek Cold Chain | All four |
| Name in the logs | tradeport | halcyon | dogwood | campcreek |   |
| Contact | Olga Alvarado | Sergio Dixon | George Oliver | Receiving office |   |
| Service Hours (Eastern) | 24 hours | 5:00 am to 10:00 pm | 5:00 am to 10:00 pm | 2:00 am to 8:00 pm |   |
| Monthly fee | 5400 | 3850 | 2700 | 2150 | 14100 |
| Availability (B.2): commitment 99.5% |   |   |   |   |   |
| Five-minute intervals in Service Hours | 8652 | 6120 | 6120 | 6480 |   |
| Unavailable: over 10% of 20+ requests failed (B.2a) | 570 | 554 | 537 | 395 |   |
| Unavailable: service could not be reached (B.2b) | 8 | 8 | 8 | 8 |   |
| Unavailable intervals | 578 | 562 | 545 | 403 |   |
| the same, in hours | 48.1667 | 46.8333 | 45.4167 | 33.5833 |   |
| Availability | 0.9332 | 0.9082 | 0.9109 | 0.9378 |   |
| Credit for availability | 0.1 | 0.15 | 0.15 | 0.1 |   |
| Response time (B.3): commitment 95% answered within 2.0 seconds |   |   |   |   |   |
| Eligible Requests (people only: no display boards, no probe) | 1195756 | 643463 | 433991 | 176464 | 2449674 |
| ended in a server error (5xx) | 773 | 427 | 277 | 99 | 1576 |
| user gave up before any answer (status 499) | 63435 | 39879 | 28291 | 5574 | 137179 |
| Answered within 2.0 s (Failed Requests left out) | 989977 | 519483 | 346121 | 153879 | 2009460 |
| Answered within 2.0 s | 0.8279 | 0.8073 | 0.7975 | 0.872 | 0.8203 |
| Credit for response time | 0.1 | 0.1 | 0.15 | 0.05 |   |
| What we owe (B.5): the two credits added, never more than 25% of the fee |   |   |   |   |   |
| The two credits added | 0.2 | 0.25 | 0.3 | 0.15 |   |
| Credit after the 25% cap | 0.2 | 0.25 | 0.25 | 0.15 |   |
| Service credit owed for November | 1080 | 962.5 | 675 | 322.5 | 3040 |
| Days with at least one unavailable interval | 13, 18, 19, 20, 25, 30 | 13, 18, 19, 20, 25, 30 | 13, 18, 19, 20, 25, 30 | 13, 18, 19, 20, 25, 30 |   |
| Credit scale from Schedule B, B.5 |   |   |   |   |   |
| Band | Availability at or above | Credit |   | Answered in 2.0 s at or above | Credit |
| Commitment met | 0.995 | 0 |   | 0.95 | 0 |
| First band | 0.97 | 0.05 |   | 0.85 | 0.05 |
| Second band | 0.92 | 0.1 |   | 0.8 | 0.1 |
| Below that |   | 0.15 |   |   | 0.15 |
| Most we can owe for a month | 0.25 |   |   |   |   |
| How I read the contract where it matters |   |   |   |   |   |
| - A user who gives up (nginx status 499) got no response, so it is a Failed Request under B.1. This decides the availability result: count server errors alone and all four customers would show 99.85% to 99.90%. |   |   |   |   |   |
| - Pages that do not exist or entries that are invalid (4xx) are returned responses, so they are not failures. |   |   |   |   |   |
| - Server errors and give-ups that the log shows inside 2 seconds still count as not answered in time (B.3, last sentence). |   |   |   |   |   |
| - The eight intervals from 10:40 to 11:20 am on Nov 30 have no log rows at all for anybody. They count as "could not be reached". The 10:35 interval counts under the 10% rule. |   |   |   |   |   |
| - November is measured in Eastern time from Nov 1 00:00 to Nov 30 24:00. The clocks went back on Nov 1, so Tradeport has 8,652 intervals, not 8,640. |   |   |   |   |   |
| - Nothing is left out as planned maintenance (B.4). No customer had five business days' notice of anything in November. |   |   |   |   |   |
| - Dogwood sits close to a line on response time (79.75% against 80%). It does not change the bill: 10% + 15% and 15% + 15% both come to the 25% cap. |   |   |   |   |   |
| - B.6 deadline for the figures is ten business days after month end: Monday, December 14. Thursday the 10th is inside it. |   |   |   |   |   |
| - Amendment 2 (Tradeport) needs boards to refresh at least every 30 seconds from Nov 1. Until 2:16 pm on Nov 3 they were on 60. The amendment sets no credit for that, so none is added. |   |   |   |   |   |

**Sheet: 1a By day**

| Each customer, day by day in November (Service Hours only) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live formulas on "Data SLA intervals". Red = under 95% answered within 2.0 s. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | tradeport |   |   | halcyon |   |   | dogwood |   |   | campcreek |   |   |
| Day | Requests | In 2.0 s | Unavail. intervals | Requests | In 2.0 s | Unavail. intervals | Requests | In 2.0 s | Unavail. intervals | Requests | In 2.0 s | Unavail. intervals |
| 2026-11-01 | 11271 | 0.9964 | 0 | 6059 | 0.997 | 0 | 3863 | 0.9966 | 0 | 1606 | 0.9963 | 0 |
| 2026-11-02 | 58751 | 0.9968 | 0 | 32139 | 0.9965 | 0 | 21631 | 0.9955 | 0 | 9320 | 0.9964 | 0 |
| 2026-11-03 | 48536 | 0.9967 | 0 | 27070 | 0.9958 | 0 | 17541 | 0.9958 | 0 | 7459 | 0.9958 | 0 |
| 2026-11-04 | 51432 | 0.9953 | 0 | 26765 | 0.9954 | 0 | 19510 | 0.9957 | 0 | 7617 | 0.9953 | 0 |
| 2026-11-05 | 49466 | 0.996 | 0 | 26656 | 0.9961 | 0 | 18554 | 0.9947 | 0 | 7516 | 0.9956 | 0 |
| 2026-11-06 | 49148 | 0.9958 | 0 | 26362 | 0.9957 | 0 | 17715 | 0.9946 | 0 | 7076 | 0.9965 | 0 |
| 2026-11-07 | 14828 | 0.9965 | 0 | 7596 | 0.9963 | 0 | 4990 | 0.9962 | 0 | 2179 | 0.9972 | 0 |
| 2026-11-08 | 10637 | 0.9962 | 0 | 5396 | 0.9967 | 0 | 3487 | 0.9963 | 0 | 1490 | 0.9966 | 0 |
| 2026-11-09 | 58473 | 0.9961 | 0 | 30890 | 0.995 | 0 | 21219 | 0.9959 | 0 | 8489 | 0.9963 | 0 |
| 2026-11-10 | 53447 | 0.9963 | 0 | 29573 | 0.9951 | 0 | 19448 | 0.9963 | 0 | 7987 | 0.995 | 0 |
| 2026-11-11 | 51467 | 0.9963 | 0 | 29525 | 0.9955 | 0 | 19475 | 0.9965 | 0 | 8242 | 0.9968 | 0 |
| 2026-11-12 | 53925 | 0.9956 | 0 | 30382 | 0.9954 | 0 | 19953 | 0.996 | 0 | 7857 | 0.9963 | 0 |
| 2026-11-13 | 49842 | 0.4438 | 85 | 27588 | 0.3628 | 82 | 18662 | 0.2941 | 83 | 7503 | 0.7378 | 53 |
| 2026-11-14 | 14594 | 0.9781 | 0 | 7488 | 0.9927 | 0 | 5116 | 0.9916 | 0 | 2083 | 0.8387 | 0 |
| 2026-11-15 | 11847 | 0.997 | 0 | 5938 | 0.997 | 0 | 4051 | 0.9975 | 0 | 1756 | 0.9966 | 0 |
| 2026-11-16 | 59768 | 0.995 | 0 | 32623 | 0.9952 | 0 | 21994 | 0.9954 | 0 | 8813 | 0.9951 | 0 |
| 2026-11-17 | 54284 | 0.9961 | 0 | 29470 | 0.9954 | 0 | 18970 | 0.9959 | 0 | 7697 | 0.9962 | 0 |
| 2026-11-18 | 59356 | 0.3427 | 97 | 32166 | 0.2374 | 99 | 20556 | 0.1785 | 98 | 8356 | 0.6916 | 64 |
| 2026-11-19 | 59684 | 0.1492 | 143 | 30508 | 0.0328 | 139 | 20768 | 0.0404 | 132 | 7652 | 0.0707 | 99 |
| 2026-11-20 | 59274 | 0.1543 | 153 | 29889 | 0.0328 | 143 | 20727 | 0.0426 | 130 | 7897 | 0.0688 | 114 |
| 2026-11-21 | 14893 | 0.9799 | 0 | 7833 | 0.9948 | 0 | 4926 | 0.9951 | 0 | 1913 | 0.8756 | 0 |
| 2026-11-22 | 10913 | 0.9969 | 0 | 5824 | 0.9981 | 0 | 3805 | 0.9971 | 0 | 1658 | 0.9958 | 0 |
| 2026-11-23 | 62211 | 0.9954 | 0 | 32040 | 0.995 | 0 | 21526 | 0.9944 | 0 | 8494 | 0.9956 | 0 |
| 2026-11-24 | 51961 | 0.9957 | 0 | 29705 | 0.9953 | 0 | 19739 | 0.9948 | 0 | 8083 | 0.9968 | 0 |
| 2026-11-25 | 54141 | 0.3807 | 91 | 29413 | 0.284 | 90 | 21085 | 0.2206 | 93 | 8383 | 0.7256 | 64 |
| 2026-11-26 | 9328 | 0.9806 | 0 | 4726 | 0.9937 | 0 | 3128 | 0.9946 | 0 | 1365 | 0.8879 | 0 |
| 2026-11-27 | 25206 | 0.9959 | 0 | 14755 | 0.9962 | 0 | 9982 | 0.9969 | 0 | 4082 | 0.9973 | 0 |
| 2026-11-28 | 13415 | 0.9966 | 0 | 7542 | 0.9966 | 0 | 5151 | 0.9975 | 0 | 2100 | 0.9962 | 0 |
| 2026-11-29 | 10477 | 0.9967 | 0 | 5764 | 0.9962 | 0 | 4000 | 0.9982 | 0 | 1659 | 0.9964 | 0 |
| 2026-11-30 | 63181 | 0.9913 | 9 | 31778 | 0.9893 | 9 | 22419 | 0.9889 | 9 | 10132 | 0.9927 | 9 |

**Sheet: 2 Slow periods**

| Every slow period since November 1, against the saved CPU allowance |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The allowance is rebuilt in "Data db-1 allowance" from our own CPU figures and Amazon's published t3.large rules. Nothing is fitted to the slow periods. |   |   |   |   |   |   |   |   |   |   |
| Slow from | Slow to | Hours | Saved allowance runs out (calculated) | Gap, minutes | User requests | Answered in 2.0 s | db-1 CPU while slow | CPU withheld (steal) | web-1 CPU | What had happened just before |
| 2026-11-13 10:25 | 2026-11-13 18:30 | 8.0833 | 2026-11-13 10:25 | 0 | 62026 | 0.0322 | 0.3017 | 0.6466 | 0.2805 | Release 4.18, three days earlier |
| 2026-11-14 03:00 | 2026-11-14 06:05 | 3.0833 | 2026-11-14 03:00 | 0 | 1342 | 0.4903 | 0.3105 | 0.6619 | 0.1205 | Nothing. Postgres had been restarted 9 hours earlier |
| 2026-11-18 09:35 | 2026-11-18 19:00 | 9.4167 | 2026-11-18 09:35 | 0 | 84658 | 0.0234 | 0.3014 | 0.6601 | 0.3007 | Release 4.18.1, the night before |
| 2026-11-19 02:50 | 2026-11-19 18:50 | 16 | 2026-11-19 02:50 | 0 | 110186 | 0.0254 | 0.3033 | 0.6762 | 0.2569 | Nothing. Night rollup |
| 2026-11-20 02:55 | 2026-11-20 18:40 | 15.75 | 2026-11-20 02:55 | 0 | 108648 | 0.0218 | 0.3013 | 0.6777 | 0.2551 | Workers raised 8 to 12 at 8 pm the evening before |
| 2026-11-21 02:55 | 2026-11-21 05:40 | 2.75 | 2026-11-21 02:55 | 0 | 1001 | 0.4725 | 0.3194 | 0.6599 | 0.1214 | Nothing. Night rollup |
| 2026-11-25 09:50 | 2026-11-25 18:40 | 8.8333 | 2026-11-25 09:55 | 5 | 75340 | 0.0306 | 0.3026 | 0.6595 | 0.2888 | No release that week |
| 2026-11-26 03:00 | 2026-11-26 05:35 | 2.5833 | 2026-11-26 03:00 | 0 | 680 | 0.4971 | 0.3117 | 0.6578 | 0.1201 | Nothing. Night rollup |
| 2026-12-02 14:50 | 2026-12-02 19:05 | 4.25 | 2026-12-02 14:55 | 5 | 29791 | 0.0882 | 0.304 | 0.6024 | 0.2607 | No release since Nov 17. web-1 rebooted Nov 30 |
| 2026-12-03 02:50 | 2026-12-03 18:50 | 16 | 2026-12-03 02:50 | 0 | 119430 | 0.0178 | 0.3016 | 0.6748 | 0.2633 | Nothing. Night rollup |
| 2026-12-04 02:50 | 2026-12-04 18:50 | 16 | 2026-12-04 02:55 | 5 | 115629 | 0.0211 | 0.3035 | 0.6769 | 0.2662 | Release 4.18.2 at 10:10 pm, after two days of slowness |
| 2026-12-05 02:55 | 2026-12-05 06:15 | 3.3333 | 2026-12-05 02:55 | 0 | 1649 | 0.4397 | 0.309 | 0.668 | 0.1263 | Nothing. Night rollup |
| All twelve |   | 106.083 |   | 5 | 710380 | 0.0293 |   |   |   |   |
| of which November |   | 66.5 |   |   | 443881 | 0.0291 |   |   |   |   |
| - Slow = samples where Amazon withheld more than 10% of the CPU (db\_steal &gt; 10). Gaps under 30 minutes are joined. Those samples and poor answers are the same thing: outside them, 99.6% of user requests were answered in 2 s. |   |   |   |   |   |   |   |   |   |   |
| - The test works both ways. The allowance ran out twelve times and we were slow twelve times, never more than five minutes apart. It did not run out on any day that was fast. |   |   |   |   |   |   |   |   |   |   |
| - Why Mondays are fine: the weekend uses less than the machine earns, so the saved allowance refills. Why it gets worse through the week: each weekday uses about 1,030 and earns 864. Why 3 am: the 2 am rollup runs at about 85% CPU and uses up what is left. |   |   |   |   |   |   |   |   |   |   |
| - Slow periods end about 6:30 to 7 pm because demand drops under 30%. That is what "fixed" it on Nov 13. Postgres was restarted at 6:01 pm, CPU was still being withheld until 6:30, and it was slow again at 3:00 am. |   |   |   |   |   |   |   |   |   |   |
| - A check anyone can make in two minutes: AWS console, db-1, Monitoring, "CPU credit balance", Nov 13. It should reach zero at about 10:25 am and stay there until about 6:30 pm. If it does not, this explanation is wrong. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Theories tested**

| Each explanation, and what the logs say |   |   |   |
|---|---|---|---|
| Figures are measured unless marked. |   |   |   |
| Explanation | Who | Evidence | Verdict |
| Release 4.18 made it slow. Roll back. | Andre | (1) The same traffic costs db-1 the same before and after: see the comparison below, 10.0% of CPU per request a second both times. (2) The saved allowance fell from 864 to 384 between Nov 4 and Nov 6, under 4.17.3. (3) Slow again Nov 25 with no release. (4) The new holds query is under 1% of … | Wrong on slowness. Right that 4.18 broke something: see sheet 4 |
| Not enough web workers | Benjamin | 8 workers on Nov 19: 2.5% of user requests answered in 2 s. 12 workers on Nov 20: 2.2%. Workers look busy because they are all waiting on the database. Queries running on db-1 went from 8 to 12 to match; the CPU allowed stayed at 30%. | Wrong |
| web-1 is too small | Benjamin | web-1 averaged 25% CPU across the slow periods and never passed 52% in six weeks. It reached 75% in the October test without trouble. It did run out of memory on Nov 30, but that is the leak: 16 GB would only put the crash off. | Wrong |
| The Nov 13 Postgres restart cleared it | Benjamin, Andre | CPU was withheld for 29 more minutes after the restart and again from 3:00 am. On Nov 18, 19 and 20 it cleared at the same time of evening with no restart. | Coincidence |
| db-1 has plenty of room: it is only at 30% | Samir, dashboard | 30% is this machine's ceiling once its saved allowance is gone. While slow, it sat at 30.0% for hours and Amazon withheld a further 60 to 70% of the CPU. | Wrong. 30% is the symptom |
| October load test: no changes needed | Samir | The measurements are good and I use them. The conclusion is not safe: six ten-minute stages used about 78 credits out of a full 864, so the limit never showed. Boards were at 60 seconds. At the stage 4 level (76%) the allowance would have gone in about 16 hours. | Good test, wrong conclusion |
| Night rollup | Amber's suggestion | It takes db-1 to about 85% CPU for about 85 minutes, which adds about 110 credits a night. It decides the hour we fail (3 am) but it ran at the same length in October with no trouble. Stopping it would have saved November (calculated) but not December: we would run out again on Dec 9. | Contributes, not the cause |
| Display boards, 60 s to 15 s on Nov 3 | This analysis | Board refreshes went from 75,000 to 299,000 a day at 2:16 pm on Nov 3 and stayed there. Each costs 100 ms of CPU. db-1 went from using about 660 credits each weekday to about 1,030. It earns 864. Run November again with only the timer changed (calculated): at 30 s or 60 s the allowance never falls … | This is the cause, together with the machine's CPU limit |
| Comparison: normal Mondays |   |   |   |
| Monday | Release / board timer | Measured | db-1 CPU, day average |
| 2026-10-26 | 4.17.2 / 60 s | 123,374 user requests, 74,787 board refreshes | 0.2061 |
| 2026-11-02 | 4.17.3 / 60 s | 123,123 user requests, 74,782 board refreshes | 0.2057 |
| 2026-11-09 | 4.17.3 / 15 s | 120,306 user requests, 298,610 board refreshes | 0.3322 |
| 2026-11-16 | 4.18 / 15 s | 124,507 user requests, 298,623 board refreshes | 0.3364 |
| 2026-11-23 | 4.18.1 / 15 s | 125,498 user requests, 298,636 board refreshes | 0.3378 |
| What one unit of traffic costs db-1 (fit on 5-minute samples that were not slow, night rollup left out) |   |   |   |
| Period | Samples | Finding | Fixed cost plus boards |
| To Nov 2 (60 s boards) | 2,124 | 10.0% of CPU for each user request per second | 6.3% |
| Nov 4 to 9 (15 s, before 4.18) | 1,584 | 10.0% of CPU for each user request per second | 19.3% |
| Nov 11 to Dec 6 (15 s, on 4.18) | 5,653 | 10.0% of CPU for each user request per second | 19.3% |
| All samples | 9,889 | CPU % = 2.0 + 10.0 x user requests/s + 5.0 x board refreshes/s. Typical error 0.3 points; explains 99.9% of the variation. |   |

**Sheet: 4 Crash on Nov 30**

| web-1 ran out of memory because 4.18 leaks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Separate fault. The database had over half its allowance in hand at the time. |   |   |   |   |   |   |   |
| Day | Memory, start (MB) | Memory, end (MB) | Change (MB) | User requests | KB per user request | Release / restart | Note |
| 2026-11-06 | 3013 | 3012 | -1 | 101315 | -0.0101 |   |   |
| 2026-11-07 | 3013 | 3010 | -3 | 29907 | -0.1027 |   |   |
| 2026-11-08 | 3010 | 3010 | 0 | 21222 | 0 |   |   |
| 2026-11-09 | 3011 | 3009 | -2 | 120306 | -0.017 |   |   |
| 2026-11-10 | 3009 | 2936 | -73 | 111532 |   | 4.18, 10:15 pm |   |
| 2026-11-11 | 2936 | 3542 | 606 | 109781 | 5.6526 |   |   |
| 2026-11-12 | 3541 | 4143 | 602 | 113325 | 5.4396 |   |   |
| 2026-11-13 | 4144 | 4691 | 547 | 104564 | 5.3568 |   |   |
| 2026-11-14 | 4689 | 4847 | 158 | 29564 | 5.4726 |   |   |
| 2026-11-15 | 4847 | 4971 | 124 | 23828 | 5.3289 |   |   |
| 2026-11-16 | 4971 | 5614 | 643 | 124507 | 5.2883 |   |   |
| 2026-11-17 | 5614 | 2924 | -2690 | 111573 |   | 4.18.1, 10:05 pm |   |
| 2026-11-18 | 2924 | 3538 | 614 | 121599 | 5.1706 |   |   |
| 2026-11-19 | 3539 | 4139 | 600 | 119666 | 5.1343 |   | Four workers added live. The old eight kept their memory |
| 2026-11-20 | 4139 | 4727 | 588 | 118848 | 5.0662 |   |   |
| 2026-11-21 | 4728 | 4868 | 140 | 29835 | 4.8051 |   |   |
| 2026-11-22 | 4867 | 4970 | 103 | 22429 | 4.7025 |   |   |
| 2026-11-23 | 4969 | 5624 | 655 | 125498 | 5.3445 |   |   |
| 2026-11-24 | 5625 | 6180 | 555 | 110548 | 5.1409 |   | No release this week (Thanksgiving), so no reset |
| 2026-11-25 | 6180 | 6777 | 597 | 114115 | 5.3571 |   |   |
| 2026-11-26 | 6777 | 6851 | 74 | 18745 | 4.0425 |   |   |
| 2026-11-27 | 6852 | 7151 | 299 | 54576 | 5.6101 |   |   |
| 2026-11-28 | 7150 | 7288 | 138 | 28506 | 4.9573 |   |   |
| 2026-11-29 | 7288 | 7405 | 117 | 22120 | 5.4163 |   |   |
| 2026-11-30 | 7405 | 3274 | -4131 | 128889 |   | Rebooted 11:19 am | 7,661 of 7,940 MB at 10:35 am, then killed |
| 2026-12-01 | 3275 | 3889 | 614 | 119723 | 5.2516 |   |   |
| 2026-12-02 | 3890 | 4517 | 627 | 123066 | 5.2171 |   |   |
| 2026-12-03 | 4517 | 2920 | -1597 | 129583 |   | 4.18.2, 10:10 pm |   |
| 2026-12-04 | 2920 | 3574 | 654 | 126075 | 5.3119 |   |   |
| 2026-12-05 | 3575 | 3737 | 162 | 33698 | 4.9228 |   |   |
| 2026-12-06 | 3738 | 3850 | 112 | 24354 | 4.7092 |   |   |
| Reading it |   |   |   |   |   |   |   |
| - Before 4.18 memory sat between 2,921 and 3,021 MB for two weeks. From the night 4.18 went in it has grown by 5.2 KB for every user request, about 600 MB on a working day. Board refreshes add nothing. |   |   |   |   |   |   |   |
| - Every release restarts the web app and resets it. That hid the leak on Nov 17. With no release in Thanksgiving week it ran 12 and a half days and about 940,000 user requests, and crashed at 10:35 am. |   |   |   |   |   |   |   |
| - The memory alert fired at 8:45 am, two hours before. It was muted, like everything since 12:25 pm on Nov 18. |   |   |   |   |   |   |   |
| - The kernel log agrees: "Out of memory: Killed process 2217 (gunicorn)", workers holding about 5 GB against a few hundred MB fresh. |   |   |   |   |   |   |   |
| When it would crash again if nothing is done |   |   |   |   |   |   |   |
| Case | Memory at start | Crash level (MB) | KB per request | User requests left |   | Falls on | Then again after a reboot |
| No restart at all | 3850 | 7661 | 5.3115 | 734721 |   | Mon Dec 14, about 9:20 am | Mon Dec 21, about 7:45 am |
| 4.18.3 goes out Dec 10 | 2915 | 7661 | 5.3115 | 914980 |   | Fri Dec 18, about 10:45 am | Thu Dec 24, about 11:15 am |
| Dates come from Jerry's forecasts at 38.1 user requests an appointment. The freeze (Dec 11 to Jan 4) takes away the releases that have been resetting it. |   |   |   |   |   |   |   |
| Stopgap: have gunicorn replace each worker after 20,000 requests (max\_requests = 20000, max\_requests\_jitter = 2000) |   |   |   |   |   |   |   |
| Workers |   | 12 |   |   |   |   |   |
| Requests before a worker is replaced (most) |   | 22000 |   |   |   |   |   |
| KB leaked per user request |   | 5.3 |   |   |   |   |   |
| Share of requests that are from users on Dec 21 |   | 0.5158 |   |   |   |   |   |
| Memory with fresh workers (MB) |   | 2915 |   |   |   |   |   |
| Expected highest memory (MB) |   | 3619.8 |   |   |   |   |   |
| Highest even if every request leaked (MB) |   | 4281.41 |   |   |   |   |   |
| Share of 7,940 MB in that case |   | 0.5392 |   |   |   |   |   |
| Workers are replaced one at a time after finishing what they are doing, so there are no errors. The nightly 3:30 am restart on the Fix list would also work, but it costs 40 to 60 seconds of errors every night in Tradeport's and Camp Creek's Service Hours. The leak itself still needs finding (item … |   |   |   |   |   |   |   |

**Sheet: 5 Dec 21 capacity**

| Monday, December 21: will db-1 keep up in the busiest hour? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = input, change it and everything below follows. |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |
| Fixed cost of db-1 (CPU %) | 2 | Fit, sheet 3 |   |   |   |   |
| CPU % per user request a second | 10 | Fit, sheet 3. The October test gives the same: 10.0 |   |   |   |   |
| CPU % per board refresh a second, today | 5 | Fit, sheet 3. Equals 100 ms a call on 2 vCPUs |   |   |   |   |
| CPU % per board refresh a second, with the index | 1.75 | Andre's staging result, 100 ms to 35 ms |   |   |   |   |
| Boards today | 52 | Schedule B-1: 21 + 13 + 10 + 8 |   |   |   |   |
| Extra boards from Dec 14 | 24 | Tradeport 16, Halcyon 8 |   |   |   |   |
| Boards on Dec 21 | 76 |   |   |   |   |   |
| Forecast appointments, Dec 21 | 6120 | Jerry's sheet, all four customers |   |   |   |   |
| User requests per appointment | 38.1 | Measured on fast days, Oct 26 to Nov 12 |   |   |   |   |
| User requests, Dec 21 | 233172 |   |   |   |   |   |
| Share of the day in its busiest hour | 0.1006 | Highest clean weekday on record (Oct 26) |   |   |   |   |
| User requests per second, busiest hour | 6.5159 | Busiest hour so far: 3.7 (Nov 30) |   |   |   |   |
| CPU level where answers pass 2 s | 81 | October test: 81% gave 1.94 s at the 95th percentile, 92% gave 3.69 s |   |   |   |   |
| Options (all need the CPU limit lifted first, or we run at 30% whatever else we do) |   |   |   |   |   |   |
| Option | Board timer (s) | Index? | CPUs, against today | Busiest-hour CPU % | Room over forecast before 2 s | Verdict |
| Today's settings | 15 | No | 1 | 92.492 | -0.1764 | Fails |
| 60 s boards, no index | 60 | No | 1 | 73.492 | 0.1152 | Fits, but breaks Tradeport's 30 s promise |
| 30 s boards, no index | 30 | No | 1 | 79.8253 | 0.018 | On the line: no room |
| 15 s boards + index | 15 | Yes | 1 | 76.0253 | 0.0763 | Fits, thin |
| 30 s boards + index   (the plan) | 30 | Yes | 1 | 71.592 | 0.1444 | Fits |
| The plan on m6i.xlarge (the reserve) | 30 | Yes | 2 | 35.796 | 1.3875 | Fits easily. \$79 a month |
| m6i.large has the same 2 vCPUs, so on it each line above reads the same as today's machine with the limit lifted. Any speed gain from its newer processor is not counted. |   |   |   |   |   |   |
| Does the formula match the October load test? (52 boards at 60 s) |   |   |   |   |   |   |
| Stage | User requests/s | CPU measured % | CPU by formula % | Difference | 95th percentile, s |   |
| 1 | 2 | 26 | 26.3333 | 0.3333 | 1 |   |
| 2 | 4 | 47 | 46.3333 | -0.6667 | 1.09 |   |
| 3 | 6 | 66 | 66.3333 | 0.3333 | 1.33 |   |
| 4 | 7 | 76 | 76.3333 | 0.3333 | 1.73 |   |
| 5 | 7.5 | 81 | 81.3333 | 0.3333 | 1.94 |   |
| 6 | 8.5 | 92 | 91.3333 | -0.6667 | 3.69 |   |
| web-1 in the same hour |   |   |   |   |   |   |
| CPU % = 6.0 + 7.5 x user requests/s + 1.5 x boards/s | 58.9549 | It reached 75% in October without trouble |   |   |   |   |
| What "unlimited" costs |   |   |   |   |   |   |
| Amazon's charge per vCPU-hour over the allowance (\$) | 0.05 | List price from memory for t3 Linux. Benjamin to confirm on the AWS price page |   |   |   |   |
| Credits over the allowance, Dec 7 to 31, if nothing else is changed | 7835 | Calculated day by day, sheet 6 |   |   |   |   |
| Cost in that worst case (\$) | 6.5292 |   |   |   |   |   |
| Cost with the plan in place (\$) | 0 | The allowance never runs out on forecast traffic |   |   |   |   |

**Sheet: 6 December day by day**

| Jerry's forecast run through the same allowance rules |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assumes the CPU limit stays ON, to show what each step buys. Start: 351 credits at midnight Sunday. Hours and lowest allowance are calculated every five minutes; columns D to F are live day-level checks. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | CPU wanted, today's settings |   |   | Today's settings |   | 30 s boards only, from noon Dec 7 |   | 30 s boards + index from Dec 10 |   |   |
| Day | Appointments | Boards | Average CPU % | Credits wanted | Credits earned | Hours slow | Lowest allowance | Hours slow | Lowest allowance | Hours slow | Lowest allowance | Busiest-hour CPU %, with both |
| 2026-12-07 | 3590 | 52 | 35.1642 | 1012.73 | 864 | 0 | 168.788 | 0 | 232.137 | 0 | 232.137 | 43.2555 |
| 2026-12-08 | 3210 | 52 | 37.3635 | 1076.07 | 864 | 4 | 0 | 0 | 262.912 | 0 | 262.912 | 39.2097 |
| 2026-12-09 | 3270 | 52 | 37.6281 | 1083.69 | 864 | 10.9167 | 0 | 0 | 293.898 | 0 | 293.898 | 39.8485 |
| 2026-12-10 | 3270 | 52 | 37.6281 | 1083.69 | 864 | 10.9167 | 0 | 0 | 323.808 | 0 | 378.959 | 39.8485 |
| 2026-12-11 | 3070 | 52 | 36.7462 | 1058.29 | 864 | 10.5833 | 0 | 0 | 375.421 | 0 | 571.652 | 37.7191 |
| 2026-12-12 | 1000 | 52 | 27.6181 | 795.4 | 864 | 0.5 | 0 | 0 | 446.649 | 0 | 794.789 | 15.6802 |
| 2026-12-13 | 750 | 52 | 22.6406 | 652.05 | 864 | 0 | 139.174 | 0 | 799.89 | 0 | 864 | 13.0185 |
| 2026-12-14 | 4480 | 76 | 47.0889 | 1356.16 | 864 | 9.1667 | 0 | 0 | 607.216 | 0 | 716.927 | 54.1311 |
| 2026-12-15 | 4300 | 76 | 50.1701 | 1444.9 | 864 | 22.25 | 0 | 0 | 388.863 | 0 | 717.378 | 52.2147 |
| 2026-12-16 | 4360 | 76 | 50.4347 | 1452.52 | 864 | 22.25 | 0 | 0 | 165.778 | 0 | 710.806 | 52.8535 |
| 2026-12-17 | 4420 | 76 | 50.6993 | 1460.14 | 864 | 22.9167 | 0 | 4.0833 | 0 | 0 | 704.216 | 53.4923 |
| 2026-12-18 | 4180 | 76 | 49.641 | 1429.66 | 864 | 22.0833 | 0 | 9.6667 | 0 | 0 | 730.469 | 50.9371 |
| 2026-12-19 | 1610 | 76 | 38.308 | 1103.27 | 864 | 15.9167 | 0 | 0 | 6.7252 | 0 | 792.743 | 23.5747 |
| 2026-12-20 | 1320 | 76 | 33.1542 | 954.84 | 864 | 11.1667 | 0 | 0 | 185.341 | 0 | 864 | 20.4872 |
| 2026-12-21 | 6120 | 76 | 54.3208 | 1564.44 | 864 | 20.75 | 0 | 0 | 82.2145 | 0 | 550.909 | 71.592 |
| 2026-12-22 | 6000 | 76 | 57.6667 | 1660.8 | 864 | 24 | 0 | 9.9167 | 0 | 0 | 354.009 | 70.3143 |
| 2026-12-23 | 5590 | 76 | 55.8587 | 1608.73 | 864 | 24 | 0 | 11.75 | 0 | 0 | 206.283 | 65.9491 |
| 2026-12-24 | 2690 | 76 | 43.0705 | 1240.43 | 864 | 20.75 | 0 | 5.75 | 0 | 0 | 285.701 | 35.0733 |
| 2026-12-25 | 300 | 76 | 32.5312 | 936.9 | 864 | 1.4167 | 0 | 0 | 30.1527 | 0 | 517.683 | 9.6274 |
| 2026-12-26 | 940 | 76 | 35.3535 | 1018.18 | 864 | 12.1667 | 0 | 0 | 320.282 | 0 | 793.607 | 16.4414 |
| 2026-12-27 | 810 | 76 | 30.9052 | 890.07 | 864 | 7.25 | 0 | 0 | 582.174 | 0 | 864 | 15.0573 |
| 2026-12-28 | 3370 | 76 | 42.1941 | 1215.19 | 864 | 17.9167 | 0 | 0 | 723.537 | 0 | 817.326 | 42.3132 |
| 2026-12-29 | 3070 | 76 | 44.7462 | 1288.69 | 864 | 21.75 | 0 | 0 | 659.106 | 0 | 790.988 | 39.1191 |
| 2026-12-30 | 2910 | 76 | 44.0406 | 1268.37 | 864 | 21.5833 | 0 | 0 | 617.129 | 0 | 791.188 | 37.4156 |
| 2026-12-31 | 1810 | 76 | 39.1899 | 1128.67 | 864 | 16.75 | 0 | 0 | 639.628 | 0 | 792.561 | 25.7041 |
| Total | 76440 |   |   |   |   | 351 |   | 41.1667 |   | 0 |   |   |
| - This week: today's settings run out about 2:35 pm on Tuesday the 8th. With traffic 10% over forecast it is about 11 am Tuesday; 5% under, about 5 pm Tuesday; 10% under, about 9 am Wednesday. Run over November the same method is up to an hour or so late on long days, so treat these as the latest … |   |   |   |   |   |   |   |   |   |   |   |   |
| - Thirty-second boards alone get us through this week and next Wednesday, then we are slow again on Dec 17 and 18 and on Dec 22 to 24. |   |   |   |   |   |   |   |   |   |   |   |   |
| - With the index as well, the allowance lasts to the New Year on forecast traffic, but only 206 credits are left on Dec 23. If traffic is 10% over forecast, it runs out that afternoon. That is why the limit should be lifted too. |   |   |   |   |   |   |   |   |   |   |   |   |
| - The rollup may run longer on nights after very big days. That is not in these figures and is one more reason to lift the limit. |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: 6a December credits**

| What December already costs us |   |   |   |   |   |
|---|---|---|---|---|---|
| Dec 1 to 6 measured. The rest assumes no more slow periods, 99.6% answered in 2 s, and Jerry's forecasts. |   |   |   |   |   |
|   | Tradeport Cargo Services | Halcyon Air Freight | Dogwood Ground Handling | Camp Creek Cold Chain | All four |
| Monthly fee | 5400 | 3850 | 2700 | 2150 | 14100 |
| Service Hours intervals in December | 8928 | 6324 | 6324 | 6696 |   |
| Unavailable intervals, Dec 1 to 6 | 349 | 333 | 308 | 264 |   |
| Availability if there are no more | 0.9609 | 0.9473 | 0.9513 | 0.9606 |   |
| Eligible Requests, Dec 1 to 6 | 270225 | 144337 | 97394 | 39194 |   |
| Answered in 2.0 s, Dec 1 to 6 | 149274 | 72707 | 47711 | 21791 |   |
| Forecast appointments, Dec 7 to 31 | 35080 | 20550 | 13610 | 7200 |   |
| Requests per appointment in Service Hours | 41.2 | 37 | 35.2 | 27.9 |   |
| Answered in 2.0 s for the month | 0.9261 | 0.9175 | 0.9105 | 0.9242 |   |
| Credit, availability | 0.1 | 0.1 | 0.1 | 0.1 |   |
| Credit, response time | 0.05 | 0.05 | 0.05 | 0.05 |   |
| Owed for December even if it is never slow again | 810 | 577.5 | 405 | 322.5 | 2115 |
| Most we could owe for December (25%) | 1350 | 962.5 | 675 | 537.5 | 3525 |

**Sheet: 7 Fix list**

| Every suggestion, with a yes or no |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hours and prices from the Fix list tab. Items A to C are not on it. |   |   |   |   |   |   |
| # | Change | Decision | Benjamin h | Andre h | Hosting \$/month | Why |
| A | db-1 CPU credits from "standard" to "unlimited" | Yes, today | 0.5 | 0 | 0 | Takes the 30% ceiling off. A setting on the running machine: no restart, no downtime. Costs cents (sheet 5). The time includes changing cpu\_credits in the Terraform file, or the next apply will put it back. My estimate of hours. |
| B | gunicorn max\_requests = 20000, jitter 2000 | Yes, Wed night | 0.5 | 0 | 0 | Stops the memory leak from reaching a crash, with no errors to users (sheet 4). My estimate of hours. |
| C | New alert rules (sheet 8) | Yes, by Friday | 3 | 0 | 0 | Includes making the collector count user requests by customer. My estimate of hours. |
| 8 | Display boards to a 30 second refresh | Yes, today | 0 | 0 | 0 | Amber, 15 minutes. Meets Amendment 2 exactly. Halves what the boards cost. |
| 6 | Index for the display board query | Yes, Wed night | 0 | 3 | 0 | Needed for the 21st: without it the busiest hour is 80% CPU, right at the edge. With it, 72%. |
| 1 | Roll back to 4.17.3 | No | 0 | 0 | 0 | Does not touch the slowness. Takes away the customs hold screen, which is part of Tradeport's contract. |
| 2 | Web workers 12 to 20 | No | 0 | 0 | 0 | 8 to 12 did nothing. Workers wait on the database. |
| 3 | web-1 up to m6i.xlarge | No | 0 | 0 | 0 | \$70 is over the limit, and web-1 has CPU to spare. It would only delay the memory crash. |
| 4 | db-1 to m6i.large | January. Fallback for Wed night | 0 | 0 | 0 | Samir is right that this cures the 30% ceiling, and it answers Benjamin's question: same 2 vCPUs and 8 GB, but no allowance to run out. Item A does the same now for no downtime and 3.5 fewer hours. If A cannot be switched on, do this at 12:15 am Thursday: 4 h Benjamin, \$9, about 20 minutes down. |
| 5 | db-1 to m6i.xlarge | Reserve | 0 | 0 | 0 | Twice the CPU for \$79, over the \$50 limit. Not needed on the forecast. Worth having agreed in advance in case the forecast grows (see sheet 7a). |
| 7 | Display boards back to 60 seconds | No | 0 | 0 | 0 | Breaks Amendment 2: Tradeport's boards must refresh at least every 30 seconds. One setting covers every site. |
| 9 | Stop the nightly rollup until January | No | 0 | 0 | 0 | Not needed once the limit is off. Would delay December invoices a week. |
| 10 | Find and fix the memory leak | January | 0 | 0 | 0 | 20 hours; Andre has 8. Item B holds it until then. Start from what 4.18 changed: session handling and 28 library updates. |
| 11 | Restart the web app nightly at 3:30 am | Spare for B | 0 | 0 | 0 | Works, but up to a minute of errors every night. Use only if B does not hold memory down. |
| 12 | Read replica | No | 0 | 0 | 0 | 14 hours and \$61. More than we have of either. |
| 13 | Cache board responses for 10 seconds | Later, if at all | 0 | 0 | 0 | 10 hours; Andre has 8. The index gets most of the gain. |
|   | Total for the plan |   | 4 | 3 | 0 |   |
|   | Limit before the freeze |   | 5 | 8 | 50 | From the Fix list tab |
|   | Left over |   | 1 | 5 | 50 | If the fallback (item 4) is needed, Benjamin does A, B and 4 (5.0 h) and Andre takes the alert rules (3 + 3 = 6 h of 8). |

**Sheet: 7a Who does what**

| Steps, with the check for each and the way back |   |   |   |   |
|---|---|---|---|---|
| No downtime in the plan. Release 4.18.3, already scheduled, restarts the web app for under a minute. Only the reserve would need a window. |   |   |   |   |
| When | Who | What | Check | Way back |
| Mon Dec 7, today | Benjamin | Switch db-1 to unlimited CPU credits. AWS console: db-1, Actions, Instance settings, Change credit specification. Then make the same change in Terraform. | Console shows "unlimited". Look at "CPU credit balance" for Nov 13: zero from about 10:25 am to 6:30 pm. | Same menu, back to standard |
| Mon Dec 7, today | Jerry, Amber | Jerry rings Olga first: boards go to 30 seconds, as her contract says. Amber sets Admin &gt; Site settings &gt; Display boards to 30. | Board requests fall to about 520 every five minutes for all sites. Today 1,040. | Set it back |
| Mon Dec 7, today | Benjamin | Un-mute ProbeDown and AppMemHigh. Leave the other five muted until the new set is in. | A test page reaches the phone | Mute |
| Wed Dec 9, 9:00 am | Cynthia | Meeting: the decisions in the memo |   |   |
| Wed Dec 9, 9:00 pm | Andre | Build the board index live (CREATE INDEX CONCURRENTLY). Finish before the 11:30 pm snapshot. | Average time for the board query near 35 ms, from pg\_stat\_statements before and after. db-1 CPU overnight falls from about 12% to 7%. | Drop the index |
| Wed Dec 9, 11:15 pm | Benjamin | Set gunicorn max\_requests 20000 and jitter 2000, graceful reload | Through Thursday, workers get new process numbers and memory levels off under 4,400 MB | Remove the two settings, reload |
| Thu Dec 10, by noon | Jerry | Send the four customers their November figures and credits. Contract deadline is Mon Dec 14. | Figures match sheet 1. No dashboard attached. |   |
| Thu Dec 10, 10:00 pm | Samir | Repeat the October test: 10 minutes each at 6, 7 and 7.5 requests a second. Warn Tradeport's night desk. | Pass: at 7 a second, 95% answered in under 2.0 s and db-1 at 80% CPU or less | Stop the test |
| Thu Dec 10, 11:15 pm | Andre | Release 4.18.3. Planned for 10:00 pm, but its restart belongs after 11:00 pm under our own rule. | Smoke checks, no new errors | Previous release |
| Fri Dec 11, before 6:00 pm | Benjamin | New alert rules on, old ones off | Each rule tested once by lowering its threshold | Old file |
| Fri Dec 11 | Jerry | Written notice to Tradeport of a possible window, Sat Dec 19, 11:30 pm to 1:30 am. Five business days' notice keeps it out of the figures. |   |   |
| Fri Dec 18, noon | Cynthia, Benjamin | Use the reserve? Yes if the Dec 21 to 23 forecast has gone up by more than 10%, or if the busiest hour this week went over 62% CPU (the plan expects 54%). |   |   |
| Sat Dec 19, 11:45 pm | Benjamin | Only if yes: db-1 to m6i.xlarge, about 20 minutes down, 4 hours' work. Emergency change inside the freeze. | Site up, CPU about half | Same steps, back to t3.large |
| Mon Dec 21 to Wed Dec 23 | Benjamin, Andre | Watch db-1 CPU, share answered in 2 s, web-1 memory at 9, 11 and 3 | CPU under 81%, memory under 4,400 MB | If CPU holds over 81%: boards are the thing to slow, with Olga's agreement |
| January | Andre, Benjamin | Find the leak (20 h). Move db-1 to a machine without a CPU allowance. Make /healthz touch the database. Put steal and credit balance on the dashboard. |   |   |

**Sheet: 8 Alert rules**

| Six rules to replace the seven we have |   |   |   |   |   |
|---|---|---|---|---|---|
| Page = SMS any hour. Message = post in #ops, dealt with the same day. One notice per event, cleared after an hour of good readings. |   |   |   |   |   |
| Rule | How | Goes off when | Expression (same style as alert\_rules.yml) | November: how often | Why this one |
| CustomersSlow | Page | For any one customer, under 85% of user requests were answered properly in 2 s over 10 minutes (at least 20 requests) | min by (tenant) (user\_ok\_le\_2s / user\_requests) &lt; 0.85 over 10m and user\_requests &gt;= 20<br>user\_ok\_le\_2s leaves out 5xx and 499. route\_class = user only | 9: all eight slow periods and the crash. No false alarms | It measures what the contract measures |
| SiteDown | Page | The outside probe gets no answer for 2 minutes | probe\_success == 0   for: 2m   (today's ProbeDown, kept) | 1: the crash | Catches a dead web-1 or nginx at any hour |
| WebMemory | Message, then page | Message at 75% of memory, page at 90%, for 15 minutes | app\_mem\_used\_mb / app\_mem\_total\_mb &gt; 0.75 (message), &gt; 0.90 (page)   for: 15m | 2 messages, 1 page | Days of warning before a crash |
| DBAllowanceLow | Message | db-1's saved CPU allowance is under 200 credits (clears above 300), or Amazon is withholding CPU | CPUCreditBalance &lt; 200   or   db\_steal &gt; 10 for: 10m<br>CPUCreditBalance has to be pulled from AWS CloudWatch | 3: each 25 to 30 hours before a slow spell | A day's warning. After the switch to unlimited it means "we are about to pay extra, look why" |
| DBBusy | Page | db-1 over 80% CPU for 15 minutes between 4 am and 11 pm | db\_user + db\_system &gt; 80   for: 15m   hours: 04:00-23:00 | 0 | The real limit from the October test. For Dec 21 to 23. Leaves out the 2 am rollup |
| DiskFilling | Message | db-1 data disk over 90% | db\_disk\_pct &gt; 90   for: 1h | 0 | Disk moves between 78% and 81% every week and is cleared on Sundays. 80% was never news |
| The seven rules we have now, over November |   |   |   |   |   |
| Rule | Fired | What it was telling us |   | Reached the phone | Decision |
| AppHighCPU &gt; 35% | 47 | web-1 busy on a working morning. Normal |   | 21 | Drop |
| DBHighCPU &gt; 80% | 19 | The 2 am rollup, 2:10 am every time |   | 11 | Replace with DBBusy |
| DBDiskHigh &gt; 80% | 8 | The weekly rise before Sunday's clean-up |   | 6 | Raise to 90% |
| AppMemHigh &gt; 95% | 1 | Real: 8:45 am on Nov 30, two hours before the crash. Muted |   | 0 | Earlier: 75% and 90% |
| ProbeDown | 1 | Real: the crash. Muted |   | 0 | Keep |
| ErrorRate &gt; 2% | 0 | Cannot see slowness. Users who give up are not 5xx, and boards are three quarters of the count |   | 0 | Replace with CustomersSlow |
| ProbeSlow &gt; 2 s | 0 | /healthz never touches the database, so it stays fast when nobody can work |   | 0 | Drop until /healthz does |
| Total | 76 |   |   | 38 |   |
| So 76 alerts fired in November but 38 reached Benjamin's phone. From 12:25 pm on Nov 18 every alert was muted, and all were still muted on Dec 5. Replaying the old rules on the metrics gives the same 75 host alerts at the same times as alert\_history.csv, which is how I know the replay method and … |   |   |   |   |   |

… (5 more sheets in the original file: 8a Alert replay, 9 Dashboard, 10 Database queries, Data db-1 allowance, Data SLA intervals)
