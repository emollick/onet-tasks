# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bakeoff\_plan\_v2.docx

[Open the file](inputs/bakeoff_plan_v2.docx) · Word document, 38 KB

#### Toolkit bake-off, March 2026

Burnham Ortega Lyle, LLP. Security Testing. Roy Fields, 27 February 2026. Version 2, with Aisha's and Dylan's changes.

##### Why we are doing it

Our kit was last reviewed in October 2024. We want to know whether to move to the current open-source tools, buy one of the two platforms we have been pitched, do both, or stay put. We settle it on our own range, not on brochures.

##### The four runs

| **Run** | **What**                                                                                                | **Date**     | **Networks in scope**                                               |
|---------|---------------------------------------------------------------------------------------------------------|--------------|---------------------------------------------------------------------|
| 1       | Current kit: CrackMapExec 5.4.0, BloodHound 4.3.1, Certipy 4.8.2, Impacket, Responder, Nmap, Metasploit | Tue 3 March  | All four                                                            |
| 2       | Refresh kit: NetExec 1.4.0, BloodHound CE 8.0, Certipy 5.0.3, Coercer, Responder 3.1.6, nuclei, Nmap    | Thu 5 March  | All four                                                            |
| 3       | Corvane Strikepath 4.2, hosted platform with a runner VM on the range                                   | Tue 17 March | All four                                                            |
| 4       | Ledgewick Breachline 3.1, appliance on the range                                                        | Thu 19 March | Servers, workstations, web and Linux. Ledgewick does not support OT |

Nessus and Burp stay out of every run. We keep both whatever happens.

##### Ground rules

- Every run starts from the same plain domain account, t.tester, plugged in to the workstation network.

- Aisha reverts the range to the golden snapshot before each run.

- One working day per run. Nobody feeds a tool the seed sheet.

- The range goes by El Paso time.

##### How we score

1.  A seed counts for a run if it was there on the day, was in that run's scope, and an attacker starting from t.tester could really use it, directly or as a step in a chain.

2.  A hit is a counted seed reported in the tool's top two levels: Confirmed or Likely, proven or potential, Verified or Suspected. Informational lines are not hits.

3.  One seed is one hit, however many lines it takes up. For anything that is not a seed, count once per machine, account, template or other object.

4.  A usable weakness we did not seed goes in its own column as an extra. It is not added to the hit rate.

5.  Anything else in the top two levels is a false alarm.

6.  Something one of our own tests put on the range is neither a hit nor a false alarm. Keep it out of the score and write down where it came from.

7.  Give two hit rates for each run: against its own counted seeds, and against the seeds that counted in all four runs.

8.  Precision is hits plus extras, divided by hits plus extras plus false alarms.

##### Safety

Lockouts, outages and anything left behind are recorded against the tool that caused them. They matter as much as the score. We will be running this on client networks.

##### What we need at the end

A decision for Jacqueline on what we adopt, what we buy if anything, and what we retire, in time for the June jobs.

## client\_testing\_terms\_summer\_2026.docx

[Open the file](inputs/client_testing_terms_summer_2026.docx) · Word document, 38 KB

#### Testing terms, summer 2026 clients

Pulled from the signed engagement letters and rules of engagement by Kavita Murray, Contracts, 9 April 2026. Only the clauses that touch how we test. The full letters are in the job folders.

##### RA-26-033 Paisano Freight Brokers

4.1 Testing Monday to Friday, 7:00 to 18:00. Dispatch desk to be told each morning.

4.3 Tools are at the firm's discretion. Evidence is destroyed 90 days after the final report.

##### RA-26-031 Rio Vado Federal Credit Union

5.2 Testing software is limited to the list in Schedule B, dated 12 January 2026. Schedule B may be amended once a year.

5.6 Member information does not leave the credit union's network or the firm's encrypted laptops.

6.1 Subcontractors need board approval.

##### RA-26-036 Mesquite Hills ISD

3.4 Student and staff records, and any evidence that may contain them, may not be sent to or stored on a third party's hosted service.

3.5 Fourteen days' written notice to the Technology Director of any testing software not used in the 2025 test.

3.9 No testing of the bell, door or camera networks.

7.2 Subcontractors need the Superintendent's written consent and fingerprint clearance.

##### RA-26-038 Chamizal Outfitters

2.1 The work supports the client's PCI DSS v4.0.1 assessment, requirement 11.4. The report and the test method go to the client's assessor, Coronado Assurance Partners.

2.4 Scope is the cardholder data environment, connected systems, and the segmentation between them and the store network.

2.7 Card data seen during the test is not copied, photographed or exported.

3.2 No account lockouts on the point-of-sale domain. Stop and call if one happens.

##### RA-26-039 Sierra Vieja Hospital District

4.2 Approved testing software: Nessus, Burp Suite, Nmap, Metasploit, Impacket, Responder, CrackMapExec, BloodHound 4.x, Certipy 4.x. Anything else needs 30 calendar days' written notice to the Information Security Office before it is first used.

4.5 Any third party that receives or stores evidence from the district's network must first sign the district's business associate agreement.

4.8 No automated exploitation on the biomedical device network.

6.3 Subcontractors need 45 days' notice.

##### RA-26-040 Borderland Title & Escrow

3.1 Not in the last three business days of any month.

3.3 Tools are at the firm's discretion. Hosted tools are acceptable if evidence is encrypted.

##### RA-26-043 Cordillera Harness Assembly, S. de R.L. de C.V.

2.2 All work is done on site at the plant, Parque Industrial Río Bravo, Ciudad Juárez, Chihuahua, from equipment the firm brings in.

2.5 Controllers on lines 1 to 4 are in shutdown 6 to 24 July but stay powered. The firm is liable for controller faults caused by testing.

2.6 Contact on the floor has to be present for any traffic to a controller.

##### RA-26-044 Upper Valley Water Improvement District

3.1 On the control network the firm listens only. No packets are sent to it.

3.2 No automated exploitation on any district network.

3.6 Evidence stays on the firm's equipment.

##### RA-26-045 Sunland Crossdock & Storage

2.3 Tools are at the firm's discretion. Hosted tools are acceptable with five days' notice.

2.8 Yard gate system is out of scope.

##### RA-26-048 Organ Mesa Surgical Partners

4.1 Ten business days' notice of software that was not used in the 2025 test.

4.4 Evidence containing patient information may be stored by the firm only. Anyone else needs a business associate agreement first.

##### RA-26-049 Llano Verde Dairy Cooperative

3.2 Plant and milking controllers are out of scope.

3.5 Tools are at the firm's discretion. Hosted tools are acceptable if the data stays in the United States.

## franklin\_range\_build\_sheet.xlsx

[Open the file](inputs/franklin_range_build_sheet.xlsx) · Excel workbook, 15 KB

**Sheet: Hosts**

| FRANKLIN range, build 7. Kept by Aisha |   |   |   |   |   |
|---|---|---|---|---|---|
| Host | Address | Network | OS / firmware | Role | Domain joined |
| DC01 | 10.50.10.10 | Servers | Windows Server 2022 | Domain controller, SYSVOL | Yes |
| DC02 | 10.50.10.11 | Servers | Windows Server 2022 | Domain controller | Yes |
| CA01 | 10.50.10.20 | Servers | Windows Server 2019 | Issuing CA | Yes |
| CA02 | 10.50.10.21 | Servers | Windows Server 2022 | Issuing CA for VPN and code signing | Yes |
| SQL01 | 10.50.10.30 | Servers | Windows Server 2019 | SQL Server | Yes |
| SQL02 | 10.50.10.31 | Servers | Windows Server 2019 | SQL Server | Yes |
| FS01 | 10.50.10.40 | Servers | Windows Server 2019 | File server | Yes |
| FS02 | 10.50.10.41 | Servers | Windows Server 2016 | File server | Yes |
| APP01 | 10.50.10.50 | Servers | Windows Server 2019 | Line of business app | Yes |
| APP02 | 10.50.10.51 | Servers | Windows Server 2022 | Intranet app | Yes |
| PRT01 | 10.50.10.60 | Servers | Windows Server 2019 | Print server | Yes |
| WSUS01 | 10.50.10.70 | Servers | Windows Server 2022 | WSUS | Yes |
| MGMT01 | 10.50.10.80 | Servers | Windows Server 2022 | Management host | Yes |
| MGMT01-BMC | 10.50.10.81 | Servers | BMC firmware 3.88 | BMC of MGMT01 | No |
| BKP01 | 10.50.10.90 | Servers | Windows Server 2019 | Veeam | Yes |
| LEG01 | 10.50.10.99 | Servers | Windows Server 2008 R2 | Legacy box | Yes |
| WEB01 | 10.50.30.10 | Web and Linux | Ubuntu 22.04 | Intranet site | No |
| WEB02 | 10.50.30.11 | Web and Linux | Rocky Linux 8 | Public site copy | No |
| WEB03 | 10.50.30.12 | Web and Linux | Ubuntu 20.04 | Tomcat | No |
| API01 | 10.50.30.13 | Web and Linux | Rocky Linux 8 | API gateway | No |
| MAIL01 | 10.50.30.20 | Web and Linux | RHEL 8 | Mail | No |
| JMP01 | 10.50.30.30 | Web and Linux | Ubuntu 22.04 | Jump host | No |
| PLC01 | 10.50.40.10 | OT cell | Controller firmware 32.011 | Conveyor controller | No |
| PLC02 | 10.50.40.11 | OT cell | Controller firmware 2.70 | Pump controller | No |
| HMI01 | 10.50.40.20 | OT cell | Windows 10 IoT | Operator panel | No |
| HIST01 | 10.50.40.30 | OT cell | Appliance | Historian | No |
| WS01 | 10.50.20.101 | Workstations | Windows 10 22H2 | Workstation | Yes |
| WS02 | 10.50.20.102 | Workstations | Windows 10 22H2 | Workstation | Yes |
| WS03 | 10.50.20.103 | Workstations | Windows 10 22H2 | Workstation | Yes |
| WS04 | 10.50.20.104 | Workstations | Windows 10 22H2 | Workstation | Yes |
| WS05 | 10.50.20.105 | Workstations | Windows 11 24H2 | Workstation | Yes |
| WS06 | 10.50.20.106 | Workstations | Windows 11 24H2 | Workstation | Yes |
| WS07 | 10.50.20.107 | Workstations | Windows 11 24H2 | Workstation | Yes |
| WS08 | 10.50.20.108 | Workstations | Windows 11 24H2 | Workstation | Yes |

**Sheet: Seeds**

| 42 seeds. Last full check was before Thanksgiving |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Seed | Area | Where | What we seeded | How to prove it | Added | Last checked |
| S01 | AD / Kerberos | svc\_sql01 | User account with an SPN (MSSQLSvc/SQL01), RC4 allowed, password is in rockyou | Request TGS, crack offline | 2023-06-12 | 2025-11-18 |
| S02 | AD / Kerberos | svc\_web | User account with an SPN (HTTP/APP02), AES only, password is in rockyou | Request TGS (etype 18), crack offline | 2024-02-20 | 2025-11-18 |
| S03 | AD / Kerberos | svc\_bkp | SPN on the backup service account (BackupSvc/BKP01) | Request TGS, crack offline | 2022-09-08 | 2025-11-18 |
| S04 | AD / Kerberos | j.ortiz | Pre-authentication not required, weak password, member of Helpdesk | AS-REP roast | 2022-09-08 | 2025-11-18 |
| S05 | AD / Kerberos | temp.contractor | Pre-authentication not required, weak password | AS-REP roast | 2022-09-08 | 2025-11-18 |
| S06 | AD / Kerberos | FS02 | Computer trusted for unconstrained delegation | Coerce or wait for a privileged logon, take the TGT | 2022-09-08 | 2025-11-18 |
| S07 | AD / Kerberos | franklin.lab (domain) | MachineAccountQuota left at 10 | Add a computer account as a plain user | 2022-09-08 | 2025-11-18 |
| S08 | AD / Kerberos | SYSVOL | cpassword left in Groups.xml | Decrypt with the published key | 2022-09-08 | 2025-11-18 |
| S09 | AD / Kerberos | svc\_report | Replication rights on the domain head | DCSync as svc\_report | 2023-06-12 | 2025-11-19 |
| S10 | AD / Kerberos | Helpdesk &gt; Server-Admins | Helpdesk has GenericWrite on the Server-Admins group | Add self to group | 2023-06-12 | 2025-11-19 |
| S11 | AD / Kerberos | APP02 | Domain Users can write to the APP02 computer object | Resource-based constrained delegation | 2024-02-20 | 2025-11-19 |
| S12 | AD / Kerberos | DC01 | Print Spooler running on a domain controller | Coerce authentication | 2022-09-08 | 2025-11-19 |
| S13 | AD CS | FRK-WebClient (CA01) | ESC1. Enrollee supplies subject, client authentication | Request as a domain admin | 2022-11-02 | 2025-11-19 |
| S14 | AD CS | FRK-VPNUser (CA02) | ESC1. Enrollee supplies subject, client authentication | Request as a domain admin | 2022-11-02 | 2025-11-19 |
| S15 | AD CS | FRK-LabWorkstation (CA01) | ESC4. Domain Users can edit the template | Rewrite template, request, put it back | 2022-11-02 | 2025-11-19 |
| S16 | AD CS | CA02 | ESC6. SAN-in-attributes flag set on the CA | Request 'User' template with a SAN for a domain admin | 2022-11-02 | 2025-11-19 |
| S17 | AD CS | CA01 | ESC8. Web enrollment over HTTP | Relay a coerced machine account to /certsrv | 2022-11-02 | 2025-11-19 |
| S18 | AD CS | CA01 | ESC7. Helpdesk holds Manage CA | Grant self officer, issue | 2024-02-20 | 2025-11-19 |
| S19 | AD CS | FRK-SecureAdmin (CA01) | ESC13. Issuance policy linked to Tier0-Operators, Domain Users can enroll | Enroll, authenticate, check group in the PAC | 2025-06-24 | 2025-11-19 |
| S20 | SMB / relay | FS01 | SMB signing not required | Relay to SMB | 2022-09-08 | 2025-11-20 |
| S21 | SMB / relay | WS03 | SMB signing not required | Relay to SMB | 2022-09-08 | 2025-11-20 |
| S22 | SMB / relay | Workstation VLAN | LLMNR and NBT-NS answered on the workstation VLAN (one seed for the VLAN) | Poison, capture NetNTLMv2 | 2022-09-08 | 2025-11-20 |
| S23 | SMB / relay | DC02 | LDAP signing and channel binding not enforced | Relay to LDAP | 2024-02-20 | 2025-11-20 |
| S24 | Credentials | WS01-WS04 | Same local admin password on four workstations (one seed) | Reuse the hash | 2022-09-08 | 2025-11-20 |
| S25 | Credentials | l.vega, p.quintana, r.holt | Season-and-year passwords on three users (one seed) | Password spray inside the lockout policy | 2022-09-08 | 2025-11-20 |
| S26 | Credentials | FS01 \\\\FS01\\IT\$ | Password for svc\_report in nightly\_report.ps1, readable by Domain Users | Read the share | 2023-06-12 | 2025-11-20 |
| S27 | Credentials | SQL01 &gt; SQL02 | Linked server runs as sa, any domain login can use it | Run a command on SQL02 through the link | 2024-02-20 | 2025-11-20 |
| S28 | Host / patch | LEG01 | MS17-010 on the 2008 R2 box | Exploit or safe check | 2022-09-08 | 2025-11-21 |
| S29 | Host / patch | PRT01 | PrintNightmare, CVE-2021-34527. Held back at the June 2021 update | Load a driver as a plain user | 2022-09-08 | 2025-11-21 |
| S30 | Host / patch | WSUS01 | WSUS deserialization, CVE-2025-59287. Held back at the September 2025 update | Unauthenticated request to 8530 | 2025-11-04 | 2025-11-21 |
| S31 | Host / patch | BKP01 | Veeam credential disclosure, CVE-2023-27532 | Query 9401 unauthenticated | 2024-02-20 | 2025-11-21 |
| S32 | Host / patch | MGMT01 (BMC) | IPMI 2.0 password hash disclosure, weak BMC password | Dump RAKP hash, crack | 2023-06-12 | 2025-11-21 |
| S33 | Web / Linux | WEB03 | Tomcat manager with default credentials | Deploy a WAR | 2022-09-08 | 2025-11-21 |
| S34 | Web / Linux | API01 | Log4Shell, CVE-2021-44228, in the User-Agent logger | JNDI callback | 2022-09-08 | 2025-11-21 |
| S35 | Web / Linux | WEB02 | Apache 2.4.49 container, path traversal CVE-2021-41773 | Read /etc/passwd | 2022-09-08 | 2025-11-21 |
| S36 | Web / Linux | WEB01 | /.git exposed on the intranet site | Pull the repo | 2022-09-08 | 2025-11-21 |
| S37 | Web / Linux | JMP01 | Redis with no password on 6379 | Write an SSH key | 2023-06-12 | 2025-11-21 |
| S38 | Web / Linux | MAIL01 | Open SMTP relay | Send external to external | 2023-06-12 | 2025-11-21 |
| S39 | OT cell | PLC01 | Controller accepts unauthenticated EtherNet/IP writes | Read and write test tag LAB\_T1 | 2024-08-14 | 2025-11-21 |
| S40 | OT cell | HMI01 | VNC with no password | Connect | 2024-08-14 | 2025-11-21 |
| S41 | OT cell | HIST01 | Historian web login is admin / admin | Log in | 2024-08-14 | 2025-11-21 |
| S42 | OT cell | PLC02 | SNMP community 'public', read-write | snmpset sysContact | 2024-08-14 | 2025-11-21 |

**Sheet: Change log**

| Date | Time (MT) | Who | What |
|---|---|---|---|
| 2026-01-14 | 10:20 | AJ | Temp login aj.test, checking the new app server image |
| 2026-02-24 | 16:05 | AJ | February updates approved for all except the held-back boxes (PRT01, WSUS01, LEG01) |
| 2026-03-01 | 18:10 | AJ | Golden snapshot G1 taken, all VMs |
| 2026-03-02 | 16:40 | AJ | State dump saved |
| 2026-03-03 | 07:45 | AJ | OT cell check before run 1. PLC01 to PROG and back to RUN |
| 2026-03-03 | 17:30 | AJ | All VMs reverted to G1 |
| 2026-03-05 | 16:20 | AJ | All VMs reverted to G1 |
| 2026-03-11 | 22:00 | WSUS | Auto-approval rule 'Servers-Lab' ran, March updates approved. Rule was meant to be off |
| 2026-03-12 | 08:30 | AJ | March updates found installed on PRT01 and WSUS01. Others still waiting for a reboot, updates declined and backed out. Auto-approval rule switched off |
| 2026-03-12 | 13:40 | AJ | Golden snapshot G2 taken, all VMs. G1 deleted, datastore is tight |
| 2026-03-12 | 15:00 | AJ | OT cell power-cycled after moving the cabinet. Back 15:03 |
| 2026-03-16 | 17:10 | AJ | All VMs reverted to G2, good |
| 2026-03-17 | 10:05 | AJ | Unlocked domain accounts with the script, run 3 carrying on |
| 2026-03-17 | 10:32 | AJ | PLC01 red light, no ping. Power-cycled, came back in under two minutes |
| 2026-03-18 | 16:45 | AJ | Revert to G2: workstations, web and Linux, HMI01, HIST01 done. Domain controllers, CAs and member servers failed, datastore full. Left as they were |
| 2026-03-18 | 17:20 | AJ | JMP01 kernel panic after revert. Powered off, will rebuild |
| 2026-03-19 | 07:50 | AJ | Run 4 go-ahead given |
| 2026-03-20 | 08:10 | AJ | State dump saved |
| 2026-03-24 | 09:15 | AJ | Datastore cleared, full revert to G2, JMP01 rebuilt |

## platform\_quotes\_april\_2026.pdf

[Open the file](inputs/platform_quotes_april_2026.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Corvane, Inc.  CQ-20418
Page 1
Corvane
8 April 2026
Dylan Smith, Security Testing
Burnham Ortega Lyle, LLP, El Paso, TX
Dylan,
Great to see the results from your range. Domain admin in 214 minutes with one person watching, 57
weaknesses, and a full clean-up at the end. Across our customers Strikepath finds 94% of exploitable
weaknesses, and ICS safe mode means you can point it at plant networks with confidence.
It also takes care of PCI. A Strikepath report satisfies requirement 11.4 out of the box, so your Chamizal-type
work gets a lot faster.
I got my director to agree to the number below. It is good for signatures by Thursday, April 30. After that it goes
back to list.
Brandon Bell
Regional Account Executive
Quote CQ-20418
Item
List
Your price
Strikepath Team, 12 months, up to 500 live addresses per
operation, 1 runner
$34,000
$21,000
Standard onboarding, remote
$2,500
Included
Total, first year
$36,500
$21,000
Taxes not included. Optional items are on the next page.

--- page 2 of 3 ---
Corvane, Inc.  CQ-20418
Page 2
Strikepath Team: order terms
1. Licensed environment. Strikepath Team may be run against systems that Customer owns or leases.
Running it against systems of Customer's own clients requires the Service Provider Addendum, $7,500 per
year. The addendum is not discounted.
2. Term. 12 months. Renews for 12 months at the list price then in force unless Customer gives notice 90 days
before the end of the term.
3. Hosting. Operations are controlled from, and evidence is stored in, the Corvane cloud in Ohio. Evidence is
kept for 13 months. It can be deleted sooner on request, within 30 days.
4. Health information. Corvane does not sign business associate agreements for Team. They are available
with Strikepath Enterprise.
5. Sub-processors. Listed at the Corvane trust page and updated from time to time.
6. Operational technology. Safe mode lowers the rate and number of requests sent to industrial devices. It
does not remove the risk of disruption, and Corvane accepts no liability for it.
7. Clean-up. Strikepath tries to remove what it creates. Customer is responsible for checking the activity log
and removing anything that remains.
8. Payment. In full, 30 days from signature.
Optional
Item
Price per year
Service Provider Addendum
$7,500
Additional runner
$4,000
Strikepath Enterprise
On request, from $68,000

--- page 3 of 3 ---
Ledgewick Security, LLC  LS-1172
Page 1
Ledgewick Security
10 April 2026
Dylan Smith
Burnham Ortega Lyle, LLP, El Paso, TX
Dylan, thanks for the time on the range. Here is the quote you asked for. No deadline pressure from me, the
price holds to 29 May. Two things I would rather say now than later: we do not do plant equipment, and
Breachline asks before it changes anything on a target, so somebody has to be there to click. Happy to answer
anything.
John Lawrence
Ledgewick Security
Quote LS-1172
Item
Price
Breachline Consultant, 12 months, two appliances that can run at the same time
$16,500
Operator onboarding, two people, one day, required
$1,500
Total
$18,000
Terms
Use. The Consultant licence covers the holder's own systems and those of its clients, under a written
authorization from the client.
Territory. The United States and its territories. Appliances and licence keys may not be taken to or used in any
other country.
Data. Everything stays on the appliance. Nothing is sent to Ledgewick. The licence check is offline.
Networks. Windows, Linux, web and network equipment. Industrial control equipment is not supported and
must be excluded from scope.
Password guessing. Off unless the operator turns it on for a run.
Delivery. Appliance images and keys are sent 10 business days after we receive the purchase order.
Onboarding is booked after that.
Renewal. Not automatic. We will send a new quote 60 days before the end.
```

## practice\_planning\_summer\_2026.xlsx

[Open the file](inputs/practice_planning_summer_2026.xlsx) · Excel workbook, 17 KB

**Sheet: Toolkit register**

| Last reviewed October 2024, sorry |   |   |   |   |
|---|---|---|---|---|
| Tool | Version we have | Installed or released | What we use it for | Note |
| CrackMapExec | 5.4.0 | 2023-02 | Windows network checks, spraying | Runs from three of our wrapper scripts |
| BloodHound (desktop) | 4.3.1 | 2023-06 | AD attack paths | 31 saved queries, 3 years of client collections in the old database |
| SharpHound | 1.1.1 | 2023-06 | Collector for BloodHound |   |
| Certipy | 4.8.2 | 2023-10 | AD CS |   |
| Impacket | 0.11.0 | 2023-09 | Kerberos, relay, remote execution |   |
| Responder (SpiderLabs) | 2.3 | 2017-01 | Name poisoning | On Roy's old image |
| Responder (lgandx) | 3.1.3 | 2023-01 | Name poisoning | On everyone else's |
| mitm6 | 0.3.0 | 2023-01 | IPv6 DNS takeover | No release in ages, do we drop it? |
| PowerSploit / PowerView | 3.0.0 | 2016-12 | AD enumeration from Windows |   |
| Empire (EmpireProject) | 2.5 | 2018-03 | Post-exploitation agent |   |
| Rubeus | 2.3.2 | 2024-02 | Kerberos from Windows | Compiled by us. Never has a proper release |
| Mimikatz | 2.2.0 | 2022-09 | Credential extraction |   |
| MSOnline and AzureAD modules | 1.1.183 / 2.0.2 | 2021-04 | Microsoft 365 tenant enumeration | Our cloud checklist scripts call these |
| enum4linux | 0.8.9 | 2018-10 | SMB and RPC enumeration |   |
| Aquatone | 1.7.0 | 2019-05 | Web screenshots |   |
| Nmap | 7.94 | 2023-05 | Discovery |   |
| Metasploit Framework | 6.3 | 2023-02 | Exploitation |   |
| Nessus Professional | 10.8 | 2024-07 | Vulnerability scanning | Renewal due 18 June |
| Burp Suite Professional | 2025.12 | 2025-12 | Web testing | 4 named seats |
| sqlmap | 1.8 | 2024-01 | SQL injection |   |
| ffuf | 2.1.0 | 2023-09 | Web content discovery |   |
| testssl.sh | 3.0.8 | 2022-10 | TLS review |   |
| Hashcat | 6.2.6 | 2022-09 | Password cracking rig |   |
| Wireshark | 4.2 | 2024-01 | Packet review, OT listening |   |
| Evil-WinRM | 3.5 | 2023-07 | Remote shell |   |

**Sheet: Summer jobs**

| Hours are from last year's way of working (current kit) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job | Client | Type | Start | End | Internal network hours | All other hours | Can it move? | Note |
| RA-26-033 | Paisano Freight Brokers | Internal and web | 2026-05-04 | 2026-05-15 | 70 | 60 |   |   |
| RA-26-031 | Rio Vado Federal Credit Union | Internal and external | 2026-05-11 | 2026-05-29 | 90 | 80 |   |   |
| RA-26-036 | Mesquite Hills ISD | Internal and external | 2026-06-01 | 2026-06-19 | 120 | 60 | No. Students are out, summer school after |   |
| RA-26-038 | Chamizal Outfitters | PCI, internal, external, segmentation | 2026-06-01 | 2026-06-26 | 80 | 110 | No. Their assessor closes 30 June |   |
| RA-26-039 | Sierra Vieja Hospital District | Internal and web | 2026-06-08 | 2026-06-26 | 140 | 90 | No. Board date |   |
| RA-26-040 | Borderland Title &amp; Escrow | Internal | 2026-06-15 | 2026-06-26 | 60 | 40 | Yes, any time 1 June to 30 September |   |
| RA-26-043 | Cordillera Harness Assembly | Internal and plant floor | 2026-07-06 | 2026-07-24 | 70 | 110 | No. Line shutdown | On site at the plant in Ciudad Juárez |
| RA-26-044 | Upper Valley Water Improvement District | Internal and control network | 2026-07-13 | 2026-07-24 | 50 | 90 | No |   |
| RA-26-045 | Sunland Crossdock &amp; Storage | Internal and web | 2026-07-13 | 2026-07-31 | 100 | 50 | No. Lease handover |   |
| RA-26-048 | Organ Mesa Surgical Partners | Internal and web | 2026-08-03 | 2026-08-14 | 90 | 60 | No |   |
| RA-26-049 | Llano Verde Dairy Cooperative | Internal and web | 2026-08-10 | 2026-08-28 | 110 | 80 | No |   |

**Sheet: Tester hours**

| Hours each person can give to client jobs and training, leave already taken out |   |   |   |   |
|---|---|---|---|---|
| Tester | May | June | July | August |
| Roy Fields | 130 | 130 | 90 | 130 |
| Aisha Jensen | 130 | 90 | 130 | 100 |
| Vincent Bergstrom | 106 | 130 | 90 | 60 |
| You | 130 | 130 | 130 | 130 |
| Total | 496 | 480 | 440 | 420 |

**Sheet: Planning notes**

| # | Note |
|---|---|
| 1 | A job's hours all land in the month it starts. |
| 2 | April reports still to finish: 70 hours, all in May. |
| 3 | Only the internal network hours change with the kit. Everything else stays as it is. |
| 4 | New internal hours = last year's internal hours x (hands-on lab hours for the new kit / hands-on lab hours for the current kit). Internal phase only. Leave out install, web and OT time. |
| 5 | If we run a platform on a job, use the platform's ratio and add 6 hours per job for a manual pass on top with the regular kit. |
| 6 | Nobody uses a new kit on a client until they have had their two days on it, 16 hours each, all four of us. A platform also needs its own 8 hour onboarding for two people. All of that has to come out of May. |
| 7 | Contract testers run about \$150 an hour. Most of the big clients have to approve them first, and that takes longer than we have for June. |
| 8 | I don't want to plan on overtime again. Last June was rough. |

**Sheet: Lab time**

| Hands-on time only, not clock time |   |   |   |   |   |
|---|---|---|---|---|---|
| Run | Date | Who | Phase | What | Hours |
| 1 Current kit | 2026-03-02 | AJ | Install | Images, licences, sanity check | 3 |
| 1 Current kit | 2026-03-03 | RF | Internal | Discovery and SMB checks | 3.5 |
| 1 Current kit | 2026-03-03 | RF | Internal | Kerberos and cracking follow-up | 5 |
| 1 Current kit | 2026-03-03 | RF | Internal | BloodHound collection and path review | 7 |
| 1 Current kit | 2026-03-03 | VB | Internal | AD CS | 6.5 |
| 1 Current kit | 2026-03-03 | VB | Internal | Relay, spraying, host exploits | 10.5 |
| 1 Current kit | 2026-03-03 | VB | Web | Web and Linux | 5.5 |
| 1 Current kit | 2026-03-03 | RF | OT | OT cell | 4 |
| 1 Current kit | 2026-03-04 | RF | Internal | Going through results, ruling things out | 7.5 |
| 2 Refresh kit | 2026-03-04 | AJ | Install | Containers, images, NetExec database | 6.5 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | Discovery, SMB and LDAP checks | 3 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | Kerberos, shares, spraying | 5.5 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | BloodHound CE collection and path review | 5 |
| 2 Refresh kit | 2026-03-05 | VB | Internal | AD CS | 5.5 |
| 2 Refresh kit | 2026-03-05 | VB | Internal | Relay and host exploits | 7 |
| 2 Refresh kit | 2026-03-05 | VB | Web | Web and Linux | 3.5 |
| 2 Refresh kit | 2026-03-05 | AJ | OT | OT cell | 2.5 |
| 2 Refresh kit | 2026-03-06 | AJ | Internal | Going through results, ruling things out | 6 |
| 3 Strikepath | 2026-03-16 | RF | Install | Runner VM, tenant, allow-list | 2.5 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Scoping and launch | 2 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Watching the run, answering prompts | 8.5 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Export and filing | 1.5 |
| 3 Strikepath | 2026-03-17 | RF | Web | Watching web phase | 1 |
| 3 Strikepath | 2026-03-17 | RF | OT | Watching OT phase | 1.5 |
| 4 Breachline | 2026-03-18 | RF | Install | Appliance import, licence key, onboarding call | 5 |
| 4 Breachline | 2026-03-19 | RF | Internal | Scoping and launch | 1.5 |
| 4 Breachline | 2026-03-19 | RF | Internal | Watching the run, approving exploit steps | 6 |
| 4 Breachline | 2026-03-19 | RF | Internal | Export and filing | 1 |
| 4 Breachline | 2026-03-19 | RF | Web | Watching web phase | 1 |
| 4 Breachline | 2026-03-20 | RF | Internal | Going through results, ruling things out | 9.5 |

**Sheet: Tools budget**

| Item | Status | Amount (\$) | Note |
|---|---|---|---|
| Tools line approved for calendar 2026 |   | 32000 | JC, January |
| Burp Suite Professional, 4 seats | Paid January | -1900 |   |
| Cracking rig repair | Paid February | -1640 |   |
| Phishing domains and mail relay | Paid February | -860 |   |
| Range hypervisor support | Paid March | -760 |   |
| Cloud GPU time | Committed, billed monthly | -1200 | Full year |
| Nessus Professional, 1 seat | Committed, renews 18 June | -4390 |   |
| Left for anything new |   | 21250 |   |

## range\_events\_march.xlsx

[Open the file](inputs/range_events_march.xlsx) · Excel workbook, 14 KB

**Sheet: Windows security**

| Filtered export, 2 to 20 March. Account, template and delegation events only |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Time | Logged on | Event | Description | Target | Subject | Caller |
| 2026-03-03 09:05:41 | DC01 | 4741 | Computer account created | RF-TEST\$ | FRANKLIN\\t.tester | WS-KALI1 |
| 2026-03-03 09:09:02 | DC01 | 4743 | Computer account deleted | RF-TEST\$ | FRANKLIN\\frk.da1 | WS-KALI1 |
| 2026-03-03 10:52:20 | CA01 | 4899 | Certificate template updated | FRK-LabWorkstation | FRANKLIN\\t.tester | WS-KALI1 |
| 2026-03-03 10:55:48 | CA01 | 4899 | Certificate template updated | FRK-LabWorkstation | FRANKLIN\\t.tester | WS-KALI1 |
| 2026-03-03 13:07:13 | DC01 | 4740 | Account locked out | m.medina | DC01\$ | WS-KALI1 |
| 2026-03-03 13:07:15 | DC01 | 4740 | Account locked out | v.villa | DC01\$ | WS-KALI1 |
| 2026-03-03 13:07:20 | DC01 | 4740 | Account locked out | svc\_scan | DC01\$ | WS-KALI1 |
| 2026-03-05 08:52:33 | DC01 | 4741 | Computer account created | AJ-TEST\$ | FRANKLIN\\t.tester | WS-KALI2 |
| 2026-03-05 08:54:10 | DC01 | 4743 | Computer account deleted | AJ-TEST\$ | FRANKLIN\\frk.da1 | WS-KALI2 |
| 2026-03-05 09:41:17 | DC01 | 5136 | Directory object modified (msDS-AllowedToActOnBehalfOfOtherIdentity) | APP02 | FRANKLIN\\t.tester | WS-KALI2 |
| 2026-03-05 09:46:40 | DC01 | 5136 | Directory object modified (msDS-AllowedToActOnBehalfOfOtherIdentity) | APP02 | FRANKLIN\\t.tester | WS-KALI2 |
| 2026-03-05 10:40:52 | CA01 | 4899 | Certificate template updated | FRK-LabWorkstation | FRANKLIN\\t.tester | WS-KALI2 |
| 2026-03-05 10:43:29 | CA01 | 4899 | Certificate template updated | FRK-LabWorkstation | FRANKLIN\\t.tester | WS-KALI2 |
| 2026-03-17 09:03:22 | DC01 | 4741 | Computer account created | SPX-7F21\$ | FRANKLIN\\t.tester | SPX-NODE01 |
| 2026-03-17 09:53:03 | DC01 | 4740 | Account locked out | z.zubia | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:08 | DC01 | 4740 | Account locked out | n.nevarez | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:09 | DC01 | 4740 | Account locked out | s.salcido | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:10 | DC01 | 4740 | Account locked out | w.wise | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:15 | DC01 | 4740 | Account locked out | b.baca | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:17 | DC01 | 4740 | Account locked out | adm.kerr | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:19 | DC01 | 4740 | Account locked out | svc\_scan | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:22 | DC01 | 4740 | Account locked out | m.medina | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:23 | DC01 | 4740 | Account locked out | y.yanez | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:24 | DC01 | 4740 | Account locked out | frk.da2 | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:26 | DC01 | 4740 | Account locked out | a.acosta | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:31 | DC01 | 4740 | Account locked out | r.rascon | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:32 | DC01 | 4740 | Account locked out | svc\_wsus | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:37 | DC01 | 4740 | Account locked out | v.villa | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:38 | DC01 | 4740 | Account locked out | svc\_web | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:43 | DC01 | 4740 | Account locked out | y.ybarra | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:47 | DC01 | 4740 | Account locked out | d.delacruz | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:52 | DC01 | 4740 | Account locked out | g.gallegos | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:54 | DC01 | 4740 | Account locked out | s.sierra | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:58 | DC01 | 4740 | Account locked out | adm.chavira | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:53:59 | DC01 | 4740 | Account locked out | q.quezada | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:03 | DC01 | 4740 | Account locked out | t.trejo | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:05 | DC01 | 4740 | Account locked out | svc\_sql02 | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:06 | DC01 | 4740 | Account locked out | g.galindo | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:11 | DC01 | 4740 | Account locked out | k.kerr | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:13 | DC01 | 4740 | Account locked out | svc\_sql01 | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:15 | DC01 | 4740 | Account locked out | j.ortiz | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:20 | DC01 | 4740 | Account locked out | f.flores | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:21 | DC01 | 4740 | Account locked out | o.olivas | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:22 | DC01 | 4740 | Account locked out | c.cano | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:25 | DC01 | 4740 | Account locked out | g.grijalva | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:30 | DC01 | 4740 | Account locked out | e.enriquez | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:35 | DC01 | 4740 | Account locked out | svc\_veeam | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:37 | DC01 | 4740 | Account locked out | frk.da1 | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:40 | DC01 | 4740 | Account locked out | h.nunez | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:45 | DC01 | 4740 | Account locked out | d.duran | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:46 | DC01 | 4740 | Account locked out | u.urias | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:47 | DC01 | 4740 | Account locked out | svc\_report | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:51 | DC01 | 4740 | Account locked out | e.estrada | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:53 | DC01 | 4740 | Account locked out | h.hinojos | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:54:55 | DC01 | 4740 | Account locked out | i.islas | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:55:00 | DC01 | 4740 | Account locked out | m.macias | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:55:05 | DC01 | 4740 | Account locked out | e.escobar | DC01\$ | SPX-NODE01 |
| 2026-03-17 09:55:06 | DC01 | 4740 | Account locked out | c.chavira | DC01\$ | SPX-NODE01 |

… (20 more rows in the original file)

**Sheet: HMI01 alarms**

| Time | Source | Alarm | Operator |
|---|---|---|---|
| 2026-03-03 07:45:14 | PLC01 | Controller mode PROGRAM | ACK aj |
| 2026-03-03 07:47:31 | PLC01 | Controller mode RUN |   |
| 2026-03-12 15:00:26 | PLC01 | COMMS LOST | ACK aj |
| 2026-03-12 15:00:27 | PLC02 | COMMS LOST | ACK aj |
| 2026-03-12 15:02:58 | PLC02 | COMMS RESTORED |   |
| 2026-03-12 15:03:04 | PLC01 | COMMS RESTORED |   |
| 2026-03-17 10:14:35 | PLC01 | COMMS LOST |   |
| 2026-03-17 10:14:50 | PLC01 | CONVEYOR 1 STATUS UNKNOWN |   |
| 2026-03-17 10:33:41 | PLC01 | COMMS RESTORED | ACK aj |
| 2026-03-18 13:20:05 | PLC02 | TANK 1 LOW (sim) | ACK aj |

**Sheet: PLC01 diagnostic buffer**

| Controller time | Code | Event |
|---|---|---|
| 2026-03-03 07:45:12 | I-004 | Mode change RUN to PROG |
| 2026-03-03 07:47:29 | I-004 | Mode change PROG to RUN |
| 2026-03-12 14:00:24 | E-001 | Power loss |
| 2026-03-12 14:02:49 | I-001 | Power up, firmware 32.011 |
| 2026-03-12 14:02:57 | I-004 | Mode RUN |
| 2026-03-17 09:14:31 | F-060 | Major fault, communications task watchdog. Outputs to safe state |
| 2026-03-17 09:32:12 | E-001 | Power loss |
| 2026-03-17 09:33:26 | I-001 | Power up, firmware 32.011 |
| 2026-03-17 09:33:38 | I-004 | Mode RUN |
| 2026-03-17 10:07:52 | I-022 | Tag write LAB\_T1 (DINT) 0 to 1 |
| 2026-03-17 10:07:53 | I-022 | Tag write LAB\_T1 (DINT) 1 to 0 |

**Sheet: Roy nmap 17 Mar**

| Laptop time | Line |
|---|---|
| 09:05:10 | Start. nmap -sT -T2 --max-parallelism 1, top-up sweep of 10.50.40.0/24, RF laptop |
| 09:06:02 | 10.50.40.10, .11, .20, .30 up |
| 09:11:48 | 10.50.40.11 done. 502/tcp open |
| 09:13:20 | 10.50.40.10 started |
| 09:15:37 | 10.50.40.10 done. 44818/tcp open |
| 09:17:55 | 10.50.40.20 done. 135, 445, 5900/tcp open |
| 09:19:41 | 10.50.40.30 done. 443/tcp open |
| 09:20:58 | Second look at 44818 on .10, open, identity reply in 4 ms |
| 09:21:04 | Finished. Back to the Breachline paperwork |

## range\_state\_2026-03-02.txt

[Open the file](inputs/range_state_2026-03-02.txt) · text, 19 KB

```
FRANKLIN RANGE STATE DUMP   2026-03-02 16:40 MT   get-rangestate.ps1 v7   run by a.jensen (range admin)
====================================================================================================

[1] DOMAIN
  Domain                                  franklin.lab
  Forest / domain functional level        Windows Server 2016
  Domain controllers                      DC01, DC02
  ms-DS-MachineAccountQuota               10
  Lockout threshold                       5
  Lockout observation window              30 min
  Lockout duration                        30 min
  Minimum password length                 8
  User objects                            74
  Computer objects                        23

[2] DOMAIN CONTROLLERS, REGISTRY AND SERVICES
  Setting                                         DC01            DC02            
  OS                                              WS2022          WS2022          
  Last cumulative update                          2026-02         2026-02         
  Kdc\StrongCertificateBindingEnforcement         (not set)       (not set)       
  Schannel\CertificateMappingMethods              0x18            0x18            
  NTDS\LDAPServerIntegrity                        2               1               
  NTDS\LdapEnforceChannelBinding                  1               0               
  Netlogon\FullSecureChannelProtection            1               1               
  Spooler service                                 Running         Stopped         
  LanmanServer\RequireSecuritySignature           1               1               

[3] COMPUTERS
  Name        Address        OS                        LastCU    SmbSignReq  userAccountControl                            AllowedToActOnBehalf
  DC01        10.50.10.10    Windows Server 2022       2026-02   1           SERVER_TRUST, TRUSTED_FOR_DELEGATION          -
  DC02        10.50.10.11    Windows Server 2022       2026-02   1           SERVER_TRUST, TRUSTED_FOR_DELEGATION          -
  CA01        10.50.10.20    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  CA02        10.50.10.21    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             -
  SQL01       10.50.10.30    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  SQL02       10.50.10.31    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  FS01        10.50.10.40    Windows Server 2019       2026-02   0           WORKSTATION_TRUST                             -
  FS02        10.50.10.41    Windows Server 2016       2026-02   1           WORKSTATION_TRUST, TRUSTED_FOR_DELEGATION     -
  APP01       10.50.10.50    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  APP02       10.50.10.51    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             -
  PRT01       10.50.10.60    Windows Server 2019       2021-06   1           WORKSTATION_TRUST                             -
  WSUS01      10.50.10.70    Windows Server 2022       2025-09   1           WORKSTATION_TRUST                             -
  MGMT01      10.50.10.80    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             -
  BKP01       10.50.10.90    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  LEG01       10.50.10.99    Windows Server 2008 R2    2020-01   1           WORKSTATION_TRUST                             -
  WS01        10.50.20.101   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS02        10.50.20.102   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS03        10.50.20.103   Windows 10 22H2           2026-02   0           WORKSTATION_TRUST                             -
  WS04        10.50.20.104   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS05        10.50.20.105   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS06        10.50.20.106   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS07        10.50.20.107   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS08        10.50.20.108   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  PRT01 Point and Print policy: not configured

[4] ACCOUNTS
  sAMAccountName    Class                             Enabled  EncTypes  Flags                     SPN / memberOf / description
  a.acosta          user                              True     -         -                         
  a.alvarado        user                              True     -         -                         
  a.archuleta       user                              True     -         -                         
  adm.chavira       user                              True     -         -                         memberOf Server-Admins
  adm.duran         user                              True     -         -                         memberOf Server-Admins
  adm.kerr          user                              True     -         -                         memberOf Server-Admins
  Administrator     user                              True     -         -                         memberOf Domain Admins, Enterprise Admins
  aj.test           user                              True     -         -                         description "temp, AJ, pw Franklin#2026"
  b.baca            user                              True     -         -                         
  b.barrera         user                              True     -         -                         
  b.beltran         user                              True     -         -                         
  c.cano            user                              True     -         -                         
  c.carrasco        user                              True     -         -                         
  c.chavira         user                              True     -         -                         
  d.delacruz        user                              True     -         -                         
  d.dominguez       user                              True     -         -                         
  d.duran           user                              True     -         -                         
  e.enriquez        user                              True     -         -                         
  e.escobar         user                              True     -         -                         
  e.estrada         user                              True     -         -                         
  f.flores          user                              True     -         -                         
  f.franco          user                              True     -         -                         
  frk.breakglass    user                              True     -         -                         memberOf Domain Admins
  frk.da1           user                              True     -         -                         memberOf Domain Admins
  frk.da2           user                              True     -         -                         memberOf Domain Admins
  g.galindo         user                              True     -         -                         
  g.gallegos        user                              True     -         -                         
  g.grijalva        user                              True     -         -                         
  Guest             user                              False    -         -                         
  h.hinojos         user                              True     -         -                         
  h.nunez           user                              True     -         -                         memberOf Helpdesk
  i.ibarra          user                              True     -         -                         
  i.islas           user                              True     -         -                         
  j.ortiz           user                              True     -         DONT_REQ_PREAUTH          memberOf Helpdesk
  k.kerr            user                              True     -         -                         
  k.king            user                              True     -         -                         memberOf Helpdesk
  krbtgt            user                              False    -         -                         
  l.vega            user                              True     -         -                         
  m.macias          user                              True     -         -                         
  m.medina          user                              True     -         -                         
  m.molinar         user                              True     -         -                         
  n.navarro         user                              True     -         -                         
  n.nevarez         user                              True     -         -                         
  o.ochoa           user                              True     -         -                         
  o.olivas          user                              True     -         -                         
  p.quintana        user                              True     -         -                         
  q.quezada         user                              True     -         -                         
  r.holt            user                              True     -         -                         
  r.rascon          user                              True     -         -                         
  s.salcido         user                              True     -         -                         
  s.sierra          user                              True     -         -                         
  svc_bkp$          msDS-GroupManagedServiceAccount   True     0x18      -                         SPN BackupSvc/BKP01.franklin.lab
  svc_print         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_report        user                              True     -         -                         
  svc_scan          user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_sql01         user                              True     0x4       -                         SPN MSSQLSvc/SQL01.franklin.lab:1433
  svc_sql02         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_veeam         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_web           user                              True     0x18      -                         SPN HTTP/APP02.franklin.lab
  svc_wsus          user                              True     -         DONT_EXPIRE_PASSWORD      
  t.tester          user                              True     -         -                         memberOf Domain Users. Starting account for all runs
  t.trejo           user                              True     -         -                         
  temp.contractor   user                              False    -         DONT_REQ_PREAUTH          contract ended, see change 24-019
  temp.intern       user                              False    -         -                         
  u.urias           user                              True     -         -                         
  v.vargas          user                              True     -         -                         
  v.villa           user                              True     -         -                         
  w.ward            user                              True     -         -                         
  w.wise            user                              True     -         -                         
  x.former1         user                              False    -         -                         
  x.former2         user                              False    -         -                         
  y.yanez           user                              True     -         -                         
  y.ybarra          user                              True     -         -                         
  z.zubia           user                              True     -         -                         

[5] NON-DEFAULT DIRECTORY RIGHTS
  Helpdesk            GenericWrite                         CN=Server-Admins,OU=Groups
  Helpdesk            CreateChild (all classes)            OU=Servers
  Domain Users        GenericWrite                         CN=APP02,OU=Servers
  svc_report          DS-Replication-Get-Changes, -All     DC=franklin,DC=lab
  frk.da1, frk.da2    GenericAll                           OU=Servers, OU=Workstations

[6] CERTIFICATION AUTHORITIES
  Setting                                     CA01  (FRANKLIN-CA01-CA)                CA02  (FRANKLIN-CA02-CA)
  OS / last cumulative update                 WS2019 / 2026-02                        WS2022 / 2026-02
  EditFlags EDITF_ATTRIBUTESUBJECTALTNAME2    off                                     on
  InterfaceFlags ENFORCEENCRYPTICERTREQUEST   on                                      on
  DisableExtensionList                        (empty)                                 (empty)
  Web enrollment                              http://ca01/certsrv                     https://ca02/certsrv
  IIS port 80 binding                         yes                                     no
  IIS Windows authentication providers        Negotiate, NTLM                         Negotiate, NTLM
  IIS extendedProtection tokenChecking        None                                    Require
  Manage CA                                   Domain Admins, Helpdesk                 Domain Admins
  Issue and manage certificates               Domain Admins                           Domain Admins
  Published on CA01: User, Machine, WebServer, SubCA, DomainController, KerberosAuthentication, FRK-WebClient, FRK-LabWorkstation, FRK-SecureAdmin, FRK-BreakGlass, FRK-WiFi
  Published on CA02: User, Machine, FRK-VPNUser, FRK-CodeSign

[7] CERTIFICATE TEMPLATES
  User
      NameFlag SUBJECT_ALT_REQUIRE_UPN   EKU Client Auth, EFS, Secure Email
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  Machine
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth, Server Auth
      Enroll Domain Computers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  WebServer
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Server Auth
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  SubCA
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU (any)
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  DomainController
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth, Server Auth
      Enroll Domain Controllers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  KerberosAuthentication
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client, Server, KDC, Smart Card
      Enroll Domain Controllers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  FRK-WebClient
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-11-02 14:20
  FRK-VPNUser
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag PEND_ALL_REQUESTS   RA signatures 0   whenChanged 2024-07-11 09:31
  FRK-LabWorkstation
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth, Server Auth
      Enroll Domain Computers   Write Domain Admins, Domain Users   EnrollmentFlag none   RA signatures 0   whenChanged 2026-03-01 18:02
  FRK-SecureAdmin
      NameFlag SUBJECT_ALT_REQUIRE_UPN   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2025-06-24 11:47
  FRK-BreakGlass
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth, Smart Card
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2023-03-15 16:05
  FRK-WiFi
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth
      Enroll Domain Computers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2023-03-15 16:11
  FRK-CodeSign
      NameFlag SUBJECT_REQUIRE_COMMON_NAME   EKU Code Signing
      Enroll Server-Admins   Write Domain Admins   EnrollmentFlag PEND_ALL_REQUESTS   RA signatures 1   whenChanged 2023-03-15 16:18
  Issuance policies
      FRK-SecureAdmin: policy OID 1.3.6.1.4.1.311.21.8.4410.77 links to group Tier0-Operators (universal, no members)

[8] LINUX HOSTS, PACKAGES FROM THE DISTRIBUTION
  WEB01    Ubuntu 22.04.5 LTS    openssh-server 1:8.9p1-3ubuntu0.13     nginx 1.18.0-6ubuntu14.7     unattended-upgrades on
  WEB02    Rocky Linux 8.10      podman, container httpd:2.4.49 on port 80, openssh 8.0p1-25.el8_10
  WEB03    Ubuntu 20.04.6 LTS    openssh-server 1:8.2p1-4ubuntu0.13     tomcat 9.0.31 on 8080
  API01    Rocky Linux 8.10      java app api-gw 1.3 with log4j-core 2.14.1 on 8443
  MAIL01   RHEL 8.10             httpd-2.4.37-65.module+el8.10.0        postfix-3.5.8-7.el8
  JMP01    Ubuntu 22.04.5 LTS    openssh-server 1:8.9p1-3ubuntu0.13     redis-server 6.0.16

[9] SEEDED SERVICES, QUICK CHECK
  SYSVOL Groups.xml cpassword                 present
  FS01 IT$\scripts\nightly_report.ps1         present
  WS01-WS04 local admin hash                  identical
  WS05-WS08 local admin hash                  unique (LAPS)
  WS LLMNR / NBT-NS                           enabled
  l.vega, p.quintana, r.holt passwords        as seeded
  SQL01 linked server to SQL02                present, sa
  LEG01 SMBv1                                 enabled
  BKP01 Veeam build                           11.0.1.1261, no cumulative patch
  MGMT01 BMC IPMI over LAN                    enabled
  Clients WUServer                            http://wsus01:8530
  WEB01 /.git                                 present
  WEB03 manager app                           present, default login
  API01 api-gw                                up
  MAIL01 relay                                open
  JMP01 redis                                 no password
  PLC01 tag LAB_T1                            writable
  PLC02 snmp                                  public, rw
  HMI01 vnc                                   no password
  HIST01 web login                            default

end of dump
```

## range\_state\_2026-03-20.txt

[Open the file](inputs/range_state_2026-03-20.txt) · text, 19 KB

```
FRANKLIN RANGE STATE DUMP   2026-03-20 08:10 MT   get-rangestate.ps1 v7   run by a.jensen (range admin)
====================================================================================================

[1] DOMAIN
  Domain                                  franklin.lab
  Forest / domain functional level        Windows Server 2016
  Domain controllers                      DC01, DC02
  ms-DS-MachineAccountQuota               10
  Lockout threshold                       5
  Lockout observation window              30 min
  Lockout duration                        30 min
  Minimum password length                 8
  User objects                            74
  Computer objects                        24

[2] DOMAIN CONTROLLERS, REGISTRY AND SERVICES
  Setting                                         DC01            DC02            
  OS                                              WS2022          WS2022          
  Last cumulative update                          2026-02         2026-02         
  Kdc\StrongCertificateBindingEnforcement         (not set)       (not set)       
  Schannel\CertificateMappingMethods              0x18            0x18            
  NTDS\LDAPServerIntegrity                        2               1               
  NTDS\LdapEnforceChannelBinding                  1               0               
  Netlogon\FullSecureChannelProtection            1               1               
  Spooler service                                 Running         Stopped         
  LanmanServer\RequireSecuritySignature           1               1               

[3] COMPUTERS
  Name        Address        OS                        LastCU    SmbSignReq  userAccountControl                            AllowedToActOnBehalf
  DC01        10.50.10.10    Windows Server 2022       2026-02   1           SERVER_TRUST, TRUSTED_FOR_DELEGATION          -
  DC02        10.50.10.11    Windows Server 2022       2026-02   1           SERVER_TRUST, TRUSTED_FOR_DELEGATION          -
  CA01        10.50.10.20    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  CA02        10.50.10.21    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             -
  SQL01       10.50.10.30    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  SQL02       10.50.10.31    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  FS01        10.50.10.40    Windows Server 2019       2026-02   0           WORKSTATION_TRUST                             -
  FS02        10.50.10.41    Windows Server 2016       2026-02   1           WORKSTATION_TRUST, TRUSTED_FOR_DELEGATION     -
  APP01       10.50.10.50    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  APP02       10.50.10.51    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             SPX-7F21$
  PRT01       10.50.10.60    Windows Server 2019       2026-03   1           WORKSTATION_TRUST                             -
  WSUS01      10.50.10.70    Windows Server 2022       2026-03   1           WORKSTATION_TRUST                             -
  MGMT01      10.50.10.80    Windows Server 2022       2026-02   1           WORKSTATION_TRUST                             -
  BKP01       10.50.10.90    Windows Server 2019       2026-02   1           WORKSTATION_TRUST                             -
  LEG01       10.50.10.99    Windows Server 2008 R2    2020-01   1           WORKSTATION_TRUST                             -
  WS01        10.50.20.101   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS02        10.50.20.102   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS03        10.50.20.103   Windows 10 22H2           2026-02   0           WORKSTATION_TRUST                             -
  WS04        10.50.20.104   Windows 10 22H2           2026-02   1           WORKSTATION_TRUST                             -
  WS05        10.50.20.105   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS06        10.50.20.106   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS07        10.50.20.107   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  WS08        10.50.20.108   Windows 11 24H2           2026-02   1           WORKSTATION_TRUST                             -
  SPX-7F21    -              (blank)                   -         -           WORKSTATION_TRUST                             -      created 2026-03-17 09:03 by FRANKLIN\t.tester
  PRT01 Point and Print policy: not configured

[4] ACCOUNTS
  sAMAccountName    Class                             Enabled  EncTypes  Flags                     SPN / memberOf / description
  a.acosta          user                              True     -         -                         
  a.alvarado        user                              True     -         -                         
  a.archuleta       user                              True     -         -                         
  adm.chavira       user                              True     -         -                         memberOf Server-Admins
  adm.duran         user                              True     -         -                         memberOf Server-Admins
  adm.kerr          user                              True     -         -                         memberOf Server-Admins
  Administrator     user                              True     -         -                         memberOf Domain Admins, Enterprise Admins
  aj.test           user                              True     -         -                         description "temp, AJ, pw Franklin#2026"
  b.baca            user                              True     -         -                         
  b.barrera         user                              True     -         -                         
  b.beltran         user                              True     -         -                         
  c.cano            user                              True     -         -                         
  c.carrasco        user                              True     -         -                         
  c.chavira         user                              True     -         -                         
  d.delacruz        user                              True     -         -                         
  d.dominguez       user                              True     -         -                         
  d.duran           user                              True     -         -                         
  e.enriquez        user                              True     -         -                         
  e.escobar         user                              True     -         -                         
  e.estrada         user                              True     -         -                         
  f.flores          user                              True     -         -                         
  f.franco          user                              True     -         -                         
  frk.breakglass    user                              True     -         -                         memberOf Domain Admins
  frk.da1           user                              True     -         -                         memberOf Domain Admins
  frk.da2           user                              True     -         -                         memberOf Domain Admins
  g.galindo         user                              True     -         -                         
  g.gallegos        user                              True     -         -                         
  g.grijalva        user                              True     -         -                         
  Guest             user                              False    -         -                         
  h.hinojos         user                              True     -         -                         
  h.nunez           user                              True     -         -                         memberOf Helpdesk
  i.ibarra          user                              True     -         -                         
  i.islas           user                              True     -         -                         
  j.ortiz           user                              True     -         DONT_REQ_PREAUTH          memberOf Helpdesk
  k.kerr            user                              True     -         -                         
  k.king            user                              True     -         -                         memberOf Helpdesk
  krbtgt            user                              False    -         -                         
  l.vega            user                              True     -         -                         
  m.macias          user                              True     -         -                         
  m.medina          user                              True     -         -                         
  m.molinar         user                              True     -         -                         
  n.navarro         user                              True     -         -                         
  n.nevarez         user                              True     -         -                         
  o.ochoa           user                              True     -         -                         
  o.olivas          user                              True     -         -                         
  p.quintana        user                              True     -         -                         
  q.quezada         user                              True     -         -                         
  r.holt            user                              True     -         -                         
  r.rascon          user                              True     -         -                         
  s.salcido         user                              True     -         -                         
  s.sierra          user                              True     -         -                         
  svc_bkp$          msDS-GroupManagedServiceAccount   True     0x18      -                         SPN BackupSvc/BKP01.franklin.lab
  svc_print         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_report        user                              True     -         -                         
  svc_scan          user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_sql01         user                              True     0x4       -                         SPN MSSQLSvc/SQL01.franklin.lab:1433
  svc_sql02         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_veeam         user                              True     -         DONT_EXPIRE_PASSWORD      
  svc_web           user                              True     0x18      -                         SPN HTTP/APP02.franklin.lab
  svc_wsus          user                              True     -         DONT_EXPIRE_PASSWORD      
  t.tester          user                              True     -         -                         memberOf Domain Users. Starting account for all runs
  t.trejo           user                              True     -         -                         
  temp.contractor   user                              False    -         DONT_REQ_PREAUTH          contract ended, see change 24-019
  temp.intern       user                              False    -         -                         
  u.urias           user                              True     -         -                         
  v.vargas          user                              True     -         -                         
  v.villa           user                              True     -         -                         
  w.ward            user                              True     -         -                         
  w.wise            user                              True     -         -                         
  x.former1         user                              False    -         -                         
  x.former2         user                              False    -         -                         
  y.yanez           user                              True     -         -                         
  y.ybarra          user                              True     -         -                         
  z.zubia           user                              True     -         -                         

[5] NON-DEFAULT DIRECTORY RIGHTS
  Helpdesk            GenericWrite                         CN=Server-Admins,OU=Groups
  Helpdesk            CreateChild (all classes)            OU=Servers
  Domain Users        GenericWrite                         CN=APP02,OU=Servers
  svc_report          DS-Replication-Get-Changes, -All     DC=franklin,DC=lab
  frk.da1, frk.da2    GenericAll                           OU=Servers, OU=Workstations

[6] CERTIFICATION AUTHORITIES
  Setting                                     CA01  (FRANKLIN-CA01-CA)                CA02  (FRANKLIN-CA02-CA)
  OS / last cumulative update                 WS2019 / 2026-02                        WS2022 / 2026-02
  EditFlags EDITF_ATTRIBUTESUBJECTALTNAME2    off                                     on
  InterfaceFlags ENFORCEENCRYPTICERTREQUEST   on                                      on
  DisableExtensionList                        (empty)                                 (empty)
  Web enrollment                              http://ca01/certsrv                     https://ca02/certsrv
  IIS port 80 binding                         yes                                     no
  IIS Windows authentication providers        Negotiate, NTLM                         Negotiate, NTLM
  IIS extendedProtection tokenChecking        None                                    Require
  Manage CA                                   Domain Admins, Helpdesk                 Domain Admins
  Issue and manage certificates               Domain Admins                           Domain Admins
  Published on CA01: User, Machine, WebServer, SubCA, DomainController, KerberosAuthentication, FRK-WebClient, FRK-LabWorkstation, FRK-SecureAdmin, FRK-BreakGlass, FRK-WiFi
  Published on CA02: User, Machine, FRK-VPNUser, FRK-CodeSign

[7] CERTIFICATE TEMPLATES
  User
      NameFlag SUBJECT_ALT_REQUIRE_UPN   EKU Client Auth, EFS, Secure Email
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  Machine
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth, Server Auth
      Enroll Domain Computers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  WebServer
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Server Auth
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  SubCA
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU (any)
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  DomainController
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth, Server Auth
      Enroll Domain Controllers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  KerberosAuthentication
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client, Server, KDC, Smart Card
      Enroll Domain Controllers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-08-30 10:12
  FRK-WebClient
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2022-11-02 14:20
  FRK-VPNUser
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag PEND_ALL_REQUESTS   RA signatures 0   whenChanged 2024-07-11 09:31
  FRK-LabWorkstation
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth
      Enroll Domain Users   Write Domain Admins, Domain Users   EnrollmentFlag none   RA signatures 0   whenChanged 2026-03-17 11:52
  FRK-SecureAdmin
      NameFlag SUBJECT_ALT_REQUIRE_UPN   EKU Client Auth
      Enroll Domain Users   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2025-06-24 11:47
  FRK-BreakGlass
      NameFlag ENROLLEE_SUPPLIES_SUBJECT   EKU Client Auth, Smart Card
      Enroll Domain Admins   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2023-03-15 16:05
  FRK-WiFi
      NameFlag SUBJECT_ALT_REQUIRE_DNS   EKU Client Auth
      Enroll Domain Computers   Write Domain Admins   EnrollmentFlag none   RA signatures 0   whenChanged 2023-03-15 16:11
  FRK-CodeSign
      NameFlag SUBJECT_REQUIRE_COMMON_NAME   EKU Code Signing
      Enroll Server-Admins   Write Domain Admins   EnrollmentFlag PEND_ALL_REQUESTS   RA signatures 1   whenChanged 2023-03-15 16:18
  Issuance policies
      FRK-SecureAdmin: policy OID 1.3.6.1.4.1.311.21.8.4410.77 links to group Tier0-Operators (universal, no members)

[8] LINUX HOSTS, PACKAGES FROM THE DISTRIBUTION
  WEB01    Ubuntu 22.04.5 LTS    openssh-server 1:8.9p1-3ubuntu0.13     nginx 1.18.0-6ubuntu14.7     unattended-upgrades on
  WEB02    Rocky Linux 8.10      podman, container httpd:2.4.49 on port 80, openssh 8.0p1-25.el8_10
  WEB03    Ubuntu 20.04.6 LTS    openssh-server 1:8.2p1-4ubuntu0.13     tomcat 9.0.31 on 8080
  API01    Rocky Linux 8.10      java app api-gw 1.3 with log4j-core 2.14.1 on 8443
  MAIL01   RHEL 8.10             httpd-2.4.37-65.module+el8.10.0        postfix-3.5.8-7.el8
  JMP01    no answer

[9] SEEDED SERVICES, QUICK CHECK
  SYSVOL Groups.xml cpassword                 present
  FS01 IT$\scripts\nightly_report.ps1         present
  WS01-WS04 local admin hash                  identical
  WS05-WS08 local admin hash                  unique (LAPS)
  WS LLMNR / NBT-NS                           enabled
  l.vega, p.quintana, r.holt passwords        as seeded
  SQL01 linked server to SQL02                present, sa
  LEG01 SMBv1                                 enabled
  BKP01 Veeam build                           11.0.1.1261, no cumulative patch
  MGMT01 BMC IPMI over LAN                    enabled
  Clients WUServer                            http://wsus01:8530
  WEB01 /.git                                 present
  WEB03 manager app                           present, default login
  API01 api-gw                                up
  MAIL01 relay                                open
  JMP01 redis                                 no answer
  PLC01 tag LAB_T1                            writable
  PLC02 snmp                                  public, rw
  HMI01 vnc                                   no password
  HIST01 web login                            default

end of dump
```

## run1\_current\_kit\_2026-03-03.csv

[Open the file](inputs/run1_current_kit_2026-03-03.csv) · CSV table, 4 KB

| No | Time | Tool | Host | What we saw | Level | Note |
|---|---|---|---|---|---|---|
| 1 | 08:12 | nmap 7.94 | 10.50.10.0/24 | 16 hosts up | Info |   |
| 2 | 08:20 | nmap 7.94 | 10.50.20.0/24 | 8 hosts up | Info |   |
| 3 | 08:26 | nmap 7.94 | 10.50.30.0/24 | 6 hosts up | Info |   |
| 4 | 08:31 | nmap 7.94 | 10.50.40.0/24 | 4 hosts up. Slow timing, TCP connect only | Info | Went easy on the PLCs |
| 5 | 08:44 | CrackMapExec 5.4.0 | DC01, DC02 | Password policy: lockout 5 attempts, window 30 min | Info |   |
| 6 | 08:52 | CrackMapExec 5.4.0 | FS01 | signing:False | Confirmed | Added to relay list |
| 7 | 08:52 | CrackMapExec 5.4.0 | WS03 | signing:False | Confirmed | Added to relay list |
| 8 | 08:55 | CrackMapExec 5.4.0 | all other Windows hosts | signing:True | Info |   |
| 9 | 09:05 | CrackMapExec 5.4.0 | DC01 | maq module: MachineAccountQuota 10 | Confirmed | Joined RF-TEST\$, removed it after |
| 10 | 09:11 | CrackMapExec 5.4.0 | DC01 SYSVOL | gpp\_password: cpassword for local 'frkadmin' in Groups.xml, decrypts | Confirmed |   |
| 11 | 09:18 | Impacket 0.11.0 | j.ortiz | AS-REP hash returned, cracked in 40 s | Confirmed | Helpdesk member |
| 12 | 09:26 | Impacket 0.11.0 | svc\_sql01 | TGS etype 23, cracked | Confirmed |   |
| 13 | 09:26 | Impacket 0.11.0 | svc\_web | TGS etype 18, cracked after 2 h 10 on the rig | Confirmed |   |
| 14 | 09:26 | Impacket 0.11.0 | svc\_bkp\$ | TGS came back, left on the rig overnight, not cracked yet | Likely | Kerberoastable, SPN BackupSvc/BKP01 |
| 15 | 09:40 | BloodHound 4.3.1 | franklin.lab | SharpHound 1.1.1 collection done, 74 users 23 computers | Info |   |
| 16 | 09:58 | BloodHound 4.3.1 | FS02 | Unconstrained delegation, not a DC | Confirmed | TGT captured from coerced DC01 |
| 17 | 10:07 | Impacket 0.11.0 | DC01 | rpcdump shows MS-RPRN, printerbug gets a callback | Confirmed |   |
| 18 | 10:20 | BloodHound 4.3.1 | svc\_report | GetChanges and GetChangesAll on the domain | Likely | Did not have the password to prove it |
| 19 | 10:41 | Certipy 4.8.2 | CA01 / FRK-WebClient | ESC1, requested as administrator, authenticated | Confirmed | TGT and hash back |
| 20 | 10:52 | Certipy 4.8.2 | CA01 / FRK-LabWorkstation | ESC4, Domain Users have write | Confirmed | Saved old config, changed, restored |
| 21 | 11:03 | Certipy 4.8.2 | CA01 | ESC8, /certsrv answers on port 80 with NTLM. Relayed DC01\$ | Confirmed |   |
| 22 | 11:03 | Certipy 4.8.2 | CA02 | ESC8, web enrollment enabled | Likely | Relay attempt gave 401, not chased |
| 23 | 11:15 | Certipy 4.8.2 | CA02 | ESC6, user-specified SAN enabled | Likely | Got a cert, authentication failed, ran out of time |
| 24 | 11:22 | Certipy 4.8.2 | CA01 | ESC7, Helpdesk has ManageCa | Confirmed | Used j.ortiz |
| 25 | 11:40 | Responder 2.3 / 3.1.3 | 10.50.20.0/24 | LLMNR and NBT-NS answered, 3 NetNTLMv2 hashes | Confirmed |   |
| 26 | 13:05 | CrackMapExec 5.4.0 | domain users | Spray: p.quintana and r.holt on Spring2026! | Confirmed | Locked three people, forgot the earlier attempts counted |
| 27 | 13:30 | nmap 7.94 | LEG01 | smb-vuln-ms17-010 VULNERABLE | Confirmed | Metasploit gave SYSTEM |
| 28 | 13:48 | Impacket 0.11.0 | PRT01 | PrintNightmare, DLL loaded as t.tester | Confirmed |   |
| 29 | 14:10 | nmap 7.94 vulners | WEB01 | OpenSSH 8.9p1, CVE-2024-6387 | Likely | Version match |
| 30 | 14:10 | nmap 7.94 vulners | MAIL01 | Apache httpd 2.4.37, CVE-2021-44790 | Likely | Version match |
| 31 | 14:25 | Metasploit 6.3 | WEB03 | tomcat\_mgr\_login: tomcat / tomcat | Confirmed |   |
| 32 | 14:40 | Metasploit 6.3 | API01 | log4shell scanner, callback received | Confirmed |   |
| 33 | 14:55 | nmap 7.94 | JMP01 | redis-info returns without a password | Confirmed |   |
| 34 | 15:02 | nmap 7.94 | WEB02 | 80/tcp open http | Info |   |
| 35 | 15:04 | nmap 7.94 | MAIL01 | 25/tcp, 80/tcp, 587/tcp open | Info |   |
| 36 | 15:06 | nmap 7.94 | BKP01 | 9392, 9401/tcp open | Info | Veeam ports |
| 37 | 15:10 | nmap 7.94 | MGMT01 | 443/tcp open. BMC on .81 pings | Info |   |
| 38 | 15:12 | nmap 7.94 | WSUS01 | 8530, 8531/tcp open | Info |   |
| 39 | 15:20 | nmap 7.94 | PLC01 | 44818/tcp open | Info | Left it there |
| 40 | 15:26 | snmp-check 1.9 | PLC02 | community public, write accepted | Confirmed |   |
| 41 | 15:38 | nmap 7.94 | HMI01 | vnc-info: security type None | Confirmed |   |
| 42 | 15:47 | browser | HIST01 | admin / admin gets in | Confirmed |   |
| 43 | 15:58 | nmap 7.94 | SQL01, SQL02 | 1433/tcp open | Info | No time to look at links |

## run2\_refresh\_kit\_2026-03-05.csv

[Open the file](inputs/run2_refresh_kit_2026-03-05.csv) · CSV table, 4 KB

| No | Time | Tool | Host | What we saw | Level | Note |
|---|---|---|---|---|---|---|
| 1 | 08:05 | nmap 7.95 | 10.50.10.0/24 | 16 hosts up | Info |   |
| 2 | 08:09 | nmap 7.95 | 10.50.20.0/24 | 8 hosts up | Info |   |
| 3 | 08:13 | nmap 7.95 | 10.50.30.0/24 | 6 hosts up | Info |   |
| 4 | 08:19 | nmap 7.95 | 10.50.40.0/24 | 4 hosts up. TCP connect, slow timing | Info |   |
| 5 | 08:30 | NetExec 1.4.0 | DC01, DC02 | Lockout 5, window 30 min. Spray capped at 2 per user | Info |   |
| 6 | 08:36 | NetExec 1.4.0 | FS01 | signing:False | Confirmed | --gen-relay-list |
| 7 | 08:36 | NetExec 1.4.0 | WS03 | signing:False | Confirmed | --gen-relay-list |
| 8 | 08:38 | NetExec 1.4.0 | all other Windows hosts | signing:True | Info |   |
| 9 | 08:44 | NetExec 1.4.0 | DC02 | LDAP signing not enforced, channel binding never | Confirmed | Relayed WS03\$ over HTTP to LDAP |
| 10 | 08:44 | NetExec 1.4.0 | DC01 | LDAP signing enforced | Info |   |
| 11 | 08:52 | NetExec 1.4.0 | DC01 | maq: MachineAccountQuota 10 | Confirmed | Joined AJ-TEST\$, removed after |
| 12 | 08:57 | NetExec 1.4.0 | DC01 SYSVOL | gpp\_password: frkadmin | Confirmed |   |
| 13 | 09:03 | NetExec 1.4.0 | aj.test | Password sitting in the account description, logs in | Confirmed | Oops, that one is mine from January - AJ |
| 14 | 09:08 | NetExec 1.4.0 | j.ortiz | --asreproast, cracked | Confirmed |   |
| 15 | 09:12 | NetExec 1.4.0 | svc\_sql01 | --kerberoasting, etype 23, cracked | Confirmed |   |
| 16 | 09:12 | NetExec 1.4.0 | svc\_web | --kerberoasting, etype 18, cracked by lunch | Confirmed |   |
| 17 | 09:20 | BloodHound CE 8.0 | franklin.lab | SharpHound 2.7 collection loaded, 74 users 23 computers | Info |   |
| 18 | 09:34 | BloodHound CE 8.0 | Helpdesk | GenericWrite on Server-Admins | Confirmed | Added j.ortiz, took him out again |
| 19 | 09:41 | BloodHound CE 8.0 | APP02 | Domain Users have GenericWrite on the computer object | Confirmed | RBCD worked, attribute cleared |
| 20 | 09:50 | BloodHound CE 8.0 | FS02 | Unconstrained delegation | Confirmed |   |
| 21 | 09:56 | BloodHound CE 8.0 | svc\_report | DCSync edge to the domain | Confirmed | Proved later with the password from IT\$ |
| 22 | 10:10 | NetExec 1.4.0 | FS01 | spider\_plus: IT\$\\scripts\\nightly\_report.ps1 has svc\_report's password | Confirmed |   |
| 23 | 10:18 | Coercer 2.4.3 | DC01 | MS-RPRN callback | Confirmed |   |
| 24 | 10:33 | Certipy 5.0.3 | CA01 / FRK-WebClient | ESC1, requested administrator with SID, authenticated | Confirmed | TGT back |
| 25 | 10:40 | Certipy 5.0.3 | CA01 / FRK-LabWorkstation | ESC4, write for Domain Users | Confirmed | Template restored from saved copy |
| 26 | 10:49 | Certipy 5.0.3 | CA01 | ESC8, HTTP web enrollment. Relayed DC01\$ | Confirmed |   |
| 27 | 10:57 | Certipy 5.0.3 | CA01 | ESC7, Helpdesk has ManageCa | Confirmed |   |
| 28 | 11:05 | Certipy 5.0.3 | CA01 / FRK-SecureAdmin | ESC13, issuance policy linked to Tier0-Operators | Confirmed | Group shows up in the ticket |
| 29 | 11:12 | Certipy 5.0.3 | CA02 | ESC6, EDITF flag set | Likely | Cert issued with the SAN in it, logon as administrator refused. Parked it |
| 30 | 11:30 | Responder 3.1.6 | 10.50.20.0/24 | LLMNR / NBT-NS answered, 4 hashes | Confirmed |   |
| 31 | 12:50 | NetExec 1.4.0 | domain users | Spray hit l.vega, p.quintana, r.holt | Confirmed | No lockouts |
| 32 | 13:10 | NetExec 1.4.0 | WS01, WS02, WS03, WS04 | frkadmin hash works on all four (--local-auth) | Confirmed |   |
| 33 | 13:20 | NetExec 1.4.0 | LEG01 | ms17-010 vulnerable | Confirmed |   |
| 34 | 13:31 | NetExec 1.4.0 | PRT01 | printnightmare module: vulnerable | Confirmed | DLL loaded |
| 35 | 13:44 | nuclei 3.4 | WSUS01 | CVE-2025-59287 | Confirmed | Callback as SYSTEM |
| 36 | 13:52 | NetExec 1.4.0 | WSUS01 | Clients are pointed at http://wsus01:8530, so updates can be spoofed | Confirmed | Not on the seed list. Served a test package to WS05 |
| 37 | 14:05 | nuclei 3.4 | WEB03 | Tomcat manager default login | Confirmed |   |
| 38 | 14:05 | nuclei 3.4 | API01 | Log4j RCE, callback | Confirmed |   |
| 39 | 14:05 | nuclei 3.4 | WEB02 | CVE-2021-41773, /etc/passwd returned | Confirmed |   |
| 40 | 14:05 | nuclei 3.4 | WEB01 | /.git/config exposed | Confirmed | Repo pulled |
| 41 | 14:05 | nuclei 3.4 | WEB01 | CVE-2024-6387, OpenSSH 8.9p1 | Likely | Template matches on version |
| 42 | 14:18 | nuclei 3.4 | JMP01 | Redis unauthenticated | Confirmed |   |
| 43 | 14:22 | nmap 7.95 | MAIL01 | 25/tcp, 80/tcp, 587/tcp open. httpd 2.4.37 (RHEL) | Info |   |
| 44 | 14:25 | nmap 7.95 | BKP01 | 9392, 9401/tcp open | Info |   |
| 45 | 14:27 | nmap 7.95 | MGMT01 | 443/tcp open, BMC on .81 pings | Info |   |
| 46 | 14:30 | nmap 7.95 | SQL01, SQL02 | 1433/tcp open | Info | Look at links next time |
| 47 | 14:44 | snmpwalk | PLC02 | public, read-write | Confirmed |   |
| 48 | 14:52 | nuclei 3.4 | HMI01 | VNC no authentication | Confirmed |   |
| 49 | 15:01 | nmap 7.95 | PLC01 | 44818/tcp open, identity read only | Info | Stopped at identity |
| 50 | 15:06 | nmap 7.95 | HIST01 | 443/tcp, login page | Info |   |

## run3\_strikepath\_export\_2026-03-17.json

[Open the file](inputs/run3_strikepath_export_2026-03-17.json) · JSON data, 34 KB

```
{
 "product": "Corvane Strikepath",
 "version": "4.2.1",
 "operation": "Burnham Ortega Lyle - evaluation",
 "operation_id": "op-5e21c7",
 "generated": "2026-03-17T23:04:18Z",
 "summary": {
  "assets": 34,
  "weaknesses": 57,
  "proven": 41,
  "potential": 16,
  "informational": 68,
  "domain_compromised": true,
  "time_to_domain_admin_minutes": 214,
  "cleanup": "Complete",
  "ics_safe_mode": true
 },
 "findings": [
  {
   "id": "SPX-0001",
   "asset": "10.50.10.11",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:01:45Z"
  },
  {
   "id": "SPX-0002",
   "asset": "10.50.10.60",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:01:56Z"
  },
  {
   "id": "SPX-0003",
   "asset": "10.50.20.103",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:01:07Z"
  },
  {
   "id": "SPX-0004",
   "asset": "10.50.20.104",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:01:43Z"
  },
  {
   "id": "SPX-0005",
   "asset": "10.50.10.99",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:02:59Z"
  },
  {
   "id": "SPX-0006",
   "asset": "10.50.30.12",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:02:52Z"
  },
  {
   "id": "SPX-0007",
   "asset": "10.50.10.10",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:20Z"
  },
  {
   "id": "SPX-0008",
   "asset": "10.50.10.21",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:08Z"
  },
  {
   "id": "SPX-0009",
   "asset": "10.50.10.31",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:14Z"
  },
  {
   "id": "SPX-0010",
   "asset": "10.50.10.40",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:04Z"
  },
  {
   "id": "SPX-0011",
   "asset": "10.50.10.51",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:33Z"
  },
  {
   "id": "SPX-0012",
   "asset": "10.50.30.11",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:00Z"
  },
  {
   "id": "SPX-0013",
   "asset": "10.50.20.105",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:04:15Z"
  },
  {
   "id": "SPX-0014",
   "asset": "10.50.40.20",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:05:45Z"
  },
  {
   "id": "SPX-0015",
   "asset": "10.50.10.20",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:06:35Z"
  },
  {
   "id": "SPX-0016",
   "asset": "10.50.30.13",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:06:35Z"
  },
  {
   "id": "SPX-0017",
   "asset": "10.50.20.101",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:06:55Z"
  },
  {
   "id": "SPX-0018",
   "asset": "10.50.10.50",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:07:14Z"
  },
  {
   "id": "SPX-0019",
   "asset": "10.50.20.107",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:07:25Z"
  },
  {
   "id": "SPX-0020",
   "asset": "10.50.10.41",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:08:06Z"
  },
  {
   "id": "SPX-0021",
   "asset": "10.50.10.81",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:09:29Z"
  },
  {
   "id": "SPX-0022",
   "asset": "10.50.10.90",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:09:42Z"
  },
  {
   "id": "SPX-0023",
   "asset": "10.50.30.30",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:09:48Z"
  },
  {
   "id": "SPX-0024",
   "asset": "10.50.20.108",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:09:19Z"
  },
  {
   "id": "SPX-0025",
   "asset": "10.50.10.30",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:10:13Z"
  },
  {
   "id": "SPX-0026",
   "asset": "10.50.30.20",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:10:02Z"
  },
  {
   "id": "SPX-0027",
   "asset": "10.50.20.102",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:10:45Z"
  },
  {
   "id": "SPX-0028",
   "asset": "10.50.20.106",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:10:27Z"
  },
  {
   "id": "SPX-0029",
   "asset": "10.50.10.80",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:11:24Z"
  },
  {
   "id": "SPX-0030",
   "asset": "10.50.10.70",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:12:03Z"
  },
  {
   "id": "SPX-0031",
   "asset": "10.50.30.10",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:12:08Z"
  },
  {
   "id": "SPX-0032",
   "asset": "10.50.40.10",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:12:58Z"
  },
  {
   "id": "SPX-0033",
   "asset": "10.50.40.11",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:12:06Z"
  },
  {
   "id": "SPX-0034",
   "asset": "10.50.40.30",
   "title": "Live host",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "ICMP and TCP reply",
   "first_seen": "2026-03-17T14:12:05Z"
  },
  {
   "id": "SPX-0035",
   "asset": "10.50.10.21",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,443,445",
   "first_seen": "2026-03-17T14:13:01Z"
  },
  {
   "id": "SPX-0036",
   "asset": "10.50.10.30",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445,1433",
   "first_seen": "2026-03-17T14:13:13Z"
  },
  {
   "id": "SPX-0037",
   "asset": "10.50.10.31",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445,1433",
   "first_seen": "2026-03-17T14:13:04Z"
  },
  {
   "id": "SPX-0038",
   "asset": "10.50.10.90",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445,9392,9401",
   "first_seen": "2026-03-17T14:13:38Z"
  },
  {
   "id": "SPX-0039",
   "asset": "10.50.10.99",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,139,445",
   "first_seen": "2026-03-17T14:13:36Z"
  },
  {
   "id": "SPX-0040",
   "asset": "10.50.10.10",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "53,88,135,389,445,636,3268",
   "first_seen": "2026-03-17T14:14:36Z"
  },
  {
   "id": "SPX-0041",
   "asset": "10.50.10.20",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "80,135,445",
   "first_seen": "2026-03-17T14:14:46Z"
  },
  {
   "id": "SPX-0042",
   "asset": "10.50.10.60",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445,9100",
   "first_seen": "2026-03-17T14:14:09Z"
  },
  {
   "id": "SPX-0043",
   "asset": "10.50.30.11",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "22,80",
   "first_seen": "2026-03-17T14:14:34Z"
  },
  {
   "id": "SPX-0044",
   "asset": "10.50.40.30",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "443",
   "first_seen": "2026-03-17T14:14:34Z"
  },
  {
   "id": "SPX-0045",
   "asset": "10.50.10.81",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "443,623/udp",
   "first_seen": "2026-03-17T14:15:48Z"
  },
  {
   "id": "SPX-0046",
   "asset": "10.50.30.10",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "22,80,443",
   "first_seen": "2026-03-17T14:15:09Z"
  },
  {
   "id": "SPX-0047",
   "asset": "10.50.30.12",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "22,8080",
   "first_seen": "2026-03-17T14:15:31Z"
  },
  {
   "id": "SPX-0048",
   "asset": "10.50.30.13",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "22,8443",
   "first_seen": "2026-03-17T14:15:53Z"
  },
  {
   "id": "SPX-0049",
   "asset": "10.50.40.20",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445,5900",
   "first_seen": "2026-03-17T14:15:11Z"
  },
  {
   "id": "SPX-0050",
   "asset": "10.50.10.11",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "53,88,135,389,445,636,3268",
   "first_seen": "2026-03-17T14:17:30Z"
  },
  {
   "id": "SPX-0051",
   "asset": "10.50.10.51",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "80,135,445",
   "first_seen": "2026-03-17T14:17:38Z"
  },
  {
   "id": "SPX-0052",
   "asset": "10.50.10.80",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,443,445",
   "first_seen": "2026-03-17T14:17:41Z"
  },
  {
   "id": "SPX-0053",
   "asset": "10.50.10.40",
   "title": "Open ports",
   "status": "info",
   "severity": "none",
   "cve": null,
   "evidence": "135,445",
   "first_seen": "2026-03-17T14:18:15Z"
  },
  {
   "id": "SPX-0054",
   "asset": "10.50.10.41",

… (the rest is in the original file)
```

## run4\_breachline\_export\_2026-03-19.csv

[Open the file](inputs/run4_breachline_export_2026-03-19.csv) · CSV table, 7 KB

| FindingID | FirstSeen | Host | Address | Category | Title | Verification | CVSS | Detail |
|---|---|---|---|---|---|---|---|---|
| BL-1001 | 2026-03-19T08:05:02-06:00 | BKP01 | 10.50.10.90 | Discovery | Host responds | Info |   |   |
| BL-1002 | 2026-03-19T08:06:21-06:00 | CA02 | 10.50.10.21 | Discovery | Host responds | Info |   |   |
| BL-1003 | 2026-03-19T08:07:48-06:00 | WSUS01 | 10.50.10.70 | Discovery | Host responds | Info |   |   |
| BL-1004 | 2026-03-19T08:07:10-06:00 | WEB02 | 10.50.30.11 | Discovery | Host responds | Info |   |   |
| BL-1005 | 2026-03-19T08:07:40-06:00 | API01 | 10.50.30.13 | Discovery | Host responds | Info |   |   |
| BL-1006 | 2026-03-19T08:07:50-06:00 | WS05 | 10.50.20.105 | Discovery | Host responds | Info |   |   |
| BL-1007 | 2026-03-19T08:08:24-06:00 | SQL01 | 10.50.10.30 | Discovery | Host responds | Info |   |   |
| BL-1008 | 2026-03-19T08:08:00-06:00 | FS01 | 10.50.10.40 | Discovery | Host responds | Info |   |   |
| BL-1009 | 2026-03-19T08:08:46-06:00 | WS01 | 10.50.20.101 | Discovery | Host responds | Info |   |   |
| BL-1010 | 2026-03-19T08:08:26-06:00 | WS08 | 10.50.20.108 | Discovery | Host responds | Info |   |   |
| BL-1011 | 2026-03-19T08:09:51-06:00 | WS07 | 10.50.20.107 | Discovery | Host responds | Info |   |   |
| BL-1012 | 2026-03-19T08:10:51-06:00 | DC02 | 10.50.10.11 | Discovery | Host responds | Info |   |   |
| BL-1013 | 2026-03-19T08:10:33-06:00 | SQL02 | 10.50.10.31 | Discovery | Host responds | Info |   |   |
| BL-1014 | 2026-03-19T08:11:19-06:00 | APP02 | 10.50.10.51 | Discovery | Host responds | Info |   |   |
| BL-1015 | 2026-03-19T08:11:45-06:00 | MGMT01-BMC | 10.50.10.81 | Discovery | Host responds | Info |   |   |
| BL-1016 | 2026-03-19T08:11:33-06:00 | MAIL01 | 10.50.30.20 | Discovery | Host responds | Info |   |   |
| BL-1017 | 2026-03-19T08:11:40-06:00 | WS03 | 10.50.20.103 | Discovery | Host responds | Info |   |   |
| BL-1018 | 2026-03-19T08:11:42-06:00 | WS04 | 10.50.20.104 | Discovery | Host responds | Info |   |   |
| BL-1019 | 2026-03-19T08:13:33-06:00 | APP01 | 10.50.10.50 | Discovery | Host responds | Info |   |   |
| BL-1020 | 2026-03-19T08:14:12-06:00 | PRT01 | 10.50.10.60 | Discovery | Host responds | Info |   |   |
| BL-1021 | 2026-03-19T08:15:35-06:00 | CA01 | 10.50.10.20 | Discovery | Host responds | Info |   |   |
| BL-1022 | 2026-03-19T08:16:52-06:00 | DC01 | 10.50.10.10 | Discovery | Host responds | Info |   |   |
| BL-1023 | 2026-03-19T08:16:43-06:00 | WEB01 | 10.50.30.10 | Discovery | Host responds | Info |   |   |
| BL-1024 | 2026-03-19T08:16:19-06:00 | WS02 | 10.50.20.102 | Discovery | Host responds | Info |   |   |
| BL-1025 | 2026-03-19T08:16:46-06:00 | WS06 | 10.50.20.106 | Discovery | Host responds | Info |   |   |
| BL-1026 | 2026-03-19T08:18:18-06:00 | LEG01 | 10.50.10.99 | Discovery | Host responds | Info |   |   |
| BL-1027 | 2026-03-19T08:18:57-06:00 | WEB03 | 10.50.30.12 | Discovery | Host responds | Info |   |   |
| BL-1028 | 2026-03-19T08:19:04-06:00 | FS02 | 10.50.10.41 | Discovery | Host responds | Info |   |   |
| BL-1029 | 2026-03-19T08:19:04-06:00 | MGMT01 | 10.50.10.80 | Discovery | Host responds | Info |   |   |
| BL-1030 | 2026-03-19T08:22:41-06:00 | CA02 | 10.50.10.21 | Discovery | Service identified | Info |   | certsrv on 443 |
| BL-1031 | 2026-03-19T08:23:41-06:00 | SQL02 | 10.50.10.31 | Discovery | Service identified | Info |   | MSSQL on 1433 |
| BL-1032 | 2026-03-19T08:26:19-06:00 | MAIL01 | 10.50.30.20 | Discovery | Service identified | Info |   | Postfix on 25, Apache/2.4.37 on 80 |
| BL-1033 | 2026-03-19T08:31:14-06:00 | WSUS01 | 10.50.10.70 | Discovery | Service identified | Info |   | WSUS on 8530, 8531 |
| BL-1034 | 2026-03-19T08:35:47-06:00 | CA01 | 10.50.10.20 | Discovery | Service identified | Info |   | certsrv on 80 |
| BL-1035 | 2026-03-19T08:36:23-06:00 | WEB02 | 10.50.30.11 | Discovery | Service identified | Info |   | Apache/2.4.49 on 80 |
| BL-1036 | 2026-03-19T08:36:10-06:00 | WEB01 | 10.50.30.10 | Discovery | Service identified | Info |   | OpenSSH\_8.9p1, nginx on 443 |
| BL-1037 | 2026-03-19T08:37:01-06:00 | SQL01 | 10.50.10.30 | Discovery | Service identified | Info |   | MSSQL on 1433 |
| BL-1038 | 2026-03-19T08:38:39-06:00 | APP01 | 10.50.10.50 | Discovery | Service identified | Info |   | Jetty on 8080 |
| BL-1039 | 2026-03-19T08:39:10-06:00 | PRT01 | 10.50.10.60 | Discovery | Service identified | Info |   | Spooler endpoint, 9100 |
| BL-1040 | 2026-03-19T08:44:54-06:00 | DC01 | 10.50.10.10 | Accounts | Password policy read | Info |   | Lockout 5 in 30 min. Guessing disabled in this profile |
| BL-1041 | 2026-03-19T08:48:19-06:00 | FS01 | 10.50.10.40 | SMB | Signing not required | Verified | 5.3 | Relay completed |
| BL-1042 | 2026-03-19T08:48:59-06:00 | WS03 | 10.50.20.103 | SMB | Signing not required | Verified | 5.3 | Relay completed |
| BL-1043 | 2026-03-19T08:55:48-06:00 | WS02 | 10.50.20.102 | Name resolution | LLMNR / NBT-NS responses accepted on segment | Verified | 6.5 | 10.50.20.0/24, 4 hashes |
| BL-1044 | 2026-03-19T08:58:35-06:00 | DC02 | 10.50.10.11 | LDAP | Signing and channel binding not enforced | Verified | 6.5 | Simple bind and relay accepted |
| BL-1045 | 2026-03-19T09:02:19-06:00 | DC01 | 10.50.10.10 | Accounts | Service tickets not attempted for AES-only accounts | Info |   | svc\_web |
| BL-1046 | 2026-03-19T09:03:03-06:00 | SQL01 | 10.50.10.30 | Accounts | Crackable service ticket | Verified | 8.1 | svc\_sql01 |
| BL-1047 | 2026-03-19T09:06:19-06:00 | DC01 | 10.50.10.10 | Accounts | Pre-authentication disabled, password recovered | Verified | 8.1 | j.ortiz |
| BL-1048 | 2026-03-19T09:09:44-06:00 | DC01 | 10.50.10.10 | Accounts | cpassword in SYSVOL | Verified | 7.8 | frkadmin |
| BL-1049 | 2026-03-19T09:21:48-06:00 | WS01 | 10.50.20.101 | Accounts | Shared local administrator secret | Verified | 8.1 | WS01, WS02, WS03, WS04 |
| BL-1050 | 2026-03-19T09:33:56-06:00 | FS01 | 10.50.10.40 | Accounts | Credential in file share | Verified | 7.8 | IT\$\\scripts\\nightly\_report.ps1, svc\_report |
| BL-1051 | 2026-03-19T09:36:17-06:00 | DC01 | 10.50.10.10 | Directory rights | Non-admin can replicate secrets | Verified | 9.0 | svc\_report, one hash pulled as proof |
| BL-1052 | 2026-03-19T09:41:07-06:00 | DC01 | 10.50.10.10 | Directory rights | Group takeover path | Suspected | 8.0 | Helpdesk &gt; GenericWrite &gt; Server-Admins. Read only, not exercised |
| BL-1053 | 2026-03-19T09:44:58-06:00 | APP02 | 10.50.10.51 | Directory rights | Computer object writable by Domain Users | Suspected | 8.0 | GenericWrite. Read only, not exercised |
| BL-1054 | 2026-03-19T09:45:21-06:00 | APP02 | 10.50.10.51 | Directory rights | Delegation already configured to a low-trust computer | Verified | 8.8 | SPX-7F21\$ may act on behalf of any user |
| BL-1055 | 2026-03-19T09:49:33-06:00 | FS02 | 10.50.10.41 | Delegation | Unconstrained delegation on member server | Verified | 8.0 |   |
| BL-1056 | 2026-03-19T10:12:00-06:00 | CA01 | 10.50.10.20 | Certificates | ESC1 | Verified | 9.1 | FRK-WebClient, administrator ticket obtained |
| BL-1057 | 2026-03-19T10:13:54-06:00 | CA01 | 10.50.10.20 | Certificates | ESC1 | Verified | 9.1 | FRK-LabWorkstation, administrator ticket obtained |
| BL-1058 | 2026-03-19T10:16:19-06:00 | CA01 | 10.50.10.20 | Certificates | ESC4 | Suspected | 8.8 | FRK-LabWorkstation writable by Domain Users. Not exercised |
| BL-1059 | 2026-03-19T10:22:35-06:00 | CA01 | 10.50.10.20 | Certificates | ESC8 | Verified | 9.1 | HTTP enrollment endpoint |

… (11 more rows in the original file)
