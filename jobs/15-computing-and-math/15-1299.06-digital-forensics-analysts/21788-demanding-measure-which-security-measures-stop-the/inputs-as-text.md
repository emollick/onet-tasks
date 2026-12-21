# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_incident\_reconstruction\_LPC-2026-014.pdf

[Open the file](inputs/01_incident_reconstruction_LPC-2026-014.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
LPC-2026-014  Incident reconstruction  Confidential to Larchmont Provision Company
Page 1
Incident reconstruction
Client: Larchmont Provision Company, Norfolk, VA    Reference: LPC-2026-014    Issued: 20 March 2026
Prepared by: Lynnhaven Business Security, Digital Forensics and Incident Response. Lead: Christian Harris
1. What happened
On Friday 13 February 2026 a staff member in accounts payable signed in to a false Microsoft 365 page. The page
passed her sign-in through to Microsoft and kept the session. The actor used that session to reach mail, then the
staff VPN, and by Saturday night held domain administrator rights. Between 00:32 and 02:10 on Sunday the virtual
disks of 31 servers at the Suffolk distribution center were encrypted from the virtual hosts. Suffolk shipped nothing
for four days. Norfolk kept running.
A second encryptor was found in the domain, ready to run on every Windows server through Group Policy. It had
not run when Keoni Wallace pulled the internet links at 06:52 on Sunday.
2. What we examined
Microsoft 365 sign-in and audit logs for LPC03318 from 13 to 16 February; firewall and VPN logs; disk and memory
images of NFK-WS-0412, NFK-DC01, NFK-FS02 and SUF-BK01; vCenter and virtual host logs; CrestPoint
telemetry; cloud bucket access log; service desk tickets. Accounts of the other ten people who received the
message come from phone calls on 16 and 17 February.
3. Timeline
All times are Eastern. Source clocks agreed to within four seconds.
Time (ET)
Event
Source
Fri 13 Feb 09:12
Message "Updated remittance schedule" reaches 11 staff. Sent from the genuine
mailbox of a produce supplier that had itself been broken into. Mail filter verdict: clean.
Mail trace
09:41
First recipient uses the Report button. Ticket HD-88213 opened in the phishing queue.
Service desk
10:05
Second recipient uses the Report button. Added to HD-88213.
Service desk
16:38
LPC03318 opens the link on her own phone, on mobile data. Enters password,
approves the Authenticator prompt. Session captured.
Sign-in log
16:52
Session used from 203.0.113.77. Policy CA004 result: "Report-only: failure". Access
granted.
Sign-in log
16:55 to 21:30
Actor reads mail and SharePoint. Searches: "VPN", "remote", "wire", "insurance",
"WMS". Downloads the VPN guide.
Audit log
21:47
Extra Authenticator phone registered on LPC03318 from 203.0.113.77.
Audit log
Sat 14 Feb 18:20
Staff VPN sign-in as LPC03318 from 198.51.100.214. No new MFA prompt, the
session already carried one. VPN firmware was current.
VPN log
18:31
Remote desktop and file share connections to 14 servers. All allowed by firewall rule
41.
Firewall
18:55
Reads a deploy script on NFK-FS02 that holds the shared local administrator
password.
File audit
19:21
Local administrator sign-in to NFK-WS-0412. This PC still used the shared password.
Windows log
19:34
Passwords read from memory on NFK-WS-0412. Attack surface rule writes an audit
event (ID 1122). Hash of ADM-07 recovered; ADM-07 had been used on this PC that
week.
Windows log,
memory image
19:39
CrestPoint alert, High, policy in Detect.
CrestPoint
20:10
Tickets requested for all service accounts with SPNs. SVC-SQLRPT cracked offline.
Domain controller

--- page 2 of 3 ---
LPC-2026-014  Incident reconstruction  Confidential to Larchmont Provision Company
Page 2
Time (ET)
Event
Source
20:19
CrestPoint alert, Medium.
CrestPoint
22:27
SVC-SQLRPT, nested in Domain Admins, copies the full password database from
NFK-DC01 (DCSync). krbtgt key version 7 was included.
Domain controller
22:31
CrestPoint alert, Critical, policy in Detect.
CrestPoint
23:05
vCenter sign-in as ADM-07, through ESX Admins.
vCenter
23:20
SSH started on six Suffolk virtual hosts.
vCenter
23:48
Local restore points deleted on SUF-BK01.
Backup log
Sun 15 Feb 00:32
Encryption starts on Suffolk datastores. 31 servers stopped by 02:10.
Host logs
05:50
Night shift lead finds WMS down at Suffolk.
Phone record
06:15
Keoni Wallace called at home.
Phone record
06:31
Group Policy "WinUpd-Assist" linked to the Servers container. It starts an encryptor
from SYSVOL at next policy refresh after 07:00.
Directory, SYSVOL
06:52
Keoni Wallace pulls the Suffolk and Norfolk internet links. Actor loses access.
Firewall
08:40
Lynnhaven emergency line called.
Phone record
08:47
Lynnhaven on-call analyst opens the three CrestPoint alerts.
Alert queue
09:32
NFK-WS-0412 and NFK-DC01 isolated. Group Policy unlinked.
CrestPoint
Mon 16 Feb 08:22
Ticket HD-88213 opened by the service desk.
Service desk
4. Findings by area
Sign-in. The false page relayed the real sign-in, so the password and the Authenticator approval were both
genuine. No attempts using old mail protocols were seen from any address in section 5.
Devices. The actor worked from his own computer on the VPN for most of the weekend. That computer had no
CrestPoint sensor.
Network. No traffic from the actor's VPN address to any branch network was logged, allowed or denied. No
connection from an office or warehouse network to the false page was logged.
Virtual hosts. The encryptor ran on the hosts themselves. CrestPoint does not run there and raised nothing.
Backup. Restore came from the cloud copy. The last copy job ran on Friday 13 February at 23:10. The bucket
access log shows no request of any kind from the actor, and no request using the stored access key between that
job and our own restore on Monday.
Data. Mail and SharePoint files read by LPC03318's session are listed in our letter of 27 February. No bulk copy
from file servers was found.
5. Indicators
Indicator
Type
Where seen
203.0.113.131
Address
Host of the false sign-in page
203.0.113.77
Address
Microsoft 365 session, from Fri 13 Feb 16:52
198.51.100.214
Address
Staff VPN, from Sat 14 Feb 18:20
remit-larchprov[.]top
Domain
False sign-in page, registered 11 February
LPC-FIN-22
Computer name
Actor's computer on the VPN
WinUpd-Assist
Group Policy
Domain, Servers container
wuasst.exe
File
SYSVOL

--- page 3 of 3 ---
LPC-2026-014  Incident reconstruction  Confidential to Larchmont Provision Company
Page 3
Indicator
Type
Where seen
vmk-sync.sh
File
Six Suffolk virtual hosts, /tmp
6. People who received the message
Account
What they told us
LPC01086
Reported it 09:41
LPC01278
Deleted unread
LPC01464
Deleted unread
LPC01866
Reported it 10:05
LPC01923
Opened the message, did not follow the link
LPC02947
Opened the link on his phone on Friday evening. Says the page hung after he signed in, so he closed it and
thought no more of it.
LPC03318
Signed in. See timeline.
LPC03557
Does not remember it
LPC04322
Deleted unread
LPC04411
Opened the message, did not follow the link
LPC05276
On leave that week
7. Clean-up done by 26 February
LPC03318: password reset, sessions ended, extra Authenticator phone removed. ADM accounts: passwords reset.
SVC-SQLRPT: new password, taken out of Domain Admins. krbtgt: reset on 17 February. NFK-WS-0412 and six
virtual hosts rebuilt. Deploy script deleted. Group Policy and SYSVOL file removed. SUF-BK01 local repository
rebuilt. References are in the client's change log.
8. Limits
Microsoft 365 sign-in logs at this licence level are kept for 30 days. Only those for LPC03318 were saved in time.
We did not test any security setting as part of this work.
```

## 02\_security\_measures\_register.xlsx

[Open the file](inputs/02_security_measures_register.xlsx) · Excel workbook, 14 KB

**Sheet: Measures**

| Larchmont Provision Company: security measures |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by A. Hall. Last review 8 May 2026 ahead of the 1 October renewal. |   |   |   |   |   |   |
| ID | Measure | Owner | In place since | Status today | Coverage as reported | February: our own view |
| M01 | Mail filtering | Kayla Robertson | 2021-03-15 | On | All mailboxes | Failed. Lure got through. |
| M02 | MFA by Authenticator push | Kayla Robertson | 2023-04-03 | On. Number matching added 20 Feb 2026 | 100% of staff and admin accounts | Failed. Fixed since with number matching. |
| M03 | Old mail protocols blocked | Kayla Robertson | 2023-06-12 | On | All accounts | Worked |
| M04 | Managed device needed to sign in | Kayla Robertson | 2025-10-06 | On | All staff | Not sure why this did not help |
| M05 | CrestPoint sensor on PCs and laptops | Keoni Wallace | 2024-05-20 | On | 100% of PCs | Worked. It alerted. |
| M06 | CrestPoint sensor on servers | Keoni Wallace | 2024-08-12 | On | 100% of servers in the console | Worked. It alerted. |
| M07 | Rule against reading passwords from memory | Keoni Wallace | 2025-09-02 | On | All Windows machines | Not sure |
| M08 | Unique local administrator passwords (LAPS) | Keoni Wallace | 2025-11-17 | On. PCs finished 27 Mar 2026 | PCs 100%, servers in progress | Partly worked |
| M09 | Lynnhaven managed detection and response | Adaeze Hall | 2024-05-20 | On. Core service, staffed 08:00 to 18:00 Mon to Fri with on-call | All sensors | Slow |
| M10 | Network zones and firewall rules | Keoni Wallace | 2022-09-19 | On | All sites | Worked. Branches were untouched. |
| M11 | Patching, including the VPN firewall | Keoni Wallace | 2019-01-07 | On. VPN firewall patched within 9 days on average | Servers 96%, PCs 98% | Worked. We were up to date. |
| M12 | Local backup repository | Keoni Wallace | 2020-02-24 | On. Rebuilt 22 Feb 2026 | All production servers | Failed. Restore points were deleted. |
| M13 | Immutable cloud backup copy | Keoni Wallace | 2024-11-04 | On. 30-day lock | All production servers | Worked. This is what saved us. |
| M14 | Staff training and Report button | Kayla Robertson | 2023-01-30 | On | 94% complete for 2025 | Failed. She clicked. |
| M15 | DNS filtering | Keoni Wallace | 2022-05-02 | On | Office and warehouse networks, company laptops | Failed. Bad site was not blocked. |
| M16 | Separate administrator accounts | Keoni Wallace | 2022-11-14 | On | 19 ADM accounts | Worked. No ADM account was phished. |

**Sheet: Settings 8 May**

| Settings read from the live systems, 8 May 2026 |   |   |   |
|---|---|---|---|
| Read by K. Wallace and K. Robertson. |   |   |   |
| System | Area | Setting | Value |
| Microsoft 365 | Subscriptions | SPE\_E3 | 1,700 bought, 1,659 assigned |
| Microsoft 365 | Subscriptions | SPE\_F1 / AAD\_PREMIUM\_P2 / EMSPREMIUM | none |
| Microsoft 365 | Authenticator | numberMatchingRequiredState | enabled, target all\_users (20 Feb 2026) |
| Microsoft 365 | Authentication methods | fido2 | enabled, target: Emergency access group |
| Microsoft 365 | Authentication methods | temporaryAccessPass | enabled, lifetime 60 min, issuers: Service Desk role |
| Microsoft 365 | Authentication methods | sms | enabled, target all\_users |
| Microsoft 365 | Authentication strength policies | custom | none defined |
| Microsoft 365 | Session | Persistent browser session | not configured |
| Microsoft 365 | Exchange | SmtpClientAuthenticationDisabled | True |
| Microsoft 365 | Exchange | External forwarding | Off, automatic rule |
| Microsoft 365 | Mail filter | Anti-phish policy threshold | 2 - Aggressive |
| Microsoft 365 | Mail filter | DMARC larchprov (inbound honoured) | Yes |
| Microsoft 365 | Conditional access | Export | see 03\_conditional\_access\_export.json |
| VPN firewall | Firmware | Running release | 7.4.11, installed 14 Apr 2026 |
| VPN firewall | Staff portal | Sign-in | SAML to Microsoft 365 |
| VPN firewall | Staff portal | Directory bind account | SVC-VPNLDAP |
| VPN firewall | Staff portal | Computers seen, April | 182 company managed, 388 personally owned |
| ERP (cloud) | Sign-in | Computers seen, April | 214 company managed, 131 personally owned |
| VPN firewall | Contractor portal | Sign-in | 6 local accounts, password only |
| VPN firewall | Contractor portal | Same public address as staff portal | Yes |
| VPN firewall | Portals | Reachable from | Any |
| VPN firewall | Rule set | Export | see 10\_firewall\_rules\_with\_P09.csv |
| CrestPoint | Policy WS-Prevent | Mode | Prevent (changed from Detect 2 Mar 2026) |
| CrestPoint | Policy SRV-Prevent | Mode | Prevent |
| CrestPoint | Policy SRV-Detect | Mode | Detect |
| CrestPoint | Policy LNX-Prevent | Mode | Prevent |
| CrestPoint | All policies | Tamper protection | On |
| CrestPoint | Console | Sign-in | Microsoft 365 single sign-on, role from SG-ServerAdmins |
| CrestPoint | Console | Hide sensors not seen for | 30 days |
| CrestPoint | Console | Policy change alert | Off |
| Attack surface rules | PCs: 9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2 | Value | 1 (set 3 Mar 2026, was 2) |
| Attack surface rules | PCs: d4f940ab-401b-4efc-aadc-ad5f3c50688a | Value | 1 |
| Attack surface rules | PCs: be9ba2d9-53ea-4cdc-84e5-9b1eeee46550 | Value | 1 |
| Attack surface rules | PCs: c1db55ab-c21a-4637-bb3f-a12568109d35 | Value | 2 |
| Attack surface rules | Servers: 9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2 | Value | 2 |
| Attack surface rules | Servers: d1e49aac-8f56-4280-b9ba-993a6d77406c | Value | 2 |
| Attack surface rules | Servers: c1db55ab-c21a-4637-bb3f-a12568109d35 | Value | 2 |
| Directory | larchprov.local | Functional level | 2016 |
| Directory | krbtgt | pwdLastSet | 2026-02-17 21:14 ET |
| Directory | krbtgt | msDS-KeyVersionNumber | 8 |
| Directory | Default Domain Policy | Maximum ticket lifetime / renewal | 10 hours / 7 days |
| Directory | Default Domain Policy | Maximum password age | 0 (no expiry) |
| Directory | Default Domain Policy | RC4 for Kerberos | Allowed |
| Directory | Domain Admins | Members incl. nested | ADM-01, ADM-02, ADM-03, ADM-05, SVC-WMSINT, SVC-BKUP |
| Directory | ESX Admins | Members | ADM-01, ADM-02, ADM-04, ADM-07, Domain Admins |
| Directory | SMB signing | Servers / PCs | Required / Required |
| Virtual hosts | vCenter SUF-VCSA01 | Identity source | larchprov.local |
| Virtual hosts | ESXi, all 14 | Joined to | larchprov.local |
| Virtual hosts | ESXi, all 14 | Lockdown mode | Disabled |
| Virtual hosts | ESXi, all 14 | SSH at rest | Stopped, can be started from vCenter |
| Backup | SUF-BK01 | Domain joined | Yes |
| Backup | SUF-BK01 | Local repository | Windows volume, 41 TB |
| Backup | Cloud copy | Bucket | lpc-backup-copy-01 |
| Backup | Cloud copy | ObjectLockEnabled | Enabled |
| Backup | Cloud copy | DefaultRetention | {"Mode": "GOVERNANCE", "Days": 30} |
| Backup | Cloud copy | Versioning | Enabled |
| Backup | Cloud copy | Access user | svc-veeam-copy, access key held in SUF-BK01 credential store |

… (8 more rows in the original file)

**Sheet: Change log**

| Security changes, January 2025 to May 2026 |   |   |   |   |
|---|---|---|---|---|
| Date | Reference | By | System | What changed |
| 2025-01-13 | CHG-25-0031 | Keoni Wallace | Firewall | Branch printer range widened at Roanoke |
| 2025-01-27 | CHG-25-0058 | Kayla Robertson | Microsoft 365 | Guest invitations limited to Service Desk role |
| 2025-02-10 | CHG-25-0084 | Keoni Wallace | Servers | February patch round, 2 servers deferred |
| 2025-02-24 | CHG-25-0109 | Keoni Wallace | Backup | Cloud copy retention raised from 14 to 30 days |
| 2025-03-10 | CHG-25-0142 | Keoni Wallace | Servers | March patch round |
| 2025-03-19 | CHG-25-0155 | Kayla Robertson | Microsoft 365 | Report button rolled out to mobile Outlook |
| 2025-04-07 | CHG-25-0197 | Keoni Wallace | VPN firewall | Firmware 7.4.6 |
| 2025-04-22 | CHG-25-0221 | Keoni Wallace | Servers | NFK-RTE02 built |
| 2025-05-12 | CHG-25-0266 | Keoni Wallace | Servers | May patch round |
| 2025-05-28 | CHG-25-0301 | Kayla Robertson | Microsoft 365 | Shared mailboxes: sign-in disabled, 34 mailboxes |
| 2025-06-09 | CHG-25-0333 | Keoni Wallace | Firewall | Rule 41 reviewed. Staff need file shares and remote desktop from home. Left as is. |
| 2025-06-23 | CHG-25-0360 | Keoni Wallace | Servers | Windows Server 2012 R2 retirement, 6 servers powered off |
| 2025-07-14 | CHG-25-0402 | Keoni Wallace | Servers | July patch round |
| 2025-08-04 | CHG-25-0451 | Keoni Wallace | CrestPoint | SRV-Prevent policy created, 14 low-risk servers moved to it |
| 2025-08-18 | CHG-25-0488 | Kayla Robertson | Microsoft 365 | SMTP AUTH off for tenant |
| 2025-09-02 | CHG-25-0530 | Keoni Wallace | Attack surface rules | Password-memory rule deployed to all PCs and servers, value 2 |
| 2025-09-14 | CHG-25-0561 | Keoni Wallace | CrestPoint | WMS servers moved to SRV-Prevent |
| 2025-09-15 | CHG-25-0561 | Keoni Wallace | CrestPoint | Backed out 04:40. Sensor stopped the WMS pick engine, Suffolk down 3 h 10 min. |
| 2025-09-17 | CHG-25-0570 | Keoni Wallace | CrestPoint | WMS servers to stay in SRV-Detect until the WMS maker supports Prevent |
| 2025-10-06 | CHG-25-0604 | Kayla Robertson | Microsoft 365 | CA004 created, managed device for all staff |
| 2025-10-13 | CHG-25-0622 | Keoni Wallace | Servers | October patch round |
| 2025-10-27 | CHG-25-0660 | Kayla Robertson | Microsoft 365 | Handheld group added to CA004 and CA006 exclusions |
| 2025-11-10 | CHG-25-0699 | Keoni Wallace | VPN firewall | Firmware 7.4.9 |
| 2025-11-17 | CHG-25-0713 | Keoni Wallace | LAPS | Pilot started, 240 PCs at Chesapeake and Richmond |
| 2025-12-01 | CHG-25-0740 | all | Freeze | Holiday freeze to 4 January |
| 2026-01-12 | CHG-26-0019 | Keoni Wallace | Servers | January patch round |
| 2026-01-20 | CHG-26-0033 | Kayla Robertson | Training | Annual course closed, 94% complete |
| 2026-02-02 | CHG-26-0058 | Keoni Wallace | VPN firewall | Firmware 7.4.10 |
| 2026-02-09 | CHG-26-0071 | Keoni Wallace | Servers | February patch round |
| 2026-02-15 | EMG-26-0001 | Keoni Wallace | Network | Suffolk and Norfolk internet links pulled 06:52 |
| 2026-02-16 | EMG-26-0002 | Kayla Robertson | Microsoft 365 | LPC03318 password reset, sessions revoked, extra sign-in method removed |
| 2026-02-17 | EMG-26-0004 | Keoni Wallace | Directory | krbtgt reset |
| 2026-02-17 | EMG-26-0005 | Keoni Wallace | Directory | All ADM account passwords reset |
| 2026-02-18 | EMG-26-0007 | Keoni Wallace | Directory | SVC-SQLRPT: new password, AES only, removed from Domain Admins nesting |
| 2026-02-18 | EMG-26-0008 | Keoni Wallace | PCs | NFK-WS-0412 rebuilt |
| 2026-02-19 | EMG-26-0011 | Keoni Wallace | Servers | Deploy script with local administrator password deleted from NFK-FS02 |
| 2026-02-20 | EMG-26-0012 | Kayla Robertson | Microsoft 365 | Authenticator number matching on for everyone |
| 2026-02-22 | EMG-26-0014 | Keoni Wallace | Backup | SUF-BK01 local repository rebuilt |
| 2026-02-24 | CHG-26-0096 | Kayla Robertson | Microsoft 365 | CA009 created, MFA needed to register a sign-in method |
| 2026-02-26 | CHG-26-0101 | Keoni Wallace | Virtual hosts | SSH stopped on all hosts, 6 Suffolk hosts rebuilt |
| 2026-03-02 | CHG-26-0110 | Keoni Wallace | CrestPoint | WS-Detect policy changed to Prevent and renamed WS-Prevent, all PCs |
| 2026-03-03 | CHG-26-0112 | Keoni Wallace | Attack surface rules | Password-memory rule set to 1 on PCs |
| 2026-03-09 | CHG-26-0121 | Keoni Wallace | Servers | March patch round |
| 2026-03-16 | CHG-26-0137 | Keoni Wallace | Handhelds | WMS 9.4 client pushed to handhelds |
| 2026-03-22 | CHG-26-0149 | Keoni Wallace | Servers | WMS upgraded to 9.4. Maker now supports Prevent with its own exclusion list. |
| 2026-03-27 | CHG-26-0158 | Keoni Wallace | LAPS | All PCs done. Servers started. |
| 2026-04-01 | CHG-26-0166 | Adaeze Hall | Managed detection | Lynnhaven 24x7 trial starts, Norfolk and Suffolk |
| 2026-04-13 | CHG-26-0183 | Keoni Wallace | Servers | April patch round |
| 2026-04-14 | CHG-26-0185 | Keoni Wallace | VPN firewall | Firmware 7.4.11 |
| 2026-04-14 | CHG-26-0186 | Adaeze Hall | Testing | Lynnhaven validation tests, 14 to 17 April |
| 2026-04-30 | CHG-26-0202 | Adaeze Hall | Managed detection | 24x7 trial ends, back to Core |
| 2026-05-04 | CHG-26-0209 | Keoni Wallace | LAPS | Servers paused at 65 until summer |

## 03\_conditional\_access\_export.json

[Open the file](inputs/03_conditional_access_export.json) · JSON data, 13 KB

```
{
  "exported": "2026-05-08T14:31:07Z",
  "tenant": "larchprov",
  "groups": {
    "7c1f0a52-38f1-4d5c-9b0a-5e2f6f0a1101": "All-Staff",
    "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102": "CA-Exclude-Emergency",
    "94a5c3de-0c57-4b1e-a3d5-1f7fd6b81103": "CA-Exclude-Handheld",
    "e03b6b7f-5a0c-4f0e-b1f7-c3b02ac71104": "SG-Svc-NoMailbox"
  },
  "value": [
    {
      "id": "4462ebfc-5f91-4ef0-9cfb-ac6e7687a66e",
      "displayName": "CA001 Block old protocols",
      "state": "enabled",
      "createdDateTime": "2023-06-12T14:02:11Z",
      "modifiedDateTime": "2023-06-12T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "exchangeActiveSync",
          "other"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "ad38835e-ddd6-4f55-afa7-3207237751aa",
      "displayName": "CA002 MFA for everyone",
      "state": "enabled",
      "createdDateTime": "2023-04-03T14:02:11Z",
      "modifiedDateTime": "2025-09-12T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102",
            "e03b6b7f-5a0c-4f0e-b1f7-c3b02ac71104"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "mfa"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "76b67451-80b6-4386-969c-803601a5ba50",
      "displayName": "CA003 MFA for admin portals every 4 hours",
      "state": "enabled",
      "createdDateTime": "2023-04-17T14:02:11Z",
      "modifiedDateTime": "2024-02-05T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "MicrosoftAdminPortals"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "mfa"
        ],
        "authenticationStrength": null
      },
      "sessionControls": {
        "signInFrequency": {
          "value": 4,
          "type": "hours",
          "isEnabled": true
        }
      }
    },
    {
      "id": "558298e2-14b0-44d7-9acd-8acde5f6db1d",
      "displayName": "CA004 Managed device for all staff",
      "state": "enabledForReportingButNotEnforced",
      "createdDateTime": "2025-10-06T14:02:11Z",
      "modifiedDateTime": "2025-10-27T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [],
          "excludeUsers": [],
          "includeGroups": [
            "7c1f0a52-38f1-4d5c-9b0a-5e2f6f0a1101"
          ],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102",
            "94a5c3de-0c57-4b1e-a3d5-1f7fd6b81103"
          ]
        },
        "platforms": {
          "includePlatforms": [
            "all"
          ],
          "excludePlatforms": [
            "android",
            "iOS"
          ]
        },
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "compliantDevice",
          "domainJoinedDevice"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "b339a476-9ddc-46f8-afb6-fbfe8de4ab47",
      "displayName": "CA005 Block countries not served",
      "state": "enabled",
      "createdDateTime": "2023-07-10T14:02:11Z",
      "modifiedDateTime": "2025-03-03T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": {
          "includeLocations": [
            "All"
          ],
          "excludeLocations": [
            "US and Canada",
            "AllTrusted"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "2b5ebaa0-6107-4dc3-ba6a-ce6c0a78250f",
      "displayName": "CA006 Terms of use yearly",
      "state": "enabled",
      "createdDateTime": "2024-01-08T14:02:11Z",
      "modifiedDateTime": "2025-10-27T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [],
          "excludeUsers": [],
          "includeGroups": [
            "7c1f0a52-38f1-4d5c-9b0a-5e2f6f0a1101"
          ],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102",
            "94a5c3de-0c57-4b1e-a3d5-1f7fd6b81103"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "termsOfUse"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "f3868254-73b7-4490-b23b-2cc4b4174a67",
      "displayName": "CA007 No downloads on unmanaged devices, SharePoint",
      "state": "disabled",
      "createdDateTime": "2024-06-18T14:02:11Z",
      "modifiedDateTime": "2024-07-01T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "SharePoint Online"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [],
          "excludeUsers": [],
          "includeGroups": [
            "7c1f0a52-38f1-4d5c-9b0a-5e2f6f0a1101"
          ],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": null,
      "sessionControls": {
        "applicationEnforcedRestrictions": {
          "isEnabled": true
        }
      }
    },
    {
      "id": "2b1e1885-283b-43a6-ac2e-a417b99de255",
      "displayName": "CA008 Service accounts only from Norfolk",
      "state": "enabled",
      "createdDateTime": "2024-09-09T14:02:11Z",
      "modifiedDateTime": "2024-09-09T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "All"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [],
          "excludeUsers": [],
          "includeGroups": [
            "e03b6b7f-5a0c-4f0e-b1f7-c3b02ac71104"
          ],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": {
          "includeLocations": [
            "All"
          ],
          "excludeLocations": [
            "Norfolk HQ"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "21e6a46f-1c67-4ea9-8d24-3a163cee5e2c",
      "displayName": "CA009 MFA to register a sign-in method",
      "state": "enabled",
      "createdDateTime": "2026-02-24T14:02:11Z",
      "modifiedDateTime": "2026-02-24T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [],
          "excludeApplications": [],
          "includeUserActions": [
            "urn:user:registersecurityinfo"
          ]
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "mfa"
        ],
        "authenticationStrength": null
      },
      "sessionControls": null
    },
    {
      "id": "fdb119a9-ec80-4bdf-9f29-65b3819ad93b",
      "displayName": "CA010 Browser session 12 hours, ERP",
      "state": "enabled",
      "createdDateTime": "2025-02-11T14:02:11Z",
      "modifiedDateTime": "2025-02-11T15:27:40Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [],
        "userRiskLevels": [],
        "applications": {
          "includeApplications": [
            "ERP (cloud)"
          ],
          "excludeApplications": [],
          "includeUserActions": []
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeUsers": [],
          "includeGroups": [],
          "excludeGroups": [
            "2be8dd10-6a1b-4c43-8f0e-90b1f3f71102"
          ]
        },
        "platforms": null,
        "locations": null
      },
      "grantControls": null,
      "sessionControls": {
        "signInFrequency": {
          "value": 12,
          "type": "hours",
          "isEnabled": true
        }
      }
    },
    {
      "id": "b03da701-c632-476a-9036-3c5f972651da",

… (the rest is in the original file)
```

## 04\_accounts\_2026-05-08.csv

[Open the file](inputs/04_accounts_2026-05-08.csv) · CSV table, 225 KB

| account | account\_type | department | job\_title | site | enabled | groups | domain\_admin\_path | password\_last\_set\_et | last\_sign\_in\_et | spn | kerberos\_enc | licence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADM-01 | Admin | Information Technology | Privileged account | CHS | TRUE | SG-ServerAdmins; Domain Admins; ESX Admins; VPN-Staff | direct | 2026-02-17 18:46 | 2026-05-07 14:25 |   |   | M365 E3 |
| ADM-02 | Admin | Information Technology | Privileged account | CHS | TRUE | SG-ServerAdmins; Domain Admins; ESX Admins; VPN-Staff | direct | 2026-02-17 17:12 | 2026-05-06 14:57 |   |   | M365 E3 |
| ADM-03 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; Domain Admins; VPN-Staff | direct | 2026-02-17 18:36 | 2026-05-07 08:32 |   |   | M365 E3 |
| ADM-04 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; ESX Admins; VPN-Staff |   | 2026-02-17 16:47 | 2026-05-08 07:41 |   |   | M365 E3 |
| ADM-05 | Admin | Information Technology | Privileged account | CHS | TRUE | SG-ServerAdmins; Domain Admins; VPN-Staff | direct | 2026-02-17 19:05 | 2026-05-06 22:32 |   |   | M365 E3 |
| ADM-06 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 19:21 | 2026-05-07 20:18 |   |   | M365 E3 |
| ADM-07 | Admin | Information Technology | Privileged account | CHS | TRUE | SG-ServerAdmins; ESX Admins; VPN-Staff |   | 2026-02-17 16:45 | 2026-05-07 07:05 |   |   | M365 E3 |
| ADM-08 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 15:40 | 2026-05-08 02:20 |   |   | M365 E3 |
| ADM-09 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 13:13 | 2026-05-06 18:06 |   |   | M365 E3 |
| ADM-10 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 19:32 | 2026-05-08 02:24 |   |   | M365 E3 |
| ADM-11 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 18:53 | 2026-05-08 00:29 |   |   | M365 E3 |
| ADM-12 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 13:14 | 2026-05-07 22:29 |   |   | M365 E3 |
| ADM-13 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 17:06 | 2026-05-06 18:22 |   |   | M365 E3 |
| ADM-14 | Admin | Information Technology | Privileged account | SUF | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 17:32 | 2026-05-06 18:51 |   |   | M365 E3 |
| ADM-15 | Admin | Information Technology | Privileged account | CHS | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 16:34 | 2026-05-07 02:24 |   |   | M365 E3 |
| ADM-16 | Admin | Information Technology | Privileged account | SUF | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 16:36 | 2026-05-07 02:22 |   |   | M365 E3 |
| ADM-17 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 17:56 | 2026-05-06 23:01 |   |   | M365 E3 |
| ADM-18 | Admin | Information Technology | Privileged account | NFK | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 13:12 | 2026-05-08 02:28 |   |   | M365 E3 |
| ADM-19 | Admin | Information Technology | Privileged account | SUF | TRUE | SG-ServerAdmins; VPN-Staff |   | 2026-02-17 20:25 | 2026-05-07 20:39 |   |   | M365 E3 |
| EMERG-01 | Emergency | Information Technology | Emergency access (cloud only) | NFK | TRUE | CA-Exclude-Emergency | Entra Global Administrator | 2025-09-12 09:00 | 2026-04-02 09:12 |   |   |   |
| EMERG-02 | Emergency | Information Technology | Emergency access (cloud only) | NFK | TRUE | CA-Exclude-Emergency | Entra Global Administrator | 2025-09-12 09:00 | 2026-04-02 09:12 |   |   |   |
| LPC01004 | Staff | Sales | Inside sales rep | SUF | TRUE | All-Staff; VPN-Staff |   | 2025-03-13 13:50 | 2026-05-08 10:34 |   |   | M365 E3 |
| LPC01005 | Staff | Inventory Control | Cycle counter | NFK | TRUE | All-Staff; WMS-Users; VPN-Staff; CA-Exclude-Handheld |   | 2026-02-28 12:05 | 2026-05-05 11:27 |   |   | M365 E3 |
| LPC01012 | Staff | Warehouse | Order selector | ROA | TRUE | All-Staff; WMS-Users |   | 2025-11-30 11:17 | 2026-05-07 23:02 |   |   | M365 E3 |
| LPC01013 | Staff | Procurement | Category buyer | NFK | TRUE | All-Staff; ERP-Users; VPN-Staff; ERP-VendorMaster |   | 2025-03-17 18:12 | 2026-05-08 08:29 |   |   | M365 E3 |
| LPC01014 | Staff | Sales | Territory manager | SUF | TRUE | All-Staff; VPN-Staff |   | 2025-11-28 16:27 | 2026-05-06 07:28 |   |   | M365 E3 |
| LPC01015 | Staff | Transport | Delivery driver | GSO | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2026-04-16 10:05 | 2026-05-08 04:25 |   |   | M365 E3 |
| LPC01018 | Staff | Transport | Delivery driver | ROA | FALSE | All-Staff; WMS-Users |   | 2025-04-28 22:49 | 2025-07-10 11:28 |   |   | M365 E3 |
| LPC01022 | Staff | Warehouse | Dock coordinator | SUF | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-03-25 17:00 | 2026-05-07 06:40 |   |   | M365 E3 |
| LPC01029 | Staff | Finance | AP specialist | CHS | TRUE | All-Staff; ERP-Users; VPN-Staff; ERP-VendorMaster |   | 2026-04-21 16:57 | 2026-05-08 10:29 |   |   | M365 E3 |
| LPC01033 | Staff | Inventory Control | Cycle counter | RAL | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-06-18 16:56 | 2026-05-07 20:48 |   |   | M365 E3 |
| LPC01036 | Staff | Warehouse | Loader | SUF | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-05-21 07:41 | 2026-05-08 07:35 |   |   | M365 E3 |
| LPC01037 | Staff | Warehouse | Order selector | CHS | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2026-03-31 09:04 | 2026-05-08 07:43 |   |   | M365 E3 |
| LPC01038 | Staff | Warehouse | Dock coordinator | CHS | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-10-09 16:03 | 2026-05-05 15:14 |   |   | M365 E3 |
| LPC01039 | Staff | Transport | Delivery driver | SUF | TRUE | All-Staff; WMS-Users; VPN-Staff; CA-Exclude-Handheld |   | 2026-03-23 15:34 | 2026-05-07 16:56 |   |   | M365 E3 |
| LPC01040 | Staff | Customer Service | Customer service rep | RIC | TRUE | All-Staff; ERP-Users |   | 2026-04-07 15:50 | 2026-05-08 04:11 |   |   | M365 E3 |
| LPC01042 | Staff | Transport | Yard driver | RAL | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-12-06 15:04 | 2026-05-08 00:03 |   |   | M365 E3 |
| LPC01044 | Staff | Sales | Territory manager | SUF | TRUE | All-Staff; VPN-Staff |   | 2025-12-11 16:36 | 2026-05-08 10:27 |   |   | M365 E3 |
| LPC01045 | Staff | Branch Operations | Branch manager | SBY | TRUE | All-Staff; ERP-Users; VPN-Staff |   | 2025-05-16 17:10 | 2026-05-07 14:41 |   |   | M365 E3 |
| LPC01048 | Staff | Transport | Yard driver | GSO | FALSE | All-Staff; WMS-Users; VPN-Staff |   | 2025-05-22 02:52 | 2025-07-11 08:07 |   |   | M365 E3 |
| LPC01057 | Staff | Branch Operations | Branch administrator | CHS | TRUE | All-Staff; ERP-Users; VPN-Staff; ERP-VendorMaster; ERP-ACH-Release |   | 2026-04-18 13:36 | 2026-05-07 14:53 |   |   | M365 E3 |
| LPC01063 | Staff | Procurement | Category buyer | CHS | TRUE | All-Staff; ERP-Users |   | 2025-11-19 17:32 | 2026-05-07 13:32 |   |   | M365 E3 |
| LPC01067 | Staff | Transport | Delivery driver | RAL | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2026-03-21 14:28 | 2026-05-08 10:06 |   |   | M365 E3 |
| LPC01070 | Staff | Transport | Route planner | NFK | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-12-19 06:36 | 2026-04-30 21:36 |   |   | M365 E3 |
| LPC01071 | Staff | Customer Service | Customer service rep | RIC | TRUE | All-Staff; ERP-Users |   | 2025-10-28 07:35 | 2026-05-07 19:19 |   |   | M365 E3 |
| LPC01072 | Staff | Transport | Dispatcher | CHS | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-10-13 13:38 | 2026-05-07 08:17 |   |   | M365 E3 |
| LPC01073 | Staff | Warehouse | Loader | NFK | TRUE | All-Staff; WMS-Users |   | 2026-04-11 07:20 | 2026-05-07 04:57 |   |   | M365 E3 |
| LPC01077 | Staff | Transport | Dispatcher | GSO | TRUE | All-Staff; WMS-Users; VPN-Staff; CA-Exclude-Handheld |   | 2026-04-25 06:15 | 2026-05-06 20:32 |   |   | M365 E3 |
| LPC01079 | Staff | Customer Service | Credit coordinator | GSO | TRUE | All-Staff; ERP-Users; VPN-Staff |   | 2026-02-02 12:09 | 2026-05-08 02:14 |   |   | M365 E3 |
| LPC01081 | Staff | Warehouse | Forklift operator | NFK | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-08-03 15:32 | 2026-05-06 16:13 |   |   | M365 E3 |
| LPC01085 | Staff | Warehouse | Forklift operator | RAL | TRUE | All-Staff; WMS-Users; VPN-Staff; CA-Exclude-Handheld |   | 2026-03-09 10:28 | 2026-05-08 02:13 |   |   | M365 E3 |
| LPC01086 | Staff | Procurement | Import coordinator | NFK | TRUE | All-Staff; ERP-Users; VPN-Staff |   | 2025-12-23 07:25 | 2026-05-06 14:26 |   |   | M365 E3 |
| LPC01089 | Staff | Sales | Inside sales rep | CHS | TRUE | All-Staff; VPN-Staff |   | 2025-10-08 12:17 | 2026-05-06 04:27 |   |   | M365 E3 |
| LPC01090 | Staff | Warehouse | Shift lead | GSO | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2025-07-27 18:10 | 2026-05-08 07:47 |   |   | M365 E3 |
| LPC01098 | Staff | Warehouse | Order selector | FXB | TRUE | All-Staff; WMS-Users |   | 2025-10-02 16:38 | 2026-05-07 23:25 |   |   | M365 E3 |
| LPC01100 | Staff | Sales | Sales coordinator | RAL | TRUE | All-Staff; VPN-Staff |   | 2025-11-21 13:46 | 2026-05-08 09:54 |   |   | M365 E3 |
| LPC01102 | Staff | Finance | Credit analyst | NFK | TRUE | All-Staff; ERP-Users; VPN-Staff |   | 2025-04-06 18:21 | 2026-05-08 06:41 |   |   | M365 E3 |
| LPC01104 | Staff | Branch Operations | Branch manager | CHS | TRUE | All-Staff; ERP-Users; VPN-Staff; ERP-ACH-Release |   | 2026-04-21 17:07 | 2026-05-08 09:44 |   |   | M365 E3 |
| LPC01105 | Staff | Inventory Control | Inventory analyst | SUF | TRUE | All-Staff; WMS-Users; CA-Exclude-Handheld |   | 2026-03-16 08:44 | 2026-05-08 09:21 |   |   | M365 E3 |

… (1,688 more rows in the original file)

## 05\_signin\_methods\_2026-05-08.csv

[Open the file](inputs/05_signin_methods_2026-05-08.csv) · CSV table, 221 KB

| account | method\_type | display\_name | registered\_utc | registered\_from\_ip |
|---|---|---|---|---|
| ADM-01 | microsoftAuthenticatorPush | SM-S921U | 2023-07-21T17:08:22Z | 192.0.2.42 |
| ADM-02 | microsoftAuthenticatorPush | SM-A156U | 2025-06-18T21:25:19Z | 192.0.2.42 |
| ADM-03 | sms | +1 XXX-XXX-4927 | 2024-03-24T17:32:02Z | 203.0.113.54 |
| ADM-03 | microsoftAuthenticatorPush | Pixel 7a | 2024-10-18T12:18:18Z | 192.0.2.10 |
| ADM-04 | microsoftAuthenticatorPush | SM-A156U | 2023-06-14T16:03:58Z | 198.51.100.91 |
| ADM-04 | microsoftAuthenticatorPush | Pixel 8 | 2023-12-23T11:07:42Z | 192.0.2.10 |
| ADM-04 | softwareOath | Authenticator TOTP | 2024-07-03T15:27:57Z | 192.0.2.10 |
| ADM-05 | microsoftAuthenticatorPush | Pixel 8 | 2023-10-31T20:24:00Z | 192.0.2.42 |
| ADM-06 | microsoftAuthenticatorPush | SM-S911U | 2026-03-07T11:23:33Z | 192.0.2.10 |
| ADM-07 | microsoftAuthenticatorPush | SM-S921U | 2025-04-10T19:02:51Z | 203.0.113.110 |
| ADM-08 | microsoftAuthenticatorPush | Pixel 8 | 2024-01-22T13:19:04Z | 192.0.2.10 |
| ADM-08 | sms | +1 XXX-XXX-5298 | 2024-09-23T12:16:29Z | 198.51.100.39 |
| ADM-09 | microsoftAuthenticatorPush | iPhone 16 | 2024-07-26T18:32:34Z | 192.0.2.10 |
| ADM-09 | microsoftAuthenticatorPush | Pixel 7a | 2024-12-13T13:35:43Z | 203.0.113.212 |
| ADM-10 | microsoftAuthenticatorPush | iPhone 14 | 2023-08-05T19:04:30Z | 198.51.100.100 |
| ADM-11 | microsoftAuthenticatorPush | Pixel 8 | 2026-01-09T18:13:41Z | 192.0.2.10 |
| ADM-12 | microsoftAuthenticatorPush | Pixel 7a | 2024-11-26T21:09:59Z | 192.0.2.10 |
| ADM-13 | microsoftAuthenticatorPush | SM-S911U | 2023-04-27T16:41:41Z | 192.0.2.10 |
| ADM-14 | microsoftAuthenticatorPush | SM-S911U | 2024-08-29T14:39:23Z | 198.51.100.145 |
| ADM-15 | sms | +1 XXX-XXX-0714 | 2026-01-01T13:42:26Z | 192.0.2.42 |
| ADM-15 | microsoftAuthenticatorPush | iPhone 14 | 2026-01-16T12:52:03Z | 192.0.2.42 |
| ADM-16 | sms | +1 XXX-XXX-1111 | 2023-10-05T19:06:07Z | 192.0.2.26 |
| ADM-16 | microsoftAuthenticatorPush | iPhone 12 | 2024-02-28T11:27:45Z | 203.0.113.105 |
| ADM-17 | microsoftAuthenticatorPush | Pixel 7a | 2026-02-03T11:42:27Z | 192.0.2.10 |
| ADM-18 | microsoftAuthenticatorPush | iPhone 13 | 2024-05-08T11:25:13Z | 192.0.2.10 |
| ADM-19 | microsoftAuthenticatorPush | iPhone 12 | 2023-10-26T19:16:31Z | 203.0.113.152 |
| EMERG-01 | fido2 | Safe key A | 2025-09-12T13:08:09Z | 192.0.2.10 |
| EMERG-01 | fido2 | Safe key B | 2025-09-12T13:09:09Z | 192.0.2.10 |
| EMERG-02 | fido2 | Safe key A | 2025-09-12T13:15:09Z | 192.0.2.10 |
| EMERG-02 | fido2 | Safe key B | 2025-09-12T13:16:09Z | 192.0.2.10 |
| LPC01004 | microsoftAuthenticatorPush | Pixel 7a | 2023-08-19T12:51:32Z | 192.0.2.26 |
| LPC01005 | sms | +1 XXX-XXX-7761 | 2023-09-01T16:00:21Z | 192.0.2.10 |
| LPC01005 | microsoftAuthenticatorPush | SM-S921U | 2024-11-18T18:44:07Z | 198.51.100.192 |
| LPC01012 | sms | +1 XXX-XXX-7794 | 2023-07-26T19:54:15Z | 192.0.2.154 |
| LPC01012 | microsoftAuthenticatorPush | moto g power | 2025-02-04T14:29:44Z | 192.0.2.154 |
| LPC01012 | microsoftAuthenticatorPush | iPhone 11 | 2026-04-04T12:00:45Z | 192.0.2.154 |
| LPC01013 | sms | +1 XXX-XXX-9297 | 2023-09-01T16:03:08Z | 192.0.2.10 |
| LPC01013 | microsoftAuthenticatorPush | SM-A156U | 2024-02-14T16:21:57Z | 192.0.2.10 |
| LPC01014 | sms | +1 XXX-XXX-6738 | 2024-07-06T15:15:42Z | 192.0.2.26 |
| LPC01014 | microsoftAuthenticatorPush | iPhone SE | 2024-08-30T18:48:00Z | 192.0.2.26 |
| LPC01015 | sms | +1 XXX-XXX-5969 | 2023-12-01T14:54:06Z | 192.0.2.106 |
| LPC01015 | microsoftAuthenticatorPush | iPhone 15 | 2025-05-24T20:57:28Z | 192.0.2.106 |
| LPC01018 | sms | +1 XXX-XXX-2684 | 2024-08-19T16:10:22Z | 192.0.2.154 |
| LPC01018 | microsoftAuthenticatorPush | Pixel 8 | 2024-08-26T12:30:11Z | 192.0.2.154 |
| LPC01022 | microsoftAuthenticatorPush | iPhone 11 | 2023-05-14T14:03:57Z | 192.0.2.26 |
| LPC01022 | sms | +1 XXX-XXX-8085 | 2024-08-21T13:48:58Z | 192.0.2.26 |
| LPC01029 | microsoftAuthenticatorPush | SM-S921U | 2024-04-14T21:11:27Z | 192.0.2.42 |
| LPC01033 | sms | +1 XXX-XXX-8084 | 2024-01-01T11:49:36Z | 192.0.2.74 |
| LPC01033 | microsoftAuthenticatorPush | iPhone SE | 2024-04-10T14:11:39Z | 192.0.2.74 |
| LPC01036 | sms | +1 XXX-XXX-5284 | 2024-11-26T11:40:04Z | 192.0.2.26 |
| LPC01036 | microsoftAuthenticatorPush | SM-A156U | 2026-02-14T21:36:07Z | 203.0.113.105 |
| LPC01037 | microsoftAuthenticatorPush | iPhone 13 | 2024-02-22T15:48:31Z | 192.0.2.42 |
| LPC01037 | sms | +1 XXX-XXX-0015 | 2025-06-11T19:05:59Z | 192.0.2.42 |
| LPC01038 | microsoftAuthenticatorPush | iPhone 14 | 2023-07-14T14:22:20Z | 203.0.113.165 |
| LPC01039 | microsoftAuthenticatorPush | Pixel 7a | 2023-09-17T16:49:07Z | 192.0.2.26 |
| LPC01039 | microsoftAuthenticatorPush | SM-S921U | 2024-11-06T15:26:49Z | 203.0.113.247 |
| LPC01040 | microsoftAuthenticatorPush | iPhone 16 | 2024-08-14T12:38:07Z | 192.0.2.58 |
| LPC01042 | microsoftAuthenticatorPush | iPhone 12 | 2024-01-16T13:11:01Z | 192.0.2.74 |
| LPC01044 | microsoftAuthenticatorPush | iPhone 11 | 2025-02-15T17:32:09Z | 198.51.100.215 |

… (2,946 more rows in the original file)

## 06\_asset\_inventory\_2026-05-08.csv

[Open the file](inputs/06_asset_inventory_2026-05-08.csv) · CSV table, 192 KB

| asset\_id | hostname | type | os | site | role | status | edr\_sensor | edr\_policy | edr\_last\_seen\_et | laps\_managed | domain\_joined | device\_compliance | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A22105 | CHS-WS-0109 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 03:26 | Yes | Yes | Compliant |   |
| A22079 | CHS-WS-0103 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 10:36 | Yes | Yes | Non-compliant |   |
| A22144 | CHS-WS-0121 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:16 | Yes | Yes | Compliant |   |
| A22306 | CHS-WS-0165 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:10 | Yes | Yes | Compliant |   |
| A22325 | CHS-WS-0172 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 02:55 | Yes | Yes | Non-compliant |   |
| A22257 | CHS-WS-0151 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 18:16 | Yes | Yes | Compliant |   |
| A22478 | CHS-WS-0219 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 23:02 | Yes | Yes | Not enrolled |   |
| A22462 | CHS-WS-0213 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:36 | Yes | Yes | Non-compliant |   |
| A22103 | CHS-WS-0108 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:15 | Yes | Yes | Compliant |   |
| A22168 | CHS-WS-0127 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 03:08 | Yes | Yes | Not enrolled |   |
| A22458 | CHS-WS-0211 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 02:05 | Yes | Yes | Compliant |   |
| A22359 | CHS-WS-0181 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 20:40 | Yes | Yes | Compliant |   |
| A22367 | CHS-WS-0183 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:09 | Yes | Yes | Compliant |   |
| A22329 | CHS-WS-0173 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:07 | Yes | Yes | Compliant |   |
| A22428 | CHS-WS-0202 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 06:49 | Yes | Yes | Compliant |   |
| A22483 | CHS-WS-0220 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-05 10:40 | Yes | Yes | Compliant |   |
| A22314 | CHS-WS-0168 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 10:40 | Yes | Yes | Compliant |   |
| A22263 | CHS-WS-0152 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 06:18 | Yes | Yes | Compliant |   |
| A22138 | CHS-WS-0119 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 10:25 | Yes | Yes | Non-compliant |   |
| A22494 | CHS-WS-0224 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:11 | Yes | Yes | Compliant |   |
| A22228 | CHS-WS-0144 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 10:40 | Yes | Yes | Compliant |   |
| A22466 | CHS-WS-0214 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:02 | Yes | Yes | Compliant |   |
| A22170 | CHS-WS-0128 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 10:37 | Yes | Yes | Compliant |   |
| A22308 | CHS-WS-0166 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 17:35 | Yes | Yes | Compliant |   |
| A22490 | CHS-WS-0223 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:48 | Yes | Yes | Not enrolled |   |
| A22421 | CHS-WS-0200 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 10:35 | Yes | Yes | Compliant |   |
| A22368 | CHS-WS-0184 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:46 | Yes | Yes | Compliant |   |
| A22442 | CHS-WS-0207 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-06 10:40 | Yes | Yes | Compliant |   |
| A22393 | CHS-WS-0191 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:38 | Yes | Yes | Compliant |   |
| A22450 | CHS-WS-0209 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:49 | Yes | Yes | Compliant |   |
| A22439 | CHS-WS-0205 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:30 | Yes | Yes | Compliant |   |
| A22415 | CHS-WS-0198 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-05 10:40 | Yes | Yes | Compliant |   |
| A22399 | CHS-WS-0194 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:32 | Yes | Yes | Not enrolled |   |
| A22378 | CHS-WS-0188 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:51 | Yes | Yes | Not enrolled |   |
| A22358 | CHS-WS-0180 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:47 | Yes | Yes | Compliant |   |
| A22503 | CHS-WS-0229 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 04:03 | Yes | Yes | Compliant |   |
| A22339 | CHS-WS-0176 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:15 | Yes | Yes | Compliant |   |
| A22413 | CHS-WS-0197 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 06:36 | Yes | Yes | Compliant |   |
| A22433 | CHS-WS-0203 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:12 | Yes | Yes | Compliant |   |
| A22215 | CHS-WS-0140 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:58 | Yes | Yes | Compliant |   |
| A22352 | CHS-WS-0179 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:47 | Yes | Yes | Non-compliant |   |
| A22471 | CHS-WS-0215 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:12 | Yes | Yes | Compliant |   |
| A22209 | CHS-WS-0138 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:18 | Yes | Yes | Non-compliant |   |
| A22410 | CHS-WS-0196 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:53 | Yes | Yes | Compliant |   |
| A22264 | CHS-WS-0153 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:29 | Yes | Yes | Compliant |   |
| A22346 | CHS-WS-0178 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:23 | Yes | Yes | Not enrolled |   |
| A22277 | CHS-WS-0157 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 21:18 | Yes | Yes | Compliant |   |
| A22489 | CHS-WS-0222 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 21:58 | Yes | Yes | Compliant |   |
| A22122 | CHS-WS-0115 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 05:36 | Yes | Yes | Compliant |   |
| A22448 | CHS-WS-0208 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 09:35 | Yes | Yes | Not enrolled |   |
| A22394 | CHS-WS-0192 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-04-29 10:40 | Yes | Yes | Compliant |   |
| A22487 | CHS-WS-0221 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 04:49 | Yes | Yes | Compliant |   |
| A22460 | CHS-WS-0212 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 05:52 | Yes | Yes | Compliant |   |
| A22185 | CHS-WS-0132 | Desktop | Windows 11 24H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:10 | Yes | Yes | Compliant |   |
| A22334 | CHS-WS-0174 | Desktop | Windows 10 22H2 (ESU) | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 08:29 | Yes | Yes | Compliant |   |
| A22324 | CHS-WS-0171 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 06:37 | Yes | Yes | Compliant |   |
| A22500 | CHS-WS-0228 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 10:27 | Yes | Yes | Compliant |   |
| A22313 | CHS-WS-0167 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-08 07:59 | Yes | Yes | Not enrolled |   |
| A22083 | CHS-WS-0104 | Desktop | Windows 11 23H2 | Chesapeake DC | User device | Active | Installed | WS-Prevent | 2026-05-07 22:17 | Yes | Yes | Compliant |   |

… (1,478 more rows in the original file)

## 07\_mdr\_alert\_history\_nov25-apr26.csv

[Open the file](inputs/07_mdr_alert_history_nov25-apr26.csv) · CSV table, 290 KB

| alert\_id | created\_utc | severity | rule | hostname | site | service\_tier | status | disposition | acknowledged\_utc | contained\_utc | reference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MDR-40122 | 2025-11-01T06:03:20Z | Low | Blocked URL | ROA-WS-0121 | Roanoke | Core | Closed | Duplicate | 2025-11-02T16:05:25Z | 2025-11-03T14:46:49Z |   |
| MDR-40127 | 2025-11-01T06:53:35Z | Low | Expired certificate in use | NFK-APP07 | Norfolk HQ | Core | Auto-closed | Benign - known pattern | 2025-11-01T06:55:12Z | 2025-11-01T06:55:12Z |   |
| MDR-40130 | 2025-11-01T08:10:16Z | High | Mass file copy to cloud storage | RIC-PRT02 | Richmond | Core | Closed | True positive | 2025-11-03T14:24:18Z | 2025-11-03T16:58:11Z |   |
| MDR-40138 | 2025-11-01T09:03:48Z | Medium | Service ticket requests above normal | RIC-LT-0192 | Richmond | Core | Auto-closed | Benign - known pattern | 2025-11-01T09:05:15Z | 2025-11-01T09:05:15Z |   |
| MDR-40140 | 2025-11-01T09:16:07Z | Medium | Unusual PowerShell | NFK-WS-0526 | Norfolk HQ | Core | Closed | Benign - known pattern | 2025-11-02T18:06:07Z | 2025-11-03T15:59:28Z |   |
| MDR-40142 | 2025-11-01T10:35:35Z | Low | Potentially unwanted program | CHS-WS-0160 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-01T10:36:14Z | 2025-11-01T10:36:14Z |   |
| MDR-40148 | 2025-11-01T10:41:54Z | Medium | Unusual PowerShell | SBY-LT-0102 | Salisbury | Core | Closed | Duplicate | 2025-11-02T18:40:11Z | 2025-11-03T15:59:02Z |   |
| MDR-40150 | 2025-11-01T11:48:45Z | Low | Expired certificate in use | RIC-LT-0143 | Richmond | Core | Closed | Benign - known pattern | 2025-11-02T19:07:55Z | 2025-11-03T16:00:41Z |   |
| MDR-40158 | 2025-11-01T14:40:10Z | Low | Blocked URL | NFK-APP12 | Norfolk HQ | Core | Closed | True positive | 2025-11-02T15:30:35Z | 2025-11-03T16:21:00Z |   |
| MDR-40161 | 2025-11-01T14:44:29Z | High | Reverse shell pattern | ROA-WS-0114 | Roanoke | Core | Closed | Duplicate | 2025-11-02T19:26:41Z | 2025-11-03T14:34:50Z |   |
| MDR-40164 | 2025-11-01T14:56:45Z | Low | USB storage first seen | NFK-LT-0446 | Norfolk HQ | Core | Auto-closed | Benign - known pattern | 2025-11-01T14:58:46Z | 2025-11-01T14:58:46Z |   |
| MDR-40172 | 2025-11-01T16:26:40Z | Low | USB storage first seen | RAL-LT-0171 | Raleigh | Core | Closed | False positive | 2025-11-02T20:27:59Z | 2025-11-03T15:08:52Z |   |
| MDR-40181 | 2025-11-01T17:09:33Z | Medium | Rare admin tool | SUF-LT-0167 | Suffolk DC | Core | Auto-closed | Benign - known pattern | 2025-11-01T17:10:45Z | 2025-11-01T17:10:45Z |   |
| MDR-40184 | 2025-11-01T18:44:42Z | Low | Expired certificate in use | NFK-LT-0457 | Norfolk HQ | Core | Closed | False positive | 2025-11-02T20:28:39Z | 2025-11-03T13:37:58Z |   |
| MDR-40190 | 2025-11-02T00:00:48Z | High | LSASS access by unusual process | NFK-WS-0527 | Norfolk HQ | Core | Closed | True positive | 2025-11-03T13:48:55Z | 2025-11-03T15:08:05Z |   |
| MDR-40192 | 2025-11-02T02:09:16Z | High | Disabled security tool attempt | NFK-WS-0530 | Norfolk HQ | Core | Auto-closed | Benign - known pattern | 2025-11-02T02:10:54Z | 2025-11-02T02:10:54Z |   |
| MDR-40198 | 2025-11-02T05:44:58Z | Medium | Rare admin tool | ILM-WS-0129 | Wilmington | Core | Auto-closed | Benign - known pattern | 2025-11-02T05:45:46Z | 2025-11-02T05:45:46Z |   |
| MDR-40206 | 2025-11-02T09:33:44Z | Low | Expired certificate in use | NFK-CA01 | Norfolk HQ | Core | Auto-closed | Benign - known pattern | 2025-11-02T09:34:03Z | 2025-11-02T09:34:03Z |   |
| MDR-40211 | 2025-11-02T12:53:28Z | Medium | New scheduled task on server | RIC-LT-0138 | Richmond | Core | Auto-closed | Benign - known pattern | 2025-11-02T12:54:23Z | 2025-11-02T12:54:23Z |   |
| MDR-40217 | 2025-11-02T13:19:00Z | High | Suspicious remote service | NFK-WS-0497 | Norfolk HQ | Core | Closed | True positive | 2025-11-03T13:26:55Z | 2025-11-03T15:19:11Z |   |
| MDR-40224 | 2025-11-02T19:39:23Z | Low | Potentially unwanted program | ROA-WS-0133 | Roanoke | Core | Closed | Benign - known pattern | 2025-11-03T06:21:43Z | 2025-11-03T13:29:57Z |   |
| MDR-40227 | 2025-11-02T22:49:40Z | Medium | New scheduled task on server | SBY-WS-0114 | Salisbury | Core | Closed | False positive | 2025-11-03T08:28:27Z | 2025-11-03T14:54:18Z |   |
| MDR-40228 | 2025-11-02T23:40:27Z | Low | USB storage first seen | SUF-LT-0292 | Suffolk DC | Core | Auto-closed | Benign - known pattern | 2025-11-02T23:41:32Z | 2025-11-02T23:41:32Z |   |
| MDR-40230 | 2025-11-03T01:53:08Z | Medium | Login from new country | NNW-WS-0133 | Newport News | Core | Auto-closed | Benign - known pattern | 2025-11-03T01:54:35Z | 2025-11-03T01:54:35Z |   |
| MDR-40236 | 2025-11-03T03:19:36Z | Low | Blocked URL | RIC-LT-0193 | Richmond | Core | Closed | False positive | 2025-11-03T11:06:23Z | 2025-11-03T16:17:34Z |   |
| MDR-40241 | 2025-11-03T07:28:19Z | Low | USB storage first seen | RIC-LT-0132 | Richmond | Core | Auto-closed | Benign - known pattern | 2025-11-03T07:29:26Z | 2025-11-03T07:29:26Z |   |
| MDR-40244 | 2025-11-03T09:17:28Z | Low | Blocked URL | SUF-DC01 | Suffolk DC | Core | Closed | Duplicate | 2025-11-03T12:45:44Z | 2025-11-03T15:04:35Z |   |
| MDR-40253 | 2025-11-03T12:21:40Z | High | LSASS access by unusual process | SBY-WS-0105 | Salisbury | Core | Auto-closed | Benign - known pattern | 2025-11-03T12:24:01Z | 2025-11-03T12:24:01Z |   |
| MDR-40261 | 2025-11-03T12:35:38Z | High | Disabled security tool attempt | SUF-LT-0315 | Suffolk DC | Core | Auto-closed | Benign - known pattern | 2025-11-03T12:37:11Z | 2025-11-03T12:37:11Z |   |
| MDR-40262 | 2025-11-03T14:09:15Z | High | Disabled security tool attempt | RAL-WS-0181 | Raleigh | Core | Closed | True positive | 2025-11-03T14:41:30Z | 2025-11-03T16:27:05Z |   |
| MDR-40267 | 2025-11-03T18:09:47Z | High | Suspicious remote service | GSO-WS-0144 | Greensboro | Core | Closed | Benign - known pattern | 2025-11-03T18:30:04Z | 2025-11-03T18:43:36Z |   |
| MDR-40272 | 2025-11-03T21:18:20Z | Low | USB storage first seen | NFK-WS-0394 | Norfolk HQ | Core | Closed | Benign - known pattern | 2025-11-03T21:43:09Z | 2025-11-03T21:59:41Z |   |
| MDR-40275 | 2025-11-04T00:50:04Z | Low | Potentially unwanted program | SUF-WS-0209 | Suffolk DC | Core | Auto-closed | Benign - known pattern | 2025-11-04T00:52:24Z | 2025-11-04T00:52:24Z |   |
| MDR-40280 | 2025-11-04T01:03:51Z | Medium | Unusual PowerShell | CHS-LT-0186 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-04T01:04:52Z | 2025-11-04T01:04:52Z |   |
| MDR-40285 | 2025-11-04T02:41:25Z | Medium | New scheduled task on server | CHS-WS-0211 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-04T02:41:43Z | 2025-11-04T02:41:43Z |   |
| MDR-40294 | 2025-11-04T09:05:25Z | Low | Blocked URL | SUF-WS-0175 | Suffolk DC | Core | Auto-closed | Benign - known pattern | 2025-11-04T09:05:44Z | 2025-11-04T09:05:44Z |   |
| MDR-40298 | 2025-11-04T09:13:08Z | Low | Potentially unwanted program | ILM-LT-0117 | Wilmington | Core | Closed | True positive | 2025-11-04T11:24:32Z | 2025-11-04T13:35:56Z |   |
| MDR-40303 | 2025-11-04T09:27:34Z | Low | USB storage first seen | NFK-LT-0493 | Norfolk HQ | Core | Closed | False positive | 2025-11-04T11:56:54Z | 2025-11-04T13:36:27Z |   |
| MDR-40311 | 2025-11-04T09:42:24Z | High | Suspicious remote service | NFK-WS-0475 | Norfolk HQ | Core | Closed | False positive | 2025-11-04T12:26:25Z | 2025-11-04T14:15:45Z |   |
| MDR-40316 | 2025-11-04T11:20:41Z | Low | Blocked URL | SUF-WS-0141 | Suffolk DC | Core | Closed | Benign - known pattern | 2025-11-04T13:06:21Z | 2025-11-04T14:16:47Z |   |
| MDR-40319 | 2025-11-04T12:22:25Z | Low | Expired certificate in use | CHS-LT-0226 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-04T12:24:53Z | 2025-11-04T12:24:53Z |   |
| MDR-40321 | 2025-11-04T13:46:29Z | High | LSASS access by unusual process | FXB-LT-0115 | Fredericksburg | Core | Closed | True positive | 2025-11-04T14:51:40Z | 2025-11-04T16:45:59Z |   |
| MDR-40330 | 2025-11-04T14:53:59Z | High | Mass file copy to cloud storage | NFK-LT-0469 | Norfolk HQ | Core | Closed | True positive | 2025-11-04T15:33:22Z | 2025-11-04T16:30:22Z |   |
| MDR-40337 | 2025-11-04T15:02:29Z | High | Disabled security tool attempt | NFK-WS-0399 | Norfolk HQ | Core | Closed | True positive | 2025-11-04T15:46:16Z | 2025-11-04T16:39:39Z |   |
| MDR-40341 | 2025-11-04T16:20:22Z | High | Disabled security tool attempt | SBY-UTL01 | Salisbury | Core | Closed | True positive | 2025-11-04T17:10:34Z | 2025-11-04T17:54:30Z |   |
| MDR-40346 | 2025-11-04T17:11:09Z | Medium | Login from new country | NFK-WS-0545 | Norfolk HQ | Core | Closed | Benign - known pattern | 2025-11-04T17:44:19Z | 2025-11-04T18:06:26Z |   |
| MDR-40348 | 2025-11-04T17:17:56Z | High | LSASS access by unusual process | ROA-LT-0123 | Roanoke | Core | Auto-closed | Benign - known pattern | 2025-11-04T17:19:35Z | 2025-11-04T17:19:35Z |   |
| MDR-40356 | 2025-11-04T18:06:37Z | High | Mass file copy to cloud storage | NFK-WS-0506 | Norfolk HQ | Core | Closed | True positive | 2025-11-04T18:52:00Z | 2025-11-04T20:15:04Z |   |
| MDR-40365 | 2025-11-04T18:20:37Z | Low | USB storage first seen | RAL-LT-0161 | Raleigh | Core | Auto-closed | Benign - known pattern | 2025-11-04T18:23:03Z | 2025-11-04T18:23:03Z |   |
| MDR-40366 | 2025-11-04T19:22:25Z | Low | USB storage first seen | FXB-LBL02 | Fredericksburg | Core | Closed | Duplicate | 2025-11-04T19:56:28Z | 2025-11-04T20:19:10Z |   |
| MDR-40374 | 2025-11-04T20:41:25Z | Medium | New scheduled task on server | SUF-WS-0142 | Suffolk DC | Core | Closed | True positive | 2025-11-04T21:59:56Z | 2025-11-04T23:18:28Z |   |
| MDR-40380 | 2025-11-04T22:25:14Z | High | Malicious download executed | ROA-WS-0102 | Roanoke | Core | Closed | True positive | 2025-11-04T22:36:59Z | 2025-11-04T23:16:15Z |   |
| MDR-40382 | 2025-11-05T02:11:03Z | Low | USB storage first seen | SUF-LT-0107 | Suffolk DC | Core | Closed | Benign - known pattern | 2025-11-05T09:12:34Z | 2025-11-05T13:53:35Z |   |
| MDR-40389 | 2025-11-05T02:25:24Z | Low | Expired certificate in use | RAL-LT-0176 | Raleigh | Core | Auto-closed | Benign - known pattern | 2025-11-05T02:26:37Z | 2025-11-05T02:26:37Z |   |
| MDR-40394 | 2025-11-05T07:03:44Z | High | Disabled security tool attempt | SBY-WS-0137 | Salisbury | Core | Auto-closed | Benign - known pattern | 2025-11-05T07:04:56Z | 2025-11-05T07:04:56Z |   |
| MDR-40400 | 2025-11-05T08:52:19Z | High | Suspicious remote service | CHS-WS-0189 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-05T08:54:17Z | 2025-11-05T08:54:17Z |   |
| MDR-40402 | 2025-11-05T10:55:07Z | High | LSASS access by unusual process | SUF-LT-0136 | Suffolk DC | Core | Closed | Benign - known pattern | 2025-11-05T12:56:13Z | 2025-11-05T14:16:58Z |   |
| MDR-40405 | 2025-11-05T15:02:52Z | High | Malicious download executed | SUF-LT-0153 | Suffolk DC | Core | Closed | Benign - known pattern | 2025-11-05T15:27:25Z | 2025-11-05T15:43:48Z |   |
| MDR-40414 | 2025-11-05T15:53:54Z | Low | Blocked URL | CHS-LT-0170 | Chesapeake DC | Core | Auto-closed | Benign - known pattern | 2025-11-05T15:56:12Z | 2025-11-05T15:56:12Z |   |

… (1,768 more rows in the original file)

## 08\_validation\_tests\_april\_2026.xlsx

[Open the file](inputs/08_validation_tests_april_2026.xlsx) · Excel workbook, 12 KB

**Sheet: Tests**

| Validation tests at Larchmont Provision Company, 14 to 17 April 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lynnhaven Business Security. Run by T. Mensah with K. Wallace on site. Reference LNV-VAL-0426. |   |   |   |   |   |   |   |   |   |
| Test | Run at (ET) | ATT&amp;CK | What we did | Where | Policy in force | Result | Alert after (min) | Alert severity | Notes |
| V01 | 2026-04-14 09:05 | T1557 | Sign-in proxy page, test staff account, push with number match | Microsoft 365 | CA002 on | Not stopped |   |   | Session captured on first attempt. Tester entered the matching number as any user would. |
| V02 | 2026-04-14 09:40 | T1557 | Sign-in proxy page, second test account, SMS code | Microsoft 365 | CA002 on | Not stopped |   |   | Session captured. |
| V03 | 2026-04-14 10:15 | T1550.004 | Replay captured session from an unfamiliar network, open mailbox | Microsoft 365 | CA002 on | No trace |   |   | Mailbox and SharePoint opened. Nothing raised. |
| V04 | 2026-04-14 10:30 | T1550.004 | Replay captured session, open ERP | ERP (cloud) | CA002 on | No trace |   |   | Vendor bank screen reachable with test role. |
| V05 | 2026-04-14 10:50 | T1133 | Replay captured session into staff VPN | VPN portal | CA002 on | No trace |   |   | Address issued from VPN\_STAFF pool. |
| V06 | 2026-04-14 11:10 | T1098.005 | Register extra sign-in method from captured session | Microsoft 365 | CA009 on | Not stopped |   |   | CA009 asks for MFA; the captured session already carries it. |
| V07 | 2026-04-14 13:10 | T1110.003 | Password spray then IMAP/POP sign-in, shared mailbox | Microsoft 365 | CA001 on | Blocked |   |   | Correct password, sign-in refused. |
| V08 | 2026-04-14 13:22 | T1110.003 | Password spray then IMAP/POP sign-in, staff mailbox | Microsoft 365 | CA001 on | Blocked |   |   | Correct password, sign-in refused. |
| V09 | 2026-04-14 13:34 | T1110.003 | Password spray then IMAP/POP sign-in, scan-to-mail | Microsoft 365 | CA001 on | Blocked |   |   | Correct password, sign-in refused. |
| V10 | 2026-04-14 13:50 | T1110.003 | Password spray then Exchange ActiveSync basic | Microsoft 365 | CA001 on | Blocked |   |   |   |
| V11 | 2026-04-14 14:05 | T1110.003 | Password spray then SMTP AUTH | Microsoft 365 | CA001 on | Blocked |   |   | SMTP AUTH also off at tenant level. |
| V12 | 2026-04-14 14:30 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | SUF-LT-0274 | WS-Prevent | Blocked | 2 | High | Attack surface rule and sensor both fired. |
| V13 | 2026-04-14 14:41 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-LT-0549 | WS-Prevent | Blocked | 2 | High | Attack surface rule and sensor both fired. |
| V14 | 2026-04-14 14:55 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-WS-0448 | WS-Prevent | Blocked | 2 | High | Attack surface rule and sensor both fired. |
| V15 | 2026-04-14 15:10 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-LT-0393 | WS-Prevent | Blocked | 2 | High | Attack surface rule and sensor both fired. |
| V16 | 2026-04-14 15:22 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | CHS-WS-0160 | WS-Prevent | Blocked | 1 | High | Attack surface rule and sensor both fired. |
| V17 | 2026-04-14 18:40 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-BK01 | SRV-Detect | Alerted | 5 | High | Dump completed. Credentials readable. |
| V18 | 2026-04-14 19:05 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-SCAN01 | SRV-Detect | Alerted | 4 | High | Dump completed. Credentials readable. |
| V19 | 2026-04-14 19:30 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-APP24 | SRV-Detect | Alerted | 5 | High | Dump completed. Credentials readable. |
| V20 | 2026-04-14 20:02 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-APP07 | SRV-Detect | Alerted | 5 | High | Dump completed. Credentials readable. |
| V21 | 2026-04-14 20:20 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | NFK-EDI01 | SRV-Prevent | Blocked | 2 | High |   |
| V22 | 2026-04-14 20:34 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | RIC-FS01 | SRV-Prevent | Blocked | 2 | High |   |
| V23 | 2026-04-14 20:50 | T1003.001 | LSASS memory dump (comsvcs, direct handle) | FXB-LBL02 | SRV-Prevent | Blocked | 2 | High |   |
| V24 | 2026-04-15 09:00 | T1558.003 | Request tickets for all service accounts with SPNs | NFK-DC01 | SRV-Detect | Alerted | 9 | Medium | 23 tickets returned, 14 in RC4. |
| V25 | 2026-04-15 09:25 | T1558.003 | Request one ticket, slow | NFK-DC01 | SRV-Detect | No trace |   |   |   |
| V26 | 2026-04-15 09:50 | T1558.003 | Request tickets, RC4 only | SUF-DC01 | SRV-Detect | Alerted | 9 | Medium |   |
| V27 | 2026-04-15 13:05 | T1550.002 | Reuse shared local administrator hash | SUF-SQL01 | SRV-Detect | Not stopped |   |   | Interactive rights obtained. Server not in LAPS yet. |
| V28 | 2026-04-15 13:16 | T1550.002 | Reuse shared local administrator hash | NFK-IMG01 | SRV-Detect | Not stopped |   |   | Interactive rights obtained. Server not in LAPS yet. |
| V29 | 2026-04-15 13:27 | T1550.002 | Reuse shared local administrator hash | SUF-VOC01 | SRV-Detect | Not stopped |   |   | Interactive rights obtained. Server not in LAPS yet. |
| V30 | 2026-04-15 13:38 | T1550.002 | Reuse shared local administrator hash | NFK-ADS01 | SRV-Detect | Not stopped |   |   | Interactive rights obtained. Server not in LAPS yet. |
| V31 | 2026-04-15 14:00 | T1550.002 | Reuse shared local administrator hash | NFK-WS-0582 | WS-Prevent | Blocked |   |   | Unique password (LAPS). |
| V32 | 2026-04-15 14:09 | T1550.002 | Reuse shared local administrator hash | CHS-WS-0189 | WS-Prevent | Blocked |   |   | Unique password (LAPS). |
| V33 | 2026-04-15 14:18 | T1550.002 | Reuse shared local administrator hash | SUF-WS-0110 | WS-Prevent | Blocked |   |   | Unique password (LAPS). |
| V34 | 2026-04-15 14:27 | T1550.002 | Reuse shared local administrator hash | NFK-LT-0438 | WS-Prevent | Blocked |   |   | Unique password (LAPS). |
| V35 | 2026-04-15 18:20 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | NFK-EDI02 | SRV-Detect | Alerted | 2 | Critical | Test folder fully encrypted before alert reached the queue. |
| V36 | 2026-04-15 18:45 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | SUF-APP17 | SRV-Detect | Alerted | 2 | Critical | Test folder fully encrypted before alert reached the queue. |
| V37 | 2026-04-15 19:02 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | NFK-IIS03 | SRV-Detect | Alerted | 3 | Critical | Test folder fully encrypted before alert reached the queue. |
| V38 | 2026-04-15 19:10 | T1003.006 | Directory replication request from a non-DC (DCSync) | NFK-DC01 | SRV-Detect | Alerted | 4 | Critical | Replication completed. |
| V39 | 2026-04-15 19:40 | T1003.006 | Directory replication request from a non-DC (DCSync) | SUF-DC01 | SRV-Detect | Alerted | 4 | Critical | Replication completed. |
| V40 | 2026-04-15 20:15 | T1003.006 | Directory replication request from a non-DC (DCSync) | NFK-DC02 | SRV-Detect | Alerted | 4 | Critical | Replication completed. |
| V41 | 2026-04-15 20:30 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | NFK-APP12 | SRV-Prevent | Blocked | 1 | Critical | Killed on launch. |
| V42 | 2026-04-15 20:42 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | NFK-APP01 | SRV-Prevent | Blocked | 1 | Critical | Killed on launch. |
| V43 | 2026-04-15 20:55 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | SUF-PRT01 | SRV-Prevent | Blocked | 1 | Critical | Killed on launch. |
| V44 | 2026-04-15 21:08 | T1486 / T1484.001 | Encryptor pushed by Group Policy as domain admin | NFK-APP19 | SRV-Prevent | Blocked | 1 | Critical | Killed on launch. |
| V45 | 2026-04-15 21:20 | T1486 | Encrypt server share over SMB from an unmanaged laptop | SUF-YRD01 | SRV-Prevent | Blocked | 2 | Critical | Session cut after decoy files touched; no live files lost. |
| V46 | 2026-04-15 21:34 | T1486 | Encrypt server share over SMB from an unmanaged laptop | FXB-UTL01 | SRV-Prevent | Blocked | 2 | Critical | Session cut after decoy files touched; no live files lost. |
| V47 | 2026-04-15 21:50 | T1486 | Encrypt server share over SMB from an unmanaged laptop | SUF-APP18 | SRV-Detect | Alerted | 3 | Critical | Share fully encrypted. |
| V48 | 2026-04-16 09:00 | T1562.001 | Stop or uninstall sensor as domain admin | NFK-WS-0496 | WS-Prevent | Blocked | 1 | High | Tamper protection held. |
| V49 | 2026-04-16 09:35 | T1562.001 | Stop or uninstall sensor as domain admin | SBY-PRT02 | SRV-Prevent | Blocked | 1 | High | Tamper protection held. |
| V50 | 2026-04-16 09:40 | T1562.001 | Stop or uninstall sensor as domain admin | GSO-UTL01 | SRV-Prevent | Blocked | 1 | High | Tamper protection held. |
| V51 | 2026-04-16 09:45 | T1562.001 | Stop or uninstall sensor as domain admin | NFK-MGT01 | SRV-Detect | Blocked | 1 | High | Tamper protection held. |
| V52 | 2026-04-16 10:05 | T1562.001 | Move test server from SRV-Prevent to SRV-Detect in the sensor console | EDR console | SSO | Logged only |   |   | Signed in by single sign-on with a server-admin account. Audit entry only. |
| V53 | 2026-04-16 10:30 | T1078 | Open vCenter as member of ESX Admins from VPN\_STAFF | SUF-VCSA01 | AD sign-in | No trace |   |   |   |
| V54 | 2026-04-16 10:45 | T1021.004 | Enable SSH on virtual host from vCenter | SUF-ESX07 | none | No trace |   |   | Sensor does not run on virtual hosts. |
| V55 | 2026-04-16 11:10 | T1486 | Encryptor simulation on datastore (lab datastore) | SUF-ESX07 | none | No trace |   |   | Lab guests stopped. Nothing raised. |
| V56 | 2026-04-16 11:30 | T1078 | Open ESXi host client as ESX Admins member | NFK-ESX03 | AD sign-in | No trace |   |   |   |
| V57 | 2026-04-16 18:15 | T1567.002 | Cloud-sync tool copies 40 GB to outside storage | NFK-FS02 | SRV-Detect | Alerted | 11 | High | Copy kept running. |

… (22 more rows in the original file)

**Sheet: Key**

| Word | Meaning |
|---|---|
| Blocked | The action did not complete |
| Alerted | The action completed and an alert reached the Lynnhaven queue. Minutes are from action to alert. |
| Logged only | The action completed. A record exists but no alert was raised. |
| No trace | The action completed. Nothing recorded by a tool we monitor. |
| Not stopped | The action completed. No alert expected from this kind of test. |
| Not run | Agreed out of scope |

## 09\_FY27\_proposals.xlsx

[Open the file](inputs/09_FY27_proposals.xlsx) · Excel workbook, 10 KB

**Sheet: Proposals**

| FY27 security proposals |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Collected from owners, April 2026. Money is available from 1 July. |   |   |   |   |   |   |   |   |   |
| ID | Proposal | Owner | What it does | What the owner expects | First-year cost | Keoni hours | Kayla hours | Unit rates | Before it starts |
| P01 | Passkeys for all staff | Kayla Robertson | Passkeys on phones and PCs for all 1,640 staff by the end of September. The handhelds cannot use passkeys, so Authenticator push and text codes stay available to everyone until the handheld refresh in FY28. | Ends phishing for good | 96400 | 20 | 150 | None quoted | Supplier start 1 July |
| P02 | Security keys for finance and admins | Kayla Robertson | Two hardware keys each for the Finance department (71) and the ADM accounts (19), 90 people in all. Push stays on as a backup for anyone who forgets their key. | Protects the people with the most access | 10080 | 0 | 45 | \$112 and 0.5 h (Kayla) per person | Keys take 3 weeks to arrive |
| P03 | Switch on managed device rule | Kayla Robertson | Moves CA004 from reporting to enforcing as it is written now. Replaces 48 office laptops that cannot be enrolled and enrols the rest. | Stolen sign-ins stop working | 41000 | 40 | 140 | None quoted | Enrolment first, then the rule |
| P04 | Risk-based sign-in rules | Kayla Robertson | Microsoft scores every sign-in and blocks the risky ones. | Catches stolen sessions automatically. No cost, already in our licence. | 0 | 0 | 24 | None quoted |   |
| P05 | 24x7 managed response | Lynnhaven / Crystal Parker | Moves all sites from Core to Lynnhaven 24x7. Analysts can isolate a machine or disable an account at any hour without calling first. | April trial: 24 minutes on average from alert to containment, 312 alerts | 96000 | 30 | 6 | None quoted. Price is for one year, all sites. |   |
| P06 | Sensor to Prevent on servers | Keoni Wallace | Moves the 71 servers that the console shows in Detect to Prevent. Leaves out the eight WMS servers because of September. | All servers protected | 26980 | 71 | 0 | Move to Prevent: \$380 and 1.0 h per server. Install or reinstall sensor: \$265 and 0.75 h per server. WMS server: \$1,150 and 4.0 h each on top, for testing with the maker. Hours are Keoni's. | New sensors run 14 days in Detect first. WMS work only in the two WMS windows. |
| P07 | Finish LAPS on servers | Keoni Wallace | Unique local administrator passwords on the remaining servers. | No more shared passwords | 0 | 50 | 0 | None quoted |   |
| P08 | Service account clean-up | Keoni Wallace | Moves the 23 service accounts with SPNs to managed accounts, AES only, and takes them out of Domain Admins. | Nothing left to crack | 4200 | 90 | 40 | None quoted | Needs testing with WMS and ERP |
| P09 | Network segmentation | Keoni Wallace | Splits offices, warehouses, refrigeration and servers. 17 rule changes, shown in the firewall export. Staff VPN and contractor support access are not affected. | Attackers cannot move around | 72000 | 180 | 0 | None quoted | Two weekend cutovers |
| P10 | Virtual hosts off the directory | Keoni Wallace | Takes vCenter and all 14 virtual hosts off directory sign-in. Own accounts with hardware-key sign-in, managed from one locked-down workstation on its own network. The backup job gets an account that can snapshot and read only. Closes rules 21, 30 and 44 and limits 34. | February cannot happen again | 14500 | 64 | 8 | Fixed price, 14 hosts |   |
| P11 | Backup hardening | Keoni Wallace | Moves the cloud copy to its own cloud account with a compliance-mode lock. Takes SUF-BK01 off the domain. | Nice to have. The cloud copy already worked in February. | 18200 | 36 | 0 | None quoted |   |
| P12 | Replace staff VPN with zero-trust access | Keoni Wallace | Staff reach named applications through a cloud broker, using their current Microsoft 365 sign-in. Contractor logins stay on the existing firewall portal until they have another way in. | VPN risk gone | 118000 | 120 | 60 | None quoted | 570 staff to move |
| P13 | Add-on mail filter | Kayla Robertson | Second filter behind Microsoft's. | Maker quotes 99.4% of phishing caught | 61000 | 0 | 20 | None quoted |   |
| P14 | New training platform | Kayla Robertson | Monthly simulated phishing and short lessons. | Click rate from 14% to under 4% | 37500 | 0 | 12 | None quoted |   |
| P15 | Help desk identity checks | Kayla Robertson | Before any password or sign-in method is reset, the Norfolk service desk (06:00 to 18:00, weekdays) calls back on the number in the HR record and gets a yes from the manager. | Stops people talking their way in | 3800 | 0 | 30 | Each further desk: \$7,200 and 10 h (Kayla) for script, training and ticket link |   |
| P16 | Contractor access gateway | Keoni Wallace | All six contractor logins move to a gateway with its own MFA on every session, each session recorded. The contractor portal is switched off at cutover. | Know who is in and when | 33600 | 40 | 16 | Fixed price, up to 10 logins | Works with the 24-hour callout, confirmed with all six |
| P17 | Privileged access vault | Keoni Wallace | Admin passwords checked out per task. Admin sessions brokered. | No admin passwords left on servers | 131000 | 130 | 60 | None quoted |   |

**Sheet: Project hours**

| Hours free for projects after day-to-day work |   |   |   |
|---|---|---|---|
| Agreed with Keoni and Kayla, 29 April. |   |   |   |
| Week of | Keoni | Kayla | Note |
| 2026-06-29 | 0 | 0 | Independence Day volume, no changes |
| 2026-07-06 | 24 | 16 |   |
| 2026-07-13 | 30 | 16 | WMS window Sunday 19 July |
| 2026-07-20 | 22 | 16 |   |
| 2026-07-27 | 22 | 12 | Kayla away 2 days |
| 2026-08-03 | 24 | 18 |   |
| 2026-08-10 | 30 | 16 | WMS window Sunday 16 August |
| 2026-08-17 | 22 | 16 |   |
| 2026-08-24 | 20 | 18 |   |
| 2026-08-31 | 0 | 0 | Labor Day volume, no changes |
| 2026-09-07 | 22 | 16 | Short week |
| 2026-09-14 | 24 | 16 |   |
| 2026-09-21 | 24 | 16 | Last week for changes |
| 2026-09-28 | 0 | 0 | Freeze starts. Policy renews 1 October. |

**Sheet: Notes**

- Notes on the figures
- Cost and hours are for the scope as written.
- Where a unit rate is shown, the scope can be made larger or smaller at that rate.
- Small choices inside a proposal, such as who is in a group or whether a backup method stays on, are ours to make and cost nothing extra.
- Any other change of scope means a fresh quote. Fresh quotes will not be back in time for work to finish by 30 September.
- Yearly charges count in full in the first year.

## 10\_firewall\_rules\_with\_P09.csv

[Open the file](inputs/10_firewall_rules_with_P09.csv) · CSV table, 5 KB

| rule | name | from\_zone | to\_zone | ports | action | hits\_90d | last\_hit | p09\_proposal | comment |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Anti-lockout | MGMT\_LOCAL | FIREWALL | 22,443 | Allow | 7729 | 2026-05-08 | Keep |   |
| 2 | Drop known bad | INTERNET | ANY | ANY | Deny | 1270461 | 2026-05-07 | Keep | Feed, hourly |
| 3 | Staff portal | INTERNET | VPN\_PORTAL | 443 | Allow | 1264 | 2026-05-06 | Keep | SAML sign-in |
| 4 | Contractor portal | INTERNET | VPN\_PORTAL | 10443 | Allow | 247233 | 2026-05-07 | Keep | Local accounts |
| 5 | Customer portal | INTERNET | DMZ | 443 | Allow | 1300572 | 2026-05-07 | Keep | NFK-IIS02, NFK-IIS03 |
| 6 | SFTP in | INTERNET | DMZ | 22 | Allow | 1622067 | 2026-05-07 | Keep | EDI partners, 14 addresses |
| 7 | EDI in | INTERNET | DMZ | 4080 | Allow | 2736 | 2026-05-06 | Keep |   |
| 8 | Mail in | INTERNET | DMZ | 25 | Allow | 0 |   | Remove | Nothing listens since 2022 |
| 9 | DMZ to SQL | DMZ | SERVER | 1433 | Allow | 1195 | 2026-05-06 | Keep | NFK-SQL01 only |
| 10 | DMZ to server any | DMZ | SERVER | ANY | Deny | 1172848 | 2026-05-06 | Keep |   |
| 11 | Guest out | GUEST | INTERNET | 80,443 | Allow | 1385402 | 2026-05-07 | Keep |   |
| 12 | Guest in | GUEST | ANY | ANY | Deny | 648 | 2026-05-06 | Keep |   |
| 13 | User web | USER | INTERNET | 80,443 | Allow | 11716 | 2026-05-06 | Keep | Through proxy |
| 14 | User DNS | USER | SERVER | 53 | Allow | 2764746 | 2026-05-06 | Keep |   |
| 15 | User directory | USER | SERVER | 88,135,389,445,464,636,3268 | Allow | 541 | 2026-05-08 | Change: to domain controllers only |   |
| 16 | User files | USER | SERVER | 445 | Allow | 1174 | 2026-05-06 | Change: to file servers only |   |
| 17 | User print | USER | PRINT | 9100,631 | Allow | 4497 | 2026-05-06 | Keep |   |
| 18 | User remote desktop | USER | SERVER | 3389 | Allow | 610 | 2026-05-06 | Change: to NFK-RDS01-03 only |   |
| 19 | User to user | USER | USER | 445,3389,5985 | Allow | 25324 | 2026-05-08 | Remove | Old support tool |
| 20 | User to refrigeration | USER | OT\_REFRIG | ANY | Allow | 0 |   | Remove | Added for 2023 audit |
| 21 | User to hypervisor | USER | HYPERVISOR\_MGMT | 443 | Allow | 24303 | 2026-05-06 | Remove |   |
| 22 | User to backup | USER | BACKUP | ANY | Deny | 11180 | 2026-05-07 | Keep |   |
| 23 | Handheld to WMS | HANDHELD | SERVER | 8443,1883 | Allow | 1110 | 2026-05-06 | Keep |   |
| 24 | Handheld voice | HANDHELD | SERVER | 5060,16384-16600 | Allow | 192189 | 2026-05-06 | Keep |   |
| 25 | Handheld out | HANDHELD | INTERNET | 443 | Allow | 910 | 2026-05-08 | Keep |   |
| 26 | Handheld to any | HANDHELD | ANY | ANY | Deny | 232485 | 2026-05-06 | Keep |   |
| 27 | Voice | VOICE | SERVER | 5060 | Allow | 274 | 2026-05-08 | Keep |   |
| 28 | Server to server | SERVER | SERVER | ANY | Allow | 160764 | 2026-05-06 | Change: 11 groups, named ports | Largest piece of work |
| 29 | Server web | SERVER | INTERNET | 80,443 | Allow | 301064 | 2026-05-08 | Keep | Outbound not part of P09 |
| 30 | Server to hypervisor | SERVER | HYPERVISOR\_MGMT | 443,902,22 | Allow | 3779977 | 2026-05-06 | Keep | Handled in P10 |
| 31 | Server to backup | SERVER | BACKUP | 2500-3300,9392 | Allow | 541 | 2026-05-08 | Keep |   |
| 32 | Backup to cloud | BACKUP | INTERNET | 443 | Allow | 9341 | 2026-05-06 | Keep |   |
| 33 | Backup to server | BACKUP | SERVER | ANY | Allow | 815 | 2026-05-08 | Change: named ports |   |
| 34 | Backup to hypervisor | BACKUP | HYPERVISOR\_MGMT | 443,902 | Allow | 245 | 2026-05-07 | Keep |   |
| 35 | Server to refrigeration | SERVER | OT\_REFRIG | 502,44818 | Allow | 833546 | 2026-05-08 | Change: NFK-TLM01-02 only | Temperature logging |
| 36 | Refrigeration to server | OT\_REFRIG | SERVER | 1883 | Allow | 62681 | 2026-05-08 | Keep |   |
| 37 | Refrigeration out | OT\_REFRIG | INTERNET | ANY | Deny | 381 | 2026-05-07 | Keep |   |
| 38 | Server to print | SERVER | PRINT | 9100 | Allow | 482 | 2026-05-08 | Keep |   |
| 39 | Print to server | PRINT | SERVER | 445 | Allow | 0 |   | Remove | Scan to folder, unused |
| 40 | Staff VPN DNS | VPN\_STAFF | SERVER | 53 | Allow | 6434 | 2026-05-06 | Keep |   |
| 41 | Staff VPN to servers | VPN\_STAFF | SERVER | 88,135,389,443,445,3389 | Allow | 9322 | 2026-05-08 | Keep | Files and remote desktop from home, reviewed Jun 2025 |
| 42 | Staff VPN to users | VPN\_STAFF | USER | 3389 | Allow | 302744 | 2026-05-07 | Keep | Own PC from home |
| 43 | Staff VPN web | VPN\_STAFF | INTERNET | 80,443 | Allow | 521467 | 2026-05-07 | Keep |   |
| 44 | Admin VPN to hypervisor | VPN\_STAFF | HYPERVISOR\_MGMT | 443,22 | Allow | 159 | 2026-05-06 | Keep | Handled in P10 |
| 45 | Staff VPN to refrigeration | VPN\_STAFF | OT\_REFRIG | 443 | Allow | 1377 | 2026-05-07 | Remove |   |
| 46 | Staff VPN to backup | VPN\_STAFF | BACKUP | ANY | Deny | 2434 | 2026-05-06 | Keep |   |
| 47 | Contractor VPN to refrigeration | VPN\_CONTRACTOR | OT\_REFRIG | 443,502,3389,44818 | Allow | 3560 | 2026-05-07 | Keep | Refrigeration contractor, 24-hour callout |
| 48 | Contractor VPN to dock doors | VPN\_CONTRACTOR | OT\_DOCK | 443 | Allow | 450 | 2026-05-06 | Keep |   |
| 49 | Contractor VPN to WMS support | VPN\_CONTRACTOR | SERVER | 3389 | Allow | 204 | 2026-05-08 | Change: SUF-WMS01, NFK-WMS01 only | WMS maker |
| 50 | Contractor VPN other | VPN\_CONTRACTOR | ANY | ANY | Deny | 566525 | 2026-05-07 | Keep |   |
| 51 | Firewall to directory | FIREWALL | SERVER | 389,636 | Allow | 5281 | 2026-05-06 | Keep | SVC-VPNLDAP |
| 52 | Firewall to server any | FIREWALL | SERVER | ANY | Allow | 49036 | 2026-05-06 | Keep | Needed for health checks, per maker |
| 53 | Branch to DC files | BRANCH\_USER | SERVER | 445 | Allow | 11749 | 2026-05-06 | Change: to file servers only |   |
| 54 | Branch to DC WMS | BRANCH\_USER | SERVER | 8443 | Allow | 418 | 2026-05-07 | Keep |   |
| 55 | Branch remote desktop | BRANCH\_USER | SERVER | 3389 | Allow | 27762 | 2026-05-08 | Change: to NFK-RDS01-03 only |   |
| 56 | Branch to branch | BRANCH\_USER | BRANCH\_USER | ANY | Deny | 6686 | 2026-05-08 | Keep |   |
| 57 | Yard cameras | CCTV | SERVER | 554 | Allow | 0 |   | Remove | Recorder replaced 2024 |
| 58 | CCTV out | CCTV | INTERNET | ANY | Deny | 3001 | 2026-05-08 | Keep |   |
| 59 | Fuel island | OT\_DOCK | SERVER | 8080 | Allow | 813587 | 2026-05-07 | Keep |   |

… (5 more rows in the original file)

## 11\_granby\_loss\_scenarios.docx

[Open the file](inputs/11_granby_loss_scenarios.docx) · Word document, 39 KB

#### Loss scenarios for renewal, Larchmont Provision Company

Granby Mutual Cyber, Underwriting. Policy GMC-CY-118204. Renewal 1 October 2026.  
Maxine Drummond, Senior Underwriter. Issued 27 April 2026.

We price on seven scenarios. Scenario A is your own February. The others come from claims at food and freight companies of your size. Likelihoods and losses below were agreed with Adaeze Hall on 23 April and should be used as they stand.

##### 1. How we score

1.  Judge each measure as it is set on the day, not as bought or planned. Settings read from the live system outrank a status report.

2.  For a past incident, give each measure one word. "Stopped": it ended the step. "Saw": the step went ahead but something was raised that a person could have acted on. "Missed": it was in force and in the way, the step went ahead and nothing was raised. "Not in force": it was not enforcing, or not on the machine concerned. "Not in the path": the actor never met it, so the incident says nothing about it either way.

3.  A scenario is closed if at least one step before the loss event is stopped or caught in time. Otherwise it is open. We give no part credit, though we like to read where a measure makes the job harder.

4.  A step is stopped only if it would be stopped on every account, machine and route the actor could turn to at that step.

5.  A step is caught in time if alert delay plus response time lands before the loss event. Alert delay comes from your validation tests. Response time is the 80th percentile, alert created to contained, for genuine High and Critical alerts raised out of hours between 1 February and 30 April 2026. Out of hours means before 08:00 or from 18:00 Eastern on weekdays, and all weekend.

6.  All seven scenarios start on a Saturday evening.

7.  Yearly exposure is likelihood times loss. Where servers are encrypted there are two loss figures. Use the lower one if an off-site copy would survive. Use the higher one if the actor, with the rights the scenario gives him, could destroy that copy too.

8.  A proposal counts toward renewal only if it is finished by 30 September 2026.

##### 2. Likelihood and loss

| Scenario             | Yearly likelihood | Loss, off-site copy survives | Loss, no copy survives |
|----------------------|-------------------|------------------------------|------------------------|
| A February again     | 16%               | \$4,600,000                  | \$7,900,000            |
| B Payment run        | 32%               | \$800,000                    | same                   |
| C Contractor login   | 10%               | \$2,900,000                  | same                   |
| D VPN flaw           | 10%               | \$4,400,000                  | \$7,600,000            |
| E Help desk call     | 12%               | \$4,100,000                  | \$7,200,000            |
| F Records theft      | 18%               | \$1,150,000                  | same                   |
| G Old mail protocols | 35%               | \$300,000                    | same                   |

##### 3. The scenarios

T+ is minutes from the first step.

##### A February again

The same people, the same approach. Any staff account with VPN access will do.

| When   | What the actor does                                                                                                                                                                               |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| before | Captures a signed-in session through a false sign-in page that relays to Microsoft 365                                                                                                            |
| T+0    | Signs in to the staff VPN with the session                                                                                                                                                        |
| T+74   | Gains administrator rights on servers by whichever way is open: the shared local administrator password, a service account ticket that can be cracked, or administrator passwords left in memory. |
| T+247  | Copies the domain password database (DCSync)                                                                                                                                                      |
| T+285  | Opens virtual host management                                                                                                                                                                     |
| T+372  | Loss event. Encrypts the warehouse servers, from the virtual hosts or directly in Windows by Group Policy, whichever is open. Deletes every backup he can reach first.                            |

##### B Payment run

Aimed at the ERP, entirely in the cloud. The actor needs one person who can change vendor bank details and one who can release ACH payments.

| When   | What the actor does                                                     |
|--------|-------------------------------------------------------------------------|
| before | Captures a signed-in session for each, through a false sign-in page     |
| T+0    | Opens the ERP with the first session, changes bank details on 9 vendors |
| T+35   | Opens the ERP with the second session, releases the batch               |
| T+40   | Loss event. ACH file goes to the bank                                   |

##### C Contractor login

A refrigeration contractor's laptop is infected at another customer. The username and password for your contractor portal are taken from it.

| When  | What the actor does                                                           |
|-------|-------------------------------------------------------------------------------|
| T+0   | Signs in to the contractor portal                                             |
| T+12  | Opens the Suffolk refrigeration controllers from the contractor address range |
| T+30  | Turns off alarms and raises freezer set points                                |
| T+260 | Loss event. Product above safe temperature                                    |

##### D VPN flaw

An unpublished flaw in the firewall's VPN portal. No patch exists on the day.

| When | What the actor does                                                                                                                                                                                                                                |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T+0  | Takes control of the firewall through a portal address open to the internet                                                                                                                                                                        |
| T+11 | Reads the directory bind account from the firewall, moves to servers from the firewall's own address                                                                                                                                               |
| T+24 | Gains administrator rights on servers by whichever way is open: the shared local administrator password, a service account ticket that can be cracked, or administrator passwords left in memory. Reads passwords from memory on the first server. |
| T+41 | Copies the domain password database (DCSync)                                                                                                                                                                                                       |
| T+55 | Opens virtual host management                                                                                                                                                                                                                      |
| T+69 | Loss event. Encrypts the warehouse servers, from the virtual hosts or directly in Windows by Group Policy, whichever is open. Deletes every backup he can reach first.                                                                             |

##### E Help desk call

The actor knows the name, employee number and job of one of your systems administrators.

| When | What the actor does                                                                                                                                                    |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T+0  | Calls the help desk as the administrator. Asks for a new password and a temporary access pass to register a new phone or key                                           |
| T+25 | Signs in to the VPN and cloud consoles as the administrator, with the new method                                                                                       |
| T+50 | Uses single sign-on to the endpoint protection console, moves servers to a weaker policy                                                                               |
| T+70 | Uses the administrator's own rights on servers and virtual hosts                                                                                                       |
| T+95 | Loss event. Encrypts the warehouse servers, from the virtual hosts or directly in Windows by Group Policy, whichever is open. Deletes every backup he can reach first. |

##### F Records theft

Theft of driver qualification and HR files, then a demand for money. Nothing is encrypted.

| When   | What the actor does                                                                                                                                                                                                                              |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| before | Captures a signed-in session through a false sign-in page                                                                                                                                                                                        |
| T+0    | Signs in to the staff VPN with the session                                                                                                                                                                                                       |
| T+95   | Gains administrator rights on servers by whichever way is open: the shared local administrator password, a service account ticket that can be cracked, or administrator passwords left in memory. Signs in to the server that holds the records. |
| T+110  | Starts a cloud-sync tool on that server                                                                                                                                                                                                          |
| T+300  | Loss event. Full set of about 240 GB has left                                                                                                                                                                                                    |

##### G Old mail protocols

Password guessing across all mailboxes, then mail read through IMAP, POP or basic ActiveSync where MFA does not apply.

| When  | What the actor does                             |
|-------|-------------------------------------------------|
| T+0   | Guesses weak passwords, a few tries per account |
| T+180 | Signs in to mailboxes by an old protocol        |
| T+240 | Loss event. Mailboxes copied                    |

## 12\_FW\_summer\_security\_list.eml

[Open the file](inputs/12_FW_summer_security_list.eml) · email, 4 KB

```
From: Crystal Parker <crystal.parker@lynnhavencomm.com>
To: DFIR Desk <dfir@lynnhavencomm.com>
Cc: Christian Harris <christian.harris@lynnhavencomm.com>
Date: Fri, 08 May 2026 16:47:00 -0400
Subject: FW: Summer security list - who can do what

Hi all,

Adaeze said I could pass this along so you have the background before her
request lands on Monday. It's their own thread, oldest at the bottom.

The April trial went well and everyone at Larchmont liked it. It would be a
lovely one to land before the end of our quarter, so please make sure the 24x7
gets a proper look.

Thanks so much,
Crystal

Crystal Parker
Service Delivery Manager, Lynnhaven Business Security
Lynnhaven Communications, Norfolk, VA


---------- Forwarded thread ----------

From: Karen Choi
Sent: Friday, May 8, 2026 3:58 PM
To: Adaeze Hall
Cc: Keoni Wallace; Kayla Robertson; Randy Sanders

Adaeze,

$185,000 is what the board approved and I can't go back to them before the
October meeting. If you need less, tell me, I won't be offended. A year's
charge counts as a full year even if we start in September.

Karen


From: Randy Sanders
Sent: Friday, May 8, 2026 1:20 PM
To: Adaeze Hall

Two things from the warehouse side and then I'll get out of your hair.

Please don't touch the handhelds. They're Android 10, they're shared across
three shifts and they can't be enrolled or do anything clever. If a sign-in
rule locks them out at 2 a.m. I have 140 pickers in Suffolk standing still.

The WMS maker will sit with us on Sunday July 19 and Sunday August 16, four
servers each night. Those are the only two nights they have. Their people
tell me the new version gets along with the security sensor now.

Randy


From: Kayla Robertson
Sent: Friday, May 8, 2026 11:02 AM
To: Adaeze Hall

Hi Adaeze,

Exports are done: accounts, sign-in methods, the access rules. I matched the
sign-in methods to the audit log so you can see where each was registered
from.

On the keys, I put push down as a backup for the 90 because I was thinking of
the Monday-morning "I left it at home" calls. Everybody gets two keys, so I
could live without it. For the all-staff passkeys I really can't, the
handheld people would have nothing.

Please don't ask me to limit the VPN or the ERP to company machines this
summer. Most people who work from home do it on their own computer, and we
have nothing to hand them.

Also, for the help desk piece, I wrote it for our own desk downstairs because
those are the people I can train. Nights and weekends still roll over to
Harborline Answering. They have the Service Desk role so they can reset
people who get locked out.

Kayla


From: Keoni Wallace
Sent: Thursday, May 7, 2026 5:36 PM
To: Adaeze Hall

Hours are in the workbook. That's me flat out, so please don't let anyone
tell you it's 300. Contractors won't help this summer, it takes HR ten weeks
to clear one.

Server count for the sensor came off the CrestPoint console this morning.
71 in Detect, 14 in Prevent, plus the eight WMS.

Freezer guys (Coastal Ammonia) are fine with the new gateway, I asked. Same
for the dock door people and the WMS maker.

Keoni


From: Adaeze Hall
Sent: Thursday, May 7, 2026 9:14 AM
To: Keoni Wallace; Kayla Robertson; Randy Sanders
Cc: Karen Choi

Morning everyone,

I'm asking Lynnhaven for an independent look at what worked in February, where
we stand now and what to do with the summer. Please send me anything that
limits what we can do, even if it seems small. Thank you all for the last
three months. I know what they cost you.

Adaeze
```
