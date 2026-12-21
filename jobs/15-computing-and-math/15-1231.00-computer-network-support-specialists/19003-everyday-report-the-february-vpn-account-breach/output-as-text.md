# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Evidence\_Workbook\_26-0093.xlsx

[Open the file](output/Evidence_Workbook_26-0093.xlsx) · Excel workbook, 22 KB

**Sheet: Timeline**

| No. | Date and time (Eastern) | Phase | Action | Outside address | System | Result | Log file | Log reference | Personal data records in file |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-02-05 07:46 | Catalog attacks (separate) | First attack on the public catalog (HTTP.URI.SQL.Injection). | 198.19.230.14 | TLC-OPAC01 | Blocked by IPS | fw01\_ips.log | Incident serial 1402125279 |   |
| 2 | 2026-02-06 03:50 | Catalog attacks (separate) | 5 requests for the server password file, last at 03:50:53. IPS recorded these but did not block them. | 198.19.171.25 | TLC-OPAC01 | All 5 refused by the web server (5 answered 400) | fw01\_ips.log; opac01\_access\_filtered.log | Incident serials 1402126042, 1402126048, 1402126067, 1402126099, 1402126113; web log 06/Feb/2026:03:50:42 to 03:50:53 |   |
| 3 | 2026-02-06 19:22 | 1 Password guessing | Password guessing against the VPN begins. First username tried: vpnuser. | 198.18.122.91 | TLC-FW01 | Failed | fw01\_sslvpn\_events.log | Log line 101 (failed logins carry tunnel ID 0) |   |
| 4 | 2026-02-06 21:23 | 1 Password guessing | First wrong password tried on account mcarlson. | 198.51.100.202 | TLC-FW01, TLC-DC01 | Failed | fw01\_sslvpn\_events.log; windows\_security\_events\_utc.csv | Log line 153; TLC-DC01 record 88413928 |   |
| 5 | 2026-02-07 23:47 | 1 Password guessing | Twelfth and last wrong password on mcarlson before the break-in. The 12 came from 7 addresses. | 198.18.61.130 | TLC-FW01, TLC-DC01 | Failed | fw01\_sslvpn\_events.log; windows\_security\_events\_utc.csv | Log lines 153, 213, 220, 277, 360, 424, 494, 549, 589, 662, 685, 747; TLC-DC01 records 88413928, 88414233, 88414266, 88414625, 88415108, 88415429, 88415751, 88416074, 88416241, 88416648, 88416789, 88417069 |   |
| 6 | 2026-02-08 00:36 | 2 First login | First unauthorized access. Signed in to the VPN as mcarlson with the correct password. | 198.18.122.77 | TLC-FW01, TLC-DC01 | Succeeded | fw01\_sslvpn\_events.log; windows\_security\_events\_utc.csv | Tunnel 1184216155; TLC-DC01 record 88417206 |   |
| 7 | 2026-02-08 00:36 | 2 First login | Signed out after 5 seconds. No tunnel was opened and no server was contacted. | 198.18.122.77 | TLC-FW01 | Ended by user | fw01\_sslvpn\_events.log | Tunnel 1184216155 |   |
| 8 | 2026-02-08 02:47 | 3 First visit | Signed in to the VPN as mcarlson. Tunnel up at 02:47:12, inside address 10.212.134.201. | 198.19.44.17 | TLC-FW01, TLC-DC01 | Succeeded | fw01\_sslvpn\_events.log; windows\_security\_events\_utc.csv | Tunnel 1184216476; TLC-DC01 record 88417506 |   |
| 9 | 2026-02-08 02:49 | 3 First visit | Scanned the server network, 10.20.10.2 to 10.20.10.40, on ports 445 and 3389. 78 probes. | 198.19.44.17 | SRV network | 76 denied; TLC-FS01 (445) and TLC-RDS01 (3389) answered | fw01\_traffic\_vpnpool\_rds01.log | Sessions 48397317 to 48487627; answered: 48415990, 48425666 |   |
| 10 | 2026-02-08 02:53 | 3 First visit | Connected to the file server as mcarlson. | 198.19.44.17 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv; fw01\_traffic\_vpnpool\_rds01.log | TLC-FS01 record 51733376; session 48488772 |   |
| 11 | 2026-02-08 02:53 | 3 First visit | Listed the top level of the Members share. | 198.19.44.17 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv | TLC-FS01 record 51733390 |   |
| 12 | 2026-02-08 02:53 | 3 First visit | Tried to open 7 folders: BowenPrairie, CutlerLake, HollisTwp, MarlLake, PineRidge, SableRun, StaffOnly\_TLC. | 198.19.44.17 | TLC-FS01 | All 7 denied | windows\_security\_events\_utc.csv | TLC-FS01 records 51733442, 51733458, 51733468, 51733472, 51733505, 51733550, 51733584 |   |
| 13 | 2026-02-08 02:55 | 3 First visit | Listed folder Common. | 198.19.44.17 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv | TLC-FS01 record 51733616 |   |
| 14 | 2026-02-08 02:55 | 3 First visit | Listed folder AlderCreek. | 198.19.44.17 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv | TLC-FS01 record 51733649 |   |
| 15 | 2026-02-08 02:55 | 3 First visit | Opened Common\\Help\\Remote\_Desktop\_Quick\_Guide.pdf. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733688 |   |
| 16 | 2026-02-08 02:56 | 3 First visit | Opened Common\\Help\\VPN\_Setup\_Guide.pdf. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733741 |   |
| 17 | 2026-02-08 02:57 | 3 First visit | Opened Common\\Help\\Support\_Contacts.docx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 records 51733794, 51733842 |   |
| 18 | 2026-02-08 02:58 | 3 First visit | Opened Common\\Meetings\\Directors\_Minutes\_2026-01.docx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733858 |   |
| 19 | 2026-02-08 02:59 | 3 First visit | Opened AlderCreek\\Board\\Board\_Packet\_2025-11.pdf. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733882 |   |
| 20 | 2026-02-08 03:00 | 3 First visit | Opened AlderCreek\\Board\\Board\_Packet\_2025-12.pdf. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733921 |   |
| 21 | 2026-02-08 03:01 | 3 First visit | Opened AlderCreek\\Board\\Board\_Packet\_2026-01.pdf. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733958 |   |
| 22 | 2026-02-08 03:01 | 3 First visit | Opened AlderCreek\\Board\\Budget\_FY2026\_adopted.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51733982 |   |
| 23 | 2026-02-08 03:02 | 3 First visit | Opened AlderCreek\\Circulation\\Circ\_Desk\_Manual\_v7.docx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734017 |   |
| 24 | 2026-02-08 03:03 | 3 First visit | Opened AlderCreek\\Circulation\\Damaged\_Items\_2025.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 records 51734077, 51734112 |   |
| 25 | 2026-02-08 03:04 | 3 First visit | Opened AlderCreek\\Circulation\\ILL\_Log\_2025.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734161 |   |
| 26 | 2026-02-08 03:05 | 3 First visit | Opened AlderCreek\\Circulation\\Self\_Check\_Reset\_Steps.docx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734193 |   |
| 27 | 2026-02-08 03:06 | 3 First visit | Opened AlderCreek\\Patron\_Exports\\Expired\_Cards\_2025-12.csv. Patron personal data: name, card no., expiry date, email. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734226 | 418 |
| 28 | 2026-02-08 03:06 | 3 First visit | Opened AlderCreek\\Patron\_Exports\\Patron\_Export\_2025-12-31.csv. Patron personal data: name, street address, phone, email, date of birth, card no., expiry date. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734239 | 6842 |
| 29 | 2026-02-08 03:07 | 3 First visit | Opened AlderCreek\\Patron\_Exports\\README\_export\_steps.txt. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734262 |   |
| 30 | 2026-02-08 03:08 | 3 First visit | Opened AlderCreek\\Staff\\Schedule\_2026-01.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 records 51734309, 51734332 |   |
| 31 | 2026-02-08 03:09 | 3 First visit | Opened AlderCreek\\Staff\\Schedule\_2026-02.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734342 |   |
| 32 | 2026-02-08 03:09 | 3 First visit | Opened AlderCreek\\Staff\\Staff\_Contact\_List.xlsx. Employee personal data: name, home address, home phone, emergency contact. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734364 | 14 |
| 33 | 2026-02-08 03:10 | 3 First visit | Opened AlderCreek\\Staff\\Training\_Log\_2025.xlsx. | 198.19.44.17 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51734410 |   |
| 34 | 2026-02-08 03:13 | 3 First visit | Disconnected from the file server. 15,645,573 bytes had been sent to the intruder. | 198.19.44.17 | TLC-FS01 | Ended | windows\_security\_events\_utc.csv; fw01\_traffic\_vpnpool\_rds01.log | TLC-FS01 record 51734440; session 48488772 |   |
| 35 | 2026-02-08 03:14 | 3 First visit | Opened a desktop on TLC-RDS01 as mcarlson. | 198.19.44.17 | TLC-RDS01 | Succeeded | windows\_security\_events\_utc.csv; fw01\_traffic\_vpnpool\_rds01.log | TLC-RDS01 record 20923589; session 48492033 |   |
| 36 | 2026-02-08 03:15 | 3 First visit | Opened a command prompt. | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 record 20923670 |   |
| 37 | 2026-02-08 03:15 | 3 First visit | whoami /all (lists the rights of the stolen account). | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 record 20923707 |   |
| 38 | 2026-02-08 03:16 | 3 First visit | net group "Domain Admins" /domain (lists the domain administrators). | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 records 20923739, 20923784 |   |
| 39 | 2026-02-08 03:17 | 3 First visit | nltest /dclist: (looks for domain controllers). | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 record 20923812 |   |
| 40 | 2026-02-08 03:17 | 3 First visit | net view /domain (lists domains on the network). | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 record 20923825 |   |
| 41 | 2026-02-08 03:19 | 3 First visit | PowerShell download of http://198.18.250.30/ns.exe to the mcarlson Downloads folder. | 198.19.44.17; download from 198.18.250.30 | TLC-RDS01 | Ran; 3,318,207 bytes received | windows\_security\_events\_utc.csv; fw01\_traffic\_vpnpool\_rds01.log | TLC-RDS01 record 20923875; session 48492771 |   |
| 42 | 2026-02-08 03:20 | 3 First visit | Started the downloaded scanner: ns.exe /range:10.20.20.1-10.20.20.40,10.20.40.1-10.20.40.40. | 198.19.44.17 | TLC-RDS01 | Ran | windows\_security\_events\_utc.csv | TLC-RDS01 record 20923925 |   |
| 43 | 2026-02-08 03:20 | 3 First visit | Scanned the ILS network, 10.20.20.2 to 10.20.20.40, from TLC-RDS01 on ports 22, 445 and 3389. 117 probes, last at 03:21:33. | 198.19.44.17 | ILS network | All 117 denied | fw01\_traffic\_vpnpool\_rds01.log | Sessions 48493331 to 48627657; includes TLC-ILS01 sessions 48557063, 48558115, 48558533 and TLC-ILSDB01 48560019, 48561615, 48562352 |   |
| 44 | 2026-02-08 03:21 | 3 First visit | Scanned the backup network, 10.20.40.2 to 10.20.40.40, from TLC-RDS01 on ports 22, 445 and 3389. 117 probes, last at 03:22:42. | 198.19.44.17 | backup network | All 117 denied | fw01\_traffic\_vpnpool\_rds01.log | Sessions 48629224 to 48778966; includes TLC-BK01 48688380, 48690226, 48692480 |   |
| 45 | 2026-02-08 03:28 | 3 First visit | Guessed the local administrator password of TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734484; TLC-RDS01 record 20924011 |   |
| 46 | 2026-02-08 03:28 | 3 First visit | Guessed the local administrator password of TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734533; TLC-RDS01 record 20924020 |   |
| 47 | 2026-02-08 03:28 | 3 First visit | Guessed the local administrator password of TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734553; TLC-RDS01 record 20924036 |   |
| 48 | 2026-02-08 03:29 | 3 First visit | Guessed the local administrator password of TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734556; TLC-RDS01 record 20924066 |   |
| 49 | 2026-02-08 03:29 | 3 First visit | Guessed the password of svc-backup on TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734608; TLC-RDS01 record 20924079 |   |
| 50 | 2026-02-08 03:29 | 3 First visit | Guessed the password of svc-backup on TLC-FS01 (net use \\\\TLC-FS01\\C\$). | 198.19.44.17 | TLC-FS01 | Failed, wrong password | windows\_security\_events\_utc.csv | TLC-FS01 record 51734623; TLC-RDS01 record 20924095 |   |
| 51 | 2026-02-08 03:38 | 3 First visit | Signed out of the desktop. | 198.19.44.17 | TLC-RDS01 | Ended | windows\_security\_events\_utc.csv | TLC-RDS01 record 20924099 |   |
| 52 | 2026-02-08 03:41 | 3 First visit | Closed the VPN. Visit lasted 54 minutes 47 seconds. | 198.19.44.17 | TLC-FW01 | Ended by user | fw01\_sslvpn\_events.log | Tunnel 1184216476 |   |
| 53 | 2026-02-08 15:27 | Catalog attacks (separate) | 8 requests for the server password file, last at 15:28:13. IPS recorded these but did not block them. | 198.19.66.118 | TLC-OPAC01 | All 8 refused by the web server (3 answered 400, 5 answered 404) | fw01\_ips.log; opac01\_access\_filtered.log | Incident serials 1402128505, 1402128536, 1402128559, 1402128588, 1402128620, 1402128648, 1402128708, 1402128738; web log 08/Feb/2026:15:27:55 to 15:28:13 |   |
| 54 | 2026-02-10 01:13 | 4 Second visit | Signed in to the VPN as mcarlson. Tunnel up at 01:13:38, inside address 10.212.134.200. | 198.18.203.58 | TLC-FW01, TLC-DC01 | Succeeded | fw01\_sslvpn\_events.log; windows\_security\_events\_utc.csv | Tunnel 1184216566; TLC-DC01 record 88423398 |   |
| 55 | 2026-02-10 01:15 | 4 Second visit | Connected to the file server as mcarlson. | 198.18.203.58 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv; fw01\_traffic\_vpnpool\_rds01.log | TLC-FS01 record 51736555; session 48930652 |   |
| 56 | 2026-02-10 01:15 | 4 Second visit | Listed folder AlderCreek. | 198.18.203.58 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv | TLC-FS01 record 51736589 |   |
| 57 | 2026-02-10 01:15 | 4 Second visit | Listed folder Common. | 198.18.203.58 | TLC-FS01 | Succeeded | windows\_security\_events\_utc.csv | TLC-FS01 record 51736603 |   |
| 58 | 2026-02-10 01:16 | 4 Second visit | Opened AlderCreek\\Board\\Budget\_FY2026\_adopted.xlsx. | 198.18.203.58 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51736638 |   |
| 59 | 2026-02-10 01:17 | 4 Second visit | Opened AlderCreek\\Circulation\\Fine\_Schedule\_2026.pdf. | 198.18.203.58 | TLC-FS01 | Opened | windows\_security\_events\_utc.csv | TLC-FS01 record 51736661 |   |

… (26 more rows in the original file)

**Sheet: Accounts**

| Username tried | Real VPN account? | Account holder | FortiToken | Failed attempts by outsiders | First failed attempt (Eastern) | Last failed attempt (Eastern) | Number of outside addresses used | Got in? | Note | Firewall's stated reason for the failures |
|---|---|---|---|---|---|---|---|---|---|---|
| mcarlson | Yes | Mei Carlson | Off | 14 | 2026-02-06 21:23 | 2026-02-10 09:27 | 8 | YES | 3 logins by an outsider: tunnels 1184216155, 1184216476, 1184216566. 12 failures before the first login, 2 after the account was disabled. | sslvpn\_login\_permission\_denied |
| awhitfield | Yes | Amy Whitfield | On | 36 | 2026-02-06 19:37 | 2026-02-10 11:19 | 13 | No |   | sslvpn\_login\_permission\_denied |
| dfriedman | Yes | Donna Friedman | On | 37 | 2026-02-06 20:55 | 2026-02-10 11:57 | 13 | No |   | sslvpn\_login\_permission\_denied |
| iherrera | Yes | Ingrid Herrera | On | 36 | 2026-02-06 20:58 | 2026-02-10 11:03 | 12 | No |   | sslvpn\_login\_permission\_denied |
| khernandez | Yes | Kyle Hernandez | On | 36 | 2026-02-06 20:26 | 2026-02-10 10:44 | 12 | No |   | sslvpn\_login\_permission\_denied |
| lkim | Yes | Latoya Kim | On | 36 | 2026-02-06 20:19 | 2026-02-10 09:29 | 12 | No | Not counted: 1 failed login from the holder's own address 192.0.2.41. | sslvpn\_login\_permission\_denied |
| rcunningham | Yes | Ronald Cunningham | On | 36 | 2026-02-06 21:40 | 2026-02-10 11:05 | 13 | No |   | sslvpn\_login\_permission\_denied |
| swashington | Yes | Selam Washington | On | 37 | 2026-02-06 21:50 | 2026-02-10 11:40 | 12 | No |   | sslvpn\_login\_permission\_denied |
| tjohnston | Yes | Tuan Johnston | On | 36 | 2026-02-06 20:01 | 2026-02-10 09:20 | 14 | No | Not counted: 3 failed logins from the holder's own address 203.0.113.91. | sslvpn\_login\_permission\_denied |
| accounting | No |   |   | 36 | 2026-02-06 20:08 | 2026-02-10 10:53 | 12 | No |   | sslvpn\_login\_unknown\_user |
| admin | No |   |   | 36 | 2026-02-06 21:16 | 2026-02-10 09:14 | 14 | No |   | sslvpn\_login\_unknown\_user |
| administrator | No |   |   | 36 | 2026-02-06 21:36 | 2026-02-10 09:50 | 13 | No |   | sslvpn\_login\_unknown\_user |
| backup | No |   |   | 36 | 2026-02-06 20:38 | 2026-02-10 10:22 | 14 | No |   | sslvpn\_login\_unknown\_user |
| catalog | No |   |   | 37 | 2026-02-06 19:56 | 2026-02-10 11:46 | 13 | No |   | sslvpn\_login\_unknown\_user |
| circ | No |   |   | 37 | 2026-02-06 21:27 | 2026-02-10 11:44 | 12 | No |   | sslvpn\_login\_unknown\_user |
| circulation | No |   |   | 36 | 2026-02-06 20:04 | 2026-02-10 09:07 | 12 | No |   | sslvpn\_login\_unknown\_user |
| copier | No |   |   | 36 | 2026-02-06 20:17 | 2026-02-10 10:26 | 13 | No |   | sslvpn\_login\_unknown\_user |
| director | No |   |   | 36 | 2026-02-06 19:25 | 2026-02-10 11:10 | 12 | No |   | sslvpn\_login\_unknown\_user |
| fortinet | No |   |   | 36 | 2026-02-06 21:32 | 2026-02-10 09:57 | 13 | No |   | sslvpn\_login\_unknown\_user |
| frontdesk | No |   |   | 36 | 2026-02-06 19:33 | 2026-02-10 10:16 | 14 | No |   | sslvpn\_login\_unknown\_user |
| guest | No |   |   | 36 | 2026-02-06 20:32 | 2026-02-10 10:25 | 13 | No |   | sslvpn\_login\_unknown\_user |
| helpdesk | No |   |   | 37 | 2026-02-06 20:45 | 2026-02-10 11:52 | 13 | No |   | sslvpn\_login\_unknown\_user |
| hr | No |   |   | 37 | 2026-02-06 19:52 | 2026-02-10 11:34 | 13 | No |   | sslvpn\_login\_unknown\_user |
| info | No |   |   | 36 | 2026-02-06 20:06 | 2026-02-10 10:41 | 13 | No |   | sslvpn\_login\_unknown\_user |
| intern | No |   |   | 36 | 2026-02-06 20:35 | 2026-02-10 10:37 | 13 | No |   | sslvpn\_login\_unknown\_user |
| it | No |   |   | 36 | 2026-02-06 21:13 | 2026-02-10 09:59 | 12 | No |   | sslvpn\_login\_unknown\_user |
| itadmin | No |   |   | 36 | 2026-02-06 19:40 | 2026-02-10 10:12 | 14 | No |   | sslvpn\_login\_unknown\_user |
| kiosk | No |   |   | 36 | 2026-02-06 20:11 | 2026-02-10 10:55 | 12 | No |   | sslvpn\_login\_unknown\_user |
| librarian | No |   |   | 36 | 2026-02-06 20:23 | 2026-02-10 10:20 | 13 | No |   | sslvpn\_login\_unknown\_user |
| library | No |   |   | 36 | 2026-02-06 21:05 | 2026-02-10 10:29 | 11 | No |   | sslvpn\_login\_unknown\_user |
| netadmin | No |   |   | 37 | 2026-02-06 19:31 | 2026-02-10 11:36 | 14 | No |   | sslvpn\_login\_unknown\_user |
| office | No |   |   | 37 | 2026-02-06 21:20 | 2026-02-10 11:54 | 13 | No |   | sslvpn\_login\_unknown\_user |
| payroll | No |   |   | 36 | 2026-02-06 20:52 | 2026-02-10 09:32 | 14 | No |   | sslvpn\_login\_unknown\_user |
| printer | No |   |   | 37 | 2026-02-06 20:47 | 2026-02-10 11:49 | 13 | No |   | sslvpn\_login\_unknown\_user |
| reception | No |   |   | 36 | 2026-02-06 20:43 | 2026-02-10 11:21 | 13 | No |   | sslvpn\_login\_unknown\_user |
| reference | No |   |   | 36 | 2026-02-06 20:14 | 2026-02-10 10:09 | 12 | No |   | sslvpn\_login\_unknown\_user |
| remote | No |   |   | 36 | 2026-02-06 19:39 | 2026-02-10 09:10 | 13 | No |   | sslvpn\_login\_unknown\_user |
| root | No |   |   | 37 | 2026-02-06 19:58 | 2026-02-10 11:30 | 14 | No |   | sslvpn\_login\_unknown\_user |
| scan | No |   |   | 37 | 2026-02-06 21:09 | 2026-02-10 11:24 | 13 | No |   | sslvpn\_login\_unknown\_user |
| scanner | No |   |   | 36 | 2026-02-06 19:28 | 2026-02-10 09:30 | 11 | No |   | sslvpn\_login\_unknown\_user |
| service | No |   |   | 37 | 2026-02-06 20:28 | 2026-02-10 11:26 | 12 | No |   | sslvpn\_login\_unknown\_user |
| sql | No |   |   | 36 | 2026-02-06 21:00 | 2026-02-10 10:33 | 13 | No |   | sslvpn\_login\_unknown\_user |
| sslvpn | No |   |   | 36 | 2026-02-06 20:51 | 2026-02-10 09:05 | 13 | No |   | sslvpn\_login\_unknown\_user |
| support | No |   |   | 36 | 2026-02-06 21:44 | 2026-02-10 09:48 | 12 | No |   | sslvpn\_login\_unknown\_user |
| sysadmin | No |   |   | 36 | 2026-02-06 19:44 | 2026-02-10 10:58 | 13 | No |   | sslvpn\_login\_unknown\_user |
| temp | No |   |   | 36 | 2026-02-06 19:49 | 2026-02-10 10:35 | 13 | No |   | sslvpn\_login\_unknown\_user |
| test | No |   |   | 37 | 2026-02-06 20:40 | 2026-02-10 11:28 | 12 | No |   | sslvpn\_login\_unknown\_user |
| test1 | No |   |   | 36 | 2026-02-06 21:30 | 2026-02-10 09:12 | 12 | No |   | sslvpn\_login\_unknown\_user |
| training | No |   |   | 36 | 2026-02-06 20:33 | 2026-02-10 09:03 | 13 | No |   | sslvpn\_login\_unknown\_user |
| user | No |   |   | 36 | 2026-02-06 19:47 | 2026-02-10 09:44 | 13 | No |   | sslvpn\_login\_unknown\_user |
| volunteer | No |   |   | 37 | 2026-02-06 21:54 | 2026-02-10 11:42 | 13 | No |   | sslvpn\_login\_unknown\_user |
| vpn | No |   |   | 36 | 2026-02-06 21:48 | 2026-02-10 09:18 | 12 | No |   | sslvpn\_login\_unknown\_user |
| vpnuser | No |   |   | 36 | 2026-02-06 19:22 | 2026-02-10 09:22 | 13 | No |   | sslvpn\_login\_unknown\_user |
| webmaster | No |   |   | 36 | 2026-02-06 21:02 | 2026-02-10 10:45 | 13 | No |   | sslvpn\_login\_unknown\_user |

**Sheet: Addresses**

| Address | Country (firewall lookup) | What it did | Failed VPN logins | Successful VPN logins | Catalog attacks blocked by IPS | Catalog attacks recorded, not blocked | Other requests to the catalog | Tool downloads served | Total events | First seen (Eastern) | Last seen (Eastern) | Log reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 198.18.122.77 | United States | BREAK-IN: first login as mcarlson. VPN password guessing on 51 usernames. | 159 | 1 | 0 | 0 | 0 | 0 | 160 | 2026-02-06 19:31 | 2026-02-10 11:30 | fw01\_sslvpn\_events.log: tunnel 1184216155 and 159 failed-login lines, 105 to 2224 |
| 198.19.44.17 | Netherlands | BREAK-IN: first visit as mcarlson (files, desktop). | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2026-02-08 02:47 | 2026-02-08 03:41 | fw01\_sslvpn\_events.log: tunnel 1184216476 |
| 198.18.203.58 | United States | BREAK-IN: second visit as mcarlson (files, desktop), then 2 more tries after the account was disabled. | 2 | 1 | 0 | 0 | 0 | 0 | 3 | 2026-02-10 01:13 | 2026-02-10 09:27 | fw01\_sslvpn\_events.log: tunnel 1184216566 and 2 failed-login lines, 2161 to 2162 |
| 198.18.250.30 | Netherlands | Served the scanning tool ns.exe that the intruder downloaded to TLC-RDS01. Outbound connection: block in both directions. | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2026-02-08 03:19 | 2026-02-08 03:19 | fw01\_traffic\_vpnpool\_rds01.log: session 48492771 |
| 198.18.7.19 | Singapore | VPN password guessing on 51 usernames. | 144 | 0 | 0 | 0 | 0 | 0 | 144 | 2026-02-06 20:06 | 2026-02-10 11:49 | fw01\_sslvpn\_events.log: 144 failed-login lines, 122 to 2231 |
| 198.18.7.44 | Singapore | VPN password guessing on 48 usernames. | 112 | 0 | 0 | 0 | 0 | 0 | 112 | 2026-02-07 15:44 | 2026-02-10 11:57 | fw01\_sslvpn\_events.log: 112 failed-login lines, 568 to 2234 |
| 198.18.61.130 | Brazil | VPN password guessing on 50 usernames. | 150 | 0 | 0 | 0 | 0 | 0 | 150 | 2026-02-06 19:25 | 2026-02-10 11:52 | fw01\_sslvpn\_events.log: 150 failed-login lines, 102 to 2232 |
| 198.18.90.5 | Vietnam | VPN password guessing on 49 usernames. | 134 | 0 | 0 | 0 | 0 | 0 | 134 | 2026-02-07 03:31 | 2026-02-09 22:45 | fw01\_sslvpn\_events.log: 134 failed-login lines, 287 to 1896 |
| 198.18.122.91 | United States | VPN password guessing on 51 usernames. | 153 | 0 | 0 | 0 | 0 | 0 | 153 | 2026-02-06 19:22 | 2026-02-10 11:36 | fw01\_sslvpn\_events.log: 153 failed-login lines, 101 to 2226 |
| 198.19.14.201 | France | VPN password guessing on 53 usernames. | 158 | 0 | 0 | 0 | 0 | 0 | 158 | 2026-02-06 19:44 | 2026-02-10 11:24 | fw01\_sslvpn\_events.log: 158 failed-login lines, 111 to 2218 |
| 198.19.80.33 | Canada | VPN password guessing on 47 usernames. | 114 | 0 | 0 | 0 | 0 | 0 | 114 | 2026-02-06 19:39 | 2026-02-09 10:54 | fw01\_sslvpn\_events.log: 114 failed-login lines, 109 to 1617 |
| 198.19.133.9 | United States | VPN password guessing on 50 usernames. | 111 | 0 | 0 | 0 | 0 | 0 | 111 | 2026-02-08 06:08 | 2026-02-10 11:05 | fw01\_sslvpn\_events.log: 111 failed-login lines, 912 to 2209 |
| 198.19.201.66 | Poland | VPN password guessing on 49 usernames. | 159 | 0 | 0 | 0 | 0 | 0 | 159 | 2026-02-06 19:40 | 2026-02-10 11:42 | fw01\_sslvpn\_events.log: 159 failed-login lines, 110 to 2228 |
| 198.51.100.23 | Netherlands | VPN password guessing on 51 usernames. | 162 | 0 | 0 | 0 | 0 | 0 | 162 | 2026-02-06 19:28 | 2026-02-10 11:44 | fw01\_sslvpn\_events.log: 162 failed-login lines, 104 to 2229 |
| 198.51.100.61 | Netherlands | VPN password guessing on 29 usernames. | 44 | 0 | 0 | 0 | 0 | 0 | 44 | 2026-02-06 19:49 | 2026-02-07 21:32 | fw01\_sslvpn\_events.log: 44 failed-login lines, 114 to 699 |
| 198.51.100.148 | Germany | VPN password guessing on 53 usernames. Attacks on the catalog server: PHPUnit code execution (21). | 162 | 0 | 21 | 0 | 4 | 0 | 187 | 2026-02-06 05:42 | 2026-02-10 10:37 | fw01\_sslvpn\_events.log: 162 failed-login lines, 113 to 2196; fw01\_ips.log: serials 1402126121 to 1402130200; opac01\_access\_filtered.log: 4 entries |
| 198.51.100.202 | Germany | VPN password guessing on 52 usernames. | 172 | 0 | 0 | 0 | 0 | 0 | 172 | 2026-02-06 20:01 | 2026-02-10 11:54 | fw01\_sslvpn\_events.log: 172 failed-login lines, 119 to 2233 |
| 198.18.33.12 | United States | Attacks on the catalog server: Log4j code execution (34). | 0 | 0 | 34 | 0 | 5 | 0 | 39 | 2026-02-06 14:14 | 2026-02-09 13:14 | fw01\_ips.log: serials 1402126572 to 1402129232; opac01\_access\_filtered.log: 5 entries |
| 198.18.145.220 | China | Attacks on the catalog server: ThinkPHP code execution (17), PHPUnit code execution (12). | 0 | 0 | 29 | 0 | 7 | 0 | 36 | 2026-02-06 13:34 | 2026-02-09 22:12 | fw01\_ips.log: serials 1402126292 to 1402129693; opac01\_access\_filtered.log: 7 entries |
| 198.18.177.3 | India | Attacks on the catalog server: PHPUnit code execution (16). | 0 | 0 | 16 | 0 | 2 | 0 | 18 | 2026-02-05 12:43 | 2026-02-07 20:51 | fw01\_ips.log: serials 1402125312 to 1402128276; opac01\_access\_filtered.log: 2 entries |
| 198.19.9.40 | Netherlands | Attacks on the catalog server: SQL injection (27). | 0 | 0 | 27 | 0 | 5 | 0 | 32 | 2026-02-05 22:34 | 2026-02-07 09:40 | fw01\_ips.log: serials 1402125765 to 1402127942; opac01\_access\_filtered.log: 5 entries |
| 198.19.66.118 | United States | Attacks on the catalog server: password file requests (8). | 0 | 0 | 0 | 8 | 2 | 0 | 10 | 2026-02-08 15:27 | 2026-02-08 15:28 | fw01\_ips.log: serials 1402128505 to 1402128738; opac01\_access\_filtered.log: 10 entries |
| 198.19.171.25 | Bulgaria | Attacks on the catalog server: Log4j code execution (9), password file requests (5). | 0 | 0 | 9 | 5 | 6 | 0 | 20 | 2026-02-06 03:50 | 2026-02-08 12:55 | fw01\_ips.log: serials 1402126042 to 1402128484; opac01\_access\_filtered.log: 11 entries |
| 198.19.230.14 | United Kingdom | Attacks on the catalog server: SQL injection (14). | 0 | 0 | 14 | 0 | 4 | 0 | 18 | 2026-02-05 07:46 | 2026-02-10 00:06 | fw01\_ips.log: serials 1402125279 to 1402129760; opac01\_access\_filtered.log: 4 entries |
| 198.51.100.87 | Indonesia | Attacks on the catalog server: ThinkPHP code execution (11). | 0 | 0 | 11 | 0 | 3 | 0 | 14 | 2026-02-07 18:26 | 2026-02-08 16:34 | fw01\_ips.log: serials 1402127966 to 1402128858; opac01\_access\_filtered.log: 3 entries |

## Incident\_Report\_26-0093.docx

[Open the file](output/Incident_Report_26-0093.docx) · Word document, 50 KB

Account mcarlson, ticket 26-0093. Report under ADM-14, section 5. Prepared by Kyle Hernandez, Network Support Specialist, for Ronald Cunningham, Director. Evidence runs from 2026-02-05 00:00 to 2026-02-10 12:00. All times are Eastern, 24-hour clock.

#### 5.1 Summary

**This was a breach, Level 3 of 4.** On February 8 and 10, 2026 an outsider signed in three times to our remote access service (the VPN, which lets staff work from outside the office) with the password of Mei Carlson, Circulation Supervisor at Alder Creek District Library. The logins did not come from her. A password was enough because the second sign-in step on her account, a code from her phone, was removed on January 22 when the phone was replaced and was never put back.

**What was opened.** The intruder opened 24 files. Four hold personal data, all of it Alder Creek’s, 7,488 records in total. The amount of data sent out matches whole files, so treat all four as copied.

| **File**                          | **Whose data** | **Records** | **What it holds**                                                            |
|-----------------------------------|----------------|-------------|------------------------------------------------------------------------------|
| Patron_Export_2025-12-31.csv      | Patrons        | 6,842       | Name, address, phone, email, date of birth, card number                      |
| Expired_Cards_2025-12.csv         | Patrons        | 418         | Name, card number, expiry date, email                                        |
| Collections_Referral_2026-01.xlsx | Patrons        | 214         | Name, address, phone, date of birth, **driver license number**, balance owed |
| Staff_Contact_List.xlsx           | Employees      | 14          | Name, home address, home phone, emergency contact                            |

**What was not reached.** The intruder did not get into the library system that holds patron, item and loan records for all member libraries (the ILS). Nor did the intruder open any other library’s folder, the backups or the public catalog server.

**Is it over?** The intruder’s access ended at 07:52 on Tuesday, February 10, when Selam Washington disabled the account. The intruder tried the account twice more that morning and was refused. Outsiders were still guessing passwords on other accounts when our logs end at 12:00 that day. None of those guesses had worked.

**The public catalog** was attacked 174 times in the same days by nine outside addresses. No attack succeeded.

**Decisions needed from the Director**

1.  With counsel: whether to send letters to the people in the four files. The 214 records that hold a name and driver license number together come first.

2.  Send this report to the insurance carrier by **Friday, February 13, 07:40**, and ask whether they want the affected server copied before we clean it.

3.  Approve a rule that no account uses the VPN without the second sign-in step. This ends the exemption for the Hollis Township desk account.

4.  Agree with Amy Whitfield that old patron files come off the shared drive.

#### 5.2 Classification

**Level 3.** Personal data was opened, and all of it belongs to one member library, Alder Creek.

It is not Level 4. The intruder tried the folders of the other six libraries and the Cooperative office and was denied on all seven. The ILS, the catalog and the domain controller (the server that checks passwords) were neither taken over nor put out of service.

| **Event**                                                                                            | **Date and time**   | **Source**                            |
|------------------------------------------------------------------------------------------------------|---------------------|---------------------------------------|
| First hostile activity of any kind: an attack on the public catalog, separate from this breach (5.6) | 2026-02-05 07:46:32 | IPS log, incident 1402125279          |
| First hostile activity in this breach: first VPN password guess                                      | 2026-02-06 19:22:07 | VPN log line 101, from 198.18.122.91  |
| First unauthorized access                                                                            | 2026-02-08 00:36:41 | VPN log, tunnel 1184216155            |
| Last unauthorized access ended                                                                       | 2026-02-10 02:04:21 | VPN log, tunnel 1184216566            |
| Discovery                                                                                            | 2026-02-10 07:40    | Ticket 26-0093                        |
| Containment: account disabled                                                                        | 2026-02-10 07:52:16 | Windows log, TLC-DC01 record 88424178 |

From first access to discovery took 55 hours 3 minutes. Discovery to containment took 12 minutes.

##### Notice under ADM-14 section 4

| **Who**                 | **Required**                                       | **Status**                                                       |
|-------------------------|----------------------------------------------------|------------------------------------------------------------------|
| Director, TLC           | Same business day, by phone                        | Done by phone, morning of 2026-02-10                             |
| Director, Alder Creek   | One business day by phone, then the written report | Phone done, morning of 2026-02-10. Report to be sent when issued |
| Cyber insurance carrier | 72 hours, with the written report                  | **Open. Due 2026-02-13 07:40**                                   |
| Board chair             | Level 4 only                                       | Not required                                                     |

##### How sources are cited

| **In this report** | **File and reference**                                                                                   |
|--------------------|----------------------------------------------------------------------------------------------------------|
| VPN log            | fw01_sslvpn_events.log, tunnel ID. Failed logins all carry tunnel ID 0, so they are cited by line number |
| Traffic log        | fw01_traffic_vpnpool_rds01.log, session ID                                                               |
| Windows log        | windows_security_events_utc.csv, computer and event record ID. Times converted from UTC                  |
| IPS log            | fw01_ips.log, incident serial number. The IPS is the firewall’s attack filter in front of the catalog    |
| Web log            | opac01_access_filtered.log, time stamp                                                                   |

#### 5.3 Timeline

Main events only. The Timeline sheet of the evidence workbook lists every significant action.

| **Date and time**                | **Event**                                                                                                               | **Source**                                                      |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| 02-06 19:22:07                   | Password guessing against the VPN begins.                                                                               | VPN log line 101                                                |
| 02-06 21:23:44 to 02-07 23:47:49 | 12 wrong passwords tried on mcarlson, from 7 addresses.                                                                 | VPN log lines 153 to 747; TLC-DC01 records 88413928 to 88417069 |
| 02-08 00:36:41                   | **First login as mcarlson,** from 198.18.122.77. Signed out after 5 seconds.                                            | VPN log, tunnel 1184216155                                      |
| 02-08 02:47:09                   | **First visit begins,** from 198.19.44.17.                                                                              | VPN log, tunnel 1184216476                                      |
| 02-08 02:49:08                   | Scan of the server network. Only the file server and the remote desktop server answer.                                  | Traffic log, sessions 48397317 to 48487627                      |
| 02-08 02:53:52 to 02:54:29       | Seven other folders tried. All denied.                                                                                  | TLC-FS01 records 51733442 to 51733584                           |
| 02-08 02:55:42 to 03:10:44       | **19 files opened,** three with personal data.                                                                          | TLC-FS01 records 51733688 to 51734410                           |
| 02-08 03:14:20                   | Desktop opened on TLC-RDS01, the remote desktop server.                                                                 | TLC-RDS01 record 20923589                                       |
| 02-08 03:19:12                   | Scanning tool ns.exe downloaded from 198.18.250.30.                                                                     | TLC-RDS01 record 20923875; traffic session 48492771             |
| 02-08 03:20:15 to 03:22:42       | ILS and backup networks scanned. All 234 probes denied.                                                                 | Traffic log, sessions 48493331 to 48778966                      |
| 02-08 03:28:07 to 03:29:58       | Six guesses at two powerful accounts on the file server. All failed.                                                    | TLC-FS01 records 51734484 to 51734623                           |
| 02-08 03:41:56                   | First visit ends after 54 min 47 s.                                                                                     | VPN log, tunnel 1184216476                                      |
| 02-10 01:13:35                   | **Second visit begins,** from 198.18.203.58.                                                                            | VPN log, tunnel 1184216566                                      |
| 02-10 01:16:42 to 01:24:17       | **8 files opened,** two with personal data. One is the file with driver license numbers (01:20:11).                     | TLC-FS01 records 51736638 to 51736838                           |
| 02-10 01:33:17 to 01:40:03       | Tries to create an account, to become administrator, and to guess Selam Washington’s password. No sign that any worked. | TLC-RDS01 records 20926983 to 20927207                          |
| 02-10 01:45:20 to 01:47:56       | Tries to connect to the ILS database, catalog and ILS servers. All denied.                                              | Traffic log, sessions 48938228, 48939454, 48941703              |
| 02-10 02:04:21                   | Second visit ends after 50 min 46 s.                                                                                    | VPN log, tunnel 1184216566                                      |
| 02-10 07:40                      | Discovery by Selam Washington.                                                                                          | Ticket 26-0093                                                  |
| 02-10 07:52:16                   | **Account mcarlson disabled.**                                                                                          | TLC-DC01 record 88424178                                        |
| 02-10 09:26:08 and 09:27:31      | Intruder tries mcarlson again from 198.18.203.58. Refused, account disabled.                                            | VPN log lines 2161, 2162; TLC-DC01 records 88424540, 88424546   |

#### 5.4 How access was gained

**Account:** mcarlson. **Method:** VPN login with the correct password. **Control that was missing:** the second sign-in step (FortiToken).

##### What the logs show

- From 2026-02-06 19:22:07 outsiders tried 54 usernames against the VPN. Of these, 9 are real VPN accounts and 45 are not. By the first break-in there had been 626 failed tries, 12 of them on mcarlson.

- The login at 2026-02-08 00:36:41 came from 198.18.122.77. That same address made 159 of the failed guesses.

- The token on mcarlson was removed on 2026-01-22 (ticket 26-0061) and no new one was assigned. The account stayed active on the VPN with a password only, for 17 days before the first break-in.

- The guessing was slow. No username was tried more than twice in any 30 minutes. No account lockout (event 4740) appears in the export. Nothing in the ticket or the exports shows that an alert was sent.

> **Conclusion.** The intruder most likely found the password by guessing. The logs cannot show whether it was a common password or one already known from another site. With the token in place, the password alone would not have opened the VPN.

##### Other accounts

All 26 successful VPN logins in the period were checked. Three are the intruder’s. The other 23 come from known addresses. They include three by Ronald Cunningham from Phoenix (203.0.113.140) and one by the ILS vendor, from its usual address and in its maintenance window.

#### 5.5 What was reached

##### Accounts and servers

| **Reached**                      | **What the intruder did there**                                                                               | **Source**                                          |
|----------------------------------|---------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| Account mcarlson                 | Used three times, with its normal rights only                                                                 | VPN log, tunnels 1184216155, 1184216476, 1184216566 |
| TLC-FS01, file server            | Opened 24 different files in the AlderCreek and Common folders. Nothing shows a file being changed or deleted | Traffic sessions 48488772, 48930652                 |
| TLC-RDS01, remote desktop server | Two desktop sessions. Ran commands, downloaded and ran a network scanner                                      | Traffic sessions 48492033, 48934913                 |

##### Files holding personal data

[TABLE]

These are records, not people. One person can appear in more than one file. ADM-14 treats patron records as confidential under MCL 397.601 to 397.606.

**Name with an identity number (ADM-14 section 4).** One opened file holds names together with driver license numbers: Collections_Referral_2026-01.xlsx, 214 records. The share listing shows no Social Security number, state ID number or financial account number in any file opened.

> **Conclusion.** The files were copied, not only viewed. On the first visit the server sent 15,645,573 bytes and the 19 files opened total 15,000,550. On the second it sent 1,707,499 bytes and the 8 files total 1,637,104.

##### Other files opened, no personal data listed

Twenty more files were opened. The listing shows no personal data in them. The two desk schedules do show first names and shifts.

| **Board**                       | Board_Packet_2025-11.pdf, Board_Packet_2025-12.pdf, Board_Packet_2026-01.pdf, Budget_FY2026_adopted.xlsx                                                         |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Circulation**                 | Circ_Desk_Manual_v7.docx, Damaged_Items_2025.xlsx, Fine_Schedule_2026.pdf, ILL_Log_2025.xlsx, Self_Check_Reset_Steps.docx                                        |
| **Collections, Patron_Exports** | Collections_Procedure.docx, README_export_steps.txt                                                                                                              |
| **Staff**                       | Schedule_2026-01.xlsx, Schedule_2026-02.xlsx, Training_Log_2025.xlsx                                                                                             |
| **Common**                      | Item_Type_Codes.xlsx, Remote_Desktop_Quick_Guide.pdf, Support_Contacts.docx, VPN_Setup_Guide.pdf, Directors_Minutes_2025-12.docx, Directors_Minutes_2026-01.docx |

##### Mei Carlson’s own work, not counted

Mei opened personal-data files herself in the same days: Patron_Export_2025-12-31.csv, Collections_Referral_2025-10.xlsx and Collections_Referral_2026-01.xlsx on February 6, and Collections_Referral_2025-07.xlsx on February 9. Those came from her desk (10.31.4.22) or her home VPN session (tunnel 1184208864). The intruder did not open the 2025-07 or 2025-10 referral files.

##### What was not reached

**The ILS was not reached.** The evidence:

- The firewall denied every attempt on the ILS network: 117 probes on 2026-02-08 (traffic sessions 48493331 to 48627657) and the two connection attempts on 2026-02-10 (48938228, 48941703).

- The only allowed route from TLC-RDS01 to the ILS is tcp/8443. No such session was open during either visit. The last one before the first visit ended 2026-02-07 19:17:20 (48377722) and the next began 2026-02-08 13:19:10 (48796729). Around the second visit they are 2026-02-09 20:42:32 (48907869) and 2026-02-10 06:51:56 (48968712).

- The ILS program was never started in the intruder’s desktop sessions (Windows log, TLC-RDS01, process events).

- ILS activity during the first visit belongs to the vendor’s own VPN session, tunnel 1184210512 (sessions 48391545, 48490529).

Patron_Export_2025-12-31.csv is a patron extract that had been saved on the file server. Alder Creek patron data was taken from that file, not from the ILS.

| **Also not reached**                                    | **Evidence**                                                                                                                                                |
|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Folders of the other six libraries and StaffOnly_TLC    | All 7 attempts denied: TLC-FS01 records 51733442, 51733458, 51733468, 51733472, 51733505, 51733550, 51733584                                                |
| Four other personal-data files in the AlderCreek folder | No open event in an intruder session: Collections_Referral_2025-07 (188 records) and 2025-10 (203), Patron_Export_2025-06-30 (6,703) and 2025-09-30 (6,791) |
| Backup server TLC-BK01                                  | All 117 probes of the backup network denied: traffic sessions 48629224 to 48778966                                                                          |
| Catalog server TLC-OPAC01, from inside                  | One SSH attempt, denied: traffic session 48939454                                                                                                           |
| Administrator rights                                    | No administrator logon by the intruder, no account-created (4720) and no group-change (4732) event in the export                                            |

#### 5.6 What was tried and failed

##### By the intruder, once inside

| **Attempt**                                        | **Count** | **Result**                                    | **Source**                                              |
|----------------------------------------------------|-----------|-----------------------------------------------|---------------------------------------------------------|
| Scan of the server network from the VPN            | 78        | 76 denied. 2 answered: TLC-FS01 and TLC-RDS01 | Traffic sessions 48397317 to 48487627                   |
| Scan of the ILS and backup networks from TLC-RDS01 | 234       | All denied                                    | Traffic sessions 48493331 to 48778966                   |
| Guess the file server’s administrator password     | 4         | Wrong password                                | TLC-FS01 records 51734484, 51734533, 51734553, 51734556 |
| Guess the backup account password (svc-backup)     | 2         | Wrong password                                | TLC-FS01 records 51734608, 51734623                     |
| Guess domain administrator swashington             | 3         | Wrong password                                | TLC-RDS01 records 20927132, 20927197, 20927207          |
| Create local account helpdesk2                     | 1         | No created event follows                      | TLC-RDS01 records 20926983, 20927035                    |
| Make mcarlson a local administrator                | 1         | No change event follows                       | TLC-RDS01 records 20927053, 20927062                    |
| SSH to TLC-ILSDB01, TLC-OPAC01, TLC-ILS01          | 3         | Denied                                        | Traffic sessions 48938228, 48939454, 48941703           |
| Sign in again after the account was disabled       | 2         | Refused                                       | TLC-DC01 records 88424540, 88424546                     |

##### By others from outside: VPN password guessing

- Outsiders made **1,936 failed logins** on 54 usernames. 1,934 came from 14 addresses that were guessing. The other 2 are the intruder’s tries after containment.

- The nine real accounts took 304 of them: swashington and dfriedman 37 each; awhitfield, iherrera, khernandez, lkim, rcunningham and tjohnston 36 each; mcarlson 14.

- Only mcarlson was entered. The domain controller shows no correct password from any guessing address on another account.

- Five more failed logins are staff mistyping from their own addresses: tjohnston 3, lkim 1, hollis-circ 1. They are not counted as hostile.

- 93 of the failures came after the account was disabled. The last is at 2026-02-10 11:57:58, two minutes before the export ends (VPN log line 2234).

##### By others from outside: the public catalog

**No attack request succeeded.** The IPS logged 174 hits on TLC-OPAC01 from nine addresses, between 2026-02-05 07:46:32 and 2026-02-10 01:53:01.

| **Attack**                             | **Hits** | **IPS action**            | **Outcome**                                                              |
|----------------------------------------|----------|---------------------------|--------------------------------------------------------------------------|
| PHPUnit code execution                 | 49       | Blocked                   | Never reached the server                                                 |
| Log4j code execution                   | 43       | Blocked                   | Never reached the server                                                 |
| SQL injection                          | 41       | Blocked                   | Never reached the server                                                 |
| ThinkPHP code execution                | 28       | Blocked                   | Never reached the server                                                 |
| Request for the server’s password file | 13       | **Recorded, not blocked** | Reached the server, which refused all 13: 8 answered 400, 5 answered 404 |
| **Total**                              | **174**  | 161 blocked, 13 recorded  |                                                                          |

The 13 that got past the IPS came from 198.19.171.25 on 2026-02-06, 03:50:42 to 03:50:53 (IPS incidents 1402126042 to 1402126113), and 198.19.66.118 on 2026-02-08, 15:27:55 to 15:28:13 (1402128505 to 1402128738). The web log has a matching refusal for each.

The same nine addresses also made 38 ordinary requests. The public home page was returned 25 times. The other 13, for pages that do not exist, were answered 404.

One address, 198.51.100.148, both attacked the catalog (21 hits) and guessed VPN passwords (162 tries). Nothing else ties the catalog attacks to the break-in.

Patrons received 14 “service unavailable” answers from the catalog on 2026-02-08, 01:10:59 to 02:10:46. These fall in the vendor’s maintenance window and came before the intruder’s first visit. They are not part of the attack.

#### 5.7 Containment

##### Done

| **What**                                                            | **By**             | **When**                   |
|---------------------------------------------------------------------|--------------------|----------------------------|
| Account mcarlson disabled. No intruder session was open at the time | Selam Washington   | 2026-02-10 07:52:16        |
| Ronald Cunningham and Amy Whitfield told by phone                   | Cooperative office | 2026-02-10, morning        |
| Logs exported                                                       | Selam Washington   | 2026-02-10, 12:20 to 13:00 |
| Shared folders listed, with record counts                           | Donna Friedman     | 2026-02-10                 |

##### Still open

Status as given in the ticket on 2026-02-10. Numbers point to the recommendations in 5.8.

- No hostile address has been blocked. The 25 to block are on the Addresses sheet of the evidence workbook. (1)

- The intruder still knows Mei’s old password. Mei cannot use the shared folders or remote desktop until her account is safely restored. (2)

- The Hollis Township desk account, hollis-circ, can still use the VPN with a password only. No outsider had tried it by 12:00 on February 10. (3)

- The scanner ns.exe was saved on TLC-RDS01 and nothing records its removal. Whether account helpdesk2 exists must be checked on the server itself. (4)

- Logs before February 5 and after 12:00 on February 10 have not been reviewed. (5)

#### 5.8 Recommendations

Numbers 1 to 6 are for this week. None of the 13 needs a new system. Number 3 needs one hardware token.

| **No.** | **Action**                                                                                                                                                                                                                                                                                         | **Owner**                                       | **Due (2026)** | **Finding it answers**                                                                |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|----------------|---------------------------------------------------------------------------------------|
| 1       | Load the 25 addresses on the Addresses sheet into a firewall block list, inbound and outbound. Limit VPN logins to United States addresses. This would have stopped 1,511 of the 1,936 failed tries, but not the two break-in logins that came from US addresses, so it does not replace number 7. | Selam Washington                                | 02-12          | Guessing was still going on at 11:57:58 on 02-10 (5.6)                                |
| 2       | Before Mei’s account is turned back on: set a new password not used anywhere else, assign a new token and test it. Ask Mei to change the old password anywhere else she used it.                                                                                                                   | Kyle Hernandez                                  | 02-13          | Account ran without a token from 01-22 (5.4)                                          |
| 3       | Allow hollis-circ to use the VPN only from its own address, 203.0.113.187, now. Then give the desk a key-fob token, which needs no cell phone, and end the exemption (02-27).                                                                                                                      | Kyle Hernandez, with Latoya Kim for the library | 02-13          | Second account open to a password alone (5.7)                                         |
| 4       | On TLC-RDS01, after closing: take a full copy first, for the carrier. Then remove ns.exe, check that helpdesk2 does not exist and mcarlson is not an administrator, and run a full virus scan.                                                                                                     | Kyle Hernandez                                  | 02-13          | Unknown program run; two commands with no recorded result (5.5, 5.6)                  |
| 5       | Pull VPN, traffic and Windows logs for 01-22 to 02-04 and from 12:00 on 02-10, if still held. Look for mcarlson logins from any address but 192.0.2.88. Report the result to the Director and the carrier.                                                                                         | Kyle Hernandez                                  | 02-13          | 14 days without a token are not covered by the export (5.9)                           |
| 6       | Set the IPS signature Web.Server.Password.Files.Access to block, like the others.                                                                                                                                                                                                                  | Kyle Hernandez                                  | 02-13          | 13 catalog attacks passed the IPS (5.6)                                               |
| 7       | No token, no VPN. When a token is removed, take the account out of its VPN group in the same ticket and put it back when the new token works. Check the token column on the first Monday of each month.                                                                                            | Selam Washington                                | 02-20          | Token removed, account left active (5.4)                                              |
| 8       | Have the firewall email Selam and Kyle when a VPN login succeeds from an address not on the accounts list, or between 22:00 and 06:00. One of them looks at the VPN login list each working morning.                                                                                               | Kyle Hernandez                                  | 02-20          | Breach ran 55 hours before anyone saw it (5.2)                                        |
| 9       | Let TLC-RDS01 reach only the monitoring address 192.0.2.10 and named update servers on the internet. In these logs it used no other, apart from the intruder’s download.                                                                                                                           | Kyle Hernandez                                  | 02-20          | Scanner downloaded over open web access (5.5)                                         |
| 10      | Delete patron and collections files that are no longer needed from the AlderCreek folder, once retention rules are checked. Leave driver license numbers out of any file kept there. Then do the same for the other libraries (03-13).                                                             | Donna Friedman, with Amy Whitfield              | 02-27          | Eight personal-data files in one folder; four were opened (5.5)                       |
| 11      | Block the command prompt, PowerShell and unapproved programs for library accounts on TLC-RDS01, using Windows group policy. They need only the ILS program and Office there.                                                                                                                       | Selam Washington                                | 02-27          | Intruder ran commands and a scanner as an ordinary user (5.5)                         |
| 12      | Give Selam a separate administrator account for server work. Use the everyday one for VPN and email, without administrator rights.                                                                                                                                                                 | Selam Washington                                | 02-27          | Intruder listed the domain administrators, then guessed swashington three times (5.6) |
| 13      | Require passwords of at least 14 characters on all VPN accounts and refuse common ones.                                                                                                                                                                                                            | Selam Washington                                | 02-27          | Password found after 12 recorded wrong tries (5.4)                                    |

#### 5.9 Limits of the evidence

- **Dates covered.** The logs run from 2026-02-05 00:00 to 2026-02-10 12:00. The account had no token from 2026-01-22. Use of it between January 22 and February 4 cannot be ruled out from these files.

- **The password.** The logs do not show which passwords were tried or how the right one was learned.

- **Who it was.** Three addresses used the account. They are treated as one intruder because the account and the pattern are the same. The logs do not prove it. The country shown for an address is a lookup, not proof of where a person was.

- **Copying.** The server records that a file was opened for reading, not that it was saved. The finding that files were copied rests on the byte counts in 5.5.

- **Screen contents.** Nothing records what the intruder saw on the desktop or what the commands returned.

- **helpdesk2 and administrator rights.** The commands are logged and no success event follows. That is strong evidence they failed, but only a check on TLC-RDS01 settles it.

- **Traffic inside the server network** does not cross the firewall and is not logged. Contact from TLC-RDS01 to the file server or domain controller shows only in the Windows log.

- **File records** cover only the Members share and only the account mcarlson. Program records exist only for TLC-RDS01.

- **SSH attempts on February 10.** No program record shows what started them. They are assigned to the intruder because no one else had a desktop open on TLC-RDS01.

- **Catalog.** The web log export holds requests from addresses the IPS flagged, plus all errors. An attack the IPS missed, from another address, that did not cause an error would not appear.

- **Record counts** come from the share listing of 2026-02-10. The files were not opened to prepare this report.
