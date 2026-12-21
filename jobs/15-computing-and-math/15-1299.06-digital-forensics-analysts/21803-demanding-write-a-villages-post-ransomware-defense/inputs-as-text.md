# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCMRA\_Grant\_Terms\_LC-14.docx

[Open the file](inputs/CCMRA_Grant_Terms_LC-14.docx) · Word document, 37 KB

#### Post-Loss Improvement Grant

Terms for members, 2026 program year. CCMRA Loss Control, 211 W. Wacker Drive, Chicago, Illinois

**1. Purpose**

After a paid cyber claim the pool may help a member fix what the loss exposed. The grant follows a written recommendations report from CCMRA Cyber Loss Control, accepted by the member's governing board.

**2. Amount**

Up to \$85,000 for each claim. No match is required. The member pays first and is repaid on invoice.

**3. What it pays for**

One-time purchases and outside labor for items the report recommends: equipment, licenses bought outright, installation, and professional services. Orders must be placed after the governing board accepts the report. Invoices must be dated by 31 December 2026.

**4. What it does not pay for**

Subscriptions and other yearly charges, including the first year. Member staff time. Training. Items the report does not recommend. Anything paid under the claim.

**5. Claim costs are separate**

Work needed to finish containing the incident or to restore what was there before is a claim cost, not an improvement, and is sent to the claims adjuster. There is no waiting for a board vote: the adjuster can approve outside labor up to \$15,000 in a day. For claim CY26-0418 the file is held open until 30 September 2026, and limit remains.

**6. What the report has to let us see**

For each recommendation: what it costs to buy and each year after, who does it, when it will be done, and which part of the loss it would have stopped or shortened. Where the member decides not to do something for now, say so and say what risk stays.

**7. Follow-up**

Loss Control checks progress 90 and 180 days after acceptance.

Form LC-14, revised January 2026

## CF-2026-0231\_Forensic\_Report\_Marlow\_Grove.pdf

[Open the file](inputs/CF-2026-0231_Forensic_Report_Marlow_Grove.pdf) · PDF, 23 KB

```
--- page 1 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 1
Forensic Examination Report
Village of Marlow Grove, Illinois: ransomware event of 27 June 2026
Item
Detail
Case
CF-2026-0231 (pool claim CY26-0418)
Prepared for
Collar Counties Municipal Risk Agency (CCMRA), Cyber Loss Control, 211 W. Wacker Drive, Chicago
Examiner
Sophia Moreno, Digital Forensic Examiner
Report date
8 July 2026
Evidence period
Images and exports collected 27 to 29 June 2026, before systems were rebuilt
Distribution
CCMRA claims file; Village Manager; Village IT Manager; breach counsel. Not for onward release.
1. Assignment
CCMRA asked me to establish how the intruder entered the Village network, what they did there, what they took,
and how the encryption was carried out. All times are US Central and have been corrected for clock drift where I
could measure it (no system was more than 41 seconds out). This report states what the evidence shows. It does not
make recommendations, and it does not cover the recovery work, which was still under way when I finished.
2. Evidence examined
Ref
Item
Collected
E-01
FS01 virtual disk (encrypted at datastore level; guest volume recovered from snapshot delta)
27 Jun
E-02
DC01 virtual disk, partial
27 Jun
E-03
DC02 virtual disk, partial, with Security log to 27 Jun 01:58
27 Jun
E-04
DC03 full image (police station, not encrypted)
27 Jun
E-05
CA01 virtual disk, partial, with CA database (edb) intact
28 Jun
E-06
BK01 full image (physical backup server)
28 Jun
E-07
ESX-VH1 and ESX-VH2 logs (hostd, shell, auth)
28 Jun
E-08
ESX-PD1 logs
28 Jun
E-09
Firewall configuration and local log buffer, FW-VH1
28 Jun
E-10
Microsoft 365 unified audit log export, 1 April to 28 June
28 Jun
E-11
Endpoint protection console export, all alerts, 1 April to 28 June
28 Jun
E-12
Workstation VH-WS-017 (user FIN-07) full image
28 Jun
E-13
Mailbox export, FIN-07
28 Jun
E-14
HIST-01 full image (water plant, not encrypted)
29 Jun
E-15
Triage collections from 26 further workstations
29 Jun
E-16
SQL01, APP01, DOC01, GIS01 virtual disks, partial
29 Jun
E-17
RMS01, EVID01, CADINT01, PDFS01 triage collections
29 Jun
E-18
Monthly backup set on USB drive MG-USB-2, written 31 May 2026 (read only, spot-checked)
29 Jun
SHA-256 values for each image are in the evidence register held with the case file. All images verified on receipt
and again before examination.
3. The network as found
The Village runs one Active Directory domain, marlow.local, for all departments including police, fire and water.
Thirteen Windows virtual servers and the vCenter appliance ran on two VMware hosts at Village Hall (ESX-VH1,
ESX-VH2). Five virtual servers run on a third host at the police station (ESX-PD1). The water plant has one
physical server, HIST-01, with one network card on the Village network and a second on the plant control network.
Village Hall, police and water are joined by private links with no filtering between sites on the Village side.

--- page 2 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 2
Remote staff connect by SSL VPN to the firewall at Village Hall, FW-VH1. Most authenticate through the domain
and Microsoft Authenticator. Nine accounts are held locally on the firewall with a password and a six-digit
software token.
The two Village Hall hosts were joined to the domain. ESX-PD1 was not; it was managed with a local root
password that is kept in the police IT binder.
4. What happened, in brief
An intruder was working inside the Village network by 3 June 2026 at the latest. They used a contractor VPN
account and then a service account to reach the file server, obtained a certificate on 17 June that let them log on as
the domain Administrator, and copied the password data for every account in the domain on 19 June. They moved
about 61 GB of files out on the night of 24 June. In the early hours of Saturday 27 June they deleted the backups
and encrypted every virtual machine at Village Hall. Police servers were attempted and not reached.
5. Chronology
When
Event
Source
28 May 13:58
Message headed "Updated remittance schedule" delivered to 11 Village mailboxes
E-10
28 May 14:09
FIN-07 opens the link. FIN-07 recalls a normal-looking sign-in page, entering the password, and
typing the two-digit number it displayed into Authenticator
E-12, interview
28 May 14:12
Successful sign-in to FIN-07 from 203.0.113.47, a hosting provider. Password and MFA both
recorded as satisfied
E-10
28 May 14:19
Further activity in the FIN-07 account from the same address (Appendix C)
E-10
28 May 14:26
Inbox rule created in FIN-07, moving messages containing "invoice" or "ACH" to RSS Feeds
E-10
29 May to 2 Jun
Mailbox FIN-07 read repeatedly from 203.0.113.47 and 203.0.113.90
E-10
3 Jun 22:47
Remote desktop logon to FS01 as MARLOW\svc-scan from 10.20.250.14, an address in the SSL
VPN pool. Earliest intruder activity I can place inside the network
E-01
3 Jun 22:58
Share and account enumeration from FS01
E-01
8 Jun 23:15
FS01: archive tool and a directory enumeration tool written to C:\ProgramData\Intel
E-01
11 Jun 06:14
Oldest entry in the FW-VH1 log buffer. Nothing earlier survives
E-09
11 Jun 20:52
First VPN session by vpn-gis in the surviving log (Appendix E)
E-09
17 Jun 22:58
Endpoint alert: directory enumeration on FS01
E-11
17 Jun 23:06
CA01 issues a certificate to MARLOW\svc-scan (Appendix D, request 417)
E-05
17 Jun 23:19
DC03 issues a Kerberos ticket for Administrator. Event 4768, pre-authentication by certificate, serial
matching request 417
E-04
18 Jun 00:12 to 00:31
Remote desktop session on CA01 as MARLOW\Administrator from FS01. Content of the session
not recoverable
E-05
19 Jun 23:41
Directory replication request to DC02 from FS01, which is not a domain controller. All password data
in the domain copied, including krbtgt
E-01, E-03
19 Jun 23:52
Endpoint alert: credential access, severity high
E-11
21 Jun 23:09
Remote desktop logon to HIST-01 as MARLOW\Administrator from FS01 (Appendix A)
E-14
24 Jun 21:36
rclone.exe run on FS01
E-01
24 Jun 21:40 to 25 Jun
01:47
61.3 GB sent from FS01 to 198.51.100.212
E-01, E-09
25 Jun 22:20
Logon to BK01 as MARLOW\Administrator. Backup console opened
E-06
26 Jun 23:30
Domain group "ESX Admins" created; MARLOW\bkadmin2 (new account) added to it
E-03
27 Jun 01:31
Backup jobs and the 14-day disk repository on BK01 deleted
E-06
27 Jun 01:36
Endpoint alert: shadow copies deleted on BK01
E-11
27 Jun 01:49 to 02:07
Logons to ESX-VH1 and ESX-VH2 as MARLOW\bkadmin2; SSH switched on; guests powered off
E-07
27 Jun 02:10
Encryption starts on ESX-VH1
E-07
27 Jun 02:24
Encryption starts on ESX-VH2
E-07
27 Jun 02:41 to 02:58
Seven failed logons to ESX-PD1 as MARLOW\bkadmin2 and root
E-08

--- page 3 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 3
When
Event
Source
27 Jun 06:20
Police desk reports e-mail and shared drives down
Interview
6. How they got in
I can show the vpn-gis account being used from 11 June, and I can show an address from the same VPN pool in use
on 3 June. I cannot show how the intruder came to hold the vpn-gis password and a working token. There are two
routes, either of which would have given them everything they needed.
Through the firewall. FW-VH1 ran release 7.4.6 until 22 April 2026. The manufacturer's bulletin RSA-2026-011
describes a flaw in that release that allows the configuration file to be read from the internet. The portal was
reachable from the internet throughout. The configuration holds the nine local accounts with their token
enrolments, and the service account the firewall uses to look people up in the directory, which is svc-scan. No log
from April survives to say whether the file was taken.
Through the mailbox. FIN-07's mailbox was open to the intruder from 28 May. It contains a message of 14
October 2025 forwarding the set-up sheet for the GIS contractor. The sheet shows the vpn-gis user name and
password, a picture of the token enrolment code, and the svc-scan password for mapping the GIS share. The audit
log shows the message was among 412 items opened between 29 May and 2 June, but not whether the attachment
was opened.
Both routes fit the 3 June logon. I have no basis for choosing between them, and they may belong to different
people: credentials are traded. I have seen it reported that the phishing message was the cause. The evidence does
not go that far.
7. Movement and privilege
The intruder used FS01 as a base throughout. Movement was by remote desktop and Windows administrative
shares, with valid accounts. svc-scan is an ordinary domain account. The step from there to full control was a
certificate: the template MG-Contractor-VPN lets any domain user request a certificate, state any name they like in
it, and use it to log on. svc-scan requested one in the name of Administrator. The certificate was exported to a file,
seen by name (adm.pfx) in FS01 file-system records. The file itself was not recovered.
From 19 June the intruder held the password data of all 211 enabled accounts. From that point any account could
have been used, and an absence of recorded activity for an account does not show it was not used.
8. Files removed
The 61.3 GB came from FS01 (Finance, Human Resources and Clerk shares) and from a staging copy of DOC01
exports. A file listing recovered from FS01 names 48,118 files. Counsel has the listing and is handling notification.
I found no evidence that police records systems were opened. Absence of evidence there is moderate in weight
only: RMS01 keeps seven days of access logs.
9. Backups and encryption
BK01 is a physical Windows server joined to the domain. Any domain administrator could manage it. It held 14
days of nightly backups on local disk and nothing else. All were deleted. The only copy to survive was the monthly
set on USB drive MG-USB-2, written on Sunday 31 May and locked in the Finance safe. The Village had no plan
to restore from it; it was made for the auditors.
Encryption ran on the VMware hosts themselves, not inside the Windows servers, and the endpoint agent inside
each server recorded nothing when its disk was encrypted. Host access came from membership of a domain group
named "ESX Admins", which the hosts treated as full administrators. ESX-PD1 did not recognise the domain
account and the root password was not guessed.

--- page 4 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 4
10. What was recorded at the time
The endpoint product raised five alerts connected with this intrusion (Appendix F). The first preceded the
encryption by just over nine days. Each was sent by e-mail to the shared mailbox it-alerts@marlowgroveil.gov. All
five were still unread on 28 June. The product was set to detect and report on servers, and to block on workstations.
11. Limits
1. FW-VH1 keeps its log in a fixed local buffer, about 16 days at current volume. Anything before 11 June is gone.
The 3 June logon is the earliest activity I found, not necessarily the earliest there was.
2. Encrypted virtual disks were recovered in part. Appendix A lists what I could and could not read.
3. I collected triage data from 26 of 145 workstations, and did not examine squad car computers or the plant
operator stations.
4. I have not seen the recovery records and express no view on the present state of any system.
Sophia Moreno
Digital Forensic Examiner, CCMRA

--- page 5 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 5
Appendix A. Servers examined
Host
Readable
First
Last
Observations
DC01
Partial
19 Jun
27 Jun
Administrator logons from FS01. No added services or tasks in readable areas
DC02
Partial
19 Jun
27 Jun
Target of replication request. bkadmin2 created here
DC03
Full
17 Jun
26 Jun
Certificate logon for Administrator. No added software
CA01
Partial
17 Jun
18 Jun
Certificate issued; interactive session. Encrypted 27 Jun
FS01
Good
3 Jun
27 Jun
Intruder's base. Tools in C:\ProgramData\Intel. Scheduled task "IntelGfxUpd". Encrypted
27 Jun
APP01
Partial
20 Jun
20 Jun
One administrative share connection. Encrypted 27 Jun
SQL01
Partial
20 Jun
20 Jun
One administrative share connection. Encrypted 27 Jun
APP02
None
Not readable. Encrypted 27 Jun
PRINT01
None
Not readable. Encrypted 27 Jun
GIS01
Partial
3 Jun
9 Jun
Share browsed as svc-scan. Encrypted 27 Jun
NPS01
None
Not readable. Encrypted 27 Jun
SYNC01
Partial
20 Jun
20 Jun
Remote desktop as Administrator, 6 minutes. Encrypted 27 Jun
WSUS01
None
Not readable. Encrypted 27 Jun
DOC01
Partial
23 Jun
24 Jun
Exports staged to FS01. Encrypted 27 Jun
VCSA01
Partial
26 Jun
27 Jun
Logons as bkadmin2. Encrypted 27 Jun
RMS01
Triage
Nothing found in seven days of logs
EVID01
Triage
Nothing found
CADINT01
Triage
Nothing found
PDFS01
Triage
24 Jun
24 Jun
Failed share connection from FS01
HIST-01
Full
21 Jun
21 Jun
Remote desktop as Administrator 23:09 to 23:26. Service created 23:18: "ScreenConnect
Client (8f2c41d07be3a915)", LocalSystem, automatic start. ping and arp run against
192.168.40.0/24. Not encrypted
BK01
Full
25 Jun
27 Jun
Jobs and repository deleted. Not encrypted
Appendix B. Accounts used by the intruder
Account
Type
Use
vpn-gis
Firewall local account, GIS contractor
VPN sessions from 11 June (Appendix E)
MARLOW\svc-scan
Domain user. Scan-to-folder, GIS share, firewall directory
lookups
FS01 logons from 3 June; certificate request
MARLOW\Administrator
Built-in domain administrator
From 17 June
MARLOW\bkadmin2
Created 26 June 23:27
VMware hosts
fin-07@marlowgroveil.gov
Microsoft 365 and domain user, Accounts Payable
Mailbox from 28 May
Appendix C. Microsoft 365 audit extract, FIN-07
Time
Operation
From
Detail
28 May 14:12:31
UserLoggedIn
203.0.113.47
OfficeHome. MFA requirement satisfied, Authenticator, number match
28 May 14:13:02
MailItemsAccessed
203.0.113.47
38 items
28 May 14:19:44
Consent to application
203.0.113.47
"PDF Sync Pro", publisher unverified. Delegated: Mail.Read,
Files.Read.All, offline_access. Consent type: user
28 May 14:19:45
Add delegated permission grant
203.0.113.47
Service principal 4be0c9d2-71a5-4d0e-9c36-e0f2a86b1d57
28 May 14:26:10
New-InboxRule
203.0.113.47
Name ".", move to RSS Feeds
28 May 16:40:55
UserLoggedIn
Village Hall
Normal
29 May 02:11:08
MailItemsAccessed
203.0.113.90
97 items
30 May 03:02:37
MailItemsAccessed
203.0.113.90
121 items
31 May 02:48:19
FileDownloaded
203.0.113.90
OneDrive, 14 files

--- page 6 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 6
Time
Operation
From
Detail
1 Jun 01:57:50
MailItemsAccessed
203.0.113.90
88 items
2 Jun 02:20:14
MailItemsAccessed
203.0.113.90
68 items
2 Jun 08:05:31
UserLoggedIn
Village Hall
Normal
A second recipient, CD-11, opened the link and closed the page without entering anything. Nine others did not
open it.
Appendix D. Certificates issued by MARLOW-CA01-CA, 1 May to 27 June 2026
Req.
Issued
Expires
Template
Requester
Name in certificate
Serial
398
4 May 08:12
4 May 2027
MG-MDT-VPN
MDT-22$
MDT-22
5C0000018E05944E9CDAC1253800000000018E
399
5 May 15:40
5 May 2027
MG-MDT-VPN
MDT-04$
MDT-04
5C0000018F201AF639F64BAB8300000000018F
400
7 May 09:03
7 May 2027
MG-WiFi-Computer
VH-WS-031$
VH-WS-031
5C000001906156A9EBD29778FE000000000190
401
11 May 07:55
11 May 2027
DomainController
DC02$
DC02
5C00000191C6048EEADC38829C000000000191
402
12 May 13:27
12 May 2027
MG-WiFi-Computer
VH-LT-009$
VH-LT-009
5C0000019251F57EADFF8DFE73000000000192
403
14 May 18:06
14 May 2027
MG-MDT-VPN
MDT-15$
MDT-15
5C00000193C6DEE04FC0D79126000000000193
404
19 May 10:31
19 May 2027
WebServer
tkelley-adm
docs.marlow.local
5C0000019491D1CDE2EBCA3AB2000000000194
405
20 May 08:47
20 May 2027
MG-WiFi-Computer
PD-WS-018$
PD-WS-018
5C0000019534A475E03B3C9084000000000195
406
21 May 18:02
21 May 2027
MG-MDT-VPN
MDT-29$
MDT-29
5C00000196CCDDC263C6EAEEB9000000000196
407
27 May 11:15
27 May 2027
MG-WiFi-Computer
FD-LT-003$
FD-LT-003
5C00000197C7C2D71591C733C9000000000197
408
29 May 06:04
29 May 2027
MG-MDT-VPN
MDT-11$
MDT-11
5C000001986A792A5C4F025359000000000198
409
2 Jun 09:22
2 Jun 2027
MG-WiFi-Computer
VH-WS-040$
VH-WS-040
5C00000199C6D9EAE174FACC9F000000000199
410
4 Jun 14:50
4 Jun 2027
MG-WiFi-Computer
PW-LT-005$
PW-LT-005
5C0000019AB79DC6DF53C5854600000000019A
411
5 Jun 18:09
5 Jun 2027
MG-MDT-VPN
MDT-02$
MDT-02
5C0000019B90322597F22379C100000000019B
412
9 Jun 08:30
9 Jun 2027
MG-WiFi-Computer
VH-LT-014$
VH-LT-014
5C0000019CA7CE1665C3E3B44C00000000019C
413
10 Jun 06:11
10 Jun 2027
MG-MDT-VPN
MDT-18$
MDT-18
5C0000019DBFD0855D4B61B3E200000000019D
414
12 Jun 10:44
12 Jun 2027
WebServer
tkelley-adm
permits.marlow.local
5C0000019E69AB4448A801062F00000000019E
415
15 Jun 13:05
15 Jun 2027
MG-WiFi-Computer
PD-WS-027$
PD-WS-027
5C0000019F9278F3141F535D2F00000000019F
416
17 Jun 06:08
17 Jun 2027
MG-MDT-VPN
MDT-25$
MDT-25
5C000001A005BEDC271E96B0FF0000000001A0
417
17 Jun 23:06
17 Jun 2027
MG-Contractor-VPN
svc-scan
administrator@marlow.loc
al
5C000001A12AE18689DD9C59250000000001A1
418
18 Jun 18:03
18 Jun 2027
MG-MDT-VPN
MDT-09$
MDT-09
5C000001A2C53559A5DDBD8C7B0000000001A2
419
22 Jun 09:16
22 Jun 2027
MG-WiFi-Computer
VH-WS-022$
VH-WS-022
5C000001A34437C27B584964920000000001A3
420
23 Jun 18:05
23 Jun 2027
MG-MDT-VPN
MDT-30$
MDT-30
5C000001A4FCB99CFC46535A1A0000000001A4
421
25 Jun 08:38
25 Jun 2027
DomainController
DC03$
DC03
5C000001A501953DBE5BF401BB0000000001A5
Appendix E. VPN sessions, account vpn-gis
Start
End
Public address
Pool address
11 Jun 20:52
12 Jun 01:17
198.51.100.34
10.20.250.14
13 Jun 22:05
14 Jun 00:49
198.51.100.34
10.20.250.14
16 Jun 21:30
17 Jun 00:22
198.51.100.71
10.20.250.17
17 Jun 22:41
18 Jun 01:03
198.51.100.71
10.20.250.14
19 Jun 23:20
20 Jun 03:34
198.51.100.71
10.20.250.14
21 Jun 22:54
21 Jun 23:40
198.51.100.34
10.20.250.15
23 Jun 21:12
24 Jun 02:50
198.51.100.34
10.20.250.14
24 Jun 21:18
25 Jun 02:05
198.51.100.71
10.20.250.14
25 Jun 22:02
25 Jun 23:11
198.51.100.71
10.20.250.14
26 Jun 23:08
27 Jun 03:05
198.51.100.71
10.20.250.14

--- page 7 of 7 ---
CCMRA CF-2026-0231   Confidential: claims file
Page 7
Password and token accepted on the first attempt in every session.
Appendix F. Endpoint alerts connected with the intrusion
Time
Host
Alert
Severity
Action
Wed 17 Jun 22:58
FS01
Directory enumeration tool
Medium
Logged, e-mailed
Fri 19 Jun 23:52
FS01
Credential access: directory replication
High
Logged, e-mailed
Wed 24 Jun 21:37
FS01
Bulk transfer tool (rclone)
High
Logged, e-mailed
Thu 25 Jun 22:24
BK01
Unusual administrator logon
Medium
Logged, e-mailed
Sat 27 Jun 01:36
BK01
Shadow copies deleted
High
Logged, e-mailed
Appendix G. Indicators
Type
Value
Address
203.0.113.47, 203.0.113.90 (mailbox)
Address
198.51.100.34, 198.51.100.71 (VPN)
Address
198.51.100.212 (file transfer)
Path
C:\ProgramData\Intel\ (igfxsvc.exe, 7z.exe, rclone.exe, adm.pfx)
Task
IntelGfxUpd
Account
bkadmin2
Ransom note
READ_TO_RESTORE.txt, datastore root
```

## Calumet\_Controls\_letter\_WTP.pdf

[Open the file](inputs/Calumet_Controls_letter_WTP.pdf) · PDF, 3 KB

```
Calumet Controls & Automation, Inc.
4410 Calumet Avenue, Hammond, Indiana 46327. Service Department
10 August 2026
Dmitri Welch
Water Superintendent
Village of Marlow Grove
Marlow Grove water treatment plant: answers to your questions of 29 July
Dmitri, here is what you asked for, for the insurance people. Revised quote C-2291 rev B has gone to
Janice separately.
Operator stations. WTP-HMI-1, 2 and 3 run Windows 10 IoT Enterprise LTSC 2021, which we
supplied and which Microsoft supports until January 2032. We test and install Windows updates each
quarter; the last round was 14 July. Please do not put any other software on them, security agents
included. The control software is validated without it and we have seen scan times go out at two other
plants. We cannot support the stations if an agent is added.
Plant control network. Nothing on it needs the Village network or the internet. The controllers and
operator stations run on their own.
HIST-01. The historian collects trends from plant control and lets your office staff see them. The plant
does not depend on it. If its Village-side connection is out, trends keep collecting and your staff can
read them at the operator stations. If the server is off altogether, the stations hold 45 days of data and
fill the gap when it comes back. We have the installation media and can rebuild it in a day.
How we support you. When you need us, your operator calls, reads out a six-digit code, and we join a
LogMeIn Rescue session that ends when the call does. That has been the arrangement since we took
over the contract in 2022. We keep no standing connection to any customer plant.
Timing. As we agreed, no changes on the plant control side until hydrant flushing and the filter 2 media
change are finished on Friday 9 October. We can be on site from Monday 12 October, two days.
Equipment takes three weeks to arrive.
Service Department
Calumet Controls & Automation, Inc.
```

## Email\_Hussain\_2026-08-13.eml

[Open the file](inputs/Email_Hussain_2026-08-13.eml) · email, 2 KB

```
From: Gloria Hussain <ghussain@marlowgroveil.gov>
To: Lorraine Alvarez <lalvarez@collarcountiesrisk.org>
Cc: Janice Salazar <jsalazar@marlowgroveil.gov>
Date: Thu, 13 Aug 2026 16:42:00 -0500
Subject: Marlow Grove: money, the Board, and the report

Lorraine,

Thanks for the call. You asked me to put the practical side in writing.

Money. Besides your grant, I can find $40,000 from contingency for one-time costs. For yearly costs Janice and I have agreed a ceiling of $45,000 a year, all in, starting this fiscal year (May to April). She means it. We lost a lot of permit revenue over the summer. There may be a little more from May 2027, but please do not plan on it before then.

Authority. I can sign for up to $20,000 on any one purchase without the Board. Anything above that, and any yearly contract, goes to them.

The Board. They meet Monday 14 September at 7 pm. Your report will be attached to item 9 and they will vote to accept it that night. The packet goes up on the Village website the Thursday before, 10 September, like every packet, so I will need the final by noon on the 9th. Seven trustees, one of whom works in software, the rest do not. They will ask two things. We told them in January that every account had multi-factor and every computer had protection, so why did this happen? And why should they believe the next plan?

One trustee is keen on Ryan's CivicWatch because a neighboring village has it. If that is the right answer, fine. If not, I need the reason in plain words.

The reinsurer's form. Tammy sent it over. I am happy to sign once the endpoint work is finished, so tell me when I can.

Two smaller things. Village Hall is an early voting site again this year and the Clerk does not want anything touched on the Hall network or servers from Monday 19 October until the morning after the election, 4 November. And we have had no trouble since the end of July, so nobody here is expecting another disruption. Give me notice if you need one.

Gloria

Gloria Hussain
Village Manager, Village of Marlow Grove
```

## Email\_Kelley\_2026-08-12.eml

[Open the file](inputs/Email_Kelley_2026-08-12.eml) · email, 2 KB

```
From: Tyrone Kelley <tkelley@marlowgroveil.gov>
To: Lorraine Alvarez <lalvarez@collarcountiesrisk.org>
Date: Wed, 12 Aug 2026 08:17:00 -0500
Subject: RE: what we can realistically do this fall

Lorraine,

Files are in the share: recovery log, asset list as of Monday, and Janice's workbook with the quotes. I filled in my side of the Labor tab.

On hours. It's me and one technician. Being honest, the two of us together can put 22 hours a week into projects, starting the week of 31 August. Two exceptions. The week of 9 November is the police RMS cutover and that takes both of us all week, so zero. Thanksgiving week is half. I'm not counting anything past Friday 27 November since the reinsurer wants its evidence on the Monday.

MCT can take jobs off us where I've put hours in their column, but it isn't free on our side either.

Things you should know before you plan around them:

- Hall servers and network are off limits 19 October to 3 November for voting. Police station, water and the fire stations are fine in those weeks.
- HIST-01 is out at the plant. I can get to it any time, it's just a drive.
- Squad cars get their VPN certificate from our CA01. If a car's certificate isn't trusted the officer has no LEADS. Found that out in 2023.
- The backup jobs are back the way they were, 14 days on BK01, plus Janice's monthly USB in the safe. I know that isn't good enough. I'd like to see the Fox River box in as soon as it can be.
- The alerts come to my phone now. I sleep with it on. I also have two kids and a technician who is off at 5.

One question I'd like answered in the report: do I need to do anything about the servers on 2016? They run fine.

Ty
```

## Email\_Reyes\_2026-08-14.eml

[Open the file](inputs/Email_Reyes_2026-08-14.eml) · email, 2 KB

```
From: Albert Reyes <areyes@marlowgroveil.gov>
To: Lorraine Alvarez <lalvarez@collarcountiesrisk.org>
Cc: Tyrone Kelley <tkelley@marlowgroveil.gov>
Date: Fri, 14 Aug 2026 11:05:00 -0500
Subject: Police side, for your report

Ms. Alvarez,

Tyrone asked me to give you the police constraints directly.

1. Records system. The vendor moves us to the new version the week of 9 to 13 November. New virtual server with Windows Server 2022 and SQL Server 2022, already paid for out of our budget. The present server is switched off at the end of that week. Until then the present version needs its service account and settings as they are. The vendor will sit on the phone while we change the account password any Tuesday or Thursday morning with three business days' notice. Records are down about half an hour. I can live with that.

2. Cars. 31 squad car computers on three shifts. They are at the station at shift change, 6 am, 2 pm and 10 pm. We can give up six at a time. Every car has to be able to run LEADS. If a change means a car cannot, I need to know the day before.

3. Phones. The sworn officers and the firefighters both have side letters (2023) that say no employee has to use a personal phone for Village sign-in, and that nobody will be disciplined or paid differently for saying no. About 60 people said yes to Authenticator anyway. The rest have Village phones that are shared by shift. The unions have raised no objection to carrying a key or a card, we asked in the spring.

4. Our data. Records, evidence and the county dispatch link all sign in through the Village domain. We had our LEADS audit in March and passed with no findings. I would like the next one to go the same way. Any outside company that will be working on these systems should come to me first.

5. Gloria mentions there may be a company watching our computers around the clock. Fine by me, provided a car or a dispatch machine is not cut off in the middle of a call without someone ringing the desk.

Albert Reyes
Deputy Chief, Marlow Grove Police Department
```

## Halvorsen\_Re\_Conditions\_2027.pdf

[Open the file](inputs/Halvorsen_Re_Conditions_2027.pdf) · PDF, 4 KB

```
Halvorsen Reinsurance Company
Treaty Department, Public Entity. 300 S. Riverside Plaza, Chicago, Illinois 60606
3 August 2026
Tammy Wright
Underwriting Manager
Collar Counties Municipal Risk Agency
Village of Marlow Grove: conditions for ransomware cover from 1 January 2027
Our reference HR-PE-27-0093
Thank you for the claim papers. We will continue ransomware cover for this member at the present
limit if the conditions below are met and evidenced. Evidence is due at this office by the close of
business on Monday 30 November 2026.
1. Sign-in. Multi-factor authentication is in force for all remote access to the network, all e-mail, and all
administrator accounts, including those of outside companies.
2. Endpoint protection. An endpoint detection product is installed on every server and workstation
and is watched at all hours, every day, by people able to act on what they see.
3. Backups. At least one complete copy of backups cannot be changed or deleted by a person holding
domain administrator rights. A restore from that copy has been tested since 1 July 2026.
4. Supported software. Servers, workstations and the software that runs them are within the maker's
support on the first day of cover and for the whole of the period of cover.
5. Incident plan. A written plan exists and has been practiced in the past 12 months.
6. Exceptions. Where a condition is not met in full, the member may list the exception on Schedule C
with the reason, the protection used in its place, and the date it will end. We will usually accept a
reasonable exception that is declared. We do not need perfection.
7. Statement. The Village Manager signs the statement that accompanies the evidence. We rely on it.
Cover may be withdrawn from the start if the statement is wrong in a way that matters. We note that the
2026 application answered "yes, 100%" to both multi-factor authentication and endpoint protection.
Conditions met
Conditions not met
Ransomware limit
$1,000,000
$100,000
Member deductible
$25,000
$100,000
For the Treaty Department
Halvorsen Reinsurance Company
```

## MCT\_Security\_Uplift\_Proposal.docx

[Open the file](inputs/MCT_Security_Uplift_Proposal.docx) · Word document, 38 KB

Prepared for the Village of Marlow Grove by Midland Civic Technologies, Naperville, Illinois  
Ryan Morris, Account Director  
Proposal MCT-P-1187, 4 August 2026. Valid to 30 September 2026

#### Where things stand

MCT has looked after the Village network since 2019 and worked beside Village IT through the June recovery. Every server has been rebuilt or restored, every office PC has been wiped, and every password has been changed. The network is clean. The job now is to make sure it does not happen again, and to give the Board something it can point to.

#### What went wrong

The cause was a member of staff who clicked a link in an invoice e-mail on 28 May and gave away a password. From there the attackers had the run of the network for a month. The Village had good tools. It did not have anyone pulling the information together, and it did not have staff who were trained to spot the message.

#### What we recommend

| Option                  | What you get                                                                                                                                            | One-time                          | Yearly   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|----------|
| A. CivicWatch           | All your logs in one place, kept 12 months, reviewed by an MCT engineer every business day                                                              | \$18,500                          | \$31,200 |
| B. People and passwords | Awareness course with phishing tests for all 174 staff. Authenticator with number matching for everyone, no more text codes (already done at no charge) | none                              | \$4,176  |
| C. Segmentation         | Core switches and rules to separate servers, staff, police, printers and guests                                                                         | \$19,500 plus 64 hours (\$11,840) | none     |
| D. Locked backup        | Supplied by our partner Fox River. 36 TB unit, 14-day lock, joined to your domain so it is managed with your normal accounts                            | \$19,800                          | none     |

We suggest A and B at once and C and D as money allows. Taken together, A to D come to \$69,640 one-time and \$35,376 a year.

#### Why CivicWatch comes first

The forensic report shows five warnings that nobody acted on. CivicWatch solves this. Instead of warnings landing in a mailbox, they land in front of an engineer who knows your network. We review every business day and call you the same day if something needs attention. High alerts outside office hours go to your on-call person by text as well as e-mail.

CivicWatch is in use at eleven municipalities in DuPage, Kane and Will counties. Most insurers now ask whether you have central logging, and CivicWatch lets you answer yes.

#### What we do not think you need

Managed detection subscriptions watch only the endpoint agent and cost about the same as CivicWatch. Hardware security keys are a burden on staff, get lost, and add little once number matching is in place. New VMware licenses have gone up a great deal in price, and the version you have is stable and works.

#### People

Three MCT engineers work on the Village account. All three were fingerprinted through the Police Department in 2023 and carry Village badges. They hold domain administrator accounts, renewed during the recovery.

#### Terms

CivicWatch runs for 36 months from start and renews yearly. Labor is \$185 an hour, billed monthly. Recovery work in June and July is billed separately (212 hours, invoice MCT-20744).

## MG\_IT\_recovery\_log.xlsx

[Open the file](inputs/MG_IT_recovery_log.xlsx) · Excel workbook, 10 KB

**Sheet: Recovery log**

| Village of Marlow Grove IT: recovery log, June to August 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| TK = Tyrone Kelley, Tech = IT technician, MCT = Midland Civic Technologies. Times are when it was finished unless it says started. |   |   |   |   |   |
| No. | When | Who | System | What was done | Status |
| 1 | 27 Jun 06:45 | TK | All | Called in by police desk. Hall servers all down, note on datastore. Called MCT and CCMRA claims line | Done |
| 2 | 27 Jun 07:10 | TK | FW-VH1 | SSL VPN portal switched off. Internet to Hall blocked except M365 | Done |
| 3 | 27 Jun 07:40 | TK | ESX-PD1 | PD host checked, all five VMs up. Link to Hall unplugged | Done |
| 4 | 27 Jun 08:30 | Tech | Endpoints | Walked Hall and told people to leave PCs off | Done |
| 5 | 27 Jun 09:15 | TK | Evidence | Sophia (CCMRA) on site. Nothing to be wiped until she says so | Done |
| 6 | 27 Jun 11:00 | TK | BK01 | Repository empty, jobs gone. Not encrypted | Done |
| 7 | 27 Jun 13:30 | TK | Backup | Found MG-USB-2 in Finance safe, 31 May monthly. Janice signed it out | Done |
| 8 | 28 Jun 10:00 | MCT | M365 | M365 reachable and working. Admin accounts checked, no new global admins | Done |
| 9 | 28 Jun 16:20 | TK | Evidence | Sophia finished with ESX-VH1/VH2, released for rebuild | Done |
| 10 | 29 Jun 08:00 | TK | Evidence | HIST-01, GIS, SQL, APP images taken. All released | Done |
| 11 | 29 Jun 09:30 | MCT | ESX-VH1 | Reinstalled ESXi 7.0 U3 from ISO, new local root password, datastore wiped | Done |
| 12 | 29 Jun 10:45 | MCT | ESX-VH2 | Same as VH1 | Done |
| 13 | 29 Jun 11:30 | Tech | MG-USB-2 | Copy of USB set to NAS in case the drive dies. 13.1 TB, going to take a while | Done |
| 14 | 29 Jun 14:00 | TK | DC03 | Police DC is the good one. Took over all FSMO roles | Done |
| 15 | 29 Jun 14:40 | TK | AD | Cleaned out old DC01/DC02 objects | Done |
| 16 | 29 Jun 17:15 | MCT | DC01 | New build Server 2022, promoted from DC03 | Done |
| 17 | 29 Jun 18:50 | MCT | DC02 | New build Server 2022, promoted from DC03 | Done |
| 18 | 29 Jun 19:30 | TK | AD | bkadmin2 deleted. ESX Admins group emptied | Done |
| 19 | 30 Jun 07:45 | TK | AD | Replication clean across all three DCs | Done |
| 20 | 30 Jun 08:30 | TK | AD | Administrator password reset, new one in sealed envelope with Gloria | Done |
| 21 | 30 Jun 09:15 | TK | AD | krbtgt password reset, replication forced, no errors | Done |
| 22 | 30 Jun 09:40 | TK | AD | All user passwords expired, people set new ones at the desk in Room B with ID | Done |
| 23 | 30 Jun 10:30 | Tech | FW-VH1 | New passwords on the 9 local VPN accounts. Same tokens so nobody has to come in to re-enrol | Done |
| 24 | 30 Jun 11:00 | TK | FW-VH1 | Firmware already current (7.4.11, went on 7.4.9 in April). No change needed | Done |
| 25 | 30 Jun 13:00 | TK | AD | Admin accounts for TK, Tech, MCT recreated, old ones deleted | Done |
| 26 | 30 Jun 15:20 | MCT | VCSA01 | New vCenter 7.0 U3 appliance | Done |
| 27 | 30 Jun 16:00 | MCT | ESX-VH1/VH2 | Joined back to marlow.local as before, ESX Admins = TK, Tech, MCT | Done |
| 28 | 1 Jul 07:30 | TK | FS01 | Restore from 31 May started | Done |
| 29 | 1 Jul 08:10 | Tech | M365 | Everyone's M365 password follows AD now it's synced again. Global admins changed separately | Done |
| 30 | 1 Jul 09:00 | Tech | M365 | FIN-07 mailbox: hidden inbox rule removed. New password set at the desk | Done |
| 31 | 1 Jul 10:15 | Tech | M365 | Phish message purged from 11 mailboxes | Done |
| 32 | 1 Jul 13:00 | TK | SQL01 | Restored from 31 May. Finance DB consistent | Done |
| 33 | 1 Jul 15:30 | TK | APP01 | Restored, finance app opens | Done |
| 34 | 1 Jul 16:45 | Tech | Finance | June AP batch to be rekeyed from paper. Janice's team | Done |
| 35 | 2 Jul 08:20 | MCT | CA01 | Restored from 31 May. Rejoined to domain, certificate service started | Done |
| 36 | 2 Jul 09:05 | MCT | CA01 | Test enrolment from MDT-07 OK (req 409). Squad car VPN and Wi-Fi certs all fine, nobody has to re-enrol | Done |
| 37 | 2 Jul 10:30 | TK | NPS01 | Restored. Wi-Fi back at Hall | Done |
| 38 | 2 Jul 13:15 | TK | SYNC01 | New build, sync running | Done |
| 39 | 2 Jul 14:00 | TK | FS01 | Restore finished 13:52. Virus scan clean | Done |
| 40 | 2 Jul 16:30 | TK | FS01 | Shares open read/write. Files since 31 May lost unless people had a local copy | Done |
| 41 | 3 Jul 08:00 | Tech | PRINT01 | Restored | Done |
| 42 | 3 Jul 09:30 | Tech | Printers | Scan to folder working after svc-scan password changed on 19 MFPs | Done |
| 43 | 3 Jul 11:00 | TK | Service accts | Changed 16 of 19. Left: svc-rms, svc-hist, svc-mdtvpn, vendor has to be on the line or cars drop off. Will do when things calm down | Open |
| 44 | 3 Jul 13:30 | TK | HIST-01 | Checked over. Wasn't encrypted, trends all there, plant says it's fine. ScreenConnect on it is the water integrator's remote support, left as is. Link back on | Done |
| 45 | 6 Jul 07:50 | MCT | APP02 | Restored, permits site up | Done |
| 46 | 6 Jul 09:10 | MCT | GIS01 | Restored | Done |
| 47 | 6 Jul 11:40 | TK | DOC01 | Restore started | Done |
| 48 | 6 Jul 14:30 | Tech | Endpoints | Reimage plan agreed: every PC Sophia didn't clear gets wiped | Done |
| 49 | 7 Jul 08:00 | Tech | Endpoints | Finance 14 PCs reimaged | Done |
| 50 | 7 Jul 16:00 | Tech | Endpoints | Manager, Clerk, HR 11 PCs reimaged | Done |
| 51 | 8 Jul 08:00 | TK | DOC01 | Back. Index rebuild overnight | Done |
| 52 | 8 Jul 09:00 | TK | Report | Sophia's report in, forwarded to Gloria and MCT | Done |
| 53 | 8 Jul 13:00 | Tech | Endpoints | Community Development 16 PCs reimaged | Done |
| 54 | 9 Jul 08:00 | Tech | Endpoints | Rest of Hall 11 PCs reimaged | Done |
| 55 | 9 Jul 15:20 | TK | WSUS01 | New build, not restored | Done |
| 56 | 10 Jul 08:30 | Tech | Endpoints | Public Works 12 PCs reimaged | Done |
| 57 | 10 Jul 14:00 | Tech | Endpoints | Water office 7 PCs reimaged. Operator stations not touched, integrator looks after those | Done |

… (24 more rows in the original file)

## MG\_asset\_inventory\_2026-08-10.xlsx

[Open the file](inputs/MG_asset_inventory_2026-08-10.xlsx) · Excel workbook, 31 KB

**Sheet: Assets**

| Village of Marlow Grove: technology assets, as of 10 August 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset tag | Name | Type | Model | Serial | Operating system / release | Location | Department | User | Endpoint agent | Purchased | Status | Notes |
| MG-4101 | ESX-VH1 | Virtualization host | PowerEdge R650 | NJKJ6FM | VMware ESXi 7.0 U3 | Village Hall | IT |   | n/a | 2022-09-20 | In service | 32 cores |
| MG-4102 | ESX-VH2 | Virtualization host | PowerEdge R650 | GW01VB7 | VMware ESXi 7.0 U3 | Village Hall | IT |   | n/a | 2022-01-27 | In service | 32 cores |
| MG-4104 | ESX-PD1 | Virtualization host | PowerEdge R650 | H56JV6Q | VMware ESXi 7.0 U3 | Police station | IT |   | n/a | 2022-06-11 | In service | 32 cores. Local root login |
| MG-4105 | DC01 | Virtual server | VM |   | Windows Server 2022 Std | Village Hall | IT |   | Installed |   | In service | Rebuilt 29 Jun |
| MG-4106 | DC02 | Virtual server | VM |   | Windows Server 2022 Std | Village Hall | IT |   | Installed |   | In service | Rebuilt 29 Jun |
| MG-4107 | CA01 | Virtual server | VM |   | Windows Server 2019 Std | Village Hall | IT |   | Installed |   | In service | Internal certificates: squad cars, Wi-Fi, web |
| MG-4108 | FS01 | Virtual server | VM |   | Windows Server 2016 Std | Village Hall | All |   | Installed |   | In service | File shares |
| MG-4111 | APP01 | Virtual server | VM |   | Windows Server 2019 Std | Village Hall | Finance |   | Installed |   | In service | Finance and payroll application |
| MG-4112 | SQL01 | Virtual server | VM |   | Windows Server 2019 Std | Village Hall | Finance |   | Installed |   | In service | SQL Server 2019 Std |
| MG-4115 | APP02 | Virtual server | VM |   | Windows Server 2016 Std | Village Hall | Community Dev |   | Installed |   | In service | Permits and inspections |
| MG-4118 | PRINT01 | Virtual server | VM |   | Windows Server 2016 Std | Village Hall | All |   | Installed |   | In service | Print queues |
| MG-4119 | GIS01 | Virtual server | VM |   | Windows Server 2016 Std | Village Hall | Public Works |   | Installed |   | In service | GIS server and imagery |
| MG-4120 | NPS01 | Virtual server | VM |   | Windows Server 2019 Std | Village Hall | IT |   | Installed |   | In service | RADIUS for Wi-Fi and VPN |
| MG-4121 | SYNC01 | Virtual server | VM |   | Windows Server 2022 Std | Village Hall | IT |   | Installed |   | In service | Entra Connect. Rebuilt 2 Jul |
| MG-4122 | WSUS01 | Virtual server | VM |   | Windows Server 2022 Std | Village Hall | IT |   | Installed |   | In service | Rebuilt 9 Jul |
| MG-4123 | DOC01 | Virtual server | VM |   | Windows Server 2019 Std | Village Hall | Clerk |   | Installed |   | In service | Records imaging |
| MG-4124 | DC03 | Virtual server | VM |   | Windows Server 2019 Std | Police station | IT |   | Installed |   | In service | Last patched 19 Aug 2025 |
| MG-4125 | RMS01 | Virtual server | VM |   | Windows Server 2016 Std | Police station | Police |   | Installed |   | In service | Records management. SQL Server 2016 SP3 Std on same box |
| MG-4126 | EVID01 | Virtual server | VM |   | Windows Server 2016 Std | Police station | Police |   | Installed |   | In service | Property and evidence tracking |
| MG-4128 | CADINT01 | Virtual server | VM |   | Windows Server 2019 Std | Police station | Police |   | Installed |   | In service | Link to county dispatch, LEADS |
| MG-4129 | PDFS01 | Virtual server | VM |   | Windows Server 2019 Std | Police station | Police |   | Installed |   | In service | Police file shares |
| MG-4131 | VCSA01 | Virtual appliance | VM |   | vCenter Server 7.0 U3 | Village Hall | IT |   | n/a |   | In service | Rebuilt 30 Jun |
| MG-4132 | BK01 | Physical server | PowerEdge T550 | GGP952C | Windows Server 2019 Std | Village Hall | IT |   | Installed | 2022-10-20 | In service | Backup server, 24 TB local disk. Domain member |
| MG-4135 | HIST-01 | Physical server | PowerEdge R450 | Z1XCVB7 | Windows Server 2019 Std | Water plant | Water |   | Installed | 2021-11-23 | In service | Plant historian. Two network cards: Village and plant control |
| MG-4136 | WTP-HMI-1 | Operator station | OptiPlex XE4 | L5H0NC1 | Windows 10 IoT Enterprise LTSC 2021 | Water plant | Water | Operators | Not installed | 2023-02-23 | In service | Supplied by integrator. Plant control network only |
| MG-4137 | WTP-HMI-2 | Operator station | OptiPlex XE4 | DPS0Z37 | Windows 10 IoT Enterprise LTSC 2021 | Water plant | Water | Operators | Not installed | 2022-01-15 | In service | Supplied by integrator. Plant control network only |
| MG-4138 | WTP-HMI-3 | Operator station | OptiPlex XE4 | TQ5W76D | Windows 10 IoT Enterprise LTSC 2021 | Water plant | Water | Operators | Not installed | 2023-01-04 | In service | Supplied by integrator. Plant control network only |
| MG-4141 | VH-WS-001 | Workstation | OptiPlex 7010 | P50JLP5 | Windows 11 Enterprise 25H2 | Village Hall | Finance | FIN-01 | Installed | 2023-03-12 | In service |   |
| MG-4142 | VH-WS-002 | Workstation | ThinkCentre M70q | VSMMTK2 | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-01 | Installed | 2023-08-19 | In service |   |
| MG-4143 | VH-WS-003 | Workstation | ThinkCentre M70q | MHB9MXR | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-13 | Installed | 2024-09-17 | In service |   |
| MG-4145 | VH-WS-004 | Workstation | ThinkCentre M70q | 865F1S5 | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-03 | Installed | 2025-06-16 | In service |   |
| MG-4146 | VH-WS-005 | Workstation | OptiPlex Micro 7020 | QQ7WRZ4 | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-04 | Installed | 2024-01-20 | In service |   |
| MG-4148 | VH-WS-006 | Workstation | OptiPlex Micro 7020 | V7S1XBX | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-09 | Installed | 2023-07-11 | In service |   |
| MG-4149 | VH-WS-007 | Workstation | OptiPlex Micro 7020 | Z7FPPGF | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-05 | Installed | 2024-12-05 | In service |   |
| MG-4151 | VH-WS-008 | Workstation | OptiPlex 7010 | XMNPD89 | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-02 | Installed | 2025-05-25 | In service |   |
| MG-4152 | VH-WS-009 | Workstation | OptiPlex 7010 | R2BTXFV | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-06 | Installed | 2025-07-08 | In service |   |
| MG-4155 | VH-WS-010 | Workstation | OptiPlex 7010 | C99TFZR | Windows 11 Enterprise 25H2 | Village Hall | Finance | FIN-04 | Installed | 2023-02-01 | In service |   |
| MG-4156 | VH-WS-011 | Workstation | OptiPlex 7010 | TSLQWD7 | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-18 | Installed | 2023-09-12 | In service |   |
| MG-4159 | VH-WS-012 | Workstation | ThinkCentre M70q | 872C115 | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-07 | Installed | 2025-12-24 | In service |   |
| MG-4162 | VH-WS-013 | Workstation | OptiPlex 7010 | 5JLPMC3 | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-12 | Installed | 2025-09-03 | In service |   |
| MG-4163 | VH-WS-014 | Workstation | ThinkCentre M70q | 0S21TKF | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-02 | Installed | 2025-08-15 | In service |   |
| MG-4165 | VH-WS-015 | Workstation | ThinkCentre M70q | XSFPHF0 | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-10 | Installed | 2024-04-10 | In service |   |
| MG-4166 | VH-WS-016 | Workstation | ThinkCentre M70q | NTP3NK8 | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-14 | Installed | 2023-01-01 | In service |   |
| MG-4169 | VH-WS-017 | Workstation | ThinkCentre M70q | 67BR7DJ | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-07 | Installed | 2025-12-22 | In service |   |
| MG-4172 | VH-WS-018 | Workstation | OptiPlex Micro 7020 | T24KMNK | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-06 | Installed | 2023-11-11 | In service |   |
| MG-4175 | VH-WS-019 | Workstation | OptiPlex Micro 7020 | THQTRGH | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-07 | Installed | 2023-01-02 | In service |   |
| MG-4176 | VH-WS-020 | Workstation | OptiPlex 7010 | 5TLWSVD | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-08 | Installed | 2024-07-28 | In service |   |
| MG-4179 | VH-WS-021 | Workstation | ThinkCentre M70q | 8SCG9PS | Windows 11 Enterprise 24H2 | Village Hall | Community Dev | CD-01 | Installed | 2023-02-25 | In service |   |
| MG-4180 | VH-WS-022 | Workstation | OptiPlex 7010 | 4M99F2P | Windows 11 Enterprise 25H2 | Village Hall | Administration | ADM-08 | Installed | 2025-05-01 | In service |   |
| MG-4181 | VH-WS-023 | Workstation | OptiPlex 7010 | SKRL3NH | Windows 11 Enterprise 24H2 | Village Hall | Finance | FIN-11 | Installed | 2025-01-18 | In service |   |
| MG-4182 | VH-WS-024 | Workstation | ThinkCentre M70q | 251C52B | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-05 | Installed | 2025-12-14 | In service |   |
| MG-4183 | VH-WS-025 | Workstation | ThinkCentre M70q | 5QGF9M5 | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-04 | Installed | 2023-06-10 | In service |   |
| MG-4186 | VH-WS-026 | Workstation | OptiPlex 7010 | S8KWL1Q | Windows 11 Enterprise 25H2 | Village Hall | Administration | ADM-02 | Installed | 2023-03-22 | In service |   |
| MG-4189 | VH-WS-027 | Workstation | OptiPlex 7010 | XBGMRFS | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-10 | Installed | 2024-10-05 | In service |   |
| MG-4192 | VH-WS-028 | Workstation | OptiPlex 7010 | G4T5D2N | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-11 | Installed | 2025-12-17 | In service |   |
| MG-4194 | VH-WS-029 | Workstation | OptiPlex 7010 | QQ2QBJJ | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-08 | Installed | 2023-10-07 | In service |   |
| MG-4195 | VH-WS-030 | Workstation | OptiPlex Micro 7020 | FWGV7X5 | Windows 11 Enterprise 24H2 | Village Hall | Administration | ADM-09 | Installed | 2024-10-17 | In service |   |
| MG-4196 | VH-WS-031 | Workstation | ThinkCentre M70q | HMS2G8D | Windows 11 Enterprise 25H2 | Village Hall | Community Dev | CD-13 | Installed | 2025-02-03 | In service |   |

… (220 more rows in the original file)

**Sheet: Backup set**

| What is backed up nightly, used space (GB), 10 August 2026 |   |   |
|---|---|---|
| Server | Used GB | Site |
| DC01 | 90 | Village Hall |
| DC02 | 90 | Village Hall |
| CA01 | 70 | Village Hall |
| FS01 | 4150 | Village Hall |
| APP01 | 420 | Village Hall |
| SQL01 | 980 | Village Hall |
| APP02 | 310 | Village Hall |
| PRINT01 | 110 | Village Hall |
| GIS01 | 1870 | Village Hall |
| NPS01 | 60 | Village Hall |
| SYNC01 | 80 | Village Hall |
| DOC01 | 2460 | Village Hall |
| DC03 | 90 | Police station |
| RMS01 | 1240 | Police station |
| EVID01 | 520 | Police station |
| CADINT01 | 130 | Police station |
| PDFS01 | 610 | Police station |
| HIST-01 | 240 | Water plant |
| Total | 13520 |   |
| WSUS01 and VCSA01 are rebuilt rather than restored, so not in the set. |   |   |
| Internet at Village Hall: 150 Mbps each way. Police and water reach it over the site links (1 Gbps). |   |   |

**Sheet: Continuity**

| Recovery targets, from the 2024 continuity plan, table 3 |   |   |   |
|---|---|---|---|
| Service | Servers | Needed back within | Owner |
| Police records, evidence, LEADS link | RMS01, EVID01, CADINT01 | 24 hours | Police |
| Sign-in and e-mail | DC01, DC02, DC03, SYNC01 | 24 hours | IT |
| Payroll and finance | APP01, SQL01 | 48 hours | Finance |
| All other servers | Everything else in the backup set | 72 hours | IT |
| Water plant trends | HIST-01 | 7 days. Plant runs without it | Water |

**Sheet: People**

| Accounts by department |   |   |   |
|---|---|---|---|
| Department | People with accounts | Microsoft 365 plan | Remarks |
| Village Hall (Finance, Administration, Community Dev) | 45 | G3 |   |
| Police | 58 | G3 (34), F3 (24) | 44 sworn, 14 civilian |
| Fire | 37 | F3 |   |
| Public Works | 14 | F3 |   |
| Water | 11 | F3 |   |
| IT | 2 | G3 |   |
| Elected officials | 7 | F3 | E-mail on Village tablets |
| Total | 174 |   | All enrolled in MFA. Both plans include Entra ID P1 |

**Sheet: VPN accounts**

| SSL VPN accounts on FW-VH1, 10 August 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account | Type | Who | Created | Sign-in method | Password last set | Remarks |
| vpn-gis | Firewall local | GIS contractor | 2024-11-04 | Password and token | 2026-06-30 | Contract ended 31 Dec 2025 |
| vpn-permit | Firewall local | Permit software support | 2022-02-15 | Password and token | 2026-06-30 | Last used 2024 |
| vpn-calumet | Firewall local | Calumet Controls | 2022-02-10 | Password and token | 2026-06-30 | Last used 2022 |
| vpn-rmsvendor | Firewall local | RMS vendor | 2020-06-11 | Password and token | 2026-06-30 | Used monthly |
| vpn-mct1 | Firewall local | MCT engineer | 2023-03-01 | Password and token | 2026-06-30 |   |
| vpn-mct2 | Firewall local | MCT engineer | 2023-03-01 | Password and token | 2026-06-30 |   |
| vpn-audit | Firewall local | Auditors | 2023-04-19 | Password and token | 2026-06-30 | Two weeks each May |
| vpn-trustee1 | Firewall local | Former trustee | 2021-05-25 | Password and token | 2026-06-30 | Left board 2025 |
| vpn-tk | Firewall local | T. Kelley, for when the domain is down | 2019-10-08 | Password and token | 2026-06-30 |   |
| FIN-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FIN-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FIN-04 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FIN-09 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FIN-12 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| ADM-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| ADM-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| ADM-03 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| ADM-05 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| ADM-08 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-05 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-09 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-13 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| CD-17 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PD-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PD-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PD-03 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PD-11 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FD-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| FD-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PW-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PW-03 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| PW-06 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| WT-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| WT-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| IT-01 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |
| IT-02 | Domain, via RADIUS | Staff |   | Password and Authenticator |   |   |

**Sheet: Service accounts**

| Domain service accounts, 10 August 2026 |   |   |   |
|---|---|---|---|
| Account | Used for | Group | Password last set |
| svc-scan | Scan to folder, GIS share, firewall lookups | Domain Users | 2026-07-03 |
| svc-sql01 | Finance SQL | Domain Users | 2026-07-03 |
| svc-app01 | Finance application | Domain Users | 2026-07-03 |
| svc-permit | Permits | Domain Users | 2026-07-03 |
| svc-doc | Records imaging | Domain Users | 2026-07-03 |
| svc-gis | GIS server | Domain Users | 2026-07-03 |
| svc-nps | RADIUS | Domain Users | 2026-07-03 |
| svc-sync | Entra Connect | Domain Users | 2026-07-03 |
| svc-backup | Backup jobs on BK01 | Domain Admins | 2026-07-03 |
| svc-vcsa | vCenter lookups | Domain Users | 2026-07-03 |
| svc-print | Print | Domain Users | 2026-07-03 |
| svc-wsus | Updates | Domain Users | 2026-07-03 |
| svc-edr | Agent deployment | Domain Users | 2026-07-03 |
| svc-cadint | Dispatch link | Domain Users | 2026-07-03 |
| svc-evid | Evidence tracking | Domain Users | 2026-07-03 |
| svc-door | Door controllers | Domain Users | 2026-07-03 |
| svc-rms | Police RMS application and database | Domain Admins | 2017-03-14 |
| svc-hist | Historian service, HIST-01 | Domain Users | 2021-08-02 |
| svc-mdtvpn | Squad car VPN policy and lookups | Domain Users | 2021-05-20 |

## MG\_quotes\_and\_estimates.xlsx

[Open the file](inputs/MG_quotes_and_estimates.xlsx) · Excel workbook, 19 KB

**Sheet: Index**

| Quotes and estimates received after the June incident, gathered by J. Salazar, 12 August 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Tab | Supplier | What | One-time | Yearly | Good until |
| Lakebridge | Lakebridge Managed Detection, Omaha NE | Watching the endpoint agent | \$4,800 | per endpoint | 9 Oct 2026 |
| Sentrel | Sentrel Cyber Operations, Tampa FL | Watching the endpoint agent | none | per endpoint | 30 Sep 2026 |
| MCT log service | Midland Civic Technologies, Naperville IL | Log collection and review | \$18,500 | \$31,200 | 30 Sep 2026 |
| Backup unit | Fox River Data Systems, Aurora IL | On-site backup storage | see tab | none for 3 years | 16 Oct 2026 |
| Off-site storage | Fox River Data Systems, Aurora IL | Second backup copy | none | per TB | 16 Oct 2026 |
| Remote access | Fox River Data Systems, Aurora IL | Replacement for SSL VPN | none | per user | 16 Oct 2026 |
| Water | Calumet Controls &amp; Automation, Hammond IN | Barrier between plant and Village network | \$24,600 | none | 31 Oct 2026 |
| VMware | Fox River Data Systems, Aurora IL | vSphere 8 subscription | none | \$14,400 | 30 Sep 2026 |
| Segmentation | Midland Civic Technologies, Naperville IL | Splitting up the Village network | \$19,500 plus labor | none | 30 Sep 2026 |
| Other items | Various | Keys, PCs, licenses and smaller things | see tab | see tab | see tab |
| Labor | Midland Civic Technologies and T. Kelley | Hours for each job | \$185 an hour |   |   |
| I have not added anything up because nobody has decided what we are doing. JS |   |   |   |   |   |

**Sheet: Lakebridge**

| Lakebridge Managed Detection: quote LB-26-3317, 5 August 2026 |   |
|---|---|
| Line | Detail |
| Service | Analysts watch and act on alerts from your existing endpoint agent, 24 hours a day, every day |
| Price | \$13.90 per endpoint per month, billed yearly in advance. Minimum 150 endpoints. One-year term |
| Onboarding | \$4,800 one time. About three weeks from signature |
| What counts | Every Windows, macOS or Linux workstation, laptop, vehicle computer and server with the agent |
| Supported systems | Windows 10 22H2, Windows 11, Windows Server 2016 and later, macOS 14 and later, major Linux distributions |
| Response | Analysts can isolate a machine, stop a process, disable a domain account and open a remote shell. Customer chooses per group: act first, or call first |
| Where we work | Omaha, Nebraska and Des Plaines, Illinois. All staff employed in the US |
| Public safety customers | CJIS Security Addendum executed with each agency. Personnel fingerprinting through the agency or its state bureau |
| Reports | Monthly summary, incident report within 24 hours |
| Not included | Forensics, recovery work |

**Sheet: Sentrel**

| Sentrel Cyber Operations: proposal 88124, 7 August 2026 |   |
|---|---|
| Line | Detail |
| Service | SENTREL Always-On MDR. 24x7x365 monitoring and response on your existing endpoint agent |
| Price | \$7.95 per endpoint per month, billed yearly in advance. No minimum. One-year term |
| Onboarding | Free with annual plan. Ten business days |
| What counts | Any machine reporting to the agent console |
| Supported systems | Windows 10 22H2, Windows 11, Windows Server 2016 and later, macOS, Linux |
| Response | Isolate, stop process, disable account, remote shell. Pre-approved or call first, set once for the whole customer |
| Where we work | Follow-the-sun model: Tampa, Krakow and Cebu City. Cases pass between centers each shift |
| Certifications | SOC 2 Type II, ISO/IEC 27001:2022, PCI DSS service provider |
| Reports | Live portal, monthly summary |
| References | Three Illinois park districts, a library district, and 40 private schools |

**Sheet: MCT log service**

| Midland Civic Technologies: CivicWatch log service, from the Security Uplift proposal of 4 August 2026 |   |
|---|---|
| Line | Detail |
| Service | Collects logs from servers, firewalls and Microsoft 365 into one console. Keeps them 12 months |
| Price | \$2,600 per month (\$31,200 a year). 36-month term |
| Setup | \$18,500 one time |
| Review | An MCT engineer reviews the console each business day, 8 am to 5 pm, Monday to Friday except MCT holidays |
| After hours | High alerts sent by e-mail and text to the Village contact |
| Action | MCT advises. Village staff carry out any change, or MCT at the hourly rate |
| Village effort | About 60 hours to connect sources |

**Sheet: Backup unit**

| Fox River Data Systems: quote FR-60418, 6 August 2026 |   |   |
|---|---|---|
| Line | Detail | Price |
| Stonebin HR-36 | Rack unit, 36 TB usable, backup software license and three years of support included | 19800 |
| Stonebin HX-36 shelf | Adds 36 TB usable to the HR-36. Can be ordered with the unit or later | 9400 |
| Installation | Two days on site by Fox River, included | 0 |
| Delivery | Five weeks from purchase order |   |
| How it works |   |   |
| Lock period | Backups cannot be changed or deleted by anyone, us included, until the lock period has run. Set in whole days. Quoted setting: 14 days |   |
| Sign-in | Own local accounts with token. Can join a domain if wanted |   |
| Schedule | One full backup a week, increments on the other six nights. Each full is written out in full; this model does not share blocks between fulls |   |
| Clearing down | A full and its six increments are cleared together, once the last of the seven is past the lock period. The next full has to be on disk first |   |
| Sizing from our visit on 5 August |   |   |
| Source data | 13.5 TB, 18 servers |   |
| Compression | 2 to 1 on fulls and increments |   |
| Nightly change | 3 percent |   |
| Most held at once at 14 days | 23.7 TB of 36 TB |   |
| Note | No allowance for growth. You told us file storage has been going up about 8 percent a year |   |

**Sheet: Off-site storage**

| Fox River Data Systems: FoxVault, quote FR-60419, 6 August 2026 |   |
|---|---|
| Line | Detail |
| Service | Locked object storage in our Elk Grove Village data center. Lock period set per copy |
| Price | \$9.00 per TB stored per month. No charge to read back |
| Encryption | AES-256 in a FIPS 140-validated module before data leaves your site. Village holds the key |
| Works with | Stonebin units, or direct from backup software |
| Getting data back | Over your internet line. We do not ship disks |

**Sheet: Remote access**

| Fox River Data Systems: quote FR-60422, 6 August 2026 |   |
|---|---|
| Line | Detail |
| Service | Private access service for Microsoft Entra ID. Users sign in to Microsoft 365 as usual and reach only the applications they are given. Nothing listens on the Village side |
| Price | \$8.00 per user per month, billed yearly. Outside companies can be given guest accounts at the same price |
| Needs | A connector on two servers, and Entra ID P1 for each user |
| Does not replace | Site links between buildings, or the always-on IPsec tunnel used by squad cars |
| Village effort | See Labor |

**Sheet: Water**

| Calumet Controls &amp; Automation: quote C-2291 rev B, 10 August 2026 |   |   |
|---|---|---|
| Line | Detail | Price |
| Firewall pair and switch | Industrial, DIN rail, configured for a separate zone between plant control and the Village network | 13900 |
| Engineering | Design, installation, test. Includes moving HIST-01 into the new zone and one-way feed from plant control | 10700 |
| Total |   | 24600 |
| Delivery | Three weeks from purchase order |   |
| Availability | From 12 October 2026. Two days on site, no water production impact expected |   |

**Sheet: VMware**

| Fox River Data Systems: quote FR-60431, 7 August 2026 |   |   |
|---|---|---|
| Line | Detail | Price per year |
| vSphere 8 subscription | 96 cores at \$150 per core per year. Covers ESX-VH1, ESX-VH2, ESX-PD1 and vCenter. Three-year term, billed yearly | 14400 |
| Upgrade labor | Not included. Existing hosts are on the supported hardware list for version 8 |   |

**Sheet: Segmentation**

| Midland Civic Technologies: Security Uplift proposal, option C, 4 August 2026 |   |   |
|---|---|---|
| Line | Detail | Price |
| Switching and licenses | Core switch pair and firewall licenses to separate servers, staff, police, printers and guests, with rules between them | 19500 |
| Labor | See Labor tab. Needs changes at Village Hall and the police station |   |

**Sheet: Other items**

| Smaller quotes and list prices, August 2026 |   |   |   |   |
|---|---|---|---|---|
| Item | Supplier | Unit | Price | Notes |
| FIDO2 security key, USB and NFC | Fox River | each | 27.5 | In stock. 250 or more at this price |
| Windows Server 2025 Standard license | Fox River | per server | 1150 | Existing client licenses cover it |
| Replacement PC, Windows 11 | Fox River | each | 1050 | Two weeks |
| Log storage, 12 months, firewall and Microsoft 365 | Microsoft, through Fox River | per year | 1440 | Storage only, nobody looks at it |
| Staff awareness course with phishing tests | Harbor Learning | per person per year | 24 | Minimum 100 |
| Entra ID P2 | Microsoft, through Fox River | per user per month | 9 | Risk-based sign-in, time-limited admin roles |
| Privileged access vault | Fox River | per year | 14200 | Up to 10 administrators. Setup \$6,000 |
| Outside penetration test | Harbor Point Assurance | each | 22000 | External, internal and one retest |
| Table-top exercise | CCMRA | each | 0 | Free to members, half a day |
| USB drive, 20 TB, encrypted | Fox River | each | 480 | In stock |

**Sheet: Labor**

| Hours by job. Village hours from T. Kelley, MCT hours from MCT, 11 August 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| MCT rate \$185 an hour. If MCT does a job the Village still spends the hours in column E. A blank in column D means MCT cannot do it for us. MCT can give up to 30 hours a week. |   |   |   |   |   |
| Job | Unit | Village hours if we do it | MCT hours | Village hours if MCT does it | Notes |
| New internal certificate server, old one retired | job | 44 | 36 | 8 | Two-tier, offline root |
| Issue certificate to squad car computer | per car | 0.5 |   | 0.5 | Car has to be at the station |
| Build replacement Windows server | per server | 10 | 8 | 2 | Includes moving the application |
| Move server from 2016 to 2025 | per server | 12 | 10 | 2 | License extra |
| Rotate service account, vendor on the line | per account | 3 |   | 3 |   |
| Reset krbtgt or other domain-wide secret | each time | 2 |   | 2 | Includes replication checks |
| Firewall local account clean-up and new tokens | job | 6 |   | 6 |   |
| Microsoft 365 policy and application review | job | 10 |   | 10 | Conditional Access, app permissions, sessions |
| Security key enrollment | per person | 0.4 | 0.35 | 0.05 | MCT runs a desk, Village checks ID |
| Remote access service, VPN portal retired | job | 30 | 22 | 8 |   |
| VMware host settings and management network | per host | 5 |   | 5 | Host restarts included |
| VMware host upgrade 7 to 8 | per host | 12 | 10 | 2 |   |
| Backup unit: set up, first full, test restore | job | 28 |   | 28 | Besides Fox River's two days |
| Managed detection onboarding | job | 24 |   | 24 | Same for either supplier |
| Log service onboarding (MCT) | job | 60 |   | 60 |   |
| Water barrier | job | 18 |   | 18 | Besides Calumet |
| Village network segmentation | job | 90 | 64 | 20 |   |
| Separate admin accounts and admin PCs, unique local passwords | job | 40 | 28 | 10 | Windows LAPS, no license needed |
| Require LDAP signing, turn off NTLM where possible | job | 20 |   | 20 | Police RMS cannot do it until its upgrade |
| Send firewall and Microsoft 365 logs to storage | job | 8 |   | 8 |   |
| Replace PC | per PC | 2 |   | 2 |   |
| Awareness course set-up | job | 6 |   | 6 |   |

## Ridgeline\_RSA-2026-011.txt

[Open the file](inputs/Ridgeline_RSA-2026-011.txt) · text, 2 KB

```
RIDGELINE NETWORKS  -  PRODUCT SECURITY BULLETIN
================================================
Bulletin:     RSA-2026-011
Title:        RidgeOS SSL VPN portal: unauthenticated file read
Severity:     Critical (9.3)
Published:    2026-04-09
Revised:      2026-05-19 (rev 3)

AFFECTED
  RidgeOS 7.2.0 through 7.2.13
  RidgeOS 7.4.0 through 7.4.8
  RG-200, RG-400, RG-900 with the SSL VPN portal enabled

NOT AFFECTED
  RidgeOS 7.0.x
  RidgeOS 7.6.0 and later
  Units with the SSL VPN portal disabled

FIXED IN
  7.2.14, 7.4.9

SUMMARY
  A remote party with no account can send a crafted request to the SSL VPN
  portal and read files from the system partition, including the running
  configuration.

  The running configuration contains, among other settings:
    - the local user store (user names, password hashes, token enrollment
      records)
    - directory server objects, with the bind account and its password in
      reversible form
    - address objects and policies
    - site-to-site tunnel settings. Pre-shared keys are held in the
      hardware store and are not exposed

EXPLOITATION
  Rev 1: none known.
  Rev 2 (2026-04-27): limited exploitation seen, earliest 2026-03-30.
  Rev 3 (2026-05-19): configuration files taken from more than 1,900 units
  are known to have been offered for sale.

WORKAROUND
  Disable the SSL VPN portal until the fixed release is installed.

RESOLUTION
  Install 7.2.14 or 7.4.9 or later. The update closes the flaw. It does not
  alter the configuration.

LOG EVIDENCE
  Requests to /portal/lang/ with encoded path separators, returning 200.
  Units log to a local buffer unless an external destination is set.

REVISION HISTORY
  rev 1  2026-04-09  First published
  rev 2  2026-04-27  Exploitation status
  rev 3  2026-05-19  Exploitation status, configuration contents listed
```
