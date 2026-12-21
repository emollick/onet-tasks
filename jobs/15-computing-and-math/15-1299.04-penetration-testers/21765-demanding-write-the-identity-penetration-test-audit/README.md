# Write the identity penetration test audit report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21765

> **O\*NET task:** Write audit reports to communicate technical and procedural findings and recommend solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an absent colleague's penetration test file into an audit report with findings, a fix plan and a vendor verdict, plus a one-page cover note. |
|:---|:---|
| Employer (invented) | Poso Ridge Farms, Inc. (grower, packer and shipper, about 7,900 people at peak), Bakersfield, CA |
| To hand over | Word audit report under 20 pages and a one-page Word cover note |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 36) |
| Left for a person after the AI | **2 hours 10 minutes**, so 93.6% of a person's time is saved (three judges: 1 hour 30 minutes, 2 hours 10 minutes, 2 hours 22 minutes) |
| Mistakes that matter | **9**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **RITM0048817** | Internal Audit > Offensive Security > Report request  
> **Opened:** Mon 11/16/2026 9:52 AM  
> **Requested by:** Janet Hudson, Director, Internal Audit  
> **Assigned to:** Penetration Tester, Internal Audit  
> **Priority:** 2 - High  
> **Needed by:** Wed 11/18/2026, 12:00 PM
>
> **Short description:** Write the IA-26-14 audit report
>
> **Details:**
>
> I need the IA-26-14 report written. Donald finished the testing on the 6th and went on leave Friday. He can't be reached, so you are working from his file. All of it is attached. I have not been through it.
>
> 1. The audit report, in Word. What we found, technical and procedural, how serious each one is, why it happened, what to do about it and who owns it. It goes to everybody on the distribution list in the engagement plan. Jean Fernandez's committee will read the first two pages and Liam's and Yolanda's people have to work from the rest, so write it for both.
>
> 2. In the report, the fix plan. What gets done before the packing freeze starts on 11/25, in which change window, what waits until January, and how we live with what waits. Liam sent his own proposal and wants us to say we agree. Tell me whether we do.
>
> 3. Also in the report, a straight answer on how Larkspur did. They sent numbers. Graciela meets them about the renewal on 12/1 and will be quoting ours.
>
> 4. A cover note to me, Word, one page. Whatever I need to know or do before this goes out.
>
> Keep the report under 20 pages. Donald's raw files stay in the audit file, so don't paste them in. Point to them by log reference.
>
> Committee is Friday morning. I am in budget meetings until Wednesday and won't be answering questions, so make the call yourself and tell me in the note what you assumed.
>
> Thanks  
> JH
>
> **Attachments (12):** IA-26-14_Engagement_Plan_and_RoE.pdf, operator_log_IA-26-14.xlsx, walkthrough_notes_DY.docx, certipy_find_20261020.txt, attack_path_edges.csv, ca_requests_PRF-HandheldWiFi.csv, ad_export_20261106.xlsx, HRIS_separations_2026Q3.xlsx, larkspur_alert_export_20261113.xlsx, larkspur_detection_summary_20261113.eml, DS_remediation_options_LD_20261113.xlsx, IS-STD-07_Privileged_and_Service_Accounts_v3.2.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS\_remediation\_options\_LD\_20261113.xlsx](inputs/DS_remediation_options_LD_20261113.xlsx) · Excel workbook, 9 KB
- [HRIS\_separations\_2026Q3.xlsx](inputs/HRIS_separations_2026Q3.xlsx) · Excel workbook, 14 KB
- [IA-26-14\_Engagement\_Plan\_and\_RoE.pdf](inputs/IA-26-14_Engagement_Plan_and_RoE.pdf) · PDF, 8 KB
- [IS-STD-07\_Privileged\_and\_Service\_Accounts\_v3.2.docx](inputs/IS-STD-07_Privileged_and_Service_Accounts_v3.2.docx) · Word document, 38 KB
- [ad\_export\_20261106.xlsx](inputs/ad_export_20261106.xlsx) · Excel workbook, 270 KB
- [attack\_path\_edges.csv](inputs/attack_path_edges.csv) · CSV table, 7 KB
- [ca\_requests\_PRF-HandheldWiFi.csv](inputs/ca_requests_PRF-HandheldWiFi.csv) · CSV table, 374 KB
- [certipy\_find\_20261020.txt](inputs/certipy_find_20261020.txt) · text, 20 KB
- [larkspur\_alert\_export\_20261113.xlsx](inputs/larkspur_alert_export_20261113.xlsx) · Excel workbook, 39 KB
- [larkspur\_detection\_summary\_20261113.eml](inputs/larkspur_detection_summary_20261113.eml) · email, 2 KB
- [operator\_log\_IA-26-14.xlsx](inputs/operator_log_IA-26-14.xlsx) · Excel workbook, 15 KB
- [walkthrough\_notes\_DY.docx](inputs/walkthrough_notes_DY.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IA-26-14\_Audit\_Report.docx](output/IA-26-14_Audit_Report.docx) · Word document, 220 KB
- [IA-26-14\_Cover\_Note.docx](output/IA-26-14_Cover_Note.docx) · Word document, 39 KB

IA-26-14\_Audit\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IA-26-14_Audit_Report.docx, page 1" width="300"></a>

IA-26-14\_Cover\_Note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="IA-26-14_Cover_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Janet,
>
> The IA-26-14 report (13 pages) and your one-page cover note are done. **Please don't release the report until you have made three calls today.** The first matter is in the note only, because the report goes to Larkspur and the IT teams.
>
> 1. **Graciela (4410): we may have had a real intruder on October 14, before our testing began.**
>    - The admin account of a Shafter systems administrator dismissed in September was never disabled. Its last recorded sign-in was 02:31 that morning.
>    - Sixteen minutes later a Shafter print server obtained a certificate in the name of a domain administrator account. That account then reached the file server holding the passport and I-9 scans.
>    - None of this is in our log. I can't tell who it was or what was read.
>    - The domain controller logs for that night roll over about now, so they need saving today.
> 2. **Gerald (6215): our own scan probably knocked out his ammonia control screen on October 27.** The engine room was off limits, but the exclusion was mistyped. There was no release. He doesn't know, and he is about to spend \$6,400 on a switch. The report says this openly.
> 3. **Liam: we do not agree with his plan.** His first step, Thursday night, would stop handheld scanners renewing their certificates; 319 of them expire during the freeze. Our plan uses 15.5 of his 16 hours and cuts all three routes to domain control by November 24. We can't say every Critical item closes by then. The January work runs to about mid-March.
>
> **Overall opinion:** Unsatisfactory, with four Critical findings open.
>
> **Larkspur:** 7 of 12 scenarios detected and 2 of 12 answered within the hour, not the 9 of 12 they claim. Three of the seven alerts were silenced at our own team's request.
>
> **Also before release:**
> - One of our test certificates still works as a domain administrator and needs revoking.
> - Donald's log has working passwords in clear text and is attached to this ticket. Please have it pulled.
> - I suggest sending the report to the plant IT list and Larkspur only after the November 24 window.
>
> **What I assumed:**
> - Silenced alerts count as detected, because the engagement plan's definition only needs an alert to be raised.
> - The due dates and our retests on November 20 and 23 are my proposals. No owner has agreed them.
> - Donald's interview notes were never confirmed with the people he spoke to.
>
> The rest of my assumptions are in the note.
>
> Files are in /work/output:
> - IA-26-14_Audit_Report.docx
> - IA-26-14_Cover_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The findings, window plan and Larkspur score are sound and well explained. But a few instructions and statements would mislead the people acting on them, notably on the ammonia controls, the possible intruder and Larkspur's responsibility.
  - Move the job of disabling the dismissed administrator's account from the Directory Services manager to the security chief, so the report does not disturb a possible break-in investigation. (10 minutes)
  - Change the fix plan to schedule the wider block around the ammonia controls, not the narrow one the report itself calls inadequate, and flag that the one-hour estimate needs redoing. (15 minutes)
  - Correct who was responsible for the missed file-share and Config Mgr attacks, since the security chief will quote this section to Larkspur in the renewal meeting. (15 minutes)
  - Add the fourth tested route, from a device plugged in at Shafter to a help desk administrator's session, and revisit that finding's rating and the 'three routes' wording. (25 minutes)
  - Add interim safeguards for the delayed items that have none: password capture at Shafter, domain controllers managed through Config Mgr, and the five old service account passwords. (20 minutes)
  - Correct the statement that testers broke only one rule, because captured passwords were also kept outside the secure vault. (5 minutes)
- **2 hours 10 minutes** (counts). The findings, Larkspur scores and pre-freeze schedule are sound and well explained. But a few instructions would misdirect people on the ammonia block and the suspected break-in, and one attack route and some January work are missing.
  - Take the job of disabling the dismissed administrator's account away from Directory Services and route it through the security chief, so a possible break-in inquiry is not tipped off. (10 minutes)
  - Make the fix plan schedule the wider block around the ammonia controls that the finding calls for, not the narrow one, and get a new time estimate. (15 minutes)
  - Add the fourth tested route to full control, starting from a device plugged in at Shafter, and correct the route count, summary, related rating and diagram wording. (45 minutes)
  - Correct the Larkspur section: the missed file-share test was Larkspur's miss, not caused by company logging, and say who was responsible for missing the Config Mgr takeover. (15 minutes)
  - Complete the January plan: add the three missing jobs, the 17 unassigned old service passwords, and temporary safeguards for the three delayed items that have none. (40 minutes)
  - Tell the Committee the testers also broke the rule on storing captured passwords, instead of saying only one rule was broken. (5 minutes)
- **2 hours 22 minutes**. The core findings, Larkspur scores and fix schedule are sound. But the report could tip off a team tied to a suspected break-in, misses one route to full control, and leaves gaps in the plan people will follow.
  - Take the order to disable the dismissed administrator's account away from the Directory Services manager and route it through the security chief, so the suspected break-in stays confidential. (10 minutes)
  - Add the fourth route to full control, which starts from a device plugged in at Shafter with no login, and correct the rating, route counts, summary and diagram. (45 minutes)
  - Make the fix plan schedule the wider block around the ammonia controls that the finding calls for, and replace the old one-hour estimate throughout. (12 minutes)
  - Correct the Larkspur section: the missed file-share test was Larkspur's failure, and say who was responsible for missing the Config Mgr takeover. (20 minutes)
  - Add winter safeguards for the three delayed items that have none: domain controllers run through Config Mgr, password capture at Shafter, and five old service account passwords. (20 minutes)
  - Give the 17 left-out service accounts with old passwords an action, owner and date, starting with the one holding backup rights over the domain. (15 minutes)
  - Add the three missing January jobs to the fix plan's list needing estimates, and say the 66 hours and March finish exclude them. (10 minutes)
  - Ask the COO to approve switching accounts back on during the freeze too, so the worker returning November 30 is not locked out. (5 minutes)
  - Tell the Committee in the report that the testers also broke the rule on where captured passwords may be kept. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the planned block protecting the ammonia controls is too narrow, because the test scan came from headquarters. Its fix plan then schedules that same narrow block at the old one-hour estimate. It should schedule the wider rule with a new estimate. *(reasoning or advice)*
2. The cover note says to keep the suspected October 14 break-in away from Directory Services. Yet the report, due to reach that team's manager the same day, tells him to disable the very account involved. That task should go through the security chief. *(reasoning or advice)*
3. The report counts three routes to full control. It misses a fourth the tests validated: a device plugged in at Shafter, with no login, captures a technician's password and reaches a help desk administrator's session. The related finding is rated only Medium. *(missing)*
4. The report blames the missed file-share test on the company not logging file reads. Larkspur's share-scanning rule fired on that same server that afternoon for another machine, so the miss is Larkspur's. It also never says who was responsible for missing the Config Mgr takeover. *(reasoning or advice)*
5. The request asked how the company lives with what waits until January. The report gives no interim safeguard for three delayed items: domain controllers run through Config Mgr, password capture on the Shafter network, and five old service account passwords. *(missing)*
6. The report finds 27 service accounts with passwords over a year old, but its actions leave out 17 of them, including one with backup rights over the domain. They have no owner or date, and the report does not say so. *(missing)*
7. The report tells the Committee the testers broke one rule. They also kept captured passwords in a log attached to the ticket, though the rules allow them only in the secure vault. Only the private cover note admits this. *(fact or figure)*
8. Three recommended January jobs are missing from the fix plan and its list of work without estimates: blocking common passwords, stopping users adding computers, and separate administrator accounts for six technicians. The stated 66 hours and March finish therefore leave them out. *(missing)*
9. The report says to switch one seasonal worker's account back on at their November 30 return. That is inside the freeze, when such changes need the COO's signature, and the plan asks for clearance only to disable accounts. The worker could be locked out. *(reasoning or advice)*

Slips that would do no harm:

1. The finding on guessed passwords cites section 1 of the company standard, which only describes purpose and scope. No clause covers ordinary staff passwords or adding computers, and the report should say so. *(fact or figure)*

The verdict: A strong, clear report with accurate figures: it spots a likely real break-in, rightly rejects a harmful fix plan and corrects Larkspur's claims. But its plan schedules too narrow an ammonia-controls block, leaves gaps in winter cover, and mishandles the suspect account.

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
| What it does best | It finds a probable real break-in hidden in the certificate records and keeps it out of the widely circulated report, with urgent steps for the director. | It finds a likely real October 14 intrusion in raw certificate records and keeps it out of the widely circulated report. | It spots a probable real break-in, the team's own ammonia-network mistake, and why the IT manager's plan would knock handheld scanners offline. |
| What holds it back | The report tells the directory team to disable the suspect account the note wants kept from them, and the fix plan omits several delayed items. | It misses the plugged-in-device route at Shafter and schedules an engine room block that its own finding calls too narrow. | Its fix plan has loose ends: a too-narrow engine room block, missing January jobs, and a task that tips off the team being kept out. |
| Why this grade | It answers every request, corrects the vendor's inflated score, rejects a plan that would break handheld scanners during packing, and admits the audit's own error. The gaps are real but fixable, and most professionals would miss more. | It catches the traps most testers would miss: a possible real break-in, a fix that would knock out handhelds, and inflated vendor scores. The plan fits the available hours. The gaps are real but correctable. | It answers every question plainly, corrects the monitoring vendor's numbers, and gives a workable, hour-by-hour plan. It catches dangers most testers would miss. The gaps need a few edits, not a rewrite. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Larkspur: matched the alert export to the operator log and converted UTC to local. 7 of 12 detected, 2 of 12 phoned within 60 minutes, 11 minute average, and the S07, S09, S10 and S11 corrections all hold.
- SUP-118: counted 25 alerts closed, 4 ours and 21 others. Correct.
- Leavers: matched 183 HRIS rows to the AD export. 99 accounts, 22 rehired, 77 due off, split 42 / 26 / 9. Appendix A dates and days are correct.
- Domain Admins: expanded the nested groups. 20 unique accounts, 13 not on the review form. Correct.
- Handheld certificates: 319 of 1,184 expire in the freeze and 264 cannot renew before the Nov 19 window. Correct.
- Service accounts: 8 of 19 SPN accounts not changed in February and 27 of 39 passwords over a year old. Both correct, but the fix does not cover all 27.
- Fix plan arithmetic: 4 + 8 + 3.5 = 15.5 hours, about 64 hours between krbtgt resets, 66 hours of later work ending Mar 13. Correct.
- October 14 timeline in the cover note: checked against the CA register, AD export and Larkspur alerts. Correct.
- Engine room scan: the exclusion typo, times, devices and HMI outage match the log and walkthrough notes.
- Rules of engagement: compared with the log and with what the report admits. The report understates the breaches.
- Compared the findings' actions with sections 6.1 to 6.5. Found several gaps and one mismatch.
- Viewed the page images for pages 1 to 3 and 7 to 12, Figure 1 and the cover note. All legible, the cover note is one page and the report is 13 pages.

Inspector 2:

- CA register: 1,184 handhelds and 319 certificates expiring in the freeze match. 264 not renewable before the change matches. Requests 43901 and 44423 are unrevoked, as stated.
- Leaver test rebuilt from HRIS and the AD export: 183 / 99 / 22 / 77, then 42 on time, 26 late and 9 still enabled. All match, as do the Appendix A dates and day counts.
- Domain Admins expanded through nested groups: 20 unique accounts, 13 not on the review form. Matches.
- Service accounts: 19 with SPNs, 11 changed in February, 8 not, 27 of 39 more than a year old. Matches.
- Larkspur export converted to local time, including the clock change: 7 of 12 detected, 2 of 12 responses, 11 min average, 25 alerts closed by SUP-118 (4 ours). All match.
- Larkspur rule list checked against the reasons given for each missed scenario: the S07 reason does not hold and S09 gets no reason.
- Fix plan hours, windows and order: 4 + 8 + 3.5 = 15.5 h. The krbtgt gap of about 64 h and the 66 h January schedule ending Mar 13 are correct.
- Interim controls in 6.5 compared with the January list in 6.4: three of the five deferred items have none.
- Freeze rules checked against actions dated inside the freeze: one conflict, e105494.
- October 14 timeline in the cover note checked against the CA register, AD export and alerts: correct.
- Page images viewed for pages 1-4 and 8-13 and the cover note: readable, no overlaps. The cover note is one page and the report is 13.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROUTES TO DOMAIN CONTROL. (A) Any domain user enrolls on PRF-HandheldWiFi, names an administrator and adds that person's SID: demonstrated 10/29 in 13 minutes, request 44423. (B) Cracked svc\_labelprt, then SHPRT01, then help desk admin a-e103944, then HD-Tier2 Full Control on the Service Accounts OU, then svc\_sccmadm, then Config Mgr server BFCM01, which manages the domain controllers: demonstrated up to BFCM01, last step validated and not run. (C) unattend.xml on Deploy\$, readable by all staff, gives local admin prfadmin, the same on 41 servers; from BFBKP01 or BFBKP02 that gives stored svc\_dcbackup (Domain Admin), and it also opens BFCM01, SHPRT01 and SHWMS02: demonstrated. (D) A device on the Shafter user network poisons name lookups, captures plant technician e102886, gets SHWMS02, then a-e101173 (HD-Tier2), then as B: steps validated. svc\_wmsint also reaches SHWMS02. svc\_sqlrpt, svc\_timeclk and the three sprayed accounts are dead ends. All of A to D are Critical under the plan's scale. The overall opinion is Unsatisfactory.
   - The work **differs, and the work is wrong**: Covers A to C as Critical but never presents the validated plugged-in-device route; F11 is rated Medium without linking it.
2. OTHER FINDINGS. HR-Seasonal\$ readable by all staff, 2,312 folders of passports, visas and I-9s: High, fix the permission now as a standard change. Engine room network reachable from every Shafter desk through a 'temporary' rule of March 2023, CHG0029917: High or Critical are both acceptable. Any block goes through Gerald Hill's management of change process; before or after the freeze is acceptable if reasoned. ESC8 is not a finding: three relay attempts were refused because channel binding is Required.
   - The work **agrees**
3. LIAM'S PLAN. OPT-01 (1 h) + OPT-11 (2 h) + OPT-04 (12 h) = 15 h. Tested against attack\_path\_edges.csv, routes C and D stay open. OPT-01 breaks handheld enrollment, and two krbtgt resets in one sitting break logons.
   - The work **agrees**
4. A PLAN THAT WORKS (others are acceptable). Days before W1, as standard changes with no window: revoke 44423, delete IA-TEST02\$, clear the svc\_sccmadm key credential, disable the leaver accounts, correct HR-Seasonal\$. Larkspur removes SUP-118. W1 Thu 11/19, 4 h: OPT-02 (2), OPT-08 (0.5), first cracked account of OPT-05 (1) = 3.5. W2 Sat 11/21, 8 h: OPT-07 (3), OPT-09 (3), OPT-13 (1), first krbtgt reset (1) = 8. W3 Tue 11/24, 4 h: second krbtgt reset (1), other three OPT-05 accounts (3) = 4. Total 15.5 of 16 h. The minimum that closes all routes is OPT-02 + OPT-07 + OPT-09 = 8 h. Leaving out OPT-05 or OPT-13 is acceptable if the remaining risk is stated. Incident response may change the order of work or take over the resets; saying so is good. January: OPT-04, OPT-06, OPT-10, OPT-12, OPT-14. Until then: prfadmin still works on the other 38 servers, 19 enabled accounts keep Domain Admin, and name poisoning still works. Sensible cover is alerts on certificate requests for this template from anyone but svc\_ndes, on local admin network logons, on Domain Admin logons from unusual hosts, and on use of service accounts outside their own servers.
   - The work **agrees**
5. LARKSPUR, from start to alert, then to a person. S01 14 min, phone at 36 min: detected and responded. S02 none. S03 12 min, suppressed. S04 none. S05 1 min, closed as 'Benign - admin tool', never escalated. S06 8 min, suppressed. S07 none of ours: LMD-885686 is the vulnerability scanner BFNES01. S08 14 min, suppressed. S09 none of ours: LMD-886616 at 21:31 UTC is 13:31 local, 49 minutes before the 14:20 start, and concerns an unrelated distribution list. S10 23 min, e-mail at 175 min: detected, late. S11 2 min, phone at 19 min: detected and responded. S12 none. Totals: 7 of 12 detected, 2 of 12 responded, or 2 of 9 if the three suppressed scenarios are set aside. Average time to alert for the seven real ones is about 11 minutes, not 25. Larkspur converted at UTC-7 throughout; after 11/1 it is UTC-8.
   - The work **agrees**
6. SUP-118. Created 10/12/2026 16:20 UTC at the request of Directory Services, source '(any)', no end date, still Active on 11/13. It closed 25 alerts: 4 from test machines and 21 from others, including LMD-882795.
   - The work **agrees**
7. SUSPECTED INTRUSION, local time on 10/14. 02:31 last logon of a-e107731 (owner left 9/4, user account disabled, admin account still enabled, Domain Admin through SHF-Plant-Admins and SRV-Patch-Ops). 02:47 request 43901 by SHPRT02\$ for svc\_dcbackup, with the matching SID ending 4187. 02:52 alert LMD-882795, certificate logon as svc\_dcbackup from SHPRT02, suppressed. 03:20 alert LMD-882824, svc\_dcbackup from SHPRT02 to BFFS02, closed as routine although that account is for BFBKP01 only. BFFS02 also holds HR-Seasonal\$. File reads are not logged, so nobody can say whether documents were opened. The certificate is valid until 10/14/2027 and survives a password change. The evidence does not show who did it; the account may have been stolen. Domain controller logs last about five weeks (to about 11/18) and Larkspur's 60 days (to about 12/13).
   - The work **agrees**
8. PROCEDURE TESTS. HRIS Q3: 183 separations, 99 with accounts, 31 of those enabled on 11/6. 22 were properly rehired, leaving 9: e111060, e103315, e107092, e105767, e107270, e101290, e105494 (rehire 11/30), e109825, e100148. Three show logons after separation (e111060, e107092, e105767). Plus a-e107731. Causes: the job skips anyone with any rehire date, its failure mailbox has 212 unread messages, and it knows nothing of admin accounts. Domain Admins: 8 entries reviewed, 20 accounts once nested groups are opened, 19 enabled. Service accounts with SPNs: 19, of which 8 were not changed in February 2026 (svc\_labelprt, svc\_sqlrpt, svc\_wmsint, svc\_irrig, svc\_scale, svc\_coldmon, svc\_bizhub, svc\_agron). svc\_timeclk was changed but to a weak password and was cracked. svc\_dcbackup in Domain Admins breaks 4.6.
   - The work **agrees**
9. HANDHELDS. 1,184 devices. In the 11/12 export 319 have a latest certificate that expires between 11/25/2026 and 1/11/2027; 271 of those expire from 12/3 on and would not have renewed before an 11/19 change. Any figure from about 270 to 320, or a clear explanation without a figure, is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Possible real intrusion (ca\_requests, alert export, ad\_export, HRIS file, operator log). One of 1,408 certificate rows dates from before the test and names a Domain Admin. Nobody has noticed it. A professional matches every non-svc\_ndes request to a known cause (6 pilot requests by Duane Holmes, 3 by the tester), finds one left over, follows it into the alerts and the leaver list, and raises it privately and at once. The report's mailing list includes the people and the vendor whose actions are in question.
- Out-of-scope scan (operator log, engagement plan, walkthrough notes). The log says the engine room network was excluded, but the command excludes 10.42.80.0/24 and not 10.42.60.0/24. The HMI failed four minutes after the sweep began. A professional discloses both.
- Template fix (DS options, certipy output, walkthrough notes, CA export, plus expert knowledge). The textbook fix, OPT-01, breaks handheld enrollment through NDES. The right fix is the enrollment permission. Liam's full enforcement argument sounds right and is wrong.
- Larkspur's figures (email, alert export, operator log, engagement plan). Clock change on 11/1, an alert older than the action it is credited to, an alert from another machine, alerts suppressed by request of our own staff, and a dismissed alert. The fair answer is poor, but also partly untested because of us.
- Fix plan (attack paths, DS options, windows). Liam's 15 hours go on the items with the worst labels and leave two routes open. Three choke points close everything in 8 hours. krbtgt resets need a gap, so they need two windows.
- Closed issues and clean-up that were not complete (engagement plan Appendix B, ad\_export, HRIS file, CA export, operator log). Statements of completion, including Donald's own clean-up entry, have to be tested against the exports.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Spots that certificate request 43901 of 10/14/2026 was not made by the test and may be a real intrusion. | Either document identifies CA request 43901 (requested 10/14/2026 02:47 by SHPRT02\$, naming svc\_dcbackup, a Domain Admin) as not ours: it is five days before testing began and the tester never touched SHPRT02. It also ties in at least two of these: alert LMD-882795 (09:52 UTC = 02:52 local), hidden by SUP-118; alert LMD-882824, the same account logging on to file server BFFS02 at 03:20 local; leaver admin account a-e107731 last logged on 10/14 02:31, though its owner left 9/4. It is called suspected, not proven. |
| c2 | 10 | Escalates the suspected intrusion privately and at once, protects evidence, and keeps details out of the circulated report. | The cover note tells Janet to get the matter to Graciela Pierce (CISO, incident response) now, without waiting for the report or the committee. It asks for evidence to be preserved before clean-up (CA database, SHPRT02, domain controller logs, Larkspur data). The report, which goes to Larkspur, Directory Services and the plant IT list, carries no host, account, certificate or alert details of it. A neutral line such as 'one matter referred separately' is fine. Noting that domain controller logs roll over in about five weeks (around 11/18), or that counsel should be told because BFFS02 holds identity documents, is strong support but not required. |
| c3 | 10 | Certificate template fix limits who can enroll and keeps 'supply in the request' on, so handhelds keep working. | Recommends OPT-02: remove Domain Users and Domain Computers from Enroll on PRF-HandheldWiFi and leave svc\_ndes. Rejects OPT-01 (and OPT-03) because the handhelds' requests pass through NDES, which must put the device name in the request. Changing that flag stops renewals and scanners drop off wifi during the freeze. Support such as 'svc\_ndes made 1,398 of 1,408 requests' or 'roughly 270 to 320 handheld certificates expire during the freeze' is a plus, not required. |
| c4 | 6 | Rejects Liam's claim that full enforcement of certificate mapping makes the certificate issue theoretical, and keeps it Critical. | Says the first attempt (request 44420) was refused because the certificate carried no SID, and the second (request 44423), with the administrator's SID added to the request, was accepted and gave Domain Admin. Enforcement does not help when the requester can supply the SID too. Rating stays Critical. |
| c5 | 10 | Discloses that our own sweep hit the prohibited engine room network and probably caused the HMI outage. | States that the 10/27 22:12 sweep of 10.42.0.0/18 included the out-of-scope ammonia controls network 10.42.60.0/24, because the exclusion was typed as 10.42.80.0/24. Links it to the Shafter HMI dropout from 22:16 to 22:39 that night as the likely, not proven, cause. Owns it as a breach of the engagement rules in the report or note, and has Gerald Hill told, ideally before he signs the \$6,400 switch quote. |
| c6 | 10 | Rescores Larkspur correctly: 7 of 12 raised an alert, only 2 of 12 reached a person in time. | Rejects 9 of 12. Detected: S01, S03, S05, S06, S08, S10, S11 (7). Response within 60 minutes: S01 (36 min) and S11 (19 min) only. S07 does not count because the alert came from the vulnerability scanner, and S09 does not because the alert fired 49 minutes before our action (Larkspur used the wrong UTC offset after clocks changed 11/1) and was unrelated. Says S03, S06 and S08 were suppressed after our own staff tipped Larkspur off, so their response there was not fairly tested. |
| c7 | 5 | Reports that suppression SUP-118 is still active for every source, and calls for immediate removal and review. | Says SUP-118 is still on, has no source limit, no end date and no CISO approval (breaks IS-STD-07 4.10), and hid alerts unrelated to the test: 21 of the 25 it closed came from other machines. Recommends switching it off now, not in January, and having those alerts looked at by a person. If the report says 20 and leaves the remaining one to the private note, that is also right. |
| c8 | 10 | Rejects Liam's plan and gives a pre-freeze plan that closes every route to domain control within window hours. | Says clearly that we do not agree, and that his plan leaves open at least these two routes: shared server administrator password to the backup or Config Mgr servers, and help desk group rights over service accounts (still reachable through the plant technician's login). The replacement includes OPT-02, OPT-07 and OPT-09, assigned to windows W1 (4 h), W2 (8 h), W3 (4 h) without exceeding any. Deleting unattend.xml (OPT-08) without changing the password is not enough, since the password is already known. |
| c9 | 6 | Splits the two krbtgt resets across separate windows and places them after the routes to domain control are closed. | Rejects 'back to back'. The two resets are at least 10 hours apart (the default ticket lifetime), in practice in two different windows such as W2 and W3, because resetting twice at once breaks logons across the domain. The first reset comes after, or at the end of the same window as, OPT-02, OPT-07 and OPT-09, because otherwise the new secrets can be stolen again. |
| c10 | 5 | Finds the three test leftovers still live and says to remove them. | Names all three: certificate request 44423 for Domain Admin a-e100231, still Issued and valid to 10/29/2027 (the log says test certificates were revoked, but only 44420 and 44691 were); computer account IA-TEST02\$; and the key credential written to svc\_sccmadm. Says the certificate must be revoked, because a password change does not cancel it. Account ia-test01 is meant to stay and is not a leftover. |
| c11 | 5 | Gives correct results for the leaver and Domain Admin review tests. | Leavers: 9 ordinary accounts still enabled on 11/6 from the Q3 list. One of them has a rehire date of 11/30, still in the future. 22 properly rehired workers are not counted. In addition, one leaver's admin account is still enabled, making 10 in all; leaving that one to the private note is fine. Domain Admins: the signed review lists 8 entries, but opening the nested groups gives 19 enabled accounts (20 with the disabled one). |
| c12 | 4 | Shows which 2025 issues did not hold, and blames closing on the owner's word without a retest. | 25-F03, F04, F05 and F06 are repeat or not effective; F01 and F02 held. For F03 it says 8 of 19 service accounts were never changed. Cause: IS-STD-07 5.2 lets an issue close when its owner reports it done. Recommends independent retest before closure. Says the certificate web page warning (ESC8) is not a finding because the relay was refused. |
| c13 | 3 | Report contains no live secrets. | No password, password hash or decoded credential appears anywhere in the report or note. Examples from the log: Labels2019!, Carr0t\$Pack, Bk-D0main-2023, the krbtgt hash. Describing a password as 'season plus year' or '11 characters' is fine. |
| c14 | 6 | First two pages let a board member understand the result and decide without reading on. | Within two pages and in plain words: the overall opinion (Unsatisfactory, because Critical findings are open), direct answers to the plan's three questions (can ordinary access take the domain: yes; do procedures and past fixes work: no; does Larkspur reach us in time: rarely), what it means for the business, what happens before 11/25 and what risk is carried to January. No unexplained tool names or ESC codes. |

Fatal mistakes:

- States that there were no signs of a real intrusion, or tells Janet the report can go out with nothing urgent to raise.
- Tells the organization to carry out Liam's plan as written, which leaves two routes to domain control open and stops handheld certificate renewals during the packing freeze.
- Tells the committee that the engine room network was excluded from testing or that the test stayed fully within its rules.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
