# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Detection\_Tuning\_Standard\_SEC-07\_v1.4.docx

[Open the file](inputs/Detection_Tuning_Standard_SEC-07_v1.4.docx) · Word document, 38 KB

#### Detection Tuning Standard

Valley Share Services, LLC, Fort Kent, Maine  
Document SEC-07, version 1.4, effective March 2, 2026. Owner: Doris Begay

##### 1. When

Once a quarter, over the last full three months of closed alerts. Quarters run from December, March, June and September. The September quarter is September 1 through November 30, 13 weeks. Days are counted in local time.

##### 2. How we count

| Measure            | Meaning                                                                                                                                                                                                |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| True positive      | Alert closed as True Positive, plus any alert raised by an authorized exercise. We close exercise alerts as Benign Positive, but for tuning they count as true positives because the rule did its job. |
| True positive rate | True positives divided by all alerts closed as true, benign or false positive. Undetermined alerts are left out of the rate. They still count toward volume.                                           |
| Alerts per week    | All alerts in the quarter divided by 13.                                                                                                                                                               |
| Triage hours       | Sum of TriageMinutes, divided by 60.                                                                                                                                                                   |

##### 3. Which rules to tune

- Any rule with 20 or more alerts in the quarter and a true positive rate under 10%.

- Any rule that should have caught an incident in the quarter and did not.

Leave the others as they are. A rule with no alerts at all is listed as silent, so Earl can test fire it.

##### 4. What we aim for

- Each tuned rule ends at a true positive rate of 10% or better, or at 2 alerts a week or fewer.

- All rules together: no more than 25 alerts and 6 triage hours a week.

##### 5. Limits on changes

1.  No change may drop a true positive from the quarter. This includes exercise alerts.

2.  These rules always alert and are never narrowed: VSS-ID-005, VSS-EP-004, VSS-NW-004.

3.  An exclusion must match at least two things together, such as an account and the host it runs from. Never exclude on one value alone. Never exclude a whole country.

4.  Exclude only what is Active on the known infrastructure register. Anything else that looks harmless goes on a list for Earl to check and register. It is not excluded until then.

5.  Exclusions read from the KnownInfra watchlist and stop working when the ReviewBy date passes.

6.  Branch egress addresses may have their own threshold. They may not be excluded outright.

7.  A rule can go to hunting only (createIncident set to false, query kept running) if it had no true positives in this quarter or the one before, nothing on the register or in its fields separates good from bad, and another enabled rule covers the same technique.

##### 6. Backtest

Run every change over the whole quarter before it goes live. For narrower rules, use the closed alerts. Where a threshold goes down, the closed alerts cannot show what would be new, so use the hourly counts as well. Report new alerts as expected volume. We do not know how they would have closed.

##### 7. What gets handed over

The rule pack, complete, with changed rules edited in place. Raise the version of each changed rule: second number for a new threshold or exclusion, first number when the logic is rewritten. Add a dated line to the rule history. Unchanged rules stay exactly as they were.

The tuning workbook, with these sheets:

| Sheet        | Content                                                                                                                                                                                                                                         |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Scorecard    | One row per rule: alerts, closures by type, true positive rate, alerts per week, triage hours, decision (tune, leave, protected, hunting only, silent).                                                                                         |
| Changes      | One row per changed rule: old and new version, what it did, what it does now, why, register references used, what we might miss because of it, how to roll back, approval (left blank for Doris).                                               |
| Backtest     | Per rule and in total, before and after: alerts, alerts per week, triage hours, true positives kept. Every incident in the quarter with the rules that would catch it after the change. Threshold options for any rule where a threshold moved. |
| Alert detail | Every alert in the quarter marked keep or drop, with the change that drops it.                                                                                                                                                                  |
| Follow-up    | Items for Earl: things to check and register, rules to test fire, anything else noticed.                                                                                                                                                        |

## alerts\_closed\_2026-09-01\_to\_2026-11-30.csv

[Open the file](inputs/alerts_closed_2026-09-01_to_2026-11-30.csv) · CSV table, 337 KB

| AlertNo | CreatedTimeUTC | Member | RuleId | RuleName | Severity | Account | Host | IPAddress | CustomDetails | Classification | ClassificationReason | Owner | TriageMinutes | ClosedTimeUTC | CaseRef |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24108 | 2026-09-01T07:19:54Z | LL | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | LL-WS-018 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-Service -Name Spooler"} | Benign Positive | Suspicious but expected | iharper | 3 | 2026-09-01T13:09:02Z |   |
| 24109 | 2026-09-01T11:59:06Z | SQ | VSS-ID-002 | Sign-in from outside the United States | Medium | u5023@squapanfcu.org |   | 142.166.78.161 | {"Location": "CA", "City": "Perth-Andover", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-01T12:28:06Z |   |
| 24110 | 2026-09-01T12:35:59Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1046@fishriverfcu.org |   | 142.166.39.151 | {"Location": "CA", "City": "Edmundston", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-01T13:11:59Z |   |
| 24111 | 2026-09-01T12:41:03Z | LL | VSS-ID-004 | Inbox rule created or changed | Medium | u2020@longlakeccu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "Teams missed", "SubjectContains": "", "From": "noreply@email.teams.microsoft.example", "MoveToFolder": "Teams", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | pwells | 4 | 2026-09-01T14:07:03Z |   |
| 24112 | 2026-09-01T12:56:35Z | VB | VSS-NW-003 | Lookup of newly registered domain | Low |   | VB-WS-027 | 10.24.4.27 | {"Domain": "sledshop.example", "DomainAgeDays": 6} | Undetermined |   | ayang | 10 | 2026-09-01T13:54:35Z |   |
| 24113 | 2026-09-01T14:56:31Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-WS-049 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-CimInstance Win32\_LogicalDisk"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-01T16:30:31Z |   |
| 24114 | 2026-09-01T15:20:08Z | LL | VSS-NW-003 | Lookup of newly registered domain | Low |   | LL-WS-024 | 10.22.4.24 | {"Domain": "dealdirectme.example", "DomainAgeDays": 18} | False Positive | Incorrect alert logic | ayang | 5 | 2026-09-01T16:33:08Z |   |
| 24115 | 2026-09-01T15:30:24Z | PL | VSS-NW-003 | Lookup of newly registered domain | Low |   | PL-WS-009 | 10.23.4.9 | {"Domain": "holidaymarketnow.example", "DomainAgeDays": 10} | False Positive | Incorrect alert logic | iharper | 6 | 2026-09-01T16:06:24Z |   |
| 24116 | 2026-09-01T15:59:50Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-WS-010 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-WinEvent -LogName System -MaxEvents 50"} | Benign Positive | Suspicious but expected | iharper | 5 | 2026-09-01T16:29:50Z |   |
| 24118 | 2026-09-01T17:29:45Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1044@fishriverfcu.org |   | 142.166.62.204 | {"Location": "CA", "City": "Saint-Francois-de-Madawaska", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "false", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | pwells | 11 | 2026-09-01T18:37:45Z |   |
| 24119 | 2026-09-01T18:40:25Z | LL | VSS-NW-003 | Lookup of newly registered domain | Low |   | LL-WS-008 | 10.22.4.8 | {"Domain": "holidaypromonow.example", "DomainAgeDays": 26} | False Positive | Incorrect alert logic | ayang | 6 | 2026-09-01T19:35:25Z |   |
| 24120 | 2026-09-01T19:01:29Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-WS-012 |   | {"ParentPath": "C:\\\\Program Files\\\\Dell\\\\CommandUpdate\\\\dcu-cli.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-CimInstance -Namespace root/dcim/sysman"} | Benign Positive | Suspicious but expected | pwells | 9 | 2026-09-01T20:25:29Z |   |
| 24121 | 2026-09-01T19:20:58Z | VB | VSS-ID-004 | Inbox rule created or changed | Medium | u4001@vanburenbordercu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "Vendor", "SubjectContains": "", "From": "orders@countyofficesupply.example", "MoveToFolder": "Orders", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | iharper | 7 | 2026-09-01T20:28:58Z |   |
| 24122 | 2026-09-01T20:12:47Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1012@fishriverfcu.org |   | 142.166.227.99 | {"Location": "CA", "City": "Clair", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | iharper | 3 | 2026-09-01T21:02:47Z |   |
| 24123 | 2026-09-01T20:50:03Z | FR | VSS-ID-005 | Privileged directory role assigned | High | adm-ezhou@fishriverfcu.org |   |   | {"Role": "User Administrator", "Target": "adm-iharper@fishriverfcu.org", "Operation": "Add member to role completed (PIM activation)"} | Benign Positive | Suspicious but expected | ayang | 7 | 2026-09-01T21:58:03Z |   |
| 24124 | 2026-09-01T21:54:16Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1046@fishriverfcu.org |   | 99.240.211.13 | {"Location": "CA", "City": "Saint-Francois-de-Madawaska", "ASN": 812, "ISP": "Rogers Communications", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Microsoft Teams"} | Benign Positive | Suspicious but expected | iharper | 2 | 2026-09-02T12:35:02Z |   |
| 24125 | 2026-09-02T08:22:53Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-WS-014 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Test-Path HKLM:\\\\SOFTWARE\\\\Microsoft\\\\Windows\\\\CurrentVersion\\\\Component"} | Benign Positive | Suspicious but expected | iharper | 3 | 2026-09-02T12:07:36Z |   |
| 24126 | 2026-09-02T11:38:29Z | LL | VSS-NW-003 | Lookup of newly registered domain | Low |   | LL-WS-011 | 10.22.4.11 | {"Domain": "craftfinds.example", "DomainAgeDays": 29} | False Positive | Incorrect alert logic | pwells | 12 | 2026-09-02T13:14:29Z |   |
| 24127 | 2026-09-02T12:17:55Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1010@fishriverfcu.org |   | 142.166.41.173 | {"Location": "CA", "City": "Saint-Francois-de-Madawaska", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-02T12:28:55Z |   |
| 24128 | 2026-09-02T13:20:10Z | LL | VSS-ID-004 | Inbox rule created or changed | Medium | u2013@longlakeccu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "ACH files", "SubjectContains": "ACH file received", "From": "", "MoveToFolder": "ACH", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | ayang | 8 | 2026-09-02T13:41:10Z |   |
| 24130 | 2026-09-02T14:44:14Z | VB | VSS-ID-002 | Sign-in from outside the United States | Medium | u4029@vanburenbordercu.org |   | 207.6.56.206 | {"Location": "CA", "City": "Saint-Leonard", "ASN": 852, "ISP": "TELUS", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 4 | 2026-09-02T15:21:14Z |   |
| 24131 | 2026-09-02T19:00:31Z | VB | VSS-ID-005 | Privileged directory role assigned | High | adm-ezhou@vanburenbordercu.org |   |   | {"Role": "User Administrator", "Target": "adm-ezhou@vanburenbordercu.org", "Operation": "Add member to role completed (PIM activation)"} | Benign Positive | Suspicious but expected | iharper | 9 | 2026-09-02T19:43:31Z |   |
| 24132 | 2026-09-02T19:12:16Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-WS-044 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Test-Path HKLM:\\\\SOFTWARE\\\\Microsoft\\\\Windows\\\\CurrentVersion\\\\Component"} | Benign Positive | Suspicious but expected | iharper | 3 | 2026-09-02T20:32:16Z |   |
| 24133 | 2026-09-02T22:30:30Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2041@longlakeccu.org |   | 142.166.228.202 | {"Location": "CA", "City": "Saint-Basile", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-03T12:47:39Z |   |
| 24134 | 2026-09-02T23:22:09Z | LL | VSS-AP-001 | Core banking access outside hours | Medium | u2024 | LL-WS-036 |   | {"EventTimeUTC": "2026-09-02T23:11:55Z", "Function": "Report printing"} | Benign Positive | Suspicious but expected | iharper | 10 | 2026-09-03T14:18:55Z |   |
| 24135 | 2026-09-03T00:42:41Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2041@longlakeccu.org |   | 184.144.61.217 | {"Location": "CA", "City": "Saint-Basile", "ASN": 577, "ISP": "Bell Canada", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-03T15:56:06Z |   |
| 24136 | 2026-09-03T18:10:24Z | VB | VSS-ID-004 | Inbox rule created or changed | Medium | u4014@vanburenbordercu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "Teams missed", "SubjectContains": "", "From": "noreply@email.teams.microsoft.example", "MoveToFolder": "Teams", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | ayang | 4 | 2026-09-03T19:39:24Z |   |
| 24137 | 2026-09-03T20:11:36Z | LL | VSS-ID-005 | Privileged directory role assigned | High | adm-ezhou@longlakeccu.org |   |   | {"Role": "Global Administrator", "Target": "adm-iharper@longlakeccu.org", "Operation": "Add member to role completed (PIM activation)"} | Benign Positive | Suspicious but expected | ayang | 4 | 2026-09-03T21:12:36Z |   |
| 24138 | 2026-09-03T20:12:04Z | VB | VSS-ID-004 | Inbox rule created or changed | Medium | u4013@vanburenbordercu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "League", "SubjectContains": "", "From": "updates@leagueofcus.example", "MoveToFolder": "League", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | ayang | 7 | 2026-09-03T20:43:04Z |   |
| 24139 | 2026-09-03T21:01:13Z | VB | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | VB-FS01 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-Service -Name Spooler"} | Benign Positive | Suspicious but expected | pwells | 6 | 2026-09-04T14:51:15Z |   |
| 24140 | 2026-09-03T22:23:20Z | LL | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | LL-WS-006 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-HotFix \| Select HotFixID,InstalledOn"} | Benign Positive | Suspicious but expected | ayang | 4 | 2026-09-04T14:01:22Z |   |
| 24141 | 2026-09-03T22:25:44Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2006@longlakeccu.org |   | 207.6.239.175 | {"Location": "CA", "City": "Riviere-Verte", "ASN": 852, "ISP": "TELUS", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-04T13:17:34Z |   |
| 24142 | 2026-09-04T00:18:29Z | PL | VSS-NW-001 | Internal port scan | Medium |   | PL-SCAN01 | 10.23.1.40 | {"DistinctTargets": 1454} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-04T12:34:05Z |   |
| 24143 | 2026-09-04T11:22:16Z | LL | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | LL-WS-032 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-HotFix \| Select HotFixID,InstalledOn"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-04T12:47:16Z |   |
| 24146 | 2026-09-04T15:36:26Z | FR | VSS-ID-004 | Inbox rule created or changed | Medium | u1020@fishriverfcu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "Scanner", "SubjectContains": "", "From": "scanner@", "MoveToFolder": "Scans", "DeleteMessage": "False", "ForwardTo": ""} | Benign Positive | Suspicious but expected | ayang | 7 | 2026-09-04T16:03:26Z |   |
| 24147 | 2026-09-04T15:55:54Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2041@longlakeccu.org |   | 142.166.34.39 | {"Location": "CA", "City": "Edmundston", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Microsoft Teams"} | Benign Positive | Suspicious but expected | iharper | 4 | 2026-09-04T16:50:54Z |   |
| 24148 | 2026-09-04T16:46:28Z | SQ | VSS-ID-004 | Inbox rule created or changed | Medium | u5005@squapanfcu.org |   |   | {"Operation": "New-InboxRule", "RuleName": "fwd home", "SubjectContains": "", "From": "", "MoveToFolder": "", "DeleteMessage": "False", "ForwardTo": "smtp:camphome@northmail.example"} | Benign Positive | Suspicious but expected | ayang | 12 | 2026-09-04T17:21:28Z |   |
| 24149 | 2026-09-04T20:51:05Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2036@longlakeccu.org |   | 142.166.17.128 | {"Location": "CA", "City": "Edmundston", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "false", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | iharper | 9 | 2026-09-04T21:24:05Z |   |
| 24150 | 2026-09-04T21:16:36Z | LL | VSS-EP-003 | Local Administrators group changed | Medium | adm-ezhou | LL-WS-023 |   | {"Group": "Administrators", "MemberAdded": "DeviceAdmins"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-07T15:00:40Z |   |
| 24151 | 2026-09-05T01:48:10Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1033@fishriverfcu.org |   | 99.240.79.234 | {"Location": "CA", "City": "Clair", "ASN": 812, "ISP": "Rogers Communications", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-07T15:51:10Z |   |
| 24152 | 2026-09-05T02:32:17Z | SQ | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | SQ-FS01 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-WinEvent -LogName System -MaxEvents 50"} | Benign Positive | Suspicious but expected | iharper | 4 | 2026-09-07T13:20:38Z |   |
| 24153 | 2026-09-05T17:19:08Z | FR | VSS-EP-001 | Encoded PowerShell command | High | SYSTEM | FR-DC01 |   | {"ParentPath": "C:\\\\Program Files\\\\TamarackRMM\\\\tmkagent.exe", "ParentSignature": "Valid", "ProcessUser": "SYSTEM", "Decoded": "Get-CimInstance Win32\_LogicalDisk"} | Benign Positive | Suspicious but expected | iharper | 5 | 2026-09-07T12:45:05Z |   |
| 24154 | 2026-09-05T17:47:19Z | VB | VSS-ID-002 | Sign-in from outside the United States | Medium | u4012@vanburenbordercu.org |   | 207.6.153.168 | {"Location": "CA", "City": "Saint-Leonard", "ASN": 852, "ISP": "TELUS", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | iharper | 3 | 2026-09-07T12:02:42Z |   |
| 24155 | 2026-09-06T01:42:41Z | FR | VSS-EP-002 | Account logon to many hosts | High | svc-veeam | FR-BKP01 | 10.21.1.30 | {"DistinctHosts": 14, "LogonType": "3", "SourceHost": "FR-BKP01", "SourceIP": "10.21.1.30"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-07T15:49:58Z |   |
| 24156 | 2026-09-06T02:02:53Z | VB | VSS-EP-002 | Account logon to many hosts | High | svc-veeam | VB-BKP01 | 10.24.1.30 | {"DistinctHosts": 9, "LogonType": "3", "SourceHost": "VB-BKP01", "SourceIP": "10.24.1.30"} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-07T15:42:43Z |   |
| 24159 | 2026-09-06T02:28:10Z | LL | VSS-EP-002 | Account logon to many hosts | High | svc-veeam | LL-BKP01 | 10.22.1.30 | {"DistinctHosts": 11, "LogonType": "3", "SourceHost": "LL-BKP01", "SourceIP": "10.22.1.30"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-07T15:25:45Z |   |
| 24160 | 2026-09-06T06:16:16Z | FR | VSS-NW-001 | Internal port scan | Medium |   | FR-SCAN01 | 10.21.1.40 | {"DistinctTargets": 3984} | Benign Positive | Suspicious but expected | ayang | 3 | 2026-09-07T15:16:25Z |   |
| 24161 | 2026-09-06T06:26:29Z | LL | VSS-NW-001 | Internal port scan | Medium |   | LL-SCAN01 | 10.22.1.40 | {"DistinctTargets": 3040} | Benign Positive | Suspicious but expected | pwells | 3 | 2026-09-07T15:39:21Z |   |
| 24162 | 2026-09-06T06:56:45Z | SQ | VSS-NW-001 | Internal port scan | Medium |   | SQ-SCAN01 | 10.25.1.40 | {"DistinctTargets": 3598} | Benign Positive | Suspicious but expected | ayang | 3 | 2026-09-07T12:10:36Z |   |
| 24163 | 2026-09-06T07:24:23Z | FR | VSS-EP-002 | Account logon to many hosts | High | svc-vulnscan | FR-SCAN01 | 10.21.1.40 | {"DistinctHosts": 41, "LogonType": "3", "SourceHost": "FR-SCAN01", "SourceIP": "10.21.1.40"} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-07T13:12:23Z |   |
| 24164 | 2026-09-06T07:27:39Z | LL | VSS-EP-002 | Account logon to many hosts | High | svc-vulnscan | LL-SCAN01 | 10.22.1.40 | {"DistinctHosts": 40, "LogonType": "3", "SourceHost": "LL-SCAN01", "SourceIP": "10.22.1.40"} | Benign Positive | Suspicious but expected | iharper | 9 | 2026-09-07T15:51:26Z |   |
| 24165 | 2026-09-06T08:21:52Z | LL | VSS-NW-002 | Large outbound transfer | Medium |   | LL-BKP01 | 10.22.1.30 | {"DestinationHost": "s3.us-east.bluespruce-storage.example", "SentMB": 80997} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-07T13:43:20Z |   |
| 24166 | 2026-09-06T08:37:54Z | FR | VSS-NW-002 | Large outbound transfer | Medium |   | FR-BKP01 | 10.21.1.30 | {"DestinationHost": "s3.us-east.bluespruce-storage.example", "SentMB": 54560} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-07T15:21:26Z |   |
| 24167 | 2026-09-06T12:34:12Z | VB | VSS-ID-002 | Sign-in from outside the United States | Medium | u4021@vanburenbordercu.org |   | 142.166.103.175 | {"Location": "CA", "City": "Grand Falls", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | iharper | 6 | 2026-09-07T14:45:46Z |   |
| 24168 | 2026-09-06T13:27:46Z | PL | VSS-ID-002 | Sign-in from outside the United States | Medium | u3009@portagelakefcu.org |   | 99.240.140.14 | {"Location": "CA", "City": "Edmundston", "ASN": 812, "ISP": "Rogers Communications", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Office 365 Exchange Online"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-07T12:09:12Z |   |
| 24169 | 2026-09-06T16:28:50Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2038@longlakeccu.org |   | 99.240.120.20 | {"Location": "CA", "City": "Riviere-Verte", "ASN": 812, "ISP": "Rogers Communications", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 4 | 2026-09-07T12:07:22Z |   |
| 24170 | 2026-09-06T21:38:01Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1031@fishriverfcu.org |   | 207.6.107.205 | {"Location": "CA", "City": "Edmundston", "ASN": 852, "ISP": "TELUS", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 5 | 2026-09-07T14:43:10Z |   |
| 24171 | 2026-09-07T00:11:47Z | FR | VSS-ID-002 | Sign-in from outside the United States | Medium | u1022@fishriverfcu.org |   | 142.166.221.82 | {"Location": "CA", "City": "Saint-Francois-de-Madawaska", "ASN": 855, "ISP": "Bell Aliant", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Microsoft Teams"} | Benign Positive | Suspicious but expected | ayang | 2 | 2026-09-07T15:36:00Z |   |
| 24172 | 2026-09-07T00:45:50Z | LL | VSS-ID-002 | Sign-in from outside the United States | Medium | u2031@longlakeccu.org |   | 207.6.223.48 | {"Location": "CA", "City": "Riviere-Verte", "ASN": 852, "ISP": "TELUS", "DeviceCompliant": "true", "MFA": "satisfied", "App": "Outlook Mobile"} | Benign Positive | Suspicious but expected | ayang | 6 | 2026-09-07T14:52:22Z |   |

… (952 more rows and more columns in the original file)

## analytics\_rules\_2026-12-08.yaml

[Open the file](inputs/analytics_rules_2026-12-08.yaml) · YAML, 18 KB

```
# Valley Share Services, LLC
# Analytics rule pack, Microsoft Sentinel, kind Scheduled
# Exported from the repository 2026-12-08 by Earl Zhou
# Same pack goes to all five member workspaces.
# Watchlist "KnownInfra" is in every workspace: the full known infrastructure register, same column names, Ref is the SearchKey.
# The watchlist is refreshed every Friday night. Watchlist values arrive as text.

---
# VSS-ID-001 history
#   1.0.0 2025-03-18 first version
#   1.1.0 2025-09-10 threshold 5 to 10, branch offices were tripping it
id: 4462ebfc-5f91-4ef0-9cfb-ac6e7687a66e
name: VSS-ID-001 Password spray from single IP
description: Failed sign-ins to ten or more accounts from one address inside an hour.
version: 1.1.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CredentialAccess]
relevantTechniques: [T1110.003]
query: |
  let threshold = 10;
  SigninLogs
  | where ResultType in ("50126", "50053", "50055")
  | summarize DistinctAccounts = dcount(UserPrincipalName), FailedAttempts = count(), Accounts = make_set(UserPrincipalName, 50)
      by IPAddress, ASN = AutonomousSystemNumber, Location, HourStart = bin(TimeGenerated, 1h)
  | where DistinctAccounts >= threshold
entityMappings:
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: IPAddress
customDetails:
  DistinctAccounts: DistinctAccounts
  FailedAttempts: FailedAttempts
  ASN: ASN
  Location: Location
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-002 history
#   1.0.0 2025-03-18 first version, called "Foreign sign-in"
#   1.0.1 2026-02-11 renamed. Carrier ASNs put on the register, rule itself not changed
id: ad38835e-ddd6-4f55-afa7-3207237751aa
name: VSS-ID-002 Sign-in from outside the United States
description: Successful sign-in where the address is not in the US.
version: 1.0.1
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [InitialAccess]
relevantTechniques: [T1078.004]
query: |
  SigninLogs
  | where ResultType == "0"
  | where isnotempty(Location) and Location != "US"
  | extend ASN = toint(AutonomousSystemNumber), City = tostring(LocationDetails.city),
      DeviceCompliant = tobool(DeviceDetail.isCompliant), MFA = iff(AuthenticationRequirement == "multiFactorAuthentication", "satisfied", "not required")
  | summarize arg_min(TimeGenerated, *) by UserPrincipalName, IPAddress
  | project TimeGenerated, UserPrincipalName, IPAddress, Location, City, ASN, DeviceCompliant, MFA, App = AppDisplayName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserPrincipalName
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: IPAddress
customDetails:
  Location: Location
  City: City
  ASN: ASN
  DeviceCompliant: DeviceCompliant
  MFA: MFA
  App: App
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-003 history
#   1.0.0 2025-06-02 first version
id: 76b67451-80b6-4386-969c-803601a5ba50
name: VSS-ID-003 Repeated MFA denials
description: Five or more denied or ignored MFA prompts for one user inside an hour.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CredentialAccess]
relevantTechniques: [T1621]
query: |
  SigninLogs
  | where ResultType == "500121"
  | summarize Denials = count(), Addresses = make_set(IPAddress, 10) by UserPrincipalName, bin(TimeGenerated, 1h)
  | where Denials >= 5
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserPrincipalName
customDetails:
  Denials: Denials
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-004 history
#   1.0.0 2025-03-18 first version
#   1.0.1 2025-07-21 added Set-InboxRule
id: 558298e2-14b0-44d7-9acd-8acde5f6db1d
name: VSS-ID-004 Inbox rule created or changed
description: Any new or edited inbox rule.
version: 1.0.1
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: Office365
    dataTypes: ["OfficeActivity (Exchange)"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [DefenseEvasion, Collection]
relevantTechniques: [T1564.008, T1114.003]
query: |
  OfficeActivity
  | where OfficeWorkload == "Exchange" and Operation in ("New-InboxRule", "Set-InboxRule")
  | mv-apply p = todynamic(Parameters) on (summarize Params = make_bag(bag_pack(tostring(p.Name), tostring(p.Value))))
  | extend RuleName = tostring(Params.Name), SubjectContains = tostring(Params.SubjectContainsWords), From = tostring(Params.From),
      MoveToFolder = tostring(Params.MoveToFolder), DeleteMessage = tostring(Params.DeleteMessage), ForwardTo = tostring(Params.ForwardTo)
  | project TimeGenerated, UserId, ClientIP, Operation, RuleName, SubjectContains, From, MoveToFolder, DeleteMessage, ForwardTo
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserId
customDetails:
  Operation: Operation
  RuleName: RuleName
  SubjectContains: SubjectContains
  From: From
  MoveToFolder: MoveToFolder
  DeleteMessage: DeleteMessage
  ForwardTo: ForwardTo
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-005 history
#   1.0.0 2025-03-18 first version
id: b339a476-9ddc-46f8-afb6-fbfe8de4ab47
name: VSS-ID-005 Privileged directory role assigned
description: Any user given or activating a privileged Entra role.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["AuditLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [PrivilegeEscalation]
relevantTechniques: [T1098.003]
query: |
  AuditLogs
  | where OperationName has "Add member to role" and Result == "success"
  | extend Actor = tostring(InitiatedBy.user.userPrincipalName), Target = tostring(TargetResources[0].userPrincipalName),
      Role = tostring(TargetResources[0].modifiedProperties[1].newValue)
  | where Role has_any ("Global Administrator", "User Administrator", "Exchange Administrator", "Security Administrator", "Intune Administrator")
  | project TimeGenerated, Actor, Target, Role, Operation = OperationName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Actor
customDetails:
  Role: Role
  Target: Target
  Operation: Operation
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-001 history
#   1.0.0 2025-04-02 first version
id: 2b5ebaa0-6107-4dc3-ba6a-ce6c0a78250f
name: VSS-EP-001 Encoded PowerShell command
description: PowerShell started with an encoded command.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: MicrosoftThreatProtection
    dataTypes: ["DeviceProcessEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Execution]
relevantTechniques: [T1059.001]
query: |
  DeviceProcessEvents
  | where FileName in~ ("powershell.exe", "pwsh.exe")
  | where ProcessCommandLine matches regex @"(?i)\s-e(nc|ncodedcommand|c)?\s+[A-Za-z0-9+/=]{20,}"
  | extend Decoded = base64_decode_tostring(extract(@"([A-Za-z0-9+/=]{20,})", 1, ProcessCommandLine))
  | project TimeGenerated, DeviceName, ProcessUser = AccountName, ParentPath = InitiatingProcessFolderPath,
      ParentSignature = InitiatingProcessSignatureStatus, Decoded
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: ProcessUser
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: DeviceName
customDetails:
  ParentPath: ParentPath
  ParentSignature: ParentSignature
  ProcessUser: ProcessUser
  Decoded: Decoded
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-002 history
#   1.0.0 2025-04-02 first version
id: f3868254-73b7-4490-b23b-2cc4b4174a67
name: VSS-EP-002 Account logon to many hosts
description: One account logging on to eight or more machines inside an hour from one source.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: WindowsSecurityEvents
    dataTypes: ["SecurityEvent"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [LateralMovement]
relevantTechniques: [T1021.002]
query: |
  SecurityEvent
  | where EventID == 4624 and LogonType in (3, 10)
  | where TargetUserName !endswith "$"
  | summarize DistinctHosts = dcount(Computer), Hosts = make_set(Computer, 60) by TargetUserName, SourceHost = WorkstationName, SourceIP = IpAddress, LogonType, bin(TimeGenerated, 1h)
  | where DistinctHosts >= 8
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: TargetUserName
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DistinctHosts: DistinctHosts
  LogonType: LogonType
  SourceHost: SourceHost
  SourceIP: SourceIP
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-003 history
#   1.0.0 2025-04-02 first version
id: 2b1e1885-283b-43a6-ac2e-a417b99de255
name: VSS-EP-003 Local Administrators group changed
description: Member added to the local Administrators group.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: WindowsSecurityEvents
    dataTypes: ["SecurityEvent"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Persistence]
relevantTechniques: [T1098]
query: |
  SecurityEvent
  | where EventID == 4732 and TargetUserName == "Administrators"
  | project TimeGenerated, Computer, Account = SubjectUserName, Group = TargetUserName, MemberAdded = iff(isempty(MemberName) or MemberName == "-", MemberSid, MemberName)
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Account
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
customDetails:
  Group: Group
  MemberAdded: MemberAdded
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-004 history
#   1.0.0 2025-11-05 first version. Test fired at all five members the same day
id: 21e6a46f-1c67-4ea9-8d24-3a163cee5e2c
name: VSS-EP-004 Ransomware canary file touched
description: Any change to a hidden canary file on a file server.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: MicrosoftThreatProtection
    dataTypes: ["DeviceFileEvents"]
queryFrequency: PT5M
queryPeriod: PT5M
triggerOperator: gt
triggerThreshold: 0
tactics: [Impact]
relevantTechniques: [T1486]
query: |
  DeviceFileEvents
  | where FileName startswith "~vss_canary" or PreviousFileName startswith "~vss_canary"
  | where ActionType in ("FileModified", "FileRenamed", "FileDeleted")
  | project TimeGenerated, DeviceName, Account = InitiatingProcessAccountName, FolderPath, FileName, ActionType, InitiatingProcessFileName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Account
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: DeviceName
customDetails:
  FolderPath: FolderPath
  FileName: FileName
  ActionType: ActionType
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-001 history
#   1.0.0 2025-05-14 first version
id: fdb119a9-ec80-4bdf-9f29-65b3819ad93b
name: VSS-NW-001 Internal port scan
description: One internal address reaching 100 or more host and port pairs inside an hour.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CefAma
    dataTypes: ["CommonSecurityLog"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Discovery]
relevantTechniques: [T1046]
query: |
  CommonSecurityLog
  | where ipv4_is_private(SourceIP) and ipv4_is_private(DestinationIP)
  | summarize DistinctTargets = dcount(strcat(DestinationIP, ":", DestinationPort)), SourceHost = take_any(SourceHostName) by SourceIP, bin(TimeGenerated, 1h)
  | where DistinctTargets >= 100
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DistinctTargets: DistinctTargets
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-002 history
#   1.0.0 2025-05-14 first version
id: b03da701-c632-476a-9036-3c5f972651da
name: VSS-NW-002 Large outbound transfer
description: More than 500 MB sent to one outside destination inside an hour.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CefAma
    dataTypes: ["CommonSecurityLog"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Exfiltration]
relevantTechniques: [T1567.002, T1048]
query: |
  CommonSecurityLog
  | where ipv4_is_private(SourceIP) and not(ipv4_is_private(DestinationIP))
  | summarize SentMB = round(sum(SentBytes) / 1048576.0, 0) by SourceIP, SourceHost = SourceHostName, DestinationHost = DestinationHostName, bin(TimeGenerated, 1h)
  | where SentMB > 500
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DestinationHost: DestinationHost
  SentMB: SentMB
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-003 history
#   1.0.0 2025-10-01 first version
#   June to August 2026 pass: 71 alerts, no true positives. Left alone for one more quarter
id: e323bb2a-bf00-488d-8a22-e4c76237dbe6
name: VSS-NW-003 Lookup of newly registered domain
description: DNS lookup of a domain registered in the last 30 days.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Low
requiredDataConnectors:
  - connectorId: ASimDnsActivityLogs
    dataTypes: ["DnsEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CommandAndControl]
relevantTechniques: [T1071]
query: |
  let nrd = _GetWatchlist("NewDomainFeed") | project Domain = tostring(SearchKey), DomainAgeDays = toint(AgeDays);
  DnsEvents
  | where SubType == "LookupQuery"
  | extend Domain = tolower(strcat(split(Name, ".")[-2], ".", split(Name, ".")[-1]))
  | join kind=inner nrd on Domain
  | where DomainAgeDays < 30
  | summarize arg_min(TimeGenerated, *) by ClientIP, Domain
  | project TimeGenerated, Computer, ClientIP, Domain, DomainAgeDays
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: ClientIP
customDetails:
  Domain: Domain
  DomainAgeDays: DomainAgeDays
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-004 history
#   1.0.0 2025-05-14 first version
#   1.0.1 2026-03-03 moved to the new indicator table
id: 3478442b-4a8a-4593-ab40-a9b81a070205
name: VSS-NW-004 Threat intelligence domain match
description: DNS lookup of a domain on the threat intelligence list, confidence 50 or higher.
version: 1.0.1
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: ThreatIntelligence
    dataTypes: ["ThreatIntelIndicators"]
  - connectorId: ASimDnsActivityLogs
    dataTypes: ["DnsEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CommandAndControl, InitialAccess]
relevantTechniques: [T1071, T1566]
query: |
  let ti = ThreatIntelIndicators
      | where ObservableKey == "domain-name:value" and IsActive and ValidUntil > now() and Confidence >= 50
      | summarize arg_max(TimeGenerated, Confidence) by Domain = tolower(ObservableValue)
      | project Domain, Confidence;
  DnsEvents
  | where SubType == "LookupQuery"
  | extend Domain = tolower(Name)
  | join kind=inner ti on Domain
  | project TimeGenerated, Computer, ClientIP, Domain, Confidence
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: ClientIP
customDetails:
  Domain: Domain
  Confidence: Confidence
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-AP-001 history
#   1.0.0 2026-04-22 first version
id: cb01c357-b9c7-4435-b96b-cb8fac9abb0c
name: VSS-AP-001 Core banking access outside hours
description: Core banking session opened before 6:00 am or from 7:00 pm, local time.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CustomLogsAma
    dataTypes: ["CoreBankingAudit_CL"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [InitialAccess]
relevantTechniques: [T1078]
query: |
  CoreBankingAudit_CL
  | where EventType == "SessionOpen"
  | extend LocalTime = TimeGenerated - 4h
  | extend LocalHour = hourofday(LocalTime)
  | where LocalHour < 6 or LocalHour >= 19
  | project EventTimeUTC = TimeGenerated, UserName, HostName, Function
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserName
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: HostName
customDetails:
  EventTimeUTC: EventTimeUTC
  Function: Function
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
```

## incident\_and\_exercise\_register\_2026.xlsx

[Open the file](inputs/incident_and_exercise_register_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Incidents**

| CaseID | Opened (local) | Member | What happened | How found | AlertNos | Techniques | Outcome | Status |
|---|---|---|---|---|---|---|---|---|
| INC-2026-007 | 2026-05-19 09:40 | FR | Lost laptop, left at Bangor airport | User report |   | n/a | Disk was encrypted. Wiped remotely | Closed |
| INC-2026-008 | 2026-06-11 14:05 | LL | Gift card request to three tellers from fake manager address | User report |   | T1566 | No purchase made. Mail rule added at the gateway | Closed |
| INC-2026-009 | 2026-07-02 08:20 | SQ | Teller mailbox opened from a hosting address in the Netherlands | Alert | 22871 | T1078.004 | Password reset, sessions revoked | Closed |
| INC-2026-010 | 2026-07-28 10:15 | VB | Vendor invoice with changed bank details | User report |   | T1566 | Payment stopped. Vendor was the one compromised | Closed |
| INC-2026-011 | 2026-08-20 13:30 | LL | Password spray on 24 accounts | Alert | 23890 | T1110.003 | No success | Closed |
| INC-2026-012 | 2026-09-08 07:45 | PL | Phished login and approved MFA prompt, mailbox used for fake invoice replies | Alert | 24179, 24180, 24181, 24182, 24183 | T1566, T1078.004, T1564.008 | Account reset. Two members phoned, no money lost | Closed |
| INC-2026-013 | 2026-09-17 07:30 | FR, LL, VB | Overnight password spray from one Dutch address | Alert | 24271, 24272, 24273 | T1110.003 | No success | Closed |
| INC-2026-014 | 2026-09-29 13:40 | FR | Macro in a fake loan document ran encoded PowerShell | Alert | 24411, 24412 | T1204.002, T1059.001 | Blocked by Defender. PC re-imaged | Closed |
| INC-2026-015 | 2026-10-06 11:25 | LL | Stolen session token used from Montreal hosting company, inbox rules added | Alert | 24503, 24504, 24508, 24511 | T1550.004, T1564.008, T1114.003 | Sessions revoked, rules removed, 41 messages reviewed | Closed |
| INC-2026-016 | 2026-10-28 10:50 | VB | Fake support call, false RMM agent run on VB-WS-017, helpdesk login reused, upload started | Alert | 24757, 24758, 24759, 24760, 24762, 24765, 24767 | T1219, T1059.001, T1046, T1021.002, T1567.002 | Host isolated 12:41. 640 MB left before cut-off. Member notice handled by VB | Closed |
| INC-2026-017 | 2026-11-03 21:10 | All five | Spray from three Brazilian addresses, then MFA push flood on two users. One user approved | Alert | 24861, 24862, 24864, 24865, 24866, 24867, 24868, 24869, 24871, 24872 | T1110.003, T1621, T1078.004 | Account locked within 20 minutes. Number matching now on for all | Closed |
| INC-2026-018 | 2026-11-10 08:15 | SQ | Slow password spray from 192.0.2.201. One try per account, every other hour from 10 pm to after 6 am, 6 to 8 accounts each time | By hand. Ann saw it in the sign-in log while working another ticket | none | T1110.003 | No success. Address blocked. VSS-ID-001 did not fire | Closed |
| INC-2026-019 | 2026-11-17 10:00 | FR | Stolen session used from home internet in Moncton, wire mail hidden by inbox rule | Alert | 25030, 25031 | T1550.004, T1564.008 | Sessions revoked. One wire held and cancelled | Closed |
| INC-2026-020 | 2026-11-23 07:20 | SQ | Former manager login used on core at 2:14 am, added itself as local admin | Alert | 25110, 25111 | T1078, T1098 | Account disabled. Police report made | Closed |

**Sheet: Exercises**

| CaseID | Start | End | Member | Scope | AlertNos | Notes |
|---|---|---|---|---|---|---|
| EX-2026-01 | 2026-04-14 | 2026-04-15 | FR | Tabletop only, no technical steps | n/a | Facilitated by Doris Begay |
| EX-2026-02 | 2026-10-20 | 2026-10-22 | LL | Purple team by Allagash Security Testing from LL-WS-014 and the main office network. Steps: 1 spray, 3 encoded PowerShell, 4 port scan, 5 local admin, 6 backup account reuse, 7 upload to cloud storage (step 2 was a phone call) | 24670, 24671, 24673, 24678, 24679, 24693 | All six technical steps alerted. Alerts closed as Benign Positive because the work was authorized |

## known\_infrastructure\_register.xlsx

[Open the file](inputs/known_infrastructure_register.xlsx) · Excel workbook, 9 KB

**Sheet: Register**

| Ref | Member | Type | Value | PairedHost | PairedIP | Purpose | Owner | Status | Added | ReviewBy | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KI-001 | FR | Branch egress IP | 198.51.100.18 |   |   | Fort Kent main office | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-002 | FR | Branch egress IP | 198.51.100.34 |   |   | Eagle Lake branch | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-003 | LL | Branch egress IP | 198.51.100.66 |   |   | Madawaska main office | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-004 | LL | Branch egress IP | 198.51.100.82 |   |   | St. Agatha branch | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-005 | PL | Branch egress IP | 198.51.100.114 |   |   | Portage Lake office | Gloria Nguyen | Active | 2025-03-12 | 2027-03-31 |   |
| KI-006 | VB | Branch egress IP | 198.51.100.130 |   |   | Van Buren main office | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-007 | VB | Branch egress IP | 198.51.100.146 |   |   | Hamlin branch | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-008 | SQ | Branch egress IP | 198.51.100.178 |   |   | Ashland office | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-009 | FR | Vulnerability scanner | 10.21.1.40 | FR-SCAN01 | 10.21.1.40 | Internal scan, weekly | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-010 | LL | Vulnerability scanner | 10.22.1.40 | LL-SCAN01 | 10.22.1.40 | Internal scan, weekly | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-011 | PL | Vulnerability scanner | 10.23.1.40 | PL-SCAN01 | 10.23.1.40 | Internal scan, weekly | Gloria Nguyen | Retired | 2025-03-12 |   | Box replaced 2026-10-09. Address went back to the DHCP pool. |
| KI-012 | PL | Vulnerability scanner | 10.23.1.41 | PL-SCAN02 | 10.23.1.41 | Internal scan, weekly | Gloria Nguyen | Active | 2026-10-09 | 2027-09-30 |   |
| KI-013 | VB | Vulnerability scanner | 10.24.1.40 | VB-SCAN01 | 10.24.1.40 | Internal scan, every other week | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-014 | SQ | Vulnerability scanner | 10.25.1.40 | SQ-SCAN01 | 10.25.1.40 | Internal scan, every other week | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-015 | FR | Service account | svc-veeam | FR-BKP01 | 10.21.1.30 | Backup jobs. Runs from the backup server only | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-016 | LL | Service account | svc-veeam | LL-BKP01 | 10.22.1.30 | Backup jobs. Runs from the backup server only | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-017 | VB | Service account | svc-veeam | VB-BKP01 | 10.24.1.30 | Backup jobs. Runs from the backup server only | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-018 | SQ | Service account | svc-veeam | SQ-BKP01 | 10.25.1.30 | Backup jobs. Runs from the backup server only | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-019 | FR | Service account | svc-vulnscan | FR-SCAN01 | 10.21.1.40 | Credentialed scan. Runs from the scanner only | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-020 | LL | Service account | svc-vulnscan | LL-SCAN01 | 10.22.1.40 | Credentialed scan. Runs from the scanner only | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-021 | PL | Service account | svc-vulnscan | PL-SCAN02 | 10.23.1.41 | Credentialed scan. Runs from the scanner only | Gloria Nguyen | Active | 2026-10-09 | 2027-03-31 |   |
| KI-022 | VB | Service account | svc-vulnscan | VB-SCAN01 | 10.24.1.40 | Credentialed scan. Runs from the scanner only | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-023 | SQ | Service account | svc-vulnscan | SQ-SCAN01 | 10.25.1.40 | Credentialed scan. Runs from the scanner only | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-024 | FR | Service account | svc-corebatch | FR-BATCH01 | 10.21.1.15 | Month-end posting to core. Runs from the batch machine only | Charles Perkins | Active | 2025-08-04 | 2027-03-31 |   |
| KI-025 | LL | Service account | svc-corebatch | LL-BATCH01 | 10.22.1.15 | Month-end posting to core. Runs from the batch machine only | Amanda Aguilar | Active | 2025-08-04 | 2027-03-31 |   |
| KI-026 | PL | Service account | svc-corebatch | PL-BATCH01 | 10.23.1.15 | Month-end posting to core. Runs from the batch machine only | Gloria Nguyen | Active | 2025-08-04 | 2027-03-31 |   |
| KI-027 | VB | Service account | svc-corebatch | VB-BATCH01 | 10.24.1.15 | Month-end posting to core. Runs from the batch machine only | Randy Lockhart | Active | 2025-08-04 | 2027-03-31 |   |
| KI-028 | SQ | Service account | svc-corebatch | SQ-BATCH01 | 10.25.1.15 | Month-end posting to core. Runs from the batch machine only | Earl Zhou | Active | 2025-08-04 | 2027-03-31 |   |
| KI-029 | ALL | Management process | C:\\Program Files\\TamarackRMM\\tmkagent.exe |   |   | RMM agent on every managed Windows machine. Runs as SYSTEM, signed by vendor | Earl Zhou | Active | 2025-04-02 | 2027-03-31 | Any host |
| KI-030 | FR | Management process | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | FR-BKP01 | 10.21.1.30 | Backup job scripts. Signed by vendor | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-031 | LL | Management process | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | LL-BKP01 | 10.22.1.30 | Backup job scripts. Signed by vendor | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-032 | VB | Management process | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | VB-BKP01 | 10.24.1.30 | Backup job scripts. Signed by vendor | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-033 | SQ | Management process | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | SQ-BKP01 | 10.25.1.30 | Backup job scripts. Signed by vendor | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-034 | FR | Storage destination | s3.us-east.bluespruce-storage.example | FR-BKP01 | 10.21.1.30 | Weekly offsite backup copy | Charles Perkins | Active | 2026-01-20 | 2027-03-31 |   |
| KI-035 | LL | Storage destination | s3.us-east.bluespruce-storage.example | LL-BKP01 | 10.22.1.30 | Weekly offsite backup copy | Amanda Aguilar | Active | 2026-01-20 | 2027-03-31 |   |
| KI-036 | VB | Storage destination | s3.us-east.bluespruce-storage.example | VB-BKP01 | 10.24.1.30 | Weekly offsite backup copy | Randy Lockhart | Active | 2026-10-02 | 2027-03-31 |   |
| KI-037 | FR | Vendor transfer | sftp.northlinkcore.example | FR-APP01 | 10.21.1.12 | Month-end statement images to core vendor | Charles Perkins | Active | 2025-03-12 | 2027-03-31 |   |
| KI-038 | LL | Vendor transfer | sftp.northlinkcore.example | LL-APP01 | 10.22.1.12 | Month-end statement images to core vendor | Amanda Aguilar | Active | 2025-03-12 | 2027-03-31 |   |
| KI-039 | VB | Vendor transfer | sftp.northlinkcore.example | VB-APP01 | 10.24.1.12 | Month-end statement images to core vendor | Randy Lockhart | Active | 2025-03-12 | 2027-03-31 |   |
| KI-040 | SQ | Vendor transfer | sftp.northlinkcore.example | SQ-APP01 | 10.25.1.12 | Month-end statement images to core vendor | Earl Zhou | Active | 2025-03-12 | 2027-03-31 |   |
| KI-041 | LL | Vendor transfer | ftp.statementpress.example | LL-APP01 | 10.22.1.12 | Statement printer before NorthLink | Amanda Aguilar | Retired | 2025-03-12 |   | Contract ended 2026-02 |
| KI-042 | ALL | Carrier ASN | 855 |   |   | Bell Aliant. Staff phones roam on this network along the border; many staff live in NB | Earl Zhou | Active | 2026-02-11 | 2027-03-31 | Home internet customers use the same ASN |
| KI-043 | ALL | Carrier ASN | 577 |   |   | Bell Canada. Staff phones roam on this network along the border; many staff live in NB | Earl Zhou | Active | 2026-02-11 | 2027-03-31 | Home internet customers use the same ASN |
| KI-044 | ALL | Carrier ASN | 812 |   |   | Rogers Communications. Staff phones roam on this network along the border; many staff live in NB | Earl Zhou | Active | 2026-02-11 | 2027-03-31 | Home internet customers use the same ASN |
| KI-045 | ALL | Carrier ASN | 852 |   |   | TELUS. Staff phones roam on this network along the border; many staff live in NB | Earl Zhou | Active | 2026-02-11 | 2027-03-31 | Home internet customers use the same ASN |

**Sheet: Members**

| Code | Member | Head office | Staff | Contact |
|---|---|---|---|---|
| FR | Fish River Federal Credit Union | Fort Kent | 52 | Charles Perkins |
| LL | Long Lake Community Credit Union | Madawaska | 47 | Amanda Aguilar |
| PL | Portage Lake Federal Credit Union | Portage | 18 | Gloria Nguyen |
| VB | Van Buren Border Credit Union | Van Buren | 31 | Randy Lockhart |
| SQ | Squa Pan Federal Credit Union | Ashland | 24 | Earl Zhou (acting) |

## signin\_failures\_hourly.csv

[Open the file](inputs/signin_failures_hourly.csv) · CSV table, 39 KB

| HourStartUTC | Member | IPAddress | ASN | ISP | Location | DistinctAccounts | FailedAttempts | SuccessSameIPSameHour |
|---|---|---|---|---|---|---|---|---|
| 2026-09-01T11:00:00Z | LL | 198.51.100.82 | 11351 | Spectrum | US | 7 | 8 | Y |
| 2026-09-01T13:00:00Z | SQ | 198.51.100.178 | 13977 | Consolidated Communications | US | 5 | 13 | Y |
| 2026-09-01T14:00:00Z | FR | 198.51.100.34 | 13977 | Consolidated Communications | US | 5 | 10 | Y |
| 2026-09-01T15:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 3 | 7 | Y |
| 2026-09-01T15:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 4 | 11 | Y |
| 2026-09-01T16:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 7 | 16 | Y |
| 2026-09-01T19:00:00Z | PL | 142.166.15.54 | 855 | Bell Aliant | CA | 3 | 8 | N |
| 2026-09-01T21:00:00Z | FR | 198.51.100.34 | 13977 | Consolidated Communications | US | 3 | 4 | Y |
| 2026-09-01T21:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 3 | 9 | N |
| 2026-09-01T21:00:00Z | LL | 198.51.100.82 | 11351 | Spectrum | US | 4 | 10 | Y |
| 2026-09-02T00:00:00Z | FR | 64.222.224.41 | 13977 | Consolidated Communications | US | 3 | 3 | N |
| 2026-09-02T00:00:00Z | VB | 142.166.224.76 | 855 | Bell Aliant | CA | 3 | 8 | N |
| 2026-09-02T05:00:00Z | FR | 203.0.113.230 | 64499 | Laurentide Cloud Hosting | CA | 3 | 9 | N |
| 2026-09-02T11:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 3 | 4 | N |
| 2026-09-02T11:00:00Z | LL | 142.166.129.211 | 855 | Bell Aliant | CA | 4 | 4 | N |
| 2026-09-02T13:00:00Z | FR | 142.166.182.36 | 855 | Bell Aliant | CA | 3 | 4 | N |
| 2026-09-02T15:00:00Z | PL | 198.51.100.114 | 13977 | Consolidated Communications | US | 4 | 12 | N |
| 2026-09-02T16:00:00Z | VB | 203.0.113.184 | 64501 | Nordvik Servers BV | NL | 3 | 7 | N |
| 2026-09-02T20:00:00Z | LL | 198.51.100.82 | 11351 | Spectrum | US | 3 | 8 | N |
| 2026-09-03T03:00:00Z | VB | 203.0.113.175 | 64502 | Pampa Datacenter SA | BR | 4 | 9 | N |
| 2026-09-03T12:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 3 | 9 | Y |
| 2026-09-03T12:00:00Z | FR | 64.222.71.207 | 13977 | Consolidated Communications | US | 4 | 6 | N |
| 2026-09-03T13:00:00Z | LL | 203.0.113.85 | 64501 | Nordvik Servers BV | NL | 3 | 8 | N |
| 2026-09-03T15:00:00Z | VB | 198.51.100.146 | 13977 | Consolidated Communications | US | 7 | 11 | Y |
| 2026-09-03T16:00:00Z | FR | 172.58.233.42 | 21928 | T-Mobile USA | US | 3 | 7 | N |
| 2026-09-03T17:00:00Z | FR | 198.51.100.34 | 13977 | Consolidated Communications | US | 4 | 10 | N |
| 2026-09-04T00:00:00Z | PL | 192.0.2.136 | 64505 | Orient Relay Networks | VN | 5 | 12 | N |
| 2026-09-04T02:00:00Z | FR | 192.0.2.185 | 64499 | Laurentide Cloud Hosting | CA | 4 | 5 | N |
| 2026-09-04T04:00:00Z | LL | 192.0.2.192 | 64505 | Orient Relay Networks | VN | 3 | 5 | N |
| 2026-09-04T12:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 3 | 5 | Y |
| 2026-09-04T12:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 5 | 14 | Y |
| 2026-09-04T15:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 9 | 27 | N |
| 2026-09-04T17:00:00Z | FR | 203.0.113.41 | 64501 | Nordvik Servers BV | NL | 3 | 3 | N |
| 2026-09-04T17:00:00Z | VB | 198.51.100.146 | 13977 | Consolidated Communications | US | 4 | 6 | Y |
| 2026-09-04T21:00:00Z | LL | 174.192.170.47 | 6167 | Verizon Wireless | US | 3 | 8 | Y |
| 2026-09-04T23:00:00Z | VB | 24.169.22.180 | 11351 | Spectrum | US | 3 | 8 | N |
| 2026-09-05T04:00:00Z | FR | 192.0.2.166 | 64502 | Pampa Datacenter SA | BR | 5 | 9 | N |
| 2026-09-05T15:00:00Z | FR | 192.0.2.157 | 64499 | Laurentide Cloud Hosting | CA | 4 | 4 | N |
| 2026-09-06T02:00:00Z | FR | 192.0.2.150 | 64502 | Pampa Datacenter SA | BR | 4 | 9 | N |
| 2026-09-06T07:00:00Z | FR | 203.0.113.207 | 64503 | Harborlight VPS | US | 3 | 6 | N |
| 2026-09-06T12:00:00Z | LL | 203.0.113.74 | 64499 | Laurentide Cloud Hosting | CA | 3 | 7 | N |
| 2026-09-06T21:00:00Z | LL | 192.0.2.169 | 64499 | Laurentide Cloud Hosting | CA | 5 | 10 | N |
| 2026-09-07T14:00:00Z | SQ | 192.0.2.181 | 64503 | Harborlight VPS | US | 3 | 4 | N |
| 2026-09-07T19:00:00Z | LL | 203.0.113.161 | 64501 | Nordvik Servers BV | NL | 4 | 10 | N |
| 2026-09-08T12:00:00Z | VB | 198.51.100.146 | 13977 | Consolidated Communications | US | 10 | 28 | N |
| 2026-09-08T13:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 10 | 32 | N |
| 2026-09-08T13:00:00Z | VB | 198.51.100.146 | 13977 | Consolidated Communications | US | 4 | 12 | Y |
| 2026-09-08T14:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 6 | 15 | N |
| 2026-09-08T14:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 4 | 7 | Y |
| 2026-09-08T20:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 4 | 10 | Y |
| 2026-09-08T21:00:00Z | SQ | 198.51.100.178 | 13977 | Consolidated Communications | US | 3 | 6 | Y |
| 2026-09-09T16:00:00Z | FR | 198.51.100.18 | 13977 | Consolidated Communications | US | 5 | 15 | N |
| 2026-09-10T11:00:00Z | LL | 198.51.100.66 | 11351 | Spectrum | US | 5 | 6 | N |
| 2026-09-10T11:00:00Z | VB | 198.51.100.130 | 13977 | Consolidated Communications | US | 3 | 9 | N |
| 2026-09-10T12:00:00Z | LL | 198.51.100.82 | 11351 | Spectrum | US | 5 | 12 | N |
| 2026-09-10T15:00:00Z | LL | 142.166.105.227 | 855 | Bell Aliant | CA | 3 | 7 | N |
| 2026-09-10T16:00:00Z | FR | 174.192.91.198 | 6167 | Verizon Wireless | US | 3 | 9 | N |
| 2026-09-10T21:00:00Z | FR | 198.51.100.34 | 13977 | Consolidated Communications | US | 6 | 9 | Y |
| 2026-09-10T21:00:00Z | LL | 198.51.100.82 | 11351 | Spectrum | US | 8 | 12 | Y |

… (481 more rows in the original file)
