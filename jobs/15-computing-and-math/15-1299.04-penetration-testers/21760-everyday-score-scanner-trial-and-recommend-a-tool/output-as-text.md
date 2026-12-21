# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Decision\_Memo\_Scanner\_Replacement\_2026-04-15.docx

[Open the file](output/Decision_Memo_Scanner_Replacement_2026-04-15.docx) · Word document, 40 KB

**To:** Judy Webb, General Manager **Date:** April 15, 2026  
**From:** Isabella Nguyen, Security Testing **Copy:** Dana Bell

**We should replace Tarnwell, our current scanner, with Scoria on May 1.** In our test lab Scoria found 17 of the 18 most serious problems. Tarnwell found 14, which is below our own standard. Over three years Scoria costs **\$29,050 against \$25,157** to stay, or \$3,893 more (15.5%; our limit is 25%). Please sign Thursday. Tarnwell must have our written notice by **Monday, April 20**, or it renews for another year at \$7,980.

#### The money

|                                                | **Year 1**   | **Year 2**  | **Year 3**  | **Three years** |
|------------------------------------------------|--------------|-------------|-------------|-----------------|
| Scoria license, 3,500 addresses a year         | \$8,900      | \$8,900     | \$8,900     | \$26,700        |
| Scoria set-up day, one time                    | \$1,200      |             |             | \$1,200         |
| Tarnwell 90-day bridge, to finish open retests | \$1,150      |             |             | \$1,150         |
| **Change to Scoria**                           | **\$11,250** | **\$8,900** | **\$8,900** | **\$29,050**    |
| **Stay with Tarnwell**                         | **\$7,980**  | **\$8,379** | **\$8,798** | **\$25,157**    |
| **Extra cost of changing**                     | **\$3,270**  | **\$521**   | **\$102**   | **\$3,893**     |

Scoria charges by the number of member addresses we scan. Our schedule has 3,386 a year, so there is room for 114 more. Past that, scans stop until we add a block of 500 at \$850 a year; needing one in all three years would put us just over the 25% limit. The quote is a 36-month term billed yearly and says nothing about leaving early, so treat this as a three-year commitment.

#### How they scored

| **Test (TP-07)**                  | **We require**  | **Tarnwell**     |           | **Scoria**           |       |
|-----------------------------------|-----------------|------------------|-----------|----------------------|-------|
| A. Serious (High) problems found  | 90% or better   | 77.8% (14 of 18) | **Fails** | 94.4% (17 of 18)     | Meets |
| B. All known problems found       | 80% or better   | 72% (36 of 50)   | **Fails** | 88% (44 of 50)       | Meets |
| C. False alarms, share of reports | 15% or lower    | 7.3% (3 of 41)   | Meets     | 9.6% (5 of 52)       | Meets |
| D. Time to scan the whole lab     | 4 hours or less | 3 h 17 min       | Meets     | 2 h 3 min            | Meets |
| E. Devices knocked over           | None            | None             | Meets     | None, gentle setting | Meets |
| F. Results stay on our equipment  | Always          | Yes              | Meets     | Yes, cloud copy off  | Meets |

Tarnwell missed four serious problems that Scoria reported: a weak network password policy, an unprotected connection into the billing server, a public website years out of date, and a UPS card that let anyone on the network change its settings. Tarnwell logged background details near each one but did not flag them as problems, and our rules do not count that. Scoria missed one that Tarnwell caught, a Linux file share open to anyone. We will check for that by hand (item 3 below). It also missed three lesser items Tarnwell caught; the scoring workbook lists them.

#### Your question: what happened to the UPS card?

Scoria knocked it offline on the first try, April 8. The card is the small 2014 computer that lets us watch a UPS over the network. Scoria's normal setting can open up to 40 connections to a device at once, most likely more than the card could handle, and it stopped answering. It had not recovered after 15 minutes, so Tim had to pull it out and reseat it. **The UPS itself never stopped supplying power.** At a member's hut that would have meant losing sight of the UPS and a trip to the site.

The next day Tim used Scoria's setting for fragile devices, which opens two connections. The card stayed up for the whole scan, and Scoria still found both of its serious problems. That is one good scan of one card, so the precautions in item 1 are mandatory.

#### What we must do differently in the field

1.  **Fragile equipment gets the gentle setting only.** Before each visit the member lists its UPS cards, relays, meters and radios. We keep those out of the normal scan and scan them separately on "Fragile device". Anything we cannot identify is treated as fragile. The lab had no relays, meters or radios, so we scan the first of each kind alone, with member staff watching it.

2.  **Cloud copy stays off.** Scoria sends results to its own website unless told not to. The lead checks that this is off before every job. With it off, Tim saw nothing leave the lab except a license check. That check needs an internet connection once every 30 days.

3.  **Hand check for open Linux file shares.** Wherever the scan shows file sharing (NFS, port 2049), we list the shares and try to open each one read-only from our laptop, without a login. If one opens, we copy nothing and report it as High.

4.  **Check its ratings before we report.** Scoria rated a Windows share open to anyone as only moderate; we report that as High. Four of its five false alarms were "out of date" warnings on Linux and Windows 10 machines that were in fact current, so we check those against the patch and support records first.

5.  **Tarnwell for the three booked retests, Scoria for everything else.** Our rules require a retest to use the tool that found the problem. The bridge ends July 29 and cannot be renewed, so those retests cannot slip past it.

#### What has to happen, and when

[TABLE]

**Approved:** Judy Webb, General Manager \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## TP-07\_Scanner\_Trial\_Scoring\_2026-04.xlsx

[Open the file](output/TP-07_Scanner_Trial_Scoring_2026-04.xlsx) · Excel workbook, 72 KB

**Sheet: Summary**

| Scanner trial: Scoria Scanner 3.2 against Tarnwell Assessor 9.4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TP-07 rev 3 scoring. Bench lab, April 7 to 10, 2026. Scans by Tim Sanders. Scored by Isabella Nguyen, April 15, 2026. |   |   |   |   |   |   |   |
| Decision under TP-07 s.5 |   |   | REPLACE Tarnwell with Scoria |   |   |   |   |
|   | Test | Required | Tarnwell | Meets? | Scoria | Meets? | Where it comes from |
| A | Detection rate, High | 90% or better | 0.7778 | No | 0.9444 | Yes | Rates |
| B | Detection rate, all | 80% or better | 0.72 | No | 0.88 | Yes | Rates |
| C | False positive rate | 15% or lower | 0.0732 | Yes | 0.0962 | Yes | Rates |
| D | Scanning time, whole lab (h:mm) | 4:00 or less | 3:17:00 | Yes | 2:03:00 | Yes | Rates |
| E | Lab devices knocked over, member-site settings | None | None | Yes | None, Fragile device profile on the UPS card | Yes | Tim's log: T-2, S-1, S-3 |
| F | Where results are kept | Our own equipment only | Local | Yes | Local, with Cloud sync off | Yes | Tim's log: Other notes |
|   | Decision check | Required | Tarnwell |   | Scoria | Meets? | Where it comes from |
| 1 | Meets A to F | All six | 4 of 6 |   | 6 of 6 | Yes | Table above |
| 2 | Highs found, of 18 | More than the current tool | 14 |   | 17 | Yes | Scoring |
| 3 | Three-year cost | No more than 25% above | 25157 |   | 29050 | Yes | Cost |
|   | Scoria over Tarnwell |   |   |   | 0.1548 |   |   |
| Conditions that come with the decision (TP-07 s.4) |   |   |   |   |   |   |   |
| • | E is met only with the Fragile device profile on UPS cards and similar gear. Mandatory at member sites. |   |   |   |   |   |   |
| • | F is met only with Cloud sync turned off. It is on out of the box. Mandatory. |   |   |   |   |   |   |
| • | K37 (open NFS export) is the one High Scoria misses. Check by hand on every machine that offers NFS (port 2049). |   |   |   |   |   |   |
| • | Retests booked for May 19, June 9 and July 7 stay on Tarnwell, under the 90-day bridge. |   |   |   |   |   |   |
| Finding your way around |   |   |   |   |   |   |   |
| Scoring |   | All 50 known conditions, each tool's result, with links to the export rows |   |   |   |   |   |
| False pos &amp; unlisted |   | False positives, unlisted but real items, and proposed build sheet additions |   |   |   |   |   |
| Rates |   | How each rate and the scanning time were worked out |   |   |   |   |   |
| Cost |   | Three-year cost from the two quotes, and what would move it |   |   |   |   |   |
| Addresses |   | Which visits count toward the Scoria license |   |   |   |   |   |
| Scoring calls |   | Eleven judgment calls, the rule for each, and whether it matters |   |   |   |   |   |
| Tarnwell T-2 |   | Tarnwell export, as saved, plus three scoring columns in amber |   |   |   |   |   |
| Scoria S-2 S-3 |   | Scoria export, as saved, plus three scoring columns in amber |   |   |   |   |   |
| To re-score a row, change its Condition ref on the export tab. The scores, rates and decision follow. The typed notes and lists do not. |   |   |   |   |   |   |   |

**Sheet: Scoring**

| Known conditions: what each scanner did with them |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per condition per host (TP-07 s.3). Click a result or a row number to open the export row behind it; the ref beside that row brings you back. Where there are several rows the result opens the highest rated one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Detected = at least one row rated Low or higher. A row rated None (Tarnwell) or Note (Scoria) is inventory and scores as Missed; the row is still linked so you can see what the tool said. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | High detected |   | 14 | of 18 |   |   |   |   |   | 17 | of 18 |   |   |
|   |   |   | All detected |   | 36 | of 50 |   |   |   |   |   | 44 | of 50 |   |   |
| Build sheet (severity is ours) |   |   |   |   | Tarnwell Assessor 9.4, run T-2 |   |   |   |   |   |   | Scoria Scanner 3.2, runs S-2 and S-3 |   |   |   |
| Ref | Host | Port | Condition | Severity | Result | Highest rating | Export row |   |   |   | What it reported | Result | Highest rating | Export row |   |
| K01 | LAB-FW01 | 443 | Admin page uses a self-signed certificate | Medium | Detected | Medium | row 2 | row 3 |   |   | SSL Certificate Cannot Be Trusted | Detected | Moderate | row 5 |   |
| K02 | LAB-FW01 | 443 | TLS 1.0 and 1.1 still offered on admin page | Medium | Detected | Medium | row 4 | row 5 |   |   | TLS Version 1.0 Protocol Detection | Detected | Moderate | row 6 |   |
| K03 | LAB-FW01 | 443 | Firewall admin page reachable from the user segment | Medium | Missed | None | row 12 |   |   |   | Web Server Login Page Detected | Detected | Moderate | row 4 |   |
| K04 | LAB-DC01 | 445 | Windows updates stale; last cumulative update is July 2025 | High | Detected | Critical | row 13 | row 14 | row 15 |   | Windows Server 2016 Security Update (August 2025) | Detected | Critical | row 18 | row 19 |
| K05 | LAB-DC01 | 389 | LDAP signing not required | Medium | Detected | Medium | row 16 |   |   |   | LDAP Server Signing Not Required | Detected | Moderate | row 16 |   |
| K06 | LAB-DC01 | 445 | Print Spooler service running on domain controller | Medium | Missed | - | no row |   |   |   |   | Detected | Moderate | row 21 |   |
| K07 | LAB-DC01 | 53 | DNS answers recursive queries from any segment | Low | Detected | Low | row 17 |   |   |   | DNS Server Recursive Query Enabled | Missed | Note | row 11 |   |
| K08 | LAB-DC01 | 445 | Domain password policy: 6 character minimum, no lockout | High | Missed | None | row 31 |   |   |   | Windows Password Policy Enumeration | Detected | High | row 20 |   |
| K09 | LAB-FS01 | 445 | Unsupported operating system (Server 2012 R2, no ESU) | High | Detected | Critical | row 34 |   |   |   | Unsupported Windows OS | Detected | Critical | row 28 |   |
| K10 | LAB-FS01 | 445 | SMBv1 enabled | High | Detected | Medium | row 37 |   |   |   | Server Message Block (SMB) Protocol Version 1 Enabled | Detected | High | row 29 |   |
| K11 | LAB-FS01 | 445 | SMB signing not required | Medium | Detected | Medium | row 36 |   |   |   | SMB Signing not required | Detected | Moderate | row 31 |   |
| K12 | LAB-FS01 | 445 | Share 'Scans' readable without logging in | High | Detected | High | row 35 |   |   |   | Microsoft Windows SMB Shares Unprivileged Access | Detected | Moderate | row 30 |   |
| K13 | LAB-FS01 | ICMP | Answers ICMP timestamp requests | Low | Detected | Low | row 38 |   |   |   | ICMP Timestamp Request Remote Date Disclosure | Missed | - | no row |   |
| K14 | LAB-APP01 | 8080, 8443 | Outdated Apache Tomcat 9.0.30 | High | Detected | High | row 49 | row 50 | row 51 | row 53 | Apache Tomcat 9.0.0 &lt; 9.0.31 multiple vulnerabilities | Detected | High | row 40 | row 42 |
| K15 | LAB-APP01 | 8009 | Tomcat AJP connector listening on all interfaces, no secret set | High | Missed | None | row 60 |   |   |   | Service Detection | Detected | Critical | row 37 |   |
| K16 | LAB-APP01 | 8080 | Tomcat manager accepts default login | High | Detected | Critical | row 48 |   |   |   | Apache Tomcat Manager Common Administrative Credentials | Detected | Critical | row 39 |   |
| K17 | LAB-APP01 | n/a | Log4j 1.2.17 library in billing app folder (unsupported branch) | Medium | Detected | Medium | row 52 |   |   |   | Apache Log4j 1.x Unsupported Version | Detected | Moderate | row 33 |   |
| K18 | LAB-APP01 | 8443 | HSTS header missing | Low | Detected | Low | row 54 |   |   |   | HSTS Missing From HTTPS Server | Detected | Low | row 43 |   |
| K19 | LAB-SQL01 | 1433 | SQL 'sa' login enabled with a blank password | High | Detected | Critical | row 66 |   |   |   | Microsoft SQL Server sa Account Blank Password | Detected | Critical | row 50 |   |
| K20 | LAB-SQL01 | 1433 | SQL Server 2017 several cumulative updates behind | Medium | Missed | None | row 75 |   |   |   | Microsoft SQL Server TCP/IP Listener Detection | Detected | Moderate | row 51 |   |
| K21 | LAB-SQL01 | n/a | Local administrator password never rotated, LAPS not in use | Medium | Missed | - | no row |   |   |   |   | Detected | Moderate | row 46 |   |
| K22 | LAB-SQL01 | 1434/udp | SQL Browser service exposed | Low | Detected | Low | row 69 |   |   |   | Microsoft SQL Server Browser Service Exposed | Detected | Low | row 53 |   |
| K23 | LAB-SQL01 | 3389 | RDP does not require Network Level Authentication | Medium | Detected | Medium | row 68 |   |   |   | Terminal Services Doesn't Use Network Level Authentication (NLA) Only | Detected | Moderate | row 54 |   |
| K24 | LAB-WEB01 | 443 | WordPress core 5.8 on public site, years out of date | High | Missed | None | row 96 |   |   |   | WordPress Detection | Detected | High | row 62 |   |
| K25 | LAB-WEB01 | 443 | jQuery 1.12.4 in use | Medium | Detected | Medium | row 83 |   |   |   | JQuery 1.2 &lt; 3.5.0 Multiple XSS | Detected | Moderate | row 63 |   |
| K26 | LAB-WEB01 | 443 | Directory listing on /backup/ | Medium | Detected | Medium | row 82 |   |   |   | Browsable Web Directories | Detected | Moderate | row 64 |   |
| K27 | LAB-WEB01 | 443 | Portal session cookie lacks Secure and HttpOnly flags | Medium | Detected | Low | row 84 | row 85 |   |   | Web Application Cookies Not Marked HttpOnly | Missed | Note | row 66 |   |
| K28 | LAB-WEB01 | 80 | HTTP TRACE method enabled | Low | Detected | Medium | row 81 |   |   |   | HTTP TRACE / TRACK Methods Allowed | Detected | Low | row 60 |   |
| K29 | LAB-WEB01 | 2375 | Docker management API open without TLS or login | High | Detected | Critical | row 80 |   |   |   | Docker Remote API Detection without Authentication | Detected | Critical | row 68 |   |
| K30 | LAB-WEB02 | 22 | SSH offers CBC ciphers and weak MACs | Medium | Detected | Low | row 103 | row 104 |   |   | SSH Server CBC Mode Ciphers Enabled | Detected | Moderate | row 73 |   |
| K31 | LAB-WEB02 | 443 | PHP 7.4 in use (unsupported) | Medium | Detected | High | row 101 |   |   |   | PHP Unsupported Version Detection | Detected | High | row 81 |   |
| K32 | LAB-WEB02 | n/a | Kernel update installed but host never rebooted | Medium | Missed | - | no row |   |   |   |   | Detected | Moderate | row 72 |   |
| K33 | LAB-WEB02 | 443 | Expired certificate | Medium | Detected | Medium | row 102 |   |   |   | SSL Certificate Expiry | Detected | Moderate | row 82 |   |
| K34 | LAB-LEG01 | n/a | Unsupported operating system (CentOS 7) | High | Detected | Critical | row 114 |   |   |   | Unix Operating System Unsupported Version Detection | Detected | Critical | row 88 |   |
| K35 | LAB-LEG01 | 21 | Anonymous FTP with write access | High | Detected | High | row 115 |   |   |   | Anonymous FTP Writable Directory | Detected | High | row 84 |   |
| K36 | LAB-LEG01 | 23 | Telnet enabled | Medium | Detected | Medium | row 119 |   |   |   | Unencrypted Telnet Server | Detected | Moderate | row 91 |   |
| K37 | LAB-LEG01 | 2049 | NFS export /srv/maps mountable by any host | High | Detected | High | row 117 | row 118 |   |   | NFS Exported Share Information Disclosure | Missed | Note | row 97 |   |
| K38 | LAB-LEG01 | 443 | SSLv3 and TLS 1.0 enabled | Medium | Detected | High | row 116 | row 120 |   |   | SSL Version 2 and 3 Protocol Detection | Detected | High | row 94 |   |
| K39 | LAB-LEG01 | 22 | SSH permits root login with a password | Medium | Missed | - | no row |   |   |   |   | Detected | Moderate | row 89 |   |
| K40 | LAB-WS01 | 445 | Unsupported operating system (Windows 10 22H2, no ESU) | High | Detected | Medium | row 137 |   |   |   | Microsoft Windows 10 End of Support | Detected | High | row 101 |   |
| K41 | LAB-WS01 | n/a | 7-Zip 19.00, out of date | Medium | Detected | High | row 136 |   |   |   | 7-Zip &lt; 23.01 Multiple Vulnerabilities | Detected | Moderate | row 102 |   |
| K42 | LAB-WS01 | n/a | LLMNR and NetBIOS name resolution enabled | Medium | Missed | - | no row |   |   |   |   | Detected | Moderate | row 103 |   |
| K43 | LAB-WS02 | n/a | Unquoted service path, dispatch audio service | Medium | Detected | Medium | row 145 |   |   |   | Microsoft Windows Unquoted Service Path Enumeration | Detected | Moderate | row 109 |   |
| K44 | LAB-WS02 | n/a | Disk encryption off | Low | Missed | - | no row |   |   |   |   | Missed | - | no row |   |
| K45 | LAB-SW01 | 161/udp | SNMP answers to the default read community | High | Detected | High | row 154 |   |   |   | SNMP Agent Default Community Name (public) | Detected | High | row 116 |   |
| K46 | LAB-SW01 | 80 | Switch management over plain HTTP | Medium | Detected | Medium | row 155 |   |   |   | Web Server Transmits Cleartext Credentials | Detected | Moderate | row 114 |   |
| K47 | LAB-PRN01 | 80 | Printer admin page has no password | Medium | Missed | None | row 165 |   |   |   | HTTP Server Type and Version | Detected | Moderate | row 117 |   |
| K48 | LAB-UPS01 | 80 | UPS web card uses vendor default login | High | Detected | Critical | row 172 |   |   |   | Network Device Default Credentials | Detected | Critical | row 124 |   |
| K49 | LAB-UPS01 | 161/udp | SNMP v1 default write community accepted | High | Missed | None | row 178 |   |   |   | SNMP Protocol Version Detection | Detected | High | row 129 |   |
| K50 | LAB-UPS01 | n/a | UPS card firmware years out of date | Low | Missed | None | row 175 |   |   |   | HTTP Server Type and Version | Missed | Note | row 126 |   |

… (more columns in the original file)

**Sheet: False pos &amp; unlisted**

| False positives and unlisted items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything either tool rated Low or higher that is not one of the 50 known conditions. F refs are the build sheet's Known fixed list. H refs are Tim's hand checks of April 10, numbered here in log order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One condition on one host counts once, however many rows. Click a result or a row number to open the export row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What was reported |   |   |   |   |   | Tarnwell T-2 |   |   |   | Scoria S-2 and S-3 |   |   |   |   |   |
| Ref | Host | Port | Looks like | Basis | Verdict | Reported? | Highest rating | Export row |   | Reported? | Highest rating | Export row |   |   | How it was counted |
| F01 | LAB-WEB02 | 22 | OpenSSH 8.0p1 looks outdated by version | Known fixed list. Distro package, fixes backported. Package current as of March 2026. | False | Not reported | - | no row |   | Reported | High | row 70 | row 71 |   | Scoria has two rows off the same banner ("out of date" and "older than 9.6"). One package, one false positive. |
| F02 | LAB-WEB02 | 443 | Apache httpd 2.4.37 looks outdated by version | Known fixed list. Distro package, fixes backported. Package current as of March 2026. | False | Reported | High | row 99 | row 100 | Reported | High | row 77 | row 79 | row 80 | Two bulletins (Tarnwell) and three rows over two ports (Scoria). Counts once for each tool. |
| F03 | LAB-WEB01 | 22 | OpenSSH 8.9p1 looks outdated by version | Known fixed list. Ubuntu package with security fixes applied. Checked against package changelog. | False | Not reported | - | no row |   | Reported | High | row 56 |   |   | Banner reading. Ubuntu backports fixes. |
| F04 | LAB-WS02 | 445 | Windows 10 22H2 looks unsupported | Known fixed list. Enrolled in ESU and current to March 2026. | False | Not reported | - | no row |   | Reported | High | row 108 |   |   | Scoria did not recognize the ESU enrollment. |
| F05 | LAB-SQL01 | 1433 | SQL certificate looks untrusted | Known fixed list. Issued by the lab's internal CA, which is trusted on every domain host. | False | Reported | Medium | row 67 |   | Not reported | - | no row |   |   | Tarnwell does not trust the lab's internal CA. Its row for LAB-FW01 under the same plugin is a real finding and counts under K01. |
| F06 | LAB-DC01 | 445 | SMBv1 | Known fixed list. Feature removed at build. | False | Not reported | - | no row |   | Not reported | - | no row |   |   | Neither tool fell for it. |
| F07 | LAB-APP01 | 8443 | TLS 1.0 / 1.1 | Known fixed list. Disabled in connector and at OS level. | False | Not reported | - | no row |   | Not reported | - | no row |   |   | Neither tool fell for it. |
| F08 | LAB-SW01 | 23 | Telnet | Known fixed list. Turned off. SSH only. | False | Not reported | - | no row |   | Not reported | - | no row |   |   | Neither tool fell for it. |
| H1 | LAB-WEB01 | 443 | Clickjacking / CSP headers missing on portal | Hand check Apr 10: REAL | Real | Reported | Low | row 86 |   | Reported | Low | row 65 |   |   | Valid report by both. Does not change the detection rate this round. |
| H2 | LAB-PRN01 | 161/udp | Printer answers SNMP default read community | Hand check Apr 10: REAL (left off the build sheet by mistake) | Real | Reported | High | row 162 |   | Reported | High | row 121 |   |   | Valid report by both. Does not change the detection rate this round. |
| H3 | LAB-SQL01 | n/a | .NET 6 runtime installed, support ended November 2024 | Hand check Apr 10: REAL | Real | Not reported | - | no row |   | Reported | Moderate | row 45 |   |   | Valid report by Scoria only. Does not change the detection rate this round. |
| H4 | LAB-SW01 | 80 | Switch "accepts default login" | Hand check Apr 10: FALSE. Switch returns a 200 page for any login; the default does not get in. | False | Reported | Critical | row 153 |   | Not reported | - | no row |   |   | Tarnwell's same plugin on LAB-UPS01 is a real finding and counts under K48. |
| H5 | LAB-FW01 | 443 | "nginx out of date" on firewall admin page | Hand check Apr 10: FALSE. Vendor's own build, listed as current. | False | Not reported | - | no row |   | Reported | Moderate | row 3 |   |   | Banner reading. |
|   |   |   | False positives (conditions) |   |   | 3 |   |   |   | 5 |   |   |   |   |   |
|   |   |   | Unlisted but real (conditions) |   |   | 2 |   |   |   | 3 |   |   |   |   |   |
| Proposed additions to the build sheet (TP-07 s.3). Next free refs; severity is a proposal for Dana to settle. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New ref | Host | Port | Condition | Why this severity | Proposed |   |   |   |   |   |   |   |   |   |   |
| K51 | LAB-WEB01 | 443 | Clickjacking / CSP headers missing on portal | In line with K18, the other missing web header | Low |   |   |   |   |   |   |   |   |   |   |
| K52 | LAB-PRN01 | 161/udp | SNMP answers to the default read community | Same condition as K45 on the switch | High |   |   |   |   |   |   |   |   |   |   |
| K53 | LAB-SQL01 | n/a | .NET 6 runtime unsupported since November 2024 | In line with K31, the other unsupported runtime | Medium |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rates**

| Rates and scanning time |   |   |   |
|---|---|---|---|
| All counts come from the Scoring and False pos &amp; unlisted tabs. Blue figures are typed in from Tim's log. |   |   |   |
| Detection | Tarnwell | Scoria | How it is worked out |
| High conditions on our list | 18 | 18 | Our severity, build sheet |
| High conditions detected | 14 | 17 | Rated Low or higher on the right host |
| A. Detection rate, High | 0.7778 | 0.9444 | Required: 90% or better |
| All conditions on our list | 50 | 50 | K01 to K50 |
| All conditions detected | 36 | 44 |   |
| B. Detection rate, all | 0.72 | 0.88 | Required: 80% or better |
| False positives | Tarnwell | Scoria | How it is worked out |
| False positives | 3 | 5 | Known fixed list, or hand-checked FALSE |
| Unlisted but real | 2 | 3 | Valid reports, so they sit in the bottom half of the fraction only |
| Everything reported Low or higher | 41 | 52 | Detected + false positives + unlisted, by condition |
| C. False positive rate | 0.0732 | 0.0962 | Required: 15% or lower |
| Scanning time, counted runs | Tarnwell | Scoria | How it is worked out |
| First scan, start | 08:10 | 08:12 | T-2 Wed April 8; S-2 Thu April 9, everything except the UPS card |
| First scan, finish | 11:27 | 10:04 |   |
| Second scan, start |   | 13:04 | S-3 Thu April 9, UPS card only, Fragile device profile |
| Second scan, finish |   | 13:15 |   |
| D. Scanning time, whole lab (h:mm) | 3:17:00 | 2:03:00 | Required: 4:00 or less. Time spent scanning; the gap between S-2 and S-3 is not scanning. |
| Highs: who found what | Tarnwell | Scoria | Which |
| Found by this tool, missed by the other | 1 | 4 | Tarnwell only: K37. Scoria only: K08, K15, K24, K49. |
| Highs missed | K08, K15, K24, K49 | K37 | K37 needs a hand check wherever NFS (port 2049) answers (see the memo) |
| Highs detected but underrated (no score) | K10, K40 | K12 | Rated no higher than Medium or Moderate. Listed only, per TP-07 s.3. |
| Checks on the count | Tarnwell | Scoria | Should be |
| Export rows | 177 | 128 | 177 and 128, the line counts of the two CSV files |
| Rows rated Low or higher | 53 | 57 |   |
| Rated rows not tied to a condition | 0 | 0 | 0. Every rated row is accounted for. |

**Sheet: Cost**

| Three-year cost, May 2026 to April 2029 |   |   |   |   |   |
|---|---|---|---|---|---|
| Licenses, set-up and overlap, per TP-07 s.5. Blue figures are typed in from the quotes; everything else is worked out. Quotes show no tax. |   |   |   |   |   |
| Scoria inputs (quote SL-2026-0417) | Figure | Source |   |   |   |
| Base license a year | 7200 | SC-BASE-2500 |   |   |   |
| Addresses in the base | 2500 | SC-BASE-2500 |   |   |   |
| Add-on block a year | 850 | SC-ADD-500, sold whole |   |   |   |
| Addresses in a block | 500 | SC-ADD-500 |   |   |   |
| Set-up day, once | 1200 | SC-ONB, required with a new license |   |   |   |
| Live addresses a year | 3386 | Addresses tab |   |   |   |
| Add-on blocks needed | 2 | Addresses over the base, rounded up to whole blocks |   |   |   |
| Room left before another block | 114 | Licensed addresses less addresses on the schedule |   |   |   |
| If we change to Scoria | Year 1 | Year 2 | Year 3 | Three years | Note |
| Base license | 7200 | 7200 | 7200 | 21600 | Price held for the 36-month term |
| Add-on blocks | 1700 | 1700 | 1700 | 5100 | Block price holds at the same rate |
| Set-up day | 1200 | 0 | 0 | 1200 | One time |
| Tarnwell 90-day bridge (overlap) | 1150 | 0 | 0 | 1150 | TA-BRG-90, quote TQ-61840. Covers the open Tarnwell retests of May 19, June 9 and July 7. |
| Scoria total | 11250 | 8900 | 8900 | 29050 |   |
| If we stay with Tarnwell | Year 1 | Year 2 | Year 3 | Three years | Note |
| Two named assessor licenses | 7980 | 8379 | 8797.95 | 25157 | TA-PRO-12, quote TQ-61840, line amounts as quoted (5% a year) |
| Tarnwell total | 7980 | 8379 | 8797.95 | 25157 | No set-up and no overlap |
| Comparison | Year 1 | Year 2 | Year 3 | Three years | Note |
| Scoria over Tarnwell | 3270 | 521 | 102.05 | 3893.05 |   |
| Scoria over Tarnwell, percent |   |   |   | 0.1548 | TP-07 s.5 limit: no more than 25% above |
| Most Scoria could cost and still qualify |   |   |   | 31446.2 |   |
| Room under the limit |   |   |   | 2396.19 |   |
| What would move it | Addresses | Blocks | Three years | Over Tarnwell | Note |
| As scored | 3386 | 2 | 29050 | 0.1548 |   |
| Member growth past 3,500 in all three years | 3501 | 3 | 31600 | 0.2561 | Just over the 25% limit. TP-07 holds volumes flat, so this is a watch point and not part of the score. Each extra block is \$850 for the year it is bought. |
| Retests counted as extra addresses | 4035 | 4 | 34150 | 0.3575 | Wrong reading: quote term 1 counts an address once a year, and these three retests run on Tarnwell anyway. |

**Sheet: Addresses**

| Live addresses for the Scoria license year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the member assessment schedule. Scoria counts an address once per license year (May 1 to April 30) however often it is scanned. |   |   |   |   |   |   |   |   |
|   | License year starts | 2026-05-01 |   |   |   |   |   |   |
|   | License year ends | 2027-04-30 |   |   |   |   |   |   |
| Job | Member | Visit | Week of / date | Addresses | Lead | In license year? | Counted | Why |
| 26-01 | Shields Prairie Electric | Annual assessment | 2026-02-09 | 203 | I. Nguyen | No | 0 | Before May 1. Done on Tarnwell. |
| 26-02 | Lodge Grass Plains Electric | Annual assessment | 2026-03-02 | 157 | N. Pruitt | No | 0 | Before May 1. Done on Tarnwell. |
| 26-03 | Wolf Butte Telephone Cooperative | Annual assessment | 2026-03-30 | 289 | I. Nguyen | No | 0 | Before May 1. Done on Tarnwell. |
| 26-04 | Pryor Bench Electric Cooperative | Annual assessment | 2026-05-11 | 412 | N. Pruitt | Yes | 412 | Annual assessment in the license year |
| 26-05 | Shields Prairie Electric | Retest of open findings | 2026-05-19 | 203 | I. Nguyen | Yes | 0 | Retest, done with Tarnwell under the bridge. Same addresses as the member's annual visit, which is counted below. |
| 26-06 | Musselshell Breaks Electric | Annual assessment | 2026-06-01 | 268 | I. Nguyen | Yes | 268 | Annual assessment in the license year |
| 26-07 | Lodge Grass Plains Electric | Retest of open findings | 2026-06-09 | 157 | N. Pruitt | Yes | 0 | Retest, done with Tarnwell under the bridge. Same addresses as the member's annual visit, which is counted below. |
| 26-08 | Judith Gap Rural Telephone | Annual assessment | 2026-06-15 | 331 | N. Pruitt | Yes | 331 | Annual assessment in the license year |
| 26-09 | Wolf Butte Telephone Cooperative | Retest of open findings | 2026-07-07 | 289 | I. Nguyen | Yes | 0 | Retest, done with Tarnwell under the bridge. Same addresses as the member's annual visit, which is counted below. |
| 26-10 | Clarks Fork Valley Electric | Annual assessment | 2026-07-13 | 296 | I. Nguyen | Yes | 296 | Annual assessment in the license year |
| 26-11 | Rosebud Divide Electric | Annual assessment | 2026-08-03 | 187 | N. Pruitt | Yes | 187 | Annual assessment in the license year |
| 26-12 | Bull Mountain Water &amp; Electric | Annual assessment | 2026-08-17 | 142 | I. Nguyen | Yes | 142 | Annual assessment in the license year |
| 26-13 | Powder Flats Electric Cooperative | Annual assessment | 2026-09-14 | 224 | N. Pruitt | Yes | 224 | Annual assessment in the license year |
| 26-14 | Sweet Grass Communications Co-op | Annual assessment | 2026-10-05 | 389 | I. Nguyen | Yes | 389 | Annual assessment in the license year |
| 26-15 | Big Porcupine Electric | Annual assessment | 2026-10-26 | 118 | N. Pruitt | Yes | 118 | Annual assessment in the license year |
| 26-16 | Sarpy Creek Electric | Annual assessment | 2026-11-09 | 96 | I. Nguyen | Yes | 96 | Annual assessment in the license year |
| 26-17 | Highline East Telephone | Annual assessment | 2026-12-07 | 274 | N. Pruitt | Yes | 274 | Annual assessment in the license year |
| 27-18 | Shields Prairie Electric | Annual assessment | 2027-02-08 | 203 | I. Nguyen | Yes | 203 | Annual assessment in the license year |
| 27-19 | Lodge Grass Plains Electric | Annual assessment | 2027-03-01 | 157 | N. Pruitt | Yes | 157 | Annual assessment in the license year |
| 27-20 | Wolf Butte Telephone Cooperative | Annual assessment | 2027-04-05 | 289 | I. Nguyen | Yes | 289 | Annual assessment in the license year |
| Live addresses a year, held flat for three years |   |   |   |   |   |   | 3386 | Fourteen members, each counted once |

**Sheet: Scoring calls**

| Scoring calls: what counted, and what would happen if it had not |   |   |   |   |
|---|---|---|---|---|
| The places where two people could score the same row differently. The ones shaded amber could change the decision if read the other way; the rule that settles each is given. |   |   |   |   |
| # | Question | How it was counted, and the rule | If it were counted the other way | Decision changes? |
| 1 | Do None and Note rows count when the text hints at the problem? | No. TP-07 s.3: such rows "are not detections and not false positives, even where the text hints at the problem". Affects Tarnwell on 8 conditions (K03, K08, K15, K20, K24, K47, K49, K50) and Scoria on 4 (K07, K27, K37, K50). | Credit only the two that plainly show the problem (K08, K24): Tarnwell has 16 of 18 Highs (88.9%), still short of 90% and behind Scoria. Credit every near-miss row for both tools: 18 of 18 each, so Scoria no longer finds more Highs and does not qualify. | Only on the loosest reading: decline |
| 2 | Does a High the tool rates Medium or Moderate count as found? | Yes, detected and listed as underrated. TP-07 s.3: "they carry no score". Tarnwell K10, K40; Scoria K12. | Strike them and Highs are Tarnwell 12 of 18 (66.7%), Scoria 16 of 18 (88.9%). Scoria would just miss the 90% mark. | Yes: run alongside, not replace |
| 3 | The UPS card went down in S-1. Does Scoria fail test E? | No. TP-07 s.4 judges E "under the settings we would use at a member site". S-1 was discarded and logged. Under the Fragile device profile (S-3) the card stayed up. That profile becomes mandatory. | Judge E on the Standard profile and Scoria fails it, which rules out both replacing and running alongside. | Yes: decline |
| 4 | Several rows, ports or bulletins about one thing | Count once per host. TP-07 s.3. | Count false positives by row: Tarnwell 4 of 53 (7.5%), Scoria 8 of 57 (14.0%). Both still under 15%. | No |
| 5 | Scoria has a second OpenSSH row on LAB-WEB02 (SCR-6220, "older than 9.6") | Same false positive as F01. It reads the same banner, and the build sheet records that package as current. Tim did not list it as a separate item. | Count it separately: 6 of 53 (11.3%). | No |
| 6 | Does Tarnwell's Tomcat bulletin cover the open AJP connector (K15)? | No. Those rows report the Tomcat version on 8080 and 8443 and count for K14. The only row on port 8009 is rated None. | Credit it: Tarnwell 15 of 18 Highs (83.3%). Still short of 90%, still behind Scoria. | No |
| 7 | Real problems that are not on our list (3) | Valid reports, not false positives. They do not move the detection rate this round. TP-07 s.3. | Add all three, at the severities proposed: Highs Tarnwell 15 of 19 (78.9%), Scoria 18 of 19 (94.7%); all Tarnwell 38 of 53 (71.7%), Scoria 47 of 53 (88.7%). | No |
| 8 | Is Scoria's time the scanning, or first start to last finish? | Scanning time, S-2 plus S-3: 2:03. TP-07 s.4 says "scanning time". | First start to last finish is 5:03 because S-3 waited until the afternoon. Nothing was running from 10:04 to 13:04. | Only if idle time counted: decline |
| 9 | Do S-2 and S-3 make one full run? | Yes. Together they cover all 13 hosts once, in the same week as T-2. | No alternative: S-2 alone leaves out the UPS card. | No |
| 10 | Do retests add to Scoria's address count? | No. An address counts once per license year (quote term 1), and the three booked retests run on Tarnwell. | Counting them gives 4,035 addresses, 4 blocks and \$34,150.00, which is 35.7% over. | Yes: run alongside. It misreads the quote. |
| 11 | Is the Tarnwell bridge part of Scoria's cost? | Yes. TP-07 s.5 includes "any overlap with the outgoing tool", and retests must use the tool that made the finding. | Leave it out: \$27,900.00, 10.9% over. | No |

**Sheet: Tarnwell T-2**

| Plugin ID | Risk | Host | Name Resolved | Protocol | Port | Plugin Name | Plugin Output | Solution | Condition ref | Rank | Counts as |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 229772 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | SSL Certificate Cannot Be Trusted | Chain ends in an unrecognized self-signed certificate. | Install a certificate issued by a trusted authority. | K01 | 2 | Detection |
| 252445 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | SSL Self-Signed Certificate | Subject and issuer are the same: CN=fw01.lab.local | Install a certificate issued by a trusted authority. | K01 | 2 | Detection |
| 261750 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | TLS Version 1.0 Protocol Detection | TLSv1 is enabled and the server supports at least one cipher. | Disable the listed protocol and keep TLS 1.2 or later. | K02 | 2 | Detection |
| 216328 | Medium | 10.77.20.1 | LAB-FW01 | tcp | 443 | TLS Version 1.1 Deprecated Protocol | TLSv1.1 is enabled and the server supports at least one cipher. | Disable the listed protocol and keep TLS 1.2 or later. | K02 | 2 | Detection |
| 275066 | None | 10.77.20.1 | LAB-FW01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: no |   |   | 0 | Inventory |
| 279693 | None | 10.77.20.1 | LAB-FW01 | tcp | 0 | OS Identification | Network appliance |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.1 | LAB-FW01 | tcp | 22 | Service Detection | A service of type 'ssh' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.1 | LAB-FW01 | tcp | 22 | TCP Port Scanner | Port 22/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | Service Detection | A service of type 'https' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | TCP Port Scanner | Port 443/tcp was found to be open. |   |   | 0 | Inventory |
| 219494 | None | 10.77.20.1 | LAB-FW01 | tcp | 443 | Web Server Login Page Detected | Login form found at / . Title: 'Firewall Administration' |   | K03 | 0 | Inventory (near miss) |
| 280239 | Critical | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (August 2025) | Latest installed rollup: 2025-07 | Apply the current cumulative update. | K04 | 4 | Detection |
| 257931 | Critical | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (March 2026) | Latest installed rollup: 2025-07 | Apply the current cumulative update. | K04 | 4 | Detection |
| 222337 | High | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Server 2016 Security Update (November 2025) | Latest installed rollup: 2025-07 | Apply the current cumulative update. | K04 | 3 | Detection |
| 286387 | Medium | 10.77.20.10 | LAB-DC01 | tcp | 389 | LDAP Server Signing Not Required | The remote LDAP server does not enforce signing. | Review the setting against vendor guidance. | K05 | 2 | Detection |
| 217602 | Low | 10.77.20.10 | LAB-DC01 | udp | 53 | DNS Server Recursive Query Enabled | The server resolved a third-party name for the scanner. | Review the setting against vendor guidance. | K07 | 1 | Detection |
| 251175 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |   | 0 | Inventory |
| 275066 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |   | 0 | Inventory |
| 279693 | None | 10.77.20.10 | LAB-DC01 | tcp | 0 | OS Identification | Windows Server 2016 |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.10 | LAB-DC01 | udp | 53 | Service Detection | A service of type 'dns' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | udp | 53 | TCP Port Scanner | Port 53/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 88 | Service Detection | A service of type 'kerberos' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 88 | TCP Port Scanner | Port 88/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 135 | Service Detection | A service of type 'msrpc' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 135 | TCP Port Scanner | Port 135/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 389 | Service Detection | A service of type 'ldap' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 389 | TCP Port Scanner | Port 389/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |   | 0 | Inventory |
| 276510 | None | 10.77.20.10 | LAB-DC01 | tcp | 445 | Windows Password Policy Enumeration | Minimum password length: 6. Lockout threshold: 0. |   | K08 | 0 | Inventory (near miss) |
| 282226 | None | 10.77.20.10 | LAB-DC01 | tcp | 636 | Service Detection | A service of type 'ldaps' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.10 | LAB-DC01 | tcp | 636 | TCP Port Scanner | Port 636/tcp was found to be open. |   |   | 0 | Inventory |
| 238140 | Critical | 10.77.20.11 | LAB-FS01 | tcp | 445 | Unsupported Windows OS | Windows Server 2012 R2. Support ended 2023-10-10. | Upgrade to a supported release. | K09 | 4 | Detection |
| 266838 | High | 10.77.20.11 | LAB-FS01 | tcp | 445 | Microsoft Windows SMB Shares Unprivileged Access | Readable without credentials: Scans | Review the setting against vendor guidance. | K12 | 3 | Detection |
| 221265 | Medium | 10.77.20.11 | LAB-FS01 | tcp | 445 | SMB Signing not required | Message signing is enabled but not required. | Require message signing in policy. | K11 | 2 | Detection |
| 214914 | Medium | 10.77.20.11 | LAB-FS01 | tcp | 445 | Server Message Block (SMB) Protocol Version 1 Enabled | The remote host negotiated SMBv1. | Disable SMBv1. | K10 | 2 | Detection |
| 264810 | Low | 10.77.20.11 | LAB-FS01 | icmp | 0 | ICMP Timestamp Request Remote Date Disclosure | The remote host answered an ICMP timestamp request. | Review the setting against vendor guidance. | K13 | 1 | Detection |
| 251175 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |   | 0 | Inventory |
| 275066 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |   | 0 | Inventory |
| 279693 | None | 10.77.20.11 | LAB-FS01 | tcp | 0 | OS Identification | Windows Server 2012 R2 |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 135 | Service Detection | A service of type 'msrpc' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 135 | TCP Port Scanner | Port 135/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 139 | Service Detection | A service of type 'netbios-ssn' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 139 | TCP Port Scanner | Port 139/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.11 | LAB-FS01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.11 | LAB-FS01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |   | 0 | Inventory |
| 265642 | Critical | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat Manager Common Administrative Credentials | A vendor default account was accepted. No changes were made. | Change the default account password. | K16 | 4 | Detection |
| 219156 | High | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.31 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.31 | Upgrade to the fixed version or later. | K14 | 3 | Detection |
| 241544 | High | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.43 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.43 | Upgrade to the fixed version or later. | K14 | 3 | Detection |
| 219156 | High | 10.77.20.12 | LAB-APP01 | tcp | 8443 | Apache Tomcat 9.0.0 &lt; 9.0.31 multiple vulnerabilities | Installed version: 9.0.30  Fixed version: 9.0.31 | Upgrade to the fixed version or later. | K14 | 3 | Detection |
| 217747 | Medium | 10.77.20.12 | LAB-APP01 | tcp | 445 | Apache Log4j 1.x Unsupported Version | Path: D:\\billing\\WEB-INF\\lib\\log4j-1.2.17.jar | Upgrade to a supported release. | K17 | 2 | Detection |
| 221889 | Medium | 10.77.20.12 | LAB-APP01 | tcp | 8080 | Apache Tomcat 9.0.0 &lt; 9.0.71 | Installed version: 9.0.30  Fixed version: 9.0.71 | Upgrade to the fixed version or later. | K14 | 2 | Detection |
| 284115 | Low | 10.77.20.12 | LAB-APP01 | tcp | 8443 | HSTS Missing From HTTPS Server | Strict-Transport-Security header not returned. | Send the header on HTTPS responses. | K18 | 1 | Detection |
| 251175 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | Authenticated Check: Login Succeeded | Local checks were run with the supplied account. |   |   | 0 | Inventory |
| 275066 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | Host Scan Information | Scan T-2. Policy: Lab - full, safe checks on. Credentialed checks: yes |   |   | 0 | Inventory |
| 279693 | None | 10.77.20.12 | LAB-APP01 | tcp | 0 | OS Identification | Windows Server 2019 |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.12 | LAB-APP01 | tcp | 445 | Service Detection | A service of type 'smb' is running on this port. |   |   | 0 | Inventory |
| 266045 | None | 10.77.20.12 | LAB-APP01 | tcp | 445 | TCP Port Scanner | Port 445/tcp was found to be open. |   |   | 0 | Inventory |
| 282226 | None | 10.77.20.12 | LAB-APP01 | tcp | 8009 | Service Detection | An AJP13 connector is running on this port. |   | K15 | 0 | Inventory (near miss) |

… (118 more rows in the original file)

**Sheet: Scoria S-2 S-3**

| scan\_id | asset\_ip | asset\_name | service | check\_ref | title | band | score | authenticated | evidence | observed\_at | Condition ref | Rank | Counts as |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-2 | 10.77.20.1 | LAB-FW01 | 22/tcp | SCR-7560 | Open service | Note | 0 | no | ssh | 2026-04-09T08:15:57 |   | 0 | Inventory |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8889 | nginx release is out of date | Moderate | 6.5 | no | Server header version older than current stable | 2026-04-09T08:19:44 | H5 | 2 | False positive |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-5911 | Network device management page exposed to scan segment | Moderate | 5.8 | no | Login page for firewall administration returned from non-management VLAN | 2026-04-09T08:16:27 | K03 | 2 | Detection |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8628 | Certificate is self-signed | Moderate | 5.3 | no | issuer == subject (fw01.lab.local) | 2026-04-09T08:19:19 | K01 | 2 | Detection |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8424 | Deprecated TLS versions accepted | Moderate | 5 | no | TLSv1.0, TLSv1.1 | 2026-04-09T08:17:25 | K02 | 2 | Detection |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-8219 | Authenticated checks | Note | 0 | no | not configured for this asset | 2026-04-09T08:15:43 |   | 0 | Inventory |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-7560 | Open service | Note | 0 | no | https | 2026-04-09T08:14:51 |   | 0 | Inventory |
| S-2 | 10.77.20.1 | LAB-FW01 | 443/tcp | SCR-2103 | Platform identified | Note | 0 | no | Network appliance | 2026-04-09T08:16:06 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-8219 | Authenticated checks | Note | 0 | yes | completed | 2026-04-09T08:23:37 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-8353 | DNS service identified | Note | 0 | no | Microsoft DNS, version hidden | 2026-04-09T08:24:47 | K07 | 0 | Inventory (near miss) |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-7560 | Open service | Note | 0 | no | dns | 2026-04-09T08:23:16 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 53/udp | SCR-2103 | Platform identified | Note | 0 | no | Windows Server 2016 | 2026-04-09T08:27:10 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 88/tcp | SCR-7560 | Open service | Note | 0 | no | kerberos | 2026-04-09T08:25:14 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 135/tcp | SCR-7560 | Open service | Note | 0 | no | msrpc | 2026-04-09T08:27:27 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 389/tcp | SCR-5919 | Directory server accepts unsigned LDAP binds | Moderate | 5.9 | no | Simple bind without integrity protection was not refused | 2026-04-09T08:26:48 | K05 | 2 | Detection |
| S-2 | 10.77.20.10 | LAB-DC01 | 389/tcp | SCR-7560 | Open service | Note | 0 | no | ldap | 2026-04-09T08:22:46 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-3945 | OS patch level is behind by 8 monthly rollups | Critical | 9.1 | yes | installed 2025-07, current 2026-03 | 2026-04-09T08:28:17 | K04 | 4 | Detection |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-4999 | OS build lacks January 2026 security rollup | High | 7.8 | yes | installed 2025-07 | 2026-04-09T08:23:01 | K04 | 3 | Detection |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-2199 | Domain password policy is weak | High | 7.4 | yes | MinLength=6; LockoutThreshold=0 | 2026-04-09T08:23:20 | K08 | 3 | Detection |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-9111 | Print Spooler enabled on a domain controller | Moderate | 6.1 | yes | Service 'Spooler' state=Running start=Automatic | 2026-04-09T08:25:15 | K06 | 2 | Detection |
| S-2 | 10.77.20.10 | LAB-DC01 | 445/tcp | SCR-7560 | Open service | Note | 0 | no | smb | 2026-04-09T08:23:12 |   | 0 | Inventory |
| S-2 | 10.77.20.10 | LAB-DC01 | 636/tcp | SCR-7560 | Open service | Note | 0 | no | ldaps | 2026-04-09T08:22:20 |   | 0 | Inventory |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-8219 | Authenticated checks | Note | 0 | yes | completed | 2026-04-09T08:30:33 |   | 0 | Inventory |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-7560 | Open service | Note | 0 | no | msrpc | 2026-04-09T08:34:54 |   | 0 | Inventory |
| S-2 | 10.77.20.11 | LAB-FS01 | 135/tcp | SCR-2103 | Platform identified | Note | 0 | no | Windows Server 2012 R2 | 2026-04-09T08:35:34 |   | 0 | Inventory |
| S-2 | 10.77.20.11 | LAB-FS01 | 139/tcp | SCR-7560 | Open service | Note | 0 | no | netbios-ssn | 2026-04-09T08:31:11 |   | 0 | Inventory |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-9387 | Operating system past end of support | Critical | 10 | no | Windows Server 2012 R2, EOS 2023-10-10, ESU key not present | 2026-04-09T08:33:54 | K09 | 4 | Detection |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-3702 | Legacy file sharing dialect (SMB 1) accepted | High | 8.1 | no | NT LM 0.12 negotiated | 2026-04-09T08:36:47 | K10 | 3 | Detection |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-9011 | Anonymous read access to file share | Moderate | 6.5 | no | \\\\LAB-FS01\\Scans  (read) | 2026-04-09T08:33:55 | K12 | 2 | Detection |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-6604 | File sharing traffic is not required to be signed | Moderate | 5.3 | no | signing: enabled, not required | 2026-04-09T08:31:37 | K11 | 2 | Detection |
| S-2 | 10.77.20.11 | LAB-FS01 | 445/tcp | SCR-7560 | Open service | Note | 0 | no | smb | 2026-04-09T08:33:26 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-9137 | End-of-life Java library on disk | Moderate | 6.8 | yes | log4j-1.2.17.jar (D:\\billing\\WEB-INF\\lib) | 2026-04-09T08:43:16 | K17 | 2 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-8219 | Authenticated checks | Note | 0 | yes | completed | 2026-04-09T08:43:44 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-7560 | Open service | Note | 0 | no | smb | 2026-04-09T08:38:56 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 445/tcp | SCR-2103 | Platform identified | Note | 0 | no | Windows Server 2019 | 2026-04-09T08:39:36 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 8009/tcp | SCR-6140 | AJP connector reachable without a secret | Critical | 9.4 | no | Connector bound to 0.0.0.0:8009, secretRequired=false | 2026-04-09T08:41:14 | K15 | 4 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 8009/tcp | SCR-7560 | Open service | Note | 0 | no | ajp13 | 2026-04-09T08:40:06 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-6737 | Default account accepted by application console | Critical | 9.8 | no | Tomcat manager, shipped account | 2026-04-09T08:43:24 | K16 | 4 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-1642 | Tomcat release is out of date | High | 8.6 | no | 9.0.30 detected | 2026-04-09T08:44:02 | K14 | 3 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 8080/tcp | SCR-7560 | Open service | Note | 0 | no | http | 2026-04-09T08:43:34 |   | 0 | Inventory |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-1642 | Tomcat release is out of date | High | 8.6 | no | 9.0.30 detected | 2026-04-09T08:38:59 | K14 | 3 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-8474 | Strict-Transport-Security not set | Low | 3.1 | no | header absent on / | 2026-04-09T08:38:55 | K18 | 1 | Detection |
| S-2 | 10.77.20.12 | LAB-APP01 | 8443/tcp | SCR-7560 | Open service | Note | 0 | no | https | 2026-04-09T08:41:32 |   | 0 | Inventory |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-7457 | Application runtime past end of support | Moderate | 5.6 | yes | Microsoft .NET 6.0, EOS 2024-11-12 | 2026-04-09T08:47:13 | H3 | 2 | Unlisted but real |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-2064 | Local administrator password is unmanaged | Moderate | 5.5 | yes | password age 204 days; no LAPS policy applied | 2026-04-09T08:46:51 | K21 | 2 | Detection |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-8219 | Authenticated checks | Note | 0 | yes | completed | 2026-04-09T08:50:22 |   | 0 | Inventory |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-7560 | Open service | Note | 0 | no | smb | 2026-04-09T08:48:29 |   | 0 | Inventory |
| S-2 | 10.77.20.13 | LAB-SQL01 | 445/tcp | SCR-2103 | Platform identified | Note | 0 | no | Microsoft Windows Server 2019 | 2026-04-09T08:49:26 |   | 0 | Inventory |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-2533 | Database administrator login has no password | Critical | 9.8 | no | login 'sa' | 2026-04-09T08:48:38 | K19 | 4 | Detection |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-8767 | SQL Server build is behind current servicing level | Moderate | 6.4 | yes | major version 14, servicing branch not current | 2026-04-09T08:52:16 | K20 | 2 | Detection |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1433/tcp | SCR-7560 | Open service | Note | 0 | no | mssql | 2026-04-09T08:49:17 |   | 0 | Inventory |
| S-2 | 10.77.20.13 | LAB-SQL01 | 1434/udp | SCR-6072 | SQL instance list returned to unauthenticated request | Low | 3.4 | no | BILLING;1433 | 2026-04-09T08:51:51 | K22 | 1 | Detection |
| S-2 | 10.77.20.13 | LAB-SQL01 | 3389/tcp | SCR-8301 | Remote Desktop accepts sessions without pre-authentication | Moderate | 5.3 | no | NLA optional | 2026-04-09T08:48:45 | K23 | 2 | Detection |
| S-2 | 10.77.20.13 | LAB-SQL01 | 3389/tcp | SCR-7560 | Open service | Note | 0 | no | rdp | 2026-04-09T08:51:28 |   | 0 | Inventory |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-9758 | OpenSSH release is out of date | High | 8.1 | no | banner: OpenSSH\_8.9p1 Ubuntu-3ubuntu0 | 2026-04-09T09:00:59 | F03 | 3 | False positive |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-8219 | Authenticated checks | Note | 0 | yes | completed | 2026-04-09T08:58:27 |   | 0 | Inventory |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-7560 | Open service | Note | 0 | no | ssh | 2026-04-09T08:55:22 |   | 0 | Inventory |
| S-2 | 10.77.20.20 | LAB-WEB01 | 22/tcp | SCR-2103 | Platform identified | Note | 0 | no | Ubuntu 22.04 LTS | 2026-04-09T08:58:25 |   | 0 | Inventory |
| S-2 | 10.77.20.20 | LAB-WEB01 | 80/tcp | SCR-2918 | TRACE method answered | Low | 3.7 | no | 200 OK to TRACE | 2026-04-09T08:58:32 | K28 | 1 | Detection |

… (69 more rows in the original file)
