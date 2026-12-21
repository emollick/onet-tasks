# Answer the web host's 503 ticket with evidence

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21687

> **O\*NET task:** Communicate with network personnel or Web site hosting agencies to address hardware or software issues affecting Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a support ticket reply and an evidence PDF showing a web host that its server move misconfigured a map publisher's website, and claim the downtime credit. |
|:---|:---|
| Employer (invented) | Balsam Gap Maps (trail map and guide publisher), Asheville, NC |
| To hand over | Plain-text ticket reply and a 2-3 page PDF evidence attachment |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Martin <deborah@balsamgapmaps.com>  
> **To:** Jordan Hall <jordan@balsamgapmaps.com>  
> **Date:** Wed, Jul 22, 2026, 8:52 AM  
> **Subject:** Fwd: [TSH-48213] Waiting on customer
>
> Jordan,
>
> See below. They say it's our traffic and want us on Pro. This started the day they moved us, so I'm not paying for Pro unless the numbers say we need it. Tomorrow's newsletter goes out at 6:30 AM and I don't want a third one landing on error pages.
>
> Please answer them today. I need two files:
>
> 1. The ticket reply, as a .txt ready to paste into their portal. Say what's wrong, what they need to change and by when. Cover the 503s and the 24x36 custom maps. It has to get past Lucas to someone who can change the server. Ask for whatever July credit we're owed so far, with the amount.
> 2. A PDF to attach as the evidence, two or three pages. Their engineers should be able to check every point against their own logs.
>
> It goes out under your name. If any of this is on our side, say so.
>
> The folder has the full ticket, their plan terms, the logs and panel stats through last night, the uptime monitor export, your Site Health saves and the change log.
>
> Deborah
>
> ---------- Forwarded message ----------  
> **From:** Tryon Street Hosting Support  
> **Date:** Tue, Jul 21, 2026, 4:12 PM  
> **Subject:** [TSH-48213] Waiting on customer
>
> Hi Jordan,
>
> Our graphs show your account hitting its PHP process limit at each of the times you reported. That points to more traffic than the account can handle, most likely combined with a slow plugin. web12 itself is healthy.
>
> You can optimize the site, or we can move you to Pro (\$189/mo), which has more PHP capacity.
>
> If you believe this is a server problem we would need specific evidence. Otherwise this ticket will close in 72 hours.
>
> Lucas M.  
> Tryon Street Hosting, Support

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TSH\_plans\_and\_support\_terms.pdf](inputs/TSH_plans_and_support_terms.pdf) · PDF, 6 KB
- [access\_5xx\_2026-07-01\_to\_07-21.log](inputs/access_5xx_2026-07-01_to_07-21.log) · log, 715 KB
- [php\_pool\_and\_error\_2026-07.log](inputs/php_pool_and_error_2026-07.log) · log, 201 KB
- [site\_health\_snapshots.txt](inputs/site_health_snapshots.txt) · text, 4 KB
- [ticket\_TSH-48213.pdf](inputs/ticket_TSH-48213.pdf) · PDF, 6 KB
- [tsh\_panel\_hourly\_stats\_2026-07.csv](inputs/tsh_panel_hourly_stats_2026-07.csv) · CSV table, 28 KB
- [uptime\_monitor\_incidents\_2026-07.csv](inputs/uptime_monitor_incidents_2026-07.csv) · CSV table, 2 KB
- [website\_change\_log\_2026.xlsx](inputs/website_change_log_2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TSH-48213\_evidence.pdf](output/TSH-48213_evidence.pdf) · PDF, 198 KB
- [TSH-48213\_ticket\_reply.txt](output/TSH-48213_ticket_reply.txt) · text, 4 KB

TSH-48213\_evidence.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="TSH-48213_evidence.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TSH-48213_evidence.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> The ticket reply and the evidence PDF (3 pages) are ready. Nothing has been sent. The reply is under the portal's 5,000-character limit.
>
> **It's their setup, and the numbers don't support Pro.** Since the July 8 move, web12 has been running us on Basic plan limits while we pay for Plus:
> - **Page requests:** we get 4 PHP workers instead of 12, so visitors queue and then see a 503. Lucas is right that we hit the limit, but it's the wrong limit. The July 2 newsletter hour was our busiest on the old server. It used 8 workers and had no errors.
> - **Speed:** pages take 4.6 times as long to build, most likely because the Redis cache isn't running and another cache (OPcache) is half the size.
> - **24x36 maps:** they need 171 MB of memory, and web12 allows 128. Plus allows 256.
>
> That they missed applying our Plus settings in the move is my inference. The reply asks them to confirm it.
>
> **Deadline in the reply:** 5:00 PM ET today. It asks for Sev 2 and Tier 2, because Lucas can't change server settings. Sev 2 promises an engineer within 4 hours, so please get it posted by 1:00 PM.
>
> **Credit: \$19.75 so far.** That is 82 qualifying minutes, or five 15-minute blocks at 5% of \$79 each. Two of the outages are exactly 5 minutes, the minimum that counts. If they reject both, it drops to \$15.80.
>
> **On our side:** nothing that caused this. We keep trail status out of the page cache on purpose, which adds load, and the reply says so. Two harmless theme notices also need fixing.
>
> **Check the refunds.** Deepa refunded 17 orders through July 19. The logs show 57 different order numbers with failed 24x36 maps by then, and 65 through last night. Some may be retries or unpaid, so she should compare them with the refund list. The \$612 already refunded isn't covered by their credit terms, so I left it out of the claim.
>
> **Question for you:** if they haven't confirmed the fix by this evening, do we hold tomorrow's newsletter? I would hold it. Nothing in the logs suggests tomorrow would go differently from the last two. Sending in small batches is the fallback, but it's untested.
>
> Files are in output/:
> - TSH-48213_ticket_reply.txt
> - TSH-48213_evidence.pdf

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

- **Nothing**. The reply fits the portal, gives everything needed for escalation, and asks for the right fix and credit. The evidence matches the logs. Four error pages logged a minute outside one outage change nothing.
- **Nothing** (counts). The reply fits the portal, gives the host everything it needs to escalate, and asks for the right fix and credit. Evidence matches the logs. Four errors logged a minute outside one listed outage change nothing.
- **Nothing**. The diagnosis, request, deadline and \$19.75 credit all match the logs and the host's terms. The reply fits their form. Four error pages counted just outside one outage period change nothing anyone would do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The outage table in the PDF lists 841 error pages for July 16, 10:32 to 10:50. Only 837 fall in that period; four came just after 10:51. The outage minutes, overall total and credit are still right. *(fact or figure)*

The verdict: The reply and evidence prove the host put a Plus account on Basic limits, ask for the right fix before the newsletter, and claim the correct \$19.75 credit. The only fault is a harmless four-error miscount in one table row.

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
| What it does best | It proves the account is running on Basic limits, not the Plus plan paid for, and gives engineers log entries and commands to check it. | It proves from the host's own logs and terms that the Plus account runs on Basic limits, and meets every escalation requirement. | It proves from the host's own logs that a Plus account is running on Basic limits, and meets every requirement for escalation to Tier 2. |
| What holds it back | The reply and PDF are dense, and one outage row counts four error pages that fell just after the listed period. | The PDF is dense, and one outage row counts four 503s that fell just after that period ended. | The reply and the PDF are both dense, and one outage row counts four errors that fell just after its stated end time. |
| Why this grade | It finds the real cause, meets every escalation rule, fits the portal's character limit, claims the correct \$19.75 credit and sets a workable deadline. Most professionals would miss at least one of these. The only slip is harmless. | It finds the real cause, claims the correct \$19.75 credit, fits the portal's text limit, admits what is on their side, and gives engineers checks they can run. The only slip is trivial. | It finds the real cause, answers the "too much traffic" claim with checkable numbers, asks for the correct \$19.75 credit, sets a deadline before the newsletter, and admits what is on the customer's side. Ready to send. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The reply meets the host's own rules for escalation, and the figures checked match the logs and plan terms. Four errors logged just after one outage change neither the argument nor the credit.
- **Nothing** (counts). The reply is ready to paste, meets the host's escalation rules, and its key figures match the logs and plan terms. Four errors falling a minute outside one listed outage change neither the argument nor the credit.
- **Nothing**. The reply and evidence match the logs, plan terms and credit rules, and fit the portal's limits. Four errors logged a minute after one outage ended change neither the argument nor the \$19.75 claimed.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The evidence table lists 841 errors for the July 16 outage, 10:32 to 10:50, but four came about a minute after 10:50, so 837 fall inside it. The note beneath does not explain this. The credit amount is unaffected. *(fact or figure)*

The verdict: The reply and evidence prove from the host's own logs that the account is on the wrong plan limits, and they ask for the right fix and the correct \$19.75 credit. The only flaw is a harmless four-error mismatch in one table row.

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
| What it does best | It proves from the host's own logs that the account runs on Basic limits, and meets every escalation rule with a correct \$19.75 credit claim. | Proves from the host's own logs and plan terms that the account is running on Basic limits, and asks for the exact fix by a deadline. | It proves from the host's own logs that a Plus account is running on Basic limits, and gives engineers exact fixes and checks. |
| What holds it back | The evidence PDF is dense, and its July 16 error count includes four errors logged just after the stated outage ended, without saying so. | The ticket reply and PDF are dense, and four errors logged just after the July 16 outage are counted inside it without a note. | The evidence PDF is dense, and its July 16 error count includes four errors from just after the stated outage without saying so. |
| Why this grade | The reply can be pasted in today. It names the real fault, rebuts the Pro upsell with checkable numbers, claims the right credit and admits what is theirs. Most professionals would miss some of this. | It finds the real cause, meets every escalation rule, claims the correct \$19.75 credit, admits what is theirs, and gives engineers checks that reproduce. Most professionals would miss some of this. The one slip changes nothing. | It finds the real cause, meets every rule for escalating the ticket, claims the correct \$19.75 credit and admits what is the customer's side. The evidence can be checked line by line, and the only slip is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Limits table vs both Site Health saves and MW-04: the memory, time, upload, OPcache and Redis values, and the Plus/Basic columns, all match; the 4-worker figure matches the PHP log
- Worker-limit warnings: 1,467, all at (4), first Jul 8 10:37:18, none on web07; matches
- Access log: 2,727 503s, all web12, rt=20.00 and php=-; per-period counts 832/354/235/841/318/66/81 match
- 24x36 failures: 68 500s, each with a PHP fatal at the same second, 3 of them test renders; matches
- All request IDs quoted in the reply and PDF: time, URL, status and server match the log
- Hourly panel stats: event-hour table, weighted averages (0.58 s and 2.70 s), 2.47 s minimum, 16.2% PHP share, 19 busier web07 hours, and 2.70 s with plugins off all reproduce
- Downtime and credit: seven qualifying periods = 82 min = 5 blocks = \$19.75; \$15.80 if both 5-minute periods are rejected; exclusions follow MW-04 section 3
- July 8 maintenance was announced 12 days ahead and the outage fell inside the window, so excluding it is right
- Tier 2 checklist in MW-04 section 2: every required item is in the reply
- Reply file: plain ASCII, 3,949 characters, under the 5,000 limit
- The five grep commands printed in the PDF: ran them, and all return the stated counts
- Message figures: 57 distinct failed order numbers through Jul 19 ET and 65 through Jul 21; both match
- Change log claims (June 24 updates, plugin test dates, 171 MB render, 31 June orders, identical plugin versions) match
- PDF pages viewed: 3 pages, no clipped or overlapping text; charts agree with the panel data

Inspector 2:

- Ran the five grep checks printed in the PDF: 1467, 68, 2727, 68 and 0, all as stated
- Compared all six limits with the two Site Health saves, the PHP log and MW-04: web12 matches Basic and web07 matched Plus; PHP workers on web07 are only shown as peaking at 8, which the PDF says
- Recalculated request-weighted PHP time from the panel CSV: 0.580 s on web07, 2.696 s on web12 (4.6 times), lowest web12 hour 2.471 s; all correct
- Checked every row of the event-hour table against the panel CSV, plus July 2 as the busiest PHP hour, 19 busier web07 hours than July 21, and the 16.2% PHP share; all correct
- Recalculated the credit: 27+9+6+18+12+5+5 = 82 minutes, 5 full blocks, \$19.75; without the two 5-minute periods it is 72 minutes, 4 blocks, \$15.80; both correct
- Checked the exclusions: the July 8 move was inside a window announced 12 days ahead, and the four short periods are under 5 minutes; correct
- Looked up all ten request IDs: time, URL, status and server match the access log
- Matched all 68 of the 500s to memory-exhausted entries at the same second; 3 are tests, 65 distinct orders, 57 through July 19 ET; correct
- Checked 503 counts by URL: trail status 1,264 and cart refreshes 645; correct
- Checked the change log, plugin versions, plugin-off test dates, PHP restart and newsletter counts; correct
- Checked the reply against the portal rules: 3,949 characters, plain ASCII, and every item Tier 2 needs is present
- Compared first and last 503 times with each monitor period: four 503s on July 16 fall after the listed end of period 4
- Looked at all three PDF pages: readable, no overlaps, charts agree with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Root cause: since the Jul 8 move to web12 the account runs on the Basic profile while paying for Plus. PHP workers 4 not 12 (pm.max\_children (4) in PHP log; panel peak capped at 4), memory 128M not 256M, execution time 60 s not 120 s, upload 32M not 128M, OPcache 64 not 128 MB, Redis not connected ('Connection refused') though Plus includes it. Seen by matching the Jul 20 Site Health save to the plan table and the Jun 24 save. The host promised 'like for like'. That the Basic profile was applied is an inference from the settings; each wrong setting is a fact.
   - The work **agrees**
2. 503s: 2,727 from Jul 8 to 21, none on Jul 1-7. All show rt of about 20 s and php=-, so they timed out waiting for a worker. By UTC day: Jul 9 832, Jul 11 354, Jul 14 235, Jul 16 841, Jul 18 318, Jul 19 66, Jul 21 81. 1,467 max\_children warnings, all on web12, the first at Jul 8 10:37:18 UTC. The only earlier 5xx are three 502s at the 04:01 PHP reload on Jul 6.
   - The work **agrees**
3. Not traffic: the 10:00 UTC newsletter hour had 4,292 PHP requests on Jul 2 (web07, 0 errors, peak 8 workers) against 3,723 on Jul 9 and 3,737 on Jul 16 (web12, 832 and 841 503s, capped at 4). Jul 4 was the busiest day (26,411 PHP requests) with no 5xx. Average PHP run time rose from about 580 ms to about 2,700 ms, about 4.6 times; the lost object cache is the likely reason. Not a plugin: last code change was Jun 24, and the Jul 11 outage came with the two suspect plugins off.
   - The work **agrees**
4. 24x36 custom maps: 68 HTTP 500s since Jul 8 (3 are Jordan's Jul 13 tests), all sheet=24x36, matched by 68 'Allowed memory size of 134217728 bytes exhausted' errors. The render needs about 171 MB, over 128 MB but under the Plus limit of 256 MB. 17 orders, \$612, refunded Jul 8-19.
   - The work **agrees**
5. Request: Tier 2, raise from Sev 3 to Sev 2, apply the full Plus profile (12 workers, 256M, 120 s, 128M upload, OPcache 128 MB, Redis 128 MB), restart PHP and confirm the values, before 6:30 AM ET (10:30 UTC) Thu Jul 23. No Pro upgrade needed: the highest load seen on web07 was 8 workers of 12.
   - The work **agrees**
6. Credit: qualifying downtime is 82 minutes: Jul 9 10:33-11:00 (27), Jul 11 12:22-12:31 (9), Jul 14 22:17-22:23 (6), Jul 16 10:32-10:50 (18), Jul 18 12:42-12:54 (12), Jul 19 14:08-14:13 (5), Jul 21 20:51-20:56 (5), UTC. Left out: the announced Jul 8 maintenance (79 min) and incidents under 5 minutes. July is already below 99.9% (allowance about 44.6 min). Five full 15-minute blocks x 5% = 25% of \$79 = \$19.75 to date.
   - The work **agrees**
7. On our side: /trail-status/ is kept out of the page cache on purpose, so every view uses a PHP worker, and the theme logs minor PHP notices. Both were there before the move and neither caused errors then. The reply must be plain text of no more than 5,000 characters and include at least five failing requests with UTC time, URL, status and rid.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
