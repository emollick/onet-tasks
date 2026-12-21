# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AD\_users\_groups\_20261214.csv

[Open the file](inputs/AD_users_groups_20261214.csv) · CSV table, 2 KB

| ObjectClass | SamAccountName | DisplayName | Title | Enabled | LastLogon | MemberOf (direct) | Members (direct) | GroupScope | Description |
|---|---|---|---|---|---|---|---|---|---|
| user | Administrator | Built-in administrator |   | TRUE | 2026-06-02 08:14 | Domain Users; Domain Admins |   |   | Break-glass. Password in safe |
| user | Guest | Guest |   | FALSE |   | Domain Guests |   |   |   |
| user | cmorris | Carol Morris | Owner; court reporter | TRUE | 2026-12-12 09:26 | Domain Users; Owners; Office |   |   |   |
| user | kdixon | Karen Dixon | Office manager | TRUE | 2026-12-11 17:08 | Domain Users; Office |   |   |   |
| user | jhall | Jennifer Hall | Production manager | TRUE | 2026-12-14 07:06 | Domain Users; Production |   |   |   |
| user | fkealoha | Fatima Kealoha | Court reporter | TRUE | 2026-12-11 16:40 | Domain Users; Production |   |   |   |
| user | bmunoz | Brandon Munoz | Videographer | TRUE | 2026-12-13 19:22 | Domain Users; Production; Video |   |   |   |
| user | alittle | Austin Little | Freelance court reporter (1099) | TRUE | 2026-12-12 10:05 | Domain Users; Freelance |   |   | VPN |
| user | fsandoval | Folake Sandoval | Freelance scopist / proofreader (1099) | TRUE | 2026-12-13 20:48 | Domain Users; Freelance |   |   | VPN |
| user | mhuang | Miguel Huang | Network support | TRUE | 2026-12-14 06:55 | Domain Users |   |   | Everyday account |
| user | mhuang-adm | Miguel Huang (admin) | Network support | TRUE | 2026-12-14 07:08 | Domain Users; Domain Admins |   |   | Admin account |
| user | conf-room | Conference room PC |   | TRUE | 2026-12-11 09:12 | Domain Users |   |   | Automatic sign-in; used by visiting counsel and witnesses |
| user | svc-portal | PortalSync service |   | TRUE | 2026-12-14 00:05 | Domain Users |   |   | Runs PortalSync on FS01 |
| user | svc-backup | Cloud backup agent |   | TRUE | 2026-12-13 23:00 | Domain Users |   |   | Runs backup agent on FS01 |
| user | krbtgt | Key Distribution Center |   | FALSE |   | Domain Users |   |   |   |
| group | Domain Admins | Domain Admins |   |   |   |   | Administrator; mhuang-adm | Global | Designated administrators of the domain |
| group | Domain Users | Domain Users |   |   |   |   | (primary group of every user account above) | Global | All domain users |
| group | Staff | Staff |   |   |   |   | Owners; Office; Production | Global | Everyone at BRRV |
| group | Owners | Owners |   |   |   | Staff | cmorris | Global |   |
| group | Office | Office |   |   |   | Staff | kdixon; cmorris | Global |   |
| group | Production | Production |   |   |   | Staff | jhall; fkealoha; bmunoz; Freelance | Global | Transcript and video production |
| group | Freelance | Freelance |   |   |   | Production | alittle; fsandoval | Global | 1099 reporters and scopists |
| group | Video | Video |   |   |   |   | bmunoz | Global |   |

## Certification\_of\_Access\_Controls\_form.docx

[Open the file](inputs/Certification_of_Access_Controls_form.docx) · Word document, 37 KB

**IN THE UNITED STATES DISTRICT COURT**

**FOR THE DISTRICT OF SOUTH CAROLINA**

**COLUMBIA DIVISION**

[TABLE]

I, \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, am the \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ of \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ (the “Reporting Firm”). I make this certification under paragraph 9(d) of the Confidentiality Order entered September 14, 2026.

1\. The AEO Material held by the Reporting Firm consists of the following: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2\. The persons listed below are the only persons who have access, or who are able to obtain access, to the AEO Material, in any location and in any form.

| **Name** | **Position** | **Date Exhibit A signed** |
|----------|--------------|---------------------------|
|          |              |                           |
|          |              |                           |
|          |              |                           |
|          |              |                           |
|          |              |                           |

3\. Each person listed in paragraph 2 signed Exhibit A before receiving access to any AEO Material.

4\. No AEO Material has been placed on, or copied to, any client portal or other location reachable from the internet.

5\. Before the restriction described in paragraph 2 took effect on \_\_\_\_\_\_\_\_\_\_\_\_\_\_, 2026, the following other persons and accounts were able to open AEO Material: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

6\. No person other than those listed in paragraph 2 has viewed or copied any AEO Material.

7\. Access to the AEO Material is being recorded from the date stated in paragraph 5.

I declare under penalty of perjury under the laws of the United States that the foregoing is true and correct. 28 U.S.C. § 1746.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  
Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Title: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Confidentiality\_Order\_3-26-cv-01847.pdf

[Open the file](inputs/Confidentiality_Order_3-26-cv-01847.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
3:26-cv-01847   Entry 41   Page 1
3:26-cv-01847     Date Filed 09/14/26     Entry Number 41
IN THE UNITED STATES DISTRICT COURT
FOR THE DISTRICT OF SOUTH CAROLINA
COLUMBIA DIVISION
Santee Polymer Works, Inc.,
      Plaintiff,
   v.
Edisto Coatings, LLC,
      Defendant.
C/A No. 3:26-cv-01847
CONFIDENTIALITY ORDER
On the consent motion of the parties, and for good cause shown under Rule 26(c) of the Federal Rules
of Civil Procedure, the Court ORDERS as follows.
1. Scope. This Order governs documents, testimony, recordings and information produced or given in
this action, including material obtained from non-parties by subpoena, and all copies, excerpts and
summaries in any form.
2. Confidential material. A party or non-party may designate as CONFIDENTIAL material that it
believes in good faith contains non-public commercial, financial or personal information.
3. Attorneys' Eyes Only material. A party or non-party may designate as ATTORNEYS' EYES
ONLY (“AEO”) material that it believes in good faith discloses trade secrets, formulations, process
parameters, pricing or research whose disclosure to a competitor would cause serious harm.
4. Manner of designation. Documents are designated by legend. Deposition testimony is designated
on the record or by written notice within ten days after the transcript is delivered. Until that time has
passed, the whole transcript shall be treated as CONFIDENTIAL.
5. Later designation. A failure to designate, or designation at too low a level, may be corrected by
written notice. From receipt of the notice, each person holding the material shall treat it at the
corrected level and shall take reasonable steps to retrieve it from any person not entitled to it at that
level.
6. Who may have CONFIDENTIAL material. (a) the parties and their employees who need it for
this action; (b) counsel and their staff; (c) experts and consultants who have signed Exhibit A; (d)
court reporters and videographers and their firms, to the extent their work requires; (e) witnesses and
deponents; and (f) the Court and its staff.
7. Who may have AEO material. Only the following: (a) outside counsel of record and their staff;
(b) experts who have signed Exhibit A and to whom no objection has been sustained; (c) the court
reporter and the videographer who record the testimony in question, and no more than two (2) other
persons engaged by the reporting firm, whose assistance is necessary to prepare the transcript or
recording; (d) the Court and its staff; and (e) any other person to whom the designating party has
agreed in writing in advance. Each person described in (b), (c) or (e) shall sign Exhibit A before
receiving access.

--- page 2 of 3 ---
3:26-cv-01847   Entry 41   Page 2
8. Persons excluded. No person may have access to AEO material who is, or who shares a household
with, an officer, employee, agent or owner of a party or of a competitor of the designating party.
Signing Exhibit A does not cure this exclusion.
9. Custody. (a) AEO material shall be kept only where access is limited to persons described in
paragraph 7. (b) This applies to every copy, wherever held. (c) AEO material shall not be placed on a
client portal, file-sharing service or other location reachable from the internet. A person described in
paragraph 7 may work through the reporting firm's own encrypted remote connection. (d) On request
of the designating party, a person holding AEO material shall certify in writing how access is
controlled.
10. Routine backups. Encrypted backup copies made in the ordinary course need not be purged.
They shall not be restored except for a person entitled to the material, and shall be allowed to expire
in the ordinary course.
11. Unauthorized access. A person who learns that material has been disclosed, or has been made
available, to anyone not entitled to it shall give written notice to the designating party within three (3)
business days, stating what was made available, to whom and for how long if known, and shall take
prompt steps to end the access and retrieve any copies.
12. Filing. A party wishing to file designated material shall comply with Local Civil Rule 5.03.
13. Challenges. A party may challenge a designation by motion after conferring in good faith. The
designation stands until the Court rules.
14. Other duties. Nothing in this Order relieves any person of a duty to preserve evidence under
other law, order or process.
15. Conclusion of the action. Within sixty (60) days after final disposition, including appeals,
designated material shall be returned or destroyed, except as paragraph 10 provides. Counsel may
keep one archival set.
IT IS SO ORDERED.
s/ ______________________________
United States District Judge
September 14, 2026
Columbia, South Carolina

--- page 3 of 3 ---
3:26-cv-01847   Entry 41   Page 3
EXHIBIT A
ACKNOWLEDGMENT AND AGREEMENT TO BE BOUND
I have read the Confidentiality Order entered September 14, 2026 in Santee Polymer Works, Inc. v.
Edisto Coatings, LLC, C/A No. 3:26-cv-01847. I understand it and agree to be bound by it.
I will use material designated under the Order only for the work for which it was given to me, and will
not disclose it to anyone not entitled to it.
I am not an officer, employee, agent or owner of a party to this action or of a competitor of the
designating party, and no member of my household is.
I submit to the jurisdiction of the Court for enforcement of the Order.
Signature: ______________________________     Date: ____________________
Printed name: ___________________________
Employer or firm: _________________________
Work to be performed: ______________________
```

## FS01\_icacls\_D-Data\_20261214.txt

[Open the file](inputs/FS01_icacls_D-Data_20261214.txt) · text, 642 KB

```
D:\Data BUILTIN\Administrators:(OI)(CI)(F)
        NT AUTHORITY\SYSTEM:(OI)(CI)(F)
        CREATOR OWNER:(OI)(CI)(IO)(F)
        BRR\Staff:(OI)(CI)(M)
        BRR\Domain Users:(OI)(CI)(RX)

D:\Data\Admin BUILTIN\Administrators:(OI)(CI)(F)
              NT AUTHORITY\SYSTEM:(OI)(CI)(F)
              BRR\Office:(OI)(CI)(M)
              BRR\Owners:(OI)(CI)(M)

D:\Data\Admin\Billing BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\Office:(I)(OI)(CI)(M)
                      BRR\Owners:(I)(OI)(CI)(M)

D:\Data\Admin\Billing\2026-01 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-02 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-03 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-04 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-05 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-06 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-07 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-08 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-09 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-10 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-11 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\2026-12 invoice register.xlsx BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\Billing\Open receivables.xlsx BUILTIN\Administrators:(I)(F)
                                            NT AUTHORITY\SYSTEM:(I)(F)
                                            BRR\Office:(I)(M)
                                            BRR\Owners:(I)(M)

D:\Data\Admin\Contracts BUILTIN\Administrators:(I)(OI)(CI)(F)
                        NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                        BRR\Office:(I)(OI)(CI)(M)
                        BRR\Owners:(I)(OI)(CI)(M)

D:\Data\Admin\Contracts\1099 agreement - Little 2026.pdf BUILTIN\Administrators:(I)(F)
                                                         NT AUTHORITY\SYSTEM:(I)(F)
                                                         BRR\Office:(I)(M)
                                                         BRR\Owners:(I)(M)

D:\Data\Admin\Contracts\1099 agreement - Sandoval 2026.pdf BUILTIN\Administrators:(I)(F)
                                                           NT AUTHORITY\SYSTEM:(I)(F)
                                                           BRR\Office:(I)(M)
                                                           BRR\Owners:(I)(M)

D:\Data\Admin\Contracts\Cloud backup agreement.pdf BUILTIN\Administrators:(I)(F)
                                                   NT AUTHORITY\SYSTEM:(I)(F)
                                                   BRR\Office:(I)(M)
                                                   BRR\Owners:(I)(M)

D:\Data\Admin\Contracts\Office lease 2024-2029.pdf BUILTIN\Administrators:(I)(F)
                                                   NT AUTHORITY\SYSTEM:(I)(F)
                                                   BRR\Office:(I)(M)
                                                   BRR\Owners:(I)(M)

D:\Data\Admin\Contracts\Portal vendor agreement.pdf BUILTIN\Administrators:(I)(F)
                                                    NT AUTHORITY\SYSTEM:(I)(F)
                                                    BRR\Office:(I)(M)
                                                    BRR\Owners:(I)(M)

D:\Data\Admin\HR BRR\jhall:(OI)(CI)(RX)
                 BUILTIN\Administrators:(I)(OI)(CI)(F)
                 NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                 BRR\Office:(I)(OI)(CI)(M)
                 BRR\Owners:(I)(OI)(CI)(M)

D:\Data\Admin\HR\Personnel file - Dixon.pdf BRR\jhall:(I)(RX)
                                            BUILTIN\Administrators:(I)(F)
                                            NT AUTHORITY\SYSTEM:(I)(F)
                                            BRR\Office:(I)(M)
                                            BRR\Owners:(I)(M)

D:\Data\Admin\HR\Personnel file - Hall.pdf BRR\jhall:(I)(RX)
                                           BUILTIN\Administrators:(I)(F)
                                           NT AUTHORITY\SYSTEM:(I)(F)
                                           BRR\Office:(I)(M)
                                           BRR\Owners:(I)(M)

D:\Data\Admin\HR\Personnel file - Kealoha.pdf BRR\jhall:(I)(RX)
                                              BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\HR\Personnel file - Munoz.pdf BRR\jhall:(I)(RX)
                                            BUILTIN\Administrators:(I)(F)
                                            NT AUTHORITY\SYSTEM:(I)(F)
                                            BRR\Office:(I)(M)
                                            BRR\Owners:(I)(M)

D:\Data\Admin\HR\PTO balances 2026.xlsx BRR\jhall:(I)(RX)
                                        BUILTIN\Administrators:(I)(F)
                                        NT AUTHORITY\SYSTEM:(I)(F)
                                        BRR\Office:(I)(M)
                                        BRR\Owners:(I)(M)

D:\Data\Admin\Payroll BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\Office:(I)(OI)(CI)(M)
                      BRR\Owners:(I)(OI)(CI)(M)

D:\Data\Admin\Payroll\Payroll 2026-01-09.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-01-23.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-02-06.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-02-20.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-03-06.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-03-20.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-04-03.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-04-17.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-05-01.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-05-15.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-05-29.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-06-12.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-06-26.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-07-10.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-07-24.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-08-07.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-08-21.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-09-04.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-09-18.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-10-02.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-10-16.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-10-30.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-11-13.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Admin\Payroll\Payroll 2026-11-27.xlsx BUILTIN\Administrators:(I)(F)
                                              NT AUTHORITY\SYSTEM:(I)(F)
                                              BRR\Office:(I)(M)
                                              BRR\Owners:(I)(M)

D:\Data\Calendar BUILTIN\Administrators:(I)(OI)(CI)(F)
                 NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                 BUILTIN\Administrators:(I)(F)
                 CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                 BRR\Staff:(I)(OI)(CI)(M)
                 BRR\Domain Users:(I)(OI)(CI)(RX)

D:\Data\Calendar\Conference room bookings.xlsx BUILTIN\Administrators:(I)(F)
                                               NT AUTHORITY\SYSTEM:(I)(F)
                                               BRR\jhall:(I)(F)
                                               BRR\Staff:(I)(M)
                                               BRR\Domain Users:(I)(RX)

D:\Data\Calendar\Job calendar 2026.xlsx BUILTIN\Administrators:(I)(F)
                                        NT AUTHORITY\SYSTEM:(I)(F)
                                        BRR\jhall:(I)(F)
                                        BRR\Staff:(I)(M)
                                        BRR\Domain Users:(I)(RX)

D:\Data\Calendar\Job calendar 2027.xlsx BUILTIN\Administrators:(I)(F)
                                        NT AUTHORITY\SYSTEM:(I)(F)
                                        BRR\jhall:(I)(F)
                                        BRR\Staff:(I)(M)
                                        BRR\Domain Users:(I)(RX)

D:\Data\Intake BRR\Freelance:(OI)(CI)(M)
               BUILTIN\Administrators:(I)(OI)(CI)(F)
               NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
               BUILTIN\Administrators:(I)(F)
               CREATOR OWNER:(I)(OI)(CI)(IO)(F)
               BRR\Staff:(I)(OI)(CI)(M)
               BRR\Domain Users:(I)(OI)(CI)(RX)

D:\Data\Intake\26-0288 scopist queries.docx BRR\Freelance:(I)(M)
                                            BUILTIN\Administrators:(I)(F)
                                            NT AUTHORITY\SYSTEM:(I)(F)
                                            BRR\fsandoval:(I)(F)
                                            BRR\Staff:(I)(M)
                                            BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0295 steno.sgngl BRR\Freelance:(I)(M)
                                   BUILTIN\Administrators:(I)(F)
                                   NT AUTHORITY\SYSTEM:(I)(F)
                                   BRR\fkealoha:(I)(F)
                                   BRR\Staff:(I)(M)
                                   BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0296 witness list.docx BRR\Freelance:(I)(M)
                                         BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\fkealoha:(I)(F)
                                         BRR\Staff:(I)(M)
                                         BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0297 exhibits scan.pdf BRR\Freelance:(I)(M)
                                         BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\alittle:(I)(F)
                                         BRR\Staff:(I)(M)
                                         BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0297 room audio.wav BRR\Freelance:(I)(M)
                                      BUILTIN\Administrators:(I)(F)
                                      NT AUTHORITY\SYSTEM:(I)(F)
                                      BRR\alittle:(I)(F)
                                      BRR\Staff:(I)(M)
                                      BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0297 steno.sgngl BRR\Freelance:(I)(M)
                                   BUILTIN\Administrators:(I)(F)
                                   NT AUTHORITY\SYSTEM:(I)(F)
                                   BRR\alittle:(I)(F)
                                   BRR\Staff:(I)(M)
                                   BRR\Domain Users:(I)(RX)

D:\Data\Intake\26-0300 sync notes.txt BRR\Freelance:(I)(M)
                                      BUILTIN\Administrators:(I)(F)
                                      NT AUTHORITY\SYSTEM:(I)(F)
                                      BRR\bmunoz:(I)(F)
                                      BRR\Staff:(I)(M)
                                      BRR\Domain Users:(I)(RX)

D:\Data\Jobs BUILTIN\Administrators:(I)(OI)(CI)(F)
             NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
             BUILTIN\Administrators:(I)(F)
             CREATOR OWNER:(I)(OI)(CI)(IO)(F)
             BRR\Staff:(I)(OI)(CI)(M)
             BRR\Domain Users:(I)(OI)(CI)(RX)

D:\Data\Jobs\2026 BUILTIN\Administrators:(I)(OI)(CI)(F)
                  NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)

… (the rest is in the original file)
```

## FS01\_icacls\_E\_20261214.txt

[Open the file](inputs/FS01_icacls_E_20261214.txt) · text, 547 KB

```
E:\ NT AUTHORITY\SYSTEM:(OI)(CI)(F)
    BUILTIN\Administrators:(OI)(CI)(F)
    CREATOR OWNER:(OI)(CI)(IO)(F)
    BUILTIN\Users:(OI)(CI)(RX)
    BUILTIN\Users:(CI)(AD)
    BUILTIN\Users:(CI)(IO)(WD)

E:\Media BUILTIN\Administrators:(OI)(CI)(F)
         NT AUTHORITY\SYSTEM:(OI)(CI)(F)
         CREATOR OWNER:(OI)(CI)(IO)(F)
         BRR\Video:(OI)(CI)(M)
         BRR\Staff:(OI)(CI)(RX)

E:\Media\2026 BUILTIN\Administrators:(I)(OI)(CI)(F)
              NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
              BRR\bmunoz:(I)(F)
              CREATOR OWNER:(I)(OI)(CI)(IO)(F)
              BRR\Video:(I)(OI)(CI)(M)
              BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0131 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0131\26-0131_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0131\26-0131_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0131\26-0131_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0131\26-0131_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0131\26-0131_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0238 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0238\26-0238_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0238\26-0238_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0238\26-0238_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0247 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0247\26-0247_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0247\26-0247_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0247\26-0247_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0247\26-0247_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0247\26-0247_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0248 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0248\26-0248_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0248\26-0248_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0248\26-0248_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0249 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0249\26-0249_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0249\26-0249_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0249\26-0249_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0249\26-0249_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0249\26-0249_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0252 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0252\26-0252_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0252\26-0252_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0252\26-0252_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0252\26-0252_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0252\26-0252_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0253 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0253\26-0253_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0253\26-0253_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0253\26-0253_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0253\26-0253_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0255 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0255\26-0255_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0255\26-0255_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0255\26-0255_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0257 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0257\26-0257_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0257\26-0257_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0257\26-0257_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0257\26-0257_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0257\26-0257_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0258 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0258\26-0258_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0258\26-0258_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0258\26-0258_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0258\26-0258_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0259 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0259\26-0259_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0259\26-0259_cam1_02.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0259\26-0259_cam1_03.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0259\26-0259_cam1_04.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)
                                          BRR\Video:(I)(M)
                                          BRR\Staff:(I)(RX)

E:\Media\2026\26-0259\26-0259_synced.mp4 BUILTIN\Administrators:(I)(F)
                                         NT AUTHORITY\SYSTEM:(I)(F)
                                         BRR\bmunoz:(I)(F)
                                         BRR\Video:(I)(M)
                                         BRR\Staff:(I)(RX)

E:\Media\2026\26-0261 BUILTIN\Administrators:(I)(OI)(CI)(F)
                      NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
                      BRR\bmunoz:(I)(F)
                      CREATOR OWNER:(I)(OI)(CI)(IO)(F)
                      BRR\Video:(I)(OI)(CI)(M)
                      BRR\Staff:(I)(OI)(CI)(RX)

E:\Media\2026\26-0261\26-0261_cam1_01.mp4 BUILTIN\Administrators:(I)(F)
                                          NT AUTHORITY\SYSTEM:(I)(F)
                                          BRR\bmunoz:(I)(F)

… (the rest is in the original file)
```

## FS01\_server\_report\_20261214.txt

[Open the file](inputs/FS01_server_report_20261214.txt) · text, 40 KB

```
FILE SERVER REPORT - BRR-FS01.brrv.local
Collected 2026-12-14 07:14 to 07:38 by BRR\mhuang-adm
==============================================================================

Companion exports taken in the same session
  icacls D:\Data /T /C /L          > FS01_icacls_D-Data_20261214.txt
  icacls E:\ /T /C /L              > FS01_icacls_E_20261214.txt
  Get-ChildItem -Recurse + Get-Acl > FS01_tree_20261214.csv  (D:\Data and E:\)
  Get-ADUser / Get-ADGroup         > AD_users_groups_20261214.csv

[1] SYSTEM
OS                 Microsoft Windows Server 2022 Standard (21H2), build 20348
Role               Member server, domain brrv.local (NetBIOS BRR). Domain controller: BRR-DC01
PowerShell         5.1.20348
Modules            ActiveDirectory, SmbShare, ScheduledTasks present; no third-party modules
ExecutionPolicy    RemoteSigned

[2] VOLUMES
Drive  Label   FileSystem  Size       Free       Shadow copies
C:     System  NTFS          237 GB     141 GB   No
D:     Data    NTFS        1,862 GB     903 GB   Yes, stored on D:
E:     Media   NTFS       14,901 GB   6,380 GB   No

[3] SHARES   (Get-SmbShare | Get-SmbShareAccess)
Name      Path                FolderEnumerationMode  CachingMode  Account                           Right
Data      D:\Data             Unrestricted           Manual       Everyone                          Full
Media     E:\Media            Unrestricted           Manual       Everyone                          Full
Mirror    E:\Mirror           Unrestricted           Manual       NT AUTHORITY\Authenticated Users  Read
Scoping   D:\Data\Jobs\2026   Unrestricted           Manual       Everyone                          Full
ADMIN$, C$, D$, E$, IPC$      (default administrative shares)
Drive maps by logon script: S: = \\BRR-FS01\Data (all users)   V: = \\BRR-FS01\Media (Production)
fsandoval maps R: = \\BRR-FS01\Scoping by hand; she also has S:

[4] LOCAL GROUPS
Administrators         BRR-FS01\Administrator
                       BRR\Domain Admins
                       BRR\bmunoz
Backup Operators       BRR\svc-backup
Remote Desktop Users   (empty)
Users                  BRR\Domain Users
                       NT AUTHORITY\Authenticated Users
                       NT AUTHORITY\INTERACTIVE

[5] SCHEDULED TASKS (non-Microsoft)
TaskName             RunAs    Trigger                    Action
Jobs mirror          SYSTEM   Daily 10:00 PM             robocopy D:\Data\Jobs E:\Mirror\Jobs /MIR /COPY:DAT /DCOPY:T /XJ /R:1 /W:5 /NP /LOG:C:\Logs\mirror.log
ShadowCopyVolume{D}  SYSTEM   Mon-Fri 7:00 AM, 12:00 PM  vssadmin.exe Create Shadow /AutoRetry=15 /For=D:
Last result, all tasks: 0x0

[6] SERVICES WITH A DOMAIN LOGON
Service         LogOnAs           State
PortalSync      BRR\svc-portal    Running
CloudBackupAgt  BRR\svc-backup    Running    nightly 11:00 PM, D: and E:\Media, AES-256, key held by BRRV; keeps 30 days

[7] C:\Program Files\PortalSync\PortalSync.ini
[watch]
root=D:\Data\Jobs\2026
pattern=*\Final\*certified.pdf
exclude=
[publish]
portal=https://clients.broadriverrv.com
folder_by=ordering_firm
delete_when_source_removed=no

PortalSync.log, uploads since 2026-11-20
2026-11-20 09:24:01  PUBLISHED  26-0272 transcript certified.pdf  ->  /Harbison-Pugh/26-0272/
2026-11-20 09:29:38  PUBLISHED  26-0269 transcript certified.pdf  ->  /Dutch-Fork-Legal/26-0269/
2026-11-20 10:49:10  PUBLISHED  26-0266 transcript certified.pdf  ->  /Harbison-Pugh/26-0266/
2026-11-20 10:49:56  PUBLISHED  26-0268 transcript certified.pdf  ->  /Laurel-Street-Law-Group/26-0268/
2026-11-20 11:35:05  PUBLISHED  26-0267 transcript certified.pdf  ->  /Ashby-Trapp-LLP/26-0267/
2026-11-20 12:45:32  PUBLISHED  26-0270 transcript certified.pdf  ->  /Dutch-Fork-Legal/26-0270/
2026-11-23 09:30:44  PUBLISHED  26-0273 transcript certified.pdf  ->  /Barnwell-Trask-LLP/26-0273/
2026-11-24 09:38:48  PUBLISHED  26-0274 transcript certified.pdf  ->  /Rutledge-Gist-LLP/26-0274/
2026-11-25 12:08:43  PUBLISHED  26-0277 transcript certified.pdf  ->  /Barnwell-Trask-LLP/26-0277/
2026-11-25 12:51:40  PUBLISHED  26-0275 transcript certified.pdf  ->  /Ashby-Trapp-LLP/26-0275/
2026-11-30 09:59:36  PUBLISHED  26-0276 transcript certified.pdf  ->  /Ashby-Trapp-LLP/26-0276/
2026-11-30 11:11:57  PUBLISHED  26-0281 transcript certified.pdf  ->  /Laurel-Street-Law-Group/26-0281/
2026-11-30 12:05:59  PUBLISHED  26-0278 transcript certified.pdf  ->  /Laurel-Street-Law-Group/26-0278/
2026-12-01 09:37:43  PUBLISHED  26-0279 transcript certified.pdf  ->  /Dutch-Fork-Legal/26-0279/
2026-12-01 11:39:32  PUBLISHED  26-0280 transcript certified.pdf  ->  /Ashby-Trapp-LLP/26-0280/
2026-12-03 09:22:36  PUBLISHED  26-0282 transcript certified.pdf  ->  /Dutch-Fork-Legal/26-0282/
2026-12-04 10:16:56  PUBLISHED  26-0285 transcript certified.pdf  ->  /Ashby-Trapp-LLP/26-0285/
2026-12-07 10:35:31  PUBLISHED  26-0286 transcript certified.pdf  ->  /Barnwell-Trask-LLP/26-0286/
2026-12-07 11:24:35  PUBLISHED  26-0284 transcript certified.pdf  ->  /Barnwell-Trask-LLP/26-0284/
2026-12-11 10:40:42  PUBLISHED  26-0298 transcript certified.pdf  ->  /Rutledge-Gist-LLP/26-0298/
2026-12-11 12:34:37  PUBLISHED  26-0289 transcript certified.pdf  ->  /Barnwell-Trask-LLP/26-0289/

[8] AUDIT POLICY   (auditpol /get /category:"Object Access")
  File System                             No Auditing
  File Share                              No Auditing
  Detailed File Share                     No Auditing
  Handle Manipulation                     No Auditing
  Other Object Access Events              No Auditing
Security log: 20,480 KB maximum, overwrite as needed

[9] SHADOW COPY STORAGE   (vssadmin list shadowstorage)
Shadow Copy Storage association
   For volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
   Shadow Copy Storage volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
   Used Shadow Copy Storage space: 96.4 GB (5%)
   Allocated Shadow Copy Storage space: 98.0 GB (5%)
   Maximum Shadow Copy Storage space: 372 GB (20%)

[10] SHADOW COPIES   (vssadmin list shadows /for=D:)

Contents of shadow copy set ID: {3820c30d-4395-419e-96c0-e921f3358da9}
   Contained 1 shadow copies at creation time: 10/29/2026 12:00:02 PM
      Shadow Copy ID: {d0a0b94e-16bd-4467-b25d-62f58a0afd77}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy611
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {e4426ad3-65a2-436c-b558-49e2c509bba6}
   Contained 1 shadow copies at creation time: 10/30/2026 7:00:02 AM
      Shadow Copy ID: {23252e50-be0d-4c87-8bbd-cdb536b8ce19}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy612
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {bf5391f7-4e98-4e51-825b-ed805bdba1fd}
   Contained 1 shadow copies at creation time: 10/30/2026 12:00:08 PM
      Shadow Copy ID: {84e88cb0-7c99-4555-b038-63b65d3c4b29}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy613
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {7726bee9-3b2f-403b-806b-8c4f0cd1d260}
   Contained 1 shadow copies at creation time: 11/2/2026 7:00:04 AM
      Shadow Copy ID: {0e54c203-383b-460b-b6a7-6b2a2933690f}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy614
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {d4562702-3ecf-4bcd-ac3b-26ac379f922a}
   Contained 1 shadow copies at creation time: 11/2/2026 12:00:06 PM
      Shadow Copy ID: {ce6e3826-b8e7-4ffe-878f-ac97cbbedc76}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy615
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {e30c5178-1c81-45cd-9b69-4149dff75040}
   Contained 1 shadow copies at creation time: 11/3/2026 7:00:06 AM
      Shadow Copy ID: {a453169f-3907-49e2-8c73-ba7e280b7fad}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy616
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {a7f62885-df86-4674-b65b-1b94e8c7ed9a}
   Contained 1 shadow copies at creation time: 11/3/2026 12:00:05 PM
      Shadow Copy ID: {2605e3ff-f474-42b2-b2e1-32ea3e32dea5}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy617
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {4cf2042a-71f0-400e-abd3-b0596c971e08}
   Contained 1 shadow copies at creation time: 11/4/2026 7:00:06 AM
      Shadow Copy ID: {461890d3-2ba5-4bd9-9f66-1185b57b173a}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy618
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {0b65b04f-4c4d-402d-adf2-0abad3aa38b9}
   Contained 1 shadow copies at creation time: 11/4/2026 12:00:04 PM
      Shadow Copy ID: {1ebfae73-1c6a-4af7-8d96-b888208c2512}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy619
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {5545e985-e1ba-4e79-ab51-4049d63099fe}
   Contained 1 shadow copies at creation time: 11/5/2026 7:00:02 AM
      Shadow Copy ID: {d5495bfe-4038-4086-8fcf-6fdff63c3980}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy620
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {0b58ab6d-791a-45cb-8944-6674f888e2a8}
   Contained 1 shadow copies at creation time: 11/5/2026 12:00:08 PM
      Shadow Copy ID: {b0d43153-5151-46b5-be1e-830cac6d8bd7}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy621
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {890e8202-b013-4db2-bf2a-31db0dba2b85}
   Contained 1 shadow copies at creation time: 11/6/2026 7:00:02 AM
      Shadow Copy ID: {d7af7c99-dc7b-4f05-ac0b-42b650181ad1}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy622
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {c21eb285-fb40-4efe-a111-e987d2b07466}
   Contained 1 shadow copies at creation time: 11/6/2026 12:00:04 PM
      Shadow Copy ID: {804faeab-1bfe-4df4-8375-b754ba97c467}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy623
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {20cc1051-8147-454c-9f92-18124eafb7fd}
   Contained 1 shadow copies at creation time: 11/9/2026 7:00:07 AM
      Shadow Copy ID: {6313d6ae-d079-4cc3-a40a-2ab6df1a809a}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy624
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {0231f35a-6ae8-4fb1-9353-38db22eca887}
   Contained 1 shadow copies at creation time: 11/9/2026 12:00:07 PM
      Shadow Copy ID: {4f7f7145-ee07-48f4-8258-85bfadd90902}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy625
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {c443ba5c-2f95-4b06-bbc2-c26161d67d42}
   Contained 1 shadow copies at creation time: 11/10/2026 7:00:04 AM
      Shadow Copy ID: {79f92b5f-3aee-4600-b12e-b589877b4b85}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy626
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {5114a66f-1531-4a6f-b282-fa7a905663c9}
   Contained 1 shadow copies at creation time: 11/10/2026 12:00:06 PM
      Shadow Copy ID: {6cc8b6d9-067f-4d82-816f-9dd54c056d24}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy627
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {c0e9047f-1ac7-4a05-a66f-34a6bf31760e}
   Contained 1 shadow copies at creation time: 11/11/2026 7:00:07 AM
      Shadow Copy ID: {faa89dc0-a4ef-46d2-b868-45131fa7362c}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy628
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {18bc986a-7cfe-4d57-bd9b-e885fb24e89d}
   Contained 1 shadow copies at creation time: 11/11/2026 12:00:07 PM
      Shadow Copy ID: {a981363a-c88b-4d34-882f-ad020bb0ab3c}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy629
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {e5f8844c-b9f1-4696-a2cb-eff405b1afe1}
   Contained 1 shadow copies at creation time: 11/12/2026 7:00:03 AM
      Shadow Copy ID: {8033b1b5-fa28-4ad5-bf1a-e87a9ae9c00b}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy630
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {62687725-1d69-46aa-a0a3-e073685cebcf}
   Contained 1 shadow copies at creation time: 11/12/2026 12:00:03 PM
      Shadow Copy ID: {272fd68c-bc92-45f9-864e-359e296a00e7}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy631
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {1f047ca6-907c-4edf-a035-cc1b59b50bb4}
   Contained 1 shadow copies at creation time: 11/13/2026 7:00:06 AM
      Shadow Copy ID: {55ac6c7c-005f-4dee-a885-45e83540fdd0}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy632
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {d253a26e-cf4d-4356-a61c-de39ffc7bd1f}
   Contained 1 shadow copies at creation time: 11/13/2026 12:00:05 PM
      Shadow Copy ID: {349b9e82-f7a6-46d6-95ed-440c62d015aa}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy633
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {48bf7119-01a5-460c-a9fd-1f4a23dceba1}
   Contained 1 shadow copies at creation time: 11/16/2026 7:00:08 AM
      Shadow Copy ID: {c1bdb6ab-69f5-4adb-8fd8-b59df840cc2f}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy634
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {5003ed22-e9ba-4010-8697-232878990008}
   Contained 1 shadow copies at creation time: 11/16/2026 12:00:04 PM
      Shadow Copy ID: {6cae2e58-46b1-4b86-a486-70ed837f2f7b}
         Original Volume: (D:)\\?\Volume{5d0f2c1e-88a1-4c0b-9e57-3b1f60c2a7d4}\
         Shadow Copy Volume: \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy635
         Originating Machine: BRR-FS01.brrv.local
         Type: ClientAccessible
         Attributes: Persistent, Client-accessible, No auto release, No writers, Differential

Contents of shadow copy set ID: {548ad92b-f07a-45cf-9459-ea70fcd3a87b}
   Contained 1 shadow copies at creation time: 11/17/2026 7:00:09 AM
      Shadow Copy ID: {35206e71-89bc-4a68-b461-bd51234d5045}

… (the rest is in the original file)
```

## FS01\_tree\_20261214.csv

[Open the file](inputs/FS01_tree_20261214.csv) · CSV table, 348 KB

| FullName | ItemType | LinkType | Target | Owner | Length | CreationTime | LastWriteTime |
|---|---|---|---|---|---|---|---|
| D:\\Data | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin\\Billing | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin\\Billing\\2026-01 invoice register.xlsx | File |   |   | BRR\\kdixon | 886004 | 2026-01-27 16:03:07 | 2026-01-27 16:03:07 |
| D:\\Data\\Admin\\Billing\\2026-02 invoice register.xlsx | File |   |   | BRR\\kdixon | 174581 | 2026-02-27 16:30:07 | 2026-02-27 16:30:07 |
| D:\\Data\\Admin\\Billing\\2026-03 invoice register.xlsx | File |   |   | BRR\\kdixon | 254298 | 2026-03-27 16:15:07 | 2026-03-27 16:15:07 |
| D:\\Data\\Admin\\Billing\\2026-04 invoice register.xlsx | File |   |   | BRR\\kdixon | 838600 | 2026-04-27 16:30:07 | 2026-04-27 16:30:07 |
| D:\\Data\\Admin\\Billing\\2026-05 invoice register.xlsx | File |   |   | BRR\\kdixon | 665877 | 2026-05-27 16:51:07 | 2026-05-27 16:51:07 |
| D:\\Data\\Admin\\Billing\\2026-06 invoice register.xlsx | File |   |   | BRR\\kdixon | 600207 | 2026-06-27 16:29:07 | 2026-06-27 16:29:07 |
| D:\\Data\\Admin\\Billing\\2026-07 invoice register.xlsx | File |   |   | BRR\\kdixon | 589730 | 2026-07-27 16:21:07 | 2026-07-27 16:21:07 |
| D:\\Data\\Admin\\Billing\\2026-08 invoice register.xlsx | File |   |   | BRR\\kdixon | 296043 | 2026-08-27 16:25:07 | 2026-08-27 16:25:07 |
| D:\\Data\\Admin\\Billing\\2026-09 invoice register.xlsx | File |   |   | BRR\\kdixon | 732375 | 2026-09-27 16:28:07 | 2026-09-27 16:28:07 |
| D:\\Data\\Admin\\Billing\\2026-10 invoice register.xlsx | File |   |   | BRR\\kdixon | 592541 | 2026-10-27 16:05:07 | 2026-10-27 16:05:07 |
| D:\\Data\\Admin\\Billing\\2026-11 invoice register.xlsx | File |   |   | BRR\\kdixon | 141169 | 2026-11-27 16:44:07 | 2026-11-27 16:44:07 |
| D:\\Data\\Admin\\Billing\\2026-12 invoice register.xlsx | File |   |   | BRR\\kdixon | 877936 | 2026-12-11 15:40:02 | 2026-12-11 15:40:02 |
| D:\\Data\\Admin\\Billing\\Open receivables.xlsx | File |   |   | BRR\\kdixon | 513682 | 2026-01-05 09:02:01 | 2026-12-11 16:12:44 |
| D:\\Data\\Admin\\Contracts | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin\\Contracts\\1099 agreement - Little 2026.pdf | File |   |   | BRR\\cmorris | 504564 | 2026-01-12 15:31:45 | 2026-01-12 15:31:45 |
| D:\\Data\\Admin\\Contracts\\1099 agreement - Sandoval 2026.pdf | File |   |   | BRR\\cmorris | 21201 | 2026-01-12 15:41:52 | 2026-01-12 15:41:52 |
| D:\\Data\\Admin\\Contracts\\Cloud backup agreement.pdf | File |   |   | BRR\\cmorris | 699248 | 2026-01-12 10:59:20 | 2026-01-12 10:59:20 |
| D:\\Data\\Admin\\Contracts\\Office lease 2024-2029.pdf | File |   |   | BRR\\cmorris | 136467 | 2026-01-12 11:37:54 | 2026-01-12 11:37:54 |
| D:\\Data\\Admin\\Contracts\\Portal vendor agreement.pdf | File |   |   | BRR\\cmorris | 709265 | 2026-01-12 09:18:39 | 2026-01-12 09:18:39 |
| D:\\Data\\Admin\\HR | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin\\HR\\Personnel file - Dixon.pdf | File |   |   | BRR\\kdixon | 230404 | 2025-01-14 12:27:24 | 2025-01-14 12:27:24 |
| D:\\Data\\Admin\\HR\\Personnel file - Hall.pdf | File |   |   | BRR\\kdixon | 313886 | 2025-01-14 12:36:49 | 2025-01-14 12:36:49 |
| D:\\Data\\Admin\\HR\\Personnel file - Kealoha.pdf | File |   |   | BRR\\kdixon | 252528 | 2025-01-14 11:12:04 | 2025-01-14 11:12:04 |
| D:\\Data\\Admin\\HR\\Personnel file - Munoz.pdf | File |   |   | BRR\\kdixon | 611094 | 2025-01-14 09:02:36 | 2025-01-14 09:02:36 |
| D:\\Data\\Admin\\HR\\PTO balances 2026.xlsx | File |   |   | BRR\\kdixon | 815654 | 2025-01-14 15:57:15 | 2025-01-14 15:57:15 |
| D:\\Data\\Admin\\Payroll | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-01-09.xlsx | File |   |   | BRR\\kdixon | 339240 | 2026-01-09 13:57:49 | 2026-01-09 13:57:49 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-01-23.xlsx | File |   |   | BRR\\kdixon | 65292 | 2026-01-23 15:52:30 | 2026-01-23 15:52:30 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-02-06.xlsx | File |   |   | BRR\\kdixon | 41016 | 2026-02-06 16:43:49 | 2026-02-06 16:43:49 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-02-20.xlsx | File |   |   | BRR\\kdixon | 625978 | 2026-02-20 14:37:30 | 2026-02-20 14:37:30 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-03-06.xlsx | File |   |   | BRR\\kdixon | 322677 | 2026-03-06 16:25:09 | 2026-03-06 16:25:09 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-03-20.xlsx | File |   |   | BRR\\kdixon | 592076 | 2026-03-20 15:27:17 | 2026-03-20 15:27:17 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-04-03.xlsx | File |   |   | BRR\\kdixon | 182072 | 2026-04-03 15:55:10 | 2026-04-03 15:55:10 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-04-17.xlsx | File |   |   | BRR\\kdixon | 264868 | 2026-04-17 15:24:47 | 2026-04-17 15:24:47 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-05-01.xlsx | File |   |   | BRR\\kdixon | 354275 | 2026-05-01 13:06:53 | 2026-05-01 13:06:53 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-05-15.xlsx | File |   |   | BRR\\kdixon | 644268 | 2026-05-15 16:00:11 | 2026-05-15 16:00:11 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-05-29.xlsx | File |   |   | BRR\\kdixon | 87573 | 2026-05-29 14:08:38 | 2026-05-29 14:08:38 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-06-12.xlsx | File |   |   | BRR\\kdixon | 728263 | 2026-06-12 13:07:27 | 2026-06-12 13:07:27 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-06-26.xlsx | File |   |   | BRR\\kdixon | 660014 | 2026-06-26 13:02:43 | 2026-06-26 13:02:43 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-07-10.xlsx | File |   |   | BRR\\kdixon | 305020 | 2026-07-10 13:58:12 | 2026-07-10 13:58:12 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-07-24.xlsx | File |   |   | BRR\\kdixon | 791615 | 2026-07-24 13:07:02 | 2026-07-24 13:07:02 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-08-07.xlsx | File |   |   | BRR\\kdixon | 753415 | 2026-08-07 16:35:56 | 2026-08-07 16:35:56 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-08-21.xlsx | File |   |   | BRR\\kdixon | 177928 | 2026-08-21 13:51:38 | 2026-08-21 13:51:38 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-09-04.xlsx | File |   |   | BRR\\kdixon | 499095 | 2026-09-04 13:58:19 | 2026-09-04 13:58:19 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-09-18.xlsx | File |   |   | BRR\\kdixon | 336300 | 2026-09-18 15:18:57 | 2026-09-18 15:18:57 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-10-02.xlsx | File |   |   | BRR\\kdixon | 837971 | 2026-10-02 14:23:30 | 2026-10-02 14:23:30 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-10-16.xlsx | File |   |   | BRR\\kdixon | 894122 | 2026-10-16 13:31:26 | 2026-10-16 13:31:26 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-10-30.xlsx | File |   |   | BRR\\kdixon | 225126 | 2026-10-30 15:44:25 | 2026-10-30 15:44:25 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-11-13.xlsx | File |   |   | BRR\\kdixon | 686590 | 2026-11-13 15:18:11 | 2026-11-13 15:18:11 |
| D:\\Data\\Admin\\Payroll\\Payroll 2026-11-27.xlsx | File |   |   | BRR\\kdixon | 648747 | 2026-11-27 14:14:32 | 2026-11-27 14:14:32 |
| D:\\Data\\Calendar | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Calendar\\Conference room bookings.xlsx | File |   |   | BRR\\jhall | 694552 | 2025-12-18 10:03:01 | 2026-12-11 15:55:03 |
| D:\\Data\\Calendar\\Job calendar 2026.xlsx | File |   |   | BRR\\jhall | 371973 | 2025-12-18 10:03:01 | 2026-12-11 15:08:03 |
| D:\\Data\\Calendar\\Job calendar 2027.xlsx | File |   |   | BRR\\jhall | 178025 | 2025-12-18 10:03:01 | 2026-12-11 15:34:03 |
| D:\\Data\\Intake | Directory |   |   | BUILTIN\\Administrators |   | 2024-08-19 10:12:05 | 2024-08-19 10:12:05 |
| D:\\Data\\Intake\\26-0288 scopist queries.docx | File |   |   | BRR\\fsandoval | 31220 | 2026-12-11 16:05:55 | 2026-12-11 16:05:55 |

… (2,353 more rows in the original file)

## Hold\_Notice\_2026-02.pdf

[Open the file](inputs/Hold_Notice_2026-02.pdf) · PDF, 3 KB

```
Hold Notice 2026-02   Page 1
Broad River Reporting & Video, LLC
HOLD NOTICE 2026-02
Issued
October 22, 2026
By
Carol Morris
To
All employees and contractors; Miguel Huang
Matter
Saluda Crossing Owners Association v. Broadleaf Paving Contractors, Inc.,
Richland County C/A No. 2025-CP-40-02219
On October 21 the firm was served with a subpoena in this matter. One side says that our
transcript of the May 6 deposition (job 26-0131) does not match what was said in the room. Our
records are evidence of that.
What is held. Everything for job 26-0131 and for any other job of ours in the same case: steno
files, audio, video, drafts, exhibits, certified transcripts and correspondence. The hold covers
every version. That includes earlier versions, shadow copies on the server, the mirror and
backups.
What you must do. From today nothing in these jobs may be added to, edited, renamed,
moved, replaced or deleted by anyone, including production. You may still read what you could
properly read before. If something has already been changed or lost, tell me the same day; do
not try to repair it.
Network support. Mr. Huang has restricted the folder for job 26-0131 today. Routine clean-up
that would remove held material is suspended for it.
How long. Until I release the hold in writing, which I will do only after speaking with the firm's
counsel.
Carol Morris
Carol Morris, Owner
```

## IAS-1\_Information\_Access\_Standard.docx

[Open the file](inputs/IAS-1_Information_Access_Standard.docx) · Word document, 38 KB

**Broad River Reporting & Video, LLC**

**Information Access Standard**

IAS-1. Approved by Carol Morris, December 1, 2026. Takes effect when the file server is changed over to it.

##### 1. Scope

This standard covers everything on BRR-FS01: the Data, Media and Mirror drives and any other route to the same files. It covers employees, contractors, the conference room computer and service accounts.

##### 2. Terms

Read means open and copy. Change means create, edit and delete. Deposit means put files in, and afterward see, edit and remove only what one has put in oneself. None means none. Access that is not stated here is None.

##### 3. General rules

3.1 Permission is given to groups. A named account does not appear directly on a folder.

3.2 A person who has not been given access to a job should not be able to see that its folder exists.

3.3 Only network support changes permissions. This includes permissions on files a person created.

3.4 Network support works through the separate administrator account. Mr. Huang's everyday account has no access to files. Administrators' access is for maintenance, not for reading.

3.5 The conference room account has no access to any folder.

3.6 A court order or a hold notice that is stricter than this standard governs the material it covers.

##### 4. Firm folders (S:)

| **Folder**      | **Owner** | **Office manager** | **Production manager** | **Staff reporter** | **Videographer** | **Freelancers** |
|-----------------|-----------|--------------------|------------------------|--------------------|------------------|-----------------|
| Admin\Billing   | Read      | Change             | None                   | None               | None             | None            |
| Admin\Payroll   | Read      | Change             | None                   | None               | None             | None            |
| Admin\HR        | Change    | Change             | None                   | None               | None             | None            |
| Admin\Contracts | Change    | Change             | None                   | None               | None             | None            |
| Calendar        | Change    | Change             | Change                 | Read               | Read             | None            |
| Templates       | Read      | Read               | Change                 | Read               | Read             | Read            |
| Intake          | Read      | None               | Change                 | Deposit            | Deposit          | Deposit         |

##### 5. Job folders (S:\Jobs)

Assignments are those shown in the Job Register. The production manager, owner and office manager have the access below on every job; the others only on jobs to which they are assigned.

| **Role**                        | **Job sheet** | **Steno, Audio** | **Exhibits** | **Draft**     | **Final** | **Video** |
|---------------------------------|---------------|------------------|--------------|---------------|-----------|-----------|
| Production manager              | Change        | Change           | Change       | Change        | Change    | Read      |
| Owner                           | Read          | Read             | Read         | Read          | Read      | Read      |
| Office manager                  | Read          | None             | None         | None          | Read      | None      |
| Reporter assigned               | Read          | Change           | Change       | Change        | Read      | None      |
| Scopist or proofreader assigned | Read          | Read             | Read         | Correct (5.4) | None      | None      |
| Videographer assigned           | Read          | None             | Read         | None          | Read      | Change    |
| Portal service (svc-portal)     | None          | None             | None         | None          | Read      | None      |

5.1 A person with two roles has the greater of the two. Ms. Morris has a reporter's access on the jobs she reports.

5.2 A freelancer's access to a job starts on assignment and runs through the thirtieth day after delivery. Employees' access to their jobs has no end date while the job is on the server.

5.3 Certified transcripts. Once a transcript is in Final, no one but the production manager can alter, replace or delete it.

5.4 Scopists and proofreaders correct the draft in place, in Word. They must not be able to delete, rename or replace any file in Draft.

5.5 Delivered jobs leave the server 60 days after delivery, except where the matter is still active or a hold applies.

##### 6. Media and Mirror

On the Media drive the videographer has Change, the production manager and the owner Read, and everyone else None. The Mirror drive exists so that a file can be put back quickly. The production manager has Read there and everyone else None.

##### 7. Conflicts

A person who has disclosed an interest in a matter, or whose household has one, has no access to any job in that matter, whatever the job is called and whoever was assigned to it, until the owner releases the conflict in writing.

##### 8. Review

The production manager and network support review access each quarter. Next review: March 2027.

## Job\_Register\_2026.xlsx

[Open the file](inputs/Job_Register_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Register**

| Broad River Reporting &amp; Video, LLC - Job Register 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jobs with a folder on S: as of December 14, 2026, plus cancellations since October 1. Delivered jobs older than 60 days have been archived off the server unless noted. Kept by J. Hall. |   |   |   |   |   |   |   |   |   |   |   |
| Job no. | Job date | Caption | Case no. | Witness / proceeding | Ordering firm | Reporter | Scopist / proofreader | Video | Delivered | Status | Notes |
| 26-0131 | 2026-05-06 | Saluda Crossing Owners Association v. Broadleaf Paving Contractors, Inc. | 2025-CP-40-02219 | Association president | Dutch Fork Legal, LLC | F. Kealoha | F. Sandoval | B. Munoz | 2026-05-20 | Delivered | See Hold Notice 2026-02 |
| 26-0164 | 2026-06-17 | Santee Polymer Works, Inc. v. Edisto Coatings, LLC | 3:26-cv-01847 | Santee plant manager | Rutledge Gist LLP | F. Kealoha | J. Hall |   | 2026-07-01 | Delivered | Retained on server - matter active |
| 26-0238 | 2026-10-01 | Claimant v. Cayce Foundry &amp; Machine, Employer | WCC 2511846 | Dispatcher | Harbison &amp; Pugh, P.A. | F. Kealoha | F. Sandoval | B. Munoz | 2026-10-16 | Delivered |   |
| 26-0239 | 2026-10-01 | Newberry Opera Cafe, LLC v. Main Street Holdings, LP | 2026-CP-36-00127 | Purchasing agent | Dutch Fork Legal, LLC | A. Little | F. Sandoval |   | 2026-10-16 | Delivered |   |
| 26-0240 | 2026-10-02 | Camden Feed Store, LLC v. Tri-County Mutual Insurance Co. | 2025-CP-28-00918 | Safety director | Laurel Street Law Group | A. Little | J. Hall |   | 2026-10-16 | Delivered |   |
| 26-0241 | 2026-10-05 | Pee Dee Grain Cooperative v. Marlboro Elevator Co. | 4:25-cv-02761 | Former bookkeeper | Ashby Trapp LLP | F. Kealoha |   |   | 2026-10-19 | Delivered |   |
| 26-0242 | 2026-10-06 | Claimant v. Two Notch Logistics, Employer | WCC 2602215 | Treating physician | Harbison &amp; Pugh, P.A. | F. Kealoha | F. Sandoval |   | 2026-10-19 | Delivered |   |
| 26-0243 | 2026-10-07 | Palmetto Crane Rental, Inc. v. Bluff Road Steel Erectors | 3:26-cv-01105 | Site superintendent | Ashby Trapp LLP | F. Kealoha |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0244 | 2026-10-08 | Sumter Textile Finishing Co. v. Pinewood Dye Works, Inc. | 3:25-cv-04415 | Dispatcher | Barnwell Trask LLP | A. Little | F. Sandoval |   | 2026-10-19 | Delivered |   |
| 26-0245 | 2026-10-09 | Blythewood Equine Center, LLC v. Carolina Feed &amp; Seed | 2026-CP-40-01172 | Field supervisor | Dutch Fork Legal, LLC | F. Kealoha | F. Sandoval |   | 2026-10-22 | Delivered |   |
| 26-0246 | 2026-10-09 | Lake Murray Marina Corp. v. Dreher Docks &amp; Piers, LLC | 2025-CP-36-00341 | Accounts manager | Ashby Trapp LLP | C. Morris | J. Hall |   | 2026-10-21 | Delivered |   |
| 26-0247 | 2026-10-07 | Saluda Crossing Owners Association v. Broadleaf Paving Contractors, Inc. | 2025-CP-40-02219 | Broadleaf corporate representative | Dutch Fork Legal, LLC | A. Little | F. Sandoval | B. Munoz | 2026-10-16 | Delivered |   |
| 26-0248 | 2026-10-12 | Midlands Cold Chain, Inc. v. Sandhill Produce, LLC | 3:26-cv-00492 | Damages expert | Barnwell Trask LLP | F. Kealoha | J. Hall | B. Munoz | 2026-10-26 | Delivered |   |
| 26-0249 | 2026-10-13 | Batesburg Lumber Co. v. Ridge Rail Spur, LLC | 2026-CP-32-01440 | Former bookkeeper | Dutch Fork Legal, LLC | F. Kealoha | J. Hall | B. Munoz | 2026-10-27 | Delivered |   |
| 26-0250 | 2026-10-14 | Orangeburg Hospitality Group v. Regent Sign Co. | 5:26-cv-00837 | Dispatcher | Barnwell Trask LLP | C. Morris | F. Sandoval |   | 2026-10-27 | Delivered |   |
| 26-0251 | 2026-10-15 | Twelve Mile Roofing, LLC v. Irmo Plaza Associates | 2026-CP-32-00914 | Safety director | Laurel Street Law Group | F. Kealoha |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0252 | 2026-10-16 | Congaree Freight Lines, Inc. v. Lexington Cold Storage, LLC | 2025-CP-32-03117 | Defendant's corporate representative | Harbison &amp; Pugh, P.A. | C. Morris | J. Hall | B. Munoz | 2026-10-28 | Delivered |   |
| 26-0253 | 2026-10-14 | Edisto Coatings, LLC, adv. Santee Polymer Works | 3:26-cv-01847 | Edisto corporate representative | Rutledge Gist LLP | A. Little | F. Sandoval | B. Munoz | 2026-10-30 | Delivered | CONFIDENTIAL |
| 26-0254 | 2026-10-19 | Elmwood Title Agency, LLC v. Five Points Realty, Inc. | 2026-CP-40-02008 | Dispatcher | Laurel Street Law Group | A. Little | J. Hall |   | 2026-11-02 | Delivered |   |
| 26-0255 | 2026-10-20 | Kershaw Ambulance Service v. Wateree Motors, Inc. | 2025-CP-28-00763 | Dispatcher | Dutch Fork Legal, LLC | C. Morris | F. Sandoval | B. Munoz | 2026-10-30 | Delivered |   |
| 26-0256 | 2026-10-20 | Claimant v. Gaston Poultry Processors, Employer | WCC 2514072 | Claims adjuster | Harbison &amp; Pugh, P.A. | F. Kealoha |   |   | 2026-11-03 | Delivered |   |
| 26-0257 | 2026-10-21 | Millwood Partners, LP v. Forest Acres Development Co. | 2025-CP-40-05526 | Treating physician | Laurel Street Law Group | F. Kealoha | J. Hall | B. Munoz | 2026-11-03 | Delivered |   |
| 26-0258 | 2026-10-22 | Santee Regional Water District v. Wando Pump Service, Inc. | 5:25-cv-03308 | Engineering expert | Ashby Trapp LLP | F. Kealoha | F. Sandoval | B. Munoz | 2026-11-04 | Delivered |   |
| 26-0259 | 2026-10-23 | Richland Surgical Associates, P.A. v. Medcor Billing Services | 2026-CP-40-03391 | Defendant's corporate representative | Barnwell Trask LLP | F. Kealoha | J. Hall | B. Munoz | 2026-11-06 | Delivered |   |
| 26-0260 | 2026-10-26 | Camden Feed Store, LLC v. Tri-County Mutual Insurance Co. | 2025-CP-28-00918 | Claims adjuster | Laurel Street Law Group | F. Kealoha |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0261 | 2026-10-27 | Claimant v. Two Notch Logistics, Employer | WCC 2602215 | Plaintiff's corporate representative | Harbison &amp; Pugh, P.A. | A. Little | F. Sandoval | B. Munoz | 2026-11-10 | Delivered |   |
| 26-0262 | 2026-10-28 | Batesburg Lumber Co. v. Ridge Rail Spur, LLC | 2026-CP-32-01440 | Operations manager | Dutch Fork Legal, LLC | F. Kealoha |   | B. Munoz | 2026-11-11 | Delivered |   |
| 26-0263 | 2026-10-29 | Midlands Cold Chain, Inc. v. Sandhill Produce, LLC | 3:26-cv-00492 | Plaintiff's corporate representative | Barnwell Trask LLP | F. Kealoha |   |   | 2026-11-11 | Delivered |   |
| 26-0264 | 2026-10-29 | Millwood Partners, LP v. Forest Acres Development Co. | 2025-CP-40-05526 | Claims adjuster | Laurel Street Law Group | A. Little | J. Hall |   | 2026-11-10 | Delivered |   |
| 26-0265 | 2026-10-30 | Sumter Textile Finishing Co. v. Pinewood Dye Works, Inc. | 3:25-cv-04415 | Operations manager | Barnwell Trask LLP | F. Kealoha | J. Hall | B. Munoz | 2026-11-09 | Delivered |   |
| 26-0266 | 2026-11-02 | Claimant v. Cayce Foundry &amp; Machine, Employer | WCC 2511846 | Operations manager | Harbison &amp; Pugh, P.A. | F. Kealoha | F. Sandoval |   | 2026-11-20 | Delivered |   |
| 26-0267 | 2026-11-03 | Palmetto Crane Rental, Inc. v. Bluff Road Steel Erectors | 3:26-cv-01105 | Engineering expert | Ashby Trapp LLP | C. Morris | F. Sandoval | B. Munoz | 2026-11-20 | Delivered |   |
| 26-0268 | 2026-11-04 | Elmwood Title Agency, LLC v. Five Points Realty, Inc. | 2026-CP-40-02008 | Treating physician | Laurel Street Law Group | C. Morris | F. Sandoval |   | 2026-11-20 | Delivered |   |
| 26-0269 | 2026-11-05 | Blythewood Equine Center, LLC v. Carolina Feed &amp; Seed | 2026-CP-40-01172 | Former bookkeeper | Dutch Fork Legal, LLC | A. Little |   |   | 2026-11-20 | Delivered |   |
| 26-0270 | 2026-11-06 | Newberry Opera Cafe, LLC v. Main Street Holdings, LP | 2026-CP-36-00127 | Dispatcher | Dutch Fork Legal, LLC | C. Morris | F. Sandoval | B. Munoz | 2026-11-20 | Delivered |   |
| 26-0271 | 2026-11-09 | Congaree Freight Lines, Inc. v. Lexington Cold Storage, LLC | 2025-CP-32-03117 | Treating physician | Harbison &amp; Pugh, P.A. | F. Kealoha |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0272 | 2026-11-09 | Claimant v. Gaston Poultry Processors, Employer | WCC 2514072 | Plaintiff's corporate representative | Harbison &amp; Pugh, P.A. | A. Little | J. Hall |   | 2026-11-20 | Delivered |   |
| 26-0273 | 2026-11-10 | Orangeburg Hospitality Group v. Regent Sign Co. | 5:26-cv-00837 | Safety director | Barnwell Trask LLP | A. Little |   |   | 2026-11-23 | Delivered |   |
| 26-0274 | 2026-11-12 | Wateree Resin Supply Co. (subpoena) | 3:26-cv-01847 | Wateree Resin records custodian / technical director | Rutledge Gist LLP | A. Little | F. Sandoval | B. Munoz | 2026-11-24 | Delivered | CONFIDENTIAL |
| 26-0275 | 2026-11-11 | Lake Murray Marina Corp. v. Dreher Docks &amp; Piers, LLC | 2025-CP-36-00341 | Former bookkeeper | Ashby Trapp LLP | A. Little | F. Sandoval |   | 2026-11-25 | Delivered |   |
| 26-0276 | 2026-11-12 | Pee Dee Grain Cooperative v. Marlboro Elevator Co. | 4:25-cv-02761 | Defendant's corporate representative | Ashby Trapp LLP | F. Kealoha |   |   | 2026-11-30 | Delivered |   |
| 26-0277 | 2026-11-13 | Richland Surgical Associates, P.A. v. Medcor Billing Services | 2026-CP-40-03391 | Dispatcher | Barnwell Trask LLP | A. Little | F. Sandoval |   | 2026-11-25 | Delivered |   |
| 26-0278 | 2026-11-16 | Twelve Mile Roofing, LLC v. Irmo Plaza Associates | 2026-CP-32-00914 | Damages expert | Laurel Street Law Group | C. Morris | F. Sandoval | B. Munoz | 2026-11-30 | Delivered |   |
| 26-0279 | 2026-11-17 | Kershaw Ambulance Service v. Wateree Motors, Inc. | 2025-CP-28-00763 | Maintenance foreman | Dutch Fork Legal, LLC | F. Kealoha |   | B. Munoz | 2026-12-01 | Delivered |   |
| 26-0280 | 2026-11-18 | Santee Regional Water District v. Wando Pump Service, Inc. | 5:25-cv-03308 | Treating physician | Ashby Trapp LLP | C. Morris | J. Hall |   | 2026-12-01 | Delivered |   |
| 26-0281 | 2026-11-18 | Elmwood Title Agency, LLC v. Five Points Realty, Inc. | 2026-CP-40-02008 | Former bookkeeper | Laurel Street Law Group | A. Little | J. Hall | B. Munoz | 2026-11-30 | Delivered |   |
| 26-0282 | 2026-11-19 | Blythewood Equine Center, LLC v. Carolina Feed &amp; Seed | 2026-CP-40-01172 | Accounts manager | Dutch Fork Legal, LLC | C. Morris | J. Hall | B. Munoz | 2026-12-03 | Delivered |   |
| 26-0283 | 2026-11-20 | Claimant v. Gaston Poultry Processors, Employer | WCC 2514072 | Field supervisor | Harbison &amp; Pugh, P.A. | A. Little |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0284 | 2026-11-23 | Sumter Textile Finishing Co. v. Pinewood Dye Works, Inc. | 3:25-cv-04415 | Claims adjuster | Barnwell Trask LLP | F. Kealoha | F. Sandoval | B. Munoz | 2026-12-07 | Delivered |   |
| 26-0285 | 2026-11-24 | Palmetto Crane Rental, Inc. v. Bluff Road Steel Erectors | 3:26-cv-01105 | Claims adjuster | Ashby Trapp LLP | F. Kealoha |   |   | 2026-12-04 | Delivered |   |
| 26-0286 | 2026-11-25 | Richland Surgical Associates, P.A. v. Medcor Billing Services | 2026-CP-40-03391 | Engineering expert | Barnwell Trask LLP | F. Kealoha | J. Hall |   | 2026-12-07 | Delivered |   |
| 26-0287 | 2026-11-30 | Congaree Freight Lines, Inc. v. Lexington Cold Storage, LLC | 2025-CP-32-03117 | Damages expert | Harbison &amp; Pugh, P.A. | C. Morris | F. Sandoval | B. Munoz |   | In production |   |
| 26-0288 | 2026-12-01 | Santee Regional Water District v. Wando Pump Service, Inc. | 5:25-cv-03308 | Engineering expert | Ashby Trapp LLP | A. Little | F. Sandoval |   |   | In production |   |
| 26-0289 | 2026-12-01 | Midlands Cold Chain, Inc. v. Sandhill Produce, LLC | 3:26-cv-00492 | Damages expert | Barnwell Trask LLP | F. Kealoha | J. Hall |   | 2026-12-11 | Delivered |   |
| 26-0290 | 2026-12-02 | Batesburg Lumber Co. v. Ridge Rail Spur, LLC | 2026-CP-32-01440 | Defendant's corporate representative | Dutch Fork Legal, LLC | A. Little | J. Hall |   |   | In production |   |
| 26-0291 | 2026-12-03 | Twelve Mile Roofing, LLC v. Irmo Plaza Associates | 2026-CP-32-00914 | Dispatcher | Laurel Street Law Group | C. Morris |   |   |   | Cancelled | Cancelled before job date; no folder |
| 26-0292 | 2026-12-04 | Lake Murray Marina Corp. v. Dreher Docks &amp; Piers, LLC | 2025-CP-36-00341 | Damages expert | Ashby Trapp LLP | A. Little | J. Hall | B. Munoz |   | In production |   |

… (14 more rows in the original file)

**Sheet: Exhibit A log**

| Signed confidentiality acknowledgments (Exhibit A) - kept by K. Dixon |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Case no. | Case | Name | Standing with BRRV | Sent | Signed | Copy to counsel | Remarks |
| 3:24-cv-05190 | Hopkins Biofuel v. Eastover Energy | Carol Morris | Owner | 2025-03-03 | 2025-03-04 | 2025-03-05 | Case closed 4/2026; material returned 5/29/2026 |
| 3:24-cv-05190 | Hopkins Biofuel v. Eastover Energy | Folake Sandoval | Contractor | 2025-03-03 | 2025-03-10 | 2025-03-11 | Case closed 4/2026; material returned 5/29/2026 |
| 3:24-cv-05190 | Hopkins Biofuel v. Eastover Energy | Jennifer Hall | Employee | 2025-03-03 | 2025-03-03 | 2025-03-05 | Case closed 4/2026; material returned 5/29/2026 |
| 3:26-cv-01847 | Santee Polymer Works v. Edisto Coatings | Austin Little | Contractor | 2026-11-09 | 2026-11-10 | 2026-11-10 | Reporter |
| 3:26-cv-01847 | Santee Polymer Works v. Edisto Coatings | Brandon Munoz | Employee | 2026-11-09 | 2026-11-10 | 2026-11-10 | Videographer |
| 3:26-cv-01847 | Santee Polymer Works v. Edisto Coatings | Jennifer Hall | Employee | 2026-12-04 | 2026-12-07 | 2026-12-07 | Production |
| 3:26-cv-01847 | Santee Polymer Works v. Edisto Coatings | Fatima Kealoha | Employee | 2026-12-09 | 2026-12-09 |   | Signed at front desk; standby for Dec. 22. Not yet sent to counsel |
| 3:26-cv-01847 | Santee Polymer Works v. Edisto Coatings | Folake Sandoval | Contractor | 2026-12-09 |   |   | Mailed to her home 12/9; not back yet |

**Sheet: Conflict disclosures**

| Conflict disclosures 2026 - kept by K. Dixon |   |   |   |   |   |
|---|---|---|---|---|---|
| Recorded | Name | Disclosure | Case affected | Reviewed | Outcome |
| 2026-03-02 | Austin Little | Worked in dispatch at Midlands Cold Chain, Inc., 2017 to 2019. No shares, pension or family there now. | 3:26-cv-00492 | 2026-03-04 | CM: no present interest. Released, may take these jobs. |
| 2026-09-08 | Fatima Kealoha | Husband started work on 8/24/2026 as a process engineer at Edisto Coatings, LLC (Orangeburg plant). | 3:26-cv-01847 |   | Recorded by KD; with CM for review. |

## RE\_File\_server\_change\_next\_week.eml

[Open the file](inputs/RE_File_server_change_next_week.eml) · email, 4 KB

```
From: Jennifer Hall <jhall@broadriverrv.com>
To: Miguel Huang <mhuang@broadriverrv.com>
Cc: Karen Dixon <kdixon@broadriverrv.com>, Brandon Munoz <bmunoz@broadriverrv.com>, Folake Sandoval <fsandoval@broadriverrv.com>, Austin Little <alittle@broadriverrv.com>, Fatima Kealoha <fkealoha@broadriverrv.com>
Date: Fri, 11 Dec 2026 16:52:10 -0500
Subject: RE: File server change next week - what do you need to keep working?

Miguel,

From production:

1. I took care of 26-0298 and 26-0299 myself on Wednesday afternoon, about
   4:40. Right-click, Properties, Security. Only Austin, Brandon, Folake and I
   are on those now, so I think those two are finished.

2. Folake has to be in Vol. II over the weekend and through next week. She did
   Vol. I and nobody else can scope Austin's notes at that speed. It is due to
   Ms. Ford's office on Monday the 21st. I know her Exhibit A is still in the
   mail.

3. Please do not change how I move files. Reporters leave things in Intake and
   I drag them into the job. When a draft is certified I drag the Word file and
   the ASCII from Draft into Final, then save the PDF straight into Final. I do
   it all in Explorer on S: and it is a dozen times a week.

4. December 22: Austin is away that whole week, so I have put Fatima down for
   Vol. III. Carol is free that day but I would rather not ask her.

5. If it is simpler to leave things as they are and tick Deny for Freelance on
   the sensitive ones, that is fine with me.

Jennifer

-----Original Message-----
From: Folake Sandoval
Sent: Friday, December 11, 2026 3:44 PM
To: Miguel Huang
Cc: Jennifer Hall; Karen Dixon; Brandon Munoz; Austin Little; Fatima Kealoha
Subject: RE: File server change next week - what do you need to keep working?

Hello Miguel,

I open the drafts in Word directly from the server, with Track Changes on, and
save as I go. I do not copy them down because the VPN is slow. When I tried
working from a local copy in the summer we ended up with two versions.

Folake

-----Original Message-----
From: Brandon Munoz
Sent: Friday, December 11, 2026 2:20 PM
To: Miguel Huang
Cc: Jennifer Hall; Karen Dixon; Folake Sandoval; Austin Little; Fatima Kealoha
Subject: RE: File server change next week - what do you need to keep working?

Please leave my sign-in on the server itself working. I remote onto FS01 most
evenings and run the batch encoder there. It runs as me, it is a portable
program, and all it touches is E:\Media\2026. Going through the network from my
desk takes four times as long.

Brandon

-----Original Message-----
From: Karen Dixon
Sent: Friday, December 11, 2026 11:05 AM
To: Miguel Huang
Cc: Jennifer Hall; Brandon Munoz; Folake Sandoval; Austin Little; Fatima Kealoha
Subject: RE: File server change next week - what do you need to keep working?

I invoice from the page counts, so I open the certified PDFs in Final on Friday
mornings. That includes the Santee jobs; Vol. I goes out on this week's run.
The job sheet gives me the rest. I do not need anything else under Jobs.

Karen

-----Original Message-----
From: Miguel Huang
Sent: Friday, December 11, 2026 9:10 AM
To: Jennifer Hall; Karen Dixon; Brandon Munoz; Folake Sandoval; Austin Little; Fatima Kealoha
Subject: File server change next week - what do you need to keep working?

All,

The new access standard will be applied to the file server next week, after
hours. Please reply with anything you do on S: or V: that has to keep working
the next morning.

Miguel Huang
Network Support
Broad River Reporting & Video, LLC
```

## Rutledge\_Gist\_letter\_2026-12-11.pdf

[Open the file](inputs/Rutledge_Gist_letter_2026-12-11.pdf) · PDF, 4 KB

```
RG 2026-0388   Page 1
RUTLEDGE GIST LLP
Attorneys at Law  |  1418 Washington Street, Suite 600, Columbia, South Carolina 29201  |  (803) 555-0148
December 11, 2026
By email
Ms. Carol Morris
Broad River Reporting & Video, LLC
2207 Devine Street, Suite B
Columbia, South Carolina 29205
Re:  Santee Polymer Works, Inc. v. Edisto Coatings, LLC, C/A No. 3:26-cv-01847
Custody of Attorneys' Eyes Only material. Our file 2026-0388
Dear Ms. Morris:
This firm represents Santee Polymer Works, Inc. Your firm has recorded and is transcribing
testimony that discloses our client's unreleased formulations. The defendant is our client's direct
competitor. I write about how that testimony is held at your office.
The following is designated Attorneys' Eyes Only under the Confidentiality Order entered September
14, 2026: (a) the deposition of Wateree Resin Supply Co. taken November 12, 2026, which we
re-designated by notice to all recipients on November 30; (b) both days of the deposition of our
client's director of formulation, December 8 and 9; and (c) the continuation of that deposition set for
December 22. The designation covers the transcript in every state of completion, stenographic notes,
audio, video and exhibits. The October 14 and June 17 depositions remain designated Confidential.
Please do the following.
1.  Restrict access to the material to the persons the Order permits.
2.  Deliver the transcripts to us by encrypted drive only. They are not to be placed on your client
portal.
3.  From the date of the change, keep a record of who opens the material.
4.  Return the enclosed certification, signed by you, by 5:00 p.m. on Friday, December 18,
2026.
I will consider in writing any request under paragraph 7(e) of the Order. Such requests should reach
me before access is given, not after.
Thank you for your attention to this.
Sincerely,
Angela Ford
Angela Ford
Counsel for Plaintiff
Enclosures: Confidentiality Order; Certification of Access Controls (form)
```
