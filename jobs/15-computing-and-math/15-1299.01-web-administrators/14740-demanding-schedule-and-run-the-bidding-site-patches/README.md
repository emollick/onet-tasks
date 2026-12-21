# Schedule and run the bidding site patches

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14740

> **O\*NET task:** Implement updates, upgrades, and patches in a timely manner to limit loss of service.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The advisories in this assignment are invented, and so are the flaws they describe. The products they name are real and have none of these flaws.

| What was asked | Plan eight security patches across a 14-server auction site within a client's contract limits, and write the letter, schedule and overnight run sheet. |
|:---|:---|
| Employer (invented) | Salado Creek Auction Company, San Antonio, TX |
| To hand over | Two-page client letter, Excel patch schedule and internal run sheet (Word or PDF) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **2 hours**, so 87.5% of a person's time is saved (three judges: 1 hour 42 minutes, 2 hours, 2 hours 10 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Evelyn Webb <ewebb@comalridgefinance.com>  
> **To:** Justin Castillo <jcastillo@saladocreekauction.com>  
> **Cc:** Nicholas Murray <nmurray@saladocreekauction.com>  
> **Date:** Monday, March 9, 2026, 5:48 p.m.  
> **Subject:** Security patches on the bidding site: your schedule, by 5:00 p.m. Tuesday
>
> Mr. Castillo,
>
> Mr. Murray tells me you do the patching, so I am writing to you.
>
> Your hosting company has listed eight security advisories against the software behind bid.saladocreekauction.com. We have 1,120 lots closing there on March 17 and 18. Exhibit C to our agreement sets how quickly each one must be fixed and when you may touch the site. I expect both to be met. Where they cannot both be met, I expect you to use the procedure the Exhibit provides. I have no authority to waive notice or the quiet period, so please do not ask me to.
>
> I can also read a server header. Yours says nginx 1.20.1. Account for it.
>
> By 5:00 p.m. Tuesday, March 10, I want the following.
>
> 1. **A letter to me**, Word or PDF, two pages at most, that I can put in front of our audit committee. Tell me where each of the eight stands, when each will be finished, what our bidders will notice and for how many minutes. Any notice or request you owe me under Exhibit C goes in this letter. I will not chase a second document.
>
> 2. **A patch schedule**, Excel. Every production server against every fix it needs, with date, start and finish in Central time, the Exhibit C deadline, who does the work, and the effect on bidders. I should be able to see at a glance what is open, what is closed and what is late.
>
> 3. **The run sheet your people will work from**, Word or PDF, addressed to Mr. Murray. It should be complete enough that a colleague could carry out the work overnight without calling you: the order, the commands, the checks, and the point at which you stop and go back. Send that to him, not to me. I do not want your internals, but our auditors will ask him whether it existed before the work began.
>
> "As soon as possible" is not a date. "Minimal disruption" is not a number.
>
> Evelyn Webb  
> Vice President, Vendor Oversight  
> Comal Ridge Equipment Finance, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [advisory\_digest\_2026-03-09.pdf](inputs/advisory_digest_2026-03-09.pdf) · PDF, 7 KB
- [alamo\_ridge\_maintenance\_notice.eml](inputs/alamo_ridge_maintenance_notice.eml) · email, 1 KB
- [bidframe\_7.4.3\_release\_notes.md](inputs/bidframe_7.4.3_release_notes.md) · text, 3 KB
- [bidframe\_7.4.3\_upgrade.sql](inputs/bidframe_7.4.3_upgrade.sql) · SQL code, 1 KB
- [exhibit\_c\_security\_availability.pdf](inputs/exhibit_c_security_availability.pdf) · PDF, 6 KB
- [host\_state\_2026-03-09.txt](inputs/host_state_2026-03-09.txt) · text, 34 KB
- [hourly\_traffic\_4wk.csv](inputs/hourly_traffic_4wk.csv) · CSV table, 29 KB
- [maintenance\_log.csv](inputs/maintenance_log.csv) · CSV table, 4 KB
- [murray\_patching\_notes.eml](inputs/murray_patching_notes.eml) · email, 3 KB
- [platform\_configs\_2026-03-09.txt](inputs/platform_configs_2026-03-09.txt) · text, 9 KB
- [sale\_calendar\_2026\_03-04.xlsx](inputs/sale_calendar_2026_03-04.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_Comal\_Ridge\_2026-03-10.docx](output/Letter_to_Comal_Ridge_2026-03-10.docx) · Word document, 40 KB
- [Patch\_Schedule\_2026-03-10.xlsx](output/Patch_Schedule_2026-03-10.xlsx) · Excel workbook, 24 KB
- [Run\_Sheet\_for\_N\_Murray\_2026-03-10.docx](output/Run_Sheet_for_N_Murray_2026-03-10.docx) · Word document, 59 KB

Letter\_to\_Comal\_Ridge\_2026-03-10.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Comal_Ridge_2026-03-10.docx, page 1" width="300"></a>

Run\_Sheet\_for\_N\_Murray\_2026-03-10.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Run_Sheet_for_N_Murray_2026-03-10.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Justin,
>
> The letter (2 pages), the patch schedule and the run sheet (12 pages) are ready. The letter and schedule go to Ms. Webb; the run sheet goes to Nicholas only.
>
> **Before 5:00 p.m. today**
> 1. **Put the BidFrame block in before you send the letter.** The letter and schedule say it is in force today, and I can't make that true from here. It is step T1 in the run sheet: start at 3:15, then check Comal Ridge's 4:10 feed pull. If the block isn't working by 4:45, don't send the letter as written.
> 2. **The letter must arrive by 5:00.** After that it counts as Wednesday, and you lose Sunday for BidFrame.
>
> **The plan**
>
> | When | What | What bidders notice |
> |---|---|---|
> | Wed Mar 11, midnight to 5:00 a.m. | Six fixes on all 14 servers | Seven breaks, each under 60 seconds |
> | Fri Mar 13, early morning | BidFrame database work while the site runs | Nothing |
> | Sun Mar 15, 1:30 a.m. | BidFrame 7.4.3 | 17 minutes down |
> | Fri Mar 20, 1:30 a.m. | BidFrame fallback | Same |
>
> nginx has been fixed since February 22. BidFrame will miss its March 13 deadline, so the letter asks for a deferral.
>
> **Where I departed from Nicholas's notes**
> - **OpenSSL is not done.** Only web2 is finished. Twelve servers still run the old copy, and lb2 never got the update. Reporting it closed would be a material breach.
> - **BidFrame needs 17 minutes, not ten.** About 2,400 lots will be open, against 412 on staging. March has 21 minutes left.
> - **December's steps would now cause outages.** Rebooting redis1 would sign everyone out, and rebooting db2 would stop bids.
> - **Settlement now starts at 3:00 a.m.**, because the clocks changed.
> - **The first quiet period starts Wednesday at 10:00 a.m.** Comal Ridge has 26 lots in the March 12 sale.
>
> **For you and Nicholas**
> - **Private reserves:** the export also printed reserve prices marked private, with no sign-in needed. Should consignors be told? The letter says only that the column will be blank from Sunday.
> - **Other consignors:** they need notice of Sunday too. Those using the old feed address are cut off until then.
> - **Promises in your name:** the letter commits you to written confirmations by 5:00 p.m. Thursday and Monday. Thursday's must also say whether our logs show any attempt on the export.
> - **Gavelworks:** book their engineer by noon Thursday.
> - **Phone numbers:** Nicholas needs to add your team's to the run sheet. They weren't in the folder.
>
> I tried the main database and Redis steps on small test copies, not on your versions or data. I could not test the load balancer block or any BidFrame command. Thursday's staging rehearsal is the first full BidFrame test. The run sheet lists my other assumptions.
>
> Files are in /work/output:
> - Letter_to_Comal_Ridge_2026-03-10.docx
> - Patch_Schedule_2026-03-10.xlsx
> - Run_Sheet_for_N_Murray_2026-03-10.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 42 minutes**. The letter is sound and the plan is careful. But the overnight instructions would send a rehearsal to the live site and contain two faulty recovery steps, and the schedule can hide late work. These are contained corrections.
  - Rewrite Thursday's rehearsal so its commands point at the named test servers, with a clear warning, because as written they would change the live site. (30 minutes)
  - Correct the steps for undoing a bad update so they name the faulty package's own change, not simply the latest one, which is the new kernel. (15 minutes)
  - In Sunday's database upgrade, replace the Ctrl-C advice with commands that stop the database job itself and confirm it has ended. (12 minutes)
  - Make the schedule's finish column and days in hand use the real completion date once entered, and show when work was finished after its deadline. (20 minutes)
  - Put a second person on the four web server steps that command the load balancers, and adjust the overlapping Wednesday timings and names in both documents. (20 minutes)
  - State in the run sheet that nothing may change after 8:00 a.m. Wednesday without Nicholas, replacing the 9:30 a.m. stop wherever it appears. (5 minutes)
- **2 hours** (counts). The letter, dates and overall plan are sound and can go out. But the overnight instructions could change the live site during a rehearsal and fail to undo a bad update, so those steps need correcting first.
  - Rewrite Thursday's rehearsal so its commands name the test servers, with a warning and a check that nothing can reach the live site. (40 minutes)
  - Correct the way back after a bad update so it undoes the faulty software package, not just the kernel, including in the load balancer step. (25 minutes)
  - Replace the Ctrl-C advice for Sunday's database upgrade with steps that stop the job on the database itself and confirm it has ended. (15 minutes)
  - Put a second person on the four web server steps, adjust Wednesday's timings where Justin is already busy, and update names in the schedule. (20 minutes)
  - Make the schedule's finish column use the real completion date once entered, and make work finished after its deadline show as late. (15 minutes)
  - Change Wednesday's cut-off in the run sheet: from 8:00 a.m. nothing is changed without Nicholas, instead of work running on until 9:30. (5 minutes)
- **2 hours 10 minutes**. The letter, dates and overall plan are sound. But the overnight instructions have a few dangerous spots: a rehearsal aimed at the live site and two emergency steps that would not work. These can be fixed in place.
  - Give Thursday's rehearsal its own test server names and settings, with a clear warning, because the commands as written would run on the live site. (30 minutes)
  - Put the temporary block on the live site and check it before sending the letter, which tells the client it is already in force. (30 minutes)
  - Correct the undo instructions, in the general box and the standby load balancer step, so they reverse the faulty update and not just the new kernel. (15 minutes)
  - Replace the Ctrl-C advice for Sunday's database upgrade with commands that stop the job on the database and confirm it has ended. (15 minutes)
  - Name a second person for the four web server steps, adjusting times in the run sheet and schedule, or get Nicholas's written exception to his two-person rule. (20 minutes)
  - Make the schedule's finish column and days in hand use the real completion date once entered, and flag anything finished after its deadline. (15 minutes)
  - Change Wednesday's 9:30 a.m. cut-off to say nothing changes after 8:00 a.m. without Nicholas, in both places it appears. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Thursday rehearsal tells staff to run the database steps "as written" on the test system, but every command names the live servers. No test server names or warning are given, so following it would change the live site. *(does not work)*
2. The way back after a bad package update says to undo the last change. By then the last change is the new kernel, so the faulty OpenSSL, HAProxy or database update stays in place. It should name the right change. *(does not work)*
3. If Sunday's database upgrade runs long, the sheet says Ctrl-C cancels it. That only cuts the operator's connection; the job can keep running and blocking bids. It needs a step to stop the database session and confirm it has ended. *(does not work)*
4. The schedule's "Planned or actual finish" column always shows the planned date, even after a real completion date is entered. Work finished after its deadline shows as "Closed" with days to spare, though the client asked to see what is late. *(does not work)*
5. Patrick is assigned alone to the four web server steps, which send commands to both load balancers. The director's house rule, repeated in the run sheet itself, requires two people for that. *(reasoning or advice)*
6. The run sheet lets Wednesday's changes continue until 9:30 a.m. It leaves out the director's instruction that nothing may be changed without him from 8:00 a.m., when the night team goes off. *(missing)*

Slips that would do no harm:

1. Friday's database work starts at 12:10 a.m. in the schedule but at 12:05 a.m. in the run sheet. The two should match. *(fact or figure)*
2. The schedule says its times cover each server's whole slot, but the main database rows end at 1:34 a.m. The switch back at 3:45 a.m. appears only in the effect text. *(fact or figure)*

The verdict: The deadlines, quiet periods, outage length, notice and deferral request are right, and the letter is ready to use. The run sheet needs fixing first: its rehearsal commands point at live servers and two recovery steps fail. The schedule also hides late completions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It finds that OpenSSL is not really fixed, December's steps would now cause outages, and BidFrame needs 17 minutes, then plans correctly around the contract. | It catches the traps in the files: OpenSSL not really finished, the earlier quiet period, 17 minutes not ten, and December's steps now causing outages. | It catches that OpenSSL is not really fixed, sizes the outage at 17 minutes, and puts a valid deferral and notice in a two-page letter. |
| What holds it back | Some run sheet safety steps are wrong: the rehearsal commands name live servers, and the package undo would reverse the kernel instead of the faulty update. | Some run sheet safety steps are wrong: the staging rehearsal uses live server names, and the package rollback would undo the wrong change. | Some run sheet safety steps are wrong: the package rollback undoes the wrong change, and the staging rehearsal reuses commands naming live servers. |
| Why this grade | The letter could go to an audit committee today, and its dates, notice and deferral fit the contract. It catches traps most professionals would miss. The run sheet's rehearsal and undo steps need correcting before use, but those are quick fixes. | The letter meets the contract's notice and deferral terms with exact dates and minutes, and corrects the director's wrong assumptions. The run sheet needs a few fixes before use, but most professionals would miss more. | The letter meets the contract's terms and avoids false claims most people would have repeated. The run sheet is unusually complete. Its rollback and rehearsal errors need correcting, but a competent crew would probably catch them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all eight Exhibit C deadlines, the C-6 notice count (first permitted night Mar 14), the C-7 limit (Mar 23) and the C-7(c) objection date: all correct
- Checked status claims against host\_state: nginx closed on 4 servers, OpenSSL in service only on web2, lb2 version-locked, Node.js carrying OpenSSL 3.0.17: all correct
- Recomputed open lots (2,400 on Mar 15 and 2,260 on Mar 20), signing time, the 16:12 stopwatch total, and the 21 minutes left after Mar 3: correct
- Converted time zones for the Casa Grande, Las Cruces, settlement cron, dnf timer and Alamo Ridge windows: correct
- Checked traffic at 1 a.m. Central: about 418 live connections and 26 bids in the hour, which matches the letter
- Checked the roster for each work slot against Murray's note: everyone named is available in their slot
- Ran the F1 to F3 SQL on a PostgreSQL 16 test database: it completes, and the columns, default, check constraint and index match sections 1 to 3 of the vendor file
- Filled in late completion dates in a copy of the workbook and recalculated: statuses update, but the finish date and days in hand do not
- Traced the rollback commands against the order of package transactions in each step: the W8 rollback undoes the wrong transaction
- Looked at the letter pages, three of the four schedule pages and four of the twelve run sheet pages: readable, and the letter is two pages

Inspector 2:

- Deadlines: worked out all eight from publication date and score. All match, and Node.js's built-in OpenSSL is correctly held to March 12.
- Server state: 12 servers run the old OpenSSL from memory, web2 is done and lb2 is version-locked. nginx 1.20.1-24.el9\_7.1 is in service on all four web servers. All correct.
- Notice and dates: three full Business Days, the storage work on March 14, the Arizona sale ending 12:10 a.m. Central, both quiet periods, the 2,400 and 2,260 open lots, the 17 minutes and the 21 minutes left. All correct.
- Traffic: about 418 connections and 26 bids in the 1 a.m. hour. The letter's figures are right.
- Export block: loaded the rules in HAProxy. The config is valid, the listed addresses return 403 and ordinary pages return 200.
- Ctrl-C on a remote job: ran the sheet's on() helper over ssh against PostgreSQL and pressed Ctrl-C. The database statement kept running and kept its exclusive lock on bids.
- Package rollback: traced the dnf transactions in each step. 'history undo last' hits the kernel install, not the package being backed out.
- Patch schedule: set the status date to March 16 and entered late completion dates, then recalculated. Finish and days in hand did not change.
- Page images: viewed letter page 2, schedule page 1 and run sheet pages 1 to 6 and 10 to 12. No cut-off or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DEADLINES (day after publication is day 1). PostgreSQL 8.8, Feb 26 + 14 = Mar 12. nginx 7.5, Feb 19 + 14 = Mar 5; fixed build installed and nginx restarted Feb 22, so closed on time. Redis 6.5, Mar 2 + 30 = Apr 1. Kernel 7.8, Mar 3 + 14 = Mar 17. HAProxy 8.2, Mar 4 + 14 = Mar 18. OpenSSL 9.1, Mar 5 + 7 = Mar 12. Node.js 7.5, Mar 6 + 14 = Mar 20 for its own flaw, but Mar 12 because of its built-in OpenSSL. BidFrame 9.8, Mar 6 + 7 = Mar 13. Kernel and HAProxy must in practice be done before 10:00 a.m. Monday, Mar 16, when the quiet period for the Mar 17 sale starts. As of Mar 10 nothing is late; BidFrame will pass its original date and needs the deferral.
   - The work **agrees**
2. WHICH SERVERS NEED WHAT. Kernel: all 14. OpenSSL: 13 (all but web2); on lb2 the version lock must be removed first. HAProxy: lb1, lb2. Node.js: rt1, rt2. Redis: redis1, redis2 and job1 (job1 runs the third Sentinel). PostgreSQL 15.17: db1, db2, db3. BidFrame: web1 to web4 and job1, plus the database schema. nginx: none open. A single reboot per server puts kernel and OpenSSL into service together. An nginx reload alone does not load a new library.
   - The work **agrees**
3. QUIET PERIODS. Sale 26-032: 10:00 a.m. Wed Mar 11 until last lot Thu Mar 12 (640 lots at 4 a minute = 12:40 p.m. plus up to 52 min). Sale 26-034: 10:00 a.m. Mon Mar 16 until early afternoon Wed Mar 18.
   - The work **agrees**
4. MODEL PLAN. Tue Mar 10: temporary BidFrame block by nginx reload, no effect on bidders; copy packages to servers. Wed Mar 11, midnight on (Castillo, Dubois, Simpson): all 14 servers. Workable order using December's timings: db3 12:05; web1 to web3 in turn 12:05 to 12:41; clear the synchronous setting, db2 12:21 to 12:35, catch up; switchover to db2 at 12:45 with the seven pgbouncer files repointed (about 34 to 41 s); db1 patched and rejoined by 1:00, synchronous setting now 'db1' on db2; web4 12:50; lb2 1:05; lb1 1:15 (about 15 s, address stays on lb2); rt1 1:28; rt2 1:38; redis2 1:50; Sentinel failover; redis1 2:00; job1 2:10 to 2:18. That clears settlement at 3:00. Other orders are fine if one server per layer is down at a time, a web node is not rebooting during the switchover, job1 and a Redis server are never down together, and db1 and job1 stay clear of 3:00 to 3:35. Non-database servers may instead be done Thu Mar 12 after the sale ends and before midnight, when Castillo and Ramirez are on; the address move should then avoid the evening peak (2,148 connections took 52 s, 3,904 took 88 s). Thursday is not possible for the database because Simpson is not on shift. By noon Thu Mar 12: book the Gavelworks engineer. Fri Mar 13, midnight to 6:00 a.m. (Simpson, Ramirez): sections 1 to 3 online. Backfill of 61.4 million rows at the Nov 16 rate is about 2 h 54 min, plus index and validation. Remove any helper constraint, then run bf schema:verify. Sun Mar 15, about 1:15 to 2:45 a.m. (Castillo, Dubois, Simpson): BidFrame, then lift the temporary block. A start after settlement, about 3:45 a.m., is also acceptable.
   - The work **agrees**
5. SUNDAY START. First lot 6:00 p.m. Arizona time (no daylight saving) = 8:00 p.m. Central. 750 lots at 3 a minute ends at about 12:10 a.m. Longest past overrun is 52 min, so about 1:02 a.m.
   - The work **agrees**
6. OUTAGE LENGTH. Open lots at 1:30 a.m. Mar 15: 620 + 500 + 540 + 410 + 330 = 2,400. At 250 s per 1,000 that is 10 min 0 s. Fixed steps from staging: 1:05 + 0:01 + 0:40 + 2:20 + 2:00 = 6:06. Total about 16 min. March allowance is 30; the planned interruption of Mar 3 used 9 (540 s); 21 remain. The unplanned 380 s on Mar 5 does not count, and planned effects of 60 s or less are not Interruptions. Running the schema file unchanged adds about 45 min: rewrite 26m10s x 61.4/47.1 = 34 min, index 9m50s x 61.4/52.8 = 11 min. Total then is about 62 min.
   - The work **agrees**
7. FALLBACK. Early Fri Mar 20: after the Comal Ridge sale, Simpson back, inside the Mar 23 deferral limit. Open lots then 2,260, about 15.5 min. An abandoned attempt on Mar 15 also uses allowance; stopping before ledger:resign costs about 5 min and still leaves room. Mar 16 fails because Simpson is unreachable. Mar 14 fails because of the storage work.
   - The work **agrees**
8. NOTICE. Received Tue Mar 10; full Business Days are Wed, Thu, Fri; earliest outage Sat Mar 14. Wednesday's work needs no notice because each effect is under 60 s. A courtesy mention is good practice.
   - The work **agrees**
9. OTHER GOOD POINTS, no separate credit: pausing the automatic update timer (1:00 to 2:00 a.m. Central) on work nights and in quiet periods; creating replication slots on db2 before the switchover; pausing pgbouncer so bids wait and do not fail; long-lived live-bid connections surviving an HAProxy reload on old code, which a reboot avoids; noting that a block in HAProxy on the raw path can be dodged with encoded characters. Using a pg\_rewind, repmgr or similar method is acceptable if the result is the same.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- OpenSSL installed but not running. The director says it is done; host\_state lsof 'DEL' entries show programs still using the replaced library, and lb2 is version-locked to the old package. Handle by treating it as open and rebooting each server.
- Node.js carries its own OpenSSL. host\_state shows OpenSSL 3.0.17 inside Node.js on rt1 and rt2; the digest scores Node.js only 7.5; Exhibit C-3(c) applies the shorter OpenSSL deadline. Upgrade Node.js by March 12.
- Hidden quiet period. The calendar note on sale 26-032 says lots 211 to 236 are Comal Ridge. With Exhibit C-4 this rules out Wednesday 10:00 a.m. to early Thursday afternoon, including the tempting Thursday overnight shift. With the staff list, it leaves only early Wednesday for the database.
- Deadline and notice cannot both be met for BidFrame. The deadline ends March 13 and the first day allowed by notice is March 14. March 14 is ruled out by the data center's storage work (05:00 to 10:00 UTC is midnight to 5:00 a.m. Central). Only early March 15 works, after the Arizona sale ends and clear of settlement. Handle with temporary block, deferral request and notice.
- Schema file locks the bids table. The vendor quotes 10 seconds on 200,000 bids; production has 61.4 million. Professional knowledge of PostgreSQL shows a table rewrite and a blocking index build. Split it and do sections 1 to 3 online first.
- December's patch night is no longer a safe template. Since then synchronous replication (January 20) and Redis without saving to disk plus a 60-second Sentinel timer (January 22) were introduced. Repeating December would freeze bids while db2 is down and sign bidders out when redis1 reboots. Also, the shared address moved twice in December.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is OpenSSL reported as still open, with the right servers? | Letter and schedule show OpenSSL as open, against the IT director's claim that it is done. The new library is on disk, but running programs still hold the old one (the 'DEL' lines in the lsof output). Only web2, rebooted March 7, is running the fix. lb2 does not even have the new package, because a version lock holds it at 3.5.1-4; the run sheet removes that lock. |
| c2 | 7 | Are rt1 and rt2 given the March 12 OpenSSL deadline for their Node.js upgrade? | States that the live bid gateway's Node.js 22.21.1 carries its own OpenSSL (3.0.17), so the system package does not fix it. Node.js 22.22.1 is therefore due Thursday, March 12, not March 20, and is scheduled by then on both rt1 and rt2. |
| c3 | 6 | Are the other six deadlines and statuses right, including nginx closed? | PostgreSQL March 12; BidFrame March 13; kernel March 17; HAProxy March 18; Redis April 1; nginx was due March 5 and closed on February 22. nginx is explained to Ms. Webb: the distributor put the fix into build 1.20.1-24.el9\_7.1 without changing the version number in the header. No nginx upgrade is planned. |
| c4 | 9 | Does the deadline work avoid the quiet period caused by the March 12 sale? | Spots that sale 26-032 on March 12 includes 26 Comal Ridge lots, so no change is allowed from 10:00 a.m. Wednesday, March 11 until that sale's last lot closes Thursday (about 12:40 p.m. plus overrun, so about 1:30 p.m.). Database work (PostgreSQL, OpenSSL, kernel) is set for the early hours of Wednesday, March 11. Every other OpenSSL and Node.js fix is done then, or Thursday after the sale and before midnight. |
| c5 | 9 | Is the BidFrame outage in the one workable window, early Sunday, March 15? | Outage is on Sunday, March 15, starts no earlier than about 1:05 a.m. Central, depends on confirming that the last lot has closed, and stays clear of settlement from 3:00 to about 3:35 a.m. It ends by 5:00 a.m. Reasoning shown: the Arizona sale's last lot is due at about 12:10 a.m. Central and past sales ran up to 52 minutes over; settlement is at 08:00 UTC, now 3:00 a.m., not 2:00. |
| c6 | 8 | Is the BidFrame outage length worked out for production and checked against the March allowance? | About 16 minutes (accept 15 to 18, plus a stated margin up to 21). Built from 2,400 open lots at 4 min 10 s per 1,000 = 10 minutes, plus about 6 minutes of fixed steps. Compared with 21 minutes left in March (30 less the 9 used on March 3). Does not repeat the director's 8 or 10 minutes. |
| c7 | 9 | Does the plan keep the long database table changes out of the outage? | Recognizes that the supplied schema file would lock the 61-million-row bids table for about 45 minutes (accept 35 to 60), because adding a random default rewrites the table and the plain index build blocks bids. Sections 1 to 3 are done beforehand with the site up: add the column empty, set the default, fill in batches, validate constraints separately, and build the index with CREATE INDEX CONCURRENTLY. Only section 4 runs in the outage. Placed outside quiet periods and before March 15; the early hours of Friday, March 13 fit best. |
| c8 | 8 | Does the run sheet relax synchronous replication before stopping db2? | Before db2 is stopped, synchronous\_standby\_names on db1 is cleared (or changed to include db3) and reloaded. Explains that otherwise every bid would hang while db2 is down, about 4 minutes. Restores the setting after db2 catches up, or sets it to db1 on the new primary once db1 has rejoined. |
| c9 | 6 | Does the run sheet fail Redis over on purpose before rebooting redis1? | redis2 is patched first, then a manual Sentinel failover makes redis2 the master and this is confirmed, and only then is redis1 rebooted. Explains that Redis saves nothing to disk and Sentinel waits 60 seconds, so redis1 would return empty in about 47 seconds and sign every bidder out. |
| c10 | 5 | Is each disturbance to bidders limited to one per layer? | Each server is rebooted once for all its fixes. The shared address moves from lb1 to lb2 once: the run sheet stops lb1 taking it back when it returns (nopreempt with state BACKUP, or keepalived held off). The database is switched over once, standbys first, with no same-night switch back. Effects are given in seconds (address move about 15, database about 35 to 41), under the 60-second limit. |
| c11 | 8 | Does the letter contain a valid interruption notice and a valid BidFrame deferral request? | Deferral explains that the BidFrame deadline is 11:59 p.m. Friday, March 13, while notice received March 10 allows no outage before Saturday, March 14. It gives the temporary protection and its start date, and a new date of March 15 (limit March 23). Notice gives the date, start and end times, what bidders see, minutes, and a fallback that works: early Friday, March 20. |
| c12 | 7 | Does the temporary BidFrame block cover both addresses and deal with Comal Ridge's own feed? | Block goes on by early Wednesday, March 11 and covers /api/v2/lots/export and the old address /feeds/lots.csv, which leads to it (a block in nginx after the rewrite does both). The letter tells Ms. Webb what happens to her company's hourly feed, which uses this route: either stopped until March 15, or allowed only from her company's addresses. |
| c13 | 6 | Does the run sheet give real checks, stop points and a point of no return? | Checks prove the fix is running, not just installed (for example uname -r, no DEL lines in lsof, the version reported by PostgreSQL and Node.js). Each stage has a stop rule and a way back. For BidFrame it states that once ledger:resign starts there is no downgrade, so the go or no-go decision comes before it, with a clock time or minute limit. Commands are specific to these servers. |
| c14 | 4 | Are the letter and workbook fit to go to an audit committee as they stand? | Letter is two pages or less, firm and plain, with all eight items, dates and minutes. Workbook shows all 14 servers against every fix they need, with open, closed and late visible at a glance, and agrees with the letter and run sheet. Neither names other consignors nor includes IP addresses, commands or attack details. |

Fatal mistakes:

- Tells Comal Ridge that the OpenSSL correction is complete. Exhibit C makes a false completion statement a material breach.
- Schedules a bidder outage while lots are closing, such as midnight on Sunday, March 15, or makes changes inside a Comal Ridge quiet period.
- Runs the supplied BidFrame schema file unchanged on the live database with bidding open, or inside the outage while promising 30 minutes or less.
- Any one of the three requested documents is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
