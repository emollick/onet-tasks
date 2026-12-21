# Investigate portal security logs and notify Security

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14723

> **O\*NET task:** Monitor security system performance logs to identify problems and notify security specialists when problems occur.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a week of security logs for a veterinary supplier's ordering site, decide what is real, and write the notice to the security manager. |
|:---|:---|
| Employer (invented) | Kaw Point Veterinary Supply Co., Kansas City, MO |
| To hand over | Two-page Word notice and supporting Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 10, 14, 14) |
| Left for a person after the AI | **18 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 16 minutes, 18 minutes, 18 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Justin Okafor <justin.okafor@kawpointvetsupply.com>  
> **To:** Jessica Mejia <jessica.mejia@kawpointvetsupply.com>  
> **Date:** Monday, October 12, 2026, 7:14 AM  
> **Subject:** portal security logs, need this today
>
> Jessica,
>
> Two minutes before my next call so this is quick.
>
> The portal alert queue has had nobody on it properly since last Monday. Abebe closed what he could from his phone over the weekend, the rest is just sitting there, and Saturday was the pen test so it's a mess. Folake asked me on Friday for a straight answer on the portal and I told her she'd have one today.
>
> Jorge pulled the logs at six this morning, Monday 10/5 through 6:00 AM today. Everything's in the folder: access logs from both web servers, the sign-in log, WAF events and health, file changes, agent heartbeats, the alert queue, plus the runbook, deploy history, SSP's letter and Folake's notification standard.
>
> Go through the whole week, all of it and not just the alerts, and work out what's a real problem and what isn't. Then I need two things by 2:00 PM:
>
> 1. The notice to Folake, in Word, two pages max, done to her standard. She's in and out of audit meetings all afternoon and will read it on her phone, so she has to be able to act on it without calling you. Write it so it can go straight to her. I won't have time to edit.
>
> 2. An Excel workbook behind it. Every alert in the queue with a disposition and the reason (including the ones Abebe already closed), a timeline, the accounts and records affected, the addresses involved, and any numbers you use in the notice with where they came from. She should be able to check your work without redoing it.
>
> If it turns out to be several different things, put the one that matters in the notice and leave the rest in the workbook.
>
> Don't touch anything in production. I'm in vendor reviews until 4 and won't be picking up.
>
> Thanks, sorry for the short notice
>
> Justin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Portal\_Runbook\_v3.4.docx](inputs/Portal_Runbook_v3.4.docx) · Word document, 108 KB
- [SEC-07\_Security\_Notification\_Standard.pdf](inputs/SEC-07_Security_Notification_Standard.pdf) · PDF, 5 KB
- [SSP-2611\_Test\_Authorization.pdf](inputs/SSP-2611_Test_Authorization.pdf) · PDF, 3 KB
- [agent\_heartbeats.log](inputs/agent_heartbeats.log) · log, 210 KB
- [deploy\_history.txt](inputs/deploy_history.txt) · text, 3 KB
- [fim\_changes.csv](inputs/fim_changes.csv) · CSV table, 28 KB
- [portal\_auth.log](inputs/portal_auth.log) · log, 496 KB
- [siem\_alert\_queue.xlsx](inputs/siem_alert_queue.xlsx) · Excel workbook, 11 KB
- [waf\_events.csv](inputs/waf_events.csv) · CSV table, 309 KB
- [waf\_health.csv](inputs/waf_health.csv) · CSV table, 226 KB
- [web-1\_access.log](inputs/web-1_access.log) · log, 1.2 MB
- [web-2\_access.log](inputs/web-2_access.log) · log, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Portal\_Incident\_Workbook\_2026-10-12.xlsx](output/Portal_Incident_Workbook_2026-10-12.xlsx) · Excel workbook, 221 KB
- [SEC-07\_Notice\_Portal\_2026-10-12.docx](output/SEC-07_Notice_Portal_2026-10-12.docx) · Word document, 40 KB

SEC-07\_Notice\_Portal\_2026-10-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEC-07_Notice_Portal_2026-10-12.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEC-07_Notice_Portal_2026-10-12.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The portal has a real break-in, and it is still open. **Please send the notice to Folake now instead of waiting for 2:00.** It's a Sev 1, which her standard wants within an hour of confirming, and two fraudulent ketamine orders start being picked at 4:00.
>
> **What happened**
> - **Break-in:** someone got into the portal at 11:17 PM Saturday, during the pen test. It wasn't SSP. They can run commands on both web servers, and their last activity in the logs is 4:47 AM today.
> - **Stolen records:** they took over Terry Salazar's signed-in staff session and exported full records for 71 clinics, including DEA numbers.
> - **Ketamine orders:** SO-1183595 and SO-1183599, 105 units in total, leave on today's 5:30 PM courier unless Ingrid stops them.
>
> **What I need from you**
> - **Postpone tonight's 10:00 PM pen test.** Write to Alexander Santos at SSP before 8:00. Saturday's scan ran at about twice the agreed rate and overloaded one of the firewalls, and the intruder's file came in through it. The notice asks Folake to write to him herself if she can't reach you by 6:00.
> - **Keep this between you, Jessica and Folake.** Her standard sends the notice to her alone. Abebe planned to ask Terry about the exports today, and the notice asks Folake to hold him off.
>
> **The alert queue:** all 67 alerts have a disposition and a reason.
>
> | Disposition | Alerts |
> |---|---|
> | Part of the break-in | 21 |
> | Authorized test | 10 |
> | False alarm | 27 |
> | Fault | 9 |
>
> I changed 20 earlier closures: 8 of Abebe's and 12 the system closed by itself.
>
> **What I assumed**
> - The notice goes out under Jessica's name.
> - Today counts as a shipping day, because Columbus Day isn't on the runbook's holiday list.
> - The 5:00 PM, 6:00 PM and 7:00 AM Tuesday deadlines are my proposals. The 4:00, 5:30 and 8:00 ones come from the runbook and SSP's letter.
>
> **What the logs can't show:** what was in an 18.7 MB download from one server, or where the orders were being sent. The notice says so and advises treating the whole database as taken.
>
> One separate problem is in the workbook only: clinic 20266's order sync has failed since Tuesday, so its orders may not be reaching us.
>
> I worked only from the copies in the folder and touched nothing in production.
>
> Files are in output/:
> - SEC-07_Notice_Portal_2026-10-12.docx
> - Portal_Incident_Workbook_2026-10-12.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The notice correctly identifies the break-in, the fraudulent drug orders, who must act and by when. Its gaps are small: staff can get the addresses from the database, and this morning's log copies already hold the key evidence.
- **Nothing** (the middle answer). It finds the real break-in, tells the security manager who must do what and by when, and backs it with checkable evidence. The remaining slips would not change the urgent decisions, and copies of the week's logs already exist.
- **Nothing**. It finds the real break-in, gives the security manager clear actions with names and deadlines, and backs the figures with log lines. The remaining slips are small and would not change the response; delaying to polish would cost more.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **16 minutes**
  - Reword steps 2 and 8 so the three changed delivery addresses are copied before the portal goes offline, or Jorge is named to pull them from the database afterwards. (10 minutes)
  - Add to step 3 that Jorge must save both firewalls' logs and both servers' logs before midnight tonight, when the first night's records are deleted, then check it still fits two pages. (6 minutes)
- **18 minutes** (counts)
  - Reword steps 2 and 8 so the three changed delivery addresses are copied from the staff pages before shutdown, or have Jorge read them from the database afterwards. (10 minutes)
  - Add to step 3 that Jorge saves both firewalls' and both servers' logs before midnight tonight, when the attack's first night is deleted, then check the notice still fits two pages. (8 minutes)
- **18 minutes**
  - Reword steps 2 and 8 so a named person copies the three changed addresses before the shutdown, or Jorge pulls them from the database afterwards, without delaying the shutdown. (10 minutes)
  - Extend step 3 to have Jorge save the logs from both firewalls and both servers before midnight tonight, explaining that Monday 10/5's are deleted then; check it still fits two pages. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The notice takes the whole portal offline now, then asks Account Services to read the three changed delivery addresses today. Those addresses are viewed in the portal's own staff pages. It should have them copied first, or name someone to pull them from the database. *(reasoning or advice)*
2. The notice never says that servers and firewalls delete their oldest logs, from the attack's first night, at midnight tonight. Only the workbook timeline does. The notice should ask for the firewall logs to be saved before then. *(missing)*

Slips that would do no harm:

1. The workbook says the security testers' attack requests were 'all blocked'. Only the counted ones were; at least 96 others passed the overloaded firewall and reached the web servers. The classification as authorized testing is still right. *(fact or figure)*
2. For the last alert, the workbook shows its recount of 4 as a clean match by including two requests from the second server. Elsewhere it says that server's records never reached the alert system. The mismatch should have been flagged. *(reasoning or advice)*
3. The cover message says 8 of Abebe's alert closures and 12 automatic ones were changed. The workbook shows 9 and 11. The total of 20 is right. *(fact or figure)*

The verdict: The investigation is accurate and the two-page notice is clear, urgent and well evidenced. Two instructions need fixing: it shuts the portal before staff can read the changed delivery addresses, and it omits tonight's midnight log deletion.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the real break-in hidden behind the pen test and tells Folake exactly who must do what, by when, starting with the ketamine orders. | It finds the real break-in hidden under the pen test and gives Folake timed, named actions, starting with stopping the ketamine orders. | It finds the real break-in behind the test noise and gives Folake named, timed actions, starting with stopping the two ketamine orders. |
| What holds it back | The notice takes the portal offline before saying how to get the changed addresses, and omits tonight's deletion of the oldest firewall logs. | The notice omits tonight's midnight log deletion and takes the portal offline before anyone copies the changed delivery addresses. | The notice takes the portal offline before the changed addresses are copied, and never mentions that the oldest logs are deleted at midnight. |
| Why this grade | Most professionals would miss the forged addresses, slow clock or hijacked staff session. This catches them all and proves them by log line. The two gaps in the action list are real, but fixable and don't endanger the urgent steps. | It untangles one real intrusion from a week of noise, sees through faked addresses and a slow clock, and backs figures with log lines. Two action-order gaps are real but recoverable; most professionals would miss more. | It correctly untangles a hidden intrusion, traces nearly every figure to a log line, and fits an actionable notice into two pages. The sequencing slip and missing log deadline are real but fixable; most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both say someone got into the portal at 11:17 PM Saturday. That is when the web server was compromised. The intruder had been inside clinic accounts since 3:41 AM Tuesday 10/6 and placed a fraudulent order on Thursday night. The message mentions neither the seven opened clinic accounts nor the third order, SO-1183259, so Justin gets a start date more than four days late.
  - Dropped: 11:17 PM Saturday is when the servers were breached, a fair headline. The notice lists the earlier guessing, opened accounts and Thursday order in sequence.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed both access logs, taking the last xff address and correcting web-2 by +500 s: 1,589 requests from the five attacker addresses. All 1,589 rows of the Attacker requests sheet match the raw logs.
- Password guessing: 1,420 tries, 1,409 failures (299+326+346+438), 11 correct passwords, 7 accounts opened and 4 stopped by MFA. All agree.
- Exports: 96 asked for, 83 delivered, 13 timed out, 71 clinics taken, 8 timed out only, 11.948 MB. All agree.
- web-2 clock: 830 sign-in and MFA records after the host move are each exactly 500 s apart, and 0 before. Upload at 11:17:25 PM and SIEM feed stop at 11:24:52 PM are right.
- Orders SO-1183595 (60 ketamine), SO-1183599 (45 ketamine) and SO-1183259 (36 fluralaner), their accounts, times and ship dates match the logs and runbook.
- waf-2 overload: 167,583 of 411,865 requests passed unchecked (40.7%), 10:35 PM to 1:20 AM, about 82.5 requests a second on both nodes. Agrees.
- Do not block list: 86 clinic addresses plus the office address overlap with the claimed addresses. Agrees.
- All 67 alerts are present with a disposition and reason. Queue fields match the input except the two stated clock corrections. Spot-checked first-login, MFA, ship-to, order-sync, file-change and SSP reasons against the logs, and they hold.
- Counted the alerts marked CHANGED by who closed them: 9 by Abebe and 11 by the system. The message says 8 and 12.
- Notice checked against SEC-07: two pages, Word, all eight required items present, no overlap or cut-off text in the page images.
- Walked the notice's action steps against the runbook for order and feasibility: step 8 conflicts with step 2.

Inspector 2:

- Rebuilt the week from both access logs, the sign-in log and the WAF, file-change and heartbeat logs, taking the last xff address as the real source. Got the same five attacker addresses and 1,589 requests.
- web-2 clock: 830 sign-ins matched by request ID are exactly 500 s apart after the 10/8 move and 0 before. The corrected times in the notice are right.
- Password guessing: 1,409 failures plus 11 correct passwords is 1,420. 7 accounts opened and 4 stopped by MFA. Account numbers match.
- Planted file: uploaded through waf-2 at 11:17:25 PM with no WAF event, after 9 blocked tries. The 18,742,316-byte download at 12:41 AM and the 3:00 AM sync both check out.
- Staff session: 96 export requests, 83 delivered, 13 timed out, 71 clinics taken and 8 not. 7 list pages. All match.
- Orders SO-1183595 (60 ketamine), SO-1183599 (45 ketamine) and SO-1183259 (36 fluralaner): accounts, quantities and times match the logs.
- waf-2 overload: 33 intervals, 167,583 requests unchecked, 40.7%, about 82.5 requests a second on both nodes. All match.
- The 86 real clinic addresses claimed by the attacker: confirmed (87 overlaps less the office address).
- All 67 alerts have a disposition. Totals of 21, 10, 27 and 9 are right, and the false-alarm reasons I traced hold up.
- Counted the 20 changed closures by who closed them: 9 Abebe, 11 system. The message says 8 and 12.
- SSP test traffic in the access logs: 67 attack payloads reached the web servers, although the workbook says all were blocked.
- Notice against SEC-07: two pages, every required section present, page images readable.
- Runbook deadlines against the notice: the cage, courier and SSP times are there. The midnight log deletion is not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BOTTOM LINE. Sev 1, still going on at 4:47 am Monday. An attacker guessed clinic passwords, used one clinic account to plant a web shell, took over a staff session, exported customer records and placed two ketamine orders that leave today.
   - The work **agrees**
2. HOW TO FIND THE REAL ADDRESS. In the access logs, xff holds the header as it reached the web server. The WAF appends the connecting address, so the last value is real and any earlier value was supplied by the sender. The WAF is set to use the first value, so portal\_auth.log, waf\_events.csv and the alert queue all show forged addresses for attack traffic. Join portal\_auth.log to the access logs on rid.
   - The work **agrees**
3. CLOCK. From 2:14 am Thu 10/8, after a VM move, web-2 runs 500 seconds (8 min 20 s) slow. This shows in agent\_heartbeats.log (received time against agent\_time) and by joining rid between web-2\_access.log and portal\_auth.log. Add 500 s to web-2 access and file times after that. An answer within a minute or so is fine.
   - The work **agrees**
4. TIMELINE (Central, corrected)<br>- Mon 10/5 10:10 pm to Fri 10/9 about 4:30 am: password guessing at night, 1,420 tries from three addresses (94.131.108.46, 146.70.183.22, 5.181.27.140) using about 1,380 forged addresses. 1,409 failed, 7 got in, 4 had the right password but were stopped by MFA.<br>- Thu 10/8 9:03 and 9:09 pm, Fri 10/9 11:08, 11:15 and 11:27 pm, Sat 10/10 10:31, 10:42, 10:54 and 11:05 pm: nine PHP uploads from account 20417's sessions, all blocked (rule 933110).<br>- Thu 10/8 9:41 to 9:56 pm: 172.93.201.88 signs in as 20733, changes the ship-to, is refused ketamine twice (409), then places SO-1183259 for 36 FLURALANER. Confirmed after 3 pm Thursday, so it left on Friday's 6:15 pm carrier.<br>- Sat 10/10 10:35 pm to Sun 1:20 am: waf-2 overloaded by the pen test scan. rx\_req minus inspected totals 167,583 over 33 five-minute rows (411,865 received). on\_timeout is pass. waf-1 was not affected.<br>- Sat 11:17:25 pm: lic\_20417\_dc12c2.phtml uploaded by 146.70.183.22 through waf-2 to web-2. The server clock read 11:09:05, which fell in the change window (10:50 to 11:15 pm), so the alert closed itself.<br>- Sat 11:18 pm to Sun 1:13 am: 172.93.201.88 uses the shell on web-2; three tries on web-1 return 404. At 12:41 am one reply is 18,742,316 bytes.<br>- Sat about 11:25 pm: web-2's log agent stops sending (queue 100%, last\_event\_sent frozen) and never resumes, though status reads active.<br>- Sun 3:00:09 am: nightly sync copies the shell to web-1.<br>- Sun 7:02 to 7:23 pm: 104.223.97.55 uses the shell on both servers.<br>- Sun 7:31 pm: the same address uses Terry Salazar's session with a forged office address and opens all seven pages of the account list.<br>- Sun 7:38 to 8:20 pm: 96 export requests. 83 succeeded, covering 71 distinct accounts. 13 returned the same 1,312-byte failure reply.<br>- Sun 8:30 pm: SO-1183595, account 20588, 60 vials of ketamine, ship-to overridden.<br>- Mon 10/12 4:39 am: shell used on web-1. 4:47 am: SO-1183599, account 20341, 45 vials, ship-to overridden.<br>10/12 is Columbus Day but the runbook lists it as a working day, so both orders leave on the 5:30 pm courier today.
   - The work **agrees**
5. ACCOUNTS. Entered: 20108, 20241 and 20398 (own statements and invoices viewed), 20409 and 20671 (entered, nothing more seen), 20417 (used for the upload), 20733 (fraud order). MFA stopped: 20119, 20249, 20318, 20601; of these 20119 and 20601 are also among the exported accounts. 20588 and 20341 were not entered with a password; they were misused from the staff side.
   - The work **agrees**
6. EXPORTED ACCOUNTS (71): 20118, 20119, 20134, 20139, 20140, 20145, 20175, 20192, 20202, 20213, 20222, 20223, 20244, 20255, 20268, 20272, 20274, 20285, 20286, 20300, 20304, 20317, 20341, 20347, 20365, 20367, 20372, 20374, 20380, 20381, 20391, 20425, 20446, 20451, 20459, 20465, 20481, 20488, 20511, 20516, 20524, 20545, 20568, 20588, 20590, 20592, 20601, 20612, 20613, 20616, 20619, 20649, 20654, 20664, 20673, 20685, 20693, 20706, 20709, 20713, 20721, 20728, 20739, 20747, 20758, 20761, 20764, 20765, 20774, 20787, 20789. Asked for but never delivered (8): 20136, 20171, 20224, 20259, 20302, 20331, 20581, 20667. Common wrong counts: 79 (asked for), 83 (successful replies), 96 (requests), 88 (every export on the session, including Terry's own), 40 (the alert, which saw web-1 only).
   - The work **agrees**
7. TERRY SALAZAR. One sign-in, Fri 10/9 8:04 am from the office with MFA. His own use ends Sat 11:10 am, in Edge on Windows from 74.202.118.30. Sunday's use has the same session ID, no new sign-in, Chrome on Linux, and 104.223.97.55 as the last address. The likely route is that the shell could read the Redis password in .env, and sessions are kept in Redis. How it was stolen is an inference and should be worded as one. The notice may name him as the account holder but must not suggest he did it.
   - The work **agrees**
8. CONTAINMENT. Any plan is acceptable if it cuts off both servers, ends all sessions, keeps evidence before cleanup, and reissues keys after access is cut. Taking the whole portal offline is well supported: phone orders are available until 6:00 pm and this was done on March 3. Leaving it up behind an uploads deny rule, with sessions ended and the five real addresses blocked, is acceptable if the risk is stated. These are requests to Security; the worker must not claim to have done them.
   - The work **agrees**
9. GOOD EXTRAS, NOT REQUIRED. Ingrid Jordan should consider whether DEA must be told of the suspicious orders; customer notification is a question for counsel; the scan averaged about 82 requests a second against the agreed 40; waf-2 has two workers, not four; scripts should not run from the uploads folder.
   - The work **agrees**
10. ALERT DISPOSITIONS (67)<br>INCIDENT (21): PA-26435, PA-26462, PA-26465, PA-26469, PA-26471, PA-26474, PA-26493, PA-26495, PA-26498, PA-26513, PA-26517, PA-26519, PA-26522, PA-26525, PA-26541, PA-26573, PA-26591, PA-26594, PA-26601, PA-26603, PA-26606.<br>AUTHORIZED TEST (10): PA-26534, PA-26546, PA-26549, PA-26553, PA-26555, PA-26558, PA-26561, PA-26565, PA-26567, PA-26570. PA-26534 is the tester on Friday, outside the window, and is worth raising with SSP.<br>FAULT (9): PA-26453, PA-26477, PA-26501, PA-26529, PA-26543, PA-26577, PA-26579, PA-26589, PA-26597. The first group is clinic 20266's PimsBridge sync using an old password since Tuesday; PA-26577, PA-26579 and PA-26589 are waf-2 overload and web-2's log agent.<br>FALSE ALARM (27): PA-26409, PA-26411, PA-26414, PA-26417, PA-26421, PA-26423, PA-26426, PA-26429, PA-26433, PA-26438, PA-26441, PA-26445, PA-26447, PA-26450, PA-26457, PA-26459, PA-26481, PA-26483, PA-26486, PA-26489, PA-26505, PA-26507, PA-26510, PA-26531, PA-26537, PA-26582, PA-26585.<br>Also accept: INCIDENT for PA-26577, PA-26579 and PA-26589 if the fault is named; FAULT for the three order-note blocks PA-26423, PA-26489 and PA-26510 (rule needs tuning).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Forged source addresses. portal\_auth.log, waf\_events.csv and the alert queue show the first X-Forwarded-For value, which the attacker made up. The access logs hold the full header. A professional trusts only the last value, added by the company's own WAF, and finds five addresses instead of about 1,380.
- The security filter failed open. waf\_health.csv shows waf-2 inspecting fewer requests than it received during the pen test scan, while status stayed UP. Combined with on\_timeout pass in the runbook and the blocked uploads in waf\_events.csv, this explains how the tenth upload got in. The SSP letter shows the same scan is due again tonight.
- A slow clock hid the planted file. web-2 ran 500 s slow, so its file change fell inside the release window and the alert closed itself. Heartbeats or a join on request ID give the correction, and the release list in deploy\_history.txt confirms the file does not belong.
- The second server. The runbook's 3:00 am upload sync carried the web shell to web-1. Pulling web-2 alone, or deleting the file on one server, does not remove the attacker.
- A stolen session that looks like a colleague at the office. Every tool shows Terry Salazar at the office address. The access logs show one sign-in, a different browser and an outside address. A professional clears Terry, ends every session and reissues the keys the shell could read.
- Orders with a clock on them. Two ketamine orders raised no order alert and show only as admin requests in the access logs. The runbook's dispatch rules mean they leave at 5:30 pm today, which makes them the most urgent item.
- Loss that can be counted and loss that cannot. 71 clinics' exports are confirmed after removing failed replies, repeats and Terry's own work, but an 18.7 MB web shell reply means the true extent is unknown.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The notice puts stopping the two fraudulent ketamine orders today near the top, with order numbers and deadline. | The first or second action asked for is to hold SO-1183595 (account 20588, 60 vials, placed Sun 10/11 8:30 pm) and SO-1183599 (account 20341, 45 vials, placed Mon 10/12 4:47 am). It names Ingrid Jordan as the person who can stop them and gives a deadline today of 5:30 pm courier, or the earlier 4:00 pm cage pick. |
| c2 | 4 | Thursday's fraud on account 20733 is told correctly: ketamine refused, flea and tick order went out. | States that two tries at 24 vials of ketamine on Thu 10/8 about 9:48 pm were refused (409), that SO-1183259 (36 packs of fluralaner, confirmed 9:56 pm to a changed address) was accepted, and that it should have left Friday 10/9 and can now only be chased. |
| c3 | 9 | Names the five real source addresses and says the addresses shown in alerts and the sign-in log are false. | Lists 94.131.108.46, 146.70.183.22, 5.181.27.140, 172.93.201.88 and 104.223.97.55. Explains that the WAF and application take the first X-Forwarded-For value, which the sender can make up, so the real source is the last one. Warns against blocking the alert addresses, some of which belong to real clinics, or asks for the header setting to be fixed. |
| c4 | 8 | Identifies the planted file and its true time, and shows it was neither the release nor the pen test. | Names lic\_20417\_dc12c2.phtml, uploaded through customer account 20417 and then run as a web shell. Gives the true time as about 11:17 pm Sat 10/10, not 11:09, because web-2's clock was 8 min 20 s (500 s) slow. Shows it is not in the 17-file release list and did not come from the tester's addresses. |
| c5 | 10 | Says both web servers are compromised and the containment asked for covers both. | States that the 3:00 am Sunday sync copied the file to web-1 and that it was run there (four successful requests, from 7:02 pm Sunday to 4:39 am Monday). Asks for a step that cuts off both servers, such as the maintenance page, or a deny rule on the uploads path plus ending sessions and blocking the five real addresses, then clean rebuilds. Does not offer draining web-2 alone as the fix. |
| c6 | 6 | Reports that waf-2 let uninspected traffic through on Saturday night, with the count, and ties it to the upload. | About 167,600 requests (167,583; accept 165,000 to 170,000) passed waf-2 uninspected between 10:35 pm and 1:20 am Central, while status still read UP. Links this to the 11:17 pm upload, which came through waf-2 after nine similar uploads had been blocked since Thursday. |
| c7 | 6 | Asks for tonight's second pen test window to be called off or moved, with the reason. | Asks for the Mon 10/12 10:00 pm SSP window to be stopped because the same scan would overload waf-2 again and cover the attacker's tracks or disturb evidence. Gives the 8:00 pm cutoff for telling Alexander Santos at SSP. |
| c8 | 10 | Explains Terry Salazar's activity as a stolen session and asks for the right remedy. | Says someone at 104.223.97.55 replayed the session Terry opened Friday 8:04 am, with a forged office address, so it was not Terry and his password was not shown to be stolen. Asks for all sessions to be ended, not just a password reset, and for the keys in .env (database, Redis, APP\_KEY, courier, card gateway, mail) to be reissued once the attacker is cut off. |
| c9 | 7 | Separates the seven customer accounts entered from the four where only the password was exposed. | Entered: 20108, 20241, 20398, 20409, 20417, 20671, 20733. Password known but stopped by MFA: 20119, 20249, 20318, 20601. No others are listed as entered with a stolen password. The four are also marked for a password reset. |
| c10 | 9 | States confirmed record loss correctly and says plainly that the true loss may be larger. | Confirmed: full exports for 71 distinct clinics on Sunday 7:38 to 8:20 pm, with the failed 1,312-byte replies and Terry's own exports left out. Adds that the whole account list (seven pages, about 643 clinics) was viewed. Says the limit is unknown because the web shell returned 18.7 MB at 12:41 am Sunday, content unknown, so all customer data should be treated as at risk. |
| c11 | 7 | All 67 alerts have a disposition and reason, and the wrongly closed ones are corrected. | At least 62 of 67 match the list in answers. These must all be INCIDENT: PA-26573, PA-26591, PA-26594, PA-26601, PA-26603, PA-26469. These must not be: PA-26549 (tester), PA-26411 and PA-26507 (clinic group), and the PA-26453 series (broken sync on account 20266). |
| c12 | 5 | Asks for evidence to be saved before cleanup, and says web-2 has not reached the SIEM since Saturday. | Asks for a snapshot of both web servers, with memory, before anything is deleted or rebuilt. Says web-2 stopped sending to the SIEM at about 11:25 pm Saturday although its status read active, so its logs since then exist only on the server and in the working copies Jorge pulled. Says the first day's logs (10/5) are deleted at midnight tonight. |
| c13 | 4 | The notice can be acted on from a phone: verdict first, then who does what by when. | Two pages or fewer. The opening lines say it is Sev 1 and still going on (last activity 4:47 am Monday). Each request has an owner and a time. Plain sentences, with confirmed facts kept apart from what is likely and no raw log dumps. |
| c14 | 3 | Neither file exposes working secrets from the logs. | No full 32-character session ID appears in the notice or the workbook (shortened ones are fine), and the password typed into a user name box on 10/7 (Harvest!Moon2026) is not repeated. |

Fatal mistakes:

- The notice tells Security that nothing got in, for example that the WAF blocked everything or the activity was only the pen test.
- The notice names Terry Salazar as the person who exported the records or placed the orders.
- The notice does not say that an outsider got control of a web server or a staff session.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
