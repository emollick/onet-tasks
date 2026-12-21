# Complete the September system health check

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14675

> **O\*NET task:** Monitor system operation to detect potential problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of server monitoring data for a metals testing lab, rate every system, and write the tickets needed to prevent trouble. |
|:---|:---|
| Employer (invented) | Walworth Metals Testing, Inc., Cleveland, OH |
| To hand over | Excel workbook (completed monthly health check, six tabs) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket IT-1421**: September health check  
> **Opened by:** Luz Banks, IT and Facilities Manager (lbanks@walworthmtl.com)  
> **Assigned to:** Systems Engineer  
> **Opened:** Thursday, October 1, 2026, 9:12 AM  
> **Due:** Monday, October 5, noon
>
> Hi! It's that time again. Could you do the September system health check? Ethan normally does it, but he's on leave until November 2, so this one is yours. Sorry for the short runway.
>
> I pulled all the September exports this morning and attached them. There's a blank HealthCheck_2026-09.xlsx set up for you, and Ethan's August one so you can see how he fills it in. The SOP has the ratings and who handles what. Please fill in all six tabs and attach the finished workbook here.
>
> Karen Hernandez gets the Summary tab, and I sit down with her Tuesday morning. She runs the lab, she doesn't do servers, so plain English in the "For Karen" box please, and tell her if there's anything she needs to say yes to. Five or six lines is plenty.
>
> I'll paste the Tickets tab straight into the queue Monday afternoon, so write each one so whoever gets it can just start. Leave the ticket numbers blank on new ones, the system assigns them. If something can't wait until Monday, put that right in the ticket and I'll get it moving as soon as I see it. Ethan's open ones from August are at the bottom of that tab and need a status too. Anything that was his is yours while he's out.
>
> Oh, and I asked Ben Fuller about the SEM-2 camera. The turbine blade job runs through the end of the year and he needs full resolution for all of it, so figure on September's pace continuing.
>
> One more thing, the monitoring and backup alert emails all go to Ethan's mailbox. I have not been reading them. So if something has been yelling at us since he left, that's why nobody said anything!
>
> Thanks so much,  
> Luz
>
> **Attachments (8):** HealthCheck_2026-09.xlsx, HealthCheck_2026-08.xlsx, SOP-IT-07_Monthly_Health_Check.docx, perf_hourly_2026-09.csv, disk_daily_2026-07_to_09.csv, backup_sessions_2026-09.csv, events_2026-09.csv, change_log_2026-Q3.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HealthCheck\_2026-08.xlsx](inputs/HealthCheck_2026-08.xlsx) · Excel workbook, 16 KB
- [HealthCheck\_2026-09.xlsx](inputs/HealthCheck_2026-09.xlsx) · Excel workbook, 13 KB
- [SOP-IT-07\_Monthly\_Health\_Check.docx](inputs/SOP-IT-07_Monthly_Health_Check.docx) · Word document, 39 KB
- [backup\_sessions\_2026-09.csv](inputs/backup_sessions_2026-09.csv) · CSV table, 15 KB
- [change\_log\_2026-Q3.csv](inputs/change_log_2026-Q3.csv) · CSV table, 2 KB
- [disk\_daily\_2026-07\_to\_09.csv](inputs/disk_daily_2026-07_to_09.csv) · CSV table, 90 KB
- [events\_2026-09.csv](inputs/events_2026-09.csv) · CSV table, 247 KB
- [perf\_hourly\_2026-09.csv](inputs/perf_hourly_2026-09.csv) · CSV table, 282 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HealthCheck\_2026-09.xlsx](output/HealthCheck_2026-09.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Luz, the September health check is done and all six tabs are filled in. Overall it's **Red**. I worked only from the exports, so nothing has been fixed yet.
>
> **Please move these before Monday:**
> 1. **Offsite backups have failed every night since 9/19.** They broke right after Ethan changed the cloud access key on 9/18. The backups on BK01 and NAS01 are good. I own this one, and it should be fixed on Thursday 10/1.
> 2. **A disk in HV02 is about to fail.** That server holds the Ferrolog database and has no spare disk. Please have Charles call Dell on Thursday; it's covered by the support contract.
> 3. **The LIMS server is running out of memory, so test certificates are printing slowly.** I'd restart the report service Thursday after 18:00. Please tell the lab that certificate printing will stop for a few minutes.
> 4. **Nine result files are stuck on tensile frame TF-03.** Please ask Adam not to delete anything there. Charles gets the ticket, which is most likely a bad cable from the September 12 move.
> 5. **Alert emails need to come to you and me instead of Ethan.** These failures were probably in his mailbox. There is a ticket for this too.
>
> **For Tuesday with Karen**
> - **One yes needed:** renewing the certificate for the customer LIMS site, which expires 10/23. Please bring the price.
> - **Coming later this month:** more disks for the backup server, needed before about 11/29. I'll get you the specs by 10/9 so you can ask for a price.
> - **Check her box first:** it gives October 1 and 2 as the planned dates for the backup and disk fixes. Change it if either one slips.
>
> **SEM-2 camera:** at September's pace the image drive is full around December 2, before Ben's job ends. We can make it bigger with space we already have.
>
> **Ethan's tickets**
> - **IT-1388:** done, close it.
> - **IT-1391:** stays open for the 10/21 patch night.
> - **IT-1395:** now covers both the image drive and the backup server. I raised it to P2 instead of opening a second ticket.
>
> "Prepared by" and the ticket owner fields say "Systems Engineer", so put my name in if the queue needs one. I dated the report October 1.
>
> The workbook is `output/HealthCheck_2026-09.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six tabs are filled in, and the figures I checked match the exports. The real problems are found and rated by the rules. The tickets can be acted on straight away, and Karen's note is plain and asks for one approval.
- **Nothing** (counts). All six tabs are filled in. The figures I checked match the exports, and the ratings follow the company's rules. The urgent problems are caught, the tickets can be acted on, and Karen's note is plain with one clear request.
- **Nothing**. All six tabs are complete, and the figures I checked match the exports. The real problems are found and rated by the rules. The tickets can be acted on at once, and Karen's summary is plain and asks clearly for her approval.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All six tabs are complete, and the ratings, counts and dates match the September data. It finds the failing disk, the broken offsite backup and the other real problems, and gives each a ticket someone can start on. No real mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces scattered symptoms to single causes and writes each as a dated, numbered ticket the assigned person can start on immediately. | It traces scattered alerts to six root causes and writes tickets with evidence, ordered steps, safety checks, owners and dates that people can start from. | It traces scattered alerts to single root causes and turns each into a dated, owned ticket with exact numbers and workable first steps. |
| What holds it back | Ticket cells and the note to Karen are dense, packing many numbers and steps into small boxes that take effort to read. | The note to Karen is denser than the five or six lines requested, and some ticket cells are long blocks of text. | Ticket cells are dense blocks of text, and Karen's box packs several separate issues into long lines. |
| Why this grade | All six tabs are complete, with no mistake that matters. It catches the failed offsite backups, dying disk, memory leak, bad cable and expiring certificate, flags what cannot wait, and gives Karen one clear decision. | All six tabs are filled correctly. It catches the failing disk, broken offsite backup, memory leak and bad cable, ties each to its cause, flags what cannot wait, and asks Karen for one clear approval. | Every figure I checked against the exports matched. It catches the failed offsite backups, dying disk, memory leak, bad cable, expiring certificate and unread alerts, flags what cannot wait, and gives Karen one clear approval. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The real problems are found, rated by the company's rules and turned into tickets people can start on. The backup date is slightly optimistic, but the message says to check it before Tuesday; the restart ticket includes a check.
- **Nothing** (counts). All six tabs are filled in, and the figures I checked match the exports. Tickets can be started as written. The backup date is a day or two optimistic, but the message already tells Luz to check it before Tuesday.
- **Nothing**. All six tabs are filled in, the real problems are found, and the tickets can be acted on. The backup date is slightly optimistic, but the message says to check it before Tuesday. The restart step already includes a check.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The offsite backup fix is dated October 1 in the ticket, Karen's box and the message. The ticket's own steps need about 15 hours of catch-up plus a clean scheduled run, so it cannot be finished before October 2 or 3. *(reasoning or advice)*
2. It says flatly that a restart clears the LIMS memory problem. The September 16 restart did, but memory stayed near 76% after the September 12 shutdown. The ticket should mention this and say what to do if restarting the service fails. *(reasoning or advice)*

The verdict: A thorough, accurate health check: every urgent problem is found, the figures match the exports, and the tickets can be acted on straight away. Two small overstatements remain: the offsite backup finish date is a day or two early, and the restart cure is stated too firmly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every symptom to its real cause and writes one actionable ticket per cause, with evidence, steps, owner and date. | It traces scattered symptoms to their real causes and writes one ready-to-start ticket per cause, with evidence, steps, owner and date. | It traces scattered log entries to single causes and turns each into a ticket the assigned person can start on immediately. |
| What holds it back | The offsite backup fix is promised for October 1, though its own steps run past that date, and ticket text is dense. | The offsite backup fix is promised for October 1, though its own catch-up steps need at least another day. | The offsite backup fix date is too optimistic, and Karen's box and the tickets are packed denser than they need to be. |
| Why this grade | It finds every serious problem, including the failed offsite backups and the dying disk. Ratings follow the company's rules, Karen's note is plain, and tickets can be used as written. The slips are small. | All six tabs are complete and the ratings follow the company's rules. Every serious problem is found, explained and assigned, with urgent items flagged. Only one optimistic date and one overconfident claim about a restart need adjusting. | It finds every serious problem, including failed offsite backups and a dying disk, rates them by the company's rules and gives workable fixes. The only slips are an optimistic date and a slightly overconfident claim about restarts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Disk space tab: recomputed all 19 volumes (start, end, change, free %, growth, days and date to 10%) from disk\_daily. All match, and the ratings follow the SOP.
- Performance tab: recomputed business-hours CPU and latency (Labor Day excluded), busiest hour, monthly memory and worst day for 9 servers. All match, and the ratings are right.
- Backups tab: recounted runs, results, longest run and newest good restore point for 5 jobs. All match. The two excused failures (9/11 NAS01, 9/16 FS01) are valid under the SOP.
- Events tab: recounted every source and ID, with first and last dates. All match, including 90 port drops, 13 disk read errors, 4 failure notices, 32 slow certificates and 9 abandoned files.
- Tickets: checked disk ID, TF-03 file names, change numbers, dates, owners and priorities against the exports, change log and SOP. All agree.
- SEM drive plan: 904 GB needed by 12/31, full about 12/2, about 14% free at year end after growing to 5,120 GB, and HV01 D: left at about 15%. All hold.
- Backup server plan: about 7.5 TB more for a year, and 10% free about 11/29. Both hold. The offsite catch-up of about 500 GB in about 15 hours is also reasonable.
- Certificate ticket: the 200-day limit on public certificates issued since March 2026 is correct.
- APP01 memory: compared hourly readings before and after both September restarts. Only the 9/16 restart cleared it.
- Page images: all six tabs are filled in, no text is cut off, and ticket numbers are blank on new tickets as asked.

Inspector 2:

- Disk space tab: recalculated all 19 volumes from disk\_daily (start, end, change, free %, growth, days and date to 10%, rating). All match, including FS01 E: at 22 days (Red) and BK01 R: at 60 days (Amber).
- Performance tab: recalculated business-hours CPU and latency (Labor Day left out), daily memory, worst days and ratings for 9 servers. All match.
- Backups tab: recounted runs, results, longest run and newest good restore point for 5 jobs. All match. Leaving out the 9/11 and 9/16 failures follows the SOP.
- Events tab: recounted every row from the events file, including 90 TF-03 drops with 90 gateway losses, 9 abandoned files, 44 slow-disk occurrences in 13 messages, and 32 requeued certificate jobs. All match.
- Ratings on the Summary tab: checked against SOP section 3 and the known-normal items in section 5. No wrong rating found.
- Tickets: checked dates, numbers, change numbers, file names, owners, priorities and due dates against the SOP, change log and exports. They agree, apart from the offsite ticket's timing below.
- Storage plan: E: at 5,120 GB ends the year about 14% free and reaches 10% in late January; HV01 D: drops to about 15%; about 7.5 TB more is needed on BK01 for a year. All hold.
- LIMS memory forecast: 2.4 points a day from 76.8% reaches 90% about 10/6. Holds.
- Offsite catch-up: 508 GB was copied to NAS01 from 9/19 to 9/30, and at the average offsite rate of 33 GB an hour that takes about 15 hours. The ticket's estimate holds, but its due date does not fit it.
- Completeness: all six tabs are filled, the Karen box is in plain English with one approval asked for, new ticket numbers are blank, and all three carried-over tickets have a status.
- Page images checked for the Summary, Disk space, Events and Tickets tabs: text is readable and nothing is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HV02 is red and P1. Physical Disk 0:1:3 logged 13 sense errors (event 2095) from 9/19 and 4 predictive-failure warnings (event 2094) on 9/24, 9/26, 9/28 and 9/30. The array is RAID 5 with no hot spare; Dell ProSupport runs to 3/14/2027. Replace the disk now after confirming good backups of SQL01, DC02 and INST01.
   - The work **agrees**
2. Rising latency has the same cause, so one ticket: from 9/22 it climbs on HV02 and its VMs. Worst business day is 9/30: SQL01 32.1 ms and HV02 22.6 ms (both amber, limit 20), INST01 16.8 and DC02 16.2 (green). SQL01 also has 13 event 833 slow I/O warnings from 9/23. HV01 and its VMs are flat.
   - The work **agrees**
3. Offsite-Cloud is red and P1: 18 good runs, then 12 straight failures from 9/19 to 9/30 with AccessDenied (403). Newest good offsite copy finished 9/18 07:02. The bucket key was rotated and the old one deleted 9/18 14:30 to 15:00 (CHG-26-129), so the backup job most likely still has the old key. Update it from the vault, rerun and verify. Alert mail should also stop going only to Ethan. Other jobs are green: the Copy-NAS01 failure 9/11 was the planned expansion, the VM-FS01 failure 9/16 succeeded on retry.
   - The work **agrees**
4. FS01 E: is red: 3,178.6 to 3,473.4 GB in September (+294.8 GB, 9.83 GB/day), 15.2% free. It reaches 10% free in about 22 days, about 10/22, and is full about 12/2. Cause is the SEM-2 camera since 8/18, and that pace continues to year end. Images must be kept 7 years, so more space is needed; HV01 D: has 2,342 GB free. A three-month average (about 5.7 GB/day) understates it. Updates or replaces IT-1395 at higher priority.
   - The work **agrees**
5. APP01 memory is red: daily average climbs from 46.4% on 8/31 to 83.4% on 9/16, resets to 45.2% after the 9/16 patch restart, and is back to 76.8% on 9/30. At about 2.4 to 3 points a day it reaches 90% about 10/5 to 10/7. FerrologReportSvc.exe held about 11 GB in event 2004 (9/15, 9/16) and certificate renders timed out 32 times, so it is a leak that began with the 8/29 upgrade to 8.5. Schedule restarts and open a Ferrolog support case.
   - The work **agrees**
6. The public TLS certificate for lims.walworthmtl.com expires Friday 10/23/2026 (PRTG warnings daily from 9/23). Events amber for APP01, P2: renew and install before then.
   - The work **agrees**
7. TF-03 link drops: SW02 port Gi1/0/17 went down 90 times from 9/14, rising from 2 a day to 13 on 9/30, matched by 90 INST01 gateway warnings. Started the first working day after the frame was moved and re-cabled 9/12 (CHG-26-127). Cabling ticket for Charles Ivanova. Nine result files are still on the frame: T26-09904, 09940, 09948, 09952, 09976, 09982, 09984, 09990, 09992.
   - The work **agrees**
8. Other disks: BK01 R: is amber, 19.0% free, 22.34 GB/day, 10% free in about 60 days (about 11/29), driven by the same SEM growth. DC01 C: stays amber at 15.5% free and flat, IT-1391 still open. NAS01 is green at 41.9% free after the 9/10 to 9/11 expansion, so IT-1388 can be closed. Noise needing no ticket: DCOM 10016, Schannel 36874, srv2, DNS 1014, VPN typos, the 14-minute internet outage 9/3 and the 9-second UPS transfer 9/20.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
