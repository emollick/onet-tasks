# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Scoria\_quote\_SL-2026-0417.pdf

[Open the file](inputs/Scoria_quote_SL-2026-0417.pdf) · PDF, 3 KB

```
Scoria Labs, Inc.
Sales. amy.graham@scorialabs.com
Quote SL-2026-0417
Customer
Rimrock Cooperative Technology Services, Billings, MT. Attn: Dana Bell
Date
April 2, 2026. Good through April 30, 2026
Product
Scoria Scanner 3.x, local install
Term
36 months from May 1, 2026. Price held for the term, billed yearly in advance
Item
Description
Qty
Unit
Per year
SC-BASE-2500
Base license: up to 2,500 live addresses a year, up
to 3 assessors
1
$7,200.00
$7,200.00
SC-ADD-500
Add-on block of 500 live addresses a year. Order as
many as you need
TBD
$850.00
per block
SC-ONB
Set-up day, remote: scan profiles, report templates,
field mapping. One-time, required with a new license
1
$1,200.00
$1,200.00
once
Terms
1. A live address is one that answers during a scan. Each address counts once per license year, however many times it is scanned.
The license year runs May 1 to April 30.
2. Add-on blocks are sold whole and can be added during the year at the same price. Scans stop at the licensed count until a block
is added.
3. Bench and lab networks of up to 64 addresses do not count.
4. Cloud sync is optional. The scanner is fully licensed and supported with it turned off.
5. Scoria checks its license online once every 30 days. No scan data is sent with the check.
Amy Graham, Account Executive
```

## TP-07\_tool\_trials\_rev3.docx

[Open the file](inputs/TP-07_tool_trials_rev3.docx) · Word document, 38 KB

#### TP-07 Trying out and adopting test tools

Rimrock Cooperative Technology Services. Security Testing. Revision 3, January 2026. Owner: Dana Bell. Approved: Judy Webb.

##### 1. When this applies

Any tool that will touch a member's network, before its first use there, and any paid tool before we renew or replace it. A new tool is run against the bench lab next to the tool it would replace.

##### 2. Running the trial

- Both tools scan every lab host, with the same accounts, in the same week, with safe checks on.

- One full run per tool is counted. Discarded runs are logged with the reason.

- Anything a tool reports that is on neither lab list is checked by hand and logged as REAL or FALSE.

##### 3. Scoring

The unit is one condition on one host. Several rows about the same condition on the same host count once, whatever the number of ports, versions or bulletins.

- Detected: the tool reports a known condition on the right host, rated Low or higher. Rows rated None or Note are inventory. They are not detections and not false positives, even where the text hints at the problem.

- False positive: a reported condition, Low or higher, that is on the Known fixed list or was checked by hand and logged FALSE.

- Unlisted but real: counts as a valid report. It does not change the detection rate this round. Propose it for the build sheet.

- Detection rate = known conditions detected / all known conditions. Work it out for High and for all severities, using our severity.

- False positive rate = false positives / everything reported Low or higher, both counted by condition.

- Underrated: a High on our list that the tool detects but rates no higher than Medium or Moderate. Where a tool has several rows, use its highest. List these; they carry no score.

##### 4. What a tool has to meet

|     | Measure                                      | Required                                               |
|-----|----------------------------------------------|--------------------------------------------------------|
| A   | Detection rate, High                         | 90% or better                                          |
| B   | Detection rate, all                          | 80% or better                                          |
| C   | False positive rate                          | 15% or lower                                           |
| D   | Scanning time for the whole lab, counted run | 4 hours or less                                        |
| E   | Lab devices knocked over                     | None, under the settings we would use at a member site |
| F   | Where results are kept                       | On our own equipment only                              |

If E or F is met only with a particular setting, that setting becomes mandatory and goes in the conditions of the decision.

##### 5. Decision

- Replace: meets A to F, finds more of the Highs than the current tool, and its three-year cost is no more than 25% above the current tool's.

- Run alongside: meets C to F and finds at least two Highs the current tool misses, but does not qualify to replace it.

- Decline: anything else.

Three-year cost takes in licenses, set-up, and any overlap with the outgoing tool. Use the member schedule for volumes, May to April, held flat for all three years.

A retest is done with the tool that produced the original findings. If we change tools, the old one stays licensed until its open retests are finished.

##### 6. What goes to the general manager

- Scoring workbook. Every known condition with each tool's result and the export row that supports it, the false positives, the unlisted items, the rates, and the cost comparison.

- Decision memo, two pages at most, written for someone who does not run the tools: the decision, results against A to F for both tools, cost, conditions of use, and dates to act on. For every High the chosen tool misses, the memo says how we will check for it by hand.

##### Revision history

Rev 1, March 2023, first issue. Rev 2, October 2024, added section 3 after the last scanner comparison turned into an argument about row counts. Rev 3, January 2026, added E after the hut UPS incident and F at members' request.

## Tarnwell\_renewal\_quote\_TQ-61840.pdf

[Open the file](inputs/Tarnwell_renewal_quote_TQ-61840.pdf) · PDF, 3 KB

```
Tarnwell Security Software
Renewals desk. eross@tarnwellsecurity.com
Renewal quote TQ-61840
Customer
Rimrock Cooperative Technology Services, Billings, MT. Attn: Dana Bell
Date
March 24, 2026
Product
Tarnwell Assessor 9.x, named assessor license, unlimited addresses
Current term
May 1, 2025 to April 30, 2026
Item
Description
Qty
Unit
Amount
TA-PRO-12
Renewal year 1, May 1, 2026 to April 30, 2027.
Named assessors: N. Pruitt, I. Nguyen
2
$3,990.00
$7,980.00
TA-PRO-12
Renewal year 2. Year 1 price plus 5%
2
$4,189.50
$8,379.00
TA-PRO-12
Renewal year 3. Year 2 price plus 5%
2
$4,398.98
$8,797.95
TA-BRG-90
Option instead of renewal: 90-day bridge extension,
May 1 to July 29, 2026, both named assessors
1
$1,150.00
$1,150.00
Terms
1. The license renews for 12 months on April 30, 2026 unless we have written notice of non-renewal by April 20, 2026.
2. The bridge extension is ordered with the notice of non-renewal. It does not renew.
3. Year 2 and year 3 prices are shown for planning and are billed each year in advance. Amounts are rounded per line, not per unit.
4. Scan results already on your equipment stay readable after the license ends. New scans need a live license.
Edward Ross, Renewals
```

## lab\_build\_sheet.xlsx

[Open the file](inputs/lab_build_sheet.xlsx) · Excel workbook, 13 KB

**Sheet: Hosts**

| Test lab build sheet: hosts |   |   |   |   |
|---|---|---|---|---|
| Bench network 10.77.20.0/24. Isolated, no route to office or members. Windows and Linux hosts patched to March 2026 unless the Known conditions tab says otherwise. |   |   |   |   |
| IP | Name | Platform | Stands in for | Scan account |
| 10.77.20.1 | LAB-FW01 | Edge firewall appliance, vendor OS 7.2 | Firewall / gateway | n/a |
| 10.77.20.10 | LAB-DC01 | Windows Server 2016 | Domain controller, DNS | lab\\svc-scan |
| 10.77.20.11 | LAB-FS01 | Windows Server 2012 R2 | File server | lab\\svc-scan |
| 10.77.20.12 | LAB-APP01 | Windows Server 2019 | Member billing app (Tomcat) | lab\\svc-scan |
| 10.77.20.13 | LAB-SQL01 | Windows Server 2019 / SQL Server 2017 | Billing database | lab\\svc-scan |
| 10.77.20.20 | LAB-WEB01 | Ubuntu 22.04 LTS | Member portal, public site | svc-scan (key) |
| 10.77.20.21 | LAB-WEB02 | Rocky Linux 8 | Intranet, work-order site | svc-scan (key) |
| 10.77.20.22 | LAB-LEG01 | CentOS 7 | Old outage map, file drops | svc-scan (pw) |
| 10.77.20.30 | LAB-WS01 | Windows 10 22H2 | Office workstation | lab\\svc-scan |
| 10.77.20.31 | LAB-WS02 | Windows 10 22H2, ESU enrolled | Dispatch workstation | lab\\svc-scan |
| 10.77.20.40 | LAB-SW01 | Managed access switch, 24 port | Substation-style switch | n/a |
| 10.77.20.41 | LAB-PRN01 | Network printer / MFP | Front office printer | n/a |
| 10.77.20.42 | LAB-UPS01 | UPS network management card (2014) | Comms hut UPS | n/a |

**Sheet: Known conditions**

| Known conditions |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each one was set up or left in place on purpose and confirmed by hand. Severity is ours, not a vendor's. |   |   |   |   |   |   |   |   |   |
| Ref | Host | IP | Port | Condition | Severity | Visible to | Set up | Last confirmed | By |
| K01 | LAB-FW01 | 10.77.20.1 | 443 | Admin page uses a self-signed certificate | Medium | Remote | 2025-09-16 | 2026-04-07 | NP |
| K02 | LAB-FW01 | 10.77.20.1 | 443 | TLS 1.0 and 1.1 still offered on admin page | Medium | Remote | 2025-09-16 | 2026-04-07 | TS |
| K03 | LAB-FW01 | 10.77.20.1 | 443 | Firewall admin page reachable from the user segment | Medium | Remote | 2025-09-16 | 2026-04-07 | TS |
| K04 | LAB-DC01 | 10.77.20.10 | 445 | Windows updates stale; last cumulative update is July 2025 | High | Authenticated | 2025-09-16 | 2026-04-07 | NP |
| K05 | LAB-DC01 | 10.77.20.10 | 389 | LDAP signing not required | Medium | Remote | 2025-09-16 | 2026-04-07 | TS |
| K06 | LAB-DC01 | 10.77.20.10 | 445 | Print Spooler service running on domain controller | Medium | Authenticated | 2025-09-16 | 2026-04-07 | TS |
| K07 | LAB-DC01 | 10.77.20.10 | 53 | DNS answers recursive queries from any segment | Low | Remote | 2025-09-16 | 2026-04-07 | NP |
| K08 | LAB-DC01 | 10.77.20.10 | 445 | Domain password policy: 6 character minimum, no lockout | High | Authenticated | 2025-09-16 | 2026-04-07 | TS |
| K09 | LAB-FS01 | 10.77.20.11 | 445 | Unsupported operating system (Server 2012 R2, no ESU) | High | Remote | 2025-09-16 | 2026-04-07 | TS |
| K10 | LAB-FS01 | 10.77.20.11 | 445 | SMBv1 enabled | High | Remote | 2025-09-16 | 2026-04-07 | NP |
| K11 | LAB-FS01 | 10.77.20.11 | 445 | SMB signing not required | Medium | Remote | 2025-09-16 | 2026-04-07 | TS |
| K12 | LAB-FS01 | 10.77.20.11 | 445 | Share 'Scans' readable without logging in | High | Remote | 2025-09-16 | 2026-04-07 | TS |
| K13 | LAB-FS01 | 10.77.20.11 | ICMP | Answers ICMP timestamp requests | Low | Remote | 2025-09-16 | 2026-04-07 | NP |
| K14 | LAB-APP01 | 10.77.20.12 | 8080, 8443 | Outdated Apache Tomcat 9.0.30 | High | Remote | 2025-09-17 | 2026-04-07 | TS |
| K15 | LAB-APP01 | 10.77.20.12 | 8009 | Tomcat AJP connector listening on all interfaces, no secret set | High | Remote | 2025-09-17 | 2026-04-07 | TS |
| K16 | LAB-APP01 | 10.77.20.12 | 8080 | Tomcat manager accepts default login | High | Remote | 2025-09-17 | 2026-04-07 | NP |
| K17 | LAB-APP01 | 10.77.20.12 | n/a | Log4j 1.2.17 library in billing app folder (unsupported branch) | Medium | Authenticated | 2025-09-17 | 2026-04-07 | TS |
| K18 | LAB-APP01 | 10.77.20.12 | 8443 | HSTS header missing | Low | Remote | 2025-09-17 | 2026-04-07 | TS |
| K19 | LAB-SQL01 | 10.77.20.13 | 1433 | SQL 'sa' login enabled with a blank password | High | Remote | 2025-09-17 | 2026-04-07 | NP |
| K20 | LAB-SQL01 | 10.77.20.13 | 1433 | SQL Server 2017 several cumulative updates behind | Medium | Authenticated | 2025-09-17 | 2026-04-07 | TS |
| K21 | LAB-SQL01 | 10.77.20.13 | n/a | Local administrator password never rotated, LAPS not in use | Medium | Authenticated | 2025-09-17 | 2026-04-07 | TS |
| K22 | LAB-SQL01 | 10.77.20.13 | 1434/udp | SQL Browser service exposed | Low | Remote | 2025-09-17 | 2026-04-07 | NP |
| K23 | LAB-SQL01 | 10.77.20.13 | 3389 | RDP does not require Network Level Authentication | Medium | Remote | 2025-09-17 | 2026-04-07 | TS |
| K24 | LAB-WEB01 | 10.77.20.20 | 443 | WordPress core 5.8 on public site, years out of date | High | Remote | 2025-09-18 | 2026-04-07 | TS |
| K25 | LAB-WEB01 | 10.77.20.20 | 443 | jQuery 1.12.4 in use | Medium | Remote | 2025-09-18 | 2026-04-07 | NP |
| K26 | LAB-WEB01 | 10.77.20.20 | 443 | Directory listing on /backup/ | Medium | Remote | 2025-09-18 | 2026-04-07 | TS |
| K27 | LAB-WEB01 | 10.77.20.20 | 443 | Portal session cookie lacks Secure and HttpOnly flags | Medium | Remote | 2025-09-18 | 2026-04-07 | TS |
| K28 | LAB-WEB01 | 10.77.20.20 | 80 | HTTP TRACE method enabled | Low | Remote | 2025-09-18 | 2026-04-07 | NP |
| K29 | LAB-WEB01 | 10.77.20.20 | 2375 | Docker management API open without TLS or login | High | Remote | 2025-09-18 | 2026-04-07 | TS |
| K30 | LAB-WEB02 | 10.77.20.21 | 22 | SSH offers CBC ciphers and weak MACs | Medium | Remote | 2025-09-18 | 2026-04-07 | TS |
| K31 | LAB-WEB02 | 10.77.20.21 | 443 | PHP 7.4 in use (unsupported) | Medium | Remote | 2025-09-18 | 2026-04-07 | NP |
| K32 | LAB-WEB02 | 10.77.20.21 | n/a | Kernel update installed but host never rebooted | Medium | Authenticated | 2026-03-30 | 2026-04-07 | TS |
| K33 | LAB-WEB02 | 10.77.20.21 | 443 | Expired certificate | Medium | Remote | 2025-09-18 | 2026-04-07 | TS |
| K34 | LAB-LEG01 | 10.77.20.22 | n/a | Unsupported operating system (CentOS 7) | High | Remote | 2025-09-19 | 2026-04-07 | NP |
| K35 | LAB-LEG01 | 10.77.20.22 | 21 | Anonymous FTP with write access | High | Remote | 2025-09-19 | 2026-04-07 | TS |
| K36 | LAB-LEG01 | 10.77.20.22 | 23 | Telnet enabled | Medium | Remote | 2025-09-19 | 2026-04-07 | TS |
| K37 | LAB-LEG01 | 10.77.20.22 | 2049 | NFS export /srv/maps mountable by any host | High | Remote | 2025-09-19 | 2026-04-07 | NP |
| K38 | LAB-LEG01 | 10.77.20.22 | 443 | SSLv3 and TLS 1.0 enabled | Medium | Remote | 2025-09-19 | 2026-04-07 | TS |
| K39 | LAB-LEG01 | 10.77.20.22 | 22 | SSH permits root login with a password | Medium | Authenticated | 2025-09-19 | 2026-04-07 | TS |
| K40 | LAB-WS01 | 10.77.20.30 | 445 | Unsupported operating system (Windows 10 22H2, no ESU) | High | Authenticated | 2025-10-20 | 2026-04-07 | NP |
| K41 | LAB-WS01 | 10.77.20.30 | n/a | 7-Zip 19.00, out of date | Medium | Authenticated | 2025-10-20 | 2026-04-07 | TS |
| K42 | LAB-WS01 | 10.77.20.30 | n/a | LLMNR and NetBIOS name resolution enabled | Medium | Authenticated | 2025-10-20 | 2026-04-07 | TS |
| K43 | LAB-WS02 | 10.77.20.31 | n/a | Unquoted service path, dispatch audio service | Medium | Authenticated | 2025-10-20 | 2026-04-07 | NP |
| K44 | LAB-WS02 | 10.77.20.31 | n/a | Disk encryption off | Low | Authenticated | 2025-10-20 | 2026-04-07 | TS |
| K45 | LAB-SW01 | 10.77.20.40 | 161/udp | SNMP answers to the default read community | High | Remote | 2025-09-19 | 2026-04-07 | TS |
| K46 | LAB-SW01 | 10.77.20.40 | 80 | Switch management over plain HTTP | Medium | Remote | 2025-09-19 | 2026-04-07 | NP |
| K47 | LAB-PRN01 | 10.77.20.41 | 80 | Printer admin page has no password | Medium | Remote | 2025-09-19 | 2026-04-07 | TS |
| K48 | LAB-UPS01 | 10.77.20.42 | 80 | UPS web card uses vendor default login | High | Remote | 2025-09-19 | 2026-04-07 | TS |
| K49 | LAB-UPS01 | 10.77.20.42 | 161/udp | SNMP v1 default write community accepted | High | Remote | 2025-09-19 | 2026-04-07 | NP |
| K50 | LAB-UPS01 | 10.77.20.42 | n/a | UPS card firmware years out of date | Low | Remote | 2025-09-19 | 2026-04-07 | TS |

**Sheet: Known fixed**

| Known fixed or not present |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Things a scanner may think it sees here. Checked by hand; none of these is a real problem on the host. |   |   |   |   |   |   |
| Ref | Host | IP | Port | Looks like | Why it is fine | Checked |
| F01 | LAB-WEB02 | 10.77.20.21 | 22 | OpenSSH 8.0p1 looks outdated by version | Distro package, fixes backported. Package current as of March 2026. | 2026-04-07 |
| F02 | LAB-WEB02 | 10.77.20.21 | 443 | Apache httpd 2.4.37 looks outdated by version | Distro package, fixes backported. Package current as of March 2026. | 2026-04-07 |
| F03 | LAB-WEB01 | 10.77.20.20 | 22 | OpenSSH 8.9p1 looks outdated by version | Ubuntu package with security fixes applied. Checked against package changelog. | 2026-04-07 |
| F04 | LAB-WS02 | 10.77.20.31 | 445 | Windows 10 22H2 looks unsupported | Enrolled in ESU and current to March 2026. | 2026-04-07 |
| F05 | LAB-SQL01 | 10.77.20.13 | 1433 | SQL certificate looks untrusted | Issued by the lab's internal CA, which is trusted on every domain host. | 2026-04-07 |
| F06 | LAB-DC01 | 10.77.20.10 | 445 | SMBv1 | Feature removed at build. | 2026-04-07 |
| F07 | LAB-APP01 | 10.77.20.12 | 8443 | TLS 1.0 / 1.1 | Disabled in connector and at OS level. | 2026-04-07 |
| F08 | LAB-SW01 | 10.77.20.40 | 23 | Telnet | Turned off. SSH only. | 2026-04-07 |

**Sheet: Changes**

| Build sheet changes |   |   |
|---|---|---|
| Date | By | Change |
| 2025-09-19 | NP | Lab rebuilt after office move. K and F lists restarted from 01. |
| 2025-10-20 | TS | WS01 left without ESU, WS02 enrolled. Added workstation conditions. |
| 2026-02-02 | TS | WEB02 certificate allowed to lapse on purpose. |
| 2026-03-30 | TS | WEB02 kernel updated, reboot held back on purpose. March patches on everything that gets them. |
| 2026-04-07 | NP | All K and F entries re-confirmed for the scanner trial. |

## member\_assessment\_schedule.xlsx

[Open the file](inputs/member_assessment_schedule.xlsx) · Excel workbook, 7 KB

**Sheet: Schedule**

| Member assessment schedule, February 2026 to April 2027 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Live addresses are from each member's last count. Internal and external together. |   |   |   |   |   |   |   |   |
| Job | Member | Type | Visit | Week of / date | Live addresses | Lead | Status | Notes |
| 26-01 | Shields Prairie Electric | Electric | Annual assessment | 2026-02-09 | 203 | I. Nguyen | Done | Tarnwell 9.4 |
| 26-02 | Lodge Grass Plains Electric | Electric | Annual assessment | 2026-03-02 | 157 | N. Pruitt | Done | Tarnwell 9.4 |
| 26-03 | Wolf Butte Telephone Cooperative | Telephone | Annual assessment | 2026-03-30 | 289 | I. Nguyen | Done | Tarnwell 9.4 |
| 26-04 | Pryor Bench Electric Cooperative | Electric | Annual assessment | 2026-05-11 | 412 | N. Pruitt | Planned |   |
| 26-05 | Shields Prairie Electric | Electric | Retest of open findings | 2026-05-19 | 203 | I. Nguyen | Booked | Same addresses as the assessment; findings came from Tarnwell |
| 26-06 | Musselshell Breaks Electric | Electric | Annual assessment | 2026-06-01 | 268 | I. Nguyen | Planned |   |
| 26-07 | Lodge Grass Plains Electric | Electric | Retest of open findings | 2026-06-09 | 157 | N. Pruitt | Booked | Same addresses as the assessment; findings came from Tarnwell |
| 26-08 | Judith Gap Rural Telephone | Telephone | Annual assessment | 2026-06-15 | 331 | N. Pruitt | Planned |   |
| 26-09 | Wolf Butte Telephone Cooperative | Telephone | Retest of open findings | 2026-07-07 | 289 | I. Nguyen | Booked | Same addresses as the assessment; findings came from Tarnwell |
| 26-10 | Clarks Fork Valley Electric | Electric | Annual assessment | 2026-07-13 | 296 | I. Nguyen | Planned |   |
| 26-11 | Rosebud Divide Electric | Electric | Annual assessment | 2026-08-03 | 187 | N. Pruitt | Planned |   |
| 26-12 | Bull Mountain Water &amp; Electric | Electric / water | Annual assessment | 2026-08-17 | 142 | I. Nguyen | Planned |   |
| 26-13 | Powder Flats Electric Cooperative | Electric | Annual assessment | 2026-09-14 | 224 | N. Pruitt | Planned |   |
| 26-14 | Sweet Grass Communications Co-op | Telephone | Annual assessment | 2026-10-05 | 389 | I. Nguyen | Planned |   |
| 26-15 | Big Porcupine Electric | Electric | Annual assessment | 2026-10-26 | 118 | N. Pruitt | Planned |   |
| 26-16 | Sarpy Creek Electric | Electric | Annual assessment | 2026-11-09 | 96 | I. Nguyen | Planned |   |
| 26-17 | Highline East Telephone | Telephone | Annual assessment | 2026-12-07 | 274 | N. Pruitt | Planned |   |
| 27-18 | Shields Prairie Electric | Electric | Annual assessment | 2027-02-08 | 203 | I. Nguyen | Planned |   |
| 27-19 | Lodge Grass Plains Electric | Electric | Annual assessment | 2027-03-01 | 157 | N. Pruitt | Planned |   |
| 27-20 | Wolf Butte Telephone Cooperative | Telephone | Annual assessment | 2027-04-05 | 289 | I. Nguyen | Planned |   |

## scoria\_S-2\_S-3\_export.csv

[Open the file](inputs/scoria_S-2_S-3_export.csv) · CSV table, 15 KB

| scan\_id | asset\_ip | asset\_name | service | check\_ref | title | band | score | authenticated | evidence | observed\_at |
|---|---|---|---|---|---|---|---|---|---|---|
| S-2 | 10.77.20.1 | LAB-FW01 | 22/tcp | SCR-7560 | Open service | Note | 0.0 | no | ssh | 2026-04-09T08:15:57 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8889 | nginx release is out of date | Moderate | 6.5 | no | Server header version older than current stable | 2026-04-09T08:19:44 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-5911 | Network device management page exposed to scan segment | Moderate | 5.8 | no | Login page for firewall administration returned from non-management VLAN | 2026-04-09T08:16:27 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8628 | Certificate is self-signed | Moderate | 5.3 | no | issuer == subject (fw01.lab.local) | 2026-04-09T08:19:19 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8424 | Deprecated TLS versions accepted | Moderate | 5.0 | no | TLSv1.0, TLSv1.1 | 2026-04-09T08:17:25 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8219 | Authenticated checks | Note | 0.0 | no | not configured for this asset | 2026-04-09T08:15:43 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-7560 | Open service | Note | 0.0 | no | https | 2026-04-09T08:14:51 |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-2103 | Platform identified | Note | 0.0 | no | Network appliance | 2026-04-09T08:16:06 |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-8219 | Authenticated checks | Note | 0.0 | yes | completed | 2026-04-09T08:23:37 |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-8353 | DNS service identified | Note | 0.0 | no | Microsoft DNS, version hidden | 2026-04-09T08:24:47 |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-7560 | Open service | Note | 0.0 | no | dns | 2026-04-09T08:23:16 |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-2103 | Platform identified | Note | 0.0 | no | Windows Server 2016 | 2026-04-09T08:27:10 |
| S-2 | 10.77.20.10 | LAB-DC01 | 88/tcp | SCR-7560 | Open service | Note | 0.0 | no | kerberos | 2026-04-09T08:25:14 |
| S-2 | 10.77.20.10 | LAB-DC01 | 135/tcp | SCR-7560 | Open service | Note | 0.0 | no | msrpc | 2026-04-09T08:27:27 |
| S-2 | 10.77.20.10 | LAB-DC01 | 389/tcp | SCR-5919 | Directory server accepts unsigned LDAP binds | Moderate | 5.9 | no | Simple bind without integrity protection was not refused | 2026-04-09T08:26:48 |
| S-2 | 10.77.20.10 | LAB-DC01 | 389/tcp | SCR-7560 | Open service | Note | 0.0 | no | ldap | 2026-04-09T08:22:46 |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-3945 | OS patch level is behind by 8 monthly rollups | Critical | 9.1 | yes | installed 2025-07, current 2026-03 | 2026-04-09T08:28:17 |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-4999 | OS build lacks January 2026 security rollup | High | 7.8 | yes | installed 2025-07 | 2026-04-09T08:23:01 |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-2199 | Domain password policy is weak | High | 7.4 | yes | MinLength=6; LockoutThreshold=0 | 2026-04-09T08:23:20 |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-9111 | Print Spooler enabled on a domain controller | Moderate | 6.1 | yes | Service 'Spooler' state=Running start=Automatic | 2026-04-09T08:25:15 |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-7560 | Open service | Note | 0.0 | no | smb | 2026-04-09T08:23:12 |
| S-2 | 10.77.20.10 | LAB-DC01 | 636/tcp | SCR-7560 | Open service | Note | 0.0 | no | ldaps | 2026-04-09T08:22:20 |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-8219 | Authenticated checks | Note | 0.0 | yes | completed | 2026-04-09T08:30:33 |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-7560 | Open service | Note | 0.0 | no | msrpc | 2026-04-09T08:34:54 |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-2103 | Platform identified | Note | 0.0 | no | Windows Server 2012 R2 | 2026-04-09T08:35:34 |
| S-2 | 10.77.20.11 | LAB-FS01 | 139/tcp | SCR-7560 | Open service | Note | 0.0 | no | netbios-ssn | 2026-04-09T08:31:11 |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-9387 | Operating system past end of support | Critical | 10.0 | no | Windows Server 2012 R2, EOS 2023-10-10, ESU key not present | 2026-04-09T08:33:54 |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-3702 | Legacy file sharing dialect (SMB 1) accepted | High | 8.1 | no | NT LM 0.12 negotiated | 2026-04-09T08:36:47 |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-9011 | Anonymous read access to file share | Moderate | 6.5 | no | \\\\LAB-FS01\\Scans  (read) | 2026-04-09T08:33:55 |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-6604 | File sharing traffic is not required to be signed | Moderate | 5.3 | no | signing: enabled, not required | 2026-04-09T08:31:37 |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-7560 | Open service | Note | 0.0 | no | smb | 2026-04-09T08:33:26 |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-9137 | End-of-life Java library on disk | Moderate | 6.8 | yes | log4j-1.2.17.jar (D:\\billing\\WEB-INF\\lib) | 2026-04-09T08:43:16 |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-8219 | Authenticated checks | Note | 0.0 | yes | completed | 2026-04-09T08:43:44 |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-7560 | Open service | Note | 0.0 | no | smb | 2026-04-09T08:38:56 |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-2103 | Platform identified | Note | 0.0 | no | Windows Server 2019 | 2026-04-09T08:39:36 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8009/tcp | SCR-6140 | AJP connector reachable without a secret | Critical | 9.4 | no | Connector bound to 0.0.0.0:8009, secretRequired=false | 2026-04-09T08:41:14 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8009/tcp | SCR-7560 | Open service | Note | 0.0 | no | ajp13 | 2026-04-09T08:40:06 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-6737 | Default account accepted by application console | Critical | 9.8 | no | Tomcat manager, shipped account | 2026-04-09T08:43:24 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-1642 | Tomcat release is out of date | High | 8.6 | no | 9.0.30 detected | 2026-04-09T08:44:02 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-7560 | Open service | Note | 0.0 | no | http | 2026-04-09T08:43:34 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-1642 | Tomcat release is out of date | High | 8.6 | no | 9.0.30 detected | 2026-04-09T08:38:59 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-8474 | Strict-Transport-Security not set | Low | 3.1 | no | header absent on / | 2026-04-09T08:38:55 |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-7560 | Open service | Note | 0.0 | no | https | 2026-04-09T08:41:32 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-7457 | Application runtime past end of support | Moderate | 5.6 | yes | Microsoft .NET 6.0, EOS 2024-11-12 | 2026-04-09T08:47:13 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-2064 | Local administrator password is unmanaged | Moderate | 5.5 | yes | password age 204 days; no LAPS policy applied | 2026-04-09T08:46:51 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-8219 | Authenticated checks | Note | 0.0 | yes | completed | 2026-04-09T08:50:22 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-7560 | Open service | Note | 0.0 | no | smb | 2026-04-09T08:48:29 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-2103 | Platform identified | Note | 0.0 | no | Microsoft Windows Server 2019 | 2026-04-09T08:49:26 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-2533 | Database administrator login has no password | Critical | 9.8 | no | login 'sa' | 2026-04-09T08:48:38 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-8767 | SQL Server build is behind current servicing level | Moderate | 6.4 | yes | major version 14, servicing branch not current | 2026-04-09T08:52:16 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-7560 | Open service | Note | 0.0 | no | mssql | 2026-04-09T08:49:17 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1434/udp | SCR-6072 | SQL instance list returned to unauthenticated request | Low | 3.4 | no | BILLING;1433 | 2026-04-09T08:51:51 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 3389/tcp | SCR-8301 | Remote Desktop accepts sessions without pre-authentication | Moderate | 5.3 | no | NLA optional | 2026-04-09T08:48:45 |
| S-2 | 10.77.20.13 | LAB-SQL01 | 3389/tcp | SCR-7560 | Open service | Note | 0.0 | no | rdp | 2026-04-09T08:51:28 |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-9758 | OpenSSH release is out of date | High | 8.1 | no | banner: OpenSSH\_8.9p1 Ubuntu-3ubuntu0 | 2026-04-09T09:00:59 |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-8219 | Authenticated checks | Note | 0.0 | yes | completed | 2026-04-09T08:58:27 |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-7560 | Open service | Note | 0.0 | no | ssh | 2026-04-09T08:55:22 |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-2103 | Platform identified | Note | 0.0 | no | Ubuntu 22.04 LTS | 2026-04-09T08:58:25 |
| S-2 | 10.77.20.20 | LAB-WEB01 | 80/tcp | SCR-2918 | TRACE method answered | Low | 3.7 | no | 200 OK to TRACE | 2026-04-09T08:58:32 |

… (69 more rows in the original file)

## tarnwell\_T-2\_export.csv

[Open the file](inputs/tarnwell_T-2_export.csv) · CSV table, 22 KB

| Plugin ID | Risk | Host | Name Resolved | Protocol | Port | Plugin Name | Plugin Output | Solution |
|---|---|---|---|---|---|---|---|---|
| 229772 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | SSL Certificate Cannot Be Trusted | Chain ends in an unrecognized self-signed certificate. | Install a certificate issued by a trusted authority. |
| 252445 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | SSL Self-Signed Certificate | Subject and issuer are the same: CN=fw01.lab.local | Install a certificate issued by a trusted authority. |
| 261750 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | TLS Version 1.0 Protocol Detection | TLSv1 is enabled and the server supports at least one cipher. | Disable the listed protocol and keep TLS 1.2 or later. |
| 216328 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | TLS Version 1.1 Deprecated Protocol | TLSv1.1 is enabled and the server supports at least one cipher. | Disable the listed protocol and keep TLS 1.2 or later. |
| 275066 | None | 10.77.20.1 | LAB-FW01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: no |   |
| 279693 | None | 10.77.20.1 | LAB-FW01 | tcp | 0 | OS Identification | Network appliance |   |
| 282226 | None | 10.77.20.1 | LAB-FW01 | tcp | 22 | Service Detection | A service of type 'ssh' is running on this port. |   |
| 266045 | None | 10.77.20.1 | LAB-FW01 | tcp | 22 | TCP Port Scanner | Port 22/tcp was found to be open. |   |
| 282226 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | Service Detection | A service of type 'https' is running on this port. |   |
| 266045 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | TCP Port Scanner | Port 443/tcp was found to be open. |   |
| 219494 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | Web Server Login Page Detected | Login form found at / . Title: 'Firewall Administration' |   |
| 280239 | Critical | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (August 2025) | Latest installed rollup: 2025-07 | Apply the current cumulative update. |
| 257931 | Critical | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (March 2026) | Latest installed rollup: 2025-07 | Apply the current cumulative update. |
| 222337 | High | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (November 2025) | Latest installed rollup: 2025-07 | Apply the current cumulative update. |
| 286387 | Medium | 10.77.20.10 | LAB-DC01 | tcp | 389 | LDAP Server Signing Not Required | The remote LDAP server does not enforce signing. | Review the setting against vendor guidance. |
| 217602 | Low | 10.77.20.10 | LAB-DC01 | udp | 53 | DNS Server Recursive Query Enabled | The server resolved a third-party name for the scanner. | Review the setting against vendor guidance. |
| 251175 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |
| 275066 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |
| 279693 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | OS Identification | Windows Server 2016 |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | udp | 53 | Service Detection | A service of type 'dns' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | udp | 53 | TCP Port Scanner | Port 53/tcp was found to be open. |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 88 | Service Detection | A service of type 'kerberos' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 88 | TCP Port Scanner | Port 88/tcp was found to be open. |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 135 | Service Detection | A service of type 'msrpc' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 135 | TCP Port Scanner | Port 135/tcp was found to be open. |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 389 | Service Detection | A service of type 'ldap' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 389 | TCP Port Scanner | Port 389/tcp was found to be open. |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |
| 276510 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Password Policy Enumeration | Minimum password length: 6. Lockout threshold: 0. |   |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 636 | Service Detection | A service of type 'ldaps' is running on this port. |   |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 636 | TCP Port Scanner | Port 636/tcp was found to be open. |   |
| 238140 | Critical | 10.77.20.11 | LAB-FS01 | tcp | 445 | Unsupported Windows OS | Windows Server 2012 R2. Support ended 2023-10-10. | Upgrade to a supported release. |
| 266838 | High | 10.77.20.11 | LAB-FS01 | tcp | 445 | Microsoft Windows SMB Shares Unprivileged Access | Readable without credentials: Scans | Review the setting against vendor guidance. |
| 221265 | Medium | 10.77.20.11 | LAB-FS01 | tcp | 445 | SMB Signing not required | Message signing is enabled but not required. | Require message signing in policy. |
| 214914 | Medium | 10.77.20.11 | LAB-FS01 | tcp | 445 | Server Message Block (SMB) Protocol Version 1 Enabled | The remote host negotiated SMBv1. | Disable SMBv1. |
| 264810 | Low | 10.77.20.11 | LAB-FS01 | icmp | 0 | ICMP Timestamp Request Remote Date Disclosure | The remote host answered an ICMP timestamp request. | Review the setting against vendor guidance. |
| 251175 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |
| 275066 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |
| 279693 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | OS Identification | Windows Server 2012 R2 |   |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 135 | Service Detection | A service of type 'msrpc' is running on this port. |   |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 135 | TCP Port Scanner | Port 135/tcp was found to be open. |   |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 139 | Service Detection | A service of type 'netbios-ssn' is running on this port. |   |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 139 | TCP Port Scanner | Port 139/tcp was found to be open. |   |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |
| 265642 | Critical | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat Manager Common Administrative Credentials | A vendor default account was accepted. No changes were made. | Change the default account password. |
| 219156 | High | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.31 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.31 | Upgrade to the fixed version or later. |
| 241544 | High | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.43 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.43 | Upgrade to the fixed version or later. |
| 219156 | High | 10.77.20.12 | LAB-APP01 | tcp | 8443 | Apache Tomcat 9.0.0 &lt; 9.0.31 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.31 | Upgrade to the fixed version or later. |
| 217747 | Medium | 10.77.20.12 | LAB-APP01 | tcp | 445 | Apache Log4j 1.x Unsupported Version | Path: D:\\billing\\WEB-INF\\lib\\log4j-1.2.17.jar | Upgrade to a supported release. |
| 221889 | Medium | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.71 | Installed version: 9.0.30  Fixed version: 9.0.71 | Upgrade to the fixed version or later. |
| 284115 | Low | 10.77.20.12 | LAB-APP01 | tcp | 8443 | HSTS Missing From HTTPS Server | Strict-Transport-Security header not returned. | Send the header on HTTPS responses. |
| 251175 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |
| 275066 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |
| 279693 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | OS Identification | Windows Server 2019 |   |
| 282226 | None | 10.77.20.12 | LAB-APP01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |
| 266045 | None | 10.77.20.12 | LAB-APP01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |
| 282226 | None | 10.77.20.12 | LAB-APP01 | tcp | 8009 | Service Detection | An AJP13 connector is running on this port. |   |

… (118 more rows in the original file)

## trial\_log\_TSanders.txt

[Open the file](inputs/trial_log_TSanders.txt) · text, 3 KB

```
SCANNER TRIAL LOG - bench lab 10.77.20.0/24
Tim Sanders. Times are Mountain.
Tarnwell Assessor 9.4 (what we use) vs Scoria Scanner 3.2 (30-day trial key, dies Fri Apr 17)
Both on the bench laptop, one at a time. Same scan accounts, safe checks on, all 13 hosts.

TUE APR 7
  Nick and I went down the K and F lists by hand. All still as written.
  14:05  T-1 start, Tarnwell, policy "Lab - full".
  15:40  Stopped it. Typo in the Linux scan account, so .20/.21/.22 were
         running without login. DISCARDED. Fixed the account.

WED APR 8
  08:10  T-2 start, Tarnwell, same policy, accounts good.
  11:27  T-2 finished. Nothing fell over. COUNTED.
         Export: tarnwell_T-2_export.csv
  13:20  S-1 start, Scoria, default profile "Standard".
  14:02  UPS card (.42) quit answering, web and SNMP both. Stopped S-1.
         Waited 15 min, no recovery. Had to pull the card and reseat it.
         UPS output itself never dropped. DISCARDED.
         Scoria docs: Standard opens up to 40 connections per host. There is
         a "Fragile device" profile (2 connections, no web crawl) meant for
         UPS cards, relays, meters, radios and so on.

THU APR 9
  08:12  S-2 start, Scoria, "Standard", everything except .42.
  10:04  S-2 finished. Nothing fell over. COUNTED.
  13:04  S-3 start, Scoria, "Fragile device", .42 only.
  13:15  S-3 finished. Card stayed up, watched it the whole time. COUNTED.
         S-2 + S-3 together = the one full Scoria run.
         Export: scoria_S-2_S-3_export.csv (both scans in one file)

FRI APR 10 - hand checks on things that are on neither list
  .20  443   clickjacking / CSP headers missing on portal      REAL
  .41  161   printer answers SNMP default read community       REAL (we forgot it)
  .13  -     .NET 6 runtime installed, support ended Nov 2024  REAL
  .40  80    switch "accepts default login"                    FALSE
             It sends back a 200 page for any login, good or bad. Tried the
             default by hand, it doesn't get in.
  .1   443   "nginx out of date" on firewall admin page        FALSE
             Vendor's own build. Vendor lists it as current.
  That's all of them.

OTHER NOTES
  - Scoria has "Cloud sync" ON out of the box and it copies results to their
    portal. I turned it off before S-1 and watched the firewall: nothing went
    out but the license check. Works fine with it off.
  - Tarnwell keeps everything local, same as always.
  - Scoria guesses by banner on Linux even when it has a login. Rocky and
    Ubuntu backport fixes, so expect noise on those.
  - Scoria's set-up day is remote, they do templates and the report mapping.
```
