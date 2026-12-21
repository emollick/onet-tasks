# Answer the web host's ticket on 504 errors

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14708

> **O\*NET task:** Communicate with network personnel or Web site hosting agencies to address hardware or software issues affecting Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use two weeks of server logs to write a reply to the web hosting company showing why the site keeps failing and what it must fix. |
|:---|:---|
| Employer (invented) | Box Springs Metrology, Inc., Riverside, CA |
| To hand over | Ticket reply (Word document) with supporting log extracts ready to upload |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#website**, Wednesday, July 15, 2026
>
> **Susan Little** 9:04 AM  
> ravi quick one, between meetings. website again. Lockridge Aerospace called twice yesterday, couldn't get their certs, just the 504 page. Crystal Gilbert over there has an auditor in next week and she is not happy
>
> **Susan Little** 9:05 AM  
> Brittany opened a ticket w/ Corvane friday and now they say it's our code AND we've outgrown the plan, so go to the \$296/mo one. have we?? not paying for that if it's their problem. they close the ticket friday if we don't answer
>
> **Susan Little** 9:07 AM  
> can you take it over from Brittany and write the reply today. go through the logs, tell them what's going on and when it happened, answer everything Lars asked, and say what we want them to do about it. if we're owed money back for the downtime ask for that too
>
> **Ravi Mejia** 9:09 AM  
> Yep. I pulled the logs last night, Jul 1 to 14, plus the uptime monitor. They're in the folder with the ticket printout, Corvane's support guide and my server notes. If they need to take the server down, when's ok?
>
> **Susan Little** 9:12 AM  
> any night 8pm to 5am starting tonight, EXCEPT thursday night. Carlos has the quarterly cert batch releasing overnight into friday and it can't get cut off
>
> **Susan Little** 9:13 AM  
> put the reply in a word doc so I can read it before you paste it in their portal. and the attachments for them as separate files, ready to upload. in mgmt review till 2, will look then

Files that came with it ([all of them as text](inputs-as-text.md)):

- [access.log](inputs/access.log) · log, 1.8 MB
- [corvane\_support\_guide.pdf](inputs/corvane_support_guide.pdf) · PDF, 7 KB
- [error.log](inputs/error.log) · log, 196 KB
- [php-fpm.log](inputs/php-fpm.log) · log, 6 KB
- [sar\_jul01-14.txt](inputs/sar_jul01-14.txt) · text, 447 KB
- [server\_notes.md](inputs/server_notes.md) · text, 2 KB
- [ticket\_CV-448217.pdf](inputs/ticket_CV-448217.pdf) · PDF, 6 KB
- [uptime\_monitor\_incidents.csv](inputs/uptime_monitor_incidents.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CV-448217\_1\_outages.csv](output/CV-448217_1_outages.csv) · CSV table, 3 KB
- [CV-448217\_2\_access\_extract.log](output/CV-448217_2_access_extract.log) · log, 91 KB
- [CV-448217\_3\_error\_extract.log](output/CV-448217_3_error_extract.log) · log, 49 KB
- [CV-448217\_4\_sar\_cpu\_extract.txt](output/CV-448217_4_sar_cpu_extract.txt) · text, 82 KB
- [CV-448217\_5\_steal\_chart.png](output/CV-448217_5_steal_chart.png) · picture, 178 KB
- [CV-448217\_reply.docx](output/CV-448217_reply.docx) · Word document, 40 KB

CV-448217\_5\_steal\_chart.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CV-448217_5_steal_chart.png, page 1" width="420"></a>

CV-448217\_reply.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="CV-448217_reply.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="CV-448217_reply.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan, the Corvane reply is ready for you to read, and the five attachments are ready to upload. Nothing has been sent.
>
> **Have we outgrown the plan?** No, so the reply turns down the \$296 upgrade. Corvane moved our server to a different machine early on July 9. Since then, that machine hasn't been giving us the processor time we pay for.
> - **Outages:** the site has gone down 13 times since the move, 176 minutes in total through Tuesday. In the eight days before, the only downtime was our own 4-minute update on July 2.
> - **Our own use:** our server was using under 13% of its processor during the outages. Our busiest hour was July 6, before the move, and it had no errors.
> - **Their own rule:** Corvane's support guide counts this as their fault once it averages above 10% for an hour. We reached 43.9%.
> - **The code warning Lars found:** it is ours, but it's harmless and was there before the trouble started. The reply says we'll fix it in our next release.
>
> **What the reply asks for:** move us to a different machine, send the ticket to their infrastructure team, raise its priority, and keep it open until we've had five clean working days.
>
> **Money back:** \$16.80 so far, which is 10% of the \$168 monthly fee. About 48 more minutes of downtime in July would raise it to 25%, or \$42. The reply asks them to count any further outages.
>
> **Check these before it's posted:**
> - **Restart approval:** the reply approves one restart to move the server, tonight or from Friday night on, 8pm to 5am. Thursday night is ruled out because of Carlos's batch. I also asked them to avoid 3 to 4am, when our backup runs.
> - **Customer mention:** it says one customer has an auditor on site next week, but doesn't name Lockridge. I removed certificate download links and masked visitor addresses in the attachments.
>
> **Timing:** please get it posted this afternoon so they can use tonight's window. If they miss it, the next one is Friday night, and the outages will probably continue until then. The ticket closes Friday at 10:20am our time.
>
> **For Crystal Gilbert:** I'd email her the certificates today instead of waiting for the fix. If she needs the site, every outage so far fell between 8am and 4pm our time, so early morning or evening is safer.
>
> Files are in output/:
> - CV-448217_reply.docx
> - CV-448217_1_outages.csv
> - CV-448217_2_access_extract.log
> - CV-448217_3_error_extract.log
> - CV-448217_4_sar_cpu_extract.txt
> - CV-448217_5_steal_chart.png

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question, proves the fault began with the host's move, gives correct restart times and claims the right credit. Two "slow" periods nobody actually experienced don't affect the case, the outage count or the refund.
- **Nothing** (counts). The reply answers every question, proves the host is at fault, gives correct restart times and claims the right credit. Two "slow" periods had no visitors to notice, but the server shortage then was real, so nothing changes.
- **Nothing**. The reply answers every question, proves the host is at fault, gives safe restart times and claims the right credit. Two "slow" periods that no visitor saw don't change the case or what the host must do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The reply lists 11 July 21:00-21:30 and 13 July 23:20-23:40 as times the site was slow. No visitor opened a page then, so slowness was not seen. The records show only that the server was short of processor time. *(fact or figure)*

The verdict: The reply correctly blames the host's move of the server, backs this with accurate times and figures, answers every question, and claims the right credit with safe attachments. Its one slip is calling the site slow in two periods when nobody was using it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It proves from the server's own records that the host's move caused the outages, then uses the host's own rules to demand the right fix. | It proves the fault began with the host's own server move, using the host's own rules, and answers every question with exact times. | It proves the fault is the host's, using the host's own support guide, and turns that into clear requests with safe restart times. |
| What holds it back | The reply is dense, and it lists a couple of "slow" periods when no visitor was actually on the site. | The reply is dense, and it lists two periods as slow when no visitor was on the site to notice. | The reply is dense, and a few periods listed as slow rest only on processor readings, since no visitor was on the site. |
| Why this grade | It finds the true cause, answers every question with checked figures, gives safe restart times, claims the correct refund, and strips private data from the attachments. It fits the portal's limits and is ready to paste. | It finds the real cause, rebuts the upgrade, and gets times, blackout night and refund right. It fits the portal's length limit, and private data is stripped from the attachments. Most professionals would miss at least one of these. | It finds the true cause, answers all five questions, protects Thursday night's job, claims the right credit and strips private data from the logs. It fits the portal's limits, and its one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The reply answers every question, proves the host's fault, gives correct restart times and claims the right refund. Three minor "slow" periods are loosely labelled, but the server was short of processor time then, so nothing changes.
- **Nothing** (counts). Every question is answered, and the outage times, refund sum and restart windows match the records. Three periods labelled slow showed only a starved server, not slow pages, which changes nothing the hosting company must do.
- **Nothing**. The outage times, error counts, credit sum and restart windows match the records, and every question is answered. Three periods are loosely labelled "slow", but the processor shortage then was real and the requests to Corvane stand.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The reply lists nine periods when the site was "slow but not down". For three (11 July 21:00, 13 July 23:20, 14 July 19:10) the logs show no visits or normal speeds. They should be called periods of high CPU steal. *(fact or figure)*

The verdict: A strong, ready-to-post reply: it proves the host's fault, answers every question, gets outage times, credit and restart windows right, and strips private data from attachments. Its one slip is calling three periods slow when the logs show no slow pages.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It proves from the server's own data that the host's relocation caused the outages, and cites the host's own rules to demand the right fix. | It proves from the logs and the host's own support guide that the fault is theirs, and answers every question with exact UTC times. | It proves the fault is the host's, using the host's own 10% rule, exact UTC outage times and clean before-and-after evidence. |
| What holds it back | The reply is dense, and it labels three periods of high CPU steal as "slow" when the logs show no slow visits. | The reply is dense, and it calls three high-steal periods "slow" although the logs show no slow visits then. | The reply is dense, and it calls three high-steal periods "slow" although the logs show no slow visits then. |
| Why this grade | It finds the true cause, answers every question, converts times correctly, protects Thursday's batch, claims the right credit, fits the portal's limits and strips private data. Most professionals would miss at least one of these. | It finds the real cause, refuses the upgrade with evidence, and gets the credit and restart windows right. It follows the host's limits on length and privacy. The one slip is harmless, and few professionals would be this thorough. | It answers every question Lars asked, refuses the upgrade with solid proof, gets the credit and restart windows right, follows the portal's limits and privacy rules, and gives Susan a clear summary. Only a trivial wording slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Outage list: converted the monitor file from Pacific to UTC. 13 timeouts totalling 176 min, and all start and end times match the reply and file 1.
- Service credit: 176 of 44,640 min gives 99.61% availability, so 10% or \$16.80 is right. 48 more minutes to reach the 25% tier is also right.
- CPU steal recomputed from sar: 0.15% maximum before the move, 1.84% minimum after it, outage peaks 70.01% to 88.37%, highest 60 min average 43.9%. All match.
- Own load during outages peaked at 12.86% user+system and memory at 44.81%. The busiest hour was 6 Jul 21:00 UTC with 115 requests and no errors. All match.
- 504 counts: 129 in total, split 43/43/25/18 by page, from 30 addresses on 19 networks. All match.
- max\_children warnings: 28, all inside outages. Deprecated notices: 344, of which 211 came before the move. All match.
- Request IDs: all 13 in file 1 and the 4 in the reply trace to real 504 lines with the right page and time.
- File 2: rebuilt from access.log with query strings and last IP octets removed. 297 lines, none missing, extra or altered, and no tokens left.
- Files 3 and 4: the PHP-FPM log is complete, the sar lines match the source, and the daily summary tables recompute correctly.
- Restart windows: 8pm to 5am Pacific is 03:00 to 12:00 UTC, Thursday night is correctly excluded as Fri 17 Jul UTC, and the 10:15 UTC backup is avoided.
- Portal limits: the reply is 5,322 characters against a 6,000 limit, with 5 attachments of accepted types and sizes.
- All five of Lars's questions are answered. The chart and both docx pages are readable and agree with the data.
- 'Slow but not down' windows checked against access.log response times: seven show slowed pages, two contain no page requests.

Inspector 2:

- Converted all 15 monitor incidents from Pacific to UTC: the 13 outages, 176 minutes, and every listed start and end time match
- Availability: 176 of 44,640 minutes gives 99.61%, so a 10% credit of \$16.80. About 48 more minutes reaches the 25% tier (\$42). All correct
- Parsed all 1,999 sar CPU readings: 0.15% maximum steal before the move, 1.84% minimum after, 70% to 88% peak in each outage, 43.9% highest 60-minute average. All match
- Own CPU use in outages peaked at 12.86% and memory at 44.81%. The 'under 13%' and 'never passed 45%' claims hold
- Access log: 129 504s split 43/43/25/18, from 30 addresses on 19 /24 networks. Busiest hour is 6 July 21:00 UTC with 115 requests and no errors. All match
- No non-404 request finished in under 9.25 s during an outage, so the '9 seconds' claim holds
- All 28 max\_children warnings fall inside outages. 211 of the 344 deprecation notices came before the move. Both match
- All 13 sample request IDs, with their pages and log times, match the access log
- Restart windows: 8pm to 5am PDT is 03:00 to 12:00 UTC, and Thursday night is correctly excluded as Fri 17 July UTC. The backup hour to avoid is right
- Attachments: 297 access lines match the stated rule exactly, query strings are removed and IPs masked, there are 129 timeout lines, and sar lines are unaltered. File types, count and sizes are within Corvane's limits
- Reply is plain text with no tables or auto-numbering, about 5,300 characters, under the 6,000 limit. All five of Lars's questions are answered
- Chart viewed: readable, and its markers and peaks agree with the data
- Checked the nine 'slow but not down' windows against the access log: steal is raised in all nine, but three show no slow page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cause: CPU steal on the new hypervisor hv-lax-31, where Corvane moved the server on 9 Jul 2026 at 07:38-07:47 UTC. Steal was never above 0.15% in any 10-minute interval before the move. Afterwards it averaged 6.8% and peaked at 88% (23 intervals above 50%), each peak lining up with an outage. The worst 60-minute average after the move is about 44% (14 Jul, around 17:00-18:00 UTC), and every outage has a 60-minute average above the guide's 10% platform-fault level.
   - The work **agrees**
2. Failures: 129 HTTP 504 responses in access.log (matched by 129 'upstream timed out' lines in error.log), all between 9 and 14 Jul after the move; none from 1 to 8 Jul. All 129 fall in the 13 outages recorded by the outside monitor. They hit every part of the site, including login, home and About pages, for 30 client addresses. Even healthz.php, which uses no application code or database, timed out from both monitor locations.
   - The work **agrees**
3. Outage times need converting from Pacific to UTC (+7 h). Starts in UTC: 9 Jul 17:14, 21:06; 10 Jul 15:47, 18:22, 22:03; 11 Jul 17:31; 13 Jul 15:32, 18:05, 21:18; 14 Jul 15:11, 17:02, 20:27, 22:44. Durations in minutes: 12, 9, 14, 11, 17, 6, 13, 16, 12, 15, 19, 21, 11.
   - The work **agrees**
4. The plan has not been outgrown: logged requests average 559 a day on weekdays 1, 2, 6, 7, 8 Jul and 564 on 9, 10, 13, 14 Jul. CPU %user is about 3.6% before and 3.9% after; memory use stays at 40-45%. The 28 max\_children warnings occur only during the outages, because stalled requests hold the workers. Decline the \$296 upgrade, which Lars offers on the same host.
   - The work **agrees**
5. The PHP Deprecated notices are unrelated: 208 on 1-8 Jul (26 a day) and 136 on 9-14 Jul (about 23 a day), on pages that returned 200. The only site change since 1 July was the deployment on 2 Jul, 23:40-23:44 UTC, a week before the fault began.
   - The work **agrees**
6. Service credit: countable downtime is 176 minutes over 13 outages, leaving out the 4-minute deployment on 2 Jul and the 9-minute announced maintenance on 9 Jul. 176 / 44,640 minutes gives 99.61% for July, so the 10% tier already applies: \$16.80 of \$168.00. Another 48 minutes or so of downtime in July would take it below 99.5% and to 25% (\$42.00).
   - The work **agrees**
7. Requests to Corvane: raise to P2, pass to Infrastructure, check load on hv-lax-31, and move bsm-web01 to a different healthy host (not back to hv-lax-14, which was switched off on 10 Jul). Keep the ticket open while the fix is watched.
   - The work **agrees**
8. Approved restart times: 8 pm to 5 am Pacific is 03:00-12:00 UTC the next day. First window is Thu 16 Jul 03:00-12:00 UTC. Fri 17 Jul 03:00-12:00 UTC is excluded (Thursday night batch). Nightly again from Sat 18 Jul 03:00 UTC. Extracts sent must have query strings (k= download tokens) removed and the last part of visitor IP addresses masked.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
