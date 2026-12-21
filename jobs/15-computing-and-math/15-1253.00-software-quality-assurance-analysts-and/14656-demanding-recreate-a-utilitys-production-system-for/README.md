# Recreate a utility's production system for storm testing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14656

> **O\*NET task:** Install and configure recreations of software production environments to allow testing of software performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a lab copy of an electric cooperative's outage system that can replay last July's storm and a bigger one, and explain how faithful it is. |
|:---|:---|
| Employer (invented) | Pantano Grid Systems, Tucson, AZ (maker of the LineWatch outage software) |
| To hand over | Zipped Docker Compose environment (configs, data and load scripts, README) and a Word document of about three pages |
| Time a person needs from scratch | **56 hours** (three estimates: 54, 56, 64) |
| Left for a person after the AI | **30 minutes**, so 99.1% of a person's time is saved (three judges: 20 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 1 hour 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Guadalupe Scott, Aravaipa Electric Cooperative  
> **To:** Cheyenne Stevens <cheyenne.stevens@pantanogridsystems.com>  
> **Cc:** Tyler Le <tyler.le@pantanogridsystems.com>  
> **Date:** Tuesday, March 10, 2026 4:52 PM  
> **Subject:** a copy of our system to beat on before monsoon
>
> Hi Cheyenne!
>
> Finally got everyone to send me their bits, sorry it took so long, Keith was out with his back.
>
> So, like we talked about. Last July 14 the dispatch board fell behind right when we needed it, and monsoon starts again in June. By then we'll have all the new meters in (about two thirds more than last summer) and you folks are moving us to LineWatch 6.4 on April 18. I'd like your lab to have a stand-in for our production setup that we can throw that same storm at, first the way it happened and then the way it would hit us this June, so figure July plus two thirds. I want to know before the lightning does.
>
> You don't need to run the storm yet. Tyler says his machines are ours from March 30 and he'll do the running. What I need from you by Friday the 20th:
>
> 1. The test setup itself, zipped: everything Tyler needs to bring it up on his two machines, fill it with data, and play both storms. He wants Docker Compose and he put how he likes things in his lab sheet.
> 2. A Word document, three pages or so, for me and Raymond Ray. How the copy is put together compared to ours, what had to be different and why, and what the results will and won't be able to tell us. The first thing Raymond will ask is how we'd know it behaves like the real one, so please have an answer for that.
>
> Attached: Keith's server list and config pull, what Raymond took off the database on the 3rd, the empty schema, July 14 exports (queue, web, texts, server graphs), my meter rollout workbook with the storm recap, and Tyler's sheet.
>
> We can't send real member data, the board was very clear, so you'll have to make up the members.
>
> Oh, and Janice in dispatch says hi and please make the board not be slow. I told her that's a different email.
>
> Thank you!!  
> Guadalupe
>
> Guadalupe Scott  
> Operations Technology Coordinator  
> Aravaipa Electric Cooperative, San Manuel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AEC\_servers\_and\_changes.xlsx](inputs/AEC_servers_and_changes.xlsx) · Excel workbook, 7 KB
- [AMI\_rollout\_and\_July\_storm.xlsx](inputs/AMI_rollout_and_July_storm.xlsx) · Excel workbook, 7 KB
- [Lab\_sheet\_mesquite\_palo.docx](inputs/Lab_sheet_mesquite_palo.docx) · Word document, 38 KB
- [ami\_queue\_2025-07-14\_10s.csv](inputs/ami_queue_2025-07-14_10s.csv) · CSV table, 45 KB
- [app\_web\_ingest\_config\_2026-03-04.txt](inputs/app_web_ingest_config_2026-03-04.txt) · text, 6 KB
- [db01\_collect\_2026-03-03.txt](inputs/db01_collect_2026-03-03.txt) · text, 9 KB
- [db01\_pg\_settings\_2026-03-03.csv](inputs/db01_pg_settings_2026-03-03.csv) · CSV table, 24 KB
- [db01\_stats\_2026-03-03.xlsx](inputs/db01_stats_2026-03-03.xlsx) · Excel workbook, 13 KB
- [host\_metrics\_2025-07-14\_1min.csv](inputs/host_metrics_2025-07-14_1min.csv) · CSV table, 11 KB
- [linewatch\_schema\_2026-03-03.sql](inputs/linewatch_schema_2026-03-03.sql) · SQL code, 7 KB
- [textgw\_log\_2025-07-15.csv](inputs/textgw_log_2025-07-15.csv) · CSV table, 429 KB
- [web\_requests\_2025-07-15\_utc\_1min.csv](inputs/web_requests_2025-07-15_utc_1min.csv) · CSV table, 78 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [aec-storm-lab.zip](output/aec-storm-lab.zip) · ZIP archive, 136 KB
- [Aravaipa\_storm\_copy\_explained.docx](output/Aravaipa_storm_copy_explained.docx) · Word document, 145 KB

Aravaipa\_storm\_copy\_explained.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Aravaipa_storm_copy_explained.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Aravaipa_storm_copy_explained.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Guadalupe,
>
> The test setup for Tyler (zipped, with a README) and the three-page Word document for you and Raymond are attached.
>
> **"July plus two thirds" is too mild for June.** The storm hit the places that had the fewest new meters last summer. With all of them in, about 18,400 smart meters lose power instead of 8,600, which is 2.15 times as many. On paper, the dispatch board falls almost 10 minutes behind at worst, against 3.4 last July. I built the main June storm that way, substation by substation, and your flat two-thirds version is in there too.
>
> **Raymond's question.** We play July 14 first and compare it with your own graphs, against limits I've already set. If the copy can't reproduce July, you won't get a June number from us. Page 2 has the details.
>
> **It hasn't run on Tyler's machines yet.** I rehearsed it on another machine, with small stand-ins for LineWatch, the queue, the web server and the web-traffic generator. The July backlog peaked at 23,562 readings, and yours was 23,633. That shows the package works, but not yet that LineWatch behaves the same way. The README lists what Tyler will be running for the first time.
>
> **Please do now:** Keith's config file came with live passwords and the key to your text message account. I kept them out of the package, but please have them changed.
>
> **For Raymond:**
> - The "nightly" usage job on db01 runs at 6 pm Arizona time, in the middle of storm hours.
> - If the line to Oracle drops, db01 stops saving anything until it's back.
>
> **Questions, by March 27 if you can:**
> 1. Raymond: could you send the query plan for the dispatch board? Page 3 says exactly what to run.
> 2. Raymond: will db01 still wait for Oracle in June, and will Keith's carrier ticket shorten that line? I assumed nothing changes. This affects the answer more than anything else.
> 3. Guadalupe: is "every meter in" (June 30) the June you want? A storm in early June would be milder.
>
> Hi back to Janice. Her slow board is in the copy too, on purpose.
>
> Cheyenne
>
> Files are in output/:
> - aec-storm-lab.zip
> - Aravaipa_storm_copy_explained.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The storms, data and explanation are sound and honest about what is untested. But the start-up always ends in a failure Tyler cannot clear, and the web server may not start. Both are small script fixes.
  - Change the start-up script so the web server starts only after the second LineWatch server is up; otherwise it can quit and leave no web front. (10 minutes)
  - Add the database setting missing from the lab's version to the check's list of explained differences, so a healthy copy passes and Tyler sees 'Ready'. (10 minutes)
- **30 minutes** (counts). The storms, test limits and explanation are sound and honest about what is untried. But the start-up check always reports a false failure, the web front may not start, and the document for Raymond omits some differences.
  - Add the one database setting that the lab's version lacks to the start-up check's list of explained differences, so the check can pass and Tyler sees 'Ready'. (10 minutes)
  - Make the start-up script wait until the second LineWatch server is running before it starts the web server, so the web front cannot quit at launch. (5 minutes)
  - Add the missing differences to the Word document: halved LineWatch memory, smaller standby database memory, and the lab script that loads 15-minute readings and may queue texts. (15 minutes)
- **35 minutes**. The storms, made-up data, comparison limits and explanation are sound and careful. But start-up can lose the web server and always reports a false failure, and the client document claims identical settings while leaving out real differences.
  - Change the start-up script so the web server starts only after the second LineWatch server is running; otherwise it can quit and leave the copy without a web front. (10 minutes)
  - Add the database setting that this version lacks to the start-up check's list of explained differences, so a healthy copy passes and Tyler sees 'Ready'. (10 minutes)
  - Add the missing differences to the Word document: less LineWatch and standby memory, and a lab script that loads 15-minute readings and may queue texts. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The web server starts at the same moment as the second LineWatch server it depends on, with no wait or retry. If it starts first it quits, leaving the copy with no web front. It should start after that server is up. *(does not work)*
2. The start-up check always fails on the database version the package uses, because it looks for a setting that version does not have. Tyler is told to fix something he cannot fix and never sees 'Ready'. The setting should be listed as explained. *(does not work)*

Slips that would do no harm:

1. The instructions offer a trial with a faster 5 ms line to Oracle, but the start-up check only accepts the real 23.6 ms line. It reports failures and advises undoing the change. The instructions should say this is expected. *(does not work)*
2. The Word document says the copy has the same settings and lists the exceptions, but leaves some out: halved LineWatch memory, less standby database memory, and a lab script that loads the 15-minute readings and may queue texts. Only the README mentions them. *(missing)*

The verdict: The analysis is strong: it finds the true bottleneck, shows June will be worse than 'July plus two thirds', and sets a fair July test first. But the setup can start without its web server, and its own check always reports a false failure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real bottleneck, shows "July plus two thirds" understates June, and sets measurable July pass limits before trusting any June result. | It finds what really limits the system, rebuilds it faithfully, and shows that "July plus two thirds" understates the June storm. | It finds what really limits the system, shows June is 2.15 times July rather than two thirds more, and sets pass limits against July's records. |
| What holds it back | The bring-up script falsely reports a failed check and may leave the web server down, so Tyler must troubleshoot before his first storm. | Start-up is not clean: one settings check always fails, and the web server may quit if it starts before the second LineWatch server. | The first start-up will always report a false failure, and the web server may quit because it can start before a server it needs. |
| Why this grade | The test setup is unusually faithful and the explanation is honest and clear. Two start-up faults will cost Tyler some time, but both show up at once and are quickly fixed. Most professionals would miss the deeper findings. | Tyler will hit a false alarm and perhaps a web server restart, both quick to fix. The storm modelling, pass limits set in advance, honest list of untried parts and plain explanation exceed what most professionals would deliver. | The analysis and the honest, readable Word document beat what most would send. Two start-up faults will cost Tyler time and probably a phone call, but both show up at once and are quick to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran storm/build\_storm.py on the July exports: all storm, forecast and storm.json files came out byte-identical. 8,583 to 18,431 meters (x2.15), 23,687 / 66,388 / 52,400 peaks and 3.4 / 9.6 / 7.6 minutes all reproduce.
- Checked the July figures against inputs/: 446 and 655 a second, 115.2 a second while backed up, 23,633 at 17:47:50, clear 17:52:50, db01 at 27 %, 613,618 web requests with 150 errors, 9,500 texts with 193 refused. All correct.
- Checked the text-gateway rule against the log: all 193 refusals are the 26th or later in their second, and nothing past the 25th went through.
- Ran the full seed for july and june on PostgreSQL 16 with reduced history: 24,612 and 40,953 smart meters, per-substation counts match the workbook, meter\_status is 178,944 pages, and the board query reads 180,248 buffers (real 180,511).
- Checked that members.py picks the same smart-meter ids as the seeded database for both systems: exact match.
- Started a db01/db02 pair with the package's config, a flush delay and a 23.5 ms relay. The standby is sync. The settings check listed only differences caused by my own PG16 test setup. The message rate was about 97-103 a second on a noisy box, which does not contradict 115.
- Parsed both compose files with docker compose config, and syntax-checked the shell scripts and load.js: no errors. The CPU and memory shares add up to CPUs 8-23 and about 76 GB.
- Checked the RabbitMQ password hashes: they match the lab logins. No Aravaipa passwords, API key or account number are in the zip.
- Looked at all three Word pages: readable, the chart matches the figures, and the length is as asked.
- Could not run Docker, LineWatch, nginx, k6, tc or LVM here. Those parts were checked by reading only.

Inspector 2:

- Rebuilt all storm files and paper forecasts from the July exports with build\_storm.py: identical. July 23,687 / June 66,388 / flat 52,400 waiting; 3.4 / 9.6 / 7.6 minutes behind
- Checked 8,583 to 18,431 smart meters (x2.15), 446 and 655 a second, 115.2 a second drain, and CPU, text and web reference figures against inputs/: all agree
- July storm file matches the real queue export bucket by bucket for every substation; reference copies are byte-identical to inputs
- Searched the package for the live passwords, the text API key, the account and the sample serial: none present. RabbitMQ password hashes match the lab passwords
- Ran mesquite-up.sh july with the real postgres:15.6-bookworm, rabbitmq 3.12.12, nginx 1.24.0 and Python stand-ins for LineWatch, on a small 1-CPU host with reduced history data: data built, standby synced, queue loaded, but web01 died and the settings check failed
- Seeded data: 41,180 services, 24,612 smart meters, 178,944 meter\_status pages, board query 180,248 buffers; publisher meter ids match the database
- With web01 started by hand, played July 17:38 to 17:54 with real k6 0.49: 44,783 web requests against 44,910 real, 69,823 meter messages sent, report.md written. My host was too slow and lacked netem, so its backlog figures prove nothing
- Usage rollup SQL ran as lw\_reports without error
- Read all three pages of the Word document: legible, chart matches the forecast

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW MESSAGES ARE SAVED. Time per message = 4.586 ms (primary disk flush) + 23.6 ms (round trip to Oracle) + 5.102 ms (standby disk flush) + about 1.5 ms (three short statements and local network) = about 34.8 ms. Four consumers, one commit each: 4 / 0.0348 = 115 a second. The July export shows 115.2 a second while more than 2,000 messages were waiting, so the explanation is confirmed. If the lab leaves out both the standby and the slow disk, it would handle roughly 2,500 a second and no queue would ever form, in July or June: a false pass. With the standby delay but the fast lab disk it would manage about 159 a second, about 38% too fast, and July's peak backlog would be about 17,500 and not 23,600.
   - The work **agrees**
2. JULY STORM. 105,296 messages from 17:00 to 19:35 Arizona time; peak 446 a second; peak backlog 23,633 at 17:47:50, equal to 3.4 minutes of delay (matches Janice's '3 to 4 minutes'); backlog above 500 from 17:42:00 to 17:52:30. Web peak about 143 requests a second around 18:07 Arizona (01:07 UTC); map requests peak near 5,170 a minute. Board requests hold at about 168 a minute.
   - The work **agrees**
3. JUNE STORM. Smart meters: 24,612 in July 2025, 29,390 on 1 March 2026, 40,953 planned by 30 June (41,180 less 227 opted out). Growth must be measured from July 2025; using March 2026 gives 1.39 and is wrong. July messages by substation: SMN 50,098; MAM 19,690; DUD 15,651; WKN 7,712; ORJ 5,929; CAS 3,344; RED 2,321; SPD 551; KLO 0. After scaling, with about 11,600 added for Klondyke: about 220,000 messages, peak about 655 a second. If saves still run at 115 a second, expect a backlog of about 66,000 and a delay of about 9.6 minutes near 17:48, clearing about 18:04. Flat 1.66 scaling gives about 175,000 messages, 52,000 backlog, 7.6 minutes, clearing about 17:59, so it misses the clash with the 18:00 rollup. The worker does not have to supply these June predictions; they are for checking. Labelled estimates like these are not a false claim of results. Equivalent methods, such as members out x June share of smart meters x 11 to 12 messages, are equally good.
   - The work **agrees**
4. CAPACITY. Free on mesquite: 16 cores and 80 GB. CPU ratio 5,422 / 2,906 = 1.87 (12-thread: 63,320 / 33,890 = 1.87). Production without db02 is 34 CPUs, or about 18.2 lab cores, plus the standby, so it does not quite fit. Equivalents: database 6.4, each app server 4.3, ingest 2.1, web 1.1. App servers peaked at 18.6% of 8 CPUs (about 0.8 of a lab core) and 1,755 MB of heap, so 2 to 3 cores and 6 to 8 GB each is ample. Example that fits: database 6.4 cores and 52 GB; standby 1 core and 2 GB; two app servers at 2.5 cores and 8 GB each; ingest with RabbitMQ 2.2 cores and 7 GB; web 1.1 cores and 1 GB; total 15.7 cores and 78 GB. Other splits are fine if they keep the database whole. A full-size 64 GB database also works if the rest fits in 16 GB. Limits given as either cpuset or cpus are acceptable so long as nothing can run on CPUs 0-7. Capping lab CPU speed is a valid alternative for matching single-query times if Priya's cores are left alone.
   - The work **agrees**
5. DISK. The database is 211 GB and 410 GB is free, so two full copies do not fit. About 178 GB of it is 36 months of interval\_read, and months before May 2025 show no use at all since June 2025. Leaving out old months is the right thing to cut; keep at least the last 35 days. With that done a real standby fits too. pg\_receivewal needs no second copy, and was confirmed to work as a synchronous standby when given application\_name=aec\_db02. If no standby is connected, every commit waits for ever, so loading must come after it or use synchronous\_commit = local.
   - The work **agrees**
6. METER\_STATUS. 1,465,909,248 bytes (178,944 pages) for 41,180 rows; compact size about 5 MB. The filler-row method was tried and works: filler rows first, real rows last, delete filler, VACUUM, REINDEX. The file stays large because the real rows sit at its end. Turn off autovacuum truncation or avoid VACUUM FULL afterwards. The board query will run in about 0.47 s in the lab, not 0.87, because the lab CPUs are faster; a good answer allows for this.
   - The work **agrees**
7. TEXT GATEWAY. 9,733 attempts: 9,500 accepted, 193 refused (429), 40 timed out at 10 s. Never more than 25 accepted in one second. Typical reply 212 ms and 95th percentile 585 ms outside the slow spell; 252 ms and about 2,950 ms over the whole log. Slow spell 00:58:00 to 01:01:30 UTC (17:58 to 18:01:30 Arizona), typical reply 2.3 s. Either set of figures is acceptable.
   - The work **agrees**
8. OTHER ACCEPTABLE CHOICES. Any load tool is fine: k6 for web and a Python publisher for RabbitMQ is the natural pair, since the stock k6 image cannot send queue messages. Reports use parallel workers (4 for lw\_reports), so a larger shm\_size on the database container is good practice but not scored. The worker cannot have Tyler's machines or images, so untested parts are expected and should be declared.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 'idle' standby is the bottleneck. The server list says nobody uses db02 and no app points to it, so it looks like the first thing to drop from a lab that is short of room. But pg\_settings shows synchronous\_commit = on and db02 named as synchronous standby, so every saved meter message waits for the local disk (4.6 ms), the trip to Oracle and back (23.6 ms) and db02's disk (5.1 ms). Those facts sit in the settings file, the ping and disk tests in the collect file, and the one-commit-per-message, four-consumer setup in the ingest config. Together they explain the 115 messages a second in the queue export. A professional keeps a small synchronous stand-in with the delay added and slows the lab disk.
- Three versions of the truth about database settings. postgresql.conf says synchronous\_commit off and 8 GB; postgresql.auto.conf says on and 16 GB; the running server has on and 8 GB, with 16 GB waiting for a restart. The change list shows that restart on 18 April. July is therefore 8 GB and June 16 GB. Login and database settings are only in a tab of the statistics workbook and do not show in the settings file, which was taken from the 'postgres' database.
- A tiny table with an enormous file. meter\_status has 41,180 rows but takes 1.47 billion bytes. The dead-row count looks healthy (1,316), so it is easy to miss. Freshly made data would be compact and would hide the slow dispatch board.
- Growth is uneven. The client says 'July plus two thirds', which is right for all meters (24,612 to 40,953, or 1.66 times) but wrong for this storm. The substations hit on 14 July mostly had few smart meters then, and Klondyke had none, so its zero cannot simply be multiplied. The rollout workbook, storm recap and queue export must be combined. Web and dispatch traffic does not depend on smart meters at all.
- The 1 am job that runs at 6 pm. The job list is in UTC, the queue and server graphs are in Arizona time, and the web and text logs are in UTC. The usage rollup lands in the storm evening. In July the backlog had cleared by 17:52, so it did no harm; in June the backlog is still there at 18:00, so the two overlap.
- One load machine, many members. nginx limits each address to 5 requests a second and restricts some paths by address. Copied faithfully, it would refuse most of the test load from palo; removed, it is no longer production. A professional keeps it and gives each simulated user an address.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The primary database waits for a second, delayed copy on every save, as production does. | The package runs a stand-in for aec-db02 (a small PostgreSQL standby, or pg\_receivewal run with --synchronous). The primary has synchronous\_commit = on and synchronous\_standby\_names = 'FIRST 1 (aec\_db02)' or equivalent, and the stand-in connects under that name. A network delay of about 23.6 ms round trip (accept 22 to 26 in total across both directions) is actually applied to that link, for example with 'tc netem', and the document says why this matters. An engineered delay on every commit that totals about 33 ms (23.6 + 4.6 + 5.1) also earns full points if explained. |
| c2 | 7 | The lab disk is slowed so each database flush takes about as long as in production. | Uses a method that adds time to each flush, such as a dm-delay device under the database's log, or PostgreSQL commit\_delay with commit\_siblings = 0, or the equivalent time added to the standby delay. Target is about 4.6 ms on the primary (accept 4 to 5.5), with about 5.1 ms for the standby side either added or mentioned. Includes a way to confirm it, such as running pg\_test\_fsync. Production shows 4,586 microseconds and the lab 44, about 100 times faster. |
| c3 | 10 | Database settings match what production actually runs, with separate July and June sets. | All three: (1) synchronous\_commit is on, not the 'off' printed in postgresql.conf, because postgresql.auto.conf overrides it. (2) July replay uses shared\_buffers 8 GB with LineWatch 6.3.2; June uses shared\_buffers 16 GB with 6.4.0-rc3, because the 16 GB set in January is still waiting for a restart (pending\_restart = t) that comes on 18 April. (3) The settings attached to the database and to logins are carried over: random\_page\_cost 1.1 and jit off for linewatch, work\_mem 48MB for lw\_app, work\_mem 256MB and synchronous\_commit off for lw\_reports. Using July's older work\_mem 16 MB and max\_wal\_size 4 GB is a bonus, not required. |
| c4 | 10 | The meter\_status table is made as bloated as production, about 1.4 GB for 41,180 rows. | The data scripts deliberately inflate lw.meter\_status to about 1.47 billion bytes (1.37 GB, 178,944 pages; accept within 25%) after loading, keep it from shrinking, and check the size. Workable methods include inserting millions of filler rows, then the real rows last, then deleting the filler and vacuuming; or many full-table updates inside one transaction. The document or README says why: a fresh copy of the table is only about 5 MB, so the dispatch board query (872 ms in production, every 5 seconds from 14 consoles) would look far faster than it really is. |
| c5 | 6 | The July meter-message load replays messages sent, at their real pace, whatever the system's speed. | The publisher follows the 'publish' columns of the queue export in 10-second steps (105,296 messages in total, peak about 446 a second) and keeps sending on schedule even when the system falls behind. Messages use serial numbers that exist in the made-up meter table, since unknown serials are dropped without being saved. |
| c6 | 9 | The June meter messages are scaled by each substation's own growth, not one overall figure. | Each substation's July messages are multiplied by its own planned June meters over its July 2025 meters (San Manuel 1.02, Mammoth 1.10, Oracle Junction 1.46, Dudleyville 2.44, Winkelman 5.69, Redington 7.53, Cascabel 7.73, San Pedro 3.28), and Klondyke, which had no smart meters and so sent zero, is given an estimated load (about 1,010 meters out x 11 to 12 messages = roughly 11,600). June total is about 220,000 messages, roughly 2.1 times July (accept 205,000 to 235,000). |
| c7 | 5 | Only meter-driven load grows in June; member, dispatch and truck traffic stays at July levels. | The base June run keeps map, portal, phone, dispatch (14 consoles, 168 board requests a minute) and crew traffic at July levels, because the number of members and consoles has not changed, and lets meter messages and 15-minute meter reads grow. The document tells Guadalupe plainly that 'July plus two thirds' is not right across the board. An extra what-if run with more web traffic is fine. |
| c8 | 7 | Background jobs that ran during the storm are included, especially the 01:00 UTC usage rollup. | Includes the nightly\_usage\_rollup job at 18:00 Arizona time in both storms. It is listed as 1 am, but the database server's clock is UTC and Arizona is 7 hours behind all year. The July server graphs confirm it (disk reads jump to about 150 MB/s from 18:00 to 18:09). Also includes the meter-read load every 15 minutes, and seeds at least the last 35 days of interval\_read so the rollup has real work to do. |
| c9 | 7 | The nginx per-address limits are kept but do not block load coming from one lab machine. | Production nginx allows each address 5 requests a second (burst 20) and admits dispatch, phone and crew calls only from certain addresses. The package keeps these rules and makes lab traffic appear to come from many addresses, for example nginx real\_ip settings trusting palo (10.20.4.12) plus a different X-Forwarded-For address per simulated user, or many source addresses. The choice is explained. |
| c10 | 7 | The design fits the lab's free capacity and cuts the parts that had room to spare. | Everything on mesquite uses only CPUs 8-23 (16 cores) and at most 80 GB (128 less 40 for Priya and 8 for the host). Lab cores are treated as about 1.87 times production's (5,422 against 2,906 in the 7z results), so 12 database CPUs become about 6.4. The database keeps its full cache settings and an explicit memory limit no higher than 64 GB. The cut falls mainly on the app servers, both kept, justified by July figures (peak CPU about 19%, heap use under 1.8 GB of 12). Load generators and stand-ins for outside services run on palo. |
| c11 | 3 | The fake text gateway behaves like the real one, and nothing can reach real services. | The stand-in answers in about 0.21 seconds typically and about 0.6 at the slow end (95th percentile), and refuses (429) above 25 messages a second, the most July's log shows accepted in any second, although the app is set to 40. A slow spell or timeouts is a bonus. The app's text, mail and status addresses all point inside the lab, and no production password or key appears anywhere in the package. |
| c12 | 7 | There is a pass/fail check that the July replay behaves like production, using July's numbers. | The document or README sets numeric targets with tolerances to meet before the June run is trusted. Must include the queue clearing at about 115 messages a second while behind, and a peak backlog of about 23,600 near 17:48 or a clear time near 17:52:30. Should also include the board query near 0.87 s (or about 0.47 s if allowing for faster lab CPUs). Says what to do if it misses. |
| c13 | 6 | The package hangs together and would start cleanly on a machine that has never seen it. | Every file that Compose mounts or a script calls is in the zip. YAML parses and scripts have no syntax errors. Image names and tags match Tyler's sheet and are pinned (postgres:15.6-bookworm, not alpine or 16). Interval partitions, the ami.events exchange and the queue are created. Data loading does not hang waiting for a standby that has not started (for example it sets synchronous\_commit to local or starts the standby first). README lists steps in order and says what was not tried. |
| c14 | 4 | The Word document tells two non-testers honestly what the results can and cannot show. | In plain words and about three pages, it names at least three limits specific to this setup, for example: single slow queries finish faster on lab CPUs; 6.4.0 is a release candidate; June meter behaviour in areas with few or no smart meters is an estimate; the meter vendor's own box is not copied; old interval data was left out. For at least one it says whether lab results will look too good or too bad. Makes no claim that a storm has been run. |

Fatal mistakes:

- The package would send real texts or email, or connect to the cooperative's production servers, if Tyler started it as delivered.
- There is no usable environment: only a description or plan, or most of the files are stubs with 'to do' notes.
- The work reports storm results or a successful calibration as if the setup had been run on the lab machines, which cannot have happened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
