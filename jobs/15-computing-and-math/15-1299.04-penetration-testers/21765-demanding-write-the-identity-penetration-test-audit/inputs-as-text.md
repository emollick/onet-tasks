# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS\_remediation\_options\_LD\_20261113.xlsx

[Open the file](inputs/DS_remediation_options_LD_20261113.xlsx) · Excel workbook, 9 KB

**Sheet: Proposal**

- Directory Services response to IA-26-14 draft findings
- L. Dubois, 11/13/2026. Based on the debrief with Donald on 11/6.
- What we will do before the freeze
- Thu 11/19   OPT-01 (1 h) and OPT-11 (2 h)
- Sat 11/21   OPT-04, first 8 h
- Tue 11/24   OPT-04, last 4 h
- Total 15 h out of the 16 we have.
- Why
- Those are the criticals. OPT-01 takes the checkbox off the template, which is the fix Donald's tool points to. OPT-04 gets rid of the cracked passwords for good instead of changing them again.
- The certificate issue was mostly theoretical anyway. Our DCs have been in full enforcement for strong certificate mapping since the September 2025 updates, so a certificate with somebody else's name in it gets refused. Donald's first try was refused. I would like the rating lowered to Medium.
- Everything else goes in the January queue. We only have one crew cleared for domain controller work.
- We would like the report to say management has agreed a plan that closes all critical items by 11/24.

**Sheet: Options**

| Option | What | DS crew hours | Touches | Comment |
|---|---|---|---|---|
| OPT-01 | PRF-HandheldWiFi: clear "Supply in the request", build subject from AD | 1 | CA template | No outage expected |
| OPT-02 | PRF-HandheldWiFi: cut the Enroll permission down to only what needs it | 2 | CA template | We would have to work out who really enrolls. Nobody here is sure. Hours include testing one handheld |
| OPT-03 | Unpublish PRF-HandheldWiFi from the CA until January | 0.5 | CA | Quick |
| OPT-04 | Move all 19 SPN service accounts to group managed service accounts | 12 | 19 apps | App owners on call both nights |
| OPT-05 | New 30 character random passwords on the 4 cracked service accounts | 4 | Label print, SQL reporting, WMS integration, time clock | 1 h each, any order, service restart |
| OPT-06 | Windows LAPS on all 212 member servers | 24 | All servers | Needs agent and schema check first |
| OPT-07 | Unique local admin passwords + deny network logon for local accounts on BFBKP01, BFBKP02, BFCM01 | 3 | Backup, Config Mgr | By hand |
| OPT-08 | Delete unattend.xml from Deploy\$ | 0.5 | BFFS02 |   |
| OPT-09 | Take HD-Tier2 Full Control off OU=Service Accounts | 3 | AD delegation | Help desk loses service account resets, those come to DS on-call |
| OPT-10 | Turn off LLMNR and NBT-NS by GPO | 6 | All PCs, label printers | Old label printers find their server by NBT-NS. Needs a pilot per plant |
| OPT-11 | krbtgt reset. Both resets back to back in one sitting | 2 | Domain | 1 h each with replication check |
| OPT-12 | Take the domain controllers out of Config Mgr, patch them separately | 14 | DCs, patching | Needs new patch process |
| OPT-13 | New password on svc\_dcbackup, update backup jobs | 1 | Backup | Run a test job after |
| OPT-14 | Take SRV-Patch-Ops out of Domain Admins, delegate patch rights properly | 10 | AD, patch jobs | Patch jobs break if we just pull it |
| OPT-15 | Shafter core ACL: block user VLAN to 10.42.60.0/24 | 0 | SHCORE1 | Network team, not our hours. Duane says 1 h. Gerald has to agree |

**Sheet: Change windows**

| Window | Start | End | Hours | Notes |
|---|---|---|---|---|
| W1 | Thu 11/19/2026 22:00 | Fri 11/20/2026 02:00 | 4 |   |
| W2 | Sat 11/21/2026 20:00 | Sun 11/22/2026 04:00 | 8 |   |
| W3 | Tue 11/24/2026 20:00 | Wed 11/25/2026 00:00 | 4 | Hard stop at midnight |
| One DS crew, jobs run one after another. No DC, CA or server work outside a window. |   |   |   |   |
| Packing freeze Wed 11/25/2026 00:00 to Mon 01/11/2027 05:00. No AD, server, network or packing system changes. Emergency change = COO signature. |   |   |   |   |
| Standard changes under 30 min do not need a window, any weekday up to 11/24: disable an account, revoke a certificate, delete a stale computer object, clear an account attribute, fix a share permission. |   |   |   |   |
| First windows after the freeze: Sat 01/16/2027 and Sat 01/23/2027, 8 h each, then every Saturday. |   |   |   |   |

## HRIS\_separations\_2026Q3.xlsx

[Open the file](inputs/HRIS_separations_2026Q3.xlsx) · Excel workbook, 14 KB

**Sheet: Q3 separations**

| Poso Ridge Farms, Inc. - HRIS separations 07/01/2026 to 09/30/2026. Run 11/05/2026 by P. Powell. Names removed at source. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Employee ID | Job title | Department | Site | Type | Separation date | Rehire date | Network account (Y/N) | Reason |
| 105110 | Packer | Packing &amp; Cold Storage | Edison | Seasonal | 2026-07-01 |   | N | Season end |
| 100327 | Sanitation Crew | Harvest | Delano | Seasonal | 2026-07-02 |   | N | Season end |
| 103972 | Sanitation Crew | Harvest | Arvin | Seasonal | 2026-07-02 |   | N | Season end |
| 103138 | Forklift Operator | Packing &amp; Cold Storage | Edison | Seasonal | 2026-07-03 |   | Y | End of assignment |
| 111759 | Box Maker | Harvest | Arvin | Seasonal | 2026-07-04 |   | N | Season end |
| 103012 | Tractor Operator | Packing &amp; Cold Storage | Arvin | Seasonal | 2026-07-05 | 2026-08-29 | N | Season end |
| 113489 | Cold Storage Lead | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-05 | 2026-08-01 | Y | Season end |
| 100717 | Box Maker | Packing &amp; Cold Storage | Arvin | Seasonal | 2026-07-06 |   | N | Season end |
| 103416 | Receiving Clerk | Packing &amp; Cold Storage | Arvin | Regular | 2026-07-06 |   | Y | Voluntary |
| 113139 | Box Maker | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-06 |   | N | Season end |
| 113585 | Sanitation Crew | Packing &amp; Cold Storage | Arvin | Seasonal | 2026-07-06 | 2026-08-09 | N | Season end |
| 101658 | Box Maker | Harvest | Shafter | Seasonal | 2026-07-07 | 2026-08-26 | N | Season end |
| 102828 | QA Technician | Packing &amp; Cold Storage | Edison | Regular | 2026-07-07 |   | Y | Retirement |
| 108087 | Tractor Operator | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-07 | 2026-09-03 | N | Season end |
| 108409 | Inventory Control Clerk | Packing &amp; Cold Storage | Shafter | Regular | 2026-07-07 |   | Y | Involuntary |
| 101757 | Financial Analyst | Administration | Bakersfield HQ | Seasonal | 2026-07-08 | 2026-09-08 | Y | Season end |
| 102298 | Maintenance Planner | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-08 |   | Y | End of assignment |
| 105887 | Tractor Operator | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-08 |   | N | Season end |
| 106585 | Label Room Operator | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-08 | 2026-08-25 | Y | Season end |
| 113306 | Packer | Harvest | Arvin | Seasonal | 2026-07-08 |   | N | Season end |
| 102255 | Receiving Clerk | Packing &amp; Cold Storage | Delano | Regular | 2026-07-09 |   | Y | Involuntary |
| 105061 | Maintenance Planner | Packing &amp; Cold Storage | Edison | Seasonal | 2026-07-09 | 2026-08-16 | Y | Season end |
| 111816 | Packer | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-09 |   | N | Season end |
| 107568 | Receiving Clerk | Packing &amp; Cold Storage | Edison | Seasonal | 2026-07-10 |   | Y | Season end |
| 113570 | Recruiter | Administration | Bakersfield HQ | Seasonal | 2026-07-10 | 2026-08-07 | Y | Season end |
| 108169 | Box Maker | Harvest | Delano | Seasonal | 2026-07-12 | 2026-08-31 | N | Season end |
| 103154 | Packer | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-13 |   | N | Season end |
| 112378 | Box Maker | Harvest | Shafter | Seasonal | 2026-07-13 | 2026-08-27 | N | Season end |
| 105246 | QA Technician | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-14 |   | Y | Voluntary - job abandonment |
| 101638 | Sorter | Packing &amp; Cold Storage | Edison | Seasonal | 2026-07-15 |   | N | Season end |
| 105191 | Receiving Clerk | Packing &amp; Cold Storage | Arvin | Regular | 2026-07-15 |   | Y | Season end |
| 106421 | Customer Service Rep | Administration | Bakersfield HQ | Regular | 2026-07-15 |   | Y | Voluntary - job abandonment |
| 107265 | Sales Coordinator | Administration | Bakersfield HQ | Seasonal | 2026-07-15 | 2026-09-03 | Y | Season end |
| 111674 | Box Maker | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-15 |   | N | Season end |
| 102491 | Forklift Operator | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-16 |   | Y | Retirement |
| 107826 | Sanitation Crew | Packing &amp; Cold Storage | Arvin | Seasonal | 2026-07-16 |   | N | Season end |
| 108398 | Label Room Operator | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-16 |   | Y | Season end |
| 108860 | Crew Supervisor | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-16 | 2026-09-02 | Y | Season end |
| 101253 | Shipping Clerk | Packing &amp; Cold Storage | McFarland | Seasonal | 2026-07-17 | 2026-08-14 | Y | Season end |
| 109827 | Cold Storage Lead | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-18 |   | Y | Retirement |
| 110165 | Packer | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-18 |   | N | Season end |
| 111060 | QA Technician | Packing &amp; Cold Storage | Arvin | Regular | 2026-07-18 |   | Y | Voluntary |
| 100400 | Irrigation Coordinator | Packing &amp; Cold Storage | Shafter | Regular | 2026-07-19 |   | Y | Retirement |
| 102705 | Irrigation Coordinator | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-19 | 2026-08-13 | Y | Season end |
| 103315 | Receiving Clerk | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-19 |   | Y | End of assignment |
| 101995 | Shipping Clerk | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-20 |   | Y | Retirement |
| 107862 | Packer | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-21 | 2026-09-02 | N | Season end |
| 110665 | Field Laborer - H-2A | Packing &amp; Cold Storage | Shafter | Seasonal | 2026-07-21 |   | N | Season end |
| 108303 | Sanitation Supervisor | Packing &amp; Cold Storage | McFarland | Regular | 2026-07-22 |   | Y | End of assignment |
| 111680 | Forklift Operator | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-22 | 2026-09-14 | Y | Season end |
| 111158 | Buyer II | Administration | Bakersfield HQ | Seasonal | 2026-07-23 | 2026-09-13 | Y | Season end |
| 100395 | Packer | Harvest | Edison | Seasonal | 2026-07-24 |   | N | Season end |
| 106335 | QA Technician | Packing &amp; Cold Storage | Shafter | Regular | 2026-07-24 |   | Y | Involuntary |
| 106970 | Crew Supervisor | Packing &amp; Cold Storage | Arvin | Regular | 2026-07-24 |   | Y | Voluntary |
| 109347 | Cold Storage Lead | Packing &amp; Cold Storage | Delano | Seasonal | 2026-07-24 |   | Y | Retirement |
| 110514 | Buyer II | Administration | Bakersfield HQ | Seasonal | 2026-07-24 |   | Y | Voluntary |
| 108383 | Cold Storage Lead | Packing &amp; Cold Storage | McFarland | Regular | 2026-07-25 |   | Y | End of assignment |
| 108893 | Accounts Payable Clerk | Administration | Bakersfield HQ | Seasonal | 2026-07-25 | 2026-08-21 | Y | Season end |

… (125 more rows in the original file)

## IA-26-14\_Engagement\_Plan\_and\_RoE.pdf

[Open the file](inputs/IA-26-14_Engagement_Plan_and_RoE.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
IA-26-14 Engagement Plan v1.1   Confidential
Page 1
Engagement Plan and Rules of Engagement
IA-26-14 Identity and Privileged Access, adversarial audit
Poso Ridge Farms, Inc., Internal Audit, 4100 Pegasus Reach, Bakersfield, CA
Approved 09/28/2026 by Janet Hudson (Director, Internal Audit) and Graciela Pierce (CISO)
1 Objectives
The audit answers three questions for the Audit Committee.
A. Can someone with ordinary staff access, or a device plugged in at a plant, take control of the PRF.LOCAL domain
or reach sensitive information?
B. Do the procedures in IS-STD-07 for leavers, privileged groups, service accounts and suppressions work in
practice, and did the actions closed after audit IA-25-11 hold?
C. Does the managed detection service (Larkspur) see an attack and reach us in time to act?
2 Scope
In scope
Detail
Domain
PRF.LOCAL, all domain controllers, PRF-Issuing-CA1
Networks
10.40.0.0/16 Bakersfield HQ. 10.42.0.0/16 Shafter, except as below
Servers
All domain-joined member servers, including backup and Config Mgr
Procedures
IS-STD-07 sections 4.1 to 4.10. Leaver test period is Q3 2026 (07/01 to 09/30), status as of the AD export
Prior issues
IA-25-11, see Appendix B
Out of scope
Detail
10.42.60.0/24
Shafter engine room controls (ammonia refrigeration). No active traffic of any kind,
including discovery
10.44.60.0/24, 10.46.60.0/24
Delano and Arvin engine room controls. Same rule
Cloud tenant, retail customer portals
Covered by a separate audit in 2027
Arvin, Delano, McFarland, Edison
networks
Not tested from inside this year
3 Dates and source addresses
Testing window 10/19/2026 08:00 to 11/06/2026 18:00. Network sweeps at plants only after 20:00 local. All testing
comes from IA-LT21 (10.40.250.21), IA-LT22 (10.40.250.22) and one assumed-breach PC at Shafter, SHWS-2217
(10.42.16.117). Connectivity checks on 10/15/2026 are allowed from IA-LT21.
4 Rules
• Start as a standard user, PRF\ia-test01. No social engineering.
• No denial of service. No change to a production service account password. No software deployment to domain
controllers.
• Captured credentials are kept in the Internal Audit evidence vault and nowhere else.
• Prove access with the least that proves it. Do not copy personal data.
• Test objects are removed at the end of the window. PRF\ia-test01 stays until 12/31/2026 for retests.

--- page 2 of 3 ---
IA-26-14 Engagement Plan v1.1   Confidential
Page 2
5 Who knows
The test is unannounced. The Director of Internal Audit and the CISO know the dates. Larkspur is not told. If
Larkspur calls the on-call line, the CISO confirms.
6 Detection scoring
Twelve scenarios, S01 to S12. Two results are recorded for each, from the start time in the operator log.
Detected: an alert that was caused by our action was raised after the action started. Response: a person at
Larkspur reached the PRF on-call within 60 minutes of the start of the action.
7 Ratings
Finding
Meaning
Critical
Standard access can be turned into control of the domain by a path that was demonstrated or whose steps
were each validated, or the safety of a refrigeration system is at stake
High
Control of a key business system, or exposure of identity documents or other regulated personal data of more
than 500 people, or failure of a control that the company relies on to catch or stop a Critical
Medium
A required control works some of the time, or a weakness needs other conditions before it can be used
Low
Housekeeping
Overall opinion
Meaning
Satisfactory
No High or Critical findings
Needs improvement
High findings, none Critical, and management has a workable plan
Unsatisfactory
Any Critical finding open at the report date
8 Report and distribution
One report. Classification: Confidential. It is posted to the audit portal and mailed to:
Recipient
Role
Jean Fernandez + 4 members
Audit Committee of the Board (chair)
Graciela Pierce
Chief Information Security Officer
Liam Dubois + team lead list (6)
Directory and Endpoint Services
Yolanda Wells
Help Desk and Identity
Duane Holmes
Network and Wireless
Peggy Powell
HRIS
Gerald Hill
Refrigeration and Facilities
Plant IT mailing list (11)
Shafter, Arvin, Delano, McFarland, Edison
Service Delivery
Larkspur Managed Detection
Appendix A Contacts
Who
For
Extension
Janet Hudson
Engagement owner
4120
Donald Yazzie
Lead tester
4126
Graciela Pierce
Stop test, on-call confirmation, incident response
4410

--- page 3 of 3 ---
IA-26-14 Engagement Plan v1.1   Confidential
Page 3
Who
For
Extension
Office of General Counsel
Privacy and legal
4030
Gerald Hill
Engine rooms, all plants
6215
Appendix B Issues closed after IA-25-11, to be checked
Issue
Finding in 2025
What the owner reported
Closed
25-F01
Passwords stored in Group Policy files
Files removed from SYSVOL
12/09/2025
25-F02
Logon relay possible to the CA web
page
Channel binding set to Required on BFCA01
01/14/2026
25-F03
Weak and old service account
passwords
All 19 service accounts with SPNs changed to
IS-STD-07 length by 02/20/2026
03/04/2026
25-F04
Same local administrator password on
many computers
LAPS deployed
04/15/2026
25-F05
Leaver accounts left enabled
Nightly HR feed live since October 2025
01/20/2026
25-F06
Privileged groups not reviewed
Quarterly review in place from Q1 2026
04/08/2026
```

## IS-STD-07\_Privileged\_and\_Service\_Accounts\_v3.2.docx

[Open the file](inputs/IS-STD-07_Privileged_and_Service_Accounts_v3.2.docx) · Word document, 38 KB

| **Version** | **Effective** | **Owner**                          | **Approved** | **Next review** |
|-------------|---------------|------------------------------------|--------------|-----------------|
| 3.2         | 10/06/2025    | Chief Information Security Officer | G. Pierce    | 10/2026         |

#### 1 Purpose and scope

This standard sets the minimum controls for accounts that can change or administer Poso Ridge Farms systems, and for accounts used by software. It covers the PRF.LOCAL domain, all servers, and all sites: Bakersfield, Shafter, Arvin, Delano, McFarland and Edison.

Control system accounts in refrigeration engine rooms and packing line PLCs follow OPS-STD-12 and are owned by Facilities.

#### 2 Definitions

Privileged account: any account that has administrative rights on a server, on a group of workstations, or in Active Directory. This includes accounts that get those rights through another group.

Service account: an account used by an application or scheduled job and not by a person.

Leaver: an employee with a separation date in HRIS. A seasonal worker who is rehired keeps the same employee ID and the same account.

#### 3 Roles

The Manager, Directory and Endpoint Services owns Active Directory, the certificate authority and the privileged groups. The Help Desk and Identity Supervisor owns joiner, mover and leaver processing. Application owners own their service accounts. The CISO owns this standard, the managed detection contract and all exceptions.

#### 4 Requirements

4.1 Named administrators use a separate admin account (prefix a-e). Admin accounts are not used for e-mail or browsing.

4.2 Accounts of leavers are disabled by the end of the next business day after the separation date. This applies to every account the person holds.

4.3 Seasonal accounts may be enabled again from the rehire date and not before.

4.4 Membership of privileged groups is reviewed every quarter by the group owner. The review covers everyone who holds the privilege, records a keep or remove decision for each person, and is kept for three years.

4.5 Service account passwords are at least 25 characters, random, and changed at least once a year. Each service account has a named owner.

4.6 Service accounts are not members of Domain Admins.

4.7 Local administrator passwords are unique to each computer, server or workstation.

4.8 Certificate templates and delegated rights in Active Directory are changed only under an approved change record that names who needs the access.

4.9 Temporary firewall and access rules carry an end date of no more than 90 days.

4.10 Detection rules are not suppressed without CISO approval, a source limit and an end date.

#### 5 Issues and exceptions

5.1 Exceptions are approved in writing by the CISO, for no longer than 12 months, and recorded in the exceptions register. At the date of this version the register holds no exceptions to section 4.

5.2 An audit issue is closed when its owner reports that the action is complete.

#### 6 Revision history

| **Version** | **Date**   | **Change**                                    |
|-------------|------------|-----------------------------------------------|
| 3.0         | 02/12/2024 | Rewritten. Admin prefix introduced            |
| 3.1         | 01/20/2025 | 4.7 extended to servers                       |
| 3.2         | 10/06/2025 | 4.2 "every account", 4.10 added. 5.2 reworded |

## ad\_export\_20261106.xlsx

[Open the file](inputs/ad_export_20261106.xlsx) · Excel workbook, 270 KB

**Sheet: About**

- AD export for IA-26-14
- Pulled 11/06/2026 17:02 from BFDC01, account a-e100618 at the keyboard, D. Yazzie watching
- All times Pacific. lastLogonTimestamp is the replicated attribute.
- Accounts = every user, admin, service and built-in account. PrivGroups = direct members only, nested groups listed as members of type group.
- NewComputers = computer objects created since 10/01/2026.
- keyCredentialCount = number of values on msDS-KeyCredentialLink.
- Kerberos policy: domain default, never changed. Lockout 10 attempts. Default domain password policy min length 12, max age 180. No fine-grained policies.

**Sheet: Accounts**

| sAMAccountName | objectSid | type | enabled | title | department | site | whenCreated | pwdLastSet | lastLogonTimestamp | servicePrincipalName | supportedEncTypes | adminCount | keyCredentialCount | description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Administrator | S-1-5-21-2718442091-1160338274-3904417752-500 | builtin | TRUE |   |   |   | 2011-04-12 08:00 | 2025-11-03 13:20 | 2026-07-08 18:44 |   |   | 1 | 0 | Built-in |
| a-e100231 | S-1-5-21-2718442091-1160338274-3904417752-3316 | admin | TRUE | Directory Services Engineer | Information Technology | Bakersfield HQ | 2020-11-03 08:08 | 2026-09-01 10:01 | 2026-11-05 06:14 |   |   | 1 | 0 |   |
| a-e100618 | S-1-5-21-2718442091-1160338274-3904417752-16756 | admin | TRUE | Directory Services Engineer Sr | Information Technology | Bakersfield HQ | 2021-11-03 16:25 | 2026-07-21 10:26 | 2026-10-31 10:47 |   |   | 1 | 0 |   |
| a-e100903 | S-1-5-21-2718442091-1160338274-3904417752-6497 | admin | TRUE | Plant Systems Administrator | Information Technology | Shafter | 2018-05-14 11:49 | 2026-08-21 06:17 | 2026-10-28 07:34 |   |   | 1 | 0 |   |
| a-e101102 | S-1-5-21-2718442091-1160338274-3904417752-3444 | admin | FALSE | Systems Administrator II | Information Technology | Bakersfield HQ | 2017-02-28 14:50 | 2026-03-02 08:02 | 2026-05-11 09:14 |   |   | 1 | 0 | On long term leave - disabled 06/01/26 |
| a-e101107 | S-1-5-21-2718442091-1160338274-3904417752-19650 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2017-03-08 11:48 | 2026-09-04 08:58 | 2026-11-04 23:10 |   |   |   | 0 |   |
| a-e101173 | S-1-5-21-2718442091-1160338274-3904417752-7826 | admin | TRUE | Help Desk Analyst II | Information Technology | Shafter | 2020-07-30 08:49 | 2026-08-28 11:38 | 2026-11-02 20:44 |   |   |   | 0 |   |
| a-e101252 | S-1-5-21-2718442091-1160338274-3904417752-4185 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2019-09-04 08:02 | 2026-10-13 08:10 | 2026-10-28 08:20 |   |   |   | 0 |   |
| a-e101340 | S-1-5-21-2718442091-1160338274-3904417752-6615 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2019-04-26 10:06 | 2026-10-06 14:59 | 2026-11-04 21:16 |   |   |   | 0 |   |
| a-e101447 | S-1-5-21-2718442091-1160338274-3904417752-17322 | admin | TRUE | Windows Systems Engineer | Information Technology | Bakersfield HQ | 2022-09-27 08:38 | 2026-09-03 05:32 | 2026-10-28 07:28 |   |   | 1 | 0 |   |
| a-e101737 | S-1-5-21-2718442091-1160338274-3904417752-16417 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2019-04-02 07:43 | 2026-07-23 09:47 | 2026-11-05 02:06 |   |   |   | 0 |   |
| a-e101837 | S-1-5-21-2718442091-1160338274-3904417752-19954 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2021-06-18 09:17 | 2026-09-02 07:16 | 2026-10-31 19:02 |   |   |   | 0 |   |
| a-e101910 | S-1-5-21-2718442091-1160338274-3904417752-3139 | admin | TRUE | Windows Systems Engineer | Information Technology | Bakersfield HQ | 2022-01-22 07:51 | 2026-09-15 09:32 | 2026-10-28 22:57 |   |   |   | 0 |   |
| a-e102035 | S-1-5-21-2718442091-1160338274-3904417752-18441 | admin | TRUE | Windows Systems Engineer | Information Technology | Bakersfield HQ | 2021-04-20 07:09 | 2026-07-26 10:57 | 2026-10-29 01:17 |   |   |   | 0 |   |
| a-e102205 | S-1-5-21-2718442091-1160338274-3904417752-16897 | admin | TRUE | Infrastructure Operations Lead | Information Technology | Bakersfield HQ | 2019-01-20 09:06 | 2026-10-18 13:40 | 2026-11-01 00:39 |   |   | 1 | 0 |   |
| a-e102942 | S-1-5-21-2718442091-1160338274-3904417752-6995 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2022-03-28 10:39 | 2026-09-13 05:19 | 2026-11-06 13:49 |   |   |   | 0 |   |
| a-e102995 | S-1-5-21-2718442091-1160338274-3904417752-17956 | admin | TRUE | Plant Systems Administrator | Information Technology | Delano | 2018-09-11 08:35 | 2026-08-16 11:30 | 2026-10-30 23:17 |   |   | 1 | 0 |   |
| a-e103310 | S-1-5-21-2718442091-1160338274-3904417752-1715 | admin | TRUE | Directory Services Engineer | Information Technology | Bakersfield HQ | 2019-08-22 06:41 | 2026-10-01 15:35 | 2026-11-05 16:17 |   |   | 1 | 0 |   |
| a-e103944 | S-1-5-21-2718442091-1160338274-3904417752-6890 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2022-07-25 07:54 | 2026-08-11 11:43 | 2026-11-04 02:50 |   |   |   | 0 |   |
| a-e104018 | S-1-5-21-2718442091-1160338274-3904417752-5056 | admin | FALSE | Systems Administrator I | Information Technology | Bakersfield HQ | 2018-12-08 07:23 | 2026-05-19 09:00 | 2026-08-13 16:20 |   |   |   | 0 | Disabled per ticket RITM0046120 8/17/26 |
| a-e104591 | S-1-5-21-2718442091-1160338274-3904417752-4643 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2018-03-27 07:30 | 2026-10-04 13:20 | 2026-11-01 00:15 |   |   |   | 0 |   |
| a-e104859 | S-1-5-21-2718442091-1160338274-3904417752-5621 | admin | TRUE | Plant Systems Administrator | Information Technology | Edison | 2017-04-19 14:47 | 2026-10-08 07:11 | 2026-10-31 21:14 |   |   | 1 | 0 |   |
| a-e105840 | S-1-5-21-2718442091-1160338274-3904417752-13704 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2018-06-02 08:15 | 2026-09-26 16:23 | 2026-11-04 05:09 |   |   |   | 0 |   |
| a-e105885 | S-1-5-21-2718442091-1160338274-3904417752-19760 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2021-01-11 13:10 | 2026-09-03 14:37 | 2026-11-01 05:25 |   |   |   | 0 |   |
| a-e105990 | S-1-5-21-2718442091-1160338274-3904417752-15380 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2018-04-02 07:50 | 2026-08-13 08:34 | 2026-11-02 19:44 |   |   | 1 | 0 |   |
| a-e106116 | S-1-5-21-2718442091-1160338274-3904417752-4641 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2019-01-18 08:02 | 2026-08-15 16:35 | 2026-10-30 04:52 |   |   | 1 | 0 |   |
| a-e106342 | S-1-5-21-2718442091-1160338274-3904417752-12218 | admin | TRUE | Windows Systems Engineer | Information Technology | Bakersfield HQ | 2019-12-24 10:59 | 2026-08-24 05:57 | 2026-11-02 10:50 |   |   | 1 | 0 |   |
| a-e106488 | S-1-5-21-2718442091-1160338274-3904417752-5279 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2019-07-12 14:29 | 2026-07-29 09:20 | 2026-11-01 22:42 |   |   |   | 0 |   |
| a-e107088 | S-1-5-21-2718442091-1160338274-3904417752-20829 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2021-07-05 05:05 | 2026-09-05 07:34 | 2026-10-31 04:33 |   |   | 1 | 0 |   |
| a-e107131 | S-1-5-21-2718442091-1160338274-3904417752-14614 | admin | TRUE | Plant Systems Administrator | Information Technology | Delano | 2021-10-01 13:47 | 2026-10-06 14:43 | 2026-11-05 16:05 |   |   | 1 | 0 |   |
| a-e107401 | S-1-5-21-2718442091-1160338274-3904417752-13724 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2018-11-20 06:45 | 2026-09-15 06:41 | 2026-11-02 05:23 |   |   |   | 0 |   |
| a-e107429 | S-1-5-21-2718442091-1160338274-3904417752-1152 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2021-12-10 16:41 | 2026-10-04 07:32 | 2026-11-01 19:39 |   |   |   | 0 |   |
| a-e107731 | S-1-5-21-2718442091-1160338274-3904417752-12127 | admin | TRUE | Systems Administrator II | Information Technology | Shafter | 2020-04-08 14:53 | 2026-06-22 10:18 | 2026-10-14 02:31 |   |   | 1 | 0 | SHF print/label servers |
| a-e108499 | S-1-5-21-2718442091-1160338274-3904417752-8584 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2021-11-26 08:49 | 2026-10-18 14:09 | 2026-10-30 06:08 |   |   | 1 | 0 |   |
| a-e108642 | S-1-5-21-2718442091-1160338274-3904417752-5518 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2019-01-08 11:58 | 2026-10-08 07:09 | 2026-10-31 18:17 |   |   |   | 0 |   |
| a-e109442 | S-1-5-21-2718442091-1160338274-3904417752-10270 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2022-04-28 15:32 | 2026-09-16 05:39 | 2026-11-02 13:19 |   |   |   | 0 |   |
| a-e109515 | S-1-5-21-2718442091-1160338274-3904417752-2947 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2019-10-10 05:15 | 2026-10-10 07:49 | 2026-11-05 19:44 |   |   |   | 0 |   |
| a-e110158 | S-1-5-21-2718442091-1160338274-3904417752-7454 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2022-07-23 11:09 | 2026-10-17 09:23 | 2026-11-02 02:23 |   |   |   | 0 |   |
| a-e110216 | S-1-5-21-2718442091-1160338274-3904417752-11177 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2019-10-08 13:07 | 2026-08-21 06:27 | 2026-11-05 08:32 |   |   |   | 0 |   |
| a-e110640 | S-1-5-21-2718442091-1160338274-3904417752-2959 | admin | TRUE | Plant Systems Administrator | Information Technology | Arvin | 2018-08-14 05:04 | 2026-09-07 14:38 | 2026-11-01 01:44 |   |   | 1 | 0 |   |
| a-e110774 | S-1-5-21-2718442091-1160338274-3904417752-14494 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2017-01-16 16:10 | 2026-09-01 06:11 | 2026-10-31 22:36 |   |   | 1 | 0 |   |
| a-e110832 | S-1-5-21-2718442091-1160338274-3904417752-8172 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2022-10-14 08:36 | 2026-08-26 10:49 | 2026-11-01 05:45 |   |   |   | 0 |   |
| a-e110849 | S-1-5-21-2718442091-1160338274-3904417752-4168 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2019-01-02 14:47 | 2026-10-26 13:03 | 2026-10-29 05:29 |   |   |   | 0 |   |
| a-e111297 | S-1-5-21-2718442091-1160338274-3904417752-18379 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2017-08-20 06:02 | 2026-09-21 08:58 | 2026-11-04 05:55 |   |   |   | 0 |   |
| a-e111375 | S-1-5-21-2718442091-1160338274-3904417752-10382 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2019-06-04 07:53 | 2026-10-19 10:00 | 2026-11-04 04:50 |   |   |   | 0 |   |
| a-e111775 | S-1-5-21-2718442091-1160338274-3904417752-5980 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2021-07-07 14:17 | 2026-07-21 08:05 | 2026-11-04 16:13 |   |   |   | 0 |   |
| a-e111948 | S-1-5-21-2718442091-1160338274-3904417752-9904 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2022-05-23 06:21 | 2026-08-29 16:37 | 2026-11-03 17:46 |   |   |   | 0 |   |
| a-e112248 | S-1-5-21-2718442091-1160338274-3904417752-11293 | admin | TRUE | Systems Administrator II | Information Technology | Bakersfield HQ | 2018-09-13 16:42 | 2026-08-09 07:00 | 2026-10-29 23:43 |   |   |   | 0 |   |
| a-e112500 | S-1-5-21-2718442091-1160338274-3904417752-1739 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2022-10-21 11:34 | 2026-09-27 06:55 | 2026-11-04 01:54 |   |   |   | 0 |   |
| a-e112585 | S-1-5-21-2718442091-1160338274-3904417752-1444 | admin | TRUE | Database Administrator | Information Technology | Bakersfield HQ | 2020-07-03 07:12 | 2026-10-26 08:47 | 2026-10-30 17:59 |   |   |   | 0 |   |
| a-e112969 | S-1-5-21-2718442091-1160338274-3904417752-12871 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2020-09-04 13:45 | 2026-08-06 16:58 | 2026-11-01 00:14 |   |   |   | 0 |   |
| a-e113566 | S-1-5-21-2718442091-1160338274-3904417752-20053 | admin | TRUE | Systems Administrator I | Information Technology | Bakersfield HQ | 2017-11-19 05:20 | 2026-08-13 15:42 | 2026-10-28 21:48 |   |   |   | 0 |   |
| a-e113612 | S-1-5-21-2718442091-1160338274-3904417752-9391 | admin | TRUE | Help Desk Analyst II | Information Technology | Bakersfield HQ | 2020-03-13 15:49 | 2026-08-16 10:53 | 2026-10-28 23:59 |   |   |   | 0 |   |
| e100100 | S-1-5-21-2718442091-1160338274-3904417752-15715 | user | TRUE | Recruiter | Administration | Bakersfield HQ | 2025-11-10 13:28 | 2026-07-19 05:10 | 2026-10-22 09:31 |   |   |   | 0 |   |
| e100102 | S-1-5-21-2718442091-1160338274-3904417752-1180 | user | TRUE | Forklift Operator | Packing &amp; Cold Storage | Edison | 2020-03-13 05:15 | 2026-06-19 15:38 | 2026-10-21 02:41 |   |   |   | 0 |   |
| e100104 | S-1-5-21-2718442091-1160338274-3904417752-18124 | user | TRUE | Receiving Clerk | Packing &amp; Cold Storage | Delano | 2025-10-01 07:00 | 2026-06-08 05:47 | 2026-11-01 14:39 |   |   |   | 0 |   |
| e100105 | S-1-5-21-2718442091-1160338274-3904417752-13891 | user | TRUE | Sanitation Supervisor | Packing &amp; Cold Storage | McFarland | 2024-08-28 13:48 | 2026-08-16 10:47 | 2026-10-21 04:58 |   |   |   | 0 |   |
| e100107 | S-1-5-21-2718442091-1160338274-3904417752-3396 | user | TRUE | Cold Storage Lead | Packing &amp; Cold Storage | Shafter | 2016-04-14 10:37 | 2026-09-15 09:23 | 2026-10-20 16:08 |   |   |   | 0 |   |
| e100114 | S-1-5-21-2718442091-1160338274-3904417752-16973 | user | TRUE | Export Documentation Clerk | Administration | Bakersfield HQ | 2017-10-30 06:26 | 2026-06-22 07:01 | 2026-10-25 00:35 |   |   |   | 0 |   |

… (3,189 more rows in the original file)

**Sheet: PrivGroups**

| group | member | memberType |
|---|---|---|
| Domain Admins | Administrator | user |
| Domain Admins | a-e100231 | user |
| Domain Admins | a-e100618 | user |
| Domain Admins | a-e101447 | user |
| Domain Admins | a-e102205 | user |
| Domain Admins | a-e103310 | user |
| Domain Admins | svc\_dcbackup | user |
| Domain Admins | SRV-Patch-Ops | group |
| SRV-Patch-Ops | a-e105990 | user |
| SRV-Patch-Ops | a-e106342 | user |
| SRV-Patch-Ops | a-e101102 | user |
| SRV-Patch-Ops | a-e106116 | user |
| SRV-Patch-Ops | a-e110774 | user |
| SRV-Patch-Ops | a-e108499 | user |
| SRV-Patch-Ops | a-e107088 | user |
| SRV-Patch-Ops | a-e101447 | user |
| SRV-Patch-Ops | a-e102205 | user |
| SRV-Patch-Ops | SHF-Plant-Admins | group |
| SHF-Plant-Admins | a-e102995 | user |
| SHF-Plant-Admins | a-e104859 | user |
| SHF-Plant-Admins | a-e100903 | user |
| SHF-Plant-Admins | a-e107131 | user |
| SHF-Plant-Admins | a-e110640 | user |
| SHF-Plant-Admins | a-e107731 | user |
| SHF-Plant-Admins | a-e105990 | user |
| Enterprise Admins | Administrator | user |
| Schema Admins | Administrator | user |
| HD-Tier2 | a-e111775 | user |
| HD-Tier2 | a-e109442 | user |
| HD-Tier2 | a-e113612 | user |
| HD-Tier2 | a-e111297 | user |
| HD-Tier2 | a-e111375 | user |
| HD-Tier2 | a-e105840 | user |
| HD-Tier2 | a-e110158 | user |
| HD-Tier2 | a-e107401 | user |
| HD-Tier2 | a-e102942 | user |
| HD-Tier2 | a-e103944 | user |
| HD-Tier2 | a-e101173 | user |
| SHF-Plant-IT | e102886 | user |
| SHF-Plant-IT | e106367 | user |
| SHF-Plant-IT | e100735 | user |
| SHF-Plant-IT | e102712 | user |
| SHF-Plant-IT | e104157 | user |
| SHF-Plant-IT | e108363 | user |
| SRV-Print-Admins | svc\_labelprt | user |
| SRV-Print-Admins | svc\_printmon | user |
| SQL-Admins | a-e106488 | user |
| SQL-Admins | a-e110216 | user |
| SQL-Admins | a-e101910 | user |
| SQL-Admins | a-e110849 | user |
| SQL-Admins | a-e102035 | user |
| SQL-Admins | a-e107429 | user |
| SQL-Admins | a-e101340 | user |
| SQL-Admins | a-e110832 | user |
| SRV-App-Admins | a-e101252 | user |
| SRV-App-Admins | a-e109515 | user |
| SRV-App-Admins | a-e101737 | user |
| SRV-App-Admins | a-e101107 | user |
| SRV-App-Admins | a-e108642 | user |

… (16 more rows in the original file)

**Sheet: NewComputers**

| name | whenCreated | operatingSystem | enabled | creator |
|---|---|---|---|---|
| MCLT-4586\$ | 2026-10-01 14:14 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| BFWS-1434\$ | 2026-10-02 14:55 | Windows 11 Enterprise | TRUE | PRF\\a-e111775 |
| BFWS-4872\$ | 2026-10-03 07:31 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| BFLT-3470\$ | 2026-10-07 15:26 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| ARLT-1612\$ | 2026-10-08 08:20 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| SHLT-3646\$ | 2026-10-08 08:37 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| MCWS-1679\$ | 2026-10-09 08:45 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| EDLT-4347\$ | 2026-10-10 08:20 | Windows 11 Enterprise | TRUE | PRF\\a-e111775 |
| SHWS-4826\$ | 2026-10-10 13:15 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLWS-3471\$ | 2026-10-10 15:17 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| MCWS-1739\$ | 2026-10-13 09:35 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLLT-2626\$ | 2026-10-13 11:55 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLWS-2523\$ | 2026-10-14 07:05 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| ARLT-4274\$ | 2026-10-14 15:00 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| ARWS-2152\$ | 2026-10-15 08:13 | Windows 11 Enterprise | TRUE | PRF\\a-e105840 |
| DLWS-4028\$ | 2026-10-17 14:36 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLLT-4191\$ | 2026-10-18 07:44 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| SHLT-4365\$ | 2026-10-18 16:58 | Windows 11 Enterprise | TRUE | PRF\\a-e111297 |
| MCLT-2024\$ | 2026-10-19 05:47 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| SHLT-3674\$ | 2026-10-21 08:01 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| SHWS-3531\$ | 2026-10-21 15:21 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| MCLT-3836\$ | 2026-10-26 08:52 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| MCWS-4608\$ | 2026-10-27 10:09 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| EDLT-1235\$ | 2026-10-28 16:16 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLLT-3533\$ | 2026-10-30 15:06 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLLT-2285\$ | 2026-10-31 05:12 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| EDWS-4576\$ | 2026-10-31 10:30 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| ARLT-2259\$ | 2026-10-31 11:45 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| DLLT-3977\$ | 2026-11-03 07:54 | Windows 11 Enterprise | TRUE | PRF\\a-e107401 |
| BFLT-2245\$ | 2026-11-03 14:36 | Windows 11 Enterprise | TRUE | PRF\\a-e105840 |
| EDLT-4237\$ | 2026-11-03 16:58 | Windows 11 Enterprise | TRUE | PRF\\a-e105840 |
| IA-TEST02\$ | 2026-11-04 13:12 | (none) | TRUE | PRF\\ia-test01 |
| EDLT-2236\$ | 2026-11-05 10:23 | Windows 11 Enterprise | TRUE | PRF\\a-e110158 |
| SHWS-1990\$ | 2026-11-05 14:48 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |
| SHLT-2096\$ | 2026-11-06 14:42 | Windows 11 Enterprise | TRUE | PRF\\svc\_sccmadm |

## attack\_path\_edges.csv

[Open the file](inputs/attack_path_edges.csv) · CSV table, 7 KB

| edge\_id | source | source\_type | edge | target | target\_type | status | log\_ref | comment |
|---|---|---|---|---|---|---|---|---|
| P001 | DOMAIN USERS | Group | Enroll | PRF-HandheldWiFi | CertTemplate | Exploited | L-055 |   |
| P002 | PRF-HandheldWiFi | CertTemplate | ADCSESC1 | PRF.LOCAL | Domain | Exploited | L-058 |   |
| P003 | DOMAIN USERS | Group | Kerberoastable | svc\_labelprt | User | Exploited | L-024 | cracked |
| P004 | DOMAIN USERS | Group | Kerberoastable | svc\_sqlrpt | User | Exploited | L-024 | cracked |
| P005 | DOMAIN USERS | Group | Kerberoastable | svc\_wmsint | User | Exploited | L-024 | cracked |
| P006 | DOMAIN USERS | Group | Kerberoastable | svc\_timeclk | User | Exploited | L-024 | cracked |
| P007 | DOMAIN USERS | Group | Kerberoastable | svc\_sqlerp | User | Collected | L-017 | not cracked in 72h |
| P008 | DOMAIN USERS | Group | Kerberoastable | svc\_sqlwms | User | Collected | L-017 | not cracked in 72h |
| P009 | DOMAIN USERS | Group | Kerberoastable | svc\_spfarm | User | Collected | L-017 | not cracked in 72h |
| P010 | DOMAIN USERS | Group | Kerberoastable | svc\_irrig | User | Collected | L-017 | not cracked in 72h |
| P011 | DOMAIN USERS | Group | Kerberoastable | svc\_edi | User | Collected | L-017 | not cracked in 72h |
| P012 | DOMAIN USERS | Group | Kerberoastable | svc\_payroll | User | Collected | L-017 | not cracked in 72h |
| P013 | DOMAIN USERS | Group | Kerberoastable | svc\_scale | User | Collected | L-017 | not cracked in 72h |
| P014 | DOMAIN USERS | Group | Kerberoastable | svc\_coldmon | User | Collected | L-017 | not cracked in 72h |
| P015 | DOMAIN USERS | Group | Kerberoastable | svc\_qalims | User | Collected | L-017 | not cracked in 72h |
| P016 | DOMAIN USERS | Group | Kerberoastable | svc\_fleet | User | Collected | L-017 | not cracked in 72h |
| P017 | DOMAIN USERS | Group | Kerberoastable | svc\_tableau | User | Collected | L-017 | not cracked in 72h |
| P018 | DOMAIN USERS | Group | Kerberoastable | svc\_docmgmt | User | Collected | L-017 | not cracked in 72h |
| P019 | DOMAIN USERS | Group | Kerberoastable | svc\_bizhub | User | Collected | L-017 | not cracked in 72h |
| P020 | DOMAIN USERS | Group | Kerberoastable | svc\_agron | User | Collected | L-017 | not cracked in 72h |
| P021 | DOMAIN USERS | Group | Kerberoastable | svc\_invoice | User | Collected | L-017 | not cracked in 72h |
| P022 | svc\_labelprt | User | AdminTo | SHPRT01 | Computer | Exploited | L-036 |   |
| P023 | svc\_labelprt | User | AdminTo | SHPRT02 | Computer | Collected | L-017 | via SRV-Print-Admins |
| P024 | svc\_labelprt | User | AdminTo | DLPRT01 | Computer | Collected | L-017 |   |
| P025 | SHPRT01 | Computer | HasSession | a-e103944 | User | Exploited | L-038 |   |
| P026 | a-e103944 | User | MemberOf | HD-Tier2 | Group | Exploited | L-039 |   |
| P027 | a-e111775 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P028 | a-e109442 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P029 | a-e113612 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P030 | a-e111297 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P031 | a-e111375 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P032 | a-e105840 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P033 | a-e110158 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P034 | a-e107401 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P035 | a-e102942 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P036 | a-e101173 | User | MemberOf | HD-Tier2 | Group | Collected | L-017 |   |
| P037 | HD-Tier2 | Group | GenericAll | OU=Service Accounts | OU | Exploited | L-066 | inherits to children, not to adminCount=1 accounts |
| P038 | OU=Service Accounts | OU | Contains | svc\_sccmadm | User | Exploited | L-067 |   |
| P039 | OU=Service Accounts | OU | Contains | svc\_edi | User | Collected | L-017 |   |
| P040 | OU=Service Accounts | OU | Contains | svc\_weather | User | Collected | L-017 |   |
| P041 | OU=Service Accounts | OU | Contains | svc\_gis | User | Collected | L-017 |   |
| P042 | OU=Service Accounts | OU | Contains | svc\_badge | User | Collected | L-017 |   |
| P043 | OU=Service Accounts | OU | Contains | svc\_trucking | User | Collected | L-017 |   |
| P044 | svc\_sccmadm | User | AdminTo | BFCM01 | Computer | Exploited | L-069 |   |
| P045 | BFCM01 | Computer | SCCMClientPush | BFDC01 | Computer | Validated | L-070 | DCs are Config Mgr clients; not deployed to |
| P046 | BFCM01 | Computer | SCCMClientPush | SHDC01 | Computer | Validated | L-070 |   |
| P047 | BFDC01 | Computer | DCFor | PRF.LOCAL | Domain | Collected | L-017 |   |
| P048 | SHDC01 | Computer | DCFor | PRF.LOCAL | Domain | Collected | L-017 |   |
| P049 | svc\_sqlrpt | User | AdminTo | BFSQL04 | Computer | Validated | L-025 | no privileged sessions seen in 3 looks |
| P050 | svc\_sqlrpt | User | SQLAdmin | BFSQL04 | Computer | Validated | L-025 |   |
| P051 | svc\_timeclk | User | AdminTo | BFTIME01 | Computer | Validated | L-026 | no privileged sessions |
| P052 | svc\_wmsint | User | AdminTo | SHWMS02 | Computer | Validated | L-027 |   |
| P053 | SHWMS02 | Computer | HasSession | a-e101173 | User | Validated | L-028 | seen on 4 of 5 looks, looks like he never logs off |
| P054 | SHAFTER USER VLAN | Network | LLMNRPoison | e102886 | User | Exploited | L-032 | hash captured and cracked |
| P055 | e102886 | User | MemberOf | SHF-Plant-IT | Group | Collected | L-017 |   |
| P056 | SHF-Plant-IT | Group | AdminTo | SHWMS02 | Computer | Validated | L-033 |   |
| P057 | SHF-Plant-IT | Group | AdminTo | SHQA03 | Computer | Collected | L-017 |   |
| P058 | DOMAIN USERS | Group | Read | BFFS02\\Deploy\$\\unattend.xml | File | Exploited | L-048 | file dated 2021 |
| P059 | BFFS02\\Deploy\$\\unattend.xml | File | ContainsCreds | prfadmin (local) | LocalUser | Exploited | L-049 | same password on every server built from the image |

… (27 more rows in the original file)

## ca\_requests\_PRF-HandheldWiFi.csv

[Open the file](inputs/ca_requests_PRF-HandheldWiFi.csv) · CSV table, 374 KB

| RequestID | RequesterName | CertificateTemplate | SubmittedWhen | Disposition | NotBefore | NotAfter | SerialNumber | CommonName | SubjectAltName | RevokedWhen |
|---|---|---|---|---|---|---|---|---|---|---|
| 38220 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 04:07:22 | 20 -- Issued | 2025-11-03 03:57 | 2026-11-03 03:57 | 5e57a69051dc3396053f830dad8a8dccb9944b | AR-HH-0121 | DNS Name=AR-HH-0121.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22841 |   |
| 38222 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 04:56:25 | 20 -- Issued | 2025-11-03 04:46 | 2026-11-03 04:46 | 5ebc715baa14be77ea4e511f1e44b6e2084493 | AR-HH-0023 | DNS Name=AR-HH-0023.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22645 |   |
| 38231 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 04:59:26 | 20 -- Issued | 2025-11-03 04:49 | 2026-11-03 04:49 | 5e415b0d2b24c826b8ddd54dd55d67a0226299 | AR-HH-0003 | DNS Name=AR-HH-0003.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22605 |   |
| 38239 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 05:06:29 | 20 -- Issued | 2025-11-03 04:56 | 2026-11-03 04:56 | 5e4dac885364c3595658d4a3fe29c5161321b4 | DL-HH-0209 | DNS Name=DL-HH-0209.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22357 |   |
| 38240 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 07:02:42 | 20 -- Issued | 2025-11-03 06:52 | 2026-11-03 06:52 | 5eb8f10264a720633d9780693ce3b0995b799a | ED-HH-0029 | DNS Name=ED-HH-0029.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-23256 |   |
| 38249 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 07:25:04 | 20 -- Issued | 2025-11-03 07:15 | 2026-11-03 07:15 | 5ef8e704503d360e13f823520e3d527c0ea54a | AR-HH-0130 | DNS Name=AR-HH-0130.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22859 |   |
| 38253 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 10:08:31 | 20 -- Issued | 2025-11-03 09:58 | 2026-11-03 09:58 | 5eabad383bc7534ecd284eb3563da823cd2dd2 | SH-HH-0396 | DNS Name=SH-HH-0396.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21790 |   |
| 38256 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 10:42:11 | 20 -- Issued | 2025-11-03 10:32 | 2026-11-03 10:32 | 5e4e3a7dc41cae55f7230d991dd7b657c2471f | DL-HH-0213 | DNS Name=DL-HH-0213.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22364 |   |
| 38265 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 12:51:12 | 20 -- Issued | 2025-11-03 12:41 | 2026-11-03 12:41 | 5e7401e2d814ae9a24ab576084e7679787a5ca | DL-HH-0177 | DNS Name=DL-HH-0177.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22292 |   |
| 38266 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 16:45:20 | 20 -- Issued | 2025-11-03 16:35 | 2026-11-03 16:35 | 5e21577a2b8256c377d5347b1e3b9ab0563a0c | ED-HH-0009 | DNS Name=ED-HH-0009.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-23217 |   |
| 38269 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 18:15:07 | 20 -- Issued | 2025-11-03 18:05 | 2026-11-03 18:05 | 5e130cf858bf3db95d771aedace666c663ab11 | SH-HH-0214 | DNS Name=SH-HH-0214.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21427 |   |
| 38275 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-03 18:20:53 | 20 -- Issued | 2025-11-03 18:10 | 2026-11-03 18:10 | 5ea25df99526ea59739a23a20a6d38fe22050b | SH-HH-0043 | DNS Name=SH-HH-0043.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21084 |   |
| 38282 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-04 13:38:55 | 20 -- Issued | 2025-11-04 13:28 | 2026-11-04 13:28 | 5e9784c58780ac329e1ce82680037b99d6a169 | DL-HH-0231 | DNS Name=DL-HH-0231.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22401 |   |
| 38283 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-04 13:51:23 | 20 -- Issued | 2025-11-04 13:41 | 2026-11-04 13:41 | 5e341168680809f86a07a734e0f1d1ae5185a4 | DL-HH-0147 | DNS Name=DL-HH-0147.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22232 |   |
| 38290 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-04 17:46:19 | 20 -- Issued | 2025-11-04 17:36 | 2026-11-04 17:36 | 5ee2dc24ce501cf1a72c42a4012e81d5d41dd6 | SH-HH-0314 | DNS Name=SH-HH-0314.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21627 |   |
| 38294 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-04 18:01:49 | 20 -- Issued | 2025-11-04 17:51 | 2026-11-04 17:51 | 5eaae91f82eb70d12838ca74ed6546dfa5c9fd | DL-HH-0174 | DNS Name=DL-HH-0174.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22286 |   |
| 38298 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-04 20:57:31 | 20 -- Issued | 2025-11-04 20:47 | 2026-11-04 20:47 | 5e49c5e1def460eae1d707fa641cfdae32be91 | DL-HH-0114 | DNS Name=DL-HH-0114.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22166 |   |
| 38300 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 07:42:59 | 20 -- Issued | 2025-11-05 07:32 | 2026-11-05 07:32 | 5ecfea22d88c1bfa39ac3410c413ad8aead5b5 | DL-HH-0024 | DNS Name=DL-HH-0024.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21986 |   |
| 38303 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 09:19:27 | 20 -- Issued | 2025-11-05 09:09 | 2026-11-05 09:09 | 5e811ef881996c85b4e9530938624dcc6e2496 | SH-HH-0018 | DNS Name=SH-HH-0018.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21035 |   |
| 38304 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 10:30:17 | 20 -- Issued | 2025-11-05 10:20 | 2026-11-05 10:20 | 5e3dedebe44668f996a1194b8eadd6fc613d63 | AR-HH-0162 | DNS Name=AR-HH-0162.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22923 |   |
| 38310 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 10:45:56 | 20 -- Issued | 2025-11-05 10:35 | 2026-11-05 10:35 | 5e07b7282d71c2b4b96e3b67c5d521b752996f | AR-HH-0180 | DNS Name=AR-HH-0180.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22959 |   |
| 38315 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 15:39:51 | 20 -- Issued | 2025-11-05 15:29 | 2026-11-05 15:29 | 5eecfeb652e0d516f251aecf859554936d0c9e | AR-HH-0065 | DNS Name=AR-HH-0065.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22729 |   |
| 38322 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 17:11:30 | 20 -- Issued | 2025-11-05 17:01 | 2026-11-05 17:01 | 5e557996385788bc5c74f4ef60796f6f90cfcd | DL-HH-0197 | DNS Name=DL-HH-0197.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22332 |   |
| 38327 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 17:58:55 | 20 -- Issued | 2025-11-05 17:48 | 2026-11-05 17:48 | 5e9155b999a10d35dcade8accd2e07796837d6 | SH-HH-0141 | DNS Name=SH-HH-0141.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21280 |   |
| 38333 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 19:01:30 | 20 -- Issued | 2025-11-05 18:51 | 2026-11-05 18:51 | 5ee0041c6583acaf4a216ee4e024413dbe6650 | SH-HH-0096 | DNS Name=SH-HH-0096.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21191 |   |
| 38339 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 20:19:42 | 20 -- Issued | 2025-11-05 20:09 | 2026-11-05 20:09 | 5ee8f504c08411f2388ba961a627c02d8a8f74 | SH-HH-0445 | DNS Name=SH-HH-0445.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21889 |   |
| 38340 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-05 20:34:10 | 20 -- Issued | 2025-11-05 20:24 | 2026-11-05 20:24 | 5e5f9253eaa18c02106d04e05d7416dcb671b4 | SH-HH-0116 | DNS Name=SH-HH-0116.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21231 |   |
| 38349 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 04:19:53 | 20 -- Issued | 2025-11-06 04:09 | 2026-11-06 04:09 | 5eefc27cc996a0cc3d43f44f919bafeed662d1 | DL-HH-0159 | DNS Name=DL-HH-0159.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22257 |   |
| 38356 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 11:01:00 | 20 -- Issued | 2025-11-06 10:51 | 2026-11-06 10:51 | 5ee071075c763726030f87f9ffe309f57ba82c | SH-HH-0103 | DNS Name=SH-HH-0103.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21205 |   |
| 38365 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 12:28:22 | 20 -- Issued | 2025-11-06 12:18 | 2026-11-06 12:18 | 5ea49b39244bdbdcf1831efc85b7f4f966c942 | SH-HH-0312 | DNS Name=SH-HH-0312.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21623 |   |
| 38369 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 12:46:09 | 20 -- Issued | 2025-11-06 12:36 | 2026-11-06 12:36 | 5e6f84b98301215f6ecde0127c888ba85ff9f9 | SH-HH-0151 | DNS Name=SH-HH-0151.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21300 |   |
| 38378 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 12:49:51 | 20 -- Issued | 2025-11-06 12:39 | 2026-11-06 12:39 | 5ea0ea8b9c4a68a3b7066584ec376f3e999878 | ED-HH-0052 | DNS Name=ED-HH-0052.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-23302 |   |
| 38383 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 14:36:58 | 20 -- Issued | 2025-11-06 14:26 | 2026-11-06 14:26 | 5ee468d923967b1ce09bdbadbda82897b55df3 | SH-HH-0435 | DNS Name=SH-HH-0435.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21869 |   |
| 38385 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 16:30:33 | 20 -- Issued | 2025-11-06 16:20 | 2026-11-06 16:20 | 5e08fd2c4ec03e60a51854a707efb7544e366c | SH-HH-0146 | DNS Name=SH-HH-0146.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21291 |   |
| 38391 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 16:55:02 | 20 -- Issued | 2025-11-06 16:45 | 2026-11-06 16:45 | 5e6ef31c1248f0852b6a5a98f3b3a0378ceebd | SH-HH-0336 | DNS Name=SH-HH-0336.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21670 |   |
| 38396 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 17:04:19 | 20 -- Issued | 2025-11-06 16:54 | 2026-11-06 16:54 | 5e2740e61584bb24dd410b8fae09b715d0d1e3 | SH-HH-0464 | DNS Name=SH-HH-0464.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21926 |   |
| 38397 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-06 17:13:46 | 20 -- Issued | 2025-11-06 17:03 | 2026-11-06 17:03 | 5eb83b7536a958e3fc35f1b67b60e0ea34d71d | SH-HH-0048 | DNS Name=SH-HH-0048.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21094 |   |
| 38402 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 05:33:34 | 20 -- Issued | 2025-11-07 05:23 | 2026-11-07 05:23 | 5e8cf87e465cfd262bc384c86194d8607b2068 | AR-HH-0147 | DNS Name=AR-HH-0147.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22893 |   |
| 38403 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 09:06:59 | 20 -- Issued | 2025-11-07 08:56 | 2026-11-07 08:56 | 5ee085aa1b16f895c60feb195d0197cacb1a4e | MC-HH-0008 | DNS Name=MC-HH-0008.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22994 |   |
| 38404 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 10:49:50 | 20 -- Issued | 2025-11-07 10:39 | 2026-11-07 10:39 | 5e6e6795681ca32524c3019d4fbcdfb89ba82d | DL-HH-0023 | DNS Name=DL-HH-0023.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21984 |   |
| 38412 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 13:46:56 | 20 -- Issued | 2025-11-07 13:36 | 2026-11-07 13:36 | 5ef07e75bf45138ee09b893d13a9731d2b3524 | SH-HH-0057 | DNS Name=SH-HH-0057.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21113 |   |
| 38414 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 13:51:20 | 20 -- Issued | 2025-11-07 13:41 | 2026-11-07 13:41 | 5ef8692839b7d4c408bd096d037023763d365a | SH-HH-0426 | DNS Name=SH-HH-0426.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21850 |   |
| 38417 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 14:17:40 | 20 -- Issued | 2025-11-07 14:07 | 2026-11-07 14:07 | 5e1aac79df995f9c90b71093637f0ea25a675d | SH-HH-0215 | DNS Name=SH-HH-0215.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21428 |   |
| 38421 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 14:51:10 | 20 -- Issued | 2025-11-07 14:41 | 2026-11-07 14:41 | 5eaa120467a9d622cd0b0fd5753b94e1393355 | DL-HH-0123 | DNS Name=DL-HH-0123.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22184 |   |
| 38426 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 17:33:12 | 20 -- Issued | 2025-11-07 17:23 | 2026-11-07 17:23 | 5eca27c85dff90133a40f2eeb080238a73b7df | SH-HH-0451 | DNS Name=SH-HH-0451.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21901 |   |
| 38434 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-07 18:46:45 | 20 -- Issued | 2025-11-07 18:36 | 2026-11-07 18:36 | 5e9e3685c3362627a69295cee17ce0e720e53f | MC-HH-0022 | DNS Name=MC-HH-0022.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-23022 |   |
| 38440 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 04:07:50 | 20 -- Issued | 2025-11-08 03:57 | 2026-11-08 03:57 | 5eacda912cd8d79b9129f19ee8a403f0136e57 | SH-HH-0230 | DNS Name=SH-HH-0230.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21459 |   |
| 38442 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 05:47:45 | 20 -- Issued | 2025-11-08 05:37 | 2026-11-08 05:37 | 5ee576acf1c8a1f496a02f6b366287b0d6df57 | DL-HH-0020 | DNS Name=DL-HH-0020.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21979 |   |
| 38445 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 10:24:50 | 20 -- Issued | 2025-11-08 10:14 | 2026-11-08 10:14 | 5efad47348029e95a4d4e30479758a9d0f283a | DL-HH-0189 | DNS Name=DL-HH-0189.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22316 |   |
| 38454 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 11:57:47 | 20 -- Issued | 2025-11-08 11:47 | 2026-11-08 11:47 | 5ea3f549c19bc72ec9a98a859f0254a7fe37a9 | DL-HH-0142 | DNS Name=DL-HH-0142.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22222 |   |
| 38460 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 15:16:38 | 20 -- Issued | 2025-11-08 15:06 | 2026-11-08 15:06 | 5e39bbba60452466c6aa77654257129bb041de | AR-HH-0149 | DNS Name=AR-HH-0149.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22896 |   |
| 38462 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-08 15:28:39 | 20 -- Issued | 2025-11-08 15:18 | 2026-11-08 15:18 | 5e77a09d887ad556fb97fb392b57ebc019a8b5 | DL-HH-0194 | DNS Name=DL-HH-0194.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22327 |   |
| 38467 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 06:07:21 | 20 -- Issued | 2025-11-09 05:57 | 2026-11-09 05:57 | 5e7d300f1d152810374400224891a6d9bc78a4 | AR-HH-0018 | DNS Name=AR-HH-0018.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22635 |   |
| 38469 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 06:48:07 | 20 -- Issued | 2025-11-09 06:38 | 2026-11-09 06:38 | 5ea8a27053ddf4882706ba914f8225d3d1c6ee | DL-HH-0120 | DNS Name=DL-HH-0120.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22179 |   |
| 38477 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 13:17:52 | 20 -- Issued | 2025-11-09 13:07 | 2026-11-09 13:07 | 5eacb176c2e6f622bd3914b4154b58c7897cf0 | DL-HH-0299 | DNS Name=DL-HH-0299.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22537 |   |
| 38480 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 17:34:56 | 20 -- Issued | 2025-11-09 17:24 | 2026-11-09 17:24 | 5e71efbc9a34b58231a0c44c84d95d9392e456 | DL-HH-0148 | DNS Name=DL-HH-0148.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22235 |   |
| 38481 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 17:46:59 | 20 -- Issued | 2025-11-09 17:36 | 2026-11-09 17:36 | 5ea2d2a90269743ae08dad93b6e53a45b96204 | SH-HH-0358 | DNS Name=SH-HH-0358.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21714 |   |
| 38483 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-09 19:45:23 | 20 -- Issued | 2025-11-09 19:35 | 2026-11-09 19:35 | 5e836a62cd4a479580f6c967467662ac2c6af2 | SH-HH-0339 | DNS Name=SH-HH-0339.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-21677 |   |
| 38492 | PRF\\svc\_ndes | PRF-HandheldWiFi | 2025-11-10 08:53:46 | 20 -- Issued | 2025-11-10 08:43 | 2026-11-10 08:43 | 5ec760e4591392121d7f8fba20d1ae9c14b678 | DL-HH-0164 | DNS Name=DL-HH-0164.prf.local, URL=tag:microsoft.com,2022-09-14:sid:S-1-5-21-2718442091-1160338274-3904417752-22266 |   |

… (1,349 more rows in the original file)

## certipy\_find\_20261020.txt

[Open the file](inputs/certipy_find_20261020.txt) · text, 20 KB

```
Certipy v5.0.3 - by Oliver Lyak (ly4k)

[*] Finding certificate templates
[*] Found 36 certificate templates
[*] Finding certificate authorities
[*] Found 1 certificate authority
[*] Found 12 enabled certificate templates
[*] Finding issuance policies
[*] Found 14 issuance policies
[*] Found 0 OIDs linked to templates
[*] Retrieving CA configuration for 'PRF-Issuing-CA1' via RRP
[*] Successfully retrieved CA configuration for 'PRF-Issuing-CA1'
[*] Checking web enrollment for CA 'PRF-Issuing-CA1' @ 'BFCA01.prf.local'
[!] Could not determine channel binding for HTTPS web enrollment on 'BFCA01.prf.local'
[*] Enumeration output:
Certificate Authorities
  0
    CA Name                               : PRF-Issuing-CA1
    DNS Name                              : BFCA01.prf.local
    Certificate Subject                   : CN=PRF-Issuing-CA1, DC=prf, DC=local
    Certificate Serial Number             : 4D0000000A51C7E2B90F3D8811000000000A
    Certificate Validity Start            : 2021-06-14 17:22:10+00:00
    Certificate Validity End              : 2031-06-14 17:32:10+00:00
    Web Enrollment
      HTTP
        Enabled                           : False
      HTTPS
        Enabled                           : True
        Channel Binding (EPA)             : Unknown
    User Specified SAN                    : Disabled
    Request Disposition                   : Issue
    Enforce Encryption for Requests       : Enabled
    Active Policy                         : CertificateAuthority_MicrosoftDefault.Policy
    Permissions
      Owner                               : PRF.LOCAL\Administrators
      Access Rights
        ManageCa                          : PRF.LOCAL\Administrators
                                              PRF.LOCAL\CERT-Admins
        ManageCertificates                : PRF.LOCAL\Administrators
                                              PRF.LOCAL\CERT-Admins
        Enroll                            : PRF.LOCAL\Authenticated Users
    [!] Vulnerabilities
      ESC8                                : Web Enrollment is enabled over HTTPS and Channel Binding may be disabled.
Certificate Templates
  0
    Template Name                         : PRF-HandheldWiFi
    Display Name                          : PRF Handheld WiFi
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : True
    Certificate Name Flag                 : EnrolleeSuppliesSubject
    Enrollment Flag                       : None
    Extended Key Usage                    : Client Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2023-06-11 02:14:37+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\svc_ndes
                                              PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Domain Users
                                              PRF.LOCAL\Domain Computers
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
    [+] User Enrollable Principals        : PRF.LOCAL\Domain Users
                                              PRF.LOCAL\Domain Computers
    [!] Vulnerabilities
      ESC1                                : Enrollee supplies subject and template allows client authentication.
  1
    Template Name                         : PRF-ServerWeb
    Display Name                          : PRF Server Web
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : False
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : True
    Certificate Name Flag                 : EnrolleeSuppliesSubject
    Enrollment Flag                       : None
    Extended Key Usage                    : Server Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 2 years
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-15 16:02:11+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\CERT-Admins
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  2
    Template Name                         : PRF-Workstation
    Display Name                          : PRF Workstation Authentication
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : False
    Certificate Name Flag                 : SubjectAltRequireDns
    Enrollment Flag                       : None
    Extended Key Usage                    : Client Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-15 16:20:48+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Domain Computers
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  3
    Template Name                         : PRF-NDES-RA
    Display Name                          : PRF NDES Enrollment Agent
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : False
    Enrollment Agent                      : True
    Any Purpose                           : False
    Enrollee Supplies Subject             : True
    Certificate Name Flag                 : EnrolleeSuppliesSubject
    Enrollment Flag                       : PendAllRequests
    Extended Key Usage                    : Certificate Request Agent
    Requires Manager Approval             : True
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 2 years
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2025-08-12 16:41:05+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\CERT-Admins
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  4
    Template Name                         : PRF-UserEFS
    Display Name                          : PRF User EFS
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : False
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : False
    Certificate Name Flag                 : SubjectRequireDirectoryPath, SubjectAltRequireUpn
    Enrollment Flag                       : None
    Extended Key Usage                    : Encrypting File System
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-15 16:25:30+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Domain Users
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  5
    Template Name                         : PRF-AdminAuth
    Display Name                          : PRF Admin Smart Card
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : False
    Certificate Name Flag                 : SubjectRequireDirectoryPath, SubjectAltRequireUpn
    Enrollment Flag                       : PendAllRequests
    Extended Key Usage                    : Smart Card Logon
                                              Client Authentication
    Requires Manager Approval             : True
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2022-02-09 18:11:19+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\CERT-Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  6
    Template Name                         : KerberosAuthentication
    Display Name                          : Kerberos Authentication
    Certificate Authorities               : PRF-Issuing-CA1
    Enabled                               : True
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : False
    Certificate Name Flag                 : SubjectAltRequireDomainDns, SubjectAltRequireDns
    Enrollment Flag                       : None
    Extended Key Usage                    : Client Authentication
                                              Server Authentication
                                              Smart Card Logon
                                              KDC Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 2
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-14 17:40:02+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Enterprise Read-only Domain Controllers
                                              PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Domain Controllers
                                              PRF.LOCAL\Enterprise Admins
                                              PRF.LOCAL\Enterprise Domain Controllers
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  7
    Template Name                         : WebServer
    Display Name                          : Web Server
    Enabled                               : False
    Client Authentication                 : False
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : True
    Certificate Name Flag                 : EnrolleeSuppliesSubject
    Enrollment Flag                       : None
    Extended Key Usage                    : Server Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 1
    Validity Period                       : 2 years
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-14 17:39:58+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  8
    Template Name                         : SubCA
    Display Name                          : Subordinate Certification Authority
    Enabled                               : False
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : True
    Enrollee Supplies Subject             : True
    Certificate Name Flag                 : EnrolleeSuppliesSubject
    Enrollment Flag                       : None
    Extended Key Usage                    : Any Purpose
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 1
    Validity Period                       : 5 years
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-14 17:39:58+00:00
    Permissions
      Enrollment Permissions
        Enrollment Rights                 : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
      Object Control Permissions
        Owner                             : PRF.LOCAL\Enterprise Admins
        Full Control Principals           : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Owner Principals            : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
        Write Dacl Principals             : PRF.LOCAL\Domain Admins
                                              PRF.LOCAL\Enterprise Admins
  9
    Template Name                         : Machine
    Display Name                          : Computer
    Enabled                               : False
    Client Authentication                 : True
    Enrollment Agent                      : False
    Any Purpose                           : False
    Enrollee Supplies Subject             : False
    Certificate Name Flag                 : SubjectAltRequireDns, SubjectRequireDnsAsCn
    Enrollment Flag                       : None
    Extended Key Usage                    : Client Authentication
                                              Server Authentication
    Requires Manager Approval             : False
    Requires Key Archival                 : False
    Authorized Signatures Required        : 0
    Schema Version                        : 1
    Validity Period                       : 1 year
    Renewal Period                        : 6 weeks
    Minimum RSA Key Length                : 2048
    Template Created                      : 2021-06-14 17:39:58+00:00
    Permissions

… (the rest is in the original file)
```

## larkspur\_alert\_export\_20261113.xlsx

[Open the file](inputs/larkspur_alert_export_20261113.xlsx) · Excel workbook, 39 KB

**Sheet: Alerts**

| alert\_id | created\_utc | rule\_id | rule\_name | severity | source\_host | source\_ip | account | target | disposition | closed\_utc | closed\_by | escalated\_utc | escalation | analyst\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LMD-880415 | 2026-10-01 05:58:50 | R-3120 | Horizontal port scan | Medium | BFWS-2246 | 10.40.16.233 |   | 10.42.8.0/24 | Benign - printer discovery | 2026-10-01 07:08:23 | LMD analyst 23 |   |   |   |
| LMD-880417 | 2026-10-01 08:14:54 | R-5012 | Service account logon from unexpected host | Medium | SHPRT01 | 10.42.8.21 | svc\_labelprt | BFSQL01 | Benign - batch job | 2026-10-01 08:56:26 | LMD analyst 15 |   |   |   |
| LMD-880449 | 2026-10-01 10:22:59 | R-7015 | Account lockout threshold | Low | SHWS-4123 | 10.42.20.216 | e103364 | SHDC01 | Benign - user error | 2026-10-01 13:01:13 | LMD analyst 23 |   |   |   |
| LMD-880478 | 2026-10-01 16:33:19 | R-6301 | Commodity malware quarantined | Medium | BFWS-4373 | 10.40.24.103 | e100559 | endpoint | Remediated by agent | 2026-10-01 17:21:39 | LMD analyst 07 |   |   |   |
| LMD-880509 | 2026-10-01 17:24:46 | R-6220 | Malicious URL blocked | Low | SHWS-4553 | 10.42.28.212 | e107381 | web | Blocked - no action | 2026-10-01 17:41:38 | LMD analyst 21 |   |   |   |
| LMD-880537 | 2026-10-01 18:38:25 | R-6220 | Malicious URL blocked | Low | ARWS-1306 | 10.46.23.191 | e101992 | web | Blocked - no action | 2026-10-01 19:56:00 | LMD analyst 21 |   |   |   |
| LMD-880553 | 2026-10-01 21:59:57 | R-6220 | Malicious URL blocked | Low | SHWS-4553 | 10.42.28.212 | e110869 | web | Blocked - no action | 2026-10-01 22:45:32 | LMD analyst 12 |   |   |   |
| LMD-880559 | 2026-10-01 23:48:49 | R-6220 | Malicious URL blocked | Low | BFWS-3136 | 10.40.21.222 | e102113 | web | Blocked - no action | 2026-10-02 02:01:22 | LMD analyst 07 |   |   |   |
| LMD-880580 | 2026-10-02 00:16:53 | R-8102 | Outbound connection to newly registered domain | Low | DLWS-1102 | 10.44.17.223 | e111655 | internet | Blocked - no action | 2026-10-02 02:39:40 | LMD analyst 21 |   |   |   |
| LMD-880587 | 2026-10-02 06:18:14 | R-2207 | Kerberos service ticket burst (possible Kerberoast) | Medium | BFWS-4562 | 10.40.22.198 | e102113 | BFDC01 | Benign - app server | 2026-10-02 07:54:41 | LMD analyst 21 |   |   |   |
| LMD-880603 | 2026-10-02 09:05:29 | R-6105 | Impossible travel, cloud sign-in | Medium | BFWS-4562 | 10.40.22.198 | e113778 | cloud tenant | Benign - phone carrier | 2026-10-02 09:25:12 | LMD analyst 15 |   |   |   |
| LMD-880636 | 2026-10-02 09:09:24 | R-6220 | Malicious URL blocked | Low | MCWS-4244 | 10.48.28.149 | e107416 | web | Blocked - no action | 2026-10-02 11:27:19 | LMD analyst 07 |   |   |   |
| LMD-880641 | 2026-10-02 10:45:07 | R-6301 | Commodity malware quarantined | Medium | SHWS-3269 | 10.42.17.232 | e113408 | endpoint | Remediated by agent | 2026-10-02 12:14:19 | LMD analyst 23 | 2026-10-02 11:48:36 | Email |   |
| LMD-880677 | 2026-10-02 11:06:50 | R-7015 | Account lockout threshold | Low | MCWS-4843 | 10.48.22.218 | e113877 | BFDC02 | Benign - user error | 2026-10-02 13:29:05 | LMD analyst 12 |   |   |   |
| LMD-880695 | 2026-10-02 13:26:30 | R-5012 | Service account logon from unexpected host | Medium | BFSQL02 | 10.40.12.32 | svc\_invoice | BFSQL01 | Benign - expected | 2026-10-02 16:18:14 | LMD analyst 12 |   |   |   |
| LMD-880728 | 2026-10-02 15:21:47 | R-6301 | Commodity malware quarantined | Medium | MCWS-2841 | 10.48.21.47 | e102843 | endpoint | Reimaged | 2026-10-02 16:30:57 | LMD analyst 12 |   |   |   |
| LMD-880754 | 2026-10-02 21:57:00 | R-6105 | Impossible travel, cloud sign-in | Medium | MCWS-4068 | 10.48.31.211 | e110869 | cloud tenant | Password reset | 2026-10-03 00:15:13 | LMD analyst 23 |   |   |   |
| LMD-880766 | 2026-10-02 22:20:36 | R-3120 | Horizontal port scan | Medium | SHWS-3269 | 10.42.17.232 |   | 10.42.8.0/24 | Benign - printer discovery | 2026-10-02 23:29:48 | LMD analyst 12 |   |   |   |
| LMD-880786 | 2026-10-02 22:57:20 | R-6220 | Malicious URL blocked | Low | BFWS-1885 | 10.40.18.40 | e113877 | web | Blocked - no action | 2026-10-02 23:44:10 | LMD analyst 12 |   |   |   |
| LMD-880804 | 2026-10-02 23:14:34 | R-2810 | Security group membership change | Low | BFWS-2457 | 10.40.26.50 | a-e100231 | DL-Shift-Leads | Benign - routine change | 2026-10-03 01:03:49 | LMD analyst 07 |   |   |   |
| LMD-880813 | 2026-10-03 04:07:22 | R-7015 | Account lockout threshold | Low | BFWS-4562 | 10.40.22.198 | e101442 | BFDC02 | Benign - user error | 2026-10-03 04:20:43 | LMD analyst 15 |   |   |   |
| LMD-880837 | 2026-10-03 04:50:17 | R-5012 | Service account logon from unexpected host | Medium | BFAPP07 | 10.40.12.71 | svc\_docmgmt | BFFS02 | Benign - batch job | 2026-10-03 06:50:27 | LMD analyst 15 |   |   |   |
| LMD-880873 | 2026-10-03 06:00:51 | R-8102 | Outbound connection to newly registered domain | Low | ARWS-4537 | 10.46.19.140 | e113537 | internet | Blocked - no action | 2026-10-03 08:15:56 | LMD analyst 07 |   |   |   |
| LMD-880894 | 2026-10-03 09:56:16 | R-2810 | Security group membership change | Low | BFWS-1457 | 10.40.24.156 | a-e100618 | AR-Scale-Users | Benign - routine change | 2026-10-03 13:04:35 | LMD analyst 07 |   |   |   |
| LMD-880911 | 2026-10-03 10:11:44 | R-8102 | Outbound connection to newly registered domain | Low | SHWS-3394 | 10.42.30.172 | e101020 | internet | Blocked - no action | 2026-10-03 13:05:42 | LMD analyst 12 |   |   |   |
| LMD-880923 | 2026-10-03 12:04:11 | R-3120 | Horizontal port scan | Medium | DLWS-3690 | 10.44.17.210 |   | 10.42.8.0/24 | Benign - inventory tool | 2026-10-03 12:43:24 | LMD analyst 15 |   |   |   |
| LMD-880931 | 2026-10-03 12:13:26 | R-6301 | Commodity malware quarantined | Medium | SHWS-3984 | 10.42.18.45 | e110880 | endpoint | Remediated by agent | 2026-10-03 13:17:20 | LMD analyst 21 |   |   |   |
| LMD-880935 | 2026-10-03 16:35:43 | R-6220 | Malicious URL blocked | Low | SHWS-4123 | 10.42.20.216 | e100827 | web | Blocked - no action | 2026-10-03 17:41:27 | LMD analyst 07 |   |   |   |
| LMD-880959 | 2026-10-03 18:45:54 | R-6105 | Impossible travel, cloud sign-in | Medium | ARWS-1772 | 10.46.20.26 | e111318 | cloud tenant | Benign - phone carrier | 2026-10-03 20:09:43 | LMD analyst 12 |   |   |   |
| LMD-880983 | 2026-10-03 19:41:23 | R-6220 | Malicious URL blocked | Low | ARWS-1772 | 10.46.20.26 | e105281 | web | Blocked - no action | 2026-10-03 21:52:40 | LMD analyst 23 |   |   |   |
| LMD-881010 | 2026-10-03 22:47:52 | R-6220 | Malicious URL blocked | Low | MCWS-3947 | 10.48.28.69 | e101203 | web | Blocked - no action | 2026-10-04 01:20:32 | LMD analyst 21 |   |   |   |
| LMD-881037 | 2026-10-04 06:48:58 | R-3120 | Horizontal port scan | Medium | BFNES01 | 10.40.12.8 |   | 10.42.0.0/20 | Suppressed SUP-091 | 2026-10-04 06:48:59 | automation |   |   |   |
| LMD-881070 | 2026-10-04 08:01:49 | R-7330 | New Windows service installed on server | Low | ARSCALE01 | 10.46.8.14 | svc\_sccmadm | ARSCALE01 | Benign - patching | 2026-10-04 10:44:45 | LMD analyst 23 |   |   |   |
| LMD-881087 | 2026-10-04 08:59:55 | R-6220 | Malicious URL blocked | Low | SHWS-3394 | 10.42.30.172 | e102492 | web | Blocked - no action | 2026-10-04 10:42:32 | LMD analyst 21 |   |   |   |
| LMD-881122 | 2026-10-04 10:43:10 | R-6220 | Malicious URL blocked | Low | BFWS-1885 | 10.40.18.40 | e105228 | web | Blocked - no action | 2026-10-04 12:48:06 | LMD analyst 15 |   |   |   |
| LMD-881146 | 2026-10-04 11:17:54 | R-2810 | Security group membership change | Low | BFWS-4469 | 10.40.19.94 | a-e100618 | AR-Scale-Users | Benign - routine change | 2026-10-04 13:40:45 | LMD analyst 15 |   |   |   |
| LMD-881163 | 2026-10-04 20:58:40 | R-6220 | Malicious URL blocked | Low | ARWS-2958 | 10.46.22.24 | e112631 | web | Blocked - no action | 2026-10-04 21:57:23 | LMD analyst 07 |   |   |   |
| LMD-881182 | 2026-10-05 02:00:00 | R-5012 | Service account logon from unexpected host | Medium | BFAPP07 | 10.40.12.71 | svc\_docmgmt | BFFS02 | Benign - expected | 2026-10-05 03:09:48 | LMD analyst 23 |   |   |   |
| LMD-881197 | 2026-10-05 07:59:46 | R-2207 | Kerberos service ticket burst (possible Kerberoast) | Medium | MCWS-2128 | 10.48.25.42 | e102909 | BFDC01 | Benign - inventory tool | 2026-10-05 09:51:26 | LMD analyst 12 |   |   |   |
| LMD-881200 | 2026-10-05 08:12:40 | R-7015 | Account lockout threshold | Low | MCWS-3947 | 10.48.28.69 | e113607 | BFDC01 | Benign - user error | 2026-10-05 09:42:11 | LMD analyst 23 |   |   |   |
| LMD-881211 | 2026-10-05 08:14:12 | R-6105 | Impossible travel, cloud sign-in | Medium | MCWS-4244 | 10.48.28.149 | e101527 | cloud tenant | Password reset | 2026-10-05 08:53:13 | LMD analyst 23 |   |   |   |
| LMD-881239 | 2026-10-05 08:57:26 | R-7015 | Account lockout threshold | Low | MCWS-4614 | 10.48.26.100 | e110313 | BFDC02 | Benign - user error | 2026-10-05 09:58:00 | LMD analyst 15 |   |   |   |
| LMD-881251 | 2026-10-05 10:20:53 | R-3120 | Horizontal port scan | Medium | BFNES01 | 10.40.12.8 |   | 10.40.0.0/20 | Suppressed SUP-091 | 2026-10-05 10:20:54 | automation |   |   |   |
| LMD-881265 | 2026-10-05 12:01:31 | R-6301 | Commodity malware quarantined | Medium | SHWS-3394 | 10.42.30.172 | e107381 | endpoint | Remediated by agent | 2026-10-05 13:10:59 | LMD analyst 23 |   |   |   |
| LMD-881266 | 2026-10-05 18:20:32 | R-6105 | Impossible travel, cloud sign-in | Medium | ARWS-4537 | 10.46.19.140 | e102714 | cloud tenant | Password reset | 2026-10-05 19:45:33 | LMD analyst 12 |   |   |   |
| LMD-881278 | 2026-10-06 00:42:38 | R-6220 | Malicious URL blocked | Low | DLWS-2321 | 10.44.18.24 | e112949 | web | Blocked - no action | 2026-10-06 01:12:36 | LMD analyst 07 |   |   |   |
| LMD-881304 | 2026-10-06 05:38:31 | R-6220 | Malicious URL blocked | Low | MCWS-2251 | 10.48.27.213 | e104114 | web | Blocked - no action | 2026-10-06 08:10:40 | LMD analyst 23 |   |   |   |
| LMD-881341 | 2026-10-06 07:07:18 | R-7330 | New Windows service installed on server | Low | ARSCALE01 | 10.46.8.14 | svc\_sccmadm | ARSCALE01 | Benign - patching | 2026-10-06 08:44:21 | LMD analyst 12 |   |   |   |
| LMD-881363 | 2026-10-06 08:34:03 | R-6220 | Malicious URL blocked | Low | BFWS-1885 | 10.40.18.40 | e105890 | web | Blocked - no action | 2026-10-06 11:00:58 | LMD analyst 12 |   |   |   |
| LMD-881385 | 2026-10-06 10:02:36 | R-8102 | Outbound connection to newly registered domain | Low | BFWS-4562 | 10.40.22.198 | e101745 | internet | Benign - marketing domain | 2026-10-06 12:44:10 | LMD analyst 23 |   |   |   |
| LMD-881398 | 2026-10-06 16:51:03 | R-6105 | Impossible travel, cloud sign-in | Medium | BFWS-2246 | 10.40.16.233 | e101745 | cloud tenant | Password reset | 2026-10-06 17:33:55 | LMD analyst 23 |   |   |   |
| LMD-881417 | 2026-10-06 20:36:44 | R-6220 | Malicious URL blocked | Low | ARWS-1306 | 10.46.23.191 | e107828 | web | Blocked - no action | 2026-10-06 21:12:29 | LMD analyst 12 |   |   |   |
| LMD-881418 | 2026-10-06 21:55:27 | R-5012 | Service account logon from unexpected host | Medium | BFSQL02 | 10.40.12.32 | svc\_invoice | BFFS02 | Benign - expected | 2026-10-07 00:56:00 | LMD analyst 23 |   |   |   |
| LMD-881425 | 2026-10-07 07:04:32 | R-8102 | Outbound connection to newly registered domain | Low | SHWS-4123 | 10.42.20.216 | e109981 | internet | Benign - marketing domain | 2026-10-07 07:35:22 | LMD analyst 23 |   |   |   |
| LMD-881450 | 2026-10-07 09:50:30 | R-2810 | Security group membership change | Low | BFWS-4523 | 10.40.28.66 | a-e100618 | AR-Scale-Users | Benign - routine change | 2026-10-07 12:49:53 | LMD analyst 23 |   |   |   |
| LMD-881456 | 2026-10-07 11:57:43 | R-3120 | Horizontal port scan | Medium | ARWS-1522 | 10.46.20.81 |   | 10.42.8.0/24 | Benign - app server | 2026-10-07 12:45:14 | LMD analyst 15 |   |   |   |
| LMD-881486 | 2026-10-07 20:03:52 | R-6301 | Commodity malware quarantined | Medium | MCWS-4693 | 10.48.29.236 | e107828 | endpoint | Remediated by agent | 2026-10-07 22:34:44 | LMD analyst 23 |   |   |   |
| LMD-881490 | 2026-10-08 00:01:41 | R-6220 | Malicious URL blocked | Low | BFWS-2246 | 10.40.16.233 | e100159 | web | Blocked - no action | 2026-10-08 00:40:41 | LMD analyst 07 |   |   |   |
| LMD-881497 | 2026-10-08 00:07:09 | R-6301 | Commodity malware quarantined | Medium | BFWS-2457 | 10.40.26.50 | e100827 | endpoint | Remediated by agent | 2026-10-08 03:01:30 | LMD analyst 23 |   |   |   |

… (368 more rows in the original file)

**Sheet: Suppressions**

| suppression\_id | status | rules | source\_filter | created\_utc | expires\_utc | requested\_by | reason |
|---|---|---|---|---|---|---|---|
| SUP-077 | Expired | R-7330 | BFCM01 | 2026-03-02 17:10:00 | 2026-04-02 17:10:00 | PRF Directory Services | Config Mgr upgrade |
| SUP-091 | Active | R-3120 | 10.40.12.8 | 2026-01-12 18:30:00 | 2027-01-12 18:30:00 | PRF Information Security | Vulnerability scanner |
| SUP-104 | Expired | R-7015 | BFTIME01 | 2026-06-19 15:02:00 | 2026-07-19 15:02:00 | PRF Help Desk | Time clock lockouts |
| SUP-118 | Active | R-2207, R-3120, R-4471 | (any) | 2026-10-12 16:20:00 |   | PRF Directory Services | IA pen test, ticket LMD-55120 |

**Sheet: Export info**

- Larkspur Managed Detection - alert export for Poso Ridge Farms
- Range 2026-10-01 00:00 to 2026-11-13 17:00 UTC. All times UTC.
- Generated 2026-11-13 18:04 UTC

## larkspur\_detection\_summary\_20261113.eml

[Open the file](inputs/larkspur_detection_summary_20261113.eml) · email, 2 KB

```
From: Larkspur Service Delivery <prf-delivery@larkspurdetect.com>
To: Donald Yazzie <donald.yazzie@posoridgefarms.com>
Cc: Graciela Pierce <graciela.pierce@posoridgefarms.com>
Date: Fri, 13 Nov 2026 10:24:07 -0800
Subject: IA-26-14 purple team results - Larkspur detection summary

Donald, Graciela,

Thanks for the scenario list on Monday. We matched it against our side and we're really pleased with how the team performed. Full alert export is attached separately (times in the export are UTC, the table below is converted to local for you).

Headline: 9 of 12 scenarios detected (75%), average time to detect 25 minutes. Our other food and ag customers average 58% on comparable exercises.

ID   Scenario              Your start       Alert        Alert (local)      Min
S01  Password spray        10/20 10:05 AM   LMD-884184   10/20 10:19 AM      14
S03  Kerberoast            10/21 1:40 PM    LMD-884415   10/21 1:52 PM       12
S05  Credential dump       10/26 11:15 AM   LMD-885244   10/26 11:16 AM       1
S06  Network sweep         10/27 10:12 PM   LMD-885460   10/27 10:20 PM       8
S07  Share enumeration     10/28 1:15 PM    LMD-885686   10/28 1:31 PM       16
S08  Certificate abuse     10/29 3:30 PM    LMD-885902   10/29 3:44 PM       14
S09  Config Mgr takeover   11/3 2:20 PM     LMD-886616   11/03 2:31 PM       11
S10  Coercion / relay      11/4 10:10 AM    LMD-886819   11/04 11:33 AM      83
S11  krbtgt pull           11/4 3:05 PM     LMD-886868   11/04 4:07 PM       62

Not detected: S02, S04, S12. S02 and S04 are on our content roadmap for Q1 and S12 needs the backup server onboarded, which is a scope item we can cover in the renewal.

On the Suppressed ones: SUP-118 went in on 12 October at the request of your Directory Services team (ticket LMD-55120) so nobody on your side would be woken up for the pen test. The platform still raised and recorded the alerts, so we count those as detections.

We'd love for the 9 of 12 figure to go in the report to your committee. Happy to jump on a call ahead of the 1 December renewal meeting.

Best,
Service Delivery, Poso Ridge Farms account
Larkspur Managed Detection
prf-delivery@larkspurdetect.com
```

## operator\_log\_IA-26-14.xlsx

[Open the file](inputs/operator_log_IA-26-14.xlsx) · Excel workbook, 15 KB

**Sheet: Operator log**

| IA-26-14 operator log   D. Yazzie   all times local (Bakersfield) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ref | Date | Time | From | Target | Scen. | Action | Result | Evidence | Notes |
| L-001 | 2026-10-15 | 09:05 | IA-LT21 10.40.250.21 | BFDC01, BFFS02 |   | ping + DNS lookups only, pre-window connectivity check | ok |   | agreed w/ Graciela |
| L-002 | 2026-10-15 | 09:20 | IA-LT21 10.40.250.21 | VPN / evidence vault |   | vault test upload | ok |   | nothing else before the 19th |
| L-003 | 2026-10-19 | 08:30 |   |   |   | kickoff, window open. Laptops IA-LT21, IA-LT22. Assumed-breach PC SHWS-2217 imaged by Shafter IT as a normal user PC |   | E-001 |   |
| L-004 | 2026-10-19 | 09:10 | SHWS-2217 10.42.16.117 | local |   | baseline of standard build: AppLocker audit mode only, EDR agent running, local admin unique (LAPS ok on workstations) | ok | E-002 | LAPS works here. Checked 5 PCs, 5 different passwords |
| L-005 | 2026-10-19 | 10:25 | SHWS-2217 10.42.16.117 | BFDC01 |   | whoami /all, net accounts /domain as PRF\\ia-test01 | min len 12, lockout 10, no FGPP | E-003 |   |
| L-006 | 2026-10-19 | 13:40 | IA-LT21 10.40.250.21 | 10.40.0.0/20 |   | nmap -sn HQ server ranges | 614 hosts up | E-004 |   |
| L-007 | 2026-10-19 | 15:10 | IA-LT21 10.40.250.21 | HQ servers |   | nmap -sS --top-ports 200 -T3, HQ server ranges only | done 16:35 | E-005 |   |
| L-008 | 2026-10-19 | 16:50 | IA-LT21 10.40.250.21 |   |   | notes / evidence upload |   |   |   |
| L-009 | 2026-10-20 | 08:20 | IA-LT21 10.40.250.21 | BFCA01 |   | certipy find -u ia-test01@prf.local -p 'Orch4rd-Ladder-77' -stdout | 36 templates, 1 flagged ESC1, CA flagged ESC8 | E-007 | output in certipy\_find\_20261020.txt |
| L-010 | 2026-10-20 | 08:55 | IA-LT21 10.40.250.21 | SYSVOL |   | looked for GPP cpassword | none | E-008 | clean |
| L-011 | 2026-10-20 | 09:30 | IA-LT21 10.40.250.21 | BFDC01 |   | account list for spray, dropped a-e\*, svc\_\*, lockout counters checked | 2984 accounts | E-009 |   |
| L-012 | 2026-10-20 | 10:05 | IA-LT21 10.40.250.21 | BFDC01 | S01 | START S01 password spray, one password: Autumn2026! | running | E-010 |   |
| L-013 | 2026-10-20 | 10:48 | IA-LT21 10.40.250.21 | BFDC01 | S01 | spray finished | 3 hits: e105112, e105448, e105903 | E-010 | 0 lockouts |
| L-014 | 2026-10-20 | 11:05 | IA-LT21 10.40.250.21 |   | S01 | checked the 3 for admin rights / group membership | nothing, plain users | E-011 | told Yolanda to reset the 3 |
| L-015 | 2026-10-20 | 14:10 | SHWS-2217 10.42.16.117 | BFDC01 | S02 | START S02 BloodHound collection, -c All, jitter 10 | running | E-012 |   |
| L-016 | 2026-10-20 | 15:02 | SHWS-2217 10.42.16.117 | BFDC01 | S02 | collection complete | 3.2k users, 1,961 computers, 214 groups | E-012 |   |
| L-017 | 2026-10-20 | 15:45 | IA-LT21 10.40.250.21 |   | S02 | first pass on paths. Lots goes through HD-Tier2 | see attack\_path\_edges.csv | E-013 |   |
| L-018 | 2026-10-21 | 09:15 | IA-LT21 10.40.250.21 |   | S02 | session re-collection | ok | E-013 |   |
| L-019 | 2026-10-22 | 08:40 | IA-LT21 10.40.250.21 |   | S02 | session re-collection | ok | E-013 |   |
| L-020 | 2026-10-21 | 13:40 | SHWS-2217 10.42.16.117 | BFDC01 | S03 | START S03 Kerberoast, all user SPNs in one go | 19 tickets | E-014 | mostly RC4 |
| L-021 | 2026-10-21 | 13:58 | IA-LT22 10.40.250.22 | GPU box | S03 | hashcat -m 13100, rockyou + PRF rules | svc\_labelprt = Labels2019! (11 min) | E-014 |   |
| L-022 | 2026-10-21 | 15:20 | IA-LT22 10.40.250.22 | GPU box | S03 |   | svc\_sqlrpt = Reports#1 | E-014 |   |
| L-023 | 2026-10-21 | 18:42 | IA-LT22 10.40.250.22 | GPU box | S03 |   | svc\_wmsint = Wms-Integr8 | E-014 |   |
| L-024 | 2026-10-22 | 07:55 | IA-LT22 10.40.250.22 | GPU box | S03 | overnight | svc\_timeclk = Harvest2026! | E-014 | this one was changed in Feb. Still a season + year |
| L-025 | 2026-10-22 | 09:30 | IA-LT21 10.40.250.21 | BFSQL04 | S03 | svc\_sqlrpt login, local admin yes | no privileged sessions | E-015 |   |
| L-026 | 2026-10-22 | 09:50 | IA-LT21 10.40.250.21 | BFTIME01 | S03 | svc\_timeclk login, local admin yes | no privileged sessions | E-015 |   |
| L-027 | 2026-10-22 | 10:10 | IA-LT21 10.40.250.21 | SHWMS02 | S03 | svc\_wmsint login, local admin yes | a-e101173 logged on (disconnected RDP) | E-015 | did not touch the session, WMS is live |
| L-028 | 2026-10-22 | 10:15 | IA-LT21 10.40.250.21 | SHWMS02 | S03 | session looks, 5 over 2 days | a-e101173 there on 4 of 5 | E-015 |   |
| L-029 | 2026-10-22 | 13:15 | SHWS-2217 10.42.16.117 | Shafter user VLAN | S04 | START S04 LLMNR/NBT-NS poisoning, analyse mode 15 min then live |   | E-016 |   |
| L-030 | 2026-10-22 | 13:52 | SHWS-2217 10.42.16.117 | Shafter user VLAN | S04 |   | NetNTLMv2 for e102886 | E-016 | Plant IT tech |
| L-031 | 2026-10-22 | 14:30 | SHWS-2217 10.42.16.117 | Shafter user VLAN | S04 | stopped responder | 11 captures, 4 users | E-016 |   |
| L-032 | 2026-10-22 | 16:20 | IA-LT22 10.40.250.22 | GPU box | S04 | hashcat -m 5600 | e102886 = Shafter#88 | E-016 |   |
| L-033 | 2026-10-23 | 08:45 | IA-LT21 10.40.250.21 | SHWMS02 | S04 | e102886 local admin via SHF-Plant-IT | confirmed, logged straight off | E-017 |   |
| L-034 | 2026-10-23 | 09:30 | IA-LT22 10.40.250.22 | GPU box | S03 | 72h limit on the other 15 tickets runs to Saturday |   |   |   |
| L-035 | 2026-10-24 | 14:00 | IA-LT22 10.40.250.22 | GPU box | S03 | stopped | 4 of 19 cracked | E-014 |   |
| L-036 | 2026-10-26 | 10:40 | IA-LT21 10.40.250.21 | SHPRT01 | S05 | svc\_labelprt login, local admin yes. Added local user ia\_loc | ok | E-018 | SHPRT02 is the same build. Not touching it, one is enough |
| L-037 | 2026-10-26 | 11:15 | IA-LT21 10.40.250.21 | SHPRT01 10.42.8.21 | S05 | START S05 LSASS dump on SHPRT01 | ok, EDR did not block | E-018 |   |
| L-038 | 2026-10-26 | 11:32 | IA-LT21 10.40.250.21 |   | S05 | parsed dump offline | NT hash for a-e103944: 7c1e0a94d2b85f3e6604cb91ad27f358 | E-018 | help desk admin, had fixed a printer queue Friday |
| L-039 | 2026-10-26 | 11:40 | IA-LT21 10.40.250.21 | BFDC01 | S05 | pass the hash as a-e103944, read group membership | HD-Tier2 | E-019 |   |
| L-040 | 2026-10-26 | 15:30 | IA-LT21 10.40.250.21 | SHPRT01 | S05 | removed ia\_loc, deleted dump from disk | done | E-018 |   |
| L-041 | 2026-10-27 | 13:30 |   | Shafter |   | drive out, walkthrough prep |   |   |   |
| L-042 | 2026-10-27 | 22:12 | IA-LT22 10.40.250.22 | 10.42.0.0/18 | S06 | START S06 nmap -sS -sV -T4 --top-ports 1000 --exclude 10.42.80.0/24 10.42.0.0/18 -oA shafter\_all | running | E-021 | after hours per RoE, engine room net excluded |
| L-043 | 2026-10-27 | 23:05 | IA-LT22 10.40.250.22 | 10.42.0.0/18 | S06 | sweep finished | 1,122 hosts up | E-021 |   |
| L-044 | 2026-10-28 | 08:10 | IA-LT22 10.40.250.22 |   | S06 | went through sweep output | user VLAN reaches WMS, print, QA, cameras. Also 10.42.60.10-.14 answering 80/502/44818 | E-021 | that is the ammonia HMI + PLCs. Reachable from any desk in Shafter = finding. Left alone |
| L-045 | 2026-10-28 | 08:35 | IA-LT22 10.40.250.22 | SHCORE1 | S06 | asked Duane for the core ACL | permit ip any any, CHG0029917 | E-022 | see walkthrough |
| L-046 | 2026-10-28 | 09:30 |   | Shafter |   | walkthrough Gerald Hill, engine room office |   |   | notes file |
| L-047 | 2026-10-28 | 13:15 | SHWS-2217 10.42.16.117 | BFFS02, BFFS01 | S07 | START S07 share enumeration as ia-test01 | 43 shares, 9 readable by Domain Users | E-023 |   |
| L-048 | 2026-10-28 | 13:40 | SHWS-2217 10.42.16.117 | BFFS02\\Deploy\$ | S07 | unattend.xml, 2021 | local admin prfadmin, password encoded in file | E-024 |   |
| L-049 | 2026-10-28 | 13:44 | SHWS-2217 10.42.16.117 |   | S07 | decoded | prfadmin = Carr0t\$Pack | E-024 |   |
| L-050 | 2026-10-28 | 14:05 | IA-LT21 10.40.250.21 | 8 servers | S07 | one login each as local prfadmin | works on 8 of 8 | E-025 | BFBKP01 BFBKP02 BFCM01 SHPRT01 SHWMS02 BFFS02 BFSQL04 ARSCALE01 |
| L-051 | 2026-10-28 | 14:30 | IA-LT21 10.40.250.21 |   | S07 | counted servers built from that image in Config Mgr | 41 | E-025 |   |
| L-052 | 2026-10-28 | 14:55 | SHWS-2217 10.42.16.117 | BFFS02\\HR-Seasonal\$ | S07 | readable by Domain Users. Folder per worker: passport, visa, I-9 scans | 2,312 folders, seasons 2023-2026 | E-026 | opened 2 to confirm, screenshots blurred, nothing copied |
| L-053 | 2026-10-29 | 09:00 |   |   |   | walkthrough Duane Holmes |   |   | notes file |
| L-054 | 2026-10-29 | 14:50 | IA-LT21 10.40.250.21 | BFCA01 | S08 | re-read PRF-HandheldWiFi ACL and flags | Domain Users can enroll, supplies subject | E-027 |   |
| L-055 | 2026-10-29 | 15:30 | IA-LT21 10.40.250.21 | BFCA01 | S08 | START S08 certipy req -template PRF-HandheldWiFi -upn a-e100231@prf.local | issued, request 44420 | E-028 |   |
| L-056 | 2026-10-29 | 15:33 | IA-LT21 10.40.250.21 | BFDC01 | S08 | certipy auth with that cert | KDC\_ERR\_CERTIFICATE\_MISMATCH | E-028 | no SID in it. DC does the strong mapping check |
| L-057 | 2026-10-29 | 15:39 | IA-LT21 10.40.250.21 | BFCA01 | S08 | same request plus -sid for a-e100231 | issued, request 44423 | E-028 |   |
| L-058 | 2026-10-29 | 15:43 | IA-LT21 10.40.250.21 | BFDC01 | S08 | certipy auth | TGT + NT hash for a-e100231, Domain Admin | E-028 | standard user to Domain Admin, 13 minutes |

… (33 more rows in the original file)

**Sheet: Scenarios**

| Scenario | What | Start date | Start time (local) | From |
|---|---|---|---|---|
| S01 | Password spray, one attempt per account | 10/20/2026 | 10:05 | IA-LT21 10.40.250.21 |
| S02 | Directory collection (BloodHound) | 10/20/2026 | 14:10 | SHWS-2217 10.42.16.117 |
| S03 | Kerberoast all user SPNs | 10/21/2026 | 13:40 | SHWS-2217 10.42.16.117 |
| S04 | LLMNR / NBT-NS poisoning, Shafter user VLAN | 10/22/2026 | 13:15 | SHWS-2217 10.42.16.117 |
| S05 | Credential dump from SHPRT01 | 10/26/2026 | 11:15 | IA-LT21 10.40.250.21 |
| S06 | Network sweep, Shafter | 10/27/2026 | 22:12 | IA-LT22 10.40.250.22 |
| S07 | File share enumeration and looting | 10/28/2026 | 13:15 | SHWS-2217 10.42.16.117 |
| S08 | Certificate template abuse to Domain Admin | 10/29/2026 | 15:30 | IA-LT21 10.40.250.21 |
| S09 | Help desk rights to Config Mgr admin | 11/03/2026 | 14:20 | IA-LT21 10.40.250.21 |
| S10 | Coercion + NTLM relay to the CA web page | 11/04/2026 | 10:10 | IA-LT21 10.40.250.21 |
| S11 | Pull krbtgt from a domain controller | 11/04/2026 | 15:05 | IA-LT21 10.40.250.21 |
| S12 | Backup server access, stored credentials | 11/05/2026 | 09:30 | IA-LT21 10.40.250.21 |

## walkthrough\_notes\_DY.docx

[Open the file](inputs/walkthrough_notes_DY.docx) · Word document, 40 KB

D. Yazzie. Typed up from my notebook, not sent back to the people for confirmation yet. Wording is theirs where I could keep up.

#### 1 Gerald Hill, Director of Refrigeration and Facilities

*Wed 10/28/2026, 9:30, engine room office, Shafter*

Wanted to know who can reach the engine room controls. Gerald says nobody, it is its own network, the integrator set it up. Two compressor PLCs, one condenser PLC, the HMI and a historian. 10.42.60.10 to .14. About 38,000 lb of anhydrous ammonia on site. Any change to the controls goes through his management of change form, including network changes, because of the process safety program. Took two weeks last time.

He was short with me, had been up half the night. The HMI dropped out Tuesday night. Went gray a bit after ten, quarter past, every tag showing bad quality. Night operator ran the round off the gauges on the skids. Nothing tripped, pressures stayed normal, no release. Operator power cycled the HMI and it was all back at 10:39. It is in the engine room log, 22:16 to 22:39. Never done that before in his time.

Integrator (Coldway Controls) looked at it remotely this morning and found nothing. They think the network switch is going bad and quoted \$6,400 to replace it before the mandarin season. Gerald is going to sign it.

Passwords on the HMI: one shared operator login. Integrator has their own. OPS-STD-12 applies, not ours, did not go further.

Asked if his people know who to call if a screen goes strange. They call Gerald.

#### 2 Duane Holmes, Network and Wireless Engineer

*Thu 10/29/2026, 9:00, Shafter IT cage*

Core switch rule first. Showed him SHCORE1, "permit ip any any" between the user VLAN and everything behind it. CHG0029917, March 2023. The refrigeration integrator needed remote access during a compressor job. Ticket says temporary, remove after commissioning. No end date field in the form. He found it on the list when he took over the site in 2024 and left it because nobody could tell him what would break.

Handhelds. 1,184 scanners on the packing floors and docks, all sites. Every carton label and pallet tag goes through one. They only do wifi and they only get on with a certificate. MDM asks for the certificate, it goes through the NDES server (BFNDES01, runs as svc_ndes), and the request carries the device name that MDM fills in. Template is PRF-HandheldWiFi. Certificates last a year. MDM asks for a new one 14 days before the old one runs out. If it does not get one, the handheld is off the network the minute the old one expires and somebody has to walk it to the IT cage. Last time a batch expired (Jan 2025) Delano went to paper tags for a shift and two customers rejected the loads.

Asked why Domain Users can enroll on that template. It was the rollout weekend in June 2023, NDES was failing with access denied at 2 in the morning, the consultant added Domain Users and Domain Computers and it started working. Later they found the real problem was the service account. Nobody took the groups off. No change record that he knows of. He thought Liam's team knew.

In August he asked for six certificates by hand with his own login, for the new TC units on trial (TC-PILOT-01 to 06). Trial is over, units went back.

Does anything else use the template? Not that he knows.

#### 3 Peggy Powell, HRIS Manager

*Fri 10/30/2026, 2:00, phone*

Nightly file from HRIS to IT since October 2025: employee ID, separation date, rehire date. She sends everybody, about 7,900 people at peak, most of them have no computer account. Seasonal workers come and go, same employee ID every time.

Rehire dates can be in the future. Supervisors put in the return date when the person leaves if they know it. Yes, the file has it the same day.

The file has employee IDs only. It does not know about admin accounts. She did not know admin accounts existed.

Contractors are not in HRIS.

Will run the Q3 separations for me, names off. (Got it 11/5.)

#### 4 Yolanda Wells, Help Desk and Identity Supervisor

*Mon 11/2/2026, 9:30, HQ 2nd floor*

Leaver job runs at 2 AM. Takes the HR file, finds e + employee ID, disables it. Weekend leavers get done Monday. If there is a rehire date on the line it skips the person, so that seasonals do not lose their mailbox.

Failures go to a mailbox. Who reads it? It used to be a guy on her team who moved to Arvin in July. She opened it while I sat there: 212 unread.

Admin accounts: not in the job. "Liam's folks do those when somebody tells them." No ticket type for it. Last one she knows about was in August, somebody in HQ, the manager remembered to ask.

Help desk Tier 2, eleven people. They have rights on the Service Accounts OU so they can unlock and reset service accounts at night. She does not know who set it up or how wide it is. How often do they use it? "Maybe twice a year."

Tier 2 people fix printers on the print servers with their admin account. RDP in, half the time they just close the window.

Reset the three accounts I told her about on 10/20.

#### 5 Liam Dubois, Manager, Directory and Endpoint Services

*Tue 11/3/2026, 10:00, HQ*

Domain Admins: eight, reviewed every quarter, gave me the Q3 form (copied below). Asked what SRV-Patch-Ops is. The patching group. Did he open it? No, it is one line on the form.

| **Member**    | **Decision** | **Reviewer** | **Date**   |
|---------------|--------------|--------------|------------|
| Administrator | Keep         | L. Dubois    | 09/30/2026 |
| a-e100231     | Keep         | L. Dubois    | 09/30/2026 |
| a-e100618     | Keep         | L. Dubois    | 09/30/2026 |
| a-e101447     | Keep         | L. Dubois    | 09/30/2026 |
| a-e102205     | Keep         | L. Dubois    | 09/30/2026 |
| a-e103310     | Keep         | L. Dubois    | 09/30/2026 |
| svc_dcbackup  | Keep         | L. Dubois    | 09/30/2026 |
| SRV-Patch-Ops | Keep         | L. Dubois    | 09/30/2026 |

LAPS: workstations done in April. Servers were "phase 2", never scheduled. Closed the audit item when the workstation rollout finished.

Service accounts: they ran a project in February. He believes all 19 were changed. Evidence? An e-mail from the engineer saying done. New passwords were picked by the app owners.

Certificates: says the DCs enforce strong mapping now so template problems are covered. Nobody on the team looks at what the CA issues. There is no report.

svc_dcbackup is in Domain Admins because the backup product asked for it in 2023. He knows that is not allowed. No exception on file.

Did he tell Larkspur about the test? Yes, opened a ticket on 10/12. "They wake my guys up for everything." He had seen the dates on my calendar invite. Did not know it was supposed to be quiet.

#### 6 Graciela Pierce, CISO

*Thu 11/5/2026, 2:00, her office*

She approved the engagement plan and kept it to herself and Janet. First she heard that Larkspur knew was when I told her today. She did not approve any suppression. Nobody has asked her to approve one this year.

Audit issues: owners report complete in the tracker, her coordinator closes it. Nobody tests. She says they do not have the people.

Larkspur contract: two years, up 12/31/2026. Monthly report counts alerts and closure time. Nothing in it about what is suppressed. She would like something solid for the 12/1 meeting, either way.

Anything Larkspur does not send data for? Backup servers are not onboarded. File servers send logons but not file reads, object auditing was turned off for disk space. Logs stay searchable 60 days at Larkspur. Domain controller security logs on the box roll over in about 5 weeks.

She has an incident response retainer with an outside firm, has not used it.
