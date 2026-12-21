# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CWT-204\_DMP\_v1.0.docx

[Open the file](output/CWT-204_DMP_v1.0.docx) · Word document, 450 KB

**Data Management Plan**

CWT-204 (VELA): AmniVela plus standard of care in chronic diabetic foot ulcers

| **Protocol title**            | A Phase 3, Multicenter, Randomized, Evaluator-Blinded, Controlled Study of AmniVela (Dehydrated Human Amnion/Chorion Membrane) plus Standard of Care versus Standard of Care Alone in Adults with Chronic Diabetic Foot Ulcers |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Protocol number / version** | CWT-204 / version 2.0, 12 November 2026                                                                                                                                                                                        |
| **Document number**           | DMP-CWT-204                                                                                                                                                                                                                    |
| **DMP version**               | 1.0                                                                                                                                                                                                                            |
| **Effective date**            | Date of last signature                                                                                                                                                                                                         |
| **Author**                    | Sara Mejia, Lead Clinical Data Manager                                                                                                                                                                                         |

#### Approval

By signing, each person confirms that they have read this plan and agree to the parts that concern their role. The plan takes effect on the date of the last signature.

| **Name**             | **Role**                 | **Signature** | **Date** |
|----------------------|--------------------------|---------------|----------|
| Sara Mejia           | DM Lead (author)         |               |          |
| Danielle Simmons     | DM Director              |               |          |
| Keith Tesfaye        | Biostatistics Lead       |               |          |
| Christina Arnold     | Clinical Project Manager |               |          |
| Pedro Montgomery, MD | Medical Monitor          |               |          |
| Mason Scott          | Safety Lead              |               |          |

#### Revision history

| **Version** | **Date**    | **Author** | **Summary of change**                                                                                                        |
|-------------|-------------|------------|------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 11 Dec 2026 | Sara Mejia | First version, for signature. Written to protocol v2.0, SOP-DM-003 v5.0 and the decisions of the kickoff on 3 December 2026. |

#### Contents

[1. Introduction 4](#introduction)

[1.1 Purpose and scope 4](#purpose-and-scope)

[1.2 Study summary 4](#study-summary)

[1.3 Related documents 5](#related-documents)

[1.4 Departures from SOP-DM-003 5](#departures-from-sop-dm-003)

[2. Roles and responsibilities 6](#roles-and-responsibilities)

[2.1 Study team and contacts 6](#study-team-and-contacts)

[2.2 Responsibility matrix 6](#responsibility-matrix)

[3. Systems, access and blinding 7](#systems-access-and-blinding)

[3.1 Systems 7](#systems)

[3.2 User roles and access 7](#user-roles-and-access)

[3.3 Protection of the blind 8](#protection-of-the-blind)

[4. Data sources and flow 9](#data-sources-and-flow)

[4.1 Data sources 9](#data-sources)

[4.2 Data flow diagram 10](#data-flow-diagram)

[5. Database build, release and change control 11](#database-build-release-and-change-control)

[6. Data capture and entry 11](#data-capture-and-entry)

[7. Data review and query management 12](#data-review-and-query-management)

[7.1 Critical data 12](#critical-data)

[7.2 Data review 13](#data-review)

[7.3 Query process 14](#query-process)

[8. Medical coding 14](#medical-coding)

[8.1 Coded terms and dictionaries 14](#coded-terms-and-dictionaries)

[8.2 Coding process 14](#coding-process)

[8.3 Dictionary version changes 15](#dictionary-version-changes)

[9. External data 15](#external-data)

[9.1 Transfer schedule 15](#transfer-schedule)

[9.2 Receipt and checks 16](#receipt-and-checks)

[9.3 Reconciliation 17](#reconciliation)

[10. SAE reconciliation 18](#sae-reconciliation)

[11. Protocol deviations 18](#protocol-deviations)

[12. Status reports and measures 19](#status-reports-and-measures)

[13. Quality control 19](#quality-control)

[14. Interim data cuts 20](#interim-data-cuts)

[15. Database lock and unlock 21](#database-lock-and-unlock)

[15.1 Lock steps and planned dates 21](#lock-steps-and-planned-dates)

[15.2 Lock authorization 22](#lock-authorization)

[15.3 Unlock 22](#unlock)

[16. Final delivery and archive 23](#final-delivery-and-archive)

[Appendix A. Data management calendar 24](#appendix-a.-data-management-calendar)

[Appendix B. Lock checklist 28](#appendix-b.-lock-checklist)

[Appendix C. Abbreviations 29](#appendix-c.-abbreviations)

#### 1. Introduction

##### 1.1 Purpose and scope

This plan says how data for CWT-204 are captured, checked, coded, transferred, cut, locked, delivered and archived. It covers the work from the EDC build to the archive of the data management records after hard lock. It applies to the CWT-204 study team, the 16 sites and the data vendors.

The people who use it most often will find their work here:

- **Medical Coder:** what the role may not see (3.3), coding (8), dictionary dates (8.3) and monthly dates (Appendix A, part 3).

- **Clinical Systems:** access and hidden items (3.2, 3.3), build and changes (5), snapshot (14), soft and hard lock (15).

- **Clinical Project Manager and CRAs:** entry rules (6), the image check (7.2), deviations (11), and the milestone and site dates (Appendix A, parts 1 and 2).

Edit checks are in the Data Validation Plan (DVP) and data entry instructions are in the eCRF Completion Guidelines (CCG). They are not repeated here.

##### 1.2 Study summary

| **Item**                               | **Detail**                                                                                                                                                                                                 |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Design**                             | Two parallel groups, 1:1, evaluator-blinded, after a 14-day run-in on standard of care. Subjects whose ulcer area falls by 30% or more in the run-in are not randomized.                                   |
| **Groups**                             | AmniVela at Baseline and weekly up to Week 11 or closure (at most 12 applications) plus standard of care, or standard of care alone.                                                                       |
| **Size and sites**                     | 180 randomized (90 per group), about 260 screened. 16 US sites, 2 of them in Puerto Rico.                                                                                                                  |
| **Visits**                             | S1 (14 days before randomization), S2 (7 days before), BL (randomization, Day 1), W1 to W12 weekly, W14, W16, W24. About 26 weeks per subject. All subjects follow the full schedule, closed or not.       |
| **Visit windows**                      | Target is the randomization date plus 7 x N days. S1 and W14: 3 days either side. S2 and W1 to W12: 2 days. W16: 5 days. W24: 7 days. BL: none.                                                            |
| **Primary endpoint**                   | Complete closure of the target ulcer by Week 12, confirmed two weeks later, by blinded central adjudication of images. A missing adjudication at W12 or W14 counts as not closed.                          |
| **Key secondary endpoints**            | 1\. Time to complete closure. 2. Percent change in ulcer area from Baseline to Week 12 (central planimetry).                                                                                               |
| **Other secondary endpoints**          | Closure by the blinded site evaluator, recurrence to Week 24, daily ulcer pain, Wound-QoL.                                                                                                                 |
| **Adverse events of special interest** | Infection of the target ulcer, including osteomyelitis. Amputation of any part of the target limb. Suspected transmission of infection from the graft. Suspected allergic or immune reaction to the graft. |
| **Interim analysis**                   | One, on the first 72 randomized subjects, for futility and sample size. Done by the independent statistician for the DSMB.                                                                                 |
| **Final analysis**                     | One, after hard lock, when the last subject has completed Week 24.                                                                                                                                         |

##### 1.3 Related documents

| **Document**                                                                                     | **Version**                                                      | **Owner**        |
|--------------------------------------------------------------------------------------------------|------------------------------------------------------------------|------------------|
| CWT-204 Protocol                                                                                 | 2.0, final 12 Nov 2026                                           | Christina Arnold |
| DVP-CWT-204 Data Validation Plan                                                                 | 0.3 draft, v1.0 due 15 Jan 2027                                  | Sara Mejia       |
| CCG-CWT-204 eCRF Completion Guidelines                                                           | 0.2 draft, v1.0 due before the first site initiation, 9 Feb 2027 | Sara Mejia       |
| BLD-CWT-204 Blinding Plan                                                                        | 0.2 draft, v1.0 due 15 Jan 2027                                  | Keith Tesfaye    |
| SAP-CWT-204 Statistical Analysis Plan                                                            | 0.1 draft                                                        | Keith Tesfaye    |
| MON-CWT-204 Monitoring Plan                                                                      | 1.0, final 1 Dec 2026                                            | Christina Arnold |
| SMP-CWT-204 Safety Management Plan                                                               | 1.0, final 30 Nov 2026                                           | Mason Scott      |
| IMC-CWT-204 Imaging Charter                                                                      | 1.0, final 24 Nov 2026                                           | Christina Arnold |
| DSMB-CWT-204 DSMB Charter                                                                        | 1.0, final 20 Nov 2026                                           | Christina Arnold |
| Data transfer agreements DTA-204-01 to -04 and ITA-204-01                                        | Status in section 9.1                                            | Sara Mejia       |
| CWT-204 External Data Register (file layouts)                                                    | 0.5, 9 Dec 2026                                                  | Sara Mejia       |
| CWT-204 eCRF inventory                                                                           | 0.6, 8 Dec 2026                                                  | Oscar Hart       |
| CWT-204 study timeline and company holiday calendar                                              | 0.4, 7 Dec 2026                                                  | Christina Arnold |
| Data management kickoff minutes                                                                  | 3 Dec 2026                                                       | Sara Mejia       |
| SOP-DM-003 Data Management Plans and Database Lock                                               | 5.0, 1 Jun 2026                                                  | Danielle Simmons |
| SOP-DM-005 Database Build and User Acceptance Testing; SOP-PV-002 Serious Adverse Event Handling | Current in the QMS                                               | QMS              |
| Forms FRM-DM-009, -014, -015, -021 and FRM-IT-011                                                | Current in the QMS                                               | QMS              |

##### 1.4 Departures from SOP-DM-003

Three values differ from the SOP. Every other SOP default applies as written.

[TABLE]

These choices are within the SOP and are not departures: the status report every two weeks (T11 says at least monthly), no self-evident corrections (section 6.1 allows them only if the DMP lists them), and the interim cut, which follows SOP Table 3 without change.

#### 2. Roles and responsibilities

##### 2.1 Study team and contacts

The role names in this table are used throughout the plan.

[TABLE]

##### 2.2 Responsibility matrix

R responsible, A accountable, C consulted, I informed. Each activity has one A. CPM includes the CRAs.

| **Activity (section)**                    | **DM Lead** | **DM Dir.** | **Clin. Sys.** | **CPM** | **Bio-stats** | **Med. Mon.** | **Safety** | **Coder** | **QA** | **Sites** | **Ven-dors** |
|-------------------------------------------|-------------|-------------|----------------|---------|---------------|---------------|------------|-----------|--------|-----------|--------------|
| Access and blinding controls (3)          | R           | I           | A/R            | C       | C             | I             | C          | I         | I      |           |              |
| EDC build, testing and release (5)        | R           | I           | A/R            | C       | C             | C             | C          | C         | I      |           | C            |
| Changes after go-live (5)                 | R           | A           | R              | C       | C             | C             | C          | C         | I      | I         | C            |
| Data entry and corrections (6)            | C           |             |                | A/R     |               |               |            |           |        | R         |              |
| Paper diary page against scan (6)         | A/R         |             |                | I       |               |               |            |           |        | R         |              |
| Data listings and queries (7)             | A/R         |             |                | R       | C             | C             | C          | C         |        | R         |              |
| Source data verification (7)              | I           |             |                | A/R     |               |               |            |           |        | C         |              |
| Weekly image check (7)                    | A/R         |             |                | R       | I             |               |            |           |        | R         | C            |
| Medical review of data (7)                | R           |             |                |         | I             | A/R           | C          |           |        |           |              |
| Coding (8)                                | C           |             |                |         |               | C             |            | A/R       |        | C         |              |
| Coding approval (8)                       | C           |             |                |         |               | A/R           |            | R         |        |           |              |
| Dictionary version changes (8)            | C           |             | R              |         | I             | I             |            | A/R       |        |           |              |
| External transfers and reconciliation (9) | A/R         |             | C              | C       | C             |               |            |           |        | R         | R            |
| SAE reconciliation (10)                   | A/R         |             |                |         |               |               | R          |           |        | C         |              |
| Deviation log and classification (11)     | R           | I           |                | A/R     | R             | R             | C          |           | I      | C         |              |
| Status report (12)                        | A/R         | I           | I              | I       | I             | I             | I          | I         | I      |           |              |
| QC before a cut or lock (13)              | A/R         | R           |                |         | I             |               |            |           | I      |           |              |
| Interim cut (14)                          | A/R         | I           | R              | R       | C             | C             | R          | R         | I      | R         | R            |
| Final lock, steps L1 to L9 (15)           | A/R         | I           | R              | R       | C             | R             | R          | R         | I      | R         | R            |
| Investigator signatures, L10 (15)         | C           |             | C              | A/R     |               |               |            |           |        | R         |              |
| Lock authorization (15)                   | R           | A/R         | I              | R       | R             | R             | R          |           | I      |           |              |
| Unlock (15)                               | R           | A/R         | R              | I       | R             | C             | C          |           | I      | I         |              |
| Final datasets (16)                       | A/R         | I           | R              | I       | C             |               |            |           |        |           |              |
| Casebooks to sites, archive (16)          | A/R         | I           | R              | R       |               |               |            |           | I      | R         |              |

#### 3. Systems, access and blinding

##### 3.1 Systems

| **System**                   | **Use**                                                                                            | **Version**     | **Owner**                |
|------------------------------|----------------------------------------------------------------------------------------------------|-----------------|--------------------------|
| Formant EDC                  | eCRFs, queries, SAE reports from sites, investigator signatures, audit trail. English screens only | 7.4             | Clinical Systems         |
| Randwell IRT                 | Randomization, strata, treatment allocation                                                        | Vendor release  | Randwell                 |
| Planimetrix image system     | Image storage, planimetry, adjudication                                                            | Vendor release  | Planimetrix              |
| Diarica ePRO                 | Daily pain diary and Wound-QoL on subject handhelds, English and Spanish                           | Vendor release  | Diarica                  |
| SafeLedger                   | Safety database, source for regulatory reporting                                                   | Company release | Safety                   |
| TissueTrack                  | Graft distribution, use and final disposition (21 CFR Part 1271)                                   | Company release | Tissue Operations        |
| CTMS                         | Protocol deviation log, monitoring records                                                         | Company release | Clinical Project Manager |
| SFTP and study folders       | /cwt204/incoming/\<ID\> for open files, /cwt204/restricted for files that show the group           | n/a             | Clinical Systems         |
| MedDRA and WHODrug Global B3 | Coding dictionaries                                                                                | Section 8.3     | Medical Coder            |
| eTMF                         | Filing of study and data management records                                                        | Company release | Clinical Project Manager |

##### 3.2 User roles and access

| **EDC role**          | **Held by**                              | **Rights**                                                                     |
|-----------------------|------------------------------------------|--------------------------------------------------------------------------------|
| **Investigator**      | Site                                     | Enter, answer queries, sign casebooks                                          |
| **Coordinator**       | Site                                     | Enter, answer queries                                                          |
| **Blinded Evaluator** | Site                                     | Enter WIMG and WEVAL. Sees no other form                                       |
| **Read-only**         | Site                                     | View                                                                           |
| **CRA**               | CRAs                                     | View, verify, raise queries                                                    |
| **Data Manager**      | DM Lead, and the QC reviewer during a QC | View, raise and close queries. No data edit                                    |
| **Coder**             | Medical Coder                            | View coded forms. GA and the AE field 'relationship to study graft' are hidden |
| **Medical Monitor**   | Medical Monitor                          | View. GA and the AE field 'relationship to study graft' are hidden             |
| **Safety**            | Safety Lead                              | View AE, SAE, DTH, AMP                                                         |
| **Administrator**     | Oscar Hart and the backup administrator  | Set up, access, releases, snapshot and locks                                   |

- **Grant.** Access is requested on FRM-IT-011 and given by Clinical Systems after the training record is on file. Accounts are never shared.

- **One role at a site.** A person with the Blinded Evaluator role does not treat the subject and holds no other EDC role on this study.

- **No EDC role.** The DM Director, the Clinical Project Manager and Biostatistics have no EDC role before hard lock. They work from blinded listings and reports.

- **Review.** Clinical Systems and the DM Lead review the user list every 3 months (dates in Appendix A). Leavers are removed within 1 working day.

##### 3.3 Protection of the blind

The graft is visible, so subjects and treating staff know the group. Inside the company the blind is kept by controlling who sees data that show it.

| **Position**                         | **Who**                                                                                                                                                                                                             |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Blinded until hard lock**          | Biostatistics Lead and team, Medical Monitor, Medical Coder, Clinical Project Manager, DM Director. Also the site evaluators and the central readers.                                                               |
| **Can see assignment by subject**    | DM Lead, Clinical Systems (Oscar Hart and the backup administrator), Safety Lead, CRAs. They work with graft pages or with cases. A QC reviewer sees graft pages and joins this group from the day of the first QC. |
| **May open /cwt204/restricted**      | Sara Mejia and Oscar Hart. Nobody else.                                                                                                                                                                             |
| **See results by group before lock** | The independent statistician and the DSMB, at the interim only.                                                                                                                                                     |

**Nobody at the company makes a count, table or graph by treatment group before hard lock, including those who can see assignment.**

**Data that show the group**

| **Item**                               | **Where it is kept**                                             | **In listings and reports for blinded people**                                                    |
|----------------------------------------|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| GA form                                | EDC, graft group only                                            | Left out of every blinded listing, with its queries and missing-page lines                        |
| AE field 'relationship to study graft' | EDC                                                              | Column removed                                                                                    |
| EXT-04B allocation file                | Restricted folder                                                | Never listed                                                                                      |
| EXT-05 graft tracking extract          | Restricted folder                                                | Never listed                                                                                      |
| INT-01 SafeLedger listing, FRM-DM-021  | Restricted folder, because causality to the graft is in the file | Blinded readers are told only that the reconciliation is signed and how many differences are open |
| Interim snapshot                       | Restricted folder                                                | Goes only to the independent statistician                                                         |

**Less obvious signs of the group**

- **Missing pages.** A missing GA page shows that the subject is in the graft group. Page counts for blinded readers leave out GA. Missing GA pages are reported only to the site's treating staff and the CRA.

- **AESI type.** Two of the four types name the graft. Blinded listings show AESI as Yes or No only.

- **Free text.** Sites are told in the CCG not to name the graft in a verbatim term or a comment. The DM Lead screens new terms every Tuesday and Thursday and queries any that do. If the Medical Coder or Medical Monitor meets one first, they stop, do not discuss it, and tell the DM Lead.

- **Other fields.** Any other field that names the graft, for example action taken, or text on SAE or EOT, is hidden from the Coder and Medical Monitor roles before release. Audit trail and query text for hidden fields are hidden too. This is tested in UAT.

- **Queries to a blinded evaluator** say nothing about treatment. Missing-page reports are not sent to the evaluator.

- **E-mail.** No treatment assignment is sent by e-mail or through a study mailbox.

**Exceptions and release**

- **Causality for the Medical Monitor.** If the Medical Monitor needs causality for a case, the Safety Lead gives it case by case from the investigator's narrative and sends the case number, date and reason to the DM Lead for the blinding log.

- **Accidental unblinding.** The person tells the DM Lead the same day, without naming the group to anyone else. The DM Lead enters it in the blinding log and informs Biostatistics and Quality Assurance that it happened. Follow-up is under the Blinding Plan.

- **Release.** After hard lock the Biostatistics Lead asks Randwell in writing for the treatment allocation. No request is made before then.

#### 4. Data sources and flow

##### 4.1 Data sources

| **Data**                                              | **Source**                                      | **How it reaches the sponsor**                                       | **Owner**                |
|-------------------------------------------------------|-------------------------------------------------|----------------------------------------------------------------------|--------------------------|
| eCRF data, 30 forms                                   | Site source records                             | Entered by site staff in Formant EDC                                 | DM Lead                  |
| Paper diary backup (PROB)                             | Signed paper page, used when the handheld fails | Entered by the site in the EDC, with a masked scan attached          | DM Lead                  |
| Serious adverse events                                | Site                                            | EDC (AE and SAE forms, e-mail alert to Safety). Paper form as backup | Safety Lead              |
| EXT-01 Wound images, planimetry, closure adjudication | Planimetrix                                     | SFTP, open folder                                                    | DM Lead                  |
| EXT-02 Central laboratory results                     | Gulfline                                        | SFTP, open folder                                                    | DM Lead                  |
| EXT-03 Daily pain, Wound-QoL                          | Diarica handheld                                | SFTP, open folder                                                    | DM Lead                  |
| EXT-04A Randomization feed, no assignment             | Randwell                                        | API to the RAND form in the EDC                                      | Clinical Systems         |
| EXT-04B Allocation file                               | Randwell                                        | SFTP, **restricted folder**, password protected                      | DM Lead                  |
| EXT-05 Graft distribution and tracking                | TissueTrack                                     | SFTP, **restricted folder**                                          | DM Lead                  |
| INT-01 SAE listing                                    | SafeLedger                                      | Excel listing, **restricted folder**                                 | Safety Lead              |
| Protocol deviations                                   | CRAs, DM listings                               | CTMS log                                                             | Clinical Project Manager |

##### 4.2 Data flow diagram

(picture: Data flow. Sites and the Randwell randomization feed enter Formant EDC. Planimetrix, Gulfline and Diarica files arrive in the incoming folder. The allocation file, the graft tracking extract and the SafeLedger listing arrive in the restricted folder. Data Management reconciles and cleans, and sends blinded listings to the blinded team. The interim snapshot goes on the restricted path to the independent statistician and then the DSMB. After hard lock on 15 December 2028 the final datasets go to Biostatistics on 18 December 2028.)

**Figure 1.** Data flow from sites and vendors to the final datasets. Dashed lines are the restricted path.

#### 5. Database build, release and change control

Clinical Systems builds the EDC from the eCRF inventory, under SOP-DM-005.

[TABLE]

**Go-live needs all of these:** this plan effective, UAT complete and signed, DVP v1.0 signed, dictionaries loaded, and access given only to trained users. UAT includes a test in each role that the items in section 3.3 cannot be seen by the Coder, Medical Monitor and Blinded Evaluator roles in forms, listings, queries or audit trail.

**Changes after go-live**

| **Step** | **Action**                                                                                                      | **Who**                     |
|----------|-----------------------------------------------------------------------------------------------------------------|-----------------------------|
| 1        | Write a Change Request (FRM-DM-009). State the effect on existing data, external files, coding and the analysis | Requester, with the DM Lead |
| 2        | Build the change and test it in the test environment                                                            | Clinical Systems            |
| 3        | Accept the tested change                                                                                        | DM Lead                     |
| 4        | Approve release                                                                                                 | DM Director                 |
| 5        | Send the release note to sites before the change goes live, then release                                        | Clinical Systems            |

A change that affects subject safety, eligibility or the primary endpoint is released within 5 working days of approval. All others wait for the quarterly release: 28 May, 27 August, 19 November 2027, 25 February, 26 May, 25 August 2028. Other changes are not released between the interim cut-off and the snapshot, or after the lock-readiness meeting on 22 September 2028.

This plan is revised when a protocol amendment, a new data source or a changed timeline affects it. It is reviewed at least once a year, at the cut-readiness meeting (2 December 2027) and the lock-readiness meeting (22 September 2028). An update of dates alone needs no revision.

#### 6. Data capture and entry

A working day is a company working day: not a Saturday, a Sunday or a date on the company holiday calendar. The day after the visit is day 1. A visit on Wednesday 17 March 2027 is entered by Monday 22 March.

| **What**                                       | **When**                                                                                                                                                     | **Who**      |
|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| eCRF pages for a visit                         | Within 3 working days of the visit                                                                                                                           | Site         |
| AE, CM and PR log entries                      | With the visit at which they were reported                                                                                                                   | Site         |
| Serious adverse event                          | In the EDC within 24 hours of awareness. If the EDC is down, the paper form goes to Safety within the same 24 hours and the EDC is completed when it is back | Investigator |
| Paper Diary Backup (PROB)                      | Page entered and scan attached within 3 working days                                                                                                         | Coordinator  |
| PROB page checked against the scan             | Every page, within 3 working days of entry                                                                                                                   | DM Lead      |
| Wound images                                   | Uploaded to Planimetrix on the day of the visit                                                                                                              | Coordinator  |
| Missing-page and overdue-visit report to sites | Every Tuesday                                                                                                                                                | DM Lead      |

- **Corrections.** There are no self-evident corrections on this study. Data Management edits nothing in the EDC. Every change is made by the site, after a query or on its own initiative, with a reason for change.

- **Language.** Source may be in Spanish, mainly at the Puerto Rico and Hialeah sites. The site enters English. If a verbatim term arrives in Spanish, the DM Lead queries for the English term. Data Management and the Medical Coder do not translate.

- **ePRO.** Nobody at the site can edit ePRO data. A correction needs the vendor's data change form, signed by the investigator. The corrected record arrives in the next EXT-03 file.

- **Identity.** Subjects are identified by subject number only (site number, hyphen, three digits, for example 05-003). Names, initials and full dates of birth are not recorded. The site masks any name, initials and signature on a PROB page before scanning it, and keeps the signed original. If a scan shows an identity, the DM Lead tells the site and Clinical Systems the same day so that it is replaced.

#### 7. Data review and query management

##### 7.1 Critical data

An error in critical data is never accepted (section 13). These items are queried and closed first.

| **Critical data**                    | **Forms, fields or files**                                                                                                              |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **Informed consent**                 | ICF: consent date, version and language, re-consent rows                                                                                |
| **Eligibility**                      | IE at S1 and at BL (ulcer area reduction under 30%)                                                                                     |
| **Randomization**                    | RAND: number, date, stratum. EXT-04A. EXT-04B (restricted)                                                                              |
| **Treatment exposure**               | GA: graft serial number, size, application date, reason not applied. EXT-05. Both show the group. EOT: end of treatment date and reason |
| **Primary endpoint**                 | WIMG at W12 and W14: image taken, image date. EXT-01 at W12 and W14: CLOSADJ, IMGDT, IMGQUAL                                            |
| **Key secondary 1, time to closure** | RAND: date. WIMG and EXT-01 at all visits from BL: CLOSADJ, IMGDT                                                                       |
| **Key secondary 2, change in area**  | WIMG and EXT-01 at BL and W12: AREA, IMGDT                                                                                              |
| **SAEs**                             | AE: term, dates, seriousness, relationship to graft (shows the group), outcome. SAE form. INT-01 (restricted)                           |

… (the rest is in the original file)
