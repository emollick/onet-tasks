# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halvard\_advisory\_HTA-2026-118.pdf

[Open the file](inputs/Halvard_advisory_HTA-2026-118.pdf) · PDF, 4 KB

```
Halvard Software. HTA-2026-118 rev 1.
Page 1
Threat advisory HTA-2026-118
Trojan.Pewterkey.C  |  Halvard Threat Research  |  Issued September 11, 2026, 16:00 UTC  |  Revision 1
Summary
Pewterkey is a Windows loader delivered by email. Variant C appeared on September 9 and replaces the string tables
that identified variants A and B with an encrypted body. Halvard has added emulation-based detection for variant C.
Am I protected?
Customers on content build 30318 or later are protected against Trojan.Pewterkey.C. No other action is required.
Customers who want our best protection against packed loaders are recommended to move to Agent 11.6.0, which is
available now in the console.
Variant
First seen
Detection name
Content build
A
August 25, 2026
Trojan.Pewterkey.A
30262
B
September 1, 2026
Trojan.Pewterkey.B
30279
C
September 9, 2026
Trojan.Pewterkey.C!emu
30318
Behavior of variant C
A shortcut file starts the loader, which unpacks in memory and runs from the user profile. It creates a scheduled task for
persistence, reads saved browser and mail credentials, and polls a control server over HTTPS at a fixed interval with
random variation. It does not need administrator rights. Follow-on tools differ from case to case.
Samples
Variant
SHA-256
A
b9813f82131aaaa97fc8030c149c9b64ab88de646988ded6e2cd97192d6b5a71
B
1a8ce38b31d2c1d6894044f494900cc557a0c0c07c39dc9d5fd1beb84ca598b9
C
979c008cc6cfcb0a19a31731b9a13f710042a4dfe58897a6a02f70f3366593cf
C (shortcut)
d4223a8f20ce8c3e7e86dedaa5f23898494f1e65bf039eb11599cd18cb36cf03
If variant C has already run
A content update stops new copies. It does not undo what a running copy has already done. Open a case with Halvard
Support if you need help with a confirmed infection.
Revision history
Revision 1, September 11, 2026: first issue.
```

## Halvard\_release\_notes\_RN-1160\_rev3.pdf

[Open the file](inputs/Halvard_release_notes_RN-1160_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Halvard Software. RN-1160 rev 3.
Page 1
Release notes: Agent 11.6.0 and Engine 6300
Halvard Endpoint Security  |  Document RN-1160, revision 3  |  September 8, 2026
1. What is in this release
Engine 6300 adds a new emulator for packed and encrypted code. Agent 11.6.0 includes Engine 6300, a redesigned
tray menu, a rewritten Device Control module, Windows on Arm support and faster quick scans. We recommend Agent
11.6.0 for all customers.
Engine 6300 is also available without the agent upgrade, as engine package EP-6300. EP-6300 is in the
Recommended channel from September 8, 2026.
2. Ways to get Engine 6300
Package
Can be installed on
Restart
Agent 11.6.0 (full installer)
Any 11.x agent, or a clean system
System reboot on every platform
EP-6300 (engine only)
Agents 11.4.3, 11.4.4 and 11.4.5. The installer exits
with code 1638 on earlier agents.
Halvard service restart. No system reboot, except on
Windows 7 and Windows Server 2012 R2, where one
reboot is needed.
Agent 11.4.5 (maintenance)
Agents 11.0 to 11.4.4, or a clean system. Ships with
Engine 6210; EP-6300 can follow straight after.
System reboot
Mail Gateway 8.2 +
EP-6300
Gateway appliance 8.1 or later
Service restart. Mail queues for about two minutes.
During the service restart the on-access file filter is unloaded and loaded again. File writes on local volumes can be held
for up to 90 seconds while this happens. Policies with engine_updates set to auto install a new engine package at
the next check-in after it reaches their assigned repository. There is no separate prompt.
3. Content and engines
One content build serves both engines. Each record carries a minimum engine number, shown in the content log. An
agent whose engine is older than a record's minimum loads the build and skips that record. The content build number
and the console status are the same either way.
Offline systems take content, policy and engine from an offline kit built in the console and run locally by an
administrator.
4. Supported systems
System
Agent 11.4.x / EP-6300
Agent 11.6.0
Windows 11
Yes
Yes
Windows 10, including
LTSB 2016, LTSC 2019 and
LTSC 2021
Yes
Yes
Windows 7 SP1
Yes, until December 31, 2026
No
Windows Server 2016 to
2025
Yes
Yes
Windows Server 2012 R2
Yes, until December 31, 2026
No
5. Package signing
From September 2026 all Halvard binaries and drivers, including EP-6300 and Agent 11.4.5, are signed with SHA-256
certificates only. SHA-1 signatures are no longer included. The operating system must be able to validate SHA-256
signed drivers. If the driver cannot be loaded, the agent starts without on-access scanning and writes event 7026 to the
local log.

--- page 2 of 2 ---
Halvard Software. RN-1160 rev 3.
Page 2
6. Known issues in Agent 11.6.0
Reference
Issue
Status
HES-20418
Tray icon may show the old product name until the
next sign-in.
Cosmetic. Fixed in 11.6.1.
HES-20455
Device Control policies brought forward from 11.4
have no entry for USB licence keys (class "other").
Keys from all makers are blocked, and software that
depends on them will not start or runs in
demonstration mode. Adding the key to the allow list
from an 11.4 console has no effect.
Open. Planned fix in 11.6.1, expected mid-October
2026. Workaround: turn Device Control off in the
policy. This also removes control of USB storage.
HES-20461
On Windows on Arm, quick scans report twice the
number of files.
Fixed in 11.6.1.
HES-20470
Agent 11.6.0 cannot be rolled back in place. Return to
11.4.x needs removal, a reboot, a clean install and a
second reboot.
By design.
HES-20477
Right-click scan is missing from the classic context
menu on Windows 11.
Fixed in 11.6.1.
There are no open known issues for EP-6300 on Agents 11.4.3 to 11.4.5.
7. End of content for Engine 6210
The last content build for Engine 6210 will be published on September 30, 2026, no later than 23:59 UTC. Agents still
on Engine 6210 after that date stay on the last build they received. They continue to check in and keep the status they
had.
8. Document history
Rev 1, September 1: preview. Rev 2, September 4: added HES-20455 and HES-20470. Rev 3, September 8: general
release, EP-6300 added to Recommended channel.
```

## NMSE\_weekly\_bulletin\_2026-37.pdf

[Open the file](inputs/NMSE_weekly_bulletin_2026-37.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
NMSE bulletin 2026-37. Members and their IT suppliers only.
Page 1
Niagara Manufacturers Security Exchange
Weekly malware bulletin 2026-37  |  Tuesday, September 15, 2026  |  Members in Western New York and Southern
Ontario
This bulletin collects what members and partner groups reported between September 8 and 14. Severity ratings reflect
impact across the whole membership, not your own site. You may share it within your organization and with your IT
suppliers. Do not post it publicly.
This week at a glance
Item
Severity
Affects
1. HALITE: ransomware for VMware ESXi
Critical
VMware ESXi 7.x/8.x hosts; a Linux build also exists
2. On-premises mail server web shells, second wave
High
Microsoft Exchange Server 2016/2019, on-premises
3. APPLECART infostealer, variant C
High
macOS 13 and later
4. QNAP storage encryptor returns
High
QNAP QTS / QuTS hero devices with UPnP enabled
5. SILTSCRIPT fake browser updates
Medium
Windows, through compromised websites
6. GRAYLATCH loader, third generation
Medium
Windows 10/11, by email
7. OLDHAND document macros
Low
Microsoft Office on Windows
8. COPPERTIDE coin miner on database servers
Medium
Microsoft SQL Server reachable from the internet
9. RIMEFALL removable-media worm
Low
Windows 7 through Windows 11, by USB storage
10. Android delivery-notice trojan
Low
Android phones
11. QUILLDROP antivirus killer
Medium
Windows workstations and servers
12. CERTSHIM, reported by an Ontario member
Medium
Windows, by email
13. SSH password guessing botnet
Low
Linux devices with SSH open to the internet
14. WordPress plugin backdoor
Medium
WordPress sites using two abandoned gallery plugins
1. HALITE: ransomware for VMware ESXi (CRITICAL)
Affects: VMware ESXi 7.x/8.x hosts; a Linux build also exists
Two Ontario auto-parts suppliers lost their virtual estates over Labor Day weekend. Entry was through ESXi
management interfaces reachable from the internet and reused root passwords. The encryptor stops running guests
and encrypts datastores in under an hour. Eleven members reported exposure checks this week. Take management
interfaces off the internet, enforce lockdown mode and confirm that you can restore hosts without vCenter.
2. On-premises mail server web shells, second wave
Affects: Microsoft Exchange Server 2016/2019, on-premises
Automated scanning for unpatched Exchange Server continues. Members still running on-premises mail should check
for unexpected .aspx files and apply the August security update. Members on hosted mail are not affected.
3. APPLECART infostealer, variant C
Affects: macOS 13 and later
Spread through sponsored search results for drawing viewers and PDF tools. Takes browser passwords, keychain data
and crypto wallets. No Windows build has been seen.
4. QNAP storage encryptor returns
Affects: QNAP QTS / QuTS hero devices with UPnP enabled
Four home-office devices and one member device were encrypted. Only QNAP firmware is targeted. Turn off UPnP
and port forwarding on storage devices as a matter of course, whatever the make.

--- page 2 of 3 ---
NMSE bulletin 2026-37. Members and their IT suppliers only.
Page 2
5. SILTSCRIPT fake browser updates
Affects: Windows, through compromised websites
A compromised trade-association site served a fake browser update page for about two days last week. The download
is a JavaScript file, usually named Update.js. Most vendors have detected the current script since about September 5.
6. GRAYLATCH loader, third generation
Affects: Windows 10/11, by email
A rewrite of the loader we covered in bulletins 2026-35 and 2026-36. It has been in circulation since September 9 and is
aimed at companies that buy or test metal. The email looks like a mill test report from a supplier; senders use lookalike
domains (extra words such as -docs or -certs added to a real mill's name). The attachment is MTR_######_signed.zip,
where ###### is a six-digit number. The archive is password-protected, with the password given in the message. Inside
is a shortcut that runs the loader from %APPDATA%. Loader code is encrypted and only unpacks in memory, so older
pattern matches for the first two generations do not see it.
Once running, it creates a scheduled task called OneDrive Reporting Sync, copies saved browser and mail credentials,
and calls its control domain about every 47 minutes, give or take five, day and night. Access is sold on to a ransomware
crew that deploys MARLSTONE. The crew first loads a vulnerable signed driver (QUILLDROP, item 11) to stop
antivirus. In the seven cases where we have a full timeline, encryption started five to nine days after the first call-out,
and five of the seven were on a Friday night or a weekend.
Vendor coverage at press time was patchy. Our contacts could not confirm a name or a detection for several products,
Halvard among them. Indicators are in Table A.
7. OLDHAND document macros
Affects: Microsoft Office on Windows
Still circulating in quotation-request emails. Well detected since mid-August.
8. COPPERTIDE coin miner on database servers
Affects: Microsoft SQL Server reachable from the internet
Password guessing against port 1433, followed by a miner. Three members reported attempts and none reported a
compromise.
9. RIMEFALL removable-media worm
Affects: Windows 7 through Windows 11, by USB storage
Seven reports since the last week of August, from two calibration labs, a print shop and four plants with standalone
machine controllers. It hides the real folders on a USB stick and replaces each with a shortcut of the same name.
Opening the shortcut opens the folder and also runs a loader DLL from a hidden directory, which then writes to every
stick plugged in afterwards. Two of the members traced it to a service engineer's stick. On isolated machines it does
nothing visible. On networked machines it tries to fetch a second file, but the download site has been down since
September 3. We rate it low because volumes are small.
10. Android delivery-notice trojan
Affects: Android phones
Text messages posing as a parcel carrier. Installing an app from outside the Play Store is needed for infection.
11. QUILLDROP antivirus killer
Affects: Windows workstations and servers
A kit that loads an older, validly signed hardware driver with a known flaw and uses it to end security processes. Seen
in MARLSTONE cases. Needs administrator rights. Products that lock their own settings and services against change
are harder to switch off, so check that this protection is on.

--- page 3 of 3 ---
NMSE bulletin 2026-37. Members and their IT suppliers only.
Page 3
12. CERTSHIM, reported by an Ontario member
Affects: Windows, by email
A Hamilton tube producer sent us a sample taken from a supplier's mailbox on September 12. A first look shows a
loader with an encrypted body and a shortcut launcher. We have had no time to compare it with other families. Hash in
Table A.
13. SSH password guessing botnet
Affects: Linux devices with SSH open to the internet
Background noise, slightly up on last week.
14. WordPress plugin backdoor
Affects: WordPress sites using two abandoned gallery plugins
Check with whoever hosts your site.
Table A. Indicators
Domains are written with brackets so they cannot be clicked. Names in the first column are the ones this exchange
uses; vendors use their own.
Reported as
Type
Indicator
First seen
HALITE
SHA-256
51b6c12614e92581e40f9c2556fd30392dfa89581db6175fbe4fedca970c3f07
Sep 5
APPLECART.C
SHA-256
fda0cbb589d5de1df9c7e2659a33eea606624ab337ed0381aa7cb4a86da4619a
Sep 4
SILTSCRIPT
SHA-256
993b795b96c6a79d73f46daa65c5415d77e64ae4096657b2651024cf8f9b666c
Sep 4
GRAYLATCH gen 1
SHA-256
b9813f82131aaaa97fc8030c149c9b64ab88de646988ded6e2cd97192d6b5a71
Aug 25
GRAYLATCH gen 2
SHA-256
1a8ce38b31d2c1d6894044f494900cc557a0c0c07c39dc9d5fd1beb84ca598b9
Sep 1
GRAYLATCH gen 3
SHA-256
979c008cc6cfcb0a19a31731b9a13f710042a4dfe58897a6a02f70f3366593cf
Sep 9
GRAYLATCH gen 3
SHA-256 (shortcut)
d4223a8f20ce8c3e7e86dedaa5f23898494f1e65bf039eb11599cd18cb36cf03
Sep 9
GRAYLATCH gen 3
Domain
mtrlookup-sync[.]net
Sep 9
GRAYLATCH gen 3
Domain
heatcert-edge[.]com
Sep 9
GRAYLATCH gen 3
Domain
certtrace-portal[.]net
Sep 12
MARLSTONE
SHA-256
2ab28913b4fa087c50ef64dfb4cf38c3dafaf89f82a283a05a90931d10be7a57
Sep 8
OLDHAND
SHA-256
e5fe4b28096616a774216ea3ab0bb4cac2259542202307e4c73bf1f05b2a01c3
Aug 14
COPPERTIDE
SHA-256
7943ce4ccda7ece8d0b607f873c13bc2d6dea62ab59b4b921cd3eed244755ed2
Aug 25
RIMEFALL
SHA-256 (loader
DLL)
9279415db0eef432921a92063ace7021bfbd5a4f856ac8d34e60c0a5ffa68418
Aug 27
QUILLDROP
SHA-256 (driver)
d74f46cf1b9c13d53b3fe5d77b0ef45a90c3fc356ec3134875dacc10628b66cf
Sep 10
CERTSHIM
SHA-256
979c008cc6cfcb0a19a31731b9a13f710042a4dfe58897a6a02f70f3366593cf
Sep 12
Corrections to bulletin 2026-36: the QNAP item gave the wrong firmware branch. An amended copy is in the member
library.
Next bulletin: Tuesday, September 22. Send reports to the duty desk by noon on the Monday before.
```

## QP-14\_rev6\_laboratory\_computer\_systems.docx

[Open the file](inputs/QP-14_rev6_laboratory_computer_systems.docx) · Word document, 39 KB

#### QP-14 Control of laboratory computer systems

| **Revision** | **Effective** | **Owner**                  | **Approved**                   |
|--------------|---------------|----------------------------|--------------------------------|
| 6            | March 2, 2026 | Luz Ortiz, Quality Manager | Frances Evans, General Manager |

##### 1. Purpose

This procedure keeps the computers that produce, hold and report test results in a known and verified state. It supports the laboratory's accreditation to ISO/IEC 17025.

##### 2. Categories

| **Category** | **What it covers**                                          |
|--------------|-------------------------------------------------------------|
| A            | Computers that control an instrument or record its raw data |
| B            | Computers that store or report results (LIMS-01, FS-01)     |
| C            | All other computers                                         |

The asset register gives the category of each computer.

##### 3. Classes of change

| **Class**             | **Examples**                                                                                                             | **What is needed**                                                                                                                                          |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0\. Routine data      | Malware definition content, time synchronization, backups                                                                | Nothing. May be done at any time on any category.                                                                                                           |
| 1\. Security settings | Settings, schedules and exclusions of security software, where no program file or driver is replaced. USB port settings. | Entry in the IT log and a 15-minute function check the same day. In a restricted period, also the Quality Manager's written agreement.                      |
| 2\. Software          | Installing, upgrading or removing programs, drivers, engines or Windows updates                                          | Category A and B: change request approved at least two working days ahead, then verification (section 5). Not allowed on Category A in a restricted period. |
| E. Emergency          | Action needed to contain malicious code that is present on, or is reasonably believed to have reached, a system          | Quality Manager may approve by phone. Written record within one working day. Verification before the next reportable result.                                |

##### 4. Restricted periods

A restricted period runs from the start of the second working day before an external assessment until the close of its last day. Category C computers are not affected.

Class 2 changes to Category B computers are done outside 07:00 to 18:00, after a backup has been checked on the same day.

##### 5. Verification of Category A computers

After a Class 2 or Class E change that replaces software, the section runs the check in the table and records it on form F-14-2. The instrument is out of service from the start of the change until the form is signed. The time shown is for the check alone and needs the section's own staff.

| **Host**       | **Check**                                           | **Time** |
|----------------|-----------------------------------------------------|----------|
| TEN-01, TEN-02 | Load cell and extensometer check, one reference bar | 1.5 h    |
| HRD-01         | Reference blocks, three scales                      | 1 h      |
| CVN-01         | NIST-traceable low and high energy specimens        | 1 h      |
| FAT-01         | Static load check and 5,000-cycle trial             | 2 h      |
| CRP-01         | Thermocouple and load check, all frames             | 4 h      |
| OES-01         | Type standards, four alloys                         | 2 h      |
| ICP-01         | Calibration and second-source standard              | 3 h      |
| MET-01         | Stage micrometer and grain size reference           | 1 h      |
| SEM-01         | Magnification standard and EDS copper check         | 2 h      |
| XRD-01         | Silicon standard                                    | 2 h      |

##### 6. Work done without a change request

A Class 2 change found to have been made without an approved change request is recorded as nonconforming work under QP-08. The instrument stays out of service until it has been verified. Results issued since the change are reviewed by the Quality Manager.

##### 7. Transfer media

Computers without a network connection exchange files by the USB stick assigned to them. Sticks are labelled and are not used for anything else.

##### 8. Records

Change requests (F-14-1), verification forms (F-14-2) and the IT log are kept for six years.

## asset\_register\_2026-08-31.xlsx

[Open the file](inputs/asset_register_2026-08-31.xlsx) · Excel workbook, 12 KB

**Sheet: Computers**

| Asset no. | Hostname | Operating system | Location / user | Purchased | Status | Category (QP-14) | Mail / web use | USB licence key | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BR-1041 | WS-01 | Windows 11 Pro 25H2 | A. Montgomery | 2024-12 | In use | C | Yes | No | IT bench |
| BR-1042 | WS-02 | Windows 11 Pro 25H2 | F. Evans | 2024-12 | In use | C | Yes | No |   |
| BR-1043 | WS-03 | Windows 11 Pro 24H2 | L. Ortiz | 2022-08 | In use | C | Yes | No |   |
| BR-1044 | WS-04 | Windows 10 Pro 22H2 | (Reception, old) | 2023-11 | Retired | C | Yes | No | Replaced by WS-27, 2026-08-03. Wiped, awaiting recycler |
| BR-1045 | WS-05 | Windows 11 Pro 25H2 | N. Haddad | 2022-03 | In use | C | Yes | No |   |
| BR-1046 | WS-06 | Windows 11 Pro 24H2 | D. Oliver | 2022-06 | In use | C | Yes | No |   |
| BR-1047 | WS-07 | Windows 11 Pro 25H2 | Receiving bench | 2025-04 | In use | C | Yes | No |   |
| BR-1048 | WS-08 | Windows 11 Pro 25H2 | Estimating 1 | 2025-09 | In use | C | Yes | No |   |
| BR-1049 | WS-09 | Windows 11 Pro 24H2 | Sales 1 | 2022-10 | In use | C | Yes | No |   |
| BR-1050 | WS-10 | Windows 11 Pro 25H2 | Sales 2 | 2023-01 | In use | C | Yes | No |   |
| BR-1051 | WS-11 | Windows 11 Pro 25H2 | Machine shop | 2023-07 | In use | C | Yes | No |   |
| BR-1052 | WS-12 | Windows 11 Pro 24H2 | Drafting / CAD | 2024-03 | In use | C | Yes | Yes | SolidWorks and drafting |
| BR-1053 | WS-13 | Windows 11 Pro 25H2 | Report typing 1 | 2025-03 | In use | C | Yes | No |   |
| BR-1054 | WS-14 | Windows 11 Pro 25H2 | Report typing 2 | 2022-03 | In use | C | Yes | No |   |
| BR-1055 | WS-15 | Windows 11 Pro 24H2 | Sample prep | 2025-03 | In use | C | Yes | No |   |
| BR-1056 | WS-16 | Windows 11 Pro 25H2 | Accounts 2 | 2023-01 | In use | C | Yes | No | Payables |
| BR-1057 | WS-17 | Windows 11 Pro 25H2 | E. Hollis | 2022-04 | In use | C | Yes | No | Payroll, bank portal, HR files (SSNs, direct deposit) |
| BR-1058 | WS-18 | Windows 11 Pro 24H2 | Mechanical desk | 2023-03 | In use | C | Yes | No |   |
| BR-1059 | WS-19 | Windows 11 Pro 25H2 | Conference room | 2023-05 | In use | C | Yes | No |   |
| BR-1060 | WS-20 | Windows 11 Pro 25H2 | Shipping | 2024-04 | In use | C | Yes | No |   |
| BR-1061 | WS-21 | Windows 11 Pro 24H2 | Chemistry desk | 2023-03 | In use | C | Yes | No |   |
| BR-1062 | WS-22 | Windows 11 Pro 25H2 | Metallography desk (I. Bell) | 2023-07 | In use | C | Yes | No | Image transfer from SEM |
| BR-1063 | WS-23 | Windows 11 Pro 25H2 | Records / archive | 2024-01 | In use | C | Yes | No |   |
| BR-1064 | WS-24 | Windows 11 Pro 24H2 | Quality desk | 2024-07 | In use | C | Yes | No |   |
| BR-1065 | WS-25 | Windows 11 Pro 25H2 | Field scheduling | 2023-03 | In use | C | Yes | No |   |
| BR-1066 | WS-26 | Windows 11 Pro 25H2 | Training bench | 2024-02 | In use | C | Yes | No |   |
| BR-1067 | WS-27 | Windows 11 Pro 24H2 | Reception | 2024-05 | In use | C | Yes | No | Replaced WS-04 |
| BR-1068 | LT-01 | Windows 11 Pro 25H2 | IT loaner | 2024-10 | In use | C | Yes | No | Loan pool |
| BR-1069 | LT-02 | Windows 11 Pro 25H2 | F. Evans (travel) | 2022-10 | In use | C | Yes | No |   |
| BR-1070 | LT-03 | Windows 11 Pro 25H2 | Field crew A | 2024-12 | In use | C | Yes | No |   |
| BR-1071 | LT-04 | Windows 11 Pro 25H2 | Sales 1 (travel) | 2023-02 | In use | C | Yes | No |   |
| BR-1072 | LT-05 | Windows 11 Pro 24H2 | J. Mendez | 2023-06 | In use | C | Yes | No |   |
| BR-1073 | LT-06 | Windows 11 Pro 25H2 | Field crew B | 2023-08 | In use | C | Yes | No |   |
| BR-1074 | LT-07 | Windows 11 Pro 25H2 | L. Ortiz (travel) | 2024-06 | In use | C | Yes | No |   |
| BR-1075 | LT-08 | Windows 11 Pro 25H2 | Spare | 2022-08 | In use | C | Yes | No | Loan pool, in IT cupboard |
| BR-1076 | TEN-01 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2020-12 | In use | A | No | Yes |   |
| BR-1077 | TEN-02 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2018-01 | In use | A | No | Yes |   |
| BR-1078 | HRD-01 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2019-01 | In use | A | No | No |   |
| BR-1079 | CVN-01 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2019-07 | In use | A | No | No |   |
| BR-1080 | FAT-01 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2017-09 | In use | A | No | Yes | Antivirus removed 2025-11-12 by frame maker's engineer during controller swap. To be put back. |
| BR-1081 | CRP-01 | Windows 10 Enterprise LTSC 2019 | Mechanical lab | 2020-06 | In use | A | No | No | See Long tests sheet in lab schedule |
| BR-1082 | OES-01 | Windows 10 Enterprise LTSC 2019 | Chemistry lab | 2020-10 | In use | A | No | Yes |   |
| BR-1083 | ICP-01 | Windows 10 IoT Enterprise LTSC 2021 | Chemistry lab | 2017-08 | In use | A | No | No |   |
| BR-1084 | MET-01 | Windows 11 Pro 24H2 | Metallography lab | 2017-12 | In use | A | Yes | No | Outlook and browser used at the bench, I.B. 2025-06 |
| BR-1085 | SEM-01 | Windows 7 Professional SP1 (x64) | Metallography lab | 2013-05 | In use | A | No | No | No network. Column maker does not support a newer Windows on this model. Images moved by USB. |
| BR-1086 | XRD-01 | Windows 10 Enterprise LTSB 2016 | Metallography lab | 2018-10 | In use | A | No | Yes | No network. |
| BR-1087 | DC-01 | Windows Server 2022 | Server closet | 2023-02 | In use | C | No | No | Domain, DNS, DHCP |
| BR-1088 | FS-01 | Windows Server 2019 | Server closet | 2023-02 | In use | B | No | No | Shared drives, scanned certs, report archive |
| BR-1089 | LIMS-01 | Windows Server 2019 | Server closet | 2023-02 | In use | B | No | No | Results database and reporting |
| BR-1090 | RLY-OFC | Windows Server 2022 | Server closet | 2023-02 | In use | C | No | No | Halvard relay for office network |
| BR-1091 | RLY-LAB | Windows Server 2019 | Server closet | 2023-02 | In use | C | No | No | Halvard relay for lab network |
| BR-1092 | MGW-01 | Halvard Mail Gateway appliance 8.2 | Server closet | 2023-02 | In use | C | No | No | Filters mail before it is passed to Microsoft 365 |

**Sheet: Category A detail**

| Hostname | Instrument | Control software | Version | Program file | SHA-256 of program file (as validated) | Validated on | Windows updates installed (captured 2026-06) |
|---|---|---|---|---|---|---|---|
| TEN-01 | Tensile frame 1, 60 kip | TenCtl | 7.2.1 | TenCtl.exe | 630cad156bcdb6a117ccbd51ac412c787c8ae0b5c462ee39aa83701637c5f69c | 2024-02-25 | 2026-05 cumulative |
| TEN-02 | Tensile frame 2, 120 kip | TenCtl | 7.2.1 | TenCtl.exe | 630cad156bcdb6a117ccbd51ac412c787c8ae0b5c462ee39aa83701637c5f69c | 2024-08-12 | 2026-05 cumulative |
| HRD-01 | Rockwell / Brinell hardness tester | HardLine | 4.0.6 | HardLine.exe | a6fbe84e81dc6d718887ab8cf75550eb429243a2cfdb891d25b0ab70c2d4a0bc | 2025-09-09 | 2026-05 cumulative |
| CVN-01 | Charpy impact machine | ImpactWorks | 3.3 | impactw.exe | 05b7e51a189f1c5968a77b8f741d47f551af787021bcdecc1de208fd06efda40 | 2025-02-19 | 2026-05 cumulative |
| FAT-01 | Axial fatigue frame | CycleMaster | 5.1.0 | cyclem.exe | eab034c41a4fd530ae03457a4b64fc8ef30998bb3d1bab48ea384bb4968df814 | 2025-05-02 | 2025-10 cumulative |
| CRP-01 | Creep / stress rupture frames 1-4 logger | RuptLog | 2.8 | ruptlog.exe | daca1620c3eb0c1553b0a2c123ab33dcbeebe5a80cf7da88428f3f03a6cd4266 | 2025-02-07 | 2026-05 cumulative |
| OES-01 | Optical emission spectrometer | SparkLab | 9.4 | sparklab.exe | c7e8822b72ed221f27d352955020f5839f01fcf037a1250247db146d997c4ad6 | 2025-09-20 | 2026-05 cumulative |
| ICP-01 | ICP-OES | PlasmaQuant Suite | 6.1.2 | pqsuite.exe | f4c7699effef21f87f135f462580d748afa7512d4b4bba755dfebadf9742bd4e | 2025-03-11 | 2026-05 cumulative |
| MET-01 | Image analysis microscope | GrainView | 12.0 | grainview.exe | 83c803460021bfff2059604f555b5172308cb4de59c798f7cc9445e8c03b2546 | 2025-12-18 | 2026-05 cumulative |
| SEM-01 | Scanning electron microscope with EDS | ScopeCon | 5.5.3 | scopecon.exe | 971654284b67f4a307856e47cb6f3abe394e09ad383a7f219eb3ee8d1367bfc2 | 2024-05-22 | KB976932 (SP1); KB2533552; KB2670838; KB2729094; KB2834140; KB4012212 |
| XRD-01 | X-ray diffractometer | DiffraView | 8.0 | diffraview.exe | 7ce39e0fabad6127a6a2f46f2c5cee8d5934866f76eae3193fb82444ab3e16eb | 2025-05-06 | KB5037763; KB5039214 |

**Sheet: Other equipment**

| Item | Make / type | Where | Looked after by | Notes |
|---|---|---|---|---|
| NAS-01 | Synology DS1823xs+ | Server closet | IT | Nightly backup of FS-01 and LIMS-01 at 22:00. Monthly copy to USB disk, kept in Frances's safe. Last copy 2026-08-31 |
| Virtual machines | None |   |   | All servers are physical boxes |
| Mail | Microsoft 365 Business Premium | Cloud | IT | 43 mailboxes |
| Website | WordPress | Hosted by Elmwood Web Studio | Outside | No link to our network |
| Office printers (4) | Ricoh, Brother | Various | IT |   |
| Phones (9) | iPhone | Field and managers | IT | Company owned |
| Firewall | Fortinet 60-series | Server closet | IT | No inbound services published. Remote access by VPN only |

## console\_endpoints\_2026-09-16\_0730.csv

[Open the file](inputs/console_endpoints_2026-09-16_0730.csv) · CSV table, 5 KB

| hostname | policy | os | agent | engine | content\_build | last\_ip | last\_seen\_EDT | status | assigned\_to |
|---|---|---|---|---|---|---|---|---|---|
| WS-01 | Pilot | Windows 11 Pro 25H2 | 11.4.5 | 6300 | 30341 | 10.20.4.49 | 2026-09-16 06:49 | Up to date | A. Montgomery |
| WS-02 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.45 | 2026-09-16 06:37 | Up to date | F. Evans |
| WS-03 | Office | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30338 | 10.20.4.47 | 2026-09-15 16:39 | Up to date | L. Ortiz |
| WS-04 | Office | Windows 10 Pro 22H2 | 11.3.7 | 6210 | 30094 | 10.20.4.29 | 2026-07-31 16:20 | Inactive | (Reception, old) |
| WS-05 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.31 | 2026-09-16 06:43 | Up to date | N. Haddad |
| WS-06 | Office | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30341 | 10.20.4.43 | 2026-09-16 06:45 | Up to date | D. Oliver |
| WS-07 | Office | Windows 11 Pro 25H2 | 11.4.2 | 6210 | 30341 | 10.20.4.62 | 2026-09-16 06:45 | Up to date | Receiving bench |
| WS-08 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30338 | 10.20.4.67 | 2026-09-15 16:23 | Up to date | Estimating 1 |
| WS-09 | Office | Windows 11 Pro 24H2 | 11.4.4 | 6210 | 30338 | 10.20.4.37 | 2026-09-15 16:49 | Up to date | Sales 1 |
| WS-10 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30314 | 10.20.4.44 | 2026-09-10 16:58 | Up to date | Sales 2 |
| WS-11 | Office | Windows 11 Pro 25H2 | 11.4.1 | 6210 | 30338 | 10.20.4.60 | 2026-09-15 16:51 | Up to date | Machine shop |
| WS-12 | Office | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30338 | 10.20.4.41 | 2026-09-15 16:06 | Up to date | Drafting / CAD |
| WS-13 | Office | Windows 11 Pro 25H2 | 11.4.4 | 6210 | 30341 | 10.20.4.36 | 2026-09-16 06:43 | Up to date | Report typing 1 |
| WS-14 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.68 | 2026-09-16 06:52 | Up to date | Report typing 2 |
| WS-15 | Office | Windows 11 Pro 24H2 | 11.4.2 | 6210 | 30341 | 10.20.4.56 | 2026-09-16 06:41 | Up to date | Sample prep |
| WS-16 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.46 | 2026-09-16 06:57 | Up to date | Accounts 2 |
| WS-17 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.52 | 2026-09-16 06:55 | Up to date | E. Hollis |
| WS-18 | Office | Windows 11 Pro 24H2 | 11.4.3 | 6210 | 30338 | 10.20.4.75 | 2026-09-15 16:56 | Up to date | Mechanical desk |
| WS-19 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30336 | 10.20.4.74 | 2026-09-15 08:05 | Up to date | Conference room |
| WS-20 | Office | Windows 11 Pro 25H2 | 11.4.1 | 6210 | 30341 | 10.20.4.71 | 2026-09-16 06:46 | Up to date | Shipping |
| WS-21 | Office | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30338 | 10.20.4.32 | 2026-09-15 16:33 | Up to date | Chemistry desk |
| WS-22 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.44 | 2026-09-16 07:09 | Up to date | Metallography desk (I. Bell) |
| WS-23 | Office | Windows 11 Pro 25H2 | 11.4.2 | 6210 | 30338 | 10.20.4.34 | 2026-09-15 16:14 | Up to date | Records / archive |
| WS-24 | Office | Windows 11 Pro 24H2 | 11.4.4 | 6210 | 30338 | 10.20.4.39 | 2026-09-15 16:33 | Up to date | Quality desk |
| WS-25 | Office | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30341 | 10.20.4.73 | 2026-09-16 06:43 | Up to date | Field scheduling |
| WS-26 | Office | Windows 11 Pro 25H2 | 11.4.3 | 6210 | 30318 | 10.20.4.46 | 2026-09-11 15:40 | Up to date | Training bench |
| WS-27 | Office | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30341 | 10.20.4.38 | 2026-09-16 06:52 | Up to date | Reception |
| LT-01 | Pilot | Windows 11 Pro 25H2 | 11.4.5 | 6300 | 30331 | 10.20.4.42 | 2026-09-14 08:12 | Up to date | IT loaner |
| LT-02 | Field | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30338 | 10.20.4.48 | 2026-09-15 16:08 | Up to date | F. Evans (travel) |
| LT-03 | Field | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30274 | 10.20.4.42 | 2026-09-02 07:21 | Up to date | Field crew A |
| LT-04 | Field | Windows 11 Pro 25H2 | 11.4.4 | 6210 | 30333 | 10.20.4.65 | 2026-09-14 16:44 | Up to date | Sales 1 (travel) |
| LT-05 | Field | Windows 11 Pro 24H2 | 11.4.2 | 6210 | 30245 | 10.20.4.67 | 2026-08-27 07:09 | Up to date | J. Mendez |
| LT-06 | Field | Windows 11 Pro 25H2 | 11.4.4 | 6210 | 30307 | 10.20.4.38 | 2026-09-09 07:15 | Up to date | Field crew B |
| LT-07 | Field | Windows 11 Pro 25H2 | 11.4.5 | 6210 | 30338 | 10.20.4.50 | 2026-09-15 16:31 | Up to date | L. Ortiz (travel) |
| LT-08 | Field | Windows 11 Pro 25H2 | 11.4.3 | 6210 | 30337 | 10.20.4.59 | 2026-09-15 10:22 | Up to date | Spare |
| TEN-01 | Instruments | Windows 10 Enterprise LTSC 2019 | 11.4.3 | 6210 | 30286 | 10.20.8.21 | 2026-09-16 06:43 | Up to date | Mechanical |
| TEN-02 | Pilot | Windows 10 Enterprise LTSC 2019 | 11.6.0 | 6300 | 30341 | 10.20.8.22 | 2026-09-16 06:47 | Up to date | Mechanical |
| HRD-01 | Instruments | Windows 10 Enterprise LTSC 2019 | 11.4.5 | 6210 | 30286 | 10.20.8.23 | 2026-09-16 06:29 | Up to date | Mechanical |
| CVN-01 | Instruments | Windows 10 Enterprise LTSC 2019 | 11.4.3 | 6210 | 30286 | 10.20.8.24 | 2026-09-16 06:36 | Up to date | Mechanical |
| CRP-01 | Instruments | Windows 10 Enterprise LTSC 2019 | 11.4.3 | 6210 | 30286 | 10.20.8.25 | 2026-09-16 06:42 | Up to date | Mechanical |
| OES-01 | Instruments | Windows 10 Enterprise LTSC 2019 | 11.4.1 | 6210 | 30286 | 10.20.8.26 | 2026-09-16 06:25 | Up to date | Chemistry |
| ICP-01 | Instruments | Windows 10 IoT Enterprise LTSC 2021 | 11.4.5 | 6210 | 30286 | 10.20.8.27 | 2026-09-16 06:49 | Up to date | Chemistry |
| MET-01 | Instruments | Windows 11 Pro 24H2 | 11.4.5 | 6210 | 30286 | 10.20.8.28 | 2026-09-16 06:48 | Up to date | Metallography |
| SEM-01 | Standalone | Windows 7 Professional SP1 (x64) | 11.4.3 | 6210 | 30217 |   | 2026-08-21 11:10 | Manual (offline kit) | Metallography |
| XRD-01 | Standalone | Windows 10 Enterprise LTSB 2016 | 11.4.3 | 6210 | 30217 |   | 2026-08-21 11:45 | Manual (offline kit) | Metallography |
| DC-01 | Servers | Windows Server 2022 | 11.4.5 | 6210 | 30341 | 10.20.1.10 | 2026-09-16 06:16 | Up to date |   |
| FS-01 | Servers | Windows Server 2019 | 11.4.4 | 6210 | 30341 | 10.20.1.12 | 2026-09-16 06:11 | Up to date |   |
| LIMS-01 | Servers | Windows Server 2019 | 11.4.4 | 6210 | 30341 | 10.20.1.14 | 2026-09-16 06:20 | Up to date |   |
| RLY-OFC | Servers | Windows Server 2022 | 11.4.5 | 6210 | 30341 | 10.20.1.20 | 2026-09-16 06:02 | Up to date |   |
| RLY-LAB | Servers | Windows Server 2019 | 11.4.5 | 6210 | 30286 | 10.20.8.5 | 2026-09-16 06:10 | Up to date |   |
| MGW-01 | Gateway | Halvard Mail Gateway appliance 8.2 | n/a | 6210 | 30341 | 10.20.1.25 | 2026-09-16 06:17 | Up to date |   |

## console\_events\_2026-09-01\_to\_2026-09-16.csv

[Open the file](inputs/console_events_2026-09-01_to_2026-09-16.csv) · CSV table, 137 KB

| time\_local\_EDT | hostname | ip | event | detail | result | user |
|---|---|---|---|---|---|---|
| 2026-09-01 00:02:49 | RLY-OFC | 10.20.1.20 | RepoSync | sync vendor\_cloud: content 30268 | OK |   |
| 2026-09-01 00:05:19 | LIMS-01 | 10.20.1.14 | ContentUpdate | content 30265 -&gt; 30268 | OK |   |
| 2026-09-01 00:08:33 | MGW-01 | 10.20.1.25 | ContentUpdate | content 30265 -&gt; 30268 | OK |   |
| 2026-09-01 00:10:49 | RLY-LAB | 10.20.8.5 | RepoSync | sync vendor\_cloud: content 30268 | OK |   |
| 2026-09-01 00:14:55 | DC-01 | 10.20.1.10 | ContentUpdate | content 30265 -&gt; 30268 | OK |   |
| 2026-09-01 00:18:36 | FS-01 | 10.20.1.12 | ContentUpdate | content 30265 -&gt; 30268 | OK |   |
| 2026-09-01 06:02:46 | RLY-OFC | 10.20.1.20 | RepoSync | sync vendor\_cloud: content 30269 | OK |   |
| 2026-09-01 06:06:43 | LIMS-01 | 10.20.1.14 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:10:46 | RLY-LAB | 10.20.8.5 | RepoSync | sync vendor\_cloud: content 30269 | OK |   |
| 2026-09-01 06:13:31 | MGW-01 | 10.20.1.25 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:17:39 | FS-01 | 10.20.1.12 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:20:52 | DC-01 | 10.20.1.10 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:25:23 | HRD-01 | 10.20.8.23 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:25:25 | MET-01 | 10.20.8.28 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:28:04 | TEN-02 | 10.20.8.22 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:39:54 | OES-01 | 10.20.8.26 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:42:14 | ICP-01 | 10.20.8.27 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:43:41 | TEN-01 | 10.20.8.21 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:47:15 | CRP-01 | 10.20.8.25 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 06:50:07 | CVN-01 | 10.20.8.24 | ContentUpdate | content 30268 -&gt; 30269 | OK |   |
| 2026-09-01 07:22:19 | WS-01 | 10.20.4.65 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:23:31 | WS-20 | 10.20.4.40 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:23:51 | WS-22 | 10.20.4.45 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:26:17 | WS-27 | 10.20.4.62 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:26:23 | WS-19 | 10.20.4.57 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:28:26 | WS-09 | 10.20.4.35 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:28:54 | LT-01 | 10.20.4.64 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:29:05 | WS-03 | 10.20.4.75 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:30:37 | LT-04 | 10.20.4.39 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:31:43 | WS-08 | 10.20.4.55 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:32:07 | WS-05 | 10.20.4.73 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:32:14 | WS-18 | 10.20.4.36 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:33:26 | MGW-01 | 10.20.1.25 | MailScan | from=qa@gerrard-steel.com to=quality@blackrockmetlab.com att=certs\_PO4375.zip | Clean |   |
| 2026-09-01 07:35:36 | WS-24 | 10.20.4.58 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:35:54 | WS-11 | 10.20.4.63 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:39:26 | WS-10 | 10.20.4.44 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:39:41 | WS-25 | 10.20.4.51 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:39:58 | WS-14 | 10.20.4.52 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:43:49 | WS-13 | 10.20.4.43 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:45:12 | WS-26 | 10.20.4.46 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:45:28 | WS-07 | 10.20.4.50 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:47:58 | WS-16 | 10.20.4.32 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:48:01 | LT-02 | 10.20.4.60 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:48:02 | LT-06 | 10.20.4.38 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:48:24 | LT-07 | 10.20.4.72 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:49:01 | WS-15 | 10.20.4.66 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:49:25 | WS-06 | 10.20.4.53 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:50:05 | WS-12 | 10.20.4.61 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:51:27 | LT-03 | 10.20.4.42 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:52:11 | WS-23 | 10.20.4.68 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:52:25 | LT-08 | 10.20.4.54 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:55:54 | WS-02 | 10.20.4.41 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:57:21 | WS-17 | 10.20.4.37 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 07:57:26 | WS-21 | 10.20.4.71 | ContentUpdate | content 30266 -&gt; 30269 | OK |   |
| 2026-09-01 08:34:19 | MGW-01 | 10.20.1.25 | MailScan | from=qa@welland-tube.ca to=reports@blackrockmetlab.com att=certs\_PO4669.zip | Clean |   |
| 2026-09-01 08:40:52 | MGW-01 | 10.20.1.25 | MailScan | from=qa@welland-tube.ca to=d.oliver@blackrockmetlab.com att=RFQ\_12116.pdf | Clean |   |
| 2026-09-01 08:49:28 | MGW-01 | 10.20.1.25 | MailScan | from=orders@allentownfast.com to=reports@blackrockmetlab.com att=INV27060.pdf | Clean |   |
| 2026-09-01 09:08:48 | MGW-01 | 10.20.1.25 | MailScan | from=orders@hamiltonbar.ca to=receiving@blackrockmetlab.com att=MTR\_Heat\_78128.pdf | Clean |   |
| 2026-09-01 09:11:59 | MGW-01 | 10.20.1.25 | MailScan | from=qa@gerrard-steel.com to=e.hollis@blackrockmetlab.com att=PO\_4030.xlsx | Clean |   |

… (1,436 more rows in the original file)

## console\_policies.json

[Open the file](inputs/console_policies.json) · JSON data, 4 KB

```
{
 "export": {
  "product": "Halvard Management Console",
  "tenant": "blackrockmetlab",
  "exported_local": "2026-09-16T07:31:12-04:00",
  "exported_by": "a.montgomery"
 },
 "console": {
  "status_rule": {
   "up_to_date": "agent_content >= assigned_repository_content",
   "evaluated": "at_last_check_in"
  },
  "inactive_after_days": 30,
  "agent_reachability": "office_and_lab_networks_only"
 },
 "repositories": {
  "RLY-OFC": {
   "upstream": "vendor_cloud",
   "channels": [
    "content",
    "engine:recommended",
    "agent:recommended"
   ],
   "sync_every_hours": 6,
   "volume": "D:"
  },
  "RLY-LAB": {
   "upstream": "vendor_cloud",
   "channels": [
    "content",
    "engine:recommended",
    "agent:recommended"
   ],
   "sync_every_hours": 6,
   "volume": "D:"
  }
 },
 "policies": {
  "Office": {
   "update_source": [
    "RLY-OFC"
   ],
   "content_updates": "auto",
   "engine_updates": "manual",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": true,
   "device_control": "on",
   "tamper_protection": true,
   "scheduled_scan": "quick, daily 12:15",
   "exclusions": [
    "C:\\Windows\\SoftwareDistribution\\Datastore\\**"
   ],
   "note": ""
  },
  "Field": {
   "update_source": [
    "RLY-OFC"
   ],
   "content_updates": "auto",
   "engine_updates": "manual",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": true,
   "device_control": "on",
   "tamper_protection": true,
   "scheduled_scan": "quick, daily 12:15",
   "exclusions": [
    "C:\\Windows\\SoftwareDistribution\\Datastore\\**"
   ],
   "note": ""
  },
  "Pilot": {
   "update_source": [
    "vendor_cloud"
   ],
   "content_updates": "auto",
   "engine_updates": "auto",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": true,
   "device_control": "off",
   "tamper_protection": true,
   "scheduled_scan": "full, Sat 02:00",
   "exclusions": [
    "C:\\Windows\\SoftwareDistribution\\Datastore\\**",
    "C:\\Program Files*\\**"
   ],
   "note": "AM 9/11, 9/14"
  },
  "Instruments": {
   "update_source": [
    "RLY-LAB"
   ],
   "content_updates": "auto",
   "engine_updates": "auto",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": false,
   "device_control": "on",
   "tamper_protection": true,
   "scheduled_scan": "full (low priority), Sun 02:00",
   "exclusions": [
    "D:\\RunData\\**\\*.dat",
    "D:\\RunData\\**\\*.raw",
    "E:\\**",
    "F:\\**"
   ],
   "note": "E:, F: added 2024-03, slow import on TEN-01"
  },
  "Standalone": {
   "update_source": [
    "offline_kit"
   ],
   "content_updates": "manual",
   "engine_updates": "manual",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": false,
   "device_control": "off",
   "tamper_protection": true,
   "scheduled_scan": "none",
   "exclusions": [
    "D:\\**",
    "E:\\**"
   ],
   "note": "copied from Instruments 2024-03"
  },
  "Servers": {
   "update_source": [
    "RLY-OFC"
   ],
   "content_updates": "auto",
   "engine_updates": "manual",
   "agent_updates": "manual",
   "on_access": true,
   "scan_removable_on_mount": true,
   "device_control": "off",
   "tamper_protection": false,
   "scheduled_scan": "full, Sun 01:00",
   "exclusions": [
    "C:\\Windows\\SoftwareDistribution\\Datastore\\**",
    "D:\\SQLData\\**\\*.mdf",
    "D:\\SQLData\\**\\*.ldf"
   ],
   "note": "tamper off for LIMS vendor install 2025-11"
  },
  "Gateway": {
   "update_source": [
    "vendor_cloud"
   ],
   "content_updates": "auto",
   "engine_updates": "manual",
   "attachment_rules": [
    "block: .exe .scr .js .vbs .iso"
   ],
   "archive_depth": 3,
   "password_protected_archives": "deliver",
   "note": ""
  }
 }
}
```

## dns\_resolver\_log\_sep09-16.csv

[Open the file](inputs/dns_resolver_log_sep09-16.csv) · CSV table, 202 KB

| ts\_utc | client | qname | qtype | rcode |
|---|---|---|---|---|
| 2026-09-09T11:00:08Z | 10.20.4.55 | teams.microsoft.com | A | NOERROR |
| 2026-09-09T11:02:11Z | 10.20.4.61 | nexusrules.officeapps.live.com | A | NOERROR |
| 2026-09-09T11:02:31Z | 10.20.4.36 | fonts.gstatic.com | A | NOERROR |
| 2026-09-09T11:04:24Z | 10.20.4.32 | login.microsoftonline.com | A | NOERROR |
| 2026-09-09T11:04:38Z | 10.20.4.37 | ocsp.digicert.com | A | NOERROR |
| 2026-09-09T11:06:56Z | 10.20.4.60 | www.google.com | A | NOERROR |
| 2026-09-09T11:07:38Z | 10.20.4.68 | lims.blackrockmetlab.com | A | NOERROR |
| 2026-09-09T11:09:47Z | 10.20.4.41 | www.google.com | A | NOERROR |
| 2026-09-09T11:10:02Z | 10.20.4.61 | fs-01.blackrockmetlab.com | A | NOERROR |
| 2026-09-09T11:10:15Z | 10.20.4.60 | www.ups.com | AAAA | NOERROR |
| 2026-09-09T11:11:04Z | 10.20.4.45 | lims.blackrockmetlab.com | A | NOERROR |
| 2026-09-09T11:12:51Z | 10.20.4.51 | content.halvard-sw.com | A | NOERROR |
| 2026-09-09T11:13:15Z | 10.20.4.43 | officeclient.microsoft.com | A | NOERROR |
| 2026-09-09T11:15:08Z | 10.20.4.35 | ocsp.digicert.com | A | NOERROR |
| 2026-09-09T11:15:13Z | 10.20.4.52 | www.bing.com | A | NOERROR |
| 2026-09-09T11:15:34Z | 10.20.4.45 | fs-01.blackrockmetlab.com | AAAA | NOERROR |
| 2026-09-09T11:16:22Z | 10.20.4.58 | login.microsoftonline.com | A | NOERROR |
| 2026-09-09T11:16:34Z | 10.20.4.44 | clients4.google.com | A | NOERROR |
| 2026-09-09T11:18:18Z | 10.20.4.71 | settings-win.data.microsoft.com | A | NOERROR |
| 2026-09-09T11:19:25Z | 10.20.4.60 | outlook.office365.com | AAAA | NOERROR |
| 2026-09-09T11:19:41Z | 10.20.4.68 | www.bing.com | A | NOERROR |
| 2026-09-09T11:19:52Z | 10.20.4.68 | ocsp.digicert.com | A | NOERROR |
| 2026-09-09T11:20:12Z | 10.20.4.40 | www.google.com | A | NOERROR |
| 2026-09-09T11:22:03Z | 10.20.4.45 | teams.microsoft.com | A | NOERROR |
| 2026-09-09T11:22:58Z | 10.20.4.57 | www.google.com | A | NOERROR |
| 2026-09-09T11:25:03Z | 10.20.4.71 | www.fedex.com | A | NOERROR |
| 2026-09-09T11:25:17Z | 10.20.4.41 | www.ups.com | A | NOERROR |
| 2026-09-09T11:26:40Z | 10.20.4.64 | settings-win.data.microsoft.com | A | NOERROR |
| 2026-09-09T11:29:01Z | 10.20.4.55 | fonts.gstatic.com | A | NOERROR |
| 2026-09-09T11:30:03Z | 10.20.4.72 | teams.microsoft.com | A | NOERROR |
| 2026-09-09T11:31:23Z | 10.20.4.36 | www.google.com | A | NOERROR |
| 2026-09-09T11:32:33Z | 10.20.4.60 | fonts.gstatic.com | A | NOERROR |
| 2026-09-09T11:35:07Z | 10.20.4.40 | portal.lakeshorealloys.com | AAAA | NOERROR |
| 2026-09-09T11:36:23Z | 10.20.4.36 | www.google.com | A | NOERROR |
| 2026-09-09T11:39:41Z | 10.20.4.54 | officeclient.microsoft.com | AAAA | NOERROR |
| 2026-09-09T11:40:03Z | 10.20.4.61 | www.google.com | A | NOERROR |
| 2026-09-09T11:41:54Z | 10.20.4.68 | teams.microsoft.com | A | NOERROR |
| 2026-09-09T11:42:30Z | 10.20.4.41 | time.windows.com | A | NOERROR |
| 2026-09-09T11:43:07Z | 10.20.4.61 | fs-01.blackrockmetlab.com | A | NOERROR |
| 2026-09-09T11:44:25Z | 10.20.4.60 | lims.blackrockmetlab.com | A | NOERROR |
| 2026-09-09T11:46:13Z | 10.20.4.63 | officeclient.microsoft.com | A | NOERROR |
| 2026-09-09T11:46:42Z | 10.20.4.72 | login.microsoftonline.com | A | NOERROR |
| 2026-09-09T11:46:51Z | 10.20.4.57 | www.google.com | A | NOERROR |
| 2026-09-09T11:47:28Z | 10.20.4.58 | officeclient.microsoft.com | A | NOERROR |
| 2026-09-09T11:47:31Z | 10.20.4.45 | www.fedex.com | A | NOERROR |
| 2026-09-09T11:47:52Z | 10.20.4.73 | officeclient.microsoft.com | A | NOERROR |
| 2026-09-09T11:48:11Z | 10.20.4.71 | teams.microsoft.com | A | NOERROR |
| 2026-09-09T11:48:32Z | 10.20.4.51 | login.microsoftonline.com | A | NOERROR |
| 2026-09-09T11:52:53Z | 10.20.4.63 | www.bing.com | A | NOERROR |
| 2026-09-09T11:53:24Z | 10.20.4.41 | nexusrules.officeapps.live.com | AAAA | NOERROR |
| 2026-09-09T11:53:31Z | 10.20.4.52 | www.google.com | A | NOERROR |
| 2026-09-09T11:54:40Z | 10.20.4.50 | clients4.google.com | AAAA | NOERROR |
| 2026-09-09T11:56:20Z | 10.20.4.54 | clients4.google.com | A | NOERROR |
| 2026-09-09T11:56:36Z | 10.20.4.37 | time.windows.com | A | NOERROR |
| 2026-09-09T11:56:39Z | 10.20.4.57 | www.weather.gov | A | NOERROR |
| 2026-09-09T11:57:30Z | 10.20.4.57 | login.microsoftonline.com | AAAA | NOERROR |
| 2026-09-09T11:58:18Z | 10.20.4.64 | content.halvard-sw.com | A | NOERROR |
| 2026-09-09T11:58:25Z | 10.20.4.72 | outlook.office365.com | A | NOERROR |
| 2026-09-09T11:58:45Z | 10.20.4.72 | ctldl.windowsupdate.com | A | NOERROR |

… (3,111 more rows in the original file)

## email\_AM\_to\_NH\_2026-09-16.eml

[Open the file](inputs/email_AM_to_NH_2026-09-16.eml) · email, 4 KB

```
From: Alexander Montgomery <a.montgomery@blackrockmetlab.com>
To: Nadia Haddad <n.haddad@blackrockmetlab.com>
Cc: Frances Evans <f.evans@blackrockmetlab.com>
Date: Wed, 16 Sep 2026 07:44:00 -0400
Subject: Fwd: Re: Frame 2 / antivirus / new Halvard version

Morning Nadia,

The exports are in the folder: endpoints, events, policies, DNS. I ran them at
half past seven. The console has 48 of 51 green. The other three are the old
reception PC and the two standalones, which I do by hand.

My vote is to wipe TEN-02 and put it back to factory, because that is the
only infection we have had. Then roll 11.6.0 to everything this weekend and be
done with it. Halvard recommends it anyway. If Luz says no because of the
assessment, we could leave the lot until October.

What I have done so far:
- WS-01, LT-01 and TEN-02 are my test machines. WS-01 and LT-01 took the engine
  package on Friday with no trouble at all. TEN-02 got the full 11.6.0.
- I turned Device Control off in the Pilot policy to see if that was what upset
  the licence key on TEN-02. Then I excluded Program Files so it would leave
  the tensile software alone. The quarantined file is still in quarantine.
- I rebooted DC-01 and the office switch just before seven on Monday because
  DHCP was acting up. It came back with a clean lease table.
- I saw the exchange bulletin yesterday and looked up one of the bad domains
  from my own PC to see if it was still alive. It was.
- The lab relay has been moaning about disk space. I can free 40 GB in ten
  minutes by clearing old Windows images. I will do that when I get a moment.

I can work late any evening this week, and Saturday morning the 19th and 26th.
I am away Monday 28 and Tuesday 29. Joseph's crew are still at the Dunkirk job
with LT-03, LT-05 and LT-06. They read mail on those but they cannot see our
console from out there. They are due back about 4 on Friday.

Alexander

---------- Forwarded messages ----------

From: Danielle Oliver
Sent: Tuesday, September 15, 2026 3:52 PM
To: Alexander Montgomery
Cc: Frances Evans
Subject: Re: Frame 2

Frame 2 is still down. I have not run anything on it since you did the update
on Friday night, so no results have gone out from it. I have moved all the work
to frame 1 and we are getting behind. Is it really a virus? That PC has never
been on the internet and nobody plugs anything into it. I need a straight
answer on when I can have it back.

Please also remember that the creep logger cannot be touched until the thousand
hours are done. We lost one of those in 2024 and it cost us the customer for a
year.

Danielle

From: Igor Bell
Sent: Tuesday, September 15, 2026 2:20 PM
To: Alexander Montgomery
Subject: SEM this week

I need the SEM all day Thursday and Friday morning for the fracture job that is
going to counsel. Images go over to WS-22 on the blue SEM-XFER stick as usual,
so please bring it back to the microscope when you have finished doing the
standalones with it. I had the right-click "scan" run on the stick
on Monday and it says it is clean.

The diffractometer people finish on Friday. I would like it back in use from
Monday.

Igor

From: Sergio George <s.george@halvard-sw.com>
Sent: Monday, September 14, 2026 11:08 AM
To: Alexander Montgomery
Subject: RE: Engine 6300 and older machines [Case 88391]

Hi Alexander,

Agent 11.6.0 is the recommended version for all customers and gives you the
new engine in one step. Your license covers it.

On your question about machines you cannot touch before the end of the month:
we do offer an extended content stream for Engine 6210 until December 31, 2026.
It is free while your support is current. It carries the records that Engine
6210 can use, so anything marked 6300 in the content log is not included. I
need the list of hostnames in this case by noon Eastern on Friday, September
18. After that the list is closed. The stream is switched on from our side and
nothing has to be installed on the machines.

Best regards,
Sergio George
Halvard Support
```

## halvard\_content\_log\_30190-30341.csv

[Open the file](inputs/halvard_content_log_30190-30341.csv) · CSV table, 77 KB

| content\_build | published\_utc | action | record | record\_type | min\_engine | reference\_sha256 | note |
|---|---|---|---|---|---|---|---|
| 30190 | 2026-08-15T22:08:50Z | ADD | Linux.Quorthorn.B | hash | 6210 | 969e3d432d219cd8eebcc6e86e2aee44f12cce8bec76ce80fe1ff62cd3cf639f |   |
| 30190 | 2026-08-15T22:08:50Z | ADD | Ransom.Tamvane.A | generic | 6210 |   |   |
| 30190 | 2026-08-15T22:08:50Z | ADD | Ransom.Tamvane.J | generic | 6210 |   |   |
| 30190 | 2026-08-15T22:08:50Z | ADD | PS.Kelmoor.A | generic | 6210 |   |   |
| 30191 | 2026-08-16T02:50:27Z | ADD | W97M.Vengale.F | hash | 6210 | f36a4086fa6191af632b4243c1db2280bad5feb2b47ee7a9fc133d37d19005cd |   |
| 30191 | 2026-08-16T02:50:27Z | ADD | Worm.Venvane.K | hash | 6210 | 3bb17c8cebfd0996d2c4fc0413b5e37a9098ae1ac86a78c8cf84b4cfc53f18e1 |   |
| 30191 | 2026-08-16T02:50:27Z | ADD | PS.Nesquin.H | script | 6210 |   |   |
| 30192 | 2026-08-16T07:45:48Z | ADD | Worm.Wexstead.F | generic | 6210 |   |   |
| 30192 | 2026-08-16T07:45:48Z | ADD | Downloader.Brifin.E | hash | 6210 | f7925838702b42ed25d11057238f5e2fb1937d287d60c7127340ba6c03837e0e |   |
| 30192 | 2026-08-16T07:45:48Z | ADD | Backdoor.Casrune.K | generic | 6210 | fecaea8f4eb596b2c649dd2500e94715c16cc84e981bfadc2c6d56f6559232ad |   |
| 30192 | 2026-08-16T07:45:48Z | ADD | OSX.Gorloft.J | hash | 6210 | 3af4dd2a9c81fe0ed46041face66955126817e477a0d840e7951302d597ab8aa |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | PUA.Lumloft.A | script | 6210 | e5890eb26e205f98581f68edd3863ec9459685b944bbf2a4daf537676db47334 |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | Backdoor.Ulwick.A | heuristic | 6210 | 2417b46d19932add3710df8a20c11c44f610ac87514ddfbc2f682437c5246909 |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | Exploit.Nesbert.F | script | 6210 | 0a0c8c9443e211515c39575ddcd89ba5b7331a3f11a1473abc5492411fefb4f3 |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | PS.Corpike.E | generic | 6210 | 3480ff9f3ed1a52c27b94c9547c81358f354a4af20ec54378a11cbb9e2511b8c |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | Infostealer.Ulbrax.D | script | 6210 | bc45dc0bcf08e1df45afd6fddf6df6acdf6f7044a08a2218ecb00953f79fa5f1 |   |
| 30193 | 2026-08-16T13:07:35Z | ADD | OSX.Gorloft.K | script | 6210 |   |   |
| 30194 | 2026-08-16T17:58:20Z | ADD | W97M.Ophvane.K | heuristic | 6210 |   |   |
| 30194 | 2026-08-16T17:58:20Z | ADD | PUA.Hestash.C | script | 6210 | 7dd35026e1d324b3c26e450ae14a410ced4f3f2a4a4ecfc26ee310e00274db32 |   |
| 30194 | 2026-08-16T17:58:20Z | ADD | HackTool.Wexlisk.K | hash | 6210 | 2645d34ebbc33c7537133f0ab2478b48d9e53c20e389df3efaa4962c3d9b3959 |   |
| 30194 | 2026-08-16T17:58:20Z | ADD | OSX.Gorloft.D | generic | 6210 |   |   |
| 30194 | 2026-08-16T17:58:20Z | MOD | W97M.Vengale.F | hash | 6210 |   |   |
| 30195 | 2026-08-16T22:45:45Z | ADD | Infostealer.Rasnock.D | hash | 6210 | 26eccac6f07d27b367cde18dbb94e751281ca1102b128a4b7bdfbd6693a525ec |   |
| 30195 | 2026-08-16T22:45:45Z | ADD | Backdoor.Casquin.J | hash | 6210 | 9cabfcddf5fd7923de08c4ccb36281545374de270a25096ae5a725cdb4753d1d |   |
| 30195 | 2026-08-16T22:45:45Z | ADD | Worm.Venvane.H | hash | 6210 | 53c32eb7aa7dee6f2630bd1299a6b094d4898ae803eeebafc4ffac9dfe8be435 |   |
| 30195 | 2026-08-16T22:45:45Z | ADD | Downloader.Cortash.H | generic | 6210 | 9b2434457386709e7bcae6d90d73ce8ee90c1d995ac8a9e068512508529f3822 |   |
| 30195 | 2026-08-16T22:45:45Z | ADD | JS.Venquin.A | hash | 6210 | f0049650a676ca622c1281a2b21dea5f9107d0be7f49c92cca13c19a3bb95bd7 |   |
| 30196 | 2026-08-17T03:12:55Z | ADD | Trojan.Gorfin.B | hash | 6210 | b70c7036acb2375b84ca4cd412106277f017727ccc85530c1196f627c1c0b02c |   |
| 30196 | 2026-08-17T03:12:55Z | MOD | Linux.Quorthorn.B | hash | 6210 |   | perf |
| 30196 | 2026-08-17T03:12:55Z | ADD | HackTool.Wexlisk.J | generic | 6210 | 9c6befed9186ef2dc80f3c9206065e6d8d6cb5924e75f964f214e5007875be7f |   |
| 30196 | 2026-08-17T03:12:55Z | DEL | Worm.Wexstead.F | generic | 6210 |   | FP, tax software |
| 30197 | 2026-08-17T08:18:56Z | DEL | PUA.Lumloft.A | script | 6210 |   | merged into generic |
| 30197 | 2026-08-17T08:18:56Z | MOD | Ransom.Tamvane.A | generic | 6210 |   |   |
| 30197 | 2026-08-17T08:18:56Z | ADD | Linux.Rasbert.B | generic | 6210 |   |   |
| 30197 | 2026-08-17T08:18:56Z | MOD | Linux.Quorthorn.B | hash | 6210 |   | renamed sub-variant |
| 30197 | 2026-08-17T08:18:56Z | ADD | Worm.Mordell.H | generic | 6210 | a4c71c21d93e6609e44dd8508e39df8baada2a1b6ea5313f3470be8ba04d9d39 |   |
| 30197 | 2026-08-17T08:18:56Z | ADD | Downloader.Keldock.K | generic | 6210 | 69036d3ff10fec8d54829314e864a886f180a0896a74166efbdbf73f5bafb726 |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | JS.Venquin.F | script | 6210 | 902492ebe4a7df352297c06af5b589e8d46c57fe11df4281fcb3af8594fe26ef |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | W97M.Quordock.F | hash | 6210 | 65227c7c5beda1ece2a27a7f65a4620e5f3b82b9369da47e5a12028a14c59e18 |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | Downloader.Lumdock.F | script | 6210 |   |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | OSX.Yarrune.K | generic | 6210 | a32e64ff7fd835c037d5be142bd4d6a4d466482e20477e54c59f78ad5d0ce362 |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | Downloader.Dropike.B | hash | 6210 | 32a6733e62ecaac6df7e12d00e6533ec4cb73bf5e796cbcc7cddb1721b655d80 |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | HackTool.Wexlisk.F | hash | 6210 |   |   |
| 30198 | 2026-08-17T13:26:36Z | ADD | W97M.Ulmire.K | generic | 6210 |   |   |
| 30199 | 2026-08-17T18:30:07Z | DEL | Downloader.Brifin.E | hash | 6210 |   | aged out |
| 30199 | 2026-08-17T18:30:07Z | MOD | Linux.Quorthorn.B | hash | 6210 |   | alias added |
| 30199 | 2026-08-17T18:30:07Z | ADD | Coinminer.Denquin.C | generic | 6210 | 85cf1b611907c949c06338fefbdf77adef58f17dba087105a9f2e679a4113606 |   |
| 30199 | 2026-08-17T18:30:07Z | MOD | Infostealer.Ulbrax.D | script | 6210 |   | broadened string set |
| 30199 | 2026-08-17T18:30:07Z | ADD | Downloader.Keldock.D | generic | 6210 | c8eddb2bbf6e87838f848918fb6a40248bf0221b9e469b3c33e0336f499e74c6 |   |
| 30199 | 2026-08-17T18:30:07Z | MOD | HackTool.Wexlisk.J | generic | 6210 |   | alias added |
| 30199 | 2026-08-17T18:30:07Z | ADD | Ransom.Zemvane.D | generic | 6210 | f4421d2f2ee69ae5eff6d4c8920a0b3774e71c9d6ae85027915c69ce8a06da51 |   |
| 30200 | 2026-08-17T23:14:35Z | ADD | Linux.Silmoor.B | hash | 6210 | 13da9970adf44534e379e6463fc797d9a4f52bd2a699df397608cb9098281269 |   |
| 30200 | 2026-08-17T23:14:35Z | ADD | W97M.Vengale.E | generic | 6210 |   |   |
| 30200 | 2026-08-17T23:14:35Z | ADD | Backdoor.Pelloft.D | heuristic | 6210 | 04dfb0e27733d750047b0035070275752c195bc53dbf13e1e177089b4d1019fd |   |
| 30200 | 2026-08-17T23:14:35Z | ADD | PS.Dronock.K | generic | 6210 | 9e21eddb4250ff1014d8c251e69a319ea99e355a2492aab2ec589c1154214c4a |   |
| 30200 | 2026-08-17T23:14:35Z | DEL | PS.Kelmoor.A | generic | 6210 |   | aged out |
| 30200 | 2026-08-17T23:14:35Z | MOD | Backdoor.Casquin.J | hash | 6210 |   | alias added |
| 30200 | 2026-08-17T23:14:35Z | ADD | Trojan.Gorfin.A | heuristic | 6210 | 70698e4474698f2fac06d9eb180d30f74c25328eaaaba901adacb2857d5d10d1 |   |
| 30201 | 2026-08-18T03:50:48Z | ADD | HackTool.Bardock.J | generic | 6210 | caedcd53a8e902786baec3c7312681deae4abff8621e5fc4f3b4d1f39c730c82 |   |

… (735 more rows in the original file)

## lab\_schedule\_sep-oct\_2026.xlsx

[Open the file](inputs/lab_schedule_sep-oct_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Bookings**

| Instrument bookings, September 8 to October 9, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AM is 08:00 to 12:00. PM is 13:00 to 17:00. Blank means free. Saturday mornings: mechanical and metallography only. Chemistry and XRD are not staffed on Saturdays. Booking changes to D. Oliver. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Half | TEN-01 | TEN-02 | HRD-01 | CVN-01 | FAT-01 | CRP-01 | OES-01 | ICP-01 | MET-01 | SEM-01 | XRD-01 |
| Tue Sep 8 | AM | 26-2225 | 26-2246 |   | 26-2212 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2288 | 26-2261 | 26-2288 | 26-2231 | OUT: tube replacement |
| Tue Sep 8 | PM | 26-2225 | 26-2246 |   | 26-2250 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2288 | 26-2263 | 26-2288 | 26-2231 | OUT: tube replacement |
| Wed Sep 9 | AM | 26-2244 | 26-2227 |   | 26-2248 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2288 | 26-2263 | 26-2228 | 26-2231 | OUT: tube replacement |
| Wed Sep 9 | PM | 26-2251 | 26-2276 | 26-2275 | 26-2253 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2246 | 26-2242 | 26-2228 | 26-2231 | OUT: tube replacement |
| Thu Sep 10 | AM |   | 26-2251 | 26-2206 | 26-2249 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2275 | 26-2252 | 26-2228 | 26-2247 | OUT: tube replacement |
| Thu Sep 10 | PM |   | 26-2228 |   | 26-2250 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2227 | 26-2252 | 26-2228 | 26-2247 | OUT: tube replacement |
| Fri Sep 11 | AM | 26-2264 | 26-2286 | 26-2245 | 26-2241 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2227 | 26-2252 | 26-2228 | 26-2247 | OUT: tube replacement |
| Fri Sep 11 | PM | 26-2211 |   |   | 26-2220 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2227 | 26-2252 | 26-2228 | 26-2247 | OUT: tube replacement |
| Sat Sep 12 | AM | 26-2237 | 26-2286 | 26-2263 |   | 26-2198 fatigue run | 26-2207 (cont.) | not staffed | not staffed | 26-2210 |   | not staffed |
| Mon Sep 14 | AM | 26-2237 | DOWN, work moved to TEN-01 | 26-2286 | 26-2220 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2227 | 26-2270 | 26-2284 | 26-2247 | OUT: tube replacement |
| Mon Sep 14 | PM | 26-2237 | DOWN, work moved to TEN-01 | 26-2286 | 26-2257 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2281 | 26-2284 | 26-2284 |   | OUT: tube replacement |
| Tue Sep 15 | AM | 26-2237 | DOWN, work moved to TEN-01 |   | 26-2226 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2281 |   | 26-2284 | 26-2260 | OUT: tube replacement |
| Tue Sep 15 | PM | 26-2273 | DOWN, work moved to TEN-01 |   | 26-2226 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2238 | 26-2259 | 26-2242 | 26-2260 | OUT: tube replacement |
| Wed Sep 16 | AM | 26-2210 | DOWN, work moved to TEN-01 | 26-2286 | 26-2244 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2277 | 26-2221 | 26-2242 | 26-2260 | OUT: tube replacement |
| Wed Sep 16 | PM | 26-2244 | DOWN, work moved to TEN-01 | 26-2286 | 26-2287 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2277 | 26-2219 |   |   | OUT: tube replacement |
| Thu Sep 17 | AM | 26-2244 | DOWN, work moved to TEN-01 | 26-2286 | 26-2272 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2271 | 26-2232 |   | 26-2254 | OUT: tube replacement |
| Thu Sep 17 | PM | 26-2245 | DOWN, work moved to TEN-01 | 26-2266 | 26-2271 | 26-2198 fatigue run | 26-2207 (cont.) |   | 26-2282 |   | 26-2254 | OUT: tube replacement |
| Fri Sep 18 | AM |   | DOWN, work moved to TEN-01 |   | 26-2271 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2271 | 26-2282 |   | 26-2254 | OUT: tube replacement |
| Fri Sep 18 | PM | 26-2245 | DOWN, work moved to TEN-01 |   | 26-2271 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2271 | 26-2282 | 26-2220 |   | OUT: tube replacement |
| Sat Sep 19 | AM | 26-2245 |   | 26-2225 | 26-2271 | 26-2198 fatigue run | 26-2207 (cont.) | not staffed | not staffed | 26-2220 |   | not staffed |
| Mon Sep 21 | AM | 26-2257 |   | 26-2225 | 26-2271 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2206 | 26-2282 | 26-2256 | 26-2262 |   |
| Mon Sep 21 | PM | 26-2257 |   | 26-2244 |   | 26-2198 fatigue run | 26-2207 (cont.) | 26-2240 | 26-2282 | 26-2256 | 26-2262 |   |
| Tue Sep 22 | AM | 26-2269 |   | 26-2244 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2240 |   | 26-2258 |   | 26-2249 |
| Tue Sep 22 | PM | A2LA witness |   | 26-2281 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2235 | 26-2282 |   | 26-2234 | 26-2253 |
| Wed Sep 23 | AM | 26-2269 |   | A2LA witness |   | 26-2198 fatigue run | 26-2207 (cont.) | 26-2257 | 26-2244 | 26-2258 | 26-2287 |   |
| Wed Sep 23 | PM | 26-2269 |   | 26-2281 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | A2LA witness | 26-2252 | 26-2265 | 26-2230 | 26-2253 |
| Thu Sep 24 | AM | 26-2269 |   |   | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2257 | 26-2252 | 26-2265 |   | 26-2208 |
| Thu Sep 24 | PM | 26-2225 |   | 26-2244 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) |   | 26-2285 | 26-2265 | 26-2255 | 26-2208 |
| Fri Sep 25 | AM | 26-2225 |   |   |   | 26-2198 fatigue run | 26-2207 (cont.) | 26-2257 |   | 26-2270 | 26-2255 |   |
| Fri Sep 25 | PM |   |   |   | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2211 | 26-2266 |   | 26-2241 | 26-2208 |
| Sat Sep 26 | AM | 26-2225 |   | 26-2263 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | not staffed | not staffed |   |   | not staffed |
| Mon Sep 28 | AM | 26-2225 | 26-2277 | 26-2218 |   | 26-2198 fatigue run | 26-2207 (cont.) | 26-2237 | 26-2273 | 26-2270 | 26-2238 |   |
| Mon Sep 28 | PM | 26-2274 | 26-2277 |   | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) |   | 26-2273 | 26-2270 | 26-2238 | 26-2208 |
| Tue Sep 29 | AM | 26-2274 | 26-2228 | 26-2261 | 26-2216 | 26-2198 fatigue run | 26-2207 (cont.) | 26-2237 |   |   | 26-2219 | 26-2208 |
| Tue Sep 29 | PM | 26-2226 | 26-2234 | 26-2267 | 26-2273 |   | 26-2207 (cont.) | 26-2237 |   | 26-2277 | 26-2206 | 26-2246 |
| Wed Sep 30 | AM | 26-2235 | 26-2223 | 26-2267 |   |   | 26-2207 (cont.) |   | 26-2273 | 26-2261 | 26-2206 | 26-2246 |
| Wed Sep 30 | PM |   | 26-2223 | 26-2267 | 26-2273 |   | 26-2207 (cont.) | 26-2237 | 26-2238 | 26-2261 |   | 26-2238 |
| Thu Oct 1 | AM | 26-2235 | 26-2223 | 26-2267 | 26-2283 |   | 26-2207 (cont.) | 26-2237 |   | 26-2261 | 26-2208 | 26-2241 |
| Thu Oct 1 | PM | 26-2283 | 26-2223 | 26-2267 | 26-2283 | 26-2280 fatigue run | 26-2207 (cont.) | 26-2283 | 26-2238 |   | 26-2208 | 26-2208 |
| Fri Oct 2 | AM | 26-2283 | 26-2223 | 26-2226 | 26-2283 | 26-2280 fatigue run | 26-2207 (cont.) | 26-2283 | 26-2238 |   | 26-2208 | 26-2270 |
| Fri Oct 2 | PM | 26-2283 | 26-2226 | 26-2288 | 26-2283 | 26-2280 fatigue run | 26-2207 (cont.) | 26-2233 |   | 26-2272 | 26-2208 | 26-2270 |
| Sat Oct 3 | AM | 26-2283 | 26-2237 | 26-2213 | 26-2283 | 26-2280 fatigue run | 26-2207 (cont.) | not staffed | not staffed | 26-2273 | 26-2208 | not staffed |
| Mon Oct 5 | AM | 26-2243 |   | 26-2249 | 26-2279 | 26-2280 fatigue run | unload 26-2207 | 26-2257 | 26-2238 | 26-2258 | 26-2246 | 26-2281 |
| Mon Oct 5 | PM | 26-2243 |   | 26-2283 | 26-2264 | 26-2280 fatigue run |   | 26-2277 | 26-2238 | 26-2286 |   |   |
| Tue Oct 6 | AM | 26-2206 | 26-2215 | 26-2283 |   | 26-2280 fatigue run |   | 26-2277 | 26-2289 | 26-2286 | 26-2237 | 26-2265 |
| Tue Oct 6 | PM | 26-2206 | 26-2215 | 26-2249 | 26-2264 | 26-2280 fatigue run | 26-2291 load | 26-2256 | 26-2289 | 26-2215 |   | 26-2229 |
| Wed Oct 7 | AM | 26-2206 | 26-2281 | 26-2249 | 26-2238 | 26-2280 fatigue run | 26-2291 | 26-2256 | 26-2229 | 26-2215 | 26-2284 | 26-2229 |
| Wed Oct 7 | PM | 26-2250 | 26-2281 | 26-2215 | 26-2258 | 26-2280 fatigue run | 26-2291 |   | 26-2272 | 26-2215 | 26-2284 | 26-2229 |
| Thu Oct 8 | AM | 26-2267 | 26-2229 | 26-2286 | 26-2219 | 26-2280 fatigue run | 26-2291 | 26-2232 | 26-2272 | 26-2216 | 26-2270 | 26-2229 |
| Thu Oct 8 | PM | 26-2267 | 26-2251 |   | 26-2244 | 26-2280 fatigue run | 26-2291 | 26-2253 | 26-2272 | 26-2216 |   | 26-2217 |
| Fri Oct 9 | AM | 26-2267 | 26-2277 | 26-2286 |   | 26-2280 fatigue run | 26-2291 | 26-2224 | 26-2272 | 26-2281 | 26-2238 | 26-2217 |
| Fri Oct 9 | PM | 26-2267 | 26-2277 | 26-2286 | 26-2244 | 26-2280 fatigue run | 26-2291 | 26-2224 | 26-2267 | 26-2242 | 26-2271 | 26-2217 |

**Sheet: Long tests**

| Job | Frame / host | Customer | Test | Started | Runs to | Remarks |
|---|---|---|---|---|---|---|
| 26-2207 | Creep frames 1-4 / CRP-01 | Turbine component maker, PO 88-4417 | Stress rupture, ASTM E139, 4 specimens | 2026-08-24 10:15 | 1,000 h | No spare specimens. Logger watchdog: if a data write stalls for more than 30 s the frames unload and the test is void. Report promised October 9. |
| 26-2198 | Axial fatigue / FAT-01 | Bridge bearing supplier | Fatigue to 10 million cycles | 2026-08-31 14:00 | 2026-09-29, morning | Do not restart the controller PC. |
| 26-2291 | Creep frames 1-4 / CRP-01 | Same customer, second heat | Stress rupture, ASTM E139, 4 specimens | 2026-10-06, afternoon | 1,000 h | Load after 26-2207 comes off |

**Sheet: Dates to note**

| Date | What | Who |
|---|---|---|
| Sep 1 | SEM annual service visit, column maker's engineer on site | I. Bell |
| Sep 8 to 18 | XRD tube replacement, machine powered off | I. Bell |
| Sep 17 | Payroll submission, noon cutoff with bank | E. Hollis |
| Sep 21 | 26-2254 fracture report due to counsel (court filing Sep 22) | I. Bell |
| Sep 22 to 24 | A2LA surveillance assessment, on site | L. Ortiz |
| Sep 28 to 29 | A. Montgomery away | A. Montgomery |
| Oct 6 | 26-2291 load | D. Oliver |
