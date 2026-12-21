# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HR-EMP\_import\_workbook.xlsx

[Open the file](output/HR-EMP_import_workbook.xlsx) · Excel workbook, 30 KB

**Sheet: Settings**

| Setting | Default | Value |
|---|---|---|
| HonorClassSecurityForAdmins | No | Yes |
| UntypedCapture | Allow | Block |
| SharingLinks | Allow | Block |
| DefaultTitleMask | {DocType} - {EmployeeName} - {DocDate} | {TypeCode} - {EmployeeID} - {DocDate} |
| AuditLevel | Changes | Changes+Views |

**Sheet: SecurityClasses**

| ClassCode | ClassName | Description |
|---|---|---|
| UNCLASSIFIED | Unclassified | Reserved by Fileward. Untyped captures. |
| PERSONNEL | Personnel file | Jacket papers, reviews, corrective action, attendance points, training, work restriction and leave date notices, driver qualification papers. Three index forms share this class (F-JACKET, F-PERF, F-GENERAL) and profile filters use the difference between them. Check the Profiles sheet before adding … |
| PAYBEN | Pay, tax and benefit elections | W-4, 89-350, direct deposit, garnishments, PAFs, time corrections, elections, beneficiaries, 401(k), dependent proof. HRP-14 3.3. |
| LEAVE | Leave and accommodation | Requests, certifications, notices, releases, STD physician statements, accommodation files, doctor's excuse slips. Leave desk only. HRP-14 3.6; 29 CFR 825.500(g). |
| MEDICAL | Employee medical | Physicals, audiograms, nurse notes, vaccinations, comp provider notes and bills, company-policy drug screens, respirator questionnaires, and the DOT medical long form (DR-06). Occupational Health only. HRP-14 3.6. |
| SAFETY | Injury and exposure records | Incident reports, investigations, first reports, exposure sampling, PPE sign-offs, respirator clearance and fit test. Filed to the site where it happened and stays there. |
| DOT-TEST | DOT testing and driver history | DOT tests, MRO letters, random notices, Clearinghouse, SAP reports, and previous-employer responses (DR-07). DER and alternate DER only. HRP-14 3.6; 49 CFR 382.405, 391.53. |
| I9 | Form I-9 and E-Verify | I-9, document copies, E-Verify pages, Supplement B. Kept apart from the jacket. HRP-14 3.4. |
| SCREENING | Background screening | Authorizations, reports, adverse action letters. Screening desk only. The plants get the result slip (EM-09) in the jacket. |
| SELF-ID | Voluntary self-identification | Race and sex, veteran and disability self-identification. Reporting desk only, and never anyone who has a part in hiring. HRP-14 3.6. |
| ER-LEGAL | Investigations and charges | Complaints, statements, investigation reports, agency charges, counsel memos. Employee Relations and Legal only. HRP-14 3.5. |
| HEALTH-PLAN | Self-funded medical plan | Claim appeals, stop-loss notices, plan authorizations. The plan administrator of record and her backup only. HRP-14 3.6; 45 CFR 164.504(f). |

**Sheet: DocTypes**

| TypeCode | DocType | ClassCode | FormCode | RetentionCode | TitleMask |
|---|---|---|---|---|---|
| EM-01 | Employment application | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-02 | Offer letter | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-03 | Handbook acknowledgment | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-04 | Job description acknowledgment | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-05 | Transfer / shift change letter | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-06 | Resignation letter | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-07 | Separation notice | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-08 | Exit interview form | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-09 | Screening result slip | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-10 | Tuition assistance agreement | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| EM-11 | Equipment and locker receipt | PERSONNEL | F-JACKET | R-PERS7 | {DocType} - {EmployeeName} - {DocDate} |
| PF-01 | Performance evaluation | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| PF-02 | Performance improvement plan | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| PF-03 | Corrective action form | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| PF-04 | Attendance point notice | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| PF-05 | Commendation / safety recognition | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| TR-01 | Job-skill and equipment certificate | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| TR-02 | Food safety / GMP training sign-off | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| AT-01 | Doctor's excuse slip | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| AT-02 | Work restriction notice | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| AT-03 | Leave dates notice | PERSONNEL | F-PERF | R-PERF4 | {DocType} - {EmployeeName} - {DocDate} |
| LV-01 | Leave of absence request | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-02 | Certification of health care provider, employee's condition | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-03 | Certification of health care provider, family member | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-04 | Eligibility and rights notice | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-05 | Designation notice | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-06 | Certification deficiency letter | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-07 | Return-to-work / fitness-for-duty release | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| LV-08 | Short-term disability physician statement | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| AC-01 | Accommodation request | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| AC-02 | Accommodation provider questionnaire | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| AC-03 | Accommodation meeting notes and decision | LEAVE | F-LEAVE | R-LEAVE4 | {TypeCode} - {EmployeeID} - {LeaveCaseNo} |
| MD-01 | Post-offer physical | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| MD-02 | Audiogram | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| MD-03 | Nurse station visit note | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| MD-04 | Hepatitis B / flu vaccination record | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| MD-05 | Workers' comp provider notes and bills | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| MD-06 | Company-policy drug screen result | MEDICAL | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| RS-01 | Respirator questionnaire | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| RS-02 | Respirator clearance and fit-test record | SAFETY | F-SAFETY | R-EXP30 | {DocType} - {EmployeeName} - {DocDate} |
| SF-01 | Injury and illness incident report | SAFETY | F-SAFETY | R-OSHA5 | {DocType} - {EmployeeName} - {DocDate} |
| SF-02 | Supervisor accident investigation | SAFETY | F-SAFETY | R-OSHA5 | {DocType} - {EmployeeName} - {DocDate} |
| SF-03 | First report of injury, workers' comp | SAFETY | F-SAFETY | R-OSHA5 | {DocType} - {EmployeeName} - {DocDate} |
| SF-04 | Personal exposure sampling result | SAFETY | F-SAFETY | R-EXP30 | {DocType} - {EmployeeName} - {DocDate} |
| SF-05 | PPE assessment sign-off | SAFETY | F-SAFETY | R-OSHA5 | {DocType} - {EmployeeName} - {DocDate} |
| DR-01 | Driver application | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - {DocDate} |
| DR-02 | Motor vehicle record | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - {DocDate} |
| DR-03 | Annual review of driving record | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - {DocDate} |
| DR-04 | Road test certificate / CDL copy | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - expires {ExpiresOn} |
| DR-05 | Medical examiner's certificate | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - expires {ExpiresOn} |
| DR-06 | Medical examination report | MEDICAL | F-GENERAL | R-MED30 | {TypeCode} - {EmployeeID} - {DocDate} |
| DR-07 | Previous-employer safety performance response | DOT-TEST | F-GENERAL | R-DQ3 | {TypeCode} - {EmployeeID} - {DocDate} |
| DR-08 | Entry-level driver training certificate | PERSONNEL | F-GENERAL | R-DQ3 | {DocType} - {EmployeeName} - {DocDate} |
| DA-01 | DOT test result and custody form | DOT-TEST | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| DA-02 | MRO verification letter | DOT-TEST | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| DA-03 | Random selection notice | DOT-TEST | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| DA-04 | Clearinghouse query and consent | DOT-TEST | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| DA-05 | SAP report and return-to-duty plan | DOT-TEST | F-GENERAL | R-DA5 | {TypeCode} - {EmployeeID} - {DocDate} |
| IN-01 | Form I-9 | I9 | F-GENERAL | R-I9 | {TypeCode} - {EmployeeID} - {DocDate} |

… (28 more rows in the original file)

**Sheet: Profiles**

| ProfileCode | ProfileName | Filter | Purpose |
|---|---|---|---|
| RECORDS | HR Services records desk | EmployeeID &lt;&gt; @me.EmployeeID | Whole personnel file, all sites; adds, corrects, and is the only profile that deletes. Reads and prints pay and benefit records for unemployment responses. HRP-14 3.1 to 3.3. |
| PLANT-HR | Plant HR managers and generalists | Site IN @me.SupportSites AND EmployeeID &lt;&gt; @me.EmployeeID | Personnel file for the sites each person supports. Puts in PAFs, time corrections, leave and medical paper that comes to the window but cannot look at them afterwards. HRP-14 3.1, 3.2. |
| INTAKE | HR window clerks and shared scanners | EmployeeID &lt;&gt; @me.EmployeeID | Puts documents in. Sees nothing afterwards, including what it just scanned. HRP-14 5. The filter only matters if someone adds a viewing right later. |
| TALENT | Talent Acquisition | EmployeeID &lt;&gt; @me.EmployeeID AND CapturedBy &lt;&gt; 'none' | Jacket papers only, all sites. CapturedBy is on F-JACKET and not on F-PERF or F-GENERAL, so reviews, corrective action, notices and driver papers fail the filter. Do not add CapturedBy to those forms. HRP-14 3.1. |
| HR-VP | Vice President, Human Resources | EmployeeID &lt;&gt; @me.EmployeeID | Read-only personnel file, all sites, for salaried hiring, discipline and termination decisions. HRP-14 does not name this job; needs a policy line or a section 6 exception before go-live. |
| SUPERVISOR | Direct supervisors | SupervisorID = @me.EmployeeID AND EmployeeID &lt;&gt; @me.EmployeeID | Reviews, corrective action, attendance, training, restriction and leave date notices for current direct reports. SupervisorID is on F-PERF only in this class, so jacket and driver papers fail the filter. Do not add it to F-JACKET or F-GENERAL. HRP-14 3.2, 3.7. |
| CASE-TEAM | Employee Relations and Legal | EmployeeID &lt;&gt; @me.EmployeeID | Investigation and charge files, plus read and print on the personnel file. HRP-14 3.1, 3.2, 3.5. |
| I9-PROGRAM | I-9 verifiers, I-9 desk, Legal | Site IN @me.SupportSites AND EmployeeID &lt;&gt; @me.EmployeeID | Verifiers see the sites they support. The I-9 desk and Legal support ALL, so the same filter gives them every site. HRP-14 3.4. |
| AUDIT | Internal Audit | EmployeeID &lt;&gt; @me.EmployeeID | Read-only on I-9s and on pay, tax and benefit elections, all sites. Memberships end 12/31/2026 and are renewed against the next audit plan. HRP-14 3.3, 3.4. |
| LEAVE-DESK | Leave and accommodation desk | EmployeeID &lt;&gt; @me.EmployeeID | Leave, accommodation and doctor's slips, all sites, so the three can cover each other. Files AT-02 and AT-03. Workflow queue for leave certification. No site filter on purpose. |
| LEAVE-SIGN | Leave denials and escalations | EmployeeID &lt;&gt; @me.EmployeeID | Linda OBrien, with the leave lead as stand-in. Signs denials and receives any leave task the desk has not moved in time. |
| OCC-HEALTH | Occupational Health | EmployeeID &lt;&gt; @me.EmployeeID | Medical records for all sites because the nurses float. Reads, files and corrects incident and exposure records. Files restriction notices (AT-02). No site filter on purpose. |
| SAFETY-TEAM | Safety managers, director, hygienist | Site IN @me.SupportSites AND EmployeeID &lt;&gt; @me.EmployeeID AND EventDate &lt;&gt; '1900-01-01' | Injury and exposure records for the sites supported. In PERSONNEL, sees only AT-02 notices that carry an injury date: EventDate is on F-PERF for AT-02 alone, and is not on F-JACKET or F-GENERAL. A blank date fails the filter. |
| FLEET-FILES | Driver qualification files | Site IN @me.SupportSites AND EmployeeID &lt;&gt; @me.EmployeeID AND CapturedOn &lt;&gt; '1900-01-01' | Fleet manager, coordinator, recruiter. Driver qualification papers only: CapturedOn is on F-GENERAL and not on F-JACKET or F-PERF, so jackets and reviews fail the filter. Do not add CapturedOn to those forms. Can send a DR-06 to MEDICAL but not open it. |
| DISPATCH | Dispatch and terminal supervisors | Site IN @me.SupportSites AND EmployeeID &lt;&gt; @me.EmployeeID AND CapturedOn &lt;&gt; '1900-01-01' | Browse only. Sees that a medical card, CDL or other driver paper is on file and when it expires. Opens nothing. Same filter as FLEET-FILES. |
| DOT-DER | DER and alternate DER | EmployeeID &lt;&gt; @me.EmployeeID | DOT testing records and previous-employer responses. No site filter, so test history stays with the DER if a driver moves to a plant. 49 CFR 382.405, 391.53. |
| PAYBEN-TEAM | Payroll, Benefits and Compensation | EmployeeID &lt;&gt; @me.EmployeeID | One profile for the department, as the manager asked. Does not include the medical plan files. HRP-14 3.3. |
| PLAN-APPEALS | Medical plan administrator and backup | EmployeeID &lt;&gt; @me.EmployeeID | Self-funded medical plan appeals, stop-loss notices and releases. Two people. HRP-14 3.6. |
| SCREEN-DESK | Background screening desk | EmployeeID &lt;&gt; @me.EmployeeID | Background reports and letters. Files the clear / not clear slip (EM-09) to the jacket. |
| SELFID-DESK | Workforce reporting desk | EmployeeID &lt;&gt; @me.EmployeeID | Self-identification pages. Kept away from anyone who screens or hires. |

**Sheet: Grants**

| ProfileCode | ClassCode | Effect | Rights |
|---|---|---|---|
| RECORDS | PERSONNEL | Grant | BVPAID |
| RECORDS | PAYBEN | Grant | BVP |
| RECORDS | UNCLASSIFIED | Grant | NONE |
| PLANT-HR | PERSONNEL | Grant | BVPAI |
| PLANT-HR | PAYBEN | Grant | A |
| PLANT-HR | LEAVE | Grant | A |
| PLANT-HR | MEDICAL | Grant | A |
| PLANT-HR | UNCLASSIFIED | Grant | NONE |
| INTAKE | PERSONNEL | Grant | A |
| INTAKE | PAYBEN | Grant | A |
| INTAKE | LEAVE | Grant | A |
| INTAKE | MEDICAL | Grant | A |
| INTAKE | UNCLASSIFIED | Grant | NONE |
| TALENT | PERSONNEL | Grant | BVPA |
| TALENT | UNCLASSIFIED | Grant | NONE |
| HR-VP | PERSONNEL | Grant | BV |
| SUPERVISOR | PERSONNEL | Grant | BV |
| CASE-TEAM | ER-LEGAL | Grant | BVPAI |
| CASE-TEAM | PERSONNEL | Grant | BVP |
| CASE-TEAM | UNCLASSIFIED | Grant | NONE |
| I9-PROGRAM | I9 | Grant | BVPAI |
| I9-PROGRAM | UNCLASSIFIED | Grant | NONE |
| AUDIT | PAYBEN | Grant | BV |
| AUDIT | I9 | Grant | BV |
| LEAVE-DESK | LEAVE | Grant | BVPAI |
| LEAVE-DESK | PERSONNEL | Grant | A |
| LEAVE-DESK | UNCLASSIFIED | Grant | NONE |
| LEAVE-SIGN | LEAVE | Grant | BVPAI |
| LEAVE-SIGN | UNCLASSIFIED | Grant | NONE |
| OCC-HEALTH | MEDICAL | Grant | BVPAI |
| OCC-HEALTH | SAFETY | Grant | BVPAI |
| OCC-HEALTH | PERSONNEL | Grant | A |
| OCC-HEALTH | UNCLASSIFIED | Grant | NONE |
| SAFETY-TEAM | SAFETY | Grant | BVPAI |
| SAFETY-TEAM | PERSONNEL | Grant | BV |
| SAFETY-TEAM | UNCLASSIFIED | Grant | NONE |
| FLEET-FILES | PERSONNEL | Grant | BVPAI |
| FLEET-FILES | MEDICAL | Grant | A |
| FLEET-FILES | UNCLASSIFIED | Grant | NONE |
| DISPATCH | PERSONNEL | Grant | B |
| DOT-DER | DOT-TEST | Grant | BVPAI |
| DOT-DER | UNCLASSIFIED | Grant | NONE |
| PAYBEN-TEAM | PAYBEN | Grant | BVPAI |
| PAYBEN-TEAM | UNCLASSIFIED | Grant | NONE |
| PLAN-APPEALS | HEALTH-PLAN | Grant | BVPAI |
| PLAN-APPEALS | UNCLASSIFIED | Grant | NONE |
| SCREEN-DESK | SCREENING | Grant | BVPAI |
| SCREEN-DESK | PERSONNEL | Grant | A |
| SCREEN-DESK | UNCLASSIFIED | Grant | NONE |
| SELFID-DESK | SELF-ID | Grant | BVPAI |
| SELFID-DESK | UNCLASSIFIED | Grant | NONE |

**Sheet: Members**

| ProfileCode | MemberType | Member | Action | Expires |
|---|---|---|---|---|
| RECORDS | Login | srf10164 | Include |   |
| RECORDS | Login | srf10388 | Include |   |
| RECORDS | Login | srf11207 | Include |   |
| RECORDS | Login | srf12045 | Include |   |
| PLANT-HR | Login | srf10347 | Include |   |
| PLANT-HR | Login | srf10421 | Include |   |
| PLANT-HR | Login | srf10668 | Include |   |
| PLANT-HR | Login | srf10885 | Include |   |
| PLANT-HR | Login | srf11093 | Include |   |
| PLANT-HR | Login | srf11301 | Include |   |
| PLANT-HR | Login | srf11512 | Include |   |
| PLANT-HR | Login | srf11822 | Include |   |
| PLANT-HR | Login | srf11966 | Include |   |
| INTAKE | Login | srf11739 | Include |   |
| INTAKE | Login | srf12174 | Include |   |
| INTAKE | Login | srf12251 | Include |   |
| INTAKE | Login | srf90044 | Include | 2026-04-17 |
| INTAKE | Login | hrscan-flt | Include |   |
| INTAKE | Login | hrscan-jax | Include |   |
| INTAKE | Login | hrscan-men | Include |   |
| INTAKE | Login | hrscan-pre | Include |   |
| INTAKE | Login | hrscan-ral | Include |   |
| TALENT | Login | srf10702 | Include |   |
| TALENT | Login | srf11918 | Include |   |
| TALENT | Login | srf12206 | Include |   |
| HR-VP | Login | srf10011 | Include |   |
| SUPERVISOR | Group | SUPV\_ALL | Include |   |
| SUPERVISOR | Login | srf10668 | Exclude |   |
| CASE-TEAM | Login | srf10058 | Include |   |
| CASE-TEAM | Login | srf10455 | Include |   |
| CASE-TEAM | Login | srf11342 | Include |   |
| CASE-TEAM | Login | srf11591 | Include |   |
| CASE-TEAM | Login | srf11871 | Include |   |
| I9-PROGRAM | Login | srf10058 | Include |   |
| I9-PROGRAM | Login | srf10347 | Include |   |
| I9-PROGRAM | Login | srf10668 | Include |   |
| I9-PROGRAM | Login | srf10885 | Include |   |
| I9-PROGRAM | Login | srf11093 | Include |   |
| I9-PROGRAM | Login | srf11126 | Include |   |
| I9-PROGRAM | Login | srf11301 | Include |   |
| I9-PROGRAM | Login | srf11512 | Include |   |
| I9-PROGRAM | Login | srf11591 | Include |   |
| AUDIT | Login | srf10190 | Include | 2026-12-31 |
| AUDIT | Login | srf11460 | Include | 2026-12-31 |
| LEAVE-DESK | Login | srf10590 | Include |   |
| LEAVE-DESK | Login | srf11633 | Include |   |
| LEAVE-DESK | Login | srf11790 | Include |   |
| LEAVE-SIGN | Login | srf10164 | Include |   |
| LEAVE-SIGN | Login | srf10590 | Include |   |
| OCC-HEALTH | Login | srf10240 | Include |   |
| OCC-HEALTH | Login | srf10761 | Include |   |
| OCC-HEALTH | Login | srf11157 | Include |   |
| OCC-HEALTH | Login | srf11245 | Include |   |
| OCC-HEALTH | Login | srf11688 | Include |   |
| OCC-HEALTH | Login | srf90031 | Include | 2026-05-29 |
| SAFETY-TEAM | Login | srf10075 | Include |   |
| SAFETY-TEAM | Login | srf10517 | Include |   |
| SAFETY-TEAM | Login | srf10668 | Include |   |
| SAFETY-TEAM | Login | srf10933 | Include |   |

… (20 more rows in the original file)

**Sheet: FormFields**

| FormCode | Order | FieldName | Label | Source | Refresh | Required | HelpText |
|---|---|---|---|---|---|---|---|
| F-JACKET | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-JACKET | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-JACKET | 3 | Site | Current site | HRIS | Nightly | Y | Follows the person. The day after a transfer the document belongs to the new site. |
| F-JACKET | 4 | JobTitle | Job title | HRIS | Nightly | N | Fills in by itself. |
| F-JACKET | 5 | HireDate | Hire date | HRIS | Nightly | N | Fills in by itself. |
| F-JACKET | 6 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-JACKET | 7 | SeparationDate | Last day worked | HRIS | Nightly | N | Blank while employed. Fills in from the HRIS and starts the retention clock. |
| F-JACKET | 8 | CapturedBy | Scanned by | System |   | N | Written by Fileward. The TALENT filter depends on this field being on this form only. |
| F-PERF | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-PERF | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-PERF | 3 | Site | Current site | HRIS | Nightly | Y | Follows the person. The day after a transfer the document belongs to the new site. |
| F-PERF | 4 | SupervisorID | Current supervisor | HRIS | Nightly | N | Fills in from the HRIS. This is what lets the supervisor see the document. |
| F-PERF | 5 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-PERF | 6 | EventDate | Injury date (AT-02 only) | Manual |   | N | Only on a work restriction notice (AT-02) that comes from a work injury. It opens the notice to the plant safety manager. Leave blank on every other document. |
| F-PERF | 7 | ExpiresOn | Good until / limits end | Manual |   | N | Certificate expiration, or the end date on a restriction notice. |
| F-PERF | 8 | ExpectedOut | First day out (AT-03 only) | Manual |   | N | Leave dates notice only. Never key a reason. |
| F-PERF | 9 | ExpectedBack | Expected back (AT-03 only) | Manual |   | N | Leave dates notice only. |
| F-PERF | 10 | SeparationDate | Last day worked | HRIS | Nightly | N | Blank while employed. Fills in from the HRIS and starts the retention clock. |
| F-SAFETY | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-SAFETY | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-SAFETY | 3 | Site | Site where it happened | HRIS | OnCapture | Y | Set once at filing and does not follow a transfer. If the person was working at, or has since moved to, another site, correct this to the plant where it happened. |
| F-SAFETY | 4 | JobTitle | Job at the time | HRIS | OnCapture | N | Set once at filing. |
| F-SAFETY | 5 | EventDate | Injury, sample or test date | Manual |   | Y | Date of the injury or incident. For sampling, PPE sign-offs and fit tests, the date it was done. |
| F-SAFETY | 6 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-SAFETY | 7 | CaseNo | Log or claim number | Manual |   | N | OSHA log or comp claim number, if there is one. |
| F-LEAVE | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-LEAVE | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-LEAVE | 3 | Site | Current site | HRIS | Nightly | Y | Follows the person. The day after a transfer the document belongs to the new site. |
| F-LEAVE | 4 | SupervisorID | Current supervisor | HRIS | Nightly | N | Fills in from the HRIS. Keeps the supervisor out of the review and addresses the dates notice. |
| F-LEAVE | 5 | LeaveCaseNo | Leave case number | Manual |   | N | LV-yyyy-nnnn, printed on the certification we sent. Always key it on LV-02 and LV-03 when it is there. Leave blank on a new request or a doctor's slip. |
| F-LEAVE | 6 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-LEAVE | 7 | DateReceived | Date stamped in | Manual |   | Y | The window date stamp, not the scan date. The FMLA clocks run from this date. |
| F-LEAVE | 8 | NoticeSentDate | Date our letter went out | Manual |   | N | Leave desk only. The employee's due date counts from this. |
| F-LEAVE | 9 | CaseClosedDate | Case closed | System |   | N | Written when the workflow closes the case. Key it by hand on anything outside the workflow: on a doctor's slip with no case (AT-01), key the date stamped in. Blank means it is never disposed of. |
| F-LEAVE | 10 | CapturedOn | Scanned on | System |   | N | Written by Fileward. The gap from the date stamp shows late scanning. |
| F-CASE | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-CASE | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-CASE | 3 | Site | Current site | HRIS | Nightly | Y | Follows the person. The day after a transfer the document belongs to the new site. |
| F-CASE | 4 | CaseNo | Case, charge or appeal number | Manual |   | Y | Number only. No names or descriptions. |
| F-CASE | 5 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-CASE | 6 | DateReceived | Date received | Manual |   | N | Date it reached us, for charges and appeals. |
| F-CASE | 7 | CaseClosedDate | Case closed | System |   | N | Key this on every document when the case closes. No workflow does it. Blank means it is never disposed of. |
| F-GENERAL | 1 | EmployeeID | Employee number | HRIS | OnCapture | Y | From the badge or the form. Everything else about the person fills in from this number. |
| F-GENERAL | 2 | EmployeeName | Employee name | HRIS | Nightly | Y | Fills in by itself. Check it matches the paper before you release. |
| F-GENERAL | 3 | Site | Current site | HRIS | Nightly | Y | Follows the person. The day after a transfer the document belongs to the new site. |
| F-GENERAL | 4 | DocDate | Date on document | Manual |   | Y | Signature or print date on the document itself, not today's date. |
| F-GENERAL | 5 | HireDate | Hire date | HRIS | Nightly | N | Fills in by itself. Needed for I-9 retention. |
| F-GENERAL | 6 | SeparationDate | Last day worked | HRIS | Nightly | N | Blank while employed. Fills in from the HRIS and starts the retention clock. |
| F-GENERAL | 7 | ExpiresOn | Expires on | Manual |   | N | Always key it on DR-04 and DR-05; dispatch relies on it. Also on I-9 documents that expire. |
| F-GENERAL | 8 | CaseNo | Claim or order number | Manual |   | N | Comp claim or court order number, if there is one. Nothing else. |
| F-GENERAL | 9 | CapturedOn | Scanned on | System |   | N | Written by Fileward. The FLEET-FILES and DISPATCH filters depend on this field being on this form and not on F-JACKET or F-PERF. |

**Sheet: WorkflowSteps**

| StepID | StepType | StepName | AssignTo | ClassSecurity | Exclude | Delegation | TimerDays | TimerCalendar | TimerFrom | OnTimeout | Fallback | WaitForOrGenType | Prompts | Instructions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | TASK | Open the case and check eligibility | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 3 | CORP | field:DateReceived | escalate:profile:LEAVE-SIGN | LEAVE-DESK | LV-01 | LeaveCaseNo, LeaveType, ExpectedOut, ExpectedBack, Notes | Assign the next LV number. Check 12 months of service, 1,250 hours in the 12 months before leave starts, and leave left in the year. Notes: the reason if not eligible; never a diagnosis. Search the employee number for a certification handed in with the request and key the same LV number on it. If … |
| 20 | GENERATE | Build eligibility and rights notice |   | Enforce |   |   |   |   |   |   |   | LV-04 |   | WH-381. Shows eligible, or not eligible with the reason, and the LV number. States the certification due date: 15 calendar days after the notice goes out. |
| 30 | TASK | Send eligibility and rights notice | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 3 | CORP | field:DateReceived | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | NoticeSentDate | Send the notice to the employee. If a certification is needed, enclose WH-380-E or WH-380-F with the employee name and LV number already printed on it, and a separator sheet. Key the date it goes out; the 15 days count from that. If it is not out by the end of day three after the date stamp, this … |
| 40 | WAIT | Wait for certification, 15 calendar days |   | Enforce |   |   | 15 | 24X7 | field:NoticeSentDate | goto:90 |   | LV-02,LV-03 |   | The least the FMLA allows (29 CFR 825.305(b)). Running out is not a denial; it sends the case to a person at step 90. |
| 50 | TASK | Review certification | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 3 | CORP | field:DateReceived | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | LeaveType, ExpectedOut, ExpectedBack, Notes | The designation is due five business days after the date stamp on a complete certification, not after the review. Confirm dates and leave type. If anything is missing or vague, say exactly what in Notes; it prints on the letter. If it has been corrected once and is still short, choose DOES NOT … |
| 60 | GENERATE | Build deficiency letter |   | Enforce |   |   |   |   |   |   |   | LV-06 |   | States in writing what is missing or not returned, from Notes, and the new due date: at least seven calendar days after the letter goes out. |
| 70 | TASK | Send deficiency letter | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 1 | CORP | StepEntry | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | NoticeSentDate | Send the letter. A phone call is a courtesy and does not replace it. Enclose a fresh form with the LV number on it. Key the date it goes out; the seven days count from that. |
| 80 | WAIT | Wait for corrected certification, 7 calendar days |   | Enforce |   |   | 7 | 24X7 | field:NoticeSentDate | goto:90 |   | LV-02,LV-03 |   | 29 CFR 825.305(c). Running out sends the case to a person at step 90. |
| 90 | TASK | Certification follow-up | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 2 | CORP | StepEntry | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | Notes | First search the employee number for a certification filed without its LV number, and call the window in case paper is waiting. If it is there, key the LV number and choose CERTIFICATION FOUND. If the employee has been trying in good faith, give more time in writing; say what is still needed in … |
| 100 | TASK | Approve or return a denial | profile:LEAVE-SIGN | Enforce | Subject | SameProfile | 1 | CORP | StepEntry | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | Notes | Linda OBrien signs. The leave lead signs only when Linda is out, and not on a case the lead worked. Check that the dates and the letter were right before signing. NOT ELIGIBLE sends the eligibility notice (LV-04) with the reason. LEAVE NOT APPROVED sends a designation notice (LV-05) marked not … |
| 110 | GENERATE | Build designation notice |   | Enforce |   |   |   |   |   |   |   | LV-05 |   | WH-382. Approved, or not approved with the reason from Notes. Shows the amount of leave counted, if known. |
| 120 | TASK | Send designation notice | profile:LEAVE-DESK | Enforce | Subject+Manager | SameProfile | 3 | CORP | field:DateReceived | escalate:profile:LEAVE-SIGN | LEAVE-DESK |   | NoticeSentDate | Check that the notice is marked approved or not approved to match the decision. Send it to the employee and key the date it goes out. Due five business days after the date stamp on the complete certification, or on the request where none was needed. Nothing from the case goes to the superintendent. … |
| 130 | GENERATE | Build leave dates notice |   | Enforce |   |   |   |   |   |   |   | AT-03 |   | First day out, expected back, continuous or intermittent. Files to PERSONNEL, where the direct supervisor and plant HR can open it. |
| 140 | NOTIFY | Tell the supervisor the dates are ready | field:SupervisorID | Enforce | Subject | Off |   |   |   |   | LEAVE-DESK |   |   | Link to the AT-03 only. No attachment, and nothing about the leave case. |
| 900 | END | Case closed |   |   |   |   |   |   |   |   |   |   |   | Writes the closed date on every document in the case and starts the four-year clock. Anything that comes in later, such as LV-07, needs the closed date keyed. |

**Sheet: WorkflowExits**

| StepID | ExitLabel | NextStep |
|---|---|---|
| 10 | ELIGIBLE | 20 |
| 10 | NOT ELIGIBLE | 100 |
| 10 | LEAVE USED UP | 100 |
| 10 | WITHDRAWN OR DUPLICATE | 900 |
| 20 | NEXT | 30 |
| 30 | CERTIFICATION REQUESTED | 40 |
| 30 | CERTIFICATION ALREADY IN | 50 |
| 30 | NO CERTIFICATION NEEDED | 110 |
| 30 | NOT ELIGIBLE NOTICE SENT | 900 |
| 40 | RECEIVED | 50 |
| 40 | TIMEOUT | 90 |
| 50 | COMPLETE AND QUALIFIES | 110 |
| 50 | INCOMPLETE OR UNCLEAR | 60 |
| 50 | DOES NOT QUALIFY | 100 |
| 50 | WITHDRAWN | 900 |
| 60 | NEXT | 70 |
| 70 | LETTER SENT | 80 |
| 80 | RECEIVED | 50 |
| 80 | TIMEOUT | 90 |
| 90 | CERTIFICATION FOUND | 50 |
| 90 | MORE TIME, SEND LETTER | 60 |
| 90 | NOT RETURNED | 100 |
| 90 | WITHDRAWN | 900 |
| 100 | SIGNED, NOT ELIGIBLE | 20 |
| 100 | SIGNED, LEAVE NOT APPROVED | 110 |
| 100 | RETURN, RECHECK ELIGIBILITY | 10 |
| 100 | RETURN, CERTIFICATION | 90 |
| 110 | NEXT | 120 |
| 120 | APPROVED, SENT | 130 |
| 120 | NOT APPROVED, SENT | 900 |
| 130 | NEXT | 140 |
| 140 | NEXT | 900 |

**Sheet: Notifications**

| StepID | Recipient | Subject | Body | Attach | Link |
|---|---|---|---|---|---|
| 140 | field:SupervisorID | Fileward: a dates notice is ready for you | A dates notice for {EmployeeName} is in Fileward. Use the link to open it. It has the dates to staff around and nothing else. Please do not ask the employee or a clinic for medical details. Questions about the dates go to the leave desk. | N | Generated |

## HR\_cabinet\_note.docx

[Open the file](output/HR_cabinet_note.docx) · Word document, 41 KB

**To:** Carol Edwards, for Larry Marshall and Albert Ward **From:** Keoni Pruitt **Date:** March 12, 2026

The cabinet is ready to load in the test system. It follows HRP-14: access goes with the job, nobody opens their own record, and records the law keeps apart open only to the people who run that program. **Before real documents go in we need answers from Larry on items 1, 2, 3 and 5 and from Albert on items 1 and 4, all on page 2.** These are my calls from the February sessions; nobody has been promised anything.

#### Who can open what

| **Who**                         | **What they can open**                                                                                                                 |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Records desk; Linda OBrien      | Personnel file\*, all sites. Pay and benefit records, read and print only. Linda also has leave files.                                 |
| Larry Marshall                  | Personnel file, all sites, read only.                                                                                                  |
| Plant HR                        | Personnel file for the sites they support. I-9s only if they are a verifier.                                                           |
| Direct supervisors              | For their own direct reports: reviews, corrective action, attendance, training, work restriction and leave dates notices.              |
| Talent Acquisition              | Jacket papers only, all sites. No reviews or corrective action.                                                                        |
| Employee Relations; Legal       | Investigation and charge files and the personnel file, all sites. Legal also has I-9s.                                                 |
| Payroll, Benefits, Compensation | Pay, tax and election records. Medical plan appeals and stop-loss: the senior benefits administrator and her backup only.              |
| Leave desk                      | Leave, accommodation and doctor's slips, all sites.                                                                                    |
| Occupational Health             | Medical, injury and exposure records, all sites.                                                                                       |
| Safety                          | Injury and exposure records, own plant (Gregory Mendoza and the hygienist, all sites), plus restriction notices tied to a work injury. |
| Fleet                           | Driver qualification papers. DOT test results and prior-employer replies: Kenneth Silva and the recruiter only, as DER and alternate.  |
| Screening, reporting, I-9 desks | Each sees its own records and not the other two's.                                                                                     |
| Internal Audit                  | I-9s and pay, tax and election records, read only, through 12/31/2026.                                                                 |
| Window clerks, shared scanners  | Nothing. They put documents in and cannot look at them again. Fileward administrators cannot open documents either.                    |

\*Jacket, reviews, corrective action, attendance, training, restriction and leave dates notices, and driver qualification papers. It moves to the new plant the day after a transfer. Injury reports stay with the plant where it happened. Medical pages now kept elsewhere move: doctor's slips from the attendance folder and the disability physician's statement from the Benefits share go to the leave desk, and respirator questionnaires from the safety office go to Occupational Health.

#### Where the answer is not what was asked for

| **Asked for**                                                               | **What they get instead**                                                                                                                                             | **Why**                                                                                             |
|-----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **Larry:** one login for anything on anybody, and the same for Linda        | The access above. Case summaries still come from Albert or Employee Relations. No medical, leave, testing, background, self-ID, I-9 or pay records for Larry.         | HRP-14 sections 2 and 3.3 to 3.6. Even a signed exception cannot set aside 3.6.                     |
| **Linda:** search leave by last four and condition                          | Search by name, employee number, site, case number or date stamped in.                                                                                                | Anything indexed shows on screen in every search.                                                   |
| **Linda:** tasks follow out-of-office; late ones go to the person's manager | Tasks return to the leave desk queue. Late ones go to Linda and the leave lead.                                                                                       | Delegates on file include a recruiter and a plant HR manager, who is also one specialist's manager. |
| **Linda:** clerks can see a leave packet is in                              | Clerk hands the employee a stamped copy. The leave desk answers questions.                                                                                            | Seeing the entry tells the clerk who is on leave.                                                   |
| **Superintendents:** why someone is off and what the doctor said            | Our restriction notice and leave dates notice, for people who report directly to them. No slip, reason or certification.                                              | HRP-14 3.2, 3.6, 3.7. Crews under another supervisor go to that supervisor.                         |
| **Gregory:** doctor's notes, comp bills, leave certifications               | Incident reports, plus the restriction notice when it is a work injury.                                                                                               | HRP-14 3.6. The notice has the limits and dates they need.                                          |
| **Kenneth:** one driver folder, open to dispatch                            | Qualification papers and test records split. Dispatch sees what is on file and when it expires, but opens nothing. The long medical form goes to Occupational Health. | DOT limits who sees testing and prior-employer replies (49 CFR 382.405, 391.53).                    |
| **Payroll manager:** one profile for all                                    | Yes, except the medical plan files.                                                                                                                                   | Plan health information stays out of employment files.                                              |
| **Compliance desks:** one shared profile                                    | Three separate ones.                                                                                                                                                  | Whoever screens applicants should not see their self-ID.                                            |
| **Angela Delgado:** read everything                                         | The two areas she audits, renewed with each plan.                                                                                                                     | HRP-14 3.3, 3.4.                                                                                    |
| **Raleigh coordinator:** everything, medical included                       | All of Raleigh except medical, leave and pay, which she can scan in but not open.                                                                                     | HRP-14 3.6. Being the one who receives it is not running the program.                               |

#### What we gave up to fit Standard edition

- **Jackets, reviews and driver papers share one security group.** Filters hold supervisors, Talent Acquisition, Safety and Fleet to their part. HR Services, plant HR, Employee Relations, Legal and Larry can open driver qualification papers along with the rest.

- **Pay and benefit elections share one group.** Payroll can open beneficiary forms, Benefits can open garnishments, and HR Services and Audit can open both. HRP-14 3.3 allows it.

- **Legal shares roles with Employee Relations and the I-9 verifiers,** so it can also add I-9s and correct their index entries. Every view and change is logged.

- **There is no room left.** Every group, role and workflow step is used. Adding one means taking one out.

#### Leave certification: what changes from the paper procedure (LD-07)

LD-07 is out of step with the FMLA rules (29 CFR 825.300, .305, .307, .500). In Fileward the five-business-day clocks run from the window date stamp, not from when Jackson logs the case or finishes its review. A notice still not out at the end of day three moves to Linda and the lead. Employees get 15 calendar days to return a certification, not ten. If it is incomplete they get a letter and seven calendar days, not a phone call. Nothing is denied by a timer; Linda or her stand-in (item 3) signs every denial, and absences are not pointed while a case is open. Superintendents no longer call clinics or receive certifications.

#### Needed before go-live

|     | **Decision or fix**                                                                                                                                                                                                                                                                                                                                                                                | **Who**              |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| 1   | HRP-14 does not name the Vice President among those who see jackets and reviews. I included Larry because he decides salaried terminations. Add him to the policy or sign a section 6 exception; otherwise his access comes out.                                                                                                                                                                   | Larry, Albert        |
| 2   | HRP-14 3.7 gives restriction notices to the supervisor. I let Safety see the injury-related ones because they keep the OSHA logs. Confirm, or I take it out.                                                                                                                                                                                                                                       | Larry                |
| 3   | Someone has to sign leave denials when Linda is out. I assumed the leave lead, never on a case the lead worked. Confirm or name someone else.                                                                                                                                                                                                                                                      | Larry, Linda         |
| 4   | \(a\) Legal will see restriction and leave dates notices, which carry no medical detail; they sit in the personnel file and I cannot hide them from Legal. Is that acceptable? (b) People never hired (2,140 applications against 1,610 offers last year) have no employee number and no separation date, so their papers would never age off. They stay out of the cabinet until there is a rule. | Albert               |
| 5   | Screening, reporting and I-9 desks are one person each, with no backup. Name one for each. Screening and reporting cannot cover each other. Prentiss also has only one I-9 verifier.                                                                                                                                                                                                               | Larry                |
| 6   | Rewrite LD-07 to match. Clerks must key the LV number on returned certifications, or Fileward does not see them until the due date passes.                                                                                                                                                                                                                                                         | Linda                |
| 7   | Scan leave papers the day they are stamped. On a Tuesday and Friday schedule a request can lose three of its five days before anyone sees it; Fleet's weekly scan can lose all five.                                                                                                                                                                                                               | Prentiss HR, Kenneth |
| 8   | Phone dispatch when a driver is pulled from duty; the expiration list will not show it. Ask the clinic to stop sending the long medical form.                                                                                                                                                                                                                                                      | Kenneth              |
| 9   | Key a closed date on doctor's slips and on accommodation, investigation and plan appeal files. Without one they are kept forever.                                                                                                                                                                                                                                                                  | Linda, ER, Benefits  |
| 10  | Check supervisor assignments in the HRIS. Supervisors (214 today) get access from that list, I could see only 24 of them, and a wrong entry gives the wrong person access. I did not use the old HR groups, which still include a former HR generalist now in production scheduling.                                                                                                               | Plant HR, Keoni      |
| 11  | Two logins end by themselves: the Prentiss temp clerk on 4/17 and the contract nurse on 5/29. Tell me if either is extended.                                                                                                                                                                                                                                                                       | Plant HR, Amber Carr |
| 12  | Prove the filters in test with one login per role before any real document is loaded. If one fails, we stop. Safety's view also depends on the injury date being keyed only on restriction notices.                                                                                                                                                                                                | Keoni                |
