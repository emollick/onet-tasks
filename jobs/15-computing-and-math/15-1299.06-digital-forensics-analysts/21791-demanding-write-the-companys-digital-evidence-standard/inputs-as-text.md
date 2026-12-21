# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AAR\_IR-2026-007.docx

[Open the file](inputs/AAR_IR-2026-007.docx) · Word document, 40 KB

#### After-Action Report – IR-2026-007

Enclave intrusion, August 2026. Issued October 9, 2026 by Information Security. Times are Central Daylight Time (UTC-5) unless marked.

##### 1. What happened

An outside party used a valid administrator account and the remote access gateway to reach the engineering enclave. They ran a credential-dumping tool on the PDM server, DCMH-PDM01, and copied about 3.1 GB of released drawings before the account was disabled. The copied folders held work for both Menekaunee Shipbuilding and Elizabeth River Naval Systems. Seven systems were known to be affected: PDM01, both enclave domain controllers, laptop ENG-LT-117 and workstations ENG-WS-014, -022 and -037.

We do not know when the intrusion began. The oldest sign-in record we could export, dated July 18, 2026, already shows the stolen account in use from an unfamiliar network.

##### 2. Timeline

| **When**             | **Event**                                                                                                                                         | **Source**    |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Sat 8/15 02:14       | EDR raises a high-severity alert on PDM01: credential-dumping tool, run by an administrator account.                                              | EDR           |
| Sat 8/15 02:31       | The after-hours monitoring service opens a ticket: 'Hands-on activity likely. Admin account in use over VPN from a hosting provider.'             | Ticket 88413  |
| Sat 8/15 02:52       | Monitoring service calls the on-call number and leaves a voicemail.                                                                               | Ticket 88413  |
| Sat 8/15 09:40       | On-call technician picks up the message and disables the account. Holds the power button on ENG-LT-117 until it shuts down, as the standard says. | Interview     |
| Sat 8/15 10:15       | Digital Evidence Request (IS-F-22) emailed for three signatures.                                                                                  | Email         |
| Mon 8/17 15:20       | Third signature received.                                                                                                                         | IS-F-22       |
| Mon 8/17 16:05       | Collection starts. Oldest event in the enclave DC Security log is Sat 8/15 13:34. The PDM01 file access log also starts after the copying ended.  | Case notes    |
| Mon 8/17 to Wed 8/19 | Seven systems imaged. Images total 4.62 TB.                                                                                                       | Custody forms |
| Tue 8/18 13:10       | Incident Team meets and confirms the incident.                                                                                                    | Minutes       |
| Thu 8/20 11:10       | Incident report submitted to the Department of Defense.                                                                                           | Case notes    |
| Fri 8/21 10:00       | Written notice to both customers.                                                                                                                 | Email         |
| Sun 8/23 09:00       | Packet capture exported from the boundary sensor. Oldest packet is Sun 8/16, about 09:15.                                                         | Case notes    |
| Fri 10/9             | Case closed.                                                                                                                                      | Register      |

##### 3. What went well

- The EDR alert was accurate and fast, and the monitoring service read it correctly.

- All seven affected systems were imaged in full, so the Department of Defense could have had them if it had asked. It has not asked so far.

- The report to the Department of Defense went in 46 hours after the incident was confirmed, inside the 72-hour requirement.

##### 4. What did not go well

| **No.** | **Finding**                                                                                                                                                                                                                                                                                       |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| F1      | Under our own rules nobody could copy anything until three people had signed. It took from Saturday morning to Monday afternoon. The enclave domain controllers hold about two days of security events.                                                                                           |
| F2      | ENG-LT-117 was encrypted with BitLocker and a start-up PIN. Its recovery key had not been saved to the directory, so once it was powered off the image could not be read. The attacker's tools had been in memory. As of September 30, 171 of 218 company laptops have a saved recovery key.      |
| F3      | The analysts read the VPN log time of 07:14 as local time. It is UTC. Employee E-2204 had badged in at 07:14 local that morning and was treated as a suspect for two days. E-2204's workstation was examined without notice to the union committeeperson. The grievance was settled in September. |
| F4      | Full packet capture covering the night of August 15 had been overwritten by the time anyone asked for it.                                                                                                                                                                                         |
| F5      | One image failed its MD5 check when it was re-verified on September 2. With one hash and no acquisition log kept, we could not say whether the source drive was failing or the copy had changed. It was re-imaged.                                                                                |
| F6      | A drive went from the server room to room 118 with no entry on the custody form.                                                                                                                                                                                                                  |
| F7      | We asked Northgate Digital Forensics to look at the attacker's tool kit. Their platform passed it automatically to a public scanning service. The archive included a file named with a Menekaunee drawing number.                                                                                 |
| F8      | The tool kit was emailed to the contracting officer, as the standard says, and was stopped by the Navy mail filter. The Department of Defense has the hash only.                                                                                                                                  |
| F9      | The DoD report was filed by the IT compliance administrator, who holds the company's only medium assurance certificate. It expires January 31, 2027. That person was on vacation from August 16 and drove back to file. The incident report number was not passed to either customer.             |

##### 5. Recommendations

**R1** Replace IS-STD-014.

**R2** Give the on-call technician a number that rings, and clear authority to act.

**R3** Replace the paper IS-F-22 with electronic signature.

**R4** Set retention so that the first event of a case is still on hand when we preserve evidence, in at least nine of ten cases like those in our register.

**R5** Keep logs 90 days on every system. On a first look at the register, that covers nine cases in ten.

**R6** Record a second hash for every image.

**R7** Treat the mix of local and UTC times in our logs as a known hazard.

**R8** Decide what Northgate may be sent.

## IS-POL-001\_Document\_Control.pdf

[Open the file](inputs/IS-POL-001_Document_Control.pdf) · PDF, 4 KB

```
IS-POL-001 Rev F   Duck Creek Marine Hydraulics, Inc.
Page 1
IS-POL-001 Rev F – Document Control for Policies and Standards
Owner: Policy Review Board. Effective February 2, 2026.
1. Form
1.1  A standard states requirements. Explanation belongs in a guideline.
1.2  The body of a standard shall not exceed 12 pages. Appendices are not counted.
1.3  Each requirement shall carry its own number (for example 014-07) and state one duty. 'Shall' marks a
requirement. 'Should', 'appropriate', 'timely' and 'as needed' are not used in requirements.
1.4  Each requirement shall name a responsible role, a time limit or frequency that runs from a defined event, and the
record that shows it was done. Roles are used, not people's names.
1.5  Each requirement shall cite its source: a law, a contract term, an incident finding or a board decision.
1.6  A standard used by shift or on-call staff shall include a single-page action card that can be used without the rest
of the document.
2. Requirements the company cannot yet meet
2.1  The board will not approve a requirement that cannot be met on the effective date, unless the standard lists the
gap, an interim measure, an owner and a completion date.
2.2  The effective date shall be at least 30 days after board approval.
3. Comments and approval
3.1  Every comment received in review shall be answered: accepted, accepted with changes, or declined, with the
reason. The requirement number that deals with it shall be given.
3.2  A conflict with another company procedure shall be named, with the change needed to that procedure.
3.3  The board meets on the fourth Tuesday of the month. Papers are due to the chair by noon on the Friday before.
4. Exceptions
4.1  Every standard shall say who may grant an exception, for how long, and where it is recorded. No exception may
exceed twelve months. A duty set by law or contract cannot be waived by exception.
Appendix 1. Records series used by Information Security
Series
Record
Keep for
IS-210
Audit logs and system records not held for a case
As set by the system's standard
IS-220
Case file: request, notes, custody records, reports, exhibits relied on
7 years after the case closes
IS-225
Forensic images and other raw acquisitions
Until the case is closed and every legal
hold, contract period and Government
preservation period has ended. Then
destroy within 60 days.
IS-230
Incident reports to the Government and customers, with proof of
submission
7 years after submission
FC-110
Security camera video
Overwritten by the recorder unless
requested
```

## IS-STD-014\_RevB\_Digital\_Evidence\_Handling.docx

[Open the file](inputs/IS-STD-014_RevB_Digital_Evidence_Handling.docx) · Word document, 39 KB

#### IS-STD-014 Rev B – Digital Evidence Handling

| **Owner**            | **Approved**                      | **Effective** | **Supersedes** |
|----------------------|-----------------------------------|---------------|----------------|
| Information Security | Policy Review Board, May 21, 2019 | July 1, 2019  | Rev A (2016)   |

##### 1. Purpose

This standard describes how computer evidence is collected, examined and reported at Duck Creek Marine Hydraulics, Inc. It applies to all company computers, servers and phones.

##### 2. Authorization

2.1 Evidence shall not be collected from any system until the Digital Evidence Request (form IS-F-22) has been signed by the Human Resources Director, the General Counsel and the IT Manager.

2.2 The signed form shall be attached to the case file.

2.3 Requests received outside business hours (Monday to Friday, 7:00 a.m. to 5:00 p.m.) will be processed on the next business day.

##### 3. Collection

3.1 On arrival the analyst should remove power from the machine by pulling the plug from the back of the computer. Laptops should have the battery removed.

3.2 The hard drive shall be removed and imaged with a write blocker. A full image shall be made in every case.

3.3 An MD5 hash shall be recorded for each image.

3.4 Where an employee is suspected of sending company files to a personal account, the employee should be asked for the user name and password to that account so that the analyst can sign in and check.

3.5 Personal phones used for company mail are collected in the same way as company phones.

##### 4. Logs

4.1 System administrators should keep logs for an appropriate period.

4.2 Logs needed for a case shall be requested from the system administrator by email.

##### 5. Custody

5.1 A chain of custody form (IS-F-23) shall be completed when evidence is first collected.

5.2 Evidence drives shall be kept in the locked cabinet in room 118.

##### 6. Storage and retention

6.1 Images shall be copied to the evidence storage unit.

6.2 Two copies of each item of case evidence shall be kept, in separate locations.

6.3 Evidence shall be kept for 90 days from the date of collection and then deleted.

##### 7. Examination

7.1 The analyst shall work from a copy.

7.2 Times should be reported in local time.

7.3 Suspicious files may be submitted to public scanning websites to find out what they are.

##### 8. Reporting

8.1 The analyst shall write a report for the IT Manager at the end of each case.

8.2 Where an incident involves Navy program information, it shall be reported to the Department of Defense within 72 hours of the Incident Team confirming the incident. The IT Manager shall email a copy of any malicious file to the contracting officer.

8.3 Customers will be told as required by contract.

##### 9. Exceptions

Exceptions may be approved by the IT Manager.

## IT-PRO-031\_RevD\_Employee\_Separation.docx

[Open the file](inputs/IT-PRO-031_RevD_Employee_Separation.docx) · Word document, 38 KB

#### IT-PRO-031 Rev D – Employee Separation, IT Steps

Owner: IT Infrastructure, with Human Resources. Effective November 4, 2025.

| **Step** | **When**                               | **What**                                                                                                       | **Who**         |
|----------|----------------------------------------|----------------------------------------------------------------------------------------------------------------|-----------------|
| 1        | Last working day, at the time HR gives | Disable directory account, VPN profile and badge. Revoke MFA.                                                  | Service Desk    |
| 2        | Last working day                       | Remove the work container from any enrolled phone. Company phones are factory reset and returned to stock.     | Service Desk    |
| 3        | Last working day                       | Collect laptop, dock, badge and any company USB drives. Note the asset tag on the checklist.                   | Supervisor      |
| 4        | Within 1 business day                  | Remove the Microsoft 365 licence. The mailbox and OneDrive are then left to the service's own deletion timers. | Service Desk    |
| 5        | Within 5 business days                 | Wipe and re-image the laptop. Return to stock for reissue.                                                     | Service Desk    |
| 6        | Within 5 business days                 | Reassign or delete the home folder as the supervisor asks.                                                     | Infrastructure  |
| 7        | Day 30                                 | HR confirms the checklist is complete and files it.                                                            | Human Resources |

##### Notes

- We had 46 separations in the last twelve months. 14 of them had enclave accounts (design engineering, test and contracts).

- The Service Desk cage holds about 60 laptops. There were 22 spare laptops on December 1, 2026. New-hire demand is about four a month.

- Exit interviews are run by Human Resources. IT is told the separation date, not the reason.

- A hold from the General Counsel stops steps 2, 4, 5 and 6 for the person named.

## Northgate\_retainer\_exhibit\_B.pdf

[Open the file](inputs/Northgate_retainer_exhibit_B.pdf) · PDF, 3 KB

```
Northgate Digital Forensics LLC, Milwaukee, Wisconsin    Retainer NDF-2025-118, Exhibit B
Page 1
Exhibit B – Service Handling
Client: Duck Creek Marine Hydraulics, Inc. Retainer term: April 1, 2025 to March 31, 2028. Prepaid hours
remaining at October 31, 2026: 74.
B.1  Intake. Evidence may be shipped to the Milwaukee laboratory, uploaded through the Northgate Portal, or
examined at Client's site. The hotline is staffed at all hours.
B.2  Option 1, Portal. Standard service. Client uploads images or collections. The Portal runs on commercial cloud
hosting in the eastern United States and holds a SOC 2 Type II report. Work begins within 4 hours.
B.3  Option 2, Laboratory. Client ships encrypted drives to Milwaukee. Findings and extracted data are worked up
in the Portal. Work begins on the next business day after receipt.
B.4  Option 3, On site. Northgate examiners, all U.S. citizens, work at Client's premises on Client's own equipment
and storage. No data leaves the site. Arrival within 24 hours of the call. Same hourly rates, travel at cost.
B.5  Staffing. To give round-the-clock progress under Options 1 and 2, cases are shared with examiners at our
affiliates in Halifax, Nova Scotia and Krakow, Poland.
B.6  Malicious code. Under Options 1 and 2, suspect files are checked automatically against public multi-engine
scanning services. Client may not opt out for single files.
B.7  Deletion. Under Options 1 and 2, Northgate deletes all client data 30 days after its report is delivered. Client
should download anything it wishes to keep.
B.8  Custody and method. Northgate records SHA-256 for every item it receives or creates and keeps a custody
log, which is given to Client with the report.
B.9  Testimony. Examiners are available to testify at the rates in Exhibit A.
```

## case\_register\_2023-12\_to\_2026-11.csv

[Open the file](inputs/case_register_2023-12_to_2026-11.csv) · CSV table, 12 KB

| case\_no | category | segment | cui\_systems\_affected | first\_activity | first\_activity\_basis | detected | evidence\_preserved | closed | outcome | separation\_date | subject | hosts | full\_image\_gb | triage\_gb | analyst\_hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM-2023-001 | Email compromise | Corporate | N | 2023-11-30 | Oldest surviving record | 2023-12-01 | 2023-12-05 | 2024-01-27 | Substantiated |   |   | 1 | 79 | 2 | 17 |
| IR-2023-001 | Intrusion | Corporate | N | 2023-12-20 | Confirmed | 2023-12-20 | 2023-12-20 | 2023-12-24 | No incident |   |   | 1 | 0 | 10 | 4 |
| LS-2023-001 | Litigation support | Corporate | N |   |   | 2023-12-23 | 2023-12-30 | 2024-02-27 | Request completed |   |   | 1 | 100 | 0 | 14 |
| EM-2024-001 | Email compromise | Corporate | N | 2023-12-10 | Oldest surviving record | 2024-01-08 | 2024-01-08 | 2024-01-27 | Partly substantiated |   |   | 1 | 24 | 2 | 16 |
| IR-2024-001 | Intrusion | Corporate | N | 2023-11-27 | Oldest surviving record | 2024-01-25 | 2024-01-27 | 2024-02-19 | Substantiated |   |   | 2 | 412 | 10 | 28 |
| EM-2024-002 | Email compromise | Corporate | N | 2024-01-15 | Confirmed | 2024-02-12 | 2024-02-13 | 2024-03-14 | Substantiated |   |   | 3 | 92 | 2 | 41 |
| IN-2024-001 | Insider - current | Corporate | N | 2024-02-15 | Confirmed | 2024-02-22 | 2024-02-22 | 2024-03-27 | Substantiated |   | E-2345 | 2 | 366 | 9 | 17 |
| IR-2024-002 | Malware | Enclave | Y | 2024-03-04 | Confirmed | 2024-03-06 | 2024-03-08 | 2024-04-12 | Substantiated |   |   | 1 | 470 | 14 | 29 |
| IN-2024-002 | Insider - leaver | Corporate | N | 2024-01-17 | Confirmed | 2024-03-17 | 2024-03-19 | 2024-03-27 | Substantiated | 2024-02-11 | E-2111 | 2 | 398 | 10 | 17 |
| IR-2024-003 | Intrusion | Plant | N | 2024-03-19 | Confirmed | 2024-03-23 | 2024-03-27 | 2024-05-14 | Substantiated |   |   | 1 | 259 | 6 | 10 |
| IR-2024-004 | Intrusion | Plant | N | 2024-03-19 | Confirmed | 2024-03-23 | 2024-03-27 | 2024-03-24 | Duplicate |   |   | 0 | 0 | 0 | 0 |
| IR-2024-005 | Intrusion | Corporate | N | 2024-02-26 | Oldest surviving record | 2024-03-25 | 2024-03-28 | 2024-05-07 | Substantiated |   |   | 1 | 416 | 10 | 18 |
| LS-2024-001 | Litigation support | Corporate | N |   |   | 2024-04-03 | 2024-04-09 | 2024-06-28 | Request completed |   |   | 1 | 177 | 0 | 12 |
| FR-2024-001 | Fraud | Corporate | N | 2024-05-13 | Confirmed | 2024-05-13 | 2024-05-14 | 2024-07-03 | Substantiated |   | E-1811 | 3 | 1100 | 28 | 44 |
| IR-2024-006 | Intrusion | Corporate | N | 2024-04-17 | Confirmed | 2024-05-25 | 2024-05-28 | 2024-07-05 | Substantiated |   |   | 3 | 1071 | 27 | 44 |
| LS-2024-002 | Litigation support | Corporate | N |   |   | 2024-05-27 | 2024-05-31 | 2024-07-22 | Request completed |   |   | 1 | 241 | 0 | 13 |
| EM-2024-003 | Email compromise | Corporate | N | 2024-05-18 | Oldest surviving record | 2024-05-31 | 2024-06-01 | 2024-07-05 | Substantiated |   |   | 1 | 85 | 2 | 15 |
| EM-2024-004 | Email compromise | Corporate | N | 2024-05-02 | Confirmed | 2024-06-06 | 2024-06-09 | 2024-07-02 | Substantiated |   |   | 2 | 26 | 2 | 35 |
| IN-2024-003 | Insider - current | Corporate | N | 2023-11-24 | Confirmed | 2024-06-13 | 2024-06-15 | 2024-08-11 | Partly substantiated |   | E-1839 | 1 | 395 | 10 | 14 |
| IR-2024-007 | Intrusion | Corporate | N | 2024-06-15 | Confirmed | 2024-06-15 | 2024-06-15 | 2024-06-19 | No incident |   |   | 1 | 0 | 8 | 4 |
| IN-2024-004 | Insider - leaver | Corporate | N | 2024-05-30 | Confirmed | 2024-06-30 | 2024-07-02 | 2024-08-04 | Substantiated | 2024-06-08 | E-1803 | 2 | 821 | 21 | 20 |
| IR-2024-008 | Intrusion | Corporate | N | 2024-06-25 | Confirmed | 2024-07-07 | 2024-07-09 | 2024-08-20 | Substantiated |   |   | 2 | 827 | 21 | 21 |
| IR-2024-009 | Intrusion | Corporate | N | 2024-07-21 | Confirmed | 2024-07-22 | 2024-07-23 | 2024-08-07 | Substantiated |   |   | 1 | 349 | 9 | 18 |
| IR-2024-010 | Malware | Corporate | N | 2024-08-01 | Confirmed | 2024-08-01 | 2024-08-01 | 2024-08-02 | No incident |   |   | 1 | 0 | 2 | 4 |
| IN-2024-005 | Insider - leaver | Corporate | N | 2024-05-03 | Confirmed | 2024-08-07 | 2024-08-08 | 2024-10-02 | Substantiated | 2024-05-29 | E-1723 | 1 | 301 | 8 | 12 |
| IR-2024-011 | Intrusion | Enclave | Y | 2023-12-31 | Confirmed | 2024-08-20 | 2024-08-23 | 2024-11-15 | Substantiated |   |   | 5 | 2140 | 51 | 164 |
| IN-2024-006 | Insider - leaver | Corporate | N | 2024-07-19 | Confirmed | 2024-09-09 | 2024-09-12 | 2024-10-28 | Substantiated | 2024-07-30 | E-1069 | 2 | 651 | 16 | 18 |
| IR-2024-012 | Intrusion | Corporate | N | 2024-09-26 | Oldest surviving record | 2024-09-26 | 2024-09-28 | 2024-10-09 | Substantiated |   |   | 2 | 611 | 15 | 30 |
| IN-2024-007 | Insider - leaver | Corporate | N | 2024-09-07 | Confirmed | 2024-09-28 | 2024-09-30 | 2024-10-18 | Substantiated | 2024-09-11 | E-1977 | 2 | 654 | 16 | 25 |
| EM-2024-005 | Email compromise | Corporate | N | 2024-10-04 | Confirmed | 2024-10-04 | 2024-10-04 | 2024-10-04 | No incident |   |   | 1 | 0 | 12 | 5 |
| EM-2024-006 | Email compromise | Corporate | N | 2024-07-30 | Oldest surviving record | 2024-10-26 | 2024-10-29 | 2024-12-24 | Substantiated |   |   | 1 | 89 | 2 | 14 |
| EM-2024-007 | Email compromise | Corporate | N | 2024-10-09 | Confirmed | 2024-11-03 | 2024-11-04 | 2024-12-13 | Substantiated |   |   | 2 | 29 | 2 | 28 |
| IR-2025-001 | Intrusion | Corporate | N | 2025-01-06 | Oldest surviving record | 2025-02-02 | 2025-02-05 | 2025-03-11 | Substantiated |   |   | 1 | 449 | 11 | 18 |
| PM-2025-001 | Policy misuse | Corporate | Y | 2025-02-09 | Confirmed | 2025-02-20 | 2025-02-21 | 2025-02-21 | Duplicate |   |   | 0 | 0 | 0 | 0 |
| PM-2025-002 | Policy misuse | Corporate | Y | 2025-02-09 | Confirmed | 2025-02-20 | 2025-02-21 | 2025-03-14 | Substantiated |   | E-1432 | 1 | 488 | 12 | 11 |
| IN-2025-001 | Insider - leaver | Corporate | N | 2025-01-08 | Confirmed | 2025-02-22 | 2025-02-24 | 2025-03-09 | Substantiated | 2025-01-24 | E-1966 | 1 | 256 | 6 | 13 |
| EM-2025-001 | Email compromise | Corporate | N | 2025-04-07 | Confirmed | 2025-04-07 | 2025-04-07 | 2025-04-09 | No incident |   |   | 1 | 0 | 6 | 3 |
| IN-2025-002 | Insider - leaver | Corporate | N | 2025-04-13 | Confirmed | 2025-04-21 | 2025-04-24 | 2025-05-02 | Substantiated | 2025-04-16 | E-1664 | 1 | 185 | 5 | 20 |
| IN-2025-003 | Insider - leaver | Enclave | Y | 2025-01-12 | Confirmed | 2025-05-08 | 2025-05-10 | 2025-09-19 | Substantiated | 2025-02-16 | E-1187 | 3 | 1510 | 38 | 121 |
| EM-2025-002 | Email compromise | Corporate | N | 2025-05-06 | Confirmed | 2025-05-10 | 2025-05-11 | 2025-07-02 | Substantiated |   |   | 1 | 44 | 2 | 21 |
| PM-2025-003 | Policy misuse | Corporate | N | 2025-05-04 | Confirmed | 2025-05-21 | 2025-05-22 | 2025-07-08 | Substantiated |   | E-1644 | 1 | 290 | 7 | 17 |
| IR-2025-002 | Intrusion | Corporate | N | 2025-06-12 | Confirmed | 2025-06-12 | 2025-06-12 | 2025-06-13 | No incident |   |   | 1 | 0 | 8 | 4 |
| FR-2025-001 | Fraud | Corporate | N | 2025-02-28 | Confirmed | 2025-08-04 | 2025-08-05 | 2025-08-12 | Partly substantiated |   | E-1093 | 1 | 257 | 6 | 21 |
| FR-2025-002 | Fraud | Corporate | N | 2025-03-03 | Confirmed | 2025-08-19 | 2025-08-21 | 2026-01-30 | Substantiated |   |   | 4 | 2080 | 47 | 88 |
| IR-2025-003 | Intrusion | Corporate | N | 2025-10-06 | Confirmed | 2025-10-06 | 2025-10-07 | 2025-11-09 | Partly substantiated |   |   | 2 | 646 | 16 | 33 |
| IR-2025-004 | Malware | Corporate | N | 2025-11-22 | Confirmed | 2025-11-22 | 2025-11-22 | 2025-11-26 | No incident |   |   | 1 | 0 | 9 | 1 |
| PM-2025-004 | Policy misuse | Corporate | N | 2025-11-16 | Confirmed | 2025-11-24 | 2025-11-25 | 2026-01-18 | Substantiated |   | E-1234 | 1 | 456 | 11 | 20 |
| IN-2025-004 | Insider - leaver | Corporate | N | 2025-09-23 | Confirmed | 2025-12-03 | 2025-12-06 | 2025-12-30 | Substantiated | 2025-10-09 | E-1774 | 1 | 251 | 6 | 12 |
| IN-2026-001 | Insider - current | Corporate | N | 2026-01-27 | Confirmed | 2026-01-28 | 2026-01-29 | 2026-03-18 | Partly substantiated |   | E-2350 | 1 | 454 | 11 | 18 |
| IN-2026-002 | Insider - current | Corporate | N | 2026-01-27 | Confirmed | 2026-01-28 | 2026-01-29 | 2026-01-29 | Duplicate |   |   | 0 | 0 | 0 | 0 |
| LS-2026-001 | Litigation support | Corporate | N |   |   | 2026-02-07 | 2026-02-10 | 2026-03-06 | Request completed |   |   | 1 | 75 | 0 | 28 |
| FR-2026-001 | Fraud | Corporate | N | 2026-03-06 | Confirmed | 2026-03-06 | 2026-03-07 | 2026-04-01 | Substantiated |   | E-1830 | 1 | 233 | 6 | 19 |
| PM-2026-001 | Policy misuse | Corporate | N | 2026-04-02 | Confirmed | 2026-04-02 | 2026-04-02 | 2026-04-16 | Substantiated |   | E-2133 | 1 | 371 | 9 | 10 |
| IR-2026-001 | Intrusion | Corporate | N | 2026-05-06 | Oldest surviving record | 2026-05-06 | 2026-05-08 | 2026-05-21 | Substantiated |   |   | 1 | 327 | 8 | 17 |
| IR-2026-002 | Intrusion | Enclave | Y | 2026-02-22 | Oldest surviving record | 2026-05-22 | 2026-05-23 | 2026-07-17 | Substantiated |   |   | 4 | 1480 | 44 | 96 |
| IN-2026-003 | Insider - leaver | Corporate | N | 2026-05-16 | Confirmed | 2026-05-31 | 2026-06-01 | 2026-07-28 | Substantiated | 2026-05-20 | E-2099 | 1 | 423 | 11 | 14 |
| EM-2026-001 | Email compromise | Corporate | N | 2026-07-05 | Confirmed | 2026-07-05 | 2026-07-05 | 2026-07-09 | No incident |   |   | 1 | 0 | 5 | 4 |
| IR-2026-003 | Intrusion | Corporate | N | 2026-07-15 | Confirmed | 2026-07-15 | 2026-07-15 | 2026-07-18 | No incident |   |   | 1 | 0 | 2 | 2 |
| IR-2026-004 | Malware | Plant | N | 2026-07-23 | Confirmed | 2026-07-26 | 2026-07-26 | 2026-08-10 | Substantiated |   |   | 2 | 444 | 11 | 27 |

… (10 more rows and more columns in the original file)

## customer\_security\_terms\_A\_and\_B.pdf

[Open the file](inputs/customer_security_terms_A_and_B.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Compiled by Contracts and Export Compliance, November 24, 2026. Full agreements are in the contracts file.
Page 1
Customer security terms in force
Extracts from the two naval subcontracts under which the company holds technical information. Compiled by
Contracts and Export Compliance for the revision of IS-STD-014. Both agreements run through 2029. The company
has no direct contract with the Government.
Buyer A – Menekaunee Shipbuilding LLC, Marinette, Wisconsin
Subcontract MSB-24-0417, steering gear and fin stabilizer hydraulics. Supplement SQ-9, Information Security,
March 3, 2025.
SQ-9.1  Clauses incorporated. DFARS 252.204-7012 (MAY 2024) applies to Seller in full text by this reference,
suitably modified to identify the parties. Nothing in this Supplement reduces Seller's duties to the Government under
that clause.
SQ-9.2  Technical Information. Technical Information includes drawings, models, test data and specifications
furnished by Buyer or generated by Seller for the Work. It is controlled unclassified information. Drawings in series
MSB-H are technical data under the International Traffic in Arms Regulations, Category VI.
SQ-9.3  Discovery. An incident is discovered when any employee of Seller, or any firm monitoring or operating
systems for Seller, first has reasonable grounds to suspect it. Later confirmation does not restart the time.
SQ-9.4  First notice. Seller shall notify Buyer's Security Operations Desk by telephone and email within 24 hours
after discovery of any cyber incident that affects, or may affect, a system holding Technical Information. The notice
shall not itself contain Technical Information.
SQ-9.5  Audit records. Seller shall keep audit records for twelve months from any system that stores, processes or
transmits Technical Information, or that provides security protection for such a system. Records for the latest three
months shall be available for review without restoration. Audit records include event logs and connection metadata.
They do not include full packet capture.
SQ-9.6  Forensic material. On Buyer's written request following an incident, Seller shall furnish forensic images of
affected Seller systems and samples of malicious code within ten business days.
SQ-9.7  Lower tiers. Seller shall not give Technical Information to any service provider unless the provider may
lawfully receive it and is bound to terms no less protective.
Buyer B – Elizabeth River Naval Systems, Inc., Chesapeake, Virginia
Purchase agreement ERNS-PA-2208, deck crane and davit power units. Article 14, Protection of Information, as
amended August 12, 2024.
14.1  DFARS 252.204-7012 (MAY 2024) is incorporated by reference.
14.2  Supplier shall give Buyer written notice of any cyber incident affecting Buyer Information within 72 hours
after discovery.
14.3  Supplier shall preserve images of affected systems and all related logs and capture data for 180 days after the
date of its notice under 14.2, or for any longer period the Government requires. Buyer may extend the period by
written notice.
14.4  Supplier shall not disclose Buyer Information to any third party, including any other customer of Supplier,
without Buyer's prior written consent. Disclosure to the United States Government as required by law or regulation
is permitted.
14.5  Buyer Information includes controlled unclassified information and Buyer's proprietary designs, prices and test
results, in any form and wherever stored.

--- page 2 of 2 ---
Compiled by Contracts and Export Compliance, November 24, 2026. Full agreements are in the contracts file.
Page 2
Contracts' notes
No extension under 14.3 has been received for any incident to date. Buyer A has not made a request under SQ-9.6
for IR-2026-007. Its supplier quality manager told us informally in October that one is likely in the new year.
```

## evidence\_vault\_contents\_2026-12-07.csv

[Open the file](inputs/evidence_vault_contents_2026-12-07.csv) · CSV table, 10 KB

| item | case\_no | description | source | format | size\_gb | acquired | md5 | cui | unit | cloud\_copy |
|---|---|---|---|---|---|---|---|---|---|---|
| EV-2212 | IR-2024-003 | Workstation | CORP-WS-290 | E01 | 259 | 2024-03-27 | 9f17a47eeb2de38349fc7d827f5c1ae8 | N | EVV-02 | Y |
| EV-2214 | IR-2024-005 | Laptop | CORP-LT-316 | E01 | 416 | 2024-03-28 | c5847c29596c1baef8f27a125541872a | N | EVV-01 | Y |
| EV-2215 | LS-2024-001 | File share export | CORP-FS03 | Logical | 81 | 2024-04-09 | cc2b87c4f57cf328c278399d4ba013ca | N | EVV-01 | Y |
| EV-2217 | LS-2024-001 | File share export | CORP-FS03 | Logical | 96 | 2024-04-09 | c9944372dd8c5029d5b0b9845cb4b1e9 | N | EVV-01 | Y |
| EV-2219 | FR-2024-001 | Laptop | CORP-LT-205 | E01 | 417 | 2024-05-14 | 54303c250c83c68f1f3b945aa4da0a27 | N | EVV-01 | Y |
| EV-2220 | FR-2024-001 | Workstation | CORP-WS-141 | E01 | 314 | 2024-05-14 | 8a4d109ca85ad4389001826aba2a3127 | N | EVV-01 | Y |
| EV-2221 | FR-2024-001 | Workstation | CORP-WS-133 | E01 | 369 | 2024-05-14 | 63754d125f83e3b740124cb25fbcd6d1 | N | EVV-01 | Y |
| EV-2222 | IR-2024-006 | Test web server | TST-WEB02 | E01 | 512 | 2024-05-28 | ed9683c25fe2f6bd8a69022057e2e17a | N | EVV-01 | Y |
| EV-2223 | IR-2024-006 | File server system volume | CORP-FS03 | E01 | 272 | 2024-05-28 | 20e3cd46a6a1a6ebca83ab2cc41f4b47 | N | EVV-01 | Y |
| EV-2224 | IR-2024-006 | Laptop, user E-1187, imaged to rule out spread | CORP-LT-214 | E01 | 287 | 2024-05-29 | bf92d5dc46576d6c886bc410e659fd41 | N | EVV-02 | Y |
| EV-2225 | LS-2024-002 | Mailbox export | M365 commercial | PST | 131 | 2024-05-31 | 15ea3e492960255594f94ebd3baef60c | N | EVV-02 | Y |
| EV-2226 | LS-2024-002 | Mailbox export | M365 commercial | PST | 110 | 2024-05-31 | b1a5cc7777053557d3b6f8cc3b4f9f04 | N | EVV-01 | Y |
| EV-2227 | EM-2024-003 | Mailbox export | M365 commercial | PST | 41 | 2024-06-01 | 2c71c83acc413723ac43ad84ddb169e4 | N | EVV-01 | Y |
| EV-2229 | EM-2024-003 | Mailbox export | M365 commercial | PST | 44 | 2024-06-01 | c2c9c21d489e19f69a1ac5d75732bb5d | N | EVV-01 | Y |
| EV-2231 | EM-2024-004 | Mailbox export | M365 commercial | PST | 26 | 2024-06-09 | 5f31049a36b0e89da694bb6b54bd845b | N | EVV-01 | Y |
| EV-2234 | IN-2024-003 | Laptop, user E-1839 | CORP-LT-253 | E01 | 395 | 2024-06-15 | 716259440ea63ffc8864cb1831e422a1 | N | EVV-02 | Y |
| EV-2237 | IN-2024-004 | Workstation | CORP-WS-224 | E01 | 416 | 2024-07-02 | 1977ba8561dcaafa1280d6b60e07e7d5 | N | EVV-01 | Y |
| EV-2239 | IN-2024-004 | Laptop | CORP-LT-224 | E01 | 405 | 2024-07-02 | 09514702ba718d36723ff2a4fd5ca43b | N | EVV-02 | Y |
| EV-2241 | IR-2024-008 | Laptop | CORP-LT-292 | E01 | 396 | 2024-07-09 | 15a4a78c0380d2f16106ff69b47fcd2c | N | EVV-01 | Y |
| EV-2243 | IR-2024-008 | Laptop | CORP-LT-241 | E01 | 431 | 2024-07-09 | 8f499c893c6a16379ef817de15f9ed6e | N | EVV-01 | Y |
| EV-2244 | IR-2024-009 | Workstation | CORP-WS-249 | E01 | 349 | 2024-07-23 | f7a78ef8398b84cbdc2add554b6a58d2 | N | EVV-01 | Y |
| EV-2245 | IN-2024-005 | Laptop, user E-1723 | CORP-LT-282 | E01 | 301 | 2024-08-08 | f4da50eab017b39fcf79be2589f97906 | N | EVV-02 | Y |
| EV-2248 | IR-2024-011 | Workstation | ENG-WS-025 | E01 | 485 | 2024-08-23 | bb19381c8c4df9adae94cea18dafff5c | Y | EVV-01 | Y |
| EV-2251 | IR-2024-011 | Server image, volume C: | DCMH-FTP01 | E01 | 269 | 2024-08-23 | 0889213c1a9df5a0d447766fb1b17247 | Y | EVV-02 | Y |
| EV-2252 | IR-2024-011 | Workstation | ENG-WS-024 | E01 | 428 | 2024-08-23 | 8235061f8b28e71b7f41704aeeacd253 | Y | EVV-01 | Y |
| EV-2254 | IR-2024-011 | Server image, volume E: | DCMH-FTP01 | E01 | 477 | 2024-08-23 | 87cd325684ff46300b59b77a5ead16f2 | Y | EVV-02 | Y |
| EV-2255 | IR-2024-011 | Workstation | ENG-WS-040 | E01 | 481 | 2024-08-23 | d81ba3d6ac414dd3ede32e7725e4d33f | Y | EVV-01 | Y |
| EV-2258 | IN-2024-006 | Laptop | CORP-LT-180 | E01 | 269 | 2024-09-12 | e8a082d31d2e98f7862761a428536ae2 | N | EVV-01 | Y |
| EV-2259 | IN-2024-006 | Workstation | CORP-WS-146 | E01 | 382 | 2024-09-12 | f3e74ceb362af01b24f67965b522c443 | N | EVV-02 | Y |
| EV-2262 | IR-2024-012 | Workstation | CORP-WS-142 | E01 | 235 | 2024-09-28 | f720df97095c906e72cf230ddf2955e1 | N | EVV-01 | Y |
| EV-2265 | IR-2024-012 | Laptop | CORP-LT-254 | E01 | 376 | 2024-09-28 | c695a1ba9d5bfec6b40c1e6e364fafbd | N | EVV-01 | Y |
| EV-2267 | IN-2024-007 | Workstation | CORP-WS-312 | E01 | 225 | 2024-09-30 | 5ec0238f0a088edc06d281bab053e33e | N | EVV-01 | Y |
| EV-2268 | IN-2024-007 | Workstation | CORP-WS-138 | E01 | 429 | 2024-09-30 | 00647cc3233101a133b1a819c617b179 | N | EVV-02 | Y |
| EV-2269 | EM-2024-006 | Mailbox export | M365 commercial | PST | 34 | 2024-10-29 | a6b72d19189a70de353b3f048c4c3d55 | N | EVV-01 | Y |
| EV-2272 | EM-2024-006 | Mailbox export | M365 commercial | PST | 55 | 2024-10-29 | ee7daab27ec712e48c2210a9096bf391 | N | EVV-02 | Y |
| EV-2273 | EM-2024-007 | Mailbox export | M365 commercial | PST | 29 | 2024-11-04 | d6c372807d69739937ddcf4823ea76c4 | N | EVV-02 | Y |
| EV-2274 | IR-2025-001 | Workstation | CORP-WS-128 | E01 | 449 | 2025-02-05 | 0ad1f9f2dc4426bb1a0b92d56b6f5edd | N | EVV-01 | Y |
| EV-2275 | PM-2025-002 | Engineering laptop, user E-1432 | ENG-LT-088 | E01 | 488 | 2025-02-22 | db82f0478087498141bb4789dad3883d | Y | EVV-01 | Y |
| EV-2276 | IN-2025-001 | Workstation, user E-1966 | CORP-WS-176 | E01 | 256 | 2025-02-24 | 32f71e2e0c44f9d1ad029d05246c07e1 | N | EVV-01 | Y |
| EV-2278 | IN-2025-002 | Laptop, user E-1664 | CORP-LT-234 | E01 | 185 | 2025-04-24 | 617e44da9d37962e7d6e707bcfc31879 | N | EVV-01 | Y |
| EV-2280 | IN-2025-003 | Laptop, restored from backup, user E-1187 | ENG-LT-052 | VHDX | 402 | 2025-05-11 | 03bdd5a16b5b9b5225ddbae17a6aa9db | Y | EVV-01 | Y |
| EV-2282 | IN-2025-003 | Shared project folder, as of 2/14/2025 | DCMH-PDM01 | Logical | 861 | 2025-05-11 | 9623a5a1fe21bcaadbac9e7e082967ed | Y | EVV-01 | Y |
| EV-2283 | IN-2025-003 | Mailbox, E-1187 | GCC High | PST | 47 | 2025-05-10 | c104d7a2e66be3961087a4b3164970ad | Y | EVV-01 | Y |
| EV-2286 | IN-2025-003 | USB drive returned by counsel | USB, 256 GB | E01 | 196 | 2025-05-10 | b2807781b6a2bb0b9238fd9a22c9e540 | Y | EVV-01 | Y |
| EV-2287 | IN-2025-003 | PDM export audit and badge extract | LS-14, LS-36 | CSV | 4 | 2025-05-11 | 613f0b9fc7be3a078635ca6491343d34 | Y | EVV-01 | Y |
| EV-2289 | EM-2025-002 | Mailbox export | M365 commercial | PST | 44 | 2025-05-11 | e01cf8a3d3ee54d0f7feb52061892e88 | N | EVV-01 | Y |
| EV-2291 | PM-2025-003 | Workstation, user E-1644 | CORP-WS-117 | E01 | 290 | 2025-05-22 | 747a994a8d123cf5899d159482d61e89 | N | EVV-02 | Y |
| EV-2293 | FR-2025-001 | Laptop, user E-1093 | CORP-LT-295 | E01 | 257 | 2025-08-05 | 5f81b8b773090acef1985a9fb3d3c39f | N | EVV-01 | Y |
| EV-2295 | FR-2025-002 | Accounts payable PC | CORP-WS-131 | E01 | 431 | 2025-08-22 | a44058d43752e871d773d8272da38c55 | N | EVV-01 | Y |
| EV-2297 | FR-2025-002 | Accounts payable PC | CORP-WS-133 | E01 | 418 | 2025-08-22 | 016d548189f720d9ee5e05ac3b1d9f04 | N | EVV-02 | Y |
| EV-2300 | FR-2025-002 | ERP application server | ERP-APP01 | E01 | 1120 | 2025-08-21 | ce5071fa1566e017c75b23be5c75d878 | N | EVV-01 | Y |
| EV-2303 | FR-2025-002 | Mailboxes (3) | M365 commercial | PST | 109 | 2025-08-22 | 549ada1a04cc30ace475d9cd119e5f5f | N | EVV-01 | Y |
| EV-2306 | FR-2025-002 | Phone, company-owned | iOS | Logical | 2 | 2025-08-22 | 1d630311d5268605c77d78994502bbeb | N | EVV-01 | Y |
| EV-2308 | IR-2025-003 | Workstation | CORP-WS-190 | E01 | 282 | 2025-10-07 | 87e7aa78979d270dd9d57fbc300389ff | N | EVV-02 | Y |
| EV-2310 | IR-2025-003 | Workstation | CORP-WS-289 | E01 | 364 | 2025-10-07 | 385cae187b91dbff088dab810f5c651e | N | EVV-01 | Y |
| EV-2312 | PM-2025-004 | Laptop, user E-1234 | CORP-LT-277 | E01 | 456 | 2025-11-25 | 5f24708a0bedb9fd6ecdd15222389176 | N | EVV-01 | Y |
| EV-2313 | IN-2025-004 | Workstation, user E-1774 | CORP-WS-233 | E01 | 251 | 2025-12-06 | 87e09f9a351ab6c819c0adb82d65cd5c | N | EVV-02 | Y |
| EV-2315 | IN-2026-001 | Laptop, user E-2350 | CORP-LT-151 | E01 | 454 | 2026-01-29 | cb0331bec7b9328c527fbe2c33912bbc | N | EVV-01 | Y |
| EV-2318 | LS-2026-001 | File share export | CORP-FS03 | Logical | 42 | 2026-02-10 | 2fd7c0d284b4541d7a1562c874532524 | N | EVV-02 | Y |

… (31 more rows in the original file)

## labor\_agreement\_article\_31.pdf

[Open the file](inputs/labor_agreement_article_31.pdf) · PDF, 3 KB

```
Duck Creek Marine Hydraulics, Inc. and the Shop Committee, 2025-2028. Copied by Human Resources.
Page 1
Article 31 – Electronic Devices and Monitoring
The bargaining unit is all hourly production, maintenance, test and shipping employees, about 190 people.
31.1  The Company owns the computers, phones, controllers and systems it provides, and the records made by them.
31.2  The Company may at any time, and without prior notice, secure, isolate, copy or take custody of Company
equipment and records to prevent loss.
31.3  Before anyone reviews the contents of a device or account assigned to a bargaining unit employee in
connection with conduct that may lead to discipline, the Company shall give written notice to the Committeeperson
at least one working day in advance. The notice shall state the subject of the review and the devices or accounts. The
Committeeperson may attend the start of the review.
31.4  The notice in 31.3 is not required where the review is of a system for the purpose of stopping an attack from
outside the Company, provided that no employee is the subject. If an employee becomes the subject, 31.3 applies
from that point.
31.5  The review shall be limited to the subject stated in the notice. A new subject requires a new notice.
31.6  An employee's personal device shall not be taken or searched without the employee's written consent. Refusal
is not by itself grounds for discipline.
31.7  Where the Company has written instructions from a law enforcement agency not to give notice, notice may be
delayed for as long as the instructions last.
31.8  A violation of this Article may be grieved at the second step. The arbitrator may exclude information obtained
in violation of it.
```

## legal\_holds\_2026-10-26.eml

[Open the file](inputs/legal_holds_2026-10-26.eml) · email, 2 KB

```
From: Charles Lawrence <clawrence@duckcreekmarine.com>
To: Cheryl Bradley <cbradley@duckcreekmarine.com>, Noah Butler <nbutler@duckcreekmarine.com>
Cc: Kimberly Reid <kreid@duckcreekmarine.com>, Alice Turner <aturner@duckcreekmarine.com>
Date: Mon, 26 Oct 2026 14:08:21 -0500
Subject: Legal holds in force as of October 26, 2026

Cheryl, Noah,

Here is the quarterly list of holds. It replaces the July list.

In force

LH-25-02  Trade secret claim against a former design engineer and their new employer, Brown County Circuit Court. Keep everything we have collected since January 1, 2024 that came from employees E-1187 and E-1432: their devices, images of those devices, their mailboxes, their badge and export records, and the copy of the project folder made for our file in May 2025. This applies whatever case number the material was collected under. Trial is not before fall 2027.

LH-26-01  Crime policy claim for the supplier payment loss of 2025. Keep the whole of our investigation file and evidence, case FR-2025-002. The insurer has not finished.

Released

LH-24-01  Customer credit dispute. Settled and released June 12, 2026. Evidence collected for it (LS-2024-002) can follow the normal schedule.

A hold stays in force until I release it in writing. If you are not sure whether something is covered, keep it and ask me.

Charles

Charles Lawrence
General Counsel
Duck Creek Marine Hydraulics, Inc.
```

## log\_source\_inventory\_2026-11.xlsx

[Open the file](inputs/log_source_inventory_2026-11.xlsx) · Excel workbook, 12 KB

**Sheet: Sources**

| Duck Creek Marine Hydraulics, Inc. – Log and record source inventory |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared by IT Infrastructure, November 20, 2026. Volumes are uncompressed. 1 TB = 1,000 GB. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Source | System | Owner | Network location | Holds drawings or technical data | Retention at the source today | Average volume (Nov 2026) | Archive compression (n:1) | How a copy can leave the system | Timestamps written in | Cases used in, last 36 months | Notes |
| LS-01 | PDM server – Windows Security log | DCMH-PDM01 | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B | 6 GB maximum, overwrite oldest | 1.5 GB/day | 8 | Windows event forwarding (not enabled) | UTC in record; viewer shows local | 6 | Holds released drawings for both naval customers on one volume (D:). |
| LS-02 | PDM server – file access auditing | DCMH-PDM01 | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B | 40 GB maximum, overwrite oldest | 126 GB/week | 8 | Syslog via relay (not enabled) | Local time, no offset written | 6 | Read/write/delete by user and file. |
| LS-03 | Enclave domain controllers (2) – Security log | DCMH-EDC01/02 | IT Infrastructure | Enclave (VLAN 210) | No | 4 GB maximum per server, overwrite oldest | 1.9 GB/day per server | 8 | Windows event forwarding (not enabled) | UTC in record; viewer shows local | 9 | Set at build in 2021 and not changed since. |
| LS-04 | Enclave workstations (62) – Security + Sysmon | ENG-WS-xxx / ENG-LT-xxx | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B (working copies) | 1 GB maximum per seat, overwrite oldest | 110 MB/day per seat | 8 | Windows event forwarding (not enabled) | UTC in record; viewer shows local | 8 | 41 desktops, 21 laptops. |
| LS-05 | Edge firewall pair – traffic and threat logs | FW-EDGE-A/B | IT Infrastructure | Perimeter | No | 200 GB log partition, overwrite oldest | 1,450 events/s average, 520 bytes/event | 10 | Syslog via relay (to SIEM hot store only) | Local time, no offset written | 17 | One HA pair. All zones, including VLAN 210, route through it. |
| LS-06 | Remote access (VPN) gateway – session log | VPN-GW01 | IT Infrastructure | Perimeter | No | 500 MB ring file | 340 MB/day | 8 | Syslog via relay (not enabled) | UTC | 11 | Both employee and enclave-user profiles terminate here. |
| LS-07 | Microsoft 365 GCC High – unified audit log | dcmh-gov tenant | IT Infrastructure | Cloud (GCC High) | Buyer A and Buyer B | Service default for our licence (G3, no audit add-on) | 1.2 GB/day | 6 | API export (not enabled) | UTC | 7 | Owner's note 11/2026: 'I have always told audit it is a year.' |
| LS-08 | Entra ID sign-in and audit logs – GCC High | dcmh-gov tenant | IT Infrastructure | Cloud (GCC High) | No | Service default for our licence (P1) | 0.6 GB/day | 6 | Diagnostic export (not enabled) | UTC | 9 | Identity provider for the enclave. |
| LS-09 | Endpoint detection (EDR) telemetry – 412 endpoints | Vendor cloud, US | Information Security | Cloud (vendor) | No | 30 days (contract) | 66 GB/day | 6 | Streaming export to archive (licensed, not enabled) | UTC | 24 | One tenant for enclave and corporate endpoints; the export cannot be split by group. |
| LS-10 | Enclave boundary sensor – connection metadata | NSM-01 | Information Security | Enclave (VLAN 210) | No | 2 TB disk, overwrite oldest | 55 GB/day | 5.5 | Nightly copy (not enabled) | UTC | 8 | Connection, DNS, TLS and file-hash records. No packet contents. |
| LS-11 | Enclave boundary sensor – full packet capture | NSM-01 | Information Security | Enclave (VLAN 210) | Yes, where traffic is unencrypted | 8 TB disk, overwrite oldest | 1,150 GB/day | 1.3 | Manual export of a time window | UTC | 3 | Export of 24 hours of capture takes about 3 hours. |
| LS-12 | Removable media and data-loss agent log | DLP-01 | Information Security | Enclave (VLAN 210) | File names only | 30 days | 0.4 GB/day | 8 | Syslog via relay (not enabled) | UTC | 10 | Enclave workstations only. |
| LS-13 | Enclave print server log | DCMH-EPR01 | IT Infrastructure | Enclave (VLAN 210) | File names only | 300 MB maximum, overwrite oldest | 15 MB/day | 5 | Windows event forwarding (not enabled) | Local time, no offset written | 4 |   |
| LS-14 | PDM application – check-in, check-out, export audit | DCMH-PDM01 (database) | Engineering Systems | Enclave (VLAN 210) | Part numbers | Kept in database, 730 days | 0.2 GB/day | 5 | Database export on request | Local time, no offset written | 9 |   |
| LS-15 | Multi-factor authentication service log | Vendor cloud, US | IT Infrastructure | Cloud (vendor) | No | 90 days (contract) | 0.3 GB/day | 6 | API export (not enabled) | UTC | 8 | Every remote and administrator sign-in, corporate and enclave. |
| LS-16 | DNS resolvers (2) – query log | DNS-01/02 | IT Infrastructure | Corporate (VLAN 40) | No | 60 GB rotating files per server | 9 GB/day per server | 10 | Syslog via relay (not enabled) | Local time, no offset written | 12 | Enclave clients are pointed at these same two servers. |
| LS-17 | Virtualization hosts (6) and management server | VC-01 | IT Infrastructure | Corporate (VLAN 40) | No | 10 GB, overwrite oldest | 2.4 GB/day | 8 | Syslog via relay (not enabled) | UTC | 3 | Hosts 1 and 2 carry the enclave servers, including PDM01. |
| LS-18 | Corporate domain controllers (2) – Security log | DCMH-DC01/02 | IT Infrastructure | Corporate (VLAN 40) | No | 4 GB maximum per server, overwrite oldest | 3.1 GB/day per server | 8 | Windows event forwarding (not enabled) | UTC in record; viewer shows local | 21 | Enclave domain trusts this one: administrator accounts for the enclave are held here. |
| LS-19 | Corporate servers (31) – Windows and Linux system logs | various | IT Infrastructure | Corporate (VLAN 40) | No | 4 GB maximum each, overwrite oldest | 2.6 GB/day per server | 8 | Event forwarding / relay (not enabled) | Mixed: Linux UTC, Windows as above | 14 | No enclave role. |
| LS-20 | Corporate workstations (298) – Security + Sysmon | CORP-LT/WS-xxx | IT Infrastructure | Corporate (VLAN 40) | No | 1 GB maximum per seat, overwrite oldest | 300 MB/day per seat | 8 | Windows event forwarding (not enabled) | UTC in record; viewer shows local | 19 |   |
| LS-21 | ERP application audit | ERP-APP01 | Finance Systems | Corporate (VLAN 40) | No | Kept in database, 3 years | 4 GB/day | 6 | Database export on request | Local time, no offset written | 13 | Vendor bank-detail changes are in here. |
| LS-22 | Microsoft 365 commercial – unified audit log | dcmh tenant | IT Infrastructure | Cloud (commercial) | No | Service default for our licence (E3, no audit add-on) | 5 GB/day | 6 | API export (not enabled) | UTC | 22 |   |
| LS-23 | Entra ID sign-in and audit logs – commercial | dcmh tenant | IT Infrastructure | Cloud (commercial) | No | Service default for our licence (P1) | 2 GB/day | 6 | Diagnostic export (not enabled) | UTC | 20 | Corporate users only; enclave users are in the GCC High tenant. |
| LS-24 | Email security gateway – message log | Vendor cloud, US | Information Security | Cloud (vendor) | No | 90 days (contract) | 3 GB/day | 6 | Syslog export (not enabled) | UTC | 16 | Corporate mail domain only. |
| LS-25 | Web proxy – corporate browsing | PRX-01 | IT Infrastructure | Corporate (VLAN 40) | No | 500 GB, overwrite oldest | 160 GB/day | 8 | Syslog via relay (not enabled) | Local time, no offset written | 15 | Enclave has no proxy route; web access is blocked there. |
| LS-26 | Corporate core sensor – connection records | NFC-01 | IT Infrastructure | Corporate (VLAN 40) | No | 2 TB, overwrite oldest | 215 GB/day | 5 | Nightly copy (not enabled) | UTC | 6 | VLANs 40, 50 and 60. VLAN 210 is not exported here. |
| LS-27 | Wireless controllers | WLC-01/02 | IT Infrastructure | Corporate (VLAN 40) | No | 20 GB, overwrite oldest | 24 GB/day | 8 | Syslog via relay (not enabled) | Local time, no offset written | 5 | No wireless in the enclave. |
| LS-28 | DHCP and address assignment | DHCP-01 | IT Infrastructure | Corporate (VLAN 40) | No | 7 daily files, then overwritten | 0.3 GB/day | 6 | Nightly copy (not enabled) | Local time, no offset written | 13 | Only record of which machine had which corporate address. Enclave addresses are static. |
| LS-29 | Mobile device management – work container | Vendor cloud, US | IT Infrastructure | Cloud (vendor) | No | 60 days (contract) | 0.1 GB/day | 6 | API export (not enabled) | UTC | 4 | 133 personal phones enrolled, 48 company phones. Container data and device status only. Corporate mail only. |
| LS-30 | HR and payroll service – audit log | Vendor cloud, US | Human Resources | Cloud (vendor) | No | 90 days (contract) | 0.1 GB/day | 6 | Monthly report by email | Eastern time (vendor's office) | 3 | Vendor is in Ohio. |
| LS-31 | Phone system – call records | PBX-01 | IT Infrastructure | Corporate (VLAN 40) | No | Kept in database, 2 years | 0.05 GB/day | 5 | CSV export on request | Local time, no offset written | 2 |   |
| LS-32 | CNC machine controllers (14) – operator and alarm history | MC-01 to MC-14 | Operations Technology | Plant (VLAN 60) | No | 1,000-entry ring per controller | about 220 entries/day per controller | 2 | DNC server can pull nightly (script exists, switched off); otherwise USB by hand | Controller clock, set by hand | 2 | No forwarding possible. Seven controllers run an unsupported operating system. |
| LS-33 | Test stand historian | HIST-01 | Operations Technology | Plant (VLAN 60) | No | Kept in database, 5 years | 1.5 GB/day | 6 | Database export on request | Local time, no offset written | 2 |   |
| LS-34 | Assembly line HMI and PLC event log | HMI-01 to 06 | Operations Technology | Plant (VLAN 60) | No | 10 MB ring per panel | 1.6 MB/day per panel | 2 | File share copy, schedulable from the DNC server | Panel clock, set by hand | 1 | Cannot run an agent. |
| LS-35 | Plant firewall | FW-OT-01 | Operations Technology | Plant (VLAN 60) | No | 16 GB, overwrite oldest | 3 GB/day | 10 | Syslog via relay (not enabled) | Local time, no offset written | 2 |   |
| LS-36 | Badge access control | ACS-01 | Facilities | Facilities (VLAN 50) | No | Kept in database, 400 days | 0.02 GB/day | 5 | CSV export on request | Local time, no offset written | 12 | Readers on the enclave engineering room and the server room. |
| LS-37 | Security cameras (46) – video recorder | NVR-01 | Facilities | Facilities (VLAN 50) | No | 24 TB disk, overwrite oldest | 1,700 GB/day | 1 | Manual export by camera and time window | Recorder clock: 7 minutes slow on 11/18/2026; does not change for daylight saving | 5 | Already compressed; will not shrink further. |
| LS-38 | Visitor kiosk – sign-in and U.S. person declaration | KIOSK-01 | Facilities | Facilities (VLAN 50) | No | Kept in service, 5 years | under 1 MB/day | 2 | CSV export on request | Local time, no offset written | 1 |   |

**Sheet: Storage**

| Evidence and log archive storage, as of December 7, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit | Usable TB | Used TB | Location | Network | Purpose |
| EVV-01 | 45 | 20.6 | Plant 1 server room | Corporate (VLAN 40) | /evidence and /logs |
| EVV-02 | 27 | 7.9 | Plant 2 network room | Corporate (VLAN 40) | /evidence and /logs |
| Total | 72 | 28.5 |   |   |   |
| Point | Detail |   |   |   |   |
| Fill limit | Vendor supports the units up to 80% of usable capacity. Above that, snapshots stop and support is best effort. |   |   |   |   |
| Encryption | AES-256 volume encryption is on. FIPS-validated mode is available on both units and is switched off. |   |   |   |   |
| Moving a unit | Either unit can be moved to the enclave network (VLAN 210). Half a day each, no cost. There is room on the switch. |   |   |   |   |
| Case evidence today | One copy on EVV-01 or EVV-02. The second copy goes every night to Stratabox object storage (commercial plan, multi-tenant, SOC 2 Type II). The nightly job takes everything under /evidence; folders can be excluded. |   |   |   |   |
| Log archive today | Empty apart from tests. /logs is set up for one copy and is not in the nightly cloud job. |   |   |   |   |
| SIEM hot store | Separate system, 30 days. Only LS-05 is sent there now. It does not use this storage. |   |   |   |   |
| Collection software | Event forwarding, the syslog relay and archive jobs are already licensed with no volume charge. Each 'not enabled' source takes about half a day to switch on. Infrastructure can do all of them by January 29, 2027. |   |   |   |   |
| Compression | Measured on one-week samples in October 2026. |   |   |   |   |
| Tape | The LTO drive failed in 2024 and was not replaced. |   |   |   |   |
| Removals | Nothing has been deleted from /evidence since spring 2024. |   |   |   |   |
| Purchases | No storage capital in the FY2027 budget (January to December). |   |   |   |   |

## review\_comments\_IS-STD-014.xlsx

[Open the file](inputs/review_comments_IS-STD-014.xlsx) · Excel workbook, 8 KB

**Sheet: Comments**

| No. | From | Position | Rev B section | Comment | Received |
|---|---|---|---|---|---|
| 1 | Noah Butler | IT Infrastructure Manager | 3.2 | Please drop full images. A triage package is about 2% of the size and answers most questions. I would like the standard to say triage only, for all cases. | 2026-11-16 |
| 2 | Noah Butler | IT Infrastructure Manager | 4.1 | Let us keep everything for 365 days and be done with it. I make that about 46 TB compressed, without packet capture and video. We have 72 TB. If we delete every case that closed more than 12 months ago there is plenty of room. | 2026-11-16 |
| 3 | Noah Butler | IT Infrastructure Manager | 2.1 | The on-call technician needs to be able to isolate a machine at 3 a.m. without asking anyone. | 2026-11-16 |
| 4 | Noah Butler | IT Infrastructure Manager | 4.2 | My team is four people. Email requests for logs get answered in business hours. If you want it faster, tell me which ones and how fast. | 2026-11-17 |
| 5 | Charles Lawrence | General Counsel | 8.1 | Every forensic report should be addressed to me and marked Attorney-Client Privileged. That way none of them can be used against us. | 2026-11-18 |
| 6 | Charles Lawrence | General Counsel | 8.2 | Nothing goes to the Government or a customer until I have approved it in writing. I need at least three business days to review. | 2026-11-18 |
| 7 | Charles Lawrence | General Counsel | 3.3 | Opposing counsel in the trade secret case is asking why we only use MD5. Do we have a problem? | 2026-11-18 |
| 8 | Kimberly Reid | Human Resources Director | 2.1 | HR should sign before anything is collected from an employee's computer. People deserve to know someone has checked that there is a reason. | 2026-11-19 |
| 9 | Kimberly Reid | Human Resources Director | 3.4 | Please keep this. When someone has sent our drawings to their own Gmail we have to be able to get in and look. I would make refusing to hand over the password a disciplinary matter. | 2026-11-19 |
| 10 | Kimberly Reid | Human Resources Director | 3 | After September I would rather we told the committeeperson before we collect anything at all from a bargaining unit member. | 2026-11-19 |
| 11 | Russell Hudson | Operations Technology Manager | 3.1 | Nobody pulls the plug on a machine controller. A five-axis mill stopped mid-cut can throw a tool. In 2024 a port scan stopped line 2 for three hours. My shift lead has to be there. | 2026-11-20 |
| 12 | Russell Hudson | Operations Technology Manager | 4.1 | We can copy the CNC histories and the HMI logs by USB every Friday. That is the best we can do without your scripts. | 2026-11-20 |
| 13 | Alice Turner | Contracts and Export Compliance Manager | 8.3 | Menekaunee is entitled to images of affected systems within ten business days of asking. Please write that in as a requirement so we are not caught out. | 2026-11-23 |
| 14 | Alice Turner | Contracts and Export Compliance Manager | 8.2 | I would start all the reporting clocks when the Incident Team confirms, as now. We do not want to cry wolf with the Navy yards. | 2026-11-23 |
| 15 | Alice Turner | Contracts and Export Compliance Manager | 7 | Northgate is an approved vendor with a signed NDA, so I have no objection to enclave evidence going to them. | 2026-11-23 |
| 16 | Bobby Williamson | Service Desk Lead | 3.1 | Pulling the plug is at least easy to remember. If it is going to change, the night person needs one page with the steps in order. | 2026-11-24 |
| 17 | Bobby Williamson | Service Desk Lead | 3.5 | We get asked to take people's own phones. Can we? 133 people have work mail on their own phone. | 2026-11-24 |
| 18 | Bobby Williamson | Service Desk Lead | n/a | We wipe leavers' laptops inside a week because we are told to. Twice this year your team came looking for one afterwards. | 2026-11-24 |
| 19 | Billy Riley | Facilities and Plant Security Manager | 4.1 | Can the standard require 90 days of camera video? Police and insurers always ask too late. The recorder holds two weeks. | 2026-11-24 |
| 20 | Billy Riley | Facilities and Plant Security Manager | 7.2 | Badge times are right, we sync them. The camera recorder is 7 minutes slow and nobody moves it for daylight saving. | 2026-11-24 |
| 21 | Jessica Wilson | Chief Financial Officer, Policy Review Board chair | 6 | No money for storage in 2027. Please show the board that what you are asking for fits in what we own, with the sums. | 2026-11-30 |
| 22 | Jessica Wilson | Chief Financial Officer, Policy Review Board chair | General | Last time we approved a standard we could not follow. How will the board know this one is being kept? | 2026-11-30 |
