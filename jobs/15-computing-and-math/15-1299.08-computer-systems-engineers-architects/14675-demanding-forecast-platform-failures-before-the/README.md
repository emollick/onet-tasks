# Forecast platform failures before the holiday peak

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14675

> **O\*NET task:** Monitor system operation to detect potential problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read twelve weeks of monitoring records for a grocery wholesaler's order platform, forecast what will fail before January, and propose dated actions and better alert rules. |
|:---|:---|
| Employer (invented) | Mill Mountain Wholesale Grocers, Inc., Roanoke, VA |
| To hand over | Word memo of up to three pages and an Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 30) |
| Left for a person after the AI | **28 minutes**, so 98.4% of a person's time is saved (three judges: 28 minutes, 28 minutes, 33 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Jacobs <judy.jacobs@millmountainwholesale.com>  
> **To:** Minh Ford <minh.ford@millmountainwholesale.com>  
> **Cc:** Raul Scott; Priya Ivanova; Mei Rodriguez  
> **Date:** Monday, September 21, 2026, 8:12 a.m.  
> **Subject:** Fulfillment platform: condition ahead of the holiday peak
>
> Dear Minh,
>
> Mr. Jones will chair the holiday readiness meeting at 9:00 a.m. on Thursday, September 24. He has asked what on the fulfillment platform is likely to fail or fall short between now and January 4, when the change freeze ends. Please prepare that answer from our monitoring records.
>
> The attached exports cover June 29 through September 20. I have also attached the change register, the alert rules and history, Ms. Ivanova's database capture from last night, Demand Planning's order forecast and the operations handbook.
>
> Please send me two items by close of business on Wednesday.
>
> 1. A memorandum to Mr. Jones, as a Word document of no more than three pages. State each problem you expect, in order of priority, with its cause, the date it will affect the business, the action you recommend and the date by which that action must be taken. The actions must fit the change windows we have left. Please state plainly what he needs to approve. Mr. Jones is not a systems engineer, so please write accordingly.
>
> 2. An Excel workbook with the evidence and calculations behind each date, and a proposed replacement for our alert rules. Run the proposed rules against the twelve weeks of records, and show for each rule when it would first have fired and how many pages it would have sent. The set must stay within the on-call agreement.
>
> Mr. Hicks has also asked for a decision. His staff noticed that the utilization chart for the Lynchburg circuit has shown peaks above 80 percent since September 7, where it had never passed 40 percent before. He wishes to order a larger circuit, at a 45-day lead time, before Thanksgiving week. Please include your recommendation in the memorandum.
>
> The team's engineers are committed to the Bristol freezer expansion this week, so please work from the records as they stand. Where they cannot settle a point, say so and state what should be checked.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Judy Jacobs  
> Director, Infrastructure and Platform Operations  
> Mill Mountain Wholesale Grocers, Inc.  
> Roanoke, Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [alert\_rules\_and\_history.xlsx](inputs/alert_rules_and_history.xlsx) · Excel workbook, 25 KB
- [change\_register.xlsx](inputs/change_register.xlsx) · Excel workbook, 10 KB
- [db\_health\_daily.csv](inputs/db_health_daily.csv) · CSV table, 6 KB
- [filesystem\_daily.csv](inputs/filesystem_daily.csv) · CSV table, 111 KB
- [host\_metrics\_hourly.csv](inputs/host_metrics_hourly.csv) · CSV table, 986 KB
- [job\_history.csv](inputs/job_history.csv) · CSV table, 50 KB
- [jvm\_metrics\_hourly.csv](inputs/jvm_metrics_hourly.csv) · CSV table, 390 KB
- [ofp-db01\_pg\_capture\_2026-09-20.txt](inputs/ofp-db01_pg_capture_2026-09-20.txt) · text, 6 KB
- [order\_volume\_forecast.xlsx](inputs/order_volume_forecast.xlsx) · Excel workbook, 7 KB
- [platform\_operations\_handbook.docx](inputs/platform_operations_handbook.docx) · Word document, 136 KB
- [storage\_array\_luns\_daily.csv](inputs/storage_array_luns_daily.csv) · CSV table, 115 KB
- [wan\_utilisation.csv](inputs/wan_utilisation.csv) · CSV table, 206 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Holiday\_Readiness\_Evidence.xlsx](output/Holiday_Readiness_Evidence.xlsx) · Excel workbook, 189 KB
- [Holiday\_Readiness\_Memo.docx](output/Holiday_Readiness_Memo.docx) · Word document, 135 KB

Holiday\_Readiness\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Holiday_Readiness_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Holiday_Readiness_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Jacobs,
>
> The memorandum to Mr. Jones (three pages) and the evidence workbook are ready.
>
> **One deadline falls before you may have read everything.** Four change requests must be submitted by noon on Thursday, three hours after the meeting begins. They cover:
> - the database fix
> - the release of storage space
> - the larger servers
> - a test restore
>
> Missing that deadline costs a week and leaves little margin before the October 12 freeze.
>
> **Three things should start Wednesday or Thursday without waiting for the meeting.** All three are pre-approved.
> - **EDI disk:** It will be full about September 29, and store and supplier orders would then stop. The monitor shows 66% full, but that reading has been stuck since September 3. The storage array shows 88%.
> - **Backups:** Order history, invoices and lot tracing have been missing from every backup since August 23. A new full backup should finish before Sunday's power work.
> - **Monitoring upgrade:** The September 29 upgrade should be canceled. It is what froze the disk readings on the two pilot servers.
>
> **Mr. Jones is asked to approve four things:**
> 1. Three 10-minute EDI gateway restarts during the freeze.
> 2. A one-hour earlier order cutoff on November 19. Mr. Hicks would also need to agree.
> 3. A storage purchase by October 30. The records give no price.
> 4. No larger Lynchburg circuit. The peaks are the nightly backup copy, and traffic has not changed. The chart shows five-minute readings for the last 14 days and hourly averages before that.
>
> **Alert rules:** The proposed set would have sent 26 pages in twelve weeks, against 385 under the current rules. Its highest four-week average is 4.5 pages a week, against the limit of 10. I set the thresholds after seeing these twelve weeks, so review them after a month of live use.
>
> **Please check these points:**
> - **Sunday's nightly run (September 20):** There is no job record for it, and the batch server sat idle at the usual hours. Please have someone look at the scheduler.
> - **My estimates:** Two figures are judgment, not measurement: how much a larger batch server helps, and the exact point at which the EDI gateway runs out of memory. Both are marked in the workbook and can be changed there.
> - **Names and dates:** The memorandum is dated September 23 and goes out from Mr. Ford. It assigns tasks to Ms. Ivanova, Mr. Scott and Ms. Rodriguez, who have not yet been asked.
>
> Files are in output/:
> - Holiday_Readiness_Memo.docx
> - Holiday_Readiness_Evidence.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The diagnosis, dates, plan and circuit advice are sound and usable. But the storage approval leaves no protection if an untested step fails, and one phrase wrongly tells the chief information officer that only test machines are affected.
  - Add a fallback to the memo if the untested space-return job fails: order the extra storage now, not by October 30, or name another remedy before November 26. (25 minutes)
  - Correct the memo's phrase "both test servers": they are the live order-exchange and print servers, so production is already affected. (3 minutes)
- **28 minutes** (counts). The causes, dates, change windows and circuit advice hold up against the records. But if the untested storage step fails, storage fills around Thanksgiving, and the disk order he is asked to approve would arrive too late.
  - Add a backup plan in case returning storage space fails: order disk now instead of by October 30, or name another remedy, and match the approval request and workbook. (25 minutes)
  - Correct the memo's "both test servers" to say they are the live order gateway and live print server, so the chief information officer knows production is already affected. (3 minutes)
- **33 minutes**. The findings, dates and recommendations are sound and fit the change windows. But the executive would approve a storage order that leaves a company-wide outage uncovered if one untested step fails, and one sentence misdescribes live servers.
  - Say what happens if the untested storage clean-up fails: order disk now or name another remedy, because storage would fill about November 26, before an October 30 order arrives. (30 minutes)
  - Correct the memo's phrase "both test servers": the affected machines are the live order gateway and live print server, used as a pilot. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says that if the untested space-return job must stop, shared storage fills about November 26, but it offers no action. The disk it wants ordered by October 30 would arrive in late December at the earliest. Covering this case needs an order now or another remedy. *(reasoning or advice)*
2. The memo says the monitoring upgrade froze disk readings on "both test servers". They are the live order-exchange gateway and the live print server, used as a pilot. The CIO could wrongly think production is not yet affected. *(fact or figure)*

Slips that would do no harm:

1. The workbook puts the order gateway's failure at 7,200 MB, saying about 1,000 MB of working memory sits on top. The records show about 1,350 MB, which moves failure from November 16 to about November 13. The planned November 8 restart still comes first. *(fact or figure)*
2. The memo's opening says four change requests are due by noon on September 24, but its table gives the server upgrades until October 1. It never lists the four or says the test restore needs one. *(wording)*
3. The alert test leaves out July 22, when one application server sent no readings for three hours. The "readings have stopped" rule would first have fired then, not September 5, making at least 27 pages rather than 26. That is still within the limit. *(fact or figure)*
4. The workbook's summary says its dates are calculated from the inputs, but the November 13 date for the application servers is typed in. It will not move if the forecast or other inputs change. *(does not work)*

The verdict: A strong, readable memo and workbook that find the real problems, date them soundly and rightly reject the larger circuit. The main gaps are no plan if the storage fix fails before Thanksgiving, and calling two live servers test servers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It traces hidden faults, such as the frozen disk reading and the incomplete backups, to their true causes and fits each fix to a real change window. | It traces seven real problems to hidden causes, including a stuck disk reading and incomplete backups, and fits each fix to the few change windows left. | It traces seven real problems to their causes, dates each one, and fits every fix into the few change windows left before the freeze. |
| What holds it back | If the untested space-return job must stop, storage fills about November 26, and the memo offers no remedy or earlier disk order. | If the untested storage clean-up must be stopped, shared storage fills about November 26, and the memo offers no remedy for that. | If the untested storage fix must be stopped, the memo says storage fills about November 26 but offers no remedy for that case. |
| Why this grade | It finds seven real problems, several invisible to the current monitoring, with dated causes and workable actions. It correctly rejects the circuit order and tests the new alert rules. The storage fallback gap and "test servers" wording are fixable. | It finds dangers the monitoring hid, dates them with live calculations, rightly refuses the circuit and gives the CIO clear approvals. The missing fallback and the "test servers" wording need a quick correction, but the main plan holds. | It finds hidden faults many engineers would miss, including a frozen disk reading and incomplete backups, and rightly rejects the circuit order. The missing storage fallback and loose "test servers" wording need a quick fix, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pool 1 fill date rebuilt from the LUN export: 9,768 of 10,240 GB on Sep 20, growing about 15 GB a day. Oct 21 to 25 holds.
- EDI spool: array shows 176.5 of 200 GB, server agent frozen at 131.96 GB since Sep 3. Sep 29 holds.
- Replication slot arithmetic: rpt\_db03 holds 253 GB, dw\_feed 0.38 GB, and the xmin matches the vacuum log. Correct.
- Backups: full job volume against filesystem sizes shows /pgdata2 missing since Aug 23. The Aug 16 full copy expires on site Sep 20 and at Lynchburg Nov 14. Correct.
- Nightly run model refitted (wave plan coefficient 12.25, exponent 1.97, allocate against dead rows). Nov 19 repaired finish of about 05:00 reproduced.
- Application server CPU: 94.3% combined on Sep 18, with the July 22 single-server saving checked. The 88%, 109% and 125% figures hold.
- Lynchburg circuit: 300-second samples start Sep 7, 84 R04 pages all at 03:15, 23% maximum outside the copy. The advice not to order is right.
- Change windows, 10-day rule, CAB dates, freeze dates and certificate lead time checked against the handbook and forward schedule. Consistent.
- Alert replay: P04, P05, P08, P09, P10, T03, T04, T07 and T09 re-run or spot-checked and they match. P07 does not match for ofp-app02 on July 22.
- EDI memory: leak rate and projection are consistent. The stated 1,000 MB working margin does not match the JVM export.
- Workbook scanned for formula errors: none found. The memo is three pages and all page images are legible.

Inspector 2:

- EDI spool disk: array shows 176.5 of 200 GB on Sep 20, growing about 2.7 GB a day, so full about Sep 29. Agent reading frozen at 131.96 GB since Sep 3. Both match.
- Shared pool: 9,768 of 10,240 GB on Sep 20. My straight-line estimate is about Oct 21 and the workbook's other method gives Oct 25. The range holds.
- Replication slot: recomputed the log held for rpt\_db03 from the capture as 253.2 GB. Its xmin matches the vacuum log. Correct.
- Backups: full job volume fell from 2,108 to 1,654 GB on Aug 23 and /pgdata2 is not in the selection. The 35-day and 90-day expiry dates are right.
- Nightly run: step times, quadratic wave-plan fit (exponent 1.97), first late night Nov 12 and the Nov 19 finish of about 06:46 all reproduce.
- App servers: 07:00 CPU against the prior night's lines, with the Jul 22 single-server hours, supports 88%, 109% and 125%.
- EDI gateway memory: about 13.3 MB per 1,000 documents, resetting at patch reboots. The mid-November estimate is reasonable and is labelled as a judgment.
- Lynchburg circuit: five-minute data starts Sep 7, peaks fall only between 03:05 and 03:25, and 84 of 84 R04 alerts fired at 03:15 at 79 to 83%. The advice not to order is right.
- Alert history: 385 pages, weekly counts and highest four-week average of 34.25 match. Spot checks of P04, P05, P07, P09, T02, T03, T06, T07 and T09 in the replay agree to within a day.
- Change windows, CAB deadlines, freeze rules, weekdays and certificate notice dates checked against the handbook and register. All consistent.
- Recalculated the workbook in LibreOffice: no errors and no changed values.
- Memo is three pages and the page images are legible. No overlaps found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PRIORITY (sensible order; small differences are fine if argued): (1) backup gap, a present risk, and the EDI spool disk, full about September 29; both can be fixed the same day as standard changes. (2) leftover slot and storage pool, full about October 25. (3) nightly run late from November 12 if the slot stays, and on November 19 even if it goes. (4) EDI gateway memory, about November 17 to 23. (5) loss of one application server at peak. (6) AS2 certificate, November 17.
   - The work **agrees**
2. EDI SPOOL: array LUN L010 was 133.7 GB on September 3 and 176.5 GB on September 20, against a 200 GB size. Growth is about 15 GB per million order lines, or 2.7 GB a day lately. Full September 29 by volume, September 29 by straight line. The frozen reading is 131.96 GB. EDI\_SPOOL\_PURGE last ran August 2. Fix: turn tracing down and release the purge, after saving any documents still needed for the partner.
   - The work **agrees**
3. SLOT: on September 20 /pgwal held 265.8 GB, with growth of 35 GB per million lines (about 6.4 GB a day). The 650 GB disk fills about November 15 by volume or November 22 by straight line. The slot rpt\_db03 is inactive, has an old xmin and holds about 253 GB of log. max\_slot\_wal\_keep\_size is -1, so there is no cap. Dropping the slot is a normal change with no interruption: submit by noon September 24, do it from Monday, September 28. Asking the CIO for an emergency change sooner is also acceptable. Afterwards vacuum clears the dead rows; pg\_repack (1 h 15 min, no interruption) is useful but optional.
   - The work **agrees**
4. POOL: RKE-POOL1 stood at 9,768 GB of 10,240 GB on September 20, so 472 GB were left. Recent growth is about 15 GB a day, of which about 6.4 GB is log, 2.7 GB spool and 6.4 GB everything else. If nothing is done: full about October 21 by straight line or October 25 by volume. A line through all 84 days gives October 14, and through the last 39 days October 6; both wrongly include the August 23 jump. Slot dropped on September 28 or October 4 and spool fixed, but no trim: full about November 20 to 26. With trim of /pgdata (2,082 GB allocated against 1,644 GB used, about 438 GB) and /pgwal: about 730 GB back, and about 9,920 GB (97%) on January 4. That gets through the freeze with little to spare, so repeating the trim, and ordering disk (8 to 10 weeks), are both sensible. Trimming one disk first as a test is good practice. The array's own notice at 97% goes to a vendor mailbox and would come about October 1 to 3.
   - The work **agrees**
5. BACKUP: full backups read 2,108 GB on August 16, 1,654 GB on August 23 and 1,910 GB on September 20. Database plus log on September 20 was 2,181 + 266 = 2,447 GB, so about 78% was covered. The July 18 restore test came before the move and proves nothing about it. Extra insight, not required: the last complete full backup (August 16) reaches the 35-day on-site limit on September 20, and its Lynchburg copy expires about November 14, so it should be kept.
   - The work **agrees**
6. MEMORY LEAK: old\_gen\_after\_gc on ofp-int01 starts near 2,650 MB after each reboot and reached 5,592 MB (July 12), 5,621 MB (August 9) and 6,423 MB (September 13). The limit is 8,192 MB and trouble starts near 90%. After a restart on October 11 it reaches 90% about November 17 and 100% about November 23. A straight line by days gives November 23 (90%) to December 1 (100%); give full marks if the answer falls within November 12 to 25 and the link to volume is shown. With no October restart: October 25 to November 1. A single restart on November 8 lasts to about December 13 to 18, and one on November 15 to about December 20 to 25, so one restart alone does not reach January 4. Alternative: heap of about 16 GB with server memory raised from 16 to 24 GB at the October 11 reboot covers the whole freeze; 12 GB of heap runs out in mid to late December. The records do not show the code fault, so a memory dump for the vendor is a fair next step.
   - The work **agrees**
7. NIGHTLY RUN: the run starts 22:30, so 360 minutes are available. Fits from the job history, with thousands of lines as L: import 3.7 + 0.086L; allocation before August 12 4.0 + 0.35L; extract 5.4 + 0.098L; wave planning proportional to L to the power 1.97 (about 78 minutes at 252). November 19: 1.88 million x 20% = 376,000 lines. With the slot fixed: 36 + 136 + 172 + 42 = about 384 minutes, ending about 04:54. A straight line for wave planning gives about 04:28, and one straight line through total time about 04:29 to 04:36. With the slot left in place allocation is about 1.8 times slower, ending about 06:44, and the first miss is Thursday, November 12 at about 05:09. With the fix every other night is inside 04:30; the next tightest is Thursday, December 17 at about 04:04. Latest finish in the records is 03:09.
   - The work **agrees**
8. APPLICATION SERVERS: busiest-hour CPU per server is about 6.3 + 0.158 x thousands of lines from the night before. At 252: about 46%. At 376: about 66%, so a lone server would need about 125% (131% by plain doubling). On July 22 ofp-app02 was out from 10:00 to 13:00 and ofp-app01 went from about 33% to 59%, which confirms that the load moves across. A lone server passes 100% above roughly 296,000 lines, first on Friday, November 13. The host cluster has room (38% CPU). A third server takes 2 h 30 min and fits no window that is left; resizing both takes 15 min each and can ride on the October 11 reboot.
   - The work **agrees**
9. CIRCUIT: Lynchburg daytime use is at or below about 23%. The hour holding the copy averages about 40% before and after September 7. Rule R04 fired on all 84 nights. Growth at peak volume leaves daytime use below about 35%.
   - The work **agrees**
10. ALERTS: 385 pages in twelve weeks, 32 a week: R02 memory 194, R04 link 84, R01 CPU 71, R11 latency 15, R03 disk 12, others 9. Retiring or changing R01 to R04 for these known cases leaves about 24 pages, or 2 a week. Reference test of new rules: no change in a normally moving disk for 2 to 3 days, September 4 to 5 on two servers; /pgwal above 32 GB, August 13; backup below 95% of database plus log, August 23; pool under 60 days to full, August 23 and then steadily from September 2; memory after cleanup above 70%, September 6; allocation per line 15% above normal for three runs, September 6; spool LUN above 85%, September 17. Other thresholds give other dates and are acceptable if stated and consistent.
   - The work **agrees**
11. CHANGE RULES: September 27 is closed (needed submission by September 17, and the window is fully reserved). October 4 has 09:00 to 10:00 free. October 11 has 08:30 to 10:00 free. The freeze runs October 12 to January 4. CIO approvals likely to be requested: the slot and trim changes (as emergency changes if sooner than September 28), server resizing on October 11, a gateway restart or restarts during the freeze, and the operating plan for November 19 with Mr. Hicks. Full marks for other plans that obey the same limits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Frozen monitor. filesystem\_daily.csv shows ofp-int01 and ofp-prn01 readings identical from September 3. The change log shows an agent pilot that day, closed as 'all checks green', and the forward schedule rolls it out to every other server on September 29. A professional treats an unchanging value on a disk that used to move as no data, finds another source (the array's figure for LUN L010) and stops the rollout.
- One cause, several symptoms. The leftover slot rpt\_db03 (database capture) after the August 12 retirement (change log) drives log growth, dead rows and slower allocation. The second inactive slot, dw\_feed, is the live hourly warehouse feed and is inactive only between pulls. A professional drops only the first.
- The nearest limit is not the one on the chart. Every server disk looks comfortable, but the shared thin pool fills about three weeks before the log disk. The pool jumped by about 510 GB on August 23 when data was moved, because the old space was never given back. A professional leaves the jump out of the trend, and knows that freed space needs a trim to return to the array. Enlarging the log disk would not help.
- Backup that succeeds but is incomplete. The August 23 change record says the backup impact is none. The handbook's selection list has /pgdata but not /pgdata2. The full backup then fell by about 455 GB and has been growing back because the log directory is growing, which hides the gap. A standby is not a substitute for a backup, since deletions and corruption are copied to it.
- Leak hidden by monthly reboots. The pattern resets on July 12, August 9 and September 13, so a twelve-week trend looks harmless. The freeze suspends patching after October 11, and the leak follows volume, so it reaches the limit in peak week.
- Nightly run. Two effects are mixed in the total time. Fixing the slot helps allocation only. Wave planning grows with the square of volume and is single-threaded, so a straight-line forecast says November 19 finishes at about 04:28, while the true curve gives about 04:54. More processors would not help that step.
- Circuit chart. Five-minute data exists only from September 7, and earlier data is hourly averages. The apparent jump is a change of measurement, not of traffic.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that disk readings on two servers stopped updating on September 3, and stops the wider agent rollout. | States that the disk readings for ofp-int01 (/var/spool/edi stuck at 131.96 GB, 66.0%) have been frozen since September 3, so the 'green' status means nothing. Ties this to the monitoring agent 5.3 pilot that day (CHG-26-0435; ofp-prn01 is frozen too). AND says the September 29 rollout of agent 5.3 to the other seven servers must be held or cancelled. |
| c2 | 8 | Works out the true level of the EDI spool disk from the storage array file and when it fills. | Uses storage array LUN L010 to show the 200 GB EDI spool disk is really at about 176 GB (about 88%), not 66%, growing about 2.5 to 3 GB a day, and full between September 27 and October 2. Names the cause: the August 3 change (CHG-26-0395) that turned on full tracing and held the daily purge was never backed out. Says it must be fixed now, before the October 4 window. |
| c3 | 9 | Traces log growth, dead rows and slower allocation to one leftover replication slot, and removes only that slot. | Names slot rpt\_db03, left behind when the reporting replica ofp-db03 was retired on August 12, as the single cause of at least two of these: /pgwal growth (about 16 GB to 266 GB), dead rows that vacuum cannot remove (stock\_alloc about 25.8 million), and the slower allocation step. Recommends dropping rpt\_db03 only, and says or makes clear that dw\_feed must be kept even though it also shows inactive. |
| c4 | 9 | Identifies the shared storage pool as the limit reached before the log disk, with a sound date. | Adds up the LUNs in RKE-POOL1 (about 9,768 of 10,240 GB on September 20, 95.4%) and forecasts it will be full between October 19 and October 31 if nothing is done. Says this comes before the log disk /pgwal fills (about November 8 to 22), and that a full pool stops writes on every system using it. The date must rest on growth after the one-time jump of about 510 GB on August 23, not on a line through all twelve weeks. |
| c5 | 8 | Recognizes that deleting data or dropping the slot does not return space to the pool without fstrim. | Explains that space freed inside the servers stays allocated on the array because trim is off, so dropping the slot only slows growth (the pool would still fill around mid to late November). Recommends running fstrim on /pgdata and /pgwal, on the ground that the firmware fault that led to its being turned off is listed as fixed. Gives the space recoverable: about 430 GB from /pgdata now, and about 650 to 800 GB in total once the slot is dropped. |
| c6 | 9 | Finds that the nightly backup has missed the moved history data since August 23 despite reporting SUCCESS. | States that /pgdata2 (about 541 GB: order history, invoice history, lot trace) is not in the backup selection, so backups since August 23 are incomplete although every job says SUCCESS. Shows evidence such as the full backup falling from 2,108 GB to 1,654 GB, or 1,910 GB read against about 2,447 GB of database plus log. Recommends adding /pgdata2 and taking a full backup at once, before the database changes. Treats it as a present risk, not a future one. |
| c7 | 9 | Forecasts that the EDI gateway memory leak will cause failure in Thanksgiving peak once monthly reboots stop. | Shows that memory left after cleanup on ofp-int01 climbs from about 2.65 GB to 5.6 to 6.4 GB between monthly reboots, and that the freeze removes the reboots after October 11. Ties the leak to order or document volume (about 0.6 GB per million order lines) and puts the failure between about November 12 and November 25, in or next to peak week. Proposes a workable remedy before then: a pre-approved restart in early to mid November with another in December, or a larger heap with more server memory fitted on October 11. |
| c8 | 9 | Shows the Thursday, November 19 nightly run misses 04:30 even after the database fix. | Separates two effects: allocation slowed by the leftover slot (about 25% to 30% slower by mid September) and wave planning that grows with about the square of volume. At about 376,000 lines on November 19, forecasts the finish near 04:54 (accept 04:40 to 05:15) with the slot fixed, and about 06:20 to 07:10 without the fix. Says the remaining gap needs an operating decision, such as earlier order close for some stores, moving volume to another night or a split run. |
| c9 | 7 | Finds that one application server cannot carry the peak alone, although neither server has raised an alert. | Shows that each application server is at about 46% to 48% CPU in its busiest hour now and will reach about 66% at peak volume, so if one is lost the other would need about 125% (accept 115% to 135%). Notes that one server could still cope today (about 86%). Recommends a fix that fits, such as raising both servers from 4 to 8 vCPU during the October 11 patching. |
| c10 | 5 | Recommends against the larger Lynchburg circuit and explains why the chart appears to jump. | Says do not order the circuit. Explains that data older than 14 days is stored as hourly averages, so the peaks before September 7 were averaged away. The 80% peaks are the nightly offsite copy at 03:05, about 25 minutes, capped at 800 Mb/s. Supports this with the hourly averages being level (about 40% in that hour before and after) or with the link alert firing every night since June 29. |
| c11 | 4 | Clears at least two harmless signals, with the right reason for each. | Says at least two of these are not problems and why: ofp-db01 memory at 95% (file cache, about 38% still available and no swap); database transaction age of about 318 million (more than a year from its limit of about 2.1 billion, and the slot fix lets it recover); ofp-bat01 CPU high each night (a batch job working as intended); /staging above 90% weekly (purged every Sunday); RKE-POOL2 at 97% (fully reserved by design, not growing). |
| c12 | 6 | Proposed alert rules are tested on the records, catch the hidden problems early and stay within 10 pages a week. | The workbook gives a first firing date and page count for each rule, with a total of 10 or fewer pages a week against about 32 now (385 in twelve weeks). New rules cover at least four of: frozen or missing readings (September 4 to 6), inactive slot or log growth (August 12 to 17), backup size against database size (August 23), pool days to full (August 23 to early September), memory left after cleanup, run time per line. Dates given agree with these within about three days, allowing for stated thresholds. |
| c13 | 5 | Action dates obey the change rules, the windows left and the freeze that starts October 12. | All of these hold: normal changes for October 4 are submitted by noon on Thursday, September 24, and those for October 11 by October 1; nothing is placed in the September 27 window, and no more than 1 hour on October 4 or 1.5 hours on October 11 beyond booked work; EDI spool and backup fixes go ahead at once as standard changes; and the AS2 certificate that expires November 17 is ordered and sent to partners by about October 18. |
| c14 | 3 | The memo lets a non-technical executive see the order of priority and what to approve. | Within three pages, opens with the main conclusion and the approvals needed, ranks problems by date and harm to the business (late trucks, stopped orders, lost records), and uses plain words, so that the CIO could decide at the meeting from the memo alone. |

Fatal mistakes:

- Recommends deleting files from /pgwal by hand, or dropping the dw\_feed or db02\_lyn slot, which would corrupt the database or break the warehouse feed or the standby.
- Tells Mr. Jones that the platform is in good condition for the peak, with no failure expected before January 4.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
