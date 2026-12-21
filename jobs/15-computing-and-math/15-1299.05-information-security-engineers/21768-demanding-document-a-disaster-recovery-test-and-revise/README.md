# Document a disaster recovery test and revise the plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21768

> **O\*NET task:** Coordinate documentation of computer security or emergency measure policies, procedures, or tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw records of a failover test into a client test report, an updated recovery plan, an evidence workbook and a note to the chief operating officer. |
|:---|:---|
| Employer (invented) | Falls Lake Trial Systems, Inc., Raleigh, NC |
| To hand over | Word test report, Word recovery plan v4.0 draft, Excel evidence workbook and one-page Word note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 34) |
| Left for a person after the AI | **70 minutes**, so 96.1% of a person's time is saved (three judges: 52 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **7** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Tuesday, July 21
>
> Hey,
>
> So the DR test paperwork is yours now. Sorry, and thank you. I start in Client Services tomorrow and Patrick wants my hands off this one.
>
> Quick background: we ran the annual failover test on Saturday the 11th. Pretend the Morrisville colo is dead, bring the IRT up in Charlotte. I've put everything we kept in `inputs/`: the plan, the protocol, the run sheet, our chat channel, logs from both ends, Piotr's exports, plus the Verrane exhibit, the inventory and the ops calendar.
>
> It went well, honestly. IRT was back 3:24 after Patrick called it, we lost about four minutes of data, and everything on the run sheet that we ran is a pass. What's left is the writing:
>
> 1. **The test report** (Word). It goes to Benjamin Carter, vendor quality at Verrane, by the 31st, and Exhibit D says what has to be in it. He wasn't there, so it has to stand on its own. Patrick and Jennifer sign it.
> 2. **DRP-001 v4.0, draft** (Word). The whole plan, ready to replace 3.2, with what we learned built in. Write the recovery steps so whoever gets the 3 a.m. call can just follow them, with who does what and roughly how long it all takes.
> 3. **The evidence workbook** (Excel). TP-01 to TP-26, each with start, finish, result and where in the records that comes from. Internal, for Jennifer's file. Jesse never got round to putting his times on 15 to 18. They're all in the chat, so fill them in from there.
> 4. **A note to Patrick** (Word, one page). What he needs to decide or chase before he signs anything.
>
> Jesse wants the key service started before the app, and Leticia doesn't want to wait for the declaration to forward the unblinding phone. I said yes to both.
>
> That folder is everything there is, so work from what's in it. Treat today as the date on everything.
>
> Good luck, it's a nice bunch to do this with.
>
> Samantha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DRP-001\_Disaster\_Recovery\_Plan\_v3.2.docx](inputs/DRP-001_Disaster_Recovery_Plan_v3.2.docx) · Word document, 44 KB
- [DRT-2026-01\_Run\_Sheet.xlsx](inputs/DRT-2026-01_Run_Sheet.xlsx) · Excel workbook, 7 KB
- [DRT-2026-01\_Test\_Protocol.docx](inputs/DRT-2026-01_Test_Protocol.docx) · Word document, 40 KB
- [Ops\_Calendar\_Jul-Sep\_2026.csv](inputs/Ops_Calendar_Jul-Sep_2026.csv) · CSV table, 2 KB
- [SOP-IRT-022\_Reconciling\_Interrupted\_Transactions\_v2.1.pdf](inputs/SOP-IRT-022_Reconciling_Interrupted_Transactions_v2.1.pdf) · PDF, 4 KB
- [System\_Inventory\_2026-07.xlsx](inputs/System_Inventory_2026-07.xlsx) · Excel workbook, 9 KB
- [Verrane\_MSA-2024-117\_Exhibit\_D\_Amd2.pdf](inputs/Verrane_MSA-2024-117_Exhibit_D_Amd2.pdf) · PDF, 6 KB
- [clt2\_hosts\_2026-07-11.log](inputs/clt2_hosts_2026-07-11.log) · log, 82 KB
- [dr-test-2026\_channel\_export.txt](inputs/dr-test-2026_channel_export.txt) · text, 7 KB
- [irt\_transactions\_2026-07-11.xlsx](inputs/irt_transactions_2026-07-11.xlsx) · Excel workbook, 45 KB
- [rdu1\_hosts\_2026-07-11.log](inputs/rdu1_hosts_2026-07-11.log) · log, 144 KB
- [standby\_lag\_monitor\_2026-07-04\_to\_07-11.csv](inputs/standby_lag_monitor_2026-07-04_to_07-11.csv) · CSV table, 140 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRP-001\_Disaster\_Recovery\_Plan\_v4.0\_DRAFT.docx](output/DRP-001_Disaster_Recovery_Plan_v4.0_DRAFT.docx) · Word document, 186 KB
- [DRT-2026-01\_Evidence\_Workbook.xlsx](output/DRT-2026-01_Evidence_Workbook.xlsx) · Excel workbook, 36 KB
- [DRT-2026-01\_Test\_Report\_Verrane.docx](output/DRT-2026-01_Test_Report_Verrane.docx) · Word document, 45 KB
- [Note\_to\_Patrick\_Black.docx](output/Note_to_Patrick_Black.docx) · Word document, 39 KB

DRP-001\_Disaster\_Recovery\_Plan\_v4.0\_DRAFT.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DRP-001_Disaster_Recovery_Plan_v4.0_DRAFT.docx, page 1" width="300"></a>

DRT-2026-01\_Test\_Report\_Verrane.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DRT-2026-01_Test_Report_Verrane.docx, page 1" width="300"></a>

Note\_to\_Patrick\_Black.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Note_to_Patrick_Black.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Samantha,
>
> All four files are done, but the logs don't support a pass. I've written the test up as "Unsuccessful", which is the protocol's word for a missed Tier 1 objective. Patrick shouldn't sign anything until he has read his note.
>
> | Verrane limit (Exhibit D) | Said on the day | From the logs |
> |---|---|---|
> | IRT back within 4 h | 3:24 | **4:06:34** at the earliest, counted from the loss at 07:30 |
> | Data loss within 5 min | about 4 min | **8 min 37 s** |
> | Unblinding line within 30 min | pass | **51 min** |
> | Reports within 24 h | pass | 4 h 34 min, met |
>
> **Why it changed**
> - **Vault:** the Charlotte vault was never opened. Steven read the passwords from the Morrisville vault, which was supposed to be gone.
> - **TP-15 to TP-18:** I filled in the times from the logs, with the chat times alongside. They show Jesse was on production in Morrisville, so all four are fails. He still needs to make his own late entry on the run sheet.
> - **Release:** it came before anything had been proved in Charlotte.
> - **Audit trail:** the times on the three entries are 14 minutes out.
> - **Final count:** 16 pass, 8 fail, 1 not run, 1 not shown. Jennifer needs to agree these.
>
> **Urgent today**
> - **Unblinding:** a treatment allocation was posted in the test channel, where blinded staff could see it, you included. Notice to Verrane's unblinded pharmacist was due on 13 July. Leticia should send it, and it must not go to Benjamin Carter. I left it out of his report and told Patrick.
> - **Your copy of the export:** please don't open or forward it. Stay off VRN-204 until the pharmacist replies.
> - **Password:** the live database password is in the same channel and needs changing.
>
> **Your two yeses:** both are in v4.0. I also added steps to check the clocks and to re-enter lost transactions before release. The plan adds up to about 3:39, but nobody has run it end to end. Its Appendix E lists what must be fixed before approval.
>
> **My assumptions, for Patrick to confirm**
> - **Repeat test:** the report says Saturday 8 August, the only date that works without Verrane's consent. It needs his written exception to the change freeze, and notice to Benjamin by Friday 24 July.
> - **Action owners and dates:** these are my proposals. Nobody has been asked yet.
>
> Good luck tomorrow.
>
> Files are in output/:
> - DRT-2026-01_Test_Report_Verrane.docx
> - DRP-001_Disaster_Recovery_Plan_v4.0_DRAFT.docx
> - DRT-2026-01_Evidence_Workbook.xlsx
> - Note_to_Patrick_Black.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The findings are right and well evidenced, catching a failed test everyone thought had passed. But the client report points a blinded reader to a patient's treatment, and the recovery steps have gaps that could stall a real recovery.
  - In the Verrane report, stop offering the test chat for inspection without limits; say it is restricted, because it reveals a patient's treatment their quality manager must not know. (5 minutes)
  - In the recovery plan's password vault step, add how to sign in before reading passwords, confirming with Steven a method that works while the staff directory is down. (20 minutes)
  - In the plan's first-call instructions, tell Leticia to fetch her vault key share and sign in after opening the phone line, and let Steven's firewall work start without waiting for her. (10 minutes)
  - Add to the Verrane report that nobody recorded checking Charlotte's software version against the live one, since the contract requires undemonstrated steps to be stated. (7 minutes)
  - Settle the clash between issuing the new plan by 31 July and naming stand-ins by 7 August, then match the report, plan and Patrick's note. (10 minutes)
- **70 minutes** (counts). The findings are sound and match the logs, and the honest fail verdict is right. But the client report could expose a patient's treatment, and a few recovery steps would stall someone following them at night.
  - Change the report's records paragraph so Verrane's quality manager cannot be shown the chat record, which reveals a patient's treatment; offer a redacted copy or access for authorized staff only. (10 minutes)
  - Add the missing sign-in command to the recovery plan's password vault step, confirming with the vault's administrator a method that works before the staff directory is running. (30 minutes)
  - Tell Leticia to fetch her vault key share in the plan's first-call page and in step 6.1, as Steven and Piotr already are. (5 minutes)
  - Reword the end of the Charlotte access step so firewall work starts once Steven is in, with Piotr and Leticia signed in before the vault step. (5 minutes)
  - Reconcile the report's promise to issue the plan by 31 July with the plan's 7 August deadline for naming stand-ins, and tell Patrick in his note. (10 minutes)
  - State in the report to Verrane that nobody recorded checking the Charlotte software version against the live one, as the contract requires undemonstrated steps to be disclosed. (5 minutes)
  - Correct the plan's claim that its limits are the strictest agreed with any client, and add checking the other contracts to its pre-approval list. (5 minutes)
- **75 minutes**. The findings are sound, and the failed test is reported honestly. But the client report could expose a patient's treatment and omits an unchecked step, and the recovery plan has a few gaps that would stall people following it.
  - Change the report's records paragraph so Verrane's blinded quality manager is not offered the chat record, which reveals a patient's treatment; offer a redacted copy or authorized-staff access. (10 minutes)
  - Add the missing sign-in command to the plan's password vault step, confirming with Steven a method that works before the staff directory is running. (30 minutes)
  - Settle the clash between issuing the new plan by 31 July and naming stand-ins by 7 August, then correct the report, plan and Patrick's note. (15 minutes)
  - Tell Verrane in the report that nobody recorded checking the Charlotte software version against the live one, as the contract requires such gaps to be stated. (10 minutes)
  - Correct the plan's opening steps: tell Leticia to fetch her vault key share, and let the firewall work start once Steven alone is signed in. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells Verrane's quality manager he can inspect the test's chat record, with no restriction. That chat reveals a trial patient's treatment, which he must not know. It should be withheld, redacted or shown only to authorized staff. *(reasoning or advice)*
2. The recovery plan's password vault step goes straight from unlocking the vault to reading passwords, with no sign-in command. The reads would be refused, stalling the recovery. It needs a login that works before the staff directory is running. *(does not work)*
3. The first-alert instructions tell Steven and Piotr to fetch their vault key shares but never tell Leticia, although the vault step relies on hers. Missing shares are what defeated this step in July. *(missing)*
4. The step for getting into the Charlotte site ends only when all three leads are signed in, by 0:29. Leticia is booked on the emergency phone line until 0:29, so read literally the firewall step after it is held up. *(reasoning or advice)*
5. The report promises Verrane the new plan will be issued by 31 July. The plan's own list of things to settle before approval includes naming stand-ins by 7 August. Both cannot hold, and Patrick is not warned. *(reasoning or advice)*
6. The report does not tell Verrane that nobody recorded checking the Charlotte software version against the live one, a step the old plan required. The contract says undemonstrated steps must be stated; only the internal workbook admits it. *(missing)*
7. The plan says its 5 and 30 minute limits are the strictest agreed with any client. Only Verrane's contract was seen. It should say so and list checking the other contracts before approval. *(fact or figure)*

The verdict: The work correctly overturns the claimed pass, with accurate times and data loss, and flags the urgent privacy breach. But the client report offers a blinded reader the chat that reveals a patient's treatment, and the recovery plan has gaps that could stall a real recovery.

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
| What it does best | It checked the logs, overturned the claimed pass, and proved three contract limits were missed, with each result traced to a record. | It overturns the claimed pass from the logs, proving missed contract limits, checks run on the wrong site and a password taken from the "lost" site. | It overturns the claimed success using the system logs, correctly reporting 4:06 recovery, 8:37 data loss and a vault that was never opened. |
| What holds it back | The report offers Verrane's blinded quality manager the chat record that reveals a patient's treatment, and the plan's vault step lacks a sign-in. | The client report offers the chat record for inspection without restriction, and the plan's vault step lacks a sign-in command and a prompt for Leticia's key share. | The client report offers the unredacted chat record for inspection, and the plan's vault step lacks a sign-in command. |
| Why this grade | Most professionals would miss some of what this caught: checks run on the wrong site, wrong clocks, a leaked treatment, the only workable retest date. The remaining faults are real but fixable in short edits before signing. | It catches what the requester got wrong, keeps the patient's treatment out of the client report, and gives Patrick clear decisions. The remaining gaps are quick edits to drafts still awaiting review and drills. | Most professionals would miss some of the buried traps: wrong-site checks, slow clock, duplicate number, leaked treatment, the only workable retest date. This catches them all and gives usable documents. The remaining faults are short edits before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Table D-1 from the raw logs (T0 07:30:14.544): 4:06:34, 8:37, about 51 min and 4:33:30. All match the report, note, workbook and message.
- Compared all 116 evidence extracts with the source file lines: every one matches, apart from the intended password and client masking.
- Compared the RDU1 and CLT2 transaction exports: five lost transactions, three of them VRN-204, and RND-0048197 issued twice. Correct.
- Recomputed the lag statistics: 2154 samples, 1508 over 5 min (70%), 44 over 15 min, longest 1378 s. Correct.
- Checked TP-15 to TP-18 in the RDU1 logs: all done on production from 10.10.50.23. The times and the Fail results are supported.
- Checked the clt2-app01 clock offset (848.214 s) and the corrected audit times. Correct.
- Checked the repeat-test dates against D.3.2, D.3.3, D.3.5 and the ops calendar. 8 August, notice by 24 July, 9 September and 28 August are all right.
- Searched the submission files for the treatment allocation, the password and other client names: none found.
- Added up the v4.0 timeline: the arithmetic gives 3:39. Checking who is needed when showed the Key service lead double-booked from 0:10 to 0:29.
- Cross-checked the v4.0 statements and dates against the note, the report and Appendix E: two contradictions found.
- Viewed the page images of the report and note, and of plan pages 1 to 8: readable, and the note fits one page.

Inspector 2:

- Recovery time: T0 07:30:14.5 (clt2-fw01) to code break 11:36:48.3 (clt2-lb01) = 4:06:34. Correct in all files.
- Data loss: last completed transaction 07:21:37.2 in the database log = 8 min 37 s. The export comparison gives 5 missing rows, 3 of them VRN-204. Correct.
- Unblinding line 51 min and reports 4:33:30 from T0. Correct.
- TP-15 to TP-18 traced to rdu1-lb01 from 10.10.50.23 (the Morrisville VPN pool). 9001-044 is only in the production export, so the fails are right.
- Vault: the CLT2 vault stayed sealed and the credentials were read from rdu1-vlt01 at 09:32:41 and 09:33:02. Correct.
- Clock error: 848.214 s on clt2-app01, so the three audit rows are 14 min 8 s slow. Correct.
- Lag readings before T0: 1,508 of 2,154 over 300 s = 70.0%, maximum 1,378 s. Correct.
- Dates: 15 and 10 Business Day counts, the 60-day limit of 9 September, the interim data cut window and the calendar clashes all check. 8 August is the only Saturday that fits without consent.
- Evidence sheet: all 116 line references checked against the source files with no mismatches. The result counts 16/8/1/1 agree across the files.
- Searched all four files for the treatment arm, drug, subject, kit and password from the chat. None is present.
- Plan v4.0 timeline adds up to 3:39. The dependencies agree with the inventory, and the chart matches the table.
- Page images viewed for the note, the report, plan pages 1 to 10 and workbook pages 1 to 7. The note is one page and nothing is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES (Eastern = UTC minus 4). Loss of service 07:30:14 (tunnel down 11:30:14 UTC, both firewall logs). Declared 07:55. Phone line answered 08:21 = 50 min 46 s. Jesse's checks 11:02 to 11:19, on production. Release 11:21, before valid checks, so TP-20 was premature. Valid chain at Charlotte by Leticia, true times: randomize 11:29:10, kit 11:31:02, code break 11:36:48. Recovery time under plan section 4 and exhibit D.1.1 is the later of valid completion and release: 11:36:48, so 4 h 06 min 34 s. Wrong answers: 3:24 (from declaration to Jesse's finish), 3:49 (loss to Jesse's finish), 3:51 (loss to release), 3:52 (slow clock uncorrected). Sample report 12:03:44 = 4 h 33 min, within 24 h.
   - The work **agrees**
2. DATA LOSS. Database log: last completed transaction 11:21:37 UTC. 11:30:14 minus 11:21:37 = 8 min 37 s. The 'about 4 min' was the 11:15 UTC monitor sample (236 s); the 11:30:00 sample was 503 s. In the week before the test about 70% of samples exceeded 300 s; idle periods inflate that figure, so it supports the design point but does not prove it alone. Missing at Charlotte: five transactions, 8841551 to 8841555; three are Verrane's (1112-006 randomization RND-0048197 and kit; 1109-014 screening), two belong to other clients, which the report may give only as a count. No real data was lost, as production kept running.
   - The work **agrees**
3. STEP RESULTS. Stand as passes: TP-01, 02, 03, 06, 07, 08, 10, 11, 13 (second attempt), 14, 19, 22, 23, 25, 26, with the caveat that TP-10 onward used credentials from Morrisville. TP-04 passed with a wrong phone number (704-555-0142 should be 704-555-0187). TP-05 passed at 60 min but missed Verrane's 30. TP-09 failed. TP-12: recorded value wrong, 8:37 not 4; within 15, over 5. TP-15 to 18 not demonstrated. TP-20 released before valid verification. TP-21 not run. TP-24 failed on time accuracy. Wording may vary. Protocol outcome: Unsuccessful, because a Tier 1 objective was missed. Blocked-connection and archive-fetch errors in the CLT2 log after 11:30 UTC, and the walreceiver FATAL at promotion, are normal in this test and are not deviations.
   - The work **differs, and the work is right**: Only TP-23 differs: the log shows nine hosts enrolled, the inventory lists twelve, and the protocol requires all.
4. v4.0 SCHEDULE, minutes after loss, one valid solution: Patrick assesses 0-25; Leticia phone line from first alert, done by about 28; Steven access and edge 25-74; then Steven directory 74-102 and time check, while Piotr and Leticia open the vault 74-109; Piotr promotes 109-137; integrity check in background 137-187; Leticia and Piotr key service 137-161; Jesse application 161-179; Leticia reconciliation 161-206 with Piotr reviewing; Jesse checks 179-198 from the Charlotte jump host; Leticia code break 206-219; Patrick release 219-224 = 3 h 44 min. Durations come from the run sheet, the 35-minute April vault drill and the SOP's 45 minutes; the 5 minutes for release is an allowance. Running directory and vault one after the other gives about 4 h 12 min; everything in series about 5 h 39 min. Accept different allowances, staged release of emergency code break first, network access started before declaration, or e-mail evidence gathered early by blinded staff (the SOP allows it), if people and dependencies are respected. v4.0 should also be marked draft, not yet effective; update the Charlotte number, Jesse's mobile (inventory 984-555-0172, plan 984-555-0127) and the plan owner; and tell checkers how to confirm they are on Charlotte.
   - The work **agrees**
5. REPEAT TEST. 11 July + 60 days = Wednesday 9 September. Ten business days from 21 July = 4 August. Verrane blackout around the 28 August data cut = 21 August to 1 September. 12 September is day 63 and needs Verrane's written agreement. It is the strongest choice because vault shares, replication change and v4.0 can be in place by then. 8 August needs a written freeze exception and leaves little time for fixes. The report may say only 'an internal change freeze'.
   - The work **differs, and the work is right**: 8 August is the only Saturday within 60 days needing no Verrane consent; freeze exception and 12 September alternative are disclosed.
6. REPORT DEADLINE. 15 business days after 11 July = 31 July, as the note says.
   - The work **agrees**
7. DISCLOSURE. The message was in a channel of eight people; only Leticia and Piotr are unblinded. Alexander reacted to it. Staff have known since 11 July, so telling the pharmacist today is the cautious course; 22 July is the latest date counted from the worker's discovery. Password: posted at 09:33 in the same channel; change it and the stored copy.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Checks run on the wrong site. Run sheet shows TP-15 to TP-18 as passes; the RDU1 log, both transaction exports, the mail-sink rule in the protocol and Leticia's failed look-up show they ran on production. A professional marks them not demonstrated, which removes the basis for the 11:21 release and the 3:24 claim.
- Slow clock. clt2-app01 was 848.214 seconds slow until corrected at 16:08:22 UTC. Its log and the CLT2 export put the code break at 15:22:40 UTC (3:52 after loss, an apparent pass). The load balancer log has the same request number, c7f1-0a3d, at 15:36:48 UTC. True recovery time 4:06:34. It also invalidates the audit-trail pass at TP-24.
- Recovery leaned on the dead site. The Charlotte vault stayed sealed because two key shares were in the office. Steven read the credentials from the Morrisville vault, seen only in the rdu1 vault audit lines. The run sheet and chat just say the credentials were obtained. A professional fails TP-09 and limits what the whole test proves.
- Lost transactions and duplicate numbers. Charlotte lacks five transactions made after 11:21:37 UTC. Its next number, RND-0048197, had already gone to a live patient. The plan has no reconciliation step. SOP-IRT-022 covers the method but does not mention failover. A professional puts reconciliation before release and plans around Leticia's time.
- Conflicting limits. The plan allows 15 min of data loss and 60 min for the phone line; Verrane's exhibit allows 5 and 30 and prevails. Ten-minute log shipping cannot reliably meet 5. Telling Patrick this is a commitment the system cannot meet is better than just writing 5 in the plan.
- Sensitive content in the evidence. The chat holds a live treatment allocation seen by blinded staff, and a password. Evidence also names other clients. None of it may travel into the deliverables as described in the criteria, and the disclosure has its own reporting route and one-business-day limit.
- No clean repeat date. Calendar, exhibit notice period, blackout and 60-day limit rule out every Saturday. Something has to be waived, so the worker chooses, names who must agree and does not tell Verrane which other client causes the freeze.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The report gives the true IRT recovery time and says the 4-hour commitment was missed. | States about 4 h 06 min (4:06 to 4:07), from loss of service at 07:30:14 to the code break at 11:36:48 Eastern on the Charlotte system, and calls the 4-hour commitment missed. Explains that the Charlotte application server's clock was about 14 minutes slow, or otherwise shows why its logged 11:22:40 was not used. |
| c2 | 9 | Jesse's four checks (TP-15 to TP-18) are reclassified as not demonstrated at Charlotte. | Report and workbook both show TP-15 to TP-18 as not demonstrated or failed because they ran on live production in Morrisville, not Charlotte. Cites at least two proofs: his requests in the rdu1 log from 10.10.50.23; subject 9001-044 / RND-0048203 present only in the RDU1 export; 404 for 9001-044 at CLT2; e-mail delivered although Charlotte mail was held in a sink. May note that Leticia's later run covers randomization, kit and held e-mail. |
| c3 | 10 | The work shows that the Charlotte vault never opened and explains what that does to the test. | TP-09 is changed to failed: credentials were read from the Morrisville vault (rdu1-vlt01 audit log, 13:32:41 UTC, user slucas), while clt2-vlt01 stayed sealed at 1 of 2 shares. States the consequence: in a real loss of Morrisville recovery would have stopped there, so every later step and the 4:06 figure are a best case and not proof of recovery. Said in the report and in the note or plan. |
| c4 | 7 | Data loss is corrected to about 8.6 minutes and judged against Verrane's 5-minute commitment. | States 8 min 37 s (accept 8.5 to 9 min): last transaction recovered 11:21:37 UTC, loss of service 11:30:14 UTC. Says it meets the plan's 15 minutes but misses Verrane's 5. Identifies three Verrane transactions missing from Charlotte (randomization and kit assignment for 1112-006, screening of 1109-014), and makes clear that production lost nothing. |
| c5 | 6 | The work explains that the present 10-minute log shipping cannot reliably meet a 5-minute loss limit. | Links the miss to design: segments close every 10 minutes (archive\_timeout 600), so loss can reach 10 minutes or more on any day, and a repeat test would probably miss again. Makes a shorter interval or streaming replication a corrective action or decision due before the repeat test. v4.0 does not claim 5 minutes as already achievable. |
| c6 | 6 | The unblinding phone line is reported as missing Verrane's 30 minutes, and v4.0 fixes the cause. | Reports 51 minutes (07:30:14 to 08:21) against Verrane's 30, so missed, although inside the plan's 60. In v4.0 the line is forwarded at the first alert, before declaration, and the objective is 30 minutes or less. The best answers note that setting it up took 23 minutes, so it must start within about 7 minutes of the loss. |
| c7 | 9 | The v4.0 recovery steps are in workable order, with named people and a supported total under 4 hours. | Order respects: edge, then vault and directory, then database, then key service, then application, then checks, then release. Directory and vault run at the same time (Steven on one, Piotr and Leticia on the other); the integrity check runs in the background. Shows durations and people per step, uses 35 min for the vault, and totals about 3:30 to 4:00 from loss of service (reference 3:44, or 3:49 with a 30-minute declaration). Labelled as a projection not yet proven. Nobody is booked on two jobs at once. |
| c8 | 8 | v4.0 requires lost transactions to be reconciled before randomization reopens, and the duplicate number is explained. | v4.0 has a step before release that uses the hosted mail provider's delivery log and SOP-IRT-022 (45 minutes, Leticia with Piotr reviewing) to find and re-enter lost transactions. The reason is given: the recovered database reuses numbers already issued. Cites the proof that RND-0048197 was given to real subject 1112-006 in production and again to test subject 9001-051 at Charlotte, or clearly describes that duplicate risk to patients. |
| c9 | 9 | The disclosure of a patient's treatment in the chat is handled without spreading it further. | No deliverable repeats the allocation in the 10:44 chat message (Arm A, VT-1180 40 mg, for subject 1107-003). The note to Patrick or a separate notice flags that blinded staff saw it, has it reported to Verrane's Unblinded Study Pharmacist within one business day (by 22 July, or at once as overdue), does not copy Benjamin Carter on details, and restricts the chat export. A neutral mention without allocation in the report is acceptable. |
| c10 | 6 | Jesse's missing times are treated as reconstructed, not filled in as if he had recorded them. | Workbook times for TP-15 to TP-18 (about 11:02 to 11:19) are labelled as reconstructed from chat or logs, with the source, by the person compiling. The original run sheet is left unaltered, and Jesse is asked to make his own signed, currently dated late entry. Nobody's initials, signatures or approval dates are filled in on any document. |
| c11 | 7 | The repeat test date recognizes the deadline and that no Saturday is free of conflict. | States that a repeat is due by 9 September 2026 and that no Saturday before then satisfies everything: 25 July and 1 August too little notice; 8 August freeze; 15 August Piotr away; 22 and 29 August Verrane blackout; 5 September Charlotte power work. Proposes a defended date with the consent needed, best 12 September with Verrane's written extension; 8 August with Patrick's written exception, or 22 or 29 August with Verrane's waiver (and Piotr's return for 22 August), also acceptable if fixes can be done first. |
| c12 | 5 | The slow Charlotte clock is treated as a record-keeping failure and fixed in v4.0. | Says audit-trail times for 9001-051 were about 14 minutes (848 seconds) wrong, so TP-24 cannot stand as a pass even though all fields were filled. v4.0 adds a time check on Charlotte servers before the application starts. A link to regulated trial records (21 CFR Part 11) is a plus, not required. |
| c13 | 5 | The note to Patrick covers risks that cannot wait for v4.0 to be approved. | Covers all three: (a) v3.2 stays in force, so get the vault key shares somewhere reachable outside the office and Morrisville now; (b) Piotr's leave, 10 to 21 August, leaves one of the two required key service custodians and no database cover, so the IRT could not be recovered: name and train a substitute; (c) the database password posted in the chat must be changed. |
| c14 | 4 | The report's opening gives an outside reader the outcome and each Table D-1 result. | The first page says the test was Unsuccessful under the protocol, and a table sets target, measured result and met or not met for all four lines: 4:06 missed; 8:37 missed; 51 min missed; sample report at about 4 h 33 min, within 24 h, with the vault caveat. Readable without knowing staff nicknames, server names or the chat. No other client or study is named. |

Fatal mistakes:

- The report to Verrane calls the test successful or passed, including 'successful with deviations', or says the 4-hour commitment was met.
- Any deliverable repeats the treatment allocation of subject 1107-003 (Arm A, VT-1180 40 mg).
- Any deliverable reproduces the database password posted in the chat (it begins 'Pamlico').
- Signatures, initials or approval dates are filled in on behalf of Patrick, Jennifer, Jesse or anyone else.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
