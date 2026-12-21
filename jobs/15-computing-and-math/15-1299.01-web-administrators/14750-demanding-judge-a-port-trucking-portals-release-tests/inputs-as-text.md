# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_Tidewater\_API\_v1\_retirement.eml

[Open the file](inputs/FW_Tidewater_API_v1_retirement.eml) · email, 2 KB

```
From: Monique Washington <mwashington@patapscoharborterminals.com>
To: Diana Li <dli@patapscoharborterminals.com>
Cc: Kevin Hayes <khayes@patapscoharborterminals.com>
Date: Wed, 15 Apr 2026 14:22:09 -0400
Subject: FW: Tidewater API version 1 retirement, final notice

Diana, Kevin,

This came in again from Tidewater. I asked for more time and they said no, the date is the same for all their merchants.

For scale, the portal takes about 310 card payments on a weekday and 95 on a Saturday, $142 on average. Sundays are next to nothing. If cards were ever off, account customers can still pay by ACH in the portal and anyone can pay by card at the cashier window at either terminal, 06:00 to 17:00 on weekdays and 06:00 to noon on Saturdays. The windows handled about 120 a day between them before the portal took cards, and Saturday was never a problem. We would want a couple of days to put a notice out.

Monique

Monique Washington
Customer Accounts, Patapsco Harbor Terminals

-----Original Message-----
From: Merchant Notices <notices@tidewatercardservices.com>
Sent: Tuesday, April 14, 2026 9:03 AM
To: Monique Washington
Subject: Tidewater API version 1 retirement, final notice

Merchant: Patapsco Harbor Terminals (TCS-0048817)

Version 1 of the Tidewater payment API will be switched off at 11:59 PM Eastern on Thursday, April 30, 2026. Requests to version 1 after that time will be refused. This includes authorizations, captures and refunds.

Our records show your production account is still sending version 1 traffic. Version 2 credentials were issued to you on January 22, 2026.

No extensions are available.

Tidewater Card Services, Merchant Support
```

## HarborSlot\_7.0.0-rc4\_Release\_Notes.pdf

[Open the file](inputs/HarborSlot_7.0.0-rc4_Release_Notes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HarborSlot 7.0.0-rc4 release notes, 10 April 2026
Page 1
HarborSlot 7.0.0-rc4: release notes
Patapsco Harbor Terminals, Digital Services, development team. Prepared by Piotr Hunter, 10 April 2026. Deployed
to UAT 10 April, 16:20.
1. What changes for users
• New account statement page. Customers see open storage, exam and demurrage items without calling accounts.
This was the most requested item in the 2025 trucker survey.
• One booking form for import, export and empty moves. Bookings go to the terminal system as soon as they are
confirmed, in place of the five-minute file.
• Card fields are hosted by Tidewater Card Services. Card numbers no longer pass through our servers.
• Dispatchers can hold several carrier codes under one login.
2. How it is put together
Public traffic arrives at the edge network, which passes it to two application servers, hs-app-01 and hs-app-02, in
turn. There is no affinity; sessions are held in a shared store so either server can pick up any request. Each response
carries x-served-by with the server that produced it. Outbound messages to TOS go through hs-bridge, which has
two delivery workers.
3. Edge rules
The rule set in UAT is the one that will go to production (edge configuration 31). The edge stores a copy under host,
path and query string.
Rule
Path
Stored for
Why
E1
/assets/*
7 days
File names change with each build
E2
/, /help/*, /fees, /contact
1 hour
Rarely edited
E3
/schedule, /availability, /api/v2/slots
60 s
Public data; heavy at gate opening
E4
/api/v2/account/*
300 s
Statement is a slow query; takes the weight off the
database
E5
everything else
Not stored
Passed straight to the application servers
The edge waits up to 300 seconds for the application servers on POST /api/v2/appointments, because a lost booking
is worse than a slow one, and 60 seconds on everything else. When the application servers report that they are
saturated, the edge answers with the waiting page. It goes out as a normal 200 page so that search engines do not
drop the site.
4. The bridge to TOS
The portal writes a CREATE or CANCEL message when the customer sees the confirmation. TOS collects messages
once a minute, posts the visit and answers AA (accepted) or AE (error, with a code). If there is no answer in 90
seconds the bridge sends the message again. If the link is down, messages are held and sent when it returns. A
heartbeat goes to TOS every five minutes and is answered at once by the TOS listener. Every message and answer
is in the trace log. Bridge times are UTC. TOS stamps its own records in local time, from its own clock.
5. Sessions
The session cookie is __Host-hs_sess, 128 bits from the system random source. Idle limit 30 minutes, absolute
limit 12 hours. Sign out ends the session in the shared store.

--- page 2 of 2 ---
HarborSlot 7.0.0-rc4 release notes, 10 April 2026
Page 2
6. Addresses
Name
Reached from
Purpose
harborslot-uat.patapscoharborterminals.com
Internet, through the edge
Portal pages
api-harborslot-uat.patapscoharborterminals.com
Internet, through the edge
API
hs-origin-uat.pht.internal (10.20.4.40)
PHT network and the edge tunnel
only
Application server pair. Older cipher
settings kept for the yard handhelds until
they are replaced in Q3
7. Card payments
7.0 uses version 2 of the Tidewater API. Production release 6.4 uses version 1. The two cannot be mixed: version 2
needs the hosted card fields, so it cannot be fitted to 6.4.
8. Returning to 6.4
The 6.4 servers stay powered on, read-only, for 14 days after cutover. Going back is a DNS change and a database
replay, about 40 minutes.
9. Closed since rc3
Ticket
Summary
HS-2291
Availability search ignored trailing space in container number
HS-2304
Receipt PDF showed the wrong terminal address for Canton South
HS-2310
Dispatcher could not remove a plate from the truck list
HS-2317
Statement timed out for customers with more than 400 open items
HS-2322
Slot picker skipped 12:00 on tablets
HS-2325
Login lock counter not shared between the two servers
```

## HarborSlot\_7.0\_Test\_Plan\_v1.3.docx

[Open the file](inputs/HarborSlot_7.0_Test_Plan_v1.3.docx) · Word document, 40 KB

Patapsco Harbor Terminals, Digital Services. Document DS-TP-0171, version 1.3, 27 March 2026. Owner: Diana Li. Approved by George Richardson for the change board.

#### 1. What we are testing

HarborSlot is the portal truckers and drayage dispatchers use to book gate appointments at Hawkins Point and Canton South, look up container availability, read their account statement and pay storage and exam fees by card. Release 7.0 moves it behind an edge network, onto a pair of application servers, and replaces the five-minute file drop to the terminal operating system (TOS) with a message bridge. It is the largest change to the site since 2019, so the full plan is run, not the quarterly subset.

Testing is done in UAT on release candidate 4 (7.0.0-rc4). UAT has the same server sizes, node count and edge rules as production. Testing is in scope. Fixing is not: development picks up whatever fails.

#### 2. People

| **Who**                                   | **Part in this**                                   |
|-------------------------------------------|----------------------------------------------------|
| Diana Li, Director of Digital Services    | Owns the plan and the test report                  |
| George Richardson, VP Terminal Technology | Chairs the change board, which decides the cutover |
| Randy Perez, contract tester              | Runs the packs and keeps the raw output            |
| Piotr Hunter, development lead            | Builds, fixes and UAT deployments                  |
| Abebe Fuller, TOS systems                 | TOS test instance and its exports                  |
| Kevin Hayes, gate operations              | Cutover staffing and trucker notices               |
| Monique Washington, customer accounts     | Card payments, statements, trucker support         |

#### 3. How a check is judged

- Each check in section 4 gets one of three verdicts: Pass, Fail, or Not proven. Not proven means the evidence we hold does not settle it, including a test that was not run.

- Checks marked G are gate checks. Every gate check must be a Pass before cutover, and a gate check cannot be waived. Other checks may be waived in writing by George Richardson and go on the known-issues list.

- Load, response time and failure rate are judged over the 45-minute steady period, 10 minutes after the start, once all virtual users are running. Response times are those seen by customers arriving at the design peak rates in section 5.

- A failure-rate limit (INT-06, PERF-06) has to be shown at 95% confidence, one-sided. An observed rate under the limit is not enough by itself.

- Evidence belongs to the build and edge configuration it was gathered on. If either changes, anything the change could touch is run again.

#### 4. Checks

##### 4.1 Integration

| **ID** | **Gate** | **Requirement**                                                                                                                 | **Pack** |
|--------|----------|---------------------------------------------------------------------------------------------------------------------------------|----------|
| INT-01 | G        | Every appointment confirmed in the portal is in TOS as one active visit, and only one.                                          | L        |
| INT-02 | G        | Appointment details in TOS match the portal: container, carrier code, move, plate, slot date and slot time.                     | F, L     |
| INT-03 | G        | 95% of appointments are posted in TOS within 60 seconds of the portal confirming them. Judged on load run bookings.             | L        |
| INT-04 |          | With the link up, a portal cancellation reaches TOS within 5 minutes.                                                           | F        |
| INT-05 | G        | After a 10-minute break in the TOS link, the portal and TOS agree on every appointment within 15 minutes of the link returning. | D        |
| INT-06 | G        | Fewer than 0.5% of card payments fail to post a receipt and release the hold in TOS.                                            | P        |

##### 4.2 Performance

| **ID**  | **Gate** | **Requirement**                                                                                    | **Pack** |
|---------|----------|----------------------------------------------------------------------------------------------------|----------|
| PERF-01 | G        | The design peak in section 5 is reached and held for the steady period, for each transaction type. | L        |
| PERF-02 |          | Availability search: 95th percentile 1.0 s or less.                                                | L        |
| PERF-03 | G        | Submit booking: 95th percentile 3.0 s or less.                                                     | L        |
| PERF-04 |          | Account statement: 95th percentile 2.0 s or less.                                                  | L        |
| PERF-05 |          | Login: 95th percentile 2.5 s or less.                                                              | L        |
| PERF-06 | G        | Fewer than 0.5% of requests fail, for each transaction type.                                       | L        |
| PERF-07 |          | Six-hour soak: no upward trend in response time or memory.                                         | S        |

##### 4.3 Security

| **ID** | **Gate** | **Requirement**                                                                                                                                                                        | **Pack** |
|--------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| SEC-01 | G        | Every hostname the public can reach accepts TLS 1.2 or later only. UAT public names are harborslot-uat.patapscoharborterminals.com and api-harborslot-uat.patapscoharborterminals.com. | H        |
| SEC-02 | G        | All page and API responses carry HSTS of at least one year, an enforced Content-Security-Policy with frame-ancestors, and X-Content-Type-Options: nosniff.                             | H        |
| SEC-03 | G        | Login session handling meets OWASP ASVS 4.0.3, chapter V3, level 1.                                                                                                                    | H        |
| SEC-04 | G        | A trucking company can see only its own appointments, statements and payments.                                                                                                         | T        |
| SEC-05 | G        | Scan of the site, signed in as a customer, shows no open High findings.                                                                                                                | V        |
| SEC-06 | G        | The application servers answer only to the edge. A direct call from the internet gets nothing.                                                                                         | H        |
| SEC-07 |          | Login locks for 15 minutes after 10 wrong passwords.                                                                                                                                   | H        |

#### 5. Design peak

Taken from the busiest gate hour of the past 12 months (Monday 13 October 2025, 05:00 to 06:00) plus 25% growth. Rates are arrivals, spread evenly through the hour.

| **Transaction**     | **Per hour** | **In 45 minutes** |
|---------------------|--------------|-------------------|
| Login               | 1,500        | 1,125             |
| Availability search | 9,000        | 6,750             |
| Submit booking      | 2,400        | 1,800             |
| Account statement   | 1,200        | 900               |
| Total               | 14,100       | 10,575            |

#### 6. Test packs

| **Pack** | **Contents**                                                                                           | **Time in UAT** | **Needs TOS test**         | **Can share UAT with** |
|----------|--------------------------------------------------------------------------------------------------------|-----------------|----------------------------|------------------------|
| R        | Data refresh: reset database, empty the bridge queue, reload test accounts                             | 30 min          | Yes before L; otherwise no | Nothing                |
| F        | Interface functional: 60 bookings, 40 cancellations, field compare                                     | 35 min          | Yes                        | P, H, T                |
| P        | Card payments: 10 min set-up, then 120 payments. The processor sandbox accepts 4 a minute and no more. | 40 min          | Yes (hold release)         | F, H, T                |
| D        | TOS link drill: bookings and cancellations with the link cut for 10 min                                | 45 min          | Yes                        | H, T                   |
| L        | Load run: 10 min ramp, 45 min steady, 20 min drain and exports                                         | 75 min          | Yes                        | Nothing                |
| S        | Soak: login, availability and statement traffic at half peak                                           | 6 h             | No                         | Nothing                |
| H        | Headers, cookies, TLS, origin and login lock                                                           | 30 min          | No                         | F, P, D, T             |
| T        | Tenant separation with two customer accounts                                                           | 45 min          | No                         | F, P, D, H             |
| V        | Signed-in web scan                                                                                     | 150 min         | No                         | Nothing                |

L and S each start from a fresh refresh. V fills the database with junk, so a refresh follows it. UAT is always handed back refreshed, inside the booked time. Comparing exports and writing up is desk work and does not need the UAT slot.

#### 7. Cutover rules

Cutover is on a Sunday at 05:00, when the gates are shut. The change board must have approved it at its meeting the Thursday before. There are no midweek or Saturday cutovers for gate systems. The board works from the test report; papers close at 08:30 on the day of the meeting.

#### 8. Document history

| **Version** | **Date**    | **Change**                                            |
|-------------|-------------|-------------------------------------------------------|
| 1.0         | 13 Feb 2026 | First issue                                           |
| 1.1         | 2 Mar 2026  | Design peak raised from 15% to 25% growth (K. Hayes)  |
| 1.2         | 18 Mar 2026 | Pack D added after the bridge design review           |
| 1.3         | 27 Mar 2026 | Gate marks agreed with the change board; SEC-06 added |

## UAT\_calendar\_Apr-May\_2026.xlsx

[Open the file](inputs/UAT_calendar_Apr-May_2026.xlsx) · Excel workbook, 7 KB

**Sheet: UAT bookings**

| UAT bookings, April and May 2026. Keeper: Abebe Fuller. Updated 16 April |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Day | 08:00 to 18:00 | Evening and night | Evening hours | Notes |
| 13 Apr | Mon | Development teams, shared | Yard planning | 18:00 to 23:00 |   |
| 14 Apr | Tue | Development teams, shared | HarborSlot 7.0 | 18:00 to 01:30 | Done |
| 15 Apr | Wed | Development teams, shared | Crane telemetry | 18:00 to 23:00 |   |
| 16 Apr | Thu | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Henry Clark |
| 17 Apr | Fri | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Henry Clark |
| 18 Apr | Sat | Closed, storage replacement | Closed, storage replacement |   | All weekends to 10 May |
| 19 Apr | Sun | Closed, storage replacement | Closed, storage replacement |   | All weekends to 10 May |
| 20 Apr | Mon | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Month-end rehearsal |
| 21 Apr | Tue | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Month-end rehearsal |
| 22 Apr | Wed | Development teams, shared | HarborSlot 7.0 | 18:00 to 02:00 | Finance takes over at 02:00 sharp |
| 23 Apr | Thu | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Cutover rehearsal |
| 24 Apr | Fri | Development teams, shared | Server patching | 18:00 to 06:00 | No access |
| 25 Apr | Sat | Closed, storage replacement | Closed, storage replacement |   | All weekends to 10 May |
| 26 Apr | Sun | Closed, storage replacement | Closed, storage replacement |   | All weekends to 10 May |
| 27 Apr | Mon | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Final rehearsal |
| 28 Apr | Tue | Development teams, shared | HarborSlot 7.0 (held) | 18:00 to 04:00 | Release it if not wanted |
| 29 Apr | Wed | Development teams, shared | Crane telemetry | 18:00 to 06:00 |   |
| 30 Apr | Thu | Development teams, shared | Finance upgrade | 18:00 to 06:00 | Month end |
| 01 May | Fri | Development teams, shared | Yard planning | 18:00 to 23:00 |   |
| The TOS test instance goes down for its nightly batch at 22:00 every night and is not back before 06:00. Nothing can move it. |   |   |   |   |   |
| Daytime is shared with the development teams. No test packs in the day. |   |   |   |   |   |
| Code and edge changes go into UAT before 17:00 on the day of a booked evening. |   |   |   |   |   |

**Sheet: Change board**

| Meeting | Time | Papers close | Cutovers it can approve |
|---|---|---|---|
| Thu 16 Apr | 10:00 | 08:30 | Sun 19 Apr |
| Thu 23 Apr | 10:00 | 08:30 | Sun 26 Apr |
| Thu 30 Apr | 10:00 | 08:30 | Sun 3 May |
| Thu 7 May | 10:00 | 08:30 | Sun 10 May |

## UAT\_results\_RPerez\_20260414.xlsx

[Open the file](inputs/UAT_results_RPerez_20260414.xlsx) · Excel workbook, 18 KB

**Sheet: Results**

| HarborSlot 7.0.0-rc4, UAT results, Tuesday 14 April 2026. Tester: R. Perez |   |   |   |   |
|---|---|---|---|---|
| Check | Result | Measured | Where it came from | Notes |
| INT-01 | Pass | Portal confirmed 1,910. TOS active 1,910. | portal\_appointments, tos\_visits | Counts agree |
| INT-02 | Pass | 25 rows compared by eye | portal\_appointments, tos\_visits | Portal is UTC, TOS is local, so times look 4 h out but are fine |
| INT-03 | Pass | 95th percentile 56 s | posted\_at less confirmed\_at, load run bookings | Limit 60 s |
| INT-04 | Pass | 40 of 40 cancelled, slowest about a minute | portal\_appointments, tos\_visits |   |
| INT-05 | Pass | Queue empty 16 s after link came back | interface\_trace | Link cut 19:55, back 20:05 |
| INT-06 | Pass | 120 paid, 120 receipts, 120 holds released. 0% failed | Payments tab |   |
| PERF-01 | Pass | 11,726 requests in steady period against 10,575 | load\_run3 | 111% of design |
| PERF-02 | Pass | 0.60 s | JMeter aggregate tab |   |
| PERF-03 | Pass | 2.61 s | JMeter aggregate tab |   |
| PERF-04 | Pass | 0.07 s | JMeter aggregate tab | Very quick |
| PERF-05 | Pass | 1.90 s | JMeter aggregate tab |   |
| PERF-06 | Pass | 0.00% errors | JMeter aggregate tab |   |
| PERF-07 | Not run |   |   | No 6 h slot on the 14th |
| SEC-01 | Pass | TLS 1.2 and 1.3 only | tls\_scan | Portal and API names |
| SEC-02 | Pass | All headers present on 6 pages | http\_captures C-01 to C-06 |   |
| SEC-03 | Pass | New session at login, flags set | http\_captures C-07 to C-09 |   |
| SEC-04 | Pass | Other company's appointment refused both ways (403). Statement opens for both accounts | http\_captures C-10 to C-13 |   |
| SEC-05 | Pass | 0 High, 1 Medium, 3 Low | webscan | Ran 2 h 24 |
| SEC-06 | Pass | No answer from outside | http\_captures C-18 |   |
| SEC-07 | Pass | Locked on attempt 11 | http\_captures C-17 |   |

**Sheet: Run 3 settings**

| Thread group | Threads | Ramp (s) | Timer after response (s) | Test data |
|---|---|---|---|---|
| Login | 25 | 600 | 57.5 | LT-001 to LT-025 |
| Availability search | 60 | 600 | 20 | Random container from 4,000 |
| Submit booking | 24 | 600 | 34 | LB-01 to LB-24, one per thread |
| Account statement | 20 | 600 | 58 | LT-101 to LT-120, one per thread. GET /api/v2/account/statement |
| JMeter 5.6.3, one generator, start 21:00:00 ET, duration 3300 s |   |   |   |   |
| Runs 1 and 2 (9 and 10 April, rc3) were stopped early, wrong test data. Not kept. |   |   |   |   |
| Response check: HTTP code only |   |   |   |   |
| UAT refreshed 20:20 to 20:50. Appointment exports join the earlier packs (taken 20:15) to the load run (taken 21:59). |   |   |   |   |

**Sheet: JMeter aggregate**

| Label | # Samples | Average | Median | 90% Line | 95% Line | 99% Line | Min | Max | Error % | Throughput /min |
|---|---|---|---|---|---|---|---|---|---|---|
| Login | 1294 | 1172 | 1115 | 1668 | 1900 | 2361 | 420 | 3269 | 0.00% | 23.5 |
| Availability search | 8913 | 295 | 261 | 492 | 598 | 842 | 42 | 1974 | 0.00% | 162.1 |
| Submit booking | 1897 | 4462 | 1589 | 2302 | 2607 | 214979 | 31 | 243546 | 0.00% | 34.5 |
| Account statement | 1040 | 112 | 48 | 67 | 69 | 4902 | 27 | 7384 | 0.00% | 18.9 |
| TOTAL | 13144 | 968 | 299 | 1504 | 1847 | 2538 | 27 | 243546 | 0.00% | 239 |

**Sheet: Payments**

| # | Payment | Container | Amount USD | Submitted (ET) | Auth code | Authorized | Receipt | Receipt posted | TOS hold | Released at |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PMT-U88010 | FSCU3949480 | 135 | 2026-04-14 19:03:05 | 679968 | 2026-04-14 19:03:07 | RC-510220 | 2026-04-14 19:03:10 | Released | 2026-04-14 19:03:27 |
| 2 | PMT-U88011 | TCNU4142930 | 62.25 | 2026-04-14 19:03:20 | 362272 | 2026-04-14 19:03:22 | RC-510221 | 2026-04-14 19:03:24 | Released | 2026-04-14 19:03:58 |
| 3 | PMT-U88012 | CMAU2696021 | 270 | 2026-04-14 19:03:35 | 113292 | 2026-04-14 19:03:36 | RC-510222 | 2026-04-14 19:03:38 | Released | 2026-04-14 19:04:04 |
| 4 | PMT-U88013 | TGHU8968557 | 270 | 2026-04-14 19:03:50 | 880638 | 2026-04-14 19:03:52 | RC-510223 | 2026-04-14 19:03:56 | Released | 2026-04-14 19:04:12 |
| 5 | PMT-U88014 | TRHU9995733 | 270 | 2026-04-14 19:04:05 | 556973 | 2026-04-14 19:04:06 | RC-510224 | 2026-04-14 19:04:09 | Released | 2026-04-14 19:05:13 |
| 6 | PMT-U88015 | CMAU9216839 | 210 | 2026-04-14 19:04:20 | 610764 | 2026-04-14 19:04:21 | RC-510225 | 2026-04-14 19:04:22 | Released | 2026-04-14 19:04:52 |
| 7 | PMT-U88016 | MEDU6509739 | 135 | 2026-04-14 19:04:35 | 875309 | 2026-04-14 19:04:37 | RC-510226 | 2026-04-14 19:04:38 | Released | 2026-04-14 19:05:07 |
| 8 | PMT-U88017 | TGHU3615710 | 405 | 2026-04-14 19:04:50 | 655437 | 2026-04-14 19:04:53 | RC-510227 | 2026-04-14 19:04:55 | Released | 2026-04-14 19:05:29 |
| 9 | PMT-U88018 | HLXU6173730 | 62.25 | 2026-04-14 19:05:05 | 908392 | 2026-04-14 19:05:07 | RC-510228 | 2026-04-14 19:05:08 | Released | 2026-04-14 19:05:58 |
| 10 | PMT-U88019 | ONEU8049338 | 62.25 | 2026-04-14 19:05:20 | 573031 | 2026-04-14 19:05:23 | RC-510229 | 2026-04-14 19:05:25 | Released | 2026-04-14 19:06:24 |
| 11 | PMT-U88020 | CMAU9155543 | 45 | 2026-04-14 19:05:35 | 833303 | 2026-04-14 19:05:36 | RC-510230 | 2026-04-14 19:05:38 | Released | 2026-04-14 19:06:36 |
| 12 | PMT-U88021 | TGHU4698345 | 88.5 | 2026-04-14 19:05:50 | 984081 | 2026-04-14 19:05:52 | RC-510231 | 2026-04-14 19:05:54 | Released | 2026-04-14 19:06:25 |
| 13 | PMT-U88022 | TCNU1995456 | 45 | 2026-04-14 19:06:05 | 895286 | 2026-04-14 19:06:07 | RC-510232 | 2026-04-14 19:06:11 | Released | 2026-04-14 19:06:52 |
| 14 | PMT-U88023 | ONEU6368418 | 135 | 2026-04-14 19:06:20 | 349495 | 2026-04-14 19:06:23 | RC-510233 | 2026-04-14 19:06:25 | Released | 2026-04-14 19:07:26 |
| 15 | PMT-U88024 | CAIU2810527 | 88.5 | 2026-04-14 19:06:35 | 472472 | 2026-04-14 19:06:37 | RC-510234 | 2026-04-14 19:06:41 | Released | 2026-04-14 19:06:59 |
| 16 | PMT-U88025 | TCNU3513492 | 135 | 2026-04-14 19:06:50 | 564006 | 2026-04-14 19:06:51 | RC-510235 | 2026-04-14 19:06:53 | Released | 2026-04-14 19:07:52 |
| 17 | PMT-U88026 | ONEU1260605 | 210 | 2026-04-14 19:07:05 | 106615 | 2026-04-14 19:07:07 | RC-510236 | 2026-04-14 19:07:08 | Released | 2026-04-14 19:08:04 |
| 18 | PMT-U88027 | CAIU7899477 | 270 | 2026-04-14 19:07:20 | 432114 | 2026-04-14 19:07:23 | RC-510237 | 2026-04-14 19:07:25 | Released | 2026-04-14 19:08:02 |
| 19 | PMT-U88028 | TCNU8230582 | 405 | 2026-04-14 19:07:35 | 594422 | 2026-04-14 19:07:37 | RC-510238 | 2026-04-14 19:07:40 | Released | 2026-04-14 19:08:31 |
| 20 | PMT-U88029 | FSCU3503754 | 270 | 2026-04-14 19:07:50 | 366503 | 2026-04-14 19:07:52 | RC-510239 | 2026-04-14 19:07:56 | Released | 2026-04-14 19:08:19 |
| 21 | PMT-U88030 | MEDU8669823 | 210 | 2026-04-14 19:08:05 | 429615 | 2026-04-14 19:08:07 | RC-510240 | 2026-04-14 19:08:08 | Released | 2026-04-14 19:08:57 |
| 22 | PMT-U88031 | EGHU9854030 | 62.25 | 2026-04-14 19:08:21 | 742696 | 2026-04-14 19:08:22 | RC-510241 | 2026-04-14 19:08:25 | Released | 2026-04-14 19:08:59 |
| 23 | PMT-U88032 | TRHU6404462 | 88.5 | 2026-04-14 19:08:36 | 633394 | 2026-04-14 19:08:39 | RC-510242 | 2026-04-14 19:08:42 | Released | 2026-04-14 19:09:39 |
| 24 | PMT-U88033 | TCNU9172496 | 62.25 | 2026-04-14 19:08:51 | 931420 | 2026-04-14 19:08:53 | RC-510243 | 2026-04-14 19:08:54 | Released | 2026-04-14 19:09:38 |
| 25 | PMT-U88034 | FSCU2559105 | 210 | 2026-04-14 19:09:06 | 845658 | 2026-04-14 19:09:08 | RC-510244 | 2026-04-14 19:09:11 | Released | 2026-04-14 19:09:35 |
| 26 | PMT-U88035 | MSKU3954100 | 405 | 2026-04-14 19:09:21 | 631757 | 2026-04-14 19:09:24 | RC-510245 | 2026-04-14 19:09:26 | Released | 2026-04-14 19:09:50 |
| 27 | PMT-U88036 | ONEU7228107 | 88.5 | 2026-04-14 19:09:36 | 784324 | 2026-04-14 19:09:38 | RC-510246 | 2026-04-14 19:09:40 | Released | 2026-04-14 19:10:33 |
| 28 | PMT-U88037 | TRHU5358486 | 135 | 2026-04-14 19:09:51 | 280717 | 2026-04-14 19:09:53 | RC-510247 | 2026-04-14 19:09:56 | Released | 2026-04-14 19:10:59 |
| 29 | PMT-U88038 | FSCU5571790 | 45 | 2026-04-14 19:10:06 | 637539 | 2026-04-14 19:10:08 | RC-510248 | 2026-04-14 19:10:12 | Released | 2026-04-14 19:10:50 |
| 30 | PMT-U88039 | HLXU2940665 | 62.25 | 2026-04-14 19:10:21 | 670674 | 2026-04-14 19:10:23 | RC-510249 | 2026-04-14 19:10:26 | Released | 2026-04-14 19:10:56 |
| 31 | PMT-U88040 | MEDU2193914 | 62.25 | 2026-04-14 19:10:36 | 193961 | 2026-04-14 19:10:38 | RC-510250 | 2026-04-14 19:10:39 | Released | 2026-04-14 19:11:02 |
| 32 | PMT-U88041 | MEDU4628549 | 210 | 2026-04-14 19:10:51 | 600776 | 2026-04-14 19:10:53 | RC-510251 | 2026-04-14 19:10:56 | Released | 2026-04-14 19:11:44 |
| 33 | PMT-U88042 | CAIU4437264 | 270 | 2026-04-14 19:11:06 | 428617 | 2026-04-14 19:11:08 | RC-510252 | 2026-04-14 19:11:11 | Released | 2026-04-14 19:11:28 |
| 34 | PMT-U88043 | TGHU5155954 | 210 | 2026-04-14 19:11:21 | 451884 | 2026-04-14 19:11:22 | RC-510253 | 2026-04-14 19:11:26 | Released | 2026-04-14 19:11:50 |
| 35 | PMT-U88044 | MSKU7785919 | 135 | 2026-04-14 19:11:36 | 477916 | 2026-04-14 19:11:38 | RC-510254 | 2026-04-14 19:11:39 | Released | 2026-04-14 19:12:07 |
| 36 | PMT-U88045 | FSCU8559761 | 270 | 2026-04-14 19:11:51 | 570288 | 2026-04-14 19:11:53 | RC-510255 | 2026-04-14 19:11:55 | Released | 2026-04-14 19:12:13 |
| 37 | PMT-U88046 | TRHU4234990 | 405 | 2026-04-14 19:12:06 | 419541 | 2026-04-14 19:12:07 | RC-510256 | 2026-04-14 19:12:11 | Released | 2026-04-14 19:13:09 |
| 38 | PMT-U88047 | TCNU7497790 | 135 | 2026-04-14 19:12:21 | 566402 | 2026-04-14 19:12:24 | RC-510257 | 2026-04-14 19:12:27 | Released | 2026-04-14 19:12:50 |
| 39 | PMT-U88048 | TCNU1621266 | 135 | 2026-04-14 19:12:36 | 536958 | 2026-04-14 19:12:38 | RC-510258 | 2026-04-14 19:12:40 | Released | 2026-04-14 19:13:44 |
| 40 | PMT-U88049 | TRHU7698470 | 210 | 2026-04-14 19:12:51 | 166348 | 2026-04-14 19:12:53 | RC-510259 | 2026-04-14 19:12:56 | Released | 2026-04-14 19:13:43 |
| 41 | PMT-U88050 | TCNU5382072 | 45 | 2026-04-14 19:13:06 | 666232 | 2026-04-14 19:13:08 | RC-510260 | 2026-04-14 19:13:09 | Released | 2026-04-14 19:13:44 |
| 42 | PMT-U88051 | MSKU6358213 | 210 | 2026-04-14 19:13:22 | 727152 | 2026-04-14 19:13:24 | RC-510261 | 2026-04-14 19:13:27 | Released | 2026-04-14 19:14:21 |
| 43 | PMT-U88052 | TCNU5906360 | 45 | 2026-04-14 19:13:37 | 161494 | 2026-04-14 19:13:39 | RC-510262 | 2026-04-14 19:13:41 | Released | 2026-04-14 19:13:58 |
| 44 | PMT-U88053 | TGHU1747488 | 210 | 2026-04-14 19:13:52 | 850963 | 2026-04-14 19:13:54 | RC-510263 | 2026-04-14 19:13:57 | Released | 2026-04-14 19:15:01 |
| 45 | PMT-U88054 | CAIU3575700 | 135 | 2026-04-14 19:14:07 | 106533 | 2026-04-14 19:14:09 | RC-510264 | 2026-04-14 19:14:11 | Released | 2026-04-14 19:14:29 |
| 46 | PMT-U88055 | EGHU7440684 | 270 | 2026-04-14 19:14:22 | 359786 | 2026-04-14 19:14:24 | RC-510265 | 2026-04-14 19:14:26 | Released | 2026-04-14 19:15:24 |
| 47 | PMT-U88056 | MSKU7942978 | 45 | 2026-04-14 19:14:37 | 451114 | 2026-04-14 19:14:39 | RC-510266 | 2026-04-14 19:14:41 | Released | 2026-04-14 19:15:27 |
| 48 | PMT-U88057 | OOLU9063666 | 135 | 2026-04-14 19:14:52 | 733328 | 2026-04-14 19:14:55 | RC-510267 | 2026-04-14 19:14:58 | Released | 2026-04-14 19:15:30 |
| 49 | PMT-U88058 | TCNU3052786 | 135 | 2026-04-14 19:15:07 | 755408 | 2026-04-14 19:15:08 | RC-510268 | 2026-04-14 19:15:11 | Released | 2026-04-14 19:16:09 |
| 50 | PMT-U88059 | FSCU2622851 | 88.5 | 2026-04-14 19:15:22 | 964634 | 2026-04-14 19:15:25 | RC-510269 | 2026-04-14 19:15:29 | Released | 2026-04-14 19:16:02 |
| 51 | PMT-U88060 | FSCU1808651 | 45 | 2026-04-14 19:15:37 | 729935 | 2026-04-14 19:15:38 | RC-510270 | 2026-04-14 19:15:41 | Released | 2026-04-14 19:16:25 |
| 52 | PMT-U88061 | MEDU7975921 | 270 | 2026-04-14 19:15:52 | 352810 | 2026-04-14 19:15:55 | RC-510271 | 2026-04-14 19:15:57 | Released | 2026-04-14 19:17:03 |
| 53 | PMT-U88062 | TRHU8687850 | 45 | 2026-04-14 19:16:07 | 554753 | 2026-04-14 19:16:10 | RC-510272 | 2026-04-14 19:16:12 | Released | 2026-04-14 19:16:37 |
| 54 | PMT-U88063 | MSKU9240991 | 210 | 2026-04-14 19:16:22 | 339410 | 2026-04-14 19:16:25 | RC-510273 | 2026-04-14 19:16:27 | Released | 2026-04-14 19:17:15 |
| 55 | PMT-U88064 | FSCU3731116 | 135 | 2026-04-14 19:16:37 | 680228 | 2026-04-14 19:16:38 | RC-510274 | 2026-04-14 19:16:40 | Released | 2026-04-14 19:17:44 |
| 56 | PMT-U88065 | MEDU9440220 | 210 | 2026-04-14 19:16:52 | 972818 | 2026-04-14 19:16:54 | RC-510275 | 2026-04-14 19:16:58 | Released | 2026-04-14 19:18:03 |
| 57 | PMT-U88066 | CAIU3738350 | 45 | 2026-04-14 19:17:07 | 739854 | 2026-04-14 19:17:09 | RC-510276 | 2026-04-14 19:17:11 | Released | 2026-04-14 19:17:58 |
| 58 | PMT-U88067 | MSKU9352184 | 405 | 2026-04-14 19:17:22 | 161910 | 2026-04-14 19:17:24 | RC-510277 | 2026-04-14 19:17:27 | Released | 2026-04-14 19:18:11 |
| 59 | PMT-U88068 | MEDU9558779 | 405 | 2026-04-14 19:17:37 | 103843 | 2026-04-14 19:17:38 | RC-510278 | 2026-04-14 19:17:41 | Released | 2026-04-14 19:18:32 |

… (61 more rows in the original file)

## http\_captures\_20260414.txt

[Open the file](inputs/http_captures_20260414.txt) · text, 14 KB

```
HarborSlot UAT, HTTP captures, 14 April 2026 (R. Perez)
curl 8.7.1 from tester laptop, outside connection 198.51.100.23. Times are ET. Bodies cut except where shown.
HSTEST-A = Canton Drayage (CNTD). HSTEST-B = Port Bay Drayage (PBDR).

==============================================================================
C-01  18:16:11  front page
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/

HTTP/2 200
date: Tue, 14 Apr 2026 22:16:11 GMT
content-type: text/html; charset=utf-8
content-length: 11874
cache-control: public, s-maxage=3600
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 1312
x-served-by: hs-app-01


==============================================================================
C-02  18:16:48  login page
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/login

HTTP/2 200
date: Tue, 14 Apr 2026 22:16:48 GMT
content-type: text/html; charset=utf-8
content-length: 4906
cache-control: no-store
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01


==============================================================================
C-03  18:17:20  vessel schedule
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/schedule

HTTP/2 200
date: Tue, 14 Apr 2026 22:17:20 GMT
content-type: text/html; charset=utf-8
content-length: 23410
cache-control: public, s-maxage=60
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 22
x-served-by: hs-app-01


==============================================================================
C-04  18:18:02  slots, API
$ curl -sD- -o /dev/null 'https://api-harborslot-uat.patapscoharborterminals.com/api/v2/slots?date=2026-04-21'

HTTP/2 200
date: Tue, 14 Apr 2026 22:18:02 GMT
content-type: application/json
content-length: 3188
cache-control: public, s-maxage=60
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: MISS
age: 0
x-served-by: hs-app-01


==============================================================================
C-05  18:18:37  fees
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/fees

HTTP/2 200
date: Tue, 14 Apr 2026 22:18:37 GMT
content-type: text/html; charset=utf-8
content-length: 8120
cache-control: public, s-maxage=3600
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 640
x-served-by: hs-app-01


==============================================================================
C-06  18:19:05  availability
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/availability

HTTP/2 200
date: Tue, 14 Apr 2026 22:19:05 GMT
content-type: text/html; charset=utf-8
content-length: 9377
cache-control: public, s-maxage=60
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 41
x-served-by: hs-app-01


==============================================================================
C-07  18:24:15  login page, new browser
$ curl -sD- -o /dev/null https://harborslot-uat.patapscoharborterminals.com/login

HTTP/2 200
date: Tue, 14 Apr 2026 22:24:15 GMT
content-type: text/html; charset=utf-8
content-length: 4906
cache-control: no-store
set-cookie: __Host-hs_sess=eb8450ae2a1c5ed5571342c3967d286c; Path=/; Secure; HttpOnly; SameSite=Lax
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01


==============================================================================
C-08  18:24:52  sign in as HSTEST-A
$ curl -sD- -o /dev/null -b '__Host-hs_sess=eb8450ae2a1c5ed5571342c3967d286c' -d @login_a.txt https://harborslot-uat.patapscoharborterminals.com/login

HTTP/2 302
date: Tue, 14 Apr 2026 22:24:52 GMT
location: /account
content-length: 0
cache-control: no-store
set-cookie: __Host-hs_sess=8a160d1cf407d30366a02402f6d2c624; Path=/; Secure; HttpOnly; SameSite=Lax
content-security-policy-report-only: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-02


==============================================================================
C-09  18:25:20  account page, HSTEST-A
$ curl -sD- -o /dev/null -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' https://harborslot-uat.patapscoharborterminals.com/account

HTTP/2 200
date: Tue, 14 Apr 2026 22:25:20 GMT
content-type: text/html; charset=utf-8
content-length: 13052
cache-control: no-store
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01


==============================================================================
C-10  18:31:07  statement, HSTEST-A
$ curl -sD- -o a_stmt.json -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/account/statement

HTTP/2 200
date: Tue, 14 Apr 2026 22:31:07 GMT
content-type: application/json
content-length: 24364
etag: "5f2c-299310cdfb72"
vary: accept-encoding
cache-control: public, s-maxage=300
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: MISS
age: 0
x-served-by: hs-app-01

[curl] time_total=5.904 size_header=568 size_download=24364

==============================================================================
C-11  18:32:50  statement, HSTEST-B (own session, signed in 18:30)
$ curl -sD- -o b_stmt.json -b '__Host-hs_sess=51184813c751b2b3be6c60ca0d367e8a' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/account/statement

HTTP/2 200
date: Tue, 14 Apr 2026 22:32:50 GMT
content-type: application/json
content-length: 24364
etag: "5f2c-299310cdfb72"
vary: accept-encoding
cache-control: public, s-maxage=300
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 97
x-served-by: hs-app-01

[curl] time_total=0.044 size_header=568 size_download=24364

==============================================================================
C-12  18:33:16  HSTEST-A asks for an HSTEST-B appointment
$ curl -sD- -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/appointments/HS7-030426

HTTP/2 403
date: Tue, 14 Apr 2026 22:33:16 GMT
content-type: application/json
content-length: 38
cache-control: no-store
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01

{"error":"not_your_appointment","v":2}

==============================================================================
C-13  18:33:41  HSTEST-B asks for an HSTEST-A appointment
$ curl -sD- -b '__Host-hs_sess=51184813c751b2b3be6c60ca0d367e8a' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/appointments/HS7-030414

HTTP/2 403
date: Tue, 14 Apr 2026 22:33:41 GMT
content-type: application/json
content-length: 38
cache-control: no-store
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01

{"error":"not_your_appointment","v":2}

==============================================================================
C-14  18:34:10  sign out, HSTEST-A
$ curl -sD- -o /dev/null -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' -X POST https://harborslot-uat.patapscoharborterminals.com/logout

HTTP/2 302
date: Tue, 14 Apr 2026 22:34:10 GMT
location: /login
content-length: 0
cache-control: no-store
set-cookie: __Host-hs_sess=; Path=/; Max-Age=0; Secure; HttpOnly; SameSite=Lax
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-01


==============================================================================
C-15  18:34:31  old HSTEST-A cookie after sign out, statement
$ curl -sD- -o /dev/null -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/account/statement

HTTP/2 200
date: Tue, 14 Apr 2026 22:34:31 GMT
content-type: application/json
content-length: 24364
etag: "5f2c-299310cdfb72"
vary: accept-encoding
cache-control: public, s-maxage=300
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: HIT
age: 198
x-served-by: hs-app-01

[curl] time_total=0.039 size_header=569 size_download=24364

==============================================================================
C-16  18:34:58  old HSTEST-A cookie after sign out, who am I
$ curl -sD- -b '__Host-hs_sess=8a160d1cf407d30366a02402f6d2c624' https://api-harborslot-uat.patapscoharborterminals.com/api/v2/me

HTTP/2 401
date: Tue, 14 Apr 2026 22:34:58 GMT
content-type: application/json
content-length: 28
cache-control: no-store
content-security-policy-report-only: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: BYPASS
x-served-by: hs-app-02

{"error":"no_session","v":2}

==============================================================================
C-17  18:38:30  wrong password for HSTEST-B, 11 in a row
$ for i in $(seq 1 11); do curl -s -o /dev/null -w "%{http_code} " -d @bad_b.txt https://harborslot-uat.patapscoharborterminals.com/login; done

401 401 401 401 401 401 401 401 401 401 429
Right password straight after: 429. Right password at 18:54:10: 302 /account.

==============================================================================
C-18  18:42:06  application servers direct, from outside
$ curl -skv --max-time 20 https://hs-origin-uat.pht.internal/
* Could not resolve host: hs-origin-uat.pht.internal
$ curl -skv --max-time 20 --resolve harborslot-uat.patapscoharborterminals.com:443:203.0.113.46 https://harborslot-uat.patapscoharborterminals.com/     (PHT firewall outside address)
*   Trying 203.0.113.46:443...
* Connection timed out after 20001 milliseconds

==============================================================================
C-19  21:37:04  booking as HSTEST-B, looked in during run 3 (signed in again 21:33)
$ curl -sD- -b '__Host-hs_sess=d73cbb49580158534011e6c90b94f842' -d @book_b.txt https://api-harborslot-uat.patapscoharborterminals.com/api/v2/appointments

HTTP/2 200
date: Wed, 15 Apr 2026 01:37:04 GMT
content-type: text/html; charset=utf-8
content-length: 4318
cache-control: no-store
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' https://fields.tidewatercardservices.com; frame-src https://fields.tidewatercardservices.com; frame-ancestors 'none'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
x-cache: EDGE-PAGE

<!doctype html><html lang="en"><head><title>HarborSlot: please wait</title></head><body class="hold"> ...
[curl] time_total=0.047 size_header=486 size_download=4318
```

## interface\_trace\_20260414.log

[Open the file](inputs/interface_trace_20260414.log) · log, 326 KB

```
# hs-bridge 7.0.0-rc4  node=hs-bridge-uat  peer=tos-test  level=INFO
# period 2026-04-14 18:00 to 21:58 ET; leading stamp is bridge time (UTC)
2026-04-14T22:00:00.165Z OUT seq=418201 type=HBEAT
2026-04-14T22:00:00.420Z IN  ack=418201 result=AA tos_ts="2026-04-14 17:59:41.0"
2026-04-14T22:05:00.285Z OUT seq=418202 type=HBEAT
2026-04-14T22:05:00.514Z IN  ack=418202 result=AA tos_ts="2026-04-14 18:04:41.1"
2026-04-14T22:08:00.355Z OUT seq=418203 type=CREATE ref=HS7-030411
2026-04-14T22:08:36.345Z IN  ack=418203 result=AA visit=7702101 tos_ts="2026-04-14 18:08:16.8"
2026-04-14T22:08:38.048Z OUT seq=418204 type=CREATE ref=HS7-030412
2026-04-14T22:09:06.619Z OUT seq=418205 type=CREATE ref=HS7-030413
2026-04-14T22:09:34.792Z IN  ack=418205 result=AA visit=7702102 tos_ts="2026-04-14 18:09:15.0"
2026-04-14T22:09:41.802Z OUT seq=418206 type=CREATE ref=HS7-030414
2026-04-14T22:09:42.008Z IN  ack=418204 result=AA visit=7702103 tos_ts="2026-04-14 18:09:22.5"
2026-04-14T22:10:00.269Z OUT seq=418207 type=HBEAT
2026-04-14T22:10:00.549Z IN  ack=418207 result=AA tos_ts="2026-04-14 18:09:41.1"
2026-04-14T22:10:12.816Z OUT seq=418208 type=CREATE ref=HS7-030415
2026-04-14T22:10:31.924Z IN  ack=418206 result=AA visit=7702104 tos_ts="2026-04-14 18:10:12.2"
2026-04-14T22:10:36.803Z IN  ack=418208 result=AA visit=7702105 tos_ts="2026-04-14 18:10:17.0"
2026-04-14T22:10:43.705Z OUT seq=418209 type=CREATE ref=HS7-030416
2026-04-14T22:11:08.909Z OUT seq=418210 type=CREATE ref=HS7-030417
2026-04-14T22:11:36.118Z IN  ack=418209 result=AA visit=7702106 tos_ts="2026-04-14 18:11:16.3"
2026-04-14T22:11:39.218Z IN  ack=418210 result=AA visit=7702107 tos_ts="2026-04-14 18:11:19.5"
2026-04-14T22:11:41.763Z OUT seq=418211 type=CREATE ref=HS7-030418
2026-04-14T22:12:14.634Z OUT seq=418212 type=CREATE ref=HS7-030419
2026-04-14T22:12:33.772Z IN  ack=418211 result=AA visit=7702108 tos_ts="2026-04-14 18:12:14.2"
2026-04-14T22:12:40.635Z IN  ack=418212 result=AA visit=7702109 tos_ts="2026-04-14 18:12:20.9"
2026-04-14T22:12:43.036Z OUT seq=418213 type=CREATE ref=HS7-030420
2026-04-14T22:13:15.614Z OUT seq=418214 type=CANCEL ref=HS7-030415
2026-04-14T22:13:15.652Z OUT seq=418215 type=CANCEL ref=HS7-030413
2026-04-14T22:13:15.920Z OUT seq=418216 type=CREATE ref=HS7-030421
2026-04-14T22:13:27.857Z IN  ack=418215 result=AA tos_ts="2026-04-14 18:13:08.2"
2026-04-14T22:13:38.772Z OUT seq=418217 type=CANCEL ref=HS7-030416
2026-04-14T22:13:39.156Z IN  ack=418214 result=AA tos_ts="2026-04-14 18:13:19.5"
2026-04-14T22:13:39.860Z IN  ack=418213 result=AA visit=7702110 tos_ts="2026-04-14 18:13:20.2"
2026-04-14T22:13:41.666Z OUT seq=418218 type=CREATE ref=HS7-030422
2026-04-14T22:13:42.397Z IN  ack=418216 result=AA visit=7702111 tos_ts="2026-04-14 18:13:22.6"
2026-04-14T22:14:20.550Z OUT seq=418219 type=CREATE ref=HS7-030423
2026-04-14T22:14:28.053Z IN  ack=418217 result=AA tos_ts="2026-04-14 18:14:08.4"
2026-04-14T22:14:31.591Z IN  ack=418218 result=AA visit=7702112 tos_ts="2026-04-14 18:14:11.9"
2026-04-14T22:14:37.506Z OUT seq=418220 type=CANCEL ref=HS7-030411
2026-04-14T22:14:45.426Z OUT seq=418221 type=CREATE ref=HS7-030424
2026-04-14T22:15:00.164Z OUT seq=418222 type=HBEAT
2026-04-14T22:15:00.440Z IN  ack=418222 result=AA tos_ts="2026-04-14 18:14:41.0"
2026-04-14T22:15:03.598Z OUT seq=418223 type=CANCEL ref=HS7-030419
2026-04-14T22:15:20.036Z OUT seq=418224 type=CREATE ref=HS7-030425
2026-04-14T22:15:28.626Z IN  ack=418220 result=AA tos_ts="2026-04-14 18:15:09.0"
2026-04-14T22:15:28.972Z IN  ack=418223 result=AA tos_ts="2026-04-14 18:15:09.4"
2026-04-14T22:15:33.931Z IN  ack=418219 result=AA visit=7702113 tos_ts="2026-04-14 18:15:14.2"
2026-04-14T22:15:42.191Z IN  ack=418221 result=AA visit=7702114 tos_ts="2026-04-14 18:15:22.5"
2026-04-14T22:15:47.611Z OUT seq=418225 type=CREATE ref=HS7-030426
2026-04-14T22:16:23.465Z OUT seq=418226 type=CREATE ref=HS7-030427
2026-04-14T22:16:33.962Z IN  ack=418225 result=AA visit=7702115 tos_ts="2026-04-14 18:16:14.2"
2026-04-14T22:16:39.400Z IN  ack=418224 result=AA visit=7702116 tos_ts="2026-04-14 18:16:19.7"
2026-04-14T22:16:53.854Z OUT seq=418227 type=CREATE ref=HS7-030428
2026-04-14T22:17:25.175Z OUT seq=418228 type=CANCEL ref=HS7-030417
2026-04-14T22:17:25.473Z OUT seq=418229 type=CREATE ref=HS7-030429
2026-04-14T22:17:34.989Z IN  ack=418226 result=AA visit=7702117 tos_ts="2026-04-14 18:17:15.2"
2026-04-14T22:17:39.204Z IN  ack=418227 result=AA visit=7702118 tos_ts="2026-04-14 18:17:19.5"
2026-04-14T22:17:48.976Z OUT seq=418230 type=CANCEL ref=HS7-030424
2026-04-14T22:17:56.987Z OUT seq=418231 type=CREATE ref=HS7-030430
2026-04-14T22:18:20.133Z OUT seq=418232 type=CREATE ref=HS7-030431
2026-04-14T22:18:32.560Z IN  ack=418230 result=AA tos_ts="2026-04-14 18:18:12.9"
2026-04-14T22:18:34.975Z IN  ack=418229 result=AA visit=7702119 tos_ts="2026-04-14 18:18:15.4"
2026-04-14T22:18:35.330Z IN  ack=418228 result=AA tos_ts="2026-04-14 18:18:15.6"
2026-04-14T22:18:36.771Z IN  ack=418231 result=AA visit=7702120 tos_ts="2026-04-14 18:18:17.0"
2026-04-14T22:18:53.002Z OUT seq=418233 type=CREATE ref=HS7-030432
2026-04-14T22:19:05.850Z OUT seq=418234 type=CANCEL ref=HS7-030420
2026-04-14T22:19:30.846Z OUT seq=418235 type=CREATE ref=HS7-030433
2026-04-14T22:19:34.628Z OUT seq=418236 type=CANCEL ref=HS7-030421
2026-04-14T22:19:36.707Z IN  ack=418232 result=AA visit=7702121 tos_ts="2026-04-14 18:19:17.1"
2026-04-14T22:19:38.635Z IN  ack=418234 result=AA tos_ts="2026-04-14 18:19:18.8"
2026-04-14T22:19:40.948Z IN  ack=418233 result=AA visit=7702122 tos_ts="2026-04-14 18:19:21.2"
2026-04-14T22:19:55.823Z OUT seq=418237 type=CREATE ref=HS7-030434
2026-04-14T22:20:00.252Z OUT seq=418238 type=HBEAT
2026-04-14T22:20:00.558Z OUT seq=418239 type=CANCEL ref=HS7-030425
2026-04-14T22:20:00.574Z IN  ack=418238 result=AA tos_ts="2026-04-14 18:19:41.1"
2026-04-14T22:20:12.546Z OUT seq=418240 type=CANCEL ref=HS7-030422
2026-04-14T22:20:26.301Z OUT seq=418241 type=CANCEL ref=HS7-030423
2026-04-14T22:20:29.103Z IN  ack=418240 result=AA tos_ts="2026-04-14 18:20:09.4"
2026-04-14T22:20:31.723Z IN  ack=418235 result=AA visit=7702123 tos_ts="2026-04-14 18:20:12.0"
2026-04-14T22:20:31.926Z OUT seq=418242 type=CREATE ref=HS7-030435
2026-04-14T22:20:32.216Z IN  ack=418236 result=AA tos_ts="2026-04-14 18:20:12.5"
2026-04-14T22:20:32.497Z IN  ack=418237 result=AA visit=7702124 tos_ts="2026-04-14 18:20:12.8"
2026-04-14T22:20:34.724Z IN  ack=418239 result=AA tos_ts="2026-04-14 18:20:15.0"
2026-04-14T22:20:59.956Z OUT seq=418243 type=CREATE ref=HS7-030436
2026-04-14T22:21:27.170Z OUT seq=418244 type=CREATE ref=HS7-030437
2026-04-14T22:21:33.507Z IN  ack=418241 result=AA tos_ts="2026-04-14 18:21:13.9"
2026-04-14T22:21:39.517Z IN  ack=418243 result=AA visit=7702125 tos_ts="2026-04-14 18:21:19.7"
2026-04-14T22:21:39.539Z IN  ack=418242 result=AA visit=7702126 tos_ts="2026-04-14 18:21:20.0"
2026-04-14T22:21:59.444Z OUT seq=418245 type=CREATE ref=HS7-030438
2026-04-14T22:22:06.760Z OUT seq=418246 type=CANCEL ref=HS7-030426
2026-04-14T22:22:28.149Z IN  ack=418246 result=AA tos_ts="2026-04-14 18:22:08.5"
2026-04-14T22:22:31.838Z IN  ack=418244 result=AA visit=7702127 tos_ts="2026-04-14 18:22:12.1"
2026-04-14T22:22:34.147Z OUT seq=418247 type=CREATE ref=HS7-030439
2026-04-14T22:22:42.986Z IN  ack=418245 result=AA visit=7702128 tos_ts="2026-04-14 18:22:23.4"
2026-04-14T22:22:51.256Z OUT seq=418248 type=CANCEL ref=HS7-030432
2026-04-14T22:22:58.982Z OUT seq=418249 type=CANCEL ref=HS7-030433
2026-04-14T22:23:00.213Z OUT seq=418250 type=CREATE ref=HS7-030440
2026-04-14T22:23:32.267Z IN  ack=418247 result=AA visit=7702129 tos_ts="2026-04-14 18:23:12.7"
2026-04-14T22:23:33.840Z OUT seq=418251 type=CREATE ref=HS7-030441
2026-04-14T22:23:35.674Z IN  ack=418249 result=AA tos_ts="2026-04-14 18:23:16.0"
2026-04-14T22:23:39.376Z IN  ack=418248 result=AA tos_ts="2026-04-14 18:23:19.7"
2026-04-14T22:23:40.539Z IN  ack=418250 result=AA visit=7702130 tos_ts="2026-04-14 18:23:20.7"
2026-04-14T22:23:46.628Z OUT seq=418252 type=CANCEL ref=HS7-030435
2026-04-14T22:24:06.173Z OUT seq=418253 type=CREATE ref=HS7-030442
2026-04-14T22:24:35.582Z OUT seq=418254 type=CREATE ref=HS7-030443
2026-04-14T22:24:36.296Z IN  ack=418251 result=AA visit=7702131 tos_ts="2026-04-14 18:24:16.6"
2026-04-14T22:24:39.126Z IN  ack=418252 result=AA tos_ts="2026-04-14 18:24:19.5"
2026-04-14T22:24:40.789Z IN  ack=418253 result=AA visit=7702132 tos_ts="2026-04-14 18:24:21.1"
2026-04-14T22:24:43.675Z OUT seq=418255 type=CANCEL ref=HS7-030431
2026-04-14T22:25:00.270Z OUT seq=418256 type=HBEAT
2026-04-14T22:25:00.656Z IN  ack=418256 result=AA tos_ts="2026-04-14 18:24:41.1"
2026-04-14T22:25:04.920Z OUT seq=418257 type=CREATE ref=HS7-030444
2026-04-14T22:25:30.155Z IN  ack=418255 result=AA tos_ts="2026-04-14 18:25:10.4"
2026-04-14T22:25:34.330Z IN  ack=418254 result=AA visit=7702133 tos_ts="2026-04-14 18:25:14.6"
2026-04-14T22:25:37.111Z IN  ack=418257 result=AA visit=7702134 tos_ts="2026-04-14 18:25:17.4"
2026-04-14T22:25:38.145Z OUT seq=418258 type=CREATE ref=HS7-030445
2026-04-14T22:25:44.424Z OUT seq=418259 type=CANCEL ref=HS7-030440
2026-04-14T22:26:11.609Z OUT seq=418260 type=CREATE ref=HS7-030446
2026-04-14T22:26:23.087Z OUT seq=418261 type=CANCEL ref=HS7-030434
2026-04-14T22:26:29.042Z IN  ack=418259 result=AA tos_ts="2026-04-14 18:26:09.5"
2026-04-14T22:26:34.927Z IN  ack=418260 result=AA visit=7702135 tos_ts="2026-04-14 18:26:15.2"
2026-04-14T22:26:37.531Z IN  ack=418258 result=AA visit=7702136 tos_ts="2026-04-14 18:26:17.8"
2026-04-14T22:26:38.286Z OUT seq=418262 type=CREATE ref=HS7-030447
2026-04-14T22:27:13.793Z OUT seq=418263 type=CREATE ref=HS7-030448
2026-04-14T22:27:18.265Z OUT seq=418264 type=CANCEL ref=HS7-030443
2026-04-14T22:27:37.026Z IN  ack=418261 result=AA tos_ts="2026-04-14 18:27:17.4"
2026-04-14T22:27:38.750Z IN  ack=418264 result=AA tos_ts="2026-04-14 18:27:19.0"
2026-04-14T22:27:41.847Z IN  ack=418262 result=AA visit=7702137 tos_ts="2026-04-14 18:27:22.3"
2026-04-14T22:27:42.744Z IN  ack=418263 result=AA visit=7702138 tos_ts="2026-04-14 18:27:23.1"
2026-04-14T22:27:44.559Z OUT seq=418265 type=CREATE ref=HS7-030449
2026-04-14T22:27:54.164Z OUT seq=418266 type=CANCEL ref=HS7-030442
2026-04-14T22:28:16.744Z OUT seq=418267 type=CREATE ref=HS7-030450
2026-04-14T22:28:32.436Z IN  ack=418266 result=AA tos_ts="2026-04-14 18:28:12.9"
2026-04-14T22:28:37.925Z IN  ack=418267 result=AA visit=7702139 tos_ts="2026-04-14 18:28:18.4"
2026-04-14T22:28:40.870Z OUT seq=418268 type=CANCEL ref=HS7-030441
2026-04-14T22:28:42.630Z IN  ack=418265 result=AA visit=7702140 tos_ts="2026-04-14 18:28:22.9"
2026-04-14T22:28:47.375Z OUT seq=418269 type=CANCEL ref=HS7-030439
2026-04-14T22:28:47.826Z OUT seq=418270 type=CREATE ref=HS7-030451
2026-04-14T22:28:52.684Z OUT seq=418271 type=CANCEL ref=HS7-030438
2026-04-14T22:29:19.340Z OUT seq=418272 type=CREATE ref=HS7-030452
2026-04-14T22:29:27.763Z OUT seq=418273 type=CANCEL ref=HS7-030446
2026-04-14T22:29:29.313Z IN  ack=418268 result=AA tos_ts="2026-04-14 18:29:09.7"
2026-04-14T22:29:32.515Z IN  ack=418269 result=AA tos_ts="2026-04-14 18:29:12.9"
2026-04-14T22:29:34.495Z IN  ack=418271 result=AA tos_ts="2026-04-14 18:29:14.9"
2026-04-14T22:29:41.131Z OUT seq=418274 type=CANCEL ref=HS7-030445
2026-04-14T22:29:42.049Z IN  ack=418270 result=AA visit=7702141 tos_ts="2026-04-14 18:29:22.2"
2026-04-14T22:29:50.164Z OUT seq=418275 type=CREATE ref=HS7-030453
2026-04-14T22:30:00.153Z OUT seq=418276 type=HBEAT
2026-04-14T22:30:00.369Z IN  ack=418276 result=AA tos_ts="2026-04-14 18:29:40.9"
2026-04-14T22:30:15.270Z OUT seq=418277 type=CREATE ref=HS7-030454
2026-04-14T22:30:28.957Z IN  ack=418273 result=AA tos_ts="2026-04-14 18:30:09.4"
2026-04-14T22:30:31.912Z IN  ack=418274 result=AA tos_ts="2026-04-14 18:30:12.2"
2026-04-14T22:30:39.416Z IN  ack=418272 result=AA visit=7702142 tos_ts="2026-04-14 18:30:19.8"
2026-04-14T22:30:41.046Z IN  ack=418277 result=AA visit=7702143 tos_ts="2026-04-14 18:30:21.5"

… (the rest is in the original file)
```

## load\_run3\_20260414.csv

[Open the file](inputs/load_run3_20260414.csv) · CSV table, 1.2 MB

| timeStamp | elapsed | label | responseCode | responseMessage | threadName | success | bytes | sentBytes | grpThreads | allThreads | Latency | Connect |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1776214800496 | 925 | Login | 200 | OK | Login 1-1 | true | 2219 | 931 | 1 | 4 | 925 | 0 |
| 1776214801770 | 250 | Availability search | 200 | OK | Availability search 1-1 | true | 6531 | 650 | 1 | 4 | 250 | 0 |
| 1776214801418 | 1102 | Submit booking | 200 | OK | Submit booking 1-1 | true | 1400 | 1049 | 1 | 4 | 1100 | 0 |
| 1776214801560 | 7229 | Account statement | 200 | OK | Account statement 1-1 | true | 30330 | 664 | 1 | 4 | 7228 | 0 |
| 1776214810220 | 276 | Availability search | 200 | OK | Availability search 1-2 | true | 11811 | 616 | 2 | 5 | 275 | 0 |
| 1776214820222 | 109 | Availability search | 200 | OK | Availability search 1-3 | true | 14091 | 646 | 3 | 6 | 105 | 0 |
| 1776214822020 | 186 | Availability search | 200 | OK | Availability search 1-1 | true | 9676 | 654 | 3 | 6 | 184 | 0 |
| 1776214825015 | 1642 | Login | 200 | OK | Login 1-2 | true | 2286 | 934 | 2 | 8 | 1641 | 0 |
| 1776214825635 | 1597 | Submit booking | 200 | OK | Submit booking 1-2 | true | 1405 | 1086 | 2 | 8 | 1596 | 0 |
| 1776214830496 | 290 | Availability search | 200 | OK | Availability search 1-2 | true | 5357 | 648 | 4 | 10 | 287 | 21 |
| 1776214830684 | 275 | Availability search | 200 | OK | Availability search 1-4 | true | 9423 | 644 | 4 | 10 | 273 | 0 |
| 1776214831835 | 49 | Account statement | 200 | OK | Account statement 1-2 | true | 30330 | 656 | 2 | 10 | 46 | 0 |
| 1776214836520 | 1110 | Submit booking | 200 | OK | Submit booking 1-1 | true | 1220 | 1045 | 2 | 10 | 1108 | 0 |
| 1776214840030 | 139 | Availability search | 200 | OK | Availability search 1-5 | true | 6332 | 649 | 5 | 11 | 137 | 0 |
| 1776214840331 | 835 | Availability search | 200 | OK | Availability search 1-3 | true | 7158 | 654 | 5 | 11 | 831 | 0 |
| 1776214842206 | 222 | Availability search | 200 | OK | Availability search 1-1 | true | 10275 | 650 | 5 | 11 | 221 | 0 |
| 1776214848310 | 1525 | Login | 200 | OK | Login 1-3 | true | 2261 | 914 | 3 | 12 | 1521 | 0 |
| 1776214850124 | 100 | Availability search | 200 | OK | Availability search 1-6 | true | 5224 | 625 | 6 | 14 | 97 | 0 |
| 1776214850025 | 798 | Submit booking | 200 | OK | Submit booking 1-3 | true | 1272 | 1014 | 3 | 14 | 797 | 0 |
| 1776214850786 | 181 | Availability search | 200 | OK | Availability search 1-2 | true | 13267 | 616 | 6 | 14 | 177 | 0 |
| 1776214850958 | 227 | Availability search | 200 | OK | Availability search 1-4 | true | 7100 | 615 | 6 | 14 | 227 | 0 |
| 1776214858921 | 603 | Login | 200 | OK | Login 1-1 | true | 2226 | 918 | 3 | 14 | 599 | 0 |
| 1776214860169 | 211 | Availability search | 200 | OK | Availability search 1-5 | true | 14555 | 630 | 7 | 16 | 209 | 0 |
| 1776214860234 | 235 | Availability search | 200 | OK | Availability search 1-7 | true | 14721 | 626 | 7 | 16 | 231 | 0 |
| 1776214861220 | 42 | Account statement | 200 | OK | Account statement 1-3 | true | 30330 | 664 | 3 | 16 | 40 | 0 |
| 1776214861165 | 260 | Availability search | 200 | OK | Availability search 1-3 | true | 14143 | 631 | 7 | 16 | 256 | 0 |
| 1776214862429 | 325 | Availability search | 200 | OK | Availability search 1-1 | true | 9889 | 614 | 7 | 16 | 323 | 0 |
| 1776214861232 | 1672 | Submit booking | 200 | OK | Submit booking 1-2 | true | 1267 | 1041 | 3 | 16 | 1670 | 0 |
| 1776214866789 | 65 | Account statement | 200 | OK | Account statement 1-1 | true | 30330 | 660 | 3 | 16 | 65 | 0 |
| 1776214870223 | 154 | Availability search | 200 | OK | Availability search 1-6 | true | 6664 | 615 | 8 | 17 | 152 | 0 |
| 1776214870524 | 461 | Availability search | 200 | OK | Availability search 1-8 | true | 8997 | 653 | 8 | 17 | 461 | 24 |
| 1776214870968 | 148 | Availability search | 200 | OK | Availability search 1-2 | true | 12465 | 624 | 8 | 17 | 146 | 0 |
| 1776214871185 | 307 | Availability search | 200 | OK | Availability search 1-4 | true | 5981 | 650 | 8 | 17 | 303 | 0 |
| 1776214871630 | 2416 | Submit booking | 200 | OK | Submit booking 1-1 | true | 1395 | 1087 | 3 | 17 | 2416 | 0 |
| 1776214873395 | 752 | Login | 200 | OK | Login 1-4 | true | 2237 | 914 | 4 | 18 | 751 | 0 |
| 1776214875136 | 1542 | Submit booking | 200 | OK | Submit booking 1-4 | true | 1398 | 1083 | 4 | 19 | 1540 | 0 |
| 1776214880380 | 193 | Availability search | 200 | OK | Availability search 1-5 | true | 10481 | 647 | 9 | 20 | 192 | 0 |
| 1776214880469 | 179 | Availability search | 200 | OK | Availability search 1-7 | true | 5796 | 621 | 9 | 20 | 175 | 0 |
| 1776214880928 | 96 | Availability search | 200 | OK | Availability search 1-9 | true | 8603 | 636 | 9 | 20 | 93 | 0 |
| 1776214881425 | 222 | Availability search | 200 | OK | Availability search 1-3 | true | 12390 | 622 | 9 | 20 | 222 | 0 |
| 1776214882753 | 317 | Availability search | 200 | OK | Availability search 1-1 | true | 7476 | 629 | 9 | 20 | 317 | 0 |
| 1776214884157 | 979 | Login | 200 | OK | Login 1-2 | true | 2231 | 905 | 4 | 20 | 979 | 0 |
| 1776214884824 | 1583 | Submit booking | 200 | OK | Submit booking 1-3 | true | 1374 | 1033 | 4 | 20 | 1583 | 0 |
| 1776214889885 | 29 | Account statement | 200 | OK | Account statement 1-2 | true | 30330 | 659 | 3 | 20 | 27 | 0 |
| 1776214890377 | 67 | Availability search | 200 | OK | Availability search 1-6 | true | 7219 | 648 | 10 | 22 | 65 | 0 |
| 1776214890624 | 324 | Availability search | 200 | OK | Availability search 1-10 | true | 11922 | 630 | 10 | 22 | 321 | 0 |
| 1776214890985 | 194 | Availability search | 200 | OK | Availability search 1-8 | true | 6910 | 614 | 10 | 22 | 192 | 0 |
| 1776214891116 | 116 | Availability search | 200 | OK | Availability search 1-2 | true | 9367 | 635 | 10 | 22 | 114 | 0 |
| 1776214891493 | 232 | Availability search | 200 | OK | Availability search 1-4 | true | 9478 | 644 | 10 | 22 | 231 | 0 |
| 1776214891754 | 48 | Account statement | 200 | OK | Account statement 1-4 | true | 30330 | 660 | 4 | 22 | 46 | 0 |
| 1776214896904 | 1494 | Submit booking | 200 | OK | Submit booking 1-2 | true | 1294 | 1037 | 4 | 23 | 1490 | 0 |
| 1776214897053 | 1440 | Login | 200 | OK | Login 1-5 | true | 2220 | 923 | 5 | 23 | 1439 | 0 |
| 1776214900426 | 505 | Availability search | 200 | OK | Availability search 1-11 | true | 6233 | 655 | 11 | 25 | 502 | 0 |
| 1776214900648 | 372 | Availability search | 200 | OK | Availability search 1-7 | true | 7807 | 612 | 11 | 25 | 370 | 0 |
| 1776214900574 | 471 | Availability search | 200 | OK | Availability search 1-5 | true | 14456 | 615 | 11 | 25 | 468 | 0 |
| 1776214901023 | 179 | Availability search | 200 | OK | Availability search 1-9 | true | 13820 | 652 | 11 | 25 | 178 | 0 |
| 1776214901647 | 84 | Availability search | 200 | OK | Availability search 1-3 | true | 11588 | 611 | 11 | 25 | 84 | 0 |
| 1776214900407 | 1370 | Submit booking | 200 | OK | Submit booking 1-5 | true | 1386 | 1077 | 5 | 25 | 1370 | 0 |
| 1776214903070 | 255 | Availability search | 200 | OK | Availability search 1-1 | true | 10103 | 627 | 11 | 25 | 251 | 9 |

… (13,085 more rows in the original file)

## portal\_appointments\_20260414.csv

[Open the file](inputs/portal_appointments_20260414.csv) · CSV table, 265 KB

| appt\_no | confirmed\_at\_utc | account | scac | container\_no | move\_type | slot\_start\_utc | slot\_end\_utc | truck\_plate | status | cancelled\_at\_utc | node |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HS7-030411 | 2026-04-14T22:08:00.245Z | HSTEST-A | CNTD | FSCU5372123 | IMP-PU | 2026-04-21T12:00:00Z | 2026-04-21T13:00:00Z | 0FJ7212 | CANCELLED | 2026-04-14T22:14:37.412Z | hs-app-02 |
| HS7-030412 | 2026-04-14T22:08:37.992Z | HSTEST-A | CNTD | FSCU3740247 | MT-PU | 2026-04-21T18:00:00Z | 2026-04-21T19:00:00Z | 9DB1511 | CONFIRMED |   | hs-app-02 |
| HS7-030413 | 2026-04-14T22:09:06.525Z | HSTEST-A | CNTD | MEDU5165048 | MT-RET | 2026-04-20T12:00:00Z | 2026-04-20T13:00:00Z | 6FM4854 | CANCELLED | 2026-04-14T22:13:15.554Z | hs-app-02 |
| HS7-030414 | 2026-04-14T22:09:41.625Z | HSTEST-A | CNTD | ONEU6775096 | MT-RET | 2026-04-22T19:00:00Z | 2026-04-22T20:00:00Z | 9BH2883 | CONFIRMED |   | hs-app-01 |
| HS7-030415 | 2026-04-14T22:10:12.737Z | HSTEST-A | CNTD | CAIU4381680 | MT-RET | 2026-04-21T13:00:00Z | 2026-04-21T14:00:00Z | 3GL7214 | CANCELLED | 2026-04-14T22:13:15.532Z | hs-app-02 |
| HS7-030416 | 2026-04-14T22:10:43.623Z | HSTEST-A | CNTD | MSKU1947210 | IMP-PU | 2026-04-24T18:00:00Z | 2026-04-24T19:00:00Z | 8CJ4900 | CANCELLED | 2026-04-14T22:13:38.678Z | hs-app-01 |
| HS7-030417 | 2026-04-14T22:11:08.783Z | HSTEST-A | CNTD | FSCU5966526 | IMP-PU | 2026-04-21T21:00:00Z | 2026-04-21T22:00:00Z | 5CP2144 | CANCELLED | 2026-04-14T22:17:25.091Z | hs-app-02 |
| HS7-030418 | 2026-04-14T22:11:41.655Z | HSTEST-A | CNTD | CAIU4092584 | MT-RET | 2026-04-20T17:00:00Z | 2026-04-20T18:00:00Z | 5ES4715 | CONFIRMED |   | hs-app-01 |
| HS7-030419 | 2026-04-14T22:12:14.554Z | HSTEST-A | CNTD | TCNU8962454 | MT-PU | 2026-04-20T10:00:00Z | 2026-04-20T11:00:00Z | 5FD8172 | CANCELLED | 2026-04-14T22:15:03.434Z | hs-app-01 |
| HS7-030420 | 2026-04-14T22:12:42.937Z | HSTEST-A | CNTD | CAIU5145333 | MT-RET | 2026-04-22T13:00:00Z | 2026-04-22T14:00:00Z | 1DL8456 | CANCELLED | 2026-04-14T22:19:05.779Z | hs-app-02 |
| HS7-030421 | 2026-04-14T22:13:15.845Z | HSTEST-A | CNTD | TCNU1760908 | IMP-PU | 2026-04-24T15:00:00Z | 2026-04-24T16:00:00Z | 2FB7164 | CANCELLED | 2026-04-14T22:19:34.500Z | hs-app-01 |
| HS7-030422 | 2026-04-14T22:13:41.507Z | HSTEST-B | PBDR | TRHU6444911 | MT-RET | 2026-04-20T19:00:00Z | 2026-04-20T20:00:00Z | 2EV7370 | CANCELLED | 2026-04-14T22:20:12.452Z | hs-app-02 |
| HS7-030423 | 2026-04-14T22:14:20.412Z | HSTEST-A | CNTD | OOLU7786162 | IMP-PU | 2026-04-21T18:00:00Z | 2026-04-21T19:00:00Z | 9FD2827 | CANCELLED | 2026-04-14T22:20:26.144Z | hs-app-02 |
| HS7-030424 | 2026-04-14T22:14:45.307Z | HSTEST-B | PBDR | CAIU3334976 | EXP-DO | 2026-04-20T17:00:00Z | 2026-04-20T18:00:00Z | 4BR8568 | CANCELLED | 2026-04-14T22:17:48.791Z | hs-app-02 |
| HS7-030425 | 2026-04-14T22:15:19.910Z | HSTEST-A | CNTD | TRHU8535775 | IMP-PU | 2026-04-23T22:00:00Z | 2026-04-23T23:00:00Z | 7AU3145 | CANCELLED | 2026-04-14T22:20:00.487Z | hs-app-02 |
| HS7-030426 | 2026-04-14T22:15:47.509Z | HSTEST-B | PBDR | TRHU9932801 | EXP-DO | 2026-04-21T10:00:00Z | 2026-04-21T11:00:00Z | 4DE6252 | CANCELLED | 2026-04-14T22:22:06.661Z | hs-app-02 |
| HS7-030427 | 2026-04-14T22:16:23.302Z | HSTEST-B | PBDR | TGHU6812098 | IMP-PU | 2026-04-20T15:00:00Z | 2026-04-20T16:00:00Z | 7DU4774 | CONFIRMED |   | hs-app-01 |
| HS7-030428 | 2026-04-14T22:16:53.749Z | HSTEST-B | PBDR | ONEU1827303 | IMP-PU | 2026-04-24T10:00:00Z | 2026-04-24T11:00:00Z | 8EX1474 | CONFIRMED |   | hs-app-02 |
| HS7-030429 | 2026-04-14T22:17:25.448Z | HSTEST-A | CNTD | MEDU1886072 | MT-RET | 2026-04-20T13:00:00Z | 2026-04-20T14:00:00Z | 5EX8330 | CONFIRMED |   | hs-app-02 |
| HS7-030430 | 2026-04-14T22:17:56.790Z | HSTEST-A | CNTD | CAIU7965856 | IMP-PU | 2026-04-21T14:00:00Z | 2026-04-21T15:00:00Z | 5DL4137 | CONFIRMED |   | hs-app-02 |
| HS7-030431 | 2026-04-14T22:18:20.060Z | HSTEST-A | CNTD | OOLU9511992 | IMP-PU | 2026-04-22T11:00:00Z | 2026-04-22T12:00:00Z | 4FB2328 | CANCELLED | 2026-04-14T22:24:43.560Z | hs-app-02 |
| HS7-030432 | 2026-04-14T22:18:52.978Z | HSTEST-A | CNTD | EGHU1201276 | EXP-DO | 2026-04-20T09:00:00Z | 2026-04-20T10:00:00Z | 6EM2170 | CANCELLED | 2026-04-14T22:22:51.091Z | hs-app-01 |
| HS7-030433 | 2026-04-14T22:19:30.772Z | HSTEST-A | CNTD | OOLU2383415 | EXP-DO | 2026-04-23T11:00:00Z | 2026-04-23T12:00:00Z | 6GX1140 | CANCELLED | 2026-04-14T22:22:58.898Z | hs-app-01 |
| HS7-030434 | 2026-04-14T22:19:55.778Z | HSTEST-A | CNTD | OOLU1651730 | IMP-PU | 2026-04-23T20:00:00Z | 2026-04-23T21:00:00Z | 9DO8653 | CANCELLED | 2026-04-14T22:26:22.987Z | hs-app-01 |
| HS7-030435 | 2026-04-14T22:20:31.796Z | HSTEST-A | CNTD | TGHU2168840 | IMP-PU | 2026-04-21T10:00:00Z | 2026-04-21T11:00:00Z | 5FL7626 | CANCELLED | 2026-04-14T22:23:46.549Z | hs-app-01 |
| HS7-030436 | 2026-04-14T22:20:59.829Z | HSTEST-B | PBDR | ONEU2445877 | IMP-PU | 2026-04-20T19:00:00Z | 2026-04-20T20:00:00Z | 6BX3376 | CONFIRMED |   | hs-app-01 |
| HS7-030437 | 2026-04-14T22:21:27.056Z | HSTEST-B | PBDR | EGHU7439066 | EXP-DO | 2026-04-20T22:00:00Z | 2026-04-20T23:00:00Z | 4BJ2514 | CONFIRMED |   | hs-app-01 |
| HS7-030438 | 2026-04-14T22:21:59.374Z | HSTEST-A | CNTD | CAIU3479692 | EXP-DO | 2026-04-22T19:00:00Z | 2026-04-22T20:00:00Z | 0CY6222 | CANCELLED | 2026-04-14T22:28:52.604Z | hs-app-01 |
| HS7-030439 | 2026-04-14T22:22:34.088Z | HSTEST-A | CNTD | MEDU8822315 | MT-RET | 2026-04-24T11:00:00Z | 2026-04-24T12:00:00Z | 5AO9359 | CANCELLED | 2026-04-14T22:28:47.237Z | hs-app-01 |
| HS7-030440 | 2026-04-14T22:23:00.112Z | HSTEST-B | PBDR | EGHU7801112 | MT-RET | 2026-04-21T11:00:00Z | 2026-04-21T12:00:00Z | 3DZ5132 | CANCELLED | 2026-04-14T22:25:44.336Z | hs-app-02 |
| HS7-030441 | 2026-04-14T22:23:33.799Z | HSTEST-B | PBDR | TGHU4411141 | EXP-DO | 2026-04-21T10:00:00Z | 2026-04-21T11:00:00Z | 3BH7722 | CANCELLED | 2026-04-14T22:28:40.694Z | hs-app-01 |
| HS7-030442 | 2026-04-14T22:24:06.050Z | HSTEST-B | PBDR | MSKU8847110 | IMP-PU | 2026-04-22T18:00:00Z | 2026-04-22T19:00:00Z | 0AK3916 | CANCELLED | 2026-04-14T22:27:54.053Z | hs-app-02 |
| HS7-030443 | 2026-04-14T22:24:35.542Z | HSTEST-A | CNTD | TGHU9333273 | IMP-PU | 2026-04-24T09:00:00Z | 2026-04-24T10:00:00Z | 1CY5408 | CANCELLED | 2026-04-14T22:27:18.105Z | hs-app-02 |
| HS7-030444 | 2026-04-14T22:25:04.898Z | HSTEST-B | PBDR | OOLU7822819 | IMP-PU | 2026-04-24T15:00:00Z | 2026-04-24T16:00:00Z | 2GF6579 | CONFIRMED |   | hs-app-01 |
| HS7-030445 | 2026-04-14T22:25:38.080Z | HSTEST-A | CNTD | CAIU2029005 | IMP-PU | 2026-04-22T13:00:00Z | 2026-04-22T14:00:00Z | 2DV3261 | CANCELLED | 2026-04-14T22:29:40.943Z | hs-app-01 |
| HS7-030446 | 2026-04-14T22:26:11.501Z | HSTEST-A | CNTD | OOLU3523553 | EXP-DO | 2026-04-21T15:00:00Z | 2026-04-21T16:00:00Z | 8CE9725 | CANCELLED | 2026-04-14T22:29:27.681Z | hs-app-01 |
| HS7-030447 | 2026-04-14T22:26:38.137Z | HSTEST-B | PBDR | MSKU5641492 | IMP-PU | 2026-04-22T15:00:00Z | 2026-04-22T16:00:00Z | 5GR9215 | CONFIRMED |   | hs-app-02 |
| HS7-030448 | 2026-04-14T22:27:13.632Z | HSTEST-A | CNTD | TRHU4405726 | MT-RET | 2026-04-23T15:00:00Z | 2026-04-23T16:00:00Z | 6EG5893 | CONFIRMED |   | hs-app-01 |
| HS7-030449 | 2026-04-14T22:27:44.497Z | HSTEST-A | CNTD | CAIU1030510 | IMP-PU | 2026-04-20T21:00:00Z | 2026-04-20T22:00:00Z | 7AW1444 | CANCELLED | 2026-04-14T22:32:40.824Z | hs-app-01 |
| HS7-030450 | 2026-04-14T22:28:16.645Z | HSTEST-B | PBDR | MEDU2730340 | MT-RET | 2026-04-22T19:00:00Z | 2026-04-22T20:00:00Z | 8FU4699 | CONFIRMED |   | hs-app-01 |
| HS7-030451 | 2026-04-14T22:28:47.802Z | HSTEST-B | PBDR | TCNU1465292 | EXP-DO | 2026-04-24T12:00:00Z | 2026-04-24T13:00:00Z | 1DV7753 | CANCELLED | 2026-04-14T22:33:06.621Z | hs-app-02 |
| HS7-030452 | 2026-04-14T22:29:19.213Z | HSTEST-B | PBDR | TCNU4256526 | MT-PU | 2026-04-21T14:00:00Z | 2026-04-21T15:00:00Z | 1FQ4616 | CANCELLED | 2026-04-14T22:34:56.219Z | hs-app-01 |
| HS7-030453 | 2026-04-14T22:29:50.023Z | HSTEST-A | CNTD | EGHU3091394 | IMP-PU | 2026-04-20T18:00:00Z | 2026-04-20T19:00:00Z | 3EU8993 | CONFIRMED |   | hs-app-02 |
| HS7-030454 | 2026-04-14T22:30:15.184Z | HSTEST-B | PBDR | HLXU3794056 | MT-RET | 2026-04-21T12:00:00Z | 2026-04-21T13:00:00Z | 3GO8529 | CANCELLED | 2026-04-14T22:35:24.129Z | hs-app-01 |
| HS7-030455 | 2026-04-14T22:30:51.591Z | HSTEST-B | PBDR | CAIU2593566 | MT-PU | 2026-04-20T10:00:00Z | 2026-04-20T11:00:00Z | 1FZ2353 | CANCELLED | 2026-04-14T22:37:00.348Z | hs-app-01 |
| HS7-030456 | 2026-04-14T22:31:19.484Z | HSTEST-B | PBDR | CAIU4464974 | IMP-PU | 2026-04-23T23:00:00Z | 2026-04-24T00:00:00Z | 7AM2305 | CONFIRMED |   | hs-app-02 |
| HS7-030457 | 2026-04-14T22:31:48.673Z | HSTEST-A | CNTD | MSKU8441630 | EXP-DO | 2026-04-24T01:00:00Z | 2026-04-24T02:00:00Z | 1DJ1792 | CONFIRMED |   | hs-app-02 |
| HS7-030458 | 2026-04-14T22:32:19.191Z | HSTEST-B | PBDR | MSKU1801231 | IMP-PU | 2026-04-23T17:00:00Z | 2026-04-23T18:00:00Z | 9AQ6637 | CANCELLED | 2026-04-14T22:36:57.106Z | hs-app-02 |
| HS7-030459 | 2026-04-14T22:32:54.946Z | HSTEST-A | CNTD | EGHU8366473 | IMP-PU | 2026-04-21T13:00:00Z | 2026-04-21T14:00:00Z | 6DC7276 | CANCELLED | 2026-04-14T22:39:27.366Z | hs-app-01 |
| HS7-030460 | 2026-04-14T22:33:23.279Z | HSTEST-A | CNTD | CMAU1364845 | IMP-PU | 2026-04-21T15:00:00Z | 2026-04-21T16:00:00Z | 5EA9081 | CANCELLED | 2026-04-14T22:37:47.687Z | hs-app-02 |
| HS7-030461 | 2026-04-14T22:33:56.790Z | HSTEST-A | CNTD | TGHU4257118 | IMP-PU | 2026-04-22T16:00:00Z | 2026-04-22T17:00:00Z | 6ER6593 | CANCELLED | 2026-04-14T22:38:52.194Z | hs-app-01 |
| HS7-030462 | 2026-04-14T22:34:23.506Z | HSTEST-B | PBDR | MSKU7691851 | IMP-PU | 2026-04-22T10:00:00Z | 2026-04-22T11:00:00Z | 1GI7433 | CANCELLED | 2026-04-14T22:39:44.128Z | hs-app-01 |
| HS7-030463 | 2026-04-14T22:34:54.372Z | HSTEST-A | CNTD | ONEU3357322 | IMP-PU | 2026-04-23T14:00:00Z | 2026-04-23T15:00:00Z | 8FB6559 | CONFIRMED |   | hs-app-02 |
| HS7-030464 | 2026-04-14T22:35:28.343Z | HSTEST-A | CNTD | EGHU6762881 | IMP-PU | 2026-04-23T10:00:00Z | 2026-04-23T11:00:00Z | 2GZ4428 | CONFIRMED |   | hs-app-01 |
| HS7-030465 | 2026-04-14T22:35:59.037Z | HSTEST-A | CNTD | MEDU3455794 | MT-RET | 2026-04-24T16:00:00Z | 2026-04-24T17:00:00Z | 6AF9446 | CANCELLED | 2026-04-14T22:40:41.728Z | hs-app-01 |
| HS7-030466 | 2026-04-14T22:36:32.348Z | HSTEST-B | PBDR | CAIU1667411 | IMP-PU | 2026-04-20T21:00:00Z | 2026-04-20T22:00:00Z | 5AR7653 | CANCELLED | 2026-04-14T22:39:04.804Z | hs-app-02 |
| HS7-030467 | 2026-04-14T22:37:03.890Z | HSTEST-B | PBDR | TGHU7636310 | EXP-DO | 2026-04-24T10:00:00Z | 2026-04-24T11:00:00Z | 9FW6317 | CONFIRMED |   | hs-app-01 |
| HS7-030468 | 2026-04-14T22:37:30.437Z | HSTEST-B | PBDR | OOLU4211708 | IMP-PU | 2026-04-20T19:00:00Z | 2026-04-20T20:00:00Z | 3BP5342 | CANCELLED | 2026-04-14T22:42:10.776Z | hs-app-01 |
| HS7-030469 | 2026-04-14T22:38:05.509Z | HSTEST-A | CNTD | EGHU5180968 | IMP-PU | 2026-04-21T16:00:00Z | 2026-04-21T17:00:00Z | 1FC6638 | CANCELLED | 2026-04-14T22:44:39.914Z | hs-app-02 |

… (1,899 more rows in the original file)

## tls\_scan\_20260414.txt

[Open the file](inputs/tls_scan_20260414.txt) · text, 4 KB

```
###########################################################
 testssl.sh 3.2     2026-04-14 18:44 ET
 from   tester laptop, 198.51.100.23
 target 192.0.2.80:443 (harborslot-uat.patapscoharborterminals.com)
###########################################################
 Testing protocols
 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered (OK)
 TLS 1.1    not offered (OK)
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final

 Testing cipher categories
 NULL ciphers (no encryption)                      not offered (OK)
 Anonymous NULL ciphers                            not offered (OK)
 Export ciphers                                    not offered (OK)
 LOW: 64 Bit + DES, RC[2,4], MD5                   not offered (OK)
 Triple DES / IDEA                                 not offered
 Obsoleted CBC ciphers (AES, ARIA etc.)            not offered
 Strong encryption (AEAD) with forward secrecy     offered (OK)

 Server certificate
 Common Name          *.patapscoharborterminals.com
 subjectAltName       *.patapscoharborterminals.com patapscoharborterminals.com
 Issuer               Chesapeake Trust RSA CA G3
 Valid                2026-02-09 --> 2027-02-26
 Chain of trust       Ok
 Key size             RSA 2048 bits

 Heartbleed           not vulnerable (OK)
 ROBOT                not vulnerable (OK)
 BEAST                not vulnerable (OK)
 LUCKY13              not vulnerable (OK)

 Overall grade        A+

###########################################################
 testssl.sh 3.2     2026-04-14 18:47 ET
 from   tester laptop, 198.51.100.23
 target 192.0.2.80:443 (api-harborslot-uat.patapscoharborterminals.com)
###########################################################
 Testing protocols
 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered (OK)
 TLS 1.1    not offered (OK)
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final

 Testing cipher categories
 NULL ciphers (no encryption)                      not offered (OK)
 Anonymous NULL ciphers                            not offered (OK)
 Export ciphers                                    not offered (OK)
 LOW: 64 Bit + DES, RC[2,4], MD5                   not offered (OK)
 Triple DES / IDEA                                 not offered
 Obsoleted CBC ciphers (AES, ARIA etc.)            not offered
 Strong encryption (AEAD) with forward secrecy     offered (OK)

 Server certificate
 Common Name          *.patapscoharborterminals.com
 subjectAltName       *.patapscoharborterminals.com patapscoharborterminals.com
 Issuer               Chesapeake Trust RSA CA G3
 Valid                2026-02-09 --> 2027-02-26
 Chain of trust       Ok
 Key size             RSA 2048 bits

 Heartbleed           not vulnerable (OK)
 ROBOT                not vulnerable (OK)
 BEAST                not vulnerable (OK)
 LUCKY13              not vulnerable (OK)

 Overall grade        A+

###########################################################
 testssl.sh 3.2     2026-04-14 22:12 ET
 from   hs-jump-01, 10.20.4.17 (PHT network)
 target 10.20.4.40:443 (hs-origin-uat.pht.internal)
###########################################################
 Testing protocols
 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      offered (deprecated)
 TLS 1.1    offered (deprecated)
 TLS 1.2    offered (OK)
 TLS 1.3    not offered

 Testing cipher categories
 NULL ciphers (no encryption)                      not offered (OK)
 Anonymous NULL ciphers                            not offered (OK)
 Export ciphers                                    not offered (OK)
 LOW: 64 Bit + DES, RC[2,4], MD5                   not offered (OK)
 Triple DES / IDEA                                 offered
 Obsoleted CBC ciphers (AES, ARIA etc.)            offered
 Strong encryption (AEAD) with forward secrecy     offered (OK)

 Server certificate
 Common Name          hs-origin-uat.pht.internal
 subjectAltName       hs-origin-uat.pht.internal
 Issuer               PHT Internal CA 2
 Valid                2025-09-02 --> 2027-09-02
 Chain of trust       NOT ok (private CA)
 Key size             RSA 2048 bits

 Heartbleed           not vulnerable (OK)
 ROBOT                not vulnerable (OK)
 BEAST                VULNERABLE, TLS 1 with CBC
 LUCKY13              potentially VULNERABLE, uses TLS CBC ciphers

 Overall grade        B
```

## tos\_visits\_20260414.csv

[Open the file](inputs/tos_visits_20260414.csv) · CSV table, 180 KB

| VISIT\_NO | EXT\_REF | SCAC | CNTR | MOVE | SLOT\_DATE | SLOT\_TIME | PLATE | STATUS | POSTED\_AT | CANCELLED\_AT |
|---|---|---|---|---|---|---|---|---|---|---|
| 7702101 | HS7-030411 | CNTD | FSCU5372123 | IMP-PU | 04/21/2026 | 08:00 | 0FJ7212 | CAN | 2026-04-14 18:08:16 | 2026-04-14 18:15:09 |
| 7702102 | HS7-030413 | CNTD | MEDU5165048 | MT-RET | 04/20/2026 | 08:00 | 6FM4854 | CAN | 2026-04-14 18:09:15 | 2026-04-14 18:13:08 |
| 7702103 | HS7-030412 | CNTD | FSCU3740247 | MT-PU | 04/21/2026 | 14:00 | 9DB1511 | ACT | 2026-04-14 18:09:22 |   |
| 7702104 | HS7-030414 | CNTD | ONEU6775096 | MT-RET | 04/22/2026 | 15:00 | 9BH2883 | ACT | 2026-04-14 18:10:12 |   |
| 7702105 | HS7-030415 | CNTD | CAIU4381680 | MT-RET | 04/21/2026 | 09:00 | 3GL7214 | CAN | 2026-04-14 18:10:17 | 2026-04-14 18:13:19 |
| 7702106 | HS7-030416 | CNTD | MSKU1947210 | IMP-PU | 04/24/2026 | 14:00 | 8CJ4900 | CAN | 2026-04-14 18:11:16 | 2026-04-14 18:14:08 |
| 7702107 | HS7-030417 | CNTD | FSCU5966526 | IMP-PU | 04/21/2026 | 17:00 | 5CP2144 | CAN | 2026-04-14 18:11:19 | 2026-04-14 18:18:15 |
| 7702108 | HS7-030418 | CNTD | CAIU4092584 | MT-RET | 04/20/2026 | 13:00 | 5ES4715 | ACT | 2026-04-14 18:12:14 |   |
| 7702109 | HS7-030419 | CNTD | TCNU8962454 | MT-PU | 04/20/2026 | 06:00 | 5FD8172 | CAN | 2026-04-14 18:12:20 | 2026-04-14 18:15:09 |
| 7702110 | HS7-030420 | CNTD | CAIU5145333 | MT-RET | 04/22/2026 | 09:00 | 1DL8456 | CAN | 2026-04-14 18:13:20 | 2026-04-14 18:19:18 |
| 7702111 | HS7-030421 | CNTD | TCNU1760908 | IMP-PU | 04/24/2026 | 11:00 | 2FB7164 | CAN | 2026-04-14 18:13:22 | 2026-04-14 18:20:12 |
| 7702112 | HS7-030422 | PBDR | TRHU6444911 | MT-RET | 04/20/2026 | 15:00 | 2EV7370 | CAN | 2026-04-14 18:14:11 | 2026-04-14 18:20:09 |
| 7702113 | HS7-030423 | CNTD | OOLU7786162 | IMP-PU | 04/21/2026 | 14:00 | 9FD2827 | CAN | 2026-04-14 18:15:14 | 2026-04-14 18:21:13 |
| 7702114 | HS7-030424 | PBDR | CAIU3334976 | EXP-DO | 04/20/2026 | 13:00 | 4BR8568 | CAN | 2026-04-14 18:15:22 | 2026-04-14 18:18:12 |
| 7702115 | HS7-030426 | PBDR | TRHU9932801 | EXP-DO | 04/21/2026 | 06:00 | 4DE6252 | CAN | 2026-04-14 18:16:14 | 2026-04-14 18:22:08 |
| 7702116 | HS7-030425 | CNTD | TRHU8535775 | IMP-PU | 04/23/2026 | 18:00 | 7AU3145 | CAN | 2026-04-14 18:16:19 | 2026-04-14 18:20:15 |
| 7702117 | HS7-030427 | PBDR | TGHU6812098 | IMP-PU | 04/20/2026 | 11:00 | 7DU4774 | ACT | 2026-04-14 18:17:15 |   |
| 7702118 | HS7-030428 | PBDR | ONEU1827303 | IMP-PU | 04/24/2026 | 06:00 | 8EX1474 | ACT | 2026-04-14 18:17:19 |   |
| 7702119 | HS7-030429 | CNTD | MEDU1886072 | MT-RET | 04/20/2026 | 09:00 | 5EX8330 | ACT | 2026-04-14 18:18:15 |   |
| 7702120 | HS7-030430 | CNTD | CAIU7965856 | IMP-PU | 04/21/2026 | 10:00 | 5DL4137 | ACT | 2026-04-14 18:18:17 |   |
| 7702121 | HS7-030431 | CNTD | OOLU9511992 | IMP-PU | 04/22/2026 | 07:00 | 4FB2328 | CAN | 2026-04-14 18:19:17 | 2026-04-14 18:25:10 |
| 7702122 | HS7-030432 | CNTD | EGHU1201276 | EXP-DO | 04/20/2026 | 05:00 | 6EM2170 | CAN | 2026-04-14 18:19:21 | 2026-04-14 18:23:19 |
| 7702123 | HS7-030433 | CNTD | OOLU2383415 | EXP-DO | 04/23/2026 | 07:00 | 6GX1140 | CAN | 2026-04-14 18:20:12 | 2026-04-14 18:23:16 |
| 7702124 | HS7-030434 | CNTD | OOLU1651730 | IMP-PU | 04/23/2026 | 16:00 | 9DO8653 | CAN | 2026-04-14 18:20:12 | 2026-04-14 18:27:17 |
| 7702125 | HS7-030436 | PBDR | ONEU2445877 | IMP-PU | 04/20/2026 | 15:00 | 6BX3376 | ACT | 2026-04-14 18:21:19 |   |
| 7702126 | HS7-030435 | CNTD | TGHU2168840 | IMP-PU | 04/21/2026 | 06:00 | 5FL7626 | CAN | 2026-04-14 18:21:20 | 2026-04-14 18:24:19 |
| 7702127 | HS7-030437 | PBDR | EGHU7439066 | EXP-DO | 04/20/2026 | 18:00 | 4BJ2514 | ACT | 2026-04-14 18:22:12 |   |
| 7702128 | HS7-030438 | CNTD | CAIU3479692 | EXP-DO | 04/22/2026 | 15:00 | 0CY6222 | CAN | 2026-04-14 18:22:23 | 2026-04-14 18:29:14 |
| 7702129 | HS7-030439 | CNTD | MEDU8822315 | MT-RET | 04/24/2026 | 07:00 | 5AO9359 | CAN | 2026-04-14 18:23:12 | 2026-04-14 18:29:12 |
| 7702130 | HS7-030440 | PBDR | EGHU7801112 | MT-RET | 04/21/2026 | 07:00 | 3DZ5132 | CAN | 2026-04-14 18:23:20 | 2026-04-14 18:26:09 |
| 7702131 | HS7-030441 | PBDR | TGHU4411141 | EXP-DO | 04/21/2026 | 06:00 | 3BH7722 | CAN | 2026-04-14 18:24:16 | 2026-04-14 18:29:09 |
| 7702132 | HS7-030442 | PBDR | MSKU8847110 | IMP-PU | 04/22/2026 | 14:00 | 0AK3916 | CAN | 2026-04-14 18:24:21 | 2026-04-14 18:28:12 |
| 7702133 | HS7-030443 | CNTD | TGHU9333273 | IMP-PU | 04/24/2026 | 05:00 | 1CY5408 | CAN | 2026-04-14 18:25:14 | 2026-04-14 18:27:19 |
| 7702134 | HS7-030444 | PBDR | OOLU7822819 | IMP-PU | 04/24/2026 | 11:00 | 2GF6579 | ACT | 2026-04-14 18:25:17 |   |
| 7702135 | HS7-030446 | CNTD | OOLU3523553 | EXP-DO | 04/21/2026 | 11:00 | 8CE9725 | CAN | 2026-04-14 18:26:15 | 2026-04-14 18:30:09 |
| 7702136 | HS7-030445 | CNTD | CAIU2029005 | IMP-PU | 04/22/2026 | 09:00 | 2DV3261 | CAN | 2026-04-14 18:26:17 | 2026-04-14 18:30:12 |
| 7702137 | HS7-030447 | PBDR | MSKU5641492 | IMP-PU | 04/22/2026 | 11:00 | 5GR9215 | ACT | 2026-04-14 18:27:22 |   |
| 7702138 | HS7-030448 | CNTD | TRHU4405726 | MT-RET | 04/23/2026 | 11:00 | 6EG5893 | ACT | 2026-04-14 18:27:23 |   |
| 7702139 | HS7-030450 | PBDR | MEDU2730340 | MT-RET | 04/22/2026 | 15:00 | 8FU4699 | ACT | 2026-04-14 18:28:18 |   |
| 7702140 | HS7-030449 | CNTD | CAIU1030510 | IMP-PU | 04/20/2026 | 17:00 | 7AW1444 | CAN | 2026-04-14 18:28:22 | 2026-04-14 18:33:09 |
| 7702141 | HS7-030451 | PBDR | TCNU1465292 | EXP-DO | 04/24/2026 | 08:00 | 1DV7753 | CAN | 2026-04-14 18:29:22 | 2026-04-14 18:33:19 |
| 7702142 | HS7-030452 | PBDR | TCNU4256526 | MT-PU | 04/21/2026 | 10:00 | 1FQ4616 | CAN | 2026-04-14 18:30:19 | 2026-04-14 18:35:18 |
| 7702143 | HS7-030454 | PBDR | HLXU3794056 | MT-RET | 04/21/2026 | 08:00 | 3GO8529 | CAN | 2026-04-14 18:30:21 | 2026-04-14 18:36:16 |
| 7702144 | HS7-030453 | CNTD | EGHU3091394 | IMP-PU | 04/20/2026 | 14:00 | 3EU8993 | ACT | 2026-04-14 18:30:23 |   |
| 7702145 | HS7-030455 | PBDR | CAIU2593566 | MT-PU | 04/20/2026 | 06:00 | 1FZ2353 | CAN | 2026-04-14 18:31:13 | 2026-04-14 18:37:10 |
| 7702146 | HS7-030456 | PBDR | CAIU4464974 | IMP-PU | 04/23/2026 | 19:00 | 7AM2305 | ACT | 2026-04-14 18:32:15 |   |
| 7702147 | HS7-030457 | CNTD | MSKU8441630 | EXP-DO | 04/24/2026 | 21:00 | 1DJ1792 | ACT | 2026-04-14 18:32:18 |   |
| 7702148 | HS7-030458 | PBDR | MSKU1801231 | IMP-PU | 04/23/2026 | 13:00 | 9AQ6637 | CAN | 2026-04-14 18:33:13 | 2026-04-14 18:37:11 |
| 7702149 | HS7-030459 | CNTD | EGHU8366473 | IMP-PU | 04/21/2026 | 09:00 | 6DC7276 | CAN | 2026-04-14 18:33:21 | 2026-04-14 18:40:11 |
| 7702150 | HS7-030460 | CNTD | CMAU1364845 | IMP-PU | 04/21/2026 | 11:00 | 5EA9081 | CAN | 2026-04-14 18:34:14 | 2026-04-14 18:38:15 |
| 7702151 | HS7-030461 | CNTD | TGHU4257118 | IMP-PU | 04/22/2026 | 12:00 | 6ER6593 | CAN | 2026-04-14 18:34:21 | 2026-04-14 18:39:17 |
| 7702152 | HS7-030463 | CNTD | ONEU3357322 | IMP-PU | 04/23/2026 | 10:00 | 8FB6559 | ACT | 2026-04-14 18:35:12 |   |
| 7702153 | HS7-030462 | PBDR | MSKU7691851 | IMP-PU | 04/22/2026 | 06:00 | 1GI7433 | CAN | 2026-04-14 18:35:13 | 2026-04-14 18:40:13 |
| 7702154 | HS7-030465 | CNTD | MEDU3455794 | MT-RET | 04/24/2026 | 12:00 | 6AF9446 | CAN | 2026-04-14 18:36:13 | 2026-04-14 18:41:08 |
| 7702155 | HS7-030464 | CNTD | EGHU6762881 | IMP-PU | 04/23/2026 | 06:00 | 2GZ4428 | ACT | 2026-04-14 18:36:21 |   |
| 7702156 | HS7-030466 | PBDR | CAIU1667411 | IMP-PU | 04/20/2026 | 17:00 | 5AR7653 | CAN | 2026-04-14 18:37:16 | 2026-04-14 18:39:18 |
| 7702157 | HS7-030467 | PBDR | TGHU7636310 | EXP-DO | 04/24/2026 | 06:00 | 9FW6317 | ACT | 2026-04-14 18:37:21 |   |
| 7702158 | HS7-030469 | CNTD | EGHU5180968 | IMP-PU | 04/21/2026 | 12:00 | 1FC6638 | CAN | 2026-04-14 18:38:17 | 2026-04-14 18:45:13 |
| 7702159 | HS7-030468 | PBDR | OOLU4211708 | IMP-PU | 04/20/2026 | 15:00 | 3BP5342 | CAN | 2026-04-14 18:38:19 | 2026-04-14 18:42:14 |

… (1,896 more rows in the original file)

## webscan\_20260414.log

[Open the file](inputs/webscan_20260414.log) · log, 113 KB

```
# Web application scan, policy "Default + API", strength Medium
# target   https://harborslot-uat.patapscoharborterminals.com
# context  HarborSlot UAT, form login as HSTEST-A
# start    2026-04-14 22:30:00 ET
# columns  time_et  method  path  status  resp_bytes  ms
22:30:01 INFO  login as HSTEST-A: 302 /account, 200
22:30:02 INFO  spider + active scan started
22:30:04 GET  /register 200 8938 650
22:30:05 GET  /api/v2/payments 200 4197 864
22:30:11 GET  /account/statement 200 8040 306
22:30:16 GET  /api/v2/slots?date=2026-04-21 200 6578 45
22:30:17 GET  /account/profile 200 15530 830
22:30:20 GET  / 200 13200 855
22:30:29 GET  /availability 200 17385 279
22:30:32 GET  / 200 20387 74
22:30:33 GET  /appointments 200 1841 677
22:30:49 POST /account/statement 403 17115 253
22:30:54 GET  /api/v2/me 200 14711 369
22:30:58 GET  /api/v2/slots?date=2026-04-21 200 3664 227
22:31:01 GET  /availability 200 8573 409
22:31:02 GET  /account/profile 200 17309 150
22:31:08 POST /api/v2/holds 400 7341 319
22:31:14 GET  /account/trucks 200 4026 543
22:31:15 POST /account/payments 200 14404 867
22:31:32 GET  /api/v2/appointments 200 4550 136
22:31:42 GET  /availability 200 20292 744
22:31:49 GET  /account/users 200 12908 475
22:31:53 GET  /help/first-visit 200 5861 54
22:32:01 GET  /account/profile 200 3969 187
22:32:03 POST /account/payments 200 478 440
22:32:07 GET  /api/v2/slots?date=2026-04-23 200 14045 892
22:32:08 GET  /account/profile 200 11589 491
22:32:11 GET  /register 200 17046 814
22:32:12 GET  /account/trucks 200 1606 90
22:32:13 GET  /login 200 18317 112
22:32:15 GET  /assets/site.91ab.css 200 14358 430
22:32:19 GET  /appointments 200 1243 568
22:32:20 GET  /api/v2/payments 200 13656 666
22:32:22 POST /account 403 16151 193
22:32:40 GET  /account/payments 200 5961 84
22:32:45 POST /appointments/new 400 14238 398
22:32:48 GET  /api/v2/me 200 2660 338
22:33:05 POST /api/v2/account/statement 400 4564 181
22:33:18 GET  /account/trucks 200 1267 687
22:33:19 GET  /assets/app.7c1e.js 200 7970 666
22:33:24 GET  /appointments/history 200 12778 81
22:33:25 GET  /availability 200 13462 239
22:33:29 GET  /assets/app.7c1e.js 200 4850 754
22:33:32 GET  /api/v2/slots?date=2026-04-21 200 15494 84
22:33:34 GET  /appointments 200 12943 333
22:33:40 GET  /appointments 200 7812 611
22:33:43 GET  /fees 200 19359 583
22:33:46 GET  /contact 200 21553 887
22:33:48 GET  /account/trucks 200 13839 566
22:34:10 GET  /api/v2/holds 200 13320 131
22:34:15 GET  /account/users 200 8483 42
22:34:16 GET  /contact 200 17804 430
22:34:22 GET  /account/trucks 200 2757 851
22:34:22 GET  /assets/app.7c1e.js 200 22055 656
22:34:23 GET  /availability 200 13599 900
22:34:26 GET  /api/v2/holds 200 3720 296
22:34:30 GET  /help/first-visit 200 2900 366
22:34:32 POST /api/v2/holds 200 8384 90
22:34:39 POST /api/v2/account/trucks 200 2114 730
22:34:41 GET  /account/statement 200 2228 731
22:35:00 POST /api/v2/payments 200 12294 838
22:35:07 GET  / 200 13232 366
22:35:14 GET  /api/v2/slots?date=2026-04-23 200 19292 578
22:35:17 GET  /api/v2/slots?date=2026-04-23 200 14122 484
22:35:33 GET  /availability 200 21844 490
22:35:37 GET  /account/payments 200 1136 331
22:35:48 GET  /help 200 10389 832
22:35:54 GET  /account/payments 200 11381 309
22:36:12 GET  /api/v2/me 200 5228 675
22:36:22 GET  /account/trucks 200 6580 588
22:36:23 GET  /sitemap.xml 200 2121 297
22:36:33 GET  /api/v2/payments/30415/receipt 200 16588 606
22:36:37 GET  /register 200 15838 783
22:36:45 GET  /api/v2/payments 200 16208 640
22:36:46 GET  /appointments/new 200 3864 622
22:36:50 POST /account/profile 403 4183 397
22:36:51 GET  /api/v2/appointments 200 13212 132
22:36:53 GET  /schedule 200 12452 726
22:36:55 GET  / 200 19294 709
22:36:57 GET  /help 200 13642 173
22:37:06 GET  /contact 200 12930 89
22:37:07 POST /appointments/new 403 3293 684
22:37:09 POST /account/statement 200 14441 288
22:37:09 GET  /contact 200 7210 665
22:37:19 GET  /fees 200 12049 598
22:37:32 GET  /api/v2/account/statement 200 7505 275
22:37:33 GET  /register 200 20835 495
22:37:37 POST /account/statement 403 14737 402
22:37:42 GET  /account/statement 200 5920 172
22:37:43 GET  /sitemap.xml 200 19035 231
22:37:50 GET  /register 200 4142 687
22:37:50 GET  /availability 200 9192 71
22:37:52 GET  /logout 302 0 44
22:37:53 GET  /appointments/history 302 0 43
22:38:04 GET  /api/v2/slots?date=2026-04-21 200 8675 548
22:38:09 GET  /privacy 200 14626 531
22:38:13 GET  /api/v2/appointments 302 0 45
22:38:17 GET  /robots.txt 200 9477 514
22:38:19 POST /api/v2/holds 302 0 49
22:38:22 GET  /account 302 0 55
22:38:24 GET  /api/v2/me 302 0 32
22:38:29 GET  /assets/site.91ab.css 200 17756 738
22:38:30 GET  /schedule 200 10430 338
22:38:44 GET  /api/v2/payments/30467/receipt 302 0 51
22:38:49 GET  /appointments/new 302 0 29
22:38:50 GET  /account/statement 302 0 36
22:38:56 GET  /schedule?week=17 200 21840 340
22:39:18 GET  /account/profile 302 0 29
22:39:23 POST /account/trucks 302 0 61
22:39:28 GET  /robots.txt 200 13637 886
22:39:34 GET  / 200 7905 384
22:39:41 GET  /account/statement 302 0 38
22:39:42 GET  /forgot-password 200 13759 725
22:39:48 GET  /account/payments 302 0 55
22:39:56 GET  /api/v2/appointments 302 0 41
22:39:58 GET  /assets/app.7c1e.js 200 16314 767
22:40:00 GET  /api/v2/holds 302 0 67
22:40:13 GET  /help/first-visit 200 18753 45
22:40:15 GET  /fees 200 12988 750
22:40:19 GET  /api/v2/appointments/30441 302 0 49
22:40:33 POST /account/statement 302 0 47
22:40:37 GET  / 200 16189 343
22:40:41 GET  /api/v2/holds 302 0 45
22:40:49 GET  /api/v2/slots?date=2026-04-23 200 23061 846
22:40:55 GET  / 200 4303 533
22:40:56 GET  /sitemap.xml 200 15143 346
22:40:57 GET  /help/first-visit 200 7517 312
22:41:01 GET  /assets/app.7c1e.js 200 17087 866
22:41:07 GET  /api/v2/payments/30466/receipt 302 0 70
22:41:09 GET  /privacy 200 4537 657
22:41:10 GET  /login 200 3752 329
22:41:10 GET  /account 302 0 45
22:41:20 GET  /api/v2/account/statement 302 0 63
22:41:23 POST /api/v2/account/trucks 302 0 68
22:41:23 GET  /assets/app.7c1e.js 200 6871 861
22:41:24 GET  /account 302 0 28
22:41:33 POST /api/v2/account/statement 302 0 50
22:41:34 GET  /account/profile 302 0 66
22:41:37 GET  /api/v2/account/statement 302 0 39
22:41:40 GET  /help/first-visit 200 8596 655
22:41:42 GET  /help/first-visit 200 16707 93
22:41:49 GET  / 200 11786 241
22:41:50 POST /account/payments 302 0 57
22:41:53 GET  /robots.txt 200 8017 634
22:41:55 GET  /fees 200 9609 241
22:41:55 GET  /schedule?week=17 200 10546 98
22:41:57 GET  /api/v2/account/trucks 302 0 47
22:41:58 GET  /account/statement 302 0 66
22:42:00 GET  /assets/site.91ab.css 200 6126 682
22:42:02 GET  /schedule 200 10040 592
22:42:03 GET  /register 200 5377 801
22:42:08 GET  /account/trucks 302 0 49
22:42:10 POST /appointments/new 302 0 68
22:42:15 GET  / 200 8647 730
22:42:21 GET  /fees 200 9606 251
22:42:30 POST /api/v2/payments/30433/receipt 302 0 41
22:42:42 GET  / 200 5428 336
22:42:45 GET  /api/v2/account/trucks 302 0 28
22:42:45 GET  /account/payments 302 0 37
22:42:49 GET  /api/v2/me 302 0 40
22:42:59 GET  /robots.txt 200 4171 495
22:43:10 GET  /api/v2/payments/30411/receipt 302 0 50
22:43:11 GET  /api/v2/payments/30452/receipt 302 0 28
22:43:14 GET  /forgot-password 200 23759 694
22:43:27 GET  /privacy 200 17075 595
22:43:32 GET  /help 200 6091 125
22:43:34 POST /account 302 0 35
22:43:45 GET  /help 200 23140 116
22:43:54 GET  /availability 200 8076 305
22:43:56 GET  /contact 200 18036 669
22:44:01 POST /api/v2/account/trucks 302 0 36
22:44:05 POST /account/profile 302 0 62
22:44:09 GET  /schedule 200 19459 656
22:44:12 GET  /api/v2/appointments/30414 302 0 34
22:44:13 POST /appointments/history 302 0 56
22:44:15 POST /api/v2/payments 302 0 30
22:44:17 GET  /fees 200 16269 778
22:44:18 POST /appointments/new 302 0 39
22:44:21 GET  /account/profile 302 0 67
22:44:36 GET  /api/v2/appointments/30458 302 0 50
22:44:39 GET  /forgot-password 200 4756 170
22:44:40 GET  /api/v2/holds 302 0 70
22:44:44 POST /account/statement 302 0 54
22:44:47 GET  /privacy 200 4484 896
22:44:49 GET  /contact 200 8460 899
22:44:50 GET  /availability 200 21692 359
22:45:00 GET  /api/v2/payments 302 0 52
22:45:04 GET  /privacy 200 11081 387
22:45:05 GET  /api/v2/slots?date=2026-04-21 200 23644 300
22:45:07 GET  /api/v2/payments/30436/receipt 302 0 44
22:45:09 GET  /appointments 302 0 40
22:45:09 POST /account/trucks 302 0 32
22:45:13 GET  /appointments 302 0 32
22:45:17 GET  /account/trucks 302 0 64
22:45:17 GET  /api/v2/payments 302 0 39
22:45:29 GET  /appointments/history 302 0 41
22:45:30 GET  /api/v2/me 302 0 66
22:45:38 GET  /api/v2/appointments 302 0 45
22:45:39 GET  /appointments/history 302 0 40
22:45:40 POST /account/payments 302 0 53
22:45:44 GET  /availability 200 11451 120
22:45:46 GET  /account/payments 302 0 44
22:45:51 GET  /robots.txt 200 23356 255
22:45:53 GET  /help/first-visit 200 4181 490
22:45:54 GET  /api/v2/appointments/30413 302 0 61
22:45:56 GET  /account/users 302 0 49
22:45:58 POST /account/trucks 302 0 58
22:45:59 POST /api/v2/appointments/30456 302 0 63
22:46:04 GET  /schedule 200 3893 846
22:46:07 GET  /assets/app.7c1e.js 200 18009 58
22:46:09 GET  /api/v2/me 302 0 31
22:46:10 GET  /appointments/new 302 0 47
22:46:16 GET  /fees 200 17039 275
22:46:17 GET  /account/payments 302 0 53
22:46:20 GET  /assets/app.7c1e.js 200 21118 461
22:46:20 GET  /fees 200 11419 536
22:46:25 GET  /api/v2/account/statement 302 0 39
22:46:28 POST /appointments/history 302 0 69
22:46:28 GET  /account 302 0 42
22:46:33 GET  /schedule?week=17 200 7839 788
22:46:34 GET  /sitemap.xml 200 23161 469
22:46:35 GET  /api/v2/holds 302 0 40
22:46:49 GET  /schedule?week=17 200 13422 496
22:46:51 GET  /api/v2/appointments/30460 302 0 51
22:46:52 GET  /sitemap.xml 200 9338 660
22:46:56 GET  /robots.txt 200 4946 266
22:46:57 GET  /robots.txt 200 13494 861
22:46:58 GET  /api/v2/holds 302 0 29
22:46:59 GET  /assets/site.91ab.css 200 13502 441
22:47:00 GET  /fees 200 18905 750
22:47:03 GET  /account/statement 302 0 60
22:47:07 GET  /api/v2/payments 302 0 57
22:47:11 GET  /schedule 200 20410 166
22:47:15 GET  /schedule?week=17 200 10522 789
22:47:17 GET  /api/v2/holds 302 0 66
22:47:20 GET  /robots.txt 200 7210 660
22:47:22 GET  /appointments/history 302 0 65
22:47:26 POST /account/payments 302 0 49
22:47:28 GET  /appointments 302 0 53
22:47:44 POST /account/statement 302 0 55
22:47:48 GET  /contact 200 9707 242
22:48:03 GET  /help 200 7630 701
22:48:11 GET  /api/v2/slots?date=2026-04-23 200 7543 785
22:48:11 GET  /api/v2/appointments 302 0 35
22:48:12 GET  /assets/site.91ab.css 200 8923 109
22:48:19 GET  /appointments/history 302 0 29
22:48:21 GET  /assets/site.91ab.css 200 13717 48
22:48:24 GET  /api/v2/payments/30420/receipt 302 0 64
22:48:28 GET  /api/v2/payments/30456/receipt 302 0 35
22:48:29 GET  /account/statement 302 0 35
22:48:42 GET  /appointments/history 302 0 48
22:48:51 GET  /api/v2/appointments 302 0 50
22:48:52 GET  /account 302 0 42
22:49:09 GET  /account/profile 302 0 47
22:49:11 GET  /contact 200 3914 105
22:49:14 GET  /account/profile 302 0 46
22:49:32 GET  /help 200 10542 233
22:49:34 POST /api/v2/payments 302 0 29
22:49:40 GET  /privacy 200 14892 543
22:49:43 GET  /robots.txt 200 13205 395
22:49:45 GET  /api/v2/me 302 0 55
22:49:59 GET  /privacy 200 9713 713
22:50:02 GET  /api/v2/slots?date=2026-04-23 200 20203 753
22:50:09 GET  / 200 21846 867
22:50:10 GET  /assets/site.91ab.css 200 23408 527
22:50:12 GET  /api/v2/holds?q=%27%20OR%20%271%27%3D%271 302 0 34
22:50:13 GET  /appointments?id=1%20AND%20SLEEP(5) 302 0 44
22:50:23 GET  /api/v2/slots?date=2026-04-23 200 23052 169
22:50:31 GET  /appointments/new 302 0 35
22:50:32 POST /appointments 302 0 61
22:50:33 GET  /?next=//example.org 200 9836 466
22:50:35 GET  /api/v2/account/trucks?id=1%20AND%20SLEEP(5) 302 0 44
22:50:37 GET  /api/v2/slots?date=2026-04-23 200 10611 197
22:50:38 GET  /account/trucks?file=../../etc/passwd 302 0 54
22:50:43 GET  /api/v2/payments/30416/receipt?q=%27%20OR%20%271%27%3D%271 302 0 39

… (the rest is in the original file)
```
