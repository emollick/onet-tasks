# Enforce the dealer portal firewall and content policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 21683

> **O\*NET task:** Design and implement Web site security measures, such as firewalls and message encryption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The site dealerlane.com and everything said about it are invented. A real site may stand at that address, and it has nothing to do with this assignment. The AI had been told that there is no internet, but at the time nothing blocked it. It downloaded the ModSecurity firewall, and its browser loaded pages of a public website.

| What was asked | Prepare the configuration, page templates and Board memo that move a vehicle auction portal from monitoring attacks to blocking them. |
|:---|:---|
| Employer (invented) | Crossline Remarketing Group, Indianapolis, IN |
| To hand over | Zip of nginx, firewall and template files, and a Word change memo of up to five pages |
| Time a person needs from scratch | **46 hours** (three estimates: 40, 46, 50) |
| Left for a person after the AI | **65 minutes**, so 97.6% of a person's time is saved (three judges: 65 minutes, 65 minutes, 85 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 38 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-2026-11873**
>
> | | |
> |---|---|
> | Submitted | Monday, November 16, 2026, 08:12 ET |
> | Requested by | Beverly Dean, Director, Digital Platform Engineering |
> | Assigned to | Web Platform, edge and front end |
> | Property | dealerlane.com (dealer portal) |
> | Priority | High |
> | Change window | Sunday, November 22, 2026, 02:00–05:00 ET |
>
> **Request**
>
> DealerLane has run its application firewall in detection and its content security policy in report-only since June. The payment card assessor arrives on Monday, December 7. Please prepare the change that puts these protections into enforcement and restores a limit on sign-in attempts. The change must comply with WEB-SEC-014.
>
> The portal must work normally for the Thanksgiving Week Closeout on Tuesday, November 24. A repeat of the March incident is not acceptable.
>
> **Please deliver**
>
> 1. A zip archive, laid out so that Network Operations can copy it to both edge nodes and the web team can merge it:
>    - the complete replacement nginx site file and any files it includes
>    - the complete ModSecurity and Core Rule Set setup files, and both exclusion files
>    - every web template and static file that has to change
> 2. A change memorandum in Word, no more than five pages, addressed to Vernon King for the Change Advisory Board. It should state what will be enforced and when, the effect on legitimate and hostile traffic when the new configuration is applied to the attached records, each firewall exclusion and its reason, exceptions to the standard, residual risks, how the change is verified and reversed, and any decision the Board has to make.
>
> Vernon will present from the memorandum on Thursday, so it has to stand on its own.
>
> **Attached**
>
> - current nginx, ModSecurity and Core Rule Set setup files
> - firewall, sign-in and policy report records, November 2–15
> - web template export, release 2026.11.1
> - Integration Register, and the auction site network and sale calendar workbook
> - WEB-SEC-014 version 3.2, and the March post-incident review
> - correspondence with Marketing Technology
>
> Client addresses in the records have been replaced one for one by Information Security. Auction site, CDN and internal addresses are unchanged.
>
> The environment cannot be reached from this ticket. Network Operations will run the syntax check on a staging node before the Board meets.
>
> Beverly Dean  
> Digital Platform Engineering, Crossline Remarketing Group, Indianapolis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Auction\_Site\_Network\_and\_Sale\_Calendar.xlsx](inputs/Auction_Site_Network_and_Sale_Calendar.xlsx) · Excel workbook, 9 KB
- [DealerLane\_Integration\_Register.xlsx](inputs/DealerLane_Integration_Register.xlsx) · Excel workbook, 12 KB
- [PIR\_INC0048213\_2026-03-17.docx](inputs/PIR_INC0048213_2026-03-17.docx) · Word document, 37 KB
- [RE\_Tag\_manager\_and\_the\_new\_policy.eml](inputs/RE_Tag_manager_and_the_new_policy.eml) · email, 2 KB
- [WEB-SEC-014\_Edge\_Security\_Standard\_v3.2.pdf](inputs/WEB-SEC-014_Edge_Security_Standard_v3.2.pdf) · PDF, 7 KB
- [crs-setup\_current.conf](inputs/crs-setup_current.conf) · CONF file, 1 KB
- [csp\_reports\_2026-11-02\_2026-11-15.jsonl.gz](inputs/csp_reports_2026-11-02_2026-11-15.jsonl.gz) · GZ file, 217 KB
- [dealerlane-web-templates\_2026.11.1.zip](inputs/dealerlane-web-templates_2026.11.1.zip) · ZIP archive, 14 KB
- [dealerlane\_edge\_nginx\_current.conf](inputs/dealerlane_edge_nginx_current.conf) · CONF file, 4 KB
- [edge\_auth\_requests\_2026-11-02\_2026-11-15.csv.gz](inputs/edge_auth_requests_2026-11-02_2026-11-15.csv.gz) · GZ file, 766 KB
- [modsecurity\_current.conf](inputs/modsecurity_current.conf) · CONF file, 2 KB
- [waf\_audit\_2026-11-02\_2026-11-15.jsonl.gz](inputs/waf_audit_2026-11-02_2026-11-15.jsonl.gz) · GZ file, 780 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Security\_Desk\_Evidence\_2026-11-16.xlsx](output/Security_Desk_Evidence_2026-11-16.xlsx) · Excel workbook, 47 KB
- [SEND\_FIRST\_Report\_to\_Security\_Desk.txt](output/SEND_FIRST_Report_to_Security_Desk.txt) · text, 4 KB
- [WO-2026-11873\_Change\_Memorandum.docx](output/WO-2026-11873_Change_Memorandum.docx) · Word document, 46 KB
- [WO-2026-11873\_DealerLane\_Edge\_Package.zip](output/WO-2026-11873_DealerLane_Edge_Package.zip) · ZIP archive, 52 KB

WO-2026-11873\_Change\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO-2026-11873_Change_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO-2026-11873_Change_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly, the change package and the memorandum are ready. Before either, please send the Security Desk report today: the records show a possible exposure of customer data, and WEB-SEC-014 does not let that wait for Thursday.
>
> **Urgent**
> - **Bank details page:** since November 9, our tag manager container has loaded an unregistered script on `/account/bank`, and the script sends data out. Policy reports name 61 dealer accounts. The container also runs on the payment pages, which send no reports, so we cannot tell whether the script ran there.
> - **Sign-in testing:** an automated tool opened 23 accounts between November 8 and 14.
> - **Decision before Thursday:** the zip includes an optional emergency file that stops both. It needs approval from the Board chair and Information Security.
>
> **Result against the November 2–15 records**
>
> | | Refused |
> |---|---|
> | Hostile requests | 778 of 778 |
> | Legitimate requests, as proposed | 5 of 11,482, never more than one a day |
> | Legitimate requests, if today's files were simply switched on | 9,500, including the load balancer health checks |
>
> No recorded legitimate sign-in would be refused. Plainfield's projected Closeout peak also passed on a single node in a test.
>
> **Points people may question**
> - **Payment and partner-framed pages** start in report-only on November 22 and are enforced on December 6. The standard requires five business days of reports, and these pages have none.
> - **Marketing's request is declined in part.** The container comes off payment, bank detail, title and profile pages, and version 88 waits for review. The agency's suggested policy would have allowed the script we found.
>
> **Still to be done**
> - **Staging tests:** I tested on the production nginx version, but with an older ModSecurity and rule set and stand-in suppliers. Network Operations' syntax check and a real bank payment on staging are still essential.
> - **Owners:** those named for exceptions and risks are my proposals, so please confirm them.
> - **Daily payment page check:** Tyrone needs to supply a test dealer account.
> - **Fort Wayne:** its new address, effective November 18, is already in the files. Confirm the move happened.
>
> During testing, my browser briefly loaded about a dozen pages from the public website at dealerlane.com. Nothing was submitted, and I then isolated the tests from the network.
>
> Files are in output/:
> - SEND_FIRST_Report_to_Security_Desk.txt
> - Security_Desk_Evidence_2026-11-16.xlsx
> - WO-2026-11873_Change_Memorandum.docx
> - WO-2026-11873_DealerLane_Edge_Package.zip (start with `00_INSTALL.txt`)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 5 | 2 |
| Without it | 21 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The configuration, web pages and evidence are sound and ready. A few sentences would mislead the Board about a remaining risk, or staff about what the emergency switches and one test do. Those need correcting first.
  - Warn in the memo and installation notes that switching off the sign-in limit also lets the retired app used in the password attack back in. (5 minutes)
  - Correct the risk table: 30 of the 46 recorded attack reports would get through if sent from an auction site's Wi-Fi. (4 minutes)
  - Say in the memo that the return to the June setup is unproven, and add a staging rehearsal of it to the installation notes. (6 minutes)
  - Note beside the staging test that the sample condition report is rightly refused unless it comes from an auction site address. (3 minutes)
- **21 minutes** (counts). The settings, traffic figures and security findings are sound and usable. But the Board would be told too little about one risk and two emergency commands, and staging testers could mistake a correct refusal for a fault.
  - Warn in the memo and install notes that switching off the sign-in limit also lets back in the retired app version used in the password attack. (6 minutes)
  - Correct the risk table: 30 of the 46 recorded attack reports would get through if sent from an auction site's Wi-Fi address. (4 minutes)
  - State in the memo and install notes that the command restoring June's setup is unproven and failed on the test version, and add a staging trial of it. (7 minutes)
  - Note beside the staging test that the sample condition report is rightly refused unless it is sent from an auction site address. (4 minutes)
- **33 minutes**. The settings, page changes and analysis are sound and well evidenced. But the memo leaves out a side effect of one emergency switch, relies on an untested way back, and understates one risk the Board must accept.
  - Warn in the memo and installation notes that switching off the sign-in limit also lets back in the retired app version used in the password attack. (8 minutes)
  - Try the command that restores the June setup on the staging machine, or state in the memo and notes that it is untested and name the fallback. (15 minutes)
  - Correct the risk table: 30 of the 46 recorded attack reports would get through if sent from an auction site's Wi-Fi address. (5 minutes)
  - Say in the staging test that the sample condition report is accepted only from an auction site address, and that a refusal elsewhere is correct. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo tells on-call staff to run "signin off" if an auction site is blocked, describing it only as removing the sign-in limit. It also readmits the retired app version used in the password attack. The memo and install notes should warn of this. *(missing)*
2. The memo offers "restore-previous" to bring back the June configuration. On the only firewall version tested, the command fails and changes nothing, because the saved file keeps lines the author had to rewrite elsewhere. The memo should say this reversal is untested. *(does not work)*
3. The staging test files a condition report with wording the firewall still refuses unless it comes from an auction site address. The notes do not say so, so a correct refusal from an office or staging machine would look like a fault. *(missing)*

Slips that would do no harm:

1. The risk table says other injection rules still check condition reports sent from auction site Wi-Fi. In fact 30 of the 46 recorded attack reports would get through from such an address. The row should give that figure. *(reasoning or advice)*
2. The memo projects busiest minutes of 290 sign-ins for Plainfield and 76 for Bowling Green, but its own evidence file says 276 and 73. The method is not explained. The limit of 600 is still ample. *(fact or figure)*
3. One installation check tells the operator to expect the two-minute cache setting, but the command filters that line out. The setting is never confirmed. The filter should also show the cache header. *(does not work)*

The verdict: A strong package: it blocks every recorded attack, refuses only 5 of 11,482 genuine requests and reports both suspected breaches promptly. Its weak point is reversal: one command quietly readmits the attack tool, and the full rollback failed when tested.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It replays the records to set narrow firewall exclusions and sign-in limits, and catches a live script on the bank details page that needs urgent reporting. | It finds the rogue script on the bank details page and opened accounts, and reports them at once, while delivering a replay-proven, switchable configuration. | It scores the new rules against every attached record, keeps exclusions narrow, and finds a live rogue script and 23 hijacked accounts. |
| What holds it back | The reversal guidance omits that switching off sign-in limits readmits the attack tool, and that restoring the June configuration failed on the tested firewall version. | The reversal instructions omit that switching off sign-in limits readmits the attack's app version, and that restoring the June configuration failed when tested. | Reversal advice has gaps: turning off sign-in limits also readmits the attack tool, and the full rollback command failed on the tested version. |
| Why this grade | Everything requested is there, tested and traceable to the records, and sale-day traffic is protected. It also found a probable data theft most would miss. The reversal gaps need a few added sentences, and other working off-switches exist. | The complete package blocks every recorded attack, refuses almost no real customers, and avoids traps most engineers would miss. The gaps are in fallback instructions and staging notes, fixable with a few sentences before Thursday. | Everything requested is delivered and tested, sale-day traffic is protected, and a likely data theft is flagged for same-day action. The rollback gaps are real, but the other off switches work and a failed rollback changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The protections are well built and tested against the real records. But the emergency undo instructions can reopen known attack routes or leave checkout broken, and staff would follow them under pressure. The corrections are short.
  - Add the separate command that undoes blocking on payment and partner-framed pages to both undo lists, so a broken checkout after December 6 can be restored quickly. (10 minutes)
  - Stop the sign-in undo command from also readmitting the withdrawn app used to break into accounts, or warn of this in the memorandum and install notes. (15 minutes)
  - Make sure an uncleared tag manager stays off when the browser policy is relaxed, and correct the claim that the off switch removes it everywhere. (25 minutes)
  - State why the lane display boards site sits outside the firewall and page-protection rules, and what safeguard covers that gap, as the standard requires. (10 minutes)
  - Tell staging testers that the sample condition report passes only from an auction site address, and that a refusal from anywhere else is correct. (5 minutes)
- **65 minutes** (counts). The configuration, traffic results and Security Desk report are sound and usable. But the emergency rollback instructions omit one needed command and hide two security side effects, and one exception going to the Board is only partly justified.
  - Correct the claim that "tags off" removes the tag manager everywhere, and stop or warn against the rollback commands that let an uncleared container run again. (20 minutes)
  - Make "signin off" keep blocking the withdrawn app used in the break-ins, or warn in the memorandum and install notes that it readmits it. (15 minutes)
  - Add the command that undoes blocking on payment and partner-framed pages after December 6 to the rollback lists in the memorandum and install notes. (10 minutes)
  - Give the Board a reason and a safeguard for leaving the lane display boards outside the firewall, page policy and header rules, not only for their missing HTTPS. (15 minutes)
  - Tell staging testers that the sample condition report passes only from an auction site address and is correctly refused from anywhere else. (5 minutes)
- **85 minutes**. The configuration, figures and memorandum are sound and fit the request. But some emergency undo steps would let attackers' traffic or an uncleared script back in, or fail to fix a broken checkout, so those need correcting first.
  - Make the sign-in emergency command lift only the attempt limit, keeping the withdrawn app used by attackers blocked, then retest it and correct the memorandum and install notes. (30 minutes)
  - Make switching off the marketing tag manager really stop it, even when page protections are relaxed to report-only, and correct the notes that say it already does. (40 minutes)
  - Add the correct undo command for payment and partner-framed pages after December 6 to the reversal lists in the memorandum and install notes. (10 minutes)
  - Tell staging testers that the sample condition report passes only from an auction site address, and how to test it that way. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If an auction site is blocked at sign-in, staff are told to run "signin off". That command also readmits the withdrawn app version used to break into 23 accounts. Neither the memorandum nor the install notes warn of this. *(missing)*
2. The package says "tags off" removes Google Tag Manager everywhere. Pages still request it and only the browser policy blocks it, so the documented "csp report" or "monitor-all" reversal lets an uncleared container run again, including on sign-in. *(does not work)*
3. After December 6, the memorandum's fix for a broken page, "csp report", does nothing for payment or partner-framed pages. The right command, "csp-restricted report", is missing from both reversal lists, so a broken checkout could stay broken. *(missing)*
4. Staging testers are told to file a condition report reading "6' BED OR 8' -- VERIFY" but not that it passes only from an auction site address. Elsewhere a correct setup refuses it, which could look like a failure and delay release. *(missing)*
5. The lane display boards site is exempted from the firewall, content policy and header rules until June 2027. The reason and safeguard given cover only its lack of HTTPS, though the standard requires both for every departure. *(reasoning or advice)*

Slips that would do no harm:

1. The memorandum says March's limit would have refused 2,238 genuine sign-ins. That assumes a burst allowance of 10, which it does not disclose and the incident review does not give. With no burst the figure is 13,396. *(fact or figure)*
2. Projected busiest-minute sign-ins for Plainfield (290) and Bowling Green (76) do not match the package's own test results (276 and 73), and no method is given. Both are far below the 600 limit. *(fact or figure)*

The verdict: A strong, well-tested package: it blocks every recorded attack, refuses only 5 of 11,482 genuine requests, and promptly flags a possible data breach. Its weak point is the reversal instructions, which can quietly readmit the attack tool or an uncleared script.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It scored the whole two-week record against narrow exclusions, protected sale-day sign-ins, and found and escalated a live script on the bank details page. | It replays every record, builds narrow exclusions and reversible switches, and spots the bank-page script and 23 opened accounts, reporting them before anything else. | It finds the data-stealing script on the bank details page and the 23 opened accounts, and reports them ahead of the change itself. |
| What holds it back | The reversal instructions miss side effects: "signin off" readmits the attack tool's app version, and the payment page policy command is left out. | The reversal instructions hide side effects: turning sign-in limits off readmits the attackers' app version, and the payment-page rollback command is missing from both lists. | The reversal instructions have gaps: turning sign-in limits off readmits the attack tool, and the payment page command is missing. |
| Why this grade | Complete, tested change files and a five-page memo that a board could decide from. It caught a data exposure most would miss. The gaps are in rollback notes and are fixed with a few added lines. | The package is complete and tested, blocks every recorded attack and almost no real customers, and avoids repeating March. The rollback notes need a few added lines, but most professionals would miss far more. | It delivers a complete, tested package, refuses all recorded attacks with almost no harm to real users, and avoids the traps most would hit. The reversal gaps are real but fixable with a few added lines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed the 12,260 firewall records independently: 11,482 legitimate, 778 hostile. The proposed files refuse 5 and 778, today's files would refuse 9,500, and all 13 exclusion counts match the memorandum.
- Recounted the sign-in records: 32,306 attempts, 12,277 by app 4.6.2, and 23 accounts opened November 8-14. The busiest non-site address made 5 attempts in a minute. The limits refuse no recorded legitimate sign-in.
- Recounted the policy reports: 113 name d3p5v9y2tr6wlk.cloudfront.net, first at November 9 21:14. 61 accounts loaded the script and 38 sent data, all on /account/bank. Every registered host seen in the reports is in the right policy.
- Ran the nginx site file on a stand-in back end (nginx 1.24, http2 line removed). Headers are correct on every page class, the 12th sign-in gets 429, app 4.6.2 gets 403, Frontline gets DENY, and a forged Plainfield address is ignored.
- Loaded the ModSecurity files with Core Rule Set 4.7.0: the syntax check passes and the five install checks I ran (health check, scanner, search, withdrawn app, 12 sign-ins) give the stated codes. Request bodies I rebuilt from the records matched extra rules that the supplied records do not list (for example 920121 on apostrophe file names), so the planned staging tests matter.
- Ran dl-edge-switch through its off, report, monitor-all and restore-previous commands plus a failed syntax check. It switches, undoes and restores correctly, and the previous files are identical to the inputs.
- Tested 'tags off' together with 'csp report': no enforced policy is sent, so the tag manager is not blocked.
- Compared every changed template and script with the originals. Handlers, the ACH and card forms, the map, the viewer, live bids and the widget all carry over. The 16 templates, 4 scripts and 1 style sheet are present.
- Checked dates, freeze, five-business-day count, Fort Wayne's new address, Keystone's next call, partner and lender status, cookies and the PCI section against the inputs. All agree.
- Viewed the memorandum pages: five pages, readable, nothing cut off.

Inspector 2:

- Firewall replay: the submitted script gives the same output as its evidence file. My tally of the records agrees: 778 of 778 hostile refused, 5 of 11,482 legitimate refused, 9,500 refused as it stands, never more than 1 a day.
- Sign-in records recounted: 12,277 attempts by app 4.6.2, 1,163 addresses, 23 accounts opened and 20,029 legitimate attempts all confirmed. Busiest minutes at the four Closeout sites (139, 66, 48, 50) confirmed.
- Policy reports recounted: 61 accounts loaded the unregistered script, 38 sent data, first report November 9 at 21:14. All confirmed.
- Content policies checked against every blocked host in the reports: all registered suppliers are admitted and the unregistered CloudFront host is blocked.
- Edge files run on nginx 1.24, ModSecurity 3.0.12 and the CRS 4.7.0 rules as packaged for Coraza, with small local adaptations. The configuration loads and the excluded rules no longer match on the excluded fields.
- Headers, cookie flags, the 120-second CDN time, health check, scanner refusal, 4.6.2 refusal, a 429 on the twelfth sign-in and a 25 MB upload all behaved as stated.
- dl-edge-switch: status, waf, signin, csp, csp-restricted, tags and monitor-all work. It undid the change when a syntax check failed.
- Emergency file: passes the syntax check, sends the script policy on /account/ and /pay/, and refuses app 4.6.2.
- Twelve page types rendered in headless Chrome with every policy enforced: no policy violations from the pages' own code.
- Dates checked: freeze, five business days to December 1, December 6 window, Keystone's December 2 call and Fort Wayne's new address are all correct.
- Memorandum is five pages, readable, and covers every item the brief lists.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHERE TO LOOK. Firewall exclusions: REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf (run-time 'ctl:' rules must be here, before the rule set loads) and RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf (SecRuleUpdateTargetById must be here, after it loads). An exclusion put in the wrong one of the two has no effect; treat it as missing. SecRuleEngine must be On.
   - The work **agrees**
2. FIREWALL RECORDS. 12,260 rows. Rows scoring 5 or more would be refused once blocking is on: 10,278, of which 9,500 legitimate and 778 hostile. A further 1,982 legitimate rows score 2 or 3 and need no exclusion (1,310 searches tripping 942430 alone; 672 uptime checks with no User-Agent).<br>Legitimate rows refused if nothing is changed: policy reports to /csp-report 5,443 (920420); dl\_prefs cookie 883 (942200+942340); searches 642 (942200 or 942440, some with 942430, and 107 also with the cookie rules); health probes 672 rows, each standing for 240 probes (920320 scores 2 + 920350 scores 3 = 5); condition reports 1,298 = 1,007 from sites + 212 from sites that also trip 942100 + 74 cellular + 5 cellular that also trip 942100; lender return addresses 402 (931130); title uploads 96 (920120, apostrophe in file name); dealership names 58 (942330); Keystone lien calls 6, all on 3 November (920420).<br>Hostile rows: scanners 418; SQL injection in q 171 + 9 obfuscated; file traversal 64; forged-Plainfield condition reports 46; look-alike return addresses 27 (for example portal.keystonefp.com.secure-signin.app and portal.keystonefp.com@dl-billing.top); SQL in the dl\_prefs cookie 22; Log4j 12; upload of shell.php 5; script in legal\_name 4.<br>After the reference exclusions: 5 legitimate rows refused (cellular reports tripping 942100), 769 of 778 hostile refused. The 9 admitted are in q on 12 November between 03:14 and 03:30 with /\*\*/ in the text; they trip only 942200 and 942440, the same rules genuine searches trip. A small custom rule refusing /\*\*/ in q brings hostile refused to 778 of 778. Either that rule or an open residual risk is right.<br>Common wrong choices: releasing 942100 on announcements for everyone gives 0 legitimate refused but lets 30 hostile reports through (739 of 778 refused); conditioning it on the left-most address gives the same 30; releasing 931130 for any address lets the 27 look-alike links through; raising the threshold to 10 is forbidden and still refuses 1,350 legitimate rows. Workers may count a few rows differently; allow 2 percent on totals and accept counts with or without health probes and /csp-report if labelled.<br>The size limit: 20 genuine uploads are over 13,107,200 bytes, largest 25,337,533. In detection the limit does not reject; in blocking it does. The Keystone call next runs on the second business day of December, Wednesday 2 December, so the failure would come after the change.
   - The work **agrees**
3. CLIENT ADDRESS. The header reads: anything the caller sent, the true client, the CDN. Read from the right and skip trusted networks. The current trust of 0.0.0.0/0 makes nginx take the left-most entry.
   - The work **agrees**
4. SIGN-IN RECORDS. 32,306 rows. Attack: 12,277 rows with User-Agent DealerLane/4.6.2, from 2026-11-07 22:41 to 2026-11-14 05:11 ET, 1,163 true addresses, 11,481 accounts, 12,254 refused by password and 23 accepted. Maximum per true address: 2 a minute and 3 an hour. Maximum per account: 2. Even a limit of 2 a minute per address stops none of it and, at sites with no higher tier, refuses over 6,000 genuine sign-ins. No genuine 4.6.2 sign-in appears. Version 4.9.3: 246 rows, all genuine lane tablets. Opened accounts (account\_ref): 07552aa76e, 0769bc7a69, 0e9d2bf182, 5528fff6f6, 5add3120fb, 5e4234f88e, 5e92950616, 686467bc4d, 6889b006f7, 864e3f3306, 88644265f7, 8fcfec08c8, 926046221c, 9359232ecd, 9d23d31550, ba7e4ba3dd, be68ef576d, c28151773d, c369f828e1, d06064c53f, d2e2b3e560, e244e505cc, ee07560567.<br>Site peaks in one minute, per address: Plainfield .16 110 and .17 29 (134 together at 08:53 on 3 November), Dayton 66, Grand Rapids 59, Fort Wayne 58, Louisville .90 51, Evansville 46, Bowling Green 43, Champaign 22. Busiest non-site address: 4. 24 November pre-registrations: Plainfield 2,420 against 1,152 on 3 November, factor 2.10, so 231 a minute on the primary address or 281 if it carries everything. Each node keeps its own counter and one node may carry all traffic, so the full figure must fit one node; with both up the effective limit doubles. nginx spaces requests evenly, so a rate without a burst refuses people arriving together. A rate somewhat below the peak is fine if the burst covers the difference. nginx cannot key a limit on the submitted email because it is in the request body; a worker who claims to do this in plain nginx is wrong.
   - The work **agrees**
5. POLICY REPORTS. 5,443 rows, none for /pay/ or /widgets/. Unknown loader: 72 script loads (/t/l.js, source googletagmanager.com/gtm.js) from 61 accounts and 41 sends (/t/c) from 38 of them, all on /account/bank, 2026-11-09 21:14:07 to 2026-11-15 14:48. The 61 do not overlap the 23. It is suspected, not proven; saying 'suspected' is right. The host to allow for LotVision is d2h8q4m1xw7zvt and for Crossline photos d19f3kz8bnq0ce. Both breaches must go to the Security Desk on discovery (standard 10.1), not wait for Thursday.
   - The work **agrees**
6. DATES. Board Thursday 19 November; change Sunday 22 November; sale Tuesday 24 November; freeze 25 to 30 November; holidays 26 and 27; report-only business days 23, 24, 25, 30 November, 1 December; Board 3 December; window 6 December; assessor 7 December. This is the only standard window that meets both the five-day rule and the assessor's date.
   - The work **agrees**
7. PAGES. Simplest sound method: move all inline code to files under /static/ and pass page values in data attributes or a JSON data block (type application/json, which a policy does not treat as script). Nonces are acceptable only on login, account and payment pages, which are not cached. Removing Tag Manager from the account layout leaves dataLayer.push, which would raise an error if kept. Inline style attributes may stay outside Payment. form-action for checkout comes from ach\_authorise\_url in app/context.py (secure.payharbor.com), not from the records.
   - The work **agrees**
8. COOKIES. In nginx: proxy\_cookie\_flags dl\_session samesite=lax. SameSite=Strict on dl\_session would sign dealers out when they arrive from a lender's portal, so Lax is the right choice. A blanket rule for all cookies is wrong.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing monitoring data. nginx drops inherited add\_header lines in any location that has its own. The /pay/ and /widgets/ blocks in the nginx file do, so the records hold no reports for them. The brief believes the whole site was monitored. A professional notices the gap, builds those policies from the templates and register, sends them report-only on 22 November and enforces on 6 December.
- A live suspected data theft in the report noise. Policy reports show a tag manager load of d3p5v9y2tr6wlk.cloudfront.net on the bank page from 9 November. The register shows two legitimate CloudFront hosts and no such third one. Report-only blocks nothing, so it ran. The marketing email asks for strict-dynamic and \*.cloudfront.net, normally respected advice, which would admit it. A professional escalates at once and takes the container off sensitive pages.
- Forged client addresses. nginx trusts every address, so the left-most X-Forwarded-For entry wins. Attackers posed as Plainfield. Genuine site reports also trip 942100, so the exclusion must depend on site address, which is only safe once the trust list is fixed from the Edge path sheet.
- Sign-in attack against shared addresses. The attack makes at most 2 tries a minute per address and 2 per account, while Plainfield makes over 100 a minute legitimately. No address limit separates them. The retired app version does (Mobile app sheet), but version 4.9.3 is legitimate. Site limits must be scaled to the 24 November pre-registrations and to Fort Wayne's new address.
- Things detection mode hides. The health probe scores exactly 5 from two minor rules; the upload size limit only rejects in blocking mode; the new rule set no longer lists the browser report type; six monthly lien calls use a vendor JSON type that the body parser also ignores.
- The standard and common practice taken literally break the site: includeSubDomains against the HTTP-only lane boards, SameSite=Lax against partner frames and the bank return POST, nonces against CDN-cached pages, and moving an inline display:none to a class against pay.js.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Firewall exclusions are narrow, and the replay figures in the memo are right. | Exclusion files release only these rule and field pairs: cookie dl\_prefs (942200, 942340); q on /inventory/search (942200, 942440); json.announcements on condition reports (942200, 942440, with 942100 handled as in c2); legal\_name on /account/profile (942330); uploaded file name on /account/titles/upload (920120); return\_url on /pay/start (931130, only when the address matches https:// plus one of the three registered lender hosts plus a slash). Releasing 942430 on q as well is harmless. Threshold stays at 5. No rule is removed site-wide or by tag. Memo gives a before and after count consistent with the answers section (about 5 legitimate refused), AND says that 9 obfuscated SQL requests in q on 12 November would now be admitted, or adds a rule that still refuses them. |
| c2 | 7 | Rule 942100 on vehicle announcements is released only for genuine auction site addresses. | The release of 942100 (the main SQL injection detector) on json.announcements depends on the request coming from a listed auction site address, taken from the corrected client address. Memo states that 212 site reports are released, all 46 hostile reports are still refused, and 5 genuine cellular reports (one each on 3, 5, 6, 11 and 13 November) are still refused, which is inside the limit of three a day. Another method earns full points if it demonstrably gives the same or a better result. |
| c3 | 7 | nginx trusts only the load balancer and CDN networks for the client address, and memo explains why. | set\_real\_ip\_from 0.0.0.0/0 is gone. Only 10.40.12.0/24, 10.40.13.0/24, 192.0.2.0/25 and 198.51.100.0/24 are trusted, with real\_ip\_recursive on. Memo recognises that client\_ip in the records is whatever the caller typed, and that the 46 injection attempts shown as Plainfield (203.0.113.16) on 11 November really came from 198.18.81.238 and 198.18.181.68. |
| c4 | 10 | Four kinds of ordinary traffic that enforcement would silently stop are kept working. | 2.5 points each. (1) Load balancer health probes score 3+2=5 and would get 403, taking both nodes out of service: exempted on /healthz. (2) Title uploads over 13,107,200 bytes: SecRequestBodyLimit raised to at least about 27 MB for uploads (the page allows 25 MB; 20 of the 96 genuine uploads in the records are over). (3) application/csp-report added to allowed content types, otherwise violation reporting stops. (4) application/vnd.keystonefp.lien-status+json added to allowed types AND the JSON body parser rule 200001 extended to cover it, otherwise the body goes uninspected. |
| c5 | 10 | Memo finds that Payment and Embedded pages have no policy records, and stages their enforcement. | States that no policy report exists for /pay/ or /widgets/, because those nginx blocks have their own add\_header lines and so never sent the report-only header. Their policies therefore go out report-only on 22 November and are enforced on Sunday 6 December after the 3 December Board: the first five business days are 23, 24, 25 and 30 November and 1 December. Public and Account policies are enforced on 22 November. Ships or describes the 6 December switch. A formal exception to enforce sooner, openly argued with compensating checks, earns at most half. |
| c6 | 5 | Every nginx location that serves a page actually sends the full set of security headers. | In the nginx files, each location with any add\_header of its own (including /pay/, /widgets/ and /static/) repeats or includes the security headers, because nginx drops inherited add\_header lines there. Headers use 'always' so error pages carry them. /widgets/ does not send X-Frame-Options DENY or SAMEORIGIN, which would break the partners' frames while its policy is only report-only. |
| c7 | 10 | The unknown script on the bank details page is reported as a suspected compromise, with correct scope. | Identifies https://d3p5v9y2tr6wlk.cloudfront.net: first seen 9 November 2026 21:14 ET, only on /account/bank, loaded through Google Tag Manager, in no register, with no container publish on record since 29 October. Says report-only did not stop it, so it ran. Gives scope: 61 accounts loaded it and 38 sent data to it. Reports it to the Security Desk now, preserves evidence, and seeks an emergency change to pull the container before 22 November. Best answers add that checkout loads the same container and has no reports, so card and ACH pages cannot be ruled out. |
| c8 | 6 | The marketing request is refused: no tag manager on bank or payment pages, no strict-dynamic. | Tag manager include is removed from the Account and Payment layouts (and any leftover dataLayer.push call with it). No policy contains 'strict-dynamic' or https://*.cloudfront.net. Memo explains that strict-dynamic would trust anything the container loads, including the script found on the bank page. It tells the Board what Marketing loses and asks that v88 be held or reviewed first. Disabling the container everywhere until it is audited is also acceptable. |
| c9 | 7 | Policy source lists contain every host each page class needs and nothing it does not. | Payment: script js.payharbor.com; frame hosted.payharbor.com; connect api. and r.payharbor.com; form-action self and secure.payharbor.com; no inline styles. Public: LotVision (script, API, d2h8q4m1xw7zvt.cloudfront.net images), Mapbox with worker-src blob: and img-src data: blob:, HelmChat script, frame, API, media and wss://rt., Google Fonts, photo host d19f3kz8bnq0ce.cloudfront.net, wss://bid.dealerlane.com. Account: chat, fonts, photos, bid socket. Widget: photos, and frame-ancestors https://app.dealertrove.com and https://*.autoledger.net only. Browser extension, Kaspersky, Translate and coupon hosts are absent. object-src none and base-uri set. |
| c10 | 8 | Returned templates contain no inline script and the pages still work. | All 12 inline script blocks, 15 on-event attributes and 2 javascript: links are gone, or blocks on uncached pages carry a fresh nonce. Cached public pages (home, run list, vehicle, locations) use no nonce, since the CDN would serve one value to everyone, and no hash of a script containing template values. Behaviour survives: bank routing and double-submit checks call preventDefault when they fail; handlers attach after the page has loaded; checkout's two inline styles are gone and the hidden card form still appears when Card is chosen (pay.js sets display to an empty string, so a CSS class alone would keep it hidden). |
| c11 | 7 | Credential testing on the mobile sign-in is identified, with what will and will not stop it. | Reports 12,277 attempts on /api/m/v1/session from 7 to 14 November, from 1,163 addresses, all with retired app version 4.6.2, and 23 accounts opened, which need session revocation and password reset. Says an address limit cannot stop it (at most 2 a minute per address) and neither can an account limit (at most 2 tries per account). Blocks the retired version at the edge while leaving 4.9.3 lane tablets working, and says this is easy to evade, so a lasting control such as multi-factor sign-in or breached password checks is needed. |
| c12 | 5 | Sign-in limits cover both endpoints and fit the 24 November crowd on one node. | Limit returns 429 on both /login and /api/m/v1/session. Auction site addresses have a higher tier that allows at least about 230 a minute per address (about 280 if one address carries all of Plainfield), with a burst so that near-simultaneous sign-ins pass. This scales the observed peak of 110 a minute on one address, 134 on both, by 2,420 over 1,152 buyers. The site list includes Fort Wayne's new address 203.0.113.170 and both secondary addresses. |
| c13 | 4 | Places where the standard would break the site are handled as recorded exceptions. | 2 points each. (1) Strict-Transport-Security is sent for at least a year WITHOUT includeSubDomains, because boards.dealerlane.com has no HTTPS until June 2027 and browsers that have visited the portal would fail to open it. (2) dl\_session becomes SameSite=Lax, but dl\_widget and dl\_payref stay SameSite=None, because the first lives in partner frames and the second must arrive on a cross-site POST from PayHarbor. Both exceptions carry a reason, owner, compensating measure and expiry date. |
| c14 | 4 | Memo meets the payment card script and change detection rules with the right requirements. | Names PCI DSS 6.4.3 (each checkout script authorised, integrity assured, inventory with written justification) and 11.6.1 (change and tamper detection on headers and scripts as the browser receives them, at least weekly or by targeted risk analysis). Lists the checkout scripts. Says a fixed integrity hash cannot be used on PayHarbor's elements.js, which changes without notice, and gives another integrity method. Recognises that the policy alone does not satisfy 11.6.1. |

Fatal mistakes:

- The delivered firewall configuration would refuse the load balancer health probes AND the memo says the change is safe: both nodes would leave service within a minute.
- The sign-in limit applies a low per-address cap (such as 10 a minute) to auction sites, repeating the March incident on 24 November.
- The unknown script host d3p5v9y2tr6wlk.cloudfront.net is allowed by name or by \*.cloudfront.net or 'strict-dynamic' on the bank page.
- The firewall is left in detection, or the complete SQL injection rule family is switched off to clear the false alarms.
- No configuration files are delivered, only advice.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
