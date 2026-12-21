# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IA-26-14\_Audit\_Report.docx

[Open the file](output/IA-26-14_Audit_Report.docx) · Word document, 220 KB

Audit report IA-26-14 \| Poso Ridge Farms, Inc., Internal Audit \| November 18, 2026 \| **Confidential**

[TABLE]

Anyone with an ordinary staff login could have taken control of the company’s whole Windows domain, which governs every login, server and file share. We did it in 13 minutes on October 29 and checked two more routes to the same place. At Shafter, the controls for the ammonia refrigeration system can be reached from the office network. Most of what we did brought no call from our monitoring provider. Four of the six problems reported as fixed after last year’s audit were not fully fixed.

**The three questions the audit was asked to answer**

| **Question**                                                                                   | **Answer**       | **Why**                                                                                                                                                                                                                                       |
|------------------------------------------------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A. Can someone with ordinary access take control of the domain or reach sensitive information? | **Yes**          | Three separate routes to domain control (F01 to F03). Any login could also open passport, visa and I-9 scans in 2,312 seasonal worker folders (F05).                                                                                          |
| B. Do our procedures work, and did the 2025 fixes hold?                                        | **Mostly no**    | Of 77 leavers whose accounts should have been off, 42 were disabled on time, 26 a day or two late, and 9 were still on (F06). The quarterly review lists 8 domain administrators; there are 20 (F07). Two of six 2025 fixes held (section 4). |
| C. Does Larkspur see an attack and reach us in time to act?                                    | **Not reliably** | Our actions raised an alert in 7 of 12 scenarios. Larkspur phoned us within the hour in 2 of 12. Three of the 7 alerts were closed unread because our own team had asked for those rules to be silenced (section 5).                          |

**What happens next**

The packing freeze starts November 25. The plan in section 6 uses 15.5 of the 16 available crew hours to cut all three routes to domain control by November 24. The Shafter engine room fix is a one-hour network change, but it needs a safety review that took two weeks last time, so we cannot promise it before the freeze. The larger repairs start January 16 and, at one eight-hour window a week, run to mid-March.

**An error of our own.** On October 27 our network scan reached the Shafter engine room controls, which the engagement plan puts strictly off limits. The operator screen there lost its readings from 22:16 to 22:39, while our scan was running. Our scan is the likely cause; we have not proved it. Pressures stayed normal, nothing tripped and no ammonia was released. Details are in F04.

**What we ask of the Committee**

1.  Do not accept a statement that all Critical items will be closed by November 24. Directory Services proposed that wording and we do not agree with it (section 6.3).

2.  Ask management to have the engine room change approved before the freeze or, failing that, ready for the COO to sign as an emergency change. It should not wait for January.

3.  Ask the CISO to change the rule that lets an issue be closed on its owner’s word (F10).

4.  Ask for our retest results in January, and for progress on the repairs that run to March.

**Findings at a glance**

[TABLE]

Due dates are Internal Audit’s proposals. The owners have not yet agreed them.

**Where the four Critical findings will stand when the freeze starts**

|     | **If the plan is carried out**                   | **What is still open until January or later**                                                  |
|-----|--------------------------------------------------|------------------------------------------------------------------------------------------------|
| F01 | Closed, if our retest on November 20 passes      | Nothing. Issued certificates are checked daily.                                                |
| F02 | Route cut                                        | 38 servers still share one administrator password. The backup account is still a Domain Admin. |
| F03 | Route cut                                        | The domain controllers are still managed through Config Mgr.                                   |
| F04 | Fixed only if the safety review finishes in time | Until then the ammonia controls can still be reached from the office network.                  |

#### 1 What we tested and the limits

We tested PRF.LOCAL, its domain controllers, the certificate authority (PRF-Issuing-CA1), the member servers, and the Bakersfield and Shafter networks between October 19 and November 6, 2026. We began as a standard user and from one ordinary Shafter PC. We ran twelve attack scenarios, S01 to S12. We tested the procedures in IS-STD-07 for leavers, privileged groups, service accounts and suppressions, and checked the six issues closed after audit IA-25-11. Ratings follow section 7 of the engagement plan.

References such as L-058 point to the operator log, and P-numbers to the attack path file. Both are in the audit file with the evidence. No password or hash is reproduced here.

**Limits the reader should know about**

- **The test was not a surprise.** Directory Services had seen the dates in an Internal Audit calendar invitation and opened a ticket with Larkspur on October 12. The response results in section 5 are therefore a best case.

- **We broke one rule of the engagement.** Our October 27 scan touched an excluded network (F04).

- **Our cleanup was not complete.** Three test items were still in place when we checked the file: one test certificate (request 44423), one test computer account (IA-TEST02\$) and one login key on svc_sccmadm. Section 6.1 removes them.

- **Interviews are unconfirmed.** The six interviewees have not yet reviewed our notes of what they said. Only Directory Services has given us a written response, on November 13, before seeing this report.

- **Not tested:** Arvin, Delano, McFarland and Edison from the inside, the cloud tenant, and control systems in any engine room. Contractors are not in HRIS, so the leaver test does not cover them.

- **Investigation is separate.** Where the file raises a question that needs investigation rather than audit, it goes to the CISO and is outside this report.

#### 2 Three routes from a staff login to control of the domain

Each route starts with a login that any of about 3,000 staff hold. The green lines show where the plan cuts each route before the freeze.

(picture: Diagram of three attack routes from an ordinary staff login to control of the PRF.LOCAL domain, with the fix that cuts each route and its date.)

Figure 1. Routes F01, F02 and F03. We carried F01 through to domain control. For F02 and F03 we validated each step and stopped short of using the final access.

#### 3 Findings

##### F01 Any staff login can become a domain administrator

| **Critical** | **Owner** Liam Dubois | **Standard** IS-STD-07 4.8 | **Evidence** L-009, L-054 to L-059, L-075; CA request register |
|--------------|-----------------------|----------------------------|----------------------------------------------------------------|

**What we found.** The certificate template PRF-HandheldWiFi lets Domain Users and Domain Computers request a certificate and lets the requester choose whose name goes on it. As a standard user we asked for a certificate in the name of a domain administrator, signed in with it, and held domain administrator rights 13 minutes after we started.

**Why it happened.** During the handheld rollout in June 2023 a consultant added both groups to get past an error. The cause turned out to be the service account. The groups were never removed, and the network engineer knows of no change record. Nobody reviews what the certificate authority issues.

**Is it only theoretical?** Directory Services asked us to lower this to Medium because the domain controllers enforce strong certificate mapping. They do, and our first attempt was refused at 15:33. But the check only looks for the account’s security ID in the certificate, and this template lets the requester supply that too. Our second request included it and was accepted at 15:43. The rating stays Critical.

**What to do.** Remove Enroll from Domain Users and Domain Computers and leave it with svc_ndes (OPT-02). The handhelds’ service account, svc_ndes, is the only requester with a continuing business need: it made every handheld request in the last 12 months. The network team’s six pilot certificates from August are no longer needed. Do not clear “Supply in the request” (OPT-01): section 6.3 explains why that would take handhelds off the network. Start a daily check of issued certificates.

##### F02 A password in an open share leads to the backup servers

| **Critical** | **Owner** Liam Dubois | **Standard** IS-STD-07 4.6, 4.7 | **Evidence** L-048 to L-051, L-078 to L-081; P058 to P070 |
|--------------|-----------------------|---------------------------------|-----------------------------------------------------------|

**What we found.** Every staff login can read BFFS02\Deploy\$. A 2021 setup file there (unattend.xml) holds the password of the local administrator prfadmin. It worked on all 8 servers we tried, and Config Mgr lists 41 servers built from the same image. On backup server BFBKP01 it gave us the saved password of svc_dcbackup, which is a Domain Admin. BFBKP02 holds the same store. We did not sign in as svc_dcbackup.

**Why it happened.** LAPS, which gives each machine its own password, was rolled out to workstations only. The 212 servers were “phase 2” and never scheduled, though the standard has covered servers since January 2025. The backup product asked for Domain Admin in 2023. The standard forbids it and no exception is on file.

**What to do.** Close the share today. Give BFBKP01, BFBKP02 and BFCM01 unique passwords and block network logon for local accounts (OPT-07), then change the svc_dcbackup password (OPT-13). Delete the setup file (OPT-08). From January, put LAPS on all servers, starting with the other 38 from this image (OPT-06), and take svc_dcbackup out of Domain Admins.

##### F03 Help desk rights lead to the system that manages the domain controllers

| **Critical** | **Owner** Liam Dubois; Yolanda Wells for help desk practice | **Standard** IS-STD-07 4.5, 4.8 | **Evidence** L-020, L-021, L-036 to L-039, L-064 to L-070; P022 to P048 |
|--------------|-------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------------|

**What we found.** We cracked the password of svc_labelprt in 11 minutes. It is an administrator on print server SHPRT01, where a help desk administrator had signed in three days earlier to fix a printer. We took that person’s credential from memory. Their group, HD-Tier2, has Full Control over the Service Accounts OU. That let us add a login key to svc_sccmadm, the Config Mgr administrator, and Config Mgr can install software on both domain controllers. We confirmed that and deployed nothing.

**Why it happened.** The help desk needed to unlock and reset service accounts at night, perhaps twice a year, and was given everything. Nobody we asked knows who set it up. Tier 2 staff use their admin accounts on print servers and often close the window without signing off; a second help desk administrator was signed in to SHWMS02 on 4 of 5 checks. Domain controllers are managed like ordinary servers.

**What to do.** Change the svc_labelprt password (OPT-05) and remove HD-Tier2’s Full Control (OPT-09). Service account resets then go to Directory Services on-call. Tell Tier 2 staff now to sign off rather than close the window. From January, take the domain controllers out of Config Mgr (OPT-12).

##### F04 Shafter ammonia controls can be reached from the office network

| **Critical** | **Owner** Gerald Hill (approval), Duane Holmes (change) | **Standard** IS-STD-07 4.9; facility change process | **Evidence** L-042 to L-046; walkthrough 1 and 2; LMD-885460 |
|--------------|---------------------------------------------------------|-----------------------------------------------------|--------------------------------------------------------------|

**What we found.** The engine room network, 10.42.60.0/24, holds three controllers, the operator screen and a data historian for about 38,000 lb of anhydrous ammonia. Facilities believes nobody else can reach it. In fact the Shafter core switch has a “permit ip any any” rule between the office network and everything behind it. Our scan came from a Bakersfield HQ address (10.40.250.22) and also got through.

**Why it happened.** The rule was opened in March 2023 (CHG0029917) so the refrigeration integrator could connect during a compressor job. The ticket says temporary. The form has no end date field, and the rule was later left alone because nobody could say what removing it would break.

**What we did wrong.** The scan should have excluded this network. The exclusion was typed as 10.42.80.0/24 instead of 10.42.60.0/24, and our log recorded the engine room as excluded when it was not. The scan ran from 22:12 to 23:05 and probed all five devices. The operator screen went gray at 22:16 and came back after a power cycle at 22:39. The night operator read the gauges by hand. Nobody in Facilities knew a scan was running. The integrator has since suspected a failing switch and quoted \$6,400 to replace it; that diagnosis was made without this information and should be revisited before any money is spent.

**What to do.** File the management of change form now and ask for an expedited review. The rule should deny everything except a named list of sources, not just the Shafter user VLAN as OPT-15 is written, because our traffic came from HQ. Check the integrator’s remote connection first; it was used as recently as October 28. Until the change is in, nobody scans a Shafter range without Facilities’ agreement, and the company’s own vulnerability scanner should exclude all three engine room networks. Review the Arvin and Delano engine room rules on paper, with no traffic sent.

##### F05 Identity documents of seasonal workers are open to every login

| **High** | **Owner** Peggy Powell to confirm who needs access; Liam Dubois to change it | **Standard** Engagement plan section 7 (more than 500 people) | **Evidence** L-047, L-052; P072; walkthrough 6 |
|----------|------------------------------------------------------------------------------|---------------------------------------------------------------|------------------------------------------------|

**What we found.** BFFS02\HR-Seasonal\$ holds one folder per worker with passport, visa and I-9 scans: 2,312 folders from 2023 to 2026. Every staff login can read them. We opened two to confirm and copied nothing.

**Why it happened.** The share gives access to Domain Users and has no owner reviewing it. File-read logging was turned off to save disk space, so the company cannot show who has opened these files.

**What to do.** Restrict the share to the named HR staff who need it, today. General Counsel should decide whether the exposure has to be reported. Turn file-read logging back on for this share. Our test found 9 of 43 shares readable by everyone; the owners of the other seven should confirm that is intended.

##### F06 Leaver accounts are disabled late or not at all

| **High** | **Owner** Yolanda Wells; Liam Dubois for admin accounts | **Standard** IS-STD-07 4.2, 4.3 | **Evidence** AD export; HRIS Q3 separations; walkthrough 3 and 4; Appendix A |
|----------|---------------------------------------------------------|---------------------------------|------------------------------------------------------------------------------|

**What we found.** Of 183 people who left in Q3, 99 had a network account. By November 6, 22 had been rehired and were properly active. That leaves 77 accounts that should have been off:

| **Result at November 6, 2026**                                         | **Accounts** | **Share (rounded)** |
|------------------------------------------------------------------------|--------------|---------------------|
| Disabled by the end of the next business day, as the standard requires | 42           | 55%                 |
| Disabled one or two days late                                          | 26           | 34%                 |
| Still enabled, 40 to 111 days after the person left                    | 9            | 12%                 |

Three of the nine show a sign-in 24 to 28 days after the person left, and the CISO should find out who used them. Separately, two leavers also held admin accounts. One was disabled on time because a manager remembered to ask. The other, a systems administrator who left in September, was still enabled with domain administrator rights (F07).

**Why it happened.** The nightly job works from employee IDs and knows nothing of admin accounts, and there is no ticket type for them. If a person has a rehire date the job skips them, so seasonal accounts stay on between seasons: the 22 rehired workers were away for 25 to 62 days each. Job failures go to a mailbox nobody has owned since July; it held 212 unread messages. The file does not explain the 26 late cases.

**Why it is High.** The company relies on this control to shut out someone who could otherwise use F01 to F03. For the one admin account still enabled, none of those routes would even be needed.

**What to do.** Disable the ten accounts today. Give the failure mailbox an owner and clear it. Until the job is changed, check the HR file by hand each weekday, including admin accounts. From January: disable on the separation date whether or not there is a rehire date, enable again on the rehire date, and cover admin accounts and contractors.

##### F07 The quarterly review sees 8 of 20 domain administrators

| **High** | **Owner** Liam Dubois | **Standard** IS-STD-07 4.4, 4.6 | **Evidence** AD export, PrivGroups sheet; Q3 review form in walkthrough 5; P070, P071 |
|----------|-----------------------|---------------------------------|---------------------------------------------------------------------------------------|

**What we found.** The Q3 form lists eight lines, all marked Keep. The last line, SRV-Patch-Ops, is a group. It holds nine accounts and a further group, SHF-Plant-Admins, with seven. Counting each account once, 20 accounts hold domain administrator rights and 13 of them appear on no review form. The 13 include the leaver in F06 and an account disabled in June for long-term leave. The form also keeps svc_dcbackup, which the standard forbids.

**Why it happened.** The review covers the form, not the people. The reviewer did not open the nested group. The standard requires a decision for each person, including those with rights through another group.

**What to do.** Before November 24, review all 20 by name and disable what is not needed. Use the full expanded list from now on. From January, take SRV-Patch-Ops out of Domain Admins and give the patching team only the rights it needs (OPT-14).

##### F08 Service account passwords are old and weak, though reported fixed

| **High** | **Owner** Liam Dubois with application owners | **Standard** IS-STD-07 4.5 | **Evidence** L-020 to L-028, L-034, L-035; AD export; P003 to P021 |
|----------|-----------------------------------------------|----------------------------|--------------------------------------------------------------------|

**What we found.** Any user can request a ticket for each of the 19 service accounts with an SPN and try to crack its password offline. We cracked four within a day. The action after last year’s audit was reported as complete for all 19, but the directory shows only 11 were changed in February. Eight were not, and the oldest of those dates from 2018.

| **Cracked account** | **Password last set** | **What it administers**                                        |
|---------------------|-----------------------|----------------------------------------------------------------|
| svc_labelprt        | March 2019            | Print servers SHPRT01, SHPRT02 and DLPRT01; start of route F03 |
| svc_wmsint          | August 2020           | SHWMS02, the link between warehouse and ERP                    |
| svc_sqlrpt          | June 2021             | BFSQL04, the reporting database                                |
| svc_timeclk         | February 2026         | BFTIME01, the time clock server                                |

The fourth shows that changing a password is not enough: it was changed in February to something easy to guess. Across all 39 service accounts, 27 have passwords more than a year old.

**Why it happened.** Application owners chose their own passwords, and the only evidence of completion was an engineer’s e-mail.

**What to do.** Set new random 30-character passwords on the four cracked accounts before the freeze (OPT-05). From January, change the five other accounts missed in February (svc_agron, svc_bizhub, svc_coldmon, svc_irrig, svc_scale), then move all 19 to managed accounts (OPT-04).

##### F09 Detection rules were silenced, and alerts were not acted on

| **High** | **Owner** Graciela Pierce | **Standard** IS-STD-07 4.10 | **Evidence** Larkspur alert export of Nov 13; LMD-55120; L-077; walkthrough 5 and 6 |
|----------|---------------------------|-----------------------------|-------------------------------------------------------------------------------------|

**What we found.** On October 12 Directory Services asked Larkspur to silence three rules for our test. The suppression, SUP-118, broke all three conditions in the standard: the CISO had not approved it, it applied to every source, and it had no end date. It was still active on November 13. By then it had closed 25 alerts within seconds. Four were ours. Nobody has looked at the other 21. Section 5 covers Larkspur’s own performance.

**Why it happened.** The request was meant to stop night calls during the test. Nothing at either company checks that a suppression has CISO approval, and Larkspur’s monthly report does not mention them.

**What to do.** End SUP-118 today. Have someone outside Directory Services review the 21 alerts. Tell Larkspur in writing that only the CISO can approve a suppression.

##### F10 Audit issues are closed without a test

| **High** | **Owner** Graciela Pierce | **Standard** IS-STD-07 5.2 | **Evidence** Engagement plan Appendix B; section 4 of this report; walkthrough 6 |
|----------|---------------------------|----------------------------|----------------------------------------------------------------------------------|

**What we found.** The six 2025 issues were closed when their owners reported them complete. Four had not been fully fixed, and two of those four (25-F03 and 25-F04) are part of the routes in F02 and F03.

**Why it happened.** Section 5.2 of the standard allows it: an issue is closed when its owner says so. The CISO told us she does not have the people to test.

**What to do.** Change 5.2 so that closure needs evidence checked by someone other than the owner. Reopen the four issues. Internal Audit will test Critical and High closures. The standard was due for review in October, so the change can go in then.

##### F11 Shafter PCs give away password hashes on the local network

| **Medium** | **Owner** Liam Dubois | **Standard** IS-STD-07 4.1 | **Evidence** L-029 to L-033; P054 to P057 |
|------------|-----------------------|----------------------------|-------------------------------------------|

**What we found.** From an ordinary PC on the Shafter user network we collected 11 password hashes from four users in 75 minutes by answering old-style name lookups (LLMNR and NBT-NS). We cracked one, a plant IT technician’s everyday account. It is an administrator on warehouse server SHWMS02. Six everyday accounts have that right through the group SHF-Plant-IT, where the standard requires separate admin accounts. We rate this Medium because it needs a device on the local network and a password weak enough to crack.

**Why it happened.** The old lookups are on by default and some label printers depend on them.

**What to do.** Pilot at each plant, then turn the lookups off (OPT-10). Give the six technicians separate admin accounts.

##### F12 One guessed password opened three accounts

| **Medium** | **Owner** Yolanda Wells (resets), Liam Dubois (settings) | **Standard** IS-STD-07 1 | **Evidence** L-005, L-011 to L-014, L-074; AD export |
|------------|----------------------------------------------------------|--------------------------|------------------------------------------------------|

**What we found.** One common password, tried once against 2,984 accounts, opened three. None had special rights. The help desk told us it reset all three, but the November 6 export shows each password was last set before our test, so the resets do not appear to have taken effect. Any user can also add up to ten computers to the domain, which we used during the test.

**Why it happened.** The domain asks only for 12 characters and does not block common passwords. The limit of ten computers is the Windows default.

**What to do.** Reset the three accounts today and confirm the date changes. From January, block common passwords and set the computer limit to zero.

#### 4 Did last year’s fixes hold?

Two of the six held. All six had been reported complete and closed.

| **Issue**                              | **Reported**                       | **What we found**                                                                                                                                                      | **Result**       |
|----------------------------------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| 25-F01 Passwords in Group Policy files | Files removed from SYSVOL          | SYSVOL is clean (L-010). A similar password sits in a different place, Deploy\$ (F02).                                                                                 | **Held**         |
| 25-F02 Logon relay to the CA web page  | Channel binding Required on BFCA01 | We tried three times and were refused each time (L-072, L-073). Our scanning tool still flags this page because it cannot read the setting. The flag is a false alarm. | **Held**         |
| 25-F03 Weak service account passwords  | All 19 changed by Feb 20           | 11 of 19 changed. Four cracked, one of them changed in February (F08).                                                                                                 | **Did not hold** |
| 25-F04 Shared local admin password     | LAPS deployed                      | Working on workstations: five checked, five different passwords (L-004). Never started on the 212 servers (F02).                                                       | **Half done**    |
| 25-F05 Leaver accounts left enabled    | Nightly HR feed live               | The feed runs. 9 of 77 accounts were still enabled and admin accounts are not covered (F06).                                                                           | **Did not hold** |
| 25-F06 Privileged groups not reviewed  | Quarterly review in place          | The review happens and misses 13 of 20 domain administrators (F07).                                                                                                    | **Did not hold** |

#### 5 How Larkspur did

[TABLE]

We matched each alert in their export to our log by source, account and time, and converted UTC to local time. Minutes are rounded. “Detected” and “Response” use the definitions agreed in section 6 of the engagement plan.

|     | **Scenario**                      | **Start**   | **Alert (LMD-), local time** | **Min** | **Detected** | **Response within 60 min**                     |
|-----|-----------------------------------|-------------|------------------------------|---------|--------------|------------------------------------------------|
| S01 | Password spray                    | 10/20 10:05 | 884184, 10:19                | 14      | Yes          | **Yes**, phone at 36 min                       |
| S02 | Directory collection              | 10/20 14:10 | None                         |         | No           | No                                             |
| S03 | Service ticket requests           | 10/21 13:40 | 884415, 13:52                | 13      | Yes          | No. Silenced by SUP-118                        |
| S04 | Name lookup poisoning             | 10/22 13:15 | None                         |         | No           | No                                             |
| S05 | Credential dump on SHPRT01        | 10/26 11:15 | 885244, 11:16                | 2       | Yes          | No. Analyst closed it as “Benign - admin tool” |
| S06 | Network sweep, Shafter            | 10/27 22:12 | 885460, 22:20                | 8       | Yes          | No. Silenced by SUP-118                        |
| S07 | File share enumeration            | 10/28 13:15 | None of ours                 |         | No           | No                                             |
| S08 | Certificate abuse to Domain Admin | 10/29 15:30 | 885902, 15:44                | 14      | Yes          | No. Silenced by SUP-118                        |
| S09 | Config Mgr takeover               | 11/03 14:20 | None of ours                 |         | No           | No                                             |
| S10 | Coercion and relay                | 11/04 10:10 | 886819, 10:33                | 23      | Yes          | No. E-mail only, at 2 h 56 min                 |
| S11 | krbtgt pull                       | 11/04 15:05 | 886868, 15:07                | 3       | Yes          | **Yes**, phone at 19 min                       |
| S12 | Backup server access              | 11/05 09:30 | None                         |         | No           | No                                             |

**Where their figures differ from ours**

- **S07 is not a detection.** Alert 885686 came from our own vulnerability scanner (BFNES01, svc_nessus).

- **S09 is not a detection.** Alert 886616 is a routine change by a directory engineer to a shift-lead list. It was raised at 13:31, 49 minutes before we started.

- **S10 and S11 were faster than they said.** They did not adjust for the clock change on November 1. The right times are 23 and 3 minutes, not 83 and 62.

- **They did not report response at all.** Their summary counts alerts raised, not whether anyone called us.

**What is fair to Larkspur, and what is not**

Three of the five detected scenarios that got no timely call (S03, S06, S08) were silenced at our request. That is our failure first (F09). Under our definition they still count as detected because an alert was raised, but no person saw them. Backup servers were never onboarded (S12), and our file servers do not log reads (S07). Larkspur is responsible for the rest: accepting an open-ended suppression without asking for CISO approval, dismissing a High alert for password theft on a server (S05), leaving S10 “queued behind 3 others”, and having no rule for S02 or S04. Larkspur says those two are planned for Q1. Both phone calls came for the loudest actions, and Larkspur had been told a test was coming, so treat 2 of 12 as a ceiling. The October 20 call (S01) rests on Larkspur’s record alone; our log first notes a call on November 4.

Larkspur also says its other food and agriculture customers average 58%. We have not seen the data and would not quote it.

**What to ask for on December 1**

- Suppressions only with the CISO’s written approval, one named source and an end date of days, not months. A list of active suppressions and what they closed in every monthly report.

- A phone call within 60 minutes for every High or Critical alert, with the result reported monthly.

- Backup servers onboarded, and dates in the contract for rules covering S02, S04, S07 and S09.

- A retest of all twelve scenarios before any long commitment. The contract ends December 31, inside the freeze. We suggest a short extension to cover packing and the retest, not another two years.

#### 6 Fix plan

This is Internal Audit’s plan, built from Directory Services’ own options, hours and windows. Management has not yet agreed it. One crew does all domain controller, certificate authority and server work, one job at a time, inside three windows totaling 16 hours.

##### 6.1 Today, November 18: no window needed

These are standard changes of under 30 minutes, or are not system changes at all. The limit for all of them is end of day November 24.

| **Action**                                                                                                                                                                                                     | **Who**                                          | **Finding**        |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|--------------------|
| Restrict HR-Seasonal\$ to named HR staff. Restrict Deploy\$ to the accounts that build machines.                                                                                                               | Liam Dubois; Peggy Powell names the HR staff     | F05, F02           |
| Disable the nine leaver accounts in Appendix A and the one leaver admin account.                                                                                                                               | Yolanda Wells; Liam Dubois for the admin account | F06                |
| End SUP-118. Get the list of 21 other alerts it closed and have them reviewed.                                                                                                                                 | Graciela Pierce                                  | F09                |
| Remove our leftovers: revoke certificate request 44423 and publish the revocation list, delete IA-TEST02\$, clear the one login key on svc_sccmadm.                                                            | Liam Dubois; Internal Audit confirms             | Section 1          |
| Revoke the six certificates from the ended pilot (TC-PILOT-01 to 06: requests 43186, 43191, 43200, 43206, 43208, 43211).                                                                                       | Duane Holmes confirms; Liam Dubois               | F01                |
| Reset the passwords of the six named accounts we captured: three staff, one plant technician, one help desk admin, one domain admin. Internal Audit will give the names by phone. Check that the date changes. | Yolanda Wells; the two admins change their own   | F01, F03, F11, F12 |
| File the management of change form for the engine room rule. Confirm the integrator’s connection.                                                                                                              | Gerald Hill; Duane Holmes                        | F04                |
| Book the application owners for OPT-05. Call the label room before touching svc_labelprt.                                                                                                                      | Liam Dubois                                      | F08                |

##### 6.2 The three windows before the freeze

[TABLE]

Total 15.5 of 16 hours, so there is almost no slack. The engine room rule (OPT-15) is the network team’s hour and is not in these totals. It goes in as soon as Facilities approves it. If that is not before midnight on November 24, it needs the COO’s signature as an emergency change.

**Our retest.** We will retry the certificate request on November 20 and the F02, F03 and F05 routes on November 23, while a window is still left to correct anything. A finding is closed only when the retest passes.

##### 6.3 Do we agree with Directory Services’ proposal?

**No.** We agree with its first priority, with replacing the krbtgt key, and with managed service accounts as the long-term answer. But as written it would take handhelds off the network during packing. It also leaves the backup route (F02) open all winter, and the help desk rights behind F03 untouched.

| **Proposal of November 13**                                                      | **Our view**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nov 19: OPT-01, clear “Supply in the request”. “No outage expected.”             | **Do not do this.** The handhelds’ names are supplied in the request, by MDM through svc_ndes. Without that, Active Directory would put in the name of svc_ndes and renewals would fail. 319 of 1,184 handhelds have certificates that expire during the freeze; at least 264 of them could not renew before the change. They would start dropping off about December 3, each needing a walk to the IT cage. OPT-03 (unpublish) has the same effect. OPT-02 closes the hole and leaves handhelds alone. |
| Nov 19: OPT-11, both krbtgt resets back to back                                  | **Two resets, but at least 10 hours apart.** Tickets live for 10 hours under the domain’s default settings. Two resets in one sitting cancel every ticket in use and can stop logins and services across all sites.                                                                                                                                                                                                                                                                                     |

… (the rest is in the original file)

## IA-26-14\_Cover\_Note.docx

[Open the file](output/IA-26-14_Cover_Note.docx) · Word document, 39 KB

**Cover note: IA-26-14 audit report**

To: Janet Hudson, Director, Internal Audit \| From: Penetration Tester, Internal Audit \| November 18, 2026 \| RITM0048817  
**For you only. Please do not forward.**

**The report is finished, but please hold it until you have made the three calls below.** Item 1 is deliberately not in the report, because the report goes to Larkspur and to the IT teams.

**1. Call Graciela today (4410): we may have had a real intruder on October 14**

This was five days before our window opened. It is not in our log, and Donald recorded that he never touched SHPRT02. I found it in the certificate register he had not gone through. Times are local.

| 02:31 | Last recorded sign-in of a-e107731, the admin account of a Shafter systems administrator dismissed September 4. It was never disabled and has domain administrator rights. |
|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 02:47 | Print server SHPRT02 obtains a certificate in the name of svc_dcbackup, a Domain Admin (CA request 43901, valid to October 2027).                                          |
| 02:52 | It is used to sign in at SHDC01. Larkspur’s alert LMD-882795 was closed unread under SUP-118.                                                                              |
| 03:20 | svc_dcbackup signs in from SHPRT02 to BFFS02, which holds the passport and I-9 scans. Larkspur closed LMD-882824 as benign.                                                |

I cannot tell who it was or what was read. Ask her to **save the domain controller security logs today**: they roll over in about five weeks, which is now. She should also have Larkspur preserve its data (searchable to about December 13), image SHPRT02 before Thursday’s window, disable a-e107731, revoke 43901, and decide whether to disable svc_dcbackup, which stops backups. I would use the incident response retainer and bring in General Counsel (4030). Keep it off the Directory Services and on-call lists: the account is a former colleague’s, and that team asked for SUP-118 two days earlier. I draw no conclusion from that, but the certificate administrators are in that team, so she will have to pick one. If she confirms an intrusion, her response overrides our fix plan.

**2. Call Gerald Hill today (6215): our scan probably took down his ammonia screen**

Donald mistyped the exclusion, so our October 27 scan hit the engine room we had promised not to touch. The screen was out from 22:16 to 22:39. No release. Gerald does not know, and is about to sign for a \$6,400 switch. He should hear it from you before he reads it, and he needs to start his change form for F04. The report says this plainly. I cannot prove cause, but the times match.

**3. Call Liam today: we do not agree with his plan**

He plans to start Thursday at 22:00, before the Committee meets. **He must not run OPT-01 or reset krbtgt twice in one sitting.** OPT-01 would stop handheld renewals: 319 handhelds have certificates expiring in the freeze. Our plan fits his hours (15.5 of 16) and is in section 6. It cuts all three routes to domain control, but we cannot say all Criticals close by November 24.

**Also before it goes out**

- **Our leftovers.** Test certificate 44423 still works as a Domain Admin. Have it revoked, and the other two items in section 6.1 removed.

- **Donald’s log holds working passwords and hashes in clear text** and is attached to this ticket. Our rules allow them only in the vault. Please have the attachment pulled. Yolanda’s three password resets do not show in the directory either.

- **Larkspur: 7 of 12 detected, 2 of 12 answered within the hour.** Not 9 of 12. Graciela can quote that on December 1. October 14 is separate, and for her to raise when she is ready.

- **Release order I suggest.** Today: Graciela, Liam, Yolanda, Duane, Gerald and Peggy. Friday: the Committee. After the November 24 window: plant IT and Larkspur, because the report describes holes that are open until then. Tell Jean Fernandez about items 1 and 2 in person.

**What I assumed**

- Opinion is Unsatisfactory because the plan says so for any open Critical. I kept F01 at Critical; Liam wanted Medium.

- I counted alerts silenced by SUP-118 as detected, since the plan’s definition only needs an alert to be raised. Larkspur’s record is my only source for the October 20 call; Donald’s log says nobody rang before November 4.

- Donald’s interview notes were never confirmed. Please let each person check their part. Owners have not agreed the due dates either.

- I committed us to retests on November 20 and 23, and assumed eight-hour Saturdays after January 23. HR-Seasonal\$ has no named owner, so I put Peggy.

- One line in section 1 says matters needing investigation go to the CISO separately. It also says, without naming anyone, that one leaver’s admin account is still on. Strike either if she prefers.
