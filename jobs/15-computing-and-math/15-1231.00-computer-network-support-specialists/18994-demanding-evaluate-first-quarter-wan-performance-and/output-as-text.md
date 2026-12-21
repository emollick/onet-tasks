# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corriente\_WAN\_Q1\_2026\_memo.docx

[Open the file](output/Corriente_WAN_Q1_2026_memo.docx) · Word document, 95 KB

**To:** Richard Esposito, COO **From:** Kavita Daniels, Director of IT **Date:** April 14, 2026

**Approve two purchases this week: \$1,840 a month and \$3,150 one time, before taxes.** That is \$60 a month under the \$1,900 limit, and \$69,390 over the three-year terms. Do not sign Westline's order form as it is printed. The Westline quote runs out Friday, April 17, at 5:00 p.m.

| **Paper**                                                                  | **What to do**                                                              | **Cost**                               | **If we do nothing**                                                                                           |
|----------------------------------------------------------------------------|-----------------------------------------------------------------------------|----------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Westline quote Q-88213, **item B2 only**: Dallas line from 200 to 500 Mbps | **Sign, but only after** clause 4.3 is struck out and both sides initial it | \$1,150 a month, \$750 once, 36 months | If we lose the Vernon data room, Dallas fails in the morning rush.                                             |
| Highpoint HP-2608: microwave link from the Vernon roof                     | **Sign**                                                                    | \$690 a month, \$2,400 once, 36 months | One cut cable can stop every site again. On February 19 it did, for 3 hours 36 minutes.                        |
| Westline quote Q-88213 **as printed**, including the \$1,080 bundle        | **Do not sign**                                                             | \$1,080 a month if we did              | Nothing is lost. Signing would cancel the credits in section 1 and our right to leave Ontario's contract free. |
| Insurer statement (Sharon Crawford)                                        | **Do not sign as worded**                                                   | No charge                              | Renewal is due April 30. Sharon sends accurate wording instead; a draft is in the workbook.                    |
| Credit claim to Westline                                                   | I send it this week                                                         | Brings back \$1,892.50                 | \$981.50 expires April 29, and the other \$911.00 on May 30.                                                   |

If Westline will not strike clause 4.3 by Friday at 5:00, let the quote lapse and I will ask for a new one. Sign Highpoint either way.

#### 1. Westline owes us \$1,892.50

The contract promises each line 99.95% of every month. Westline missed that 7 times out of 15.

| **Line**   | **January**  | **February** | **March**    | **Credit we can claim** |
|------------|--------------|--------------|--------------|-------------------------|
| Vernon     | 100%         | **99.4640%** | 100%         | \$737.50                |
| Wilmington | 100%         | **99.5281%** | 100%         | \$118.00                |
| Commerce   | 100%         | 100%         | **99.9212%** | \$57.00                 |
| Ontario    | **99.6520%** | **99.7885%** | **98.7581%** | \$756.00                |
| Dallas     | 100%         | 100%         | **99.7192%** | \$224.00                |

Westline's "99.90%" averages five lines over three months and leaves out maintenance that broke its own notice and time limits. By its count we would get \$1,046.50. Ontario's January credit of \$126 expired on April 1 because we had not asked for it.

Ontario had three outages of over an hour in 57 days, so until Sunday, April 26, we may end that contract without the exit fee of about \$9,800. I advise against leaving, because we have no other full-size line there. It is a good reason for Westline to give up clause 4.3 this week.

#### 2. Ontario: our own file copy freezes the scanners, and a bigger line will not fix it

Since February 9, our servers have sent about 12 MB of label pictures to Ontario every 30 seconds, from 4 a.m. to 6 p.m. They go out at nearly five times the line's speed for a fifth of a second. Westline throws away what does not fit, and scanner messages go with it. Losses went from almost none to about 1 in 100, only in those hours. The line itself is less than half full, at 42 of 100 Mbps in its busiest five minutes.

At 300 Mbps, all 20 bursts we recorded would still lose data, for \$640 a month. Slowing the copy is free, and the loss readings will show the same day whether it worked. It covers 14 of Jerry's 18 reports. Three more are evening freezes in freezer 3, aisles 40 to 46, which points to the Wi-Fi there. The last was Westline's March 12 outage. If we do nothing the freezes go on, at about 25 minutes of recounting each time a pallet scan is lost.

#### 3. Dallas cannot carry the company in a peak week, and we do not meet the DR plan

If we lose the Vernon data room at 6 a.m. on a weekday, the servers should be up in Dallas by about 10:00, and the first day just fits (176 of 200 Mbps). The next morning does not. At 6:30 a.m. the company needs **287 Mbps and Dallas has 200**, so about 30% of the traffic would be thrown away. The line would be over its limit from about 5:10 to 7:25 every weekday. Copying the data back to Vernon would take 6.0 days; the plan allows 5. The plan missed this because it left out Vernon's own floor.

(picture: Line chart: load on Dallas by hour on the busiest weekdays. It passes the 200 Mbps line between about 5 and 8 a.m., peaking at 287, and nearly fills a 300 Mbps line.)

| **Insurer statement**                              | **True today?** | **Why**                                                                                                                                                                     | **True after**                                                |
|----------------------------------------------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| \(1\) All sites back in 4 hours, even at peak      | **No**          | The November test took 2 h 50 min, but with 22 testers on a Sunday. Print, labels and voice were not tested. Dallas is too small at peak.                                   | Dallas upgrade (about June 1) and a weekday test at full load |
| \(2\) Lose 15 minutes of data at most, at any time | **No**          | True at 6 a.m. But on all 61 working weeknights the copy in Dallas ran more than 15 minutes behind at some point between about 8:15 p.m. and midnight, at worst 96 minutes. | A free setting change and two weeks of clean records          |
| \(3\) Two physically separate paths                | **No**          | Westline and Palo Verde share one cable on E. 26th St. Both failed within five seconds on February 19.                                                                      | Highpoint link (about May 15)                                 |

#### 4. Why these two purchases and not the others

At peak, Dallas would fill 57% of a 500 Mbps line but 96% of the 300 Mbps line in Westline's bundle, and Thanksgiving is busier. Highpoint is the only offer that stays out of the E. 26th St cable. Palo Verde's upgrade (\$410) uses the same cable. The Kestrel optimizers (\$780) would treat a delay that a free setting removes.

#### 5. What we fix ourselves at no cost

- **This week:** slow the Ontario label copy. Raise the replication setting that holds us to 57 of the 200 Mbps we pay for to Dallas.

- **This week:** open a Westline ticket every time a line drops, and claim credits monthly. A missing ticket on February 11 cost us \$177.

- **This month:** give Westline a contact at Ontario who answers. On March 12 nobody did, and it closed the ticket with the line still down.

- **This month:** check the freezer 3 Wi-Fi, and find out why Wilmington lost power on March 19.

- **May:** put scanners ahead of file copies on our routers, and repair the traffic graph that hid the Dallas shortfall.

- **June:** correct the DR plan and test it on a working weekday.

## Corriente\_WAN\_Q1\_2026\_workbook.xlsx

[Open the file](output/Corriente_WAN_Q1_2026_workbook.xlsx) · Excel workbook, 2.7 MB

**Sheet: Start here**

| Corriente Cold Storage Co.: Q1 2026 WAN review, working |   |   |   |
|---|---|---|---|
| Prepared for Kavita Daniels, April 14, 2026. All times Pacific unless a column says UTC. Nothing is rounded before the last step. |   |   |   |
| The four answers |   |   |   |
| Question | Answer | Number | Where |
| 1. Westline | Seven of 15 port-months missed 99.95%. Six outages can still be claimed. January has expired. | 1892.5 | Availability, Outages. Ready to send: Claim and Claim logs. |
| 2. Ontario | Our own label copy bursts over the port. The 300 Mbps upgrade would still lose data in every burst. | 0.0096 | Ontario |
| 3. Dallas | Dallas cannot carry the morning peak of a busy week on 200 Mbps. All three insurer points are untrue as worded. | 286.812 | Dallas, Replication, Insurer |
| 4. What to buy | Dallas to 500 Mbps (item B2, with clause 4.3 deleted) and the Highpoint microwave link. | 1840 | Buy |
| How to trace a figure |   |   |   |
| Start at Memo trace. It lists each memo figure in order, the cell that holds it, and the source file with its row, line or time. Blue numbers are typed in from a source file; black numbers are formulas. |   |   |   |
| What we were told, against the records |   |   |   |
| Who | What was said | Record shows | Detail |
| Westline, M. Ross Apr 8 | Q1 availability was 99.90%, with one significant event | 7 misses | An average over five ports and three months on its own minutes. The contract is per port, per month. |
| Westline, M. Ross Apr 8 | 300 Mbps clears the Ontario discards | 20 of 20 bursts | Still losing data at 300 Mbps in the recorded ten minutes. |
| Westline NOC Mar 20 | Ontario is exceeding what it bought; port is clean | 42 of 100 Mbps | Busiest five minutes. The excess is a fifth of a second, every 30 seconds. |
| N. Pruitt Apr 7 | Replication is healthy, average lag 4.1 minutes | 96 min worst | The average is right. Every working weeknight goes past 15 minutes. |
| N. Pruitt Apr 7 | The label copy is nothing | 472 Mbps | 3 Mbps on average, but sent in a burst. |
| E. Scott Apr 13 | Server uplink tops out at 115 Mbps, so 200 is comfortable | 316 Mbps | The old counter rolls over. The switch itself showed 307 Mbps on March 25. |
| E. Scott Apr 13; inventory | Palo Verde at Vernon is diverse | Same cable | It rents fiber in the Westline cable. Both were cut on February 19. |
| DR plan section 5 | Dallas sized on the three remote sites, about 120 Mbps | 287 Mbps | Leaves out Vernon's own floor, which would also work from Dallas. |
| Assumptions |   |   |   |
| • The load the servers put out in the week of March 23 is the load Dallas would carry. Users would behave the same; only replication stops. |   |   |   |
| • On the core switch, missing counter rollovers are restored from the packet count at a steady 815 bytes a packet. Every one of the 2,015 intervals then lands within 5% of that figure, and the result matches the switch's own reading to 0.5%. |   |   |   |
| • Westline's notice times carry no time zone. None of the three notice periods is close enough to 10 days for it to matter. |   |   |   |
| • Outage minutes use router log times for every outage, including Vernon on February 19, where they are 2.9 minutes shorter than the ticket. |   |   |   |
| • On March 12 an optic was inserted in our Ontario router at 10:01 a.m. PT (log line 2499). It is left in the log extract. Westline's own ticket says its interface stayed shut until 5:09 p.m. PT, so the minutes stand. |   |   |   |
| • Port discards are modeled from the burst size in Section 1.3. The February and March loss readings are measured, not modeled. |   |   |   |
| • Business-day delivery dates assume orders signed Friday, April 17, 2026. |   |   |   |
| Tabs |   |   |   |
| Memo trace | Each memo figure and its source |   |   |
| Claim, Claim logs | Print these two and send. Attach the full router\_syslog\_Q1.log as well |   |   |
| Availability, Outages, Ontario exit right | Question 1 |   |   |
| Ontario | Question 2 |   |   |
| Dallas, Replication, Insurer | Question 3 |   |   |
| Buy | Question 4 |   |   |
| Free fixes | No-charge list, with a draft router policy |   |   |
| Data tabs (gray) | Source records with line numbers, and the row-by-row formulas |   |   |

**Sheet: Memo trace**

| Every figure in the memo, with where it came from |   |   |   |   |   |
|---|---|---|---|---|---|
| In memo order. "Value" is live from the workbook cell named beside it. Click through from there to the Data tabs, which carry the source line numbers. |   |   |   |   |   |
| No. | Memo section | Figure as it reads in the memo | Value | Workbook cell | Source file and row, line or time |
| 1 | Decision | \$1,840 a month in new charges | 1840 | Buy!C18 | Westline\_Quote\_Q-88213.pdf section 1, item B2 (\$1,150); WAN\_circuit\_inventory.xlsx, Other Q2 options row 4 (\$690) |
| 2 | Decision | \$3,150 one-time | 3150 | Buy!D18 | Westline\_Quote\_Q-88213.pdf item B2 (\$750); WAN\_circuit\_inventory.xlsx, Other Q2 options row 4 (\$2,400) |
| 3 | Decision | \$60 under the limit | 60 | Buy!C28 | Limit of \$1,900: K. Daniels, #wan-review, 8:06 a.m. |
| 4 | Decision | \$69,390 over the three-year terms | 69390 | Buy!C30 | 36 months of \$1,840 plus \$3,150 |
| 5 | Decision | \$981.50 expires April 29 | 981.5 | Availability!F34 | Availability tab, February rows |
| 6 | Decision | \$911.00 expires May 30 | 911 | Availability!F35 | Availability tab, March rows |
| 7 | Decision | Dallas \$1,150 a month, \$750 once | 1150 | Buy!C9 | Westline\_Quote\_Q-88213.pdf section 1; 36-month term, section 3 |
| 8 | Decision | Highpoint \$690 a month, \$2,400 once | 690 | Buy!C11 | WAN\_circuit\_inventory.xlsx, Other Q2 options row 4 |
| 9 | Decision | Bundle \$1,080 a month | 1080 | Buy!C10 | Westline\_Quote\_Q-88213.pdf section 1 |
| 10 | Decision | Feb 19 cut took every site offline for 3 h 36 min | 216.1 | Outages!I12 | router\_syslog\_Q1.log lines 1752 and 1761; Feb 19, 10:26:14 a.m. to 2:02:20 p.m. PT |
| 11 | Decision / 1 | \$1,892.50 in credits | 1892.5 | Availability!L30 | Six outages on the Claim tab. router\_syslog\_Q1.log lines 1282-1284, 1752-1761, 1904-1907, 2342-2352, 2492-2510, 3042-3044; Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A |
| 12 | Decision / 1 | February part expires April 29 | 2026-04-29 | calculated here | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 6.1 (60 days after month end) |
| 13 | Decision / 1 | March part expires May 30 | 2026-05-30 | calculated here | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 6.1 |
| 14 | 1. Westline | Vernon availability, January | 1 | Availability!C6 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 15 | 1. Westline | Vernon availability, February | 0.9946 | Availability!D6 | router\_syslog\_Q1.log lines 1752-1761 |
| 16 | 1. Westline | Vernon availability, March | 1 | Availability!E6 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 17 | 1. Westline | Wilmington availability, January | 1 | Availability!C7 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 18 | 1. Westline | Wilmington availability, February | 0.9953 | Availability!D7 | router\_syslog\_Q1.log lines 1282-1284 (Feb); Mar 19 excluded, our power |
| 19 | 1. Westline | Wilmington availability, March | 1 | Availability!E7 | router\_syslog\_Q1.log lines 1282-1284 (Feb); Mar 19 excluded, our power |
| 20 | 1. Westline | Commerce availability, January | 1 | Availability!C8 | router\_syslog\_Q1.log lines 3042-3044 (Mar); Jan 22 excluded, planned work |
| 21 | 1. Westline | Commerce availability, February | 1 | Availability!D8 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 22 | 1. Westline | Commerce availability, March | 0.9992 | Availability!E8 | router\_syslog\_Q1.log lines 3042-3044 (Mar); Jan 22 excluded, planned work |
| 23 | 1. Westline | Ontario availability, January | 0.9965 | Availability!C9 | router\_syslog\_Q1.log lines 474-479 (Jan), 1904-1907 (Feb), 2492-2510 (Mar) |
| 24 | 1. Westline | Ontario availability, February | 0.9979 | Availability!D9 | router\_syslog\_Q1.log lines 474-479 (Jan), 1904-1907 (Feb), 2492-2510 (Mar) |
| 25 | 1. Westline | Ontario availability, March | 0.9876 | Availability!E9 | router\_syslog\_Q1.log lines 474-479 (Jan), 1904-1907 (Feb), 2492-2510 (Mar) |
| 26 | 1. Westline | Dallas availability, January | 1 | Availability!C10 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 27 | 1. Westline | Dallas availability, February | 1 | Availability!D10 | No chargeable outage in the month (Outages tab lists every port-down event) |
| 28 | 1. Westline | Dallas availability, March | 0.9972 | Availability!E10 | router\_syslog\_Q1.log lines 2342-2352; window in Westline\_tickets\_and\_notices\_Q1.xlsx, Maintenance notices row 6 |
| 29 | 1. Westline | Vernon credit | 737.5 | Availability!I16 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A |
| 30 | 1. Westline | Wilmington credit | 118 | Availability!I19 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A |
| 31 | 1. Westline | Commerce credit | 57 | Availability!I23 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A |
| 32 | 1. Westline | Dallas credit | 224 | Availability!I29 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A |
| 33 | 1. Westline | Ontario credit, February plus March (\$756.00) | 756 | Availability!I25+Availability!I26 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 4.3 and Exhibit A (\$126.00 + \$630.00) |
| 34 | 1. Westline | Below 99.95% in 7 of 15 port-months | 7 | Availability!F33 | Availability tab |
| 35 | 1. Westline | Westline's 99.90% | 0.999 | Availability!F37 | mail\_export\_WAN\_review.mbox, M. Ross Apr 8; rebuilt from Westline\_tickets\_and\_notices\_Q1.xlsx, Tickets column I |
| 36 | 1. Westline | Westline's own minutes give \$1,046.50 | 1046.5 | Availability!O30 | Westline\_tickets\_and\_notices\_Q1.xlsx, Tickets column I rows 8, 10, 11, 13, 14, 15, 18 |
| 37 | 1. Westline | \$126 for January expired April 1 | 126 | Availability!F36 | router\_syslog\_Q1.log lines 474-479; Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 6.1 |
| 38 | 1. Westline | Three Ontario outages of over an hour | 3 | Ontario exit right!B9 | router\_syslog\_Q1.log lines 474, 1904, 2492 |
| 39 | 1. Westline | in 57 days | 57 | Ontario exit right!B10 | January 14 to March 12 |
| 40 | 1. Westline | Free exit until April 26 | 2026-04-26 | Ontario exit right!B11 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 7.2 |
| 41 | 1. Westline | Exit fee about \$9,800 | 9828 | Ontario exit right!B14 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 8.1 and Exhibit A |
| 42 | 2. Ontario | 12 MB of label pictures every 30 seconds since Feb 9, 4 a.m. to 6 p.m. | 13.2071 | Ontario!D16 | mail\_export\_WAN\_review.mbox, N. Pruitt Apr 7; ver\_wan\_egress\_to\_ONT\_iograph.csv |
| 43 | 2. Ontario | Nearly five times the line's speed (472 against 100) | 472 | Ontario!D14 | ver\_wan\_egress\_to\_ONT\_iograph.csv, e.g. line 76 (offset 7.3 s, 6:10:07 a.m. PT Mar 25) |
| 44 | 2. Ontario | Loss went from almost none... | 0 | Ontario!G6 | nms\_reachability\_hourly\_Q1.csv, target ONT-RTR1, Jan 1 to Feb 8 |
| 45 | 2. Ontario | ...to about 1 in 100 | 0.0096 | Ontario!G8 | nms\_reachability\_hourly\_Q1.csv, target ONT-RTR1, from Feb 9; device\_captures\_2026-03-25.txt ont-rtr1 IP SLA: 291 of 30,000 |
| 46 | 2. Ontario | Busiest five minutes 42 of 100 | 41.5076 | Ontario!D17 | snmp\_counters\_week\_2026-03-23.csv, ont-rtr1 in, 6:05 a.m. PT Mar 23 |
| 47 | 2. Ontario | 300 Mbps would still lose data in all 20 bursts recorded | 20 | Ontario!F23 | ver\_wan\_egress\_to\_ONT\_iograph.csv, modeled with the burst size in Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf section 1.3 |
| 48 | 2. Ontario | \$640 a month for Ontario | 640 | Buy!C7 | Westline\_Quote\_Q-88213.pdf section 1, item A |
| 49 | 2. Ontario | 14 of Jerry's 18 freezes | 14 | Ontario!D51 | mail\_export\_WAN\_review.mbox, J. Flores Apr 2 |
| 50 | 2. Ontario | Three in freezer 3 in the evening | 3 | Ontario!D52 | mail\_export\_WAN\_review.mbox, J. Flores items 7, 11, 15 |
| 51 | 2. Ontario | One is the March 12 Westline outage | 554.4 | Outages!I17 | router\_syslog\_Q1.log lines 2492 and 2510 |
| 52 | 2. Ontario | About 25 minutes of recounting | 25 min | calculated here | mail\_export\_WAN\_review.mbox, J. Flores Apr 2, last paragraph |
| 53 | 3. Dallas | Chart: weekday load by hour | 286.812 | MAX(Dallas!B58:B81) | Dallas tab G, rows 58 to 81 |
| 54 | 3. Dallas | Servers up by about 10:00 | 10:00 a.m. | calculated here | DR\_plan\_v3.2\_network\_sections.docx section 4: 4-hour objective from a 6 a.m. loss |
| 55 | 3. Dallas | Needs 287 Mbps at 6:30 a.m. | 286.812 | Dallas!D13 | snmp\_counters\_week\_2026-03-23.csv lines 368 (core) and 10450 (Dallas), each with the line before; Mar 24, 6:30 a.m. PT |
| 56 | 3. Dallas | Line is 200 | 200 | Dallas!B28 | Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf Exhibit A |
| 57 | 3. Dallas | About 30% of the traffic would be thrown away | 0.3027 | Dallas!B32 | Dallas tab C: (287 - 200) / 287 |

… (22 more rows in the original file)

**Sheet: Claim**

| Credit request under Schedule ETH-4, Section 6.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To: |   | Westline Carrier Services, LLC, attn. Michelle Ross, Account Director |   |   |   |   |   |   |   |   |   |   |   |
| From: |   | Corriente Cold Storage Co., Kavita Daniels, Director of Information Technology |   |   |   |   |   |   |   |   |   |   |   |
| Agreement: |   | MSA WCS-2291, Service Schedule ETH-4 |   |   |   |   |   |   |   |   |   |   |   |
| Date sent: |   | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |
| Corriente requests the credits below for February and March 2026. Start and end times are the loss and restoration of the routing adjacency with Westline recorded by the Corriente router connected to each Port, as Section 4.2 provides. The time-stamped log lines are attached (sheet "Claim logs"). … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Port ID | Site | Outage start (PT) | Outage end (PT) | Ticket(s) | Outage minutes | Excluded Minutes | Minutes claimed | Minutes in month | Availability | Credit (4.3) | Zone start / end | Credit \$ |
| 1 | WL-ETH-20422 | Wilmington | 2026-02-05 01:04 | 2026-02-05 04:14 | TT-606233 | 190.267 | 0 | 190.267 | 40320 | 0.9953 | 0.1 | PST / PST | 118 |
| 2 | WL-ETH-20418 | Vernon | 2026-02-19 10:26 | 2026-02-19 14:02 | TT-607254 | 216.1 | 0 | 216.1 | 40320 | 0.9946 | 0.25 | PST / PST | 737.5 |
| 3 | WL-ETH-20431 | Ontario | 2026-02-24 02:40 | 2026-02-24 04:05 | TT-607588 | 85.2667 | 0 | 85.2667 | 40320 | 0.9979 | 0.1 | PST / PST | 126 |
| 4 | WL-ETH-31807 | Dallas | 2026-03-07 22:30 | 2026-03-08 04:05 | TT-608349 | 275.25 | 149.883 | 125.367 | 44640 | 0.9972 | 0.1 | PST / PDT | 224 |
| 5 | WL-ETH-20431 | Ontario | 2026-03-12 07:52 | 2026-03-12 17:06 | TT-608640<br>TT-608702 | 554.4 | 0 | 554.4 | 44640 | 0.9876 | 0.5 | PDT / PDT | 630 |
| 6 | WL-ETH-20425 | Commerce | 2026-03-26 15:05 | 2026-03-26 15:40 | TT-609467 | 35.1833 | 0 | 35.1833 | 44640 | 0.9992 | 0.05 | PDT / PDT | 57 |
| Total credit requested |   |   |   |   |   |   |   |   |   |   |   |   | 1892.5 |
| Basis for each outage, and difference from the Westline ticket record |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Ticket opened / closed (PT) |   | Westline chargeable min | Minutes claimed above that | Basis |   |   |   |   |   |   |   |   |
| 1 | 2/5 1:06 to 2/5 4:20 |   | 0 | 190.267 | Change CHG-11861. Notice was sent January 30 at 4:35 p.m. for a window starting February 5 at 1:00 a.m., 5.35 days ahead. Section 3.1 requires ten calendar days. Under Section 3.2 the work is not Scheduled Maintenance and no minutes are excluded. |   |   |   |   |   |   |   |   |
| 2 | 2/19 10:31 to 2/19 14:10 |   | 219 | -2.9 | Fiber cable severed by a third party (Westline RFO of February 26). Section 2.2: damage to outside plant by third parties is not excluded. Corriente's log time is 2.9 minutes shorter than the ticket; the log time is used. |   |   |   |   |   |   |   |   |
| 3 | 2/24 2:46 to 2/24 4:09 |   | 83 | 2.2667 | Ontario aggregation node software fault (Westline resolution). |   |   |   |   |   |   |   |   |
| 4 | 3/7 22:31 to 3/8 4:12 |   | 0 | 125.367 | Change CHG-11920. Window stated in the notice: March 8, 12:00 to 4:00 a.m. Central, ending 1:00 a.m. PST (4:00 a.m. CDT, after the daylight-saving change). Minutes to the end of the window are excluded. The Port returned at 6:05:22 a.m. CDT; Section 3.2 does not exclude the overrun. The Pacific … |   |   |   |   |   |   |   |   |
| 5 | 3/12 8:05 to 3/12 10:15<br>3/12 16:24 to 3/12 17:09 |   | 175 | 379.4 | One continuous Outage. TT-608640 was closed while the Port was still down. TT-608702 records that the Westline interface "had been left shut after optic swap" and was then enabled, which agrees with the router log. Both tickets were open during the same Outage and Section 4.2 measures it from loss … |   |   |   |   |   |   |   |   |
| 6 | 3/26 15:08 to 3/26 15:44 |   | 36 | -0.8167 | Protection switch failed to complete (Westline resolution). |   |   |   |   |   |   |   |   |
| Please confirm receipt in writing and apply the credits as Section 6.2 provides. This request does not waive any other right under the Agreement, including the right at Port WL-ETH-20431 under Section 7 of Schedule ETH-4. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Kavita Daniels, Director of Information Technology, Corriente Cold Storage Co. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Claim logs**

| Attachment to credit request: router log extract |   |   |   |   |
|---|---|---|---|---|
| Agreement WCS-2291. Source: Corriente syslog host 10.10.1.40, export dated 2026-04-10. Log text is unaltered and in UTC. Pacific time is added. |   |   |   |   |
| Claim no. | Port ID | Line in log | Time (PT) | Log line as recorded (UTC) |
| 1 | WL-ETH-20422 | 1282 | 2026-02-05 01:04 | 2026-02-05T09:04:02Z wil-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.12.1 Down BFD adjacency down |
| 1 | WL-ETH-20422 | 1284 | 2026-02-05 04:14 | 2026-02-05T12:14:18Z wil-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.12.1 Up |
| 2 | WL-ETH-20418 | 1752 | 2026-02-19 10:26 | 2026-02-19T18:26:14Z ver-wan-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.11.1 Down BFD adjacency down |
| 2 | WL-ETH-20418 | 1753 | 2026-02-19 10:26 | 2026-02-19T18:26:15Z ver-wan-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to down |
| 2 | WL-ETH-20418 | 1754 | 2026-02-19 10:26 | 2026-02-19T18:26:19Z ver-wan-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/1, changed state to down |
| 2 | WL-ETH-20418 | 1755 | 2026-02-19 10:26 | 2026-02-19T18:26:21Z ver-wan-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface Tunnel90, changed state to down |
| 2 | WL-ETH-20418 | 1760 | 2026-02-19 14:01 | 2026-02-19T22:01:59Z ver-wan-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to up |
| 2 | WL-ETH-20418 | 1761 | 2026-02-19 14:02 | 2026-02-19T22:02:20Z ver-wan-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.11.1 Up |
| 3 | WL-ETH-20431 | 1904 | 2026-02-24 02:40 | 2026-02-24T10:40:33Z ont-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.31.1 Down BFD adjacency down |
| 3 | WL-ETH-20431 | 1907 | 2026-02-24 04:05 | 2026-02-24T12:05:49Z ont-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.31.1 Up |
| 4 | WL-ETH-31807 | 2342 | 2026-03-07 22:30 | 2026-03-08T06:30:07Z dal-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.40.1 Down BFD adjacency down |
| 4 | WL-ETH-31807 | 2343 | 2026-03-07 22:30 | 2026-03-08T06:30:08Z dal-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to down |
| 4 | WL-ETH-31807 | 2344 | 2026-03-07 22:30 | 2026-03-08T06:30:13Z dal-rtr1 %TRACK-6-STATE: 10 ip route 10.10.0.0/16 reachability Up -&gt; Down |
| 4 | WL-ETH-31807 | 2345 | 2026-03-07 22:30 | 2026-03-08T06:30:45Z dal-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface Tunnel90, changed state to up |
| 4 | WL-ETH-31807 | 2351 | 2026-03-08 04:05 | 2026-03-08T11:05:01Z dal-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to up |
| 4 | WL-ETH-31807 | 2352 | 2026-03-08 04:05 | 2026-03-08T11:05:22Z dal-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.40.1 Up |
| 4 | WL-ETH-31807 | 2353 | 2026-03-08 04:05 | 2026-03-08T11:05:47Z dal-rtr1 %TRACK-6-STATE: 10 ip route 10.10.0.0/16 reachability Down -&gt; Up |
| 5 | WL-ETH-20431 | 2492 | 2026-03-12 07:52 | 2026-03-12T14:52:17Z ont-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.31.1 Down BFD adjacency down |
| 5 | WL-ETH-20431 | 2493 | 2026-03-12 07:52 | 2026-03-12T14:52:18Z ont-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to down |
| 5 | WL-ETH-20431 | 2494 | 2026-03-12 07:52 | 2026-03-12T14:52:23Z ont-rtr1 %TRACK-6-STATE: 10 ip route 10.10.0.0/16 reachability Up -&gt; Down |
| 5 | WL-ETH-20431 | 2495 | 2026-03-12 07:52 | 2026-03-12T14:52:55Z ont-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface Tunnel90, changed state to up |
| 5 | WL-ETH-20431 | 2499 | 2026-03-12 10:01 | 2026-03-12T17:01:21Z ont-rtr1 %TRANSCEIVER-6-INSERTED: transceiver module inserted in GigabitEthernet0/0/0 |
| 5 | WL-ETH-20431 | 2509 | 2026-03-12 17:06 | 2026-03-13T00:06:20Z ont-rtr1 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to up |
| 5 | WL-ETH-20431 | 2510 | 2026-03-12 17:06 | 2026-03-13T00:06:41Z ont-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.31.1 Up |
| 5 | WL-ETH-20431 | 2511 | 2026-03-12 17:07 | 2026-03-13T00:07:06Z ont-rtr1 %TRACK-6-STATE: 10 ip route 10.10.0.0/16 reachability Down -&gt; Up |
| 6 | WL-ETH-20425 | 3042 | 2026-03-26 15:05 | 2026-03-26T22:05:20Z com-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.13.1 Down BFD adjacency down |
| 6 | WL-ETH-20425 | 3044 | 2026-03-26 15:40 | 2026-03-26T22:40:31Z com-rtr1 %BGP-5-ADJCHANGE: neighbor 10.250.13.1 Up |
| Bold lines are the loss and restoration of the routing adjacency with Westline, which set the start and end of each Outage (Section 4.2). |   |   |   |   |

**Sheet: Availability**

| Availability and credits by port and month (Schedule ETH-4 Sections 4.1, 4.3 and 6.1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Availability = (total minutes - (Outage minutes - Excluded Minutes)) / total minutes. Not rounded; shown to four decimals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   | Credit table (4.3) |   |   | Inputs |   |   |   |   |   |   |
| Port ID | Site | January | February | March |   | Availability at least | Credit % of MRC |   | Date of review | 2026-04-14 |   |   |   |   |   |
| WL-ETH-20418 | Vernon | 1 | 0.9946 | 1 |   | 0 | 0.5 |   | Days allowed to claim (6.1) | 60 |   |   |   |   |   |
| WL-ETH-20422 | Wilmington | 1 | 0.9953 | 1 |   | 0.99 | 0.25 |   | Commitment (4.1) | 0.9995 |   |   |   |   |   |
| WL-ETH-20425 | Commerce | 1 | 1 | 0.9992 |   | 0.995 | 0.1 |   |   |   |   |   |   |   |   |
| WL-ETH-20431 | Ontario | 0.9965 | 0.9979 | 0.9876 |   | 0.999 | 0.05 |   |   |   |   |   |   |   |   |
| WL-ETH-31807 | Dallas | 1 | 1 | 0.9972 |   | 0.9995 | 0 |   |   |   |   |   |   |   |   |
| Working |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Port ID | Site | Month | Total minutes | Outage min less Excluded | Availability | MRC | Credit % | Credit \$ | Last day to claim | Can still claim? | Claimable \$ | By ticket times: availability | By ticket times: credit \$ | By Westline's chargeable min: credit \$ | Westline chargeable min |
| WL-ETH-20418 | Vernon | 2026-01-01 | 44640 | 0 | 1 | 2950 | 0 | 0 | 2026-04-01 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20418 | Vernon | 2026-02-01 | 40320 | 216.1 | 0.9946 | 2950 | 0.25 | 737.5 | 2026-04-29 | Yes | 737.5 | 0.9946 | 737.5 | 737.5 | 219 |
| WL-ETH-20418 | Vernon | 2026-03-01 | 44640 | 0 | 1 | 2950 | 0 | 0 | 2026-05-30 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20422 | Wilmington | 2026-01-01 | 44640 | 0 | 1 | 1180 | 0 | 0 | 2026-04-01 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20422 | Wilmington | 2026-02-01 | 40320 | 190.267 | 0.9953 | 1180 | 0.1 | 118 | 2026-04-29 | Yes | 118 | 0.9952 | 118 | 0 | 0 |
| WL-ETH-20422 | Wilmington | 2026-03-01 | 44640 | 0 | 1 | 1180 | 0 | 0 | 2026-05-30 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20425 | Commerce | 2026-01-01 | 44640 | 0 | 1 | 1140 | 0 | 0 | 2026-04-01 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20425 | Commerce | 2026-02-01 | 40320 | 0 | 1 | 1140 | 0 | 0 | 2026-04-29 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-20425 | Commerce | 2026-03-01 | 44640 | 35.1833 | 0.9992 | 1140 | 0.05 | 57 | 2026-05-30 | Yes | 57 | 0.9992 | 57 | 57 | 36 |
| WL-ETH-20431 | Ontario | 2026-01-01 | 44640 | 155.367 | 0.9965 | 1260 | 0.1 | 126 | 2026-04-01 | No, waived | 0 | 0.9968 | 126 | 126 | 144 |
| WL-ETH-20431 | Ontario | 2026-02-01 | 40320 | 85.2667 | 0.9979 | 1260 | 0.1 | 126 | 2026-04-29 | Yes | 126 | 0.9979 | 126 | 126 | 83 |
| WL-ETH-20431 | Ontario | 2026-03-01 | 44640 | 554.4 | 0.9876 | 1260 | 0.5 | 630 | 2026-05-30 | Yes | 630 | 0.9961 | 126 | 126 | 175 |
| WL-ETH-31807 | Dallas | 2026-01-01 | 44640 | 0 | 1 | 2240 | 0 | 0 | 2026-04-01 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-31807 | Dallas | 2026-02-01 | 40320 | 0 | 1 | 2240 | 0 | 0 | 2026-04-29 | - | 0 | 1 | 0 | 0 | 0 |
| WL-ETH-31807 | Dallas | 2026-03-01 | 44640 | 125.367 | 0.9972 | 2240 | 0.1 | 224 | 2026-05-30 | Yes | 224 | 0.997 | 224 | 0 | 0 |
| Total |   |   |   |   |   |   |   | 2018.5 |   |   | 1892.5 |   | 1388.5 | 1046.5 | 657 |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Port-months below 99.95% |   |   |   |   | 7 | of 15 |   |   |   |   |   |   |   |   |   |
| February part of the claim |   |   |   |   | 981.5 | must be received by Westline by April 29, 2026 |   |   |   |   |   |   |   |   |   |
| March part of the claim |   |   |   |   | 911 | must be received by Westline by May 30, 2026 |   |   |   |   |   |   |   |   |   |
| Credit lost because January was not claimed by April 1 |   |   |   |   | 126 | Ontario, January 14 |   |   |   |   |   |   |   |   |   |
| Westline's "99.90% across five Ports", reproduced |   |   |   |   | 0.999 | Its own minutes, averaged over five ports and three months. The contract measures each port each month, and Westline shows 0 for the Wilmington and Dallas maintenance. |   |   |   |   |   |   |   |   |   |
| What the router logs are worth against ticket times |   |   |   |   | 504 | Ontario in March moves from the 10% band to the 50% band. Attach the logs (4.2). |   |   |   |   |   |   |   |   |   |
| Wilmington in February if the Feb 11 drop had been ticketed |   |   |   |   | 0.9947 | Below 99.50%, so 25% instead of 10% |   |   |   |   |   |   |   |   |   |
| Extra credit missed for want of a ticket |   |   |   |   | 177 |   |   |   |   |   |   |   |   |   |   |
| Section 5 performance credits: none claimed. Westline's probes show 0.00% loss and 2.8 ms LA to Ontario (NOC e-mail 3/20), and our NMS averages about 36 ms Vernon to Dallas against a 42 ms commitment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Outages**

| Every Westline port-down event in Q1, measured the way the contract measures it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start and end are the loss and return of the BGP adjacency in the router logs (Section 4.2). Minutes are not rounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Port ID | Site | Down (UTC) | Up (UTC) | Down (PT) | Up (PT) | Log lines (down / up) | Elapsed min | Ticket(s) | Ticket opened (UTC) | Opened while port was down? | Exclusion start (UTC) | Exclusion end (UTC) | Excluded min | Outage min less Excluded |
| 1 | WL-ETH-20425 | Commerce | 2026-01-09 10:41 | 2026-01-09 10:41 | 2026-01-09 02:41 | 2026-01-09 02:41 | 278 / 279 | 0.4 | - |   | No ticket |   |   | 0 | 0 |
| 2 | WL-ETH-20431 | Ontario | 2026-01-14 17:12 | 2026-01-14 19:47 | 2026-01-14 09:12 | 2026-01-14 11:47 | 474 / 479 | 155.367 | TT-604771 | 2026-01-14 17:20 | Yes |   |   | 0 | 155.367 |
| 3 | WL-ETH-20425 | Commerce | 2026-01-22 08:20 | 2026-01-22 11:05 | 2026-01-22 00:20 | 2026-01-22 03:05 | 761 / 765 | 165.433 | TT-605390 | 2026-01-22 08:21 | Yes | 2026-01-22 08:00 | 2026-01-22 12:00 | 165.433 | 0 |
| 4 | WL-ETH-20422 | Wilmington | 2026-01-31 04:17 | 2026-01-31 04:18 | 2026-01-30 20:17 | 2026-01-30 20:18 | 1095 / 1096 | 0.5167 | - |   | No ticket |   |   | 0 | 0 |
| 5 | WL-ETH-20422 | Wilmington | 2026-02-05 09:04 | 2026-02-05 12:14 | 2026-02-05 01:04 | 2026-02-05 04:14 | 1282 / 1284 | 190.267 | TT-606233 | 2026-02-05 09:06 | Yes | none | none | 0 | 190.267 |
| 6 | WL-ETH-20422 | Wilmington | 2026-02-11 22:20 | 2026-02-11 22:43 | 2026-02-11 14:20 | 2026-02-11 14:43 | 1511 / 1513 | 23.25 | - |   | No ticket |   |   | 0 | 0 |
| 7 | WL-ETH-31807 | Dallas | 2026-02-13 09:02 | 2026-02-13 09:02 | 2026-02-13 01:02 | 2026-02-13 01:02 | 1552 / 1553 | 0.3167 | - |   | No ticket |   |   | 0 | 0 |
| 8 | WL-ETH-20418 | Vernon | 2026-02-19 18:26 | 2026-02-19 22:02 | 2026-02-19 10:26 | 2026-02-19 14:02 | 1752 / 1761 | 216.1 | TT-607254 | 2026-02-19 18:31 | Yes |   |   | 0 | 216.1 |
| 9 | WL-ETH-20431 | Ontario | 2026-02-24 10:40 | 2026-02-24 12:05 | 2026-02-24 02:40 | 2026-02-24 04:05 | 1904 / 1907 | 85.2667 | TT-607588 | 2026-02-24 10:46 | Yes |   |   | 0 | 85.2667 |
| 10 | WL-ETH-20425 | Commerce | 2026-02-27 17:33 | 2026-02-27 17:34 | 2026-02-27 09:33 | 2026-02-27 09:34 | 2024 / 2025 | 0.45 | - |   | No ticket |   |   | 0 | 0 |
| 11 | WL-ETH-20418 | Vernon | 2026-03-03 11:12 | 2026-03-03 11:12 | 2026-03-03 03:12 | 2026-03-03 03:12 | 2160 / 2161 | 0.3667 | - |   | No ticket |   |   | 0 | 0 |
| 12 | WL-ETH-31807 | Dallas | 2026-03-08 06:30 | 2026-03-08 11:05 | 2026-03-07 22:30 | 2026-03-08 04:05 | 2342 / 2352 | 275.25 | TT-608349 | 2026-03-08 06:31 | Yes | 2026-03-08 06:00 | 2026-03-08 09:00 | 149.883 | 125.367 |
| 13 | WL-ETH-20431 | Ontario | 2026-03-12 14:52 | 2026-03-13 00:06 | 2026-03-12 07:52 | 2026-03-12 17:06 | 2492 / 2510 | 554.4 | TT-608640<br>TT-608702 | 2026-03-12 15:05 | Yes |   |   | 0 | 554.4 |
| 14 | WL-ETH-20422 | Wilmington | 2026-03-19 18:20 | 2026-03-19 20:22 | 2026-03-19 11:20 | 2026-03-19 13:22 | ticket / 2754 | 122.617 | TT-609014 | 2026-03-19 18:20 | Yes | 2026-03-19 18:20 | 2026-03-19 20:22 | 122.617 | 0 |
| 15 | WL-ETH-20422 | Wilmington | 2026-03-21 06:55 | 2026-03-21 06:56 | 2026-03-20 23:55 | 2026-03-20 23:56 | 2820 / 2821 | 0.5667 | - |   | No ticket |   |   | 0 | 0 |
| 16 | WL-ETH-20425 | Commerce | 2026-03-26 22:05 | 2026-03-26 22:40 | 2026-03-26 15:05 | 2026-03-26 15:40 | 3042 / 3044 | 35.1833 | TT-609467 | 2026-03-26 22:08 | Yes |   |   | 0 | 35.1833 |
| Not a Westline event: January 28, 1:05 to 1:51 p.m. PT (log lines 1001 to 1003). The NMS showed every site down because our own switch ver-acc-sw3, which the NMS hangs off, lost power. TT-605702 was closed with no trouble found. Nothing is claimed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Also not claimed: hours on February 19 when the NMS could not reach Wilmington, Commerce, Ontario and Dallas. Their ports were up; only Vernon was cut. NMS reachability is not evidence of port status (4.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Ontario exit right**

| Right to leave the Ontario port without an early termination charge (Schedule ETH-4 Section 7) |   |   |   |   |
|---|---|---|---|---|
| Three or more Outages in 90 consecutive days, each with more than 60 minutes that are not Excluded. Written notice within 45 days of the third. |   |   |   |   |
| Ontario outages over 60 minutes | Start (PT) | End (PT) | Minutes | Ticket |
| Outages row 6 | 2026-01-14 09:12 | 2026-01-14 11:47 | 155.367 | TT-604771 |
| Outages row 13 | 2026-02-24 02:40 | 2026-02-24 04:05 | 85.2667 | TT-607588 |
| Outages row 17 | 2026-03-12 07:52 | 2026-03-12 17:06 | 554.4 | TT-608640<br>TT-608702 |
| Count with more than 60 minutes | 3 | needs 3 |   |   |
| Days from first to third | 57 | must be within 90 consecutive days |   |   |
| Last day to give written notice | 2026-04-26 | 45 days after March 12. It is a Sunday: send by Friday, April 24. |   |   |
| Monthly charge, Ontario | 1260 | Exhibit A |   |   |
| Full months left to May 31, 2027 | 13 | from the notice date |   |   |
| Early termination charge avoided | 9828 | Section 8.1: 60% of MRC for months remaining |   |   |
| Other ports: outages over 60 minutes in the quarter |   |   |   |   |
| Vernon | 1 |   |   |   |
| Wilmington | 1 |   |   |   |
| Commerce | 0 |   |   |   |
| Ontario | 3 |   |   |   |
| Dallas | 1 |   |   |   |
| Recommendation: do not leave. The only other line at Ontario is the 50 Mbps cable backup and nothing larger has been priced. Use the right as leverage to have clause 4.3 struck from Q-88213. |   |   |   |   |
| Clause 4.3 of Q-88213 says that outages before the Order Date "are disregarded for all Ports", so signing the form as printed ends this right even if only Dallas is ordered. |   |   |   |   |

**Sheet: Ontario**

| Why the Ontario scanners freeze, and whether a 300 Mbps port fixes it |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cause: our own label-image copy bursts at about 472 Mbps into a 100 Mbps port every 30 seconds. Westline discards what does not fit, and scanner traffic goes with it. |   |   |   |   |   |   |   |   |
| A. Loss to Ontario started with the label copy, and only runs when the copy runs |   |   |   |   |   |   |   |   |
|   | Period |   | Hours | Pings sent | Pings lost | Loss |   |   |
|   | Before Feb 9, Mon-Sat 4 a.m.-6 p.m. |   | 458 | 109920 | 5 | 0 |   |   |
|   | Before Feb 9, all other hours |   | 474 | 113760 | 2 | 0 |   |   |
|   | From Feb 9, Mon-Sat 4 a.m.-6 p.m. (copy running) |   | 599 | 143760 | 1381 | 0.0096 |   |   |
|   | From Feb 9, all other hours |   | 605 | 145200 | 8 | 0.0001 |   |   |
|   | Router probe, Vernon to Ontario (device captures, ont-rtr1 IP SLA 12): 291 lost of 30,000 |   |   |   |   | 0.0097 |   |   |
| B. The capture: the average is low, the bursts are not |   |   |   |   |   |   |   |   |
|   | Average to Ontario over ten minutes, Mbps |   | 34.2487 |   |   |   |   |   |
|   | Highest 100 ms reading, Mbps |   | 472 | 4.7 times the port rate. Vernon shapes only to 475 Mbps for all sites together (ver-wan-rtr1 policy-map). |   |   |   |   |
|   | Bursts in ten minutes |   | 20 | one every 30 seconds, as Nathan Pruitt describes the copy |   |   |   |   |
|   | Average size of a burst, MB (all traffic in steps over 120 Mbps) |   | 13.2071 | 12 MB of images plus normal traffic |   |   |   |   |
|   | Busiest five minutes of the week into Ontario, Mbps |   | 41.5076 | The port is under half full at its busiest. It is not too small. |   |   |   |   |
| C. What each port size would do with the same ten minutes |   |   |   |   |   |   |   |   |
|   | Port at Ontario |   | Discarded, MB | Share of bytes | Bursts that still lose data | MB lost per burst | Against 100 Mbps |   |
|   | 100 Mbps (today) |   | 184.142 | 0.0717 | 20 | 9.2071 | 1 |   |
|   | 200 Mbps |   | 111.159 | 0.0433 | 20 | 5.5579 | 0.6037 |   |
|   | 300 Mbps (Westline item A, \$640 a month) |   | 51.1352 | 0.0199 | 20 | 2.5568 | 0.2777 |   |
|   | 500 Mbps (not quoted for Ontario) |   | 0 | 0 | 0 | 0 | 0 |   |
|   | 100 Mbps with our own 95 Mbps shaper (no charge) |   | 0 | 0 | 0 | 0 | 0 | Zero because nothing above the port rate is sent to it. |
|   | Longest wait the shaper adds, seconds |   | 0.9418 | Falls on the image copy, not on scanners, once scanner traffic has its own queue. |   |   |   |   |
|   | The model spreads traffic evenly inside each 100 ms step, so it understates loss: it is a floor for 100, 200 and 300 Mbps. 500 clears only because Vernon already shapes to 475. |   |   |   |   |   |   |   |
|   | Westline's clean test (0.00% loss, NOC e-mail 3/20) sent one 64-byte packet a second between its own edge routers. That path does not cross the port meter where the discards happen. |   |   |   |   |   |   |   |
| D. Jerry Flores's 18 events |   |   |   |   |   |   |   |   |
| No. | When (PT) | Where | Label copy running? | Pings lost that hour | Avg ms that hour | Cause | Reason |   |
| 1 | 2026-02-10 06:35 | dock 4, three guns | Yes | 1 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 2 | 2026-02-11 07:10 | dock 2 | Yes | 3 | 3.7 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 3 | 2026-02-12 09:20 | cooler B, most of the crew | Yes | 1 | 3.7 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 4 | 2026-02-17 05:50 | dock 4 | Yes | 0 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 5 | 2026-02-20 08:15 | dock 1 and 2 | Yes | 5 | 3.4 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 6 | 2026-02-25 10:40 | cooler B | Yes | 6 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 7 | 2026-02-25 20:20 | freezer 3, aisles 40 to 46 | No | 0 | 3.3 | Local to freezer 3 | Evening, no copy running, no line loss, always aisles 40 to 46. Check Wi-Fi coverage there. |   |
| 8 | 2026-02-28 05:30 | dock 4 | Yes | 5 | 3.2 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 9 | 2026-03-05 13:15 | dock 2, label printer slow too | Yes | 6 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 10 | 2026-03-10 12:30 | cooler B | Yes | 4 | 3.8 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 11 | 2026-03-11 21:40 | freezer 3, aisle 44 | No | 0 | 3.3 | Local to freezer 3 | Evening, no copy running, no line loss, always aisles 40 to 46. Check Wi-Fi coverage there. |   |
| 12 | 2026-03-12 08:00 | whole building slow all day, not freezing | Yes | 0 | 26.7 | Westline outage | Port down 7:52 a.m. to 5:06 p.m. (Outages, March 12). Ontario ran on the 50 Mbps cable backup at about 27 ms. |   |
| 13 | 2026-03-16 11:45 | dock 1 | Yes | 4 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 14 | 2026-03-18 04:25 | dock 4 | Yes | 4 | 3.5 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 15 | 2026-03-24 19:30 | freezer 3, aisles 41 to 45 | No | 0 | 3.3 | Local to freezer 3 | Evening, no copy running, no line loss, always aisles 40 to 46. Check Wi-Fi coverage there. |   |
| 16 | 2026-03-25 06:12 | dock 4, dock 2 | Yes | 2 | 3.6 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 17 | 2026-03-27 17:20 | cooler A | Yes | 6 | 3.6 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
| 18 | 2026-03-30 15:05 | dock 1 | Yes | 4 | 3.7 | Label copy | Copy running; site is losing about 1 ping in 100 |   |
|   |   | Label copy | 14 | Event times are from the J. Flores e-mail of April 2. "Pings lost" is out of 240 an hour; a short freeze does not always fall on a ping. |   |   |   |   |
|   |   | Local to freezer 3 | 3 |   |   |   |   |   |
|   |   | Westline outage | 1 |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Dallas**

| Can Dallas carry the company if the Vernon data room is lost? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Busy week of March 23, 2026 (the busiest until Thanksgiving). Needed from Dallas = everything the Vernon servers send out, less replication to Dallas, which stops. |   |   |   |   |   |   |   |
| A. Weekday peaks and the 200 Mbps line |   |   |   |   |   |   |   |
| Day | Servers out, as the NMS graph shows | Servers out, corrected | Needed from Dallas, peak Mbps | At 6:00 a.m., Mbps | Minutes over 200 Mbps | First over 200 | Last over 200 |
| 2026-03-23 | 114.336 | 301.127 | 269.056 | 258.968 | 115 | 05:20 | 07:10 |
| 2026-03-24 | 114.785 | 316.244 | 286.812 | 265.182 | 130 | 05:20 | 07:25 |
| 2026-03-25 | 113.57 | 315.198 | 283.643 | 257.452 | 135 | 05:15 | 07:25 |
| 2026-03-26 | 113.097 | 301.039 | 272.225 | 250.519 | 135 | 05:10 | 07:20 |
| 2026-03-27 | 115.222 | 287.873 | 256.026 | 250.688 | 130 | 05:15 | 07:20 |
| 2026-03-28 | 113.134 | 144.065 | 125.043 | 120.199 | 0 | - | - |
| 2026-03-29 | 90.5526 | 90.5526 | 81.3892 | 74.3823 | 0 | - | - |
| Week | 115.222 | 316.244 | 286.812 | 265.182 | 645 | 05:10 | 07:25 |
| Time of the peak (PT) | 2026-03-24 06:30 | Poll that ends the five-minute interval |   |   |   |   |   |
| Source lines: core switch / Dallas router | 368 / 10450 | snmp\_counters\_week\_2026-03-23.csv (and the line before each) |   |   |   |   |   |
| Of which Vernon's own floor | 201.394 | Section 5 of the DR plan leaves this out: 142 people whose traffic never touches the WAN today |   |   |   |   |   |
| Of which Wilmington, Commerce and Ontario | 85.4181 |   |   |   |   |   |   |
| B. Check on the correction |   |   |   |   |   |   |   |
| Core switch's own five-minute rate, 6:14:06 a.m. PT March 25, Mbps | 306.914 | device\_captures\_2026-03-25.txt, show interface Port-channel1 |   |   |   |   |   |
| Corrected counter, interval ending 6:15 a.m. PT, Mbps | 308.476 | snmp line 653 |   |   |   |   |   |
| Same interval as the NMS graph shows it, Mbps | 77.8739 | Two rollovers missing |   |   |   |   |   |
| Difference, corrected against the switch | 0.0051 |   |   |   |   |   |   |
| Highest rate a 32-bit counter can show over 300 s, Mbps | 114.532 | This is why the NMS graph "tops out at 115" |   |   |   |   |   |
| C. Line sizes tested |   |   |   |   |   |   |   |
|   | 200 (today) | 300 (B1) | 500 (B2) |   |   |   |   |
| Port rate, Mbps | 200 | 300 | 500 |   |   |   |   |
| Peak load as a share of the port | 1.4341 | 0.956 | 0.5736 |   |   |   |   |
| Usable after we shape to 95% of the rate, Mbps | 190 | 285 | 475 | Westline discards anything over the rate after 25 ms of burst, so we must hold our own traffic just under it. Vernon already does this at 475 of 500. |   |   |   |
| Room left at the peak, Mbps (negative = short) | -96.8119 | -1.8119 | 188.188 |   |   |   |   |
| Share of peak traffic with nowhere to go at the full port rate | 0.3027 | 0 | 0 |   |   |   |   |
| Growth the line can take before it is full at peak | -0.3375 | -0.0063 | 0.6561 | Thanksgiving is busier than this week (E. Scott, April 13), so a line that is full now fails then. |   |   |   |
| Carries the peak week? | No | No | Yes |   |   |   |   |
| D. The 6 a.m. case hour by hour |   |   |   |   |   |   |   |
| Servers restarted by (4-hour objective) | 10:00 a.m. | Nov 16 test took 2 h 50 min for WMS, ERP and files. Print, label images and voice were never tested. |   |   |   |   |   |
| Highest load that first day, 10 a.m. onward, Mbps | 176.025 | Dallas gets through day one, with almost no room |   |   |   |   |   |
| Share of the 200 Mbps port | 0.8801 |   |   |   |   |   |   |
| Next morning, first time over 200 Mbps | 05:10 | and over it until about the time in H13, every weekday |   |   |   |   |   |
| E. Getting back to Vernon (failback within 5 days, while working from Dallas) |   |   |   |   |   |   |   |
|   | 200 (today) | 300 (B1) | 500 (B2) |   |   |   |   |
| Protected data, TB | 6.8 | 6.8 | 6.8 |   |   |   |   |
| Rate needed to copy it in 5 days, Mbps | 125.926 | 125.926 | 125.926 |   |   |   |   |
| Average room left over Monday to Friday of the busy week, Mbps | 104.88 | 201.15 | 401.15 |   |   |   |   |
| Days needed at that room | 6.0033 | 3.1302 | 1.5696 |   |   |   |   |
| Within 5 days? | No | Yes | Yes |   |   |   |   |
| Days at today's replication setting (one 256 KB window), any line size | 11.056 | The free setting change on the Replication tab is needed for failback as well |   |   |   |   |   |
| The reseed need not all go over the Westline port: the colo internet line could share it. At 500 Mbps that is not necessary. |   |   |   |   |   |   |   |
| F. Why the two earlier sizings were wrong |   |   |   |   |   |   |   |
| DR plan section 5: busiest readings at the three sites, Mbps | 116.497 | Plan says about 120. Same method this week. It leaves out Vernon's own floor. |   |   |   |   |   |
| E. Scott: NMS graph of the server uplink, Mbps | 115.222 | The old 32-bit counter cannot show more than 114.5 over a full five minutes; a late poll reads slightly higher. |   |   |   |   |   |
| G. Highest five-minute load by hour, Monday to Friday |   |   |   |   |   |   |   |
| Hour starting (PT) | Needed from Dallas | 200 today | 300 | 500 |   |   |   |
| 00:00 | 32.1615 | 200 | 300 | 500 |   |   |   |
| 01:00 | 32.8059 | 200 | 300 | 500 |   |   |   |
| 02:00 | 42.6813 | 200 | 300 | 500 |   |   |   |
| 03:00 | 81.7465 | 200 | 300 | 500 |   |   |   |
| 04:00 | 176.833 | 200 | 300 | 500 |   |   |   |
| 05:00 | 265.925 | 200 | 300 | 500 |   |   |   |
| 06:00 | 286.812 | 200 | 300 | 500 |   |   |   |
| 07:00 | 251.664 | 200 | 300 | 500 |   |   |   |
| 08:00 | 155.907 | 200 | 300 | 500 |   |   |   |
| 09:00 | 101.466 | 200 | 300 | 500 |   |   |   |

… (14 more rows in the original file)

(1 chart on this sheet)

**Sheet: Replication**

| How much data would be lost: replication to Dallas |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Objective: no more than 15 minutes of transactions lost, at whatever hour the loss occurs (DR plan section 4). |   |   |   |   |   |   |   |   |   |
|   |   |   |   | D. Evening by evening (5 p.m. to midnight PT) |   |   |   |   |   |
| A. Result |   |   |   | Date | Worst age, minutes | Minutes past 15 | Type of day | First past 15, start | Last past 15, start |
| Average age over the quarter, minutes | 4.1003 | Matches the 4.1 N. Pruitt quotes. An average hides the evenings. |   | 2026-01-01 | 0 | 0 | Holiday | - | - |
| Working weeknights in the quarter | 61 | 64 weekdays less holidays Jan 1, Jan 19, Feb 16 |   | 2026-01-02 | 68.2518 | 165 | Working | 20:45 | 23:15 |
| of which went past 15 minutes | 61 |   |   | 2026-01-05 | 65.7046 | 165 | Working | 20:30 | 23:00 |
| Worst weeknight, minutes behind | 95.9704 |   |   | 2026-01-06 | 48.667 | 135 | Working | 20:30 | 22:30 |
| on | 2026-03-30 | source line of the worst interval is in B10 |   | 2026-01-07 | 59.037 | 150 | Working | 20:30 | 22:45 |
| journal source line | 8539 | replication\_journal\_Q1.csv |   | 2026-01-08 | 52.9404 | 135 | Working | 20:45 | 22:45 |
| Earliest interval past 15 minutes, start (PT) | 20:15 |   |   | 2026-01-09 | 64.6036 | 165 | Working | 20:30 | 23:00 |
| Latest interval past 15 minutes, end (PT) | 1900-01-01 | (shows 12:00 AM for midnight) |   | 2026-01-12 | 73.5449 | 165 | Working | 20:30 | 23:00 |
| Largest backlog at 6:00 a.m., any day, MB | 0 | Never behind at 6 a.m.: 15 minutes is met then |   | 2026-01-13 | 60.7069 | 150 | Working | 20:30 | 22:45 |
| Worst age during the February 19 cable cut, minutes | 213.154 | No path to Dallas at all |   | 2026-01-14 | 57.202 | 150 | Working | 20:30 | 22:45 |
|   |   |   |   | 2026-01-15 | 68.733 | 165 | Working | 20:30 | 23:00 |
| B. Cause: one session with a 256 KB window, not line size |   |   |   | 2026-01-16 | 75.2579 | 180 | Working | 20:30 | 23:15 |
| Most ever sent in 15 minutes, MB | 6406.8 |   |   | 2026-01-19 | 0 | 0 | Holiday | - | - |
| as Mbps | 56.9493 | The line is 200 Mbps. Replication has never used more than this. |   | 2026-01-20 | 75.6675 | 165 | Working | 20:30 | 23:00 |
| TCP window, KB | Round trip, ms | Ceiling, Mbps | Setting | 2026-01-21 | 62.0647 | 165 | Working | 20:30 | 23:00 |
| 256 | 36 | 58.2542 | today, over Westline | 2026-01-22 | 68.8671 | 165 | Working | 20:30 | 23:00 |
| 256 | 51 | 41.1206 | today, over the backup tunnel | 2026-01-23 | 69.0783 | 165 | Working | 20:30 | 23:00 |
| 1024 | 36 | 233.017 | proposed, over Westline | 2026-01-26 | 52.4902 | 135 | Working | 20:45 | 22:45 |
| 1024 | 51 | 164.482 | proposed, over the backup tunnel | 2026-01-27 | 54.9078 | 150 | Working | 20:30 | 22:45 |
| Window and session settings: device captures, ver-repl-a (window 64 to 4096, sessions 1 to 8). Round trips: ver-wan-rtr1 pings in the same file. |   |   |   | 2026-01-28 | 64.5812 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-01-29 | 61.4799 | 150 | Working | 20:30 | 22:45 |
| C. What the evening job needs |   |   |   | 2026-01-30 | 82.8624 | 180 | Working | 20:30 | 23:15 |
| Most ever written in 15 minutes, MB | 12043.9 |   |   | 2026-02-02 | 87.8021 | 210 | Working | 20:30 | 23:45 |
| as Mbps | 107.057 | Fits inside 200 Mbps. No purchase needed for replication. |   | 2026-02-03 | 76.2711 | 195 | Working | 20:30 | 23:30 |
| Test rate set on Data journal L3, Mbps | 110 | Change L3 to try another rate |   | 2026-02-04 | 69.7398 | 165 | Working | 20:45 | 23:15 |
| Worst age at the test rate, leaving out Feb 19, minutes | 0 |   |   | 2026-02-05 | 81.4972 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-02-06 | 78.6037 | 180 | Working | 20:30 | 23:15 |
| Set the appliance bandwidth limit to 150 Mbps before raising the window to 1,024 KB. Without a limit the larger window would burst over the 200 Mbps port and be discarded, the same fault Ontario has. |   |   |   | 2026-02-09 | 81.2674 | 180 | Working | 20:30 | 23:15 |
| The journal is already compressed at source, so an optimizer's "up to 4x" has little to work on, and the limit is a setting we can change for nothing. |   |   |   | 2026-02-10 | 75.5185 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-02-11 | 75.7651 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-02-12 | 61.6283 | 150 | Working | 20:30 | 22:45 |
|   |   |   |   | 2026-02-13 | 78.1324 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-02-16 | 0 | 0 | Holiday | - | - |
|   |   |   |   | 2026-02-17 | 54.8005 | 135 | Working | 20:45 | 22:45 |
|   |   |   |   | 2026-02-18 | 52.509 | 135 | Working | 20:45 | 22:45 |
|   |   |   |   | 2026-02-19 | 60.5102 | 135 | Working | 20:45 | 22:45 |
|   |   |   |   | 2026-02-20 | 92.5255 | 195 | Working | 20:30 | 23:30 |
|   |   |   |   | 2026-02-23 | 62.3256 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-02-24 | 60.7175 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-02-25 | 71.4427 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-02-26 | 74.5685 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-02-27 | 77.9785 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-03-02 | 64.6456 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-03-03 | 83.0059 | 195 | Working | 20:30 | 23:30 |
|   |   |   |   | 2026-03-04 | 64.4081 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-03-05 | 78.9765 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-03-06 | 68.6877 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-03-09 | 71.225 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-03-10 | 67.7285 | 165 | Working | 20:30 | 23:00 |
|   |   |   |   | 2026-03-11 | 78.6026 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-03-12 | 77.955 | 180 | Working | 20:30 | 23:15 |
|   |   |   |   | 2026-03-13 | 83.5678 | 195 | Working | 20:30 | 23:30 |
|   |   |   |   | 2026-03-16 | 78.4616 | 195 | Working | 20:30 | 23:30 |
|   |   |   |   | 2026-03-17 | 64.1874 | 165 | Working | 20:45 | 23:15 |
|   |   |   |   | 2026-03-18 | 80.9391 | 195 | Working | 20:30 | 23:30 |
|   |   |   |   | 2026-03-19 | 78.8942 | 180 | Working | 20:30 | 23:15 |

… (8 more rows in the original file)

**Sheet: Buy**

| What to buy within \$1,900 a month |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices: Westline\_Quote\_Q-88213.pdf section 1, and WAN\_circuit\_inventory.xlsx tab "Other Q2 options" rows 4 to 6. Before taxes and surcharges. |   |   |   |   |   |
| Monthly limit |   | 1900 |   |   |   |
| Ref | What | Added monthly | One-time | Term, months | Does it solve a problem we have? |
| A | Westline, Ontario 100 to 300 Mbps | 640 | 450 | 36 | No. The label copy still overruns the port in every burst, and a free setting fixes it (Ontario tab). |
| B1 | Westline, Dallas 200 to 300 Mbps | 560 | 450 | 36 | No. The busy week fills 96% of it with no room for bursts, and Thanksgiving is busier (Dallas tab). |
| B2 | Westline, Dallas 200 to 500 Mbps | 1150 | 750 | 36 | Yes. Carries the busy week with room to grow and allows failback in time. |
| Bundle | Westline, A and B1 together | 1080 | 0 | 36 | No, for both reasons above. It is \$70 a month cheaper than B2 and solves neither problem. |
| HP-2608 | Highpoint microwave, Vernon roof, 200 Mbps | 690 | 2400 | 36 | Yes. The only option that does not use the cable in E. 26th St. |
| PV-5531 | Palo Verde, Vernon 200 to 500 Mbps | 410 | 0 | 36 | No. Same fiber pair in the same cable. The Dallas end of the tunnel is 200 Mbps anyway. |
| KWX-400 | Kestrel WAN optimizers, Vernon and Dallas | 780 | 0 | 36 | No. Replication is held back by a setting, and its data is already compressed (Replication tab). |
| Packages that could fit |   |   |   |   |   |
| No. | Package | Monthly | One-time | Within limit? | Dallas carries the peak / second path at Vernon / verdict |
| 1 | B2 + HP-2608 | 1840 | 3150 | Yes | Yes / Yes. RECOMMENDED |
| 2 | Bundle + HP-2608 | 1770 | 2400 | Yes | No / Yes. Saves \$70 a month and leaves Dallas full |
| 3 | B1 + HP-2608 | 1250 | 2850 | Yes | No / Yes. Saves \$590 a month and leaves Dallas full |
| 4 | B2 + A | 1790 | 1200 | Yes | Yes / No. One cable cut still stops every site |
| 5 | B2 + PV-5531 | 1560 | 750 | Yes | Yes / No. Same cable |
| 6 | B2 + KWX-400 | 1930 | 750 | No | Yes / No. Over the limit |
| 7 | Bundle + KWX-400 | 1860 | 0 | Yes | No / No |
| 8 | Bundle | 1080 | 0 | Yes | No / No. Westline's offer |
| Recommended package |   |   |   |   |   |
|   | Left under the limit, a month | 60 |   |   |   |
|   | Tax rate on the new charges that would use it up | 0.0326 | If the limit includes taxes, ask for the rates before signing |   |   |
|   | Three-year cost, recurring plus one-time | 69390 |   |   |   |
|   | Highpoint in service if ordered April 17 | 2026-05-15 | 20 business days |   |   |
|   | Dallas 500 in service if accepted April 17 | 2026-06-01 | 30 business days, Memorial Day left out |   |   |
|   | Credits that clause 4.3 would cancel | 1892.5 | Q-88213 section 4.3: credits not yet posted to an invoice, "whether or not requested" |   |   |
| Wording to add to Q-88213 before signing (both parties to initial, clause 4.4) |   |   |   |   |   |
|   | "Item B2 only is ordered. Section 4.3 is deleted in its entirety." |   |   |   |   |
|   | Sending the claim first does not protect it. Only deleting 4.3, or having the credits already posted to an invoice, does. |   |   |   |   |
| Points to confirm |   |   |   |   |   |
|   | Highpoint: have the order state that neither the hop nor the fiber behind it uses Westline or Palo Verde plant. Its description (own tower, own fiber) says so; get it in the contract. |   |   |   |   |
|   | Highpoint: the folder does not say who owns the Vernon roof. If we lease, get the landlord's consent. |   |   |   |   |
|   | Dallas: the new 36-month term runs to about June 2029. Check it against the colocation contract, which is not in the folder. |   |   |   |   |
|   | Palo Verde (\$980 a month, ends 11/30/2027) becomes a third path once Highpoint is in. Review it before it renews. |   |   |   |   |
|   | Wilmington and Commerce have no backup line and none is priced here. |   |   |   |   |

**Sheet: Insurer**

| Insurer statement, DR plan section 8: the three points |   |   |   |   |
|---|---|---|---|---|
| Renewal is due April 30, 2026. Recommendation to Sharon Crawford: do not sign the statement as worded. |   |   |   |   |
| Statement | True today? | Evidence | What makes it true | Earliest date |
| (1) Resume critical systems for all sites within 4 hours, at any time including peak operating load | No | Peak need 287 Mbps against a 200 Mbps line. The November 16 test started WMS, ERP and files in 2 h 50 min, but on a Sunday with 22 testers and a 14 Mbps peak. Print, label images and voice were not tested. DR plan sections 5 and 7. | Dallas at 500 Mbps, our traffic shaping copied to the Dallas router, then a weekday test at full load with all six workloads | Dallas 500 in service about June 1, test after that |
| (2) Lose no more than 15 minutes of transaction data, at any time | No | True at 6 a.m. and most of the day. False on 61 of 61 working weeknights, between about 8:15 PM and midnight, worst 96 minutes (March 30). | Replication limit and window change (no charge), then two weeks of journal showing no evening past 15 minutes | About two weeks after the change; possible by April 30 if done this week |
| (3) Primary site served by two physically separate communications paths | No | Both circuits went down within 5 seconds on February 19 (log lines 1752 and 1754). Palo Verde rents its pair in a 144-count cable cut just west of MH-4417; Westline's RFO says the cut cable was its own, at the same place. | Highpoint microwave in service and tested by failover | May 15 in service, if ordered April 17 |
| Wording Sharon can give the underwriter instead (draft) |   |   |   |   |
| "As of April 2026: (1) Following loss of the primary data room the insured can restart warehouse, ERP and file systems at its Dallas standby site within 4 hours, tested November 16, 2025 at light load. The Dallas connection does not yet carry all sites at peak operating load. An upgrade to 500 Mbps … |   |   |   |   |
| Use the upgrade dates only if both orders are signed. |   |   |   |   |

… (7 more sheets in the original file: Free fixes, Data tickets, Data syslog, Data NMS Ontario, Data capture, Data SNMP, Data journal)
