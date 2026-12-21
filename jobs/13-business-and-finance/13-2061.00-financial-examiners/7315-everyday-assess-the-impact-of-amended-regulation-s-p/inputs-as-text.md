# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Incident\_Log\_2024-2025.xlsx

[Open the file](inputs/Incident_Log_2024-2025.xlsx) · Excel workbook, 8 KB

**Sheet: Log**

| Incident log, 2024 and 2025 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by the Information Security Officer (I. Soto). All entries from January 1, 2024 to December 31, 2025. SMA = separately managed account. TIN = taxpayer identification number. |   |   |   |   |   |   |   |   |   |   |   |
| Ref. | Registrant | Date occurred | Date we became aware | Date confirmed | What happened | Information involved | People whose information was involved | Findings | Client or shareholder notice | Log classification | Closed |
| INC-24-01 | CAM | 2024-03-11 | 2024-03-11 | 2024-03-19 | A client service associate entered her password on a fake sign-in page and approved the prompt. An outside party was signed in to her mailbox for about three hours before Fulton ended the session the same day. | 2023 tax documents and new account forms attached to emails: names, SSNs, account numbers | 212 | Mailbox logs do not show which messages were opened. 18 clients had a message whose read status changed during the session. Nothing found that rules the others in or out. | Letters sent to the 18 clients on 04/26/2024. The other 194 were not told. | Security Incident | 2024-05-10 |
| INC-24-02 | CAM | 2024-07-16 | 2024-07-16 | 2024-07-16 | A quarterly report for one client was emailed to another client with a similar surname. | Name, account number, holdings. No SSN, date of birth or log-in details. | 1 | Recipient, a client since 2009, called us within the hour and confirmed in writing that he deleted it. He had opened the first page. | None. Not considered likely to lead to misuse. No memo on file. | Security Incident | 2024-07-18 |
| INC-24-03 | CAM | 2024-10-29 | 2024-10-30 | 2024-10-30 | A portfolio manager left a laptop in a taxi. Not recovered. | Ledgerline extract with names, SSNs and account numbers of SMA clients | 640 | Full-disk encryption was on and the laptop was powered off. The password was not with it. Fulton sent a remote wipe and revoked its certificates on 10/30. It has not connected since. | None. Data encrypted. No memo on file. | Event, no incident | 2024-11-04 |
| INC-25-01 | CAM and Trust | 2025-02-12 | 2025-02-26 | 2025-03-31 | Intrusion at Canal Print &amp; Mail. Canal found it at 10:20 a.m. on Friday 02/14/2025 and first told us by phone at 4:05 p.m. on Wednesday 02/26/2025. Its final report came on 03/31/2025. | Year-end tax summary mailing file: names, addresses, account numbers, last four digits of SSN | 1406 | 611 SMA clients and 795 Trust shareholders. Canal said on 02/26 that the whole file had been copied. The final report agreed. | Canal mailed letters to all 1,406 on 04/22/2025, on its own letterhead. | Security Incident | 2025-05-02 |
| INC-25-02 | Trust | 2025-06-09 | 2025-06-09 | 2025-06-09 | An analyst sent a Rule 22c-2 data file from a broker-dealer to the wrong contact, at an unrelated fund company. The file was not encrypted. | TINs, account numbers and trades of the broker-dealer’s customers. No names or addresses. | 87 | Read receipt shows the email was opened. Two requests to delete it were not answered. | None. Intermediary data, outside the Policy. The broker-dealer was not told. | Event, no incident | 2025-06-20 |
| INC-25-03 | CAM | 2025-08-21 | 2025-08-21 | N/A | About 3,100 automated sign-in attempts on the client reporting portal overnight, using passwords from an unrelated breach. | None | 0 | Four correct passwords were tried. All four were stopped at the multi-factor step. Logs show no session was opened. Passwords reset. | None. No access. | Event, no incident | 2025-08-22 |
| INC-25-04 | CAM | 2025-09-30 | 2025-10-06 | 2025-10-08 | An operations employee looked up the account of a relative who is an SMA client. He had no business reason. Found in the monthly access log review. | Name, SSN, bank account details, balances | 1 | Employee said he was curious about the balance. Written warning. We did not ask whether he told anyone or made notes. | None. No data left the firm. No memo on file. | Event, no incident | 2025-10-15 |
| INC-25-05 | CAM | 2025-11-20 | 2025-11-24 | 2025-11-24 | A box of paper account applications that had been scanned was put out with the building’s paper recycling instead of going into the shred bins. The carting company had collected it. | Names, SSNs, dates of birth, copies of driver’s licenses | 31 | All 31 are current SMA clients. The box could not be traced. | None. Paper records, not computerized data. | Event, no incident | 2025-12-01 |

## Incident\_Response\_Plan\_v2.1.docx

[Open the file](inputs/Incident_Response_Plan_v2.1.docx) · Word document, 39 KB

Coenties Asset Management LLC and Coenties Funds Trust

| **Document control**   |                                              |
|------------------------|----------------------------------------------|
| Version                | 2.1                                          |
| Effective              | October 3, 2022                              |
| Owner                  | Ingrid Soto, Information Security Officer    |
| Last tabletop exercise | September 17, 2025 (ransomware scenario)     |
| Read with              | Information Security and Privacy Policy v4.2 |

#### 1. Purpose

1.1 This Plan sets out how we detect, respond to and recover from security incidents. State breach-notice statutes are dealt with in counsel’s 50-state chart, which is kept separately.

#### 2. What counts as an incident

2.1 A “Security Incident” is the confirmed unauthorized acquisition of unencrypted computerized data that contains Customer Information, as that term is defined in the Information Security and Privacy Policy.

2.2 Events that do not meet this definition are entered in the log as “Event, no incident” and closed by the ISO.

#### 3. Response team

3.1 The team is the ISO (lead), the Chief Compliance Officer, the Director of Operations and the head of the affected department. Outside counsel and the managed IT provider join as needed.

#### 4. Response steps

4.1 Detect. Alerts come from endpoint and email monitoring, from the managed IT provider’s 24-hour service desk and from staff reports. The ISO opens a log entry on the day an alert is received.

4.2 Assess. The ISO establishes what happened, when it began and whether it is continuing. The ISO records each system involved and each type of Customer Information on it, and estimates the number of people concerned. The assessment worksheet is finished within 5 business days and updated as facts change.

4.3 Contain. The ISO and the managed IT provider isolate affected devices, disable accounts, reset credentials, end active sessions and block hostile addresses. Logs and images are preserved before systems are rebuilt.

4.4 Recover. Systems are restored from tested backups. The ISO confirms that the point of entry has been closed before service resumes. The team holds a lessons-learned meeting within 30 days of closing.

#### 5. Notifying clients and shareholders

5.1 When the ISO has confirmed a Security Incident, the team decides whether to notify. Notice is given if the team finds that the information has been misused or that misuse is likely. If the team makes no such finding, no notice is given and the matter is closed in the log.

5.2 Where it is not possible to tell exactly whose information was taken, notice goes to the people whose information the evidence shows was viewed or copied.

5.3 Notice is sent within 45 days after the Security Incident is confirmed.

5.4 Notice may be delayed for as long as any federal, state or local law enforcement agency asks us to wait.

5.5 The relationship manager chooses how to give notice: by letter, by email or by telephone call. Letters follow Appendix A.

#### 6. Incidents at vendors

6.1 If a vendor reports an incident, the ISO asks for the vendor’s final investigation report. This Plan is activated when that report confirms that our Customer Information was acquired.

6.2 The vendor is responsible for notifying affected people and for the cost.

#### 7. Documentation

7.1 The log records the date, a short description, the number of people concerned and the action taken. Copies of any letters sent are kept in the incident file. No separate memorandum is needed where the team decides not to notify.

#### 8. Testing

8.1 The team holds one tabletop exercise a year. The ISO reports the results to the Management Committee and to the Trust’s Chief Compliance Officer.

#### Appendix A. Form of notice letter

\[CAM letterhead\]

\[Date\]

\[Name and address\]

Dear \[Name\]:

We are writing to tell you about a security incident that may have involved some of your personal information.

What happened. \[Describe the incident in general terms.\]

What information was involved. \[List the types of information, for example name, account number, Social Security number.\]

What we are doing. We have secured the affected system and are working with outside specialists to prevent this from happening again.

What you can do. Please review your account statements carefully and tell us immediately if you see any activity you do not recognize. You may also wish to consider placing a fraud alert on your credit file. Information about identity theft is available from the Federal Trade Commission at www.ftc.gov.

If you have questions, please call our main number, (212) 555-0148, between 9 a.m. and 5 p.m. on business days.

We regret any concern this may cause you.

Sincerely,

\[Relationship manager\]

## Information\_Security\_and\_Privacy\_Policy\_v4.2.docx

[Open the file](inputs/Information_Security_and_Privacy_Policy_v4.2.docx) · Word document, 39 KB

Coenties Asset Management LLC and Coenties Funds Trust

| **Document control** |                                                                                        |
|----------------------|----------------------------------------------------------------------------------------|
| Version              | 4.2                                                                                    |
| Effective            | July 1, 2023                                                                           |
| Owner                | Ingrid Soto, Information Security Officer                                              |
| Approved             | CAM Management Committee, June 14, 2023; Board of Trustees of the Trust, June 21, 2023 |
| Annual reviews since | June 2024: no change. June 2025: no change.                                            |
| Read with            | Incident Response Plan v2.1                                                            |

#### 1. Purpose and scope

1.1 This Policy sets out how CAM and the Trust protect customer records and information, as required by Rule 30 of Regulation S-P (17 CFR 248.30). It is one joint policy. References to “we” mean both.

1.2 “Customer Information” means nonpublic personal information, in any form, about (a) a natural person who is or was a separately managed account client of CAM, or (b) a natural person who is a shareholder of record of the Trust.

1.3 Shareholder data that we receive from broker-dealers, banks and retirement plan recordkeepers under Rule 22c-2 agreements belongs to the intermediary. It is not Customer Information and this Policy does not apply to it.

1.4 Employee and applicant data is covered by the Employee Handbook, not by this Policy.

#### 2. Responsibilities

2.1 The Information Security Officer (ISO) runs the program, keeps a risk register and reports to the CAM Management Committee each quarter.

2.2 The Chief Compliance Officer tests this Policy each year as part of the reviews under Advisers Act Rule 206(4)-7 and Investment Company Act Rule 38a-1.

2.3 Every employee completes security training on hire and each year, and certifies to this Policy each January.

#### 3. Safeguards

3.1 Administrative. Access to Customer Information is given by role and approved by the department head. Access rights are recertified every six months. Access ends on the day employment ends. The ISO carries out a written risk assessment each year covering foreseeable internal and external threats, and the program is adjusted to the results.

3.2 Technical. Multi-factor authentication is required for email, remote access and every system that holds Customer Information. Laptops and portable media use full-disk encryption. Customer Information sent outside the firm by email must be encrypted. Endpoint detection, email filtering and log monitoring run at all times. Systems are patched within 30 days of release, and critical patches within 7.

3.3 Physical. The suite is locked and badge-controlled at all times. Visitors are escorted. Client files are kept in locked cabinets. The server closet is restricted to the ISO and the managed IT provider.

3.4 An outside firm carries out a penetration test once a year. Findings rated high are fixed within 60 days.

#### 4. Disposal

4.1 This section applies to consumer reports, and to information derived from consumer reports, that we hold for a business purpose. We obtain these mainly when verifying the identity of new separately managed account clients.

4.2 Paper covered by this section goes into the locked shred bins and is destroyed by our shredding contractor, which supplies a certificate of destruction for each pickup.

4.3 Computers and media that have held information covered by this section are wiped to the ISO’s standard, or physically destroyed, before they leave our control. The ISO keeps the certificate.

4.4 All other paper records are discarded when their retention period ends. Department heads choose the method.

#### 5. Vendors

5.1 Before we sign with a vendor that will hold Customer Information and whose expected annual fees are \$50,000 or more, the ISO completes a security due diligence questionnaire and reviews the vendor’s latest SOC 2 report or equivalent.

5.2 Vendors with expected annual fees under \$50,000 are approved by the department head on business grounds.

5.3 Vendor contracts must include a confidentiality clause. Other security terms are negotiated case by case.

5.4 Once a vendor is approved, its security is reviewed again only if the services change materially or the ISO asks for a review.

#### 6. Privacy notices and information sharing

6.1 Each new client and shareholder of record receives the privacy notice no later than when the relationship begins.

6.2 Each January we mail the current privacy notice to every separately managed account client and every Trust shareholder of record.

6.3 We do not sell nonpublic personal information. We disclose it to nonaffiliated third parties only as permitted by §§ 248.13, 248.14 and 248.15 of Regulation S-P: to service providers, to process and service accounts, and as the law requires. No opt-out right is therefore offered. CAM and the Trust have no affiliates that use this information for marketing.

#### 7. Incidents

7.1 Anyone who suspects that Customer Information has been lost, stolen or seen by someone who should not have it must tell the ISO at once. The ISO handles the matter under the Incident Response Plan.

#### 8. Records

8.1 The ISO keeps the incident log and incident files for three years after an incident is closed. They are then destroyed.

8.2 The current versions of this Policy and the Incident Response Plan are kept on the Compliance shared drive. When a new version is adopted it replaces the old one, and the old one is deleted.

8.3 Vendor due diligence files and contracts are kept for the life of the contract and one year after it ends.

## Reg\_S-P\_Amended\_Text\_Tilden\_Crewe\_2026-03-27.pdf

[Open the file](inputs/Reg_S-P_Amended_Text_Tilden_Crewe_2026-03-27.pdf) · PDF, 14 KB

```
--- page 1 of 5 ---
Tilden & Crewe LLP  |  Regulation S-P client reference copy  |  Matter 20417-006
Page 1
TILDEN & CREWE LLP
Investment Management Group, New York
Regulation S-P as amended: client reference copy
Prepared for Coenties Asset Management LLC and Coenties Funds Trust
Shirley Warren, Partner
March 27, 2026
Carol asked for the operative text in one place. Part A sets out the paragraphs of 17 CFR Part 248 that were
added or changed by the 2024 amendments (Release Nos. 34-100155; IA-6604; IC-35193; 89 FR 47688,
June 3, 2024) and that bear on an investment adviser or a registered fund. Three asterisks mark text left out
because it applies only to other kinds of institution or is unchanged. In paragraph (d) we have left off the
paragraph numbers. Part B is a short set of notes on dates, records and the adopting release. We have not
reviewed your policies, contracts or incident history, and nothing here is a view on them.
Part A. Rule text
§ 248.5 Annual privacy notice to customers required.
* * *
(e) Exception to annual privacy notice requirement—(1) When exception available. You are not required to
deliver an annual privacy notice if you:
(i) Provide nonpublic personal information to nonaffiliated third parties only in accordance with §
248.13, § 248.14, or § 248.15 and any other exceptions adopted by the Commission pursuant to section
504(b) of the GLBA; and
(ii) Have not changed your policies and practices with regard to disclosing nonpublic personal
information from the policies and practices that were disclosed to the customer under § 248.6(a)(2)
through (5) and (9) in the most recent privacy notice provided pursuant to this part.
* * *
§ 248.30 Procedures to safeguard customer information, including response programs for
unauthorized access to customer information and customer notice; disposal of customer information
and consumer information.
(a) Policies and procedures to safeguard customer information—(1) General requirements. Every covered
institution must develop, implement, and maintain written policies and procedures that address
administrative, technical, and physical safeguards for the protection of customer information.
(2) Objectives. These written policies and procedures must be reasonably designed to:
(i) Ensure the security and confidentiality of customer information;
(ii) Protect against any anticipated threats or hazards to the security or integrity of customer
information; and
(iii) Protect against unauthorized access to or use of customer information that could result in substantial
harm or inconvenience to any customer.

--- page 2 of 5 ---
Tilden & Crewe LLP  |  Regulation S-P client reference copy  |  Matter 20417-006
Page 2
(3) Response programs for unauthorized access to or use of customer information. Written policies and
procedures in paragraph (a)(1) of this section must include a program reasonably designed to detect, respond
to, and recover from unauthorized access to or use of customer information, including customer notification
procedures. This response program must include procedures for the covered institution to:
(i) Assess the nature and scope of any incident involving unauthorized access to or use of customer
information and identify the customer information systems and types of customer information that may
have been accessed or used without authorization;
(ii) Take appropriate steps to contain and control the incident to prevent further unauthorized access to
or use of customer information; and
(iii) Notify each affected individual whose sensitive customer information was, or is reasonably likely to
have been, accessed or used without authorization in accordance with paragraph (a)(4) of this section
unless the covered institution determines, after a reasonable investigation of the facts and circumstances
of the incident of unauthorized access to or use of sensitive customer information, that the sensitive
customer information has not been, and is not reasonably likely to be, used in a manner that would result
in substantial harm or inconvenience.
(4) Notifying affected individuals of unauthorized access or use—(i) Notification obligation. Unless a
covered institution has determined, after a reasonable investigation of the facts and circumstances of the
incident of unauthorized access to or use of sensitive customer information, that sensitive customer
information has not been, and is not reasonably likely to be, used in a manner that would result in substantial
harm or inconvenience, the covered institution must provide a clear and conspicuous notice, or ensure that
such notice is provided, to each affected individual whose sensitive customer information was, or is
reasonably likely to have been, accessed or used without authorization. The notice must be transmitted by a
means designed to ensure that each affected individual can reasonably be expected to receive actual notice in
writing.
(ii) Affected individuals. If an incident of unauthorized access to or use of customer information has
occurred or is reasonably likely to have occurred, but the covered institution is unable to identify which
specific individuals’ sensitive customer information has been accessed or used without authorization,
the covered institution must provide notice to all individuals whose sensitive customer information
resides in the customer information system that was, or was reasonably likely to have been, accessed or
used without authorization. Notwithstanding the foregoing, if the covered institution reasonably
determines that a specific individual’s sensitive customer information that resides in the customer
information system was not accessed or used without authorization, the covered institution is not
required to provide notice to that individual under this paragraph.
(iii) Timing. A covered institution must provide the notice as soon as practicable, but not later than 30
days, after becoming aware that unauthorized access to or use of customer information has occurred or
is reasonably likely to have occurred unless the United States Attorney General determines that the
notice required under this rule poses a substantial risk to national security or public safety, and notifies
the Commission of such determination in writing, in which case the covered institution may delay
providing such notice for a time period specified by the Attorney General, up to 30 days following the
date when such notice was otherwise required to be provided. * * * [further delay periods, each also
resting on a written Attorney General determination]
(iv) Notice contents. The notice must:
(A) Describe in general terms the incident and the type of sensitive customer information that was
or is reasonably believed to have been accessed or used without authorization;

--- page 3 of 5 ---
Tilden & Crewe LLP  |  Regulation S-P client reference copy  |  Matter 20417-006
Page 3
(B) Include, if the information is reasonably possible to determine at the time the notice is provided,
any of the following: the date of the incident, the estimated date of the incident, or the date range
within which the incident occurred;
(C) Include contact information sufficient to permit an affected individual to contact the covered
institution to inquire about the incident, including the following: a telephone number (which should
be a toll-free number if available), an email address or equivalent method or means, a postal
address, and the name of a specific office to contact for further information and assistance;
(D) If the individual has an account with the covered institution, recommend that the customer
review account statements and immediately report any suspicious activity to the covered institution;
(E) Explain what a fraud alert is and how an individual may place a fraud alert in the individual’s
credit reports to put the individual’s creditors on notice that the individual may be a victim of fraud,
including identity theft;
(F) Recommend that the individual periodically obtain credit reports from each nationwide credit
reporting company and that the individual have information relating to fraudulent transactions
deleted;
(G) Explain how the individual may obtain a credit report free of charge; and
(H) Include information about the availability of online guidance from the Federal Trade
Commission and usa.gov regarding steps an individual can take to protect against identity theft, a
statement encouraging the individual to report any incidents of identity theft to the Federal Trade
Commission, and include the Federal Trade Commission’s website address where individuals may
obtain government information about identity theft and report suspected incidents of identity theft.
(5) Service providers—(i) A covered institution’s response program prepared in accordance with paragraph
(a)(3) of this section must include the establishment, maintenance, and enforcement of written policies and
procedures reasonably designed to require oversight, including through due diligence and monitoring, of
service providers, including to ensure that the covered institution notifies affected individuals as set forth in
paragraph (a)(4) of this section. The policies and procedures must be reasonably designed to ensure service
providers take appropriate measures to:
(A) Protect against unauthorized access to or use of customer information; and
(B) Provide notification to the covered institution as soon as possible, but no later than 72 hours
after becoming aware that a breach in security has occurred resulting in unauthorized access to a
customer information system maintained by the service provider. Upon receipt of such notification,
the covered institution must initiate its incident response program adopted pursuant to paragraph
(a)(3) of this section.
(ii) As part of its incident response program, a covered institution may enter into a written agreement
with its service provider to notify affected individuals on the covered institution’s behalf in accordance
with paragraph (a)(4) of this section.
(iii) Notwithstanding a covered institution’s use of a service provider in accordance with paragraphs
(a)(5)(i) and (ii) of this section, the obligation to ensure that affected individuals are notified in
accordance with paragraph (a)(4) of this section rests with the covered institution.
(b) Disposal of consumer information and customer information—(1) Standard. Every covered institution,
other than notice-registered broker-dealers, that maintains or otherwise possesses customer information or
consumer information for a business purpose must properly dispose of the information by taking reasonable

--- page 4 of 5 ---
Tilden & Crewe LLP  |  Regulation S-P client reference copy  |  Matter 20417-006
Page 4
measures to protect against unauthorized access to or use of the information in connection with its disposal.
(2) Written policies, procedures, and records. Every covered institution, other than notice-registered
broker-dealers, must adopt and implement written policies and procedures under which the covered
institution properly disposes of customer information and consumer information in accordance with
paragraph (b)(1) of this section.
* * *
(d) Definitions. As used in this section, unless the context otherwise requires:
Consumer information means any record about an individual, whether in paper, electronic or other form,
that is a consumer report or is derived from a consumer report, or a compilation of such records, that a
covered institution maintains or otherwise possesses for a business purpose * * *.
Covered institution means any broker or dealer, any investment company, and any investment adviser or
transfer agent registered with the Commission or another appropriate regulatory agency * * *.
Customer information means, for any covered institution other than a transfer agent, any record
containing nonpublic personal information as defined in § 248.3(t) about a customer of a financial
institution, whether in paper, electronic or other form, that is in the possession of a covered institution or
that is handled or maintained by the covered institution or on its behalf regardless of whether such
information pertains to: (A) individuals with whom the covered institution has a customer relationship;
or (B) the customers of other financial institutions where such information has been provided to the
covered institution. * * *
Customer information systems means the information resources owned or used by a covered institution,
including physical or virtual infrastructure controlled by such information resources, or components
thereof, organized for the collection, processing, maintenance, use, sharing, dissemination, or
disposition of customer information to maintain or support the covered institution’s operations.
Disposal means: (i) the discarding or abandonment of consumer information or customer information;
or (ii) the sale, donation, or transfer of any medium, including computer equipment, on which consumer
information or customer information is stored.
Sensitive customer information means any component of customer information alone or in conjunction
with any other information, the compromise of which could create a reasonably likely risk of substantial
harm or inconvenience to an individual identified with the information. Examples include: (A) customer
information uniquely identified with an individual that has a reasonably likely use as a means of
authenticating the individual’s identity, including a Social Security number, official State- or
government-issued driver’s license or identification number, alien registration number, government
passport number, employer or taxpayer identification number; a biometric record; a unique electronic
identification number, address, or routing code; or telecommunication identifying information or access
device; or (B) customer information identifying an individual or the individual’s account, including the
individual’s account number, name or online user name, in combination with authenticating information
such as information described in (A), or in combination with similar information that could be used to
gain access to the customer’s account such as an access code, a credit card expiration date, a partial
Social Security number, a security code, a security question and answer identified with the individual or
the individual’s account, or the individual’s date of birth, place of birth, or mother’s maiden name.
Service provider means any person or entity that receives, maintains, processes, or otherwise is
permitted access to customer information through its provision of services directly to a covered
institution.

--- page 5 of 5 ---
Tilden & Crewe LLP  |  Regulation S-P client reference copy  |  Matter 20417-006
Page 5
Part B. Notes
1. Compliance dates. Larger entities had to comply by December 3, 2025. All others must comply by June
3, 2026. A fund is a larger entity if it, together with other investment companies in the same group of related
investment companies, had net assets of $1 billion or more as of the end of the most recent fiscal year. A
registered investment adviser is a larger entity if it has $1.5 billion or more in assets under management.
Each registrant is tested on its own measure.
2. Records. The amendments added matching recordkeeping provisions for each type of registrant. For an
adviser they are in Rule 204-2 under the Advisers Act, and for a registered fund in Rules 31a-1 and 31a-2
under the Investment Company Act. The records are the same for both:
• the written safeguarding policies and procedures, including the response program;
• written documentation of any detected unauthorized access to or use of customer information, and of
the response and recovery;
• written documentation of any investigation and determination about whether notice is required,
including the basis for it, any Attorney General documentation, and a copy of any notice sent;
• the written service provider oversight policies, and any contract or agreement entered into under
paragraph (a)(5); and
• the written disposal policies and procedures.
Registrant
Policies and procedures
Other records
Registered investment
company
Copy of those in effect, or in effect at any
time in the past six years, in an easily
accessible place
Six years, the first two in an easily
accessible place
Registered investment
adviser
Five years, the first two in an appropriate
office of the adviser
Five years, the first two in an
appropriate office of the adviser
3. Service provider contracts. The proposal would have required a written contract with each service
provider. The Commission dropped that in the final rule. What is tested is whether the institution’s own
policies are reasonably designed to ensure the provider protects the information and gives notice in time. A
contract term is the most common way to show it, but not the only one.
4. Encryption. The adopting release says an institution may take account of encryption, and whether the key
was also exposed, when it decides whether compromised information is sensitive customer information or is
reasonably likely to be used in a harmful way. There is no automatic safe harbor for encrypted data.
5. Paragraph (a)(4) and shared incidents. Where one incident touches two covered institutions, both have
the duty, but the affected individual needs only one notice. The words “or ensure that such notice is
provided” allow the two to agree who sends it.
S.W.
```

## Registrant\_Profile\_2025-12-31.pdf

[Open the file](inputs/Registrant_Profile_2025-12-31.pdf) · PDF, 3 KB

```
Coenties Asset Management LLC   Internal use   Maintained by Compliance
Coenties complex: registrant profile
Compliance Department. Data as of December 31, 2025 unless stated. Updated February 18, 2026 for the Form ADV
annual amendment.
Registrants
Registrant
Registration
Measure
Amount
Coenties Asset Management LLC
(“CAM” or the “Adviser”)
Investment adviser, Advisers
Act
Regulatory assets under
management, 12/31/2025
$1,312.5 million
Coenties Funds Trust (the “Trust”)
Open-end investment
company, three series
Combined net assets, fiscal
year end 10/31/2025
$696.1 million
The Trust has no other related investment companies. CAM is not registered as a broker-dealer. Fund shares are
distributed by an unaffiliated distributor.
Trust net assets by series, 10/31/2025
Series
Net assets ($ millions)
Coenties Value Fund
412.6
Coenties Small Company Fund
187.3
Coenties Income Fund
96.2
Total
696.1
CAM assets under management, 12/31/2025
Category
Amount ($ millions)
Coenties Funds Trust (three series)
704.8
Separately managed accounts
607.7
Total
1,312.5
People and accounts
Item
Count
CAM employees
23
Natural-person separately managed account clients
743
Natural-person Trust shareholders of record (held at the transfer agent)
2,918
Intermediaries supplying shareholder data under Rule 22c-2 agreements
14
Annual privacy notice mailing, January 2026
Item
Detail
Recipients
743 separately managed account clients and 2,918 Trust shareholders: 3,661 pieces
Cost
$1.48 per piece, all in: $5,418.28 (Canal Print & Mail invoice 26-0117)
Notice version
Rev. January 2021. Information-sharing practices have not changed since that version.
```

## Vendor\_Contract\_Excerpts\_2026-04-08.docx

[Open the file](inputs/Vendor_Contract_Excerpts_2026-04-08.docx) · Word document, 39 KB

Security and confidentiality terms. Pulled from the signed agreements by Terry Li, Director of Operations, on April 8, 2026. Numbers match the vendor register. I have copied every clause in each agreement that deals with data security, confidentiality or incident notice. Where I say there is no incident clause, I read the whole agreement to check. Vendors that hold nothing about our clients or shareholders are listed at the end.

#### V-01 Northgate Fund Services LLC

*Transfer Agency and Shareholder Services Agreement dated September 1, 2019, as amended by Amendment No. 3 dated October 14, 2025*

> 11.2 Northgate shall maintain administrative, technical and physical safeguards reasonably designed to protect Shareholder Information against unauthorized access or use.
>
> 11.4 Northgate shall notify the Trust as soon as possible, and in any event within forty-eight (48) hours, after becoming aware of a breach in security resulting in unauthorized access to any system on which Shareholder Information is maintained.
>
> 11.5 At the Trust’s written request, Northgate shall prepare and mail notices to affected shareholders on the Trust’s behalf, in a form approved by the Trust.

#### V-03 Ledgerline Portfolio Systems, Inc.

*Master Subscription Agreement dated March 2, 2020*

> 9.1 Ledgerline will maintain a written information security program that meets or exceeds industry standards and will obtain a SOC 2 Type II report each year.
>
> 9.2 Ledgerline will notify Customer within seventy-two (72) hours after Ledgerline has completed its investigation and confirmed that a Security Incident resulted in the disclosure of Customer Data.

#### V-04 Brightwater CRM

*Online Terms of Service, version of August 2024 (accepted by click-through)*

> 14.1 We use reasonable technical and organizational measures to protect Your Content.
>
> 14.3 If we confirm a breach affecting Your Content, we will let you know without undue delay using the email address on your account.

#### V-05 Fulton Managed IT, Inc.

*Managed Services Agreement dated April 1, 2022*

> 7.1 Provider shall maintain safeguards for Client Data no less protective than those set out in Schedule C (Security Standards), and shall bind its subcontractors to the same terms.
>
> 7.3 Provider shall notify Client within twenty-four (24) hours after becoming aware of any actual or reasonably suspected unauthorized access to Client’s systems or Client Data, including at any subcontractor of Provider.

#### V-06 Five Borough Shred Co.

*Service order dated May 11, 2018, renews yearly*

> 4\. Contractor shall keep all materials confidential and shall destroy them within five (5) business days after pickup. Contractor shall issue a certificate of destruction.
>
> \[No incident clause.\]

#### V-07 Canal Print & Mail Corp.

*General Terms for Print and Mail Work dated June 7, 2021*

> 6(a) Canal shall hold Customer’s mailing files in confidence, use them only for the work ordered and delete them within sixty (60) days after the job is complete.
>
> 6(b) Canal shall notify Customer within five (5) business days after discovering any unauthorized access to Customer’s mailing files.

#### V-08 SignHarbor, Inc.

*Business Plan Agreement dated January 20, 2023, Data Protection Addendum*

> 3.1 SignHarbor shall implement and maintain the safeguards described in Annex 2.
>
> 5.1 SignHarbor shall notify Customer without undue delay, and no later than 72 hours, after becoming aware of a Security Breach. “Security Breach” means any unauthorized access to Customer Content on systems maintained by SignHarbor.

#### V-09 Dunmore Kessler LLP

*Engagement letter for the audit of the Trust, fiscal year ending October 31, 2026, dated February 9, 2026*

> Page 4. The firm will keep client information confidential in accordance with professional standards and will retain its workpapers for seven years.
>
> \[No incident clause.\]

#### V-12 Tradewatch Analytics LLC

*Subscription Agreement dated November 15, 2022*

> 8(a) Tradewatch shall protect Subscriber Data using commercially reasonable safeguards, including encryption in transit and at rest.
>
> 8(c) Tradewatch shall notify Subscriber of any unauthorized access to Subscriber Data within two (2) business days after discovery.

#### Not excerpted

V-02 Pelham Custody Bank, V-10 Quotewire Terminal Services, V-11 BallotPoint Proxy Services and V-13 PaySutton HR: see the register for what they hold. V-14 Stonecrop Backup: our data is on their systems but we have no agreement with them. Their contract is with Fulton.

## Vendor\_Register\_2026-04.xlsx

[Open the file](inputs/Vendor_Register_2026-04.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| Vendor register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Coenties Asset Management LLC and Coenties Funds Trust. Maintained by Operations (T. Li). As of April 8, 2026. SMA = separately managed account. |   |   |   |   |   |   |   |   |   |   |
| No. | Vendor | Engaged by | Service | What they hold or can see | Annual fee 2025 | Contract date | Next renewal | Security due diligence completed | Last security review since onboarding | Notes |
| V-01 | Northgate Fund Services LLC | Trust | Transfer agent and shareholder servicing | Names, addresses, SSNs, account and bank details of all shareholders of record | 214600 | 2019-09-01 | 2026-09-01 | 2019-07-22 | None | SEC-registered transfer agent. Amendment No. 3 signed 10/14/2025. |
| V-02 | Pelham Custody Bank | Trust | Custody of fund portfolio securities and cash | Fund holdings and cash only. No shareholder data. | 88300 | 2015-11-02 | Evergreen | N/A | N/A | SMA clients appoint their own custodians and contract with them directly. |
| V-03 | Ledgerline Portfolio Systems, Inc. | CAM | Portfolio accounting and client reporting (hosted) | Names, addresses, SSNs, account numbers and holdings of all SMA clients | 96000 | 2020-03-02 | 2027-03-02 | 2020-02-10 | None | SOC 2 report available on request. |
| V-04 | Brightwater CRM | CAM | Client relationship management (hosted) | SMA client names, contact details, dates of birth, account numbers, meeting notes | 31200 | 2021-05-03 | Monthly | None on file | None | Client Service owns. Terms updated by vendor August 2024. |
| V-05 | Fulton Managed IT, Inc. | CAM | Managed IT, help desk, email administration, server room | Administrator access to all CAM systems | 142800 | 2022-04-01 | 2027-04-01 | 2022-03-08 | None | Uses Stonecrop (V-14) for backup. |
| V-06 | Five Borough Shred Co. | CAM | Paper shredding, weekly pickup | Contents of the locked shred bins, including client paper | 6480 | 2018-05-11 | 2026-05-11 | None on file | None | Certificates of destruction filed by Office Services. |
| V-07 | Canal Print &amp; Mail Corp. | CAM and Trust | Printing and mailing of statements, tax summaries and notices | Mailing files: names, addresses, account numbers, last four digits of SSN on tax summaries | 44000 | 2021-06-07 | Per work order | None on file | None | See incident INC-25-01. |
| V-08 | SignHarbor, Inc. | CAM | Electronic signature of account documents | New account forms with SSN, date of birth and bank details | 18900 | 2023-01-20 | 2027-01-20 | None on file | None | Renewed 01/2026 on the same terms. |
| V-09 | Dunmore Kessler LLP | Trust | Independent registered public accounting firm for the Trust | Samples of shareholder account records (name, address, account number, balance, activity) for audit testing | 128000 | 2026-02-09 | Yearly | 2018-10-15 | None | New engagement letter each year. |
| V-10 | Quotewire Terminal Services | CAM | Market data terminals | Nothing about clients or shareholders | 163500 | 2016-08-01 | 2026-08-01 | N/A | N/A |   |
| V-11 | BallotPoint Proxy Services | Trust | Proxy voting for fund portfolio companies | Fund holdings and ballots only. No shareholder data. | 22750 | 2019-01-14 | 2027-01-14 | N/A | N/A | CAM does not vote proxies for SMA clients. |
| V-12 | Tradewatch Analytics LLC | Trust | Short-term trading surveillance of omnibus accounts | Underlying shareholder TINs, account numbers and trades supplied by intermediaries under Rule 22c-2 agreements | 38500 | 2022-11-15 | 2026-11-15 | None on file | None | Intermediary data only. No shareholders of record. |
| V-13 | PaySutton HR | CAM | Payroll and benefits | CAM employee data only | 27900 | 2020-01-06 | 2027-01-06 | N/A | N/A | Employee data is under the Employee Handbook. |
| V-14 | Stonecrop Backup | Fulton (V-05) | Offsite backup of CAM servers | Encrypted copies of all CAM server data | In Fulton fee | Fulton subcontract | N/A | N/A | N/A | No agreement with CAM or the Trust. Listed for completeness. |
