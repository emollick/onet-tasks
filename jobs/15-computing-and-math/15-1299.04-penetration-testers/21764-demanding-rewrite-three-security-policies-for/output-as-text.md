# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IS-04\_Access\_and\_Authentication\_Policy\_v4.0.docx

[Open the file](output/IS-04_Access_and_Authentication_Policy_v4.0.docx) · Word document, 43 KB

| **Number**      | IS-04                                   |
|-----------------|-----------------------------------------|
| **Version**     | 4.0                                     |
| **Approved by** | Scott Lawrence, Chief Operating Officer |
| **Owner**       | Director of Information Security        |
| **Effective**   | September 1, 2026                       |
| **Next review** | August 2027                             |

#### 1. Purpose

This policy sets out how people, suppliers and systems are given access to Linnton Fare Systems computers and data, and how they prove who they are when they sign in.

#### 2. Scope

**2.1** This policy applies to all employees, contractors, board members and suppliers who sign in to a Linnton system, and to agency staff who sign in to the Agency Portal.

**2.2** It covers the corporate network, the hosted fare platform, the payment environment, the Agency Portal, the Depot Console and the equipment Linnton services at agency depots.

**2.3** In this policy, "payment environment" means the systems that store, process or pass on card data, and "agency" means a transit, ferry or parking customer of Linnton.

**2.4** "Agency data" means rider account, trip and payment records, and any other record about a person, received from or on behalf of an agency.

**2.5** "Administrator" means any person, employee or not, with administrative rights over a directory, server, network device, validator, pay station or depot controller. Field technicians are administrators.

**2.6** "Security key" means a small physical device, unlocked with a PIN, that works only with the genuine Linnton sign-in screen and only for the person holding it. A sign-in made with one cannot be approved from elsewhere or relayed by an impostor.

#### 3. Responsibilities

| **Role**                         | **Responsible for**                                                                |
|----------------------------------|------------------------------------------------------------------------------------|
| Director of Information Security | This policy, the exceptions register, and advice on how to meet it                 |
| Infrastructure Manager           | Directory, sign-in services, Help Desk, emergency accounts and account changes     |
| Platform Engineering Lead        | Accounts on the hosted fare platform, Agency Portal and payment environment        |
| Field Services Manager           | Technician accounts, service laptops and depot equipment credentials               |
| HR Director                      | Telling the Help Desk about joiners, movers and leavers; the contractor list       |
| Department managers              | Approving access for their staff and contractors and confirming it is still needed |
| System owners                    | The service accounts their systems use                                             |

#### 4. Signing in

**4.1** Each person, including contractor and supplier staff, shall sign in with their own account and shall not share it. The only credentials more than one person may hold are the emergency accounts in 4.7 and the depot credentials in 5.3.

**4.2** Passwords shall be at least 12 characters long and contain at least one letter and one number. The Infrastructure Manager, and the Platform Engineering Lead for the Agency Portal, shall set sign-in services to refuse any password that is on a list of common or stolen passwords or is built from the company name, a product name, a season, a month or a year. Every password set before September 1, 2026 shall be changed once, by September 30, 2026, to one that meets this clause.

**4.3** An employee or contractor who can see agency data shall change their password at least every 90 days, until every agency whose data they can see has accepted another control in writing. Anyone who signs in with a password alone shall also change it at least every 90 days. No one else shall be required to change a password on a schedule. Anyone who is told that their password may be known to someone else shall change it the same day. The Director of Information Security shall keep the list of who can see agency data and which agencies have accepted.

**4.4** A new password shall not be the same as any of the last four.

**4.5** An account shall lock after 10 failed sign-in attempts and stay locked for at least 30 minutes, or until the Help Desk has confirmed the person under 4.9. The Infrastructure Manager and the Platform Engineering Lead shall apply this to every account a person uses.

**4.6** Every person shall use a second factor each time they sign in to the corporate network, remote access, email, the hosted fare platform or the payment environment, wherever they are. No person is exempt. Text messages and phone calls shall not be used as a second factor. An app approval shall be accepted only when the person has typed in the number shown on their own sign-in screen. Clause 4.15 covers agency staff.

**4.7** The Infrastructure Manager shall keep two emergency administrator accounts for use when normal sign-in is down. Each shall need its own security key, set up to work when the sign-on service is not available. The Infrastructure Manager shall keep the password and key for one account sealed in a company safe, and the General Counsel shall keep the other sealed in a different safe. No other copy shall be kept.

**4.8** The Infrastructure Manager shall set every computer to lock after 15 minutes without activity, in a way the user cannot turn off. Users shall lock their computer whenever they leave it.

**4.9** Before resetting a password or a second factor, the Help Desk shall end the call and call the person back on a number already on file or on their company-issued device. To reset a second factor, or anything on an administrator's account, the Help Desk shall also call the person's manager, on a number already on file, and get confirmation. For agency staff, the Help Desk shall call the agency's named contact instead. Facts a caller can recite, such as a name, employee number or date of birth, shall not be accepted as proof. Anyone who cannot be reached this way shall be reset only in person, against a photo badge.

**4.10** No one shall send a password by email or chat, or keep it in a notebook, file or note. Passwords a team has to hold shall be kept only in the company password vault, except those sealed under 4.7.

**4.11** Administrators shall sign in with a security key every time, on their everyday account as well as their administrator account. No code or app approval shall be accepted in its place.

**4.12** Linnton shall supply each administrator with a security key and a spare. The Field Services Manager shall train each technician on the key in paid time before it is required. No technician shall be required to use a personal phone or computer to sign in, or to give a fingerprint, face scan, voice print or other body measurement.

**4.13** For field technicians, 4.2, 4.6 and 4.11 start on September 30, 2026. Until then technicians shall sign in as they did on August 31, 2026 and change their passwords at least every 90 days.

**4.14** The Infrastructure Manager shall have an alert sent to the Director of Information Security each time an emergency account is used. Within one business day of any use, the Infrastructure Manager shall record who used the account and why, change its password and reseal it. The Infrastructure Manager shall also test both accounts and change both passwords at least every 90 days.

**4.15** From November 4, 2026, agency staff shall use a second factor each time they sign in to the Agency Portal. Until then they may sign in with a password alone.

#### 5. Service accounts and equipment credentials

**5.1** A service account is an account used by a program, not a person. If the system supports it, the system owner shall use an account whose password the directory creates and changes by itself. For every other service account, the system owner shall set a random password of at least 25 characters, keep it only in the company password vault, and change it at least every 12 months. The system owner shall start a change within one business day when someone who knows the password leaves or it may be known to someone else. A digital key used in place of a password shall be stored and changed on the same terms.

**5.2** Each service account shall have a named owner, who shall confirm at each review under 7.1 that it is still needed and has only the rights its task needs. A service account shall not have administrator rights on a server unless the Director of Information Security has approved that in writing.

**5.3** From September 30, 2026, each depot shall have its own administrator credential for its equipment, which works at no other depot. The Field Services Manager shall keep the credentials in the company password vault and shall give each technician, before a standby week or site visit, an encrypted copy of those needed, on the service laptop, that opens without a network connection. The Field Services Manager shall change a credential within five business days after a laptop holding it is lost or a person who had it leaves.

**5.4** People shall not use a service account to sign in. The system owner shall block a person from signing in with one.

**5.5** Service accounts in use on September 1, 2026 shall meet 5.1, 5.4 and 5.6 by October 16, 2026.

**5.6** System owners shall not let a service account that is used on the corporate network have access to the payment environment. Each side shall have its own.

#### 6. Suppliers and remote access

**6.1** The Infrastructure Manager shall not give a supplier access until there is a signed agreement and a named Linnton sponsor.

**6.2** Suppliers shall connect through the remote access service. Direct inbound connections are not allowed.

**6.3** The Infrastructure Manager shall keep supplier accounts turned off except while they are in use. When a supplier needs to connect, at any hour, the on-call engineer shall confirm the work with the sponsor or the on-call manager, turn on the account of the named person, record the reason and the times, and turn it off when the work ends or after 12 hours, whichever is sooner. The Director of Information Security shall review the record of supplier sessions each month.

**6.4** The sponsor shall tell the Help Desk the same day when a supplier no longer needs access, and the Help Desk shall remove it within one business day.

#### 7. Reviews and leavers

**7.1** Department managers, sponsors and system owners shall review every account and access right they are responsible for at least every six months, and have anything not needed removed. The Director of Information Security shall keep the signed record. The first review shall be finished by October 16, 2026.

**7.2** The Infrastructure Manager shall disable a leaver's accounts by the end of the last working day, and at once if the person is dismissed. The HR Director for employees, and the department manager for contractors, shall tell the Help Desk before that day.

**7.3** The Infrastructure Manager shall disable any account that has not been used for 90 days. The emergency accounts in 4.7 are not covered by this.

**7.4** A person shall be given only the access their job needs. The department manager shall approve it in writing before it is given, and shall tell the Help Desk the same day when any of it is no longer needed. The Help Desk shall remove it within one business day.

**7.5** On the first business day of each month the HR Director shall send each department manager the list of contractors with a Linnton account. The manager shall confirm within five business days who still needs one. The Help Desk shall disable any account not confirmed by then.

#### 8. Administrators

**8.1** Staff shall not have local administrator rights on the account they use for daily work. The Infrastructure Manager shall remove any found.

**8.2** Administrators shall use a separate account for administration.

**8.3** Administrator accounts shall not be used for email or web browsing.

#### 9. Exceptions

**9.1** An exception to this policy, IS-07 or IS-09 shall be approved in writing by the Director of Information Security. No one shall approve an exception that they or their own team asked for. The Chief Operating Officer shall decide any request from Information Security.

**9.2** The Director of Information Security shall record each exception in the exceptions register with the reason, the owner, the measure that protects Linnton in the meantime, and an end date no more than 12 months away.

**9.3** An exception may be renewed only by the Chief Operating Officer, or by the General Counsel if the Chief Operating Officer asked for it.

**9.4** No exception shall be given to 4.6, 4.7 or 4.11.

#### 10. Enforcement

**10.1** Breaches of this policy are handled under the employee handbook or, for represented employees, the collective agreement.

#### 11. References

PCI DSS v4.0.1, Requirements 7 and 8. NIST SP 800-63B-4 (2025). IS-05 Network Security Policy. IS-06 Data Handling Policy. IS-07 Vulnerability and Patch Management Policy. IS-09 Security Testing Policy. Agency Master Services Agreement, Exhibit D. Collective agreement, Articles 14 and 22.

#### Revision history

| **Version** | **Date**     | **Author** | **Change**                                                                                          |
|-------------|--------------|------------|-----------------------------------------------------------------------------------------------------|
| 2.0         | May 2021     | R. Haas    | Split from the general IT policy                                                                    |
| 3.0         | Aug 2022     | L. Le      | Agency Portal and Depot Console added to scope                                                      |
| 3.1         | Jun 2023     | L. Le      | 4.6 extended to email                                                                               |
| 3.2         | Mar 28, 2024 | L. Le      | Wording in 5.3 and 6.2                                                                              |
| 4.0         | Sep 1, 2026  | J. Estrada | Sections 4 to 7 and 9 rewritten. New clauses 2.4 to 2.6, 4.11 to 4.15, 5.5, 5.6, 7.4, 7.5, 9.3, 9.4 |

#### Approval

| **Name and title**                      | **Signature** | **Date** |
|-----------------------------------------|---------------|----------|
| Scott Lawrence, Chief Operating Officer |               |          |

## IS-07\_Vulnerability\_and\_Patch\_Policy\_v3.0.docx

[Open the file](output/IS-07_Vulnerability_and_Patch_Policy_v3.0.docx) · Word document, 40 KB

| **Number**      | IS-07                                   |
|-----------------|-----------------------------------------|
| **Version**     | 3.0                                     |
| **Approved by** | Scott Lawrence, Chief Operating Officer |
| **Owner**       | Director of Information Security        |
| **Effective**   | September 1, 2026                       |
| **Next review** | August 2027                             |

#### 1. Purpose

This policy sets out how Linnton finds, ranks and fixes weaknesses in its computers, software and field equipment.

#### 2. Scope

**2.1** This policy applies to everything Linnton runs or services: internet-facing systems, servers, network devices, staff computers, the payment environment, on-board validators and pay stations.

**2.2** Validators and pay stations accept cards and are part of the payment environment for the purposes of this policy.

**2.3** "Internet-facing system" means any system that can be reached from the internet, including the Agency Portal and the remote access gateway.

**2.4** "Responsible manager" means the manager shown in section 3 for the system concerned.

#### 3. Responsibilities

| **Role**                         | **Responsible for**                                                                                                  |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Director of Information Security | Scanning, severity ranking, opening tickets, approving protective measures, and reporting to management and agencies |
| Infrastructure Manager           | Patching of corporate servers, network devices, the remote access gateway and staff computers                        |
| Platform Engineering Lead        | Patching of the hosted fare platform, the Agency Portal and payment servers                                          |
| Field Services Manager           | Firmware and software on validators and pay stations                                                                 |

#### 4. Ranking and fixing

**4.1** The Director of Information Security shall rank each weakness. It is Critical if its published CVSS base score is 9.0 or above, if the supplier or the National Vulnerability Database rates it critical, or if the Cybersecurity and Infrastructure Security Agency lists it as known to be exploited. Otherwise, High is 7.0 to 8.9 and Medium is 4.0 to 6.9.

**4.2** The responsible manager shall install Critical patches within:

> \(a\) 7 days on internet-facing systems;
>
> \(b\) 14 days on all other servers and network devices, and on staff computers; and
>
> \(c\) 30 days on validators and pay stations.

**4.3** The responsible manager shall install High patches within 30 days on internet-facing systems and 60 days on everything else, and Medium patches within 90 days.

**4.4** Time is counted in calendar days from the day the supplier releases the fix, or from the day the weakness is found if it is in Linnton's own software or settings. If a weakness becomes Critical after that day because it is listed as known to be exploited, the time in 4.2 is counted from the listing, and any earlier deadline still stands. The count does not stop for a change freeze, a change window or a ticket that has not been opened.

**4.5** In the last three business days of a month and the first two of the next, while settlement runs, no production change shall be made except a patch under this clause or a change the Controller has agreed to in writing. If waiting until the freeze ends would miss a deadline in 4.2 or 4.3, the responsible manager shall install the patch before the freeze or approve it as an emergency change during it, and shall tell the Controller before the work starts.

**4.6** The maintenance schedule for validators and pay stations does not extend a deadline. The Field Services Manager shall plan site visits to meet 4.2 and 4.3.

**4.7** The Director of Information Security shall open a ticket within two business days of the release of a Critical patch and five business days of the release of any other. Each ticket shall have an owner in the team responsible for the system and shall show the release date and the deadline.

#### 5. Scanning

**5.1** The Director of Information Security shall have internal vulnerability scans run at least every three months and after each significant change.

**5.2** The Director of Information Security shall have external vulnerability scans run at least every three months by a scanning vendor approved by the PCI Security Standards Council, and after each significant change.

**5.3** Internal scans shall sign in to the systems being scanned. The Director of Information Security shall list any system that cannot accept a sign-in. The first signed-in scan shall be finished by September 30, 2026.

**5.4** The Director of Information Security shall open a ticket for each Critical, High or Medium result. The ticket shall be closed only when a new scan shows the weakness is gone.

#### 6. Deferrals and exceptions

**6.1** A patch on an internet-facing system shall not be deferred. For any other system, if a patch cannot be installed by its deadline, the responsible manager shall isolate the system, or protect it with another measure, before that deadline. The Director of Information Security shall approve the measure in writing first, and it shall be recorded on the ticket.

**6.2** Any other departure from this policy is an exception. It shall be approved and recorded under IS-04 section 9, however long it lasts.

**6.3** A deferral under 6.1 shall end, with the patch installed, no later than 30 days after release for a Critical patch on a server, network device or staff computer, and no later than 90 days after release in every other case.

#### 7. Reporting

**7.1** By the tenth business day of each month the Director of Information Security shall publish a dashboard showing, for each group in 4.2, the share of Critical and High patches installed by their deadline, and every patch still open past its deadline.

**7.2** Within 15 business days after the end of each calendar quarter, the Director of Information Security shall report to each agency any Critical or High weakness on the internet-facing part of the hosted fare platform, including the Agency Portal, that was not fixed by its deadline.

#### 8. References

PCI DSS v4.0.1, Requirements 6 and 11. CVSS v3.1 and v4.0. IS-04 Access and Authentication Policy. IS-09 Security Testing Policy. Agency Master Services Agreement, Exhibit D.

#### Revision history

| **Version** | **Date**     | **Author** | **Change**                                                                                                               |
|-------------|--------------|------------|--------------------------------------------------------------------------------------------------------------------------|
| 1.0         | Jul 2020     | R. Haas    | First issue                                                                                                              |
| 2.0         | Sep 2022     | L. Le      | Added validators and pay stations                                                                                        |
| 2.3         | Oct 2023     | L. Le      | 4.5 added at request of Finance                                                                                          |
| 2.4         | May 30, 2024 | L. Le      | Wording in 4.6                                                                                                           |
| 3.0         | Sep 1, 2026  | J. Estrada | Shorter deadlines, counted from release. Quarterly signed-in scans. Deferrals limited. New clauses 2.3, 2.4, 6.3 and 7.2 |

#### Approval

| **Name and title**                      | **Signature** | **Date** |
|-----------------------------------------|---------------|----------|
| Scott Lawrence, Chief Operating Officer |               |          |

## IS-09\_Security\_Testing\_Policy\_v2.0.docx

[Open the file](output/IS-09_Security_Testing_Policy_v2.0.docx) · Word document, 40 KB

| **Number**      | IS-09                                   |
|-----------------|-----------------------------------------|
| **Version**     | 2.0                                     |
| **Approved by** | Scott Lawrence, Chief Operating Officer |
| **Owner**       | Director of Information Security        |
| **Effective**   | September 1, 2026                       |
| **Next review** | August 2027                             |

#### 1. Purpose

This policy sets out when Linnton tests its own defenses, who may do it, and what happens to the results.

#### 2. Scope

**2.1** This policy applies to penetration tests, network segmentation checks, phishing exercises and any other activity that tries to get around a security control.

**2.2** Vulnerability scanning is covered by IS-07.

**2.3** "Agency" means a transit, ferry or parking customer of Linnton. "Agency systems" means an agency's own networks and the equipment installed at its premises, including fare equipment and depot controllers that Linnton supplied or services.

**2.4** "Agency data" means rider account, trip and payment records, and any other record about a person, received from or on behalf of an agency.

**2.5** "Payment environment" means the systems that store, process or pass on card data.

#### 3. Authorization

**3.1** The Director of Information Security shall authorize each test in writing before it starts, naming the testers, the dates, the systems to be tested and the systems that are off limits.

**3.2** The Director's authorization covers only systems that Linnton owns. No one shall test on or through an agency system until the agency has consented in writing to that particular test and the Director of Information Security holds the consent. The same applies to a system owned by anyone else.

**3.3** Testers shall carry the written authorization, or have it to hand, for the length of the test.

**3.4** A tester who reaches a system that is off limits shall stop there and tell the Director of Information Security the same day. If an agency system has been tested or entered without the agency's consent, the General Counsel shall tell the agency in writing within ten business days of Linnton learning of it, giving the date, the systems and what was done.

#### 4. Schedule

**4.1** The Director of Information Security shall have an external penetration test carried out at least every 12 months by an outside firm. It shall cover the hosted fare platform, its interfaces, the Agency Portal and the remote access gateway.

**4.2** The Director of Information Security shall have the separation between the corporate network and the payment environment checked at least every six months, and within ten business days after any change to the firewalls or other controls that keep them apart. The check shall cover every path between the two, including any system connected to both. It is failed if anything gets through that has not been approved in writing.

**4.3** The Director of Information Security shall have an internal penetration test carried out at least every 12 months. It shall include the paths from the corporate network toward the payment environment.

**4.4** The Director of Information Security shall have a further penetration test of the affected systems carried out within 60 days after a significant change to the network, the hosted fare platform or the payment environment. Replacing a firewall or adding a connection to the payment environment is always a significant change. For any other change, the Director shall decide and record the reason.

**4.5** No one shall test, check or retest a system, rule or fix that they or their own team built, configured or manage.

#### 5. Conduct

**5.1** The Director of Information Security and the testers shall agree rules of engagement before each test, including hours, contacts, off-limits systems and how agency data will be handled.

**5.2** No one shall carry out denial-of-service testing on production systems.

**5.3** Testers shall stop and call the Director of Information Security if a system becomes unstable.

**5.4** Accounts for testers shall be created for one test and named in its authorization. The Infrastructure Manager shall disable them on the day the test ends. They shall not be kept between tests, and shall not be left out of account lockout or endpoint protection unless the authorization for that test says so.

**5.5** An agency may test its own tenancy of the hosted fare platform or the Agency Portal, at its own cost, on 15 business days' written notice. The Director of Information Security shall agree the hours and methods with the agency before the test date. A request shall be refused only with the General Counsel's written agreement.

**5.6** Testers shall copy no more agency data than they need to prove a finding, and shall not copy card numbers.

#### 6. Results

**6.1** The testers shall deliver the test report within 15 business days of the end of the test.

**6.2** The Director of Information Security shall keep test reports and evidence for three years, except agency data. All agency data obtained in a test, including any in captures, screenshots and the testers' own copies, shall be destroyed within 30 calendar days after the test ends. The Director shall record what was destroyed, when and by whom.

**6.3** The Director of Information Security shall give each finding an owner and a due date no later than 30 days after the report for Critical, 60 days for High and 90 days for anything lower, or the deadline in IS-07 if that is sooner. A finding is closed only when someone allowed by 4.5 has retested it and recorded that it is fixed. The Director shall report every overdue finding to the Policy Committee at its next meeting.

**6.4** Reports are confidential. They go only to the Director of Information Security, the owners of findings, the Chief Operating Officer, the General Counsel, the Policy Committee on request, and the PCI assessor. The Director of Information Security shall give an agency a summary of the latest test of the hosted fare platform within ten business days of a request.

**6.5** The owner of any account, password or key that testers obtained shall start to replace it within one business day of being told, without waiting for the report.

#### 7. Exceptions

**7.1** Exceptions to this policy shall be approved and recorded under IS-04 section 9. No exception shall be given to 3.2, 4.5 or the destruction of agency data under 6.2.

#### 8. References

PCI DSS v4.0.1, Requirement 11.4. NIST SP 800-115. IS-04 Access and Authentication Policy. IS-07 Vulnerability and Patch Management Policy. Agency Master Services Agreement, Exhibit D.

#### Revision history

| **Version** | **Date**     | **Author** | **Change**                                                                                                                                             |
|-------------|--------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | Apr 2021     | R. Haas    | First issue                                                                                                                                            |
| 1.5         | Sep 2023     | L. Le      | Added 5.5                                                                                                                                              |
| 1.6         | Sep 26, 2024 | L. Le      | Wording in 3.2 and 4.4                                                                                                                                 |
| 2.0         | Sep 1, 2026  | J. Estrada | Agency consent, more frequent testing, independent checks and retests, agency data destroyed in 30 days. New clauses 2.3 to 2.5, 3.4, 4.5, 5.6 and 6.5 |

#### Approval

| **Name and title**                      | **Signature** | **Date** |
|-----------------------------------------|---------------|----------|
| Scott Lawrence, Chief Operating Officer |               |          |

## Note\_to\_Scott\_July\_2026.docx

[Open the file](output/Note_to_Scott_July_2026.docx) · Word document, 39 KB

**To:** Scott Lawrence  
**From:** Laura Le and Jeremy Estrada, Information Security  
**Date:** July 22, 2026  
**Subject:** Three security policies to sign on July 30, and two things that cannot wait

Please sign all three on July 30. They cover passwords and access, patching, and security testing. They change the rules that let the Kestrel Ridge testers through in April, and they match what we have promised the agencies, the insurer and the card assessor. Signing is the easy part. Two contract deadlines have already passed, and two letters have to go out by July 31.

#### This week, before the committee

- **Tell three agencies.** On April 14 the testers signed in to depot controllers at Yaquina Bay Ferry, Chehalem Valley and Umpqua Basin. The agencies own that equipment and had not agreed. Nothing was changed. Our contract gave us until May 22 to tell them in writing, and we can find no sign that we did. Please have Malia send letters by **Friday, July 24**.

- **Destroy the rider records.** We still hold 638 rider records from the test, from Yaquina Bay and Santiam Canyon. They should have been gone by May 24. Malia should clear it, and also decide whether those two agencies and the insurer need to be told. Also by **July 24**.

- **Change the cracked passwords.** The testers cracked two system passwords. On July 8 neither had been changed. Please tell Walter and Logan you want them done by **Tuesday, July 28**.

#### The 90-day password change

You are right about it, and it goes for most people. It cannot go for everyone on September 1, because our agency contract requires it for anyone who can see rider data.

- **September 1:** gone for 131 office staff and the two board members. Everyone changes once more in September, to a password our systems will check for easy guesses.

- **September 30:** gone for the 28 field technicians.

- **November 4:** gone for the 164 agency staff who use our portal.

- **Still 90 days:** 67 people who see rider data. It ends for them when all 11 agencies agree in writing. We will ask in the same letter as below.

#### What we need you to decide on July 30

- **Sign the three policies.**

- **Pay stations.** Critical fixes have to be on within 30 days. Someone has to visit each of the 340, and 14 of 18 critical jobs in the first half took longer. We recommend you approve work now to wall the pay stations off from everything they do not need, by August 26. Richard then brings you the cost of faster visits on **August 27**. The card assessor has to agree that walling them off is enough until the visits speed up.

- **Renew three small exceptions:** an old settlement terminal, two wall screens and the hardware lab. The other eight end.

- **One of those eight is yours.** You, your assistant and two board members can open email with only a password when traveling. The insurer allows no exclusions. We will give each of you a small security key that plugs in and works anywhere, by August 26.

#### What you need to get moving

- **Union notice, by Friday, July 31 (David).** Technicians will sign in with a company security key from September 30. The contract requires 60 days' notice, by hand or certified mail. If it goes later than August 1, we miss the insurer's October 1 date. We cannot ask them to use their own phones, even with a stipend.

- **Letter to all 11 agencies, by July 31 (Malia).** Their staff can see full card numbers on our portal with only a password. They are owed 90 days' notice before we add a second step. August 6 is the last day that works before the assessor arrives on November 9.

- **Correct the insurance application, by July 31 (Jamal).** It says everyone has a second sign-in step. They do not. It says critical updates are on within 14 days. In the first half that was true 73% of the time. If we leave it, a claim could be refused. The insurer needs the signed policies by **September 18**.

- **Firewall check, by August 14 (Laura).** The main firewalls were replaced in May and nobody has checked since that they still keep card systems separate.

#### What signing commits us to

From October 1 the insurer can refuse a claim if we do not follow our own rules. These are stricter than the old ones. Walter's team was 96% on time under the old patching rule. On the new one, the same work scores 77%. The promises to agencies, the insurer and the assessor already run on that tighter clock. The rules also cost some money: at least 80 security keys, the pay station work and extra testing. We do not have prices yet.

The reasons for every change, and the answer to each person's comments, are in the change log.

## Policy\_Change\_Log\_July\_2026.xlsx

[Open the file](output/Policy_Change_Log_July_2026.xlsx) · Excel workbook, 103 KB

**Sheet: Read me**

| Change log: IS-04 v4.0, IS-07 v3.0, IS-09 v2.0 |   |
|---|---|
| For | Policy Committee, July 30, 2026. Policies take effect September 1, 2026. |
| Changes | Every clause that changed, why, and which outside promise it comes from. |
| Kestrel findings | Where each of the 12 ended up, what would have stopped it, and what is still open. |
| Comments | All 14, with the answer and the reason. |
| Exceptions | All 11. Eight end, three are renewed. |
| Patch record | How January to June would have scored on the new deadlines. Counts update from the Patch data sheet. |
| Patch data | The 376 tickets, with the new ranking and both clocks worked out. |
| Dates and actions | What has to happen, who does it, and the last date that works. The first two are already late. |
| Unchanged clauses | IS-04: 2.1, 2.2, 2.3, 6.2, 8.2, 8.3, 10.1; IS-07: 2.1, 2.2; IS-09: 2.1, 2.2, 3.3, 5.3. No clause was withdrawn or renumbered. |
| Where sources come from | Exhibit D, the insurer's Endorsement 7, the union agreement and the Kestrel report are in the folder. PCI DSS v4.0.1 and NIST SP 800-63B-4 are not. Those clause numbers are cited from knowledge, so check them against the published text before the assessor sees this. |
| What "open" means | Status is from the July 8 registers, the ticket file and the comments. "Not shown in the folder" means nobody has recorded it either way. |
| Assumptions | Work dates and owners are proposals, not yet confirmed with the people named. The Depot Console is assumed able to take a security key. Logan needs to confirm that this month. Depot controllers are treated as agency property because Exhibit D 1.2 says title passes on acceptance. |

**Sheet: Changes**

| What changed and why |   |   |   |   |   |
|---|---|---|---|---|---|
| Clauses marked \* are named in Exhibit D 2.2 and cannot be made less protective without agency consent. None has been. Anything without a date starts September 1, 2026. |   |   |   |   |   |
| Policy | Clause | Type | What changed | Why | Source |
| IS-04 | 2.4 to 2.6 | New | Defines agency data, administrator and security key. | The 90-day rule turns on who sees agency data. "Administrator" uses the insurer's meaning, so it takes in the 28 field technicians and the pay station supplier as well as the 9 network and platform staff. | Exhibit D 1.1; insurer A.1, B.2 |
| IS-04 | 4.1 | Changed | Own account for everyone, contractors included. The department manager can no longer allow a shared one. | The overnight call center shares one login onto a screen that shows full card numbers. | PCI 8.2.1, 8.2.2 |
| IS-04 | 4.2 | Changed | 12 characters with a letter and a number, up from 10. The four-character-type rule goes. Common, stolen and company/season/year passwords are refused. Everyone changes once by Sep 30. | Spring2026! and Linnton2026! met the old rule (F-09). Without the one-time change those passwords would stay in use once the 90-day change ends. | PCI 8.3.6; NIST 800-63B-4 (block list, no mixing rules) |
| IS-04 | 4.3 | Changed | The 90-day change ends for most people. It stays for (a) employees and contractors who see agency data, until the agencies accept another control in writing, and (b) anyone on a password alone. | See C-14. NIST says stop, but our contract with all 11 agencies says 90 days for people with agency data, and PCI says 90 days where a password is the only factor. | Exhibit D 3.2; PCI 8.3.9, 8.3.10.1; NIST 800-63B-4 |
| IS-04 | 4.4 | Changed | Not the same as any of the last four (was: the last one). | PCI minimum. | PCI 8.3.7 |
| IS-04 | 4.5 | Changed | Lock after 10 tries for 30 minutes (was 15 tries, 10 minutes). Applies to every account. | PCI minimum. The two tester accounts were left out of lockout. | PCI 8.3.4 |
| IS-04 | 4.6 | Changed | Second factor at every sign-in, for every person, inside or outside the office. No texts or phone calls. App approval needs a number typed in. Nobody is exempt. | An administrator approved a prompt they did not start (F-10). The insurer allows no exclusions. | Insurer B.1; PCI 8.4.1 to 8.4.3, 8.5.1 |
| IS-04 | 4.7 | Changed | Emergency accounts lose their exemption. Each has its own security key that works when sign-on is down. Two safes, two holders. | Both passwords were in a notebook the whole team could read (F-11). A key set up directly on the directory still works in an outage, which was the reason for the exemption. | Insurer B.1, B.2; PCI 8.2.2, 8.4.1 |
| IS-04 | 4.8 | Changed | 15-minute lock stays. Now says who sets it and that users cannot turn it off. | Two of the four unlocked computers had been set never to lock (F-12). | PCI 8.2.8 |
| IS-04 | 4.9 | Changed | Help Desk hangs up and calls back on a number on file. The manager confirms for second factors and administrators. Nothing a caller can recite counts. | Name and employee number took Kestrel under six minutes (F-02). Callback lets nobody in who does not already hold the phone. | PCI 8.3.3 |
| IS-04 | 4.10 | Changed | Team-held passwords live only in the vault. Notebooks and files named. | F-11. | Kestrel F-11 |
| IS-04 | 4.11 | New | Administrators use a security key for every sign-in, everyday account included. | Cannot be approved by mistake (F-10). The insurer says "every Privileged User" signs in this way, so it covers tablets and email too. | Insurer B.2 |
| IS-04 | 4.12 | New | Linnton supplies keys and spares, trains technicians in paid time, and never requires a personal phone or a body measurement. | The union agreement bars all three. The key uses a PIN, not a fingerprint. It also needs no signal, so it works at Newport and the Gorge. | Union 14.1, 14.5, 22.1, 22.2 |
| IS-04 | 4.13 | New | Technician sign-in changes start Sep 30, 2026. | 60 days from a notice delivered Jul 31 is Sep 29. The insurer needs it by 12:01 a.m. on Oct 1. Sep 30 fits both, with one day to spare. | Union 14.2, 14.4; insurer B.2 |
| IS-04 | 4.14 | New | Alert on any use of an emergency account, new password after use, test and change every 90 days. | Kestrel signed in with one and nobody noticed (F-11). The accounts can reach agency data, so they follow the 90 days. | Exhibit D 3.2; PCI 8.2.2 |
| IS-04 | 4.15 | New | Agency staff use a second factor on the Agency Portal from Nov 4, 2026. | The portal shows full card numbers. The agencies are owed 90 days' written notice. Nov 4 is after the month-end freeze and before the assessor arrives on Nov 9. | PCI 8.4.2; Exhibit D 3.3 |
| IS-04 | 5.1 | Changed | Passwords the directory manages where the system can do it. Otherwise 25+ random characters, vaulted, changed yearly and on suspicion. | Two were cracked offline in 3 and 26 hours (F-03). 25 random characters cannot be guessed that way. Yearly, not 90 days, is our own choice and needs a short written risk analysis for the assessor. | PCI 8.6.2, 8.6.3, 12.3.1 |
| IS-04 | 5.2 | Changed | Owner confirms need and rights every six months (was yearly). No server administrator rights without written approval. | The fare-load account was administrator on six servers (F-03). | PCI 7.2.5, 7.2.5.1 |
| IS-04 | 5.3 | Changed | One credential per depot. Technicians carry an encrypted offline copy. Starts Sep 30. | One password opened all 11 agencies (F-04). The offline copy deals with no signal at 2 a.m. (C-09). It changes what technicians use, so it goes in the same union notice. | Kestrel F-04; PCI 8.6.3; union 14.2 |
| IS-04 | 5.4 | Changed | Ban on people using service accounts stays. The owner now has to block it. | Three settlement staff sign in as the settlement account and we cannot tell which (EX-2024-07). | PCI 8.6.1 |
| IS-04 | 5.5 | New | Existing service accounts meet the new rules by Oct 16, 2026. | By Sep 1 all 14 passwords and keys will be more than a year old, so a Sep 1 start would put us in breach on day one. Oct 16 is before the freeze and the assessor. | IS-00 4.2 |
| IS-04 | 5.6 | New | No service account works on both the corporate and the payment side. | The corporate backup account was the last step to the payment database (F-08). | PCI 7.2.5; Kestrel F-08 |
| IS-04 | 6.1 | Changed | Wording only. Says who does it. | IS-00 2.1. | IS-00 2.1 |
| IS-04 | 6.3 | Changed | Supplier accounts are off until needed, on for one named person for up to 12 hours, then off. Sessions reviewed monthly. | The pay station supplier's account was on all year and used on 9 days (F-05). The on-call engineer can turn it on at night. | PCI 8.2.7 |
| IS-04 | 6.4 | Changed | Sponsor tells the Help Desk the same day. Access gone within one business day. | The old clause gave a day to tell and no time limit to remove. | Exhibit D 3.4 |
| IS-04 | 7.1 | Changed | Access reviews every six months (was yearly), covering suppliers and service accounts. First by Oct 16. | PCI minimum. The assessor will want one finished. | PCI 7.2.4, 7.2.5.1 |
| IS-04 | 7.2 | Changed | Last-day rule stays. At once on dismissal. | PCI. | PCI 8.2.5; Exhibit D 3.4 |
| IS-04 | 7.3 | Changed | Unused accounts off after 90 days (was 180). | PCI minimum. | PCI 8.2.6 |
| IS-04 | 7.4 | New | Only the access a job needs, approved in writing, removed within one business day when not needed. | No clause said this. It is in the agency contract and is the first thing PCI asks for. | Exhibit D 3.1, 3.4; PCI 7.2.1 to 7.2.3 |
| IS-04 | 7.5 | New | Monthly contractor list. Anyone not confirmed is switched off. | HR had no record that the developer had left (F-06). A monthly list would have caught it by Apr 8. | PCI 8.2.5; Kestrel F-06 |
| IS-04 | 8.1 | Changed | Rule stays. The Infrastructure Manager now has to remove any found. | The rule was right. 22 people have broken it since 2025 because nobody was told to fix it (F-07). | PCI 7.2.2; Kestrel F-07 |
| IS-04 | 9.1 to 9.4 | Changed / new | One route for all three policies. You cannot approve your own request. COO renews. Nothing on second factor, emergency accounts or security keys. | 5 of the 11 open exceptions were approved by the person who asked. Four let someone in with a password alone. | Insurer B.1, B.2, B.7 |
| IS-04 | 11 | Changed | References brought up to date. | PCI v3.2.1 was retired in March 2024. |   |
| IS-07 | 2.3, 2.4 | New | Defines internet-facing system and responsible manager. | Gives the 7-day rule a clear edge. It includes the remote access gateway. | Exhibit D 4.1 |
| IS-07 | 4.1 | Changed | Critical also means the supplier or national database says so, or it is on the federal known-exploited list. | The gateway flaw scored 8.1, so it was "High" while being used in real attacks (F-01). | Insurer A.3; PCI 6.3.1 |
| IS-07 | 4.2 \* | Changed | Critical: 7 days internet-facing, 14 days servers, network devices and staff computers, 30 days validators and pay stations (was 30 from ticket for all). | Each figure is the tightest promise we have made for that group. One number does not work (C-06). | Exhibit D 4.1 (7 days); insurer B.3 (14); PCI 6.3.3 (one month); insurer B.4 |
| IS-07 | 4.3 \* | Changed | High: 30 days internet-facing, 60 elsewhere. Medium 90. Counted from release. | 30 is in the agency contract. 60 and 90 stay as numbers but start sooner. | Exhibit D 4.1; PCI 6.3.3 |
| IS-07 | 4.4 | Changed | The clock starts when the supplier releases the fix and never stops. | Every outside promise counts from release. Our tickets opened a median of 7 days later, up to 24. | Exhibit D 4.1; insurer B.3; PCI 6.3.3 |
| IS-07 | 4.5 | Changed | Freeze stays, but does not stop the clock. A patch that would miss its deadline goes in before the freeze or as an emergency change. | A freeze lasts about a week, which is the whole of a 7-day deadline (C-02). The Controller is told first and can agree other changes. | Exhibit D 4.1; insurer B.3 |
| IS-07 | 4.6 | Changed | The maintenance loop no longer sets the deadline. | "Next scheduled visit" had no end date (C-10). | PCI 6.3.3 |
| IS-07 | 4.7 | Changed | Tickets opened within 2 business days for Critical, 5 for the rest, showing release date and deadline. | The days lost before a ticket is opened now count against us. | Follows from 4.4 |
| IS-07 | 5.1, 5.2 | Changed | Internal and external scans every three months (were six months and yearly) and after significant changes. External by an approved vendor. | PCI minimum. | PCI 11.3.1, 11.3.1.3, 11.3.2, 11.3.2.1 |
| IS-07 | 5.3 | Changed | Internal scans sign in to the systems. First by Sep 30. | The scanner account exists but has never been used this way. | PCI 11.3.1.2 |
| IS-07 | 5.4 | Changed | Tickets for Medium results too. A ticket closes on a clean rescan. | Medium has a deadline, so it needs a ticket. | PCI 11.3.1, 11.3.1.1 |
| IS-07 | 6.1, 6.3 | Changed / new | A deferral needs an approved protective measure before the deadline, and it ends: 30 days for a Critical on servers and computers, 90 for everything else. None for internet-facing. | The system owner could defer for ever with a note. The insurer accepts a documented measure. Exhibit D does not. | Insurer B.3, B.4; PCI 6.3.3; Exhibit D 4.1 |
| IS-07 | 6.2 | Changed | Every exception goes through IS-04 section 9, not only those over 90 days. | One route. | Insurer B.7 |
| IS-07 | 7.1 | Changed | Information Security publishes the dashboard, by group, counted from release, with everything overdue listed. | The team being measured was doing the measuring, against a clock nobody outside uses (C-01). | Insurer B.7 |
| IS-07 | 7.2 | New | Quarterly report to agencies on anything internet-facing that missed its date. | Already in the contract. No policy said who does it. | Exhibit D 4.2 |
| IS-07 | 8 | Changed | References brought up to date. | PCI v3.2.1 was retired in March 2024. |   |
| IS-09 | 2.3 to 2.5 | New | Defines agency, agency systems, agency data and payment environment. | Depot controllers belong to the agency once accepted. | Exhibit D 1.1, 1.2 |
| IS-09 | 3.1 | Changed | The authorization also names what is off limits. | Kestrel's scope table ruled out agency-owned systems. Our letter did not say that depot controllers are agency-owned. | PCI 11.4.1 |
| IS-09 | 3.2 | Changed | Covers only systems we own. Agency systems need that agency's written consent for that test. | The old wording let us authorize something we had no right to. Three depot controllers were entered on Apr 14 under it. | Exhibit D 5.3 |
| IS-09 | 3.4 | New | Stop and report if off limits. General Counsel tells the agency within ten business days. | Contract duty, missed in May. | Exhibit D 5.4 |
| IS-09 | 4.1 \* | Changed | Still yearly, by an outside firm. Now lists what it covers, including the fare platform itself. | The 2025 and 2026 bookings list the portal, API and gateway but not the platform. | Exhibit D 5.1; PCI 11.4.3 |
| IS-09 | 4.2 | Changed | Segmentation check every six months (was yearly) and within ten business days of a firewall change. It must look at systems connected to both sides. | The 2024 and 2025 checks passed although the backup server had joined the two networks since 2022 (F-08). | PCI 11.4.5, 11.4.6 |
| IS-09 | 4.3 | Changed | Internal test every 12 months (was 24). | PCI minimum. Next due by April 2027. | PCI 11.4.2 |
| IS-09 | 4.4 | Changed | The Infrastructure Manager can no longer waive the test after a major change. Replacing a firewall always counts. | The May 16 firewall change went untested on the say-so of the person who made it (EX-2026-02). | PCI 11.4.2, 11.4.3 |

… (12 more rows in the original file)

**Sheet: Kestrel findings**

| Where each Kestrel finding ended up |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Report KR-2026-018, May 8, 2026. Two findings (F-07, F-12) already had a rule and only need enforcing. The rest get new or rewritten rules. |   |   |   |   |   |   |   |   |
| No. | Severity | Finding | Old rule that let it happen | New rule that stops it | Where it stands | Still to do | Who | First step by |
| F-01 | High | Gateway missing a security update | IS-07 4.1 to 4.4. It was "High", 60 days from the ticket, so it was on schedule until May 8. | IS-07 4.1, 4.2(a), 4.4. Known-exploited makes it Critical: 7 days. Due Mar 10 at the latest (7 days after exploitation was public). Kestrel used it on Apr 8. | Patched Apr 22 (PT-6476), 55 days after release. | Confirm old sessions were ended and check for real use between Mar 3 and Apr 22. | Walter Wang; Laura Le | 2026-07-31 |
| F-02 | High | Help Desk reset on name and employee number | IS-04 4.9. The agent followed the rule. | IS-04 4.9. Callback on a number on file, and the manager confirms before a new phone is enrolled. | Open. Same rule in force. | New call script and training. HR stops sending dates of birth. Take employee numbers out of public documents. | Walter Wang; David Johnson | 2026-08-26 |
| F-03 | Critical | Service account passwords recovered offline | IS-04 5.1. Service accounts had no password rules. | IS-04 5.1, 5.2, 5.5. Directory-managed or 25+ random characters, no spare rights. IS-09 6.5: replace within a day of being told. | OPEN. On Jul 8 the fare-load password still dated from Mar 2021 and the backup one from Nov 2020. Walter was told on Apr 24. | Change both now. Then the other four exposed accounts (svc\_sql01, svc\_sql02, svc\_mon, svc\_psmgmt) by Aug 26. All 14 by Oct 16. | Walter Wang; Logan Martin | 2026-07-28 |
| F-04 | Critical | One password on depot controllers at all 11 agencies | IS-04 5.3 allowed it. | IS-04 5.3. One per depot, works nowhere else. IS-09 3.2 and 3.4: no agency system tested without consent. | OPEN. Password still shared (C-09). The test entry on Apr 14 has not been reported to the three agencies, as far as the folder shows. | Change the shared password now. Separate ones by Sep 30. Tell the three agencies. Ask Kestrel why it went past its own scope table before it tests again in September. | Richard Stewart; Malia Cox; Laura Le | 2026-07-28 |
| F-05 | High | Supplier account always available | IS-04 6.3 and EX-2025-01 allowed it. | IS-04 6.3, 4.6, 4.11. Off unless in use, named person, security key. | Open on Jul 8. | Turn it off and change the password (it is on a breach list). On-call turns it on when needed. | Walter Wang; Richard Stewart | 2026-07-28 |
| F-06 | Medium | Contractor active after leaving | IS-04 7.2 required a notice. Nobody sent one and nothing caught it. | IS-04 7.5. Monthly list, off if not confirmed. Would have closed it by Apr 8, not Apr 20 or later. | Not shown in the folder. | Confirm the account is off. First full contractor list. | David Johnson; department managers | 2026-08-26 |
| F-07 | Medium | Local administrator rights on everyday accounts | None. IS-04 8.1 already banned it. | No new rule (IS-00 1.4). 8.1 now says who removes them. | OPEN. 22 people on Jul 8. Ticket open since 2025. | Remove all 22. | Walter Wang | 2026-08-26 |
| F-08 | Critical | Backup server connects both networks | IS-09 4.2 did not say what to check, so two checks passed with it there. | IS-09 4.2 fails the check if anything crosses. IS-04 5.6 stops the backup account working on both sides. The ban on joining the networks belongs in IS-05, which is not ours. Suggested text is on the Dates sheet. | Not shown in the folder. C-03 says "the rule set is clean", but the rules were not the problem. | Block routing now. Back up the payment side from inside it and remove the second connection by Sep 25. Until then the assessor may treat the whole corporate network as in scope. | Walter Wang | 2026-08-07 |
| F-09 | High | Guessable passwords that meet the rules | IS-04 4.2 and 4.3. The 90-day change helped cause it. | IS-04 4.2 refuses them. 4.3 ends the forced change for most. 4.6 means a guessed password is not enough. | Open. | Turn on the block list. Everyone changes once by Sep 30. Add an alert for one source trying many accounts (runbook, not policy). | Walter Wang; Logan Martin | 2026-08-26 |
| F-10 | High | Administrator approved a sign-in they did not start | IS-04 4.6 accepted any second factor. | IS-04 4.11. Security key only. No prompt to approve. | Open. All 9 still on app approval at Jul 8. | Issue keys to the 9 administrators. | Walter Wang | 2026-08-26 |
| F-11 | High | Emergency passwords in a shared notebook | IS-04 4.7 and EX-2023-04. "The Infrastructure Manager keeps the passwords." | IS-04 4.7, 4.14. Sealed, two safes, security key, alert on use. | Open. Register still says shared notebook on Jul 8. | Change both passwords and delete the notebook page now. Keys, safes and alert by Aug 26. | Walter Wang; Malia Cox | 2026-07-28 |
| F-12 | Low | Unlocked computers | None. IS-04 4.8 already required it. | No new rule (IS-00 1.4). 4.8 now says who sets it and that users cannot turn it off. | Not shown in the folder. | Re-apply the setting everywhere. | Walter Wang | 2026-08-26 |

**Sheet: Comments**

| What we did with everybody's comments |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected July 1 to 10, 2026. |   |   |   |   |   |   |
| No. | From | About | What they asked | Answer | Why, and what we did | Clause now |
| C-01 | Walter Wang | IS-07 4.2 to 4.4 | Leave the patch numbers. We were 96% on time. | No | The 96% is right by the old rule: 303 of 316. But that counts from the ticket and treats known-exploited flaws as ordinary Highs. Agencies, insurer and PCI all count from release. On the new deadlines the same tickets come out at 242 of 316 (77%). The trend is kept: both measures are restated by … | IS-07 4.1 to 4.4, 7.1 |
| C-02 | Walter Wang | IS-07 4.5 | Stop the clock in freeze and while waiting for a window. | No, but the freeze stays | Nobody outside stops their clock for us, and a freeze is as long as the whole 7-day deadline. Instead, a patch that would be late goes in as an emergency change, so the team is following the process when it patches. | IS-07 4.4, 4.5 |
| C-03 | Walter Wang | IS-09 4.2, 4.4 | Network Engineering does the checks. October is fine. | No | They built the rules, so they cannot check them. October is also too late: the last check was Oct 14, 2025, PCI wants one every six months, and the firewalls changed on May 16. Do one by Aug 14 and keep Oct 13 as the follow-up. | IS-09 4.2, 4.4, 4.5 |
| C-04 | Walter Wang | IS-04 4.9 | Add date of birth to Help Desk checks. | No | A date of birth is as easy to find as an employee number. Callback instead. Resets should fall once most people stop changing passwords every 90 days. HR can stop sending the list. | IS-04 4.9 |
| C-05 | Logan Martin | IS-04 5 | Keep service accounts off 90 days, or exempt them. | Partly | No 90-day cycle. But no exemption: one change a year. He picks the date for the settlement account, away from quarter-end, and the clause says "start" within a day so the bank's five days fit. First change: request Aug 10, done by Aug 21. It was last changed in June 2023. | IS-04 5.1, 5.5 |
| C-06 | Logan Martin | IS-07 4.2 | One number: 14 days for everything. | No | 14 breaks the 7 days we promised agencies for internet-facing systems, and pay stations cannot reach it. Three numbers, one per group. Each team mostly needs to know its own: for his platform team it is 7 facing the internet, 14 behind it. | IS-07 4.2 |
| C-07 | Logan Martin | IS-09 5.5 | Agencies want to test their own tenancy. Still no? | Changed to yes | Exhibit D 5.2 lets them, on 15 business days' notice, and says we shall not unreasonably refuse. Please write to both agencies by Jul 31 and take back the no. | IS-09 5.5 |
| C-08 | Richard Stewart | IS-04 4.6 | Text codes to technicians' phones, \$30 stipend. | No | The union agreement bars using personal phones for work "whether or not an allowance is offered" (22.1), and texts do not meet the insurer's test for administrators. Company-issued security keys with a PIN. The stipend would have been \$10,080 a year (28 x \$30 x 12). Put it toward keys. | IS-04 4.6, 4.11, 4.12 |
| C-09 | Richard Stewart | IS-04 5.3 | Keep one depot password because of no signal at 2 a.m. | Partly | The need is fair, the single password is not: it opened every agency. One per depot, with an encrypted copy on the service laptop that opens with no signal. | IS-04 5.3 |
| C-10 | Richard Stewart | IS-07 4.6 | Pay stations need a person at each one. Shorter deadlines do not move trucks. | Partly | He is right about the trucks, and the rule allows for it: if he cannot reach a unit in 30 days, it has to be isolated or protected by day 30 and patched by day 90. But PCI says one month, and 14 of 18 Critical tickets in the first half took longer. Scott is asked to fund isolation now and look at … | IS-07 4.2(c), 4.6, 6.1, 6.3 |
| C-11 | David Johnson | All | Technician sign-in changes go through the union contract. | Yes | Notice by hand or certified mail to the Business Representative by Fri Jul 31. Email does not count. It should describe the security key, the new password rule, the per-depot credentials and the Sep 30 date. A meeting does not extend the 60 days. Training is paid. | IS-04 4.12, 4.13, 5.3 |
| C-12 | Malia Cox | All | Change most "shall" to "should". Mind the clause numbers. | No on "should", yes on numbers | IS-00 2.2 bars "should" from numbered clauses, and the insurer and PCI need requirements. Instead, start dates are set where we are not ready on Sep 1. No number has moved. The four clauses Exhibit D names (IS-07 4.2 and 4.3, IS-09 4.1 and 6.2, marked \* on the Changes sheet) are no less protective, … | All |
| C-13 | Jamal Willis | IS-04 4.6 | Say all accounts have MFA, to match the application. | No. Fix the application | 4.6 now requires it for every person, but it was not true on May 28 and is not today: 12 call center staff, 4 people when traveling, the supplier and both emergency accounts have none, and technicians have none on the Depot Console. Answer 19 is also wrong: 86 of 118 (73%) within 14 days. Check 15, … | IS-04 4.6, 4.11, 4.15 |
| C-14 | Scott Lawrence | IS-04 4.3 | End the 90-day change for everyone on Sep 1. | Mostly | He is right about NIST.<br>Sep 1: ends for 131 office staff and 2 board members.<br>Sep 30: ends for 28 technicians, when keys replace the password-only sign-in.<br>Nov 4: ends for 164 agency portal users, when they get a second factor.<br>Stays for 67 people who see agency data (46 staff, 9 … | IS-04 4.3 |

**Sheet: Exceptions**

| What happens to each open exception |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As of the July 8 register. Eight end and three are renewed. Renewals run to the date shown and need Scott's signature on July 30. |   |   |   |   |   |   |   |   |   |
| ID | Clause | What it allows | Who asked and approved | Old expiry | Decision | Ends / new expiry | Why | What replaces it | Who |
| EX-2023-04 | IS-04 4.6 | Emergency accounts with no second factor | Walter asked and approved | 2026-09-30 | End | 2026-08-26 | Insurer allows no exclusions. A key that works without the sign-on service removes the reason. | Keys, two safes, alert. Delete the notebook page by Jul 28. | Walter Wang |
| EX-2024-02 | IS-04 4.6 | No second factor on email while traveling (Scott, his assistant, two board members) | Scott asked, Walter approved | 2026-12-31 | End | 2026-08-26 | Insurer B.1: no person is excluded. These are the mailboxes an attacker would want most. | Give each a security key, which works abroad with no phone signal. Delete the group. | Walter Wang |
| EX-2024-05 | IS-04 4.2 | TallyPoint cannot take more than 8 characters | Settlement asked, Laura approved | 2026-08-31 | Renew | 2027-03-31 | PCI 8.3.6 allows 8 where a system cannot do 12. It takes letters and numbers and sits behind a second factor. Replacement is due in March. | Widen to 5.1. Change the svc\_tally password now (last set Dec 2022) and yearly. Scott renews. | Settlement |
| EX-2024-07 | IS-04 5.4 | Three settlement staff sign in as the settlement account | Logan asked and approved | 2026-09-30 | End on its date | 2026-09-30 | No record of who did what. Used 4 times in a year. | Give the three a re-run right on their own accounts. Until then, log each use by name. | Logan Martin |
| EX-2024-11 | IS-07 4.2 | Pay station Criticals in 90 days | Richard asked and approved | 2026-11-11 | End | 2026-08-31 | PCI says one month and there was no other protection. Two open tickets are already past even 90 days. | Replaced by IS-07 6.1 and 6.3: protected by day 30, patched by day 90. | Richard Stewart |
| EX-2025-01 | IS-04 4.6 | Supplier account always on, no second factor | Richard asked, Walter approved | 2026-12-31 | End | 2026-07-28 | Used on 9 days in a year. Password is on a breach list (F-05). | Off now. On-call turns it on for each job, with a security key. | Richard Stewart |
| EX-2025-03 | IS-04 4.1, 4.6 | Call center shares one login, no second factor | Rider Support asked, Walter approved | 2026-09-09 | End | 2026-08-26 | They see full card numbers. PCI and the insurer both rule it out. | 12 own accounts and keys. The contractor tells us the same day when someone leaves. | Rider Support |
| EX-2025-06 | IS-04 4.8 | Two operations room wall screens do not lock | Operations asked, Laura approved | 2026-08-31 | Renew | 2027-08-31 | View-only, no card, rider or agency data, badge-only room. A lock would defeat the purpose. | Scott renews. Ends if the screens ever show more. | Operations |
| EX-2025-08 | IS-07 4.2, 4.3 | 11 lab units stay on old firmware | Hardware asked, Laura approved | 2026-08-18 | Renew | 2027-08-18 | Separate network, test cards only. Old firmware is the point of the lab. | Scott renews. Prove "no route" in the Aug 14 check. | Hardware Engineering |
| EX-2025-09 | IS-09 5.4 | Two tester accounts with domain administrator rights, always on | Laura asked and approved | 2026-09-29 | End now | 2026-07-24 | Full control of the directory with lockout and endpoint protection off. It is exactly what an attacker looks for first. | Disable both. New accounts for each test. | Laura Le |
| EX-2026-02 | IS-09 4.4 | No segmentation check after the May 16 firewalls | Walter asked and approved | 2026-10-31 | End | 2026-08-14 | PCI wants a check after the change, and the six-monthly one was due in April. | Check by Aug 14, not done by Network Engineering. | Laura Le |

**Sheet: Dates and actions**

| What has to happen, and by when |   |   |   |   |
|---|---|---|---|---|
| In date order. Dates and owners are proposed. "Last date" is the latest that still works, where there is one. |   |   |   |   |
| Do by | Last date | What | Who | Why that date, and where it comes from |
| 2026-07-24 | May 22. Already late | Tell Yaquina Bay Ferry, Chehalem Valley and Umpqua Basin in writing that their depot controllers were signed in to on Apr 14: date, systems, what was done. | Malia Cox, Scott Lawrence | Exhibit D 5.4. Ten business days from the May 8 report was May 22 (May 8 if counted from the closing call). |
| 2026-07-24 | May 24. Already late | Destroy the 638 rider records in EV-04 (Yaquina Bay and Santiam Canyon). Check EV-01 and EV-02 for more. Record it. Get Kestrel's May 15 deletion in writing. Malia to confirm first that nothing legal requires us to keep them. | Laura Le, Malia Cox | Exhibit D 5.5. 30 days from Apr 24. |
| 2026-07-24 |   | Decide whether the testers' access to rider records has to be reported to Yaquina Bay and Santiam Canyon, and whether any of this is a "circumstance" for the insurer. | Malia Cox | Exhibit D 6.1; insurance application Q20. |
| 2026-07-24 |   | Turn off the two year-round tester accounts. | Laura Le | EX-2025-09. |
| 2026-07-28 | Before the freeze starts Jul 29 | Change the fare-load and backup passwords, both emergency passwords and the shared depot password. Turn off the supplier account. | Walter Wang, Logan Martin, Richard Stewart | F-03, F-04, F-05, F-11. |
| 2026-07-30 |   | Committee. Sign three policies. Renew EX-2024-05, EX-2025-06 and EX-2025-08. | Scott Lawrence | Decision day. |
| 2026-07-31 | Sat Aug 1 at the very latest | Union notice, by hand or certified mail, to the Local 61 Business Representative. | David Johnson | 60 days before Sep 30 is Aug 1. Miss it and technicians cannot be ready for Oct 1. |
| 2026-07-31 | Thu Aug 6 | One letter to all 11 agencies: second factor on the portal from Nov 4, and will they accept our new sign-in in place of the 90-day change? | Malia Cox, Logan Martin | Exhibit D 3.2, 3.3. 90 days before Nov 4 is Aug 6. |
| 2026-07-31 |   | Write to the two agencies that were refused a test and say yes. | Logan Martin | Exhibit D 5.2. |
| 2026-07-31 | Before the policy is bound | Tell the broker that answers 14 and 19 are wrong, and correct 15, 16 and 20 if they are. Also ask the insurer to confirm in writing (a) that for a flaw listed as exploited later, the 14 days run from the listing, and (b) that missing our stricter 7-day rule while meeting its 14 days does not cost … | Jamal Willis | Insurer B.3, B.7, C.1. |
| 2026-07-31 |   | Check whether the first- and second-quarter reports on late fixes went to the agencies. If not, send them. The 20 tickets are listed on the Patch record sheet. | Laura Le | Exhibit D 4.2. |
| 2026-08-07 |   | Block routing through the backup server. | Walter Wang | F-08. Otherwise the Aug 14 check fails. |
| 2026-08-14 | April 14. Already late | Segmentation check, by Information Security or Kestrel, covering every system connected to both sides and the lab. | Laura Le | PCI 11.4.5, 11.4.6. |
| 2026-08-21 |   | New settlement account password, requested from the bank on Aug 10. 25+ characters. | Logan Martin | C-05. Clear of month-end and quarter-end. |
| 2026-08-26 | Before the freeze starts Aug 27 | Ready for Sep 1: block list, lockout, number-typing on app approvals, screen lock, Help Desk script, keys for administrators, call center and the four travelers, 22 local administrators removed, emergency accounts in safes, first contractor list. | Walter Wang, Logan Martin, David Johnson | Sep 1 falls inside the freeze, so changes have to be in by Aug 26. |
| 2026-08-26 |   | Isolate the pay stations so they reach only what they need. Patch the three still open. Write the measure up and send it to the assessor. | Richard Stewart, Walter Wang | Insurer B.4; PCI 6.3.3. |
| 2026-08-27 |   | Committee: cost of reaching every pay station within 30 days. 340 units in about 20 working days is 17 a day, against about 5 on a 90-day loop. | Richard Stewart | C-10. |
| 2026-09-14 |   | Kestrel external test. Add the fare platform, a test of the new firewalls, and retests of the April findings. Last year's ended Sep 19, so ask to finish by then. | Laura Le | Exhibit D 5.1; PCI 11.4.2 to 11.4.4. |
| 2026-09-18 | Sep 18 | Signed policies and a corrected application to the insurer. | Jamal Willis | Insurer C.2. |
| 2026-09-25 |   | Remove the backup server's second connection. | Walter Wang | F-08. |
| 2026-09-25 | Sep 30, but the freeze starts Sep 28 | Technicians trained in paid time, keys issued, Depot Console ready. Per-depot credentials loaded. The requirement itself starts Sep 30. The Controller agrees the switch-on in advance. | Richard Stewart, Logan Martin | Union 14.5; insurer B.2; IS-07 4.5. |
| 2026-09-30 |   | First signed-in internal scan, first approved-vendor external scan, everyone's one-time password change, backup restore test (last one March). | Laura Le, Walter Wang | PCI 11.3; insurer B.6. |
| 2026-10-01 | 12:01 a.m. | Insurance renews. B.1 to B.7 have to be true from this minute. | Jamal Willis | Insurer section B. |
| 2026-10-13 |   | Follow-up segmentation check. | Laura Le | IS-09 4.2. |
| 2026-10-16 |   | All service accounts on the new rules. First six-month access review. Short written risk analysis for yearly service account changes. | System owners, Laura Le | IS-04 5.5, 7.1; PCI 12.3.1. |
| 2026-11-04 |   | Second factor on for 164 agency portal users. | Logan Martin | IS-04 4.15. If any agency slips, hide the full card number for its users until it is on. |
| 2026-11-09 |   | PCI assessor on site to Nov 20. | Laura Le | Tell the assessor early that the 2024 and 2025 checks missed the backup server. |
| No date |   | IS-05 is not ours, but it needs a rule. Suggested: "No system shall be connected to both the corporate network and the payment environment, except a firewall." | IS-05 owner | F-08. |

**Sheet: Patch record**

| How we have really been doing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| January to June 2026, counted from the day the supplier released the fix. An open ticket counts as late. Critical includes 10 flaws scored High that are on the known-exploited list. The ticket file has no listing date, so those are counted from release. |   |   |   |   |   |   |   |   |
| 1. Against the new deadlines |   |   |   |   |   |   |   |   |
| Group | Rank | New deadline (days) | Tickets | On time | % on time | Median days | Slowest (installed) | What is in the way |
| Internet-facing | Critical | 7 | 27 | 14 | 0.5185 | 7 | 55 | Half miss the agency promise. Tickets open too late and the freeze stops work. |
| Server / network | Critical | 14 | 53 | 31 | 0.5849 | 14 | 58 | Median is right on 14. The slow tail needs emergency changes. |
| Staff computer | Critical | 14 | 38 | 33 | 0.8684 | 11.5 | 28 | Close. All 38 done in 28 days. |
| Validator | Critical | 30 | 14 | 13 | 0.9286 | 20.5 | 35 | One miss, at 35 days. Over-the-air works. |
| Pay station | Critical | 30 | 18 | 4 | 0.2222 | 45 | 68 | The real gap. Three are still open. See C-10. |
| Internet-facing | High | 30 | 27 | 19 | 0.7037 | 29 | 51 | All done in 51 days. Needs 30. |
| Server / network | High | 60 | 65 | 61 | 0.9385 | 29 | 84 | All done in 84 days. |
| Staff computer | High | 60 | 38 | 38 | 1 | 18.5 | 38 |   |
| Validator | High | 60 | 16 | 16 | 1 | 38.5 | 53 |   |
| Pay station | High | 60 | 20 | 13 | 0.65 | 50 | 80 | All done in 80 days. |
| All Critical |   |   | 150 | 95 | 0.6333 |   |   |   |
| All High |   |   | 166 | 147 | 0.8855 |   |   |   |
| Critical and High |   |   | 316 | 242 | 0.7658 |   |   |   |
| 2. The same 316 tickets, old clock and new clock, by month of release |   |   |   |   |   |   |   |   |
| Month | Critical and High | On time, old rule | % old | On time, new rule | % new |   |   |   |
| January 2026 | 75 | 72 | 0.96 | 61 | 0.8133 |   |   |   |
| February 2026 | 80 | 75 | 0.9375 | 62 | 0.775 |   |   |   |
| March 2026 | 63 | 60 | 0.9524 | 44 | 0.6984 |   |   |   |
| April 2026 | 77 | 76 | 0.987 | 63 | 0.8182 |   |   |   |
| May 2026 | 21 | 20 | 0.9524 | 12 | 0.5714 |   |   |   |
| January to June | 316 | 303 | 0.9589 | 242 | 0.7658 |   |   |   |
| Walter's 96% is the old-rule total. No fix in the file was released in June. The gap is mostly the clock and the shorter Critical deadlines, not the teams getting slower. |   |   |   |   |   |   |   |   |
| 3. Against what we have already promised outside |   |   |   |   |   |   |   |   |
| Promise | Limit (days) | Who to | Tickets | Met | % met | How it was counted |   |   |
| Critical, internet-facing platform | 7 | Agencies | 24 | 14 | 0.5833 | Exhibit D 4.1. CVSS 9.0 and above. Leaves out the remote access gateway. |   |   |
| High, internet-facing platform | 30 | Agencies | 29 | 19 | 0.6552 | Exhibit D 4.1. |   |   |
| Critical, servers, network and staff computers | 14 | Insurer | 118 | 86 | 0.7288 | Insurer B.3. The May 28 application says "Yes" to this. |   |   |
| Critical, systems in PCI scope | 30 | PCI | 77 | 57 | 0.7403 | PCI 6.3.3, one month. New ranking. |   |   |
| 4. Still open |   |   |   |   |   |   |   |   |
| Where | Ticket | CVSS | Released | Age on Jul 8 | Old 90-day limit passed? | What |   |   |
| Pay station, south | PT-6358 | 9.1 | 2026-02-09 | 149 | Yes | Pay station OS image |   |   |
| Pay station, coast | PT-6517 | 9.9 | 2026-02-27 | 131 | Yes | Card reader driver |   |   |
| Pay station, north | PT-6854 | 9.1 | 2026-05-07 | 62 | No | Pay station firmware |   |   |
| 5. Late on the internet-facing platform: what Exhibit D 4.2 says we report to agencies |   |   |   |   |   |   |   |   |
| Product | Ticket | System | Severity | Deadline (days) | Was due | Installed | Days taken | Report for |
| Load balancer firmware | PT-6163 | lb-edge-01 | Critical | 7 | 2026-01-19 | 2026-01-21 | 9 | January to March |
| File transfer service | PT-6187 | portal-web-02 | Critical | 7 | 2026-01-19 | 2026-01-26 | 14 | January to March |
| TLS library | PT-6220 | portal-web-02 | Critical | 7 | 2026-01-27 | 2026-02-11 | 22 | January to March |
| Application framework | PT-6295 | portal-web-02 | High | 30 | 2026-02-27 | 2026-03-11 | 42 | January to March |
| TLS library | PT-6415 | portal-web-02 | Critical | 7 | 2026-03-03 | 2026-03-06 | 10 | January to March |
| Web server | PT-6451 | api-edge-01 | Critical | 7 | 2026-03-10 | 2026-03-17 | 14 | January to March |
| TLS library | PT-6500 | portal-web-02 | Critical | 7 | 2026-03-12 | 2026-03-16 | 11 | January to March |
| Linux kernel | PT-6340 | portal-web-02 | High | 30 | 2026-03-14 | 2026-03-27 | 43 | January to March |
| Load balancer firmware | PT-6496 | api-edge-01 | Critical | 7 | 2026-03-17 | 2026-03-24 | 14 | January to March |
| TLS library | PT-6410 | api-edge-02 | High | 30 | 2026-03-22 | 2026-03-25 | 33 | January to March |
| File transfer service | PT-6439 | api-edge-01 | High | 30 | 2026-03-29 | 2026-04-02 | 34 | January to March |
| TLS library | PT-6548 | portal-web-01 | High | 30 | 2026-04-16 | 2026-04-22 | 36 | April to June |
| Load balancer firmware | PT-6566 | api-edge-01 | High | 30 | 2026-04-19 | 2026-04-22 | 33 | April to June |
| Application framework | PT-6596 | lb-edge-01 | High | 30 | 2026-04-23 | 2026-05-11 | 48 | April to June |
| Linux kernel | PT-6656 | sftp-01 | High | 30 | 2026-04-25 | 2026-04-29 | 34 | April to June |
| TLS library | PT-6706 | api-edge-02 | High | 30 | 2026-05-02 | 2026-05-13 | 41 | April to June |
| File transfer service | PT-6722 | lb-edge-01 | High | 30 | 2026-05-07 | 2026-05-28 | 51 | April to June |
| File transfer service | PT-6841 | lb-edge-01 | Critical | 7 | 2026-05-12 | 2026-05-14 | 9 | April to June |
| Load balancer firmware | PT-6862 | api-edge-02 | Critical | 7 | 2026-05-19 | 2026-05-26 | 14 | April to June |
| TLS library | PT-6868 | portal-web-02 | Critical | 7 | 2026-05-26 | 2026-06-08 | 20 | April to June |

**Sheet: Patch data**

| Patch tickets, January to June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to M are the ticket export, unchanged. N to S are formulas. Open tickets count as late. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Advisory | Product | Asset | Group | PCI scope | CVSS | Old severity | Known exploited | Fix released | Ticket opened | Installed | Status | New rank | New deadline (days) | Days from release |
| PT-6121 | ADV-26-014 | Modem firmware | val-gen3-bus | Validator | Y | 7 | High | N | 2026-01-02 | 2026-01-06 | 2026-01-30 | Closed | High | 60 | 28 |
| PT-6122 | ADV-26-011 | Card reader driver | ps-200-north | Pay station | Y | 6.5 | Medium | N | 2026-01-02 | 2026-01-08 | 2026-02-05 | Closed | Medium | 90 | 34 |
| PT-6124 | ADV-26-013 | Linux kernel | srv-db-01 | Server / network | N | 9.1 | Critical | N | 2026-01-02 | 2026-01-08 | 2026-01-16 | Closed | Critical | 14 | 14 |
| PT-6127 | ADV-26-017 | PDF reader | ws-settlement | Staff computer | Y | 9.8 | Critical | N | 2026-01-02 | 2026-01-08 | 2026-01-15 | Closed | Critical | 14 | 13 |
| PT-6128 | ADV-26-028 | Load balancer firmware | portal-web-01 | Internet-facing | Y | 9.1 | Critical | N | 2026-01-06 | 2026-01-09 | 2026-01-12 | Closed | Critical | 7 | 6 |
| PT-6130 | ADV-26-021 | Switch firmware | srv-mon-01 | Server / network | N | 7 | High | Y | 2026-01-02 | 2026-01-09 | 2026-02-19 | Closed | Critical | 14 | 48 |
| PT-6133 | ADV-26-022 | File transfer service | api-edge-01 | Internet-facing | Y | 6.5 | Medium | N | 2026-01-05 | 2026-01-12 | 2026-02-18 | Closed | Medium | 90 | 44 |
| PT-6134 | ADV-26-033 | File transfer service | api-edge-02 | Internet-facing | Y | 9.8 | Critical | N | 2026-01-08 | 2026-01-12 | 2026-01-13 | Closed | Critical | 7 | 5 |
| PT-6136 | ADV-26-012 | File transfer service | api-edge-02 | Internet-facing | Y | 6.1 | Medium | N | 2026-01-02 | 2026-01-12 | 2026-02-03 | Closed | Medium | 90 | 32 |
| PT-6139 | ADV-26-036 | Java runtime | hv-01 | Server / network | N | 7.5 | High | N | 2026-01-09 | 2026-01-12 | 2026-02-09 | Closed | High | 60 | 31 |
| PT-6140 | ADV-26-023 | Monitoring agent | srv-bkup-01 | Server / network | N | 7.5 | High | N | 2026-01-05 | 2026-01-12 | 2026-01-20 | Closed | High | 60 | 15 |
| PT-6142 | ADV-26-039 | Switch firmware | srv-bkup-01 | Server / network | N | 8.1 | High | N | 2026-01-09 | 2026-01-12 | 2026-02-20 | Closed | High | 60 | 42 |
| PT-6145 | ADV-26-020 | Server operating system | srv-db-01 | Server / network | N | 8.8 | High | N | 2026-01-02 | 2026-01-12 | 2026-02-09 | Closed | High | 60 | 38 |
| PT-6146 | ADV-26-015 | Modem firmware | val-gen3-ferry | Validator | Y | 7.2 | High | N | 2026-01-02 | 2026-01-12 | 2026-02-16 | Closed | High | 60 | 45 |
| PT-6148 | ADV-26-029 | Browser | ws-engineering | Staff computer | N | 9.8 | Critical | N | 2026-01-07 | 2026-01-12 | 2026-01-14 | Closed | Critical | 14 | 7 |
| PT-6151 | ADV-26-030 | Desktop operating system | ws-engineering | Staff computer | N | 9.1 | Critical | N | 2026-01-07 | 2026-01-12 | 2026-01-13 | Closed | Critical | 14 | 6 |
| PT-6152 | ADV-26-016 | Office suite | ws-corp-win | Staff computer | N | 9.1 | Critical | N | 2026-01-02 | 2026-01-13 | 2026-01-21 | Closed | Critical | 14 | 19 |
| PT-6154 | ADV-26-034 | PDF reader | ws-engineering | Staff computer | N | 7.5 | High | N | 2026-01-08 | 2026-01-13 | 2026-02-04 | Closed | High | 60 | 27 |
| PT-6157 | ADV-26-031 | Video meeting client | ws-engineering | Staff computer | N | 5.9 | Medium | N | 2026-01-07 | 2026-01-13 | 2026-02-24 | Closed | Medium | 90 | 48 |
| PT-6158 | ADV-26-037 | Server operating system | srv-file-01 | Server / network | N | 9.8 | Critical | N | 2026-01-09 | 2026-01-14 | 2026-01-22 | Closed | Critical | 14 | 13 |
| PT-6160 | ADV-26-043 | Directory service | hv-01 | Server / network | N | 9.8 | Critical | N | 2026-01-12 | 2026-01-15 | 2026-01-26 | Closed | Critical | 14 | 14 |
| PT-6163 | ADV-26-047 | Load balancer firmware | lb-edge-01 | Internet-facing | Y | 9 | Critical | N | 2026-01-12 | 2026-01-15 | 2026-01-21 | Closed | Critical | 7 | 9 |
| PT-6164 | ADV-26-035 | Database engine | srv-app-04 | Server / network | N | 9.8 | Critical | N | 2026-01-09 | 2026-01-15 | 2026-01-28 | Closed | Critical | 14 | 19 |
| PT-6166 | ADV-26-042 | Backup agent | srv-dc-01 | Server / network | N | 9.6 | Critical | N | 2026-01-12 | 2026-01-15 | 2026-01-20 | Closed | Critical | 14 | 8 |
| PT-6169 | ADV-26-053 | Java runtime | srv-mon-01 | Server / network | N | 9.6 | Critical | N | 2026-01-13 | 2026-01-15 | 2026-01-19 | Closed | Critical | 14 | 6 |
| PT-6170 | ADV-26-045 | Hypervisor | pay-app-02 | Server / network | Y | 7.8 | High | N | 2026-01-12 | 2026-01-16 | 2026-03-05 | Closed | High | 60 | 52 |
| PT-6172 | ADV-26-019 | Pay station firmware | ps-200-north | Pay station | Y | 7.5 | High | N | 2026-01-02 | 2026-01-16 | 2026-02-11 | Closed | High | 60 | 40 |
| PT-6175 | ADV-26-018 | Pay station OS image | ps-200-south | Pay station | Y | 9.8 | Critical | N | 2026-01-02 | 2026-01-16 | 2026-01-28 | Closed | Critical | 30 | 26 |
| PT-6176 | ADV-26-027 | Directory service | srv-db-02 | Server / network | N | 8.8 | High | N | 2026-01-06 | 2026-01-16 | 2026-02-25 | Closed | High | 60 | 50 |
| PT-6178 | ADV-26-024 | Server operating system | sw-core-01 | Server / network | N | 9 | Critical | N | 2026-01-05 | 2026-01-16 | 2026-03-04 | Closed | Critical | 14 | 58 |
| PT-6181 | ADV-26-041 | Archive utility | ws-corp-win | Staff computer | N | 7.2 | High | N | 2026-01-12 | 2026-01-16 | 2026-02-04 | Closed | High | 60 | 23 |
| PT-6182 | ADV-26-049 | Browser | ws-corp-win | Staff computer | N | 9.9 | Critical | N | 2026-01-13 | 2026-01-16 | 2026-01-27 | Closed | Critical | 14 | 14 |
| PT-6184 | ADV-26-040 | Video meeting client | ws-engineering | Staff computer | N | 9.6 | Critical | N | 2026-01-09 | 2026-01-16 | 2026-01-19 | Closed | Critical | 14 | 10 |
| PT-6187 | ADV-26-044 | File transfer service | portal-web-02 | Internet-facing | Y | 9.8 | Critical | N | 2026-01-12 | 2026-01-19 | 2026-01-26 | Closed | Critical | 7 | 14 |
| PT-6188 | ADV-26-025 | Browser | ws-settlement | Staff computer | Y | 7.8 | High | N | 2026-01-06 | 2026-01-19 | 2026-01-20 | Closed | High | 60 | 14 |
| PT-6190 | ADV-26-060 | PDF reader | ws-support | Staff computer | N | 9.1 | Critical | N | 2026-01-14 | 2026-01-19 | 2026-01-26 | Closed | Critical | 14 | 12 |
| PT-6193 | ADV-26-046 | Hypervisor | pay-app-02 | Server / network | Y | 7.5 | High | N | 2026-01-12 | 2026-01-20 | 2026-02-03 | Closed | High | 60 | 22 |
| PT-6194 | ADV-26-056 | Contactless reader library | val-gen3-bus | Validator | Y | 4.3 | Medium | N | 2026-01-14 | 2026-01-20 | 2026-03-10 | Closed | Medium | 90 | 55 |
| PT-6196 | ADV-26-061 | TLS library | api-edge-02 | Internet-facing | Y | 5.3 | Medium | N | 2026-01-14 | 2026-01-21 | 2026-02-12 | Closed | Medium | 90 | 29 |
| PT-6199 | ADV-26-050 | Card reader driver | ps-200-north | Pay station | Y | 9.1 | Critical | N | 2026-01-13 | 2026-01-21 | 2026-02-03 | Closed | Critical | 30 | 21 |
| PT-6200 | ADV-26-038 | Server operating system | srv-bkup-01 | Server / network | N | 7.5 | High | N | 2026-01-09 | 2026-01-21 | 2026-01-27 | Closed | High | 60 | 18 |
| PT-6202 | ADV-26-048 | Server operating system | sw-core-01 | Server / network | N | 7.2 | High | N | 2026-01-12 | 2026-01-21 | 2026-02-27 | Closed | High | 60 | 46 |
| PT-6205 | ADV-26-054 | Linux kernel | srv-mon-01 | Server / network | N | 7.2 | High | N | 2026-01-13 | 2026-01-22 | 2026-02-02 | Closed | High | 60 | 20 |
| PT-6206 | ADV-26-059 | Modem firmware | val-gen3-bus | Validator | Y | 9.9 | Critical | N | 2026-01-14 | 2026-01-22 | 2026-01-28 | Closed | Critical | 30 | 14 |
| PT-6208 | ADV-26-057 | Contactless reader library | val-gen3-ferry | Validator | Y | 9.1 | Critical | N | 2026-01-14 | 2026-01-22 | 2026-01-30 | Closed | Critical | 30 | 16 |
| PT-6211 | ADV-26-032 | Directory service | srv-db-02 | Server / network | N | 7.8 | High | N | 2026-01-08 | 2026-01-23 | 2026-01-30 | Closed | High | 60 | 22 |
| PT-6212 | ADV-26-055 | Validator firmware | val-gen3-bus | Validator | Y | 7.5 | High | N | 2026-01-13 | 2026-01-23 | 2026-02-26 | Closed | High | 60 | 44 |
| PT-6214 | ADV-26-069 | Browser | ws-corp-win | Staff computer | N | 8.8 | High | N | 2026-01-19 | 2026-01-23 | 2026-02-02 | Closed | High | 60 | 14 |
| PT-6217 | ADV-26-063 | Server operating system | hv-01 | Server / network | N | 7.2 | High | N | 2026-01-15 | 2026-01-26 | 2026-02-09 | Closed | High | 60 | 25 |
| PT-6218 | ADV-26-081 | Load balancer firmware | portal-web-01 | Internet-facing | Y | 9.1 | Critical | N | 2026-01-23 | 2026-01-26 | 2026-01-29 | Closed | Critical | 7 | 6 |
| PT-6220 | ADV-26-074 | TLS library | portal-web-02 | Internet-facing | Y | 9.8 | Critical | N | 2026-01-20 | 2026-01-26 | 2026-02-11 | Closed | Critical | 7 | 22 |
| PT-6223 | ADV-26-066 | Backup agent | srv-app-03 | Server / network | N | 7.8 | High | N | 2026-01-16 | 2026-01-26 | 2026-03-12 | Closed | High | 60 | 55 |
| PT-6224 | ADV-26-072 | Monitoring agent | srv-db-01 | Server / network | N | 5.9 | Medium | N | 2026-01-20 | 2026-01-26 | 2026-02-23 | Closed | Medium | 90 | 34 |
| PT-6226 | ADV-26-058 | Linux kernel | srv-db-02 | Server / network | N | 6.1 | Medium | N | 2026-01-14 | 2026-01-26 | 2026-02-05 | Closed | Medium | 90 | 22 |
| PT-6229 | ADV-26-076 | Monitoring agent | srv-mon-01 | Server / network | N | 5.4 | Medium | N | 2026-01-22 | 2026-01-26 | 2026-02-13 | Closed | Medium | 90 | 22 |
| PT-6230 | ADV-26-080 | Contactless reader library | val-gen3-bus | Validator | Y | 8.2 | High | N | 2026-01-23 | 2026-01-26 | 2026-03-11 | Closed | High | 60 | 47 |
| PT-6232 | ADV-26-079 | Validator firmware | val-gen3-ferry | Validator | Y | 8.1 | High | N | 2026-01-22 | 2026-01-26 | 2026-03-04 | Closed | High | 60 | 41 |

… (319 more rows and more columns in the original file)
