# Find and fix a port booking site's morning outages

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14732

> **O\*NET task:** Determine sources of Web page or server problems, and take action to correct such problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Diagnose why a port terminal's truck booking site fails every morning, then supply corrected server settings, a run sheet, a memo and a void list. |
|:---|:---|
| Employer (invented) | Hobcaw Marine Terminals, Charleston, SC |
| To hand over | Word memo of up to three pages, zip of corrected config files, Word run sheet, and Excel list of appointments to void |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **35 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 35 minutes, 35 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Warren, Director of Digital Services  
> **To:** Web Administration  
> **Date:** Tuesday, September 22, 2026, 7:48 AM  
> **Subject:** FW: GatePass at 6am, Slipway's proposal  
> **Attachments:** 12 files
>
> I'm giving this to you. GatePass has fallen over at six every working morning since the new release. We've changed things three times and nobody has told me what is actually wrong. The config and logs Andre pulled are attached. The server logs cover 05:30 to 07:00 on three Thursdays: September 3, 10 and 17.
>
> By end of day Wednesday I need four things:
>
> 1. **A memo to me and Linda Munoz (Word, three pages at most).** Say what is causing each thing customers and the gate are complaining about, how you know, and yes or no on Slipway's proposal below. Linda is not technical.
> 2. **The corrected config files (zip).** Use the same folders as the snapshot and send only the files you changed. They go straight onto the servers.
> 3. **A run sheet for Andre (Word).** He has the window on Thursday, 02:00 to 02:45, and he'll be on his own. Include what to check and when to back out.
> 4. **A list for Cheryl Fox (Excel).** She needs every double booking GatePass made in the Thursday the 17th log, and which appointment number her people should void. Those slots are for this Thursday, so it has to be right.
>
> Slipway won't touch the application before 7.3, so work with what we can set ourselves.
>
> Tammy Warren  
> Hobcaw Marine Terminals, Charleston, SC
>
> ---
>
> **From:** Christian Foster, Applications Manager  
> **To:** Tammy Warren  
> **Cc:** Cheryl Fox, Andre Payne, Astrid Petrov  
> **Date:** Monday, September 21, 2026, 4:52 PM  
> **Subject:** GatePass at 6am, Slipway's proposal
>
> Tammy,
>
> Slipway's engineers say we've outgrown the setup. They propose:
>
> - a fourth web node
> - DB_POOL_MAX from 20 to 30
> - max_connections on db01 from 200 to 500
> - the load balancer's server timeout from 20 to 120 seconds
>
> It's \$41,760 a year, and the price holds until Friday.
>
> Astrid looked at the 499s in the web logs and thinks some of this is drivers' phones dropping off the network. Slipway agrees that wouldn't help.
>
> Separately, Cheryl's people keep finding double bookings, and customers say they have to sign in twice. Slipway hasn't seen either one anywhere else.
>
> I'd like to say yes this week. Okay with you?
>
> Christian

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GatePass\_7.2\_Administrator\_Guide.pdf](inputs/GatePass_7.2_Administrator_Guide.pdf) · PDF, 14 KB
- [RE\_db01\_connections.eml](inputs/RE_db01_connections.eml) · email, 2 KB
- [appointments\_created\_17sep.csv](inputs/appointments_created_17sep.csv) · CSV table, 40 KB
- [change\_register\_aug-sep.xlsx](inputs/change_register_aug-sep.xlsx) · Excel workbook, 8 KB
- [db01\_postgresql.log.gz](inputs/db01_postgresql.log.gz) · GZ file, 115 KB
- [gatepass\_app.log.gz](inputs/gatepass_app.log.gz) · GZ file, 72 KB
- [gatepass\_config\_snapshot\_2026-09-21.zip](inputs/gatepass_config_snapshot_2026-09-21.zip) · ZIP archive, 7 KB
- [lb01\_haproxy.log.gz](inputs/lb01_haproxy.log.gz) · GZ file, 673 KB
- [response\_headers.txt](inputs/response_headers.txt) · text, 3 KB
- [service\_desk\_gatepass\_sep.csv](inputs/service_desk_gatepass_sep.csv) · CSV table, 10 KB
- [web\_nginx\_access.log.gz](inputs/web_nginx_access.log.gz) · GZ file, 554 KB
- [web\_nginx\_error.log](inputs/web_nginx_error.log) · log, 226 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0041274\_run\_sheet.docx](output/CHG0041274_run_sheet.docx) · Word document, 44 KB
- [GatePass\_6am\_memo.docx](output/GatePass_6am_memo.docx) · Word document, 40 KB
- [gatepass\_config\_CHG0041274.zip](output/gatepass_config_CHG0041274.zip) · ZIP archive, 7 KB
- [GatePass\_double\_bookings\_Sept17.xlsx](output/GatePass_double_bookings_Sept17.xlsx) · Excel workbook, 18 KB

CHG0041274\_run\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG0041274_run_sheet.docx, page 1" width="420"></a>

GatePass\_6am\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GatePass_6am_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tammy,
>
> I've finished the memo, the corrected config files, Andre's run sheet and Cheryl's list. **My answer on Slipway is no.** We haven't outgrown the setup, and our own settings can fix this at no cost.
>
> **What is wrong**
> - **6 a.m. outage:** release 7.2 stopped our web servers sharing the slot board, so every refresh goes to the database and swamps it.
> - **Kiosks:** the September 15 change let GatePass take every free database connection.
> - **Double bookings:** since September 11 the load balancer has been resending slow or failed bookings. GatePass also saves some bookings after telling the customer they failed.
> - **Signing in twice:** the clock on web03, the server added on September 15, is 94 seconds fast.
> - **Drivers' phones:** these are not the cause. The 499s are our own load balancer hanging up at 20 seconds.
>
> **Needed on Wednesday**
> - **Cheryl, before 18:00:** there are 33 appointments to void, from 29 double bookings. GatePass closes cancellations for Thursday at 18:00. Her people should check both numbers first, because the statuses date from Monday.
> - **Cheryl, calls to make:** another 15 customers were told their booking failed, but it was saved. They may not know they have a slot.
> - **Andre, in working hours:** the run sheet has five checks to do before the window. The main one is testing the load balancer file, because I had no HAProxy here. I tested the web server file against a stand-in for GatePass, not the real application.
> - **Andre, deploy job:** I assumed it can place files without reloading anything. He needs to confirm that.
>
> **Still open**
> - Wednesday's 6 a.m. will still be bad. Thursday's is the first real test.
> - The peak freeze starts at 03:00 Thursday. After that, anything except backing out needs Linda's approval.
> - Bookings made on other mornings have the same problem, including slots from Friday the 25th on. Send me the logs and appointment exports for September 18 to 23 and I'll make the same list.
> - Fifteen bookings for the 24th were made between 05:34 and 05:49 on the 17th, before the 06:00 release. I can't explain that from the logs, and these fixes don't address it.
>
> Files are in output/:
> - GatePass_6am_memo.docx
> - gatepass_config_CHG0041274.zip
> - CHG0041274_run_sheet.docx
> - GatePass_double_bookings_Sept17.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The diagnosis, settings, void list and Slipway answer hold up. The memo's table gives both causes of double bookings correctly. The remaining slips in wording and counts would not change what anyone decides or does.
- **Nothing** (the middle answer). The decision, settings, run sheet and void list are sound and can be used now. The faults are a loose summary line that the memo's table corrects, a low estimate, a miscount and a thin fallback warning. None changes what anyone does.
- **Nothing**. The diagnosis, settings, void list and run sheet are sound and answer all four requests. The known slips, in a summary sentence, an estimate, a log count and a back-out note, change no decision or action.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Reword the memo's summary and its Slipway paragraph to say 23 of 36 double bookings came from GatePass saving after an error, before our changes, and report that to Slipway. (15 minutes)
  - Make the back-out keep the two connection-timing settings that stop the 502 errors on every web server, then correct the expected result and the warning to Tammy. (20 minutes)
- **35 minutes** (counts)
  - Rewrite the memo's summary and Slipway paragraph: most double bookings came from GatePass saving after an error, starting with the release; report that to Slipway alongside the slot board fault. (15 minutes)
  - Change the back-out steps to keep the longer connection settings that prevent 502 errors on all three web servers, then correct the expected result and Tammy's warning to match. (20 minutes)
- **45 minutes**
  - Rewrite the memo's summary and its Slipway paragraph to say 23 of 36 double bookings came from GatePass saving after an error, and report that to Slipway. (20 minutes)
  - Make the back-out steps keep the new longer connection settings on every web server, with a check, then correct the promised result and what Tammy is told. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo's summary blames double bookings on changes made after the release, and tells Slipway's side it was all local settings. Most (23 of 36) came from GatePass saving bookings after customers saw an error, which was happening before those changes. *(reasoning or advice)*
2. The full back-out removes the fix for the occasional "502" booking errors but keeps the load balancer from hiding them. Customers would see them again all day, yet the sheet promises Wednesday night's behaviour and warns Tammy only about 6 a.m. *(missing)*

Slips that would do no harm:

1. The memo predicts about 135 slot board lookups a minute on Thursday, a quarter of database capacity. That is the old two-server peak. Three servers would give roughly 185 to 230, over a third. There is still ample room. *(fact or figure)*
2. The run sheet says the load balancer logged "no server available" 10 times on September 17. The log shows 14. Thursday's target is still none, so the check works. *(fact or figure)*

The verdict: The diagnosis, corrected settings, refusal of Slipway's offer and void list all hold up against the logs. The memo's summary misplaces the main cause of the double bookings, and the back-out plan does not warn that booking errors would return.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It traces every complaint to a proven cause and turns that into safe config fixes and a void list Cheryl can act on. | It finds the true cause of every complaint and fixes each safely, including stopping one user's session leaking through the shared slot board. | It traces every complaint to its own cause with log evidence, then fixes each safely, including keeping user sessions out of the shared slot board. |
| What holds it back | The memo's summary blames double bookings only on later local changes, and the back-out would bring visible 502 errors back without warning. | The full back-out would bring occasional booking errors back all day, and the run sheet does not warn Andre or Tammy. | The memo's summary blames double bookings on later local changes, and the back-out plan fails to warn that 502 booking errors would return. |
| Why this grade | All four items are ready to use. The fixes address real causes and avoid leaking customer sessions, and the void list separates true duplicates from genuine bookings. The summary and back-out errors are real but limited. | The diagnosis, settings and void list hold up, and Andre could follow the run sheet alone. The memo's summary misassigns blame for most double bookings, and the back-out has a gap, but neither spoils Thursday's fix. | All four items are ready to use: correct fixes, a careful run sheet and a reliable void list. The errors sit in one summary sentence and a fallback plan, and don't affect the main fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Sept 17 double bookings from the app log, HAProxy log, nginx log and appointment export: 36 groups, 29 still needing a void, 33 numbers to void. Every row matches the workbook.
- Checked each KEEP number against the server that returned the 201. All are right, including the one case (OWPU7312713) where the customer was given neither number and the sheet says so.
- Checked the 7 groups where the customer already cancelled one, the 'Leave alone' groups and the 15 'Customer may not know' bookings. All match the logs and the export.
- Recalculated the memo figures: 77% failed, 76% shared, 1,540 a minute, 231 499s at 20.000 s, 26 kiosk refusals, 96 saved after an error, 38 of 38 sign-ins refused, 145 free connections, 480 for Slipway's plan. All hold.
- Ran nginx 1.24 with the submitted gatepass.conf and a stand-in app. The syntax is valid, the second board request is a HIT, Set-Cookie is removed from the board, and /api/slots/held is never cached and keeps its cookie.
- Ran HAProxy 2.8 with the submitted haproxy.cfg. 'Configuration file is valid', health checks come up, and the run sheet's drain, ready and st commands behave as described.
- Compared the zip with the snapshot. Only changed files are included, the placeholders are intact, and the CHG0041274 counts in the run sheet (3, 2, 1) are right.
- Checked the run sheet timings, freeze rules, reload limits, back-out steps and log commands against the guide, change register and log formats. They are workable.
- Replayed the Sept 3 and Sept 17 slot board requests through a 10-second cache on one, two and three servers. The memo's 135 a minute is the two-server result.
- Counted 'no server available' lines in the HAProxy log for Sept 17: 14, not 10.
- Looked at sample page images of the memo, run sheet and workbook. All were readable, with nothing overlapping.

Inspector 2:

- Rebuilt the September 17 double bookings by joining app log, HAProxy log, nginx log and the appointment export on request ID: 36 groups, 29 still needing voids, 33 numbers. All match the workbook.
- Checked every KEEP number against the 201 answer the customer received, including same-server resends. All are right; the one case where no number was given is flagged correctly.
- Checked the 7 already-cancelled cases, the 'Leave alone' sheet and the 15 'Customer may not know' rows against the export and logs. All correct.
- Recomputed the memo figures: 92 sign-in addresses, 5,422 requests with 0 failures on Sept 3, 77% failed on Sept 17, 76% shared copies, 26 kiosk refusals, 96 bookings saved after an error on Sept 10, 38 refused sign-ins, 231 499s at 20.000 s, 94 s clock error, 145 free connections. All hold.
- The 1,540 a minute peak holds once web03's clock is corrected by 94 s (I get 1,542).
- Ran nginx -t on the new gatepass.conf and sent requests through it to a stand-in: the board gives MISS then HIT with different timestamps, gzip and plain copies stay apart, no Set-Cookie on the board, and /api/slots/held is not cached. Passed.
- Diffed all config files against the snapshot: only intended lines changed, placeholders kept, pool arithmetic (120, or 130 during a reload) is right, and keep-alive is above nginx's 60 s.
- Read haproxy.cfg by eye (HAProxy not available here): the retry and health check changes are valid for 2.8.
- Checked run sheet commands, grep counts, timings and dates against the configs, the guide and the change register. Sound apart from the items listed.
- Simulated the new cache with real request times: one server about 85 to 117 lookups a minute at peak, three servers about 187 to 230.
- Looked at the memo and run sheet page images and two of the six workbook page images: readable, and the memo is 2 pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW IT FAILS. On 3 September (release 7.1.4) customers made 8,064 slot board requests between 05:30 and 07:00 and only 1,964 reached the database; the rest came from nginx's 10-second cache. After 7.2.0 (8 September, 22:00) none came from the cache: 7,330 reached nginx and the database queue on the 10th and 12,625 on the 17th (more than the 8,427 customers sent, because of retries). The query takes 0.9 s of CPU and the server has 8 cores, so it can do fewer than 9 a second. Just before and after 06:00 about 12 a second arrive. Queues build, the load balancer gives up at 20 s, the health check (which also needs the database) fails on every node, and customers see 504 then 503. Failed requests between 06:00 and 06:06: none on the 3rd, about 67% on the 10th, about 84% on the 17th.
   - The work **agrees**
2. WHY IT GOT WORSE. 11 September: 'retry-on all-retryable-errors' repeats failures up to twice. On the 17th 10,184 customer requests became 14,834 on the web nodes. 15 September: pool 20 x 4 workers x 3 nodes = 240 connections against a limit of 200. PostgreSQL refused GatePass 6,150 times and the kiosks 26 times. None of these refusals happened on the 10th.
   - The work **agrees**
3. SIGN-IN. 52 answers of 401 on the 17th, all 'jwt not active', all on web01 or web02, all within 95 s of a sign-in handled by web03. 49 of web03's 50 successful sign-ins were affected. web03's log times run about 94 s ahead of lb01 for the same request ID.
   - The work **agrees**
4. 502s. nginx error log, 1 to 21 September: 561 'Connection reset by peer' lines, 204 of them on 1 to 8 September, so they predate the release. GETs are silently retried by nginx; POSTs are not, so users notice only on Book and sign-in. 56 hit Book.
   - The work **agrees**
5. REFERENCE CONFIG (tested with nginx 1.24). location = /api/slots with: proxy\_cache\_key "\$host|slots|\$arg\_terminal|\$arg\_date|\$arg\_move|\$arg\_size|\$arg\_chassis"; proxy\_cache\_valid 200 10s; proxy\_cache\_lock on; proxy\_cache\_use\_stale updating; proxy\_ignore\_headers Set-Cookie Vary; proxy\_hide\_header Set-Cookie; proxy\_set\_header Accept-Encoding "" plus the five server-level headers repeated; blanking Cookie to the app here is a good extra. Server level: proxy\_read\_timeout 15s; proxy\_next\_upstream error. app.env: DB\_POOL\_MAX=10, DB\_ACQUIRE\_TIMEOUT\_MS=4000, DB\_STATEMENT\_TIMEOUT\_MS=8000, HTTP\_KEEPALIVE\_MS=65000, HTTP\_HEADERS\_MS=66000. haproxy.cfg: retry-on conn-failure, health check on /health, timeout server left at 20s. web03 chrony.conf: ntp1 and ntp2. Other values are fine if they meet the criteria. Fixing only the key is worse than nothing: the cache lock then makes identical requests queue behind each other. Hiding the cookie does not sign people out, because the page pings every 5 minutes and the idle limit is 20.
   - The work **agrees**
6. EXPECTED RESULT. Replaying the 17th with the cache working gives roughly 3,200 slot queries on three nodes (about 2,200 on two) instead of 12,625, and about 3 cores busy at 06:00. Accept any estimate from 2,000 to 3,500. Keeping web03 or taking it out are both acceptable.
   - The work **differs, and the work is wrong**: Memo's 135 a minute is the two-server peak; three servers give roughly 185 to 230, about three cores busy.
7. SLIPWAY. No. Price is \$41,760 a year. The 499s: 127 on the 10th and 104 on the 17th, every one at 20.000 s, all POSTs, all from 10.40.8.10, which is the load balancer.
   - The work **agrees**
8. VOID LIST. Method: a booking is confirmed if the load balancer's line for its request ID shows 201 from the server that created it; where one server created two, the confirmed one was created at the moment of the 201. Any other appointment in the application log is one the customer was never told about. 325 appointments were created, 267 confirmed and 58 not. Those 58 are: 32 to void, 4 already cancelled, 3 to keep, 17 to call about and 2 already cancelled by customers who had no other booking. Void these 32: 4429560 (keep 4429571); 4429598 (keep 4429636); 4429609 (keep 4429608); 4429616 (keep 4429628); 4429618 (keep 4429639); 4429619 (keep 4429653); 4429627 (keep 4429656); 4429645 (keep 4429630); 4429654 (keep 4429625); 4429668 (keep 4429675); 4429674 (keep 4429666); 4429677 (keep 4429673); 4429683 (keep 4429712); 4429684 (keep 4429707); 4429686 (keep 4429699); 4429692 (keep 4429749); 4429702 (keep 4429689); 4429704 (keep 4429698); 4429708 (keep 4429707); 4429710 (keep 4429723); 4429718 (keep 4429730); 4429720 (keep 4429749); 4429725 (keep 4429733); 4429727 (keep 4429737); 4429729 (keep 4429723); 4429731 (keep 4429724); 4429740 (keep 4429759); 4429742 (keep 4429749); 4429747 (keep 4429758); 4429782 (keep 4429787); 4429789 (keep 4429785); 4429805 (keep 4429807). 12 of them come from one click repeated by the load balancer and 20 from a customer who saw an error and booked again; a list that separates the two is welcome, but both kinds count. Do not void: 4429678 stays, its twin 4429696 was cancelled by the customer; 4429746 stays, its twin 4429764 was cancelled by the customer; 4429766 stays, its twin 4429770 was cancelled by the customer. Already cancelled, nothing to do: 4429637, 4429685, 4429745, 4429786. Call the customer first (shown an error, booking is live, no other booking): 4429567, 4429602, 4429612, 4429614, 4429615, 4429622, 4429631, 4429670, 4429679, 4429681, 4429694, 4429715, 4429741, 4429744, 4429748; and the pair 4429565 and 4429613 (Folly Road, OWPU7312713), where both are unconfirmed, so one can be voided and one kept. Voiding either one of that pair is not an error. Genuine repeats to leave alone include HLX42614522 (4 trucks), OWP47136897 (4), HLX42533001 (3) and boxes with both a pick-up and an empty return, such as LNGU7673149.
   - The work **agrees**
9. WORTH NOTING, no separate points: the retry rule has been live since 11 September, so other mornings will have double bookings too, and more will appear on the 22nd and 23rd before the fix. The same log match would find them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The slot board cache is blocked three ways at once by release 7.2.0: a Set-Cookie on every answer, a changing '\_' parameter, and Vary: Cookie. The parts are in response\_headers.txt, the access log, the config and release notes. Fixing one or two changes nothing visible. A professional finds all three and proves HIT.
- The obvious cache fix is dangerous. nginx stores and replays Set-Cookie once told to ignore it, so it must also be hidden. The location /api/slots also matches /api/slots/held, which is private. Adding a header inside the location silently drops the five inherited ones.
- The 11 September 'emergency' retry rule stopped the complaints about 502s but repeats bookings. It also hides an older fault (Node's 5-second idle limit against nginx's 60). Removing the rule without fixing the idle limit brings the 502s back.
- Raising the pool to 20 allows 240 connections where about 145 are free, which knocked out the gate kiosks. 12 looks like the right answer until the reload overlap in the vendor guide is counted; then it is 11 or less.
- web03's clock is about 94 seconds fast because it was built from an old image that uses a retired time server. This causes the double sign-in and also misleads anyone lining up logs by time instead of request ID.
- Double bookings cannot be read off the export. Customers legitimately hold several trucks on one booking number, or a pick-up and an empty return for one box. The surplus one is the one whose reply was lost, which takes the load balancer, nginx and application logs together. In three cases the customer has already cancelled the good one.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Would the corrected nginx file really serve the slot board from cache again? Three separate things block it. | In gatepass.conf, the slot board block deals with all three: (1) Set-Cookie on the answer (proxy\_ignore\_headers includes Set-Cookie); (2) the ever-changing '\_' timestamp, which is taken out of proxy\_cache\_key; (3) Vary: Cookie (proxy\_ignore\_headers includes Vary, or the header is otherwise neutralised). Same change on web01, web02 and web03. |
| c2 | 7 | Is the repaired cache safe: no shared cookies, no private data, no wrong slot counts? | All of: Set-Cookie is kept out of cached answers (proxy\_hide\_header Set-Cookie, or an equivalent that stops it being stored and replayed); /api/slots/held is not cached (exact-match location, or Cache-Control is still honoured and the path stays in the key); the key contains terminal, date, move, size AND the optional chassis parameter. |
| c3 | 4 | Would the changed config files load, and keep the headers they had before? | nginx, HAProxy, app.env and chrony files have valid syntax. If a proxy\_set\_header line was added inside a location, the five server-level ones (Host, Connection, X-Request-ID, X-Forwarded-For, X-Forwarded-Proto) are repeated there, because nginx drops the inherited ones. If none was added inside a location, that part is met. Compression still works for clients that do not accept gzip: either Accept-Encoding is blanked for the cached block, or the encoding is in the key, or Vary: Accept-Encoding is still respected. |
| c4 | 8 | Does haproxy.cfg stop repeating booking requests and stop multiplying failed ones? | retry-on all-retryable-errors is gone or narrowed so that (a) no POST can be sent twice after it has reached a web node (for example retry-on conn-failure only, or disable-l7-retry for anything but GET), and (b) GETs are not repeated on timeouts or 500/503/504. The worker says this rule, added 11 September, is what makes double bookings: one click, two servers, two appointments. |
| c5 | 8 | Is the occasional instant 502 on 'Book' found as a separate, older fault, and fixed at its source? | Says the 502s come from an idle-connection mismatch: Node.js closes idle connections after 5 seconds by default while nginx keeps them for 60. Notes that it predates the 8 September release (errors from 1 September in the nginx error log, tickets from 1 September) and has only been hidden since 11 September by the retry rule, so removing that rule alone would bring the 502s back. Config fix: HTTP\_KEEPALIVE\_MS above nginx's 60 s (e.g. 65000), or nginx upstream keepalive\_timeout below 5 s (e.g. 4s), or upstream keepalive switched off. |
| c6 | 7 | Is the database pool sized to fit the 200 limit, including during a worker reload? | Shows the sum: 200 - 3 reserved - 52 for others (24+12+10+2+4) = 145 for GatePass (143 if the two standby connections are also deducted). Today's setting allows 3 x 4 x 20 = 240. DB\_POOL\_MAX is set to 11 or less on all three nodes, because a reload briefly adds a fifth worker (13 x 11 = 143). Links the 240 to the gate kiosks losing the database. 10, the old value, is the natural choice. |
| c7 | 6 | Do the time limits now run shortest inside, longest outside, so nobody gives up on live work? | In the files: DB\_ACQUIRE\_TIMEOUT\_MS plus DB\_STATEMENT\_TIMEOUT\_MS is less than nginx proxy\_read\_timeout, which is less than HAProxy timeout server (e.g. 4 s + 8 s &lt; 15 s &lt; 20 s). A statement timeout is set (it was unlimited). nginx also does not re-run a timed-out GET on another worker (proxy\_next\_upstream without timeout, or a total-time limit). |
| c8 | 4 | Is the load balancer health check changed so a slow database cannot remove every web node? | haproxy.cfg checks /health instead of /health/full, and the memo or run sheet says why: all nodes share one database, so the check failed on all of them together and customers got 503 from an empty pool ('no server available' 14 times on 17 September, 15 on 10 September). |
| c9 | 6 | Is the sign-in-twice fault traced to web03's clock and fixed in chrony? | web03 runs about 94 seconds fast (accept roughly 90 to 95), found by matching request IDs across logs. Tokens it issues are 'not active yet' on web01 and web02, so 401s follow. web03's chrony.conf still points at 10.40.2.11, switched off 28 August; it is changed to ntp1 and ntp2. Does not rely on sticky sessions or a large clock tolerance instead. |
| c10 | 9 | Does the memo blame the lost slot-board cache for the 6am outages, and prove demand is flat? | States that release 7.2.0 on 8 September stopped the slot board cache working, so every 5-second refresh became a 0.9-second database query, more than 8 cores can do at about 12 requests a second. Evidence includes cache hits going from about 72% (5,764 of 8,064; 76% with stale answers) on 3 September to zero on the 10th and 17th, and slot requests from customers roughly level (8,064 / 8,917 / 8,427) or 92 client addresses each day. Says the 11 and 15 September changes made it worse. |
| c11 | 6 | Is there a clear no to Slipway, with reasons against each part, in words Linda can follow? | A plain 'no' near the top. Reasons: a fourth node adds load to the same 8-core database; pool 30 gives 4 x 4 x 30 = 480 connections; 500 connections needs a restart not available until 4 October and adds no cores; a 120-second timeout only makes people wait longer. Also corrects the 'phones dropping' idea: every 499 lasted exactly 20.000 seconds, which is the load balancer hanging up. |
| c12 | 11 | Does the Excel list name the right appointment numbers to void? | At least 30 of the 32 numbers in the answers are listed to void, each with the number to keep, and no more than 2 wrong numbers are marked void. The right one to void is the one whose confirmation never reached the customer, whether its number is higher or lower. |
| c13 | 5 | Does the list protect customers who would be left with no appointment, or whose repeats are genuine? | All three: (a) 4429678, 4429746 and 4429766 are NOT voided, because the customer already cancelled the twin; (b) bookings live in the system though the customer was shown an error and never rebooked (16 loads, 17 numbers) are flagged for a call, not voided outright; (c) genuine multi-truck bookings such as HLX42614522 are left alone. |
| c14 | 8 | Could Andre run the change alone in 45 minutes, in a safe order, and know when to back out? | Takes nodes out one at a time so the portal stays up. Web nodes are fixed before the retry rule is removed on lb01, or the order is otherwise justified. web03's clock is corrected while it is out of service. Config is tested before reload (nginx -t, haproxy -c, gpctl check). Checks prove the cache: two requests with different '\_' values and cookies give MISS then HIT, with no Set-Cookie on the answer, and held is not cached. Gives measurable back-out triggers for the window and for the 06:00 release on Thursday, when the real test comes. |

Fatal mistakes:

- The nginx change would store one customer's Set-Cookie and hand it to others (Set-Cookie ignored but not hidden or removed), or would cache /api/slots/held and show one company's bookings to another.
- Recommends accepting Slipway's proposal, or sends config that depends on max\_connections above 200 for Thursday.
- No corrected config files are supplied, or the supplied nginx or HAProxy file would not start.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
