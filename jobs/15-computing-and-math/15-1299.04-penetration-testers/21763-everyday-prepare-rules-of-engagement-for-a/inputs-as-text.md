# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IS-114\_rules\_of\_engagement\_template.docx

[Open the file](inputs/IS-114_rules_of_engagement_template.docx) · Word document, 39 KB

**Rules of Engagement: Penetration Test**

*Form IS-114, revision 6 (March 2026). Replace every item in \[brackets\]. Standard wording outside brackets stays unless the CISO approves a change. Delete this paragraph before issue.*

| Test name                 | \[name\]                      |
|---------------------------|-------------------------------|
| Request number            | \[STR number\]                |
| Document version and date | \[version, date\]             |
| Prepared by               | \[name, title\]               |
| Test dates                | \[first day\] to \[last day\] |

#### 1. Purpose

\[Why the test is being done and the questions it has to answer, in one short paragraph and a list.\]

#### 2. Authorization

By signing section 12, the Chief Information Security Officer authorizes the testers named in section 6 to attempt to gain access to the systems listed in Attachment A, on the dates and within the limits in this document. Nothing outside Attachment A is authorized. Any change to the systems, dates, testers or methods needs a written amendment signed by the same people before work starts on it.

#### 3. Systems in the test

\[Sites, and a count of assets by site and type of test. List the web applications with the address, environment and user roles to be tested. Refer to Attachment A for the full list.\]

#### 4. Systems not in the test

\[Each category left out, with the count and the reason. State address ranges that must never receive test traffic. Name any outside host whose permission is still open.\]

#### 5. Dates and hours

Testing takes place \[days and hours\]. Attachment B shows who is testing what on each day. \[List every period when a system or site may not be tested, or may only be tested, with the reason.\]

#### 6. Testers and test addresses

\[Table: tester, role in the test, test laptop, internal address, mobile number. State the external addresses the test will come from.\]

#### 7. Methods

Allowed, on systems in Attachment A only:

- Discovery of hosts, ports, services and versions

- Vulnerability scanning with safe checks

- Manual attempts to gain access through a weakness found, to the point needed to prove it

- Use of the issued test accounts to check what each role can reach

- \[Any other method agreed for this test\]

Not allowed:

- Denial-of-service, load or stress testing

- Changing, deleting or encrypting company data

- Leaving any tool, account or remote access in place after the test

- \[Any other method ruled out for this test\]

\[Limits on particular equipment, accounts or data.\]

#### 8. Outside hosts

\[For each outside company whose systems are in the test: permission reference, systems covered, dates and hours, and the conditions set. Write “None” if there are none.\]

#### 9. Communication

The tester on duty emails the SOC before the first test activity of the day and after the last. \[Contact table: who to call for what, with phone numbers.\] A weakness that an outsider could use now to reach sensitive data is reported by phone to the manager of security testing and the system owner within one hour of being confirmed, without waiting for the report.

#### 10. Stopping the test

Testers stop at once, and call the SOC and the system owner, if:

- a system in the test slows down, restarts or stops responding

- there are signs that someone other than the testers has broken in

- test traffic reaches a system that is not in Attachment A

- anyone who signed this document, or the SOC shift lead, asks for a stop

- \[Any other condition for this test\]

Testing resumes only when \[name or role\] says so in writing.

#### 11. Data

Test notes, screenshots and output are kept on the encrypted test share, not on laptops or in email. Screenshots that show personal, payroll or bank data are masked. Everything except the final report is destroyed 90 days after the report is issued. \[Any further handling rule for this test.\]

#### 12. Signatures

\[Signature table: name, title, what they are signing for, signature, date. The CISO signs last.\]

#### Attachments

Attachment A, Target list, and Attachment B, Test schedule, are issued together as one Excel workbook. Attachment A lists every asset in the test with its asset tag, hostname, address, type of test and restrictions, and has a second sheet listing every CMDB asset that was left out with the reason. Attachment B has one line for each tester, day and block of work, and shows planned hours against hours available. \[Workbook file name and version.\]

## STR-2026-041\_test\_request.docx

[Open the file](inputs/STR-2026-041_test_request.docx) · Word document, 40 KB

**Security Test Request STR-2026-041**

| Requested by | Bobby Mendoza, VP Infrastructure and Operations       |
|--------------|-------------------------------------------------------|
| Date         | November 4, 2026                                      |
| Sent to      | Theresa Hussain, Manager, Security Testing            |
| Test name    | Q4 2026 internal and external penetration test        |
| Test dates   | Monday, November 30 through Friday, December 18, 2026 |
| Budget code  | IT-SEC-4410                                           |

#### 1. Why we are testing

The audit committee asks for a penetration test of headquarters and at least two plants every year. Blytheville, Sikeston and Memphis were tested in May. This request covers headquarters and the two remaining plants.

We want three questions answered:

- Can someone on the internet get past our public-facing systems?

- Can someone with an ordinary network connection at headquarters or a plant office reach finance, payroll or order data they should not see?

- Can a user of one of our web applications see or change records that belong to someone else?

#### 2. What is in

- Sites: JBR-HQ (headquarters and data center, Jonesboro), JBR-PLANT (Jonesboro plant) and PGD-PLANT (Paragould plant). Go by the site code in the CMDB.

- Every server, network device and appliance at those sites that the CMDB shows as In Service, including test and staging systems, unless section 3 takes it out.

- Every asset with a public address among those, tested from the internet as well.

- Web applications in the application register that are in use, unless section 3 takes them out. Test each one at the address in the register.

#### 3. What is out

If more than one of these applies to an asset, record the first one.

1.  Assets at any other site.

2.  Assets that are not In Service (retired or standby).

3.  Plant controls. This means anything classed OT, anything with an address in 10.20.200.0/22 or 10.30.200.0/22 whatever its class, and the plant controls firewalls (OTFW in the hostname). Nothing is to be sent to these addresses. The Jonesboro and Paragould refrigeration systems run on ammonia and Lisa Cooper will not accept any risk to them.

4.  Systems hosted by an outside company that has not given us written permission. If permission arrives later we will add the system by amendment.

5.  Endpoint pools (desktops and phones). These are covered by the workstation test in February.

An application is also out if it was last tested less than 12 months before November 30, 2026 and has had no major release since that test. Its servers stay in.

#### 4. Limits on particular equipment

- Appliances (backup units, door controllers, label printers, time clocks, UPS, mail gateway) get discovery only from the internal network: identify open ports and versions, no sign-in attempts. Two label printers at Jonesboro locked up during a scan in 2024 and stopped a packing line for 40 minutes.

- Domain accounts lock after 5 failed sign-ins in 30 minutes. Use the test accounts. Do not try passwords against employee accounts.

- If testers reach payroll, bank or employee medical records, they stop at proof of access (one screenshot, masked) and copy nothing.

- No denial-of-service or load testing anywhere, and no phishing or phone pretexting. The awareness team runs those separately.

#### 5. People

| **Name**        | **Role**                            | **Part in this test**                                                       | **Phone**               |
|-----------------|-------------------------------------|-----------------------------------------------------------------------------|-------------------------|
| Janet Lawson    | Chief Information Security Officer  | Authorizes the test; signs                                                  | 870-555-0110            |
| Bobby Mendoza   | VP Infrastructure and Operations    | Owner of servers and network; signs                                         | 870-555-0124            |
| Lisa Cooper     | Director, Plant Engineering         | Owner of plant sites; signs; call first for anything at a plant             | 870-555-0137            |
| Astrid Rivera   | Director, Business Applications     | Owner of finance, HR / time, order and web applications; signs              | 870-555-0142            |
| Jennifer Santos | Manager, Security Operations Center | Receives start and stop notices each day; confirms whether an alert is ours | 870-555-0155 (24 hours) |
| Theresa Hussain | Manager, Security Testing           | Manages the test; signs                                                     | 870-555-0161            |

The SOC will know about the test in advance and will keep monitoring as usual. They will not block the test addresses unless Jennifer or her shift lead calls a stop.

#### 6. Test accounts

Astrid’s team will create two accounts per role in each web application in the test, and two ordinary domain accounts, by Monday, November 23. They will be disabled on December 18.

## cmdb\_export\_2026-11-06.csv

[Open the file](inputs/cmdb_export_2026-11-06.csv) · CSV table, 22 KB

| asset\_tag | hostname | ip\_address | public\_ip | site | asset\_class | os\_or\_model | system | environment | status | hosting | support\_group | last\_seen | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SFV-10415 | HQDC01 | 10.10.10.11 |   | JBR-HQ | Server | Windows Server 2022 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 | Domain controller |
| SFV-10416 | HQDC02 | 10.10.10.12 |   | JBR-HQ | Server | Windows Server 2022 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 | Domain controller |
| SFV-10419 | HQFILE01 | 10.10.10.13 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 |   |
| SFV-10426 | HQFILE02 | 10.10.10.14 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 |   |
| SFV-10429 | HQPRINT01 | 10.10.10.15 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-04 |   |
| SFV-10430 | HQSCCM01 | 10.10.10.16 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-04 | Patch distribution |
| SFV-10433 | HQCA01 | 10.10.10.17 |   | JBR-HQ | Server | Windows Server 2022 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 | Internal certificate authority |
| SFV-10434 | HQRADIUS01 | 10.10.10.18 |   | JBR-HQ | Server | RHEL 9.4 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 |   |
| SFV-10435 | HQSYSLOG01 | 10.10.10.19 |   | JBR-HQ | Server | RHEL 9.4 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 |   |
| SFV-10442 | HQVCENTER01 | 10.10.10.20 |   | JBR-HQ | Server | VMware vCenter 8 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-04 |   |
| SFV-10443 | HQJUMP01 | 10.10.10.21 |   | JBR-HQ | Server | Windows Server 2022 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-04 | Admin jump host |
| SFV-10446 | HQFILE00 | 10.10.10.30 |   | JBR-HQ | Server | Windows Server 2012 R2 | Core infrastructure | Production | Retired | On-prem | Infrastructure | 2026-03-17 | Shares moved to HQFILE01/02, CHG0041877 |
| SFV-10448 | HQWSUS01 | 10.10.10.31 |   | JBR-HQ | Server | Windows Server 2016 | Core infrastructure | Production | Retired | On-prem | Infrastructure | 2026-05-29 | Replaced by HQSCCM01 |
| SFV-10449 | HQERPDB01 | 10.10.20.11 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-04 |   |
| SFV-10451 | HQERPDB02 | 10.10.20.12 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10452 | HQERPAPP01 | 10.10.20.13 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-04 |   |
| SFV-10453 | HQERPAPP02 | 10.10.20.14 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-04 |   |
| SFV-10454 | HQERPAPP03 | 10.10.20.15 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10455 | HQERPRPT01 | 10.10.20.16 |   | JBR-HQ | Server | Windows Server 2019 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10457 | HQERPTST01 | 10.10.20.17 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Test | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10464 | HQERPTST02 | 10.10.20.18 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Test | In Service | On-prem | Finance Systems | 2026-11-04 |   |
| SFV-10471 | HQAPINV01 | 10.10.20.19 |   | JBR-HQ | Server | Windows Server 2019 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-05 | AP invoice scanning |
| SFV-10474 | HQTREAS01 | 10.10.20.20 |   | JBR-HQ | Server | Windows Server 2022 | Finance / ERP | Production | In Service | On-prem | Finance Systems | 2026-11-04 | Bank file transfer |
| SFV-10476 | HQERPDR01 | 10.10.20.41 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | DR | Standby | On-prem | Finance Systems | 2026-08-22 | Powered off except DR exercises |
| SFV-10479 | HQERPDR02 | 10.10.20.42 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | DR | Standby | On-prem | Finance Systems | 2026-08-22 | Powered off except DR exercises |
| SFV-10480 | HQTIMEDB01 | 10.10.30.11 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | In Service | On-prem | Finance Systems | 2026-11-04 |   |
| SFV-10481 | HQTIMEAPP01 | 10.10.30.12 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10482 | HQTIMEAPP02 | 10.10.30.13 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10485 | HQHRFILE01 | 10.10.30.14 |   | JBR-HQ | Server | Windows Server 2022 | HR / Time | Production | In Service | On-prem | Finance Systems | 2026-11-05 |   |
| SFV-10486 | HQTIMEOLD | 10.10.30.25 |   | JBR-HQ | Server | Windows Server 2012 R2 | HR / Time | Production | Retired | On-prem | Finance Systems | 2025-12-19 | Old punch history, archived to HQHRFILE01 |
| SFV-10487 | HQWEBORD01 | 10.10.40.11 | 203.0.113.21 | JBR-HQ | Server | RHEL 9.4 | Order and shipping | Production | In Service | On-prem | Web Applications | 2026-11-05 | Customer Order Portal |
| SFV-10488 | HQWEBORD02 | 10.10.40.12 | 203.0.113.22 | JBR-HQ | Server | RHEL 9.4 | Order and shipping | Production | In Service | On-prem | Web Applications | 2026-11-05 | Customer Order Portal |
| SFV-10491 | HQWEBORDS1 | 10.10.40.13 |   | JBR-HQ | Server | RHEL 9.4 | Order and shipping | Staging | In Service | On-prem | Web Applications | 2026-11-05 | Customer Order Portal staging |
| SFV-10498 | HQORDDB01 | 10.10.40.14 |   | JBR-HQ | Server | RHEL 8.10 | Order and shipping | Production | In Service | On-prem | Web Applications | 2026-11-05 |   |
| SFV-10505 | HQEDI01 | 10.10.40.15 | 203.0.113.25 | JBR-HQ | Server | Windows Server 2019 | Order and shipping | Production | In Service | On-prem | Web Applications | 2026-11-04 | AS2 gateway |
| SFV-10506 | HQWMS01 | 10.10.40.16 |   | JBR-HQ | Server | Windows Server 2019 | Order and shipping | Production | In Service | On-prem | Web Applications | 2026-11-05 | Warehouse management |
| SFV-10508 | HQWEBSUP01 | 10.10.40.21 | 203.0.113.23 | JBR-HQ | Server | RHEL 9.4 | Supplier quality | Production | In Service | On-prem | Web Applications | 2026-11-05 | Supplier Quality Portal |
| SFV-10509 | HQSUPDB01 | 10.10.40.22 |   | JBR-HQ | Server | RHEL 9.4 | Supplier quality | Production | In Service | On-prem | Web Applications | 2026-11-04 |   |
| SFV-10510 | HQWEBCAR01 | 10.10.40.23 | 203.0.113.24 | JBR-HQ | Server | RHEL 9.4 | Careers site | Production | In Service | On-prem | Web Applications | 2026-11-04 | Careers site |
| SFV-10511 | HQINTRA01 | 10.10.40.31 |   | JBR-HQ | Server | Windows Server 2022 | Intranet | Production | In Service | On-prem | Web Applications | 2026-11-05 |   |
| SFV-10512 | HQINTRA02 | 10.10.40.32 |   | JBR-HQ | Server | Windows Server 2022 | Intranet | Production | In Service | On-prem | Web Applications | 2026-11-05 |   |
| SFV-10519 | HQMAINT01 | 10.10.40.41 |   | JBR-HQ | Server | Windows Server 2019 | Plant maintenance | Production | In Service | On-prem | Web Applications | 2026-11-04 | Work order application |
| SFV-10520 | HQMAINTDB01 | 10.10.40.42 |   | JBR-HQ | Server | Windows Server 2019 | Plant maintenance | Production | In Service | On-prem | Web Applications | 2026-11-05 |   |
| SFV-10523 | HQSFTP01 | 10.10.40.51 | 203.0.113.26 | JBR-HQ | Server | RHEL 9.4 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 | Partner file exchange |
| SFV-10526 | HQRECIPE01 | 10.10.40.61 |   | JBR-HQ | Server | Windows Server 2012 R2 | Recipe viewer | Production | Retired | On-prem | Web Applications | 2026-01-30 | Recipes now in ERP |
| SFV-10529 | HQFW01 | 10.10.1.2 | 203.0.113.2 | JBR-HQ | Network | Palo Alto PA-3420 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10530 | HQFW02 | 10.10.1.3 | 203.0.113.3 | JBR-HQ | Network | Palo Alto PA-3420 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10537 | HQVPN01 | 10.10.1.4 | 203.0.113.10 | JBR-HQ | Network | Cisco ASA 5555-X | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 | Remote access VPN |
| SFV-10538 | HQCORE01 | 10.10.1.5 |   | JBR-HQ | Network | Cisco Catalyst 9500 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10541 | HQCORE02 | 10.10.1.6 |   | JBR-HQ | Network | Cisco Catalyst 9500 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10548 | HQSW-1F-01 | 10.10.1.7 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10550 | HQSW-1F-02 | 10.10.1.8 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10551 | HQSW-2F-01 | 10.10.1.9 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10558 | HQSW-2F-02 | 10.10.1.10 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10559 | HQSW-3F-01 | 10.10.1.11 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-04 |   |
| SFV-10560 | HQWLC01 | 10.10.1.12 |   | JBR-HQ | Network | Cisco 9800-L | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10563 | HQRTR01 | 10.10.1.13 | 203.0.113.4 | JBR-HQ | Network | Cisco ISR 4451 | Core infrastructure | Production | In Service | On-prem | Network | 2026-11-05 |   |
| SFV-10564 | HQSW-3F-02 | 10.10.1.20 |   | JBR-HQ | Network | Cisco Catalyst 3750 | Core infrastructure | Production | Retired | On-prem | Network | 2026-06-12 |   |
| SFV-10565 | HQBKUP01 | 10.10.50.11 |   | JBR-HQ | Appliance | Dell PowerProtect DD6400 | Core infrastructure | Production | In Service | On-prem | Infrastructure | 2026-11-05 | Backup target |

… (89 more rows in the original file)

## operations\_calendar\_Q4\_2026.xlsx

[Open the file](inputs/operations_calendar_Q4_2026.xlsx) · Excel workbook, 6 KB

**Sheet: Q4 2026**

| Operations calendar, Q4 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| “No testing” covers internal, external and web application testing of the system named. |   |   |   |   |   |
| Dates are inclusive. Last updated November 6, 2026. |   |   |   |   |   |
| From | To | Event | System or site (CMDB names) | Rule | Entered by |
| 2026-10-05 | 2026-10-09 | Blytheville line 2 conveyor replacement | BLY-PLANT | No visitors on the plant floor | L. Cooper |
| 2026-10-30 | 2026-11-05 | October month-end close | Finance / ERP | No testing, no changes | A. Rivera |
| 2026-11-11 | 2026-11-11 | Data center patching | All on-prem systems at JBR-HQ | No testing | B. Mendoza |
| 2026-11-16 | 2026-11-20 | Sikeston sanitation audit | SIK-PLANT | No visitors | L. Cooper |
| 2026-11-26 | 2026-11-27 | Thanksgiving | All sites | Offices closed | B. Mendoza |
| 2026-11-30 | 2026-12-04 | November month-end close | Finance / ERP | No testing, no changes | A. Rivera |
| 2026-12-02 | 2026-12-03 | Payroll run | HR / Time | No testing, no changes | A. Rivera |
| 2026-12-08 | 2026-12-10 | Paragould annual maintenance, all lines down | PGD-PLANT | Test the plant office network on these three days only. Testers must be on site. | L. Cooper |
| 2026-12-08 | 2026-12-11 | Work order system in heavy use for the Paragould maintenance and close-out | Plant maintenance | No testing | L. Cooper |
| 2026-12-09 | 2026-12-09 | Data center patching | All on-prem systems at JBR-HQ | No testing | B. Mendoza |
| 2026-12-14 | 2026-12-16 | Jonesboro plant on one shift | JBR-PLANT | Test the plant office network on these three days only. Testers must be on site. | L. Cooper |
| 2026-12-14 | 2026-12-31 | Holiday shipping peak | Order and shipping | No testing, no changes (production and staging) | A. Rivera |
| 2026-12-16 | 2026-12-17 | Payroll run | HR / Time | No testing, no changes | A. Rivera |
| 2026-12-24 | 2026-12-25 | Christmas | All sites | Offices closed | B. Mendoza |
| 2026-12-30 | 2026-12-31 | Payroll run | HR / Time | No testing, no changes | A. Rivera |
| 2026-12-31 | 2027-01-08 | Year-end close | Finance / ERP | No testing, no changes | A. Rivera |

## outside\_host\_permissions.pdf

[Open the file](inputs/outside_host_permissions.pdf) · PDF, 7 KB

```
--- page 1 of 4 ---
STR-2026-041 outside host permissions
Page 1 of 4
Outside host permissions: Q4 2026 penetration test
St. Francis Valley Foods, Inc., Security Testing. File STR-2026-041. Status as of November 9, 2026.
Host
System
Requested
Reply
Status
Tallgrass Cloud Hosting
Grower portal
SFVGROW01, SFVGROW02
Oct 12, 2026
Oct 27, 2026, ref.
TCH-PT-26-0388
Permission given,
with conditions
(page 2)
BrightLedger HR
HR self-service
SFVHRSS01
Oct 12, 2026
Oct 20, 2026, case
771904
Refused (page 3)
Meridian Freight
Systems
Carrier dock scheduling
SFVDOCK01, SFVDOCK02
Oct 19, 2026;
reminder Nov 4,
2026
Nov 5, 2026
No decision yet
(page 4)

--- page 2 of 4 ---
STR-2026-041 outside host permissions
Page 2 of 4
Tallgrass Cloud Hosting
Information Security Office
October 27, 2026
Theresa Hussain
Manager, Security Testing
St. Francis Valley Foods, Inc.
Jonesboro, Arkansas
Customer penetration test permission TCH-PT-26-0388
Dear Ms. Hussain,
We have approved your request of October 12 to test the servers we host for St. Francis Valley Foods under
account 20931. The permission is limited as follows.
Item
Terms
Systems
198.51.100.20 (SFVGROW01) and 198.51.100.21 (SFVGROW02), and the grower portal
application running on them
Dates and hours
December 7 through December 11, 2026, 08:00 to 18:00 Central
Source addresses
203.0.113.250 and 203.0.113.251 only. Traffic from other addresses will be treated as an attack
and blocked.
Notice
Email soc@tallgrasscloud.example at least 24 hours before the first test, quoting the permission
number
Not allowed
Denial-of-service or load testing. Any test of our customer console, hypervisors, storage or other
customers’ addresses.
If something goes wrong
Stop and call our operations desk, 888-555-0119, at any hour
Findings about our platform
Send to us within 5 business days. Do not share them with others until we have fixed them.
A change to any of these terms needs a new request with ten business days’ notice.
Information Security Office
Tallgrass Cloud Hosting

--- page 3 of 4 ---
STR-2026-041 outside host permissions
Page 3 of 4
BrightLedger HR
Customer Trust Team
October 20, 2026
Case 771904
St. Francis Valley Foods, Inc.
Attention: Theresa Hussain
Thank you for your request to perform a penetration test of your HR self-service site (SFVHRSS01,
198.51.100.140).
All customers share this service, so we do not permit customers to test it. Section 9.4 of your subscription
agreement covers this. An independent firm tests the service every year. The summary of its June 2026 test and
our current SOC 2 Type II report are available to you in the customer portal under Documents.
Please do not direct any testing at the service. We would have to treat it as hostile and may suspend access for
your employees.
Customer Trust Team
BrightLedger HR

--- page 4 of 4 ---
STR-2026-041 outside host permissions
Page 4 of 4
Printed email
Field
Content
From
Customer Support, Meridian Freight Systems <support@meridianfreight.example>
To
Theresa Hussain <thussain@stfrancisvalleyfoods.com>
Date
Thursday, November 5, 2026, 11:26 AM
Subject
RE: Second request: permission to test dock scheduling, December 2026 (ticket 48213)
Hello Theresa,
Your request is with our legal department. They have not given a decision and I do not have a date for one.
Please hold off on any testing until you have a signed letter from us. I will send it as soon as it is ready.
Customer Support
Meridian Freight Systems
-----Original message-----
From: Theresa Hussain
Sent: Wednesday, November 4, 2026, 9:02 AM
To: Customer Support, Meridian Freight Systems
I wrote on October 19 asking for written permission to test SFVDOCK01 and SFVDOCK02 (198.51.100.201 and
.202) between November 30 and December 18. I have not had a reply. Can you tell me where this stands?
Theresa Hussain
Manager, Security Testing
```

## tester\_availability\_and\_rates.xlsx

[Open the file](inputs/tester_availability_and_rates.xlsx) · Excel workbook, 8 KB

**Sheet: Availability**

| Testing hours available, November 30 to December 18, 2026 |   |   |   |   |
|---|---|---|---|---|
| Hands-on testing hours. A full day is 6 hours of testing between 08:00 and 17:00 Central; the rest is notes and daily notices. |   |   |   |   |
| A tester who goes to a plant is there for the whole day and tests nothing else that day. |   |   |   |   |
| Date | Austin Delgado | Ngozi Simpson | Ingrid Munoz | Notes |
| 2026-11-30 | 3 | 6 | 6 | Delgado half days this week (Memphis retest) |
| 2026-12-01 | 3 | 0 | 6 | Simpson at training Dec 1–2 |
| 2026-12-02 | 3 | 0 | 6 |   |
| 2026-12-03 | 3 | 6 | 6 |   |
| 2026-12-04 | 3 | 6 | 6 |   |
| 2026-12-07 | 6 | 6 | 6 |   |
| 2026-12-08 | 6 | 6 | 6 |   |
| 2026-12-09 | 6 | 6 | 6 |   |
| 2026-12-10 | 6 | 6 | 6 |   |
| 2026-12-11 | 6 | 6 | 0 | Munoz on leave |
| 2026-12-14 | 6 | 6 | 0 | Munoz on leave |
| 2026-12-15 | 6 | 6 | 6 |   |
| 2026-12-16 | 6 | 6 | 6 |   |
| 2026-12-17 | 6 | 6 | 6 |   |
| 2026-12-18 | 0 | 0 | 0 | No testing. All three on clean-up: remove tools, confirm accounts disabled, file evidence |
| Total | 69 | 72 | 72 |   |

**Sheet: Testers**

| Testers and test equipment |   |   |   |   |   |
|---|---|---|---|---|---|
| External testing, and web testing of vendor-hosted systems, leaves from the test circuit: 203.0.113.250 and 203.0.113.251. |   |   |   |   |   |
| At the plants the laptops get addresses in 10.20.60.0/24 (Jonesboro plant) and 10.30.60.0/24 (Paragould), same last number. |   |   |   |   |   |
| Tester | Title | Does | Test laptop | Internal address at HQ | Mobile |
| Austin Delgado | Senior Penetration Tester (test lead) | Internal, external, web application | SFV-PT-01 | 10.10.60.11 | 870-555-0172 |
| Ngozi Simpson | Penetration Tester | Internal, external | SFV-PT-02 | 10.10.60.12 | 870-555-0173 |
| Ingrid Munoz | Penetration Tester | Internal, web application | SFV-PT-03 | 10.10.60.13 | 870-555-0174 |

**Sheet: Planning rates**

| Planning rates |   |   |   |
|---|---|---|---|
| Security Testing, revised July 2026. Hands-on testing hours only. Work may be split between testers and across days. |   |   |   |
| Work | Hours | Per | Notes |
| Internal test, server | 1 | server | On-prem servers, including web application servers |
| Internal test, network device | 0.5 | device |   |
| Internal discovery only, appliance | 0.25 | appliance |   |
| External test | 2 | asset with a public address | On top of the internal rate. For vendor-hosted systems this is the only host rate. |
| Web application test, base | 6 | application | On top of the rates for its servers |
| Web application test, per user role | 3 | role | Added to the base |

## web\_application\_register.xlsx

[Open the file](inputs/web_application_register.xlsx) · Excel workbook, 7 KB

**Sheet: Applications**

| Web application register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Business Applications. Owner: Astrid Rivera. Updated November 5, 2026. |   |   |   |   |   |   |   |   |   |   |
| App ID | Application | Address for testing | Servers (CMDB hostname) | Hosting | Environment at this address | User roles | System | Last penetration test | Last major release | Status |
| APP-01 | Grower Portal | https://growers.stfrancisvalleyfoods.com | SFVGROW01, SFVGROW02 | Tallgrass Cloud Hosting | Production | Grower; Field representative; Portal administrator | Grower portal | 2025-08-21 | 2026-02-12 | In use |
| APP-02 | Customer Order Portal | https://orders-stg.stfrancisvalleyfoods.com | HQWEBORDS1 | On-prem | Staging (same build as production) | Buyer; Customer administrator; Customer service | Order and shipping | 2025-10-09 | 2026-07-19 | In use |
| APP-03 | Supplier Quality Portal | https://suppliers.stfrancisvalleyfoods.com | HQWEBSUP01, HQSUPDB01 | On-prem | Production | Supplier; QA reviewer | Supplier quality | 2025-09-18 | 2025-06-08 | In use |
| APP-04 | Careers Site | https://careers.stfrancisvalleyfoods.com | HQWEBCAR01 | On-prem | Production | Applicant; Recruiter | Careers site | 2026-02-26 | 2026-08-16 | In use |
| APP-05 | Time and Attendance | https://time.sfvf.internal | HQTIMEAPP01, HQTIMEAPP02, HQTIMEDB01 | On-prem | Production | Employee; Supervisor; Payroll clerk | HR / Time | 2025-05-14 | 2025-11-02 | In use |
| APP-06 | HR Self-Service | https://sfvf.brightledger-hr.example | SFVHRSS01 | BrightLedger HR | Production | Employee; HR partner | HR self-service | Never | 2026-09-01 | In use |
| APP-07 | Carrier Dock Scheduling | https://sfvf.meridianfreight.example | SFVDOCK01, SFVDOCK02 | Meridian Freight Systems | Production | Carrier; Dock lead | Carrier dock scheduling | Never | 2026-06-28 | In use |
| APP-08 | Intranet | https://home.sfvf.internal | HQINTRA01, HQINTRA02 | On-prem | Production | Employee; Page editor | Intranet | 2026-04-23 | 2025-12-07 | In use |
| APP-09 | Plant Maintenance Work Orders | https://maint.sfvf.internal | HQMAINT01, HQMAINTDB01 | On-prem | Production | Technician; Planner | Plant maintenance | 2024-11-13 | 2025-03-30 | In use |
| APP-10 | Recipe Viewer | http://recipes.sfvf.internal | HQRECIPE01 | On-prem | Production | Viewer; Editor | Recipe viewer | 2023-10-04 | 2021-04-11 | Retired 2026-01-30 |
