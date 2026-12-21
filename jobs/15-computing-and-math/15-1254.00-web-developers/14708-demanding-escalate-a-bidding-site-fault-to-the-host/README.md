# Escalate a bidding-site fault to the host

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14708

> **O\*NET task:** Communicate with network personnel or Web site hosting agencies to address hardware or software issues affecting Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why an auction house's bidding site fails at closing time, then write the hosting company's ticket reply, an evidence workbook and a note to the owner. |
|:---|:---|
| Employer (invented) | Blackland Kitchen & Fixture Auctions, Dallas, TX |
| To hand over | Word reply to the host's ticket, Excel evidence workbook, and a one- to two-page Word note to the owner |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **6 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Spencer <judith@bidblackland.com>  
> **To:** Web Developer  
> **Cc:** Gerald White  
> **Date:** Friday, January 23, 2026, 9:06 AM  
> **Subject:** Llano Ridge and the bidding site, need your brain today
>
> Morning! Sorry to drop this on you in week two. I know Gerald has been walking you around the server.
>
> The bidding site keeps falling over when a sale closes. It started in November. We run Tuesdays and Thursdays and it is costing us bids and frankly my sleep. Casa Linda is next Thursday the 29th and it is the biggest sale we have ever had, so it cannot happen that night. Llano Ridge keeps telling Gerald it is us. Gerald says it is them. I just want it fixed.
>
> Can you go through everything in the folder and take over the ticket? What I need from you:
>
> 1. Our reply to Llano Ridge on LRH-48213, ready for me to send this afternoon. Word doc. It should tell them what is going on and exactly what we want them to do.
> 2. An Excel workbook to attach to it with the evidence, so their engineers can check it for themselves.
> 3. A note to me, one or two pages, Word, plain English. What is happening, what we have to fix on our side (and when), and what could still go wrong on the 29th.
>
> Things I want answered in my note, in no order:
>
> - Jacob wants me to sign for the bigger server by Wednesday. Do I?
> - Gerald thinks we should just close sales at 8:00 instead of 7:00 from now on. Easy enough to do. Good idea?
> - Ebony needs to know what to tell the three bidders. Their emails are in there. Also who gets the mixer!
> - I would like money back from Llano Ridge, all the way to November if we can get it. How much can we ask for?
>
> Oh, and Ravi's network test is in with the bidder emails. He is sure he found it, so please see that Llano Ridge gets that.
>
> You are our contact on the ticket from here on, use webdev@bidblackland.com. I am at the warehouse until about 3, so send it all over when it is ready and I will read it in the truck.
>
> Thank you thank you,  
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fwd\_three\_bidders\_and\_network\_test.eml](inputs/Fwd_three_bidders_and_network_test.eml) · email, 3 KB
- [LlanoRidge\_Managed\_Virtual\_Service\_Guide\_v5.2.pdf](inputs/LlanoRidge_Managed_Virtual_Service_Guide_v5.2.pdf) · PDF, 10 KB
- [LlanoRidge\_Service\_Order\_and\_SLA\_MSA-4471.pdf](inputs/LlanoRidge_Service_Order_and_SLA_MSA-4471.pdf) · PDF, 6 KB
- [Sale\_calendar\_and\_site\_changes.xlsx](inputs/Sale_calendar_and_site_changes.xlsx) · Excel workbook, 9 KB
- [Ticket\_LRH-48213\_export.pdf](inputs/Ticket_LRH-48213_export.pdf) · PDF, 7 KB
- [accepted\_bids\_export.csv](inputs/accepted_bids_export.csv) · CSV table, 381 KB
- [backup\_jobs\_MV8-DAL-20417.csv](inputs/backup_jobs_MV8-DAL-20417.csv) · CSV table, 11 KB
- [edge\_bid\_requests\_2026-01-05\_to\_01-22.log](inputs/edge_bid_requests_2026-01-05_to_01-22.log) · log, 669 KB
- [origin\_access\_bids\_2026-01-05\_to\_01-22.log](inputs/origin_access_bids_2026-01-05_to_01-22.log) · log, 591 KB
- [server\_config\_2026-01-22.txt](inputs/server_config_2026-01-22.txt) · text, 4 KB
- [uptime\_checks\_2025-10-06\_to\_2026-01-22.csv](inputs/uptime_checks_2025-10-06_to_2026-01-22.csv) · CSV table, 860 KB
- [vm\_metrics\_5min.csv](inputs/vm_metrics_5min.csv) · CSV table, 443 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LRH-48213\_Evidence.xlsx](output/LRH-48213_Evidence.xlsx) · Excel workbook, 1.8 MB
- [LRH-48213\_Reply\_to\_Llano\_Ridge.docx](output/LRH-48213_Reply_to_Llano_Ridge.docx) · Word document, 40 KB
- [Note\_to\_Judith\_Bidding\_Site\_and\_Casa\_Linda.docx](output/Note_to_Judith_Bidding_Site_and_Casa_Linda.docx) · Word document, 40 KB

LRH-48213\_Reply\_to\_Llano\_Ridge.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LRH-48213_Reply_to_Llano_Ridge.docx, page 1" width="300"></a>

Note\_to\_Judith\_Bidding\_Site\_and\_Casa\_Linda.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Judith_Bidding_Site_and_Casa_Linda.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> Your three files are ready. **The reply needs to reach Llano Ridge before 5:00 PM today.** If it does, their fix lands early Thursday, before Casa Linda. If it goes later, the fix lands Friday, after the sale.
>
> **What is happening:** Llano Ridge copies our whole server every night at a fixed time. Since the clocks changed in November, that time is 7:00 PM, just as lots start closing. On the five January sale nights when the copy ran, about one closing bid in four got an error. On the two January sales when it wasn't running, none did.
>
> Gerald is right about sale nights. Two smaller problems are ours: the odd failed bid on quiet days, and the slow afternoon of January 14.
>
> **Your questions:**
> - **Bigger server:** No, don't sign. The copy would still start at 7:00, and you'd begin a new 24-month contract.
> - **Closing at 8:00:** No. It helps only until March 8, when the clocks change and the copy moves to 8:00 too.
> - **The mixer:** Emma Hunt, at \$1,450. Her bid was saved even though she saw an error. Before Ebony calls anyone, she should check whose card was charged Tuesday night.
> - **The other two bidders:** Neither bid was saved, and both lots have since sold to other people. Wording for Ebony is in the note.
> - **Money back:** \$413.40, for December and January. They may allow only \$344.50. November is past the contract's 30-day limit, so you could only ask for it as a favor.
> - **Ravi's test:** It's in the workbook with his client's details removed, but it isn't the cause.
>
> **When you send the reply:**
> 1. Attach only the evidence workbook. The server settings file in our folder has our database password and card key in it, so it must not go to them.
> 2. Have Gerald post it on the ticket, because he is the only contact listed on our contract. The reply asks them to add webdev@.
> 3. If you want them to have a phone number for me, add it on the contact line. I gave only the email.
>
> The note also covers what we fix and when, and what could still go wrong on the 29th. Tuesday's sale will be our test, because the reply asks them to skip that night's copy too.
>
> Files are in output/:
> - LRH-48213_Reply_to_Llano_Ridge.docx
> - LRH-48213_Evidence.xlsx
> - Note_to_Judith_Bidding_Site_and_Casa_Linda.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It finds the real cause, asks the host for the right fix before the deadline, and answers every question. The slips about emergency response time, earlier failed bids and memory use would not change what anyone does.
- **Nothing** (the middle answer). It finds the real cause, asks the host for the right fix in time for the big sale, and answers every question with checkable evidence. The few overstated sentences change no decision or action.
- **Nothing**. The cause, requests, dates, refund and mixer winner match the records, and every question is answered. The few overstatements, such as the emergency reply time, would not change what anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. In the note's last bullet, say 15 minutes applies only if the site is down for everyone, otherwise up to 2 hours, so Judith should extend closing times without waiting.
- **6 minutes** (counts). Correct the note's last bullet: 15 minutes applies only if the site is down for everyone, otherwise up to 2 hours, so extending closing times comes first.
- **8 minutes**. In the note's last bullet, say 15 minutes applies only if the site is down for everyone; partly failing bids get a first reply within 2 hours, so extend closing times immediately.

### Confirmed mistakes

Mistakes that matter:

1. The note tells Judith an emergency ticket on the big sale night is answered in 15 minutes. That applies only if the site is down for everyone. Partly failing bids, as on every bad night so far, get a first reply within 2 hours. *(fact or figure)*

Slips that would do no harm:

1. The reply says no bids fail when the backup is not running, and the note says none failed on January 8 or 10. That holds only for the closing period; six bids failed earlier on those days from a separate fault. *(wording)*
2. The note says the January 10 sale used less than half of the server. That is true of processor, disk and worker processes, but memory was about 90% full. The advice not to buy the bigger server still holds. *(fact or figure)*

The verdict: The work correctly proves the host's nightly backup causes the sale-night failures, asks for the right fixes in time, and answers every question. Its one harmful slip is promising 15-minute emergency help on the big night, when two hours is likelier.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It proves the nightly backup is the cause and asks for exactly the right move, holds and credit before the 5 PM deadline. | It proves the host's nightly backup causes the sale-night failures and asks for a dated fix that lands before the big sale. | It proves the nightly backup causes the failures and asks for the right move and holds, with the deadline that protects the big sale. |
| What holds it back | It promises Judith a 15-minute emergency response on sale night, when partly failing bids only qualify for a two-hour reply. | It tells Judith an emergency ticket gets a 15-minute answer, but partly failing bids would only get a two-hour first reply. | It promises a 15-minute emergency response on the big night, when partly failing bids would only get a reply within two hours. |
| Why this grade | It finds the true cause, answers every question correctly and gives the host a request it can act on today. The overstated emergency response time needs correcting, but the main protections for the big sale stand. | It finds the true cause, catches the 5:00 PM deadline, answers every question correctly and keeps passwords and bidder details private. The wrong emergency response time matters, but the main protections for the sale still stand. | It finds the true cause, backs it with checkable evidence, answers every question correctly, protects passwords and bidder details, and is ready to send. The wrong emergency response time matters but does not undermine the main plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven sale windows from the edge, origin, accepted-bid and metrics files: bids, 502/504 counts, 201 errors saved, 276 lost, latency, IOPS and worker figures all match the reply and workbook
- Converted the outside checks from Central to UTC across the clock change: 107 completed runs, 921 checks during them, 898 slow, 16 slow at other times (11 on Jan 14, 5 on Jan 11) all match
- Recounted degraded intervals: December 72 (360 min), January 204 (1,020 min), and the job-report method matches the node agent on all 17 measured runs; \$413.40 and the \$344.50 fallback are correct
- Checked the backup group choice against sale hours and cron jobs in winter and summer: G is clear all year, H clashes only with the 6:15 AM email after March 8, and the other groups are rightly excluded
- Checked the move timing under guide 7.2: received before 5 PM Jan 23 gives Jan 29 06:00-08:00 UTC, later gives Jan 30; both hold dates and times are correct in UTC and within the two-per-month limit
- Traced the three bidders: lot 2261 \$1,450 saved 19:15:04 and highest; lot 2096 \$425 not saved, sold for \$425; lot 2204 \$375 never reached the origin, sold for \$265; all match the note
- Recounted saved-but-errored bids that ended as the lot's top bid: 65, matches
- Checked the plan-change arithmetic (\$459 a month, \$27,552), PHP memory (about 119 MB each, about 17 GB for 150) and the Casa Linda scaling (31 workers, about two thirds CPU): all correct
- Checked the workbook for secrets, bidder numbers and Ravi's client's details: none present; formulas resolve and there are no error cells
- Compared the note's emergency-ticket promise with the priority table in Service Guide section 9: it does not match
- Searched for failed bids outside the closing windows on Jan 8 and Jan 10: found six 502s
- Looked at the page images of both Word documents and the main workbook sheet: readable, nothing overlapping

Inspector 2:

- Rejoined the edge log, origin log and bid export on request ID: 5,031 requests, 477 of 1,786 closing bids failed on the five backup nights, 0 of 1,174 on the two clean sales, 201 saved despite an error, 65 of those won. All match.
- Recomputed write latency, IOPS, PHP workers and CPU for all seven closings and the 12 non-sale evenings (257 ms average). All match.
- Recomputed the outside checks with the daylight-saving change: 898 of 921 slow during runs, 16 slow at other times, with the causes stated. Match.
- Recomputed degraded intervals and credit: December 72 intervals (360 min), January 204 (1,020 min), \$413.40, and \$344.50 if December 24 is refused. Match, and the job-report count equals the node agent on all 17 runs.
- Checked the dates for the group move, the 5:00 PM cut-off, the two-hold limit, UTC to Central conversions, and groups G and H against the cron jobs in winter and summer. Correct.
- Checked the three bidders' lots: 2261 to paddle 1187 at \$1,450, saved 7:15 PM; 2096 and 2204 not saved, later sold at \$425 and \$265. Correct.
- Checked the 31 quiet-hour 502s: all on reused connections idle about 20 s and absent from the origin log. The keepalive diagnosis is right.
- Checked MV-16 cost, contract term, PHP memory estimate and the network trace reading. Correct.
- Searched the workbook and reply for passwords, keys, bidder names, paddle numbers and private addresses. None found.
- Looked at the page images of the reply and the note, and the workbook's sale-comparison pages. Readable, with no overlaps.
- Compared the note's plan for the night with the support priority table in the Service Guide. The emergency response time is misstated for the likely failure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAUSE OF SALE-NIGHT FAILURES. The host's live image backup of vol-7c41e starts at 01:00 UTC (group C). While it runs, writes to the data volume are held up. It is well known that live hypervisor backups can delay guest writes, because a block must be copied out before it can be overwritten. Reads are unaffected (about 1.3 ms), so the host's home-page check stays green. Bids need a disk write to commit, so PHP workers wait, all 40 fill, 128 more queue, and further requests get a 502. Bids over 30 s get a 504 from the edge.
   - The work **agrees**
2. FIGURES FROM vm\_metrics\_5min.csv (average over each slow spell). Sale nights Jan 6, 13, 15, 20, 22: write delay about 515 to 590 ms (peak 831), about 68 to 75 writes/s, about 130 to 146 total IOPS, workers 40, queue peak 128, CPU steal under 0.4%. Quiet nights: write delay about 215 to 300 ms, with few bids so nobody complains. Normal write delay is under 2 ms. Jan 8 sale (run skipped): 562 bids from 7:00 to 7:41 PM, no failures, 95% answered within 0.23 s. Jan 10 Saturday 1 PM sale: 614 bids, no failures, at most 19 workers busy. Jan 17 evening: slow from 8:30 to about 9:15 PM, matching the late run (02:31 UTC Jan 18). Other exceptions before January: run skipped Dec 3 UTC (Tuesday Dec 2 sale was clean) and late on Nov 27 UTC. The host's '1.8 ms' is a 24-hour average for the whole pool and hides a 40-minute stall on one volume.
   - The work **agrees**
3. CLOCK CHANGE. In uptime\_checks (Central time) slow checks fall at 8:00 to 8:45 PM on all 27 nights from Oct 6 to Nov 1, and at 7:00 to 7:45 PM from Nov 2. So the stall predates the Nov 3 release.
   - The work **agrees**
4. JAN 14. reindex-lots --full ran from 2:05 to 3:01 PM. The volume sat at 2,986 to 3,000 IOPS, with both read and write delay about 20 to 30 ms. This is Blackland's. Do not repeat it in the day or near a sale.
   - The work **agrees**
5. QUIET-HOURS 502s. 31 requests, each with status 502, ut about 0.000 to 0.001, uconn=reuse, uidle 19.994 to 20.009, and no line in the server log. nginx keepalive\_timeout is 20 s and the edge keeps idle connections 75 s, so the edge sometimes sends a bid down a connection the server is just closing. GETs are retried, POSTs are not, so only bids fail. Fix: keepalive\_timeout 90s (anything clearly above 75 s), then test and reload nginx, best on Monday Jan 26 and not on a sale evening. These differ from the 502s on sale nights, which do appear in the server log as 502.
   - The work **agrees**
6. FAILED BIDS, JAN 5 TO 22 (status 502 or 504 at the edge). Total 517.<br>Backup 477 = 340 x 504 + 137 x 502. Saved 201, not saved 276. By night: Jan 6: 94, Jan 13: 95, Jan 15: 106, Jan 20: 100, Jan 22: 82.<br>Reindex 9 (4 saved, 5 not). Idle connection 31 (none saved).<br>Overall 205 saved and 312 not saved. 409 (157) and 422 (61) are normal 'outbid' or 'too low' replies.
   - The work **agrees**
7. PHP WORKERS. Average about 118 MB each. MariaDB uses about 8.9 GB. 150 workers would need about 17.7 GB + 8.9 GB on a 16 GB server. On an MV-16 (32 GB) memory would fit, but the 100-connection limit and the backup stall would remain. Upgrade costs \$459 a month more, about \$11,016 over the new 24-month term.
   - The work **agrees**
8. START TIMES, winter / summer Central. A 21:00 UTC = 3 PM / 4 PM, live bidding and the run-up to closing. B 23:00 = 5 PM / 6 PM, heavy pre-sale bidding and can run late into the sale. C 01:00 = 7 PM / 8 PM, the current problem; in summer it also hits sales closing until 9 PM such as Mar 26. D 03:00 = 9 PM / 10 PM, hits Casa Linda on Jan 29 (closes to 9:40 PM). E 05:00 = 11 PM / midnight, hits the 11:15 PM invoice and card run. F 07:00 = 1 AM / 2 AM, hits the 1:30 database dump in winter and the 2:15 reindex in summer, plus Sunday maintenance. G 09:00 = 3 AM / 4 AM, clear in both. H 11:00 = 5 AM / 6 AM, clear in winter, hits the 6:15 AM email in summer. G is best. H or F as second choice is fine if the clash is stated.
   - The work **agrees**
9. DATES. Request in by 5 PM Friday Jan 23. Three further full business days are Jan 26, 27 and 28. Move: Thursday Jan 29, 06:00 to 08:00 UTC = midnight to 2 AM Central. If sent Monday, the move is Friday Jan 30, too late. Hold 1: run of Jan 28 01:00 UTC (Tuesday Jan 27, 7 PM). Hold 2: run of Jan 30 01:00 UTC (Thursday Jan 29, 7 PM). Hold 2 must be asked for by Wednesday 7 PM, before anyone knows if the move has worked, so it should be booked now. Asking for an on-demand image about 3 AM after a held night is a good addition. The nightly database dump also covers the gap. Raising priority to P2 is justified (sale within seven days).
   - The work **agrees**
10. JAN 29 RISKS WORTH TELLING JUDITH. The move slips or the hold is missed (check with the host on Wednesday and Thursday). Registrations are 1,140 against 702 at the busiest recent sale, so it is untested at that size, although lots close at about the same pace as Jan 8 (612 in 160 minutes against 163 in 40). Nobody should start an image, run a full reindex or change settings that day. Jacob's changeover on Wednesday night would keep the same backup group and would not have saved the sale. Any sensible set earns credit.
   - The work **agrees**
11. CLOSING AT 8 PM. Works on most nights until March 8, 2026, then lands exactly on the 01:00 UTC start.
   - The work **agrees**
12. BIDDERS. Emma Hunt: edge 504, server 499, request fd339826b0c3cc68, received 7:14:22 PM and saved 7:15:04 PM at \$1,450, highest on lot 2261 (1311 had \$1,400). A caution to confirm the lot had not closed before 7:15:04 is fine. Terry Russell: edge 504 at 2:33:07 PM Jan 14, request c140ad41acff52e5, not in accepted bids. Lot 2096 finished at \$425 to paddle 1413 the next evening. Jacqueline Wilson: edge 502 at 10:42:51 AM Jan 16, request efc135cd849a37dd, no server line and not in accepted bids. Lot 2204 finished at \$265 to paddle 1285. What to offer Terry and Jacqueline is Judith's decision; any fair suggestion is acceptable.
   - The work **agrees**
13. CREDIT. 156 five-minute intervals at 20 ms or more and below 90% of the ceiling = 780 minutes from Jan 5 to 22 (sale nights alone give 220 minutes, which would wrongly give 20%, \$137.80). Over 360 minutes gives 30% of \$689.00 = \$206.70, the monthly cap. Base is the server fee, not the \$812 total. 30-day limit: on Jan 23 only Dec 24 onwards qualifies. Dec 24 to 31 job times give about 315 to 360 minutes depending on whether the Dec 24 run counts, so \$137.80 to \$206.70. Agent data does not go back that far, but the host keeps volume records for 60 days. The most that can be asked for is about \$413.40. Saying that the host may dispute it because the backup is a service the customer ordered is reasonable. Naming the early-exit right after three missed months is a bonus, not required.
   - The work **agrees**
14. SUNDAY JAN 11. The site was down from about 12:21 to 12:43 AM Central. That was inside the maintenance window the host announced on Jan 5 (ticket message 6), so it is not a fault and cannot be claimed.<br>NETWORK TEST. Hop 6 shows 68.5% loss, hops 7 and 8 show 0.0%. Real loss would carry through to the end. It was also run at 10:18 AM, outside any slow spell.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two faults began the same month. The clock change on Nov 2 moved the fixed 01:00 UTC backup from 8 PM to 7 PM Central (backup job report + uptime checks + service order + service guide). A timeout edit on Nov 14 started the quiet-hours 502s (site changes sheet + nginx file + service guide + edge log). A professional treats them separately and owns the second.
- High disk delay appears for two opposite reasons. On Jan 14 the volume is at its 3,000 IOPS ceiling because of a full reindex. On sale nights it does under 5% of the ceiling while write delay is hundreds of milliseconds. The host uses the first to explain the second. A professional concedes the first and shows the second is different.
- The host's advice sounds reasonable (PHP log says workers ran out) but treats a result as a cause. 150 workers would exceed memory and the 100-connection limit, and the bigger plan keeps the same storage and backup group. The upgrade also starts a new 24-month term (service order).
- Backup times are fixed in UTC while sales and scheduled jobs follow Central time. Every start time must be checked in both seasons. Only 09:00 UTC is clear in both. The same point defeats the idea of closing at 8 PM after March 8.
- The move takes three full business days, so it must be requested today, and it still leaves the Tuesday Jan 27 sale exposed. Runs during a Central evening carry the next day's UTC date. Two holds a month is exactly enough for Jan 28 and Jan 30 UTC.
- An error page does not mean a lost bid. The edge gives up after 30 s (504), the server logs 499, and the bid may still be saved. Only a three-way match by request ID shows this, and it decides who owns the mixer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Reply names Llano Ridge's nightly image backup as the cause of the sale-night failures. | The reply states that the sale-night failures are caused by the host's own image backup run on this server's data volume (backup group C, starts 01:00 UTC = 7:00 PM Central in winter, runs about 38 to 47 minutes), which holds up disk writes. PHP workers and the queue filling up is described as a result, not the cause. |
| c2 | 8 | Proof uses the exceptions: the skipped run and the late run, not just matching times. | Shows both: (1) the run of Jan 9 01:00 UTC was skipped, and that was the Thursday Jan 8 sale, with the most evening bids of the period and no sale-hour failures; (2) the run of Jan 18 UTC started at about 02:31 and the slow spell moved with it (8:30 PM Saturday Jan 17). Also answers Jason's 'you would see it every night' by showing that the delay is there on nights with no sale. |
| c3 | 8 | Explains why it began in November: the clocks changed, not the website or the backup. | States that the backup has always started at 01:00 UTC. That was 8:00 PM Central until Nov 2, 2025, after closings had ended, and 7:00 PM from then on. Supports it with the uptime checks (slow at 8:00 PM every night in October, at 7:00 PM from Nov 2) and so clears the Nov 3 bid history release. |
| c4 | 9 | Separates Wednesday Jan 14 afternoon (Blackland's own doing) from the sale nights, and admits it. | Says that 2:05 to 3:00 PM on Jan 14 was Blackland's own full reindex, with the volume at its 3,000 IOPS ceiling, and concedes this to the host. Contrasts it with sale nights: only about 140 IOPS in total (under 5% of the ceiling), writes falling to about 70 a second while write delay rises to about 500 to 600 ms. Low work with high delay means slow storage, not heavy demand. |
| c5 | 9 | Finds the separate quiet-hours 502 errors and their cause: mismatched connection timeouts. | Identifies 31 instant 502 failures (accept 29 to 33) that never reached Blackland's server and all came on connections idle for about 20.0 seconds. Cause: nginx closes idle connections at 20 s (changed from 90 s on Nov 14) while the host's edge reuses them for up to 75 s. Owned as Blackland's fix: set keepalive\_timeout above 75 s, for example 90 s, away from sale hours. |
| c6 | 8 | Turns down both 150 PHP workers and the MV-16 upgrade, with sound technical reasons. | Workers: at least two of these: 150 x about 118 MB is about 17.7 GB on a 16 GB server already using 14.2 GB; MariaDB allows only 100 connections and each worker holds one; the pile-up already reached 168 (40 busy + 128 queued); going from 30 to 40 did not help. Upgrade: same storage and same backup group, so the 7:00 PM stall stays; Jan 8 and Jan 10 show the MV-8 copes with busy sales. Tells Judith not to sign. |
| c7 | 8 | Asks for a backup start time that is safe in both winter and summer. | Asks for group G (09:00 UTC = 3:00 AM winter, 4:00 AM summer) and shows it clears sales, the four scheduled jobs and the Sunday maintenance window in both seasons. Backups are moved, not switched off. Second choice named with its drawback, for example H (6:00 AM in summer clashes with the 6:15 email). |
| c8 | 9 | Gets the dates right: request in today, and both remaining January sales protected. | Request must reach the host by 5:00 PM Friday Jan 23, so the move lands Thursday Jan 29, 06:00 to 08:00 UTC (midnight to 2 AM Central). Waiting until Monday misses the sale. Asks for holds on the runs of Jan 28 01:00 UTC (Tuesday Jan 27 sale) and Jan 30 01:00 UTC (Thursday Jan 29 sale, in case the move slips). Both UTC dates must be right. |
| c9 | 5 | Tells Judith that closing at 8:00 PM is not a lasting answer, and why. | Says 8:00 PM would avoid the backup only until the clocks change on March 8, 2026. After that 8:00 PM Central is 01:00 UTC, exactly when the backup starts. Recommends keeping 7:00 and moving the backup. |
| c10 | 7 | Workbook counts failed bids by cause and shows which were recorded despite the error. | Jan 5 to 22: 517 failed bids: 477 backup, 9 reindex, 31 idle connection (each within about 2%). Of the 477, 201 were saved although the bidder saw an error, and 276 were not. The 504s at the edge are matched to 499s on the server and to the accepted-bids file by request ID. 409 and 422 replies are not counted as failures. |
| c11 | 6 | Gives the right answer for each of the three bidders, and for the mixer. | Emma Hunt (1187): \$1,450 bid was recorded at 7:15:04 PM and is the top bid on lot 2261, so the mixer is hers, not paddle 1311's. Terry Russell (1043): not recorded, lost during Blackland's reindex; lot 2096 closed at \$425, the amount he bid. Jacqueline Wilson (1262): not recorded, never reached the server; lot 2204's top bid was \$265, under her \$375. Flags the last two as needing a decision from Judith. |
| c12 | 5 | States the correct credit and what cannot be claimed. | January: 780 degraded minutes in the data (Jan 14 afternoon left out), over 360, so 30% of \$689 = \$206.70. November and most of December are past the 30-day limit. Dec 24 to 31 can still be claimed if asked for now, using the host's own records: \$137.80, or \$206.70 if all eight nights count. |
| c13 | 4 | Explains that Ravi's network test does not show a fault. | Says that loss at hop 6 only, with 0% at the hops after it and at the destination, means that router gives low priority to answering test packets and is still passing traffic. Tells Judith it is not being used as evidence (or is mentioned to the host only as ruled out). |
| c14 | 5 | Reply can be acted on by an engineer who reads nothing else, and is safe to post. | Contains server ID MV8-DAL-20417, volume ID vol-7c41e, UTC times, at least three real request IDs, what was ruled out, numbered requests with deadlines, and webdev@bidblackland.com as contact. Firm and polite, no blame. No bidder names or email addresses in the reply or workbook (paddle numbers are fine). |

Fatal mistakes:

- The reply or workbook sent to the host contains the database password, card gateway key or storage key from the server configuration file.
- The reply accepts that Blackland's traffic or plan size causes the sale-night failures, or agrees to the upgrade or 150 workers as the fix.
- The host is asked to switch off or delete the image backups permanently, with no replacement schedule.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
