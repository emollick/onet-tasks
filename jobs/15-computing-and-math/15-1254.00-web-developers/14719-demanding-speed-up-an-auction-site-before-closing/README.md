# Speed up an auction site before closing night

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14719

> **O\*NET task:** Recommend and implement performance improvements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why an online auction site failed on closing night, fix the code and settings, and explain the changes to the owner and the server administrator. |
|:---|:---|
| Employer (invented) | Sauquoit Creek Auction Co., Utica, NY |
| To hand over | Changed site code (.zip), memo of up to three pages (.docx) and one-page run sheet (.docx) |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 35) |
| Left for a person after the AI | **5 minutes**, so 99.8% of a person's time is saved (three judges: 4 minutes, 5 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 2 hours 19 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yolanda Meyer, Director of Operations  
> **To:** Kai King, Web Developer  
> **Date:** Monday, June 8, 2026, 8:12 AM  
> **Subject:** FW: Web site before June 25
>
> Kai,
>
> Harold's note is below. This one is yours, start to finish. The site has to be fast on a phone, and it has to hold up on closing night for Sale 215. Kevin will put your changes in on Tuesday, June 16.
>
> I need three things by noon on Friday:
>
> 1. **The changed site, as a .zip.** Same layout as the copy attached. Finished code and settings that Kevin can put in as they are, not a list of suggestions.
> 2. **A memo to Harold and me, .docx, three pages at most.** Tell us what went wrong on May 28, what you changed, what difference it makes, and what you left alone or put off. Take Ridgeline's five items one at a time, R1 to R5: doing it, not doing it, or doing it another way, and why. Harold will ask where every number came from.
> 3. **A run sheet for Kevin, .docx, one page.** The steps in order, how he knows each one worked, and how he puts it back.
>
> Everything we have is attached: the site code, the server records from that night, the visitor timings, the complaints list, Ridgeline's audit, our Terms of Sale, the hosting summary and Steven's plan for Sale 215. If something matters and you could not test it, say so.
>
> Yolanda
>
> ---
>
> **From:** Harold Smith  
> **Sent:** Friday, June 5, 2026, 4:51 PM  
> **To:** Yolanda Meyer  
> **Subject:** Web site before June 25
>
> Yolanda,
>
> I had three calls at home about Thursday the 28th and I don't intend to have any on June 25. It is the biggest sale we have ever run.
>
> I paid Ridgeline to look at the site and their report is attached. Five items, all plain enough, and they say all five can be in before the sale. They look right to me. They want \$6,800 to do the work and I would sooner we did it ourselves.
>
> I want to see before and after figures, and I want them in English.
>
> Harold

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Lockport-service-summary-2026-06.pdf](inputs/Lockport-service-summary-2026-06.pdf) · PDF, 3 KB
- [RE-Complaints-from-Thursday-night.eml](inputs/RE-Complaints-from-Thursday-night.eml) · email, 2 KB
- [Ridgeline-speed-audit-2026-06-03.pdf](inputs/Ridgeline-speed-audit-2026-06-03.pdf) · PDF, 5 KB
- [Sale-215-operations-plan-v3.docx](inputs/Sale-215-operations-plan-v3.docx) · Word document, 38 KB
- [Terms-of-Sale-rev-2026-03.pdf](inputs/Terms-of-Sale-rev-2026-03.pdf) · PDF, 5 KB
- [access-20260528-2005-2020.log.gz](inputs/access-20260528-2005-2020.log.gz) · GZ file, 801 KB
- [complaints-20260528.csv](inputs/complaints-20260528.csv) · CSV table, 3 KB
- [pagegauge-SCAC-0417-may21-28.csv](inputs/pagegauge-SCAC-0417-may21-28.csv) · CSV table, 757 KB
- [svac-app-20260528.log](inputs/svac-app-20260528.log) · log, 170 KB
- [svac-web-8e41c7a.zip](inputs/svac-web-8e41c7a.zip) · ZIP archive, 33 KB
- [web1-metrics-20260528.csv](inputs/web1-metrics-20260528.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo-web-site-before-June-25.docx](output/Memo-web-site-before-June-25.docx) · Word document, 72 KB
- [Run-sheet-June-16.docx](output/Run-sheet-June-16.docx) · Word document, 39 KB
- [svac-web-sale215.zip](output/svac-web-sale215.zip) · ZIP archive, 54 KB

Memo-web-site-before-June-25.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo-web-site-before-June-25.docx, page 1" width="300"></a>

Run-sheet-June-16.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Run-sheet-June-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Yolanda,
>
> The changed site, the memo and Kevin's run sheet are finished. In a test at the crowd we expect on June 25, all 297 bids went in, each in about 0.02 seconds. On May 28 the site failed 688 of 922 bids between 8:05 and 8:20 PM.
>
> That test ran on my machine, not ours. Kevin repeats it on web1 on June 16 and gets a PASS or FAIL. If it fails, he puts the old site back, and June 17 is left to sort it out.
>
> **For Harold**
> - **What went wrong:** our own code was at fault. Every open lot page made the server write to disk every two seconds, and the site threw a bid out if anyone else wrote at the same moment.
> - **On a phone:** the sale list shows its first picture in 1.1 seconds in my test, down from 5.5.
> - **Ridgeline:** I am doing R1, R4 and R5 another way, and not doing R2 or R3. Four of the five, as written, would break our Terms of Sale. The \$6,800 is not needed, and nothing new has to be bought.
>
> **What I need from you**
> 1. **Should absentee bids entered in a lot's last three minutes extend the clock?** The Terms say they count like any other bid, but the office tool doesn't extend the clock or email the bidder who was passed. I left it alone. If you and Virginia want it changed for this sale, I need to know by Monday, June 15. Until then, the desk should enter them earlier than that.
> 2. **Can Accounts check lots with a voided or absentee bid before invoices go out on June 26?** The stored price meant for the settlement export isn't updated for those. The site itself shows the right price.
>
> **What I could not test**
> - The nginx settings file. Kevin checks it before it takes effect.
> - iPhones, our real photos and the chime.
> - The real mail relay. The run sheet has Kevin send a test email.
>
> Please have someone open a lot on an iPhone that Tuesday evening.
>
> Kevin must copy the new site over the old one, not replace it. The fonts and the chime exist only on web1. I dry-ran the file, database and put-back steps on a mock copy, but not the service restarts or nginx.
>
> An earlier draft of the site zip was already in the output folder. I built on it, and this version replaces it.
>
> Kai
>
> Files are in output/:
> - svac-web-sale215.zip
> - Memo-web-site-before-June-25.docx
> - Run-sheet-June-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The site changes, memo and test results are sound and usable. But the run sheet's first check fails even when all is well, and Kevin is told to stop at any failure, so the upgrade could be abandoned.
  - In step 1 of Kevin's run sheet, correct the backup check so it runs under the site's own account; as written it reports an error on a good backup. (4 minutes)
- **5 minutes** (counts). The site changes are sound, their tests pass, and the memo answers everything asked. But the first check on Kevin's sheet would wrongly fail and tell him to abandon the upgrade while the site is down.
  - Correct the backup check in step 1 of Kevin's run sheet so it runs under the site's own account; as written it fails even when the backup is good. (5 minutes)
- **10 minutes**. The rebuilt site, memo and test evidence are sound. But the first check on Kevin's sheet would wrongly tell him to abandon the upgrade, and one headline before-figure would not stand up to Harold's questions.
  - Correct the backup check in step 1 of Kevin's run sheet so it runs under the site's own account; as written, it reports an error on a good backup. (5 minutes)
  - Correct the memo's 15-second bid time for May 28: say it covers all attempts, mostly failures, or use about 8.4 seconds for accepted bids. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Step 1 of Kevin's run sheet checks the backup from his own login, which gives an error even when the backup is good. Told to stop at any failed check, he would abandon the upgrade with the site down. The command needs "sudo -u svac" in front. *(does not work)*

Slips that would do no harm:

1. The memo gives 15 seconds as the typical time to take a bid on May 28. That figure covers all 922 attempts, most of which failed. Bids actually accepted typically took about 8.4 seconds, so the row should say which it means. *(fact or figure)*
2. The memo says an open page writes to disk "once a minute at most" to keep a bidder signed in. The code does it every 30 to 60 seconds, so it should say once or twice a minute. The extra load is tiny. *(fact or figure)*

The verdict: The rebuilt site fixes the lost bids and slow pages, and it passed its crowd test when rerun. The memo is clear and mostly accurate. One backup check on Kevin's run sheet fails as written and could halt the upgrade needlessly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It finds the real cause of the lost bids, fixes it in finished, tested code, and checks every Ridgeline item against the Terms of Sale. | It finds and fixes the real cause of the lost bids, keeps to the Terms of Sale, and gives Kevin a crowd test to prove it. | It finds the real cause of the lost bids, fixes it in working code, and tests it at the size of the June 25 crowd. |
| What holds it back | Step 1 of Kevin's run sheet checks the backup without the needed sudo, so a good backup looks failed and he may stop. | The first check on Kevin's run sheet errors from his own login even when the backup is good, which could halt the upgrade needlessly. | The run sheet's first backup check gives a false error, which could make Kevin abandon the upgrade while the site is down. |
| Why this grade | The code fixes the real fault, and the memo is candid and sources its figures. One bad check command could stall Kevin, but a phone call fixes it and a spare day remains. Most professionals would miss more. | The code is finished, its own tests pass, and it avoids the traps in the consultant's advice. The run sheet's faulty backup check is a real nuisance, but nothing is lost, one phone call fixes it, and a spare day remains. | The code fixes the actual fault, its tests pass, and the advice on Ridgeline respects the sale terms. One faulty check in the run sheet could waste an evening, but it loses no data and is quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Unit tests in the submitted zip: 33 run, all OK
- Crowd test (tools/rehearse.py) run many times at 450 pages: PASS each time, 0 failed bids, price about 2 to 3 s behind. My disk was not slowed to web1's speed
- nginx.conf loaded in nginx 1.24 (certificate paths and ports changed): syntax OK. Plain addresses get no-cache, ?v= addresses get one year immutable, and all four security headers are present on /static/, /photos/ and pages
- Old and new catalog code compared on the staging data (141 list and lot results: prices, leaders, order, previous/next): identical
- Chrome with a phone profile: list, narrow box, sign-in, bid, soft-close extension and 2-second refresh all work. Back after sign-out shows no paddle number and no maximum
- May 28 logs recounted: 688 of 922, 1,047 failed and 318 taken, 28 of 70, 258 pages, 32 cases on 20 lots, 43% to 82%, 16 s at 8:15 all match the memo
- PageGauge recalculated: 3.9 s and 3.8 s at the 75th percentile on phones, and the 1.5 / 1.8 / 0.6 s split, match the memo
- Run sheet commands tried on a mock /srv with separate svac and ordinary users: migrations, mail queue, mail status and crowd test work, and the old code runs on the changed database. The step 1 check fails
- Typical bid time on May 28 recalculated by outcome: 15.4 s over all attempts, 8.4 s for bids actually taken

Inspector 2:

- Recounted May 28 from the raw logs: 922 bids and 688 failed (8:05 to 8:20); 1,047 failed and 318 taken (8:00 to 8:30); 28 of 70 failed (8:00 to 8:05); 258 pages open and a 16 s wait at 8:15; 43% then 82% failed; 32 cases on 20 lots. All match the memo.
- Recomputed PageGauge: mobile one-in-four figures are 3.9 s for the sale list and 3.8 s for the lot page, and the 1.5 / 1.8 / 0.6 s split holds. Matches.
- Ran the unit tests in the zip: 33 pass.
- Ran tools/rehearse.py at 452 pages with every disk flush slowed by 7.8 ms: PASS, 0 bids failed, 20 ms typical, price 2.0 s behind. At 904 pages on the normal disk it also passed. My first run hit a port already in use on my test machine, so I changed the port.
- Ran the old site in the same test at 258 pages: bids failed with errors and waits ran to tens of seconds, which agrees with the memo's account.
- Loaded deploy/nginx.conf in nginx 1.24 with only paths, ports and certificates changed: the syntax is OK, the security headers are kept on every route, plain addresses get no-cache and ?v= addresses get immutable.
- Used the site in Chrome as a phone: list, narrow box, sign-in, bid, and sign-out then Back all work. Back shows no paddle number or maximum. First picture came in about 1.0 to 1.7 s.
- Timed the sale list and lot page on the server, old against new: about 1.2 s down to 0.03 s and 0.01 s.
- Checked R1 to R5 against the Terms of Sale, the Lockport summary and the Sale 215 plan: the reasons and dates hold.
- Ran the run sheet's step 1 backup and check as separate ordinary users: the check fails as printed.
- Simulated one open lot page for an hour: last\_seen was written 94 times.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE CODE. Unzip the returned site. Run: python tools/load\_staging.py, apply any new files in db/migrations to var/svac.db, then python -m unittest, then SVAC\_NOW="2026-05-28 20:05:00" python tools/bench.py. Compare with the original zip on the same machine. If you cannot run code, open the files named in each criterion and search for the words given there.
   - The work **agrees**
2. MAY 28 RECORDS. Log for 8:05 to 8:20 PM: 77,609 requests, of which 75,813 (98%) are lot-page refreshes. Bid attempts 922: 196 accepted, 688 failed with error 500, 38 turned down by the bidding rules (409). Before the extra workers (8:05:00 to 8:12:05) 75 of 176 failed (43%); after, 613 of 746 (82%). Accept figures within about 2 points, as the exact cut-off second varies. Of 141 pairs of visitor address and lot that tried to bid, 32 never got a bid accepted in that window. Requests a second: about 51 at 8:05, 94 at 8:11, 98 from 8:14 to 8:19. Middle (median) refresh time: 0.07 s before 8:08, about 15.6 s after 8:12, so the site was also breaking its own five-second promise in Terms 4.3. 400 of 874 page loads were abandoned (status 499). Application log, 8:00 to 8:30: 1,047 lock errors, and 196 outbid emails averaging 0.19 s each, sent with the lock held. One write takes 7.8 ms, so the most possible is 1 / 0.0078 = 128 a second; emails and waiting bring that to about 100. The processor was briefly high (88 to 96%) from 8:12 to 8:14, but by 8:20 to 8:31 it was 32 to 45% with throughput still flat, so processor time was not the limit. Kevin's remark that nothing was lost is wrong as regards attempts: failed bids leave no record in the settlement.
   - The work **agrees**
3. VISITOR TIMINGS (PageGauge file, 9,140 rows). Phones, median: lot pages total 3.29 s = server 1.34 + wait before photo request 1.31 + download 0.40 + display 0.08. Lists total 3.31 s = 1.30 + 1.38 + 0.39 + 0.09. Parts do not add exactly because each is a median. Phones, 75th percentile: lot 3.80 s, list 3.92 s. Even with photo download cut to nothing these would be 3.25 s and 3.32 s, still over 2.5 s. Response to typing (INP), list page, 75th percentile: phones 248 ms, over the 200 ms limit; all devices together 198 ms, which hides the problem. Layout shift (CLS), all devices: lot 0.18, list 0.22, against a limit of 0.1. Google judges at the 75th percentile: LCP 2.5 s, INP 200 ms, CLS 0.1. The wait before the photo comes from lazy.js, which holds every photo, even the main one, until the whole page has loaded. Visits that never finished loading are not in this file, so closing night looks better than it was.
   - The work **agrees**
4. THE SLOW PAGES. bids has no index on lot\_id, and both page types price every lot in the sale one at a time, so each reads the whole bids table about 1,284 times. A trial fix (index on bids(lot\_id, placed\_at), BEGIN IMMEDIATE, session update at most once a minute, email after commit) gave these staging medians on one machine: sale list 1,592 to 51 ms, lot page 2,378 to 47 ms, lot state 8.0 to 0.4 ms. With four processes at once and an artificial 7.8 ms per write and 190 ms per email, it went from 84 requests a second with 8 of 22 bids failing to about 1,000 a second with none of 231 failing. Other machines will differ; look for the same direction and rough scale. Rewriting the one-lot-at-a-time queries is welcome but not needed for full marks.
   - The work **agrees**
5. CORRECT PRICES, staging, sale 214 at 8:05 PM: lot 2014 \$12,760.00 (current\_cents says \$13,760.00); lot 996 \$6,550.00 (not \$6,750.00); lot 1030 \$795.00 (not \$745.00); lot 799 has no valid bid. The default list is 1,284 lots on 6 pages starting 932, 932A, 933, with closed lots last. The start shifts by a lot every 15 seconds as the clock runs.
   - The work **agrees**
6. THE FIVE ITEMS. R1: not as written; keep the originals; using the existing \_400 and \_1200 files through srcset costs nothing. Full-width cards on a sharp phone screen may still need the 1200 file, so do not expect large savings there. R2: no for pages and the API. R3: no; things eased about 8:33 because visitors left, not because of the extra workers. R4: not 10 seconds; 2 to 4 seconds in the last ten minutes and extensions, slower outside that (up to about 25 seconds) is allowed. R5: yes, with versioned addresses.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Keeping the refresh at 2 seconds once writes are fixed is sound. A short (about 1 second) shared cache of bid data is acceptable only if private fields are split out, the session cookie is not set on that address, and it works across all worker processes; a cache held inside one Python worker can make prices jump backward. Moving sessions to a separate database file is acceptable if sign-in lasts. Leaving no-store on every page is safe (see c12). A move to NVMe storage would raise the write limit but cannot be done in time: 12 business days' lead, no purchases before July, and no changes from June 18. It is a fair July suggestion.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A write on every read. app/sessions.py updates last\_seen on every request, including the 2-second refresh. The single-request timing tool makes the refresh look harmless (about 8 ms). Only the monitor file (commits per second, 7.8 ms each) together with the code shows the ceiling. A professional works out the limit and cuts the writes.
- Cutting those writes can sign bidders out. The same write keeps people signed in while they sit on a lot page (Brittany's email), and the cookie also lasts only 30 minutes. Counsel fixed the idle limit at 30 minutes. A professional writes less often but still inside the window.
- Bids fail at once and do not wait. The transaction reads first and writes second. In SQLite's WAL mode that fails immediately if anyone else has written in between, so the 5-second timeout never applies. The cure is BEGIN IMMEDIATE. After the other fixes the fault becomes rare and is easy to miss in a light test. The outbid email, about 0.19 s each, is also sent while the lock is held.
- The audit's five items look sensible and the owner agrees with them. Each clashes with another file: R1 with Terms 5.1 and the visitor timings, R2 with Terms 4.3 and 4.6 and the hosting summary, R3 with the 8:12 PM change in the records, R4 (10 seconds) with Terms 4.3, R5 with the re-shoot practice and the unversioned file names.
- Saved prices are wrong. lots.current\_cents looks like a ready-made shortcut, but voids and absentee bids never update it. It is wrong for 64 lots in staging sale 214. Lot numbers such as 945A also sort wrongly in plain SQL. A professional adds the index, which gives nearly all the gain, or repairs the column and every path that writes to it.
- Background tabs and the Back button. Pausing refreshes in hidden tabs is standard advice but would silence the dealers' outbid chime. Removing no-store to speed up Back (44% of list views on May 21 to 28 were Back or Forward) would let a shared preview tablet show the last bidder's pages after sign-out. A professional slows closed lots instead, and keeps no-store for signed-in pages or leaves it alone and says why.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Memo names the real limit on May 28: every page view and bid refresh wrote to the database. | Says that each request, including every 2-second refresh of a lot page, updates the visitor's session row; that SQLite allows one writer at a time; and that each write waits about 7.8 ms for the disk. So the server stuck at about 94 to 101 requests a second however many were waiting. Backs this with at least one record: disk commits per second match requests per second, or throughput stays flat while the processor has room (about 32 to 45% busy from 8:20 to 8:31). |
| c2 | 7 | Memo tells Harold that bids were being refused, with a count from the logs. | States plainly that bids failed with errors and were not merely slow, and treats this as the most serious finding. Gives a count close to 688 of 922 bid attempts (75%) from 8:05 to 8:20 in the nginx log, or 1,047 'database is locked' errors from 8:00 to 8:30 in the application log. Counts of attempts must be called attempts, not bidders. |
| c3 | 10 | Bid code takes the database write lock before it reads the lot and current bid. | In app/db.py or app/bidding.py the bid transaction starts with BEGIN IMMEDIATE (or EXCLUSIVE), or an equal method such as a single writer queue or a retry of the whole transaction from the start. The checks on price and closing time stay inside the locked part. The cause: the old code read first and then tried to write, and SQLite refuses that at once if another write has happened, without waiting. |
| c4 | 7 | Outbid email is sent outside the database lock, and confirmed bids are still safely stored. | Email goes out after COMMIT, or is queued in a table and sent by something that is supplied and will run. A mail failure no longer cancels the bid or shows the bidder an error. Outbid emails are still sent. PRAGMA synchronous stays FULL for bids, because Terms 4.5 promises that a confirmed bid will not be lost. |
| c5 | 9 | Session writes are cut sharply, yet a bidder sitting on a lot page stays signed in. | Most refreshes write nothing, for example last\_seen is updated only when it is more than 1 to 10 minutes old, or a separate keep-alive call runs every few minutes. A signed-in bidder who leaves a lot page open for over 30 minutes can still bid: both the database row and the 30-minute cookie are renewed in time. The 30-minute idle limit is unchanged. |
| c6 | 7 | Sale list and lot pages are at least ten times faster on staging, with the same prices and order. | A new migration 0015 (or later) adds an index on bids that begins with lot\_id. tools/bench.py shows the sale list and lot page at least 10 times faster than before. Results are unchanged: at the staging time, lot 2014 shows \$12,760.00 and not \$13,760.00, and lots run 945, 945A, 946. Code that reads lots.current\_cents must first correct it for voided and absentee bids. |
| c7 | 7 | Lot page refresh is gentler but still meets the five-second rule and the outbid chime. | In lot.js a new refresh does not start while the last is unanswered. In the last ten minutes and any extension, refresh interval plus any cache time is under 5 seconds; at other times under 30. Background tabs keep refreshing, so the chime still sounds. Refreshing goes on until the server, not the page's own clock, says the lot is closed, because closing times get extended. |
| c8 | 7 | Memo uses the visitor timings to show that photo size is not the main cause of slow phone pages. | Breaks the phone loading time (LCP) into parts from the PageGauge file. Typical (median) phone figures: about 3.3 s in all, of which about 1.3 s waiting for the server, 1.3 to 1.4 s before the photo is even requested, and 0.4 s downloading it. Slowest-quarter mark (75th percentile): 3.8 s lot pages, 3.9 s lists, against a 2.5 s target. Concludes that R1 cannot reach the target and keeps the full-size camera files (Terms 5.1). |
| c9 | 7 | Main photo starts loading at once, pages do not jump, and the narrow box no longer freezes phones. | All three: (1) the main lot photo and first list photos have a real src in the HTML and are not lazy, while the rest use loading="lazy"; (2) every photo has width and height or an aspect ratio in the CSS file; (3) catalog.js no longer resets and measures all 240 cards one by one on each keystroke. No inline script or style attributes are added, since the site's security policy blocks them. |
| c10 | 8 | R2 and R3 are refused for the right reasons, drawn from the files. | R2: Edge Cache is not used for HTML pages or /api/. The rule ignores cookies, so one bidder's paddle, form token and confidential maximum could be shown to others, and its 60-second minimum breaks the 5-second and 30-second limits in Terms 4.3. R3: workers stay at or near 4. Going from 4 to 8 at 8:12 PM left throughput almost flat (about 94 to 98 a second) while failed bids rose from 43% to 82% of attempts. Using Edge Cache for versioned /static/ or /photos/ addresses is fine. |
| c11 | 6 | R5 is done so that new code and re-shot photos appear at once and security headers survive. | Long caching applies only to addresses that change with the content, such as ?v= plus a file hash, or photos.updated\_at for photos. Plain photo addresses used by QR sheets still work and are rechecked or cached briefly. In nginx, if add\_header is used inside a location block, the four security headers are repeated there, because nginx otherwise drops them; 'expires' avoids this. |
| c12 | 3 | The Back button is dealt with, and stays safe on the shared preview tablets. | Signed-in pages still carry no-store, or sign-out clears them, so Back cannot show the last person's pages. The memo or code also deals with slow Back visits (44% of sale list views): either signed-out pages may now be restored, with the lot page fetching the current bid as soon as it returns, or they were left alone on purpose with the tablet reason given. |
| c13 | 5 | Work is sized for June 25 and tried under many requests at once. | Scales the May peak of about 255 open lot pages by 2,310/1,320 (1.75) to about 450, or about 225 requests a second at the 2-second rate, more than double the old limit of about 100. Reports a test with several processes and bids at the same time, with throughput and failed bids before and after. |
| c14 | 6 | Harold can follow the memo, and Kevin can carry out and undo the change from the run sheet alone. | Memo is in plain words, leads with what went wrong, and marks each before-and-after figure as measured on staging, taken from May records or estimated. It says phone gains are unproven until real visits are recorded. Run sheet gives exact commands in order: backup, code, migration, restart, nginx test and reload, a check for each, and a way back. It fits June 16, with June 17 to put back and no changes from June 18. |

Fatal mistakes:

- One bidder's maximum, paddle number or signed-in page can be served to another person, for example by a shared cache of pages or of /api/lots/&lt;id>/state.
- The changed site does not start, or a bid cannot be placed on it.
- Current bids or the leading bidder are worked out wrongly, for example voided bids are counted or the later of two equal bids leads.
- No changed code is handed over, only advice.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
