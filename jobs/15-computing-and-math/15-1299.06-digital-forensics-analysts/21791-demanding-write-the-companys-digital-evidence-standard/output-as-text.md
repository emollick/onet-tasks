# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_memo\_IS-STD-014\_RevC.docx

[Open the file](output/Cover_memo_IS-STD-014_RevC.docx) · Word document, 40 KB

#### Memo

**To:** Jessica Wilson, Chief Financial Officer and chair, and members of the Policy Review Board

**From:** Cheryl Bradley, Director of Information Security

**Date:** December 18, 2026

**Subject:** Approval of the new evidence standard, IS-STD-014 Rev C

I ask the board to approve a replacement for our 2019 evidence standard on December 22, to take effect on February 1, 2027. It needs no storage purchase.

##### What we are asking you to decide

1.  Approve IS-STD-014 Rev C in place of Rev B.

2.  Accept the eight gaps in Appendix F, each with an interim measure, an owner and a date. The longest is the log history our customers require: it builds up day by day and is complete on January 29, 2028.

3.  Set how long logs are kept: 12 months for the engineering enclave and what protects it, as Menekaunee's terms require, and 180 days elsewhere. One bulky network log gets 90.

4.  Have the separation procedure (IT-PRO-031) changed so that a leaver's laptop, phone and mailbox are held for 90 days.

##### Why

In August our own rules stopped us. Nobody could copy anything until three people had signed, which took from Saturday morning to Monday afternoon. By then key records of the break-in had been overwritten. Switching off a laptop, as the rule said, made it unreadable. The old standard also counts reporting deadlines from the day we confirm an incident. Our customers' terms and the Department of Defense clause count from the moment we suspect one.

##### Does it fit in what we own?

Yes. Our two units hold 72 TB and are supported to 80% full, which is 57.6 TB. The plan uses 50.1 TB once the archives are full. A repeat of 2026, August included, would take it to 55.7 TB. This depends on destroying 18.0 TB of evidence that is past its time, after Charles clears each item. Keeping every log for 365 days would take 70.7 TB and does not fit.

##### What changes for people

- **On-call technicians** may isolate a computer and disable an account at once. They have a one-page card. Plant machines wait for the shift lead.

- **All employees:** company equipment can be copied without notice, but nobody reads it about their conduct until HR approves. Bargaining unit members' Committeeperson gets written notice a working day before. We do not take personal phones without consent or ask for personal passwords.

- **HR, Legal and Contracts** will be called at night for an enclave incident. Legal has 4 hours to comment on a notice, not three days.

- **Infrastructure** switches on the log feeds by January 29. **Information Security** is on duty at all hours.

##### What it costs, and how you will know it is kept

There is no capital cost. Analysts' on-call time, a second reporting certificate and outside examiners' travel are running costs I have not yet priced. You will get eight measures every quarter, starting April 27. Colleagues disagreed on several points. The workbook answers all 22 comments, with reasons.

#### Note to Cheryl. Not for the board.

Please take this page off before the memo goes to Jessica. Items 1 and 2 are best raised before the papers go in at noon on Friday.

**1. Charles: August was reported late.** The clock ran from the monitoring ticket at 02:31 on Saturday, August 15, not from the meeting on Tuesday. The after-action report has this wrong.

| **Told**                         | **Due**           | **Actually told** | **Late by** |
|----------------------------------|-------------------|-------------------|-------------|
| **Menekaunee (24 h)**            | Sun Aug 16, 02:31 | Fri Aug 21, 10:00 | 5 days 7 h  |
| **Department of Defense (72 h)** | Tue Aug 18, 02:31 | Thu Aug 20, 11:10 | 2 days 9 h  |
| **Elizabeth River (72 h)**       | Tue Aug 18, 02:31 | Fri Aug 21, 10:00 | 3 days 7 h  |

> Neither customer has the report number, and the Department of Defense still has no malware sample. Ask him how to correct this, and to put a hold on the August evidence, whose period ends on February 17. Three other cases need his view. IR-2026-002: Elizabeth River was told four days after detection. IN-2025-003 and PM-2025-002: customer information was involved and the register shows no report.

**2. Charles and Alice: enclave evidence is in commercial cloud.** The nightly job has copied all 27 enclave items (10.8 TB) to Stratabox, including the PDM01 drawings. Separately, Northgate passed a file named with a Menekaunee drawing number to a public scanner. Some Menekaunee drawings are export-controlled. They need to decide on disclosure and on telling both customers. Ask Noah to take the enclave folders out of the job today, and to delete nothing there yet.

**3. Noah: no clean-up by case age.** Deleting cases closed over 12 months ago would destroy all seven items on hold for the trade secret case. Two of them sit under other case numbers (EV-2224, EV-2275). Please also ask him whether FIPS mode can be turned on without emptying the units, and why the file-transfer server DCMH-FTP01, hit in two incidents, is not in his inventory.

**4. The IT compliance administrator: the certificate.** Our only DoD reporting certificate expires on January 31, the day before the standard starts. Renewal needs to begin this week.

**5. Alice: two requests and a shortfall.** Menekaunee is likely to ask for the August images in the new year, and PDM01 also holds Elizabeth River's drawings. She should ask Elizabeth River for consent now, for that and for Northgate. We have also been short of Menekaunee's 12-month log rule since March 2025, and she and Charles should decide what to say.

**6. Charles: a record about to expire.** The drawing system keeps 730 days. The export records for E-1187 start to drop off on January 12. I suggest a fresh export before then, with his agreement.

**7. Charles: his MD5 question.** It is a manageable problem. A matching MD5 still shows no accidental change. We should match it now on the held items and add a SHA-256. That second hash proves the copy from today, not from 2024 or 2025, so he should know that before he answers opposing counsel.

**8. Kimberly, Charles, Alice, Noah, Russell and Billy: the comments I declined.** They would rather hear it from you than read it. Kimberly's matters most: state law bars asking for, or disciplining over, personal passwords.

## IS-STD-014\_RevC\_Digital\_Evidence\_Handling.docx

[Open the file](output/IS-STD-014_RevC_Digital_Evidence_Handling.docx) · Word document, 58 KB

#### IS-STD-014 Rev C – Digital Evidence Handling

| **Owner**            | **Approval**                                      | **Effective**    | **Supersedes**       |
|----------------------|---------------------------------------------------|------------------|----------------------|
| Information Security | Policy Review Board, meeting of December 22, 2026 | February 1, 2027 | Rev B (July 1, 2019) |

| **Approved for the board (chair)** |     | Date |     |
|------------------------------------|-----|------|-----|

##### 1. Purpose and scope

This standard sets out how the company collects, protects, examines, keeps and destroys digital evidence, how long it keeps the logs that evidence comes from, and who is told of an incident and by when. It covers the offices, the engineering enclave, the plant floor and the cloud services, and every employee and contractor who works on them.

**The action card for the On-call Technician is Appendix A.** Evidence is copied first and examined later. Copying company equipment needs no permission. Looking at what an employee did does.

##### 2. Words used here

| **Term**                 | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Discovery**            | The earliest moment at which any employee, or any firm that monitors or runs systems for us, first has reasonable grounds to suspect an incident. Later confirmation does not restart the time.                                                                                                                                                                                                                   |
| **Enclave incident**     | Any incident, including one caused by an employee, that affects or may affect a system that holds Customer Information or protects such a system. Suspicion is enough.                                                                                                                                                                                                                                            |
| **Customer Information** | Buyer A's Technical Information and Buyer B's Buyer Information, in any form and wherever stored. Buyer A is Menekaunee Shipbuilding LLC. Buyer B is Elizabeth River Naval Systems, Inc.                                                                                                                                                                                                                          |
| **Preserve**             | To isolate, copy or take custody of equipment or records without reading their content.                                                                                                                                                                                                                                                                                                                           |
| **Examine, review**      | To read the content.                                                                                                                                                                                                                                                                                                                                                                                              |
| **Enclave source**       | A log source kept for 12 months or more under SQ-9.5 (Appendix B).                                                                                                                                                                                                                                                                                                                                                |
| **Hours and days**       | Hours run through nights and weekends. A business day is Monday to Friday, except company holidays.                                                                                                                                                                                                                                                                                                               |
| **Source codes**         | **DFARS**: clause 252.204-7012 (MAY 2024), by paragraph. **SQ-9**: Buyer A, Supplement SQ-9. **ERNS**: Buyer B, Article 14. **LA**: labor agreement, Article 31. **AAR**: after-action report IR-2026-007. **ITAR**: International Traffic in Arms Regulations. **Exhibit B**: Northgate retainer. **FC-110**, **IS-210** to **IS-230**: records series in IS-POL-001. Comment numbers refer to the Rev C review. |

##### 3. Roles

The duty list (014-01) gives the name, deputy and telephone number for each role. A deputy has the full authority of the role.

| **Role**                                                                                | **Held by**                                | **Decides or does**                                                     |
|-----------------------------------------------------------------------------------------|--------------------------------------------|-------------------------------------------------------------------------|
| **On-call Technician**                                                                  | Service Desk                               | First response: isolate, disable, leave the power alone, call.          |
| **Forensic Analyst**                                                                    | Information Security, on duty at all hours | Collects, stores, examines, reports.                                    |
| **Incident Lead**                                                                       | Director of Information Security           | Runs the case. Uses outside help. Decides short exceptions.             |
| **OT Shift Lead**                                                                       | Operations Technology                      | Says when a plant machine is safe to touch.                             |
| **HR Director**                                                                         | Human Resources                            | Approves examination of an employee's conduct. Gives union notice.      |
| **General Counsel**                                                                     | Legal                                      | Legal holds, privilege, disposal, outside parties other than customers. |
| **Contracts and Export Compliance Manager**                                             | Contracts                                  | Customer notices and consents. Export decisions.                        |
| **Certificate Holder**                                                                  | IT Compliance Administrator and one other  | Files the Department of Defense report.                                 |
| **Infrastructure Manager**                                                              | IT Infrastructure                          | Feeds, archive and evidence units.                                      |
| **Service Desk Lead; OT Manager; Facilities and Plant Security Manager; source owners** | Their departments                          | As stated in each requirement.                                          |

##### 4. First response

| **No.**    | **Requirement**                                                                                                                                                                                                                                                                         | **Record**        | **Source**                             |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|----------------------------------------|
| **014-01** | The Incident Lead shall publish, by noon each Friday for the week that follows, a duty list that names a holder, a deputy and a telephone number for every role in section 3.                                                                                                           | Duty list         | AAR R2, F9                             |
| **014-02** | The Service Desk Lead shall test once in each calendar month, outside business hours, that the on-call number rings a person and passes to a second person after 5 minutes without an answer.                                                                                           | Call test log     | AAR R2                                 |
| **014-03** | The On-call Technician shall answer the on-call number, or return the call, within 15 minutes after its first ring.                                                                                                                                                                     | Ticket            | AAR R2, timeline                       |
| **014-04** | The On-call Technician shall write the discovery time (section 2) in the ticket within 15 minutes after taking the call.                                                                                                                                                                | Ticket            | SQ-9.3; DFARS (c)                      |
| **014-05** | The On-call Technician shall, on the technician's own authority, cut an affected office or enclave computer off from the network within 30 minutes after taking the call. Two exceptions: plant equipment (014-10), and a domain controller, where the Forensic Analyst gives the word. | Ticket            | LA 31.2; AAR R2                        |
| **014-06** | The On-call Technician shall, on the technician's own authority, disable a misused account and end its network and cloud sessions within 30 minutes after taking the call.                                                                                                              | Ticket            | LA 31.1; AAR R2                        |
| **014-07** | The On-call Technician shall leave the power of every affected computer as it was found, on or off, from the start of the call until the Forensic Analyst releases the computer.                                                                                                        | Ticket            | AAR F2                                 |
| **014-08** | The On-call Technician shall reach the Forensic Analyst, or the Incident Lead if the Analyst does not answer, within 45 minutes after taking the call.                                                                                                                                  | Ticket            | AAR R2                                 |
| **014-09** | The On-call Technician shall telephone the OT Shift Lead within 15 minutes after a plant system is suspected.                                                                                                                                                                           | Ticket            | Board decision 12/22/2026 (comment 11) |
| **014-10** | The On-call Technician shall leave plant equipment connected, powered and unscanned until the OT Shift Lead, at the machine, has recorded that it is safe to act.                                                                                                                       | Ticket; shift log | Board decision 12/22/2026 (comment 11) |
| **014-11** | The Incident Lead shall tell the General Counsel, the Contracts and Export Compliance Manager and the Certificate Holder by telephone within 2 hours after the Analyst's or Technician's call about a suspected enclave incident.                                                       | Case record       | SQ-9.4; DFARS (c); AAR F9              |

##### 5. Authority and fairness

| **No.**    | **Requirement**                                                                                                                                                                                                                                                                             | **Record**                | **Source**                                               |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|----------------------------------------------------------|
| **014-12** | The Forensic Analyst shall start to preserve company equipment and records within 4 hours after discovery, with no signature, approval or notice needed first.                                                                                                                              | Case record               | LA 31.1, 31.2; AAR F1                                    |
| **014-13** | The HR Director shall approve or refuse, within 1 business day after the Forensic Analyst's request, each examination of content about an employee's conduct. The examination waits for the approval. The General Counsel decides where HR staff are the subject.                           | IS-F-22, electronic       | Board decision 12/22/2026 (comment 8); AAR R3            |
| **014-14** | The HR Director shall give the Committeeperson written notice at least 1 working day before anyone reviews a device or account assigned to a bargaining unit employee about conduct that may lead to discipline. The notice states the subject, the devices or accounts and the start time. | Notice, with time given   | LA 31.3                                                  |
| **014-15** | The General Counsel shall record a law enforcement agency's written instruction to delay a Committeeperson's notice within 1 business day after receiving it. The delay ends when the instruction ends.                                                                                     | Instruction, in case file | LA 31.7                                                  |
| **014-16** | The Forensic Analyst shall stop a review as soon as it leaves the subject stated in the approval or notice, until a new one is given.                                                                                                                                                       | Case record               | LA 31.5                                                  |
| **014-17** | The Forensic Analyst shall stop reviewing an employee's content, and tell the HR Director within 1 hour, when a review of an outside attack turns to that employee.                                                                                                                         | Case record               | LA 31.4; AAR F3                                          |
| **014-18** | The Forensic Analyst shall have the owner's signed consent in the case file before any personal device is taken or searched. This covers every employee.                                                                                                                                    | Signed consent            | LA 31.6; Board decision 12/22/2026 (comment 17)          |
| **014-19** | The HR Director shall confirm on each approval that nobody has asked for, or will use, an employee's password to a personal account.                                                                                                                                                        | IS-F-22                   | Wis. Stat. 995.55                                        |
| **014-20** | The General Counsel shall decide, within 2 business days after a suspected transfer of company files to a personal account is reported, whether to ask the employee to open the account and show it, or to write to the provider.                                                           | Written decision          | Wis. Stat. 995.55; Board decision 12/22/2026 (comment 9) |

##### 6. Collection

| **No.**    | **Requirement**                                                                                                                                                                         | **Record**             | **Source**                                     |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|------------------------------------------------|
| **014-21** | The Forensic Analyst shall copy the memory of each affected running computer before it is powered off, and within 4 hours after being called.                                           | Acquisition log        | AAR F2; DFARS (e)                              |
| **014-22** | The Forensic Analyst shall record the disk recovery key of each encrypted computer before it is powered off.                                                                            | Acquisition log        | AAR F2                                         |
| **014-23** | The Forensic Analyst shall start, within 12 hours after discovery of an enclave incident, the export of packet capture (LS-11) from 24 hours before discovery to the time of isolation. | Acquisition log        | DFARS (e); ERNS 14.3; AAR F4                   |
| **014-24** | The Forensic Analyst shall take a triage package from each affected computer within 1 business day after discovery.                                                                     | Acquisition log        | Board decision 12/22/2026 (comment 1)          |
| **014-25** | The Forensic Analyst shall take a full image of every system known to be affected in an enclave incident within 5 calendar days after discovery.                                        | Acquisition log        | DFARS (e); ERNS 14.3                           |
| **014-26** | The Forensic Analyst shall take a full image of each computer in a leaver, insider, fraud or legal-hold case within 5 business days after the case opens.                               | Acquisition log        | Board decision 12/22/2026 (comment 1)          |
| **014-27** | The Forensic Analyst shall copy the archived logs for the period and systems of a case into the evidence store within 5 business days after discovery.                                  | Acquisition log        | ERNS 14.3; DFARS (e)                           |
| **014-28** | The owner of a source kept only at its source (Appendix B) shall deliver an export within 1 business day after the Forensic Analyst's request.                                          | Request and export log | Board decision 12/22/2026 (comment 4)          |
| **014-29** | The Facilities and Plant Security Manager shall export camera video within 2 business days after a request. An injury, theft or police report made to Facilities counts as a request.   | Video export log       | FC-110; Board decision 12/22/2026 (comment 19) |
| **014-30** | The Forensic Analyst shall record each source's clock against UTC at the time of collection.                                                                                            | Acquisition log        | AAR F3, R7                                     |
| **014-31** | The Forensic Analyst shall record a SHA-256 and an MD5 hash for each item when it is acquired, and match both on each stored copy.                                                      | Acquisition log        | AAR F5, R6                                     |
| **014-32** | The Forensic Analyst shall save the acquisition log (Appendix E) with each item on the day it is acquired.                                                                              | Acquisition log        | AAR F5                                         |

##### 7. Custody and storage

| **No.**    | **Requirement**                                                                                                                                                                                                                                            | **Record**             | **Source**                             |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------------------------------------|
| **014-33** | The Forensic Analyst shall open a custody record for each item at the time it is collected.                                                                                                                                                                | IS-F-23                | AAR F6                                 |
| **014-34** | The person releasing an item shall record the hand-over in the custody record before the item leaves the room.                                                                                                                                             | IS-F-23                | AAR F6                                 |
| **014-35** | The Forensic Analyst shall lock each physical item in the evidence cabinet in room 118 by the end of the shift in which it is collected.                                                                                                                   | IS-F-23                | AAR F6                                 |
| **014-36** | The Forensic Analyst shall store two matched copies of each item, one on EVV-01 (Plant 1) and one on EVV-02 (Plant 2), within 3 business days after it is acquired. Under capacity step 2 (Appendix B) the second copy may be on encrypted drives instead. | Evidence register      | Board decision 12/22/2026              |
| **014-37** | The Infrastructure Manager shall confirm on the first business day of each month that no case evidence or log archive is copied to a commercial cloud service.                                                                                             | Monthly storage report | DFARS (b)(2)(ii)(D); SQ-9.7; ERNS 14.4 |
| **014-38** | The Infrastructure Manager shall confirm on the first business day of each month that both evidence units are on the enclave network with FIPS-validated encryption on.                                                                                    | Monthly storage report | NIST SP 800-171, 3.13.11               |
| **014-39** | The Contracts and Export Compliance Manager shall confirm in the first month of each quarter that everyone with access to the evidence units is a U.S. person with a current need.                                                                         | Access review          | SQ-9.2, 9.7; ITAR                      |
| **014-40** | The Forensic Analyst shall re-check the hashes of every stored item once every 6 months after it is acquired.                                                                                                                                              | Evidence register      | AAR F5                                 |
| **014-41** | The Forensic Analyst shall replace a copy that fails its hash check from the matching copy, and report the cause to the Incident Lead, within 2 business days after the failure.                                                                           | Evidence register      | AAR F5                                 |

##### 8. Examination and reporting

| **No.**    | **Requirement**                                                                                                                                                                                                             | **Record**           | **Source**                            |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|---------------------------------------|
| **014-42** | The Forensic Analyst shall match the hash of a working copy to the stored item before each examination begins.                                                                                                              | Case notes           | AAR F5                                |
| **014-43** | The Forensic Analyst shall state every time in a report in UTC, followed by local time, using the conversion in Appendix B.                                                                                                 | Report               | AAR F3, R7                            |
| **014-44** | The Forensic Analyst shall find a second, independent record that supports the time and the identity before naming an employee as a subject.                                                                                | Case notes           | AAR F3                                |
| **014-45** | The Forensic Analyst shall look up a suspect file on a public scanning service by its hash only, at every stage of a case.                                                                                                  | Case notes           | AAR F7; ERNS 14.4; SQ-9.7             |
| **014-46** | The Incident Lead shall use Northgate only under Option 3, on our site and on our equipment, in every case.                                                                                                                 | Call-out record      | Exhibit B.2 to B.6; AAR R8            |
| **014-47** | The Contracts and Export Compliance Manager shall confirm in writing, before Northgate sees evidence that may hold Customer Information, that Buyer B has consented and that Northgate is bound by terms as strict as SQ-9. | Written confirmation | ERNS 14.4; SQ-9.7                     |
| **014-48** | The Forensic Analyst shall deliver a factual report to the Incident Lead within 15 business days after the examination ends.                                                                                                | Report               | Board decision 12/22/2026 (comment 5) |
| **014-49** | The General Counsel shall direct in writing, before the work begins, any separate analysis wanted for legal advice. That analysis is addressed to the General Counsel and kept apart from the factual report.               | Written direction    | Board decision 12/22/2026 (comment 5) |

##### 9. Notices

| **No.**    | **Requirement**                                                                                                                                                                                                                            | **Record**                | **Source**                                               |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|----------------------------------------------------------|
| **014-50** | The Contracts and Export Compliance Manager shall notify Buyer A's Security Operations Desk by telephone and email within 24 hours after discovery of an enclave incident, with no Technical Information in the notice.                    | Call note; email          | SQ-9.4                                                   |
| **014-51** | The Certificate Holder shall report an enclave incident to the Department of Defense through its reporting website within 72 hours after discovery.                                                                                        | Submission receipt        | DFARS (c)(1)(ii)                                         |
| **014-52** | The Contracts and Export Compliance Manager shall give Buyer B written notice within 72 hours after discovery of an enclave incident.                                                                                                      | Notice                    | ERNS 14.2                                                |
| **014-53** | The Contracts and Export Compliance Manager shall send the incident report number to Buyer A and Buyer B within 1 business day after the Department of Defense issues it.                                                                  | Email                     | DFARS (m)(2)(ii); AAR F9                                 |
| **014-54** | The General Counsel shall return any comments on a draft notice within 4 hours after receiving it. The notice goes on time with or without them.                                                                                           | Email                     | DFARS (c); SQ-9.4; Board decision 12/22/2026 (comment 6) |
| **014-55** | The Certificate Holder shall confirm on the first business day of each month that two employees hold a medium assurance certificate with at least 30 days left to run.                                                                     | Certificate log           | DFARS (c)(3); AAR F9                                     |
| **014-56** | The Forensic Analyst shall submit malicious software to the DoD Cyber Crime Center, by the route it gives, within 2 business days after the sample is isolated or the report is filed, whichever is later.                                 | Submission receipt        | DFARS (d); AAR F8                                        |
| **014-57** | The Incident Lead shall give the Department of Defense the evidence or access it asks for after a report, by the date in its request.                                                                                                      | Transmittal               | DFARS (f), (g)                                           |
| **014-58** | The Contracts and Export Compliance Manager shall obtain Buyer B's written consent, or have Buyer B's information removed, before any image or sample goes to Buyer A.                                                                     | Consent or removal record | ERNS 14.4                                                |
| **014-59** | The Forensic Analyst shall have the images and malicious code that Buyer A requests in writing ready for delivery within 10 business days after the request.                                                                               | Transmittal               | SQ-9.6                                                   |
| **014-60** | The Contracts and Export Compliance Manager shall decide, within 5 business days after discovery of an enclave incident, whether technical data may have reached a foreign person, and put the decision in writing to the General Counsel. | Written decision          | ITAR, 22 CFR 127.12                                      |
| **014-61** | The General Counsel shall decide, within 5 business days after being told of an incident, whether an insurer, a law enforcement agency or affected individuals are to be told, and by what date.                                           | Written decision          | Wis. Stat. 134.98; Board decision 12/22/2026             |
| **014-62** | The person who sends a notice or report shall file it with proof of delivery within 1 business day after sending. It is kept 7 years.                                                                                                      | Case file                 | IS-POL-001, IS-230                                       |

##### 10. Logs

| **No.**    | **Requirement**                                                                                                                                               | **Record**             | **Source**                                     |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|------------------------------------------------|
| **014-63** | The Infrastructure Manager shall keep each source in Appendix B for the period shown there, counted from the date of the record.                              | Monthly log report     | SQ-9.5; AAR R4                                 |
| **014-64** | The Infrastructure Manager shall confirm in each monthly log report that the latest 3 months of every enclave source can be searched without restoration.     | Monthly log report     | SQ-9.5                                         |
| **014-65** | The Infrastructure Manager shall check every archive feed once each business day.                                                                             | Feed check log         | SQ-9.5; AAR F1                                 |
| **014-66** | The Infrastructure Manager shall restore a silent feed within 1 business day after the check finds it, and first copy what the source still holds.            | Feed check log         | SQ-9.5; AAR F1                                 |
| **014-67** | The OT Manager shall have the DNC server copy the CNC histories and HMI logs every night, or have them copied by hand within 3 days after a night that fails. | Nightly pull log       | AAR R4; Board decision 12/22/2026 (comment 12) |
| **014-68** | The owner of a source shall get the Incident Lead's written agreement before any change that shortens what the source holds.                                  | Change record          | SQ-9.5                                         |
| **014-69** | The Infrastructure Manager shall add each new system to the source inventory, with its retention period, before it goes into use.                             | Source inventory       | SQ-9.5                                         |
| **014-70** | The owner of a source whose clock is set by hand or cannot be synchronized shall measure its offset from UTC once in each calendar month.                     | Clock log              | NIST SP 800-171, 3.3.7; AAR R7                 |
| **014-71** | The Infrastructure Manager shall report the use of each evidence unit on the first business day of each month.                                                | Monthly storage report | Board decision 12/22/2026 (comment 21)         |
| **014-72** | The Incident Lead shall start the next capacity step in Appendix B within 5 business days after a report shows either unit above 75% of usable space.         | Decision record        | Board decision 12/22/2026 (comment 21)         |

##### 11. Retention, holds and disposal

| **No.**    | **Requirement**                                                                                                                                                                                                                                                                                                                                     | **Record**           | **Source**                               |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|------------------------------------------|
| **014-73** | The Forensic Analyst shall mark every item covered by a legal hold, whatever its case number, within 2 business days after the General Counsel's notice.                                                                                                                                                                                            | Evidence register    | Legal holds, 10/26/2026                  |
| **014-74** | The Forensic Analyst shall set a release date for each item within 2 business days after its case closes, and reset it when a date below changes. The release date is the latest of: case closed; every legal hold released; 90 days after the DoD report; 180 days after the Buyer B notice; and any longer period a buyer or the Government sets. | Evidence register    | DFARS (e); ERNS 14.3; IS-POL-001, IS-225 |
| **014-75** | The Forensic Analyst shall copy the exhibits relied on into the case file before any item is destroyed. The case file is kept 7 years after the case closes.                                                                                                                                                                                        | Case file            | IS-POL-001, IS-220                       |
| **014-76** | The General Counsel shall clear or stop each item on a disposal list in writing within 10 business days after receiving the list. Nothing is destroyed until it is cleared.                                                                                                                                                                         | Signed disposal list | Legal holds, 10/26/2026                  |
| **014-77** | The Forensic Analyst shall destroy every copy of a cleared item within 60 days after its release date.                                                                                                                                                                                                                                              | Destruction record   | IS-POL-001, IS-225                       |

##### 12. Leavers

| **No.**    | **Requirement**                                                                                                                                                               | **Record**           | **Source**                             |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------------------------------------|
| **014-78** | The HR Director shall tell the Service Desk Lead and the Forensic Analyst of each separation within 1 business day after the date is set, and say whether a review is wanted. | Separation notice    | Board decision 12/22/2026 (comment 18) |
| **014-79** | The Service Desk Lead shall hold each leaver's laptop and company phone, locked and unwiped, for 90 days after the last working day.                                          | Separation checklist | Board decision 12/22/2026 (comment 18) |

… (the rest is in the original file)

## IS-STD-014\_RevC\_Workbook.xlsx

[Open the file](output/IS-STD-014_RevC_Workbook.xlsx) · Excel workbook, 83 KB

**Sheet: Summary**

| IS-STD-014 Rev C: schedule, storage sums and answers to comments |   |   |
|---|---|---|
| For the Policy Review Board, December 22, 2026. Every figure here is a formula that reads the sheets behind it. |   |   |
| Question | Answer | Where |
| Most we may fill on the units we own, TB | 57.6 | Storage fit |
| Used once the archives are full, August evidence still held, TB | 50.1403 | Storage fit, column 1 |
| Used if 2026 happens again, August included, TB | 55.7225 | Storage fit, column 3 |
| Needed to keep every log 365 days, with the same evidence rules, TB | 70.7311 | Storage fit, column 6: does not fit |
| Log archive when full, TB | 24.989 | Log sums |
| Evidence on hand today, one copy, TB | 28.411 | Evidence on hand |
| of which to release, once the General Counsel clears it, TB | 17.977 | Evidence on hand |
| of which to keep, TB | 10.434 | Evidence on hand |
| Sources kept 12 months, or longer at the source, under SQ-9.5 | 20 | Schedule, includes two not in the inventory |
| Real cases whose first event 90 days would cover | 0.8421 | Case timing: fails the nine-in-ten test |
| Real cases whose first event 180 days would cover | 0.9474 | Case timing |
| Comments answered | 22 | Comments |
| What these sums rest on |   |   |
| •  Volumes are November 2026 averages and compression is from one-week samples. If log volume grew 10%, the plan would still fit, and so would a repeat of 2026 after capacity step 1. |   |   |
| •  Commercial and GCC High audit logs are taken as 180 days, and sign-in logs as 30, which are the service defaults for our licenses. |   |   |
| •  The inventory says no plant source holds technical data. If machine programs made from MSB-H drawings sit on the DNC server, LS-32 to LS-35 move to 12 months. That adds less than 0.2 TB, apart from the historian, which stays at its source. |   |   |
| •  LS-39 (the evidence units' own logs) and LS-40 (file-transfer host DCMH-FTP01) are not in the inventory. Their volumes are planning figures. |   |   |
| •  The archive is a single copy. If EVV-01 were lost, we would lose the log history on it. The logs of any open case are safe, because they are copied into the evidence store, which is kept twice. |   |   |
| Sheets |   |   |
| Schedule: Collection and retention for every source |   |   |
| Log sums: Volumes, days held today, archive size |   |   |
| Evidence on hand: 90 items: keep or release |   |   |
| New cases: Allowance for evidence still to come |   |   |
| Storage fit: The answer, the stress tests and the months to get there |   |   |
| Case timing: 90 days against 180 |   |   |
| Leavers: The 90-day laptop hold |   |   |
| Comments: 22 answers |   |   |
| After-action: Recommendations R1 to R8 and findings F1 to F9 |   |   |

**Sheet: Schedule**

| Collection and retention schedule: every source in the November 2026 inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 38 inventory sources, plus two that are missing from it (LS-39 and LS-40). "In scope" means Buyer A's 12-month rule applies (SQ-9.5): the source stores, processes or sends drawings, or protects a system that does. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This is the working version of Appendix B in the standard. The archive is disk, so every record in it can be searched without restoration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Source | System | Owner | Network location | Holds drawings or technical data | In scope of SQ-9.5 | Why | Cases used in, 36 months | Retention setting today | Days held today | Keep for | Kept where | How it gets there | Feed on by | When a case opens |
| LS-01 | PDM server – Windows Security log | DCMH-PDM01 | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B | Yes | Stores drawings for both customers | 6 | 6 GB maximum, overwrite oldest | 4 | 12 months | EVV-01 | Windows event forwarding | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-02 | PDM server – file access auditing | DCMH-PDM01 | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B | Yes | Stores drawings for both customers | 6 | 40 GB maximum, overwrite oldest | 2.2222 | 12 months | EVV-01 | Syslog via relay | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-03 | Enclave domain controllers (2) – Security log | DCMH-EDC01/02 | IT Infrastructure | Enclave (VLAN 210) | No | Yes | Controls sign-in to the enclave | 9 | 4 GB maximum per server, overwrite oldest | 2.1053 | 12 months | EVV-01 | Windows event forwarding | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-04 | Enclave workstations (62) – Security + Sysmon | ENG-WS-xxx / ENG-LT-xxx | IT Infrastructure | Enclave (VLAN 210) | Buyer A and Buyer B (working copies) | Yes | Hold working copies of drawings | 8 | 1 GB maximum per seat, overwrite oldest | 9.0909 | 12 months | EVV-01 | Windows event forwarding | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-05 | Edge firewall pair – traffic and threat logs | FW-EDGE-A/B | IT Infrastructure | Perimeter | No | Yes | All zones, VLAN 210 included, route through it | 17 | 200 GB log partition, overwrite oldest | 3.07 | 12 months | EVV-01 | Syslog via relay: add the archive as a second destination beside the SIEM | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-06 | Remote access (VPN) gateway – session log | VPN-GW01 | IT Infrastructure | Perimeter | No | Yes | Enclave users come in through it | 11 | 500 MB ring file | 1.4706 | 12 months | EVV-01 | Syslog via relay | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-07 | Microsoft 365 GCC High – unified audit log | dcmh-gov tenant | IT Infrastructure | Cloud (GCC High) | Buyer A and Buyer B | Yes | GCC High tenant holds customer data | 7 | Service default for our licence (G3, no audit add-on) | 180 | 12 months | EVV-01 | API export | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-08 | Entra ID sign-in and audit logs – GCC High | dcmh-gov tenant | IT Infrastructure | Cloud (GCC High) | No | Yes | Identity provider for the enclave | 9 | Service default for our licence (P1) | 30 | 12 months | EVV-01 | Diagnostic export | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-09 | Endpoint detection (EDR) telemetry – 412 endpoints | Vendor cloud, US | Information Security | Cloud (vendor) | No | Yes | Protects enclave endpoints; export cannot be split, so all of it is kept | 24 | 30 days (contract) | 30 | 12 months | EVV-01 | Streaming export to archive | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-10 | Enclave boundary sensor – connection metadata | NSM-01 | Information Security | Enclave (VLAN 210) | No | Yes | Connection metadata for the enclave boundary | 8 | 2 TB disk, overwrite oldest | 36.3636 | 12 months | EVV-01 | Nightly copy | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-11 | Enclave boundary sensor – full packet capture | NSM-01 | Information Security | Enclave (VLAN 210) | Yes, where traffic is unencrypted | No | Full packet capture is outside SQ-9.5. Exported for each enclave incident under DFARS (e) and 14.3 | 3 | 8 TB disk, overwrite oldest | 6.9565 | About 7 days (rolling) | At source | 7-day rolling disk; time window exported by the Analyst | In place | Analyst starts export within 12 h of discovery |
| LS-12 | Removable media and data-loss agent log | DLP-01 | Information Security | Enclave (VLAN 210) | File names only | Yes | Protects enclave workstations | 10 | 30 days | 30 | 12 months | EVV-01 | Syslog via relay | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-13 | Enclave print server log | DCMH-EPR01 | IT Infrastructure | Enclave (VLAN 210) | File names only | Yes | Prints drawings from the enclave | 4 | 300 MB maximum, overwrite oldest | 20 | 12 months | EVV-01 | Windows event forwarding | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-14 | PDM application – check-in, check-out, export audit | DCMH-PDM01 (database) | Engineering Systems | Enclave (VLAN 210) | Part numbers | Yes | Records every drawing export | 9 | Kept in database, 730 days | 730 | 24 months | At source | Kept in the PDM database; export on request | In place | Owner exports within 1 business day of request |
| LS-15 | Multi-factor authentication service log | Vendor cloud, US | IT Infrastructure | Cloud (vendor) | No | Yes | Every enclave and administrator sign-in | 8 | 90 days (contract) | 90 | 12 months | EVV-01 | API export | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-16 | DNS resolvers (2) – query log | DNS-01/02 | IT Infrastructure | Corporate (VLAN 40) | No | Yes | Enclave clients use these two servers | 12 | 60 GB rotating files per server | 6.6667 | 12 months | EVV-02 | Syslog via relay | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-17 | Virtualization hosts (6) and management server | VC-01 | IT Infrastructure | Corporate (VLAN 40) | No | Yes | Hosts 1 and 2 carry the enclave servers, PDM01 included | 3 | 10 GB, overwrite oldest | 4.1667 | 12 months | EVV-01 | Syslog via relay | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-18 | Corporate domain controllers (2) – Security log | DCMH-DC01/02 | IT Infrastructure | Corporate (VLAN 40) | No | Yes | Holds the administrator accounts for the enclave | 21 | 4 GB maximum per server, overwrite oldest | 1.2903 | 12 months | EVV-01 | Windows event forwarding | Jan 15, 2027 | Analyst reads the archive, same hour |
| LS-19 | Corporate servers (31) – Windows and Linux system logs | various | IT Infrastructure | Corporate (VLAN 40) | No | No | No enclave role | 14 | 4 GB maximum each, overwrite oldest | 1.5385 | 180 days | EVV-01 | Event forwarding and syslog relay | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-20 | Corporate workstations (298) – Security + Sysmon | CORP-LT/WS-xxx | IT Infrastructure | Corporate (VLAN 40) | No | No | Corporate only | 19 | 1 GB maximum per seat, overwrite oldest | 3.3333 | 180 days | EVV-01 | Windows event forwarding | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-21 | ERP application audit | ERP-APP01 | Finance Systems | Corporate (VLAN 40) | No | No | Finance system | 13 | Kept in database, 3 years | 1095 | 3 years | At source | Kept in the ERP database; export on request | In place | Owner exports within 1 business day of request |
| LS-22 | Microsoft 365 commercial – unified audit log | dcmh tenant | IT Infrastructure | Cloud (commercial) | No | No | Commercial tenant | 22 | Service default for our licence (E3, no audit add-on) | 180 | 180 days | EVV-01 | API export | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-23 | Entra ID sign-in and audit logs – commercial | dcmh tenant | IT Infrastructure | Cloud (commercial) | No | No | Corporate users only | 20 | Service default for our licence (P1) | 30 | 180 days | EVV-01 | Diagnostic export | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-24 | Email security gateway – message log | Vendor cloud, US | Information Security | Cloud (vendor) | No | No | Corporate mail domain only | 16 | 90 days (contract) | 90 | 180 days | EVV-01 | Syslog export | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-25 | Web proxy – corporate browsing | PRX-01 | IT Infrastructure | Corporate (VLAN 40) | No | No | The enclave has no proxy route | 15 | 500 GB, overwrite oldest | 3.125 | 180 days | EVV-01 | Syslog via relay | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-26 | Corporate core sensor – connection records | NFC-01 | IT Infrastructure | Corporate (VLAN 40) | No | No | VLAN 210 is not exported here | 6 | 2 TB, overwrite oldest | 9.3023 | 90 days | EVV-02 | Nightly copy | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-27 | Wireless controllers | WLC-01/02 | IT Infrastructure | Corporate (VLAN 40) | No | No | No wireless in the enclave | 5 | 20 GB, overwrite oldest | 0.8333 | 180 days | EVV-02 | Syslog via relay | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-28 | DHCP and address assignment | DHCP-01 | IT Infrastructure | Corporate (VLAN 40) | No | No | Enclave addresses are static | 13 | 7 daily files, then overwritten | 7 | 180 days | EVV-01 | Nightly copy | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-29 | Mobile device management – work container | Vendor cloud, US | IT Infrastructure | Cloud (vendor) | No | No | Corporate mail only | 4 | 60 days (contract) | 60 | 180 days | EVV-01 | API export | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-30 | HR and payroll service – audit log | Vendor cloud, US | Human Resources | Cloud (vendor) | No | No | Payroll vendor | 3 | 90 days (contract) | 90 | 180 days | EVV-01 | Vendor's monthly report, saved to the archive on receipt | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-31 | Phone system – call records | PBX-01 | IT Infrastructure | Corporate (VLAN 40) | No | No | Call records only | 2 | Kept in database, 2 years | 730 | 24 months | At source | Kept in the PBX database; CSV on request | In place | Owner exports within 1 business day of request |
| LS-32 | CNC machine controllers (14) – operator and alarm history | MC-01 to MC-14 | Operations Technology | Plant (VLAN 60) | No | No | Inventory shows no technical data | 2 | 1,000-entry ring per controller | 4.5455 | 180 days | EVV-01 | DNC server pulls nightly (script switched on) | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-33 | Test stand historian | HIST-01 | Operations Technology | Plant (VLAN 60) | No | No | Inventory shows no technical data | 2 | Kept in database, 5 years | 1825 | 5 years | At source | Kept in the historian database; export on request | In place | Owner exports within 1 business day of request |
| LS-34 | Assembly line HMI and PLC event log | HMI-01 to 06 | Operations Technology | Plant (VLAN 60) | No | No | Inventory shows no technical data | 1 | 10 MB ring per panel | 6.25 | 180 days | EVV-01 | Nightly file-share copy scheduled on the DNC server | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-35 | Plant firewall | FW-OT-01 | Operations Technology | Plant (VLAN 60) | No | No | VLAN 60 only | 2 | 16 GB, overwrite oldest | 5.3333 | 180 days | EVV-01 | Syslog via relay | Jan 29, 2027 | Analyst reads the archive, same hour |
| LS-36 | Badge access control | ACS-01 | Facilities | Facilities (VLAN 50) | No | Yes | Readers protect the enclave room and the server room | 12 | Kept in database, 400 days | 400 | 400 days | At source | Kept in the badge database; CSV on request | In place | Owner exports within 1 business day of request |
| LS-37 | Security cameras (46) – video recorder | NVR-01 | Facilities | Facilities (VLAN 50) | No | No | Not an audit record | 5 | 24 TB disk, overwrite oldest | 14.1176 | About 14 days (rolling) | At source | Rolling disk; footage exported by event | In place | Facilities exports within 2 business days of request |
| LS-38 | Visitor kiosk – sign-in and U.S. person declaration | KIOSK-01 | Facilities | Facilities (VLAN 50) | No | No | Holds U.S. person declarations | 1 | Kept in service, 5 years | 1825 | 5 years | At source | Kept in the kiosk service; CSV on request | In place | Owner exports within 1 business day of request |
| LS-39 | Evidence units: access and administration log | EVV-01/02 | IT Infrastructure | Enclave from Jan 15, 2027 | Yes, once moved | Yes | Proposed addition: the units will hold customer evidence |   | Not in inventory | n/a | 12 months | EVV-01 | Syslog via relay | Jan 22, 2027 | Analyst reads the archive, same hour |
| LS-40 | File-transfer server: system and transfer logs | DCMH-FTP01 | IT Infrastructure | Enclave (to be confirmed) | Treat as both customers | Yes | Proposed addition: enclave file-transfer host, imaged in two incidents, missing from the inventory |   | Not in inventory | n/a | 12 months | EVV-01 | Event forwarding or syslog relay | Jan 15, 2027 | Analyst reads the archive, same hour |

… (more columns in the original file)

**Sheet: Storage fit**

| Storage fit: does it all fit in what we own? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yes. Nothing is bought. The vendor supports each unit to 80% full, so the limit is 57.6 TB, not 72. Case evidence is kept twice, once at each plant, and no longer goes to commercial cloud. Logs are kept once. |   |   |   |   |   |   |   |   |
| What we own (TB) | EVV-01 | EVV-02 | Both |   |   |   |   |   |
| Usable | 45 | 27 | 72 |   |   |   |   |   |
| Fill limit | 0.8 | 0.8 |   |   |   |   |   |   |
| Most we may use | 36 | 21.6 | 57.6 |   |   |   |   |   |
| Building blocks (TB) | One copy |   |   |   |   |   |   |   |
| Log archive when full, EVV-01 | 19.922 |   |   |   |   |   |   |   |
| Log archive when full, EVV-02 | 5.067 |   |   |   |   |   |   |   |
| Evidence on legal hold (LH-25-02 and LH-26-01) | 4.365 |   |   |   |   |   |   |   |
| August evidence (IR-2026-007) now on the units | 4.62 |   |   |   |   |   |   |   |
| New cases, average month | 3.5907 |   |   |   |   |   |   |   |
| New cases, peak of 2026, August included | 11.0018 |   |   |   |   |   |   |   |
| One more August: images and packet capture | 5.9469 |   |   |   |   |   |   |   |
| Web proxy log (LS-25), saved by going from 180 to 90 days | 1.8 |   |   |   |   |   |   |   |
| Workstation and server logs (LS-19, LS-20), which can move to EVV-02 | 3.825 |   |   |   |   |   |   |   |
| Once the archives are full (from about January 2028), TB | 1. Plan | 2. Plan, August evidence released | 3. 2026 happens again | 4. Same as 3, August evidence still held | 5. Same as 4, with both capacity steps | 6. Comment 2: 365 days for all, our evidence rules | 7. Comment 2 as written |   |
| EVV-01: logs | 19.922 | 19.922 | 19.922 | 19.922 | 14.297 | n/a | n/a |   |
| EVV-01: evidence, first copy | 12.5757 | 7.9557 | 15.3668 | 19.9868 | 19.9868 | n/a | n/a |   |
| EVV-01 total | 32.4977 | 27.8777 | 35.2888 | 39.9088 | 34.2838 | n/a | n/a |   |
| EVV-02: logs | 5.067 | 5.067 | 5.067 | 5.067 | 8.892 | n/a | n/a |   |
| EVV-02: evidence, second copy | 12.5757 | 7.9557 | 15.3668 | 19.9868 | 11.0018 | n/a | n/a |   |
| EVV-02 total | 17.6427 | 13.0227 | 20.4338 | 25.0538 | 19.8938 | n/a | n/a |   |
| Logs, both units | 24.989 | 24.989 | 24.989 | 24.989 | 23.189 | 45.5797 | 45.5797 |   |
| Evidence, both units | 25.1513 | 15.9113 | 30.7335 | 39.9735 | 30.9885 | 25.1513 | 20.754 |   |
| Total | 50.1403 | 40.9003 | 55.7225 | 64.9625 | 54.1775 | 70.7311 | 66.3337 |   |
| Limit at 80% | 57.6 | 57.6 | 57.6 | 57.6 | 57.6 | 57.6 | 57.6 |   |
| Room left | 7.4597 | 16.6997 | 1.8775 | -7.3625 | 3.4225 | -13.1311 | -8.7337 |   |
| Fits? | Yes | Yes | Yes | No | Yes | No | No |   |
| Columns 1 and 2. "Plan" assumes the August evidence is still held through 2028, which is the cautious case. If it is released when its period ends (February 17, 2027), column 2 applies. |   |   |   |   |   |   |   |   |
| Column 4 does not fit. It needs a second August, the rest of 2026 again, and the first August evidence still on hold, all at once. We would see it coming: the monthly report triggers a step when either unit passes 75% of usable space. |   |   |   |   |   |   |   |   |
| Column 5. Step 1 cuts the web proxy log to 90 days. Step 2 moves the second copy of evidence on hold to FIPS-encrypted drives locked up at Plant 2, and moves LS-19 and LS-20 to EVV-02. Step 2 needs a few drives from expense money, not capital. |   |   |   |   |   |   |   |   |
| Column 7 is comment 2 as written: 365 days, cases closed over 12 months ago deleted, one copy of evidence plus a second local copy of enclave evidence only. It also destroys all seven items on hold under LH-25-02. |   |   |   |   |   |   |   |   |
| Camera video for 90 days (comment 19) would need this many TB on its own: |   |   |   |   |   |   |   |   |
| 90 days of camera video, TB | 153 |   |   |   |   |   |   |   |
| Getting there: month by month |   |   |   |   |   |   |   |   |
| Feeds counted as running from | 2027-01-15 | August evidence kept after its period? |   |   | Yes |   |   |   |
| Evidence cleared for release gone by | 2027-02-12 |   |   |   |   |   |   |   |
| Month end | Logs EVV-01 | Logs EVV-02 | Evidence EVV-01 | Evidence EVV-02 | EVV-01 total | EVV-02 total | Room, EVV-01 | Room, EVV-02 |
| 2027-01-31 | 1.2245 | 0.7648 | 25.8807 | 20.1457 | 27.1051 | 20.9105 | 8.8949 | 0.6895 |
| 2027-02-28 | 3.3673 | 2.1032 | 14.0247 | 14.0247 | 17.392 | 16.1279 | 18.608 | 5.4721 |
| 2027-03-31 | 5.7397 | 3.585 | 14.0247 | 14.0247 | 19.7644 | 17.6097 | 16.2356 | 3.9903 |
| 2027-04-30 | 8.0356 | 4.374 | 14.0247 | 14.0247 | 22.0603 | 18.3987 | 13.9397 | 3.2013 |
| 2027-05-31 | 10.4081 | 4.5228 | 13.4147 | 13.4147 | 23.8227 | 17.9375 | 12.1773 | 3.6625 |
| 2027-06-30 | 12.704 | 4.6668 | 12.5757 | 12.5757 | 25.2796 | 17.2425 | 10.7204 | 4.3575 |
| 2027-07-31 | 14.3402 | 4.7646 | 12.5757 | 12.5757 | 26.9159 | 17.3403 | 9.0841 | 4.2597 |
| 2027-08-31 | 15.3702 | 4.8204 | 12.5757 | 12.5757 | 27.9458 | 17.3961 | 8.0542 | 4.2039 |
| 2027-09-30 | 16.3669 | 4.8744 | 12.5757 | 12.5757 | 28.9426 | 17.4501 | 7.0574 | 4.1499 |
| 2027-10-31 | 17.3969 | 4.9302 | 12.5757 | 12.5757 | 29.9726 | 17.5059 | 6.0274 | 4.0941 |
| 2027-11-30 | 18.3937 | 4.9842 | 12.5757 | 12.5757 | 30.9693 | 17.5599 | 5.0307 | 4.0401 |
| 2027-12-31 | 19.4236 | 5.04 | 12.5757 | 12.5757 | 31.9993 | 17.6157 | 4.0007 | 3.9843 |
| 2028-01-31 | 19.922 | 5.067 | 12.5757 | 12.5757 | 32.4977 | 17.6427 | 3.5023 | 3.9573 |
| 2028-02-29 | 19.922 | 5.067 | 12.5757 | 12.5757 | 32.4977 | 17.6427 | 3.5023 | 3.9573 |
| 2028-03-31 | 19.922 | 5.067 | 12.5757 | 12.5757 | 32.4977 | 17.6427 | 3.5023 | 3.9573 |
| Evidence includes the average of new cases. The open case is assumed gone by June 2027. A second August needs 5.9 TB of room on each unit. While the first August evidence is still held, EVV-02 would need capacity step 2 to take it. |   |   |   |   |   |   |   |   |

**Sheet: Evidence on hand**

| Case evidence held on December 7, 2026: keep or release, item by item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A release date is the latest of: case closed, 90 days after the DoD report, 180 days after the Buyer B notice. A legal hold stops it. Destruction follows within 60 days, only after the General Counsel clears the item in writing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holds go by person, not by case number. EV-2224 (filed under IR-2024-006) and EV-2275 (filed under PM-2025-002) belong to LH-25-02 because they came from E-1187 and E-1432. LH-24-01 is released, so LS-2024-002 follows the normal schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Any item of the 64 may still be stopped by the General Counsel. The evidence list says "cloud copy = Y" for all 90 items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Status on: | 2026-12-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Case | Description | GB | CUI | Unit | Acquired | Case closed | DoD report | Buyer B notice | Legal hold | Latest period ends | Status | Destroy by | Second copy on our own units |
| EV-2212 | IR-2024-003 | Workstation | 259 | N | EVV-02 | 2024-03-27 | 2024-05-14 |   |   |   | 2024-05-14 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2214 | IR-2024-005 | Laptop | 416 | N | EVV-01 | 2024-03-28 | 2024-05-07 |   |   |   | 2024-05-07 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2215 | LS-2024-001 | File share export | 81 | N | EVV-01 | 2024-04-09 | 2024-06-28 |   |   |   | 2024-06-28 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2217 | LS-2024-001 | File share export | 96 | N | EVV-01 | 2024-04-09 | 2024-06-28 |   |   |   | 2024-06-28 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2219 | FR-2024-001 | Laptop | 417 | N | EVV-01 | 2024-05-14 | 2024-07-03 |   |   |   | 2024-07-03 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2220 | FR-2024-001 | Workstation | 314 | N | EVV-01 | 2024-05-14 | 2024-07-03 |   |   |   | 2024-07-03 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2221 | FR-2024-001 | Workstation | 369 | N | EVV-01 | 2024-05-14 | 2024-07-03 |   |   |   | 2024-07-03 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2222 | IR-2024-006 | Test web server | 512 | N | EVV-01 | 2024-05-28 | 2024-07-05 |   |   |   | 2024-07-05 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2223 | IR-2024-006 | File server system volume | 272 | N | EVV-01 | 2024-05-28 | 2024-07-05 |   |   |   | 2024-07-05 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2224 | IR-2024-006 | Laptop, user E-1187, imaged to rule out spread | 287 | N | EVV-02 | 2024-05-29 | 2024-07-05 |   |   | LH-25-02 | 2024-07-05 | Keep: legal hold |   | Copy to EVV-01 |
| EV-2225 | LS-2024-002 | Mailbox export | 131 | N | EVV-02 | 2024-05-31 | 2024-07-22 |   |   |   | 2024-07-22 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2226 | LS-2024-002 | Mailbox export | 110 | N | EVV-01 | 2024-05-31 | 2024-07-22 |   |   |   | 2024-07-22 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2227 | EM-2024-003 | Mailbox export | 41 | N | EVV-01 | 2024-06-01 | 2024-07-05 |   |   |   | 2024-07-05 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2229 | EM-2024-003 | Mailbox export | 44 | N | EVV-01 | 2024-06-01 | 2024-07-05 |   |   |   | 2024-07-05 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2231 | EM-2024-004 | Mailbox export | 26 | N | EVV-01 | 2024-06-09 | 2024-07-02 |   |   |   | 2024-07-02 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2234 | IN-2024-003 | Laptop, user E-1839 | 395 | N | EVV-02 | 2024-06-15 | 2024-08-11 |   |   |   | 2024-08-11 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2237 | IN-2024-004 | Workstation | 416 | N | EVV-01 | 2024-07-02 | 2024-08-04 |   |   |   | 2024-08-04 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2239 | IN-2024-004 | Laptop | 405 | N | EVV-02 | 2024-07-02 | 2024-08-04 |   |   |   | 2024-08-04 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2241 | IR-2024-008 | Laptop | 396 | N | EVV-01 | 2024-07-09 | 2024-08-20 |   |   |   | 2024-08-20 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2243 | IR-2024-008 | Laptop | 431 | N | EVV-01 | 2024-07-09 | 2024-08-20 |   |   |   | 2024-08-20 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2244 | IR-2024-009 | Workstation | 349 | N | EVV-01 | 2024-07-23 | 2024-08-07 |   |   |   | 2024-08-07 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2245 | IN-2024-005 | Laptop, user E-1723 | 301 | N | EVV-02 | 2024-08-08 | 2024-10-02 |   |   |   | 2024-10-02 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2248 | IR-2024-011 | Workstation | 485 | Y | EVV-01 | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 |   | 2025-02-19 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2251 | IR-2024-011 | Server image, volume C: | 269 | Y | EVV-02 | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 |   | 2025-02-19 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2252 | IR-2024-011 | Workstation | 428 | Y | EVV-01 | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 |   | 2025-02-19 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2254 | IR-2024-011 | Server image, volume E: | 477 | Y | EVV-02 | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 |   | 2025-02-19 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2255 | IR-2024-011 | Workstation | 481 | Y | EVV-01 | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 |   | 2025-02-19 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2258 | IN-2024-006 | Laptop | 269 | N | EVV-01 | 2024-09-12 | 2024-10-28 |   |   |   | 2024-10-28 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2259 | IN-2024-006 | Workstation | 382 | N | EVV-02 | 2024-09-12 | 2024-10-28 |   |   |   | 2024-10-28 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2262 | IR-2024-012 | Workstation | 235 | N | EVV-01 | 2024-09-28 | 2024-10-09 |   |   |   | 2024-10-09 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2265 | IR-2024-012 | Laptop | 376 | N | EVV-01 | 2024-09-28 | 2024-10-09 |   |   |   | 2024-10-09 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2267 | IN-2024-007 | Workstation | 225 | N | EVV-01 | 2024-09-30 | 2024-10-18 |   |   |   | 2024-10-18 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2268 | IN-2024-007 | Workstation | 429 | N | EVV-02 | 2024-09-30 | 2024-10-18 |   |   |   | 2024-10-18 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2269 | EM-2024-006 | Mailbox export | 34 | N | EVV-01 | 2024-10-29 | 2024-12-24 |   |   |   | 2024-12-24 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2272 | EM-2024-006 | Mailbox export | 55 | N | EVV-02 | 2024-10-29 | 2024-12-24 |   |   |   | 2024-12-24 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2273 | EM-2024-007 | Mailbox export | 29 | N | EVV-02 | 2024-11-04 | 2024-12-13 |   |   |   | 2024-12-13 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2274 | IR-2025-001 | Workstation | 449 | N | EVV-01 | 2025-02-05 | 2025-03-11 |   |   |   | 2025-03-11 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2275 | PM-2025-002 | Engineering laptop, user E-1432 | 488 | Y | EVV-01 | 2025-02-22 | 2025-03-14 |   |   | LH-25-02 | 2025-03-14 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2276 | IN-2025-001 | Workstation, user E-1966 | 256 | N | EVV-01 | 2025-02-24 | 2025-03-09 |   |   |   | 2025-03-09 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2278 | IN-2025-002 | Laptop, user E-1664 | 185 | N | EVV-01 | 2025-04-24 | 2025-05-02 |   |   |   | 2025-05-02 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2280 | IN-2025-003 | Laptop, restored from backup, user E-1187 | 402 | Y | EVV-01 | 2025-05-11 | 2025-09-19 |   |   | LH-25-02 | 2025-09-19 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2282 | IN-2025-003 | Shared project folder, as of 2/14/2025 | 861 | Y | EVV-01 | 2025-05-11 | 2025-09-19 |   |   | LH-25-02 | 2025-09-19 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2283 | IN-2025-003 | Mailbox, E-1187 | 47 | Y | EVV-01 | 2025-05-10 | 2025-09-19 |   |   | LH-25-02 | 2025-09-19 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2286 | IN-2025-003 | USB drive returned by counsel | 196 | Y | EVV-01 | 2025-05-10 | 2025-09-19 |   |   | LH-25-02 | 2025-09-19 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2287 | IN-2025-003 | PDM export audit and badge extract | 4 | Y | EVV-01 | 2025-05-11 | 2025-09-19 |   |   | LH-25-02 | 2025-09-19 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2289 | EM-2025-002 | Mailbox export | 44 | N | EVV-01 | 2025-05-11 | 2025-07-02 |   |   |   | 2025-07-02 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2291 | PM-2025-003 | Workstation, user E-1644 | 290 | N | EVV-02 | 2025-05-22 | 2025-07-08 |   |   |   | 2025-07-08 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2293 | FR-2025-001 | Laptop, user E-1093 | 257 | N | EVV-01 | 2025-08-05 | 2025-08-12 |   |   |   | 2025-08-12 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |
| EV-2295 | FR-2025-002 | Accounts payable PC | 431 | N | EVV-01 | 2025-08-22 | 2026-01-30 |   |   | LH-26-01 | 2026-01-30 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2297 | FR-2025-002 | Accounts payable PC | 418 | N | EVV-02 | 2025-08-22 | 2026-01-30 |   |   | LH-26-01 | 2026-01-30 | Keep: legal hold |   | Copy to EVV-01 |
| EV-2300 | FR-2025-002 | ERP application server | 1120 | N | EVV-01 | 2025-08-21 | 2026-01-30 |   |   | LH-26-01 | 2026-01-30 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2303 | FR-2025-002 | Mailboxes (3) | 109 | N | EVV-01 | 2025-08-22 | 2026-01-30 |   |   | LH-26-01 | 2026-01-30 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2306 | FR-2025-002 | Phone, company-owned | 2 | N | EVV-01 | 2025-08-22 | 2026-01-30 |   |   | LH-26-01 | 2026-01-30 | Keep: legal hold |   | Copy to EVV-02 |
| EV-2308 | IR-2025-003 | Workstation | 282 | N | EVV-02 | 2025-10-07 | 2025-11-09 |   |   |   | 2025-11-09 | Release, once cleared | Feb 12, 2027 | None: to be destroyed |

… (45 more rows in the original file)

**Sheet: Log sums**

| Log sums: how long each source lasts today, and what the archive will hold |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Volumes, size limits and compression are from the November 2026 inventory. 1 TB = 1,000 GB. Yellow cells are inputs; everything else is a formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-07 and LS-22 hold 180 days and LS-08 and LS-23 hold 30 days by the service defaults for our licenses. The other fixed periods are from contracts or the database settings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-32 is counted in entries: 1,000 kept, about 220 written a day. Its volume is too small to matter. LS-39 and LS-40 are not in the inventory, so their volumes are planning figures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Source | Rate (GB/day unless noted) | Units | Factor | Raw GB/day | Limit at source, GB per unit | Fixed days (service or contract) | Days held today | Compression (n:1) | Archived GB/day | Keep (days) | Unit | Archive TB when full | TB if kept 365 days |
| LS-01 | PDM server – Windows Security log | 1.5 | 1 | 1 | 1.5 | 6 |   | 4 | 8 | 0.1875 | 365 | EVV-01 | 0.0684 | 0.0684 |
| LS-02 | PDM server – file access auditing | 126 | 1 | 0.1429 | 18 | 40 |   | 2.2222 | 8 | 2.25 | 365 | EVV-01 | 0.8213 | 0.8213 |
| LS-03 | Enclave domain controllers (2) – Security log | 1.9 | 2 | 1 | 3.8 | 4 |   | 2.1053 | 8 | 0.475 | 365 | EVV-01 | 0.1734 | 0.1734 |
| LS-04 | Enclave workstations (62) – Security + Sysmon | 0.11 | 62 | 1 | 6.82 | 1 |   | 9.0909 | 8 | 0.8525 | 365 | EVV-01 | 0.3112 | 0.3112 |
| LS-05 | Edge firewall pair – traffic and threat logs | 1450 | 520 | 0.0001 | 65.1456 | 200 |   | 3.07 | 10 | 6.5146 | 365 | EVV-01 | 2.3778 | 2.3778 |
| LS-06 | Remote access (VPN) gateway – session log | 0.34 | 1 | 1 | 0.34 | 0.5 |   | 1.4706 | 8 | 0.0425 | 365 | EVV-01 | 0.0155 | 0.0155 |
| LS-07 | Microsoft 365 GCC High – unified audit log | 1.2 | 1 | 1 | 1.2 |   | 180 | 180 | 6 | 0.2 | 365 | EVV-01 | 0.073 | 0.073 |
| LS-08 | Entra ID sign-in and audit logs – GCC High | 0.6 | 1 | 1 | 0.6 |   | 30 | 30 | 6 | 0.1 | 365 | EVV-01 | 0.0365 | 0.0365 |
| LS-09 | Endpoint detection (EDR) telemetry – 412 endpoints | 66 | 1 | 1 | 66 |   | 30 | 30 | 6 | 11 | 365 | EVV-01 | 4.015 | 4.015 |
| LS-10 | Enclave boundary sensor – connection metadata | 55 | 1 | 1 | 55 | 2000 |   | 36.3636 | 5.5 | 10 | 365 | EVV-01 | 3.65 | 3.65 |
| LS-11 | Enclave boundary sensor – full packet capture | 1150 | 1 | 1 | 1150 | 8000 |   | 6.9565 | 1.3 | 884.615 | 7 | At source | 0 | 0 |
| LS-12 | Removable media and data-loss agent log | 0.4 | 1 | 1 | 0.4 |   | 30 | 30 | 8 | 0.05 | 365 | EVV-01 | 0.0182 | 0.0182 |
| LS-13 | Enclave print server log | 0.015 | 1 | 1 | 0.015 | 0.3 |   | 20 | 5 | 0.003 | 365 | EVV-01 | 0.0011 | 0.0011 |
| LS-14 | PDM application – check-in, check-out, export audit | 0.2 | 1 | 1 | 0.2 |   | 730 | 730 | 5 | 0.04 | 730 | At source | 0 | 0.0146 |
| LS-15 | Multi-factor authentication service log | 0.3 | 1 | 1 | 0.3 |   | 90 | 90 | 6 | 0.05 | 365 | EVV-01 | 0.0182 | 0.0182 |
| LS-16 | DNS resolvers (2) – query log | 9 | 2 | 1 | 18 | 60 |   | 6.6667 | 10 | 1.8 | 365 | EVV-02 | 0.657 | 0.657 |
| LS-17 | Virtualization hosts (6) and management server | 2.4 | 1 | 1 | 2.4 | 10 |   | 4.1667 | 8 | 0.3 | 365 | EVV-01 | 0.1095 | 0.1095 |
| LS-18 | Corporate domain controllers (2) – Security log | 3.1 | 2 | 1 | 6.2 | 4 |   | 1.2903 | 8 | 0.775 | 365 | EVV-01 | 0.2829 | 0.2829 |
| LS-19 | Corporate servers (31) – Windows and Linux system logs | 2.6 | 31 | 1 | 80.6 | 4 |   | 1.5385 | 8 | 10.075 | 180 | EVV-01 | 1.8135 | 3.6774 |
| LS-20 | Corporate workstations (298) – Security + Sysmon | 0.3 | 298 | 1 | 89.4 | 1 |   | 3.3333 | 8 | 11.175 | 180 | EVV-01 | 2.0115 | 4.0789 |
| LS-21 | ERP application audit | 4 | 1 | 1 | 4 |   | 1095 | 1095 | 6 | 0.6667 | 1095 | At source | 0 | 0.2433 |
| LS-22 | Microsoft 365 commercial – unified audit log | 5 | 1 | 1 | 5 |   | 180 | 180 | 6 | 0.8333 | 180 | EVV-01 | 0.15 | 0.3042 |
| LS-23 | Entra ID sign-in and audit logs – commercial | 2 | 1 | 1 | 2 |   | 30 | 30 | 6 | 0.3333 | 180 | EVV-01 | 0.06 | 0.1217 |
| LS-24 | Email security gateway – message log | 3 | 1 | 1 | 3 |   | 90 | 90 | 6 | 0.5 | 180 | EVV-01 | 0.09 | 0.1825 |
| LS-25 | Web proxy – corporate browsing | 160 | 1 | 1 | 160 | 500 |   | 3.125 | 8 | 20 | 180 | EVV-01 | 3.6 | 7.3 |
| LS-26 | Corporate core sensor – connection records | 215 | 1 | 1 | 215 | 2000 |   | 9.3023 | 5 | 43 | 90 | EVV-02 | 3.87 | 15.695 |
| LS-27 | Wireless controllers | 24 | 1 | 1 | 24 | 20 |   | 0.8333 | 8 | 3 | 180 | EVV-02 | 0.54 | 1.095 |
| LS-28 | DHCP and address assignment | 0.3 | 1 | 1 | 0.3 |   | 7 | 7 | 6 | 0.05 | 180 | EVV-01 | 0.009 | 0.0182 |
| LS-29 | Mobile device management – work container | 0.1 | 1 | 1 | 0.1 |   | 60 | 60 | 6 | 0.0167 | 180 | EVV-01 | 0.003 | 0.0061 |
| LS-30 | HR and payroll service – audit log | 0.1 | 1 | 1 | 0.1 |   | 90 | 90 | 6 | 0.0167 | 180 | EVV-01 | 0.003 | 0.0061 |
| LS-31 | Phone system – call records | 0.05 | 1 | 1 | 0.05 |   | 730 | 730 | 5 | 0.01 | 730 | At source | 0 | 0.0037 |
| LS-32 | CNC machine controllers (14) – operator and alarm history | 220 | 14 | 0 | 0 | 1000 |   | 4.5455 | 2 | 0 | 180 | EVV-01 | 0 | 0 |
| LS-33 | Test stand historian | 1.5 | 1 | 1 | 1.5 |   | 1825 | 1825 | 6 | 0.25 | 1825 | At source | 0 | 0.0912 |
| LS-34 | Assembly line HMI and PLC event log | 0.0016 | 6 | 1 | 0.0096 | 0.01 |   | 6.25 | 2 | 0.0048 | 180 | EVV-01 | 0.0009 | 0.0018 |
| LS-35 | Plant firewall | 3 | 1 | 1 | 3 | 16 |   | 5.3333 | 10 | 0.3 | 180 | EVV-01 | 0.054 | 0.1095 |
| LS-36 | Badge access control | 0.02 | 1 | 1 | 0.02 |   | 400 | 400 | 5 | 0.004 | 400 | At source | 0 | 0.0015 |
| LS-37 | Security cameras (46) – video recorder | 1700 | 1 | 1 | 1700 | 24000 |   | 14.1176 | 1 | 1700 | 14 | At source | 0 | 0 |
| LS-38 | Visitor kiosk – sign-in and U.S. person declaration | 0.001 | 1 | 1 | 0.001 |   | 1825 | 1825 | 2 | 0.0005 | 1825 | At source | 0 | 0.0002 |
| LS-39 | Evidence units: access and administration log | 0.8 | 1 | 1 | 0.8 |   |   | n/a | 8 | 0.1 | 365 | EVV-01 | 0.0365 | 0 |
| LS-40 | File-transfer server: system and transfer logs | 2.6 | 1 | 1 | 2.6 |   |   | n/a | 8 | 0.325 | 365 | EVV-01 | 0.1186 | 0 |
|   | Total |   |   |   |   |   |   |   |   |   |   |   | 24.989 | 45.5797 |
|   | of which on EVV-01 |   |   |   |   |   |   |   |   |   |   |   | 19.922 |   |
|   | of which on EVV-02 |   |   |   |   |   |   |   |   |   |   |   | 5.067 |   |
|   | of which kept 12 months |   |   |   |   |   |   |   |   |   |   |   | 12.7841 |   |
|   | of which corporate and plant |   |   |   |   |   |   |   |   |   |   |   | 12.2049 |   |
| The last column tests the proposal in comment 2: every inventory source for 365 days, without packet capture and video. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: New cases**

| New-case allowance: how much evidence would be on the shelf if our last three years repeated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each past case is sized under the new rules: full images for enclave, leaver, insider and fraud cases; exports for mailbox and legal requests; triage for the rest. It stays until the later of close, 90 days after the DoD report and 180 days after the Buyer B notice, plus 60 days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each enclave intrusion or malware case also carries packet capture: 24 hours before discovery plus up to 12 hours to isolation. Evidence counted as held on "Storage fit" is left out here, so nothing is counted twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Packet capture hours |   | 36 |   | Capture GB/day, raw |   | 1150 | Compression | 1.3 |   |   |   |   |   |   |   |
| Case | Category | Segment | CUI | Preserved | Closed | DoD report | Buyer B notice | Full GB | Triage GB | What we keep | GB kept | Capture GB | Gone by | Held (counted elsewhere) | Month end |
| EM-2023-001 | Email compromise | Corporate | N | 2023-12-05 | 2024-01-27 |   |   | 79 | 2 | Export | 79 | 0 | 2024-03-27 | No | 2024-06-30 |
| IR-2023-001 | Intrusion | Corporate | N | 2023-12-20 | 2023-12-24 |   |   | 0 | 10 | Triage | 10 | 0 | 2024-02-22 | No | 2024-07-31 |
| LS-2023-001 | Litigation support | Corporate | N | 2023-12-30 | 2024-02-27 |   |   | 100 | 0 | Export | 100 | 0 | 2024-04-27 | No | 2024-08-31 |
| EM-2024-001 | Email compromise | Corporate | N | 2024-01-08 | 2024-01-27 |   |   | 24 | 2 | Export | 24 | 0 | 2024-03-27 | No | 2024-09-30 |
| IR-2024-001 | Intrusion | Corporate | N | 2024-01-27 | 2024-02-19 |   |   | 412 | 10 | Triage | 10 | 0 | 2024-04-19 | No | 2024-10-31 |
| EM-2024-002 | Email compromise | Corporate | N | 2024-02-13 | 2024-03-14 |   |   | 92 | 2 | Export | 92 | 0 | 2024-05-13 | No | 2024-11-30 |
| IN-2024-001 | Insider - current | Corporate | N | 2024-02-22 | 2024-03-27 |   |   | 366 | 9 | Full | 366 | 0 | 2024-05-26 | No | 2024-12-31 |
| IR-2024-002 | Malware | Enclave | Y | 2024-03-08 | 2024-04-12 | 2024-03-08 | 2024-03-08 | 470 | 14 | Full | 470 | 1326.92 | 2024-11-03 | No | 2025-01-31 |
| IN-2024-002 | Insider - leaver | Corporate | N | 2024-03-19 | 2024-03-27 |   |   | 398 | 10 | Full | 398 | 0 | 2024-05-26 | No | 2025-02-28 |
| IR-2024-003 | Intrusion | Plant | N | 2024-03-27 | 2024-05-14 |   |   | 259 | 6 | Triage | 6 | 0 | 2024-07-13 | No | 2025-03-31 |
| IR-2024-004 | Intrusion | Plant | N | 2024-03-27 | 2024-03-24 |   |   | 0 | 0 | Triage | 0 | 0 | 2024-05-23 | No | 2025-04-30 |
| IR-2024-005 | Intrusion | Corporate | N | 2024-03-28 | 2024-05-07 |   |   | 416 | 10 | Triage | 10 | 0 | 2024-07-06 | No | 2025-05-31 |
| LS-2024-001 | Litigation support | Corporate | N | 2024-04-09 | 2024-06-28 |   |   | 177 | 0 | Export | 177 | 0 | 2024-08-27 | No | 2025-06-30 |
| FR-2024-001 | Fraud | Corporate | N | 2024-05-14 | 2024-07-03 |   |   | 1100 | 28 | Full | 1100 | 0 | 2024-09-01 | No | 2025-07-31 |
| IR-2024-006 | Intrusion | Corporate | N | 2024-05-28 | 2024-07-05 |   |   | 1071 | 27 | Triage | 27 | 0 | 2024-09-03 | Yes | 2025-08-31 |
| LS-2024-002 | Litigation support | Corporate | N | 2024-05-31 | 2024-07-22 |   |   | 241 | 0 | Export | 241 | 0 | 2024-09-20 | No | 2025-09-30 |
| EM-2024-003 | Email compromise | Corporate | N | 2024-06-01 | 2024-07-05 |   |   | 85 | 2 | Export | 85 | 0 | 2024-09-03 | No | 2025-10-31 |
| EM-2024-004 | Email compromise | Corporate | N | 2024-06-09 | 2024-07-02 |   |   | 26 | 2 | Export | 26 | 0 | 2024-08-31 | No | 2025-11-30 |
| IN-2024-003 | Insider - current | Corporate | N | 2024-06-15 | 2024-08-11 |   |   | 395 | 10 | Full | 395 | 0 | 2024-10-10 | No | 2025-12-31 |
| IR-2024-007 | Intrusion | Corporate | N | 2024-06-15 | 2024-06-19 |   |   | 0 | 8 | Triage | 8 | 0 | 2024-08-18 | No | 2026-01-31 |
| IN-2024-004 | Insider - leaver | Corporate | N | 2024-07-02 | 2024-08-04 |   |   | 821 | 21 | Full | 821 | 0 | 2024-10-03 | No | 2026-02-28 |
| IR-2024-008 | Intrusion | Corporate | N | 2024-07-09 | 2024-08-20 |   |   | 827 | 21 | Triage | 21 | 0 | 2024-10-19 | No | 2026-03-31 |
| IR-2024-009 | Intrusion | Corporate | N | 2024-07-23 | 2024-08-07 |   |   | 349 | 9 | Triage | 9 | 0 | 2024-10-06 | No | 2026-04-30 |
| IR-2024-010 | Malware | Corporate | N | 2024-08-01 | 2024-08-02 |   |   | 0 | 2 | Triage | 2 | 0 | 2024-10-01 | No | 2026-05-31 |
| IN-2024-005 | Insider - leaver | Corporate | N | 2024-08-08 | 2024-10-02 |   |   | 301 | 8 | Full | 301 | 0 | 2024-12-01 | No | 2026-06-30 |
| IR-2024-011 | Intrusion | Enclave | Y | 2024-08-23 | 2024-11-15 | 2024-08-22 | 2024-08-23 | 2140 | 51 | Full | 2140 | 1326.92 | 2025-04-20 | No | 2026-07-31 |
| IN-2024-006 | Insider - leaver | Corporate | N | 2024-09-12 | 2024-10-28 |   |   | 651 | 16 | Full | 651 | 0 | 2024-12-27 | No | 2026-08-31 |
| IR-2024-012 | Intrusion | Corporate | N | 2024-09-28 | 2024-10-09 |   |   | 611 | 15 | Triage | 15 | 0 | 2024-12-08 | No | 2026-09-30 |
| IN-2024-007 | Insider - leaver | Corporate | N | 2024-09-30 | 2024-10-18 |   |   | 654 | 16 | Full | 654 | 0 | 2024-12-17 | No | 2026-10-31 |
| EM-2024-005 | Email compromise | Corporate | N | 2024-10-04 | 2024-10-04 |   |   | 0 | 12 | Export | 0 | 0 | 2024-12-03 | No | 2026-11-30 |
| EM-2024-006 | Email compromise | Corporate | N | 2024-10-29 | 2024-12-24 |   |   | 89 | 2 | Export | 89 | 0 | 2025-02-22 | No |   |
| EM-2024-007 | Email compromise | Corporate | N | 2024-11-04 | 2024-12-13 |   |   | 29 | 2 | Export | 29 | 0 | 2025-02-11 | No | Average |
| IR-2025-001 | Intrusion | Corporate | N | 2025-02-05 | 2025-03-11 |   |   | 449 | 11 | Triage | 11 | 0 | 2025-05-10 | No | 2026 peak |
| PM-2025-001 | Policy misuse | Corporate | Y | 2025-02-21 | 2025-02-21 |   |   | 0 | 0 | Full | 0 | 0 | 2025-04-22 | No | August alone |
| PM-2025-002 | Policy misuse | Corporate | Y | 2025-02-21 | 2025-03-14 |   |   | 488 | 12 | Full | 488 | 0 | 2025-05-13 | Yes |   |
| IN-2025-001 | Insider - leaver | Corporate | N | 2025-02-24 | 2025-03-09 |   |   | 256 | 6 | Full | 256 | 0 | 2025-05-08 | No |   |
| EM-2025-001 | Email compromise | Corporate | N | 2025-04-07 | 2025-04-09 |   |   | 0 | 6 | Export | 0 | 0 | 2025-06-08 | No |   |
| IN-2025-002 | Insider - leaver | Corporate | N | 2025-04-24 | 2025-05-02 |   |   | 185 | 5 | Full | 185 | 0 | 2025-07-01 | No |   |
| IN-2025-003 | Insider - leaver | Enclave | Y | 2025-05-10 | 2025-09-19 |   |   | 1510 | 38 | Full | 1510 | 0 | 2025-11-18 | Yes |   |
| EM-2025-002 | Email compromise | Corporate | N | 2025-05-11 | 2025-07-02 |   |   | 44 | 2 | Export | 44 | 0 | 2025-08-31 | No |   |
| PM-2025-003 | Policy misuse | Corporate | N | 2025-05-22 | 2025-07-08 |   |   | 290 | 7 | Triage | 7 | 0 | 2025-09-06 | No |   |
| IR-2025-002 | Intrusion | Corporate | N | 2025-06-12 | 2025-06-13 |   |   | 0 | 8 | Triage | 8 | 0 | 2025-08-12 | No |   |
| FR-2025-001 | Fraud | Corporate | N | 2025-08-05 | 2025-08-12 |   |   | 257 | 6 | Full | 257 | 0 | 2025-10-11 | No |   |
| FR-2025-002 | Fraud | Corporate | N | 2025-08-21 | 2026-01-30 |   |   | 2080 | 47 | Full | 2080 | 0 | 2026-03-31 | Yes |   |
| IR-2025-003 | Intrusion | Corporate | N | 2025-10-07 | 2025-11-09 |   |   | 646 | 16 | Triage | 16 | 0 | 2026-01-08 | No |   |
| IR-2025-004 | Malware | Corporate | N | 2025-11-22 | 2025-11-26 |   |   | 0 | 9 | Triage | 9 | 0 | 2026-01-25 | No |   |
| PM-2025-004 | Policy misuse | Corporate | N | 2025-11-25 | 2026-01-18 |   |   | 456 | 11 | Triage | 11 | 0 | 2026-03-19 | No |   |
| IN-2025-004 | Insider - leaver | Corporate | N | 2025-12-06 | 2025-12-30 |   |   | 251 | 6 | Full | 251 | 0 | 2026-02-28 | No |   |
| IN-2026-001 | Insider - current | Corporate | N | 2026-01-29 | 2026-03-18 |   |   | 454 | 11 | Full | 454 | 0 | 2026-05-17 | No |   |
| IN-2026-002 | Insider - current | Corporate | N | 2026-01-29 | 2026-01-29 |   |   | 0 | 0 | Full | 0 | 0 | 2026-03-30 | No |   |
| LS-2026-001 | Litigation support | Corporate | N | 2026-02-10 | 2026-03-06 |   |   | 75 | 0 | Export | 75 | 0 | 2026-05-05 | No |   |
| FR-2026-001 | Fraud | Corporate | N | 2026-03-07 | 2026-04-01 |   |   | 233 | 6 | Full | 233 | 0 | 2026-05-31 | No |   |
| PM-2026-001 | Policy misuse | Corporate | N | 2026-04-02 | 2026-04-16 |   |   | 371 | 9 | Triage | 9 | 0 | 2026-06-15 | No |   |
| IR-2026-001 | Intrusion | Corporate | N | 2026-05-08 | 2026-05-21 |   |   | 327 | 8 | Triage | 8 | 0 | 2026-07-20 | No |   |
| IR-2026-002 | Intrusion | Enclave | Y | 2026-05-23 | 2026-07-17 | 2026-05-24 | 2026-05-26 | 1480 | 44 | Full | 1480 | 1326.92 | 2027-01-21 | No |   |

… (14 more rows and more columns in the original file)

**Sheet: Case timing**

| Case timing: how many days back do we need to see? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The test (AAR R4): the first event of a case is still on hand when evidence is preserved, in at least nine of ten cases. Days = evidence preserved minus first activity. |   |   |   |   |   |   |   |   |   |   |   |   |
| Duplicates, false alarms and litigation requests are left out. "Oldest surviving record" means the true start was already lost, so those cases were longer than they look and cannot be counted as covered. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Category | Segment | First activity | How we know | Preserved | Outcome | Days | Real case, known start | Within 90 days | Within 180 days | Result |   |
| EM-2023-001 | Email compromise | Corporate | 2023-11-30 | Oldest surviving record | 2023-12-05 | Substantiated | 5 | Start lost |   |   | First look in the AAR: all 64 dated rows within 90 days | 0.8906 |
| IR-2023-001 | Intrusion | Corporate | 2023-12-20 | Confirmed | 2023-12-20 | No incident | 0 | Left out |   |   | Real cases with a known start | 38 |
| LS-2023-001 | Litigation support | Corporate |   |   | 2023-12-30 | Request completed |   | Left out |   |   | Covered by 90 days | 32 |
| EM-2024-001 | Email compromise | Corporate | 2023-12-10 | Oldest surviving record | 2024-01-08 | Partly substantiated | 29 | Start lost |   |   | Share | 0.8421 |
| IR-2024-001 | Intrusion | Corporate | 2023-11-27 | Oldest surviving record | 2024-01-27 | Substantiated | 61 | Start lost |   |   | Covered by 180 days | 36 |
| EM-2024-002 | Email compromise | Corporate | 2024-01-15 | Confirmed | 2024-02-13 | Substantiated | 29 | Yes | 1 | 1 | Share | 0.9474 |
| IN-2024-001 | Insider - current | Corporate | 2024-02-15 | Confirmed | 2024-02-22 | Substantiated | 7 | Yes | 1 | 1 | Cases nine in ten requires | 35 |
| IR-2024-002 | Malware | Enclave | 2024-03-04 | Confirmed | 2024-03-08 | Substantiated | 4 | Yes | 1 | 1 | Real cases whose start was lost | 12 |
| IN-2024-002 | Insider - leaver | Corporate | 2024-01-17 | Confirmed | 2024-03-19 | Substantiated | 62 | Yes | 1 | 1 |   |   |
| IR-2024-003 | Intrusion | Plant | 2024-03-19 | Confirmed | 2024-03-27 | Substantiated | 8 | Yes | 1 | 1 | Check that also uses the cases whose start was lost (survival estimate): days | Share covered |
| IR-2024-004 | Intrusion | Plant | 2024-03-19 | Confirmed | 2024-03-27 | Duplicate | 8 | Left out |   |   | 0 | 0.02 |
| IR-2024-005 | Intrusion | Corporate | 2024-02-26 | Oldest surviving record | 2024-03-28 | Substantiated | 31 | Start lost |   |   | 1 | 0.08 |
| LS-2024-001 | Litigation support | Corporate |   |   | 2024-04-09 | Request completed |   | Left out |   |   | 2 | 0.12 |
| FR-2024-001 | Fraud | Corporate | 2024-05-13 | Confirmed | 2024-05-14 | Substantiated | 1 | Yes | 1 | 1 | 3 | 0.1619 |
| IR-2024-006 | Intrusion | Corporate | 2024-04-17 | Confirmed | 2024-05-28 | Substantiated | 41 | Yes | 1 | 1 | 4 | 0.2038 |
| LS-2024-002 | Litigation support | Corporate |   |   | 2024-05-31 | Request completed |   | Left out |   |   | 5 | 0.2248 |
| EM-2024-003 | Email compromise | Corporate | 2024-05-18 | Oldest surviving record | 2024-06-01 | Substantiated | 14 | Start lost |   |   | 6 | 0.2463 |
| EM-2024-004 | Email compromise | Corporate | 2024-05-02 | Confirmed | 2024-06-09 | Substantiated | 38 | Yes | 1 | 1 | 7 | 0.2678 |
| IN-2024-003 | Insider - current | Corporate | 2023-11-24 | Confirmed | 2024-06-15 | Partly substantiated | 204 | Yes | 0 | 0 | 8 | 0.29 |
| IR-2024-007 | Intrusion | Corporate | 2024-06-15 | Confirmed | 2024-06-15 | No incident | 0 | Left out |   |   | 9 | 0.3122 |
| IN-2024-004 | Insider - leaver | Corporate | 2024-05-30 | Confirmed | 2024-07-02 | Substantiated | 33 | Yes | 1 | 1 | 11 | 0.3344 |
| IR-2024-008 | Intrusion | Corporate | 2024-06-25 | Confirmed | 2024-07-09 | Substantiated | 14 | Yes | 1 | 1 | 12 | 0.3566 |
| IR-2024-009 | Intrusion | Corporate | 2024-07-21 | Confirmed | 2024-07-23 | Substantiated | 2 | Yes | 1 | 1 | 14 | 0.3788 |
| IR-2024-010 | Malware | Corporate | 2024-08-01 | Confirmed | 2024-08-01 | No incident | 0 | Left out |   |   | 16 | 0.4018 |
| IN-2024-005 | Insider - leaver | Corporate | 2024-05-03 | Confirmed | 2024-08-08 | Substantiated | 97 | Yes | 0 | 1 | 18 | 0.4248 |
| IR-2024-011 | Intrusion | Enclave | 2023-12-31 | Confirmed | 2024-08-23 | Substantiated | 236 | Yes | 0 | 0 | 21 | 0.4478 |
| IN-2024-006 | Insider - leaver | Corporate | 2024-07-19 | Confirmed | 2024-09-12 | Substantiated | 55 | Yes | 1 | 1 | 23 | 0.4708 |
| IR-2024-012 | Intrusion | Corporate | 2024-09-26 | Oldest surviving record | 2024-09-28 | Substantiated | 2 | Start lost |   |   | 26 | 0.4938 |
| IN-2024-007 | Insider - leaver | Corporate | 2024-09-07 | Confirmed | 2024-09-30 | Substantiated | 23 | Yes | 1 | 1 | 29 | 0.5168 |
| EM-2024-005 | Email compromise | Corporate | 2024-10-04 | Confirmed | 2024-10-04 | No incident | 0 | Left out |   |   | 33 | 0.5452 |
| EM-2024-006 | Email compromise | Corporate | 2024-07-30 | Oldest surviving record | 2024-10-29 | Substantiated | 91 | Start lost |   |   | 38 | 0.5737 |
| EM-2024-007 | Email compromise | Corporate | 2024-10-09 | Confirmed | 2024-11-04 | Substantiated | 26 | Yes | 1 | 1 | 41 | 0.6021 |
| IR-2025-001 | Intrusion | Corporate | 2025-01-06 | Oldest surviving record | 2025-02-05 | Substantiated | 30 | Start lost |   |   | 47 | 0.6305 |
| PM-2025-001 | Policy misuse | Corporate | 2025-02-09 | Confirmed | 2025-02-21 | Duplicate | 12 | Left out |   |   | 55 | 0.6589 |
| PM-2025-002 | Policy misuse | Corporate | 2025-02-09 | Confirmed | 2025-02-21 | Substantiated | 12 | Yes | 1 | 1 | 62 | 0.6899 |
| IN-2025-001 | Insider - leaver | Corporate | 2025-01-08 | Confirmed | 2025-02-24 | Substantiated | 47 | Yes | 1 | 1 | 74 | 0.7209 |
| EM-2025-001 | Email compromise | Corporate | 2025-04-07 | Confirmed | 2025-04-07 | No incident | 0 | Left out |   |   | 86 | 0.7519 |
| IN-2025-002 | Insider - leaver | Corporate | 2025-04-13 | Confirmed | 2025-04-24 | Substantiated | 11 | Yes | 1 | 1 | 97 | 0.7933 |
| IN-2025-003 | Insider - leaver | Enclave | 2025-01-12 | Confirmed | 2025-05-10 | Substantiated | 118 | Yes | 0 | 1 | 118 | 0.8346 |
| EM-2025-002 | Email compromise | Corporate | 2025-05-06 | Confirmed | 2025-05-11 | Substantiated | 5 | Yes | 1 | 1 | 158 | 0.876 |
| PM-2025-003 | Policy misuse | Corporate | 2025-05-04 | Confirmed | 2025-05-22 | Substantiated | 18 | Yes | 1 | 1 | 171 | 0.9173 |
| IR-2025-002 | Intrusion | Corporate | 2025-06-12 | Confirmed | 2025-06-12 | No incident | 0 | Left out |   |   | 204 | 0.9587 |
| FR-2025-001 | Fraud | Corporate | 2025-02-28 | Confirmed | 2025-08-05 | Partly substantiated | 158 | Yes | 0 | 1 | 236 | 1 |
| FR-2025-002 | Fraud | Corporate | 2025-03-03 | Confirmed | 2025-08-21 | Substantiated | 171 | Yes | 0 | 1 | Nine in ten is reached at 158 days on known starts and 171 days on this check. 180 days meets both. 90 days meets neither. |   |
| IR-2025-003 | Intrusion | Corporate | 2025-10-06 | Confirmed | 2025-10-07 | Partly substantiated | 1 | Yes | 1 | 1 |   |   |
| IR-2025-004 | Malware | Corporate | 2025-11-22 | Confirmed | 2025-11-22 | No incident | 0 | Left out |   |   |   |   |
| PM-2025-004 | Policy misuse | Corporate | 2025-11-16 | Confirmed | 2025-11-25 | Substantiated | 9 | Yes | 1 | 1 |   |   |
| IN-2025-004 | Insider - leaver | Corporate | 2025-09-23 | Confirmed | 2025-12-06 | Substantiated | 74 | Yes | 1 | 1 |   |   |
| IN-2026-001 | Insider - current | Corporate | 2026-01-27 | Confirmed | 2026-01-29 | Partly substantiated | 2 | Yes | 1 | 1 |   |   |
| IN-2026-002 | Insider - current | Corporate | 2026-01-27 | Confirmed | 2026-01-29 | Duplicate | 2 | Left out |   |   |   |   |
| LS-2026-001 | Litigation support | Corporate |   |   | 2026-02-10 | Request completed |   | Left out |   |   |   |   |
| FR-2026-001 | Fraud | Corporate | 2026-03-06 | Confirmed | 2026-03-07 | Substantiated | 1 | Yes | 1 | 1 |   |   |
| PM-2026-001 | Policy misuse | Corporate | 2026-04-02 | Confirmed | 2026-04-02 | Substantiated | 0 | Yes | 1 | 1 |   |   |
| IR-2026-001 | Intrusion | Corporate | 2026-05-06 | Oldest surviving record | 2026-05-08 | Substantiated | 2 | Start lost |   |   |   |   |
| IR-2026-002 | Intrusion | Enclave | 2026-02-22 | Oldest surviving record | 2026-05-23 | Substantiated | 90 | Start lost |   |   |   |   |
| IN-2026-003 | Insider - leaver | Corporate | 2026-05-16 | Confirmed | 2026-06-01 | Substantiated | 16 | Yes | 1 | 1 |   |   |

… (13 more rows in the original file)

**Sheet: Leavers**

| Leavers: why 90 days, and whether we have the laptops |   |   |   |   |   |
|---|---|---|---|---|---|
| Days are counted from the last working day to the day evidence was preserved. IT-PRO-031 has us wipe a laptop within 5 business days. |   |   |   |   |   |
| Case | Last day | Detected | Preserved | Days | Register note |
| IN-2024-002 | 2024-02-11 | 2024-03-17 | 2024-03-19 | 37 | Laptop wiped and reissued before we were called. |
| IN-2024-004 | 2024-06-08 | 2024-06-30 | 2024-07-02 | 24 | Laptop wiped and reissued before we were called. |
| IN-2024-005 | 2024-05-29 | 2024-08-07 | 2024-08-08 | 71 | Laptop reissued and mailbox already purged. |
| IN-2024-006 | 2024-07-30 | 2024-09-09 | 2024-09-12 | 44 | Found when a supplier mentioned our drawing. Laptop gone. |
| IN-2024-007 | 2024-09-11 | 2024-09-28 | 2024-09-30 | 19 | Laptop reissued; worked from proxy and USB log. |
| IN-2025-001 | 2025-01-24 | 2025-02-22 | 2025-02-24 | 31 | Laptop wiped and reissued before we were called. |
| IN-2025-002 | 2025-04-16 | 2025-04-21 | 2025-04-24 | 8 | Laptop still in the cage, imaged. |
| IN-2025-003 | 2025-02-16 | 2025-05-08 | 2025-05-10 | 83 | Design engineer. Laptop already wiped and reissued; worked from backup, PDM export audit, badge records and a USB drive returned later. |
| IN-2025-004 | 2025-10-09 | 2025-12-03 | 2025-12-06 | 58 | Laptop reissued and mailbox already purged. |
| IN-2026-003 | 2026-05-20 | 2026-05-31 | 2026-06-01 | 12 | Laptop wiped and reissued two days before we were called. |
| Longest wait, days | 83 |   |   |   |   |
| Cases covered by a 60-day hold (of 10) | 8 |   |   |   |   |
| Cases covered by a 90-day hold (of 10) | 10 |   |   |   |   |
| Separations a year | 46 |   |   |   |   |
| Hold, days | 90 |   |   |   |   |
| Laptops on hold at any time | 11.3425 |   |   |   |   |
| Spare laptops, December 1, 2026 | 22 |   |   |   |   |
| New-hire laptops a month | 4 |   |   |   |   |
| Spares left when the hold fills, after 3 months with no returns | 10 |   |   |   |   |
| Cage space, laptops | 60 |   |   |   |   |
| Most laptops in the cage | 33.3425 |   |   |   |   |

**Sheet: Comments**

| Answers to the 22 review comments |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every comment is answered as IS-POL-001, 3.1 requires: accepted, accepted with changes, or declined, with the reason and the requirement that deals with it. |   |   |   |   |   |   |   |
| No. | From | Position | Rev B section | Comment | Answer | Reason | Requirement |
| 1 | Noah Butler | IT Infrastructure Manager | 3.2 | Please drop full images. A triage package is about 2% of the size and answers most questions. I would like the standard to say triage only, for all cases. | Accepted with changes | Triage comes first in every case, as you ask, and it is all we take in corporate and plant intrusion, malware and policy cases. It cannot be all we take everywhere. The DoD clause requires images of all known affected systems after an enclave incident, Buyer B requires them for 180 days, and Buyer … | 014-24, 014-25, 014-26 |
| 2 | Noah Butler | IT Infrastructure Manager | 4.1 | Let us keep everything for 365 days and be done with it. I make that about 46 TB compressed, without packet capture and video. We have 72 TB. If we delete every case that closed more than 12 months ago there is plenty of room. | Declined | Your 46 TB for the logs is right (45.6 on my sums). Three things stop it. The units are supported to 80% full, so we own 57.6 TB, not 72. Case evidence needs two copies on our own units. And a delete-everything-over-12-months rule would destroy all seven items Charles has on hold under LH-25-02. … | 014-63, 014-76 |
| 3 | Noah Butler | IT Infrastructure Manager | 2.1 | The on-call technician needs to be able to isolate a machine at 3 a.m. without asking anyone. | Accepted with changes | The technician isolates on their own authority within 30 minutes. There are two exceptions: plant machines, where the shift lead must be at the machine, and domain controllers, because once one is cut off we may not be able to disable accounts. | 014-05, 014-06, 014-10 |
| 4 | Noah Butler | IT Infrastructure Manager | 4.2 | My team is four people. Email requests for logs get answered in business hours. If you want it faster, tell me which ones and how fast. | Accepted | Once the feeds are on, analysts read the archive themselves and your team gets no email requests for those logs. The one request left for you is the phone call records (LS-31), within 1 business day. What we ask instead is a feed check each business day, and repair within 1 business day. | 014-28, 014-65, 014-66 |
| 5 | Charles Lawrence | General Counsel | 8.1 | Every forensic report should be addressed to me and marked Attorney-Client Privileged. That way none of them can be used against us. | Declined | A privilege label does not make a routine report privileged, and using it on everything weakens the claim where it matters. The facts would be reachable either way, and we owe the Government and customers factual reports. Instead, you may direct a separate analysis for legal advice, in writing, … | 014-48, 014-49 |
| 6 | Charles Lawrence | General Counsel | 8.2 | Nothing goes to the Government or a customer until I have approved it in writing. I need at least three business days to review. | Declined | Three business days is longer than the time we have: 24 hours for Buyer A, 72 for the Department of Defense and Buyer B, weekends included. You will be telephoned within about 2 hours and have 4 hours to comment on each draft. The notice goes on time either way. | 014-11, 014-54, 014-50, 014-51, 014-52 |
| 7 | Charles Lawrence | General Counsel | 3.3 | Opposing counsel in the trade secret case is asking why we only use MD5. Do we have a problem? | Accepted | MD5 still shows that a copy has not changed by accident. Its weakness is that someone can deliberately build two files with the same MD5, so it is open to challenge when used alone. From now on every item gets SHA-256 beside MD5. The 26 items we are keeping get a SHA-256 after their MD5 is matched, … | 014-31, 014-40 |
| 8 | Kimberly Reid | Human Resources Director | 2.1 | HR should sign before anything is collected from an employee's computer. People deserve to know someone has checked that there is a reason. | Accepted with changes | HR approves before anyone looks at content about an employee's conduct, so someone has always checked that there is a reason. HR does not sign before we copy. In August the wait for signatures cost us the records, and copying without looking tells nobody anything about the employee. | 014-12, 014-13 |
| 9 | Kimberly Reid | Human Resources Director | 3.4 | Please keep this. When someone has sent our drawings to their own Gmail we have to be able to get in and look. I would make refusing to hand over the password a disciplinary matter. | Declined | Wisconsin law (Wis. Stat. 995.55) bars an employer from asking for the password to a personal account, and from disciplining someone who refuses. It does let us ask the employee to open the account and show us when we have reasonable cause. The General Counsel decides on that within 2 business … | 014-19, 014-20 |
| 10 | Kimberly Reid | Human Resources Director | 3 | After September I would rather we told the committeeperson before we collect anything at all from a bargaining unit member. | Declined | Article 31.2 lets us copy company equipment without notice, and a day's warning before copying gives time for records to be lost. The notice belongs before the review, and there it is now a firm rule: written, at least 1 working day ahead, with the start time so the Committeeperson can attend. The … | 014-12, 014-14, 014-17 |
| 11 | Russell Hudson | Operations Technology Manager | 3.1 | Nobody pulls the plug on a machine controller. A five-axis mill stopped mid-cut can throw a tool. In 2024 a port scan stopped line 2 for three hours. My shift lead has to be there. | Accepted | Nobody isolates, unplugs, powers off or scans plant equipment until your shift lead is at the machine and has recorded that it is safe. | 014-09, 014-10 |
| 12 | Russell Hudson | Operations Technology Manager | 4.1 | We can copy the CNC histories and the HMI logs by USB every Friday. That is the best we can do without your scripts. | Declined | Weekly is too slow. A controller keeps 1,000 entries and writes about 220 a day, so it holds 4.5 days. The HMI panels hold 6.3. Either would lose records before Friday. The DNC server script already exists, so it will run every night. Your team copies by USB only when a night fails, within 3 days. | 014-67 |
| 13 | Alice Turner | Contracts and Export Compliance Manager | 8.3 | Menekaunee is entitled to images of affected systems within ten business days of asking. Please write that in as a requirement so we are not caught out. | Accepted with changes | The 10 business days are in. But PDM01 holds both customers' drawings on one volume, and Buyer B forbids giving its information to another customer. So an image goes to Buyer A only with Buyer B's written consent, or with Buyer B's information removed. Please ask Elizabeth River for the consent now. | 014-59, 014-58 |
| 14 | Alice Turner | Contracts and Export Compliance Manager | 8.2 | I would start all the reporting clocks when the Incident Team confirms, as now. We do not want to cry wolf with the Navy yards. | Declined | Both contracts run the clock from discovery. SQ-9.3 says later confirmation does not restart it, and it counts a suspicion by our monitoring firm. The first notice can say "suspected" and be withdrawn if it proves to be nothing. | 014-04, 014-50, 014-51, 014-52 |
| 15 | Alice Turner | Contracts and Export Compliance Manager | 7 | Northgate is an approved vendor with a signed NDA, so I have no objection to enclave evidence going to them. | Declined | An NDA does not settle it. Under Options 1 and 2 the evidence goes to commercial cloud, is shared with examiners in Canada and Poland, and suspect files go to public scanners. Drawings in the MSB-H series are ITAR technical data. Northgate works on our site only (Option 3: U.S. citizens, our … | 014-46, 014-47, 014-45 |
| 16 | Bobby Williamson | Service Desk Lead | 3.1 | Pulling the plug is at least easy to remember. If it is going to change, the night person needs one page with the steps in order. | Accepted | The action card is Appendix A: one page, steps in order. It works without the rest of the standard. | 014-03, 014-07, 014-83 |
| 17 | Bobby Williamson | Service Desk Lead | 3.5 | We get asked to take people's own phones. Can we? 133 people have work mail on their own phone. | Accepted | The answer is no, unless the owner consents in writing. That is Article 31.6 for the bargaining unit, and the standard extends it to everyone. Refusing is not a reason for discipline. Work mail is taken from the mail service instead, and the phone management log shows container status. | 014-18 |
| 18 | Bobby Williamson | Service Desk Lead | n/a | We wipe leavers' laptops inside a week because we are told to. Twice this year your team came looking for one afterwards. | Accepted | Laptops and company phones are held 90 days, unwiped. In our ten leaver cases we preserved evidence between 8 and 83 days after the last day, so 90 covers all ten. It ties up about 11 laptops at a time, out of 22 spares. IT-PRO-031 changes to match. | 014-78, 014-79, 014-80, 014-82 |
| 19 | Billy Riley | Facilities and Plant Security Manager | 4.1 | Can the standard require 90 days of camera video? Police and insurers always ask too late. The recorder holds two weeks. | Declined | Ninety days of video is 153 TB. We own 72 TB for everything. Instead, an injury, theft or police report made to you counts as a request, and you export the footage within 2 business days. The recorder holds 14 days, so ask early is the rule that works. | 014-29 |
| 20 | Billy Riley | Facilities and Plant Security Manager | 7.2 | Badge times are right, we sync them. The camera recorder is 7 minutes slow and nobody moves it for daylight saving. | Accepted | Badge times are used as local time. Recorder times are corrected by 7 minutes in winter and 67 minutes in summer, which is 6 h 7 min to UTC all year. The offset is measured again at each export and each month. | 014-43, 014-30, 014-70 |
| 21 | Jessica Wilson | Chief Financial Officer, Policy Review Board chair | 6 | No money for storage in 2027. Please show the board that what you are asking for fits in what we own, with the sums. | Accepted | No storage is bought. The sums are in Storage fit: the plan uses 50.1 TB of the 57.6 TB we can safely fill once the archives are full, and 55.7 TB if 2026 happens again, August included. A monthly report and two pre-agreed steps cover the case where it gets tighter. | 014-71, 014-72 |
| 22 | Jessica Wilson | Chief Financial Officer, Policy Review Board chair | General | Last time we approved a standard we could not follow. How will the board know this one is being kept? | Accepted | Each requirement names who, by when and the record that proves it. The board gets eight measures every quarter, the first on April 27, 2027. Two unannounced night drills a year test the card. What we cannot meet on day one is listed in Appendix F with an owner and a date. | 014-85, 014-84 |

**Sheet: After-action**

| What Rev C does with each recommendation and finding in IR-2026-007 |   |   |   |
|---|---|---|---|
| No. | From the after-action report | What we decided | Requirement |
| R1 | Replace IS-STD-014 | Done: Rev C. | Whole standard |
| R2 | A number that rings, and authority to act | Accepted. | 014-02, 014-03, 014-05, 014-06 |
| R3 | Electronic signature for IS-F-22 | Accepted, and narrowed: one electronic approval by HR before examination. No signature before preservation. | 014-12, 014-13 |
| R4 | First event still on hand in nine of ten cases | Accepted. 180 days covers 36 of the 38 cases with a known start (95%), and 12 months applies where Buyer A requires it. | 014-63 |
| R5 | 90 days on every system | Declined. The first look counted false alarms, duplicates and cases whose start was already lost. On real cases with a known start, 90 days covers 32 of 38 (84%). It also falls short of the 12 months Buyer A requires. | 014-63 |
| R6 | A second hash for every image | Accepted: SHA-256 and MD5, with an acquisition log. | 014-31, 014-32 |
| R7 | Mixed local and UTC times | Accepted: UTC first in every report, with a conversion for each source in Appendix B. | 014-43, 014-30, 014-44, 014-70 |
| R8 | Decide what Northgate may be sent | Decided: nothing is sent. Northgate comes to us. | 014-46, 014-47 |
| F1 | Three signatures held up collection | Closed by the rule that preservation needs no signature. | 014-12 |
| F2 | Laptop powered off, recovery key not saved | Closed by leaving the power alone and recording the key first. 47 of 218 laptops had no saved key on September 30. | 014-07, 014-21, 014-22 |
| F3 | UTC read as local; employee treated as a suspect; no union notice | Closed by three rules. | 014-43, 014-44, 014-17, 014-14 |
| F4 | Packet capture overwritten | Closed: export starts within 12 hours of discovery. | 014-23 |
| F5 | Failed MD5 check with nothing to compare | Closed: two hashes, two copies, an acquisition log and a 6-month re-check. | 014-31, 014-32, 014-36, 014-40, 014-41 |
| F6 | Drive moved with no entry | Closed: the hand-over is recorded before the item leaves the room. | 014-34 |
| F7 | Tool kit passed to a public scanner | Closed: hash look-ups only, and Northgate on site only. | 014-45, 014-46 |
| F8 | Tool kit emailed to the contracting officer | Closed: malicious code goes to the DoD Cyber Crime Center by its own route. | 014-56 |
| F9 | One certificate holder; report number not passed on | Closed: two holders, checked monthly, and the number goes to both customers in 1 business day. | 014-55, 014-53 |
