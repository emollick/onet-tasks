# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AD\_group\_members\_2026-11-06.csv

[Open the file](inputs/AD_group_members_2026-11-06.csv) · CSV table, 3 KB

| Group | Member | MemberType | AccountEnabled |
|---|---|---|---|
| RIMROCK\\AllStaff | RIMROCK\\e1001 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1004 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1006 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1007 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1009 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1010 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1011 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1012 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1013 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1014 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1015 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1017 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1018 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1019 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1020 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1021 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1022 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1023 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1024 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1025 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1026 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1027 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1028 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1030 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1031 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1032 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1033 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1035 | user | True |
| RIMROCK\\AllStaff | RIMROCK\\e1036 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1004 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1007 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1010 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1014 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1017 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1020 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1021 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1024 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1028 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1033 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1036 | user | True |
| RIMROCK\\ClaimsDept | RIMROCK\\e1018 | user | True |
| RIMROCK\\Finance | RIMROCK\\e1009 | user | True |
| RIMROCK\\Finance | RIMROCK\\e1011 | user | True |
| RIMROCK\\Finance | RIMROCK\\e1023 | user | True |
| RIMROCK\\Finance | RIMROCK\\Managers | group |   |
| RIMROCK\\Managers | RIMROCK\\e1001 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1004 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1006 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1007 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1009 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1012 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1015 | user | True |
| RIMROCK\\Managers | RIMROCK\\e1018 | user | True |
| RIMROCK\\Eligibility | RIMROCK\\e1013 | user | True |
| RIMROCK\\Eligibility | RIMROCK\\e1015 | user | True |
| RIMROCK\\Eligibility | RIMROCK\\e1022 | user | True |
| RIMROCK\\Eligibility | RIMROCK\\e1025 | user | True |
| RIMROCK\\ProviderRel | RIMROCK\\e1014 | user | True |
| RIMROCK\\ProviderRel | RIMROCK\\e1019 | user | True |

… (13 more rows in the original file)

## ClaimWright\_11.4\_screen\_map.xlsx

[Open the file](inputs/ClaimWright_11.4_screen_map.xlsx) · Excel workbook, 9 KB

**Sheet: Screens**

| ClaimWright 11.4 Technical Reference, Appendix D: screens and the procedures they call |   |   |   |   |   |
|---|---|---|---|---|---|
| The client signs in with the Windows account of the person using it. A screen appears on the menu when that account can execute every procedure listed for it. |   |   |   |   |   |
| Screen | Title | Module | Tabs | Runs when opened | Runs on save / run |
| MBR-100 | Member inquiry | Member | Summary, Address, Accumulators, Calls | mbr.usp\_GetMember; mbr.usp\_GetContactLog |   |
| MBR-110 | Call log entry | Member |   | mbr.usp\_GetMember | mbr.usp\_LogContact |
| MBR-120 | ID card request | Member |   | mbr.usp\_GetMember | mbr.usp\_RequestIdCard |
| MBR-200 | Member maintenance | Member | Demographics, Enrollment, COB, Termination | mbr.usp\_GetMemberFull | mbr.usp\_SaveMember; mbr.usp\_SaveEnrollment; mbr.usp\_SaveCOB; mbr.usp\_TermMember |
| GRP-100 | Group inquiry | Group |   | grp.usp\_GetGroup |   |
| GRP-200 | Group and plan setup | Group | Group, Benefits, Rates, Stop loss | grp.usp\_GetGroup | grp.usp\_SaveGroup; grp.usp\_SavePlanBenefit; grp.usp\_SaveRateTier; grp.usp\_SaveStopLoss |
| GRP-250 | Plan year renewal | Group |   | grp.usp\_GetGroup | grp.usp\_RenewPlanYear |
| PRV-100 | Provider inquiry | Provider |   | prv.usp\_GetProvider |   |
| PRV-110 | Provider maintenance | Provider | General, Networks, Payment | prv.usp\_GetProvider | prv.usp\_SaveProvider; prv.usp\_SaveLocation; prv.usp\_TermProvider |
| PRV-120 | W-9 | Provider |   | prv.usp\_GetProvider | prv.usp\_SaveW9 |
| PRV-130 | Fee schedule load | Provider |   |   | prv.usp\_LoadFeeSchedule |
| PRV-140 | Bank change request | Provider |   | prv.usp\_GetProvider | prv.usp\_SubmitBankChange |
| PRV-145 | Bank change approval | Provider |   | prv.usp\_GetBankChangeQueue | prv.usp\_ApproveBankChange; prv.usp\_RejectBankChange |
| CLM-100 | Claim search | Claims |   | clm.usp\_ClaimSearch |   |
| CLM-105 | Claim status (short) | Claims |   | clm.usp\_GetClaimStatus |   |
| CLM-110 | Claim entry and edit | Claims | Header, Lines, Diagnosis, Notes, Images | clm.usp\_GetClaim; clm.usp\_GetDiagnosis; clm.usp\_GetClaimNotes; clm.usp\_GetImage | clm.usp\_SaveClaim; clm.usp\_AddNote; clm.usp\_PendClaim |
| CLM-120 | Claim inquiry (read only) | Claims | Header, Lines, Diagnosis, Notes, Images | clm.usp\_GetClaim; clm.usp\_GetDiagnosis; clm.usp\_GetClaimNotes; clm.usp\_GetImage |   |
| CLM-200 | Adjudication | Claims |   | clm.usp\_GetClaim; clm.usp\_GetDiagnosis; clm.usp\_GetClaimNotes | clm.usp\_AdjudicateClaim; clm.usp\_PendClaim; clm.usp\_AddNote |
| CLM-210 | Override | Claims |   | clm.usp\_GetClaim; clm.usp\_GetDiagnosis; clm.usp\_GetClaimNotes | clm.usp\_OverrideClaim |
| CLM-220 | Adjustment | Claims |   | clm.usp\_GetClaim | clm.usp\_AdjustClaim |
| CLM-230 | Hold release | Claims |   | clm.usp\_GetClaim | clm.usp\_ReleaseHold |
| CLM-240 | Work assignment | Claims |   | clm.usp\_ClaimSearch | clm.usp\_AssignWork |
| CLM-300 | Appeal entry | Claims |   | clm.usp\_GetClaim; clm.usp\_GetClaimNotes | clm.usp\_SaveAppeal; clm.usp\_AddNote |
| CLM-310 | Appeal decision | Claims |   | clm.usp\_GetClaim; clm.usp\_GetClaimNotes; clm.usp\_GetDiagnosis | clm.usp\_DecideAppeal |
| CLM-400 | Prior authorization | Claims |   | clm.usp\_GetPriorAuth; mbr.usp\_GetMember | clm.usp\_SavePriorAuth |
| CLM-500 | Subrogation | Claims |   | clm.usp\_GetClaim | clm.usp\_SaveSubro |
| PAY-100 | Build check run | Payment |   | pay.usp\_GetCheckRun | pay.usp\_BuildCheckRun; pay.usp\_EditCheckRun |
| PAY-110 | Release check run | Payment |   | pay.usp\_GetCheckRun | pay.usp\_ReleaseCheckRun |
| PAY-200 | Void / reissue | Payment |   | pay.usp\_GetCheckRun | pay.usp\_VoidPayment; pay.usp\_ReissuePayment |
| PAY-300 | Bank reconciliation | Payment |   | pay.usp\_GetBankRec | pay.usp\_ReconcileBank |
| PAY-400 | 1099 build | Payment |   |   | pay.usp\_Build1099 |
| FIN-100 | Client invoices | Finance |   | fin.usp\_GetInvoice | fin.usp\_BuildInvoice |
| FIN-110 | Admin fee rates | Finance |   |   | fin.usp\_SaveAdminFee |
| FIN-200 | Funding request | Finance |   |   | fin.usp\_BuildFundingRequest |
| FIN-210 | Funding receipt | Finance |   |   | fin.usp\_PostReceipt |
| FIN-300 | G/L export | Finance |   |   | fin.usp\_ExportGL |
| EDI-100 | Batch monitor | EDI |   | edi.usp\_GetBatch | edi.usp\_ReworkError |
| EDI-110 | Trading partners | EDI |   |   | edi.usp\_SavePartner |
| EDI-120 | Manual load / resend | EDI |   | edi.usp\_GetBatch | edi.usp\_Load834; edi.usp\_Load837; edi.usp\_Create835 |
| ADM-100 | System settings | Admin |   |   | adm.usp\_SaveSetting |
| ADM-110 | Letter templates | Admin |   |   | adm.usp\_SaveLetter |
| ADM-120 | Staff and family list | Admin |   | adm.usp\_GetStaffLinks | adm.usp\_SaveStaffLink |

**Sheet: Local changes**

| Appendix F: local changes and support |   |   |
|---|---|---|
| Item | Supported | Comment |
| Your own database roles, users and grants | Yes | The shipped cw\_ roles are a starting point and may be left unused |
| Your own schemas, views, procedures and tables outside the shipped schemas | Yes |   |
| Row-level security policies on shipped tables | Yes, from 11.2 | Filter and block predicates. Keep functions in your own schema |
| Certificates and signatures on shipped procedures | Yes | Must be reapplied after each build |
| Views in your schemas over shipped tables | Yes |   |
| Changing the text or EXECUTE AS of a shipped procedure or view | No | Overwritten by the next build and ends support on that module |
| Triggers or columns added to shipped tables | No |   |
| Changing the owner of a shipped schema | No | Shipped schemas are mbr, grp, prv, clm, pay, fin, edi, aud, adm and are owned by dbo |

## IS-07\_Database\_Access\_v2.1.pdf

[Open the file](inputs/IS-07_Database_Access_v2.1.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
IS-07 Database Access v2.1   Rimrock Benefit Administrators, Inc.
Page 1
Rimrock Benefit Administrators, Inc.
IS-07   Database Access
Version 2.1  |  Approved October 14, 2026, B. Whitfield  |  Owner: A. Hicks, Privacy & Compliance Officer  | 
Replaces v1.3 (2019)
1. What this covers
Every person, service account and outside party that can connect to RimClaims, whether through ClaimWright,
Excel, a report or a query tool.
2. Duties
Access follows the duties a person holds. Duties marked * move money.
Code
Duty
What it means
PS
Provider setup
Create and change provider records, locations, W-9, networks
BE*
Bank detail entry
Submit a new or changed provider bank account
BA*
Bank detail approval
Call the provider back and approve or reject the change
EM
Enrollment maintenance
Add, change and terminate members and dependents
CX
Claim examination
Adjudicate and adjust claims within the examiner limit
CO
Claim override
Decide claims over the examiner limit. Claims Manager or Director of Operations
only
AP
Appeal decision
Record the decision on an appeal
CB*
Check run build
Build and edit a check run
CR*
Check run release
Release a built run for payment. Must be on the bank signature card
VR*
Void and reissue
Void an issued payment or put it back in line
RC*
Bank reconciliation
Reconcile the claims account
XA
Access administration
Create logins, change roles or permissions
3. General rules
3.1  Permissions go to roles. People, service accounts and outside parties are put in roles. One role per
duty, so that a duty can be given or taken away by itself.
3.2  People work through ClaimWright procedures and Rimrock reports. Nobody reads a ClaimWright table
directly unless a screen or report they need will not run without it, and then only the columns it uses.
Nobody changes a ClaimWright table directly.
3.3  Server and database administrator rights are held by the two named admin accounts only (adm-e1012
and adm-dba). Everyday accounts, officers, service accounts and vendors do not hold them.
3.4  The ClaimWright support login stays off. It is turned on for an open ticket and for no more than five
business days.
3.5  Outside parties read named views only, with a start and end date or a contract reference.
3.6  Access begins on the first day of work and ends on the last. It is suspended during any leave longer
than 30 days.
3.7  No group that contains the whole staff may carry access to member, claim or payment data.
3.8  The President and department heads get reports, not screens, unless they hold a duty in section 2.
The Privacy & Compliance Officer may read what a privacy question calls for.

--- page 2 of 3 ---
IS-07 Database Access v2.1   Rimrock Benefit Administrators, Inc.
Page 2
4. Duties that do not go together
Never means no exception. Review means one person may hold both if the Privacy & Compliance Officer
reviews what they did each month from a named report. CX and CO are treated alike unless the table says
otherwise.
Duty
Never with
Review with
PS
BA, CX, CO, CB, CR
BE
BE
BA, CX, CO, CB, CR
PS
BA
PS, BE, CX, CB, CR
CO, VR
EM
CX, CO, CB, CR
none
CX / CO
PS, BE, EM, AP, CB, CR, VR (and CX with BA)
BA (CO only)
CB
PS, BE, BA, EM, CX, CO, CR, RC
none
CR
PS, BE, BA, EM, CX, CO, CB, RC
VR
VR
CX, CO, RC
BA, CR
RC
CB, CR, VR
none
XA
Any duty marked *, EM, CX, CO
none
4.1  A conflict is judged on what a person can do at the same time.
4.2  Reconciliation is also judged by month. Nobody reconciles a month in which they built, released or
voided a payment.
4.3  The Privacy & Compliance Officer reviews and so holds none of the duties in section 2.
5. Cover
5.1  Every duty marked *, and CO, has a primary and a backup. Both must be people the department lists
as trained.
5.2  Where that cannot be done without a Never pair, the Director of Operations is told which duty goes
short, why that one, and what happens when the primary is out.
6. Our own plan, and our own families
6.1  Group 1000 is the Rimrock Employee Health Plan. Its claims, notes, diagnoses, images, appeals and
prior authorizations are open only to the designated examiner, the backup examiner, the Director of
Operations for overrides, and the Privacy & Compliance Officer to read. Its member records are open to
those four and to the Eligibility & Billing Supervisor.
6.2  Nobody opens or works a member record or claim of their own or of a family member, in any group we
administer. Martha Greene keeps the list of staff and family member numbers in ClaimWright.
6.3  Group 1000 is otherwise paid, funded, billed and reported to its stop-loss carrier like any other group.
7. Sensitive items
Item
In full
Everyone else
Social Security number
Eligibility & Billing staff, Privacy Officer, EDI
Last four
Provider tax ID
Provider Relations, Accounting
Not shown
Provider or group bank
account number
Person entering or approving a change, bank
transmission service
Last four

--- page 3 of 3 ---
IS-07 Database Access v2.1   Rimrock Benefit Administrators, Inc.
Page 3
Item
In full
Everyone else
Diagnosis
Claims, Appeals, Utilization Review, Privacy Officer,
EDI, stop-loss carrier on its own cases
Not shown. Reporting may use
diagnosis with member number and
date of birth, without name, SSN or
address
8. Records
The current access specification is kept by the Privacy & Compliance Officer. It lists each person and account
by position, each part of the database, the level held and the reason.
```

## NHSBT\_Agreement\_Exhibit\_C.pdf

[Open the file](inputs/NHSBT_Agreement_Exhibit_C.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
NHSBT-2027-ASA   Exhibit C
Page 1
EXHIBIT C
Data Access and Service Levels
to the Administrative Services Agreement between Northern Hills Schools Benefit Trust ("Trust") and Rimrock
Benefit Administrators, Inc. ("Administrator"), Agreement No. NHSBT-2027-ASA, effective January 1, 2027.
Group number 2140.
C-1. Access specification
C-1.1  No later than December 1, 2026, Administrator shall deliver to the Trust a written specification of
every position, service account and outside party with access to the system holding Trust data, by segment
of the system, with the level of access and the business reason. Individuals shall be identified by position.
C-1.2  Administrator shall confirm in writing that the specification is in effect on the system as of the date
delivered.
C-1.3  Changes are reported to the Trust quarterly.
C-2. Limits on access
C-2.1  Access is limited to the minimum necessary for the duty performed.
C-2.2  The Trust's broker, Dakota Plains Benefit Consultants, receives group-level totals from Administrator
by mail or email and shall have no login.
C-2.3  Trust member data shall not be copied to test, backup or work tables that are outside the access
specification.
C-2.4  No single individual shall be able both to direct where a provider's payment is sent and to cause that
payment to be made.
C-3. Service levels
Service
Standard
Remedy
Claim payment
One check run every Tuesday. A run may slip no more than one
business day
$750 per day after the first
Claim turnaround
90% of clean claims within 10 business days; 99% within 30
calendar days
2% of monthly fee
Provider bank changes
Processed within 10 business days of a complete request.
Provider is paid by check meanwhile
None
Claims account
reconciliation
Within 20 business days after month end
Written explanation
Eligibility files
Loaded within 2 business days
None
Claims over examiner limit
Decided within 5 business days
None
C-4. Audit
C-4.1  Administrator's independent auditor, Haugen Tollefson & Reed CPAs, will test check run, bank
change and reconciliation controls between November 30 and December 18, 2026. Administrator shall give
the auditor read-only access to the check register, reconciliation status and the log of bank and system
changes, without Social Security numbers or full account numbers.
C-5. Notices

--- page 2 of 2 ---
NHSBT-2027-ASA   Exhibit C
Page 2
Trust: Business Manager, Northern Hills Schools Benefit Trust, PO Box 418, Sturgis, SD. Administrator: Ama
Hicks, Privacy & Compliance Officer.
For the Trust
For the Administrator
Signed 10/29/2026
Signed 10/30/2026   Joan Moreno, Director of Operations
```

## RE\_database\_access\_what\_you\_need.eml

[Open the file](inputs/RE_database_access_what_you_need.eml) · email, 3 KB

```
From: Raymond Drummond <rdrummond@rimrock-benefit.com>
To: Joan Moreno <jmoreno@rimrock-benefit.com>
Cc: Ama Hicks <ahicks@rimrock-benefit.com>
Date: Mon, 09 Nov 2026 16:21:08 -0700
Subject: RE: database access - last call for what you need

Joan,

Here are the answers I got, newest on top. I told everybody it would be looked at and not to count on anything yet.

Raymond


---- From: Bruce Whitfield   Mon 11/9/2026 3:47 PM ----
Raymond, I have had full access since we bought the server and I would like to keep it. I don't change anything. I look. It is my name on the building and if a client calls me at home I want to be able to pull up their claim. If Alice or Joan needs me to release a run I'll do it, just walk me through it again.
Bruce

---- From: Minh Ray   Mon 11/9/2026 11:05 AM ----
Hi Raymond,
What I use:
- read on claims, lines, diagnosis, members, groups, providers, payments
- create and change views in rpt. I do this two or three times a week and I really can't wait on someone else every time a client wants a column added
- usp_RunQuery. Report Builder uses it for the custom queries and it saves me making a view for a one-time question. Haven't needed it since early September but year-end is coming
I also have ddladmin and the IT group, I think from when e1008 was training me. I don't know if I need those.
Minh

---- From: Lori Robinson   Mon 11/9/2026 9:32 AM ----
I need everything in claims, all groups. I can't manage a queue I can't see, and that includes our own plan, since e1010 and e1014 both report to me.
Please leave the III's their provider screen. It takes ten seconds to fix an address and provider relations takes two days.
e1017 needs to keep adjudicating for January. We were 1,100 behind last January and e1017 is the fastest I have.
Lori

---- From: Alice Williams   Fri 11/6/2026 2:14 PM ----
Accounting works. There are three of us. I release, I approve the bank changes because I know the providers, and I do the reconciliation if e1023 is out. Joan is my backup on releases. I would rather not change any of that in December.
If e1011 is out e1023 builds the run, so e1023 needs that to stay exactly as it is.
Alice

---- From: Peggy Mensah   Fri 11/6/2026 10:20 AM ----
We're fine with what we have. If it helps, I can do bank change approvals again, June was no trouble.
Peggy

---- From: Martha Greene   Thu 11/5/2026 4:40 PM ----
Staff list attached separately. I do the new hire logins so I need to keep that. I don't use anything else in there now that the books are with Alice. One started Monday and another starts the 30th.
Martha
```

## RimClaims\_permissions\_2026-11-06.xlsx

[Open the file](inputs/RimClaims_permissions_2026-11-06.xlsx) · Excel workbook, 13 KB

**Sheet: ServerLogins**

| login\_name | type\_desc | create\_date | default\_database | is\_disabled | last\_login\_seen |
|---|---|---|---|---|---|
| sa | SQL\_LOGIN | 2019-12-03 | master | Yes |   |
| NT SERVICE\\SQLSERVERAGENT | WINDOWS\_LOGIN | 2019-12-03 | master | No |   |
| RIMROCK\\adm-dba | WINDOWS\_LOGIN | 2024-02-12 | master | No | 2026-11-06 |
| RIMROCK\\adm-e1012 | WINDOWS\_LOGIN | 2019-12-03 | master | No | 2026-11-05 |
| RIMROCK\\e1001 | WINDOWS\_LOGIN | 2020-01-15 | RimClaims | No | 2026-11-04 |
| RIMROCK\\e1006 | WINDOWS\_LOGIN | 2021-05-03 | RimClaims | No | 2026-11-02 |
| RIMROCK\\e1008 | WINDOWS\_LOGIN | 2020-02-18 | RimClaims | No | 2026-09-17 |
| RIMROCK\\e1031 | WINDOWS\_LOGIN | 2023-05-08 | RimClaims | No | 2026-11-06 |
| RIMROCK\\AllStaff | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\ClaimsDept | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\Finance | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\Eligibility | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\ProviderRel | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\CustomerSvc | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\ReportUsers | WINDOWS\_GROUP | 2023-04-17 | RimClaims | No |   |
| RIMROCK\\IT | WINDOWS\_GROUP | 2020-01-06 | RimClaims | No |   |
| RIMROCK\\svc\_cwjobs | WINDOWS\_LOGIN | 2019-12-09 | RimClaims | No | 2026-11-06 |
| RIMROCK\\svc\_edi | WINDOWS\_LOGIN | 2019-12-09 | RimClaims | No | 2026-11-06 |
| RIMROCK\\svc\_ach | WINDOWS\_LOGIN | 2021-08-02 | RimClaims | No | 2026-11-06 |
| RIMROCK\\svc\_ssrs | WINDOWS\_LOGIN | 2023-04-17 | RimClaims | No | 2026-11-06 |
| svc\_portal | SQL\_LOGIN | 2022-01-24 | RimClaims | No | 2026-11-06 |
| cw\_support | SQL\_LOGIN | 2019-12-03 | RimClaims | No | 2026-07-22 |
| sl\_gpre | SQL\_LOGIN | 2023-07-10 | RimClaims | No | 2026-11-02 |

**Sheet: ServerRoleMembers**

| server\_role | member\_login |
|---|---|
| sysadmin | sa |
| sysadmin | NT SERVICE\\SQLSERVERAGENT |
| sysadmin | RIMROCK\\adm-dba |
| sysadmin | RIMROCK\\adm-e1012 |
| sysadmin | RIMROCK\\e1001 |
| sysadmin | cw\_support |
| securityadmin | RIMROCK\\e1006 |
| bulkadmin | RIMROCK\\svc\_edi |

**Sheet: DatabasePrincipals**

| principal\_name | type\_desc | default\_schema | mapped\_login | create\_date |
|---|---|---|---|---|
| dbo | SQL\_USER | dbo | sa | 2019-12-03 |
| guest | SQL\_USER | guest | (no CONNECT) | 2003-04-08 |
| RIMROCK\\e1001 | WINDOWS\_USER | dbo | RIMROCK\\e1001 | 2020-01-15 |
| RIMROCK\\e1006 | WINDOWS\_USER | dbo | RIMROCK\\e1006 | 2021-05-03 |
| RIMROCK\\e1008 | WINDOWS\_USER | dbo | RIMROCK\\e1008 | 2020-02-18 |
| RIMROCK\\e1031 | WINDOWS\_USER | dbo | RIMROCK\\e1031 | 2023-05-08 |
| RIMROCK\\AllStaff | WINDOWS\_GROUP | dbo | RIMROCK\\AllStaff | 2020-01-06 |
| RIMROCK\\ClaimsDept | WINDOWS\_GROUP | dbo | RIMROCK\\ClaimsDept | 2020-01-06 |
| RIMROCK\\Finance | WINDOWS\_GROUP | dbo | RIMROCK\\Finance | 2020-01-06 |
| RIMROCK\\Eligibility | WINDOWS\_GROUP | dbo | RIMROCK\\Eligibility | 2020-01-06 |
| RIMROCK\\ProviderRel | WINDOWS\_GROUP | dbo | RIMROCK\\ProviderRel | 2020-01-06 |
| RIMROCK\\CustomerSvc | WINDOWS\_GROUP | dbo | RIMROCK\\CustomerSvc | 2020-01-06 |
| RIMROCK\\ReportUsers | WINDOWS\_GROUP | dbo | RIMROCK\\ReportUsers | 2023-04-17 |
| RIMROCK\\IT | WINDOWS\_GROUP | dbo | RIMROCK\\IT | 2020-01-06 |
| RIMROCK\\svc\_cwjobs | WINDOWS\_USER | dbo | RIMROCK\\svc\_cwjobs | 2019-12-09 |
| RIMROCK\\svc\_edi | WINDOWS\_USER | dbo | RIMROCK\\svc\_edi | 2019-12-09 |
| RIMROCK\\svc\_ach | WINDOWS\_USER | dbo | RIMROCK\\svc\_ach | 2021-08-02 |
| RIMROCK\\svc\_ssrs | WINDOWS\_USER | dbo | RIMROCK\\svc\_ssrs | 2023-04-17 |
| svc\_portal | SQL\_USER | dbo | svc\_portal | 2022-01-24 |
| cw\_support | SQL\_USER | dbo | cw\_support | 2019-12-03 |
| sl\_gpre | SQL\_USER | dbo | sl\_gpre | 2023-07-10 |
| cw\_admin | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_claims | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_edi | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_elig | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_finance | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_inquiry | DATABASE\_ROLE |   |   | 2019-12-03 |
| cw\_provider | DATABASE\_ROLE |   |   | 2019-12-03 |
| rpt\_readers | DATABASE\_ROLE |   |   | 2023-04-17 |

**Sheet: SchemaOwners**

| schema\_name | owner |
|---|---|
| adm | dbo |
| aud | dbo |
| clm | dbo |
| edi | dbo |
| fin | dbo |
| grp | dbo |
| mbr | dbo |
| pay | dbo |
| prv | dbo |
| rpt | RIMROCK\\e1008 |

**Sheet: RoleMembers**

| database\_role | member |
|---|---|
| cw\_admin | RIMROCK\\IT |
| cw\_claims | RIMROCK\\ClaimsDept |
| cw\_edi | RIMROCK\\IT |
| cw\_edi | RIMROCK\\svc\_edi |
| cw\_elig | RIMROCK\\Eligibility |
| cw\_finance | RIMROCK\\Finance |
| cw\_inquiry | RIMROCK\\AllStaff |
| cw\_inquiry | svc\_portal |
| cw\_provider | RIMROCK\\ProviderRel |
| db\_accessadmin | RIMROCK\\e1006 |
| db\_datareader | RIMROCK\\AllStaff |
| db\_datareader | RIMROCK\\e1008 |
| db\_datareader | RIMROCK\\svc\_ach |
| db\_datareader | RIMROCK\\svc\_ssrs |
| db\_datareader | svc\_portal |
| db\_datawriter | RIMROCK\\ClaimsDept |
| db\_datawriter | svc\_portal |
| db\_ddladmin | RIMROCK\\e1031 |
| db\_owner | cw\_support |
| db\_owner | RIMROCK\\IT |
| db\_owner | RIMROCK\\svc\_cwjobs |
| db\_owner | RIMROCK\\svc\_edi |
| db\_securityadmin | RIMROCK\\e1006 |
| rpt\_readers | RIMROCK\\ReportUsers |
| rpt\_readers | RIMROCK\\svc\_ssrs |

**Sheet: Permissions**

| class\_desc | securable | permission\_name | state\_desc | grantee | grantor |
|---|---|---|---|---|---|
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\AllStaff | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\ClaimsDept | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\CustomerSvc | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\Eligibility | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\Finance | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\IT | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\ProviderRel | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\ReportUsers | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\e1001 | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\e1006 | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\e1008 | dbo |
| DATABASE | RimClaims | CREATE VIEW | GRANT | RIMROCK\\e1008 | dbo |
| DATABASE | RimClaims | CREATE PROCEDURE | GRANT | RIMROCK\\e1008 | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\e1031 | dbo |
| DATABASE | RimClaims | CREATE VIEW | GRANT | RIMROCK\\e1031 | dbo |
| DATABASE | RimClaims | VIEW DEFINITION | GRANT | RIMROCK\\e1031 | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\svc\_ach | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\svc\_cwjobs | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\svc\_edi | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | RIMROCK\\svc\_ssrs | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | cw\_support | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | sl\_gpre | dbo |
| DATABASE | RimClaims | CONNECT | GRANT | svc\_portal | dbo |
| OBJECT | adm.CodeSet | SELECT | GRANT | public | dbo |
| OBJECT | adm.usp\_GetStaffLinks | EXECUTE | GRANT | RIMROCK\\e1006 | dbo |
| OBJECT | adm.usp\_SaveLetter | EXECUTE | GRANT | RIMROCK\\ClaimsDept | dbo |
| OBJECT | adm.usp\_SaveStaffLink | EXECUTE | GRANT | RIMROCK\\e1006 | dbo |
| OBJECT | clm.usp\_ClaimSearch | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | clm.usp\_GetClaimStatus | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | dbo.Member\_bak\_20260311 | SELECT | GRANT | RIMROCK\\Eligibility | dbo |
| OBJECT | dbo.SchemaVersion | SELECT | GRANT | public | dbo |
| OBJECT | grp.StopLossPolicy | SELECT | GRANT | sl\_gpre | dbo |
| OBJECT | grp.usp\_GetGroup | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | mbr.usp\_GetContactLog | EXECUTE | GRANT | cw\_claims | dbo |
| OBJECT | mbr.usp\_GetContactLog | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | mbr.usp\_GetMember | EXECUTE | GRANT | cw\_claims | dbo |
| OBJECT | mbr.usp\_GetMember | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | mbr.usp\_LogContact | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | mbr.usp\_RequestIdCard | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | pay.AchFile | UPDATE | GRANT | RIMROCK\\svc\_ach | dbo |
| OBJECT | pay.usp\_Build1099 | EXECUTE | GRANT | RIMROCK\\Finance | dbo |
| OBJECT | pay.usp\_CreateAchFile | EXECUTE | GRANT | RIMROCK\\svc\_ach | dbo |
| OBJECT | prv.usp\_ApproveBankChange | EXECUTE | GRANT | RIMROCK\\Finance | dbo |
| OBJECT | prv.usp\_GetBankChangeQueue | EXECUTE | GRANT | RIMROCK\\Finance | dbo |
| OBJECT | prv.usp\_GetProvider | EXECUTE | GRANT | cw\_claims | dbo |
| OBJECT | prv.usp\_GetProvider | EXECUTE | GRANT | cw\_inquiry | dbo |
| OBJECT | prv.usp\_RejectBankChange | EXECUTE | GRANT | RIMROCK\\Finance | dbo |
| OBJECT | prv.usp\_SaveProvider | EXECUTE | GRANT | cw\_claims | dbo |
| OBJECT | rpt.usp\_RunQuery | EXECUTE | GRANT | public | RIMROCK\\e1008 |
| OBJECT | rpt.vStopLossNotice | SELECT | GRANT | sl\_gpre | RIMROCK\\e1008 |
| SCHEMA | adm | EXECUTE | GRANT | cw\_admin | dbo |
| SCHEMA | aud | SELECT | GRANT | RIMROCK\\IT | dbo |
| SCHEMA | clm | SELECT | GRANT\_WITH\_GRANT\_OPTION | RIMROCK\\e1008 | dbo |
| SCHEMA | clm | SELECT | GRANT | RIMROCK\\e1031 | RIMROCK\\e1008 |
| SCHEMA | clm | EXECUTE | GRANT | cw\_claims | dbo |
| SCHEMA | clm | SELECT | GRANT | sl\_gpre | RIMROCK\\e1008 |
| SCHEMA | edi | EXECUTE | GRANT | cw\_edi | dbo |
| SCHEMA | fin | EXECUTE | GRANT | cw\_finance | dbo |
| SCHEMA | grp | EXECUTE | GRANT | cw\_elig | dbo |

… (8 more rows in the original file)

## RimClaims\_schema\_2026-11-06.sql

[Open the file](inputs/RimClaims_schema_2026-11-06.sql) · SQL code, 58 KB

```
/****** Object scripts for database [RimClaims]    Script Date: 11/6/2026 4:12:37 PM ******/
/****** Server: RBA-SQL01   SQL Server 2019 Standard (15.0.4410)   ClaimWright build 11.4.2 ******/
/****** Scripted: schemas, tables, views, procedures, triggers. Permissions are in the separate export. ******/
USE [RimClaims]
GO
/****** Object:  Schemas ******/
CREATE SCHEMA [mbr] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [grp] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [prv] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [clm] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [pay] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [fin] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [edi] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [aud] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [adm] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [rpt] AUTHORIZATION [RIMROCK\e1008]
GO

/* ==================== mbr : members and eligibility ==================== */
CREATE TABLE [mbr].[Member](
	[MemberID] [int] IDENTITY(200001,1) NOT NULL CONSTRAINT [PK_Member] PRIMARY KEY CLUSTERED,
	[SubscriberID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[SSN] [char](9) NULL,
	[LastName] [varchar](40) NOT NULL,
	[FirstName] [varchar](30) NOT NULL,
	[DOB] [date] NOT NULL,
	[Sex] [char](1) NULL,
	[RelationCode] [char](2) NOT NULL,
	[Addr1] [varchar](50) NULL,
	[City] [varchar](30) NULL,
	[State] [char](2) NULL,
	[Zip] [char](5) NULL,
	[Phone] [varchar](14) NULL,
	[Email] [varchar](80) NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL,
	[Status] [char](1) NOT NULL DEFAULT ('A')
)
GO
CREATE TABLE [mbr].[Enrollment](
	[EnrollmentID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL REFERENCES [mbr].[Member]([MemberID]),
	[PlanCode] [varchar](8) NOT NULL,
	[TierCode] [char](2) NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL,
	[ReasonCode] [char](3) NULL,
	[EnteredBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[EnteredAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [mbr].[EligibilityHistory](
	[HistID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[AsOfDate] [date] NOT NULL,
	[Status] [char](1) NOT NULL,
	[PlanCode] [varchar](8) NULL,
	[SourceBatchID] [int] NULL
)
GO
CREATE TABLE [mbr].[CoordBenefit](
	[COBID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[OtherCarrier] [varchar](60) NOT NULL,
	[OtherPolicyNo] [varchar](30) NULL,
	[PrimaryFlag] [bit] NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL
)
GO
CREATE TABLE [mbr].[ContactLog](
	[ContactID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[CallType] [char](3) NOT NULL,
	[ClaimID] [int] NULL,
	[NoteText] [varchar](2000) NULL,
	[LoggedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[LoggedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [mbr].[IdCardRequest](
	[RequestID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[RequestedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[RequestedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime()),
	[MailedDate] [date] NULL
)
GO

/* ==================== grp : employer groups and plan setup ==================== */
CREATE TABLE [grp].[PlanGroup](
	[GroupNo] [char](4) NOT NULL PRIMARY KEY,
	[GroupName] [varchar](80) NOT NULL,
	[EIN] [char](9) NULL,
	[PlanYearStart] [date] NOT NULL,
	[FundingType] [char](2) NOT NULL,
	[RunDay] [char](3) NOT NULL DEFAULT ('TUE'),
	[Status] [char](1) NOT NULL
)
GO
CREATE TABLE [grp].[PlanBenefit](
	[GroupNo] [char](4) NOT NULL,
	[PlanCode] [varchar](8) NOT NULL,
	[BenefitCode] [varchar](10) NOT NULL,
	[Deductible] [money] NULL,
	[Coinsurance] [decimal](4,3) NULL,
	[Copay] [money] NULL,
	[OOPMax] [money] NULL,
	[EffDate] [date] NOT NULL,
	CONSTRAINT [PK_PlanBenefit] PRIMARY KEY ([GroupNo],[PlanCode],[BenefitCode],[EffDate])
)
GO
CREATE TABLE [grp].[RateTier](
	[GroupNo] [char](4) NOT NULL,
	[PlanCode] [varchar](8) NOT NULL,
	[TierCode] [char](2) NOT NULL,
	[MonthlyRate] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [grp].[StopLossPolicy](
	[PolicyID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[CarrierCode] [char](4) NOT NULL,
	[SpecificDeductible] [money] NOT NULL,
	[AggregateFactor] [decimal](5,2) NULL,
	[PolicyStart] [date] NOT NULL,
	[PolicyEnd] [date] NOT NULL
)
GO
CREATE TABLE [grp].[GroupContact](
	[ContactID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[ContactName] [varchar](60) NOT NULL,
	[Title] [varchar](40) NULL,
	[Phone] [varchar](14) NULL,
	[Email] [varchar](80) NULL
)
GO
CREATE TABLE [grp].[Broker](
	[BrokerID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BrokerName] [varchar](80) NOT NULL,
	[GroupNo] [char](4) NULL,
	[CommissionPct] [decimal](5,3) NULL
)
GO

/* ==================== prv : providers ==================== */
CREATE TABLE [prv].[Provider](
	[ProviderID] [int] IDENTITY(5001,1) NOT NULL PRIMARY KEY,
	[NPI] [char](10) NOT NULL,
	[ProviderName] [varchar](80) NOT NULL,
	[Specialty] [varchar](10) NULL,
	[RemitAddr1] [varchar](50) NULL,
	[RemitCity] [varchar](30) NULL,
	[RemitState] [char](2) NULL,
	[RemitZip] [char](5) NULL,
	[PayMethod] [char](3) NOT NULL DEFAULT ('CHK'),
	[Status] [char](1) NOT NULL DEFAULT ('A')
)
GO
CREATE TABLE [prv].[ProviderLocation](
	[LocationID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ProviderID] [int] NOT NULL,
	[Addr1] [varchar](50) NOT NULL,
	[City] [varchar](30) NOT NULL,
	[State] [char](2) NOT NULL,
	[Zip] [char](5) NOT NULL,
	[Phone] [varchar](14) NULL
)
GO
CREATE TABLE [prv].[ProviderNetwork](
	[ProviderID] [int] NOT NULL,
	[NetworkCode] [varchar](8) NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL
)
GO
CREATE TABLE [prv].[FeeSchedule](
	[NetworkCode] [varchar](8) NOT NULL,
	[ProcCode] [char](5) NOT NULL,
	[AllowedAmt] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [prv].[ProviderW9](
	[ProviderID] [int] NOT NULL PRIMARY KEY,
	[TIN] [char](9) NOT NULL,
	[TINType] [char](1) NOT NULL,
	[LegalName] [varchar](80) NOT NULL,
	[W9Date] [date] NULL
)
GO
CREATE TABLE [prv].[ProviderBank](
	[ProviderID] [int] NOT NULL PRIMARY KEY,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[AcctType] [char](1) NOT NULL,
	[EffDate] [date] NOT NULL,
	[LastChangedBy] [sysname] NOT NULL,
	[LastChangedAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [prv].[BankChangeRequest](
	[RequestID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ProviderID] [int] NOT NULL,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[AcctType] [char](1) NOT NULL,
	[CallbackPhone] [varchar](14) NULL,
	[SubmittedBy] [sysname] NOT NULL,
	[SubmittedAt] [datetime2](0) NOT NULL,
	[DecidedBy] [sysname] NULL,
	[DecidedAt] [datetime2](0) NULL,
	[Decision] [char](1) NULL
)
GO

/* ==================== clm : claims ==================== */
CREATE TABLE [clm].[Claim](
	[ClaimID] [int] IDENTITY(7000001,1) NOT NULL PRIMARY KEY,
	[ClaimNo] [varchar](15) NOT NULL,
	[MemberID] [int] NOT NULL REFERENCES [mbr].[Member]([MemberID]),
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NOT NULL REFERENCES [prv].[Provider]([ProviderID]),
	[ServiceFrom] [date] NOT NULL,
	[ServiceTo] [date] NOT NULL,
	[ReceivedDate] [date] NOT NULL,
	[BilledAmt] [money] NOT NULL,
	[AllowedAmt] [money] NULL,
	[PlanPaysAmt] [money] NULL,
	[ClaimStatus] [varchar](10) NOT NULL DEFAULT ('OPEN'),	-- OPEN, PEND, APPROVED, DENIED, PAID
	[AssignedTo] [sysname] NULL,
	[AdjudicatedBy] [sysname] NULL,
	[AdjudicatedAt] [datetime2](0) NULL
)
GO
CREATE TABLE [clm].[ClaimLine](
	[ClaimID] [int] NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[ProcCode] [char](5) NOT NULL,
	[Modifier] [char](2) NULL,
	[Units] [smallint] NOT NULL,
	[BilledAmt] [money] NOT NULL,
	[AllowedAmt] [money] NULL,
	[PlanPaysAmt] [money] NULL,
	[MemberOwes] [money] NULL,
	[RemarkCode] [varchar](6) NULL,
	CONSTRAINT [PK_ClaimLine] PRIMARY KEY ([ClaimID],[LineNo])
)
GO
CREATE TABLE [clm].[ClaimDiagnosis](
	[ClaimID] [int] NOT NULL,
	[Seq] [tinyint] NOT NULL,
	[DxCode] [varchar](8) NOT NULL,
	CONSTRAINT [PK_ClaimDiagnosis] PRIMARY KEY ([ClaimID],[Seq])
)
GO
CREATE TABLE [clm].[ClaimNote](
	[NoteID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[NoteText] [varchar](4000) NOT NULL,
	[CreatedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[CreatedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [clm].[ClaimImage](
	[ImageID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[DocType] [varchar](10) NOT NULL,
	[ImageData] [varbinary](max) NULL
)
GO
CREATE TABLE [clm].[ClaimHold](
	[ClaimID] [int] NOT NULL,
	[HoldCode] [char](3) NOT NULL,
	[PlacedBy] [sysname] NOT NULL,
	[PlacedAt] [datetime2](0) NOT NULL,
	[ReleasedAt] [datetime2](0) NULL
)
GO
CREATE TABLE [clm].[Appeal](
	[AppealID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[ReceivedDate] [date] NOT NULL,
	[Level] [tinyint] NOT NULL DEFAULT (1),
	[Reason] [varchar](2000) NULL,
	[Decision] [char](1) NULL,
	[DecidedBy] [sysname] NULL,
	[DecidedDate] [date] NULL
)
GO
CREATE TABLE [clm].[PriorAuth](
	[AuthID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NOT NULL,
	[DxCode] [varchar](8) NULL,
	[ProcCode] [char](5) NULL,
	[UnitsApproved] [smallint] NULL,
	[Decision] [char](1) NULL,
	[NurseNote] [varchar](4000) NULL,
	[EnteredBy] [sysname] NOT NULL DEFAULT (suser_sname())
)
GO
CREATE TABLE [clm].[Accumulator](
	[MemberID] [int] NOT NULL,
	[PlanYear] [smallint] NOT NULL,
	[DeductibleMet] [money] NOT NULL,
	[OOPMet] [money] NOT NULL,
	[RebuiltAt] [datetime2](0) NOT NULL,
	CONSTRAINT [PK_Accumulator] PRIMARY KEY ([MemberID],[PlanYear])
)
GO
CREATE TABLE [clm].[Subrogation](
	[SubroID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[ThirdParty] [varchar](80) NULL,
	[AccidentDate] [date] NULL,
	[RecoveredAmt] [money] NULL,
	[Status] [char](1) NOT NULL
)
GO

/* ==================== pay : check runs, payments, claims bank account ==================== */
CREATE TABLE [pay].[CheckRun](
	[RunID] [int] IDENTITY(3001,1) NOT NULL PRIMARY KEY,
	[RunDate] [date] NOT NULL,
	[BuiltBy] [sysname] NOT NULL,
	[BuiltAt] [datetime2](0) NOT NULL,
	[ReleasedBy] [sysname] NULL,
	[ReleasedAt] [datetime2](0) NULL,
	[RunStatus] [char](1) NOT NULL DEFAULT ('B')	-- B built, R released, X cancelled
)
GO
CREATE TABLE [pay].[CheckRunItem](
	[RunID] [int] NOT NULL,
	[ItemNo] [int] NOT NULL,
	[ClaimID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	CONSTRAINT [PK_CheckRunItem] PRIMARY KEY ([RunID],[ItemNo])
)
GO
CREATE TABLE [pay].[Payment](
	[PaymentID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[ClaimID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	[PayMethod] [char](3) NOT NULL,
	[CheckOrTraceNo] [varchar](15) NULL,
	[PaidDate] [date] NOT NULL,
	[PayStatus] [char](1) NOT NULL DEFAULT ('I')	-- I issued, C cleared, V void
)
GO
CREATE TABLE [pay].[BankAccount](
	[BankAcctID] [int] NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NULL,
	[BankName] [varchar](50) NOT NULL,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[NextCheckNo] [int] NOT NULL
)
GO
CREATE TABLE [pay].[AchFile](
	[AchFileID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[FileBody] [varchar](max) NOT NULL,
	[CreatedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime()),
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [pay].[PositivePay](
	[PosPayID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[CheckNo] [varchar](15) NOT NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [pay].[BankRec](
	[RecID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BankAcctID] [int] NOT NULL,
	[PeriodEnd] [date] NOT NULL,
	[BankBalance] [money] NOT NULL,
	[BookBalance] [money] NOT NULL,
	[ReconciledBy] [sysname] NOT NULL,
	[ReconciledAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [pay].[Form1099](
	[TaxYear] [smallint] NOT NULL,
	[ProviderID] [int] NOT NULL,
	[TIN] [char](9) NOT NULL,
	[LegalName] [varchar](80) NOT NULL,
	[Box6Amt] [money] NOT NULL,
	[BuiltAt] [datetime2](0) NOT NULL
)
GO

/* ==================== fin : client billing and funding ==================== */
CREATE TABLE [fin].[Invoice](
	[InvoiceID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[BillMonth] [date] NOT NULL,
	[TotalAmt] [money] NOT NULL,
	[PaidAmt] [money] NOT NULL DEFAULT (0),
	[InvStatus] [char](1) NOT NULL DEFAULT ('O')
)
GO
CREATE TABLE [fin].[InvoiceLine](
	[InvoiceID] [int] NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[FeeCode] [varchar](8) NOT NULL,
	[Units] [int] NOT NULL,
	[Rate] [money] NOT NULL,
	[Amount] [money] NOT NULL
)
GO
CREATE TABLE [fin].[AdminFee](
	[GroupNo] [char](4) NOT NULL,
	[FeeCode] [varchar](8) NOT NULL,
	[Rate] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [fin].[FundingRequest](
	[FundingID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[RequestDate] [date] NOT NULL,
	[Amount] [money] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[CreatedBy] [sysname] NOT NULL
)
GO
CREATE TABLE [fin].[FundingReceipt](
	[ReceiptID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[ReceiptDate] [date] NOT NULL,
	[Amount] [money] NOT NULL,
	[Reference] [varchar](30) NULL,
	[PostedBy] [sysname] NOT NULL
)
GO
CREATE TABLE [fin].[GLExport](
	[GLExportID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[Period] [char](6) NOT NULL,
	[Source] [varchar](10) NOT NULL,
	[GroupNo] [char](4) NULL,
	[Amount] [money] NOT NULL
)
GO

/* ==================== edi : electronic files in and out ==================== */
CREATE TABLE [edi].[TradingPartner](
	[PartnerID] [varchar](15) NOT NULL PRIMARY KEY,
	[PartnerName] [varchar](80) NOT NULL,
	[GroupNo] [char](4) NULL,
	[FileTypes] [varchar](30) NOT NULL
)
GO
CREATE TABLE [edi].[LoadBatch](
	[BatchID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[PartnerID] [varchar](15) NOT NULL,
	[FileType] [char](3) NOT NULL,
	[FileName] [varchar](120) NOT NULL,
	[ReceivedAt] [datetime2](0) NOT NULL,
	[BatchStatus] [char](1) NOT NULL DEFAULT ('N')
)
GO
CREATE TABLE [edi].[Raw834](
	[RowID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[SegmentText] [varchar](512) NOT NULL
)
GO
CREATE TABLE [edi].[Raw837](
	[RowID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[SegmentText] [varchar](512) NOT NULL
)
GO
CREATE TABLE [edi].[Out835](
	[OutID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[PartnerID] [varchar](15) NOT NULL,
	[FileBody] [varchar](max) NOT NULL,
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [edi].[LoadError](
	[ErrorID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[ErrorText] [varchar](200) NOT NULL,
	[FixedText] [varchar](512) NULL,
	[FixedBy] [sysname] NULL
)
GO

/* ==================== aud : audit ==================== */
CREATE TABLE [aud].[ChangeLog](
	[ChangeID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ChangedAt] [datetime2](3) NOT NULL DEFAULT (sysdatetime()),
	[ChangedBy] [sysname] NOT NULL,
	[TableName] [sysname] NOT NULL,
	[KeyValue] [varchar](40) NOT NULL,
	[ColumnName] [sysname] NOT NULL,
	[OldValue] [varchar](4000) NULL,
	[NewValue] [varchar](4000) NULL
)
GO
CREATE TABLE [aud].[LoginHistory](
	[LoginHistID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[LoginName] [sysname] NOT NULL,
	[AppName] [varchar](128) NULL,
	[LoginAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [aud].[ReportRun](
	[ReportRunID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ReportName] [varchar](80) NOT NULL,
	[RunBy] [sysname] NOT NULL,
	[RunAt] [datetime2](0) NOT NULL
)
GO

/* ==================== adm : settings ==================== */
CREATE TABLE [adm].[SystemSetting](
	[SettingName] [varchar](50) NOT NULL PRIMARY KEY,
	[SettingValue] [varchar](200) NULL
)
GO
CREATE TABLE [adm].[CodeSet](
	[CodeType] [varchar](10) NOT NULL,
	[Code] [varchar](10) NOT NULL,
	[Descr] [varchar](120) NOT NULL
)
GO
CREATE TABLE [adm].[LetterTemplate](
	[LetterCode] [varchar](10) NOT NULL PRIMARY KEY,
	[Title] [varchar](80) NOT NULL,
	[Body] [varchar](max) NOT NULL
)
GO
CREATE TABLE [adm].[StaffMemberLink](
	[LoginName] [sysname] NOT NULL,			-- e.g. RIMROCK\e1017
	[MemberID] [int] NOT NULL,				-- self, spouse or dependent, in any group we administer
	[Relationship] [char](2) NOT NULL,
	[UpdatedAt] [datetime2](0) NOT NULL,
	CONSTRAINT [PK_StaffMemberLink] PRIMARY KEY ([LoginName],[MemberID])
)
GO
CREATE TABLE [adm].[JobLog](
	[JobLogID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[JobName] [varchar](60) NOT NULL,
	[StartedAt] [datetime2](0) NOT NULL,
	[EndedAt] [datetime2](0) NULL,
	[Outcome] [varchar](200) NULL
)
GO

/* ==================== rpt : Rimrock reporting (local, not ClaimWright) ==================== */
CREATE TABLE [rpt].[ClaimLagSnapshot](
	[GroupNo] [char](4) NOT NULL,
	[ServiceMonth] [date] NOT NULL,
	[PaidMonth] [date] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[PlanPaid] [money] NOT NULL
)
GO
CREATE TABLE [rpt].[MonthlyPaid](
	[GroupNo] [char](4) NOT NULL,
	[PaidMonth] [date] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[PlanPaid] [money] NOT NULL
)
GO

/* ==================== dbo ==================== */
CREATE TABLE [dbo].[Member_bak_20260311](
	[MemberID] [int] NOT NULL,
	[SubscriberID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[SSN] [char](9) NULL,
	[LastName] [varchar](40) NOT NULL,
	[FirstName] [varchar](30) NOT NULL,
	[DOB] [date] NOT NULL,
	[Addr1] [varchar](50) NULL,
	[City] [varchar](30) NULL,
	[State] [char](2) NULL,
	[Zip] [char](5) NULL
)
GO
CREATE TABLE [dbo].[SchemaVersion](
	[BuildNo] [varchar](12) NOT NULL,
	[AppliedAt] [datetime2](0) NOT NULL
)
GO

/* ============================================================================ */
/*  VIEWS (rpt)                                                                  */
/* ============================================================================ */
CREATE VIEW [rpt].[vClaimLag] AS
SELECT s.GroupNo, g.GroupName, s.ServiceMonth, s.PaidMonth, s.ClaimCount, s.PlanPaid
FROM rpt.ClaimLagSnapshot s JOIN grp.PlanGroup g ON g.GroupNo = s.GroupNo
GO
CREATE VIEW [rpt].[vPaidByGroup] AS
SELECT p.GroupNo, g.GroupName, DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1) AS PaidMonth,
       COUNT(*) AS Payments, SUM(p.Amount) AS PaidAmt
FROM pay.Payment p JOIN grp.PlanGroup g ON g.GroupNo = p.GroupNo
WHERE p.PayStatus <> 'V'
GROUP BY p.GroupNo, g.GroupName, DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1)
GO
CREATE VIEW [rpt].[vFundingByGroup] AS
SELECT f.GroupNo, g.GroupName, f.RequestDate, f.Amount AS Requested, f.ClaimCount,
       (SELECT SUM(r.Amount) FROM fin.FundingReceipt r WHERE r.GroupNo = f.GroupNo AND r.ReceiptDate BETWEEN f.RequestDate AND DATEADD(day, 10, f.RequestDate)) AS Received
FROM fin.FundingRequest f JOIN grp.PlanGroup g ON g.GroupNo = f.GroupNo
GO
CREATE VIEW [rpt].[vOpenInvoices] AS
SELECT i.InvoiceID, i.GroupNo, g.GroupName, i.BillMonth, i.TotalAmt, i.PaidAmt, i.TotalAmt - i.PaidAmt AS Balance

… (the rest is in the original file)
```

## RimClaims\_system\_notes.docx

[Open the file](inputs/RimClaims_system_notes.docx) · Word document, 38 KB

#### RimClaims system notes

Raymond Drummond, updated 11/6/2026

##### Server

RBA-SQL01, SQL Server 2019 Standard, mixed mode. RimClaims is the only production database on it. Compatibility level 150. The database is owned by sa. ClaimWright is build 11.4.2. Build 11.5 is planned for March.

Sunday change window is 6:00 to 10:00 a.m. A restored copy is on RBA-SQL02 and I can refresh it any weekday.

##### Service accounts

| **Account**        | **Used by**                 | **What it runs**                                                                                                                                                                                                      |
|--------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RIMROCK\svc_cwjobs | SQL Agent job steps (proxy) | Nightly 1:00: mbr.usp_AgeOutDependents, clm.usp_RebuildAccumulators, rpt.usp_RefreshSnapshots. After each release: pay.usp_CreatePositivePay. Steps write adm.JobLog directly                                         |
| RIMROCK\svc_edi    | EDI loader service          | Copies files into edi.Raw834, edi.Raw837 and edi.LoadBatch with .NET SqlBulkCopy, then runs edi.usp_Load834 / usp_Load837. Runs edi.usp_Create835 after a release and reads edi.Out835 to send it, then stamps SentAt |
| RIMROCK\svc_ach    | Bank transmission service   | pay.usp_CreateAchFile, then stamps SentAt on pay.AchFile                                                                                                                                                              |
| svc_portal         | Member website (SQL login)  | mbr.usp_GetMember, clm.usp_GetClaimStatus, mbr.usp_RequestIdCard. The site checks who the member is. About 30 of our own staff use it for their own coverage                                                          |
| RIMROCK\svc_ssrs   | Report server               | Stored credential on the one shared data source. Every report runs as this account no matter who opens it. Folder permissions decide who can open what                                                                |

##### Outside logins

| **Login**  | **Who**                                                                        | **Notes**                                                                                                             |
|------------|--------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| sl_gpre    | Great Plains Re, stop-loss carrier (contract GPR-2024-118, through 12/31/2027) | Excel workbook on their side pulls the notice list monthly. Carrier for every group that has stop loss, ours included |
| cw_support | ClaimWright support desk                                                       | Last ticket CW-20931, closed July 24                                                                                  |
| (none yet) | Haugen Tollefson & Reed CPAs                                                   | Audit fieldwork. Needs a SQL login; they connect over the VPN from Excel                                              |

##### Reports

The rpt schema is ours. e1008 built it in 2023. When it first went in, people got permission errors opening the reports, so e1008 put everyone in db_datareader through the AllStaff group and the errors went away. The scheduled reports and the Excel workbooks both read the views.

| **View**              | **Who uses it**            | **How**               |
|-----------------------|----------------------------|-----------------------|
| vClaimLag             | Lori, Joan, Bruce          | Report server         |
| vPaidByGroup          | Joan, Alice, Bruce         | Report server, Excel  |
| vFundingByGroup       | Alice, e1023, e1011, Bruce | Excel                 |
| vOpenInvoices         | Alice, e1023, Peggy        | Excel                 |
| vCheckRegister        | Alice, e1023, e1011        | Report server, Excel  |
| vBankRecStatus        | Alice, Joan                | Report server         |
| vExaminerProductivity | Lori, Joan                 | Report server         |
| vHighCostClaimants    | Lori, e1020                | Report server         |
| vStopLossNotice       | Great Plains Re, Lori      | Excel                 |
| vEligibilityCensus    | Peggy, e1013, e1022        | Excel                 |
| vClaimDetail          | Minh                       | Excel, Report Builder |
| vProviderPaid         | e1019, Alice, e1011        | Excel                 |
| vBankChanges          | Ama                        | Excel                 |

##### Odds and ends

- dbo.Member_bak_20260311 was a safety copy before the March address clean-up. The clean-up was signed off April 2.

- Excel workbooks connect with the person's own Windows account.

- Windows group changes go through me. I can do them the same morning if you give me a list, but everything in the database should come from your script.

## Staff\_list\_Nov\_2026.xlsx

[Open the file](inputs/Staff_list_Nov_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Staff**

| Staff list as of 11/5/2026   M. Greene |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Names are shown for officers, leads and the analyst. Everyone else is by employee number, same as their login. |   |   |   |   |   |   |   |   |
| Emp no. | Login | Name | Position | Department | Reports to | Start date | Status | Notes |
| e1001 | RIMROCK\\e1001 | Bruce Whitfield | President | Administration | Board | 1998-04-01 | Active | On claims account signature card |
| e1004 | RIMROCK\\e1004 | Joan Moreno | Director of Operations | Administration | e1001 | 2009-06-15 | Active | On claims account signature card |
| e1006 | RIMROCK\\e1006 | Martha Greene | Office &amp; HR Manager | Administration | e1004 | 2011-02-07 | Active | Kept our books until 2022 |
| e1007 | RIMROCK\\e1007 | Lori Robinson | Claims Manager | Claims | e1004 | 2012-08-20 | Active |   |
| e1009 | RIMROCK\\e1009 | Alice Williams | Controller | Accounting | e1001 | 2013-01-14 | Active | On claims account signature card |
| e1010 | RIMROCK\\e1010 |   | Claims Examiner III | Claims | e1007 | 2013-09-03 | Active | Staff plan, designated examiner |
| e1011 | RIMROCK\\e1011 |   | Accounting Specialist - Payments | Accounting | e1009 | 2014-05-19 | Active |   |
| e1012 | RIMROCK\\e1012 | Raymond Drummond | IT Manager | IT | e1004 | 2015-03-02 | Active | Admin account is separate (adm-e1012) |
| e1013 | RIMROCK\\e1013 |   | Eligibility Specialist | Eligibility &amp; Billing | e1015 | 2015-10-26 | Active |   |
| e1014 | RIMROCK\\e1014 |   | Claims Examiner III | Claims | e1007 | 2016-04-11 | Active | Staff plan, backup examiner |
| e1015 | RIMROCK\\e1015 | Peggy Mensah | Eligibility &amp; Billing Supervisor | Eligibility &amp; Billing | e1004 | 2016-07-05 | Active |   |
| e1017 | RIMROCK\\e1017 |   | Appeals &amp; Subrogation Coordinator | Claims | e1007 | 2017-11-13 | Active | Moved from Claims Examiner II 3/2/2026 |
| e1018 | RIMROCK\\e1018 | Ama Hicks | Privacy &amp; Compliance Officer | Administration | e1001 | 2018-01-08 | Active |   |
| e1019 | RIMROCK\\e1019 |   | Provider Relations Coordinator | Provider Relations | e1004 | 2018-05-21 | Active |   |
| e1020 | RIMROCK\\e1020 |   | Utilization Review Nurse, RN | Claims | e1007 | 2018-09-17 | Active | Remote Tue/Thu (Spearfish) |
| e1021 | RIMROCK\\e1021 |   | Claims Examiner II | Claims | e1007 | 2019-02-25 | Active |   |
| e1022 | RIMROCK\\e1022 |   | Eligibility Specialist | Eligibility &amp; Billing | e1015 | 2019-08-12 | Active |   |
| e1023 | RIMROCK\\e1023 |   | Accounting Specialist - Client Funding | Accounting | e1009 | 2022-03-21 | Active |   |
| e1024 | RIMROCK\\e1024 |   | Claims Examiner II | Claims | e1007 | 2020-10-05 | Active |   |
| e1025 | RIMROCK\\e1025 |   | Customer Service Representative | Customer Service | e1004 | 2021-01-11 | Leave | Leave began 9/28/2026, expected back 1/19/2027 |
| e1026 | RIMROCK\\e1026 |   | Provider Data Specialist | Provider Relations | e1004 | 2021-06-14 | Active |   |
| e1027 | RIMROCK\\e1027 |   | EDI Analyst | IT | e1012 | 2021-11-29 | Active |   |
| e1028 | RIMROCK\\e1028 |   | Claims Examiner I | Claims | e1007 | 2022-07-18 | Active |   |
| e1030 | RIMROCK\\e1030 |   | Customer Service Representative | Customer Service | e1004 | 2023-02-13 | Active |   |
| e1031 | RIMROCK\\e1031 | Minh Ray | Reporting Analyst | IT | e1012 | 2023-05-08 | Active |   |
| e1032 | RIMROCK\\e1032 |   | Customer Service Representative | Customer Service | e1004 | 2024-03-04 | Active |   |
| e1033 | RIMROCK\\e1033 |   | Claims Examiner I | Claims | e1007 | 2024-09-23 | Active |   |
| e1035 | RIMROCK\\e1035 |   | Customer Service Representative | Customer Service | e1004 | 2025-06-09 | Active |   |
| e1036 | RIMROCK\\e1036 |   | Claims Examiner I (trainee) | Claims | e1007 | 2026-11-02 | Active | 90-day training period ends 1/31/2027 |
| e1037 | RIMROCK\\e1037 |   | Claims Examiner I | Claims | e1007 | 2026-11-30 | Not started | Offer accepted 10/28. Starts 11/30, same 90-day training period |

**Sheet: Left in 2026**

| Emp no. | Login | Position | Last day | Windows account |
|---|---|---|---|---|
| e1016 | RIMROCK\\e1016 | Customer Service Representative | 2026-06-30 | Disabled 6/30/2026 |
| e1008 | RIMROCK\\e1008 | Systems &amp; Reporting Analyst | 2026-09-17 | Disabled 9/18/2026 |

## Who\_does\_what\_Oct\_2026.docx

[Open the file](inputs/Who_does_what_Oct_2026.docx) · Word document, 38 KB

#### Who does what

From my sit-downs with the department leads, October 12 to 23, 2026. Joan Moreno. This is how it works today, plus who is trained to step in.

##### Claims (Lori)

- Lori assigns work, decides anything over the \$25,000 examiner limit, and edits the letter templates. I decide the over-limit ones when she is out. Nobody else does. She does not work a queue herself.

- e1010, e1014, e1021, e1024, e1028 and e1033 enter and adjudicate claims. They search, open the member record to check coverage, look up the provider.

- e1010 and e1014 also do adjustments on paid claims and release holds. e1010 can assign work when Lori is away.

- e1036 is in training. Enters claims, adds notes and pends. e1010 reviews and adjudicates what e1036 enters until the training period is over. The next trainee will be the same.

- e1017 runs appeals: opens the claim and its notes, logs the appeal, records the decision. Also subrogation. Has been taking some adjudication off the pile on heavy weeks.

- e1020 does prior authorizations, and needs the claim, diagnosis, notes and images to do it. Prior auths on our own staff plan go to an outside review nurse on paper and e1010 keys them.

- The two III's fix a provider's remit address from PRV-110 when a claim bounces. A handful a month.

##### Customer service (me)

- e1030, e1032, e1035. Member inquiry, call log, ID cards, claim search and the short claim status, provider and group lookup. They do not need notes, images or diagnosis. They look people up by name and date of birth, or member number.

- e1025 is out on leave.

##### Eligibility and billing (Peggy)

- e1013 and e1022 do adds, changes, terms and other coverage, and order ID cards. They find members by Social Security number on the claim search screen all day, since that is what the employers send, then open member maintenance.

- Peggy does the same when it is busy, handles our own staff plan enrollments, and does group and plan setup. I back her up on plan setup. Most groups renew January 1.

- Peggy enters admin fee rates and runs the monthly client invoices. e1023 backs her up on invoices.

##### Provider relations

- e1019 and e1026 both set up and maintain providers, W-9s and locations. e1026 loads fee schedules.

- e1026 submits provider bank changes. e1019 does it when e1026 is out.

##### Accounting (Alice)

- e1011 builds the Tuesday check run. e1023 builds it when e1011 is out. Those are the only two who know how. e1011 was out nine Tuesdays this past year.

- Alice releases it. I release when she is out. Bruce is on the signature card as well and released two runs in 2025.

- e1011 does voids and reissues. Alice and e1023 have both done them.

- Alice approves provider bank changes after the call-back, or I do. Peggy covered both of us for two weeks in June and was fine with it.

- e1023 reconciles the claims account. Alice fills in. Martha did it for years before e1023 came and still knows the screen.

- e1023 sends the funding requests every Monday and posts the wires. e1011 backs that up.

- Alice runs the G/L export at month end. e1023 backs her up.

##### IT (Raymond)

- e1027 watches the EDI loads, fixes rejected segments, keeps the trading partner list and resends files. Raymond covers from his admin account.

- Minh writes the reports: utilization by group, claim lag, high-cost cases, whatever clients ask for.

- Raymond changes system settings from his admin account. He has no reason to be in member or claim screens day to day.

##### Front office and compliance

- Martha keeps the staff and family member number list. She also adds people and puts them in groups when someone is hired. She does not use the claims or member screens.

- Ama looks at anything she needs for a privacy question: members, claims, notes, call logs, the change log, bank changes, the staff list. She does not enter anything.

## object\_usage\_2026-08-08\_to\_2026-11-05.csv

[Open the file](inputs/object_usage_2026-08-08_to_2026-11-05.csv) · CSV table, 23 KB

| login\_name | app\_name | object\_name | action | calls | first\_seen | last\_seen |
|---|---|---|---|---|---|---|
| RIMROCK\\e1001 | Microsoft SQL Server Management Studio | clm.Claim | SELECT | 8 | 2026-08-19 | 2026-11-04 |
| RIMROCK\\e1001 | Microsoft SQL Server Management Studio | mbr.Member | SELECT | 6 | 2026-08-19 | 2026-10-22 |
| RIMROCK\\e1001 | Microsoft Office | rpt.vPaidByGroup | SELECT | 3 | 2026-09-01 | 2026-11-02 |
| RIMROCK\\e1004 | ClaimWright 11.4 | clm.usp\_ClaimSearch | EXECUTE | 6 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1004 | ClaimWright 11.4 | clm.usp\_GetClaim | EXECUTE | 12 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1004 | ClaimWright 11.4 | clm.usp\_GetClaimNotes | EXECUTE | 12 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1004 | ClaimWright 11.4 | clm.usp\_GetDiagnosis | EXECUTE | 12 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1004 | ClaimWright 11.4 | clm.usp\_OverrideClaim | EXECUTE | 8 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1004 | ClaimWright 11.4 | pay.usp\_GetCheckRun | EXECUTE | 6 | 2026-09-01 | 2026-10-20 |
| RIMROCK\\e1004 | ClaimWright 11.4 | pay.usp\_ReleaseCheckRun | EXECUTE | 2 | 2026-09-01 | 2026-10-20 |
| RIMROCK\\e1004 | ClaimWright 11.4 | prv.usp\_ApproveBankChange | EXECUTE | 4 | 2026-09-01 | 2026-10-20 |
| RIMROCK\\e1004 | ClaimWright 11.4 | prv.usp\_GetBankChangeQueue | EXECUTE | 4 | 2026-09-01 | 2026-10-20 |
| RIMROCK\\e1006 | ClaimWright 11.4 | adm.usp\_GetStaffLinks | EXECUTE | 4 | 2026-08-31 | 2026-11-02 |
| RIMROCK\\e1006 | ClaimWright 11.4 | adm.usp\_SaveStaffLink | EXECUTE | 4 | 2026-08-31 | 2026-11-02 |
| RIMROCK\\e1007 | ClaimWright 11.4 | adm.usp\_SaveLetter | EXECUTE | 2 | 2026-09-09 | 2026-10-28 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_AddNote | EXECUTE | 164 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_AssignWork | EXECUTE | 4053 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_ClaimSearch | EXECUTE | 860 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_GetClaim | EXECUTE | 1291 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_GetClaimNotes | EXECUTE | 1044 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_GetDiagnosis | EXECUTE | 864 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | clm.usp\_OverrideClaim | EXECUTE | 143 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1007 | ClaimWright 11.4 | mbr.usp\_GetMember | EXECUTE | 215 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1009 | ClaimWright 11.4 | fin.usp\_ExportGL | EXECUTE | 6 | 2026-09-03 | 2026-11-04 |
| RIMROCK\\e1009 | ClaimWright 11.4 | pay.usp\_GetCheckRun | EXECUTE | 33 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | ClaimWright 11.4 | pay.usp\_ReleaseCheckRun | EXECUTE | 11 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | ClaimWright 11.4 | prv.usp\_ApproveBankChange | EXECUTE | 22 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | ClaimWright 11.4 | prv.usp\_GetBankChangeQueue | EXECUTE | 33 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | ClaimWright 11.4 | prv.usp\_RejectBankChange | EXECUTE | 1 | 2026-09-15 | 2026-09-15 |
| RIMROCK\\e1009 | Microsoft Office | rpt.vCheckRegister | SELECT | 22 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | Microsoft Office | rpt.vFundingByGroup | SELECT | 11 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1009 | Microsoft Office | rpt.vOpenInvoices | SELECT | 3 | 2026-09-01 | 2026-11-02 |
| RIMROCK\\e1009 | Microsoft Office | rpt.vPaidByGroup | SELECT | 3 | 2026-09-01 | 2026-11-02 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_AddNote | EXECUTE | 321 | 2026-08-11 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_AdjudicateClaim | EXECUTE | 1652 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_AdjustClaim | EXECUTE | 248 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_AssignWork | EXECUTE | 62 | 2026-09-24 | 2026-09-25 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_ClaimSearch | EXECUTE | 1301 | 2026-08-10 | 2026-11-04 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_GetClaim | EXECUTE | 2026 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_GetClaimNotes | EXECUTE | 1797 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_GetDiagnosis | EXECUTE | 1752 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_GetImage | EXECUTE | 501 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_GetPriorAuth | EXECUTE | 9 | 2026-08-11 | 2026-10-30 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_PendClaim | EXECUTE | 153 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_ReleaseHold | EXECUTE | 319 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_SaveClaim | EXECUTE | 396 | 2026-08-11 | 2026-11-04 |
| RIMROCK\\e1010 | ClaimWright 11.4 | clm.usp\_SavePriorAuth | EXECUTE | 5 | 2026-08-12 | 2026-10-30 |
| RIMROCK\\e1010 | ClaimWright 11.4 | grp.usp\_GetGroup | EXECUTE | 74 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | mbr.usp\_GetMember | EXECUTE | 806 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | prv.usp\_GetProvider | EXECUTE | 495 | 2026-08-10 | 2026-11-05 |
| RIMROCK\\e1010 | ClaimWright 11.4 | prv.usp\_SaveProvider | EXECUTE | 6 | 2026-08-12 | 2026-10-16 |
| RIMROCK\\e1011 | ClaimWright 11.4 | fin.usp\_BuildFundingRequest | EXECUTE | 1 | 2026-09-28 | 2026-09-28 |
| RIMROCK\\e1011 | ClaimWright 11.4 | pay.usp\_BuildCheckRun | EXECUTE | 10 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1011 | ClaimWright 11.4 | pay.usp\_EditCheckRun | EXECUTE | 20 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1011 | ClaimWright 11.4 | pay.usp\_GetCheckRun | EXECUTE | 50 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1011 | ClaimWright 11.4 | pay.usp\_ReissuePayment | EXECUTE | 7 | 2026-08-10 | 2026-10-30 |
| RIMROCK\\e1011 | ClaimWright 11.4 | pay.usp\_VoidPayment | EXECUTE | 12 | 2026-08-11 | 2026-10-29 |
| RIMROCK\\e1011 | Microsoft Office | rpt.vCheckRegister | SELECT | 20 | 2026-08-11 | 2026-11-03 |
| RIMROCK\\e1013 | ClaimWright 11.4 | clm.usp\_ClaimSearch | EXECUTE | 2844 | 2026-08-10 | 2026-11-05 |

… (212 more rows in the original file)
