# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_SCM\_L2\_Self-Assessment\_v1.3.xlsx

[Open the file](inputs/01_SCM_L2_Self-Assessment_v1.3.xlsx) · Excel workbook, 25 KB

**Sheet: Summary**

| CMMC Level 2 self-assessment |   |
|---|---|
| Organization seeking assessment | Sycamore Canyon Metrology, Inc., 6480 Arroyo Crest Drive, Riverside, CA 92507 |
| CAGE code | 7Q4M2 |
| Assessment type | Level 2 (Self), 110 requirements of NIST SP 800-171 Rev. 2 |
| Prepared by | Russell Delgado, Compliance Consultant, Inland Crest Technologies (ICT) |
| Assisted by | Cheyenne Ford, Service Engineer, ICT |
| Assessment dates | 04/20/2026 to 04/30/2026 |
| Version | 1.3, issued 05/04/2026 |
| Scope | CUI enclave and supporting systems as described in SSP v3.2, section 3 |
| Requirements met | 102 |
| Requirements not met | 8 |
| Points deducted | 16 |
| Score | 94 of 110 |
| Status proposed | Conditional Level 2 (Self) |
| Basis for status | The score is 85% of 110, above the 80% minimum. The eight open items are all carried on the POA&amp;M, so the affirmation can be signed on 05/29/2026. |
| Method | Examine, interview and test, using NIST SP 800-171A. Samples and documents are listed on the Evidence tab. |
| Asset treatment | CUI Assets and Security Protection Assets assessed. Contractor Risk Managed Assets and Specialized Assets reviewed in the SSP. |

**Sheet: Requirements**

| Determinations by requirement |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Requirement | Title | Requirement text | Value | Responsible | Determination | Deduction | Evidence | Assessor notes |
| AC.L2-3.1.1 | Authorized Access Control \[CUI Data\] | Limit system access to authorized users, processes acting on behalf of authorized users, and devices (including other systems). | 5 | Shared | MET | 0 | E-002, E-003, E-004 | Sampled 12 HR-12 requests against AD. All approved before creation. Service account list matches the directory. |
| AC.L2-3.1.2 | Transaction &amp; Function Control \[CUI Data\] | Limit system access to the types of transactions and functions that authorized users are permitted to execute. | 5 | SCM | MET | 0 | E-002, E-004 | Role groups compared with Appendix B of the SSP; no unexpected members. LIMS role test performed with a Technician account. |
| AC.L2-3.1.3 | Control CUI Flow | Control the flow of CUI in accordance with approved authorizations. | 1 | SCM | NOT MET | 1 | E-001, E-007, E-047 | Flow rules at the firewall are in place. No label or DLP control on outbound e-mail, so approved flows cannot be enforced for attachments. NOT MET. Discovery sweep DS-2026-04 was also reviewed; hits outside FS01 are training material and blank templates. |
| AC.L2-3.1.4 | Separation of Duties | Separate the duties of individuals to reduce the risk of malevolent activity without collusion. | 1 | SCM | MET | 0 | E-003, E-022 | Change sample of 10 shows requester, approver and implementer are different people. |
| AC.L2-3.1.5 | Least Privilege | Employ the principle of least privilege, including for specific security functions and privileged accounts. | 3 | Shared | MET | 0 | E-003, E-004 | Local administrators group checked on 15 endpoints; only the managed ICT group present. |
| AC.L2-3.1.6 | Non-Privileged Account Use | Use non-privileged accounts or roles when accessing nonsecurity functions. | 1 | SCM | MET | 0 | E-003 | Confirmed for all seven administrators. |
| AC.L2-3.1.7 | Privileged Functions | Prevent non-privileged users from executing privileged functions and capture the execution of such functions in audit logs. | 1 | Shared | MET | 0 | E-017, E-023 | Attempted elevation from a standard account; blocked, and the event was found in LogHarbor. |
| AC.L2-3.1.8 | Unsuccessful Logon Attempts | Limit unsuccessful logon attempts. | 1 | SCM | MET | 0 | E-027 | GPO report agrees with SSP. |
| AC.L2-3.1.9 | Privacy &amp; Security Notices | Provide privacy and security notices consistent with applicable CUI rules. | 1 | SCM | MET | 0 | E-027 | Banner seen on four workstations and at the VPN. |
| AC.L2-3.1.10 | Session Lock | Use session lock with pattern-hiding displays to prevent access and viewing of data after a period of inactivity. | 1 | SCM | MET | 0 | E-027 | Timer tested on three workstations at 10 minutes. |
| AC.L2-3.1.11 | Session Termination | Terminate (automatically) a user session after a defined condition. | 1 | Shared | MET | 0 | E-006, E-027 | VPN profile and GPO settings agree with SSP. |
| AC.L2-3.1.12 | Control Remote Access | Monitor and control remote access sessions. | 5 | Shared | MET | 0 | E-006, E-017 | Four monthly connection reports with Director of IT initials examined. |
| AC.L2-3.1.13 | Remote Access Confidentiality | Employ cryptographic mechanisms to protect the confidentiality of remote access sessions. | 5 | ICT | MET | 0 | E-006, E-052 | Cipher settings examined on FW01. See 3.13.11 for validation status. |
| AC.L2-3.1.14 | Remote Access Routing | Route remote access via managed access control points. | 1 | ICT | MET | 0 | E-007 | External scan shows no other remote access service. |
| AC.L2-3.1.15 | Privileged Remote Access | Authorize remote execution of privileged commands and remote access to security-relevant information. | 1 | Shared | MET | 0 | E-006, E-033 | Eight RMM sessions traced to tickets. |
| AC.L2-3.1.16 | Wireless Access Authorization | Authorize wireless access prior to allowing such connections. | 5 | Shared | MET | 0 | E-008 | Unregistered laptop refused on SCM-CORP. |
| AC.L2-3.1.17 | Wireless Access Protection | Protect wireless access using authentication and encryption. | 5 | ICT | MET | 0 | E-008 | Controller configuration examined. |
| AC.L2-3.1.18 | Mobile Device Connection | Control connection of mobile devices. | 5 | SCM | MET | 0 | E-009, E-010 | Intune conditional access rule tested with an unenrolled phone; refused. |
| AC.L2-3.1.19 | Encrypt CUI on Mobile | Encrypt CUI on mobile devices and mobile computing platforms. | 3 | SCM | MET | 0 | E-009, E-010, E-023 | BitLocker status On for every laptop in the endpoint export. |
| AC.L2-3.1.20 | External Connections \[CUI Data\] | Verify and control/limit connections to and use of external systems. | 1 | SCM | NOT MET | 1 | E-011, E-055 | Register v1.1 lists three customer portals used by the laboratory with no documented terms or authorization. NOT MET. CertBridge needs no action: hosted on AWS GovCloud, so FedRAMP High is inherited (E-055). |
| AC.L2-3.1.21 | Portable Storage Use | Limit use of portable storage devices on external systems. | 1 | SCM | MET | 0 | E-034, E-036 | Approvals seen. |
| AC.L2-3.1.22 | Control Public Information \[CUI Data\] | Control CUI posted or processed on publicly accessible systems. | 1 | SCM | MET | 0 | E-012 | Review log complete for four quarters. No CUI found on the site. |
| AT.L2-3.2.1 | Role-Based Risk Awareness | Ensure that managers, systems administrators, and users of organizational systems are made aware of the security risks associated with their activities and of the applicable policies, standards, and procedures related to the security of those systems. | 5 | SCM | MET | 0 | E-013, E-014 | 118 of 118 current employees complete for FY26. |
| AT.L2-3.2.2 | Role-Based Training | Ensure that personnel are trained to carry out their assigned information security-related duties and responsibilities. | 5 | Shared | MET | 0 | E-013, E-014 | Role training records present for 14 role holders and 11 quoting staff. |
| AT.L2-3.2.3 | Insider Threat Awareness | Provide security awareness training on recognizing and reporting potential indicators of insider threat. | 1 | SCM | MET | 0 | E-015 | Module content examined. |
| AU.L2-3.3.1 | System Auditing | Create and retain system audit logs and records to the extent needed to enable the monitoring, analysis, investigation, and reporting of unlawful or unauthorized system activity. | 5 | ICT | MET | 0 | E-016, E-017 | All in-scope sources reporting. Retention set to 365 days. |
| AU.L2-3.3.2 | User Accountability | Ensure that the actions of individual system users can be uniquely traced to those users, so they can be held accountable for their actions. | 3 | Shared | MET | 0 | E-016, E-017 | Traced five LIMS entries to individuals. |
| AU.L2-3.3.3 | Event Review | Review and update logged events. | 1 | SCM | MET | 0 | E-016 | January 2026 review record examined. |
| AU.L2-3.3.4 | Audit Failure Alerting | Alert in the event of an audit logging process failure. | 1 | ICT | MET | 0 | E-017 | Two silent-source tickets examined; both closed the same day. |
| AU.L2-3.3.5 | Audit Correlation | Correlate audit record review, analysis, and reporting processes for investigation and response to indications of unlawful, unauthorized, suspicious, or unusual activity. | 5 | ICT | MET | 0 | E-017, E-018 | Inherited from ICT. Dashboards examined and all sources are visible in one console. MET. |
| AU.L2-3.3.6 | Reduction &amp; Reporting | Provide audit record reduction and report generation to support on-demand analysis and reporting. | 1 | ICT | MET | 0 | E-018 | Report produced on request for one user over seven days. |
| AU.L2-3.3.7 | Authoritative Time Source | Provide a system capability that compares and synchronizes internal system clocks with an authoritative source to generate time stamps for audit records. | 1 | Shared | MET | 0 | E-021 | Offset under one second on six systems. |
| AU.L2-3.3.8 | Audit Protection | Protect audit information and audit logging tools from unauthorized access, modification, and deletion. | 1 | ICT | NOT MET | 1 | E-017, E-054 | Retention lock and roles are in order. LogHarbor is a cloud service provider and has no FedRAMP authorization, so it cannot be used in a CMMC environment. NOT MET. Replace with a FedRAMP Moderate product. |
| AU.L2-3.3.9 | Audit Management | Limit management of audit logging functionality to a subset of privileged users. | 1 | ICT | MET | 0 | E-017 | Role list examined. |
| CM.L2-3.4.1 | System Baselining | Establish and maintain baseline configurations and inventories of organizational systems (including hardware, software, firmware, and documentation) throughout the respective system development life cycles. | 5 | Shared | MET | 0 | E-019, E-021, E-025 | Baselines examined. Inventory dated April 2026. |
| CM.L2-3.4.2 | Security Configuration Enforcement | Establish and enforce security configuration settings for information technology products employed in organizational systems. | 5 | Shared | MET | 0 | E-021, E-023 | Baseline profile reported as applied on all managed endpoints. |
| CM.L2-3.4.3 | System Change Management | Track, review, approve or disapprove, and log changes to organizational systems. | 1 | Shared | MET | 0 | E-019, E-022 | Ten changes sampled. All approved. |
| CM.L2-3.4.4 | Security Impact Analysis | Analyze the security impact of changes prior to implementation. | 1 | Shared | MET | 0 | E-022 | Section completed on the ten sampled. |
| CM.L2-3.4.5 | Access Restrictions for Change | Define, document, approve, and enforce physical and logical access restrictions associated with changes to organizational systems. | 5 | Shared | MET | 0 | E-003, E-019, E-042 | Door report and administrator list agree with the plan. |
| CM.L2-3.4.6 | Least Functionality | Employ the principle of least functionality by configuring organizational systems to provide only essential capabilities. | 5 | Shared | MET | 0 | E-021 | Two servers and five workstations compared with the baseline. |
| CM.L2-3.4.7 | Nonessential Functionality | Restrict, disable, or prevent the use of nonessential programs, functions, ports, protocols, and services. | 5 | Shared | MET | 0 | E-019, E-021, E-046 | Port scan results agree with the approved list. |
| CM.L2-3.4.8 | Application Execution Policy | Apply deny-by-exception (blacklisting) policy to prevent the use of unauthorized software or deny-all, permit-by-exception (whitelisting) policy to allow the execution of authorized software. | 5 | SCM | MET | 0 | E-023, E-024, E-049 | Policy SCM-WDAC-01 is present on every managed endpoint. Remaining tuning is recorded as a temporary deficiency in OPA-2026-02, so the requirement is assessed as MET. |
| CM.L2-3.4.9 | User-Installed Software | Control and monitor user-installed software. | 1 | SCM | MET | 0 | E-010, E-023 | Install attempt from a standard account was blocked by the administrator prompt. |
| IA.L2-3.5.1 | Identification \[CUI Data\] | Identify system users, processes acting on behalf of users, and devices. | 5 | Shared | MET | 0 | E-003, E-026 | Directory sample agrees. |
| IA.L2-3.5.2 | Authentication \[CUI Data\] | Authenticate (or verify) the identities of users, processes, or devices, as a prerequisite to allowing access to organizational systems. | 5 | SCM | MET | 0 | E-026, E-027 | Default credential test against network devices found none. |
| IA.L2-3.5.3 | Multifactor Authentication | Use multifactor authentication for local and network access to privileged accounts and for network access to non-privileged accounts. | 5 | SCM | MET | 0 | E-005, E-026 | Duo export examined. All enclave users, all VPN users and all administrators enrolled. Remaining staff do not use CUI Assets and are outside the requirement. MET. |
| IA.L2-3.5.4 | Replay-Resistant Authentication | Employ replay-resistant authentication mechanisms for network access to privileged and nonprivileged accounts. | 1 | SCM | MET | 0 | E-021, E-026 | Settings examined. |
| IA.L2-3.5.5 | Identifier Reuse | Prevent reuse of identifiers for a defined period. | 1 | SCM | MET | 0 | E-003 | Number series examined. |
| IA.L2-3.5.6 | Identifier Handling | Disable identifiers after a defined period of inactivity. | 1 | SCM | MET | 0 | E-003, E-005 | Last four script reports examined. |
| IA.L2-3.5.7 | Password Complexity | Enforce a minimum password complexity and change of characters when new passwords are created. | 1 | SCM | MET | 0 | E-027 | GPO and filter settings agree. |
| IA.L2-3.5.8 | Password Reuse | Prohibit password reuse for a specified number of generations. | 1 | SCM | MET | 0 | E-027 | GPO setting agrees. |
| IA.L2-3.5.9 | Temporary Passwords | Allow temporary password use for system logons with an immediate change to a permanent password. | 1 | Shared | MET | 0 | E-003 | Reset ticket sample of five. |
| IA.L2-3.5.10 | Cryptographically-Protected Passwords | Store and transmit only cryptographically-protected passwords. | 5 | SCM | MET | 0 | E-026 | No cleartext protocols found in the port scan. |
| IA.L2-3.5.11 | Obscure Feedback | Obscure feedback of authentication information. | 1 | SCM | MET | 0 | E-026 | Observed. |
| IR.L2-3.6.1 | Incident Handling | Establish an operational incident-handling capability for organizational systems that includes preparation, detection, analysis, containment, recovery, and user response activities. | 5 | Shared | MET | 0 | E-028, E-056 | Plan v3.3 approved. Roles known to those interviewed. |
| IR.L2-3.6.2 | Incident Reporting | Track, document, and report incidents to designated officials and/or authorities both internal and external to the organization. | 5 | SCM | MET | 0 | E-028, E-029 | Four minor incidents logged in the past year. Certificate valid to 2027. |
| IR.L2-3.6.3 | Incident Response Testing | Test the organizational incident response capability. | 1 | SCM | MET | 0 | E-028, E-030 | Tabletop package IR-TTX-2026 examined. Scenario, injects and participant list are suitable. MET. |
| MA.L2-3.7.1 | Perform Maintenance | Perform maintenance on organizational systems. | 3 | Shared | MET | 0 | E-031, E-032 | Log complete for January to April 2026. |

… (52 more rows in the original file)

**Sheet: POA&amp;M**

| Plan of action and milestones, opened from the February 2026 gap review and updated 05/04/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Requirement | Weakness | Points | Planned action | Owner | Work plan ref | Scheduled completion | Status |
| P-01 | AC.L2-3.1.3 | No labels or data loss prevention on outbound e-mail | 1 | Configure labels and DLP rules in GCC High | Latoya Vandenberg | WP-14 | 2027-01-29 | Open |
| P-02 | AC.L2-3.1.20 | Three customer portals used without documented terms or authorization | 1 | Obtain terms; authorize in register | Clyde Henderson | WP-07 | 2026-07-01 | Open |
| P-03 | AU.L2-3.3.8 | LogHarbor is not FedRAMP authorized | 1 | Replace with FedRAMP Moderate log platform | Cheyenne Ford | WP-05 | 2026-06-29 | Open |
| P-04 | MP.L2-3.8.8 | 14 pool USB drives have no identifiable owner; policy silent | 1 | Tag, assign, register; revise policy | Lisa Jordan | WP-08 | 2026-07-03 | Open |
| P-05 | RA.L2-3.11.3 | Six medium printer findings past 90 days | 1 | Update firmware | Latoya Vandenberg | WP-03 | 2026-06-15 | Open |
| P-06 | SC.L2-3.13.11 | Firewall release 7.4.7 is not the validated release | 5 | Return to 7.4.5 | Cheyenne Ford | WP-01 | 2026-06-02 | Open |
| P-07 | SC.L2-3.13.13 | No rules for mobile code other than Office macros | 1 | Define rules; set and monitor | Cheyenne Ford | WP-06 | 2026-06-30 | Open |
| P-08 | SI.L2-3.14.2 | 19 instrument controllers have no anti-malware agent | 5 | Install scanning gateway for VLAN 40 | Cheyenne Ford | WP-02 | 2026-06-11 | Open |

**Sheet: Evidence**

| Evidence index |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Document | Version | Status | Date | Owner | Remarks |
| E-001 | System Security Plan | 3.2 | Approved | 2026-03-16 | G. Holmes | Supplied |
| E-002 | Access Control Policy | 4.1 | Approved | 2025-10-06 | L. Vandenberg |   |
| E-003 | Account Management Procedure | 3.0 | Approved | 2025-10-06 | L. Vandenberg |   |
| E-004 | Group and share permission review, Q1 2026 | n/a | Final | 2026-03-27 | L. Vandenberg |   |
| E-005 | User and MFA export | n/a | Final | 2026-04-24 | ICT | Supplied |
| E-006 | Remote Access Standard | 2.2 | Approved | 2025-08-18 | L. Vandenberg |   |
| E-007 | Firewall rule review FW-2026-Q1 | n/a | Final | 2026-03-31 | ICT |   |
| E-008 | Wireless Standard | 1.4 | Approved | 2025-08-18 | L. Vandenberg |   |
| E-009 | Mobile Device Standard | 2.0 | Approved | 2025-08-18 | L. Vandenberg |   |
| E-010 | Intune configuration and compliance profiles | n/a | Final | 2026-04-22 | ICT |   |
| E-011 | External Systems Register | 1.1 | Approved | 2025-12-02 | L. Vandenberg |   |
| E-012 | Website content review log | n/a | Final | 2026-04-03 | Quality Manager |   |
| E-013 | Awareness and Training Policy | 3.0 | Approved | 2025-11-10 | C. Henderson |   |
| E-014 | Training completion report FY26 | n/a | Final | 2026-04-20 | Human Resources |   |
| E-015 | Insider threat module and attendance | 2026 | Final | 2026-01-30 | C. Henderson |   |
| E-016 | Audit and Accountability Policy, with January 2026 event review | 3.1 | Approved | 2026-01-19 | L. Vandenberg |   |
| E-017 | LogHarbor configuration: sources, roles, retention | n/a | Final | 2026-04-23 | ICT |   |
| E-018 | LogHarbor dashboard screenshots | n/a | Final | 2026-04-23 | ICT |   |
| E-019 | Configuration Management Plan | 3.2 | Approved | 2025-07-14 | L. Vandenberg | In force |
| E-020 | Configuration Management Plan | 4.0 | Draft | 2026-04-13 | L. Vandenberg | In revision. Version 3.2 stays in force until approval. Not relied on |
| E-021 | Baseline configuration records | n/a | Final | 2026-03-12 | ICT |   |
| E-022 | Change tickets, sample of 10 | n/a | Final | 2026-04-21 | ICT |   |
| E-023 | Endpoint compliance export | n/a | Final | 2026-04-24 | ICT | Supplied |
| E-024 | Application control policy SCM-WDAC-01 | 1.0 | Approved | 2026-01-12 | L. Vandenberg |   |
| E-025 | Asset inventory | 2026-04 | Final | 2026-04-17 | L. Vandenberg | Supplied |
| E-026 | Identification and Authentication Policy | 3.0 | Approved | 2025-10-06 | L. Vandenberg |   |
| E-027 | Group Policy report | n/a | Final | 2026-04-22 | ICT |   |
| E-028 | Incident Response Plan | 3.3 | Approved | 2025-09-22 | C. Henderson |   |
| E-029 | Incident log 2025-26 | n/a | Final | 2026-04-20 | C. Henderson |   |
| E-030 | Tabletop exercise package IR-TTX-2026 | 0.3 | Draft | 2026-04-09 | C. Henderson | Exercise date 06/17/2026. First exercise; no earlier record on file |
| E-031 | Maintenance Policy and tool list | 2.1 | Approved | 2025-07-14 | L. Vandenberg |   |
| E-032 | Maintenance log | n/a | Final | 2026-04-22 | ICT |   |
| E-033 | Remote maintenance session records | n/a | Final | 2026-04-22 | ICT |   |
| E-034 | Media Protection Policy | 3.0 | Approved | 2025-11-10 | C. Henderson |   |
| E-035 | Media sanitization and destruction log | n/a | Final | 2026-04-17 | C. Henderson |   |
| E-036 | Removable media register | n/a | Final | 2026-04-17 | L. Jordan |   |
| E-037 | Tape courier manifests | n/a | Final | 2026-04-24 | C. Henderson |   |
| E-038 | Personnel Security Procedure and file sample | 2.0 | Approved | 2025-09-08 | Human Resources |   |
| E-039 | Leaver and transfer checklists | n/a | Final | 2026-04-21 | Human Resources |   |
| E-040 | Physical Security Plan | 2.3 | Approved | 2025-09-08 | C. Henderson |   |
| E-041 | Visitor log | n/a | Final | 2026-04-27 | Front desk | Supplied |
| E-042 | Door reports from PACS01 | n/a | Final | 2026-04-24 | C. Henderson |   |
| E-043 | Key and badge inventory | n/a | Final | 2026-01-23 | C. Henderson |   |
| E-044 | Telework agreements | n/a | Final | 2026-02-06 | Human Resources |   |
| E-045 | Risk assessment RA-2025-11 | 1.0 | Approved | 2025-12-04 | G. Holmes |   |
| E-046 | Vulnerability scan reports, Q1 2026 | n/a | Final | 2026-04-02 | ICT |   |
| E-047 | Data discovery sweep DS-2026-04 | n/a | Final | 2026-04-21 | ICT | Supplied |
| E-048 | Control assessment report 2025, plan 2026, monthly control reports | n/a | Final | 2026-04-10 | L. Vandenberg |   |
| E-049 | Operational plans of action register | n/a | Final | 2026-04-30 | L. Vandenberg | Supplied |
| E-050 | Network diagram ND-07 | 7 | Approved | 2026-03-16 | ICT | In SSP section 4 |
| E-051 | Architecture and Engineering Standard | 1.2 | Approved | 2025-07-14 | L. Vandenberg |   |
| E-052 | Cryptography inventory | n/a | Final | 2026-03-16 | ICT | SSP Appendix C |
| E-053 | CMVP certificate copies | n/a | Final | 2026-04-22 | ICT |   |
| E-054 | LogHarbor service statement | n/a | Final | 2026-04-15 | LogHarbor | SOC 2 Type II. Not FedRAMP authorized. Event metadata only; confirms no customer files or message content held |
| E-055 | CertBridge compliance letter | n/a | Final | 2026-04-16 | CertBridge | Supplied |
| E-056 | Managed detection monthly reports, Jan to Apr 2026 | n/a | Final | 2026-05-01 | ICT |   |
| E-057 | Advisory triage record | n/a | Final | 2026-04-23 | L. Vandenberg |   |
| E-058 | ICT shared responsibility matrix | 5 | Approved | 2025-10-01 | ICT | Supplied |

… (3 more rows in the original file)

## 02\_SCM\_SSP\_v3.2.docx

[Open the file](inputs/02_SCM_SSP_v3.2.docx) · Word document, 205 KB

**System Security Plan**

CUI enclave and supporting systems

Sycamore Canyon Metrology, Inc.  
6480 Arroyo Crest Drive, Riverside, CA 92507  
CAGE code 7Q4M2

| **Item**                  | **Detail**                                                   |
|---------------------------|--------------------------------------------------------------|
| Document                  | SCM-SSP-001                                                  |
| Version                   | 3.2                                                          |
| Status                    | Approved                                                     |
| System owner              | Latoya Vandenberg, Director of IT                            |
| Facility Security Manager | Clyde Henderson                                              |
| Laboratory Manager        | Lisa Jordan                                                  |
| Approved by               | Graciela Holmes, President, 03/16/2026 (signed copy on file) |
| Next review               | March 2027, or on major change                               |

##### Revision history

| **Version** | **Date**   | **Change**                                                                                                    |
|-------------|------------|---------------------------------------------------------------------------------------------------------------|
| 1.0         | 02/09/2024 | First issue. Basis for the NIST SP 800-171 score posted to SPRS on 02/14/2024.                                |
| 2.0         | 09/05/2024 | Duo introduced on 08/19/2024 for enclave users, VPN and administrators. Passwords only before that date.      |
| 2.1         | 02/11/2025 | Annual review. LogHarbor replaces local log server.                                                           |
| 3.0         | 08/22/2025 | Network divided into VLANs 10 to 60. Asset categories added.                                                  |
| 3.1         | 01/19/2026 | Application control added (policy SCM-WDAC-01). ICT responsibility matrix rev 5 referenced.                   |
| 3.2         | 03/16/2026 | Annual review. OPA-2026-01 and firewall release recorded in Appendix C. February gap review items referenced. |

#### 1 Purpose and organization

This plan describes how Sycamore Canyon Metrology, Inc. (SCM) protects Controlled Unclassified Information (CUI) that it receives and creates while calibrating gages, fixtures and electronic test sets for defense customers. It covers the 110 security requirements of NIST SP 800-171 Revision 2.

SCM has 118 employees at one site. Of these, 71 work in the CUI enclave and 47 work on the business network. Twenty-six enclave users are approved to telework. The laboratory is accredited to ISO/IEC 17025.

CUI held by SCM is mainly controlled technical information: customer drawings, tolerance data, measurement programs, measurement results and calibration certificates for controlled items.

#### 2 How CUI moves through the company

1.  Customers send drawings through CertBridge, by GCC High mail or on encrypted media.

2.  Request-for-quote packages reach the Quoting team first. Procedure QP-14 requires Quoting to move any controlled drawing to the FS01 Intake share the same day. Quoting then prices from the job summary sheet, which holds no CUI.

3.  Laboratory staff open drawings from FS01 on enclave workstations, write measurement programs and load them to the instruments on VLAN 40 over the network or with the pool USB drives.

4.  Results return to LIMS01. Report writers compare results with the drawings and issue certificates.

5.  Certificates and marked drawings go back to the customer through CertBridge. CertBridge keeps the files until the customer closes the job.

6.  Servers are backed up nightly to BKP01, then weekly to encrypted tape stored in Corona.

#### 3 Scope and asset categories

Assets are placed in the five categories used for CMMC Level 2. The full list is in the asset inventory (E-025).

| **Category**                  | **What SCM places here**                                                                                                                                                                                                                                                                      |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CUI Asset                     | Enclave workstations and laptops, FS01, LIMS01, BKP01, PRN01, Zone 2 printers, GCC High and CertBridge.                                                                                                                                                                                       |
| Security Protection Asset     | Domain controllers, firewalls, switches, access points, MGMT01, badge system, video recorder, scanning kiosk, LogHarbor, Duo and the ICT remote management tool.                                                                                                                              |
| Contractor Risk Managed Asset | Business network workstations and laptops, FS02, ERP01, front office printers and company phones. These can reach, but are not intended to hold, CUI because of policy and procedure QP-14. They receive the same build, patching, endpoint protection, encryption and logging as CUI Assets. |
| Specialized Asset             | Test equipment: the 19 instrument controllers and instruments on VLAN 40, listed in Appendix A.                                                                                                                                                                                               |
| Out-of-Scope Asset            | Wall displays on the guest network.                                                                                                                                                                                                                                                           |

#### 4 Network environment

The network diagram is ND-07. Traffic between VLANs passes through the FW01/FW02 pair and is denied unless a rule permits it.

(picture)

#### 5 Outside service providers

Inland Crest Technologies (ICT) is an external service provider. It is not a cloud service provider and does not hold SCM customer files. The split of duties is in the shared responsibility matrix, rev 5 (E-058).

| **Provider**           | **Service**                                   | **SCM data held**                         | **FedRAMP status**                |
|------------------------|-----------------------------------------------|-------------------------------------------|-----------------------------------|
| Microsoft 365 GCC High | Mail, SharePoint, identity, device management | CUI                                       | Authorized, High                  |
| CertBridge             | Drawing exchange and calibration certificates | CUI                                       | High, inherited from AWS GovCloud |
| LogHarbor Cloud        | Log collection and storage                    | Security event records. No customer files | None                              |
| Duo Federal            | Multifactor authentication                    | Account names, device data                | Authorized, Moderate              |
| ICT                    | Managed IT and security services              | Tickets, configuration and log data       | Not applicable                    |

#### 6 Implementation of security requirements

“Responsible” shows who performs the requirement: SCM, ICT, or both (Shared). Evidence numbers refer to the assessment evidence index.

##### 6.1 Access Control (AC)

###### AC.L2-3.1.1 Authorized Access Control

Accounts are created only from an approved HR-12 access request signed by the department manager. Active Directory domain SCM.LOCAL is the single identity source for on-premises systems and is synchronized to the GCC High tenant. Only Intune-registered devices and domain-joined servers may authenticate. Service accounts are listed in the Account Management Procedure, are non-interactive and have a named owner.

Responsible: Shared. Evidence: E-002, E-003, E-004.

###### AC.L2-3.1.2 Transaction & Function Control

Access to shares, the LIMS and the ERP is granted by role group. The groups and the shares they open are listed in Appendix B. LIMS roles (Technician, Reviewer, Signatory, Administrator) restrict who may enter, review and sign calibration results.

Responsible: SCM. Evidence: E-002, E-004.

###### AC.L2-3.1.3 Control CUI Flow

CUI is authorized to flow between the customer, the GCC High tenant, CertBridge, FS01, LIMS01 and the CUI enclave workstations. Firewall zones block direct traffic from VLAN 30 and VLAN 40 to the internet except through the proxy. Sensitivity labels and data loss prevention rules for outbound e-mail are to be added under POA&M item P-01.

Responsible: SCM. Evidence: E-001, E-007, E-047.

###### AC.L2-3.1.4 Separation of Duties

Account approval (department manager), account creation (ICT) and account review (Director of IT) are held by different people. Firewall changes are requested by SCM and applied by ICT. The LIMS does not allow a technician to sign his or her own results.

Responsible: SCM. Evidence: E-003, E-022.

###### AC.L2-3.1.5 Least Privilege

No employee has local administrator rights in day-to-day use. Administrative work is done from separate adm- accounts, of which there are seven, plus one emergency account held in a sealed envelope with a FIDO2 key in the safe in Room 101. Security console roles are limited to ICT and the Director of IT.

Responsible: Shared. Evidence: E-003, E-004.

###### AC.L2-3.1.6 Non-Privileged Account Use

Holders of adm- accounts have a separate standard account for e-mail and office work. Adm- accounts have no mailbox and are blocked from internet browsing at the proxy.

Responsible: SCM. Evidence: E-003.

###### AC.L2-3.1.7 Privileged Functions

User Account Control prompts for adm- credentials and standard users cannot elevate. Privilege use (Windows events 4672, 4673 and 4688) is forwarded to LogHarbor.

Responsible: Shared. Evidence: E-017, E-023.

###### AC.L2-3.1.8 Unsuccessful Logon Attempts

Domain policy locks an account after 5 failed attempts in 15 minutes, for 30 minutes.

Responsible: SCM. Evidence: E-027.

###### AC.L2-3.1.9 Privacy & Security Notices

A logon banner stating that the system handles Controlled Unclassified Information, that use is monitored and that use implies consent appears on every domain-joined device and on the VPN client.

Responsible: SCM. Evidence: E-027.

###### AC.L2-3.1.10 Session Lock

Workstations lock after 10 minutes with a blank pattern-hiding screen. Users are trained to lock on leaving the bench.

Responsible: SCM. Evidence: E-027.

###### AC.L2-3.1.11 Session Termination

Remote desktop and VPN sessions end after 60 minutes idle or 12 hours in total. LIMS sessions end after 30 minutes idle.

Responsible: Shared. Evidence: E-006, E-027.

###### AC.L2-3.1.12 Control Remote Access

Remote access is by the Palisade VPN only, for the 26 staff approved to telework. Sessions are logged to LogHarbor and connection reports are reviewed by the Director of IT monthly.

Responsible: Shared. Evidence: E-006, E-017.

###### AC.L2-3.1.13 Remote Access Confidentiality

The VPN uses IPsec with AES-256-GCM and certificate authentication. Remote management sessions use TLS 1.2 or later.

Responsible: ICT. Evidence: E-006, E-052.

###### AC.L2-3.1.14 Remote Access Routing

All remote sessions end on the FW01/FW02 pair. No other inbound remote service is published.

Responsible: ICT. Evidence: E-007.

###### AC.L2-3.1.15 Privileged Remote Access

Remote administration is authorized by role in the Remote Access Standard and is limited to the jump host MGMT01. ICT work needs an open ticket.

Responsible: Shared. Evidence: E-006, E-033.

###### AC.L2-3.1.16 Wireless Access Authorization

Wireless access for company devices (SSID SCM-CORP) is limited to Intune-registered laptops by machine certificate. Guests use a separate SSID on VLAN 60 with internet access only.

Responsible: Shared. Evidence: E-008.

###### AC.L2-3.1.17 Wireless Access Protection

SCM-CORP uses WPA3-Enterprise with EAP-TLS. No pre-shared keys are used on company networks.

Responsible: ICT. Evidence: E-008.

###### AC.L2-3.1.18 Mobile Device Connection

Company phones and laptops must be enrolled in Intune and compliant before they reach company services. Personal phones are limited to the guest network.

Responsible: SCM. Evidence: E-009, E-010.

###### AC.L2-3.1.19 Encrypt CUI on Mobile

All laptops use BitLocker XTS-AES 256 in FIPS mode. Company phones are encrypted by the operating system, and an Intune app policy prevents them opening CUI-labelled sites.

Responsible: SCM. Evidence: E-009, E-010, E-023.

###### AC.L2-3.1.20 External Connections

External systems are recorded in the External Systems Register. Terms of use are to be agreed before connection. Three customer-operated portals are in use.

Responsible: SCM. Evidence: E-011, E-055.

###### AC.L2-3.1.21 Portable Storage Use

Company portable storage may not be connected to customer or vendor systems without written approval from the Director of IT. Three approvals were given in the past 12 months.

Responsible: SCM. Evidence: E-034, E-036.

###### AC.L2-3.1.22 Control Public Information

Two named staff may publish to the company website. Content is reviewed by the Quality Manager before posting and the site is checked each quarter.

Responsible: SCM. Evidence: E-012.

##### 6.2 Awareness and Training (AT)

###### AT.L2-3.2.1 Role-Based Risk Awareness

All staff complete security awareness and CUI handling training on hire and each January.

Responsible: SCM. Evidence: E-013, E-014.

###### AT.L2-3.2.2 Role-Based Training

Administrators, the incident response team and the Facility Security Manager take role training yearly. Quoting staff also take the CUI handling course because request-for-quote packages can contain controlled drawings.

Responsible: Shared. Evidence: E-013, E-014.

###### AT.L2-3.2.3 Insider Threat Awareness

The annual course includes an insider threat module and the reporting route to the Facility Security Manager.

Responsible: SCM. Evidence: E-015.

##### 6.3 Audit and Accountability (AU)

###### AU.L2-3.3.1 System Auditing

Windows, firewall, VPN, LIMS, Duo and endpoint protection events are sent to the LogHarbor cloud log platform and kept for 365 days (90 days online). Event types are set out in the Audit and Accountability Policy.

Responsible: ICT. Evidence: E-016, E-017.

###### AU.L2-3.3.2 User Accountability

Every user has a unique account. Shared logons are not used on managed systems. Events carry user name, host, time and result.

Responsible: Shared. Evidence: E-016, E-017.

###### AU.L2-3.3.3 Event Review

The Director of IT reviews the list of logged event types every year and after a significant change. Last review January 2026.

Responsible: SCM. Evidence: E-016.

###### AU.L2-3.3.4 Audit Failure Alerting

LogHarbor raises a ticket with ICT when a source is silent for 60 minutes.

Responsible: ICT. Evidence: E-017.

###### AU.L2-3.3.5 Audit Correlation

ICT reviews, analyzes and correlates audit records from all sources in LogHarbor each week and reports unusual activity to the Director of IT. This requirement is inherited from ICT.

Responsible: ICT. Evidence: E-017, E-018.

###### AU.L2-3.3.6 Reduction & Reporting

LogHarbor provides search, filters and scheduled reports without altering the source records.

Responsible: ICT. Evidence: E-018.

###### AU.L2-3.3.7 Authoritative Time Source

DC01 takes time from two NIST servers. All domain members, switches and firewalls take time from DC01 and DC02.

Responsible: Shared. Evidence: E-021.

###### AU.L2-3.3.8 Audit Protection

Log records in LogHarbor cannot be changed or deleted before the retention period ends. The records are event metadata only: no documents, drawings, file contents or message bodies are collected. Data is encrypted in transit and at rest.

Responsible: ICT. Evidence: E-017, E-054.

###### AU.L2-3.3.9 Audit Management

Three ICT engineers hold the LogHarbor administrator role. SCM has read-only access.

Responsible: ICT. Evidence: E-017.

##### 6.4 Configuration Management (CM)

###### CM.L2-3.4.1 System Baselining

Baselines exist for workstations, laptops, servers, firewalls and switches and follow CIS Level 1 with recorded deviations. The asset inventory is reconciled monthly.

Responsible: Shared. Evidence: E-019, E-021, E-025.

###### CM.L2-3.4.2 Security Configuration Enforcement

Settings are enforced by Intune and Group Policy. Drift is reported weekly and corrected.

Responsible: Shared. Evidence: E-021, E-023.

###### CM.L2-3.4.3 System Change Management

Changes are raised as tickets, reviewed at the Thursday change meeting and approved by the Director of IT.

Responsible: Shared. Evidence: E-019, E-022.

###### CM.L2-3.4.4 Security Impact Analysis

The change form has a security impact section that must be completed before approval.

Responsible: Shared. Evidence: E-022.

###### CM.L2-3.4.5 Access Restrictions for Change

Only adm- accounts can change system configuration. The server room (Room 101) is opened by badge to six named people.

Responsible: Shared. Evidence: E-003, E-019, E-042.

###### CM.L2-3.4.6 Least Functionality

Baseline builds remove unneeded Windows features and services. Servers hold one role each wherever practical.

Responsible: Shared. Evidence: E-021.

###### CM.L2-3.4.7 Nonessential Functionality

The list of essential programs, ports and services is reviewed each year. SMBv1, Telnet, FTP and LLMNR are disabled. Host firewalls deny inbound traffic by default.

Responsible: Shared. Evidence: E-019, E-021, E-046.

###### CM.L2-3.4.8 Application Execution Policy

Windows application control policy SCM-WDAC-01 (permit by exception) is assigned to all managed endpoints and servers. Residual tuning is tracked in OPA-2026-02.

Responsible: SCM. Evidence: E-023, E-024, E-049.

###### CM.L2-3.4.9 User-Installed Software

Standard users cannot install software. Requests go through the Company Portal. Installed software is reported weekly by Intune.

Responsible: SCM. Evidence: E-010, E-023.

##### 6.5 Identification and Authentication (IA)

###### IA.L2-3.5.1 Identification

Users are identified by employee number, administrators by adm- account, services by svc- account and devices by SCM asset tag and certificate.

Responsible: Shared. Evidence: E-003, E-026.

###### IA.L2-3.5.2 Authentication

Users authenticate to Active Directory with a password as a minimum. Devices authenticate by certificate. Default passwords are changed before equipment is connected.

Responsible: SCM. Evidence: E-026, E-027.

###### IA.L2-3.5.3 Multifactor Authentication

Duo multifactor authentication is required at Windows logon for all 71 CUI enclave users, at the VPN, and for every administrative account at the console and over the network. The emergency account uses a FIDO2 key. Business network users sign in with a password; they have no access to CUI Assets.

Responsible: SCM. Evidence: E-005, E-026.

###### IA.L2-3.5.4 Replay-Resistant Authentication

Kerberos is used in the domain. NTLMv1 is disabled and NTLMv2 is restricted. TLS protects web logons.

Responsible: SCM. Evidence: E-021, E-026.

###### IA.L2-3.5.5 Identifier Reuse

Employee numbers are never reissued. Service account names are not reused for five years.

Responsible: SCM. Evidence: E-003.


… (the rest is in the original file)

## 03\_SCM\_Asset\_Inventory\_2026-04.xlsx

[Open the file](inputs/03_SCM_Asset_Inventory_2026-04.xlsx) · Excel workbook, 15 KB

**Sheet: Inventory**

| Sycamore Canyon Metrology, Inc.   Asset inventory   April 2026 (reconciled 04/17/2026) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Asset tag | Type | Make / model | Function | Location | VLAN | Asset category | Status | Notes |
| SCM-WS-001 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1028 |
| SCM-WS-002 | Desktop | Dell OptiPlex 7010 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1038 |
| SCM-WS-003 | Desktop | Dell OptiPlex 7010 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1198 |
| SCM-WS-004 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1054 |
| SCM-WS-005 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1107 |
| SCM-WS-006 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1006 |
| SCM-WS-007 | Desktop | Dell OptiPlex 7010 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1021 |
| SCM-WS-008 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1099 |
| SCM-WS-009 | Desktop | Dell OptiPlex 7010 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1065 |
| SCM-WS-010 | Desktop | HP Elite Mini 800 G9 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1130 |
| SCM-WS-011 | Desktop | Dell OptiPlex 7020 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1276 |
| SCM-WS-012 | Desktop | Dell OptiPlex 7010 | Dimensional Laboratory | Lab B | 20 | CUI Asset | In service | User scm1142 |
| SCM-WS-013 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1077 |
| SCM-WS-014 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1288 |
| SCM-WS-015 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1175 |
| SCM-WS-016 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1219 |
| SCM-WS-017 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1019 |
| SCM-WS-018 | Desktop | Dell OptiPlex 7020 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1050 |
| SCM-WS-019 | Desktop | Dell OptiPlex 7010 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1084 |
| SCM-WS-020 | Desktop | Dell OptiPlex 7020 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1032 |
| SCM-WS-021 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1011 |
| SCM-WS-022 | Desktop | Dell OptiPlex 7020 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1172 |
| SCM-WS-023 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1103 |
| SCM-WS-024 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1202 |
| SCM-WS-025 | Desktop | HP Elite Mini 800 G9 | Electrical and RF Laboratory | Lab C | 20 | CUI Asset | In service | User scm1141 |
| SCM-WS-026 | Desktop | Dell OptiPlex 7020 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1153 |
| SCM-WS-027 | Desktop | HP Elite Mini 800 G9 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1257 |
| SCM-WS-028 | Desktop | Dell OptiPlex 7020 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1089 |
| SCM-WS-029 | Desktop | Dell OptiPlex 7020 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1278 |
| SCM-WS-030 | Desktop | Dell OptiPlex 7020 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1069 |
| SCM-WS-031 | Desktop | Dell OptiPlex 7010 | Torque and Force Laboratory | Lab D | 20 | CUI Asset | In service | User scm1281 |
| SCM-WS-032 | Desktop | Dell OptiPlex 7020 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1247 |
| SCM-WS-033 | Desktop | Dell OptiPlex 7020 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1052 |
| SCM-WS-034 | Desktop | HP Elite Mini 800 G9 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1044 |
| SCM-WS-035 | Desktop | Dell OptiPlex 7020 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1096 |
| SCM-WS-036 | Desktop | Dell OptiPlex 7010 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1177 |
| SCM-WS-037 | Desktop | Dell OptiPlex 7010 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1178 |
| SCM-WS-038 | Desktop | Dell OptiPlex 7010 | Quality and Reports | Report Room 114 | 20 | CUI Asset | In service | User scm1226 |
| SCM-WS-039 | Desktop | Dell OptiPlex 7010 | Engineering | Room 118 | 20 | CUI Asset | In service | User scm1023 |
| SCM-WS-040 | Desktop | HP Elite Mini 800 G9 | Engineering | Room 118 | 20 | CUI Asset | In service | User scm1161 |
| SCM-WS-041 | Desktop | Dell OptiPlex 7010 | Information Technology | Room 102 | 20 | CUI Asset | In service | User scm1070 |
| SCM-WS-042 | Desktop | HP Elite Mini 800 G9 | Information Technology | Room 102 | 20 | CUI Asset | In service | User scm1148 |
| SCM-WS-043 | Desktop | HP Elite Mini 800 G9 | Management | Office corridor | 20 | CUI Asset | In service | User scm1049 |
| SCM-WS-044 | Desktop | HP Elite Mini 800 G9 | Management | Office corridor | 20 | CUI Asset | In service | User scm1195 |
| SCM-WS-045 | Desktop | HP Elite Mini 800 G9 | Management | Office corridor | 20 | CUI Asset | In service | User scm1111 |
| SCM-WS-061 | Desktop | Dell OptiPlex 7050 | Drawing review and certificate writing (shared) | Report Room 114 | 20 | Specialized Asset | In service | Grouped with CMM cell; imports CMM result files |
| SCM-WS-062 | Desktop | Dell OptiPlex 7050 | Drawing review and certificate writing (shared) | Report Room 114 | 20 | Specialized Asset | In service | Grouped with CMM cell; imports CMM result files |
| SCM-WS-063 | Desktop | Dell OptiPlex 7050 | Drawing review and certificate writing (shared) | Report Room 114 | 20 | Specialized Asset | In service | Grouped with CMM cell |
| SCM-WS-070 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1022 |
| SCM-WS-071 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1015 |
| SCM-WS-072 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1160 |
| SCM-WS-073 | Desktop | Dell OptiPlex 7010 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1135 |
| SCM-WS-074 | Desktop | Dell OptiPlex 7010 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1101 |
| SCM-WS-075 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1191 |
| SCM-WS-076 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1115 |
| SCM-WS-077 | Desktop | Dell OptiPlex 7010 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1283 |
| SCM-WS-078 | Desktop | HP Elite Mini 800 G9 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1206 |
| SCM-WS-079 | Desktop | Dell OptiPlex 7010 | Quoting and Sales | Front office | 30 | Contractor Risk Managed Asset | In service | User scm1047 |

… (136 more rows in the original file)

## 04\_ICT\_Responsibility\_Matrix\_rev5.xlsx

[Open the file](inputs/04_ICT_Responsibility_Matrix_rev5.xlsx) · Excel workbook, 12 KB

**Sheet: Matrix**

| Inland Crest Technologies (ICT)   Shared responsibility matrix   Customer: Sycamore Canyon Metrology, Inc.   Rev 5, effective 10/01/2025 |   |   |   |   |
|---|---|---|---|---|
| Requirement | Title | Responsible | What ICT provides | What the Customer provides |
| AC.L2-3.1.1 | Authorized Access Control | Shared | Creates, changes and disables accounts on receipt of an approved SCM request. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.2 | Transaction &amp; Function Control | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.3 | Control CUI Flow | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.4 | Separation of Duties | Customer | Applies changes only on SCM approval; does not approve its own changes. | Customer performs this requirement. |
| AC.L2-3.1.5 | Least Privilege | Shared | Holds five named administrator accounts; reviews role membership quarterly with SCM. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.6 | Non-Privileged Account Use | Customer | Same rule applies to ICT engineers working on SCM systems. | Customer performs this requirement. |
| AC.L2-3.1.7 | Privileged Functions | Shared | Maintains the audit policy and forwarding agent. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.8 | Unsuccessful Logon Attempts | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.9 | Privacy &amp; Security Notices | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.10 | Session Lock | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.11 | Session Termination | Shared | Configures the VPN and remote desktop timers. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.12 | Control Remote Access | Shared | Operates the VPN gateway and issues the monthly connection report. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.13 | Remote Access Confidentiality | ICT | Maintains VPN cryptographic settings. | Customer oversees the service and keeps the evidence. |
| AC.L2-3.1.14 | Remote Access Routing | ICT | Maintains the gateway pair. | Customer oversees the service and keeps the evidence. |
| AC.L2-3.1.15 | Privileged Remote Access | Shared | Works only under a ticket; sessions are recorded by the RMM tool. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.16 | Wireless Access Authorization | Shared | Maintains access points and certificates. | Customer approves, oversees and performs the parts not listed for ICT. |
| AC.L2-3.1.17 | Wireless Access Protection | ICT | Maintains wireless configuration. | Customer oversees the service and keeps the evidence. |
| AC.L2-3.1.18 | Mobile Device Connection | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.19 | Encrypt CUI on Mobile | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.20 | External Connections | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.21 | Portable Storage Use | Customer | No ICT service. | Customer performs this requirement. |
| AC.L2-3.1.22 | Control Public Information | Customer | No ICT service. | Customer performs this requirement. |
| AT.L2-3.2.1 | Role-Based Risk Awareness | Customer | No ICT service. | Customer performs this requirement. |
| AT.L2-3.2.2 | Role-Based Training | Shared | Trains its own engineers and supplies certificates. | Customer approves, oversees and performs the parts not listed for ICT. |
| AT.L2-3.2.3 | Insider Threat Awareness | Customer | No ICT service. | Customer performs this requirement. |
| AU.L2-3.3.1 | System Auditing | ICT | Collects and retains logs from the agreed sources. | Customer oversees the service and keeps the evidence. |
| AU.L2-3.3.2 | User Accountability | Shared | Maintains log fields. | Customer approves, oversees and performs the parts not listed for ICT. |
| AU.L2-3.3.3 | Event Review | Customer | Implements changes to the event list. | Customer performs this requirement. |
| AU.L2-3.3.4 | Audit Failure Alerting | ICT | Receives and acts on silent-source alerts. | Customer oversees the service and keeps the evidence. |
| AU.L2-3.3.5 | Audit Correlation | Customer | Provides the platform and read access to the dashboards. Review, analysis, correlation and reporting of audit records are performed by the Customer. (Managed Log Review tier: not subscribed.) | Customer performs this requirement. |
| AU.L2-3.3.6 | Reduction &amp; Reporting | ICT | Maintains the search and report functions. | Customer oversees the service and keeps the evidence. |
| AU.L2-3.3.7 | Authoritative Time Source | Shared | Maintains time settings on network equipment. | Customer approves, oversees and performs the parts not listed for ICT. |
| AU.L2-3.3.8 | Audit Protection | ICT | Administers LogHarbor roles and retention lock. | Customer oversees the service and keeps the evidence. |
| AU.L2-3.3.9 | Audit Management | ICT | Holds the administrator role. | Customer oversees the service and keeps the evidence. |
| CM.L2-3.4.1 | System Baselining | Shared | Keeps baseline records for servers and network equipment. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.2 | Security Configuration Enforcement | Shared | Corrects drift on servers and network equipment. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.3 | System Change Management | Shared | Raises and implements change tickets. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.4 | Security Impact Analysis | Shared | Completes the impact section for its own changes. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.5 | Access Restrictions for Change | Shared | Limits access to its named engineers. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.6 | Least Functionality | Shared | Builds servers to the baseline. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.7 | Nonessential Functionality | Shared | Maintains host firewall and port settings. | Customer approves, oversees and performs the parts not listed for ICT. |
| CM.L2-3.4.8 | Application Execution Policy | Customer | No ICT service. | Customer performs this requirement. |
| CM.L2-3.4.9 | User-Installed Software | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.1 | Identification | Shared | Issues device certificates. | Customer approves, oversees and performs the parts not listed for ICT. |
| IA.L2-3.5.2 | Authentication | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.3 | Multifactor Authentication | Customer | No ICT service. (ICT engineers use SCM-issued Duo enrollment.) | Customer performs this requirement. |
| IA.L2-3.5.4 | Replay-Resistant Authentication | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.5 | Identifier Reuse | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.6 | Identifier Handling | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.7 | Password Complexity | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.8 | Password Reuse | Customer | No ICT service. | Customer performs this requirement. |
| IA.L2-3.5.9 | Temporary Passwords | Shared | Service desk follows the SCM procedure. | Customer approves, oversees and performs the parts not listed for ICT. |
| IA.L2-3.5.10 | Cryptographically-Protected Passwords | Customer | Operates the password vault. | Customer performs this requirement. |
| IA.L2-3.5.11 | Obscure Feedback | Customer | No ICT service. | Customer performs this requirement. |
| IR.L2-3.6.1 | Incident Handling | Shared | Detects and contains endpoint threats 24 hours a day and escalates to SCM. | Customer approves, oversees and performs the parts not listed for ICT. |
| IR.L2-3.6.2 | Incident Reporting | Customer | Supplies technical details on request. | Customer performs this requirement. |
| IR.L2-3.6.3 | Incident Response Testing | Customer | Attends the exercise. | Customer performs this requirement. |
| MA.L2-3.7.1 | Perform Maintenance | Shared | Carries out monthly maintenance. | Customer approves, oversees and performs the parts not listed for ICT. |

… (52 more rows in the original file)

**Sheet: Services**

| Subscribed services |   |
|---|---|
| Agreement | MSA-2023-118, schedule B, rev 5 |
| Help desk and workstation support | Subscribed |
| Server and network maintenance | Subscribed |
| Managed detection and response | Subscribed (endpoint and firewall threat alerts) |
| Vulnerability scanning | Subscribed, monthly |
| Log platform (LogHarbor) | Subscribed: Collect and Retain tier |
| Managed Log Review | Not subscribed |
| Backup monitoring | Subscribed |
| Compliance advisory | Separate engagement letter, 02/02/2026 |
| Location of data | ICT does not store customer files. ICT systems hold tickets, configuration and log data for SCM. |

## 05\_User\_MFA\_Export\_2026-04-24.csv

[Open the file](inputs/05_User_MFA_Export_2026-04-24.csv) · CSV table, 21 KB

| account | account\_type | department | title | state | groups | duo\_status | duo\_method | windows\_logon\_policy | vpn\_allowed | last\_logon |
|---|---|---|---|---|---|---|---|---|---|---|
| scm1006 | Employee | Dimensional Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-20 07:15 |
| scm1011 | Employee | Electrical and RF Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-21 08:40 |
| scm1015 | Employee | Quoting and Sales | Account Representative | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-24 07:56 |
| scm1019 | Employee | Electrical and RF Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-24 08:19 |
| scm1021 | Employee | Dimensional Laboratory | CMM Programmer | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-23 08:13 |
| scm1022 | Employee | Quoting and Sales | Quoting Specialist | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-21 07:08 |
| scm1023 | Employee | Engineering | Fixture Design Engineer | Enabled | Domain Users;GG-Engineering;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-21 06:02 |
| scm1024 | Employee | Customer Service | Customer Service Representative | Enabled | Domain Users;GG-CustSvc | Not enrolled |   | Not assigned | No | 2026-04-20 08:27 |
| scm1026 | Employee | Field Scheduling | Scheduler | Enabled | Domain Users;GG-Scheduling | Not enrolled |   | Not assigned | No | 2026-04-23 08:22 |
| scm1028 | Employee | Dimensional Laboratory | CMM Programmer | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 09:04 |
| scm1029 | Employee | Dimensional Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-24 08:55 |
| scm1032 | Employee | Electrical and RF Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 06:42 |
| scm1033 | Employee | Quality and Reports | Quality Engineer | Enabled | Domain Users;GG-Quality;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-22 06:04 |
| scm1038 | Employee | Dimensional Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 07:18 |
| scm1039 | Employee | Torque and Force Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Torque;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-20 06:18 |
| scm1041 | Employee | Customer Service | Customer Service Representative | Enabled | Domain Users;GG-CustSvc | Not enrolled |   | Not assigned | No | 2026-04-22 08:12 |
| scm1044 | Employee | Quality and Reports | Document Control Specialist | Enabled | Domain Users;GG-Quality;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-20 06:54 |
| scm1047 | Employee | Quoting and Sales | Quoting Specialist | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-22 09:06 |
| scm1049 | Employee | Management | President | Enabled | Domain Users;GG-Management;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-22 06:48 |
| scm1050 | Employee | Electrical and RF Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-23 09:26 |
| scm1052 | Employee | Quality and Reports | Quality Engineer | Enabled | Domain Users;GG-Quality;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-21 09:20 |
| scm1054 | Employee | Dimensional Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-24 07:31 |
| scm1058 | Employee | Torque and Force Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-Torque;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Hardware token | Required | Yes | 2026-04-21 08:53 |
| scm1059 | Employee | Electrical and RF Laboratory | RF Metrologist | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-24 06:07 |
| scm1062 | Employee | Shipping and Receiving | Shipping Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-23 08:42 |
| scm1065 | Employee | Dimensional Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-22 08:09 |
| scm1067 | Employee | Shipping and Receiving | Shipping Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-23 06:28 |
| scm1068 | Employee | Electrical and RF Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-21 09:31 |
| scm1069 | Employee | Torque and Force Laboratory | Calibration Technician I | Enabled | Domain Users;GG-Lab-Torque;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-20 07:53 |
| scm1070 | Employee | Information Technology | Systems Administrator | Enabled | Domain Users;GG-IT;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-20 08:02 |
| scm1074 | Employee | Customer Service | Customer Service Representative | Enabled | Domain Users;GG-CustSvc | Not enrolled |   | Not assigned | No | 2026-04-24 08:18 |
| scm1077 | Employee | Electrical and RF Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-21 07:12 |
| scm1078 | Employee | Shipping and Receiving | Receiving Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-24 08:24 |
| scm1084 | Employee | Electrical and RF Laboratory | RF Metrologist | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-23 06:17 |
| scm1085 | Employee | Electrical and RF Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-20 07:51 |
| scm1089 | Employee | Torque and Force Laboratory | Lead Technician | Enabled | Domain Users;GG-Lab-Torque;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-20 07:02 |
| scm1093 | Employee | Torque and Force Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Torque;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-20 06:01 |
| scm1096 | Employee | Quality and Reports | Report Writer | Enabled | Domain Users;GG-Quality;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Hardware token | Required | No | 2026-04-22 07:36 |
| scm1099 | Employee | Dimensional Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 09:32 |
| scm1100 | Employee | Shipping and Receiving | Receiving Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-23 06:29 |
| scm1101 | Employee | Quoting and Sales | Account Representative | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-24 06:38 |
| scm1102 | Employee | Facilities | Facilities Technician | Enabled | Domain Users;GG-Facilities | Not enrolled |   | Not assigned | No | 2026-04-21 06:46 |
| scm1103 | Employee | Electrical and RF Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 09:46 |
| scm1104 | Employee | Shipping and Receiving | Shipping Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-22 07:10 |
| scm1105 | Employee | Engineering | Metrology Engineer | Enabled | Domain Users;GG-Engineering;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Hardware token | Required | Yes | 2026-04-21 09:13 |
| scm1107 | Employee | Dimensional Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-23 09:25 |
| scm1108 | Employee | Electrical and RF Laboratory | RF Metrologist | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-20 06:28 |
| scm1111 | Employee | Management | Quality Manager | Enabled | Domain Users;GG-Management;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-21 09:58 |
| scm1112 | Employee | Electrical and RF Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-21 09:34 |
| scm1115 | Employee | Quoting and Sales | Quoting Specialist | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-24 08:37 |
| scm1119 | Employee | Dimensional Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Duo Push | Required | Yes | 2026-04-24 09:26 |
| scm1125 | Employee | Dimensional Laboratory | Calibration Technician II | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon;GG-VPN | Enrolled | Hardware token | Required | Yes | 2026-04-23 08:11 |
| scm1128 | Employee | Shipping and Receiving | Receiving Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-20 08:32 |
| scm1130 | Employee | Dimensional Laboratory | CMM Programmer | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 09:30 |
| scm1135 | Employee | Quoting and Sales | Quoting Specialist | Enabled | Domain Users;GG-Quoting | Not enrolled |   | Not assigned | No | 2026-04-20 09:48 |
| scm1141 | Employee | Electrical and RF Laboratory | RF Metrologist | Enabled | Domain Users;GG-Lab-RF;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-24 06:18 |
| scm1142 | Employee | Dimensional Laboratory | Calibration Technician III | Enabled | Domain Users;GG-Lab-Dim;GG-CUI-Enclave;GG-Duo-WinLogon | Enrolled | Duo Push | Required | No | 2026-04-23 09:11 |
| scm1144 | Employee | Human Resources | HR Generalist | Enabled | Domain Users;GG-HR | Not enrolled |   | Not assigned | No | 2026-04-22 07:44 |
| scm1146 | Employee | Shipping and Receiving | Receiving Clerk | Enabled | Domain Users;GG-ShipRec | Not enrolled |   | Not assigned | No | 2026-04-22 07:22 |

… (76 more rows in the original file)

## 06\_Endpoint\_Compliance\_Export\_2026-04-24.csv

[Open the file](inputs/06_Endpoint_Compliance_Export_2026-04-24.csv) · CSV table, 14 KB

| device | form | os | os\_version | last\_quality\_update | last\_check\_in | defender\_sensor | definition\_age\_hours | bitlocker | baseline\_profile | app\_control\_policy | app\_control\_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SCM-LT-001 | Laptop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 07:25 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-002 | Laptop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 09:48 | Active | 8 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-LT-003 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 10:08 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-004 | Laptop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 05:39 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-005 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 10:18 | Active | 8 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-006 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 06:35 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-LT-007 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 10:53 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-008 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 05:29 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-009 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 11:04 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-010 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 07:47 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-011 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 09:30 | Active | 1 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-012 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 11:55 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-013 | Laptop | Windows 11 Pro | 24H2 | 2026-04-16 | 2026-04-24 07:42 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-014 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 07:24 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-LT-015 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 10:26 | Active | 6 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-016 | Laptop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 09:02 | Active | 8 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-017 | Laptop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 09:23 | Active | 8 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-018 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 07:10 | Active | 7 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-019 | Laptop | Windows 11 Pro | 24H2 | 2026-02-12 | 2026-02-27 16:41 | Inactive |   | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-020 | Laptop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 06:55 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-021 | Laptop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 10:51 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-022 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 05:18 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-LT-023 | Laptop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 06:58 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-024 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 06:04 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-025 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 11:20 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-026 | Laptop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 07:23 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-027 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 09:30 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-030 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 07:16 | Active | 5 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-031 | Laptop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 08:48 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-032 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 06:17 | Active | 7 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-033 | Laptop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 07:11 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-LT-034 | Laptop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 07:51 | Active | 6 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-035 | Laptop | Windows 11 Pro | 24H2 | 2026-04-17 | 2026-04-24 06:06 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-036 | Laptop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 05:34 | Active | 1 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-LT-037 | Laptop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 09:24 | Active | 8 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-001 | Desktop | Windows 11 Pro | 24H2 | 2026-04-17 | 2026-04-24 10:01 | Active | 5 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-002 | Desktop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 06:19 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-003 | Desktop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 10:13 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-004 | Desktop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 09:52 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-WS-005 | Desktop | Windows 11 Pro | 24H2 | 2026-04-16 | 2026-04-24 05:13 | Active | 3 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-WS-006 | Desktop | Windows 11 Pro | 24H2 | 2026-04-16 | 2026-04-24 07:43 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-007 | Desktop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 05:10 | Active | 5 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-008 | Desktop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 05:41 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-009 | Desktop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 07:31 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-010 | Desktop | Windows 11 Pro | 24H2 | 2026-04-16 | 2026-04-24 11:48 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-011 | Desktop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 05:49 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-WS-012 | Desktop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 07:43 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-013 | Desktop | Windows 11 Pro | 24H2 | 2026-04-17 | 2026-04-24 11:08 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-014 | Desktop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 10:48 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-015 | Desktop | Windows 11 Pro | 24H2 | 2026-04-21 | 2026-04-24 11:24 | Active | 9 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-016 | Desktop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 06:51 | Active | 7 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-017 | Desktop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 09:05 | Active | 5 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Enforced |
| SCM-WS-018 | Desktop | Windows 11 Pro | 24H2 | 2026-04-18 | 2026-04-24 06:06 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-019 | Desktop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 07:00 | Active | 5 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-020 | Desktop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 10:05 | Active | 4 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-021 | Desktop | Windows 11 Pro | 24H2 | 2026-04-22 | 2026-04-24 07:04 | Active | 7 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-022 | Desktop | Windows 11 Pro | 24H2 | 2026-04-20 | 2026-04-24 06:39 | Active | 1 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-023 | Desktop | Windows 11 Pro | 24H2 | 2026-04-19 | 2026-04-24 05:30 | Active | 7 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |
| SCM-WS-024 | Desktop | Windows 11 Pro | 24H2 | 2026-04-15 | 2026-04-24 07:39 | Active | 2 | On | SCM-Baseline-WS-3 | SCM-WDAC-01 | Audit |

… (65 more rows in the original file)

## 07\_Data\_Discovery\_Sweep\_DS-2026-04.csv

[Open the file](inputs/07_Data_Discovery_Sweep_DS-2026-04.csv) · CSV table, 65 KB

| hit\_id | location | path | file | bytes | modified | owner | rule | matches | confidence | snippet |
|---|---|---|---|---|---|---|---|---|---|---|
| DS-2604-0001 | FS01 | \\\\SCM-FS01\\Jobs\\KRS\\2025 | KRS-16039\_revC.docx | 9386835 | 2026-03-18 11:23 | scm1023 | CUI banner | 14 | High | CUI//SP-CTI  NOZZLE INSERT |
| DS-2604-0002 | FS01 | \\\\SCM-FS01\\Drawings\\KRS\\2025 | KRS-70971\_revB.docx | 4539311 | 2025-09-18 12:47 | scm1141 | Distribution statement | 5 | Medium | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0003 | FS02 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0027\_ATG | ATG-SOW\_attach2.pdf | 2019507 | 2026-01-19 10:10 | scm1160 | CUI banner | 2 | Medium | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0004 | FS02 | \\\\SCM-FS02\\Training\\Security | January\_quiz.docx | 7798772 | 2025-12-30 10:09 | scm1144 | CUI banner | 4 | Medium | Which of these is a CUI banner? |
| DS-2604-0005 | FS01 | \\\\SCM-FS01\\Drawings\\KRS\\2026 | KRS-19045\_revA.pdf | 7198356 | 2025-08-05 09:50 | scm1065 | Distribution statement | 12 | High | DISTRIBUTION STATEMENT E. Distribution authorized to... |
| DS-2604-0006 | FS02 | \\\\SCM-FS02\\Forms | F-131\_Quote\_template.docx | 6995706 | 2025-01-02 16:28 | scm1171 | CUI keyword | 4 | Low | This quotation contains no CUI |
| DS-2604-0007 | FS01 | \\\\SCM-FS01\\Drawings\\VND\\2026 | VND-27436\_revE.docx | 3049165 | 2026-03-04 07:21 | scm1103 | CUI banner | 13 | High | CUI//SP-CTI  RF COUPLER |
| DS-2604-0008 | FS01 | \\\\SCM-FS01\\Programs\\ATG\\2025 | ATG-87328\_revB.step | 3962185 | 2026-02-03 06:05 | scm1033 | CUI banner | 7 | High | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0009 | FS01 | \\\\SCM-FS01\\Jobs\\HRP\\2026 | HRP-35259\_revE.pdf | 1211539 | 2025-03-04 11:27 | scm1065 | CUI banner | 4 | High | CUI//SP-CTI  GIMBAL RING |
| DS-2604-0010 | LIMS01 | E:\\LIMS\\attachments\\2025Q4 | WO41925\_data.pdf | 6668799 | 2026-04-09 13:18 | svc-lims | CUI banner | 4 | High | CUI//SP-CTI  MEASUREMENT DATA SHEET |
| DS-2604-0011 | GCC High | https://scm.sharepoint.us/sites/Engineering | HRP\_review\_716.docx | 3647101 | 2025-09-14 06:44 | scm1223 | CUI banner | 4 | High | CUI  Controlled by: customer program office |
| DS-2604-0012 | FS01 | \\\\SCM-FS01\\Programs\\VND\\2025 | VND-72234\_revD.pdf | 6003074 | 2025-10-16 13:42 | scm1185 | CUI banner | 11 | High | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0013 | FS01 | \\\\SCM-FS01\\Drawings\\VND\\2025 | VND-89665\_revE.tif | 2689111 | 2025-11-22 11:44 | scm1219 | Distribution statement | 12 | High | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0014 | LIMS01 | E:\\LIMS\\attachments\\2025Q4 | WO46865\_data.pdf | 6314271 | 2026-03-06 10:59 | svc-lims | CUI banner | 2 | High | CUI//SP-CTI  MEASUREMENT DATA SHEET |
| DS-2604-0015 | FS01 | \\\\SCM-FS01\\Jobs\\VND\\2026 | VND-44423\_revA.tif | 1758765 | 2026-04-08 08:19 | scm1125 | CUI banner | 4 | High | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0016 | FS01 | \\\\SCM-FS01\\Intake\\VND\\2025 | VND-39571\_rev-.pdf | 3258972 | 2025-12-05 10:54 | scm1210 | CUI banner | 6 | High | CUI//SP-CTI  RF COUPLER |
| DS-2604-0017 | FS01 | \\\\SCM-FS01\\Intake\\LMB\\2025 | LMB-43296\_revB.tif | 9128743 | 2025-07-09 07:31 | scm1288 | CUI banner | 2 | High | CUI//SP-CTI  TEST SET CHASSIS |
| DS-2604-0018 | GCC High | https://scm.sharepoint.us/sites/Engineering | VND\_review\_821.docx | 1772622 | 2025-07-21 07:08 | scm1077 | CUI banner | 9 | High | CUI  Controlled by: customer program office |
| DS-2604-0019 | GCC High | https://scm.sharepoint.us/sites/Projects | VND\_report\_642.docx | 5633823 | 2026-02-16 17:54 | scm1264 | CUI banner | 6 | High | CUI  Controlled by: customer program office |
| DS-2604-0020 | FS01 | \\\\SCM-FS01\\Jobs\\KRS\\2026 | KRS-56646\_revC.pdf | 1627191 | 2025-11-01 18:01 | scm1089 | Distribution statement | 6 | High | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0021 | LIMS01 | E:\\LIMS\\attachments\\2026Q1 | WO45871\_data.pdf | 9331049 | 2026-03-02 10:50 | svc-lims | CUI banner | 1 | High | CUI//SP-CTI  MEASUREMENT DATA SHEET |
| DS-2604-0022 | GCC High | https://scm.sharepoint.us/sites/Projects | LMB\_report\_347.docx | 4064886 | 2026-03-01 09:43 | scm1148 | CUI banner | 7 | Medium | CUI  Controlled by: customer program office |
| DS-2604-0023 | FS01 | \\\\SCM-FS01\\Drawings\\LMB\\2026 | LMB-52289\_rev-.pdf | 9367657 | 2025-03-13 12:05 | scm1093 | CUI banner | 5 | High | CUI//SP-CTI  NOZZLE INSERT |
| DS-2604-0024 | LIMS01 | E:\\LIMS\\attachments\\2025Q3 | WO42816\_data.pdf | 1555365 | 2025-08-02 13:55 | svc-lims | CUI banner | 2 | High | CUI//SP-CTI  MEASUREMENT DATA SHEET |
| DS-2604-0025 | FS01 | \\\\SCM-FS01\\Jobs\\ATG\\2025 | ATG-45869\_revA.step | 6170284 | 2025-05-13 09:32 | scm1077 | Distribution statement | 7 | Medium | DISTRIBUTION STATEMENT E. Distribution authorized to... |
| DS-2604-0026 | GCC High | https://scm.sharepoint.us/sites/Engineering | VND\_review\_789.docx | 3919041 | 2025-05-12 09:16 | scm1142 | CUI banner | 8 | High | CUI  Controlled by: customer program office |
| DS-2604-0027 | FS02 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61303\_rev-.step | 3355272 | 2026-04-12 09:51 | scm1206 | Distribution statement | 3 | High | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0028 | FS01 | \\\\SCM-FS01\\Drawings\\LMB\\2025 | LMB-63216\_revA.tif | 2914398 | 2025-05-22 16:47 | scm1288 | Distribution statement | 5 | Medium | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0029 | FS01 | \\\\SCM-FS01\\Jobs\\KRS\\2025 | KRS-93245\_rev-.step | 8098428 | 2025-08-25 17:07 | scm1226 | CUI banner | 1 | High | CUI//SP-CTI  RF COUPLER |
| DS-2604-0030 | FS01 | \\\\SCM-FS01\\Drawings\\HRP\\2025 | HRP-78912\_rev-.docx | 7080927 | 2026-02-17 13:41 | scm1153 | CUI banner | 5 | High | CUI//SP-CTI  TEST SET CHASSIS |
| DS-2604-0031 | FS02 | \\\\SCM-FS02\\Quotes\\2026\\RFQ-26-0118\_KRS | KRS-61310\_tolerance\_notes.docx | 3830020 | 2026-04-08 10:11 | scm1206 | Distribution statement | 2 | Medium | DISTRIBUTION STATEMENT D. Distribution authorized to the... |
| DS-2604-0032 | FS02 | \\\\SCM-FS02\\Forms | F-118\_Destruction\_record\_blank.docx | 2808206 | 2025-08-01 12:00 | scm1152 | CUI keyword | 3 | Low | CUI category: \_\_\_\_\_\_ |
| DS-2604-0033 | FS01 | \\\\SCM-FS01\\Programs\\LMB\\2025 | LMB-57952\_rev-.step | 2362149 | 2026-01-05 09:11 | scm1161 | Distribution statement | 4 | High | DISTRIBUTION STATEMENT E. Distribution authorized to... |
| DS-2604-0034 | FS01 | \\\\SCM-FS01\\Jobs\\ATG\\2026 | ATG-88895\_revA.step | 1222448 | 2025-05-12 06:08 | scm1093 | CUI banner | 6 | High | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0035 | FS01 | \\\\SCM-FS01\\Drawings\\ATG\\2025 | ATG-65698\_revA.docx | 3201059 | 2026-02-10 17:43 | scm1153 | CUI banner | 1 | High | CUI//SP-CTI  PRESSURE PORT |
| DS-2604-0036 | GCC High | https://scm.sharepoint.us/sites/Quality | VND\_deviation\_781.docx | 3695616 | 2026-01-19 09:08 | scm1011 | CUI banner | 2 | Medium | CUI  Controlled by: customer program office |
| DS-2604-0037 | FS01 | \\\\SCM-FS01\\Drawings\\LMB\\2025 | LMB-36903\_revA.tif | 8871262 | 2026-03-17 15:58 | scm1038 | CUI banner | 2 | High | CUI//SP-CTI  WAVEGUIDE FLANGE |
| DS-2604-0038 | FS01 | \\\\SCM-FS01\\Intake\\KRS\\2025 | KRS-79111\_revE.pdf | 1750210 | 2025-11-20 10:23 | scm1089 | CUI banner | 12 | High | CUI//SP-CTI  GAGE BLOCK SET |
| DS-2604-0039 | FS01 | \\\\SCM-FS01\\Jobs\\ATG\\2025 | ATG-76212\_revE.pdf | 8270263 | 2025-11-18 11:58 | scm1108 | CUI banner | 13 | High | CUI//SP-CTI  TEST SET CHASSIS |
| DS-2604-0040 | FS01 | \\\\SCM-FS01\\Drawings\\LMB\\2026 | LMB-88071\_revE.step | 4149733 | 2025-05-01 12:12 | scm1202 | Distribution statement | 9 | High | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0041 | FS01 | \\\\SCM-FS01\\Jobs\\ATG\\2025 | ATG-83741\_revC.step | 1337566 | 2026-02-16 06:13 | scm1226 | CUI banner | 2 | Medium | CUI//SP-CTI  GIMBAL RING |
| DS-2604-0042 | FS01 | \\\\SCM-FS01\\Jobs\\LMB\\2025 | LMB-41278\_revB.docx | 5546360 | 2025-09-10 10:45 | scm1052 | CUI banner | 1 | High | CUI//SP-CTI  RF COUPLER |
| DS-2604-0043 | LIMS01 | E:\\LIMS\\attachments\\2025Q3 | WO45108\_data.pdf | 585629 | 2026-04-16 13:31 | svc-lims | CUI banner | 3 | High | CUI//SP-CTI  MEASUREMENT DATA SHEET |
| DS-2604-0044 | FS01 | \\\\SCM-FS01\\Programs\\LMB\\2025 | LMB-96934\_revE.docx | 2159048 | 2025-09-30 18:32 | scm1141 | CUI banner | 12 | High | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0045 | GCC High | https://scm.sharepoint.us/sites/Quality | KRS\_deviation\_903.docx | 6081054 | 2026-02-24 14:04 | scm1107 | CUI banner | 9 | Medium | CUI  Controlled by: customer program office |
| DS-2604-0046 | FS01 | \\\\SCM-FS01\\Drawings\\VND\\2026 | VND-69832\_revA.docx | 3952997 | 2025-05-31 07:19 | scm1237 | Distribution statement | 11 | Medium | DISTRIBUTION STATEMENT D. Distribution authorized to... |
| DS-2604-0047 | FS01 | \\\\SCM-FS01\\Intake\\LMB\\2025 | LMB-29154\_revC.pdf | 7537281 | 2025-05-07 12:34 | scm1273 | Distribution statement | 7 | High | DISTRIBUTION STATEMENT C. Distribution authorized to... |
| DS-2604-0048 | FS01 | \\\\SCM-FS01\\Drawings\\VND\\2025 | VND-93847\_revA.tif | 2806656 | 2025-05-20 13:34 | scm1142 | CUI banner | 12 | High | CUI//SP-CTI  ALIGNMENT FIXTURE |
| DS-2604-0049 | FS01 | \\\\SCM-FS01\\Intake\\VND\\2025 | VND-38580\_revB.step | 3032557 | 2025-11-08 07:42 | scm1023 | Distribution statement | 6 | High | DISTRIBUTION STATEMENT E. Distribution authorized to... |
| DS-2604-0050 | FS01 | \\\\SCM-FS01\\Drawings\\KRS\\2026 | KRS-63923\_revC.step | 6983391 | 2025-11-29 15:44 | scm1288 | CUI banner | 8 | Medium | CUI//SP-CTI  TORQUE ADAPTER |
| DS-2604-0051 | FS01 | \\\\SCM-FS01\\Drawings\\HRP\\2025 | HRP-18411\_revD.pdf | 8017952 | 2025-10-04 15:32 | scm1278 | CUI banner | 2 | Medium | CUI//SP-CTI  CONNECTOR SHELL |
| DS-2604-0052 | GCC High | https://scm.sharepoint.us/sites/Quality | LMB\_deviation\_359.docx | 2759726 | 2025-06-05 13:04 | scm1221 | CUI banner | 5 | Medium | CUI  Controlled by: customer program office |
| DS-2604-0053 | FS02 | \\\\SCM-FS02\\Forms | F-113\_CUI\_transmittal\_blank.docx | 1272223 | 2025-05-05 11:30 | scm1041 | CUI keyword | 4 | Low | CUI  (transmittal, blank) |
| DS-2604-0054 | FS01 | \\\\SCM-FS01\\Intake\\LMB\\2026 | LMB-94732\_rev-.docx | 4051484 | 2025-05-27 10:59 | scm1273 | CUI banner | 12 | High | CUI//SP-CTI  PRESSURE PORT |
| DS-2604-0055 | GCC High | https://scm.sharepoint.us/sites/Projects | KRS\_review\_107.docx | 1519737 | 2026-03-22 15:26 | scm1099 | CUI banner | 4 | Medium | CUI  Controlled by: customer program office |
| DS-2604-0056 | FS01 | \\\\SCM-FS01\\Drawings\\KRS\\2026 | KRS-89871\_revA.step | 831354 | 2025-12-03 10:58 | scm1161 | CUI banner | 14 | Medium | CUI//SP-CTI  TEST SET CHASSIS |
| DS-2604-0057 | FS01 | \\\\SCM-FS01\\Drawings\\ATG\\2025 | ATG-40019\_revE.docx | 4092251 | 2026-02-18 06:01 | scm1273 | CUI banner | 1 | High | CUI//SP-CTI  WAVEGUIDE FLANGE |
| DS-2604-0058 | FS01 | \\\\SCM-FS01\\Drawings\\ATG\\2026 | ATG-29300\_revA.docx | 6926774 | 2025-04-18 14:27 | scm1301 | CUI banner | 8 | High | CUI//SP-CTI  THREAD PLUG |
| DS-2604-0059 | FS01 | \\\\SCM-FS01\\Programs\\ATG\\2025 | ATG-93667\_revB.pdf | 4940509 | 2025-08-27 13:53 | scm1011 | Distribution statement | 9 | Medium | DISTRIBUTION STATEMENT D. Distribution authorized to... |

… (353 more rows in the original file)

## 08\_Visitor\_Log\_2026\_Jan-Apr.xlsx

[Open the file](inputs/08_Visitor_Log_2026_Jan-Apr.xlsx) · Excel workbook, 18 KB

**Sheet: Visitor log 2026**

| Visitor log, main lobby   01/05/2026 to 04/24/2026   (transcribed from the front desk book; names withheld) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Log no. | Date | In | Out | Company | Initials | Purpose | Zone | Badge | Escort | Remarks |
| 26-0001 | 2026-01-05 | 08:03 | 08:19 | Parcel carrier | HH | Signature delivery | 1 | V-08 | n/a Zone 1 |   |
| 26-0002 | 2026-01-06 | 12:19 | 12:45 | Tri-County Gas &amp; Welding Supply | HD | Cylinder delivery, gas cage | 2 | V-03 | scm1172 |   |
| 26-0003 | 2026-01-06 | 15:39 | 15:56 | Applicant, temp agency | LJ | Orientation | 1 | V-16 |   |   |
| 26-0004 | 2026-01-07 | 08:38 | 08:58 | Mesa Grande Coffee | TF | Machine refill, break room | 1 | V-17 |   |   |
| 26-0005 | 2026-01-07 | 11:21 | 11:40 | Parcel carrier | NS | Signature delivery | 1 | V-14 | n/a Zone 1 |   |
| 26-0006 | 2026-01-07 | 11:37 | 13:13 | Antigua Test Group | FF | Witness calibration | 2 | V-02 | scm1226 |   |
| 26-0007 | 2026-01-08 | 08:58 | 11:16 | Accreditation body assessor | DA | Document review | 2 | V-15 | scm1023 |   |
| 26-0008 | 2026-01-08 | 11:25 | 14:57 | Antigua Test Group | DB | Witness calibration | 2 | V-06 | scm1058 |   |
| 26-0009 | 2026-01-08 | 14:57 | 15:28 | Corona Uniform Service | GK | Uniform exchange, locker room by Lab D | 2 | V-07 | scm1172 |   |
| 26-0010 | 2026-01-09 | 12:40 | 15:22 | Kestrel Ridge Systems | HB | Customer source inspection | 2 | V-17 | scm1070 |   |
| 26-0011 | 2026-01-12 | 09:00 | 10:51 | Riverside Fire Prevention | HW | Annual inspection | 2 | V-13 | scm1253 |   |
| 26-0012 | 2026-01-12 | 10:55 | 11:16 | Parcel carrier | WG | Signature delivery | 1 | V-13 |   |   |
| 26-0013 | 2026-01-13 | 09:37 | 13:13 | Antigua Test Group | EB | Witness calibration | 2 | V-06 | scm1153 |   |
| 26-0014 | 2026-01-13 | 10:40 | 11:40 | Inland Crest Technologies | LE | Server room work | 2 | V-09 | scm1050 |   |
| 26-0015 | 2026-01-13 | 10:55 | 11:15 | Tri-County Gas &amp; Welding Supply | LN | Cylinder delivery, gas cage | 2 | V-08 | scm1288 |   |
| 26-0016 | 2026-01-13 | 14:16 | 15:24 | Accreditation body assessor | FA | Document review | 2 | V-15 | scm1276 |   |
| 26-0017 | 2026-01-14 | 10:31 | 12:50 | Antigua Test Group | WC | Witness calibration | 2 | V-06 | scm1237 |   |
| 26-0018 | 2026-01-14 | 11:12 | 11:30 | Mesa Grande Coffee | CN | Machine refill, break room | 1 | V-08 |   | Badge swapped, first one faulty |
| 26-0019 | 2026-01-15 | 10:10 | 10:31 | Applicant, temp agency | SK | Orientation | 1 | V-07 |   |   |
| 26-0020 | 2026-01-15 | 10:37 | 10:54 | Applicant, temp agency | DH | Orientation | 1 | V-10 |   |   |
| 26-0021 | 2026-01-15 | 11:00 | 11:33 | Corona Uniform Service | GJ | Uniform exchange, locker room by Lab D | 2 | V-10 | scm1178 |   |
| 26-0022 | 2026-01-15 | 15:01 | 15:24 | Mesa Grande Coffee | RD | Machine refill, break room | 1 | V-08 |   |   |
| 26-0023 | 2026-01-16 | 10:23 | 10:40 | Parcel carrier | TB | Signature delivery | 1 | V-18 |   |   |
| 26-0024 | 2026-01-16 | 12:29 | 12:46 | Mesa Grande Coffee | LN | Machine refill, break room | 1 | V-17 |   |   |
| 26-0025 | 2026-01-16 | 14:36 | 17:10 | Kestrel Ridge Systems | PH | Customer source inspection | 2 | V-09 | scm1253 |   |
| 26-0026 | 2026-01-19 | 12:25 | 14:42 | Antigua Test Group | AW | Witness calibration | 2 | V-06 | scm1119 |   |
| 26-0027 | 2026-01-20 | 09:18 | 09:39 | Tri-County Gas &amp; Welding Supply | LC | Cylinder delivery, gas cage | 2 | V-12 | scm1130 |   |
| 26-0028 | 2026-01-20 | 11:05 | 11:29 | Harper Ordnance | PW | Gage pick-up | 1 | V-18 |   |   |
| 26-0029 | 2026-01-20 | 15:05 | 15:26 | Harper Ordnance | HM | Gage pick-up | 1 | V-08 |   |   |
| 26-0030 | 2026-01-21 | 10:24 | 13:18 | Vandalia Aerostructures | JJ | Customer audit | 2 | V-11 | scm1105 |   |
| 26-0031 | 2026-01-21 | 10:49 | 11:06 | Applicant, temp agency | SC | Orientation | 1 | V-16 |   |   |
| 26-0032 | 2026-01-21 | 15:01 | 17:10 | Inland Crest Technologies | HF | Server room work | 2 | V-11 | scm1265 |   |
| 26-0033 | 2026-01-22 | 11:05 | 11:39 | Harper Ordnance | MB | Gage pick-up | 1 | V-01 |   |   |
| 26-0034 | 2026-01-22 | 13:26 | 13:43 | Corona Uniform Service | KS | Uniform exchange, locker room by Lab D | 2 | V-03 | scm1273 |   |
| 26-0035 | 2026-01-22 | 15:53 | 16:25 | Parcel carrier | MP | Signature delivery | 1 | V-12 | n/a Zone 1 |   |
| 26-0036 | 2026-01-23 | 14:21 | 14:50 | Parcel carrier | JG | Signature delivery | 1 | V-08 | n/a Zone 1 |   |
| 26-0037 | 2026-01-23 | 15:40 | 16:14 | Harper Ordnance | WL | Gage pick-up | 1 | V-16 |   |   |
| 26-0038 | 2026-01-26 | 15:03 | 15:36 | Mesa Grande Coffee | TN | Machine refill, break room | 1 | V-14 |   |   |
| 26-0039 | 2026-01-27 | 09:10 | 09:34 | Tri-County Gas &amp; Welding Supply | SP | Cylinder delivery, gas cage | 2 | V-07 | scm1169 |   |
| 26-0040 | 2026-01-27 | 12:32 | 13:42 | Riverside Fire Prevention | AT | Annual inspection | 2 | V-08 | scm1111 |   |
| 26-0041 | 2026-01-27 | 14:40 | 16:41 | Antigua Test Group | EG | Witness calibration | 2 | V-16 | scm1019 |   |
| 26-0042 | 2026-01-28 | 10:02 | 10:37 | Job applicant | FG | Interview | 1 | V-04 | n/a Zone 1 |   |
| 26-0043 | 2026-01-28 | 12:07 | 12:38 | Harper Ordnance | AW | Gage pick-up | 1 | V-04 | n/a Zone 1 |   |
| 26-0044 | 2026-01-29 | 09:01 | 11:11 | Inland Crest Technologies | BS | Server room work | 2 | V-03 | scm1307 |   |
| 26-0045 | 2026-01-29 | 10:06 | 13:37 | Inland Crest Technologies | HT | Server room work | 2 | V-11 | scm1111 |   |
| 26-0046 | 2026-01-29 | 10:39 | 10:54 | Corona Uniform Service | TP | Uniform exchange, locker room by Lab D | 2 | V-05 | scm1070 |   |
| 26-0047 | 2026-01-29 | 15:39 | 17:10 | Antigua Test Group | HM | Witness calibration | 2 | V-07 | scm1107 |   |
| 26-0048 | 2026-01-30 | 08:12 | 11:32 | Accreditation body assessor | DF | Document review | 2 | V-14 | scm1029 |   |
| 26-0049 | 2026-01-30 | 08:22 | 11:58 | Vandalia Aerostructures | TN | Customer audit | 2 | V-02 | scm1039 |   |
| 26-0050 | 2026-01-30 | 13:07 | 14:29 | Kestrel Ridge Systems | LK | Customer source inspection | 2 | V-01 | scm1288 |   |
| 26-0051 | 2026-02-02 | 08:29 | 09:34 | Accreditation body assessor | DM | Document review | 2 | V-12 | scm1278 |   |
| 26-0052 | 2026-02-02 | 14:37 | 15:02 | Customer walk-in | CJ | Drop-off | 1 | V-16 |   |   |
| 26-0053 | 2026-02-03 | 10:07 | 10:26 | Parcel carrier | AP | Signature delivery | 1 | V-04 |   |   |
| 26-0054 | 2026-02-03 | 12:42 | 13:10 | Mesa Grande Coffee | JG | Machine refill, break room | 1 | V-18 |   |   |
| 26-0055 | 2026-02-03 | 13:28 | 13:58 | Tri-County Gas &amp; Welding Supply | BP | Cylinder delivery, gas cage | 2 | V-02 | scm1288 |   |
| 26-0056 | 2026-02-03 | 14:19 | 14:47 | Customer walk-in | CS | Drop-off | 1 | V-14 | n/a Zone 1 |   |
| 26-0057 | 2026-02-04 | 12:54 | 16:01 | Accreditation body assessor | LT | Document review | 2 | V-10 | scm1050 |   |
| 26-0058 | 2026-02-04 | 13:28 | 14:03 | Job applicant | NM | Interview | 1 | V-03 |   |   |

… (151 more rows in the original file)

## 09\_CertBridge\_Compliance\_Letter\_2026-04-16.pdf

[Open the file](inputs/09_CertBridge_Compliance_Letter_2026-04-16.pdf) · PDF, 3 KB

```
CertBridge
CertBridge Software, Inc.   Trust and Compliance   Tempe, Arizona
Page 1
April 16, 2026
Sycamore Canyon Metrology, Inc.
Attention: Latoya Vandenberg, Director of IT
Tenant: scm-riverside
Compliance statement for defense customers
Thank you for your questions about the security of your CertBridge tenant. Our answers are below and
may be shared with your assessor.
Hosting
The CertBridge application runs on AWS GovCloud (US), which is authorized at FedRAMP High.
Customer data stays in the United States and is handled only by U.S. persons. Files are encrypted in
transit and at rest with FIPS-validated modules.
Our own program
CertBridge completed a SOC 2 Type II examination for the period ended December 31, 2025, with no
exceptions. We are working toward our own FedRAMP Moderate authorization. An advisory firm
reviewed us against the Moderate baseline in February 2026. Thirty-one controls remain open on our
plan, and we expect an assessment by an accredited third-party assessment organization in the first
half of 2027.
Your tenant
As of today your tenant holds 1,864 documents. Uploaders marked 212 of these as CUI. Documents
are kept until you or your customer closes the job. On closure of a tenant we purge all content within
two business days and issue a deletion certificate.
Contract terms
Our standard terms do not include the cyber incident reporting, malware submission and media
preservation terms of DFARS 252.204-7012. We can discuss an addendum once our authorization is
complete.
Sincerely,
CertBridge Trust and Compliance Team
Reference TC-26-0388
```

## 10\_Kestrel\_Ridge\_Award\_Conditions\_2026-05-05.pdf

[Open the file](inputs/10_Kestrel_Ridge_Award_Conditions_2026-05-05.pdf) · PDF, 3 KB

```
Kestrel Ridge Systems, Inc.
Supplier Security and Compliance   San Diego, California
Page 1
May 5, 2026
Graciela Holmes, President
Sycamore Canyon Metrology, Inc.
Riverside, California
Subcontract KRS-26-0417, calibration and test set support: conditions of award
Dear Ms. Holmes:
Kestrel Ridge Systems intends to award the subcontract above to your company on June 30, 2026.
The base year is valued at $2,340,000, with two option years. The work requires your company to store
and process controlled technical information. The prime contract includes DFARS 252.204-7021, and
we must flow its requirements to you.
Cybersecurity conditions
1. You must hold a current CMMC status of Level 2 (Self), either Final or Conditional, on or before the
award date. The status must cover every information system that will process, store or transmit our
information.
2. The results and the affirmation by your Affirming Official must be entered in the Supplier
Performance Risk System (SPRS). Please send us the CMMC unique identifier and status date.
3. If your status is Conditional, please tell us which requirements are open and the date by which you
will close them.
4. Our customer has told us to expect Level 2 (C3PAO) as a condition of the first option year.
Current record
Our supplier file shows one SPRS entry for CAGE code 7Q4M2: NIST SP 800-171 DoD Assessment,
Basic, score 110, assessment date 02/14/2024. We see no CMMC status.
Award date
The present order expires on June 30, and we cannot extend it. If the status is not in place on that date,
we will place the base year with our second source. Please tell me by June 5 if you expect any
difficulty.
Sincerely,
Kathryn Cunningham
Manager, Supplier Security
kathryn.cunningham@kestrelridgesystems.com
```

## 11\_IT\_Work\_Plan\_Summer\_2026.xlsx

[Open the file](inputs/11_IT_Work_Plan_Summer_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Work plan**

| Information technology work plan, summer 2026   L. Vandenberg   issued 05/07/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ref | Task | POA&amp;M item | Asked for by | Priority | IT hours | Outside cost (\$) | Planned start | Planned finish | Dependencies and notes |
| WP-01 | Return FW01 and FW02 from PalisadeOS 7.4.7 to 7.4.5 | P-06 | ICT | High | 12 |   | 2026-06-01 | 2026-06-02 |   |
| WP-02 | Install malware-scanning gateway in front of test equipment VLAN 40 | P-08 | ICT | High | 40 | 31400 | 2026-06-02 | 2026-06-11 | Gateway in stock at distributor |
| WP-03 | Update firmware on six networked printers | P-05 | Director of IT | High | 14 |   | 2026-06-11 | 2026-06-15 |   |
| WP-04 | Support the incident response tabletop exercise |   | Facility Security | Medium | 10 |   | 2026-06-17 | 2026-06-17 | Planned for 06/17/2026; may be moved |
| WP-05 | Replace LogHarbor with a FedRAMP Moderate log platform | P-03 | ICT | High | 56 | 48600 | 2026-06-16 | 2026-06-29 | Annual subscription |
| WP-06 | Set rules and monitoring for Java, PDF JavaScript and ActiveX | P-07 | ICT | Medium | 8 |   | 2026-06-29 | 2026-06-30 |   |
| WP-07 | Document terms and authorization for three customer portals | P-02 | Quality Manager | Medium | 6 |   | 2026-06-30 | 2026-07-01 | Customers have already sent their terms |
| WP-08 | Tag, assign and register pool USB drives; revise media policy | P-04 | Laboratory Manager | Medium | 12 |   | 2026-07-01 | 2026-07-03 |   |
| WP-09 | Application control: move remaining endpoints from audit to enforced |   | ICT | Medium | 36 |   | 2026-07-03 | 2026-07-13 | Three rings, one week apart |
| WP-10 | Move customer drawing exchange from CertBridge to the GCC High customer site; close and purge the CertBridge tenant |   | Laboratory Manager | Low | 22 |   | 2026-07-13 | 2026-07-16 | Customers need 10 business days notice before cutover. Notice can go out 06/01/2026. GCC High site is built. |
| WP-11 | Start ICT Managed Log Review tier (change order CO-07) |   | Director of IT | Low | 6 | 9800 | 2026-07-16 | 2026-07-17 | ICT can begin weekly reviews from 06/15/2026 if CO-07 is signed by 06/05/2026. Annual fee |
| WP-12 | Extend Duo at Windows logon to the 47 business network users |   | Director of IT | Low | 30 | 2100 | 2026-07-17 | 2026-07-24 | Tokens on the shelf |
| WP-13 | Replace three Report Room PCs (SCM-WS-061 to 063), normal refresh |   | Laboratory Manager | Low | 10 | 4350 | 2026-07-24 | 2026-07-27 | Windows 11 units arrive 06/12/2026 |
| WP-14 | Sensitivity labels and data loss prevention for outbound e-mail | P-01 | Director of IT | Medium | 60 |   | 2027-01-04 | 2027-01-29 | Set for January by choice, after year-end shipments. Licenses already held. |

**Sheet: Capacity**

| Capacity and rules |   |
|---|---|
| Hours available | 32 hours a week for project work, SCM and ICT staff together (6.4 hours each working day, Monday to Friday) |
| First day available | 2026-06-01 |
| Before that date | No project hours. The team is committed to the ISO/IEC 17025 surveillance visit, which ends 05/29/2026. |
| June 19 | Normal working day at SCM |
| Extra hours | None to be had. ICT has no more engineer time for SCM before September. |
| Splitting tasks | Tasks may be reordered, split and run side by side. Hours are totals and have been checked with ICT. |
| How this plan was ordered | POA&amp;M items first, then requests in the order received. |
| Items with no IT hours | Facility and paper procedures (doors, keys, visitors, training) are handled by the Facility Security Manager and are not on this plan. |

## 12\_Operational\_Plans\_of\_Action\_Register.pdf

[Open the file](inputs/12_Operational_Plans_of_Action_Register.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Sycamore Canyon Metrology, Inc.
Operational plans of action register   Printed 04/30/2026   Owner: L. Vandenberg, Director of IT
Page 1
OPA-2026-01 Firewall release later than validated release
Field
Entry
Opened
02/13/2026
Assets
SCM-FW01, SCM-FW02 (Palisade PF-460)
Condition
Both firewalls have run the FIPS-validated PalisadeOS 7.4.5 in FIPS mode since installation in
August 2025. Advisory PSA-2026-014 (critical, 02/11/2026) reported an authentication bypass in
the VPN service of releases up to 7.4.6, with active exploitation. Release 7.4.7 corrects it. The
validated certificate does not yet list 7.4.7.
Action taken
7.4.7 installed 02/13/2026. FIPS mode remains on. Algorithms and key sizes unchanged.
Plan
Palisade to add 7.4.7 to its certificate. Confirm the listing, then update Appendix C of the SSP and
close.
Interim measures
Same cryptographic library version as 7.4.5, per maker statement of 02/20/2026. Management
interface reachable only from MGMT01. Intrusion prevention signature for PSA-2026-014 enabled.
Status
Open
Review date
Reviewed by
Progress recorded
02/27/2026
L. Vandenberg, ICT
Maker statement received. Case 558120 opened with Palisade.
03/13/2026
L. Vandenberg, ICT
Palisade confirms test laboratory has received 7.4.7 for revalidation.
04/10/2026
L. Vandenberg, ICT
Laboratory testing complete. Submission made 04/06/2026. Listing
expected third quarter 2026.
OPA-2026-02 Application control tuning
Field
Entry
Opened
01/12/2026
Assets
All managed endpoints and servers
Condition
First deployment of application control at SCM. No allow list or deny list was in force before this
date. Policy SCM-WDAC-01 assigned in audit mode so that legitimate programs can be identified
before blocking begins.
Plan
Move endpoints to enforced mode in rings as tuning allows.
Interim measures
Standard users have no administrator rights.
Status
Open
Review date
Reviewed by
Progress recorded
02/13/2026
L. Vandenberg, ICT
6 devices enforced. Report writing tool blocked in test; rule added.
03/13/2026
L. Vandenberg, ICT
11 devices enforced.
04/10/2026
L. Vandenberg, ICT
15 devices enforced. Remaining rings wait for IT time after the
accreditation visit.

--- page 2 of 2 ---
Sycamore Canyon Metrology, Inc.
Operational plans of action register   Printed 04/30/2026   Owner: L. Vandenberg, Director of IT
Page 2
OPA-2026-03 Loading dock camera failed
Field
Entry
Opened
02/03/2026
Condition
Camera 6 lost power after water entered the housing. Guard checks every two hours in the interim.
Action taken
Camera and housing replaced 02/09/2026. Recording confirmed.
Status
Closed 02/10/2026
```
