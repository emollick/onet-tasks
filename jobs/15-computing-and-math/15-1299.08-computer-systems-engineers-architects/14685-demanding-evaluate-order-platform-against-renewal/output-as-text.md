# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Order\_Platform\_Evaluation\_Report.docx

[Open the file](output/Order_Platform_Evaluation_Report.docx) · Word document, 278 KB

**To:** Vendor Continuity Committee, Brazos & Vine Markets, Inc.  
**From:** Jin Singh, Lead Systems Engineer, Anzalduas Cold Chain Logistics, LP  
**Date:** February 27, 2026

#### Summary

Today the order platform meets one of the seven requirements in draft Schedule C. I recommend a package of changes costing **US\$72,100**, which leaves US\$23,900 of the US\$96,000 allowance unspent. With it I expect the platform to meet C1 to C6 by June 1 and C7 on October 1, with one exception to C4, described below.

| **Requirement**                                                 | **Today**                                                     | **Met?** | **After the changes**              | **From**  |
|-----------------------------------------------------------------|---------------------------------------------------------------|----------|------------------------------------|-----------|
| C1 Service available 99.90% of each month                       | 99.49% in January; met in 2 of the last 6 months              | No       | 99.90% or better                   | May 17    |
| C2 95% of API calls answered in 2 seconds                       | 93.6% in January                                              | No       | At least 99%                       | April 26  |
| C3 99% of EDI orders acknowledged in 15 minutes                 | 100%; slowest 13.6 minutes                                    | Yes      | 100%                               | Met now   |
| C4 At most 15 minutes of data lost with the McAllen site        | Up to 309 minutes                                             | No       | About 7 minutes                    | May 3     |
| C5 Service recovered at Dallas in 4 hours                       | 5 h 40 min, then up to 24 hours more before you could connect | No       | 3 h 50 min, to be proved by test   | April 18  |
| C6 Database restorable to any point in 14 days; one copy locked | About 20% of points; no locked copy                           | No       | Any point; copy locked for 30 days | May 9     |
| C7 C1 to C3 still met at 1.6 times your volume                  | EDI would fall to 92.5%                                       | No       | C2 at least 99%, C3 100%           | October 1 |

**Why it falls short.** Most of the causes are settings, not worn or undersized equipment. The database software can use only 4 of the 16 processors its server has been given. Two nightly jobs delay the Dallas copy and break the chain of backups. Both network lines leave McAllen through one underground conduit, which was cut twice last year. The last recovery test was run with McAllen still in service and no client connecting.

**What will remain.** If the line to Dallas is already down when the McAllen site is lost, more than 15 minutes of data could be lost. This exception to C4 should be recorded in Annex C-1. McAllen will still have a single firewall. The C5 margin is only 10 minutes.

**What we need from you.** Approve the package on March 12. Open your firewall to our Dallas addresses by April 10. Join the recovery test on April 18. Ms. Alvarado may also consent to three changes during the seasonal freeze, which would end the afternoon timeouts five weeks sooner. Section 6 lists every decision and action.

#### 1. Results against each requirement

I measured each requirement from the platform's own records by the method written in Schedule C. The workbook shows every step.

Table 1. Measured level and margin

|     | **Required**                                                                        | **Measured**                                                                                        | **Margin**                                                 |
|-----|-------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| C1  | 99.90% each month                                                                   | January 99.49%: 227 minutes down, 44.6 allowed                                                      | 182 minutes over                                           |
| C2  | 95.0% within 2.0 s, 05:00 to 21:00                                                  | 93.6% of 18.1 million calls in January                                                              | 1.4 points short                                           |
| C3  | 99.0% within 15 minutes                                                             | 100% of 8,190 orders in January                                                                     | 1.0 point over; slowest order 1.4 minutes inside the limit |
| C4  | 15 minutes, at any hour                                                             | Best moment in January 16.5 minutes before a copy completed; worst 309 (January 7)                  | 294 minutes over                                           |
| C5  | 4 hours to your use of the service                                                  | 5 h 40 min of steps, up to 24 h for address records to expire, and your firewall then blocks Dallas | 1 h 40 min over before the 24 hours                        |
| C6  | Any point in 14 days, within 15 minutes; one copy no domain administrator can alter | 20% of the last 14 days; longest gap 19.8 hours; no such copy                                       | Both parts missed                                          |
| C7  | C1, C2 and C3 at 1.6 times volume                                                   | C3 falls to 92.5%; C1 and C2 are missed already and would worsen                                    | 6.5 points short on C3                                     |

**The monthly KPI summaries you received look better than this because they measure other things.** Their availability figure records whether the portal's address answered a network signal, not whether an order could be placed. Their API figure averages hourly readings over all hours, which hides the afternoon peak. They do not show the age of the Dallas copy or whether backups form an unbroken chain. I recommend that reports from March onward use the Schedule C measures.

Table 2. Availability by month, as reported and by the Schedule C measure

|                    | **Aug 2025** | **Sep 2025** | **Oct 2025** | **Nov 2025** | **Dec 2025** | **Jan 2026** |
|--------------------|--------------|--------------|--------------|--------------|--------------|--------------|
| Reported           | 99.78%       | 99.90%       | 99.95%       | 100%         | 99.74%       | 100%         |
| Schedule C measure | 99.78%       | 99.90%       | 99.91%       | 99.70%       | 99.51%       | 99.49%       |
| Downtime, minutes  | 96           | 42           | 41           | 130          | 220          | 227          |
| Meets C1?          | No           | Yes          | Yes          | No           | No           | No           |

#### 2. Causes

##### C1 and C2: the database can use only a quarter of its processors

In July 2025 the database moved from a physical server to a virtual one. Our build standard presents its 16 processors as 16 separate sockets of one core each. The edition we license, SQL Server 2019 Standard, uses at most four sockets. It therefore runs on 4 processors and leaves 12 idle. The old server had two sockets, so the limit did not apply.

(picture: Bar chart: processors 1 to 4 are nearly 100 percent busy and processors 5 to 16 about 2 percent busy)

Figure 1. Database server processors at 14:15 on January 28, during a timeout incident

With 4 of 16 processors full, the server as a whole reads 26%, which looks like ample headroom. That reading led our team and the storage vendor to suspect storage. The records do not support this. During the January incidents storage answered in under 3 milliseconds and ran below 40% of its rating, while work queued for a processor. The timeouts began in late October, most likely because seasonal volume then rose past what four processors can carry.

This one fault accounts for 356 of the 756 minutes of downtime in the six months, and 84% of January's late API calls fell between 13:00 and 17:00, the busiest hours.

##### C1: two network lines, one conduit

The internet line and the private line to Dallas were bought from different carriers to protect each other. The carriers' records show that both use the same building conduit, the same handhole and the same duct along Nolana Avenue. Digging cut both on August 14 (96 minutes) and December 4 (118 minutes). The rest of the downtime was maintenance outside the agreed hours or notice (92 minutes), and a lapsed certificate, a firewall fault, a server fault and a carrier fault (94 minutes together).

##### C3 and C7: orders are translated one at a time

The EDI translator handles one document at a time, at about 6 seconds each. It is busy for only 3% of the month, but your 14:00 drop arrives in under three minutes and then waits in line. On January 14, the last of 155 orders waited 13.6 minutes. With 1.6 times as many orders the line is longer: 92.5% would be acknowledged in time, and the slowest would take 23 minutes. Processor demand would also pass the four-processor limit in 191 hours of the month, against 11 now.

##### C4: the copy in Dallas runs late

A new copy is started every 15 minutes and is usable only once it has fully arrived. Even a quick transfer therefore leaves more than 15 minutes exposed. Two further causes make it much worse:

- **A transfer setting.** The storage arrays wait for a receipt after every 256 KB. Over the 22-millisecond trip to Dallas this holds the transfer to 95 Mbps on a 1,000 Mbps line. By day, transfers overrun and the next copy is skipped.

- **A nightly job.** At 00:30 a job rebuilds every index in the database whether it needs it or not. The next copy is 121 GB in place of 1 or 2, and takes almost three hours to send.

(picture: Line chart of the age of the Dallas copy through January 7, rising to 309 minutes before 6 a.m., against about 5 to 7 minutes after the changes)

Figure 2. Data that would be lost if McAllen failed, by time of day

##### C5: the recovery test left out the hardest parts

The October 2025 test passed in 3 hours 5 minutes. McAllen stayed in service throughout, and that hid four things:

- **The decision to move to Dallas was not timed.** The plan allows 60 minutes. In December, with both lines cut, the team was still deciding at 53 minutes.

- **Dallas borrowed McAllen's login servers.** With McAllen lost, one must first be restored from backup. The plan allows 95 minutes, and the database cannot start without it.

- **No client took part.** The testers had the Dallas addresses typed into their laptops. In a real loss your systems could go on using the McAllen addresses for up to 24 hours.

- **Your firewall permits only our McAllen addresses.** You could not reach Dallas at all until it was changed.

Table 3. Time to recover at Dallas, in minutes

| **Step**                               | **Today**                       | **After the changes**            |
|----------------------------------------|---------------------------------|----------------------------------|
| Assess the loss and decide to move     | 60                              | 60                               |
| Bring up the copied storage            | 30                              | 30                               |
| Restore a login server                 | 95                              | Not needed; check runs alongside |
| Start the database and check it        | 55                              | 55                               |
| Start application servers              | 40                              | 40                               |
| Start the EDI gateway                  | 20                              | Runs alongside                   |
| Functional test                        | 30                              | 30                               |
| Change the published addresses         | 10                              | 10                               |
| Wait for old address records to expire | up to 1,440                     | up to 5                          |
| **Total**                              | **5 h 40 min, plus up to 24 h** | **3 h 50 min**                   |

##### C6: a nightly job discards part of the backup

At 02:40 each night a housekeeping job writes a piece of the database log to nowhere, to keep the log small. Every later log backup depends on the missing piece. The database can therefore be restored only to points between the evening backup, at about 21:40, and 02:30. The job has been in place since July 2025. It is not needed, because the regular log backups already keep the log small. Backup jobs still report success, and the monthly restore test uses only the weekly full backup, so neither reveals the gap.

Both backup servers belong to the production domain, and the backup account is a domain administrator. An intruder with that account could erase every copy.

#### 3. Recommended changes

Each item is needed by at least one requirement. Labor is charged at US\$1,850 for a change in a Sunday window, except where the quotation already includes it.

Table 4. The package, with first-year cost

| **Change**                                                                                                                                | **For**    | **Date** | **US\$**   |
|-------------------------------------------------------------------------------------------------------------------------------------------|------------|----------|------------|
| **1.** Stop the 02:40 job that discards log; back up the log every 5 minutes                                                              | C6         | April 26 | 1,850      |
| **2.** Replace the nightly index rebuild with a job that treats only indexes that need it, limited to 2 GB of change a minute             | C4         | April 26 | 1,850      |
| **3.** Set the database server to 2 sockets of 8 cores, so that all 16 processors are used (up to 45 minutes' stop, in the Sunday window) | C1, C2, C7 | April 26 | 1,850      |
| **4.** Replication: raise the transfer window to 4 MB and start a copy every 5 minutes                                                    | C4         | May 3    | 1,850      |
| **5.** Cut the life of our published address records from 24 hours to 5 minutes                                                           | C5         | March 2  | 0          |
| **6.** Give the standby database server in Dallas the same processor setting as change 3                                                  | C5, C2     | April 10 | 0          |
| **7.** Login and address server in Dallas (OPT-09)                                                                                        | C5         | April 10 | 4,800      |
| **8.** Locked backup repository in Dallas, outside the domain, 30-day lock (OPT-08)                                                       | C6         | April 24 | 26,900     |
| **9.** Wireless internet line from the roof of Building 2 (OPT-06)                                                                        | C1         | May 17   | 19,800     |
| **10.** Second EDI translator engine (OPT-10)                                                                                             | C3, C7     | May 3    | 9,600      |
| **11.** Full Dallas recovery test, timed from the loss of the site, with your staff connecting                                            | C5         | April 18 | 3,600      |
| **Total**                                                                                                                                 |            |          | **72,100** |

Three working rules go with the package at no cost. They are needed for C1, because the equipment alone would not have saved January. Maintenance is not started without five business days' notice, and is backed out by 03:30. Certificate expiry dates are monitored. If both lines or the site are lost and no repair is confirmed within 45 minutes, the recovery plan is declared.

The quotations do not separate recurring charges from purchase. I will ask the vendors for the second-year charges before orders are placed, since the allowance covers only the first twelve months.

#### 4. Order and dates

(picture: Timeline of eight pieces of work from March 2 to May 17, 2026)

Figure 3. Planned dates (diamonds) and delivery times from a March 16 order (bars)

- **Orders go out on Monday, March 16,** the first day allowed after the Committee meets. Work before April 19 is confined to Dallas or otherwise permitted by the seasonal freeze.

- **The recovery test comes early on purpose.** It falls before the option prices lapse on April 30, and leaves six weeks to correct faults and repeat it.

- **The database changes take the first open Sunday.** C6 needs 14 days of unbroken backups after change 1. The last Sunday that would still meet June 1 is May 17.

- **Replication follows a week after the index job,** so that the effect of each can be measured.

- **Sunday, May 31 is kept free** as the reserve window for anything that slips.

#### 5. Levels after the changes, and what remains

Table 5. Expected level once the package is complete

|     | **Expected level**                                                       | **Margin**                     | **Basis**                                                                                                                                                                                    |
|-----|--------------------------------------------------------------------------|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1  | 99.90% or better in every month                                          | 1.2 minutes in the worst month | Last six months replayed with the changes and working rules. The worst is September, 42 minutes, nearly all a firewall software fault since corrected; every other month is 99.96% or better |
| C2  | At least 99.2%                                                           | 4.2 points                     | Peak load on 16 processors is 28%, and 38% at October volumes. No hour with the processors under 50% busy was below 99.2% in January                                                         |
| C3  | 100%; slowest order about 10.5 minutes at October volumes                | 4.5 minutes                    | January's orders replayed at 1.6 times with two engines                                                                                                                                      |
| C4  | About 7 minutes; about 8 at October volumes if only 500 Mbps is achieved | 7 to 8 minutes                 | Model of the replication cycle, checked against January. Does not hold while the line to Dallas is down                                                                                      |
| C5  | 3 h 50 min                                                               | 10 minutes                     | Plan and test times, two pairs of engineers working in parallel. Not yet proved                                                                                                              |
| C6  | Any point in 14 days; about 5 minutes lost at most                       | About 10 minutes               | Unbroken log chain, kept 30 days under lock. Log copies will be sent ahead of other backup files                                                                                             |
| C7  | C1, C2 and C3 met from October 1                                         | As above                       | Assumes Buda adds volume in the same daily pattern                                                                                                                                           |

**Exception to record in Annex C-1: C4 while the line to Dallas is down.** The wireless line keeps the order service running when the conduit is cut, but it does not carry the copy to Dallas. If McAllen were lost during such a cut, the loss would be the length of the cut plus a few minutes. Last year's cuts lasted 96 and 118 minutes. I propose this entry:

> C4. Interim level: 15 minutes whenever circuit CKT-B is in service. While it is out of service, the loss may exceed 15 minutes by the length of the outage. Compliance date: January 29, 2027.

That date allows for a costed proposal for a separate route by July 31, an order by August 14, and the 22-week lead time quoted for new fiber. It is outside this package and is not yet funded.

**Other matters outstanding:**

- **Single firewall at McAllen.** A failure that takes more than about 43 minutes to repair would miss C1 for that month. A second unit (OPT-07, US\$34,700) would take the package US\$10,800 over the allowance. I left it out because every item in the package is needed to meet a requirement, and this one reduces a risk. I advise the parties to consider it separately.

- **The 10-minute margin on C5.** If the April test takes more than 4 hours, we correct the cause and repeat it by May 9 at US\$3,600, from the unspent allowance. If one pair of engineers had to do every step in turn, recovery would take 4 h 25 min, so two pairs must be on call.

- **Application servers at October volumes.** Any two of our three carry today's peak, which will be 1.37 times higher in October. Two may not then be enough, and Dallas has only two. We will load-test by August 31. If a further server is needed, our existing hosts have room and licenses for it.

#### 6. Decisions and actions needed from Brazos & Vine

|     | **Decision or action**                                                                                                                                                                                                                                                                                                                                                                                                       | **Who**                    | **By**           |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|------------------|
| 1   | **Approve the package** at US\$72,100, with US\$3,600 more to be used only if the recovery test must be repeated (US\$75,700 in all)                                                                                                                                                                                                                                                                                         | Committee                  | March 12         |
| 2   | **Consent in writing, under section 5 of Schedule C, to changes 1, 2 and 3 on Sunday, March 22.** I recommend it. It would restore the backup chain and end the afternoon timeouts five weeks sooner, at the same cost. The stop is up to 45 minutes in the maintenance window and can be reversed the same night. The risk is a change in peak season, and our other clients must agree too. The plan does not depend on it | Ms. Alvarado               | March 13         |
| 3   | **Permit outbound connections** to 192.0.2.40, 192.0.2.41 and 192.0.2.42 on TCP 443, and keep the present McAllen addresses. Tell us if you use our SFTP service, which has no Dallas address today                                                                                                                                                                                                                          | Your network and EDI staff | April 10         |
| 4   | **Name staff to join the recovery test** on Saturday, April 18, placing orders from your own network                                                                                                                                                                                                                                                                                                                         | Ms. Alvarado               | March 27         |
| 5   | **Confirm the Buda volumes and drop times,** and whether any of your 940s must be processed strictly in order of arrival, since two will run at once                                                                                                                                                                                                                                                                         | Your EDI staff             | April 17         |
| 6   | **Agree the C4 exception** in Annex C-1 with Mr. Murray                                                                                                                                                                                                                                                                                                                                                                      | Both parties               | Before signature |
| 7   | **Decide whether to pursue the second firewall** by separate agreement. The quotation is firm to April 30; delivery takes 7 weeks                                                                                                                                                                                                                                                                                            | Both parties               | April 30         |

#### 7. Options I advise against

| **Option**                      | **US\$** | **Reason**                                                                                                                                                                                |
|---------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| OPT-01 All-flash storage        | 142,000  | Storage is not the cause. Reads stayed under 3 ms and the array below 40% of its rating                                                                                                   |
| OPT-02 SQL Server Enterprise    | 118,400  | It would lift the processor limit, but so does change 3 for US\$1,850                                                                                                                     |
| OPT-03 Larger database server   | 21,600   | Built to the same standard, it would still use 4 processors. Standard Edition also uses no more than 128 GB for its data cache, which is already full, so the extra memory would not help |
| OPT-04 Line to Dallas at 2 Gbps | 27,000   | The transfer setting holds replication to 95 Mbps on a line of any size                                                                                                                   |
| OPT-05 New fiber route          | 71,500   | Sound, but ready August 17 at the earliest, and over the allowance with the rest of the package. A candidate for the C4 exception                                                         |
| OPT-07 Second firewall          | 34,700   | Not in this package; see section 5                                                                                                                                                        |
| OPT-11 Continuous replication   | 58,000   | Changes 2 and 4 meet C4 for US\$3,700                                                                                                                                                     |
| OPT-12 Recovery software        | 22,500   | The 30-minute saving is the vendor's estimate, and most of the recovery time is not hand work. It would leave too little for a repeat test. Reconsider if the April test shows the need   |
| OPT-13 Public cloud             | 410,000  | Four times the allowance and 9 to 12 months away; the faults found do not call for it                                                                                                     |
| OPT-14 Third carrier line       | 14,400   | It enters by the same conduit and handhole as the two lines already cut together                                                                                                          |

#### 8. Basis and assumptions

- Sources are the twelve records supplied, mainly for January 2026. Incidents run from August 2025. Nothing has been changed or tested on the platform for this report.

- The four-socket and 128 GB limits are published limits of SQL Server 2019 Standard. The January processor and memory readings match them.

- I assumed that traffic moves to the wireless line within 3 minutes, as it did between the present lines in September. This will be tested at cutover. Before ordering I will confirm that the cable from Building 2 to the data room does not use the shared conduit.

- I counted replication settings as one change. If charged as two, the package rises by US\$1,850 and stays within the allowance.

- Growth is applied to your volume only; other clients are held at January levels. Other clients' names have been removed from the workbook.

## Order\_Platform\_Evaluation\_Workbook.xlsx

[Open the file](output/Order_Platform_Evaluation_Workbook.xlsx) · Excel workbook, 3.1 MB

**Sheet: Summary**

| Order platform evaluation: results by requirement |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every figure here is a link to the sheet named in the last column. Blue = figure from the records or a quotation. Black = formula. Yellow = assumption (all are on the sheet Inputs). |   |   |   |   |   |   |   |   |
| No. | Requirement | Level required | Today | Meets it today? | Margin today | After the changes | Met from | Worked out on |
| C1 | Availability of the Order Service | 99.90% each month | 99.49% in January; 2 of 6 months met | No | 182 minutes over the 44.6 allowed (January) | Worst of the last six months, replayed: 99.90% | May 17; first full month June | C1 Availability |
| C2 | API response | 95.0% of calls in 2.0 s | 93.6% | No | -1.4 points | At least 99.2% | April 26; first full month May | C2 C7 API |
| C3 | EDI acknowledgement | 99.0% in 15 minutes | 100.0%; slowest 13.6 min | Yes | +1.0 point; 1.4 min at the slowest | 100% | Met now | C3 EDI January |
| C4 | Data loss if McAllen is lost | 15 minutes | Up to 309 min (January 7) | No | 294 minutes over | About 7 min at worst, while CKT-B is in service | May 3 | C4 Replication log, C4 Model |
| C5 | Recovery if McAllen is lost | 4 hours | 5 h 40 min, then up to 24 h for DNS; firewall blocks access | No | 25.7 hours over, with DNS | 3 h 50 min; margin 10 min | April 18, if the test confirms it | C5 Recovery |
| C6 | Recovery from corruption or encryption | Any point in 14 days, to 15 min; one locked copy | 20% of points can be restored; no locked copy | No | Longest gap 19.8 hours, against 15 min | Any point; locked copy kept 30 days | May 9 | C6 Backup chain |
| C7 | C1, C2 and C3 at 1.6 times volume | As C1, C2, C3 | C3 would fall to 92.5%; C1 and C2 already missed | No | -6.5 points on C3 if nothing changes | C2 at least 99.2%; C3 100%, slowest 10.5 min | October 1 | C2 C7 API, C7 EDI growth |
|   | Recommended package, US\$ | 72100 |   |   |   |   |   |   |
|   | Left in the allowance, US\$ | 23900 |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Change a blue or yellow value here and the workbook recalculates. "File nn" is the number of the record supplied with the request. |   |   |   |
| Item | Value | Unit | Source or reason |
| SCHEDULE C LEVELS |   |   |   |
| C1 availability, minimum | 0.999 | share | File 01, section 2 |
| C2 calls within 2.0 s, minimum | 0.95 | share | File 01, section 2 |
| C3 940s acknowledged within 15 min, minimum | 0.99 | share | File 01, section 2 |
| C4 data loss, maximum | 15 | min | File 01, section 2 |
| C5 recovery, maximum | 240 | min | File 01, section 2 (4 hours) |
| C7 growth in Brazos &amp; Vine volume | 1.6 | x | File 01, section 2. Applied to Brazos &amp; Vine only for C2 and C3; other clients are held at January 2026 levels |
| Platform Improvement Allowance | 96000 | US\$ | File 01, section 4 |
| DATABASE PROCESSOR |   |   |   |
| Virtual processors given to MCA-SQL01 | 16 |   | File 03, Virtual machines |
| Virtual processors SQL Server can use today | 4 |   | SQL Server 2019 Standard Edition uses the lesser of 4 sockets or 24 cores (product limit, general knowledge). File 03 shows 16 sockets of 1 core. File 06 confirms: CPUs 0-3 busy, 4-15 idle |
| Virtual processors usable after the change (2 sockets x 8 cores) | 16 |   | 2 sockets is inside the 4-socket limit; 16 cores is inside the 24-core limit and the 16 cores licensed (file 03, Licenses) |
| Hourly calls below which the processor line is fitted | 45000 | calls | Above this the four processors approach saturation and the line would be biased |
| NETWORK AND REPLICATION |   |   |   |
| Round-trip time, McAllen to Dallas | 22 | ms | File 11, section 3 |
| Replication TCP window today | 256 | KB | File 03, Storage and replication, row 13 |
| Replication TCP window proposed | 4096 | KB | Permitted range 64 KB to 8 MB (file 03). 4 MB is twice what 700 Mbps needs at 22 ms |
| Ceiling for replication traffic on CKT-B | 700 | Mbps | File 11, section 2. An eight-stream test carried 753 Mbps (file 11, section 3) |
| Index rebuild: changed data, today | 7.9 | GB/min | Average transfer at the 00:45 snapshot is about 120 GB for 15 minutes of rebuild; less ordinary change (file 07) |
| Index rebuild: duration | 22 | min | File 03, SQL Agent jobs |
| Index maintenance: changed data, after the change | 2 | GB/min | ASSUMPTION, and a limit to be built into the new job: work only on indexes that need it, with fewer threads |
| RECOVERY AND NETWORK OUTAGES |   |   |   |
| Life of portal, api and as2 DNS records today | 1440 | min | File 11, section 4 (\$TTL 86400 seconds) |
| Life of those records after the change | 5 | min | 300 seconds, proposed |
| Check of the Dallas domain controller at recovery | 15 | min | ASSUMPTION. Runs beside step 2 (30 min), so it does not lengthen the path |
| Interruption when traffic moves to the wireless circuit | 3 | min | ASSUMPTION, from INC-25126, when traffic moved from CKT-A to CKT-B in 3 minutes. To be proved at cutover |
| LABOR AND DATES |   |   |   |
| Configuration change in a Sunday window | 1850 | US\$ | File 12, Labor and rates |
| Dallas recovery test, full | 3600 | US\$ | File 12, Labor and rates |
| Order date | 2026-03-16 |   | File 12, Change calendar: earliest date for orders |
| Client names other than Brazos &amp; Vine have been replaced by "Other" throughout. |   |   |   |

**Sheet: C1 Availability**

| C1: availability recomputed from the incident register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Downtime is every minute in which the synthetic order transaction failed (file 04). Planned work is excused only on a Sunday, 00:00-04:00, with five business days' notice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overlapping incidents are counted once: each row counts only the minutes after the latest end time already counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Incident | Impact start | Restored | Order test | Cause | Notice sent | Business days' notice | Length, min | Excused, min | Not yet counted, min | Downtime, min | What removes it | Left: package only, min | Left: package and working rules, min | Holidays |
| INC-25081 | 2025-08-05 09:12 | 2025-08-05 10:40 | OK | Printing |   |   | 88 | 0 | 0 | 0 |   | 0 | 0 | 2025-09-01 |
| INC-25094 | 2025-08-14 13:07 | 2025-08-14 14:43 | FAILED | Both circuits cut (shared conduit) |   |   | 96 | 0 | 96 | 96 | OPT-06 wireless circuit | 3 | 3 | 2025-11-27 |
| INC-25103 | 2025-08-24 | 2025-08-24 02:10 | FAILED | Planned maintenance | 2025-08-12 | 8 | 130 | 130 | 130 | 0 |   | 0 | 0 | 2025-12-25 |
| INC-25111 | 2025-08-28 16:20 | 2025-08-28 17:05 | OK | Handhelds |   |   | 45 | 0 | 0 | 0 |   | 0 | 0 | 2026-01-01 |
| INC-25118 | 2025-09-09 10:26 | 2025-09-09 11:05 | FAILED | Firewall fault |   |   | 39 | 0 | 39 | 39 | Remains (that software fault fixed 2025-10-12) | 39 | 39 | 2026-01-19 |
| INC-25126 | 2025-09-22 15:41 | 2025-09-22 15:44 | FAILED | CKT-A optic failure |   |   | 3 | 0 | 3 | 3 | Remains | 3 | 3 |   |
| INC-25133 | 2025-09-30 07:15 | 2025-09-30 08:30 | OK | Partner - other client |   |   | 75 | 0 | 0 | 0 |   | 0 | 0 |   |
| INC-25140 | 2025-10-12 | 2025-10-12 04:22 | FAILED | Maintenance past 04:00 | 2025-10-01 | 7 | 262 | 240 | 262 | 22 | Rule: work backed out by 03:30 | 22 | 0 |   |
| INC-25144 | 2025-10-18 09:00 | 2025-10-18 12:05 | OK | DR test |   |   | 185 | 0 | 0 | 0 |   | 0 | 0 |   |
| INC-25151 | 2025-10-28 14:18 | 2025-10-28 14:37 | FAILED | Database processor limit |   |   | 19 | 0 | 19 | 19 | Processor layout corrected | 0 | 0 |   |
| INC-25158 | 2025-11-05 11:00 | 2025-11-05 12:15 | OK | Application |   |   | 75 | 0 | 0 | 0 |   | 0 | 0 |   |
| INC-25163 | 2025-11-12 | 2025-11-12 00:41 | FAILED | Certificate expired |   |   | 41 | 0 | 41 | 41 | Rule: expiry date monitored | 41 | 0 |   |
| INC-25166 | 2025-11-16 00:15 | 2025-11-16 02:20 | FAILED | Planned maintenance | 2025-11-05 | 7 | 125 | 125 | 125 | 0 |   | 0 | 0 |   |
| INC-25171 | 2025-11-19 14:22 | 2025-11-19 14:49 | FAILED | Database processor limit |   |   | 27 | 0 | 27 | 27 | Processor layout corrected | 0 | 0 |   |
| INC-25175 | 2025-11-24 14:05 | 2025-11-24 14:39 | FAILED | Database processor limit |   |   | 34 | 0 | 34 | 34 | Processor layout corrected | 0 | 0 |   |
| INC-25176 | 2025-11-25 14:05 | 2025-11-25 14:28 | FAILED | Database processor limit |   |   | 23 | 0 | 23 | 23 | Processor layout corrected | 0 | 0 |   |
| INC-25177 | 2025-11-25 14:16 | 2025-11-25 14:33 | FAILED | Same event as INC-25176 |   |   | 17 | 0 | 5 | 5 | Processor layout corrected | 0 | 0 |   |
| INC-25182 | 2025-12-04 10:12 | 2025-12-04 12:10 | FAILED | Both circuits cut (shared conduit) |   |   | 118 | 0 | 118 | 118 | OPT-06 wireless circuit | 3 | 3 |   |
| INC-25185 | 2025-12-09 03:47 | 2025-12-09 03:58 | FAILED | Server memory fault |   |   | 11 | 0 | 11 | 11 | Remains | 11 | 11 |   |
| INC-25189 | 2025-12-16 14:10 | 2025-12-16 14:41 | FAILED | Database processor limit |   |   | 31 | 0 | 31 | 31 | Processor layout corrected | 0 | 0 |   |
| INC-25190 | 2025-12-17 14:25 | 2025-12-17 14:49 | FAILED | Database processor limit |   |   | 24 | 0 | 24 | 24 | Processor layout corrected | 0 | 0 |   |
| INC-25194 | 2025-12-22 13:58 | 2025-12-22 14:34 | FAILED | Database processor limit |   |   | 36 | 0 | 36 | 36 | Processor layout corrected | 0 | 0 |   |
| INC-25197 | 2025-12-29 08:40 | 2025-12-29 09:30 | OK | Printing |   |   | 50 | 0 | 0 | 0 |   | 0 | 0 |   |
| INC-26004 | 2026-01-06 14:11 | 2026-01-06 14:38 | FAILED | Database processor limit |   |   | 27 | 0 | 27 | 27 | Processor layout corrected | 0 | 0 |   |
| INC-26009 | 2026-01-13 14:24 | 2026-01-13 14:46 | FAILED | Database processor limit |   |   | 22 | 0 | 22 | 22 | Processor layout corrected | 0 | 0 |   |
| INC-26011 | 2026-01-14 14:07 | 2026-01-14 14:41 | FAILED | Database processor limit |   |   | 34 | 0 | 34 | 34 | Processor layout corrected | 0 | 0 |   |
| INC-26013 | 2026-01-15 13:20 | 2026-01-15 15:05 | OK | Performance |   |   | 105 | 0 | 0 | 0 |   | 0 | 0 |   |
| INC-26015 | 2026-01-18 00:10 | 2026-01-18 01:20 | FAILED | Maintenance, short notice | 2026-01-15 | 1 | 70 | 0 | 70 | 70 | Rule: no work without five days' notice | 70 | 0 |   |
| INC-26018 | 2026-01-21 15:02 | 2026-01-21 15:20 | FAILED | Database processor limit |   |   | 18 | 0 | 18 | 18 | Processor layout corrected | 0 | 0 |   |
| INC-26021 | 2026-01-25 | 2026-01-25 02:35 | FAILED | Planned maintenance | 2026-01-14 | 6 | 155 | 155 | 155 | 0 |   | 0 | 0 |   |
| INC-26023 | 2026-01-28 14:16 | 2026-01-28 14:47 | FAILED | Database processor limit |   |   | 31 | 0 | 31 | 31 | Processor layout corrected | 0 | 0 |   |
| INC-26025 | 2026-01-29 14:33 | 2026-01-29 14:58 | FAILED | Database processor limit |   |   | 25 | 0 | 25 | 25 | Processor layout corrected | 0 | 0 |   |
| Result by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Minutes in month | Downtime, min | Availability | KPI summary reported | Allowed downtime, min | Margin, min | Meets C1? | Package only, min | Package only | With rules, min | Package and working rules | Margin, min |   |   |
| 2025-08-01 | 44640 | 96 | 0.9978 | 0.9978 | 44.64 | -51.36 | No | 3 | 0.9999 | 3 | 0.9999 | 41.64 |   |   |
| 2025-09-01 | 43200 | 42 | 0.999 | 0.999 | 43.2 | 1.2 | Yes | 42 | 0.999 | 42 | 0.999 | 1.2 |   |   |
| 2025-10-01 | 44640 | 41 | 0.9991 | 0.9995 | 44.64 | 3.64 | Yes | 22 | 0.9995 | 0 | 1 | 44.64 |   |   |
| 2025-11-01 | 43200 | 130 | 0.997 | 1 | 43.2 | -86.8 | No | 41 | 0.9991 | 0 | 1 | 43.2 |   |   |
| 2025-12-01 | 44640 | 220 | 0.9951 | 0.9974 | 44.64 | -175.36 | No | 14 | 0.9997 | 14 | 0.9997 | 30.64 |   |   |
| 2026-01-01 | 44640 | 227 | 0.9949 | 1 | 44.64 | -182.36 | No | 70 | 0.9984 | 0 | 1 | 44.64 |   |   |
|   |   |   |   | Downtime by cause, six months |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Cause | Minutes | Share |   |   |   |   |   |   |   |   |
|   |   |   |   | Both circuits cut (shared conduit) | 214 | 0.2831 |   |   |   |   |   |   |   |   |
|   |   |   |   | Database processor limit | 356 | 0.4709 |   |   |   |   |   |   |   |   |
|   |   |   |   | Maintenance outside the rules | 92 | 0.1217 |   |   |   |   |   |   |   |   |
|   |   |   |   | Certificate, firewall, server, optic | 94 | 0.1243 |   |   |   |   |   |   |   |   |
|   |   |   |   | Total | 756 | 1 |   |   |   |   |   |   |   |   |

**Sheet: C2 C7 API**

| C2 and C7: API response, and the processor needed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hourly counts from file 05. A call counts as in time if completed in 2.0 seconds or less; a timeout or 5xx reply counts as late. Only calls received 05:00-21:00 are measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cores needed = straight line through hours below the fitting limit on Inputs. Growth is applied to Brazos &amp; Vine calls only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   |   | Value |   |   |   |   |   |   |   |   |   | Processor model and projection | Value |
| Calls received 05:00-21:00, January |   |   |   | 18149231 |   |   |   |   |   |   |   |   |   | Cores per call/hour (slope) | 0.0001 |
| In time |   |   |   | 16988286 |   |   |   |   |   |   |   |   |   | Cores at no load (intercept) | 0.3008 |
| C2 result, January 2026 |   |   |   | 0.936 |   |   |   |   |   |   |   |   |   | Peak cores needed, January volumes | 4.4993 |
| Margin against C2 (percentage points) |   |   |   | -1.3967 |   |   |   |   |   |   |   |   |   | Peak cores needed, growth volumes | 6.0588 |
| Late calls that fell 13:00-17:00 |   |   |   | 0.8409 |   |   |   |   |   |   |   |   |   | Hours in C2 time needing more than the usable cores today: January | 11 |
| Highest hourly call count, January |   |   |   | 70381 |   |   |   |   |   |   |   |   |   | ... and at growth, if nothing is changed | 191 |
| Highest hourly call count at growth |   |   |   | 96524.2 |   |   |   |   |   |   |   |   |   | Peak load on 16 cores: January volumes | 0.2812 |
| Growth in all calls, 05:00-21:00 |   |   |   | 1.3724 |   |   |   |   |   |   |   |   |   | Peak load on 16 cores: growth volumes | 0.3787 |
| Array peak IOPS in month / rated 62,000 |   |   |   | 0.3894 |   |   |   |   |   |   |   |   |   | (mean calls in fitted hours) | 18699.2 |
| Slowest 15-minute data read in month, ms |   |   |   | 2.92 |   |   |   |   |   |   |   |   |   | (mean cores in fitted hours) | 1.4163 |
| Highest whole-server processor reading, % |   |   |   | 26.2 |   |   |   |   |   |   |   |   |   | Worst hour observed while processors were under 50% busy: in time | 0.9923 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Projected C2 result after the change, January and growth volumes: at least | 0.9923 |
| Date | Hour | Calls, total | Calls, Brazos &amp; Vine | Calls, other clients | In time (&lt;=2 s) | Timeout or 5xx | In C2 hours? | In time % | Cores in use | Use for model? (0 = planned work or 00:30 index rebuild) | Calls at growth | Cores needed, January | Cores needed, growth |   |   |
| 2026-01-01 | 0 | 2057 | 1086 | 971 | 2044 | 1 | 0 | 0.9937 | 1.0009 | 0 | 2708.6 | 0.4235 | 0.4624 |   |   |
| 2026-01-01 | 1 | 1759 | 922 | 837 | 1749 | 2 | 0 | 0.9943 | 0.4072 | 1 | 2312.2 | 0.4057 | 0.4387 |   |   |
| 2026-01-01 | 2 | 1625 | 834 | 791 | 1619 | 0 | 0 | 0.9963 | 0.3983 | 1 | 2125.4 | 0.3977 | 0.4276 |   |   |
| 2026-01-01 | 3 | 1939 | 994 | 945 | 1933 | 0 | 0 | 0.9969 | 0.4182 | 1 | 2535.4 | 0.4164 | 0.452 |   |   |
| 2026-01-01 | 4 | 3424 | 1750 | 1674 | 3412 | 0 | 0 | 0.9965 | 0.5053 | 1 | 4474 | 0.505 | 0.5677 |   |   |
| 2026-01-01 | 5 | 6414 | 3989 | 2425 | 6391 | 1 | 1 | 0.9964 | 0.6813 | 1 | 8807.4 | 0.6834 | 0.8262 |   |   |
| 2026-01-01 | 6 | 9753 | 5948 | 3805 | 9698 | 4 | 1 | 0.9944 | 0.8882 | 1 | 13321.8 | 0.8826 | 1.0955 |   |   |
| 2026-01-01 | 7 | 12368 | 7724 | 4644 | 12308 | 8 | 1 | 0.9951 | 1.0384 | 1 | 17002.4 | 1.0386 | 1.315 |   |   |
| 2026-01-01 | 8 | 14802 | 9264 | 5538 | 14740 | 9 | 1 | 0.9958 | 1.1823 | 1 | 20360.4 | 1.1838 | 1.5154 |   |   |
| 2026-01-01 | 9 | 16531 | 10176 | 6355 | 16460 | 4 | 1 | 0.9957 | 1.2765 | 1 | 22636.6 | 1.2869 | 1.6511 |   |   |
| 2026-01-01 | 10 | 17530 | 10846 | 6684 | 17451 | 8 | 1 | 0.9955 | 1.3335 | 1 | 24037.6 | 1.3465 | 1.7347 |   |   |
| 2026-01-01 | 11 | 17072 | 10698 | 6374 | 16980 | 8 | 1 | 0.9946 | 1.3243 | 1 | 23490.8 | 1.3192 | 1.7021 |   |   |
| 2026-01-01 | 12 | 16512 | 10236 | 6276 | 16434 | 7 | 1 | 0.9953 | 1.2853 | 1 | 22653.6 | 1.2858 | 1.6522 |   |   |
| 2026-01-01 | 13 | 17565 | 10948 | 6617 | 17477 | 13 | 1 | 0.995 | 1.3574 | 1 | 24133.8 | 1.3486 | 1.7405 |   |   |
| 2026-01-01 | 14 | 20292 | 12849 | 7443 | 20199 | 7 | 1 | 0.9954 | 1.4969 | 1 | 28001.4 | 1.5113 | 1.9712 |   |   |
| 2026-01-01 | 15 | 19887 | 12246 | 7641 | 19800 | 6 | 1 | 0.9956 | 1.4885 | 1 | 27234.6 | 1.4871 | 1.9254 |   |   |
| 2026-01-01 | 16 | 17806 | 11176 | 6630 | 17703 | 11 | 1 | 0.9942 | 1.3611 | 1 | 24511.6 | 1.363 | 1.763 |   |   |
| 2026-01-01 | 17 | 16093 | 9879 | 6214 | 16014 | 7 | 1 | 0.9951 | 1.2531 | 1 | 22020.4 | 1.2608 | 1.6144 |   |   |
| 2026-01-01 | 18 | 14230 | 8604 | 5626 | 14175 | 4 | 1 | 0.9961 | 1.1482 | 1 | 19392.4 | 1.1496 | 1.4576 |   |   |
| 2026-01-01 | 19 | 12024 | 7490 | 4534 | 11979 | 0 | 1 | 0.9963 | 1.0241 | 1 | 16518 | 1.0181 | 1.2861 |   |   |
| 2026-01-01 | 20 | 9257 | 5810 | 3447 | 9221 | 1 | 1 | 0.9961 | 0.841 | 1 | 12743 | 0.853 | 1.0609 |   |   |
| 2026-01-01 | 21 | 6257 | 3187 | 3070 | 6224 | 2 | 0 | 0.9947 | 0.668 | 1 | 8169.2 | 0.674 | 0.7881 |   |   |
| 2026-01-01 | 22 | 4034 | 2118 | 1916 | 4016 | 1 | 0 | 0.9955 | 0.5386 | 1 | 5304.8 | 0.5414 | 0.6172 |   |   |
| 2026-01-01 | 23 | 2801 | 1412 | 1389 | 2787 | 1 | 0 | 0.995 | 0.4712 | 1 | 3648.2 | 0.4679 | 0.5184 |   |   |
| 2026-01-02 | 0 | 5836 | 2969 | 2867 | 5808 | 1 | 0 | 0.9952 | 1.2257 | 0 | 7617.4 | 0.6489 | 0.7552 |   |   |
| 2026-01-02 | 1 | 5161 | 2654 | 2507 | 5138 | 4 | 0 | 0.9955 | 0.6055 | 1 | 6753.4 | 0.6086 | 0.7036 |   |   |
| 2026-01-02 | 2 | 4664 | 2417 | 2247 | 4646 | 1 | 0 | 0.9961 | 0.5775 | 1 | 6114.2 | 0.579 | 0.6655 |   |   |
| 2026-01-02 | 3 | 5728 | 2919 | 2809 | 5703 | 2 | 0 | 0.9956 | 0.6351 | 1 | 7479.4 | 0.6425 | 0.7469 |   |   |
| 2026-01-02 | 4 | 9304 | 4874 | 4430 | 9258 | 5 | 0 | 0.9951 | 0.8568 | 1 | 12228.4 | 0.8558 | 1.0302 |   |   |
| 2026-01-02 | 5 | 17856 | 11127 | 6729 | 17761 | 10 | 1 | 0.9947 | 1.3596 | 1 | 24532.2 | 1.366 | 1.7642 |   |   |
| 2026-01-02 | 6 | 27756 | 17096 | 10660 | 27599 | 13 | 1 | 0.9943 | 1.9697 | 1 | 38013.6 | 1.9565 | 2.5684 |   |   |
| 2026-01-02 | 7 | 34501 | 21278 | 13223 | 34328 | 16 | 1 | 0.995 | 2.3539 | 1 | 47267.8 | 2.3589 | 3.1205 |   |   |
| 2026-01-02 | 8 | 41780 | 26068 | 15712 | 41417 | 17 | 1 | 0.9913 | 2.7782 | 1 | 57420.8 | 2.7931 | 3.7262 |   |   |
| 2026-01-02 | 9 | 46276 | 28413 | 17863 | 45704 | 17 | 1 | 0.9876 | 3.0469 | 1 | 63323.8 | 3.0613 | 4.0783 |   |   |
| 2026-01-02 | 10 | 48588 | 30350 | 18238 | 47852 | 30 | 1 | 0.9849 | 3.1802 | 1 | 66798 | 3.1992 | 4.2855 |   |   |
| 2026-01-02 | 11 | 47604 | 29736 | 17868 | 46885 | 15 | 1 | 0.9849 | 3.1607 | 1 | 65445.6 | 3.1405 | 4.2049 |   |   |
| 2026-01-02 | 12 | 47011 | 28997 | 18014 | 46360 | 18 | 1 | 0.9862 | 3.0943 | 1 | 64409.2 | 3.1052 | 4.143 |   |   |
| 2026-01-02 | 13 | 51170 | 31929 | 19241 | 49622 | 18 | 1 | 0.9697 | 3.3463 | 1 | 70327.4 | 3.3533 | 4.4961 |   |   |
| 2026-01-02 | 14 | 55132 | 34776 | 20356 | 50438 | 88 | 1 | 0.9149 | 3.5889 | 1 | 75997.6 | 3.5896 | 4.8343 |   |   |
| 2026-01-02 | 15 | 55949 | 34474 | 21475 | 51661 | 18 | 1 | 0.9234 | 3.6287 | 1 | 76633.4 | 3.6384 | 4.8723 |   |   |
| 2026-01-02 | 16 | 50558 | 31587 | 18971 | 49236 | 14 | 1 | 0.9739 | 3.3169 | 1 | 69510.2 | 3.3168 | 4.4473 |   |   |
| 2026-01-02 | 17 | 44265 | 27555 | 16710 | 43785 | 22 | 1 | 0.9892 | 2.938 | 1 | 60798 | 2.9414 | 3.9276 |   |   |

… (702 more rows in the original file)

**Sheet: C3 EDI January**

| C3: EDI acknowledgement, January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All 940 documents in file 09, with other clients' names removed. Time is from receipt of the 940 to dispatch of the 997. |   |   |   |   |   |   |   |
| Client | Received | 997 sent | Order lines | Translate, s | Minutes to 997 | Result | Value |
| Other | 2026-01-01 04:26 | 2026-01-01 04:26 | 25 | 4 | 0.1333 | Brazos &amp; Vine 940s | 8190 |
| Other | 2026-01-01 05:37 | 2026-01-01 05:37 | 61 | 9 | 0.2167 | Acknowledged within 15 minutes | 8190 |
| BVM | 2026-01-01 06:00 | 2026-01-01 06:00 | 30 | 5 | 0.15 | C3 result | 1 |
| BVM | 2026-01-01 06:00 | 2026-01-01 06:01 | 45 | 7 | 0.1833 | Slowest, minutes | 13.6333 |
| BVM | 2026-01-01 06:01 | 2026-01-01 06:01 | 20 | 4 | 0.1333 | Margin to 15 minutes at the slowest | 1.3667 |
| BVM | 2026-01-01 06:01 | 2026-01-01 06:01 | 36 | 6 | 0.1833 | Average time to translate a document, s | 6.0114 |
| BVM | 2026-01-01 06:01 | 2026-01-01 06:01 | 65 | 9 | 0.2833 | Share of the month the translator was busy | 0.029 |
| BVM | 2026-01-01 06:01 | 2026-01-01 06:01 | 19 | 4 | 0.2667 |   |   |
| BVM | 2026-01-01 06:01 | 2026-01-01 06:02 | 98 | 13 | 0.2833 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:02 | 22 | 4 | 0.25 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:02 | 28 | 5 | 0.15 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:02 | 44 | 7 | 0.1833 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:02 | 62 | 9 | 0.2167 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:03 | 39 | 6 | 0.1667 |   |   |
| BVM | 2026-01-01 06:02 | 2026-01-01 06:03 | 28 | 4 | 0.2 |   |   |
| Other | 2026-01-01 07:11 | 2026-01-01 07:12 | 47 | 7 | 0.1833 |   |   |
| Other | 2026-01-01 07:13 | 2026-01-01 07:13 | 24 | 4 | 0.1333 |   |   |
| Other | 2026-01-01 07:31 | 2026-01-01 07:31 | 10 | 3 | 0.1167 |   |   |
| Other | 2026-01-01 07:33 | 2026-01-01 07:33 | 14 | 3 | 0.1167 |   |   |
| Other | 2026-01-01 08:08 | 2026-01-01 08:09 | 132 | 17 | 0.35 |   |   |
| Other | 2026-01-01 08:26 | 2026-01-01 08:26 | 46 | 7 | 0.1833 |   |   |
| Other | 2026-01-01 08:28 | 2026-01-01 08:28 | 111 | 14 | 0.3 |   |   |
| Other | 2026-01-01 09:13 | 2026-01-01 09:14 | 46 | 7 | 0.1833 |   |   |
| Other | 2026-01-01 09:17 | 2026-01-01 09:18 | 35 | 6 | 0.1667 |   |   |
| Other | 2026-01-01 09:44 | 2026-01-01 09:44 | 28 | 5 | 0.15 |   |   |
| Other | 2026-01-01 09:49 | 2026-01-01 09:49 | 110 | 14 | 0.3 |   |   |
| Other | 2026-01-01 10:20 | 2026-01-01 10:20 | 36 | 6 | 0.1667 |   |   |
| BVM | 2026-01-01 10:30 | 2026-01-01 10:30 | 23 | 4 | 0.1333 |   |   |
| BVM | 2026-01-01 10:30 | 2026-01-01 10:30 | 32 | 6 | 0.1667 |   |   |
| BVM | 2026-01-01 10:30 | 2026-01-01 10:30 | 56 | 8 | 0.2 |   |   |
| BVM | 2026-01-01 10:30 | 2026-01-01 10:30 | 32 | 5 | 0.2167 |   |   |
| BVM | 2026-01-01 10:31 | 2026-01-01 10:31 | 31 | 5 | 0.15 |   |   |
| BVM | 2026-01-01 10:31 | 2026-01-01 10:31 | 46 | 7 | 0.1833 |   |   |
| BVM | 2026-01-01 10:31 | 2026-01-01 10:31 | 20 | 4 | 0.15 |   |   |
| BVM | 2026-01-01 10:31 | 2026-01-01 10:32 | 68 | 9 | 0.2833 |   |   |
| BVM | 2026-01-01 10:31 | 2026-01-01 10:32 | 10 | 2 | 0.1833 |   |   |
| BVM | 2026-01-01 10:32 | 2026-01-01 10:32 | 44 | 7 | 0.2 |   |   |
| BVM | 2026-01-01 10:32 | 2026-01-01 10:32 | 27 | 5 | 0.15 |   |   |
| BVM | 2026-01-01 10:32 | 2026-01-01 10:32 | 19 | 4 | 0.2167 |   |   |
| BVM | 2026-01-01 10:32 | 2026-01-01 10:32 | 42 | 6 | 0.1667 |   |   |
| BVM | 2026-01-01 10:32 | 2026-01-01 10:33 | 57 | 8 | 0.2 |   |   |
| Other | 2026-01-01 10:37 | 2026-01-01 10:37 | 36 | 6 | 0.1667 |   |   |
| Other | 2026-01-01 10:49 | 2026-01-01 10:50 | 22 | 4 | 0.1333 |   |   |
| Other | 2026-01-01 10:54 | 2026-01-01 10:54 | 37 | 6 | 0.1667 |   |   |
| Other | 2026-01-01 11:02 | 2026-01-01 11:02 | 59 | 9 | 0.2167 |   |   |
| Other | 2026-01-01 11:14 | 2026-01-01 11:14 | 43 | 7 | 0.1833 |   |   |
| Other | 2026-01-01 11:25 | 2026-01-01 11:26 | 80 | 11 | 0.25 |   |   |
| Other | 2026-01-01 11:26 | 2026-01-01 11:26 | 30 | 5 | 0.25 |   |   |
| Other | 2026-01-01 11:26 | 2026-01-01 11:27 | 40 | 6 | 0.1667 |   |   |
| Other | 2026-01-01 11:36 | 2026-01-01 11:36 | 52 | 8 | 0.2 |   |   |
| Other | 2026-01-01 11:44 | 2026-01-01 11:44 | 39 | 6 | 0.1667 |   |   |
| Other | 2026-01-01 11:50 | 2026-01-01 11:50 | 20 | 4 | 0.1333 |   |   |
| Other | 2026-01-01 11:53 | 2026-01-01 11:53 | 22 | 4 | 0.1333 |   |   |
| Other | 2026-01-01 11:55 | 2026-01-01 11:56 | 33 | 5 | 0.15 |   |   |
| Other | 2026-01-01 12:15 | 2026-01-01 12:15 | 21 | 4 | 0.1333 |   |   |
| Other | 2026-01-01 12:21 | 2026-01-01 12:21 | 55 | 8 | 0.2 |   |   |
| Other | 2026-01-01 12:26 | 2026-01-01 12:27 | 36 | 6 | 0.1667 |   |   |

… (12,885 more rows in the original file)

**Sheet: C7 EDI growth**

| C7: EDI queue at 1.6 times Brazos &amp; Vine volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every January document, plus three added for each five from Brazos &amp; Vine, arriving at the same moment and taking as long as the document it copies. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule taken from the January log: translation starts 2 s after receipt or when an engine is free, and the 997 leaves 2 s after translation ends. With one engine and January volumes this reproduces every time in file 09. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Random choices of the added documents gave 92.3% to 93.3% with one engine and 100% with two. If the growth came as larger documents instead of more of them, one engine would give 96.9%. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Client | Record | Received | Received, s from 1 Jan | Translate, s | ONE ENGINE ends, s | ONE ENGINE minutes to 997 | TWO ENGINES starts, s | Engine 1 free, s | Engine 2 free, s | TWO ENGINES minutes to 997 | Result, Brazos &amp; Vine documents | One engine | Two engines |
| Other | January | 2026-01-01 04:26 | 15999 | 4 | 16005 | 0.1333 | 16001 | 16005 | 0 | 0.1333 | Documents | 13104 | 13104 |
| Other | January | 2026-01-01 05:37 | 20222 | 9 | 20233 | 0.2167 | 20224 | 16005 | 20233 | 0.2167 | Within 15 minutes | 12117 | 13104 |
| BVM | January | 2026-01-01 06:00 | 21600 | 5 | 21607 | 0.15 | 21602 | 21607 | 20233 | 0.15 | C3 result at growth | 0.9247 | 1 |
| BVM | January | 2026-01-01 06:00 | 21655 | 7 | 21664 | 0.1833 | 21657 | 21607 | 21664 | 0.1833 | Slowest, minutes | 23.2167 | 10.5333 |
| BVM | Added | 2026-01-01 06:00 | 21655 | 7 | 21671 | 0.3 | 21657 | 21664 | 21664 | 0.1833 |   |   |   |
| BVM | January | 2026-01-01 06:01 | 21674 | 4 | 21680 | 0.1333 | 21676 | 21680 | 21664 | 0.1333 |   |   |   |
| BVM | January | 2026-01-01 06:01 | 21677 | 6 | 21686 | 0.1833 | 21679 | 21680 | 21685 | 0.1667 |   |   |   |
| BVM | Added | 2026-01-01 06:01 | 21677 | 6 | 21692 | 0.2833 | 21680 | 21686 | 21685 | 0.1833 |   |   |   |
| BVM | January | 2026-01-01 06:01 | 21680 | 9 | 21701 | 0.3833 | 21685 | 21686 | 21694 | 0.2667 |   |   |   |
| BVM | Added | 2026-01-01 06:01 | 21680 | 9 | 21710 | 0.5333 | 21686 | 21695 | 21694 | 0.2833 |   |   |   |
| BVM | January | 2026-01-01 06:01 | 21685 | 4 | 21714 | 0.5167 | 21694 | 21695 | 21698 | 0.25 |   |   |   |
| BVM | January | 2026-01-01 06:01 | 21716 | 13 | 21731 | 0.2833 | 21718 | 21731 | 21698 | 0.2833 |   |   |   |
| BVM | Added | 2026-01-01 06:01 | 21716 | 13 | 21744 | 0.5 | 21718 | 21731 | 21731 | 0.2833 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21722 | 4 | 21748 | 0.4667 | 21731 | 21735 | 21731 | 0.25 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21736 | 5 | 21753 | 0.3167 | 21738 | 21735 | 21743 | 0.15 |   |   |   |
| BVM | Added | 2026-01-01 06:02 | 21736 | 5 | 21758 | 0.4 | 21738 | 21743 | 21743 | 0.15 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21747 | 7 | 21765 | 0.3333 | 21749 | 21756 | 21743 | 0.1833 |   |   |   |
| BVM | Added | 2026-01-01 06:02 | 21747 | 7 | 21772 | 0.45 | 21749 | 21756 | 21756 | 0.1833 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21762 | 9 | 21781 | 0.35 | 21764 | 21773 | 21756 | 0.2167 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21777 | 6 | 21787 | 0.2 | 21779 | 21773 | 21785 | 0.1667 |   |   |   |
| BVM | Added | 2026-01-01 06:02 | 21777 | 6 | 21793 | 0.3 | 21779 | 21785 | 21785 | 0.1667 |   |   |   |
| BVM | January | 2026-01-01 06:02 | 21779 | 4 | 21797 | 0.3333 | 21785 | 21789 | 21785 | 0.2 |   |   |   |
| Other | January | 2026-01-01 07:11 | 25913 | 7 | 25922 | 0.1833 | 25915 | 21789 | 25922 | 0.1833 |   |   |   |
| Other | January | 2026-01-01 07:13 | 26000 | 4 | 26006 | 0.1333 | 26002 | 26006 | 25922 | 0.1333 |   |   |   |
| Other | January | 2026-01-01 07:31 | 27095 | 3 | 27100 | 0.1167 | 27097 | 26006 | 27100 | 0.1167 |   |   |   |
| Other | January | 2026-01-01 07:33 | 27190 | 3 | 27195 | 0.1167 | 27192 | 27195 | 27100 | 0.1167 |   |   |   |
| Other | January | 2026-01-01 08:08 | 29335 | 17 | 29354 | 0.35 | 29337 | 27195 | 29354 | 0.35 |   |   |   |
| Other | January | 2026-01-01 08:26 | 30386 | 7 | 30395 | 0.1833 | 30388 | 30395 | 29354 | 0.1833 |   |   |   |
| Other | January | 2026-01-01 08:28 | 30485 | 14 | 30501 | 0.3 | 30487 | 30395 | 30501 | 0.3 |   |   |   |
| Other | January | 2026-01-01 09:13 | 33234 | 7 | 33243 | 0.1833 | 33236 | 33243 | 30501 | 0.1833 |   |   |   |
| Other | January | 2026-01-01 09:17 | 33479 | 6 | 33487 | 0.1667 | 33481 | 33243 | 33487 | 0.1667 |   |   |   |
| Other | January | 2026-01-01 09:44 | 35049 | 5 | 35056 | 0.15 | 35051 | 35056 | 33487 | 0.15 |   |   |   |
| Other | January | 2026-01-01 09:49 | 35352 | 14 | 35368 | 0.3 | 35354 | 35056 | 35368 | 0.3 |   |   |   |
| Other | January | 2026-01-01 10:20 | 37249 | 6 | 37257 | 0.1667 | 37251 | 37257 | 35368 | 0.1667 |   |   |   |
| BVM | January | 2026-01-01 10:30 | 37824 | 4 | 37830 | 0.1333 | 37826 | 37257 | 37830 | 0.1333 |   |   |   |
| BVM | Added | 2026-01-01 10:30 | 37824 | 4 | 37834 | 0.2 | 37826 | 37830 | 37830 | 0.1333 |   |   |   |
| BVM | January | 2026-01-01 10:30 | 37829 | 6 | 37840 | 0.2167 | 37831 | 37837 | 37830 | 0.1667 |   |   |   |
| BVM | Added | 2026-01-01 10:30 | 37829 | 6 | 37846 | 0.3167 | 37831 | 37837 | 37837 | 0.1667 |   |   |   |
| BVM | January | 2026-01-01 10:30 | 37836 | 8 | 37854 | 0.3333 | 37838 | 37846 | 37837 | 0.2 |   |   |   |
| BVM | January | 2026-01-01 10:30 | 37840 | 5 | 37859 | 0.35 | 37842 | 37846 | 37847 | 0.15 |   |   |   |
| BVM | Added | 2026-01-01 10:30 | 37840 | 5 | 37864 | 0.4333 | 37846 | 37851 | 37847 | 0.2167 |   |   |   |
| BVM | January | 2026-01-01 10:31 | 37874 | 5 | 37881 | 0.15 | 37876 | 37851 | 37881 | 0.15 |   |   |   |
| BVM | January | 2026-01-01 10:31 | 37900 | 7 | 37909 | 0.1833 | 37902 | 37909 | 37881 | 0.1833 |   |   |   |
| BVM | Added | 2026-01-01 10:31 | 37900 | 7 | 37916 | 0.3 | 37902 | 37909 | 37909 | 0.1833 |   |   |   |
| BVM | January | 2026-01-01 10:31 | 37906 | 4 | 37920 | 0.2667 | 37909 | 37913 | 37909 | 0.15 |   |   |   |
| BVM | Added | 2026-01-01 10:31 | 37906 | 4 | 37924 | 0.3333 | 37909 | 37913 | 37913 | 0.15 |   |   |   |
| BVM | January | 2026-01-01 10:31 | 37907 | 9 | 37933 | 0.4667 | 37913 | 37922 | 37913 | 0.2833 |   |   |   |
| BVM | January | 2026-01-01 10:31 | 37915 | 2 | 37935 | 0.3667 | 37917 | 37922 | 37919 | 0.1 |   |   |   |
| BVM | Added | 2026-01-01 10:31 | 37915 | 2 | 37937 | 0.4 | 37919 | 37922 | 37921 | 0.1333 |   |   |   |
| BVM | January | 2026-01-01 10:32 | 37921 | 7 | 37944 | 0.4167 | 37923 | 37922 | 37930 | 0.1833 |   |   |   |
| BVM | January | 2026-01-01 10:32 | 37943 | 5 | 37950 | 0.15 | 37945 | 37950 | 37930 | 0.15 |   |   |   |
| BVM | January | 2026-01-01 10:32 | 37943 | 4 | 37954 | 0.2167 | 37945 | 37950 | 37949 | 0.1333 |   |   |   |
| BVM | Added | 2026-01-01 10:32 | 37943 | 5 | 37959 | 0.3 | 37949 | 37950 | 37954 | 0.2167 |   |   |   |
| BVM | Added | 2026-01-01 10:32 | 37943 | 4 | 37963 | 0.3667 | 37950 | 37954 | 37954 | 0.2167 |   |   |   |
| BVM | January | 2026-01-01 10:32 | 37966 | 6 | 37974 | 0.1667 | 37968 | 37974 | 37954 | 0.1667 |   |   |   |

… (17,801 more rows in the original file)

**Sheet: C4 Replication log**

| C4: age of the newest usable copy in Dallas, January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From file 07. A snapshot can be used only when its transfer has finished. Just before that moment, a loss of McAllen would cost everything since the previous completed snapshot: that is the exposure. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Snapshot | Transfer start | Transfer end | Changed GB | Completed? | Previous usable snapshot | Exposure just before completion, min | Minutes over 15 | Cycles covered | GB per 15 min | Result | Value |
| 418208 | 2026-01-01 | 2026-01-01 | 2026-01-01 00:01 | 1.2 | 1 |   |   |   | 1 | 1.2 | Worst exposure in January, minutes | 308.967 |
| 418209 | 2026-01-01 00:15 | 2026-01-01 00:15 | 2026-01-01 00:16 | 1 | 1 | 2026-01-01 | 16.5333 | 1.5333 | 1 | 1 | Recorded at | 2026-01-07 05:53 |
| 418210 | 2026-01-01 00:30 | 2026-01-01 00:30 | 2026-01-01 00:31 | 0.97 | 1 | 2026-01-01 00:15 | 16.45 | 1.45 | 1 | 0.97 | Best exposure in January, minutes | 16.45 |
| 418211 | 2026-01-01 00:45 | 2026-01-01 00:45 | 2026-01-01 03:27 | 115.37 | 1 | 2026-01-01 00:30 | 177.683 | 162.683 | 1 | 115.37 | Margin against C4, minutes | -293.967 |
| 418212 | 2026-01-01 01:00 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 1 | 5.7927 | Share of the month in which a loss would have exceeded 15 minutes | 0.6751 |
| 418213 | 2026-01-01 01:15 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 2 | 5.7927 | Cycles skipped because the last transfer was still running | 807 |
| 418214 | 2026-01-01 01:30 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 3 | 5.7927 | Share of cycles skipped | 0.2712 |
| 418215 | 2026-01-01 01:45 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 4 | 5.7927 | Average size of the 00:45 snapshot, GB | 120.811 |
| 418216 | 2026-01-01 02:00 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 5 | 5.7927 | Rate one session can reach: 256 KB window at 22 ms, Mbps | 95.3251 |
| 418217 | 2026-01-01 02:15 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 6 | 5.7927 | Rate seen in the log: average, Mbps | 94.3 |
| 418218 | 2026-01-01 02:30 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 7 | 5.7927 | Rate with the proposed window before the ceiling, Mbps | 1525.2 |
| 418219 | 2026-01-01 02:45 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 8 | 5.7927 | Rate after the change (lesser of that and the ceiling), Mbps | 700 |
| 418220 | 2026-01-01 03:00 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 9 | 5.7927 | Smallest window that fills the ceiling, KB | 1879.88 |
| 418221 | 2026-01-01 03:15 |   |   |   | 0 | 2026-01-01 00:45 |   |   | 10 | 5.7927 |   |   |
| 418222 | 2026-01-01 03:30 | 2026-01-01 03:30 | 2026-01-01 05:00 | 63.72 | 1 | 2026-01-01 00:45 | 255.367 | 92.6833 | 11 | 5.7927 |   |   |
| 418223 | 2026-01-01 03:45 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 1 | 1.1743 |   |   |
| 418224 | 2026-01-01 04:00 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 2 | 1.1743 |   |   |
| 418225 | 2026-01-01 04:15 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 3 | 1.1743 |   |   |
| 418226 | 2026-01-01 04:30 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 4 | 1.1743 |   |   |
| 418227 | 2026-01-01 04:45 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 5 | 1.1743 |   |   |
| 418228 | 2026-01-01 05:00 |   |   |   | 0 | 2026-01-01 03:30 |   |   | 6 | 1.1743 |   |   |
| 418229 | 2026-01-01 05:15 | 2026-01-01 05:15 | 2026-01-01 05:26 | 8.22 | 1 | 2026-01-01 03:30 | 116.667 | 26.3 | 7 | 1.1743 |   |   |
| 418230 | 2026-01-01 05:30 | 2026-01-01 05:30 | 2026-01-01 05:32 | 1.61 | 1 | 2026-01-01 05:15 | 17.35 | 2.35 | 1 | 1.61 |   |   |
| 418231 | 2026-01-01 05:45 | 2026-01-01 05:45 | 2026-01-01 05:47 | 1.7 | 1 | 2026-01-01 05:30 | 17.5 | 2.5 | 1 | 1.7 |   |   |
| 418232 | 2026-01-01 06:00 | 2026-01-01 06:00 | 2026-01-01 06:02 | 1.85 | 1 | 2026-01-01 05:45 | 17.7667 | 2.7667 | 1 | 1.85 |   |   |
| 418233 | 2026-01-01 06:15 | 2026-01-01 06:15 | 2026-01-01 06:17 | 1.97 | 1 | 2026-01-01 06:00 | 17.8667 | 2.8667 | 1 | 1.97 |   |   |
| 418234 | 2026-01-01 06:30 | 2026-01-01 06:30 | 2026-01-01 06:33 | 2.14 | 1 | 2026-01-01 06:15 | 18.1 | 3.1 | 1 | 2.14 |   |   |
| 418235 | 2026-01-01 06:45 | 2026-01-01 06:45 | 2026-01-01 06:48 | 2.21 | 1 | 2026-01-01 06:30 | 18.25 | 3.25 | 1 | 2.21 |   |   |
| 418236 | 2026-01-01 07:00 | 2026-01-01 07:00 | 2026-01-01 07:03 | 2.33 | 1 | 2026-01-01 06:45 | 18.4167 | 3.4167 | 1 | 2.33 |   |   |
| 418237 | 2026-01-01 07:15 | 2026-01-01 07:15 | 2026-01-01 07:18 | 2.38 | 1 | 2026-01-01 07:00 | 18.45 | 3.45 | 1 | 2.38 |   |   |
| 418238 | 2026-01-01 07:30 | 2026-01-01 07:30 | 2026-01-01 07:33 | 2.57 | 1 | 2026-01-01 07:15 | 18.7333 | 3.7333 | 1 | 2.57 |   |   |
| 418239 | 2026-01-01 07:45 | 2026-01-01 07:45 | 2026-01-01 07:48 | 2.58 | 1 | 2026-01-01 07:30 | 18.6833 | 3.6833 | 1 | 2.58 |   |   |
| 418240 | 2026-01-01 08:00 | 2026-01-01 08:00 | 2026-01-01 08:03 | 2.66 | 1 | 2026-01-01 07:45 | 18.8833 | 3.8833 | 1 | 2.66 |   |   |
| 418241 | 2026-01-01 08:15 | 2026-01-01 08:15 | 2026-01-01 08:18 | 2.77 | 1 | 2026-01-01 08:00 | 18.9833 | 3.9833 | 1 | 2.77 |   |   |
| 418242 | 2026-01-01 08:30 | 2026-01-01 08:30 | 2026-01-01 08:34 | 2.86 | 1 | 2026-01-01 08:15 | 19.1 | 4.1 | 1 | 2.86 |   |   |
| 418243 | 2026-01-01 08:45 | 2026-01-01 08:45 | 2026-01-01 08:49 | 3.07 | 1 | 2026-01-01 08:30 | 19.4333 | 4.4333 | 1 | 3.07 |   |   |
| 418244 | 2026-01-01 09:00 | 2026-01-01 09:00 | 2026-01-01 09:04 | 3.06 | 1 | 2026-01-01 08:45 | 19.4333 | 4.4333 | 1 | 3.06 |   |   |
| 418245 | 2026-01-01 09:15 | 2026-01-01 09:15 | 2026-01-01 09:19 | 3.06 | 1 | 2026-01-01 09:00 | 19.45 | 4.45 | 1 | 3.06 |   |   |
| 418246 | 2026-01-01 09:30 | 2026-01-01 09:30 | 2026-01-01 09:34 | 3.03 | 1 | 2026-01-01 09:15 | 19.35 | 4.35 | 1 | 3.03 |   |   |
| 418247 | 2026-01-01 09:45 | 2026-01-01 09:45 | 2026-01-01 09:49 | 3.19 | 1 | 2026-01-01 09:30 | 19.6333 | 4.6333 | 1 | 3.19 |   |   |
| 418248 | 2026-01-01 10:00 | 2026-01-01 10:00 | 2026-01-01 10:04 | 3.31 | 1 | 2026-01-01 09:45 | 19.7167 | 4.7167 | 1 | 3.31 |   |   |
| 418249 | 2026-01-01 10:15 | 2026-01-01 10:15 | 2026-01-01 10:19 | 3.36 | 1 | 2026-01-01 10:00 | 19.8667 | 4.8667 | 1 | 3.36 |   |   |
| 418250 | 2026-01-01 10:30 | 2026-01-01 10:30 | 2026-01-01 10:34 | 3.26 | 1 | 2026-01-01 10:15 | 19.7 | 4.7 | 1 | 3.26 |   |   |
| 418251 | 2026-01-01 10:45 | 2026-01-01 10:45 | 2026-01-01 10:49 | 3.37 | 1 | 2026-01-01 10:30 | 19.8333 | 4.8333 | 1 | 3.37 |   |   |
| 418252 | 2026-01-01 11:00 | 2026-01-01 11:00 | 2026-01-01 11:04 | 3.33 | 1 | 2026-01-01 10:45 | 19.8167 | 4.8167 | 1 | 3.33 |   |   |
| 418253 | 2026-01-01 11:15 | 2026-01-01 11:15 | 2026-01-01 11:19 | 3.3 | 1 | 2026-01-01 11:00 | 19.7167 | 4.7167 | 1 | 3.3 |   |   |
| 418254 | 2026-01-01 11:30 | 2026-01-01 11:30 | 2026-01-01 11:34 | 3.4 | 1 | 2026-01-01 11:15 | 19.8667 | 4.8667 | 1 | 3.4 |   |   |
| 418255 | 2026-01-01 11:45 | 2026-01-01 11:45 | 2026-01-01 11:49 | 3.43 | 1 | 2026-01-01 11:30 | 19.9167 | 4.9167 | 1 | 3.43 |   |   |
| 418256 | 2026-01-01 12:00 | 2026-01-01 12:00 | 2026-01-01 12:04 | 3.09 | 1 | 2026-01-01 11:45 | 19.4833 | 4.4833 | 1 | 3.09 |   |   |
| 418257 | 2026-01-01 12:15 | 2026-01-01 12:15 | 2026-01-01 12:19 | 3.16 | 1 | 2026-01-01 12:00 | 19.5333 | 4.5333 | 1 | 3.16 |   |   |
| 418258 | 2026-01-01 12:30 | 2026-01-01 12:30 | 2026-01-01 12:34 | 3.17 | 1 | 2026-01-01 12:15 | 19.55 | 4.55 | 1 | 3.17 |   |   |
| 418259 | 2026-01-01 12:45 | 2026-01-01 12:45 | 2026-01-01 12:49 | 3.25 | 1 | 2026-01-01 12:30 | 19.6833 | 4.6833 | 1 | 3.25 |   |   |
| 418260 | 2026-01-01 13:00 | 2026-01-01 13:00 | 2026-01-01 13:04 | 3.19 | 1 | 2026-01-01 12:45 | 19.5833 | 4.5833 | 1 | 3.19 |   |   |
| 418261 | 2026-01-01 13:15 | 2026-01-01 13:15 | 2026-01-01 13:19 | 3.31 | 1 | 2026-01-01 13:00 | 19.7833 | 4.7833 | 1 | 3.31 |   |   |
| 418262 | 2026-01-01 13:30 | 2026-01-01 13:30 | 2026-01-01 13:35 | 3.49 | 1 | 2026-01-01 13:15 | 20.0667 | 5.0667 | 1 | 3.49 |   |   |
| 418263 | 2026-01-01 13:45 | 2026-01-01 13:45 | 2026-01-01 13:49 | 3.35 | 1 | 2026-01-01 13:30 | 19.8 | 4.8 | 1 | 3.35 |   |   |
| 418264 | 2026-01-01 14:00 | 2026-01-01 14:00 | 2026-01-01 14:04 | 3.3 | 1 | 2026-01-01 13:45 | 19.8167 | 4.8167 | 1 | 3.3 |   |   |

… (2,919 more rows in the original file)

**Sheet: C4 Model**

| C4: replication modeled in five-minute steps over one day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block is one combination of settings. P = GB waiting; S = 1 if a transfer starts; L = last snapshot sent; E = transfer ends (minutes from midnight); X = exposure just before that copy becomes usable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block 1 uses the January average day and tests the model: it should land near the log's own worst figures. The other blocks use the busiest reading of the month for every quarter hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   | 1 Today (model check) |   |   |   |   | 2 Window only |   |   |   |   | 3 Window and 5-min schedule |   |
| Schedule, min |   |   |   | 15 |   |   |   |   | 15 |   |   |   |   | 5 |   |
| Transfer rate, Mbps |   |   |   | 94.3 |   |   |   |   | 700 |   |   |   |   | 700 |   |
| Index work, GB/min |   |   |   | 7.9 |   |   |   |   | 7.9 |   |   |   |   | 7.9 |   |
| Growth in changed data |   |   |   | 1 |   |   |   |   | 1 |   |   |   |   | 1 |   |
| Day used |   |   |   | avg |   |   |   |   | max |   |   |   |   | max |   |
| WORST EXPOSURE, MIN |   |   |   | 283.292 |   |   |   |   | 41.7252 |   |   |   |   | 31.3613 |   |
| Worst at (minutes from midnight) |   |   |   | 328.292 |   |   |   |   | 86.7252 |   |   |   |   | 76.3613 |   |
| Meets C4? |   |   |   | No |   |   |   |   | No |   |   |   |   | No |   |
| Time | Average GB/15 min | Busiest GB/15 min | Index minutes | P | S | L | E | X | P | S | L | E | X | P | S |
| 00:00 | 1.661 | 2.01 | 0 | 0.5537 | 1 | 0 | 0.8828 | 15.8828 | 0.67 | 1 | 0 | 0.2276 | 15.2276 | 0.67 | 1 |
| 00:05 | 1.47 | 1.74 | 0 | 0.49 | 0 | 0 | 0.8828 |   | 0.58 | 0 | 0 | 0.2276 |   | 0.58 | 1 |
| 00:10 | 1.47 | 1.74 | 0 | 0.98 | 0 | 0 | 0.8828 |   | 1.16 | 0 | 0 | 0.2276 |   | 0.58 | 1 |
| 00:15 | 1.47 | 1.74 | 0 | 1.47 | 1 | 15 | 17.1785 | 17.1785 | 1.74 | 1 | 15 | 15.1 | 15.1 | 0.58 | 1 |
| 00:20 | 1.4735 | 1.77 | 0 | 0.4912 | 0 | 15 | 17.1785 |   | 0.59 | 0 | 15 | 15.1 |   | 0.59 | 1 |
| 00:25 | 1.4735 | 1.77 | 0 | 0.9824 | 0 | 15 | 17.1785 |   | 1.18 | 0 | 15 | 15.1 |   | 0.59 | 1 |
| 00:30 | 1.4735 | 1.77 | 0 | 1.4735 | 1 | 30 | 32.1835 | 17.1835 | 1.77 | 1 | 30 | 30.4371 | 15.4371 | 0.59 | 1 |
| 00:35 | 1.4735 | 2.8662 | 5 | 39.9912 | 0 | 30 | 32.1835 |   | 40.4554 | 0 | 30 | 30.4371 |   | 40.4554 | 1 |
| 00:40 | 1.4735 | 2.8662 | 5 | 79.9824 | 0 | 30 | 32.1835 |   | 80.9108 | 0 | 30 | 30.4371 |   | 40.4554 | 0 |
| 00:45 | 1.4735 | 2.8662 | 5 | 119.974 | 1 | 45 | 214.734 | 184.734 | 121.366 | 1 | 45 | 68.2174 | 38.2174 | 80.9108 | 1 |
| 00:50 | 1.4735 | 2.8662 | 5 | 39.9912 | 0 | 45 | 214.734 |   | 40.4554 | 0 | 45 | 68.2174 |   | 40.4554 | 0 |
| 00:55 | 1.4735 | 2.8662 | 2 | 56.2824 | 0 | 45 | 214.734 |   | 57.2108 | 0 | 45 | 68.2174 |   | 57.2108 | 0 |
| 01:00 | 1.4735 | 2.8662 | 0 | 56.7735 | 0 | 45 | 214.734 |   | 58.1662 | 0 | 45 | 68.2174 |   | 58.1662 | 0 |
| 01:05 | 1.4735 | 2.8662 | 0 | 57.2647 | 0 | 45 | 214.734 |   | 59.1217 | 0 | 45 | 68.2174 |   | 59.1217 | 1 |
| 01:10 | 1.4735 | 2.8662 | 0 | 57.7559 | 0 | 45 | 214.734 |   | 60.0771 | 0 | 45 | 68.2174 |   | 0.9554 | 0 |
| 01:15 | 1.4735 | 2.8662 | 0 | 58.2471 | 0 | 45 | 214.734 |   | 61.0325 | 1 | 75 | 86.7252 | 41.7252 | 1.9108 | 0 |
| 01:20 | 1.4735 | 2.8662 | 0 | 58.7383 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 75 | 86.7252 |   | 2.8662 | 1 |
| 01:25 | 1.4735 | 2.8662 | 0 | 59.2295 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 75 | 86.7252 |   | 0.9554 | 1 |
| 01:30 | 1.4735 | 2.8662 | 0 | 59.7206 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 90 | 90.646 | 15.646 | 0.9554 | 1 |
| 01:35 | 1.4735 | 2.8662 | 0 | 60.2118 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 90 | 90.646 |   | 0.9554 | 1 |
| 01:40 | 1.4735 | 2.8662 | 0 | 60.703 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 90 | 90.646 |   | 0.9554 | 1 |
| 01:45 | 1.4735 | 2.8662 | 0 | 61.1942 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 105 | 105.646 | 15.646 | 0.9554 | 1 |
| 01:50 | 1.4735 | 2.8662 | 0 | 61.6854 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 105 | 105.646 |   | 0.9554 | 1 |
| 01:55 | 1.4735 | 2.8662 | 0 | 62.1766 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 105 | 105.646 |   | 0.9554 | 1 |
| 02:00 | 1.4735 | 2.8662 | 0 | 62.6677 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 120 | 120.646 | 15.646 | 0.9554 | 1 |
| 02:05 | 1.4735 | 2.8662 | 0 | 63.1589 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 120 | 120.646 |   | 0.9554 | 1 |
| 02:10 | 1.4735 | 2.8662 | 0 | 63.6501 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 120 | 120.646 |   | 0.9554 | 1 |
| 02:15 | 1.4735 | 2.8662 | 0 | 64.1413 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 135 | 135.646 | 15.646 | 0.9554 | 1 |
| 02:20 | 1.4735 | 2.8662 | 0 | 64.6325 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 135 | 135.646 |   | 0.9554 | 1 |
| 02:25 | 1.4735 | 2.8662 | 0 | 65.1237 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 135 | 135.646 |   | 0.9554 | 1 |
| 02:30 | 1.4735 | 2.8662 | 0 | 65.6148 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 150 | 150.646 | 15.646 | 0.9554 | 1 |
| 02:35 | 1.4735 | 2.8662 | 0 | 66.106 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 150 | 150.646 |   | 0.9554 | 1 |
| 02:40 | 1.4735 | 2.8662 | 0 | 66.5972 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 150 | 150.646 |   | 0.9554 | 1 |
| 02:45 | 1.4735 | 2.8662 | 0 | 67.0884 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 165 | 165.646 | 15.646 | 0.9554 | 1 |
| 02:50 | 1.4735 | 2.8662 | 0 | 67.5796 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 165 | 165.646 |   | 0.9554 | 1 |
| 02:55 | 1.4735 | 2.8662 | 0 | 68.0708 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 165 | 165.646 |   | 0.9554 | 1 |
| 03:00 | 1.4735 | 2.8662 | 0 | 68.5619 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 180 | 180.646 | 15.646 | 0.9554 | 1 |
| 03:05 | 1.4735 | 2.8662 | 0 | 69.0531 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 180 | 180.646 |   | 0.9554 | 1 |
| 03:10 | 1.4735 | 2.8662 | 0 | 69.5443 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 180 | 180.646 |   | 0.9554 | 1 |
| 03:15 | 1.4735 | 2.8662 | 0 | 70.0355 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 195 | 195.646 | 15.646 | 0.9554 | 1 |
| 03:20 | 1.4735 | 2.8662 | 0 | 70.5267 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 195 | 195.646 |   | 0.9554 | 1 |
| 03:25 | 1.4735 | 2.8662 | 0 | 71.0178 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 195 | 195.646 |   | 0.9554 | 1 |
| 03:30 | 1.4735 | 2.8662 | 0 | 71.509 | 0 | 45 | 214.734 |   | 2.8662 | 1 | 210 | 210.646 | 15.646 | 0.9554 | 1 |
| 03:35 | 1.4735 | 2.8662 | 0 | 72.0002 | 0 | 45 | 214.734 |   | 0.9554 | 0 | 210 | 210.646 |   | 0.9554 | 1 |
| 03:40 | 1.4735 | 2.8662 | 0 | 72.4914 | 0 | 45 | 214.734 |   | 1.9108 | 0 | 210 | 210.646 |   | 0.9554 | 1 |
| 03:45 | 1.4735 | 2.8662 | 0 | 72.9826 | 1 | 225 | 328.292 | 283.292 | 2.8662 | 1 | 225 | 225.646 | 15.646 | 0.9554 | 1 |
| 03:50 | 2.3671 | 6.1777 | 0 | 0.789 | 0 | 225 | 328.292 |   | 2.0592 | 0 | 225 | 225.646 |   | 2.0592 | 1 |

… (244 more rows and more columns in the original file)

**Sheet: C5 Recovery**

| C5: time to recover at Dallas |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steps and times from file 10. Where a step was tested, the test time is used; where it was not, the plan time. "Start" follows the dependencies in plan DRP-07. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Today, one step at a time |   | Today, two pairs in parallel |   | After the changes, two pairs in parallel |   |   |   |
| Step | Action | Plan, min | Test, min | Used today, min | Start | End | Start | End | Used, min | Start | End | Follows |
| 1 | Assess, convene, declare | 60 |   | 60 | 0 | 60 | 0 | 60 | 60 | 0 | 60 | - |
| 2 | Promote replicated volumes | 30 | 30 | 30 | 60 | 90 | 60 | 90 | 30 | 60 | 90 | 1 |
| 3 | Identity services (after: check the Dallas controller) | 95 |   | 95 | 90 | 185 | 60 | 155 | 15 | 60 | 75 | 1 |
| 4 | Start database, recovery, integrity checks | 45 | 55 | 55 | 185 | 240 | 155 | 210 | 55 | 90 | 145 | 2, 3 |
| 5 | Start application and API nodes | 40 | 40 | 40 | 240 | 280 | 210 | 250 | 40 | 145 | 185 | 4 |
| 6 | Start EDI gateway | 20 | 20 | 20 | 280 | 300 | 210 | 230 | 20 | 145 | 165 | 4 |
| 7 | Functional test script | 30 | 30 | 30 | 300 | 330 | 250 | 280 | 30 | 185 | 215 | 5, 6 |
| 8 | Change DNS records | 10 | 10 | 10 | 330 | 340 | 280 | 290 | 10 | 215 | 225 | 7 |
|   | Steps complete, minutes |   |   |   |   | 340 |   | 290 |   |   | 225 |   |
|   | DNS records expire, up to, minutes |   |   |   |   | 1440 |   | 1440 |   |   | 5 |   |
|   | Total, minutes |   |   |   |   | 1780 |   | 1730 |   |   | 230 |   |
|   | Total, hours |   |   |   |   | 29.6667 |   | 28.8333 |   |   | 3.8333 |   |
|   | Margin against 4 hours, minutes |   |   |   |   | -1540 |   | -1490 |   |   | 10 |   |
|   | Can Brazos &amp; Vine connect to the Dallas addresses? |   |   |   |   | No |   | No |   |   | Yes |   |
|   | After the changes, if one pair did every step in turn, minutes |   |   |   |   |   |   |   |   |   | 265 |   |
|   | (over 4 hours: the second pair is needed) |   |   |   |   |   |   |   |   |   |   |   |
|   | Reported test result, minutes (steps 2, 4-8) |   |   |   |   |   |   |   |   |   | 185 |   |
|   | Connection: the Brazos &amp; Vine firewall permits only 198.51.100.40-43 (file 11, section 5). The Dallas addresses are 192.0.2.40-42. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C6 Backup chain**

| C6: which points in time can be restored |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From file 08. Each night at 02:40 the job WMS\_LogSpace\_Housekeeping writes a log backup to NUL, which discards it. Log backups after it cannot be used until the next full or differential backup. |   |   |   |   |   |   |   |   |   |   |   |   |
| The discarded piece joins the good backup before it and the one after it: the log sequence numbers (LSNs) match exactly, so no backup job reports an error. |   |   |   |   |   |   |   |   |   |   |   |   |
| Night of | Type | Full or differential finished | Last good log backup finished | Log discarded at | Next full or differential finished | Restorable, min | Not restorable, min | Discarded log, MB | Discarded: first LSN | Discarded: last LSN | Good backup before ends at LSN | Backup after begins at LSN |
| 2025-12-27 | Full | 2025-12-27 22:17 | 2025-12-28 02:30 | 2025-12-28 02:40 | 2025-12-28 21:37 | 253.267 | 1146.88 | 131.6 | 4821100039771800001 | 4821100039894900001 | 4821100039771800001 | 4821100039894900001 |
| 2025-12-28 | Diff | 2025-12-28 21:37 | 2025-12-29 02:30 | 2025-12-29 02:40 | 2025-12-29 21:38 | 293.117 | 1147.87 | 198.4 | 4821200021416000001 | 4821200021607800001 | 4821200021416000001 | 4821200021607800001 |
| 2025-12-29 | Diff | 2025-12-29 21:38 | 2025-12-30 02:30 | 2025-12-30 02:40 | 2025-12-30 21:39 | 292.133 | 1149.5 | 211 | 4821300060540700001 | 4821300060737500001 | 4821300060540700001 | 4821300060737500001 |
| 2025-12-30 | Diff | 2025-12-30 21:39 | 2025-12-31 02:30 | 2025-12-31 02:40 | 2025-12-31 21:40 | 290.5 | 1149.73 | 201.5 | 4821500013391900001 | 4821500013590300001 | 4821500013391900001 | 4821500013590300001 |
| 2025-12-31 | Diff | 2025-12-31 21:40 | 2026-01-01 02:30 | 2026-01-01 02:40 | 2026-01-01 21:41 | 290.267 | 1150.77 | 130.3 | 4821600052463700001 | 4821600052585500001 | 4821600052463700001 | 4821600052585500001 |
| 2026-01-01 | Diff | 2026-01-01 21:41 | 2026-01-02 02:30 | 2026-01-02 02:40 | 2026-01-02 21:42 | 289.233 | 1151.68 | 192.8 | 4821700035925200001 | 4821700036117400001 | 4821700035925200001 | 4821700036117400001 |
| 2026-01-02 | Diff | 2026-01-02 21:42 | 2026-01-03 02:30 | 2026-01-03 02:40 | 2026-01-03 22:17 | 288.317 | 1187.25 | 154.2 | 4821800069124300001 | 4821800069270500001 | 4821800069124300001 | 4821800069270500001 |
| 2026-01-03 | Full | 2026-01-03 22:17 | 2026-01-04 02:30 | 2026-01-04 02:40 | 2026-01-04 21:37 | 252.75 | 1147.55 | 131.6 | 4821900069679400001 | 4821900069805100001 | 4821900069679400001 | 4821900069805100001 |
| 2026-01-04 | Diff | 2026-01-04 21:37 | 2026-01-05 02:30 | 2026-01-05 02:40 | 2026-01-05 21:38 | 292.45 | 1147.95 | 198.4 | 4822000051535900001 | 4822000051719900001 | 4822000051535900001 | 4822000051719900001 |
| 2026-01-05 | Diff | 2026-01-05 21:38 | 2026-01-06 02:30 | 2026-01-06 02:40 | 2026-01-06 21:39 | 292.05 | 1148.6 | 211 | 4822100090481400001 | 4822100090683800001 | 4822100090481400001 | 4822100090683800001 |
| 2026-01-06 | Diff | 2026-01-06 21:39 | 2026-01-07 02:30 | 2026-01-07 02:40 | 2026-01-07 21:40 | 291.4 | 1150.5 | 201.5 | 4822300043492300001 | 4822300043678000001 | 4822300043492300001 | 4822300043678000001 |
| 2026-01-07 | Diff | 2026-01-07 21:40 | 2026-01-08 02:30 | 2026-01-08 02:40 | 2026-01-08 21:41 | 289.5 | 1151.38 | 197.7 | 4822400085210500001 | 4822400085406000001 | 4822400085210500001 | 4822400085406000001 |
| 2026-01-08 | Diff | 2026-01-08 21:41 | 2026-01-09 02:30 | 2026-01-09 02:40 | 2026-01-09 21:42 | 288.617 | 1152.05 | 195.7 | 4822600031271500001 | 4822600031452500001 | 4822600031271500001 | 4822600031452500001 |
| 2026-01-09 | Diff | 2026-01-09 21:42 | 2026-01-10 02:30 | 2026-01-10 02:40 | 2026-01-10 22:17 | 287.95 | 1187.2 | 154.5 | 4822700067737600001 | 4822700067889600001 | 4822700067737600001 | 4822700067889600001 |
| 2026-01-10 | Full | 2026-01-10 22:17 | 2026-01-11 02:30 | 2026-01-11 02:40 | 2026-01-11 21:37 | 252.8 | 1147.55 | 131.6 | 4822800069680500001 | 4822800069817400001 | 4822800069680500001 | 4822800069817400001 |
| 2026-01-11 | Diff | 2026-01-11 21:37 | 2026-01-12 02:30 | 2026-01-12 02:40 | 2026-01-12 21:38 | 292.45 | 1147.92 | 201.5 | 4822900050995500001 | 4822900051183400001 | 4822900050995500001 | 4822900051183400001 |
| 2026-01-12 | Diff | 2026-01-12 21:38 | 2026-01-13 02:30 | 2026-01-13 02:40 | 2026-01-13 21:39 | 292.083 | 1148.82 | 203.1 | 4823000092192000001 | 4823000092386200001 | 4823000092192000001 | 4823000092386200001 |
| 2026-01-13 | Diff | 2026-01-13 21:39 | 2026-01-14 02:30 | 2026-01-14 02:40 | 2026-01-14 21:40 | 291.183 | 1150.43 | 201.2 | 4823200040848200001 | 4823200041044000001 | 4823200040848200001 | 4823200041044000001 |
| 2026-01-14 | Diff | 2026-01-14 21:40 | 2026-01-15 02:30 | 2026-01-15 02:40 | 2026-01-15 21:41 | 289.567 | 1151.53 | 202 | 4823300088628700001 | 4823300088819300001 | 4823300088628700001 | 4823300088819300001 |
| 2026-01-15 | Diff | 2026-01-15 21:41 | 2026-01-16 02:30 | 2026-01-16 02:40 | 2026-01-16 21:42 | 288.467 | 1151.67 | 192.7 | 4823500034042500001 | 4823500034225100001 | 4823500034042500001 | 4823500034225100001 |
| 2026-01-16 | Diff | 2026-01-16 21:42 | 2026-01-17 02:30 | 2026-01-17 02:40 | 2026-01-17 22:17 | 288.333 | 1187.57 | 152.4 | 4823600070809700001 | 4823600070965600001 | 4823600070809700001 | 4823600070965600001 |
| 2026-01-17 | Full | 2026-01-17 22:17 | 2026-01-18 02:30 | 2026-01-18 02:40 | 2026-01-18 21:37 | 252.433 | 1147.53 | 132 | 4823700072343900001 | 4823700072468600001 | 4823700072343900001 | 4823700072468600001 |
| 2026-01-18 | Diff | 2026-01-18 21:37 | 2026-01-19 02:30 | 2026-01-19 02:40 | 2026-01-19 21:38 | 292.467 | 1148.48 | 194.7 | 4823800054026300001 | 4823800054209900001 | 4823800054026300001 | 4823800054209900001 |
| 2026-01-19 | Diff | 2026-01-19 21:38 | 2026-01-20 02:30 | 2026-01-20 02:40 | 2026-01-20 21:39 | 291.517 | 1148.73 | 204 | 4823900089676100001 | 4823900089863600001 | 4823900089676100001 | 4823900089863600001 |
| 2026-01-20 | Diff | 2026-01-20 21:39 | 2026-01-21 02:30 | 2026-01-21 02:40 | 2026-01-21 21:40 | 291.267 | 1149.92 | 210.1 | 4824100034672100001 | 4824100034880100001 | 4824100034672100001 | 4824100034880100001 |
| 2026-01-21 | Diff | 2026-01-21 21:40 | 2026-01-22 02:30 | 2026-01-22 02:40 | 2026-01-22 21:41 | 290.083 | 1151.3 | 200.6 | 4824200083121800001 | 4824200083313700001 | 4824200083121800001 | 4824200083313700001 |
| 2026-01-22 | Diff | 2026-01-22 21:41 | 2026-01-23 02:30 | 2026-01-23 02:40 | 2026-01-23 21:42 | 288.7 | 1152.27 | 198.4 | 4824400030681700001 | 4824400030875600001 | 4824400030681700001 | 4824400030875600001 |
| 2026-01-23 | Diff | 2026-01-23 21:42 | 2026-01-24 02:30 | 2026-01-24 02:40 | 2026-01-24 22:17 | 287.733 | 1187.28 | 157.5 | 4824500067707600001 | 4824500067861600001 | 4824500067707600001 | 4824500067861600001 |
| 2026-01-24 | Full | 2026-01-24 22:17 | 2026-01-25 02:30 | 2026-01-25 02:40 | 2026-01-25 21:37 | 252.717 | 1147.28 | 130.2 | 4824600068592600001 | 4824600068718400001 | 4824600068592600001 | 4824600068718400001 |
| 2026-01-25 | Diff | 2026-01-25 21:37 | 2026-01-26 02:30 | 2026-01-26 02:40 | 2026-01-26 21:38 | 292.717 | 1147.9 | 188.8 | 4824700049917200001 | 4824700050091700001 | 4824700049917200001 | 4824700050091700001 |
| 2026-01-26 | Diff | 2026-01-26 21:38 | 2026-01-27 02:30 | 2026-01-27 02:40 | 2026-01-27 21:39 | 292.1 | 1149.48 | 203.3 | 4824800086890300001 | 4824800087091600001 | 4824800086890300001 | 4824800087091600001 |
| 2026-01-27 | Diff | 2026-01-27 21:39 | 2026-01-28 02:30 | 2026-01-28 02:40 | 2026-01-28 21:40 | 290.517 | 1150.37 | 203.5 | 4825000032110200001 | 4825000032302100001 | 4825000032110200001 | 4825000032302100001 |
| 2026-01-28 | Diff | 2026-01-28 21:40 | 2026-01-29 02:30 | 2026-01-29 02:40 | 2026-01-29 21:41 | 289.633 | 1151.05 | 213.2 | 4825100080523400001 | 4825100080728300001 | 4825100080523400001 | 4825100080728300001 |
| 2026-01-29 | Diff | 2026-01-29 21:41 | 2026-01-30 02:30 | 2026-01-30 02:40 | 2026-01-30 21:42 | 288.95 | 1152.03 | 199 | 4825300031904800001 | 4825300032092100001 | 4825300031904800001 | 4825300032092100001 |
| 2026-01-30 | Diff | 2026-01-30 21:42 | 2026-01-31 02:30 | 2026-01-31 02:40 | 2026-01-31 22:17 | 287.967 | 1186.68 | 157 | 4825400073817700001 | 4825400073967600001 | 4825400073817700001 | 4825400073967600001 |
| Result, last 14 nights of January |   |   |   |   |   |   |   |   |   |   |   |   |
| Nights with a broken chain, of 14 |   |   |   | 14 |   |   |   |   |   |   |   |   |
| Share of time that can be restored |   |   |   | 0.1979 |   |   |   |   |   |   |   |   |
| Longest stretch that cannot be restored, hours |   |   |   | 19.7881 |   |   |   |   |   |   |   |   |
| Margin against 15 minutes, hours |   |   |   | -19.5381 |   |   |   |   |   |   |   |   |
| Copies no production administrator can alter |   |   |   | 0 |   |   |   |   |   |   |   |   |
| Space needed for 30 days of WMS\_PROD in the locked repository |   |   |   |   |   |   |   |   |   |   |   |   |
| Average full backup, GB compressed |   |   |   | 186.9 |   |   |   |   |   |   |   |   |
| Average differential, GB compressed |   |   |   | 36.3 |   |   |   |   |   |   |   |   |
| Log backups per day, GB compressed |   |   |   | 46.2 |   |   |   |   |   |   |   |   |
| Held: 6 fulls, 32 differentials, 37 days of log, TB |   |   |   | 3.8988 |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Cost of the recommended package and of the alternatives |   |   |   |   |   |
|---|---|---|---|---|---|
| Option prices from file 12 are first-year costs: purchase, installation and twelve months of recurring charges. Labor is shown only where the option price does not already include it. |   |   |   |   |   |
| Item | Description | Price US\$ | Labor US\$ | Total US\$ | Basis |
| Change 1 | Stop the nightly log discard; log backups every 5 minutes | 0 | 1850 | 1850 | One Sunday change |
| Change 2 | Replace the nightly index rebuild with limited maintenance | 0 | 1850 | 1850 | One Sunday change |
| Change 3 | Processor layout of MCA-SQL01: 2 sockets of 8 cores | 0 | 1850 | 1850 | One Sunday change |
| Change 4 | Replication: 4 MB window, 5-minute schedule | 0 | 1850 | 1850 | One Sunday change to both arrays. If charged as two, add US\$1,850 |
| Change 5 | DNS record life 24 hours to 5 minutes | 0 | 0 | 0 | Own staff, business hours |
| Change 6 | Processor layout of DAL-SQL01 (standby, powered off) | 0 | 0 | 0 | Own staff, business hours; confined to Dallas, no outage |
| OPT-09 | Domain controller and DNS server in Dallas | 4800 | 0 | 4800 | Build included |
| OPT-08 | Hardened backup repository in Dallas | 26900 | 0 | 26900 | Installation included |
| OPT-06 | Fixed wireless internet circuit | 19800 | 0 | 19800 | Cutover labor included |
| OPT-10 | Second EDI translator engine | 9600 | 0 | 9600 | Restart and labor included |
| Test | Full Dallas recovery test, with Brazos &amp; Vine taking part | 0 | 3600 | 3600 | Rate sheet |
|   | Recommended package | 61100 | 11000 | 72100 |   |
|   | Platform Improvement Allowance |   |   | 96000 |   |
|   | Left in the allowance |   |   | 23900 |   |
|   | Conditional: one repeat recovery test, only if the first misses 4 hours |   |   | 3600 |   |
|   | Package with the repeat test |   |   | 75700 |   |
| Alternatives tested |   |   |   |   |   |
|   | Package | Total US\$ | Against allowance |   | What it would change |
|   | Recommended | 72100 | 23900 |   | C1 to C6 from June 1, C7 from October 1 |
|   | Recommended + OPT-07 second firewall | 106800 | -10800 |   | Removes the last single unit in the McAllen path |
|   | Recommended + OPT-12 recovery software | 94600 | 1400 |   | Vendor expects 30 minutes more margin on C5; unproven. Leaves nothing for a repeat test |
|   | OPT-05 fiber in place of OPT-06 wireless | 123800 | -27800 |   | Ready August 17, so C1 stays exposed for 11 weeks |
|   | OPT-14 in place of OPT-06 | 66700 | 29300 |   | Cheaper, but in the same conduit: does not protect C1 |
|   | OPT-11 in place of changes 2 and 4 | 126400 | -30400 |   | Better than C4 asks, at 58,000 against 3,700 |
|   | OPT-01 all-flash array alone | 142000 | -46000 |   | Corrects nothing measured |
|   | OPT-02 Enterprise Edition in place of change 3 | 188650 | -92650 |   | Would lift the processor limit, as change 3 does for 1,850 |
|   | Recommended without OPT-10 | 62500 | 33500 |   | C3 would be missed from October 1 |

**Sheet: Options**

| All fourteen options and the advice on each |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices and lead times from file 12. |   |   |   |   |   |   |
| Option | Description | First-year US\$ | Lead, weeks | Earliest ready if ordered March 16 | Advice | Reason |
| OPT-01 | All-flash upgrade, MCA-SAN01 | 142000 | 8 | 2026-05-11 | No | Storage was never slow: reads averaged under 3 ms in every sample and the array peaked at 39% of its rating. The waits are for processor time. |
| OPT-02 | SQL Server Enterprise Edition, 16 cores | 118400 | 2 | 2026-03-30 | No | Would remove the limit, but so does change 3 for US\$1,850. Exceeds the allowance alone. |
| OPT-03 | Enlarge MCA-SQL01 to 24 vCPU and 384 GB RAM | 21600 | 3 | 2026-04-06 | No | At one core per socket SQL Server would still use four processors. Standard Edition also caps its data cache at 128 GB, already full at 127 GB, so more memory would not be used for it. |
| OPT-04 | Raise CKT-B from 1 to 2 Gbps | 27000 | 6 | 2026-04-27 | No | One replication session is held to 95 Mbps by its 256 KB window. A larger circuit would not change that. CKT-B peaked at 168 Mbps of 1,000. |
| OPT-05 | New fiber lateral into the north side of the building, separate route to a second point of presence | 71500 | 22 | 2026-08-17 | Not now | Sound, and fully separate, but ready August 17 at the earliest and takes the package over the allowance. Consider later for replication. |
| OPT-06 | Licensed fixed wireless internet, 200 Mbps, from the roof of Building 2 | 19800 | 6 | 2026-04-27 | Yes | Separate path from the shared conduit; ready before June 1. |
| OPT-07 | Second firewall at McAllen, high-availability pair | 34700 | 7 | 2026-05-04 | Not in package | Worth having, but takes the package US\$10,800 over the allowance. Needs the separate agreement of both parties. |
| OPT-08 | Hardened backup repository in Dallas, 60 TB | 26900 | 5 | 2026-04-20 | Yes | The only option that gives a copy outside the domain. Set the lock to 30 days. |
| OPT-09 | Domain controller and DNS server in Dallas | 4800 | 2 | 2026-03-30 | Yes | Removes 95 minutes from the recovery. |
| OPT-10 | Second translator processing engine, MCA-EDI01 | 9600 | 3 | 2026-04-06 | Yes | Needed for C3 at October volumes. |
| OPT-11 | Continuous replication software for the order platform | 58000 | 9 | 2026-05-18 | No | Changes 2 and 4 bring the loss to about 7 minutes for US\$3,700. |
| OPT-12 | Recovery orchestration software | 22500 | 8 | 2026-05-11 | No | Fits the allowance only if the repeat test is given up. The saving is the vendor's estimate. Reconsider if the April test shows it is needed. |
| OPT-13 | Move order platform to public cloud | 410000 | 9 to 12 months | n/a | No | Outside the allowance and 9 to 12 months away. The faults found do not call for it. |
| OPT-14 | Third carrier internet circuit, 500 Mbps, standard installation | 14400 | 4 | 2026-04-13 | No | Enters by the same conduit and handhole (HH-2207) as the two circuits cut in August and December. |

… (2 more sheets in the original file: Schedule, Data CPU)
