# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCM\_CMMC\_L2\_Review\_Memorandum.docx

[Open the file](output/SCM_CMMC_L2_Review_Memorandum.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Graciela Holmes, President, Sycamore Canyon Metrology, Inc.

**From:** Ravi Hunt, Information Security Engineer, Quist Larrabee LLP

**Cc:** Deepa Mendoza, Partner, Quist Larrabee LLP

**Date:** May 22, 2026

**Subject:** Whether you may sign the CMMC Level 2 affirmation on May 29

#### 1. Answer

**No. You should not sign on May 29.** On the present records the company scores 83 of 110, not 94, and no CMMC status is open to it, not even a Conditional one. **The earliest date on which you could sign is Friday, June 26, for a score of 106 and Conditional Level 2 (Self).** That satisfies Kestrel Ridge, which accepts Conditional status in place by June 30. It leaves two working days to spare, and it requires the work plan to be re-ordered now.

|                           | **Inland Crest’s assessment** | **My review, today** | **My review, June 26, if section 3 is done** |
|---------------------------|-------------------------------|----------------------|----------------------------------------------|
| Score (88 is the minimum) | 94                            | **83**               | **106**                                      |
| Requirements not met      | 8                             | 11                   | 4                                            |
| Status available          | Conditional (proposed)        | **None**             | **Conditional Level 2 (Self)**               |

#### 2. Why not May 29

A Conditional status lets a company hold a contract while it finishes a short list of minor items. It has two tests: a score of at least 88, and nothing left open except minor items that the rules allow to wait. The company fails both. Seven of the eleven open items are of a kind that may not wait. Inland Crest’s version fails the second test too: it left open several items that the rules do not allow to wait. Separately, controlled customer drawings (CUI) sit in a cloud service that is not approved to hold them. The affirmation is your personal statement to the Government that the results are true, so it should follow the work, not precede it.

#### 3. What must be finished before you sign

| **What I found**                                                                                                                                                                                          | **What must be done**                                                                                                                       | **By**         |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **No one reviews the security logs.** The assessment credits Inland Crest. Its own service schedule says the task is yours and that you have not bought the service. (5 points)                           | Sign Inland Crest’s change order CO-07 **by June 5**. Weekly reviews start June 15.                                                         | June 22        |
| **Unapproved programs are recorded, not blocked,** on 108 of 123 computers. (5 points)                                                                                                                    | Switch on blocking in three groups, one week apart, starting **June 1**.                                                                    | June 18        |
| **Three Report Room computers are out of support.** They have had no updates since October, and handle drawings. They were skipped because they were listed as test equipment. (5 points)                 | Replace with the new units arriving June 12.                                                                                                | June 19        |
| **47 office staff sign in with a password only.** They were excused as not handling CUI, but Quoting had 17 customer drawings and technical files on the office server; 8 are Kestrel Ridge’s. (3 points) | Give all 47 the second sign-in step. Move the 17 files to the protected server.                                                             | June 24        |
| **14 shared USB drives have no owner.** This carries 3 points, not the 1 recorded, so it cannot wait.                                                                                                     | Assign and register each drive; revise the policy.                                                                                          | June 26        |
| **Five of 119 visits to the controlled area had no escort,** between February 24 and April 9. The assessor sampled January only. (1 point; may never wait)                                                | Re-issue the rule now and keep a clean log until you sign. Mr. Henderson’s task; no IT time.                                                | Now to June 26 |
| **Three customer portals are used without written terms.** (1 point; may never wait)                                                                                                                      | Record the terms and your authorization.                                                                                                    | June 3         |
| **CertBridge is not approved for CUI.** The approval belongs to its hosting company. CertBridge itself has 31 security controls open and holds 1,864 of your documents, 212 marked CUI.                   | Give customers notice **June 1**, move the exchange to your approved Microsoft site, close the account and obtain the deletion certificate. | June 24        |
| **The security plan and the assessment contain errors** on the points above.                                                                                                                              | Correct and approve the plan; re-issue the assessment at 106.                                                                               | June 26        |

The new cost in the work plan for these items is \$16,250.

#### 4. What may follow after you sign

Four items, one point each, may stay open. **All must be closed by December 23, 2026,** 180 days after a June 26 signing, or the Conditional status lapses. Inland Crest’s plan sets the e-mail controls for January 29, 2027, which is too late; hours are available in July.

| **Open item**                                         | **Planned finish** |
|-------------------------------------------------------|--------------------|
| Firmware updates on six printers                      | July 3             |
| Rules for active content in web pages and documents   | July 7             |
| First incident response exercise (moved from June 17) | July 9             |
| Labels and controls on outbound e-mail                | July 31            |

When all four are closed, a short closeout assessment and a second affirmation from you make the status Final. I suggest August 14 as the target.

#### 5. What you should not do

Inland Crest counted three requirements as failed that I find are met. Please stop the related work. It would cost \$80,000 and take 108 hours you need for section 3.

- **Do not return the firewalls to the older software.** The February update closed a flaw that attackers were using. The rules treat a security patch that outruns its certificate as a temporary deficiency, which counts as met while it is tracked, as yours is. If a later assessor disagreed, the score would drop by 3 points and June 26 would still stand.

- **Do not replace the log service (LogHarbor) for this purpose.** It holds event records, no customer information, and so does not need federal cloud approval.

- **Do not buy the malware gateway for the test equipment.** The rules accept a documented exception for such equipment, and your security plan documents it.

#### 6. How firm is June 26?

The section 3 work needs 122 IT hours. Ms. Vandenberg has 32 a week, none before June 1 and no extra. That ends early on the twentieth working day, June 26, with six hours left for final checks. There is little slack: if the June 17 exercise is not moved, the work ends June 29. In the order the plan was issued, it would end July 27, four weeks after the award date. Sign only when I, or another reviewer who did not do the work, have seen the proof listed in the workbook.

#### 7. What I need you to decide

- **Now:** withdraw the May 29 signing; approve the re-ordered plan; halt the three items in section 5; have the escort rule re-issued.

- **June 1:** CertBridge notice to customers goes out, and the first blocking group starts. A day lost here moves later dates.

- **By June 5:** sign CO-07. Tell Ms. Cunningham at Kestrel Ridge that you expect Conditional status on June 26, with the four open items and their dates.

- **June 26:** check the proof with me, then sign. Send Kestrel Ridge the CMMC identifier and status date the same day.

#### 8. Two matters for Ms. Mendoza before June 5

**The 2024 score.** The Government’s system still shows 110, dated February 14, 2024, and Kestrel Ridge has it on file. Your records show that multifactor sign-in, program control and incident testing were not in place then, so the score could not have been above 99. Whether and how to correct it is a legal question. Please do not repeat the figure to anyone meanwhile.

**CertBridge.** Defense contract terms on cloud storage and incident reporting may have been unmet while CUI was held there. Ms. Mendoza should advise whether customers must be told. Please also ask her before this memorandum goes beyond your board.

**Basis.** I worked from the twelve files you sent, with exports as of April 24, and relied on the assessor’s record where nothing contradicted it. I interviewed no one and tested no systems. The workbook gives the reason and record for every difference.

## SCM\_CMMC\_L2\_Review\_Workbook.xlsx

[Open the file](output/SCM_CMMC_L2_Review_Workbook.xlsx) · Excel workbook, 43 KB

**Sheet: Summary**

| Independent review of the CMMC Level 2 self-assessment |   |   |   |   |
|---|---|---|---|---|
| Sycamore Canyon Metrology, Inc.   CAGE 7Q4M2   Assessment v1.3 of 05/04/2026   Review dated May 22, 2026 |   |   |   |   |
| Do not sign on May 29, 2026. Earliest date: Friday, June 26, 2026, for 106 of 110, Conditional Level 2 (Self). |   |   |   |   |
| Result | Assessor, v1.3 | Reviewer, today | Reviewer, June 26, 2026 | Test for Conditional status |
| Points deducted | 16 | 27 | 4 |   |
| Score of 110 | 94 | 83 | 106 | At least 88 |
| Score as a percentage | 0.8545 | 0.7545 | 0.9636 | At least 80% |
| Requirements not met | 8 | 11 | 4 |   |
| Open items that may not be carried on a POA&amp;M | 4 | 7 | 0 | None |
| CUI held in a cloud service that is neither FedRAMP Moderate nor equivalent | Yes (missed) | Yes (CertBridge) | No | None |
| Status available | None | None | Conditional Level 2 (Self) |   |
| The assessor proposed Conditional status. On his own findings it was not available: 3.1.20 is barred by name; 3.14.2 and 3.13.11 (as he scored them) are worth 5 points; 3.8.8 is worth 3 under the rule. |   |   |   |   |
| From the assessor's score to mine |   |   |   |   |
| Requirement | Change in score | Running score | Why |   |
| Assessor's score |   | 94 |   |   |
| SC.L2-3.13.11  CUI Encryption | 5 | 99 | Security patch on firewalls: temporary deficiency, MET |   |
| SI.L2-3.14.2  Malicious Code Protection | 5 | 104 | Test equipment: documented exception, MET |   |
| AU.L2-3.3.8  Audit Protection | 1 | 105 | LogHarbor holds no CUI, MET |   |
| AU.L2-3.3.5  Audit Correlation | -5 | 100 | No one reviews the logs |   |
| CM.L2-3.4.8  Application Execution Policy | -5 | 95 | Application control not blocking on 108 of 123 devices |   |
| SI.L2-3.14.1  Flaw Remediation | -5 | 90 | Three unsupported PCs handling drawings |   |
| IA.L2-3.5.3  Multifactor Authentication | -3 | 87 | 47 users on passwords only |   |
| MP.L2-3.8.8  Shared Media | -2 | 85 | Worth 3 points, not 1 |   |
| IR.L2-3.6.3  Incident Response Testing | -1 | 84 | Never tested |   |
| PE.L2-3.10.3  Escort Visitors | -1 | 83 | Five unescorted visits |   |
| My score, today | -11 | 83 | Agrees with the Determinations tab |   |
| What is in this workbook |   |   |   |   |
| Determinations | All 110 requirements: assessor, reviewer, points, reason, record, and position on June 26 |   |   |   |
| POA&amp;M at signing | The four items that may follow, and what becomes of the assessor's eight |   |   |   |
| Before signing | Nine items that must be finished first, with proof to see |   |   |   |
| Schedule | Day-by-day hours to June 26, and a decision on all fourteen work plan tasks |   |   |   |
| Record tests | The files, visits, devices and accounts behind each difference |   |   |   |
| Basis and limits | Rules applied, assumptions and limits |   |   |   |

**Sheet: Determinations**

| Determinations by requirement |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Records as of April 24, 2026. Values and scoring: 32 CFR 170.24. Filter column H for the rows where I differ. "Enclosed record" means I re-tested it; "Accepted" means I relied on the assessor's record and found nothing in the enclosed files against it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement | Title | Value under the rule | Assessor: determination | Assessor: points | Reviewer: determination | Reviewer: points | Where I differ | Reviewer's reason or basis | Record relied on | If open: may it be on the POA&amp;M? | Expected on 06/26/2026 | Points on 06/26/2026 |
| AC.L2-3.1.1 | Authorized Access Control | 5 | MET | 0 | MET | 0 | No | Agree. Enclosed record: 135 enabled accounts: 118 employees (matches headcount), 8 administrator, 9 service. No unexplained account. | 05 User and MFA export; 02 SSP section 1 | n/a | MET | 0 |
| AC.L2-3.1.2 | Transaction &amp; Function Control | 5 | MET | 0 | MET | 0 | No | Agree. Enclosed record: Group membership in the export agrees with the access groups in SSP Appendix B. Only the 11 Quoting staff are in the group that opens the Quotes share. | 05 User and MFA export; 02 SSP Appendix B | n/a | MET | 0 |
| AC.L2-3.1.3 | Control CUI Flow | 1 | NOT MET | 1 | NOT MET | 1 | Reason | Agree NOT MET, 1 point, but the weakness is wider than the assessor found. He read the discovery sweep hits outside FS01 as training material and blank templates. 26 of the 43 FS02 hits are that; the other 17 are customer drawings and technical files marked CUI in five Quoting folders, 8 of them … | 07 Discovery sweep, \\\\SCM-FS02\\Quotes (17 hits listed on Record tests); 02 SSP section 2 step 2, section 3, 3.1.3; 11 Work plan WP-14 | Yes (1 point) | NOT MET | 1 |
| AC.L2-3.1.4 | Separation of Duties | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.4 (E-003, E-022); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.5 | Least Privilege | 3 | MET | 0 | MET | 0 | No | Agree. Enclosed record: Seven adm- accounts and one sealed emergency account, as the SSP states. | 05 User and MFA export; 02 SSP 3.1.5 | n/a | MET | 0 |
| AC.L2-3.1.6 | Non-Privileged Account Use | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.6 (E-003); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.7 | Privileged Functions | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.7 (E-017, E-023); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.8 | Unsuccessful Logon Attempts | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.8 (E-027); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.9 | Privacy &amp; Security Notices | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.9 (E-027); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.10 | Session Lock | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.10 (E-027); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.11 | Session Termination | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.11 (E-006, E-027); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.12 | Control Remote Access | 5 | MET | 0 | MET | 0 | No | Agree. Enclosed record: 26 employees have VPN access, equal to the 26 approved teleworkers. All have Duo. | 05 User and MFA export; 02 SSP 3.1.12 | n/a | MET | 0 |
| AC.L2-3.1.13 | Remote Access Confidentiality | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.13 (E-006, E-052); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.14 | Remote Access Routing | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.14 (E-007); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.15 | Privileged Remote Access | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.15 (E-006, E-033); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.16 | Wireless Access Authorization | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.16 (E-008); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.17 | Wireless Access Protection | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.17 (E-008); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.18 | Mobile Device Connection | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.18 (E-009, E-010); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.19 | Encrypt CUI on Mobile | 3 | MET | 0 | MET | 0 | No | Agree. Enclosed record: BitLocker is On for all 35 laptops in the export. | 06 Endpoint export | n/a | MET | 0 |
| AC.L2-3.1.20 | External Connections | 1 | NOT MET | 1 | NOT MET | 1 | Reason | Agree NOT MET, 1 point, for the three customer portals. Two corrections. (1) This requirement may never be carried on a Level 2 POA&amp;M, so it must be closed before signing. (2) CertBridge does need action. It is itself a cloud service holding CUI. AWS GovCloud's FedRAMP High covers the hosting, … | 09 CertBridge letter, "Hosting", "Our own program", "Contract terms"; 02 SSP section 5 (wrongly shows "High, inherited"); 01 Evidence E-011 | No (barred by name) | MET once WP-07 and WP-10 are complete | 0 |
| AC.L2-3.1.21 | Portable Storage Use | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.21 (E-034, E-036); 02 SSP | n/a | MET | 0 |
| AC.L2-3.1.22 | Control Public Information | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.1.22 (E-012); 02 SSP | n/a | MET | 0 |
| AT.L2-3.2.1 | Role-Based Risk Awareness | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.2.1 (E-013, E-014); 02 SSP | n/a | MET | 0 |
| AT.L2-3.2.2 | Role-Based Training | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.2.2 (E-013, E-014); 02 SSP | n/a | MET | 0 |
| AT.L2-3.2.3 | Insider Threat Awareness | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.2.3 (E-015); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.1 | System Auditing | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.1 (E-016, E-017); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.2 | User Accountability | 3 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.2 (E-016, E-017); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.3 | Event Review | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.3 (E-016); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.4 | Audit Failure Alerting | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.4 (E-017); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.5 | Audit Correlation | 5 | MET | 0 | NOT MET | 5 | Determination | The assessment and the SSP say ICT reviews and correlates the logs every week and that the requirement is inherited. ICT's own responsibility matrix assigns review, analysis, correlation and reporting to the Customer and records "Managed Log Review: not subscribed". No record shows SCM doing it … | 04 Responsibility matrix rev 5, row 3.3.5 and Services tab ("Collect and Retain tier"; "Managed Log Review: Not subscribed"); 02 SSP 3.3.5; 11 Work plan WP-11 | No (5 points) | MET once WP-11 is running and the first weekly reports are on file | 0 |
| AU.L2-3.3.6 | Reduction &amp; Reporting | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.6 (E-018); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.7 | Authoritative Time Source | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.7 (E-021); 02 SSP | n/a | MET | 0 |
| AU.L2-3.3.8 | Audit Protection | 1 | NOT MET | 1 | MET | 0 | Determination | The assessor found the retention lock and roles in order and failed the requirement only because LogHarbor has no FedRAMP authorization. That is required of a cloud provider that handles CUI. LogHarbor holds event metadata only: security protection data, not CUI. It is assessed as a Security … | 01 Evidence E-054 remarks and assessor note to 3.3.8; 02 SSP 3.3.8 and section 5; 03 Inventory CLD-LOGH | n/a | MET | 0 |
| AU.L2-3.3.9 | Audit Management | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.3.9 (E-017); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.1 | System Baselining | 5 | MET | 0 | MET | 0 | No | Agree. Enclosed record: All 124 devices in the export are in the inventory. The inventory exists and is maintained; the wrong category on three PCs is scored under 3.14.1 and must be corrected. | 03 Inventory; 06 Endpoint export | n/a | MET | 0 |
| CM.L2-3.4.2 | Security Configuration Enforcement | 5 | MET | 0 | MET | 0 | No | Agree. Enclosed record: Baseline profile is applied to all 124 devices in the export. | 06 Endpoint export | n/a | MET | 0 |
| CM.L2-3.4.3 | System Change Management | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.3 (E-019, E-022); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.4 | Security Impact Analysis | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.4 (E-022); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.5 | Access Restrictions for Change | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.5 (E-003, E-019, E-042); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.6 | Least Functionality | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.6 (E-021); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.7 | Nonessential Functionality | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.7 (E-019, E-021, E-046); 02 SSP | n/a | MET | 0 |
| CM.L2-3.4.8 | Application Execution Policy | 5 | MET | 0 | NOT MET | 5 | Determination | The policy is assigned to every device, but on 109 of the 124 in the export (108 of the 123 in service) it is in Audit mode: it records unauthorized programs and lets them run. Only 15 enforce. OPA-2026-02 does not cure this. A temporary deficiency arises after a requirement has been implemented; … | 06 Endpoint export, app\_control\_mode (Audit 109, Enforced 15); 12 Register OPA-2026-02, "Condition" and 04/10/2026 entry | No (5 points) | MET once WP-09 is complete | 0 |
| CM.L2-3.4.9 | User-Installed Software | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.4.9 (E-010, E-023); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.1 | Identification | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.1 (E-003, E-026); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.2 | Authentication | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.2 (E-026, E-027); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.3 | Multifactor Authentication | 5 | MET | 0 | NOT MET | 3 | Determination | Duo is in place for all 71 enclave users, 26 VPN users and 7 named administrators (the emergency account uses a FIDO2 key). The 47 business network users sign in with a password only. The assessor excused them because they "do not use CUI Assets". The sweep shows otherwise: the 11 Quoting staff … | 05 User and MFA export (47 "Not enrolled", "Not assigned"); 07 Discovery sweep, FS02 Quotes; 02 SSP section 2 step 2 and Appendix B | No (3 points) | MET once WP-12 is complete for all 47 | 0 |
| IA.L2-3.5.4 | Replay-Resistant Authentication | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.4 (E-021, E-026); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.5 | Identifier Reuse | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.5 (E-003); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.6 | Identifier Handling | 1 | MET | 0 | MET | 0 | No | Agree. Enclosed record: Every employee account was used within four days of the export. The sealed emergency account was last used 01/15/2026, past the 60-day rule, and is still enabled. That is sensible for an emergency account, but the exemption should be written into the procedure. | 05 User and MFA export; 02 SSP 3.5.6 | n/a | MET | 0 |
| IA.L2-3.5.7 | Password Complexity | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.7 (E-027); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.8 | Password Reuse | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.8 (E-027); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.9 | Temporary Passwords | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.9 (E-003); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.10 | Cryptographically-Protected Passwords | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.10 (E-026); 02 SSP | n/a | MET | 0 |
| IA.L2-3.5.11 | Obscure Feedback | 1 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.5.11 (E-026); 02 SSP | n/a | MET | 0 |
| IR.L2-3.6.1 | Incident Handling | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.6.1 (E-028, E-056); 02 SSP | n/a | MET | 0 |
| IR.L2-3.6.2 | Incident Reporting | 5 | MET | 0 | MET | 0 | No | Agree. Accepted: the assessor's record. SSP describes the control and nothing enclosed contradicts it. | 01 Assessment, row 3.6.2 (E-028, E-029); 02 SSP | n/a | MET | 0 |
| IR.L2-3.6.3 | Incident Response Testing | 1 | MET | 0 | NOT MET | 1 | Determination | The requirement is to test the capability. What was examined is a draft package (v0.3) for an exercise to be held on 06/17/2026. The index says it is the first exercise, with no earlier record. A planned test is not a test. | 01 Evidence E-030 (status Draft; remarks); 11 Work plan WP-04 | Yes (1 point) | NOT MET | 1 |

… (56 more rows in the original file)

**Sheet: POA&amp;M at signing**

| Plan of action and milestones as it should stand on June 26, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Replaces the POA&amp;M in assessment v1.3. Four one-point items, all permitted. Every item must be closed, and the closeout assessment done, within 180 days of the status date: by December 23, 2026 if you sign on June 26. |   |   |   |   |   |   |   |   |   |
| Item | Requirement | Weakness | Points | Corrective action | Owner | Milestones | IT hours | Scheduled completion | Proof of closure |
| P-01 | AC.L2-3.1.3 | No sensitivity labels or data loss prevention on outbound e-mail, so approved CUI flows are not enforced for attachments. | 1 | Configure labels and DLP rules in GCC High (WP-14). Licenses are already held. Brought forward from January 29, 2027, which is after the 180-day limit. | Latoya Vandenberg | 07/10 start; 07/24 rules tested in report-only mode; 07/31 blocking on. | 60 | 2026-07-31 | Policy export; test message with a labelled attachment blocked and logged. |
| P-05 | RA.L2-3.11.3 | Six medium findings on networked printers are past the 90-day limit (oldest 141 days at assessment). | 1 | Update firmware on six printers (WP-03), Zone 2 printers first. | Latoya Vandenberg | 07/01 four Zone 2 printers; 07/03 two front office printers; rescan. | 14 | 2026-07-03 | Scan report showing the six findings closed. |
| P-07 | SC.L2-3.13.13 | No rules or monitoring for Java, JavaScript in PDF files or ActiveX. | 1 | Define the rules, set them in Intune and monitor (WP-06). | Cheyenne Ford | 07/06 rules approved; 07/07 profiles applied and reporting. | 8 | 2026-07-07 | Approved rule set; Intune profile report. |
| P-09 | IR.L2-3.6.3 | The incident response capability has never been tested. (New item; not on the assessor's POA&amp;M.) | 1 | Approve the exercise package and hold the tabletop exercise (WP-04), moved from June 17 so that its 10 hours do not delay signing. | Clyde Henderson | 07/02 package approved as v1.0; 07/09 exercise held; after-action report within a week. | 10 | 2026-07-09 | Attendance record, exercise notes and after-action report. Report due 07/16. |
| Total |   |   | 4 |   |   |   | 92 |   |   |
| Hours check: from June 29, 32 hours a week gives 160 hours by July 31 against the 92 needed. July 3 is counted as a working day, as in the issued plan. Scheduled dates leave room for slippage. |   |   |   |   |   |   |   |   |   |
| Then: closeout self-assessment of the four items, result entered in SPRS and a second affirmation. Target August 14, 2026. Status becomes Final Level 2 (Self), and the status date stays as first entered. |   |   |   |   |   |   |   |   |   |
| What becomes of the assessor's eight POA&amp;M items |   |   |   |   |   |   |   |   |   |
| Item | Requirement | Disposition | Points | Why |   |   |   |   |   |
| P-01 | AC.L2-3.1.3 | Keep, earlier date | 1 | Permitted. January 29, 2027 is past the 180-day limit; moved to July 31, 2026. The 17 files on FS02 are cleared before signing. |   |   |   |   |   |
| P-02 | AC.L2-3.1.20 | Close before signing | 1 | Barred by name from a Level 2 POA&amp;M. Widened to take in CertBridge. |   |   |   |   |   |
| P-03 | AU.L2-3.3.8 | Withdraw | 0 | Requirement is MET. LogHarbor holds no CUI, so FedRAMP authorization is not required. Saves 56 hours and \$48,600. |   |   |   |   |   |
| P-04 | MP.L2-3.8.8 | Close before signing | 3 | Worth 3 points, not 1, so it cannot be carried. |   |   |   |   |   |
| P-05 | RA.L2-3.11.3 | Keep | 1 | Permitted. |   |   |   |   |   |
| P-06 | SC.L2-3.13.11 | Withdraw; keep OPA-2026-01 | 0 | Requirement is MET as a temporary deficiency. Returning to 7.4.5 would restore a flaw under active attack. Saves 12 hours. |   |   |   |   |   |
| P-07 | SC.L2-3.13.13 | Keep | 1 | Permitted. |   |   |   |   |   |
| P-08 | SI.L2-3.14.2 | Withdraw | 0 | Requirement is MET as an enduring exception for test equipment documented in the SSP. Had it been a true 5-point gap, it could not have been carried. Saves 40 hours and \$31,400. |   |   |   |   |   |

**Sheet: Before signing**

| What must be finished before you sign |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every item must be closed, with its proof on file, on the day of signing. Items 1 to 7 are scored requirements that may not be left open; 8 and 9 are conditions outside the score. |   |   |   |   |   |   |   |   |
| No. | Item | Points | What to do | Proof to see before signing | Owner | Finish by | IT hours | Cost (\$) |
| 1 | Audit log review<br>AU.L2-3.3.5 (WP-11) | 5 | Sign change order CO-07 by June 5 so that ICT can start weekly reviews on June 15. Amend the responsibility matrix to match. Name the SCM person who receives and acts on the reports. | Signed CO-07; matrix rev 6; weekly review reports for June 15 and June 22 with SCM's initials. | Latoya Vandenberg | 2026-06-22 | 6 | 9800 |
| 2 | Application control<br>CM.L2-3.4.8 (WP-09) | 5 | Move the 108 in-service devices still in Audit mode to Enforced, in three rings one week apart: June 1, June 8, June 15. New Report Room PCs go in as Enforced. | Fresh endpoint export: every in-service device "Enforced". Test: an unapproved program is blocked. | Latoya Vandenberg | 2026-06-18 | 36 | 0 |
| 3 | Report Room PCs<br>SI.L2-3.14.1 (WP-13) | 5 | Replace SCM-WS-061 to 063 with the Windows 11 units arriving June 12. Wipe the old drives. Reclassify as CUI Assets. | Fresh endpoint export; inventory; media log entries. | Lisa Jordan / IT | 2026-06-19 | 10 | 4350 |
| 4 | Multifactor sign-in<br>IA.L2-3.5.3 (WP-12) | 3 | Extend Duo at Windows logon to all 47 business network users. Start with the 11 Quoting staff. | Fresh MFA export: no employee "Not enrolled" or "Not assigned". | Latoya Vandenberg | 2026-06-24 | 30 | 2100 |
| 5 | Pool USB drives<br>MP.L2-3.8.8 (WP-08) | 3 | Tag, assign and register the 14 drives; revise the Media Protection Policy to forbid drives without an identifiable owner. | Register with 14 named owners; approved policy revision. | Lisa Jordan | 2026-06-26 | 12 | 0 |
| 6 | Visitor escorts<br>PE.L2-3.10.3 | 1 | Re-issue the escort rule now. Front desk admits no one to Zone 2 until an escort's number is written in the log; tell the gas and uniform vendors. Facility Security Manager checks the log weekly. | Dated instruction; visitor log from the instruction to the day of signing with an escort for every Zone 2 visit; weekly check initials. | Clyde Henderson | 2026-06-26 | 0 | 0 |
| 7 | Customer portals<br>AC.L2-3.1.20 (WP-07) | 1 | Record terms of use and written authorization for the three portals in the External Systems Register. The customers have already sent their terms. | Approved register showing terms and authorization for each portal. | Clyde Henderson / IT | 2026-06-03 | 6 | 0 |
| 8 | CertBridge<br>(WP-10) | Gate | Give customers notice June 1. After 10 business days, move drawing exchange to the GCC High customer site (June 16). Keep copies of records SCM must retain, then close the tenant (June 22). CertBridge purges within two business days. | Customer notice; deletion certificate from CertBridge (due June 24); register and SSP updated. | Lisa Jordan / IT | 2026-06-24 | 22 | 0 |
| 9 | SSP, inventory and assessment | Gate | (a) Move the 17 drawings from FS02 to FS01 and check FS02 again. (b) Correct and approve the SSP: CertBridge removed (section 5); log review (3.3.5); Report Room PCs; MFA for all users (3.5.3); FS02 and the 11 Quoting PCs treated as CUI Assets; whether the front office where Quoting works is a … | New FS02 sweep with no customer drawings; SSP v3.3 signed; register print; self-assessment v1.4 showing 106 and the four open items. | Latoya Vandenberg / Quoting | 2026-06-26 | 0 | 0 |
|   | Total | 23 |   |   |   |   | 122 | 16250 |
| Items 6 and 9 carry no IT hours in the work plan. I assume Quoting staff move their own 17 files and that the repeat sweep and fresh exports fit in the 6.0 unallocated hours on June 26. |   |   |   |   |   |   |   |   |
| If the work slips: the 14 pool drives could be withdrawn from use and programs moved over the network instead. With the policy revision, that could close item 5 with fewer hours. The Laboratory Manager would have to confirm it is workable. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Re-ordered work plan: June 1 to June 26 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Built from Ms. Vandenberg's hours and rules: 6.4 hours a working day, nothing before June 1, June 19 a working day, tasks may be split and reordered. Hours per task per day. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | WP-07<br>Portals | WP-08<br>USB drives | WP-09<br>Application control | WP-10<br>CertBridge | WP-11<br>Log review | WP-12<br>MFA | WP-13<br>Report Room PCs | Used | Free | Fixed points |
| 2026-06-01 | Mon |   |   | 5.4 | 1 |   |   |   | 6.4 | 0 | Ring 1 starts. CertBridge notice goes to customers. |
| 2026-06-02 | Tue |   |   | 6.4 |   |   |   |   | 6.4 | 0 |   |
| 2026-06-03 | Wed | 6 |   | 0.2 |   | 0.2 |   |   | 6.4 | 0 |   |
| 2026-06-04 | Thu |   |   |   |   | 1.8 | 4.6 |   | 6.4 | 0 |   |
| 2026-06-05 | Fri |   |   |   |   |   | 6.4 |   | 6.4 | 0 | Last day to sign CO-07. Reply to Kestrel Ridge due. |
| 2026-06-08 | Mon |   |   | 6.4 |   |   |   |   | 6.4 | 0 | Ring 2 starts. |
| 2026-06-09 | Tue |   |   | 5.6 | 0.8 |   |   |   | 6.4 | 0 |   |
| 2026-06-10 | Wed |   |   |   | 6.4 |   |   |   | 6.4 | 0 |   |
| 2026-06-11 | Thu |   |   |   |   |   | 6.4 |   | 6.4 | 0 |   |
| 2026-06-12 | Fri |   |   |   |   | 2 | 4.4 |   | 6.4 | 0 | Windows 11 units arrive. |
| 2026-06-15 | Mon |   |   | 4.4 |   | 2 |   |   | 6.4 | 0 | Ring 3 starts. First weekly log review. Tenth business day after notice. |
| 2026-06-16 | Tue |   |   |   | 6.4 |   |   |   | 6.4 | 0 | CertBridge cutover. |
| 2026-06-17 | Wed |   |   | 5.4 | 1 |   |   |   | 6.4 | 0 | (Tabletop exercise moved from this day to July 9.) |
| 2026-06-18 | Thu |   |   | 2.2 |   |   |   | 4.2 | 6.4 | 0 |   |
| 2026-06-19 | Fri |   |   |   | 0.6 |   |   | 5.8 | 6.4 | 0 |   |
| 2026-06-22 | Mon |   |   |   | 5.8 |   | 0.6 |   | 6.4 | 0 | CertBridge tenant closed. Second weekly log review. |
| 2026-06-23 | Tue |   |   |   |   |   | 6.4 |   | 6.4 | 0 |   |
| 2026-06-24 | Wed |   | 5.2 |   |   |   | 1.2 |   | 6.4 | 0 | CertBridge purge complete; deletion certificate due. |
| 2026-06-25 | Thu |   | 6.4 |   |   |   |   |   | 6.4 | 0 |   |
| 2026-06-26 | Fri |   | 0.4 |   |   |   |   |   | 0.4 | 6 | Last IT work done early in the day. Fresh exports, final check, SIGN. |
| Total |   | 6 | 12 | 36 | 22 | 6 | 30 | 10 | 122 | 6 |   |
| Work plan |   | 6 | 12 | 36 | 22 | 6 | 30 | 10 | 122 |   | Hours in the issued plan; must equal the line above. |
| What sets the date |   |   |   |   |   |   |   |   |   |   |   |
| 19.0625 | working days needed for the hours that must come first. The 20th working day from June 1 is June 26. |   |   |   |   |   |   |   |   |   |   |
| 20.625 | working days if the June 17 tabletop exercise stays where it is: finish June 29, one day before the award. |   |   |   |   |   |   |   |   |   |   |
| In the order issued, the last of these tasks (WP-13) would finish on July 27, four weeks after the award date. |   |   |   |   |   |   |   |   |   |   |   |
| All fourteen work plan tasks |   |   |   |   |   |   |   |   |   |   |   |
| Task | Hours | Task name |   |   | Issued finish | Cost (\$) | Decision |   | New finish |   | Reason |
| WP-01 | 12 | Return firewalls to 7.4.5 |   |   | 06/02 | 0 | Cancel |   | n/a |   | Would restore a flaw under active attack; requirement is MET. |
| WP-02 | 40 | Malware gateway for VLAN 40 |   |   | 06/11 | 31400 | Cancel |   | n/a |   | Documented exception for test equipment; requirement is MET. |
| WP-03 | 14 | Printer firmware |   |   | 06/15 | 0 | After signing |   | 07/03 |   | POA&amp;M item P-05. |
| WP-04 | 10 | Tabletop exercise |   |   | 06/17 | 0 | After signing |   | 07/09 |   | POA&amp;M item P-09. The plan says it may be moved. |
| WP-05 | 56 | Replace LogHarbor |   |   | 06/29 | 48600 | Cancel |   | n/a |   | LogHarbor holds no CUI; requirement is MET. |
| WP-06 | 8 | Mobile code rules |   |   | 06/30 | 0 | After signing |   | 07/07 |   | POA&amp;M item P-07. |
| WP-07 | 6 | Customer portals |   |   | 07/01 | 0 | Before signing |   | 06/03 |   | May not be carried on a POA&amp;M. |
| WP-08 | 12 | Pool USB drives |   |   | 07/03 | 0 | Before signing |   | 06/26 |   | 3 points; may not be carried. |
| WP-09 | 36 | Application control |   |   | 07/13 | 0 | Before signing |   | 06/18 |   | 5 points; may not be carried. |
| WP-10 | 22 | CertBridge to GCC High |   |   | 07/16 | 0 | Before signing |   | 06/24 |   | CUI may not be in this service when you sign. |
| WP-11 | 6 | Managed log review |   |   | 07/17 | 9800 | Before signing |   | 06/22 |   | 5 points; may not be carried. |
| WP-12 | 30 | Duo for 47 users |   |   | 07/24 | 2100 | Before signing |   | 06/24 |   | 3 points; may not be carried. |
| WP-13 | 10 | Report Room PCs |   |   | 07/27 | 4350 | Before signing |   | 06/19 |   | 5 points; may not be carried. |
| WP-14 | 60 | E-mail labels and DLP |   |   | 01/29/2027 | 0 | After signing |   | 07/31 |   | POA&amp;M item P-01. Issued date is past the 180-day limit. |
| Before signing | 122 |   |   |   |   | 16250 |   |   |   |   |   |
| After signing | 92 |   |   |   |   | 0 |   |   |   |   |   |
| Cancelled | 108 |   |   |   |   | 80000 |   |   |   |   |   |

**Sheet: Record tests**

| Record tests behind the differences |   |   |   |   |   |
|---|---|---|---|---|---|
| Each list can be checked against the enclosed file named beside it. |   |   |   |   |   |
| A. Customer technical files on FS02 (file 07): 17 of 43 hits |   |   |   |   |   |
| Hit | Folder | File | Modified | Owner | Marking found |
| DS-2604-0400 | \\\\SCM-FS02\\Quotes\\2025\\RFQ-25-1183\_VND | VND-40718\_revB.pdf | 2025-11-18 | scm1191 (Quoting) | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0182 | \\\\SCM-FS02\\Quotes\\2025\\RFQ-25-1183\_VND | VND-40718\_revB.step | 2025-11-12 | scm1191 (Quoting) | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0278 | \\\\SCM-FS02\\Quotes\\2025\\RFQ-25-1183\_VND | VND-40719\_rev-.pdf | 2025-11-12 | scm1191 (Quoting) | CUI//SP-CTI  SEEKER HOUSING |
| DS-2604-0127 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0027\_ATG | ATG-88213\_revC.pdf | 2026-01-17 | scm1160 (Quoting) | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0276 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0027\_ATG | ATG-88214\_revA.pdf | 2026-01-19 | scm1160 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0303 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0027\_ATG | ATG-88214\_revA.step | 2026-01-16 | scm1160 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0003 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0027\_ATG | ATG-SOW\_attach2.pdf | 2026-01-19 | scm1160 (Quoting) | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0404 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0061\_KRS | KRS-52260\_revD.pdf | 2026-02-11 | scm1047 (Quoting) | CUI//SP-CTI  NOZZLE INSERT |
| DS-2604-0185 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0061\_KRS | KRS-52261\_revD.pdf | 2026-02-10 | scm1047 (Quoting) | CUI//SP-CTI  THREAD PLUG |
| DS-2604-0113 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0061\_KRS | KRS-52261\_revD.step | 2026-02-15 | scm1047 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0176 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0094\_HRP | HRP-19077\_revA.tif | 2026-03-15 | scm1206 (Quoting) | CUI//SP-CTI  SENSOR BRACKET |
| DS-2604-0199 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0094\_HRP | HRP-19078\_revA.tif | 2026-03-15 | scm1206 (Quoting) | CUI//SP-CTI  TEST SET CHASSIS |
| DS-2604-0217 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61302\_rev-.pdf | 2026-04-13 | scm1206 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0381 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61303\_rev-.pdf | 2026-04-08 | scm1206 (Quoting) | CUI//SP-CTI  RF COUPLER |
| DS-2604-0027 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61303\_rev-.step | 2026-04-12 | scm1206 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0374 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61310\_testset\_layout.pdf | 2026-04-10 | scm1206 (Quoting) | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0031 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61310\_tolerance\_notes.docx | 2026-04-08 | scm1206 (Quoting) | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| The other 26 hits are not CUI: 12 training items, 9 blank forms, 3 finance documents, 2 sent quotes stating they contain no CUI. FS01, LIMS01 and GCC High hits (369) are where CUI is expected. |   |   |   |   |   |
| B. Zone 2 visits without an escort (file 08): 5 of 119 |   |   |   |   |   |
| Log no. | Company | Purpose | Date | In / Out | Remark in log |
| 26-0098 | Tri-County Gas &amp; Welding Supply | Cylinder delivery, gas cage | 2026-02-24 | 15:24 / 15:56 | Regular driver, knows the way |
| 26-0115 | Corona Uniform Service | Uniform exchange, locker room by Lab D | 2026-03-05 | 11:09 / 11:28 | Regular, not escorted |
| 26-0140 | Corona Uniform Service | Uniform exchange, locker room by Lab D | 2026-03-19 | 13:59 / 14:34 | Regular, not escorted |
| 26-0162 | Tri-County Gas &amp; Welding Supply | Cylinder delivery, gas cage | 2026-03-31 | 12:50 / 13:06 | Regular driver, knows the way |
| 26-0182 | Corona Uniform Service | Uniform exchange, locker room by Lab D | 2026-04-09 | 15:29 / 16:03 | Regular, not escorted |
| Blank escort entries on Zone 1 visits are not findings: the SSP requires no escort there. January, the only month sampled by the assessor, has no failures. |   |   |   |   |   |
| C. Devices behind on updates (files 06 and 03) |   |   |   |   |   |
| Device | Use | System | Last update | Inventory category | Finding |
| SCM-WS-061 | Drawing review and certificate writing (shared), Report Room 114 | Windows 10 Pro 22H2 | 2025-10-15 | Specialized Asset | Wrong category; should be CUI Asset. Out of support. |
| SCM-WS-062 | Drawing review and certificate writing (shared), Report Room 114 | Windows 10 Pro 22H2 | 2025-10-16 | Specialized Asset | Wrong category; should be CUI Asset. Out of support. |
| SCM-WS-063 | Drawing review and certificate writing (shared), Report Room 114 | Windows 10 Pro 22H2 | 2025-10-17 | Specialized Asset | Wrong category; should be CUI Asset. Out of support. |
| SCM-LT-019 | Formerly Engineering | Windows 11 Pro 24H2 | 2026-02-12 | CUI Asset (Retired) | Not a finding. Retired 03/03/2026, drive wiped, log MS-2026-006. |
| D. Application control (file 06) |   |   |   |   |   |
| Mode | Devices in export | Of which in service |   |   |   |
| Audit (not blocking) | 109 | 108 |   |   |   |
| Enforced (blocking) | 15 | 15 |   |   |   |
| Total | 124 | 123 |   |   |   |
| E. Employees without multifactor sign-in (file 05): 47 of 118 |   |   |   |   |   |
| Employees | Department |   |   |   |   |
| 11 | Quoting and Sales (hold CUI on FS02) |   |   |   |   |
| 10 | Shipping and Receiving |   |   |   |   |
| 8 | Customer Service |   |   |   |   |
| 6 | Finance |   |   |   |   |
| 5 | Facilities |   |   |   |   |
| 4 | Field Scheduling |   |   |   |   |
| 3 | Human Resources |   |   |   |   |
| 47 | Total |   |   |   |   |
| F. The SPRS score of 110 dated 02/14/2024 (file 10): what the records show for that date |   |   |   |   |   |
| Requirement | What the record says | Source | Points |   |   |
| IA.L2-3.5.3 | Duo introduced 08/19/2024. "Passwords only before that date." | 02 SSP revision history, v2.0 | 5 |   |   |
| CM.L2-3.4.8 | "No allow list or deny list was in force before" 01/12/2026. | 12 Register OPA-2026-02 | 5 |   |   |
| IR.L2-3.6.3 | First exercise is planned for June 2026; no earlier record on file. | 01 Evidence E-030 | 1 |   |   |
| Highest possible score on these records |   |   | 99 |   |   |
| This is an upper limit, not a re-score. I have not reviewed the 2024 assessment. For Ms. Mendoza. |   |   |   |   |   |

**Sheet: Basis and limits**

| Basis, assumptions and limits |   |
|---|---|
| 1 | Rules applied: 32 CFR Part 170 (CMMC), chiefly 170.4 (definitions of enduring exception, temporary deficiency, status date), 170.16 (Level 2 self-assessment, cloud and other service providers), 170.19 (scoping), 170.21 (POA&amp;M) and 170.24 (scoring); NIST SP 800-171 Rev. 2; DFARS 252.204-7012 and … |
| 2 | Conditional Level 2 (Self) requires (a) a score of at least 80%, that is 88 of 110; (b) nothing worth more than 1 point left open, except 3.13.11 at 3 points or less; and (c) none of these left open: 3.1.20, 3.1.22, 3.10.3, 3.10.4, 3.10.5, 3.12.4. POA&amp;M items must be closed within 180 days of … |
| 3 | Work was done from the twelve enclosed files only. No one was interviewed and no system was tested. Where an indexed document is not enclosed, I relied on the index for its existence and status and on the assessor's record of what he saw, as you allowed. |
| 4 | Exports are dated April 24, 2026. I rely on your statement that nothing material has changed since. |
| 5 | The June 26 column is a forecast. It holds only if each item on "Before signing" is complete and its proof has been seen. Fresh exports should be run that day. |
| 6 | "10 business days notice" is counted from June 1; the tenth business day is June 15 and cutover is planned for June 16. |
| 7 | All 47 business network users are included in MFA. Covering only the 11 Quoting staff would leave ordinary domain users on password-only network access, and the work plan gives no separate hours for a smaller group. |
| 8 | If a later assessor refused the temporary deficiency on 3.13.11, the score would be 3 points lower (80 today, 103 on June 26). The item could then be carried on the POA&amp;M, and you could still sign on June 26. The certificate listing, expected in Q3 2026, would have to arrive by December 23. |
| 9 | Costs are those in the work plan. No hours or costs are given there for moving the 17 files, revising the SSP, re-issuing the assessment or the escort rule; I have treated these as staff time outside project hours. |
| 10 | Kestrel Ridge expects Level 2 (C3PAO) for the first option year. An outside assessor will test the same points again, including the two exceptions I have scored as MET. |
