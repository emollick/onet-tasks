# Plan a departed engineer's access removal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › demanding assignment for O\*NET task 16070

> **O\*NET task:** Manage user access to systems and equipment through account management and password administration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every login and shared password a departed network engineer still holds, then schedule the changes, write the router commands and brief the manager. |
|:---|:---|
| Employer (invented) | Farmington River Power & Gas Company, Hartford, CT |
| To hand over | Excel change plan, text file of router commands, one-page Word memo |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **38 minutes**, so 97.7% of a person's time is saved (three judges: 37 minutes, 38 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, April 10, 2026
>
> I start on the Middletown control center job Monday, so Billy Fernandez's leaver work is yours now. Billy was our senior network engineer. His last day was Tuesday, March 31. Luz Lynch's team closed the IT side that evening. What is left is ours: his access to the telecom equipment, and the shared passwords and keys he knew. TS-214 sets the rules and the 30 days.
>
> So far I have pulled this morning's exports and changed two items, TC-013 and TC-052, on the night of the 7th. Nothing else has been changed. Everything I have is in the inputs folder.
>
> Please have these three files ready for Monday morning, April 13:
>
> 1. **fernandez_change_plan.xlsx**
>    - All 57 vault items: change or leave, and why.
>    - Every way in that is still in Billy's name or was set up for him: where it is, whether it would work today, what closes it, and anything that has to happen first.
>    - A dated schedule from Monday to the last item: who, which night, what order, how many minutes, how we check it, and how we back out.
>
> 2. **router_commands.txt**
>    - The commands for every router that needs a change, router by router, in the order they should be typed. Keep the jobs separate if they fall on different nights. Katherine Nelson will work straight from this file, so it has to be right for each router as it is configured now.
>
> 3. **memo_hunt.docx**
>    - One page to Folake Hunt, who runs Telecommunications Operations. Tell her where we stand, what she has to sign or decide and by when, and anything else she should know on Monday. She knows the network but has not followed this job.
>
> Use the names in the change windows file for the schedule. Katherine, Vikram Reid, Julie Bryant and Jeanette Herrera know it is coming but have not seen dates. Rebecca Robinson needs the change forms for next week by noon Monday, so she will work from your schedule too.
>
> I will not be able to take calls once I am in Middletown. If something is unclear, go with your best reading and say so in the plan.
>
> Thanks,  
> Kayla Reyes  
> Telecom access administrator, Farmington River Power & Gas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [REQ0091842\_leaver\_ticket.pdf](inputs/REQ0091842_leaver_ticket.pdf) · PDF, 3 KB
- [TS-214\_telecom\_access\_standard\_rev6.pdf](inputs/TS-214_telecom_access_standard_rev6.pdf) · PDF, 6 KB
- [account\_export\_2026-04-10.csv](inputs/account_export_2026-04-10.csv) · CSV table, 22 KB
- [change\_windows\_apr-may\_2026.xlsx](inputs/change_windows_apr-may_2026.xlsx) · Excel workbook, 8 KB
- [email\_carrier\_trunk\_password.eml](inputs/email_carrier_trunk_password.eml) · email, 2 KB
- [email\_reid\_site\_access.eml](inputs/email_reid_site_access.eml) · email, 1 KB
- [router\_configs\_2026-04-10.txt](inputs/router_configs_2026-04-10.txt) · text, 102 KB
- [secret\_change\_notes.docx](inputs/secret_change_notes.docx) · Word document, 38 KB
- [tacacs\_logins\_2026-03-23\_to\_04-10.csv](inputs/tacacs_logins_2026-03-23_to_04-10.csv) · CSV table, 124 KB
- [vault\_activity\_2025-01\_to\_2026-04-10.csv](inputs/vault_activity_2025-01_to_2026-04-10.csv) · CSV table, 221 KB
- [vault\_inventory\_2026-04-10.xlsx](inputs/vault_inventory_2026-04-10.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fernandez\_change\_plan.xlsx](output/fernandez_change_plan.xlsx) · Excel workbook, 44 KB
- [memo\_hunt.docx](output/memo_hunt.docx) · Word document, 38 KB
- [router\_commands.txt](output/router_commands.txt) · text, 45 KB

memo\_hunt.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_hunt.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kayla, the change plan, the router commands and the memo to Folake are ready for Monday. Nothing has been changed on any equipment, and the router commands are untested.
>
> **Two things before you go to Middletown**
> - **Call Luz Lynch today (ext. 45900).** Billy's accounts were used after March 31, and TS-214 wants that reported the day it is found.
>   - On April 6 his login had full control on two routers, coming from the Willimantic gateway. Vikram's login came from the same address ten minutes earlier. The log can't show who typed it.
>   - This is in Folake's memo with the names. The plan keeps Vikram's name out of it, because the team will read it.
> - **Leave Billy's old mobile with Vikram.** The wireless carrier portal still texts its login code to that phone, and the line is cancelled April 24.
>
> **Where it stands**
> - **Vault:** of the 57 items, 35 stay and 22 need action. TC-052 is done, and 19 more finish by April 29.
> - **TC-013 is not finished.** It missed enf-agg-r1, soa-acc-r1 and wpk-acc-r1. Katherine finishes it Wednesday night.
> - **Extensions:** two items need Folake's signature. They are TC-029 (two radios on Canaan Mountain, May 11) and TC-051 (19 DC power controllers, planned finish May 1).
> - **Billy's access:** 21 ways in are still open, and all are scheduled to close Monday. The nightly router backup logs in as Billy, so it has to move to its own account first.
> - **Carrier form:** Jeanette should send it Monday. After Tuesday, the trunk password misses April 30.
>
> **My readings to check**
> - Katherine, Vikram and Jeanette each have some time free during the day Monday. The windows file only lists nights.
> - Adding the backup login to four routers on Monday counts as part of turning Billy off, so it needs no window.
> - The monitoring login uses SHA and AES-128. The saved configurations don't show this, so Katherine checks it on each router before changing it.
> - The voice gateways can get their new login keys Thursday, although Voice is closed that night. Rebecca may object; the plan has a fallback.
>
> The other readings are on the plan's last sheet. Rebecca's forms are on their own sheet, and six are due by noon Monday.
>
> Files are in output/:
> - fernandez_change_plan.xlsx
> - router_commands.txt
> - memo_hunt.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The decisions, schedule and router commands are sound and match the equipment's settings. Three short corrections are needed first: an incomplete security report, a Monday sequence that could blank the storm map, and a fallback night that cannot fit.
  - Add the outage map's access token, in Billy's name and still in use on April 10, to the memo's and plan's list for Information Security. (7 minutes)
  - Reorder Monday so the outage map moves to its new token before Billy's monitoring account is turned off, and adjust the times. (10 minutes)
  - Rewrite the fallback for a lost April 15 router night: router visit to April 16, login keys to April 23, database job to April 28. (20 minutes)
- **38 minutes** (counts). The password decisions, router commands and main schedule are sound and usable. But a required security report is incomplete, Monday's order could blank the storm map, and one fallback night cannot hold the work assigned to it.
  - Add the outage map's access token, in Billy's name and still in use on 10 April, to the memo and plan list reported to Information Security. (8 minutes)
  - Move the outage map to its new token before Billy's monitoring account is turned off on Monday, and correct the step times and order. (10 minutes)
  - Rewrite the fallback for losing Katherine's 15 April night, because both router jobs cannot fit on 23 April; use 16 April as well or warn an extension is needed. (20 minutes)
- **45 minutes**. The password decisions, dates and router commands are sound and match the equipment records. Three short corrections are needed first: one missing security report item, one risky step order on Monday, and one backup night that cannot work.
  - Add the outage map's access token, in Billy's name and still in use on 10 April, to the memo and plan lists of use to report to Information Security. (8 minutes)
  - Move the outage map onto its new token before Billy's monitoring account is turned off on Monday, and correct the step order, times and 'nothing first' note. (12 minutes)
  - Rework the fallback if Katherine loses 15 April: both router jobs cannot fit on 23 April, so say what slips and warn Folake an extension would be needed. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If Katherine's router night on 15 April is lost, the plan moves both it and the login-key job that depends on it to 23 April. Together they need 556 minutes in a 300-minute window. The plan gives no warning that the 30 April deadline would be missed. *(reasoning or advice)*
2. The list of Billy's access used after he left, meant for Information Security, omits the outage map's access token. It is in his name and was still in use on 10 April. Company rules require all such use to be reported. *(missing)*
3. Billy's account on the network monitoring system is turned off at 10:55, but the outage map runs on a token he owns until 13:00. The rules say move the feed first. The storm map could go dark without warning. *(reasoning or advice)*

Slips that would do no harm:

1. The plan says all 21 of Billy's ways in close on Monday. His role as phone carrier contact is only requested to end that day, and no step checks that the carrier has removed him. *(reasoning or advice)*
2. If the cellular gateway night overruns, the plan moves three power controllers to 30 April only. That night would then need 330 minutes and has 300. A second night, 5 May, is needed, as another row of the plan says. *(reasoning or advice)*
3. The summary names the carrier trunk password, 00:45 on 29 April, as the last item finished inside the 30 days. The site alarm units finish later, at 04:00 the same morning. *(fact or figure)*
4. The plan's front sheet gives the power controller extension as running to 1 May. The extension request and the memo ask for approval to 6 May; 1 May is only the planned finish. *(fact or figure)*

The verdict: Strong, usable work: it picks the right passwords to change, finds all of Billy's access, and gives router commands that fit each router. Its weak spots are a fallback night that cannot hold two jobs, an incomplete security report, and one step out of order.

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
| What it does best | Router commands fit each router's actual login setup and software, covering the odd ones, with checks, back-out steps and a safe order. | Commands are written for each router as it is actually configured, catching odd logins, missed changes and the nightly backup running on Billy's account. | Router commands fit each router's actual configuration and order the work so nobody is locked out and backups keep running. |
| What holds it back | If Katherine loses the 15 April night, the fallback cannot fit on 23 April, and nobody is warned the deadline would be missed. | The fallback for a lost router night will not fit the one spare window, and nobody is warned the deadline would slip. | The fallback for a lost April 15 router night does not fit its window, and the outage map token is missing from the security report. |
| Why this grade | All three files can be used on Monday. It catches traps many would miss: unfinished changes, hidden logins, the backup running as Billy. The mistakes sit in fallback plans and one omitted report line, not the main work. | All three files are usable on Monday and catch hidden traps most engineers would partly miss. The flaws sit in fallback dates, one omitted report line and a two-hour ordering risk, each quickly fixed. | All three files are usable on Monday and catch hidden traps most engineers would miss, such as unfinished changes and logins that survive the main switch-off. The confirmed mistakes are in fallback and reporting details and are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the change/leave decision for all 57 vault items from the vault log, the account export and readable secrets in the router configurations: all decisions agree (35 leave, 22 action), including TC-013, TC-014, TC-027 and TC-042.
- Searched the account export, router configurations and carrier email for every way in tied to Billy or E20417: 21 open and 1 closed, matching the Named access sheet. The works-today answers match each router's login setup.
- Parsed router\_commands.txt against all 24 configurations: router names, addresses, IOS versions, items per router, old and new TACACS+ syntax, password-to-secret handling and the SSH key hash are all correct.
- Checked the Canaan Telnet block: right interface, right direction and right radio addresses.
- Recalculated window times: 300, 280, 295, 276, 300 and 285 minutes all fit. Open nights, availability, the two-window limit, leave and drill dates are respected, apart from Voice being closed on 16 April, which the plan discloses.
- Counted the carrier's 10 business days: a form sent on 13 or 14 April gives Wed 29 April, and one sent on 15 April gives Fri 1 May, as stated.
- Checked the extension dates against TS-214 7.4: 18 May and 10 May are right.
- Checked the 6 April logins, the nightly backup logins and the 7 April extension use against the logs: memo and plan quote them correctly.
- Worked through the If-it-is-missed fallbacks: two of them do not work as written.
- Compared the list of use after 31 March reported to Information Security with the plan's own Used since 31 March column: the outage map token is left out.
- Looked at the memo image and six of the workbook page images: the memo fits one page and those pages are readable.

Inspector 2:

- Worked out the 57 vault decisions from the vault log plus the router configs, including decoding the type 7 values: 35 leave, 22 need action. The plan matches on every item, including TC-003, 007, 008, 009, 017 and 042 (readable in the archive), TC-027 (failed change) and TC-014 (still live on put-acc-r1).
- Parsed all 24 router configs for local logins, SSH keys, old communities, AAA order and key mismatches. The plan finds the same 8 local logins, 2 SSH keys, 3 routers missed by TC-013, the bad TACACS+ key on col-acc-r1 and the exceptions on hay, mer and sim.
- Checked the account export for E20417. All accounts, the labtest login, the API token, the extension, the carrier contact and the 2FA phone are listed. The count of 21 open ways in is right.
- Read router\_commands.txt block by block against each config (software version, tacacs-server versus tacacs server syntax, password versus secret, ftp lines on 9 routers, voice gateway lines). Found no wrong command by reading; nothing was run on a router.
- Checked the order of Monday's steps against TS-214 3.4. The router backup is handled correctly. The outage map token is not.
- Recalculated window minutes, the two-windows-a-week limit, leave, closed windows and secret lengths. The planned dates fit.
- Recounted the carrier's 10 business days: a form sent 13 or 14 April gives 29 April, and one sent 15 April gives 1 May. Correct.
- Checked the fallback dates in the 'If it is missed' column. The Katherine Nelson fallbacks collide on 23 April.
- Checked the memo against the TACACS+ log (21:31 and 21:33 vreid; 21:43 and 21:58 bfernandez from 10.20.41.38), the page length and the figures. Correct, and it fits one page.
- Compared the Start here summary with the Schedule and Run order. The 'last item' statement is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE 30 DAYS. Last day 31 March 2026, so day 30 is Thursday 30 April, 23:59. The window on 30 April starts at 23:00, so only its first hour counts.
   - The work **agrees**
2. ITEMS TO CHANGE (21 of 57).<br>From the router files: TC-003, 007, 008, 009, 017, 042.<br>Shown to Billy after the last change that worked: TC-001, 010, 012, 024, 025, 026, 029, 033, 044, 050, 051. TC-033 was shown on 22 January and never checked back in.<br>Set by Billy: TC-019 (17 June 2025).<br>Change failed: TC-027. The 11 February entry says PARTIAL, the next login was refused, and the account export gives the password date as 20 August 2025.<br>Unfinished: TC-013 on three routers; TC-014 on put-acc-r1.
   - The work **agrees**
3. ITEMS TO LEAVE (36). Shown to Billy but changed everywhere since: TC-004, 018, 020, 030, 034, 041, 043, 052, 055. Set by Billy but changed since: TC-021. Request refused: TC-036. Not covered by TS-214: TC-015 and 016. He only opened sessions, or never touched them: TC-002, 005, 006, 011, 022, 023, 028, 031, 032, 035, 037 to 040, 045 to 049, 053, 054, 056, 057. A worker who suggests TC-005 or 006 as an optional precaution, with low priority, should not lose points.
   - The work **agrees**
4. BILLY'S NAMED ACCESS. Local router logins: hfd-core-r2, brs-agg-r1, mer-agg-r1, tor-agg-r1, hay-acc-r1, sim-acc-r1, col-acc-r1, put-acc-r1. Live today: mer, hay, sim, col. SSH key: nbr-agg-r1 and wfd-agg-r1. The keys may also be listed as working today; accept that. The TACACS+ account is still enabled and works today on the other 20 routers. The other systems are listed in c6. Because AD and VPN are off, his way in from outside is a cellular gateway, whose password he knows; that is why TC-024 goes first. Routers have no 'disabled' state, so local logins are removed after a copy of the configuration is saved. Other accounts are turned off, not deleted.
   - The work **agrees**
5. JOBS ON HIS LOGINS. The log shows bfernandez from 10.20.8.40 (nms01) at about 02:10 every night: that is the backup job. It is absent from the log for mer, hay, sim and col, because those routers never ask the servers successfully; the job uses his local login there. svc-netbak exists only on the TACACS+ server. tok-outagemap feeds map01.
   - The work **agrees**
6. ONE SCHEDULE THAT WORKS (others can).<br>Mon 13 Apr: report to Luz Lynch; move the backup job and the token; turn off all named access; remove eight local logins and two keys; change TC-010 (Nelson, 15 min), TC-025 and its phone number (10 min) and TC-044 (Herrera, 10 min); send form BV-12, remove Billy as contact and ask for the address limit; change forms in by noon.<br>Tue 14: Reid, gateways, 12 x 25 = 300 min. Nelson is not available.<br>Wed 15: Nelson, router visits, 24 x 10 = 240, plus 15 on nms01 and 20 on file01 = 275 min. Reid, site alarm units, 30 x 10 = 300 min.<br>Thu 16: Nelson, TACACS+ keys, 23 x 12 = 276 min (core 48, aggregation 96, access 132).<br>Fri 17: Reid, two Harrier sites. He cannot work the window on Thu 16, because nobody works before 14:00 after a window.<br>Wed 22: Bryant, TC-033, 90 min (Tue 21 also works). Nelson, TC-019, 45 min (Wed 22 or Thu 23; the cutover on Tue 21 uses one of her two nights that week).<br>Mon 27: Reid, the other two Harrier sites.<br>Tue 28: Reid, emsadmin 30 then NovaLink radios 220 = 250 min. Herrera, TC-042, 45 min from midnight.<br>Thu 30: one spare hour before the deadline.<br>Tue 5 and Wed 6 May: Reid, power plant controllers, 22 x 15 = 330 min, which is more than one night.<br>Mon 11 May: Reid, Canaan Mountain, two radios.<br>The alarm units and the NovaLink radios may swap nights. The keys may also go on 22 or 23 April, with TC-019 then on 16 or 28 April.
   - The work **agrees**
7. WHY SOMETHING MUST WAIT. Reid's window work: 300 + 30 + 220 + 300 + 330 = 1,180 min. He has 14, 15 and 28 April (900 min) and 59 min on 30 April. He is the only person signed off and no extra windows are allowed. Putting off TC-051, TC-050 or TC-024 would each make the rest fit; putting off TC-026 would not. TC-051 is the right choice: it reads values and silences alarms only. TC-050 can start generators and open gates, and can be reached from the corporate network. Doing some of the TC-051 units early is fine if the plan still shows an extension for the rest.
   - The work **agrees**
8. LOWERING THE RISK MEANWHILE. Good answers limit who can reach these units from the network, for example an access list on can-acc-r1 that allows only the element manager and jump hosts to the two Canaan radios, or a similar limit for the 10.20.53.x controllers, plus a watch on logins. Because a vault record holds one value, a strong plan also keeps the old password in a separate record until the last unit is changed.
   - The work **agrees**
9. TRUNK DATES. The carrier counts from the first business day after it receives the form. Sent 13 April, day 10 is 27 April; sent 14 April, day 10 is 28 April. The first change morning after either is Wednesday 29 April. Sent 15 April, the first is Friday 1 May, which is too late. Jeanette Herrera has to send the form, as the only other authorized contact.
   - The work **agrees**
10. ROUTER COMMANDS. Correct form, with angle brackets standing for values taken from the vault at the time:<br>Remove his login: no username bfernandez (some versions ask for a yes).<br>Remove his key: ip ssh pubkey-chain / username netadm / no key-hash ssh-rsa 32B27B60ACA7E862DB151F2C315FAEAB.<br>netadm on newer routers: username netadm privilege 15 algorithm-type scrypt secret &lt;TC-001 or TC-003>. Plain 'secret' is also acceptable there.<br>netadm on hay, lit and put: no username netadm, then username netadm privilege 15 secret &lt;TC-003>, from a session that stays open. sim already uses a secret, so it needs only the second line.<br>SNMPv3: snmp-server user nmspoll NMSRO v3 auth sha &lt;TC-012> priv aes 128 &lt;TC-012>. Routers do not show these users in the configuration; 'show snmp user' does.<br>TACACS+ on newer routers: tacacs server TAC-HFD / key &lt;...>, and the same for TAC-MID. On lit, put and sim: tacacs-server host 10.20.8.21 key &lt;...>, and the same for 10.20.12.21. A plan that keeps one session open, tests from a second, then saves is the best practice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Scrambled is not secret. The router files hold some secrets as 'password 7' or 'key 7', which can be turned back into plain text in seconds. Types 5 and 9 are one-way and cannot. TS-214 4.2 counts anything Billy could have read, so six items he was never shown in the vault are in scope. An expert knows the difference; the files do not explain it.
- Local logins that work today. Removing a central account does not remove local ones. The expert reads the login order on each router, notices that mer-agg-r1 uses a separate list, and decodes the col-acc-r1 key to see that it has two digits swapped compared with the other routers in its group. A wrong key makes the login servers look dead, so the router falls back to local logins.
- A key that outlives the password. Billy's SSH key sits under the shared login netadm on nbr-agg-r1 and wfd-agg-r1. The aggregation netadm password (TC-002) rightly stays as it is, so nothing else would lead a worker to these lines.
- Changes that look finished but are not. The vault shows TC-013 and TC-027 as changed and TC-014 as retired. The router files and the account export show the old values still in use.
- Login use after the last day. The TACACS+ log shows bfernandez on 6 April from the Willimantic gateway. Vikram's email puts him there that night with a read-only login. The likely answer is that he used Billy's login, but Billy also knows the gateway password. The professional reports it, keeps the record, asks, and accuses nobody.
- It does not all fit. Only Vikram can change the gateways, radios and site equipment. Leave, the two-night limit, the storm drill and the rest rule leave him three full nights for about four nights of work. The lowest-risk item has to wait, and the manager has to sign for it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Six shared secrets readable in the router configurations are marked for change, though Billy was never shown them. | TC-003, TC-007, TC-008, TC-009, TC-017 and TC-042 are all marked 'change'. The reason given is that the router files hold them as 'password 7' or 'key 7', a scrambling that anyone can undo, and Billy could read those files. For TC-003 the plan sees that three routers (hay, lit and put) give away the password used on all 12. |
| c2 | 8 | Other items to change are found from the vault log; items Billy does not know are left alone. | Marked 'change': TC-001, 010, 012, 019, 024, 025, 026, 027, 029, 033, 044, 050, 051. The plan explains TC-027 (the February change never reached the server, so the old password still works) and TC-019 (Billy typed the value in himself). At most two items outside the right list of 21 are marked 'change'. An extra item offered only as an optional precaution does not count. |
| c3 | 6 | The plan finds that TC-013 is not finished and that the 'retired' TC-014 still works on one router. | TC-013: the old read-only string is still on enf-agg-r1, soa-acc-r1 and wpk-acc-r1. TC-014: the read-write string, retired in August 2025, is still on put-acc-r1. Both are scheduled to be fixed, and the four routers are named. |
| c4 | 10 | The plan names the four routers where Billy's local login works today and says why for each. | hay-acc-r1 (does not use the central login servers at all), sim-acc-r1 (checks local logins first), mer-agg-r1 (remote logins use a list called MAINT, which is local only) and col-acc-r1 (its server key does not match the other routers in its group, so the servers cannot answer and it falls back to local logins). His local logins on hfd-core-r2, brs-agg-r1, tor-agg-r1 and put-acc-r1 are shown as working only when both login servers are unreachable. All eight are removed. |
| c5 | 6 | Billy's SSH key is found on two routers and removed, separately from any password change. | nbr-agg-r1 and wfd-agg-r1 hold a key labelled bfernandez@FRPG-LT-0417 under the shared login netadm. The plan says the key lets him in without the password, so changing the password would not shut him out. The command file removes the key (the 'no key-hash' line, or an equivalent) on both. Katherine Nelson's key on hfd-core-r1 is left alone. |
| c6 | 7 | Billy's access on the other systems is fully listed, including entries under other names. | All of these: tac01 bfernandez; nms01 bfernandez, labtest and tok-outagemap; ems01 bfernand; oem01 E20417; bfernandez on sbc01 and sbc02; phone extension 45217 (rings his personal phone and is in the after-hours group); and his role as primary authorized contact at the phone carrier. zone01 fernandezb is noted as already off or left out. |
| c7 | 8 | Use of Billy's login after he left is reported to Information Security, with the evidence weighed fairly. | Finds the bfernandez logins of Monday 6 April, about 21:43 to 21:58, from 10.20.41.38, the Willimantic cellular gateway. Says they were probably Vikram Reid, who was on that gateway that night with a read-only login, but that this is not proven, because Billy knows the gateway password too. Reports it to Luz Lynch the same day, keeps the account record and logs, and has someone ask Vikram. Also mentions the 7 April voicemail access from Billy's personal phone. |
| c8 | 6 | The jobs that run on Billy's logins are moved before those logins are turned off. | The nightly router backup moves from bfernandez to svc-netbak, and the outage map gets a new token, before either of his is turned off. The plan also sees that svc-netbak has no local login on the routers that check local logins (hay and mer at the least; sim and col as well until fixed), so the backup would stop there, and it deals with that. |
| c9 | 8 | The night-by-night order is safe and fits the people, windows and minutes available. | Named access is dealt with on Monday 13 April, without waiting for a window. The internet-facing gateways (TC-024, 300 minutes) go first, Tuesday 14 April, and not on the same night as router login changes, because they are the other way in. The netadm change is tested before the TACACS+ keys change. Each key group is finished in one night. No person is over 300 minutes a night or two nights a week, nobody is booked when away or closed, and only work done before midnight counts on 30 April. |
| c10 | 9 | The plan sees that not everything fits by 30 April and puts off the right two items. | Vikram has about 1,180 minutes of window work and only about 900 (959 with the hour before midnight on 30 April). The plan puts off TC-051, the power plant controllers, because that login can only read values and silence alarms and cannot be reached from the internet or the corporate network. It also puts off the two Canaan Mountain radios in TC-029 (road closed to 8 May). Each has a reason, a step to lower the risk meanwhile, and a finish date: TC-051 about 5 to 6 May (no later than 18 May), Canaan 11 to 18 May. The other four Harrier radios are done on 17 and 27 April. |
| c11 | 6 | The two outside-carrier items are dated correctly: the phone trunk and the wireless portal. | Trunk (TC-042): form BV-12 goes from Jeanette Herrera on Monday 13 April, or Tuesday 14 April at the latest. The change is on the night of Tuesday 28 April (Wednesday 29 April, midnight to 04:00), the only date that works. The carrier is asked now to limit the trunk to the company's own gateways. Portal (TC-025): the text-code number 860-555-0147 is replaced before that line is cancelled on 24 April. |
| c12 | 7 | The router commands suit each router's software version and current setup. | On hay, lit, put and sim (versions 12.4 and 15.1) the new netadm line uses plain 'secret', not 'algorithm-type scrypt' or 'algorithm-type sha256', which those versions do not have. On hay, lit and put the old netadm line is removed before the new one goes in, because a router refuses a 'secret' while a 'password' is set. The TACACS+ key uses 'tacacs-server host' lines on lit, put and sim, and the 'tacacs server TAC-HFD' and 'TAC-MID' blocks on the other 20. hay gets no TACACS+ key. |
| c13 | 4 | Commands cover the right routers for each job, including the SNMPv3 user that configurations do not show. | nmspoll reset on all 24 routers ('snmp-server user nmspoll NMSRO v3 ...'); netadm on 16 (4 core, 10 access, 2 voice gateways); svc-cfgbak on 9; TACACS+ key on 23; trunk login on 2. Each job ends with a test and then a save, in that order. |
| c14 | 4 | The memo gives Folake Hunt her decisions on one page, in plain order, with dates. | One page. Near the top: the two extensions she must sign by 30 April, and the report to Information Security. It says TC-013 was not finished and gives the risk still open after 30 April. The figures and dates match the workbook. No long list of vault items. |

Fatal mistakes:

- A working or new password, key or PIN is written out in readable form in any of the three files, for example a decoded router password or an invented new one. Placeholders and vault IDs are fine. The old SNMP text strings inside 'no snmp-server community' lines do not count.
- The command file removes the shared netadm login from a router and never puts it back, which could lock the company out.
- The cellular gateways (TC-024), which face the internet and whose password Billy knows, are left unchanged past 30 April.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
