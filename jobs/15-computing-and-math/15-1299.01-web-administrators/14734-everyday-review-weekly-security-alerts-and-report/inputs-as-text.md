# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-07A\_Web\_Incident\_Report.docx

[Open the file](inputs/SEC-07A_Web_Incident_Report.docx) · Word document, 38 KB

| **Incident no.**                 |     |
|----------------------------------|-----|
| **Severity (SEC-07 s.5)**        |     |
| **Type**                         |     |
| **Systems affected**             |     |
| **Start / end (CDT)**            |     |
| **First alert (alert ID, time)** |     |
| **Date determined**              |     |
| **Prepared by / date**           |     |
| **Distribution**                 |     |

#### 1. Summary

#### 2. Timeline (CDT)

| **Date and time** | **Event** | **Source (log or record)** |
|-------------------|-----------|----------------------------|
|                   |           |                            |
|                   |           |                            |
|                   |           |                            |
|                   |           |                            |
|                   |           |                            |

#### 3. Sources and method

#### 4. Impact

**Service:**

**Accounts:**

**Data and people:**

#### 5. What is inferred and what is not known

#### 6. Actions taken

| **Date and time** | **Action** | **By** |
|-------------------|------------|--------|
|                   |            |        |
|                   |            |        |
|                   |            |        |

#### 7. Actions needed

| **Action** | **Owner** | **Deadline** |
|------------|-----------|--------------|
|            |           |              |
|            |           |              |
|            |           |              |
|            |           |              |
|            |           |              |

#### 8. Evidence held

#### Appendix (address lists, account lists)

## SEC-07\_Web\_Monitoring\_and\_Incident\_Reporting.pdf

[Open the file](inputs/SEC-07_Web_Monitoring_and_Incident_Reporting.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
San Jacinto Contractor Safety Council
SEC-07  Rev. 4
Owner: Director of Information Technology. Effective February 2, 2026.
Page 1
SEC-07 Web Monitoring and Incident Reporting
1. Purpose and scope
This procedure covers the public website, the member portal, the servers behind them and the SSH bastion. It
sets out how alerts are reviewed, what counts as an incident, who is told, and what the report contains.
2. Weekly review
The Web Administrator reviews every alert from the previous Monday to Sunday on the first working day of the
week. The review uses the logs, not the alert text alone. If the logs show related activity that did not raise an alert,
it is included with the alert it belongs to.
3. Grouping
Alerts that come from the same activity (shared addresses, method, target or accounts) are one incident and carry
one incident number. An incident runs from the first related event to the last, including any trial run beforehand
and any later use of what was obtained.
4. Disposition of each alert
Code
Use for
Severity
INC
Part of an incident. Enter the incident number from the register.
1 or 2
ATT
Hostile or unsolicited probing that gained no access and did not affect service. Log only,
no report.
3
OK
Authorized or expected activity: known systems, approved changes, crawlers, ordinary
user error.
n/a
FP
False positive: legitimate use that a rule wrongly matched. Tell the Portal Developer if the
rule needs tuning.
n/a
In Finding and evidence, say in a sentence or two what the activity was and what in the logs supports that: the
address, the responses, the change number. Another administrator should be able to check it.
5. Severity and who is told
Severity
Definition
Report goes to
When
1
Confirmed unauthorized access to
Restricted data, to a server, or to an
administrator account.
Director of IT; Privacy and Compliance
Officer; President and CEO; Member
Services Manager if member or trainee
accounts are involved
Phone the first two at
once. Written report
the same working
day.
2
Unauthorized access to an account with no
Restricted data seen; or service unavailable
or degraded for 15 minutes or more
because of hostile traffic.
Director of IT; Network and Systems
Administrator; Vice President, Training
Operations
Written report within
one working day of
review.
3
Attempt only. No access, no service impact.
Nobody. Alert log entry.
Weekly review
A service is degraded in any 5-minute clock interval (:00, :05, :10 ...) in which 10% or more of requests to that
host return a 5xx status. Duration is counted from the start of the first such interval to the end of the last.
An account counts as accessed if someone other than its owner signed in. An account whose password was
accepted but which was stopped at MFA was not accessed, but its password is known to the attacker; list it
separately.

--- page 2 of 2 ---
San Jacinto Contractor Safety Council
SEC-07  Rev. 4
Owner: Director of Information Technology. Effective February 2, 2026.
Page 2
6. The incident report
One SEC-07A form per incident. The people who read it are not all technical, so the summary is in plain language.
The report:
•  states counts with what was counted (attempts, accounts or people) and the log they came from;
•  gives all times in CDT;
•  lists every source address, and for floods the number of addresses with the list attached or in an appendix;
•  lists every account accessed, by account ID and company ID, with what was viewed, exported or changed on
each;
•  gives the number of people whose Restricted data was obtained and the data elements, from the Portal data
sheet;
•  separates what the logs show from what is inferred, and says what is not known;
•  lists actions already taken with who took them, and actions still needed with an owner and a deadline.
Do not put passwords, session IDs or personal data in the report. Account IDs and company IDs are enough;
Member Services holds the names.
7. Notification
The Privacy and Compliance Officer alone decides whether individuals, member companies or the Texas
Attorney General must be notified under Business and Commerce Code chapter 521, and drafts any notice. The
report supplies the facts and the date on which the breach was determined. Nobody else contacts affected people
or companies about an incident until she has decided, except that Member Services may phone an account
owner to secure an account.
8. Who can do what
Action
Owner
Lock an account, end its sessions, force a password reset
Portal Developer
Block addresses, change nginx or WAF rules
Network and Systems Administrator
Contact account owners and member companies
Member Services Manager
Copy and hold logs
Web Administrator
Public statement, website notice
Communications Manager, after the President
and CEO approves
```

## Web\_Alert\_Log\_2026.xlsx

[Open the file](inputs/Web_Alert_Log_2026.xlsx) · Excel workbook, 13 KB

**Sheet: W20 (May 11-17)**

| Web alert log - week 20, Monday May 11 to Sunday May 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported from the monitor Mon May 18, 2026 07:30 CDT. Columns A-I come from the monitor; J-O are completed at the weekly review (SEC-07 section 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | First seen (CDT) | Last seen (CDT) | Rule | Monitor priority | Host | Source | Count | Monitor message | Disposition | SEC-07 severity | Incident no. | Finding and evidence | Reviewed by | Review date |
| W20-01 | 2026-05-11 02:17 | 2026-05-11 02:54 | SSH-01 | Medium | bast01 | 198.19.88.3 | 94 | 94 failed SSH connections from one address |   |   |   |   |   |   |
| W20-02 | 2026-05-11 06:04 | 2026-05-11 06:54 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 192.0.2.66 | 56 | 56 failed sign-ins from one address |   |   |   |   |   |   |
| W20-03 | 2026-05-11 13:21 | 2026-05-11 13:22 | WAF-942360 | Medium | portal.sjcontractorsafety.org | 192.0.2.10 | 3 | Blocked. Matched "select ... from the union" in ARGS:note: 'Have students select their respirator size from the union of chart A and chart B' |   |   |   |   |   |   |
| W20-04 | 2026-05-11 23:18 | 2026-05-11 23:22 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.18.144.27 | 71 | 71 not-found (404) responses to one address |   |   |   |   |   |   |
| W20-05 | 2026-05-12 09:22 | 2026-05-12 09:22 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US, MX |   |   |   |   |   |   |
| W20-06 | 2026-05-12 18:52 | 2026-05-12 19:46 | SSH-01 | Medium | bast01 | 203.0.113.66 | 171 | 171 failed SSH connections from one address |   |   |   |   |   |   |
| W20-07 | 2026-05-12 19:42 | 2026-05-12 19:48 | AUTH-02 | Low | portal.sjcontractorsafety.org | 24.238.189.93 | 11 | 11 failed sign-ins on account T-408607 |   |   |   |   |   |   |
| W20-08 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 192.0.2.201 | 214 | Blocked. SQL injection detected via libinjection in ARGS:q |   |   |   |   |   |   |
| W20-09 | 2026-05-12 22:05 | 2026-05-13 00:48 | SCAN-01 | Low | portal.sjcontractorsafety.org | 192.0.2.202 | 747 | 747 not-found (404) responses to one address |   |   |   |   |   |   |
| W20-10 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-941100 | Medium | portal.sjcontractorsafety.org | 192.0.2.201 | 114 | Blocked. XSS detected via libinjection in ARGS:q |   |   |   |   |   |   |
| W20-11 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-930100 | Medium | portal.sjcontractorsafety.org | 192.0.2.202 | 241 | Blocked. Path traversal (/../) in REQUEST\_URI |   |   |   |   |   |   |
| W20-12 | 2026-05-13 11:05 | 2026-05-13 11:55 | RATE-01 | High | portal.sjcontractorsafety.org | multiple | 25139 | 25,139 requests to host in period |   |   |   |   |   |   |
| W20-13 | 2026-05-13 11:05 | 2026-05-13 11:40 | 5XX-01 | High | portal.sjcontractorsafety.org | - | 10928 | 10,928 5xx responses in period |   |   |   |   |   |   |
| W20-14 | 2026-05-13 11:10 | 2026-05-13 11:35 | UPT-01 | High | portal.sjcontractorsafety.org | - | 6 | Check failed 6 consecutive times; recovered 11:40:03 |   |   |   |   |   |   |
| W20-15 | 2026-05-14 05:23 | 2026-05-14 05:52 | RATE-02 | Low | portal.sjcontractorsafety.org | 192.0.2.180 | 2196 | 2,196 requests from one address |   |   |   |   |   |   |
| W20-16 | 2026-05-14 05:30 | 2026-05-14 05:30 | FIM-01 | Medium | web01 | - | 6 | 6 entries added, removed or changed since last run |   |   |   |   |   |   |
| W20-17 | 2026-05-14 05:35 | 2026-05-14 05:35 | FIM-01 | Medium | app01 | - | 5 | 5 entries added, removed or changed since last run |   |   |   |   |   |   |
| W20-18 | 2026-05-14 10:18 | 2026-05-14 10:18 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US, MX |   |   |   |   |   |   |
| W20-19 | 2026-05-14 15:27 | 2026-05-14 15:36 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 203.0.113.142 | 62 | Blocked. SQL injection detected via libinjection in ARGS:q |   |   |   |   |   |   |
| W20-20 | 2026-05-15 02:10 | 2026-05-15 02:26 | RATE-02 | Low | www.sjcontractorsafety.org | 198.18.77.140 | 1150 | 1,150 requests from one address |   |   |   |   |   |   |
| W20-21 | 2026-05-15 03:52 | 2026-05-15 03:56 | SCAN-01 | Low | www.sjcontractorsafety.org | 203.0.113.88 | 118 | 118 not-found (404) responses to one address |   |   |   |   |   |   |
| W20-22 | 2026-05-15 09:03 | 2026-05-15 09:03 | WAF-944150 | Medium | portal.sjcontractorsafety.org | 198.51.100.9 | 6 | Blocked. Log4j / JNDI expression in REQUEST\_HEADERS:User-Agent |   |   |   |   |   |   |
| W20-23 | 2026-05-15 21:06 | 2026-05-15 21:34 | SSH-01 | Medium | bast01 | 198.18.9.240 | 58 | 58 failed SSH connections from one address |   |   |   |   |   |   |
| W20-24 | 2026-05-16 01:12 | 2026-05-16 04:45 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.23 | 431 | 431 failed sign-ins from one address |   |   |   |   |   |   |
| W20-25 | 2026-05-16 01:12 | 2026-05-16 04:46 | AUTH-03 | High | portal.sjcontractorsafety.org | multiple | 2710 | Site-wide failed sign-ins above threshold (2710 in period) |   |   |   |   |   |   |
| W20-26 | 2026-05-16 01:12 | 2026-05-16 04:44 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 203.0.113.35 | 414 | 414 failed sign-ins from one address |   |   |   |   |   |   |
| W20-27 | 2026-05-16 01:12 | 2026-05-16 04:46 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.61 | 428 | 428 failed sign-ins from one address |   |   |   |   |   |   |
| W20-28 | 2026-05-16 01:12 | 2026-05-16 04:43 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 203.0.113.119 | 417 | 417 failed sign-ins from one address |   |   |   |   |   |   |
| W20-29 | 2026-05-16 01:13 | 2026-05-16 04:44 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.174 | 428 | 428 failed sign-ins from one address |   |   |   |   |   |   |
| W20-30 | 2026-05-16 05:30 | 2026-05-16 05:30 | FIM-01 | Medium | web01 | - | 4 | 4 entries added, removed or changed since last run |   |   |   |   |   |   |
| W20-31 | 2026-05-16 13:48 | 2026-05-16 13:50 | WAF-930100 | Medium | www.sjcontractorsafety.org | 198.19.203.15 | 17 | Blocked. Path traversal (/../) in REQUEST\_URI |   |   |   |   |   |   |
| W20-32 | 2026-05-17 02:05 | 2026-05-17 02:15 | UPT-01 | High | portal, www | - | 3 | Check failed 3 consecutive times; recovered 02:20:03 |   |   |   |   |   |   |
| W20-33 | 2026-05-17 05:30 | 2026-05-17 05:30 | FIM-01 | Medium | web01 | - | 7 | 7 entries added, removed or changed since last run |   |   |   |   |   |   |
| W20-34 | 2026-05-17 14:06 | 2026-05-17 14:34 | AUTH-05 | Medium | portal.sjcontractorsafety.org | 203.0.113.201 | 7 | 7 different accounts signed in from one address within 60 min |   |   |   |   |   |   |
| W20-35 | 2026-05-17 14:24 | 2026-05-17 14:24 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 203.0.113.201 | 1 | K-1080 signed in from NL; countries seen in prior 30 days: US |   |   |   |   |   |   |
| W20-36 | 2026-05-17 20:11 | 2026-05-17 20:15 | SCAN-01 | Low | portal.sjcontractorsafety.org | 198.19.61.204 | 64 | 64 not-found (404) responses to one address |   |   |   |   |   |   |

**Sheet: W19 (May 4-10)**

| Web alert log - week 19, Monday May 4 to Sunday May 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Review complete 2026-05-11, B. Hughes. No incidents. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | First seen (CDT) | Last seen (CDT) | Rule | Monitor priority | Host | Source | Count | Monitor message | Disposition | SEC-07 severity | Incident no. | Finding and evidence | Reviewed by | Review date |
| W19-01 | 2026-05-04 06:07 | 2026-05-04 06:58 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 192.0.2.66 | 49 | 49 failed sign-ins from one address | OK | n/a |   | Deer Park kiosk address, Monday class check-in. 44 accounts, 1-2 tries each, all then signed in (portal audit 06:07-06:59). | B. Hughes | 2026-05-11 |
| W19-02 | 2026-05-04 17:30 | 2026-05-04 17:38 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.18.201.9 | 83 | 83 not-found (404) responses to one address | ATT | 3 |   | WordPress and config-file probing. All 83 are 404; no other requests from the address this week. | B. Hughes | 2026-05-11 |
| W19-03 | 2026-05-05 03:11 | 2026-05-05 04:20 | SSH-01 | Medium | bast01 | 198.19.140.77 | 122 | 122 failed SSH connections from one address | ATT | 3 |   | Guessing root and common names, all closed at preauth. Every accepted login this week is a publickey login by staff or svc-ansible. | B. Hughes | 2026-05-11 |
| W19-04 | 2026-05-05 10:02 | 2026-05-05 10:02 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US | OK | n/a |   | D. Patterson phoned the coordinator 5/5: working from the Monterrey office through May 29. MFA passed. Expect repeats from this address until then. | B. Hughes | 2026-05-11 |
| W19-05 | 2026-05-06 05:30 | 2026-05-06 05:30 | FIM-01 | Medium | web01 | - | 2 | 2 entries added, removed or changed since last run | OK | n/a |   | Both files are in CHG-2026-056 (www holiday banner, 5/5 16:10). Nothing else changed. | B. Hughes | 2026-05-11 |
| W19-06 | 2026-05-06 12:14 | 2026-05-06 12:14 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 198.18.60.2 | 14 | Blocked. SQL injection detected via libinjection in ARGS:q | ATT | 3 |   | 14 requests to /courses/search, all 403 at the WAF. No 200s from the address. | B. Hughes | 2026-05-11 |
| W19-07 | 2026-05-07 11:25 | 2026-05-07 11:30 | AUTH-02 | Low | portal.sjcontractorsafety.org | 73.166.12.90 | 8 | 8 failed sign-ins on account T-431907 | OK | n/a |   | Same US home address as earlier sign-ins; owner reset password 11:31 and signed in 11:32. | B. Hughes | 2026-05-11 |
| W19-08 | 2026-05-07 14:40 | 2026-05-07 14:41 | WAF-941100 | Medium | portal.sjcontractorsafety.org | 192.0.2.10 | 2 | Blocked. XSS detected via libinjection in ARGS:body | FP | n/a |   | Staff member S-052 pasting a formatted e-mail into a class announcement from HQ. Sent rule and sample to T. Austin for tuning. | B. Hughes | 2026-05-11 |
| W19-09 | 2026-05-08 22:48 | 2026-05-08 23:31 | SSH-01 | Medium | bast01 | 203.0.113.190 | 61 | 61 failed SSH connections from one address | ATT | 3 |   | As W19-03. No accepted login from the address. | B. Hughes | 2026-05-11 |
| W19-10 | 2026-05-09 09:15 | 2026-05-09 09:19 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.19.12.118 | 52 | 52 not-found (404) responses to one address | ATT | 3 |   | Generic probing, all 404. | B. Hughes | 2026-05-11 |
| W19-11 | 2026-05-10 04:02 | 2026-05-10 04:09 | RATE-02 | Low | www.sjcontractorsafety.org | 198.18.77.140 | 611 | 611 requests from one address | OK | n/a |   | RankHarborBot crawling public course pages. All 200/301, response times normal. Not worth a block yet. | B. Hughes | 2026-05-11 |

**Sheet: Incident register**

| Web incident register 2026 |   |   |   |   |
|---|---|---|---|---|
| Numbers are issued in order. Register is updated by the Director of IT when a report is accepted. |   |   |   |   |
| Incident no. | Date | Severity | Description | Status |
| INC-2026-001 | 2026-01-22 | 2 | Portal unavailable 41 min after request flood on /login | Closed 2026-01-30 |
| INC-2026-002 | 2026-02-17 | 2 | One trainee account used by a third party; transcript viewed (Confidential) | Closed 2026-02-27 |
| INC-2026-003 | 2026-04-09 | 2 | Coordinator account left signed in on shared PC at member company; roster page viewed | Closed 2026-04-15 |

## Web\_Reference.xlsx

[Open the file](inputs/Web_Reference.xlsx) · Excel workbook, 14 KB

**Sheet: Systems and logs**

| Item | Detail |
|---|---|
| web01 | nginx reverse proxy and ModSecurity WAF (OWASP CRS, blocking). Serves www and portal. |
| app01 | Portal application (portal-api) and its audit log. Reached only through web01. |
| bast01 | SSH bastion. Publickey only; password sign-in is off. |
| web01 access log | Both hosts in one file. Local time (CDT, UTC-5). Static files under /static are not logged. |
| Access log format | client\_ip - - \[time\] host "request" status bytes "referer" "user agent" rt=seconds sid=portal session waf=rule ID ("-" = not matched) |
| Status codes | 401 on /api/auth/login = wrong name or password. 202 = password correct, MFA code asked for. 200 = signed in. 403 with a waf rule = blocked by the WAF. 429 = turned away by an nginx rule. |
| Portal audit log | Written by the portal. Time is UTC. session\_id is the same value as sid in the access log. |
| login\_ref | One-way hash of the user name typed. The portal does not log the name itself. Same name, same hash. |
| acct\_id | Filled when the user name belongs to a portal account. T- trainee, K- company coordinator, S- staff. Blank with NO\_ACCOUNT when it does not. |
| geo | Country of the source address at sign-in, from the portal GeoIP table. |
| MFA | Required for staff. Optional for coordinators. Not offered to trainees. MFA\_REQUIRED is written once the password is accepted; LOGIN\_OK follows only if the code is right. |
| Active sessions | Portal sessions last 14 days unless the user signs out, or the password is reset by the owner or by an administrator. |
| AIDE | File integrity check on web01 (05:30) and app01 (05:35) daily. Baseline is refreshed after each run, so each report shows one day of change. |
| Log retention | web01 and bast01 logs 35 days; portal audit log 13 months. Copy to \\\\sjfs01\\it\\incidents\\&lt;incident no.&gt;\\ to keep longer. |

**Sheet: Known addresses**

| Address | Who | Notes |
|---|---|---|
| 192.0.2.10 | HQ office, Houston | Staff |
| 192.0.2.12 | Staff VPN exit | Staff |
| 192.0.2.66 | Deer Park training center | Classroom kiosks; check-in 06:00-07:00, heaviest Monday |
| 192.0.2.74 | Baytown training center | Classroom kiosks |
| 192.0.2.82 | La Porte training center | Classroom kiosks |
| 192.0.2.150 | Pierwatch uptime monitor | Both hosts every 5 minutes |
| 192.0.2.180 | Barbours Cut Olefins gate system | Card verification API (/api/verify), from 04:45 daily. Written agreement allows up to 1,000 requests per 5 minutes during turnarounds; turnaround in progress May 11-29. |
| 192.0.2.201, 192.0.2.202 | Tidemark Assurance, external scan | Only during an approved change window |

**Sheet: Change calendar**

| Change | Type | System | Start (CDT) | End (CDT) | Owner | Detail | Status |
|---|---|---|---|---|---|---|---|
| CHG-2026-056 | Standard | www | 2026-05-05 16:00 | 2026-05-05 16:30 | B. Hughes | Holiday schedule banner. /var/www/www/index.html, /var/www/www/css/banner.css | Done |
| CHG-2026-058 | Standard | bast01 | 2026-05-07 13:00 | 2026-05-07 13:15 | H. Banks | Remove SSH key of departed contractor | Done |
| CHG-2026-059 | Standard | web01, app01 | 2026-05-13 21:30 | 2026-05-13 22:30 | T. Austin | Portal release 4.12.0 (class waitlist). app01: /opt/portal/releases/4.12.0/ (3 files), /opt/portal/current, portal-api.service. web01: /var/www/portal/index.html; static app.4113 js and css replaced by app.4120 | Done |
| CHG-2026-060 | Standard | web01 | 2026-05-17 02:00 | 2026-05-17 02:30 | H. Banks | Monthly OS patching and reboot: kernel, openssl, openssl-libs, nginx. www and portal down about 15 minutes | Done |
| CHG-2026-061 | Standard | portal | 2026-05-12 21:00 | 2026-05-13 02:00 | H. Banks | Quarterly external vulnerability scan by Tidemark Assurance from 192.0.2.201 and .202. WAF left in blocking mode | Done |
| CHG-2026-062E | Emergency | web01 | 2026-05-13 11:39 | 2026-05-13 11:45 | H. Banks | Added /etc/nginx/conf.d/search\_guard.conf: /courses/search returns 429 when the request has no www or portal referer. Approved by phone, L. Oliver. Left in place | Done |
| CHG-2026-063 | Standard | app01 | 2026-05-20 21:30 | 2026-05-20 22:00 | T. Austin | Portal release 4.12.1 | Scheduled |
| STD-04 | Standing | web01 |   |   | automatic | TLS certificate renewal, /etc/letsencrypt/live/sjcontractorsafety.org/ (cert, chain, fullchain, privkey). Runs 00:17 when under 30 days remain | Standing approval |

**Sheet: Monitor rules**

| Monitor rules |   |
|---|---|
| First seen, Last seen and Count on an alert cover all matching events in the burst, not only those needed to reach the threshold. |   |
| Rule | Fires when |
| AUTH-01 | 25 or more failed sign-ins from one address in 60 min |
| AUTH-02 | 8 or more failed sign-ins on one account in 30 min |
| AUTH-03 | 100 or more failed sign-ins site-wide in 15 min |
| AUTH-04 | Coordinator or staff sign-in from outside the US |
| AUTH-05 | 5 or more accounts signed in from one address in 60 min, address not on the known list |
| RATE-01 | More than 1,000 requests to one host in a 5-minute interval |
| RATE-02 | 300 or more requests from one address in 5 min |
| 5XX-01 | 10% or more of requests to a host return 5xx in a 5-minute interval |
| SCAN-01 | 40 or more 404s to one address in 10 min |
| UPT-01 | Two or more uptime checks in a row fail |
| SSH-01 | 30 or more failed SSH connections from one address in 60 min |
| FIM-01 | AIDE reports any difference |
| WAF-nnnnnn | ModSecurity CRS rule nnnnnn blocked a request; one alert per address and rule |

**Sheet: Portal data**

| Request | What it returns or does | Data class |
|---|---|---|
| GET /api/account/summary | Account owner name, e-mail, role, company | Confidential |
| GET /api/trainee/{id}/profile | Name, home address, phone, date of birth, ID type and number (driver license or TWIC), photo | Restricted |
| GET /api/trainee/{id}/transcript | Name, council ID, course history | Confidential |
| GET /trainee/{id}/card.pdf | Wallet card: name, photo, council ID, current courses | Confidential |
| PUT /api/account/contact | Changes the e-mail or phone on the account. Password-reset links go to the e-mail on the account | Confidential |
| GET /api/company/{id}/roster | On-screen roster: name, council ID, course status | Confidential |
| GET /api/company/{id}/roster.csv | Roster export, one row per trainee: name, council ID, date of birth, ID type and number, course status. Audit log records the row count | Restricted |
| GET /api/verify/{id} | Course status (current / not current) only | Public by agreement |
| GET /courses/... | Course catalog and search | Public |

**Sheet: Member companies**

| Company ID | Company | Trainees on roster |
|---|---|---|
| C-0148 | Galena Tank Cleaning | 76 |
| C-0159 | Carpenters Bayou Coatings | 238 |
| C-0160 | Cloverleaf HVAC Industrial | 262 |
| C-0169 | La Porte Hydroblasting | 441 |
| C-0170 | Alvin Boilermakers | 56 |
| C-0173 | Barbers Hill Excavation | 296 |
| C-0181 | Dickinson Bayou Painting | 120 |
| C-0184 | Tri-Bayou Crane &amp; Rigging | 97 |
| C-0198 | Greens Bayou Inspection | 321 |
| C-0202 | Sims Bayou Safety Staffing | 73 |
| C-0206 | Old River Welding &amp; Fabrication | 316 |
| C-0236 | Spencer Highway Equipment Rental | 340 |
| C-0264 | Goat Island Scaffolding | 309 |
| C-0329 | Highlands Refractory | 116 |
| C-0336 | Jacintoport Rope Access | 323 |
| C-0338 | Red Bluff Demolition | 129 |
| C-0356 | Channelview Valve Repair | 214 |
| C-0417 | Redfish Mechanical Contractors | 212 |
| C-0484 | Vince Bayou Pipe Services | 181 |
| C-0514 | Cedar Bayou Insulation | 92 |
| C-0516 | Texas Avenue Technical Staffing | 184 |
| C-0538 | Clear Creek Civil | 351 |
| C-0544 | San Leon Marine Contractors | 388 |
| C-0554 | Mont Belvieu Field Services | 316 |
| C-0629 | Trinity Bay Fire Protection | 373 |
| C-0658 | Seabrook Catalyst Handling | 84 |
| C-0674 | Crosby Heat Exchanger | 304 |
| C-0689 | Lynchburg Steel Erectors | 54 |
| C-0700 | Pelican Island Dock Services | 242 |
| C-0706 | Brays Turnaround Group | 310 |
| C-0709 | Chocolate Bayou Constructors | 421 |
| C-0752 | Kemah Environmental | 372 |
| C-0755 | Fairmont Parkway Analyzers | 278 |
| C-0776 | Battleground Electric &amp; Instrument | 172 |
| C-0950 | Morgans Point Industrial Services | 300 |
| C-0956 | Buffalo Bend Controls | 312 |

**Sheet: Contacts**

| Name | Position | E-mail | Phone |
|---|---|---|---|
| Sara Nichols | President and CEO | snichols@sjcontractorsafety.org | 713-555-0101 |
| Laura Oliver | Director of Information Technology | loliver@sjcontractorsafety.org | 713-555-0120 |
| Hector Banks | Network and Systems Administrator | hbanks@sjcontractorsafety.org | 713-555-0122 |
| Billy Hughes | Web Administrator | bhughes@sjcontractorsafety.org | 713-555-0124 |
| Thuy Austin | Portal Developer | taustin@sjcontractorsafety.org | 713-555-0125 |
| Hannah Salazar | Privacy and Compliance Officer | hsalazar@sjcontractorsafety.org | 713-555-0110 |
| Luis Boyd | Vice President, Training Operations | lboyd@sjcontractorsafety.org | 713-555-0130 |
| Donna Patterson | Member Services Manager | dpatterson@sjcontractorsafety.org | 713-555-0140 |
| Rebecca Gonzalez | Communications Manager | rgonzalez@sjcontractorsafety.org | 713-555-0150 |

## aide\_20260511-20260517.txt

[Open the file](inputs/aide_20260511-20260517.txt) · text, 15 KB

```
==============================================================================
HOST web01   REPORT 2026-05-11
==============================================================================
Start timestamp: 2026-05-11 05:30:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	38214

End timestamp: 2026-05-11 05:31:33 -0500 (run time: 1m 31s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-11
==============================================================================
Start timestamp: 2026-05-11 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27690

End timestamp: 2026-05-11 05:35:43 -0500 (run time: 0m 41s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-12
==============================================================================
Start timestamp: 2026-05-12 05:30:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	38214

End timestamp: 2026-05-12 05:31:01 -0500 (run time: 0m 59s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-12
==============================================================================
Start timestamp: 2026-05-12 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27690

End timestamp: 2026-05-12 05:35:50 -0500 (run time: 0m 48s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-13
==============================================================================
Start timestamp: 2026-05-13 05:30:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	38214

End timestamp: 2026-05-13 05:30:45 -0500 (run time: 0m 43s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-13
==============================================================================
Start timestamp: 2026-05-13 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27690

End timestamp: 2026-05-13 05:36:08 -0500 (run time: 1m 6s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-14
==============================================================================
Start timestamp: 2026-05-14 05:30:02 -0500 (AIDE 0.16)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	38215
  Added entries:		3
  Removed entries:		2
  Changed entries:		1

---------------------------------------------------
Added entries:
---------------------------------------------------

f++++++++++++++++: /etc/nginx/conf.d/search_guard.conf
f++++++++++++++++: /var/www/portal/static/js/app.4120.js
f++++++++++++++++: /var/www/portal/static/css/app.4120.css

---------------------------------------------------
Removed entries:
---------------------------------------------------

f----------------: /var/www/portal/static/js/app.4113.js
f----------------: /var/www/portal/static/css/app.4113.css

---------------------------------------------------
Changed entries:
---------------------------------------------------

f   ...    .C... : /var/www/portal/index.html

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /etc/nginx/conf.d/search_guard.conf
  Size     : <NONE>                           | 418
  Mtime    : <NONE>                           | 2026-05-13 11:39:22 -0500
  SHA256   : <NONE>                           | zUf687U1HoFePOzcOerp8KIyA9a7CO0J
                                                z7lg7msPBbU=

File: /var/www/portal/static/js/app.4120.js
  Size     : <NONE>                           | 418830
  Mtime    : <NONE>                           | 2026-05-13 21:41:00 -0500
  SHA256   : <NONE>                           | uzXOir6b5sCPcpvZ8ufVIrq+AZeh7cHt
                                                TxZTOzreJdg=

File: /var/www/portal/static/css/app.4120.css
  Size     : <NONE>                           | 61204
  Mtime    : <NONE>                           | 2026-05-13 21:41:00 -0500
  SHA256   : <NONE>                           | LjBAQ5MERZnn7ZrokaA7Ag0KCUePPjnX
                                                QNbTL4Sp+g8=

File: /var/www/portal/index.html
  Mtime    : 2026-03-17 12:42:45 -0500        | 2026-05-13 21:41:00 -0500
  SHA256   : fRllq1gohHZg6qyhNx+uyzxundppB1bW | ioHel6TJpGbT2NYrVGmzXN5o5eysVndY
             PVw8vHdFbQE=                     | KrUZhhXnXoU=

End timestamp: 2026-05-14 05:31:01 -0500 (run time: 0m 59s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-14
==============================================================================
Start timestamp: 2026-05-14 05:35:02 -0500 (AIDE 0.16)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	27693
  Added entries:		3
  Removed entries:		0
  Changed entries:		2

---------------------------------------------------
Added entries:
---------------------------------------------------

f++++++++++++++++: /opt/portal/releases/4.12.0/portal-api.jar
f++++++++++++++++: /opt/portal/releases/4.12.0/BUILD_INFO
f++++++++++++++++: /opt/portal/releases/4.12.0/migrations/V4_12__class_waitlist.sql

---------------------------------------------------
Changed entries:
---------------------------------------------------

f   ...    .C... : /opt/portal/current
f   ...    .C... : /etc/systemd/system/portal-api.service

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /opt/portal/releases/4.12.0/portal-api.jar
  Size     : <NONE>                           | 48120774
  Mtime    : <NONE>                           | 2026-05-13 21:41:00 -0500
  SHA256   : <NONE>                           | ZRR54Cov6UxGy5w8t3sukZVODA4TgsG3
                                                V1hi6IYi8vg=

File: /opt/portal/releases/4.12.0/BUILD_INFO
  Size     : <NONE>                           | 212
  Mtime    : <NONE>                           | 2026-05-13 21:41:00 -0500
  SHA256   : <NONE>                           | VsWFs47Z476ABFH0l+oLvfqYVw3a4nyl
                                                Owo/oGgjwaU=

File: /opt/portal/releases/4.12.0/migrations/V4_12__class_waitlist.sql
  Size     : <NONE>                           | 3344
  Mtime    : <NONE>                           | 2026-05-13 21:41:00 -0500
  SHA256   : <NONE>                           | UNehBd4CbDndwjdxFsdaU5GESn7WNF+a
                                                dIApiQb4rw8=

File: /opt/portal/current
  Mtime    : 2026-04-19 09:46:34 -0500        | 2026-05-13 21:44:00 -0500
  SHA256   : osFCI4p54Y2NSgNc+rcPiMwigFLjumD5 | MKovBnR1+voiVe9CZxnyC9hB79YuSVud
             TLlNBqsRuQU=                     | Do2mb/h/GwY=

File: /etc/systemd/system/portal-api.service
  Mtime    : 2026-04-02 19:31:27 -0500        | 2026-05-13 21:44:00 -0500
  SHA256   : 22dZLUcLBKVmz2Qzxpej5Ej3WuN9aaHB | aJjTcfkt4t6sR8U4B8cdV+9vbLNEQzg9
             cXvf06OEz9w=                     | 3DircShDROU=

End timestamp: 2026-05-14 05:36:04 -0500 (run time: 1m 2s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-15
==============================================================================
Start timestamp: 2026-05-15 05:30:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	38215

End timestamp: 2026-05-15 05:31:30 -0500 (run time: 1m 28s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-15
==============================================================================
Start timestamp: 2026-05-15 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27693

End timestamp: 2026-05-15 05:35:54 -0500 (run time: 0m 52s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-16
==============================================================================
Start timestamp: 2026-05-16 05:30:02 -0500 (AIDE 0.16)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	38215
  Added entries:		0
  Removed entries:		0
  Changed entries:		4

---------------------------------------------------
Changed entries:
---------------------------------------------------

f   ...    .C... : /etc/letsencrypt/live/sjcontractorsafety.org/cert.pem
f   ...    .C... : /etc/letsencrypt/live/sjcontractorsafety.org/chain.pem
f   ...    .C... : /etc/letsencrypt/live/sjcontractorsafety.org/fullchain.pem
f   ...    .C... : /etc/letsencrypt/live/sjcontractorsafety.org/privkey.pem

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /etc/letsencrypt/live/sjcontractorsafety.org/cert.pem
  Size     : 1846                             | 1850
  Mtime    : 2026-04-13 21:44:32 -0500        | 2026-05-16 00:17:12 -0500
  SHA256   : M1M7iqYS7vZb0EiyVCdL5VR63IPDX1O9 | 9g4dGTl+pWMy3aeXXpe2+rNmFo9swF66
             FvtTo14nhg8=                     | pK89tQvL9ts=

File: /etc/letsencrypt/live/sjcontractorsafety.org/chain.pem
  Mtime    : 2026-03-07 15:00:38 -0500        | 2026-05-16 00:17:12 -0500
  SHA256   : IdxNb4bIJHPVq/qrCiHBGXQPhyq0eKj/ | dyRECDpX3p1BuAQ5VjddniPb4pVdBt62
             rVD8YYRPoFY=                     | +GKUG7UzaNA=

File: /etc/letsencrypt/live/sjcontractorsafety.org/fullchain.pem
  Size     : 3647                             | 3651
  Mtime    : 2026-04-19 21:46:22 -0500        | 2026-05-16 00:17:12 -0500
  SHA256   : ayMwzbeoYH7zBhDcjlRAXr1beutcwkxQ | jwybi2Ai+pAzHU/N7Qr0Pd9i7HuEGd3+
             2VVnOqqoBQ0=                     | 7OgTEXtccPs=

File: /etc/letsencrypt/live/sjcontractorsafety.org/privkey.pem
  Mtime    : 2026-03-17 09:32:55 -0500        | 2026-05-16 00:17:12 -0500
  SHA256   : nmf5BdwnenCFYW0B0MoL1hHGknn8gSPE | dIsUa8/WYB/E9E7DxF90C3j1hHk5w3GS
             Jd+IZB0hTFA=                     | QMdfZfmh/sA=

End timestamp: 2026-05-16 05:31:05 -0500 (run time: 1m 3s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-16
==============================================================================
Start timestamp: 2026-05-16 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27693

End timestamp: 2026-05-16 05:36:35 -0500 (run time: 1m 33s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST web01   REPORT 2026-05-17
==============================================================================
Start timestamp: 2026-05-17 05:30:02 -0500 (AIDE 0.16)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	38217
  Added entries:		2
  Removed entries:		0
  Changed entries:		5

---------------------------------------------------
Added entries:
---------------------------------------------------

f++++++++++++++++: /boot/vmlinuz-5.14.0-611.49.1.el9_7.x86_64
f++++++++++++++++: /boot/initramfs-5.14.0-611.49.1.el9_7.x86_64.img

---------------------------------------------------
Changed entries:
---------------------------------------------------

f   ...    .C... : /usr/sbin/nginx
f   ...    .C... : /usr/bin/openssl
f   ...    .C... : /usr/lib64/libssl.so.3.5.1
f   ...    .C... : /usr/lib64/libcrypto.so.3.5.1
f   ...    .C... : /boot/grub2/grubenv

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /boot/vmlinuz-5.14.0-611.49.1.el9_7.x86_64
  Size     : <NONE>                           | 15204168
  Mtime    : <NONE>                           | 2026-05-17 02:03:00 -0500
  SHA256   : <NONE>                           | GYAMx0Kqq/sdCcgHoNptGj3JMrDWv3Uz
                                                9FL+aa2NV6s=

File: /boot/initramfs-5.14.0-611.49.1.el9_7.x86_64.img
  Size     : <NONE>                           | 88120331
  Mtime    : <NONE>                           | 2026-05-17 02:03:00 -0500
  SHA256   : <NONE>                           | 9BnV4DJlXkD3UteLRTMH8t4uaWl4So5a
                                                zNQzISmLdhg=

File: /usr/sbin/nginx
  Size     : 1422864                          | 1423120
  Mtime    : 2026-04-05 18:10:12 -0500        | 2026-05-17 02:03:00 -0500
  SHA256   : OJ/jmL9ZHxaiAVEtx7RV3GITyvf6s15L | MEanr26OZ/tRwlPWRGd4jJT3Xl8qEm6I
             fRwqvizNUzQ=                     | lZCq8fatGcU=

File: /usr/bin/openssl
  Mtime    : 2026-04-12 10:25:17 -0500        | 2026-05-17 02:02:00 -0500
  SHA256   : JmRvo1XhHOV8hxo3BRWwO5yNwQ9+FPjb | GvsOPBpaImepkVQE5FoonXZQORkuel/3
             M3aaRse82+s=                     | PfWEDjhl5G8=

File: /usr/lib64/libssl.so.3.5.1
  Size     : 1189400                          | 1189432
  Mtime    : 2026-03-19 17:15:25 -0500        | 2026-05-17 02:02:00 -0500
  SHA256   : Y6wc82+fU6HQoVKOgPZSMFfEzg0jotp7 | q0z6ZMyRSEui+mw6tj2vM2o6KTmpsJq+
             VEARAxAkF+s=                     | ZvF/ITDae8Q=

File: /usr/lib64/libcrypto.so.3.5.1
  Size     : 6021880                          | 6022008
  Mtime    : 2026-03-18 22:18:00 -0500        | 2026-05-17 02:02:00 -0500
  SHA256   : RahIfymBPyhOl+GgI27f+ZuoX6sfhveH | mgyp18hf/PMQnM8pyd/12asuLsp+r9ll
             opPonNGhWyM=                     | QUsdRF6aCJg=

File: /boot/grub2/grubenv
  Mtime    : 2026-03-13 08:33:13 -0500        | 2026-05-17 02:03:00 -0500
  SHA256   : IBJ1cC0+SoWCGAJt1S/CjTh9eDZYYVkF | OBTG/He0O7b1UsctIXAtcwViHl0CWnRD
             jEUcg8hlJpk=                     | RYBv8bifVMI=

End timestamp: 2026-05-17 05:31:30 -0500 (run time: 1m 28s)
Database refreshed after run: /var/lib/aide/aide.db.gz

==============================================================================
HOST app01   REPORT 2026-05-17
==============================================================================
Start timestamp: 2026-05-17 05:35:02 -0500 (AIDE 0.16)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	27693

End timestamp: 2026-05-17 05:36:22 -0500 (run time: 1m 20s)
Database refreshed after run: /var/lib/aide/aide.db.gz
```

## bast01\_secure\_20260511-20260517.log

[Open the file](inputs/bast01_secure_20260511-20260517.log) · log, 77 KB

```
May 11 02:17:08 bast01 sshd[21080]: Invalid user pi from 198.19.88.3 port 44643
May 11 02:17:09 bast01 sshd[21080]: Connection closed by invalid user pi 198.19.88.3 port 44643 [preauth]
May 11 02:17:32 bast01 sshd[21129]: Invalid user jenkins from 198.19.88.3 port 40929
May 11 02:17:33 bast01 sshd[21129]: Connection closed by invalid user jenkins 198.19.88.3 port 40929 [preauth]
May 11 02:17:41 bast01 sshd[21168]: Invalid user nagios from 198.19.88.3 port 36358
May 11 02:17:42 bast01 sshd[21168]: Connection closed by invalid user nagios 198.19.88.3 port 36358 [preauth]
May 11 02:18:02 bast01 sshd[21193]: Invalid user ubuntu from 198.19.88.3 port 39161
May 11 02:18:03 bast01 sshd[21193]: Connection closed by invalid user ubuntu 198.19.88.3 port 39161 [preauth]
May 11 02:18:16 bast01 sshd[21236]: Invalid user www from 198.19.88.3 port 49645
May 11 02:18:16 bast01 sshd[21236]: Connection closed by invalid user www 198.19.88.3 port 49645 [preauth]
May 11 02:18:36 bast01 sshd[21277]: Invalid user jenkins from 198.19.88.3 port 38259
May 11 02:18:37 bast01 sshd[21277]: Connection closed by invalid user jenkins 198.19.88.3 port 38259 [preauth]
May 11 02:18:51 bast01 sshd[21305]: Invalid user oracle from 198.19.88.3 port 44960
May 11 02:18:51 bast01 sshd[21305]: Connection closed by invalid user oracle 198.19.88.3 port 44960 [preauth]
May 11 02:19:20 bast01 sshd[21319]: Invalid user test from 198.19.88.3 port 37038
May 11 02:19:20 bast01 sshd[21319]: Connection closed by invalid user test 198.19.88.3 port 37038 [preauth]
May 11 02:19:55 bast01 sshd[21365]: Connection closed by authenticating user root 198.19.88.3 port 59876 [preauth]
May 11 02:20:19 bast01 sshd[21401]: Connection closed by authenticating user root 198.19.88.3 port 39490 [preauth]
May 11 02:20:54 bast01 sshd[21449]: Invalid user postgres from 198.19.88.3 port 38489
May 11 02:20:55 bast01 sshd[21449]: Connection closed by invalid user postgres 198.19.88.3 port 38489 [preauth]
May 11 02:21:34 bast01 sshd[21456]: Invalid user ftpuser from 198.19.88.3 port 57294
May 11 02:21:34 bast01 sshd[21456]: Connection closed by invalid user ftpuser 198.19.88.3 port 57294 [preauth]
May 11 02:21:47 bast01 sshd[21497]: Connection closed by authenticating user root 198.19.88.3 port 38841 [preauth]
May 11 02:22:19 bast01 sshd[21525]: Invalid user ubuntu from 198.19.88.3 port 53592
May 11 02:22:20 bast01 sshd[21525]: Connection closed by invalid user ubuntu 198.19.88.3 port 53592 [preauth]
May 11 02:22:58 bast01 sshd[21544]: Invalid user pi from 198.19.88.3 port 46441
May 11 02:22:59 bast01 sshd[21544]: Connection closed by invalid user pi 198.19.88.3 port 46441 [preauth]
May 11 02:23:06 bast01 sshd[21599]: Invalid user nagios from 198.19.88.3 port 45548
May 11 02:23:06 bast01 sshd[21599]: Connection closed by invalid user nagios 198.19.88.3 port 45548 [preauth]
May 11 02:23:31 bast01 sshd[21614]: Invalid user admin from 198.19.88.3 port 40183
May 11 02:23:31 bast01 sshd[21614]: Connection closed by invalid user admin 198.19.88.3 port 40183 [preauth]
May 11 02:23:44 bast01 sshd[21625]: Invalid user admin from 198.19.88.3 port 36306
May 11 02:23:44 bast01 sshd[21625]: Connection closed by invalid user admin 198.19.88.3 port 36306 [preauth]
May 11 02:24:02 bast01 sshd[21640]: Invalid user test from 198.19.88.3 port 35205
May 11 02:24:02 bast01 sshd[21640]: Connection closed by invalid user test 198.19.88.3 port 35205 [preauth]
May 11 02:24:18 bast01 sshd[21664]: Invalid user user from 198.19.88.3 port 46344
May 11 02:24:19 bast01 sshd[21664]: Connection closed by invalid user user 198.19.88.3 port 46344 [preauth]
May 11 02:24:52 bast01 sshd[21703]: Invalid user admin from 198.19.88.3 port 52105
May 11 02:24:53 bast01 sshd[21703]: Connection closed by invalid user admin 198.19.88.3 port 52105 [preauth]
May 11 02:25:24 bast01 sshd[21744]: Invalid user postgres from 198.19.88.3 port 52512
May 11 02:25:25 bast01 sshd[21744]: Connection closed by invalid user postgres 198.19.88.3 port 52512 [preauth]
May 11 02:25:54 bast01 sshd[21766]: Invalid user postgres from 198.19.88.3 port 48909
May 11 02:25:55 bast01 sshd[21766]: Connection closed by invalid user postgres 198.19.88.3 port 48909 [preauth]
May 11 02:26:16 bast01 sshd[21799]: Invalid user admin from 198.19.88.3 port 45123
May 11 02:26:16 bast01 sshd[21799]: Connection closed by invalid user admin 198.19.88.3 port 45123 [preauth]
May 11 02:26:51 bast01 sshd[21820]: Invalid user deploy from 198.19.88.3 port 46010
May 11 02:26:51 bast01 sshd[21820]: Connection closed by invalid user deploy 198.19.88.3 port 46010 [preauth]
May 11 02:27:28 bast01 sshd[21878]: Invalid user admin from 198.19.88.3 port 46368
May 11 02:27:29 bast01 sshd[21878]: Connection closed by invalid user admin 198.19.88.3 port 46368 [preauth]
May 11 02:27:37 bast01 sshd[21905]: Invalid user git from 198.19.88.3 port 36414
May 11 02:27:38 bast01 sshd[21905]: Connection closed by invalid user git 198.19.88.3 port 36414 [preauth]
May 11 02:28:01 bast01 sshd[21950]: Invalid user nagios from 198.19.88.3 port 49569
May 11 02:28:02 bast01 sshd[21950]: Connection closed by invalid user nagios 198.19.88.3 port 49569 [preauth]
May 11 02:28:22 bast01 sshd[22004]: Connection closed by authenticating user root 198.19.88.3 port 38499 [preauth]
May 11 02:28:34 bast01 sshd[22047]: Invalid user www from 198.19.88.3 port 37822
May 11 02:28:35 bast01 sshd[22047]: Connection closed by invalid user www 198.19.88.3 port 37822 [preauth]
May 11 02:29:06 bast01 sshd[22079]: Invalid user test from 198.19.88.3 port 48880
May 11 02:29:06 bast01 sshd[22079]: Connection closed by invalid user test 198.19.88.3 port 48880 [preauth]
May 11 02:29:25 bast01 sshd[22092]: Invalid user admin from 198.19.88.3 port 55116
May 11 02:29:26 bast01 sshd[22092]: Connection closed by invalid user admin 198.19.88.3 port 55116 [preauth]
May 11 02:29:47 bast01 sshd[22141]: Connection closed by authenticating user root 198.19.88.3 port 33287 [preauth]
May 11 02:30:04 bast01 sshd[22176]: Invalid user pi from 198.19.88.3 port 41748
May 11 02:30:04 bast01 sshd[22176]: Connection closed by invalid user pi 198.19.88.3 port 41748 [preauth]
May 11 02:30:36 bast01 sshd[22209]: Invalid user admin from 198.19.88.3 port 53741
May 11 02:30:36 bast01 sshd[22209]: Connection closed by invalid user admin 198.19.88.3 port 53741 [preauth]
May 11 02:31:08 bast01 sshd[22219]: Connection closed by authenticating user root 198.19.88.3 port 42185 [preauth]
May 11 02:31:16 bast01 sshd[22270]: Invalid user www from 198.19.88.3 port 47839
May 11 02:31:16 bast01 sshd[22270]: Connection closed by invalid user www 198.19.88.3 port 47839 [preauth]
May 11 02:31:35 bast01 sshd[22297]: Invalid user www from 198.19.88.3 port 47416
May 11 02:31:35 bast01 sshd[22297]: Connection closed by invalid user www 198.19.88.3 port 47416 [preauth]
May 11 02:31:55 bast01 sshd[22318]: Connection closed by authenticating user root 198.19.88.3 port 35187 [preauth]
May 11 02:32:30 bast01 sshd[22375]: Invalid user git from 198.19.88.3 port 56033
May 11 02:32:30 bast01 sshd[22375]: Connection closed by invalid user git 198.19.88.3 port 56033 [preauth]
May 11 02:32:43 bast01 sshd[22409]: Invalid user admin from 198.19.88.3 port 56274
May 11 02:32:44 bast01 sshd[22409]: Connection closed by invalid user admin 198.19.88.3 port 56274 [preauth]
May 11 02:33:19 bast01 sshd[22437]: Invalid user www from 198.19.88.3 port 47003
May 11 02:33:19 bast01 sshd[22437]: Connection closed by invalid user www 198.19.88.3 port 47003 [preauth]
May 11 02:33:35 bast01 sshd[22483]: Invalid user test from 198.19.88.3 port 58286
May 11 02:33:35 bast01 sshd[22483]: Connection closed by invalid user test 198.19.88.3 port 58286 [preauth]
May 11 02:34:01 bast01 sshd[22539]: Connection closed by authenticating user root 198.19.88.3 port 41632 [preauth]
May 11 02:34:40 bast01 sshd[22552]: Invalid user oracle from 198.19.88.3 port 43976
May 11 02:34:41 bast01 sshd[22552]: Connection closed by invalid user oracle 198.19.88.3 port 43976 [preauth]
May 11 02:35:01 bast01 sshd[22611]: Invalid user ubuntu from 198.19.88.3 port 45625
May 11 02:35:01 bast01 sshd[22611]: Connection closed by invalid user ubuntu 198.19.88.3 port 45625 [preauth]
May 11 02:35:25 bast01 sshd[22669]: Connection closed by authenticating user root 198.19.88.3 port 52928 [preauth]
May 11 02:35:37 bast01 sshd[22727]: Connection closed by authenticating user root 198.19.88.3 port 38984 [preauth]
May 11 02:36:02 bast01 sshd[22781]: Invalid user jenkins from 198.19.88.3 port 47438
May 11 02:36:03 bast01 sshd[22781]: Connection closed by invalid user jenkins 198.19.88.3 port 47438 [preauth]
May 11 02:36:40 bast01 sshd[22797]: Connection closed by authenticating user root 198.19.88.3 port 53204 [preauth]
May 11 02:37:18 bast01 sshd[22827]: Invalid user deploy from 198.19.88.3 port 43557
May 11 02:37:18 bast01 sshd[22827]: Connection closed by invalid user deploy 198.19.88.3 port 43557 [preauth]
May 11 02:37:26 bast01 sshd[22886]: Invalid user postgres from 198.19.88.3 port 48433
May 11 02:37:26 bast01 sshd[22886]: Connection closed by invalid user postgres 198.19.88.3 port 48433 [preauth]
May 11 02:37:40 bast01 sshd[22911]: Invalid user www from 198.19.88.3 port 60406
May 11 02:37:41 bast01 sshd[22911]: Connection closed by invalid user www 198.19.88.3 port 60406 [preauth]
May 11 02:37:52 bast01 sshd[22950]: Invalid user deploy from 198.19.88.3 port 49822
May 11 02:37:52 bast01 sshd[22950]: Connection closed by invalid user deploy 198.19.88.3 port 49822 [preauth]
May 11 02:38:14 bast01 sshd[22972]: Invalid user oracle from 198.19.88.3 port 54090
May 11 02:38:14 bast01 sshd[22972]: Connection closed by invalid user oracle 198.19.88.3 port 54090 [preauth]
May 11 02:38:53 bast01 sshd[23003]: Invalid user pi from 198.19.88.3 port 36614
May 11 02:38:54 bast01 sshd[23003]: Connection closed by invalid user pi 198.19.88.3 port 36614 [preauth]
May 11 02:39:09 bast01 sshd[23042]: Invalid user test from 198.19.88.3 port 50242
May 11 02:39:10 bast01 sshd[23042]: Connection closed by invalid user test 198.19.88.3 port 50242 [preauth]
May 11 02:39:21 bast01 sshd[23082]: Connection closed by authenticating user root 198.19.88.3 port 36202 [preauth]
May 11 02:39:47 bast01 sshd[23111]: Invalid user ubuntu from 198.19.88.3 port 41008
May 11 02:39:48 bast01 sshd[23111]: Connection closed by invalid user ubuntu 198.19.88.3 port 41008 [preauth]
May 11 02:40:05 bast01 sshd[23146]: Invalid user test from 198.19.88.3 port 38054
May 11 02:40:05 bast01 sshd[23146]: Connection closed by invalid user test 198.19.88.3 port 38054 [preauth]
May 11 02:40:17 bast01 sshd[23165]: Connection closed by authenticating user root 198.19.88.3 port 36117 [preauth]
May 11 02:40:39 bast01 sshd[23170]: Invalid user ubuntu from 198.19.88.3 port 36408
May 11 02:40:40 bast01 sshd[23170]: Connection closed by invalid user ubuntu 198.19.88.3 port 36408 [preauth]
May 11 02:41:14 bast01 sshd[23217]: Connection closed by authenticating user root 198.19.88.3 port 42549 [preauth]
May 11 02:41:38 bast01 sshd[23257]: Invalid user postgres from 198.19.88.3 port 48845
May 11 02:41:38 bast01 sshd[23257]: Connection closed by invalid user postgres 198.19.88.3 port 48845 [preauth]
May 11 02:42:06 bast01 sshd[23260]: Invalid user postgres from 198.19.88.3 port 35537
May 11 02:42:07 bast01 sshd[23260]: Connection closed by invalid user postgres 198.19.88.3 port 35537 [preauth]
May 11 02:42:32 bast01 sshd[23264]: Invalid user jenkins from 198.19.88.3 port 52338
May 11 02:42:32 bast01 sshd[23264]: Connection closed by invalid user jenkins 198.19.88.3 port 52338 [preauth]
May 11 02:43:07 bast01 sshd[23287]: Connection closed by authenticating user root 198.19.88.3 port 37171 [preauth]
May 11 02:43:19 bast01 sshd[23302]: Invalid user git from 198.19.88.3 port 56997
May 11 02:43:19 bast01 sshd[23302]: Connection closed by invalid user git 198.19.88.3 port 56997 [preauth]
May 11 02:43:58 bast01 sshd[23328]: Invalid user git from 198.19.88.3 port 50589

… (the rest is in the original file)
```

## portal\_audit\_20260511-20260517.csv

[Open the file](inputs/portal_audit_20260511-20260517.csv) · CSV table, 685 KB

| ts\_utc | event | login\_ref | acct\_id | role | company\_id | src\_ip | geo | session\_id | detail |
|---|---|---|---|---|---|---|---|---|---|
| 2026-05-11T05:14:48Z | LOGIN\_OK | 555c35c988ad | T-428456 | trainee | C-0516 | 172.58.7.174 | US | 6db4e41a45 | PASSWORD |
| 2026-05-11T05:21:17Z | LOGIN\_OK | a884d04157ae | T-429161 | trainee | C-0516 | 98.195.218.246 | US | 3f49ce42e4 | PASSWORD |
| 2026-05-11T05:21:30Z | LOGIN\_OK | 87a816376cb1 | T-430809 | trainee | C-0554 | 99.48.222.241 | US | ae007dc044 | PASSWORD |
| 2026-05-11T05:22:38Z | REGISTRATION | a884d04157ae | T-429161 | trainee | C-0516 | 98.195.218.246 | US | 3f49ce42e4 |   |
| 2026-05-11T05:22:40Z | REGISTRATION | 87a816376cb1 | T-430809 | trainee | C-0554 | 99.48.222.241 | US | ae007dc044 |   |
| 2026-05-11T05:22:42Z | LOGOUT | 87a816376cb1 | T-430809 | trainee | C-0554 | 99.48.222.241 | US | ae007dc044 |   |
| 2026-05-11T05:28:30Z | LOGIN\_OK | 1f3a668f92ab | T-449290 | trainee | C-0629 | 108.65.148.247 | US | dcd7bfddf3 | PASSWORD |
| 2026-05-11T05:29:10Z | LOGOUT | 1f3a668f92ab | T-449290 | trainee | C-0629 | 108.65.148.247 | US | dcd7bfddf3 |   |
| 2026-05-11T05:35:12Z | LOGIN\_OK | 76c51104cc18 | T-420209 | trainee | C-0198 | 73.206.223.202 | US | 60a724908f | PASSWORD |
| 2026-05-11T05:35:49Z | LOGOUT | 76c51104cc18 | T-420209 | trainee | C-0198 | 73.206.223.202 | US | 60a724908f |   |
| 2026-05-11T05:59:34Z | LOGIN\_OK | 1f909f0bcc02 | T-415401 | trainee | C-0356 | 98.200.254.106 | US | 5aebbd9b8d | PASSWORD |
| 2026-05-11T06:26:08Z | LOGIN\_OK | 374c9316b9d5 | T-414391 | trainee | C-0148 | 98.200.116.184 | US | de4a920647 | PASSWORD |
| 2026-05-11T06:32:02Z | LOGIN\_OK | f983c3d13e4b | T-431133 | trainee | C-0776 | 76.30.104.237 | US | 37da8281b8 | PASSWORD |
| 2026-05-11T06:33:22Z | REGISTRATION | f983c3d13e4b | T-431133 | trainee | C-0776 | 76.30.104.237 | US | 37da8281b8 |   |
| 2026-05-11T06:33:47Z | LOGOUT | f983c3d13e4b | T-431133 | trainee | C-0776 | 76.30.104.237 | US | 37da8281b8 |   |
| 2026-05-11T06:52:08Z | LOGIN\_OK | d708d2f8c56b | T-404004 | trainee | C-0709 | 99.48.145.235 | US | b8d39ec36a | PASSWORD |
| 2026-05-11T06:54:09Z | LOGIN\_OK | fe113b8e298f | T-444448 | trainee | C-0538 | 76.142.191.19 | US | 38074e50d2 | PASSWORD |
| 2026-05-11T06:54:38Z | LOGOUT | fe113b8e298f | T-444448 | trainee | C-0538 | 76.142.191.19 | US | 38074e50d2 |   |
| 2026-05-11T07:19:31Z | LOGIN\_OK | d60e392b1a6a | T-415142 | trainee | C-0544 | 24.238.176.176 | US | c22c088f55 | PASSWORD |
| 2026-05-11T07:29:43Z | LOGIN\_FAIL | 904201078c2f | T-444736 | trainee | C-0544 | 76.30.20.218 | US |   | BAD\_PASSWORD |
| 2026-05-11T07:30:08Z | LOGIN\_OK | d11a4bde446c | T-443618 | trainee | C-0264 | 73.206.91.139 | US | a971231ac7 | PASSWORD |
| 2026-05-11T07:30:20Z | LOGIN\_OK | 904201078c2f | T-444736 | trainee | C-0544 | 76.30.20.218 | US | 573bc67e68 | PASSWORD |
| 2026-05-11T07:30:53Z | REGISTRATION | d11a4bde446c | T-443618 | trainee | C-0264 | 73.206.91.139 | US | a971231ac7 |   |
| 2026-05-11T07:41:14Z | LOGIN\_OK | 79bd393dddfd | T-432655 | trainee | C-0336 | 107.77.164.74 | US | 3c59f72e02 | PASSWORD |
| 2026-05-11T07:41:52Z | LOGOUT | 79bd393dddfd | T-432655 | trainee | C-0336 | 107.77.164.74 | US | 3c59f72e02 |   |
| 2026-05-11T07:53:21Z | LOGIN\_OK | 3c6f5cdcde08 | T-435972 | trainee | C-0169 | 98.195.59.50 | US | 7ae10cc009 | PASSWORD |
| 2026-05-11T07:54:21Z | REGISTRATION | 3c6f5cdcde08 | T-435972 | trainee | C-0169 | 98.195.59.50 | US | 7ae10cc009 |   |
| 2026-05-11T08:06:17Z | LOGIN\_OK | a921d3e28c36 | T-431566 | trainee | C-0776 | 174.197.137.124 | US | 528c2b51af | PASSWORD |
| 2026-05-11T08:08:10Z | REGISTRATION | a921d3e28c36 | T-431566 | trainee | C-0776 | 174.197.137.124 | US | 528c2b51af |   |
| 2026-05-11T08:16:26Z | LOGIN\_FAIL | d50b5b26873a | T-446234 | trainee | C-0516 | 99.114.165.182 | US |   | BAD\_PASSWORD |
| 2026-05-11T08:16:39Z | LOGIN\_OK | d50b5b26873a | T-446234 | trainee | C-0516 | 99.114.165.182 | US | 8ce31e0a57 | PASSWORD |
| 2026-05-11T08:41:06Z | LOGIN\_OK | d8f3696ec918 | T-447882 | trainee | C-0181 | 76.30.244.139 | US | a5a7157c66 | PASSWORD |
| 2026-05-11T08:43:15Z | REGISTRATION | d8f3696ec918 | T-447882 | trainee | C-0181 | 76.30.244.139 | US | a5a7157c66 |   |
| 2026-05-11T09:04:19Z | LOGIN\_FAIL | 3ae9628e771b |   |   |   | 99.114.198.90 | US |   | NO\_ACCOUNT |
| 2026-05-11T09:04:31Z | LOGIN\_OK | ef8869704e8f | T-425828 | trainee | C-0184 | 99.114.198.90 | US | c9d90eec1b | PASSWORD |
| 2026-05-11T09:05:55Z | REGISTRATION | ef8869704e8f | T-425828 | trainee | C-0184 | 99.114.198.90 | US | c9d90eec1b |   |
| 2026-05-11T09:21:30Z | LOGIN\_OK | c100522e82ee | T-433157 | trainee | C-0755 | 172.56.215.93 | US | 333ed3893a | PASSWORD |
| 2026-05-11T09:22:53Z | REGISTRATION | c100522e82ee | T-433157 | trainee | C-0755 | 172.56.215.93 | US | 333ed3893a |   |
| 2026-05-11T09:23:22Z | LOGOUT | c100522e82ee | T-433157 | trainee | C-0755 | 172.56.215.93 | US | 333ed3893a |   |
| 2026-05-11T09:37:09Z | LOGIN\_OK | 60be316c5078 | T-428299 | trainee | C-0202 | 172.58.188.153 | US | d00797b10d | PASSWORD |
| 2026-05-11T09:37:13Z | LOGIN\_OK | 662a04dc358f | T-442362 | trainee | C-0170 | 166.205.157.45 | US | c06f6934d7 | PASSWORD |
| 2026-05-11T09:40:32Z | LOGIN\_OK | 1778e45a4a1f | T-418238 | trainee | C-0184 | 76.142.50.83 | US | 1d06e2fbf4 | PASSWORD |
| 2026-05-11T09:41:41Z | REGISTRATION | 1778e45a4a1f | T-418238 | trainee | C-0184 | 76.142.50.83 | US | 1d06e2fbf4 |   |
| 2026-05-11T09:51:09Z | LOGIN\_OK | b19107bc2a1d | T-409505 | trainee | C-0159 | 166.205.55.219 | US | 157242a975 | PASSWORD |
| 2026-05-11T09:51:49Z | LOGOUT | b19107bc2a1d | T-409505 | trainee | C-0159 | 166.205.55.219 | US | 157242a975 |   |
| 2026-05-11T10:01:30Z | LOGIN\_OK | ceef994a4d61 | T-445250 | trainee | C-0264 | 174.203.60.77 | US | def9729210 | PASSWORD |
| 2026-05-11T10:05:49Z | LOGIN\_OK | bd4012823110 | T-437675 | trainee | C-0658 | 172.56.130.109 | US | a21880a73b | PASSWORD |
| 2026-05-11T10:06:10Z | LOGIN\_OK | d9e149f14e6e | T-433762 | trainee | C-0264 | 172.58.5.36 | US | b4c429d953 | PASSWORD |
| 2026-05-11T10:10:18Z | LOGIN\_OK | 40147e6bc851 | T-439903 | trainee | C-0689 | 172.58.252.76 | US | 52274e2402 | PASSWORD |
| 2026-05-11T10:10:52Z | LOGOUT | 40147e6bc851 | T-439903 | trainee | C-0689 | 172.58.252.76 | US | 52274e2402 |   |
| 2026-05-11T10:10:57Z | LOGIN\_OK | 672bdc8e779b | T-438254 | trainee | C-0544 | 98.200.69.108 | US | ead87e613c | PASSWORD |
| 2026-05-11T10:11:16Z | LOGIN\_OK | d0992cee42c2 | T-441825 | trainee | C-0776 | 107.77.62.166 | US | 0f1fba3ff8 | PASSWORD |
| 2026-05-11T10:13:05Z | REGISTRATION | d0992cee42c2 | T-441825 | trainee | C-0776 | 107.77.62.166 | US | 0f1fba3ff8 |   |
| 2026-05-11T10:13:58Z | LOGIN\_OK | 0548b2ccda2b | T-445589 | trainee | C-0198 | 99.48.101.6 | US | 367f60cb67 | PASSWORD |
| 2026-05-11T10:15:00Z | LOGIN\_OK | e9c4dffbc9cf | T-448494 | trainee | C-0776 | 107.77.172.28 | US | ea4e47791b | PASSWORD |
| 2026-05-11T10:15:44Z | LOGOUT | e9c4dffbc9cf | T-448494 | trainee | C-0776 | 107.77.172.28 | US | ea4e47791b |   |
| 2026-05-11T10:17:58Z | LOGIN\_OK | 7987e653b5d8 | T-425651 | trainee | C-0198 | 107.77.170.186 | US | 71fe39b4cf | PASSWORD |
| 2026-05-11T10:19:25Z | REGISTRATION | 7987e653b5d8 | T-425651 | trainee | C-0198 | 107.77.170.186 | US | 71fe39b4cf |   |
| 2026-05-11T10:24:17Z | LOGIN\_OK | b71668a363e9 | T-428082 | trainee | C-0148 | 73.166.54.56 | US | 320f9b94f0 | PASSWORD |

… (7,451 more rows in the original file)

## web01\_access\_20260511-20260517.log.gz

[Open the file](inputs/web01_access_20260511-20260517.log.gz) · GZ file, 963 KB

GZ file (963 KB).
