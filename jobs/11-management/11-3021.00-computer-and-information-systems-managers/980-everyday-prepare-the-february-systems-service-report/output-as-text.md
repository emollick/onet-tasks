# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Monthly\_Systems\_Service\_Report\_2026-02.docx

[Open the file](output/Monthly_Systems_Service_Report_2026-02.docx) · Word document, 116 KB

February 2026  
Prepared for Pell & Harbor Home, Inc. by Rubidoux Distribution Services, Inc.  
Agreement FSA-2025-031, Schedule C  
Keoni Evans, IT Manager, March 3, 2026

#### 1. Summary

We met five of the seven service levels in February and missed two: availability of the warehouse management system (WMS) and on-time ship notices. A credit of **\$470.00** is due and will be applied to your next invoice.

| **What was missed**         | **Target** | **Result** | **Main cause**                                            | **Credit**       |
|-----------------------------|------------|------------|-----------------------------------------------------------|------------------|
| WMS availability (SL-1)     | 99.50%     | 99.40%     | The February 17 outage, 109 of the 138 minutes counted    | 3%, \$282.00     |
| Ship notices on time (SL-4) | 98.0%      | 96.6%      | Large retail orders waiting in a queue, 40 of the 54 late | 2%, \$188.00     |
| **Total credit**            |            |            |                                                           | **5%, \$470.00** |

**Late ship notices.** Large retail orders confirmed in the late afternoon and evening waited behind everything else in a job that ran only every 30 minutes. On the evening of February 20 we set it to run every 10 minutes. None of the 466 ship notices from then to February 28 was late, and the slowest took 26 minutes. The problem is fixed at today’s volumes. Two more steps, due March 10 and March 20, are there to keep it fixed when volumes rise. The plan is in section 3.

**The February 17 outage.** The WMS was down for 1 hour 49 minutes on a Tuesday, and your shipping stopped with it. All direct-to-consumer (DTC) orders due that day still went out. Nine retail orders missed the freight pickup and shipped the next day. The cause was on our side: a password change broke a database backup job, and the warning went to a mailbox no one was reading. Section 5 covers this and the other three P1 incidents, P1 being our most serious level.

**Terms.** The Order Gateway carries orders, acknowledgements and ship notices between your systems and ours. The Client Portal is the website where your staff look up orders and stock. An acknowledgement (997) tells you we received an order. A ship notice (945) tells you it has shipped.

#### 2. Service levels and credit

| **Service level**                | **Target** | **Nov 2025** | **Dec 2025** | **Jan 2026** | **Feb 2026** | **Feb status** |
|----------------------------------|------------|--------------|--------------|--------------|--------------|----------------|
| SL-1 WMS availability            | 99.50%     | 99.68%       | 99.55%       | 99.71%       | **99.40%**   | **Missed**     |
| SL-2 Order Gateway availability  | 99.70%     | 99.91%       | 99.82%       | 99.86%       | **99.80%**   | Met            |
| SL-3 Client Portal availability  | 99.00%     | 99.74%       | 99.61%       | 99.52%       | **99.40%**   | Met            |
| SL-4 Ship notices within 60 min. | 98.0%      | 98.6%        | 98.1%        | 97.1%        | **96.6%**    | **Missed**     |
| SL-5 Acknowledgements in 30 min. | 99.0%      | 99.6%        | 99.2%        | 99.4%        | **99.7%**    | Met            |
| SL-6 Incidents answered in time  | 95.0%      | 97.0%        | 95.3%        | 96.6%        | **96.8%**    | Met            |
| SL-7 Incidents resolved in time  | 90.0%      | 94.1%        | 91.2%        | 93.0%        | **95.1%**    | Met            |

**How the credit was set.** WMS availability is below its 99.50% target but not below 99.00%, which earns 3% of the \$9,400.00 monthly Systems Fee, or \$282.00. Ship notices are below their 98.0% target but not below 96.0%, which earns 2%, or \$188.00. Together that is 5%, or **\$470.00**, under the 15% limit for one month. The other five levels carry no credit this month.

This is the second month in a row that ship notices missed their target, so Schedule C calls for a corrective action plan. It is in section 3. WMS availability met its target in each of the three months before. The workbook that comes with this report shows how each result was worked out.

#### 3. Ship notices: what happened and the plan

In February, 54 of 1,608 ship notices went out more than 60 minutes after the order was confirmed as shipped.

(picture: Bar chart of late ship notices by day in February. Late notices occur on most shipping days up to February 20, with 13 on February 17, and none after February 20.)

*Late ship notices by day, February 2026*

##### Cause

**Large retail orders: 40 late.** Every 30 minutes the job picked up all waiting ship notices and left the biggest orders until last. Each of those takes several minutes. When a wave of retail orders landed late in the day they did not all fit in one run, so some rolled into the next run or the one after. All 40 were retail orders of 150 lines or more confirmed after 4:00 p.m.

**February 17 outage: 13 late.** These were DTC orders confirmed in the 40 minutes after the WMS came back. The ship notice job had stuck and had to be restarted. Notices started moving at 2:16 p.m. and the queue was clear by 2:50 p.m.

**Rejected and sent again: 1 late.** The trading partner rejected the first copy of a smaller retail order’s notice, and we sent it again by hand.

Your retail team reported late notices to us on February 11 (PO 7758) and February 13 (two POs). Both reports came before the change. The workbook lists all 54 late notices by order number, so your team can match them to stores.

In January we said the change would be in by February 13. It went in on February 20, a week late, because it needed more testing with the retail partners’ formats. Of the 40 late retail orders, 18 fell in that extra week.

##### Is it fixed?

At today’s volumes, yes. The large retail orders that were late about half the time are now going out on time. That rests on seven full shipping days so far, so we are not stopping at the one change.

| **Ship notices in February**       | **Sent before the change** | **Late** | **Sent after the change** | **Late** |
|------------------------------------|----------------------------|----------|---------------------------|----------|
| Retail orders of 150 lines or more | 77                         | 40       | 43                        | 0        |
| All other orders                   | 1,065                      | 14       | 423                       | 0        |
| **All ship notices**               | **1,142**                  | **54**   | **466**                   | **0**    |

##### Corrective action plan

| **Step**                                                   | **What it does**                                                     | **Responsible** | **Date** | **Status** |
|------------------------------------------------------------|----------------------------------------------------------------------|-----------------|----------|------------|
| 1\. Run the ship notice job every 10 minutes               | Stops late-day orders piling up                                      | Gary Stephens   | Feb 20   | Done       |
| 2\. Add a restart of the job to the WMS recovery checklist | Prevents a repeat of the delay after the February 17 outage          | Gary Stephens   | Feb 26   | Done       |
| 3\. Alert on any ship notice unsent after 40 minutes       | Leaves 20 minutes to act before a notice is late                     | Gary Stephens   | Mar 10   | Booked     |
| 4\. Separate queue for retail orders of 150 lines or more  | Large orders no longer wait behind the rest, ahead of the summer set | Gary Stephens   | Mar 20   | Booked     |

**How we will both know it worked.** SL-4 is at 98.0% or better for March and again for April, measured as Schedule C sets out. Both reports will show retail orders of 150 lines or more on their own line. If either month falls short, the plan stays open and we will bring you further steps.

#### 4. Downtime and maintenance

These are the outages counted against the service levels.

| **Date and time**                | **Service**   | **Minutes counted** | **Cause**                                                                                                    |
|----------------------------------|---------------|---------------------|--------------------------------------------------------------------------------------------------------------|
| Feb 6, 11:17 to 11:20 a.m.       | WMS           | 3                   | The application restarted itself. It happened once and we found no cause. We are watching it.                |
| Feb 17, 10:42 a.m. to 12:31 p.m. | WMS           | 109                 | Database log disk filled up (P1, section 5)                                                                  |
| Feb 19, 4:31 to 5:12 a.m.        | WMS           | 12                  | Overnight job locked the database (P1, section 5). Counted from 5:00 a.m., when WMS Service Hours start.     |
| Feb 24, 7:40 to 7:54 p.m.        | WMS           | 14                  | Restart for the database patch that fixes the February 19 fault                                              |
| **WMS total**                    |               | **138**             | of 23,040 minutes                                                                                            |
| Feb 8, 1:06 to 4:38 a.m.         | Order Gateway | 38                  | Upgrade ran past its 4:00 a.m. window (P1, section 5)                                                        |
| Feb 12, 2:20 to 2:57 p.m.        | Order Gateway | 37                  | Our security certificate expired (P1, section 5)                                                             |
| Feb 26, 3:14 to 3:20 a.m.        | Order Gateway | 6                   | Main internet circuit dropped and we moved to the backup. No messages were in transit.                       |
| **Order Gateway total**          |               | **81**              | of 40,320 minutes                                                                                            |
| Feb 3, 9:12 to 10:14 a.m.        | Client Portal | 62                  | Web server ran out of memory when several people ran large exports at once. More memory goes in on March 11. |
| Feb 11, 8:05 to 8:41 p.m.        | Client Portal | 36                  | Portal release 4.8                                                                                           |
| Feb 17, 10:44 a.m. to 12:33 p.m. | Client Portal | 109                 | Same outage as the WMS. The portal reads the same database.                                                  |
| Feb 24, 7:41 to 7:54 p.m.        | Client Portal | 13                  | Same restart as the WMS                                                                                      |
| Feb 27, 1:20 to 1:41 p.m.        | Client Portal | 21                  | Same memory fault as February 3                                                                              |
| **Client Portal total**          |               | **241**             | of 40,320 minutes                                                                                            |

Two planned jobs are counted because you had less than five business days’ written notice. The February 11 portal release was brought forward at your planning team’s request, with notice on February 9. The February 24 restart was an urgent fix, and we called your team about it the same day. Leaving either one out would not change which service levels were met or the credit.

Scheduled Maintenance, with at least five business days’ notice, is not counted:

| **Window used**           | **Work**                                    | **Service and minutes down**                 |
|---------------------------|---------------------------------------------|----------------------------------------------|
| Feb 8, 1:06 to 4:00 a.m.  | Gateway upgrade, the part inside its window | Order Gateway 174                            |
| Feb 15, 9:12 to 9:54 p.m. | Database password change                    | WMS 42                                       |
| Feb 20, 7:02 to 7:08 p.m. | Ship notice job change                      | Order Gateway 6                              |
| Feb 22, 1:02 to 4:21 a.m. | Monthly patching                            | WMS 199, Order Gateway 17, Client Portal 126 |

**Slow periods, reported but not counted.** The WMS was slow on February 4 (26 minutes) and February 26 (14 minutes). The portal was slow during the February 19 outage (39 minutes). On February 17 the gateway’s outgoing queue was backed up from 10:45 a.m. to 2:50 p.m.

**Label printing.** On February 13 no pack station could print labels until a stuck print queue was cleared, 30 minutes after it was reported. The print server is not one of the three services measured for availability. We handled it as a P2 incident.

#### 5. P1 incidents

There were four. All were resolved within the four-hour limit. Three were answered within 15 minutes and one, on February 19, was not.

##### February 17: WMS down, shipping stopped

*Answered in 5 minutes, resolved in 1 hour 59 minutes. WMS down 10:42 a.m. to 12:31 p.m.*

**Cause.** On Sunday, February 15, we changed the database passwords. One job that backs up the database logs was not on our list and kept the old password, so it failed every hour from 10:00 p.m. Those backups are what clear the log disk. It filled in about 37 hours and the database stopped. The failed backups raised no alarm, and the disk warning at 6:20 a.m. on Tuesday went to an old mailbox no one was reading. The disk was also small for the spring volume.

**Effect on you.** Nothing could be picked, packed or confirmed for 1 hour 49 minutes. We held the parcel pickup to 6:30 p.m. and all DTC orders due that day went out. Nine retail orders missed the freight pickup and shipped on Wednesday, February 18. Thirteen ship notices were late. Stock counts for 11 SKUs were off and were corrected by February 19. No data was lost.

**Corrective action.** Disk and failed-job alerts now go to the on-call phone (February 20). The ship notice restart is on the recovery checklist (February 26). A temporary disk is in place, and permanent storage goes in on March 15, moved up from March 27. By March 13 we will have a full list of the jobs that use each system password, to be checked at every password change.

##### February 19: WMS down before the early shift

*Answered in 22 minutes, over the 15-minute limit. Resolved in 47 minutes. WMS down 4:31 to 5:12 a.m.*

**Cause.** An overnight stock sync job locked the database. Our first page to the on-call phone did not go through. The second was answered at 4:55 a.m.

**Effect on you.** The early shift could not log in until 5:12 a.m., and 14 order lines in the first wave were left without stock assigned until just after noon. The day’s shipping went out on time.

**Corrective action.** Pages now call both on-call people at once (February 20). The database vendor’s patch for the lock went in on February 24.

##### February 12: Order Gateway refusing connections

*Answered in 5 minutes, resolved in 41 minutes. Gateway down 2:20 to 2:57 p.m.*

**Cause.** Our security certificate expired. The renewal reminder was still going to someone who left the company last year.

**Effect on you.** Three orders and three ship notices waited. All went through once the gateway was back, and none was late under the service levels.

**Corrective action.** All certificates are now on a shared calendar with warnings 30 days ahead (February 18).

##### February 8: Order Gateway upgrade ran over

*Answered at once, resolved in 38 minutes. Gateway down past its window from 4:00 to 4:38 a.m.*

**Cause.** Trading partner certificates had to be loaded again by hand after the upgrade, and that took longer than the window allowed.

**Effect on you.** No orders came in during the outage and none were lost. On Monday, February 9, six retail orders were held until 12:10 p.m. because a carrier code was not mapped after the upgrade.

**Corrective action.** Loading certificates is now on the upgrade checklist.

#### 6. Volumes and incidents

| **Measure**                            | **Dec 2025** | **Jan 2026** | **Feb 2026** |
|----------------------------------------|--------------|--------------|--------------|
| Orders received and acknowledged (997) | 2,016        | 1,742        | 1,616        |
| Ship notices sent (945)                | 2,047        | 1,688        | 1,608        |
| Ship notices late                      | 39           | 49           | 54           |
| Incidents opened                       | 64           | 58           | 62           |
| Incidents resolved                     | 66           | 57           | 61           |
| Incidents open at month end            | 4            | 5            | 6            |
| Service requests opened                | 41           | 33           | 34           |
| Service requests open at month end     | 3            | 2            | 4            |

Label printers at pack stations 12 to 15 caused 12 of the 62 incidents, up from 9 in January. The replacements were due February 27 and are back-ordered. The vendor has confirmed delivery on March 11 and we will install them on March 13. Station 12 has been closed since February 25 and its packer is working at station 16.

**Answered late (2 of 62).** The February 19 P1 above, and the February 17 portal outage ticket, answered in 2 hours 6 minutes against a limit of 1 hour.

**Resolved late (3 of 61).** The nine retail orders that did not close on February 17, a station 12 printer fault opened February 10, and a portal export that cut off item descriptions, opened January 21.

Incidents open at February 28, with their age in days:

| **Ticket** | **Issue**                        | **Priority** | **Opened** | **Days** | **Due** | **Next step**          |
|------------|----------------------------------|--------------|------------|----------|---------|------------------------|
| SD-40930   | Evening shipments show next day  | P3           | Jan 22     | 37       | Jan 27  | Vendor fix Mar 18      |
| SD-41407   | Oversize box for king duvet sets | P3           | Feb 18     | 10       | Feb 23  | Setting fixed by Mar 6 |
| SD-41519   | No carrier name on ship notice   | P4           | Feb 23     | 5        | Mar 9   | With Gary Stephens     |
| SD-41573   | Station 12 printer down          | P3           | Feb 25     | 3        | Mar 2   | New printer Mar 13     |
| SD-41592   | Pick path passes aisle 14 twice  | P4           | Feb 25     | 3        | Mar 11  | With Dylan Lucas       |
| SD-41672   | PO 7840 accepted, not in the WMS | P3           | Feb 27     | 1        | Mar 4   | With Gary Stephens     |

SD-40930, SD-41407 and SD-41573 are past their limits. Each will count as late in SL-7 for the month it is resolved.

#### 7. Changes

##### Made in February

| **Date** | **Change**                                            | **Service**        |
|----------|-------------------------------------------------------|--------------------|
| Feb 4    | Spring SKU fields added to the item master            | WMS                |
| Feb 8    | Operating system and security upgrade                 | Order Gateway      |
| Feb 10   | Carrier codes mapped for the new retail routing guide | Order Gateway      |
| Feb 11   | Release 4.8: saved reports and date filters           | Client Portal      |
| Feb 12   | Expired certificate replaced (emergency)              | Order Gateway      |
| Feb 15   | Database passwords changed                            | WMS                |
| Feb 17   | Temporary log disk added (emergency)                  | WMS                |
| Feb 19   | Self-service password reset                           | Client Portal      |
| Feb 20   | Disk and failed-job alerts sent to the on-call phone  | Monitoring         |
| Feb 20   | Ship notice job set to run every 10 minutes           | Order Gateway      |
| Feb 22   | Monthly patching                                      | All three          |
| Feb 24   | Database patch for the February 19 fault (emergency)  | WMS, Client Portal |

Two changes moved to March: the portal memory increase, first booked for February 27, and a wireless channel change in aisles 18 to 26.

##### Planned for March

| **Date and window**        | **Work**                                 | **Downtime expected**   | **Written notice** |
|----------------------------|------------------------------------------|-------------------------|--------------------|
| Mar 8, 1:00 to 6:00 a.m.   | Clock change: watch overnight jobs       | None                    | Not needed         |
| Mar 10, 6:00 to 7:00 p.m.  | Alert for ship notices unsent at 40 min. | None                    | Not needed         |
| Mar 11, 8:00 to 9:00 p.m.  | Portal memory increase                   | Portal, about 20 min.   | Sent Mar 2         |
| Mar 15, 1:00 to 5:00 a.m.  | Permanent storage, WMS database          | WMS, portal, up to 4 hr | Sent Mar 2         |
| Mar 18, 9:30 to 11:00 p.m. | Wireless channels, aisles 18 to 26       | None                    | Not needed         |
| Mar 20, 7:00 to 7:30 p.m.  | Separate queue for large retail orders   | Gateway, about 10 min.  | By Mar 11          |
| Mar 22, 1:00 to 5:00 a.m.  | Monthly patching                         | All three, up to 4 hr   | By Mar 12          |

#### 8. Backups

All 28 nightly full backups of the WMS database completed, and a test restore on February 21 succeeded. The hourly log backups failed from 10:00 p.m. on February 15 to 12:15 p.m. on February 17. Had we needed to restore during those 38 hours, we could only have gone back to the last nightly backup. We did not need to, and log backups have run without a failure since.

#### 9. Actions

Open actions:

| **No.** | **Action**                                                      | **Owner**       | **Due**             |
|---------|-----------------------------------------------------------------|-----------------|---------------------|
| 26-02   | Replace label printers at pack stations 12 to 15                | Sergio Ross     | Mar 13 (was Feb 27) |
| 26-03   | Permanent storage for the WMS database and logs                 | Russell Jenkins | Mar 15 (was Mar 27) |
| 26-05   | Correct box size setting for king duvet sets                    | Dylan Lucas     | Mar 6               |
| 26-06   | Alert on ship notices unsent after 40 minutes                   | Gary Stephens   | Mar 10              |
| 26-07   | Add memory to the portal web server                             | Dylan Lucas     | Mar 11              |
| 26-08   | List of jobs using each system password, checked at each change | Russell Jenkins | Mar 13              |
| 26-09   | Correct portal ship date for evening shipments (vendor release) | Dylan Lucas     | Mar 18              |
| 26-10   | Separate ship notice queue for retail orders of 150+ lines      | Gary Stephens   | Mar 20              |

Closed from the January report: 26-01, ship notice job every 10 minutes (February 20, due February 13), and 26-04, self-service password reset (February 19, due February 20).

## Systems\_Service\_Report\_2026-02\_Workings.xlsx

[Open the file](output/Systems_Service_Report_2026-02_Workings.xlsx) · Excel workbook, 289 KB

**Sheet: Results**

| Results and credit, February 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pell &amp; Harbor Home, Inc. Agreement FSA-2025-031, Schedule C. Every February figure on this sheet is a formula that reads from the sheets behind it. |   |   |   |   |   |   |   |   |   |
| Service level | Target | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Status | Credit | Credit amount | Where it comes from |
| SL-1 WMS availability | 0.995 | 0.9968 | 0.9955 | 0.9971 | 0.994 | Missed | 0.03 | 282 | Availability: 138 of 23,040 minutes down |
| SL-2 Order Gateway availability | 0.997 | 0.9991 | 0.9982 | 0.9986 | 0.998 | Met | 0 | 0 | Availability: 81 of 40,320 minutes down |
| SL-3 Client Portal availability | 0.99 | 0.9974 | 0.9961 | 0.9952 | 0.994 | Met | 0 | 0 | Availability: 241 of 40,320 minutes down |
| SL-4 Ship notices on time | 0.98 | 0.986 | 0.981 | 0.971 | 0.9664 | Missed | 0.02 | 188 | Ship notices: 54 of 1,608 late |
| SL-5 Acknowledgements on time | 0.99 | 0.996 | 0.992 | 0.994 | 0.9969 | Met | 0 | 0 | Ship notices: 5 of 1,616 late |
| SL-6 Incident response | 0.95 | 0.97 | 0.953 | 0.966 | 0.9677 | Met | 0 | 0 | Tickets: 2 of 62 late |
| SL-7 Incident resolution | 0.9 | 0.941 | 0.912 | 0.93 | 0.9508 | Met | 0 | 0 | Tickets: 3 of 61 late |
| Credit due on the next invoice |   |   |   |   |   |   | 0.05 | 470 | Monthly Systems Fee \$9,400.00, most credit in a month 15% |
| What is in this workbook |   |   |   |   |   |   |   |   |   |
| Availability | Every outage of the WMS, Order Gateway and Client Portal, with the minutes counted and why |   |   |   |   |   |   |   |   |
| Ship notices | How SL-4 and SL-5 were worked out, the causes, and results before and after the February 20 change |   |   |   |   |   |   |   |   |
| Late ship notices | The 54 late ship notices, order by order |   |   |   |   |   |   |   |   |
| Tickets | Every ticket, with response and resolution times measured the Schedule C way |   |   |   |   |   |   |   |   |
| Volumes | Message and ticket counts for three months |   |   |   |   |   |   |   |   |
| Rules | Targets, limits and credit rates from Schedule C, and how we counted |   |   |   |   |   |   |   |   |
| Data 945, Data 997 | The gateway log |   |   |   |   |   |   |   |   |
| Blue figures are records or contract values. Black figures are formulas. |   |   |   |   |   |   |   |   |   |

**Sheet: Availability**

| Availability: every outage and what was counted |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-1, SL-2 and SL-3. Times are Pacific. Blue cells are records from monitoring and the change calendar; black cells are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |
| Service | Total minutes | Minutes down, counted | Result | Target | Status |   |   |   |   |   |   |   |
| WMS | 23040 | 138 | 0.994 | 0.995 | Missed |   |   |   |   |   |   |   |
| Order Gateway | 40320 | 81 | 0.998 | 0.997 | Met |   |   |   |   |   |   |   |
| Client Portal | 40320 | 241 | 0.994 | 0.99 | Met |   |   |   |   |   |   |   |
| Service | Start | End | State | Minutes on the clock | Maintenance window opened | Maintenance window closed | Notice sent | Full business days of notice | Scheduled? | Minutes in measured hours | Minutes counted | What happened |
| WMS | 2026-02-04 15:05 | 2026-02-04 15:31 | Slow | 26 |   |   |   |   | No | 26 | 0 | Screens slow to respond. Listed only. |
| WMS | 2026-02-05 22:31 | 2026-02-05 22:38 | Down | 7 |   |   |   |   | No | 0 | 0 | Application service restarted. Outside WMS Service Hours. |
| WMS | 2026-02-06 11:17 | 2026-02-06 11:20 | Down | 3 |   |   |   |   | No | 3 | 3 | Application service restarted itself. No cause found, being watched. |
| WMS | 2026-02-10 13:44 | 2026-02-10 13:45 | Down | 1 |   |   |   |   | No | 1 | 0 | One missed check, under two minutes. |
| WMS | 2026-02-15 21:12 | 2026-02-15 21:54 | Down | 42 | 2026-02-15 21:00 | 2026-02-15 23:00 | 2026-02-05 | 6 | Yes | 0 | 0 | Password change (CHG-2614). Sunday, outside WMS Service Hours, and Scheduled. |
| WMS | 2026-02-17 10:42 | 2026-02-17 12:31 | Down | 109 |   |   |   |   | No | 109 | 109 | Database log disk filled up. |
| WMS | 2026-02-19 04:31 | 2026-02-19 05:12 | Down | 41 |   |   |   |   | No | 12 | 12 | Overnight stock sync job locked the database. Counted from 5:00 a.m., when Service Hours start. |
| WMS | 2026-02-22 01:02 | 2026-02-22 04:21 | Down | 199 | 2026-02-22 01:00 | 2026-02-22 05:00 | 2026-02-12 | 6 | Yes | 0 | 0 | Monthly patching (CHG-2619). Sunday, outside WMS Service Hours, and Scheduled. |
| WMS | 2026-02-24 19:40 | 2026-02-24 19:54 | Down | 14 | 2026-02-24 19:30 | 2026-02-24 20:30 | 2026-02-24 | 0 | No | 14 | 14 | Database patch and restart (CHG-2622). Same-day notice, so counted. |
| WMS | 2026-02-26 16:48 | 2026-02-26 17:02 | Slow | 14 |   |   |   |   | No | 14 | 0 | Screens slow to respond. Listed only. |
| Order Gateway | 2026-02-08 01:06 | 2026-02-08 04:38 | Down | 212 | 2026-02-08 01:00 | 2026-02-08 04:00 | 2026-01-29 | 6 | Yes | 212 | 38 | Gateway upgrade (CHG-2607). Ran 38 minutes past its window. |
| Order Gateway | 2026-02-12 14:20 | 2026-02-12 14:57 | Down | 37 |   |   |   |   | No | 37 | 37 | Our security certificate expired. |
| Order Gateway | 2026-02-17 10:45 | 2026-02-17 14:50 | Slow | 245 |   |   |   |   | No | 245 | 0 | Ship notice queue backed up after the outage. Listed only. |
| Order Gateway | 2026-02-20 19:02 | 2026-02-20 19:08 | Down | 6 | 2026-02-20 19:00 | 2026-02-20 19:30 | 2026-02-11 | 6 | Yes | 6 | 0 | Ship notice job change (CHG-2616). Scheduled. |
| Order Gateway | 2026-02-22 01:02 | 2026-02-22 01:19 | Down | 17 | 2026-02-22 01:00 | 2026-02-22 05:00 | 2026-02-12 | 6 | Yes | 17 | 0 | Monthly patching (CHG-2619). Scheduled. |
| Order Gateway | 2026-02-26 03:14 | 2026-02-26 03:20 | Down | 6 |   |   |   |   | No | 6 | 6 | Main internet circuit dropped, moved to backup circuit. |
| Client Portal | 2026-02-03 09:12 | 2026-02-03 10:14 | Down | 62 |   |   |   |   | No | 62 | 62 | Web server ran out of memory. |
| Client Portal | 2026-02-11 20:05 | 2026-02-11 20:41 | Down | 36 | 2026-02-11 20:00 | 2026-02-11 21:00 | 2026-02-09 | 1 | No | 36 | 36 | Portal release 4.8 (CHG-2611). One full business day of notice, so counted. |
| Client Portal | 2026-02-14 02:30 | 2026-02-14 02:31 | Down | 1 |   |   |   |   | No | 1 | 0 | One missed check, under two minutes. |
| Client Portal | 2026-02-17 10:44 | 2026-02-17 12:33 | Down | 109 |   |   |   |   | No | 109 | 109 | Portal reads the same database as the WMS. |
| Client Portal | 2026-02-19 04:33 | 2026-02-19 05:12 | Slow | 39 |   |   |   |   | No | 39 | 0 | Slow during the WMS outage. Listed only. |
| Client Portal | 2026-02-22 01:04 | 2026-02-22 03:10 | Down | 126 | 2026-02-22 01:00 | 2026-02-22 05:00 | 2026-02-12 | 6 | Yes | 126 | 0 | Monthly patching (CHG-2619). Scheduled. |
| Client Portal | 2026-02-24 19:41 | 2026-02-24 19:54 | Down | 13 | 2026-02-24 19:30 | 2026-02-24 20:30 | 2026-02-24 | 0 | No | 13 | 13 | Database patch and restart (CHG-2622). Same-day notice, so counted. |
| Client Portal | 2026-02-27 13:20 | 2026-02-27 13:41 | Down | 21 |   |   |   |   | No | 21 | 21 | Web server ran out of memory. |
| Shaded rows were counted against the service level. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ship notices**

| Ship notices and acknowledgements |   |   |   |   |   |
|---|---|---|---|---|---|
| SL-4 and SL-5. Counts read from the two data sheets. |   |   |   |   |   |
| Measure | Ship notices (945) | Acknowledgements (997) |   |   |   |
| Messages in the log | 1619 | 1616 |   |   |   |
| Less voided | 11 | 0 |   |   |   |
| Counted | 1608 | 1616 |   |   |   |
| Late | 54 | 5 |   |   |   |
| On time | 1554 | 1611 |   |   |   |
| Result | 0.9664 | 0.9969 |   |   |   |
| Target | 0.98 | 0.99 |   |   |   |
| Status | Missed | Met |   |   |   |
| Why ship notices were late |   |   |   |   |   |
| Cause | Late | Share of late |   |   |   |
| Large retail order waited behind others | 40 | 0.7407 |   |   |   |
| February 17 outage | 13 | 0.2407 |   |   |   |
| Rejected, then sent again | 1 | 0.0185 |   |   |   |
| Total | 54 | 1 |   |   |   |
| Before and after the ship notice job change (February 20, 7:08 p.m.) |   |   |   |   |   |
| By time of ship confirmation | Sent before | Late before | Sent after | Late after | Longest after, minutes |
| All ship notices | 1142 | 54 | 466 | 0 | 26 |
| Retail orders of 150 lines or more | 77 | 40 | 43 | 0 | 26 |
| All other retail orders | 230 | 1 | 95 | 0 | 12 |
| DTC orders | 835 | 13 | 328 | 0 | 12 |
| By day of ship confirmation |   |   |   |   |   |
| Day | Sent | Late | On time |   |   |
| 2026-02-02 | 80 | 2 | 0.975 |   |   |
| 2026-02-03 | 58 | 0 | 1 |   |   |
| 2026-02-04 | 64 | 2 | 0.9688 |   |   |
| 2026-02-05 | 61 | 1 | 0.9836 |   |   |
| 2026-02-06 | 75 | 3 | 0.96 |   |   |
| 2026-02-07 | 67 | 3 | 0.9552 |   |   |
| 2026-02-09 | 81 | 1 | 0.9877 |   |   |
| 2026-02-10 | 45 | 1 | 0.9778 |   |   |
| 2026-02-11 | 66 | 1 | 0.9848 |   |   |
| 2026-02-12 | 69 | 4 | 0.942 |   |   |
| 2026-02-13 | 72 | 4 | 0.9444 |   |   |
| 2026-02-14 | 60 | 5 | 0.9167 |   |   |
| 2026-02-16 | 81 | 5 | 0.9383 |   |   |
| 2026-02-17 | 61 | 13 | 0.7869 |   |   |
| 2026-02-18 | 62 | 3 | 0.9516 |   |   |
| 2026-02-19 | 67 | 5 | 0.9254 |   |   |
| 2026-02-20 | 76 | 1 | 0.9868 |   |   |
| 2026-02-21 | 65 | 0 | 1 |   |   |
| 2026-02-23 | 76 | 0 | 1 |   |   |
| 2026-02-24 | 51 | 0 | 1 |   |   |
| 2026-02-25 | 57 | 0 | 1 |   |   |
| 2026-02-26 | 67 | 0 | 1 |   |   |
| 2026-02-27 | 68 | 0 | 1 |   |   |
| 2026-02-28 | 79 | 0 | 1 |   |   |
| Total | 1608 | 54 | 0.9664 |   |   |

**Sheet: Late ship notices**

| The 54 late ship notices |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each ship notice sent more than 60 minutes after ship confirmation. References are the order numbers in the gateway log; our log does not hold your PO or store numbers. |   |   |   |   |   |   |
| Order | Channel | Lines | Ship confirmed | Sent | Minutes to send | Cause |
| PHH418547 | Retail | 275 | 2026-02-02 17:31 | 2026-02-02 19:07 | 96 | Large retail order waited behind others |
| PHH418611 | Retail | 207 | 2026-02-02 18:53 | 2026-02-02 20:03 | 70 | Large retail order waited behind others |
| PHH418849 | Retail | 190 | 2026-02-04 18:19 | 2026-02-04 20:14 | 115 | Large retail order waited behind others |
| PHH418839 | Retail | 160 | 2026-02-04 20:07 | 2026-02-04 22:15 | 128 | Large retail order waited behind others |
| PHH418978 | Retail | 247 | 2026-02-05 16:28 | 2026-02-05 17:45 | 77 | Large retail order waited behind others |
| PHH419079 | Retail | 229 | 2026-02-06 18:00 | 2026-02-06 19:21 | 81 | Large retail order waited behind others |
| PHH419095 | Retail | 160 | 2026-02-06 18:29 | 2026-02-06 20:20 | 111 | Large retail order waited behind others |
| PHH419084 | Retail | 270 | 2026-02-06 19:02 | 2026-02-06 20:25 | 83 | Large retail order waited behind others |
| PHH419260 | Retail | 156 | 2026-02-07 16:20 | 2026-02-07 17:36 | 76 | Large retail order waited behind others |
| PHH419122 | Retail | 217 | 2026-02-07 16:23 | 2026-02-07 18:09 | 106 | Large retail order waited behind others |
| PHH419254 | Retail | 304 | 2026-02-07 19:38 | 2026-02-07 22:05 | 147 | Large retail order waited behind others |
| PHH419392 | Retail | 156 | 2026-02-09 20:02 | 2026-02-09 21:26 | 84 | Large retail order waited behind others |
| PHH419411 | Retail | 203 | 2026-02-10 18:06 | 2026-02-10 20:27 | 141 | Large retail order waited behind others |
| PHH419647 | Retail | 193 | 2026-02-11 16:23 | 2026-02-11 17:42 | 79 | Large retail order waited behind others |
| PHH419794 | Retail | 160 | 2026-02-12 18:29 | 2026-02-12 19:38 | 69 | Large retail order waited behind others |
| PHH419762 | Retail | 203 | 2026-02-12 19:07 | 2026-02-12 20:37 | 90 | Large retail order waited behind others |
| PHH419726 | Retail | 480 | 2026-02-12 19:16 | 2026-02-12 20:54 | 98 | Large retail order waited behind others |
| PHH419746 | Retail | 167 | 2026-02-12 19:51 | 2026-02-12 21:00 | 69 | Large retail order waited behind others |
| PHH419883 | Retail | 227 | 2026-02-13 16:13 | 2026-02-13 18:06 | 113 | Large retail order waited behind others |
| PHH419891 | Retail | 365 | 2026-02-13 16:34 | 2026-02-13 17:54 | 80 | Large retail order waited behind others |
| PHH419768 | Retail | 343 | 2026-02-13 17:16 | 2026-02-13 19:33 | 137 | Large retail order waited behind others |
| PHH419897 | Retail | 178 | 2026-02-13 20:01 | 2026-02-13 22:20 | 139 | Large retail order waited behind others |
| PHH419878 | Retail | 168 | 2026-02-14 16:40 | 2026-02-14 18:43 | 123 | Large retail order waited behind others |
| PHH419918 | Retail | 324 | 2026-02-14 18:09 | 2026-02-14 20:10 | 121 | Large retail order waited behind others |
| PHH419902 | Retail | 182 | 2026-02-14 18:34 | 2026-02-14 20:13 | 99 | Large retail order waited behind others |
| PHH419870 | Retail | 211 | 2026-02-14 19:20 | 2026-02-14 21:42 | 142 | Large retail order waited behind others |
| PHH419876 | Retail | 156 | 2026-02-14 19:56 | 2026-02-14 22:06 | 130 | Large retail order waited behind others |
| PHH420022 | Retail | 86 | 2026-02-16 16:58 | 2026-02-16 18:07 | 69 | Rejected, then sent again |
| PHH420192 | Retail | 180 | 2026-02-16 17:42 | 2026-02-16 19:15 | 93 | Large retail order waited behind others |
| PHH420154 | Retail | 480 | 2026-02-16 19:03 | 2026-02-16 20:47 | 104 | Large retail order waited behind others |
| PHH420134 | Retail | 292 | 2026-02-16 19:53 | 2026-02-16 21:03 | 70 | Large retail order waited behind others |
| PHH420147 | Retail | 199 | 2026-02-16 20:03 | 2026-02-16 22:34 | 151 | Large retail order waited behind others |
| PHH420483 | DTC | 2 | 2026-02-17 12:38 | 2026-02-17 14:17 | 99 | February 17 outage |
| PHH420365 | DTC | 4 | 2026-02-17 12:40 | 2026-02-17 14:47 | 127 | February 17 outage |
| PHH420480 | DTC | 1 | 2026-02-17 12:40 | 2026-02-17 14:27 | 107 | February 17 outage |
| PHH420511 | DTC | 5 | 2026-02-17 12:42 | 2026-02-17 14:22 | 100 | February 17 outage |
| PHH420406 | DTC | 1 | 2026-02-17 12:49 | 2026-02-17 14:50 | 121 | February 17 outage |
| PHH420472 | DTC | 1 | 2026-02-17 12:54 | 2026-02-17 14:39 | 105 | February 17 outage |
| PHH420461 | DTC | 3 | 2026-02-17 12:59 | 2026-02-17 14:43 | 104 | February 17 outage |
| PHH420498 | DTC | 2 | 2026-02-17 12:59 | 2026-02-17 14:27 | 88 | February 17 outage |
| PHH420433 | DTC | 1 | 2026-02-17 13:01 | 2026-02-17 14:41 | 100 | February 17 outage |
| PHH420504 | DTC | 1 | 2026-02-17 13:02 | 2026-02-17 14:27 | 85 | February 17 outage |
| PHH420481 | DTC | 1 | 2026-02-17 13:05 | 2026-02-17 14:21 | 76 | February 17 outage |
| PHH420497 | DTC | 5 | 2026-02-17 13:05 | 2026-02-17 14:16 | 71 | February 17 outage |
| PHH420440 | DTC | 5 | 2026-02-17 13:11 | 2026-02-17 14:17 | 66 | February 17 outage |
| PHH420469 | Retail | 172 | 2026-02-18 16:19 | 2026-02-18 18:09 | 110 | Large retail order waited behind others |
| PHH420447 | Retail | 299 | 2026-02-18 17:02 | 2026-02-18 18:32 | 90 | Large retail order waited behind others |
| PHH420434 | Retail | 194 | 2026-02-18 19:13 | 2026-02-18 21:43 | 150 | Large retail order waited behind others |
| PHH420391 | Retail | 309 | 2026-02-19 17:37 | 2026-02-19 19:37 | 120 | Large retail order waited behind others |
| PHH420417 | Retail | 290 | 2026-02-19 17:51 | 2026-02-19 20:19 | 148 | Large retail order waited behind others |
| PHH420554 | Retail | 169 | 2026-02-19 18:42 | 2026-02-19 20:36 | 114 | Large retail order waited behind others |
| PHH420570 | Retail | 251 | 2026-02-19 18:51 | 2026-02-19 20:20 | 89 | Large retail order waited behind others |
| PHH420613 | Retail | 156 | 2026-02-19 19:02 | 2026-02-19 20:09 | 67 | Large retail order waited behind others |
| PHH420579 | Retail | 247 | 2026-02-20 18:36 | 2026-02-20 20:01 | 85 | Large retail order waited behind others |

**Sheet: Tickets**

| Tickets: response and resolution |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-6 and SL-7, from the ticket export of February 28, 11:59 p.m. P1 is measured in clock time, all others in Desk Hours (7 a.m. to 6 p.m., Monday to Friday). Filter on the last columns to see what was counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   | Response | Resolution |   |   |   |   |   |   |   |   |   |   |   |
| Incidents counted |   |   | 62 | 61 |   |   |   |   |   |   |   |   |   |   |   |
| Within the limit |   |   | 60 | 58 |   |   |   |   |   |   |   |   |   |   |   |
| Result |   |   | 0.9677 | 0.9508 |   |   |   |   |   |   |   |   |   |   |   |
| Target |   |   | 0.95 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| Status |   |   | Met | Met |   |   |   |   |   |   |   |   |   |   |   |
| Response counts incidents opened in February. Resolution counts incidents resolved in February, whenever opened. Shaded rows missed a limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Type | Priority | Category | Summary | Requested by | Opened | First response | Resolved | Waiting on client, desk hours | Status | Incident counted | Opened in Feb | Response minutes | Response in time | Resolved in Feb |
| SD-40924 | Incident | P4 | Client Portal | Order export to CSV cuts item description at 30 characters | PHH customer service | 2026-01-21 13:20 | 2026-01-21 16:25 | 2026-02-06 12:20 | 0 | Resolved | 1 | 0 | 185 | Yes | 1 |
| SD-40930 | Incident | P3 | Client Portal | Ship date on order detail page shows next day for evening shipments | PHH customer service | 2026-01-22 10:05 | 2026-01-22 11:41 |   | 0 | Open | 1 | 0 | 96 | Yes | 0 |
| SD-40932 | Service Request |   | Service request | Add two pack stations to label print group | RDS pack line | 2026-01-27 11:15 | 2026-01-27 12:17 |   | 0 | Open | 0 | 0 |   |   | 0 |
| SD-40939 | Incident | P3 | Inventory | 846 file shows negative on-hand for 3 SKUs after cycle count | PHH planning | 2026-01-28 09:48 | 2026-01-28 10:58 | 2026-02-02 12:18 | 6 | Resolved | 1 | 0 | 70 | Yes | 1 |
| SD-40947 | Incident | P3 | Label printing | Pack station 14 printer skipping every other label | RDS pack line | 2026-01-29 14:31 | 2026-01-29 15:23 | 2026-02-02 11:43 | 0 | Resolved | 1 | 0 | 52 | Yes | 1 |
| SD-40952 | Service Request |   | Service request | Monthly SKU velocity report, January | PHH planning | 2026-01-30 09:20 | 2026-01-30 11:20 | 2026-02-02 12:20 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-40960 | Incident | P2 | RF / handheld | 4 handhelds in aisle 20s will not join wireless after battery swap | RDS shipping | 2026-01-30 16:10 | 2026-01-30 16:31 | 2026-02-02 10:16 | 0 | Resolved | 1 | 0 | 21 | Yes | 1 |
| SD-40970 | Incident | P3 | Label printing | Pack station 12 printer faded barcode, carrier rejecting labels | RDS pack line | 2026-02-02 07:42 | 2026-02-02 08:20 | 2026-02-02 17:06 | 0 | Resolved | 1 | 1 | 38 | Yes | 1 |
| SD-40977 | Service Request |   | Service request | Portal login for new customer service rep | PHH customer service | 2026-02-02 09:10 | 2026-02-02 10:20 | 2026-02-02 15:10 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-40988 | Incident | P3 | EDI / orders | PO 7714 came in with ship-to store number not on file | PHH retail accounts | 2026-02-02 10:15 | 2026-02-02 11:19 | 2026-02-03 10:15 | 8.5 | Resolved | 1 | 1 | 64 | Yes | 1 |
| SD-40999 | Incident | P4 | WMS | Spelling error on packing slip footer | PHH customer service | 2026-02-02 13:55 | 2026-02-02 17:55 | 2026-02-06 07:55 | 0 | Resolved | 1 | 1 | 240 | Yes | 1 |
| SD-41009 | Service Request |   | Service request | Load 14 new spring SKUs, bedding | PHH planning | 2026-02-02 15:30 | 2026-02-02 17:05 | 2026-02-04 14:30 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41015 | Incident | P2 | Client Portal | Portal not loading, error 503 | PHH customer service | 2026-02-03 09:15 | 2026-02-03 09:24 | 2026-02-03 10:39 | 0 | Resolved | 1 | 1 | 9 | Yes | 1 |
| SD-41021 | Incident | P2 | Client Portal | Cannot log in to portal - 503 page | PHH planning | 2026-02-03 09:22 | 2026-02-03 09:36 | 2026-02-03 09:42 | 0 | Closed - Duplicate | 0 | 0 |   |   | 0 |
| SD-41032 | Service Request |   | Service request | Resend 846 for 02/02 | PHH planning | 2026-02-03 11:05 | 2026-02-03 11:40 | 2026-02-03 12:35 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41038 | Incident | P3 | Label printing | Pack station 13 printer offline after ribbon change | RDS pack line | 2026-02-03 14:08 | 2026-02-03 14:53 | 2026-02-03 16:44 | 0 | Resolved | 1 | 1 | 45 | Yes | 1 |
| SD-41048 | Incident | P3 | WMS | Wave 2 released without two rush DTC orders | RDS pack line | 2026-02-04 08:31 | 2026-02-04 09:11 | 2026-02-04 13:43 | 0 | Resolved | 1 | 1 | 40 | Yes | 1 |
| SD-41051 | Service Request |   | Service request | Remove portal access, departed planner | PHH planning | 2026-02-04 10:22 | 2026-02-04 10:40 | 2026-02-04 11:34 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41057 | Service Request |   | Service request | Add ship-to: 6 new store locations | PHH retail accounts | 2026-02-04 13:40 | 2026-02-04 15:30 | 2026-02-06 08:40 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41066 | Incident | P2 | WMS | Screens taking 10+ seconds to confirm a pick | RDS shipping | 2026-02-04 15:10 | 2026-02-04 15:27 | 2026-02-04 17:22 | 0 | Resolved | 1 | 1 | 17 | Yes | 1 |
| SD-41077 | Service Request |   | Service request | Change low-stock alert recipients | PHH planning | 2026-02-05 08:45 | 2026-02-05 11:05 | 2026-02-05 17:45 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41087 | Incident | P3 | Label printing | Pack station 12 printer jam, third time this week | RDS pack line | 2026-02-05 09:04 | 2026-02-05 09:37 | 2026-02-05 12:58 | 0 | Resolved | 1 | 1 | 33 | Yes | 1 |
| SD-41091 | Incident | P3 | EDI / orders | 997 not seen for batch sent 10:50, please confirm receipt | PHH planning | 2026-02-05 11:47 | 2026-02-05 12:16 | 2026-02-05 13:53 | 0 | Resolved | 1 | 1 | 29 | Yes | 1 |
| SD-41100 | Incident | P4 | Client Portal | Request date filter resets when page is refreshed | PHH customer service | 2026-02-05 16:22 | 2026-02-06 08:47 | 2026-02-11 16:22 | 0 | Resolved | 1 | 1 | 205 | Yes | 1 |
| SD-41104 | Service Request |   | Service request | Extra handheld for returns area | RDS receiving | 2026-02-06 09:55 | 2026-02-06 13:15 | 2026-02-10 17:55 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41109 | Incident | P3 | RF / handheld | Handheld 31 scan trigger sticking | RDS shipping | 2026-02-06 10:36 | 2026-02-06 12:04 | 2026-02-09 15:06 | 0 | Resolved | 1 | 1 | 88 | Yes | 1 |
| SD-41114 | Incident | P3 | Inventory | SKU BD-2240 shows two units of measure in receiving | RDS receiving | 2026-02-06 14:12 | 2026-02-06 16:12 | 2026-02-10 11:12 | 4 | Resolved | 1 | 1 | 120 | Yes | 1 |
| SD-41122 | Incident | P1 | Order Gateway | Gateway still down at end of change window CHG-2607 | Monitoring (auto) | 2026-02-08 04:00 | 2026-02-08 04:00 | 2026-02-08 04:38 | 0 | Resolved | 1 | 1 | 0 | Yes | 1 |
| SD-41126 | Incident | P3 | EDI / orders | Retail orders from Friday afternoon missing cancel-after date | PHH retail accounts | 2026-02-09 07:18 | 2026-02-09 08:05 | 2026-02-09 15:06 | 0 | Resolved | 1 | 1 | 47 | Yes | 1 |
| SD-41134 | Incident | P2 | EDI / orders | 6 retail orders held, carrier code not mapped after gateway upgrade | PHH planning | 2026-02-09 08:40 | 2026-02-09 08:52 | 2026-02-09 12:10 | 0 | Resolved | 1 | 1 | 12 | Yes | 1 |
| SD-41144 | Service Request |   | Service request | Portal login x2, seasonal staff | PHH customer service | 2026-02-09 10:12 | 2026-02-09 11:18 | 2026-02-09 15:12 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41153 | Incident | P3 | Label printing | Pack station 15 prints blank label between good ones | RDS pack line | 2026-02-09 13:25 | 2026-02-09 14:26 | 2026-02-10 09:07 | 0 | Resolved | 1 | 1 | 61 | Yes | 1 |
| SD-41164 | Service Request |   | Service request | Copy of Q4 shipment history by carrier | RDS shipping | 2026-02-09 14:50 | 2026-02-09 17:25 | 2026-02-11 17:50 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41167 | Incident | P3 | Accounts / access | New PHH planner login locked after first sign-in | PHH planning | 2026-02-10 07:55 | 2026-02-10 08:10 | 2026-02-10 08:37 | 0 | Resolved | 1 | 1 | 15 | Yes | 1 |
| SD-41172 | Service Request |   | Service request | Load 9 new SKUs, bath | PHH planning | 2026-02-10 09:17 | 2026-02-10 10:37 | 2026-02-11 14:17 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41183 | Incident | P3 | Label printing | Pack station 12 printer will not feed, moved packer to 16 | RDS pack line | 2026-02-10 10:20 | 2026-02-10 11:16 | 2026-02-16 13:20 | 0 | Resolved | 1 | 1 | 56 | Yes | 1 |
| SD-41189 | Service Request |   | Service request | Update retail routing guide, carrier codes | PHH retail accounts | 2026-02-10 14:26 | 2026-02-10 16:36 | 2026-02-13 09:26 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41199 | Incident | P3 | WMS | Kit component short not shown on pick ticket | RDS pack line | 2026-02-10 15:44 | 2026-02-10 17:58 | 2026-02-12 16:14 | 0 | Resolved | 1 | 1 | 134 | Yes | 1 |
| SD-41206 | Incident | P4 | Client Portal | Logo stretched on mobile view | PHH customer service | 2026-02-11 09:30 | 2026-02-11 14:40 | 2026-02-18 15:30 | 0 | Resolved | 1 | 1 | 310 | Yes | 1 |
| SD-41216 | Service Request |   | Service request | Reset portal password | PHH customer service | 2026-02-11 11:33 | 2026-02-11 11:45 | 2026-02-11 11:57 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41225 | Incident | P3 | EDI / orders | Ship notice for PO 7758 reached store after the truck | PHH retail accounts | 2026-02-11 13:02 | 2026-02-11 14:14 | 2026-02-12 14:26 | 0 | Resolved | 1 | 1 | 72 | Yes | 1 |
| SD-41228 | Service Request |   | Service request | Reprint bills of lading for 02/09 | RDS shipping | 2026-02-11 15:08 | 2026-02-11 15:33 | 2026-02-11 16:08 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41237 | Incident | P3 | Client Portal | Saved report missing after last night's release | PHH planning | 2026-02-12 07:35 | 2026-02-12 08:33 | 2026-02-12 13:41 | 0 | Resolved | 1 | 1 | 58 | Yes | 1 |
| SD-41241 | Service Request |   | Service request | Add packing slip insert message for spring promo | PHH customer service | 2026-02-12 10:40 | 2026-02-12 13:30 | 2026-02-17 10:40 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41250 | Incident | P1 | Order Gateway | Gateway refusing connections, orders and ship notices not moving | Monitoring (auto) | 2026-02-12 14:24 | 2026-02-12 14:29 | 2026-02-12 15:05 | 0 | Resolved | 1 | 1 | 5 | Yes | 1 |
| SD-41254 | Incident | P2 | EDI / orders | Our file transfer to RDS is failing with certificate error | PHH planning | 2026-02-12 14:31 | 2026-02-12 14:37 | 2026-02-12 14:43 | 0 | Closed - Duplicate | 0 | 0 |   |   | 0 |
| SD-41263 | Incident | P3 | Label printing | Pack station 14 printer offline | RDS pack line | 2026-02-12 16:05 | 2026-02-12 16:32 | 2026-02-12 17:53 | 0 | Resolved | 1 | 1 | 27 | Yes | 1 |
| SD-41266 | Service Request |   | Service request | Reset portal password | PHH customer service | 2026-02-13 08:20 | 2026-02-13 08:30 | 2026-02-13 08:38 | 0 | Resolved | 0 | 0 |   |   | 0 |
| SD-41271 | Incident | P2 | Label printing | No pack station can print, all jobs stuck in queue | RDS pack line | 2026-02-13 10:25 | 2026-02-13 10:30 | 2026-02-13 10:55 | 0 | Resolved | 1 | 1 | 5 | Yes | 1 |
| SD-41274 | Incident | P3 | EDI / orders | Late ship notices on evening retail orders again, 2 POs | PHH retail accounts | 2026-02-13 11:50 | 2026-02-13 12:34 | 2026-02-17 15:50 | 0 | Resolved | 1 | 1 | 44 | Yes | 1 |

… (56 more rows and more columns in the original file)

**Sheet: Volumes**

| Volumes |   |   |   |
|---|---|---|---|
| December and January are from the January report. February is counted from the data sheets. |   |   |   |
| Measure | Dec 2025 | Jan 2026 | Feb 2026 |
| Orders received and acknowledged (997) | 2016 | 1742 | 1616 |
| Ship notices sent (945) | 2047 | 1688 | 1608 |
| Ship notices late | 39 | 49 | 54 |
| Incidents opened | 64 | 58 | 62 |
| Incidents resolved | 66 | 57 | 61 |
| Incidents open at month end | 4 | 5 | 6 |
| Service requests opened | 41 | 33 | 34 |
| Service requests open at month end | 3 | 2 | 4 |
| February incidents opened, by priority |   |   |   |
| Priority | Opened |   |   |
| P1 | 4 |   |   |
| P2 | 12 |   |   |
| P3 | 39 |   |   |
| P4 | 7 |   |   |
| Total | 62 |   |   |
| February incidents opened, by category |   |   |   |
| Category | Opened |   |   |
| EDI / orders | 14 |   |   |
| WMS | 14 |   |   |
| Label printing | 13 |   |   |
| Client Portal | 8 |   |   |
| RF / handheld | 5 |   |   |
| Inventory | 4 |   |   |
| Order Gateway | 2 |   |   |
| Accounts / access | 2 |   |   |
| Total | 62 |   |   |
| Check: incidents open at the start of the month, plus opened, less resolved, equals open at month end |   |   |   |
| 5 open on January 31, plus opened, less resolved | 6 | Agrees |   |

**Sheet: Rules**

| Targets, limits and how we counted |   |   |   |   |
|---|---|---|---|---|
| Blue values come from Schedule C, except the last two under Other values, which are ours. Change a value here and the results follow. |   |   |   |   |
| Service level | Target | Credit if just below | Credit if below floor | Floor and note |
| SL-1 WMS availability | 0.995 | 0.03 | 0.05 | 0.99 |
| SL-2 Order Gateway availability | 0.997 | 0.03 | 0.05 | 0.99 |
| SL-3 Client Portal availability | 0.99 | 0 | 0 | No credit |
| SL-4 Ship notices on time | 0.98 | 0.02 | 0.04 | 0.96 |
| SL-5 Acknowledgements on time | 0.99 | 0 | 0 | No credit |
| SL-6 Incident response | 0.95 | 0 | 0 | No credit |
| SL-7 Incident resolution | 0.9 | 0 | 0 | No credit |
| Other values |   |   |   |   |
| Monthly Systems Fee | 9400 |   |   |   |
| Most credit in one month | 0.15 |   |   |   |
| Ship notice limit, minutes | 60 |   |   |   |
| Acknowledgement limit, minutes | 30 |   |   |   |
| Shortest outage that counts, minutes | 2 |   |   |   |
| Notice needed for Scheduled Maintenance, business days | 5 |   |   |   |
| WMS Service Hours start | 05:00 |   |   |   |
| WMS Service Hours end | 21:00 |   |   |   |
| Desk Hours start | 07:00 |   |   |   |
| Desk Hours end | 18:00 |   |   |   |
| Month start | 2026-02-01 |   |   |   |
| Month end | 2026-02-28 |   |   |   |
| Ship notice job changed to every 10 minutes | 2026-02-20 19:08 |   |   |   |
| Large retail order, lines | 150 |   |   |   |
| Incident limits, in minutes |   |   |   |   |
| Priority | Response | Resolution | Clock |   |
| P1 | 15 | 240 | Clock time |   |
| P2 | 60 | 480 | Desk Hours |   |
| P3 | 240 | 1980 | Desk Hours |   |
| P4 | 660 | 6600 | Desk Hours |   |
| How we counted |   |   |   |   |
| A result is compared with its target before rounding (C.3). |   |   |   |   |
| WMS Service Hours in February: 24 days, Monday to Saturday, 16 hours each. No day in February is an excluded holiday; Presidents' Day is not on the C.2 list. |   |   |   |   |
| One desk day is 11 Desk Hours, so P3 (3 desk days) is 1,980 minutes and P4 (10 desk days) is 6,600. |   |   |   |   |
| Business days of notice are the full business days between the day notice was sent and the day the window opened. |   |   |   |   |
| A window with less than five business days of notice is not Scheduled Maintenance, so the whole outage counts. This applies to the portal release on February 11 and the database patch on February 24. |   |   |   |   |
| Slow periods are listed but not counted (C.4(b)). Outages of RDS internal systems that Schedule C does not cover are left out. |   |   |   |   |
| For a message that was rejected and sent again, the log holds the time of the successful send, and that is the time used. |   |   |   |   |
| Duplicate tickets and service requests are not counted in SL-6 or SL-7. Time waiting on Pell &amp; Harbor is taken off resolution time. |   |   |   |   |
| The cause shown for each late ship notice is our reading of the log: 40 were retail orders of 150 lines or more, 13 were confirmed just after the February 17 outage, and 1 was rejected and sent again. |   |   |   |   |

**Sheet: Data 945**

| Gateway log: ship notices (945) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All February ship notices. Voided messages are left out of the count, under C.4(d). |   |   |   |   |   |   |   |   |   |   |
| Log ID | Order | Channel | Lines | Ship confirmed | Sent | Status | Minutes to send | Counted | Late | Cause, if late |
| 9120624 | PHH418665 | DTC | 4 | 2026-02-02 06:12 | 2026-02-02 06:44 | Sent | 32 | 1 | 0 |   |
| 9120632 | PHH418713 | DTC | 3 | 2026-02-02 06:39 | 2026-02-02 07:14 | Sent | 35 | 1 | 0 |   |
| 9120638 | PHH418401 | Retail | 67 | 2026-02-02 06:50 | 2026-02-02 06:57 | Sent | 7 | 1 | 0 |   |
| 9120641 | PHH418716 | DTC | 5 | 2026-02-02 06:54 | 2026-02-02 07:05 | Sent | 11 | 1 | 0 |   |
| 9120662 | PHH418766 | DTC | 2 | 2026-02-02 07:09 | 2026-02-02 07:21 | Sent | 12 | 1 | 0 |   |
| 9120670 | PHH418666 | DTC | 5 | 2026-02-02 07:16 | 2026-02-02 07:46 | Sent | 30 | 1 | 0 |   |
| 9120678 | PHH418677 | DTC | 2 | 2026-02-02 07:23 | 2026-02-02 07:42 | Sent | 19 | 1 | 0 |   |
| 9120681 | PHH418669 | DTC | 1 | 2026-02-02 07:26 | 2026-02-02 07:36 | Sent | 10 | 1 | 0 |   |
| 9120695 | PHH418755 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 08:13 | Sent | 29 | 1 | 0 |   |
| 9120712 | PHH418704 | DTC | 1 | 2026-02-02 07:46 | 2026-02-02 08:09 | Sent | 23 | 1 | 0 |   |
| 9120728 | PHH418707 | DTC | 1 | 2026-02-02 07:55 | 2026-02-02 08:22 | Sent | 27 | 1 | 0 |   |
| 9120736 | PHH418726 | DTC | 3 | 2026-02-02 07:56 | 2026-02-02 08:29 | Sent | 33 | 1 | 0 |   |
| 9120749 | PHH418685 | DTC | 2 | 2026-02-02 08:23 | 2026-02-02 08:35 | Sent | 12 | 1 | 0 |   |
| 9120761 | PHH418672 | DTC | 2 | 2026-02-02 08:33 | 2026-02-02 08:41 | Sent | 8 | 1 | 0 |   |
| 9120773 | PHH418615 | Retail | 42 | 2026-02-02 08:39 | 2026-02-02 08:52 | Sent | 13 | 1 | 0 |   |
| 9120788 | PHH418688 | DTC | 2 | 2026-02-02 08:52 | 2026-02-02 09:13 | Sent | 21 | 1 | 0 |   |
| 9120799 | PHH418732 | DTC | 1 | 2026-02-02 08:54 | 2026-02-02 09:21 | Sent | 27 | 1 | 0 |   |
| 9120812 | PHH418462 | Retail | 87 | 2026-02-02 09:01 | 2026-02-02 09:23 | Sent | 22 | 1 | 0 |   |
| 9120826 | PHH418668 | DTC | 3 | 2026-02-02 09:04 | 2026-02-02 09:28 | Sent | 24 | 1 | 0 |   |
| 9120844 | PHH418578 | Retail | 95 | 2026-02-02 09:10 | 2026-02-02 09:40 | Sent | 30 | 1 | 0 |   |
| 9120868 | PHH418658 | DTC | 3 | 2026-02-02 09:34 | 2026-02-02 09:38 | Sent | 4 | 1 | 0 |   |
| 9120891 | PHH418686 | DTC | 2 | 2026-02-02 09:49 | 2026-02-02 10:11 | Sent | 22 | 1 | 0 |   |
| 9120900 | PHH418608 | Retail | 126 | 2026-02-02 09:53 | 2026-02-02 10:08 | Sent | 15 | 1 | 0 |   |
| 9120901 | PHH418557 | Retail | 87 | 2026-02-02 09:56 | 2026-02-02 10:29 | Sent | 33 | 1 | 0 |   |
| 9120920 | PHH418744 | DTC | 4 | 2026-02-02 10:01 | 2026-02-02 10:06 | Sent | 5 | 1 | 0 |   |
| 9120956 | PHH418559 | Retail | 79 | 2026-02-02 10:22 | 2026-02-02 10:46 | Sent | 24 | 1 | 0 |   |
| 9120975 | PHH418722 | DTC | 3 | 2026-02-02 10:30 | 2026-02-02 10:40 | Sent | 10 | 1 | 0 |   |
| 9120991 | PHH418735 | DTC | 1 | 2026-02-02 10:44 | 2026-02-02 10:59 | Sent | 15 | 1 | 0 |   |
| 9121001 | PHH418513 | Retail | 64 | 2026-02-02 10:55 | 2026-02-02 11:02 | Sent | 7 | 1 | 0 |   |
| 9121010 | PHH418655 | DTC | 5 | 2026-02-02 10:55 | 2026-02-02 11:02 | Sent | 7 | 1 | 0 |   |
| 9121021 | PHH418758 | DTC | 3 | 2026-02-02 10:55 | 2026-02-02 11:19 | Sent | 24 | 1 | 0 |   |
| 9121049 | PHH418542 | Retail | 101 | 2026-02-02 10:59 | 2026-02-02 11:11 | Sent | 12 | 1 | 0 |   |
| 9121060 | PHH418697 | DTC | 2 | 2026-02-02 10:59 | 2026-02-02 11:12 | Sent | 13 | 1 | 0 |   |
| 9121072 | PHH418710 | DTC | 2 | 2026-02-02 11:30 | 2026-02-02 11:49 | Sent | 19 | 1 | 0 |   |
| 9121082 | PHH418750 | DTC | 3 | 2026-02-02 11:33 | 2026-02-02 11:58 | Sent | 25 | 1 | 0 |   |
| 9121095 | PHH418742 | DTC | 5 | 2026-02-02 11:34 | 2026-02-02 11:49 | Sent | 15 | 1 | 0 |   |
| 9121105 | PHH418769 | DTC | 5 | 2026-02-02 11:36 | 2026-02-02 12:06 | Sent | 30 | 1 | 0 |   |
| 9121138 | PHH418705 | DTC | 2 | 2026-02-02 11:52 | 2026-02-02 12:07 | Sent | 15 | 1 | 0 |   |
| 9121164 | PHH418723 | DTC | 1 | 2026-02-02 12:02 | 2026-02-02 12:30 | Sent | 28 | 1 | 0 |   |
| 9121169 | PHH418701 | DTC | 2 | 2026-02-02 12:08 | 2026-02-02 12:22 | Sent | 14 | 1 | 0 |   |
| 9121176 | PHH418661 | DTC | 1 | 2026-02-02 12:09 | 2026-02-02 12:19 | Sent | 10 | 1 | 0 |   |
| 9121186 | PHH418706 | DTC | 4 | 2026-02-02 12:10 | 2026-02-02 12:26 | Sent | 16 | 1 | 0 |   |
| 9121225 | PHH418763 | DTC | 1 | 2026-02-02 12:51 | 2026-02-02 13:27 | Sent | 36 | 1 | 0 |   |
| 9121235 | PHH418708 | DTC | 1 | 2026-02-02 12:56 | 2026-02-02 13:02 | Sent | 6 | 1 | 0 |   |
| 9121239 | PHH418772 | DTC | 3 | 2026-02-02 13:02 | 2026-02-02 13:19 | Sent | 17 | 1 | 0 |   |
| 9121248 | PHH418566 | Retail | 81 | 2026-02-02 13:09 | 2026-02-02 13:41 | Sent | 32 | 1 | 0 |   |
| 9121254 | PHH418738 | DTC | 2 | 2026-02-02 13:23 | 2026-02-02 13:35 | Sent | 12 | 1 | 0 |   |
| 9121255 | PHH418699 | DTC | 1 | 2026-02-02 13:44 | 2026-02-02 13:50 | Sent | 6 | 1 | 0 |   |
| 9121256 | PHH418439 | Retail | 101 | 2026-02-02 13:47 | 2026-02-02 14:05 | Sent | 18 | 1 | 0 |   |
| 9121259 | PHH418694 | DTC | 1 | 2026-02-02 13:48 | 2026-02-02 14:23 | Sent | 35 | 1 | 0 |   |
| 9121267 | PHH418747 | DTC | 4 | 2026-02-02 13:57 | 2026-02-02 14:31 | Sent | 34 | 1 | 0 |   |
| 9121277 | PHH418582 | Retail | 80 | 2026-02-02 14:06 | 2026-02-02 14:15 | Sent | 9 | 1 | 0 |   |
| 9121293 | PHH418689 | DTC | 3 | 2026-02-02 14:27 | 2026-02-02 14:30 | Sent | 3 | 1 | 0 |   |
| 9121317 | PHH418679 | DTC | 1 | 2026-02-02 14:47 | 2026-02-02 15:12 | Sent | 25 | 1 | 0 |   |
| 9121330 | PHH418740 | DTC | 4 | 2026-02-02 14:52 | 2026-02-02 15:10 | Sent | 18 | 1 | 0 |   |
| 9121339 | PHH418565 | Retail | 179 | 2026-02-02 14:53 | 2026-02-02 15:03 | Sent | 10 | 1 | 0 |   |
| 9121352 | PHH418729 | DTC | 1 | 2026-02-02 14:57 | 2026-02-02 15:08 | Sent | 11 | 1 | 0 |   |

… (1,562 more rows in the original file)

**Sheet: Data 997**

| Gateway log: order acknowledgements (997) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All February acknowledgements. |   |   |   |   |   |   |   |   |   |
| Log ID | Order | Channel | Lines | Order received | Sent | Status | Minutes to send | Counted | Late |
| 9120420 | PHH418719 | DTC | 2 | 2026-02-01 05:36 | 2026-02-01 05:37 | Sent | 1 | 1 | 0 |
| 9120422 | PHH418722 | DTC | 3 | 2026-02-01 06:40 | 2026-02-01 06:43 | Sent | 3 | 1 | 0 |
| 9120426 | PHH418723 | DTC | 1 | 2026-02-01 07:00 | 2026-02-01 07:02 | Sent | 2 | 1 | 0 |
| 9120438 | PHH418726 | DTC | 3 | 2026-02-01 07:01 | 2026-02-01 07:07 | Sent | 6 | 1 | 0 |
| 9120446 | PHH418729 | DTC | 1 | 2026-02-01 07:06 | 2026-02-01 07:17 | Sent | 11 | 1 | 0 |
| 9120456 | PHH418732 | DTC | 1 | 2026-02-01 07:26 | 2026-02-01 07:34 | Sent | 8 | 1 | 0 |
| 9120462 | PHH418735 | DTC | 1 | 2026-02-01 07:28 | 2026-02-01 07:30 | Sent | 2 | 1 | 0 |
| 9120471 | PHH418738 | DTC | 2 | 2026-02-01 07:55 | 2026-02-01 07:59 | Sent | 4 | 1 | 0 |
| 9120480 | PHH418740 | DTC | 4 | 2026-02-01 08:02 | 2026-02-01 08:04 | Sent | 2 | 1 | 0 |
| 9120490 | PHH418742 | DTC | 5 | 2026-02-01 08:53 | 2026-02-01 08:58 | Sent | 5 | 1 | 0 |
| 9120501 | PHH418744 | DTC | 4 | 2026-02-01 09:48 | 2026-02-01 09:52 | Sent | 4 | 1 | 0 |
| 9120506 | PHH418747 | DTC | 4 | 2026-02-01 11:54 | 2026-02-01 11:57 | Sent | 3 | 1 | 0 |
| 9120520 | PHH418750 | DTC | 3 | 2026-02-01 12:58 | 2026-02-01 13:04 | Sent | 6 | 1 | 0 |
| 9120531 | PHH418753 | DTC | 2 | 2026-02-01 13:30 | 2026-02-01 13:38 | Sent | 8 | 1 | 0 |
| 9120536 | PHH418755 | DTC | 1 | 2026-02-01 14:56 | 2026-02-01 15:00 | Sent | 4 | 1 | 0 |
| 9120538 | PHH418758 | DTC | 3 | 2026-02-01 15:15 | 2026-02-01 15:18 | Sent | 3 | 1 | 0 |
| 9120539 | PHH418760 | DTC | 5 | 2026-02-01 15:40 | 2026-02-01 15:43 | Sent | 3 | 1 | 0 |
| 9120540 | PHH418763 | DTC | 1 | 2026-02-01 16:48 | 2026-02-01 16:49 | Sent | 1 | 1 | 0 |
| 9120553 | PHH418764 | DTC | 1 | 2026-02-01 18:14 | 2026-02-01 18:16 | Sent | 2 | 1 | 0 |
| 9120554 | PHH418766 | DTC | 2 | 2026-02-01 18:18 | 2026-02-01 18:22 | Sent | 4 | 1 | 0 |
| 9120562 | PHH418768 | DTC | 3 | 2026-02-01 18:37 | 2026-02-01 18:39 | Sent | 2 | 1 | 0 |
| 9120573 | PHH418769 | DTC | 5 | 2026-02-01 20:25 | 2026-02-01 20:29 | Sent | 4 | 1 | 0 |
| 9120586 | PHH418772 | DTC | 3 | 2026-02-01 20:56 | 2026-02-01 20:57 | Sent | 1 | 1 | 0 |
| 9120594 | PHH418773 | DTC | 1 | 2026-02-01 21:43 | 2026-02-01 21:44 | Sent | 1 | 1 | 0 |
| 9120599 | PHH418776 | DTC | 4 | 2026-02-02 05:27 | 2026-02-02 05:29 | Sent | 2 | 1 | 0 |
| 9120605 | PHH418777 | DTC | 1 | 2026-02-02 05:35 | 2026-02-02 05:37 | Sent | 2 | 1 | 0 |
| 9120619 | PHH418778 | DTC | 2 | 2026-02-02 05:50 | 2026-02-02 05:52 | Sent | 2 | 1 | 0 |
| 9120635 | PHH418780 | DTC | 2 | 2026-02-02 06:45 | 2026-02-02 06:47 | Sent | 2 | 1 | 0 |
| 9120650 | PHH418782 | DTC | 2 | 2026-02-02 07:05 | 2026-02-02 07:08 | Sent | 3 | 1 | 0 |
| 9120698 | PHH418784 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 07:46 | Sent | 2 | 1 | 0 |
| 9120708 | PHH418786 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 07:49 | Sent | 5 | 1 | 0 |
| 9120717 | PHH418787 | Retail | 32 | 2026-02-02 07:53 | 2026-02-02 07:57 | Sent | 4 | 1 | 0 |
| 9120751 | PHH418790 | DTC | 1 | 2026-02-02 08:24 | 2026-02-02 08:25 | Sent | 1 | 1 | 0 |
| 9120756 | PHH418793 | Retail | 34 | 2026-02-02 08:25 | 2026-02-02 08:31 | Sent | 6 | 1 | 0 |
| 9120778 | PHH418796 | DTC | 2 | 2026-02-02 08:43 | 2026-02-02 08:47 | Sent | 4 | 1 | 0 |
| 9120819 | PHH418799 | DTC | 5 | 2026-02-02 09:02 | 2026-02-02 09:13 | Sent | 11 | 1 | 0 |
| 9120836 | PHH418801 | Retail | 77 | 2026-02-02 09:05 | 2026-02-02 09:08 | Sent | 3 | 1 | 0 |
| 9120851 | PHH418802 | DTC | 2 | 2026-02-02 09:10 | 2026-02-02 09:18 | Sent | 8 | 1 | 0 |
| 9120852 | PHH418805 | DTC | 1 | 2026-02-02 09:20 | 2026-02-02 09:26 | Sent | 6 | 1 | 0 |
| 9120859 | PHH418807 | Retail | 54 | 2026-02-02 09:31 | 2026-02-02 09:42 | Sent | 11 | 1 | 0 |
| 9120877 | PHH418810 | DTC | 3 | 2026-02-02 09:41 | 2026-02-02 09:44 | Sent | 3 | 1 | 0 |
| 9120882 | PHH418812 | Retail | 34 | 2026-02-02 09:42 | 2026-02-02 09:44 | Sent | 2 | 1 | 0 |
| 9120886 | PHH418814 | Retail | 74 | 2026-02-02 09:48 | 2026-02-02 09:52 | Sent | 4 | 1 | 0 |
| 9120914 | PHH418817 | DTC | 1 | 2026-02-02 09:57 | 2026-02-02 10:08 | Sent | 11 | 1 | 0 |
| 9120925 | PHH418819 | DTC | 1 | 2026-02-02 10:13 | 2026-02-02 10:14 | Sent | 1 | 1 | 0 |
| 9120939 | PHH418822 | DTC | 2 | 2026-02-02 10:13 | 2026-02-02 10:21 | Sent | 8 | 1 | 0 |
| 9120946 | PHH418823 | Retail | 67 | 2026-02-02 10:20 | 2026-02-02 10:28 | Sent | 8 | 1 | 0 |
| 9120958 | PHH418826 | DTC | 2 | 2026-02-02 10:24 | 2026-02-02 10:27 | Sent | 3 | 1 | 0 |
| 9120968 | PHH418829 | Retail | 122 | 2026-02-02 10:27 | 2026-02-02 10:30 | Sent | 3 | 1 | 0 |
| 9120989 | PHH418830 | DTC | 1 | 2026-02-02 10:30 | 2026-02-02 10:33 | Sent | 3 | 1 | 0 |
| 9120994 | PHH418833 | Retail | 96 | 2026-02-02 10:44 | 2026-02-02 10:47 | Sent | 3 | 1 | 0 |
| 9120999 | PHH418835 | Retail | 58 | 2026-02-02 10:44 | 2026-02-02 10:47 | Sent | 3 | 1 | 0 |
| 9121033 | PHH418838 | DTC | 3 | 2026-02-02 10:56 | 2026-02-02 11:07 | Sent | 11 | 1 | 0 |
| 9121039 | PHH418839 | Retail | 160 | 2026-02-02 10:58 | 2026-02-02 11:00 | Sent | 2 | 1 | 0 |
| 9121068 | PHH418841 | Retail | 98 | 2026-02-02 11:16 | 2026-02-02 11:22 | Sent | 6 | 1 | 0 |
| 9121079 | PHH418843 | DTC | 5 | 2026-02-02 11:32 | 2026-02-02 11:34 | Sent | 2 | 1 | 0 |
| 9121118 | PHH418846 | Retail | 59 | 2026-02-02 11:44 | 2026-02-02 11:55 | Sent | 11 | 1 | 0 |

… (1,559 more rows in the original file)
