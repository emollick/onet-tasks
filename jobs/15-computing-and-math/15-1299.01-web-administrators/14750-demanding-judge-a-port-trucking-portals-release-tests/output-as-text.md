# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HarborSlot\_7.0\_UAT\_Results\_Workbook.xlsx

[Open the file](output/HarborSlot_7.0_UAT_Results_Workbook.xlsx) · Excel workbook, 973 KB

**Sheet: Verdicts**

| HarborSlot 7.0.0-rc4: verdict on all 20 checks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| UAT evidence of Tuesday 14 April 2026, judged against test plan DS-TP-0171 v1.3. G = gate check: must be a Pass before cutover and cannot be waived. |   |   |   |   |   |   |   |   |   |
|   |   | Count | All 20 | Gate checks (14) | Same as the contractor's sheet |   |   |   |   |
|   |   | Pass | 7 | 3 | 7 of 20 |   |   |   |   |
|   |   | Fail | 10 | 9 |   |   |   |   |   |
|   |   | Not proven | 3 | 2 |   |   |   |   |   |
|   |   | Total | 20 | 14 |   |   |   |   |   |
| Check | Gate | Requirement | Our verdict | What we measured | Where it came from | What it means | Randy: result | Randy: measured | Run again in pack |
| INT-01 | G | Each confirmed appointment is in TOS as one active visit, and only one | Fail | 14 missing from TOS, 11 in TOS twice, of 1,910 confirmed | Portal and TOS exports matched by appointment number; trace log | Totals agree only because the missing ones are offset by extra copies and uncancelled visits. Lists 1 and 2. | Pass | Portal confirmed 1,910. TOS active 1,910. | R, L |
| INT-02 | G | Container, carrier, move, plate, slot date and time match | Fail | 60 of 1,944 have the wrong date in TOS, one day late | Portal and TOS exports, every record compared | Every slot at 20:00 or later is wrong, no earlier one is. A truck would be expected on the wrong day. List 3. | Pass | 25 rows compared by eye | F, L |
| INT-03 | G | 95% posted in TOS within 60 s | Fail | 70.2% within 60 s; 95th percentile 75 s | Exports, load run bookings; heartbeats in trace log | The TOS clock runs 19 s slow. The contractor's 56 s is short by that much. | Pass | 95th percentile 56 s | R, L |
| INT-04 |   | Cancellation reaches TOS within 5 minutes, link up | Pass | 40 of 40 reached TOS; slowest 73 s | Exports, pack F; heartbeats in trace log | Corrected for the TOS clock. | Pass | 40 of 40 cancelled, slowest about a minute | F |
| INT-05 | G | Portal and TOS agree within 15 minutes of the link returning | Fail | 3 cancelled appointments still active in TOS | Exports, pack D; trace log 20:05 | The queue did empty in 16 s, but three cancellations went ahead of their bookings, were refused and were never sent again. List 4. | Pass | Queue empty 16 s after link came back | D |
| INT-06 | G | Fewer than 0.5% of card payments fail, at 95% confidence | Not proven | 0 of 120 failed; true rate could be up to 2.5% | Contractor's Payments tab | No fault found. The sample is too small: the limit needs 598 payments with no failure. | Pass | 120 paid, 120 receipts, 120 holds released. 0% failed | P, 600 payments |
| PERF-01 | G | Design peak reached and held, each transaction type | Fail | Bookings 1,637 made, 1,674 tried, of 1,800 (91%) | Load run file, 21:10 to 21:55 | Login 102%, search 118%. Statement 102%, but nearly all from stored copies. The 111% total hides the shortfall. | Pass | 11,726 requests in steady period against 10,575 | R, L |
| PERF-02 |   | Availability search, 95th percentile 1.0 s or less | Pass | 0.60 s | Load run file, steady period | Traffic was above design peak. | Pass | 0.60 s | L |
| PERF-03 | G | Submit booking, 95th percentile 3.0 s or less | Fail | About 108 s at design arrivals (2.65 s as logged) | Load run file; portal export | Bookings stopped for 4 minutes from 21:31. The test tool stopped sending while it waited, so only 24 slow ones were logged where about 161 customers would have been caught. List 5. | Pass | 2.61 s | R, L |
| PERF-04 |   | Account statement, 95th percentile 2.0 s or less | Fail | All 9 statements really built took 4.9 to 7.4 s | Load run file; capture C-10 | The contractor's 0.07 s is the speed of a stored copy, usually another account's. Judged on the few the servers built. List 7. | Pass | 0.07 s | L |
| PERF-05 |   | Login, 95th percentile 2.5 s or less | Pass | 1.89 s | Load run file, steady period | Traffic was above design peak. | Pass | 1.90 s | L |
| PERF-06 | G | Fewer than 0.5% of requests fail, each transaction type, at 95% confidence | Fail | Bookings: 37 of 1,674 failed (2.2%) | Load run file by reply size; capture C-19 | A waiting page came back marked as success, so the tool counted it as good. Portal bookings (1,860) match requests less these 37. List 6. | Pass | 0.00% errors | R, L |
| PERF-07 |   | Six-hour soak, no upward trend | Not proven | Not run | UAT calendar | No six-hour slot on the 14th. | Not run | No 6 h slot on the 14th | R, S |
| SEC-01 | G | Public names accept TLS 1.2 or later only | Pass | TLS 1.2 and 1.3 only, both public names | TLS scan, first two targets | The third target in the scan offers TLS 1.0 and 1.1, but it is internal and outside this check. | Pass | TLS 1.2 and 1.3 only | H |
| SEC-02 | G | HSTS, enforced Content-Security-Policy and nosniff on all page and API responses | Fail | Server 2: 0 of 2 responses correct. Server 1: all correct | Captures C-08 and C-16; C-01 to C-06 | Server hs-app-02 sends no HSTS and only reports on the policy. The six pages checked had all come from hs-app-01. | Pass | All headers present on 6 pages | H |
| SEC-03 | G | Login sessions meet OWASP ASVS 4.0.3 V3 level 1 | Pass | New session at sign-in, cookie flags set, refused (401) after sign-out | Captures C-07, C-08, C-14, C-16; release note 5 | The statement still opening after sign-out (C-15) is the stored copy, counted under SEC-04. Time limits read from the release notes, not tested. | Pass | New session at login, flags set | H |
| SEC-04 | G | A company sees only its own appointments, statements and payments | Fail | Port Bay was shown Canton Drayage's statement | Captures C-10 and C-11; load run file | The edge stores a statement for 300 s without noting whose it is. In the load run 977 of 1,040 requests got another account's copy. Appointments are refused correctly. Payments were not tested. List 7. | Pass | Other company's appointment refused both ways (403). Statement opens for both accounts | T |
| SEC-05 | G | Signed-in scan shows no open High findings | Not proven | Signed in for under 8 of 144 minutes | Web scan log, 22:37:52 | The scan opened the sign-out link. All 1,113 later requests to signed-in pages were turned away. The 0 High result covers public pages only. | Pass | 0 High, 1 Medium, 3 Low | V, R |
| SEC-06 | G | Application servers answer only to the edge; nothing from the internet | Pass | No name outside, no answer in 20 s | Capture C-18 | They do answer inside our own network, for the yard handhelds, as release note 6 says. | Pass | No answer from outside | H |
| SEC-07 |   | Login locks for 15 minutes after 10 wrong passwords | Pass | Locked at attempt 11; open again about 15.5 minutes later | Capture C-17 | Not tried between those two times. | Pass | Locked on attempt 11 | H |

**Sheet: Read me**

| How to use this workbook |   |
|---|---|
| What this is | Our own verdict on each of the 20 checks, worked from the raw files of 14 April. The contractor's sheet is shown beside it and was used only for the payment records and run settings. |
| Verdicts | Start here. One row per check. |
| Working sheets | The arithmetic. Formulas read the Data sheets and feed the Verdicts sheet. |
| Lists 1 to 4 | Individual records that are wrong between the portal and TOS, with appointment, visit and bridge sequence numbers. For Piotr and Abebe. |
| Lists 5 to 7 | Individual requests from the load run: stalled bookings, waiting pages, statements. |
| Data sheets | All 1,958 appointments beside TOS, all 13,144 load requests, all 45 heartbeats. |
| Times | Everything is shown in Eastern time. Portal and bridge files are UTC; four hours were taken off. TOS stamps its own clock, which ran 19.3 s slow all evening. |
| Steady period | 21:10:00 to 21:55:00 ET, requests counted by start time. |
| Percentiles | Excel PERCENTILE (straight line between neighbors). |
| Confidence | One-sided 95%, exact binomial (Clopper-Pearson). |
| Judgment: PERF-04 | Marked Fail, not Not proven. Nine statements in the steady period were really built and all nine took more than twice the limit, so the limit cannot be met as it stands. |
| Judgment: SEC-03 | Marked Pass although a statement opened after sign-out. The session itself was dead (401). The page came from the edge, which is the SEC-04 fault. |
| Judgment: SEC-06 | Marked Pass although the servers answer inside our network. The plan defines the check as a call from the internet. |
| Passes may lapse | Evidence belongs to rc4 and edge configuration 31. Any pass the fixes could touch has to be shown again. The last column on Verdicts says in which pack. |
| What we did not have | The saved statement pages from captures C-10 and C-11 (a\_stmt.json, b\_stmt.json). The match rests on their identical fingerprint and size. Error code E17 is not explained in any file: Abebe to say what it means. |

**Sheet: Working integration**

| Working: integration checks |   |   |
|---|---|---|
| Formulas read the Data sheets. Blue-tinted cells are the figures quoted on the Verdicts sheet. |   |   |
| Clock difference between the bridge and TOS |   |   |
| Heartbeats in the trace log | 45 | Sent every five minutes and answered at once, so they show the gap between the two clocks. |
| TOS clock runs slow by (seconds) | 19.2867 | Added to every TOS time below. Network delay of up to 0.4 s is left out, which favors a pass. |
| Smallest and largest gap seen (seconds) | 19.1 to 19.4 | Steady all evening, so one correction fits every record. |
| INT-01: one active visit for every confirmed appointment |   |   |
| Confirmed in the portal | 1910 |   |
| Active visits in TOS | 1910 | The two totals agree. The rows below show why that proves nothing. |
| Confirmed with exactly one active visit | 1885 |   |
| Confirmed with no visit at all | 14 | List 1. TOS answered each with error E17. The bridge did not send them again. |
| Confirmed with two active visits | 11 | List 2. TOS posted the booking but the bridge logged no answer within 90 s. It sent the booking again and TOS posted it again. |
| Cancelled in the portal but still active in TOS | 3 | List 4. Counted under INT-05. |
| Check: one each + 2 x doubles + not cancelled = TOS active | Agrees | 14 missing are offset by 11 extra copies and 3 not cancelled. |
| INT-02: appointment details |   |   |
| Appointments found in both systems and compared | 1944 | All of them, not a sample. The 14 missing have nothing to compare. Double visits carry the same details as each other. |
| Container, carrier code, move and plate all match | 1944 |   |
| Slot time matches (portal UTC turned into local time) | 1944 |   |
| Slot date wrong in TOS | 60 | List 3. All are one day late. |
| Compared appointments with a slot at 20:00 local or later | 60 | Same number: every evening slot is wrong and no earlier slot is. 20:00 local is midnight UTC, so TOS is holding the UTC date beside the local time. |
| INT-03: posting time, load run bookings |   |   |
| Load run bookings confirmed | 1860 |   |
| Posted within 60 s, corrected for the clock | 1305 |   |
| Share posted within 60 s | 0.7016 | Limit: 95%. The 14 never posted count as late. |
| 95th percentile, corrected (seconds) | 75.3154 | Bookings that were posted. Limit: 60 s. |
| 95th percentile with the two clocks mixed (seconds) | 56.0287 | The contractor's figure. It makes some records look posted before they were confirmed (next row), which cannot happen. |
| Records that seem to post before they were confirmed | 94 | Uncorrected times only. None after correction. |
| Shortest and longest corrected time (seconds) | 12 to 83 | TOS collects once a minute, so up to 60 s can pass before it even picks a booking up. |
| INT-04: cancellations with the link up |   |   |
| Pack F cancellations that reached TOS | 40 |   |
| Slowest, corrected (seconds) | 73.2997 | Limit: 300 s. Pack F rows only. |
| INT-05: agreement after the 10-minute break |   |   |
| Link down and up (ET) | 19:55:01 to 20:05:02 | Trace log, LINK DOWN and LINK UP. |
| Deadline for agreement (ET) | 20:20:02 | 15 minutes after the link returned. |
| Pack D appointments | 38 |   |
| Still disagreeing | 3 | The TOS export was taken at 20:15. The trace shows no further message for these three before the 20:20 deadline or after it. |

**Sheet: Working performance**

| Working: performance checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Judged over the 45-minute steady period, 21:10 to 21:55 ET, by request start time. |   |   |   |   |   |   |
| Transaction | Design, 45 min | Requests started | Share of design | Waiting pages returned | Really served | Note |
| Login | 1125 | 1149 | 1.0213 | 0 | 1149 |   |
| Availability search | 6750 | 7983 | 1.1827 | 0 | 7983 |   |
| Submit booking | 1800 | 1674 | 0.93 | 37 | 1637 | Short even before the waiting pages are taken off. Fails PERF-01. |
| Account statement | 900 | 920 | 1.0222 | 0 | 920 | Count is met, but only 9 of these reached the application servers. The rest were stored copies. See List 7. |
| Total | 10575 | 11726 | 1.1088 | 37 | 11689 | 111% overall hides the booking shortfall. The plan asks for each type. |
| Bookings really made, share of design | 0.9094 |   |   |   |   | 1,637 bookings against 1,800. |
| 95th percentile response time | Limit (s) | Measured (s) | Slowest (s) | Over the limit |   | Note |
| Login | 2.5 | 1.8862 | 3.269 | 9 |   | PERF-05. Meets the limit. |
| Availability search | 1 | 0.5999 | 1.689 | 29 |   | PERF-02. Meets the limit. |
| Submit booking | 3 | 2.6517 | 243.546 | 48 |   | PERF-03. Not what customers would see: see the stall working below. |
| Account statement | 2 | 0.069 | 7.384 | 9 |   | PERF-04. This is the speed of the stored copy, not of the statement. See below. |
| PERF-03: the booking stall |   |   |   |   |   |   |
| Last booking confirmed before the stall (ET) | 21:31:18 |   |   |   |   | Portal appointments. HS7-031591. |
| Next booking confirmed (ET) | 21:35:20 |   |   |   |   | HS7-031592. Nothing was confirmed in between. |
| Bookings caught waiting (one per booking user) | 24 |   |   |   |   | List 5. All 24 simulated booking users were stuck, so the tool sent no more. Real truckers would have kept arriving. |
| Stall begins (s after 21:00) | 1879 |   |   |   |   | Start of the first booking caught. |
| Stall ends (s after 21:00) | 2120.4 |   |   |   |   | First stalled booking answered. |
| Seconds between arrivals at design peak | 1.5 |   |   |   |   | Plan section 5: 2,400 an hour, spread evenly. |
| Customers who would have arrived in the stall | 161 |   |   |   |   |   |
| Share of the 1,800 arrivals | 0.0894 |   |   |   |   | More than 5%, so the 95th percentile must fall inside the stall. |
| Slowest 5% of 1,800 arrivals | 90 |   |   |   |   |   |
| 95th percentile wait (seconds) | 108.056 |   |   |   |   | Waits inside the stall run evenly from 241 s down to 0. 1.6 s is a normal booking. Limit 3.0 s. An estimate, good to about 5 s: it leaves out the few normal bookings over 3 s. |
| PERF-04: statements the servers really built |   |   |   |   |   |   |
| Statement requests in the steady period | 920 |   |   |   |   |   |
| Built by the application servers | 9 |   |   |   |   | One about every five minutes, when the stored copy ran out. |
| Fastest of those (s) | 4.902 |   |   |   |   |   |
| Slowest of those (s) | 7.384 |   |   |   |   | Every one is over the 2.0 s limit. HSTEST-A's statement took 5.9 s in capture C-10. |
| PERF-06: failed requests | Requests | Failed | Observed rate | Highest rate at 95% confidence | Under 0.5%? | Note |
| Login | 1149 | 0 | 0 | 0.0026 | Yes |   |
| Availability search | 7983 | 0 | 0 | 0.0004 | Yes |   |
| Submit booking | 1674 | 37 | 0.0221 | 0.029 | No | A waiting page came back in place of a booking, marked 200 (success). 4,804 bytes, the same as capture C-19. List 6. |
| Account statement | 920 | 0 | 0 | 0.0033 | Yes | No error pages. But most of these users got another account's statement: see List 7. |

**Sheet: Working security**

| Working: security checks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per captured response or scan stage. |   |   |   |   |   |   |   |   |
| Capture | Time (ET) | What | Status | Answered by | Security policy (CSP) | HSTS | nosniff | Reading |
| C-01 | 18:16:11 | front page | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-02 | 18:16:48 | login page | 200 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-03 | 18:17:20 | vessel schedule | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-04 | 18:18:02 | slots, API | 200 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-05 | 18:18:37 | fees | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-06 | 18:19:05 | availability | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-07 | 18:24:15 | login page, new browser | 200 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-08 | 18:24:52 | sign in as HSTEST-A | 302 | hs-app-02 | Report-only | Missing | Yes | Server 2. No HSTS, and the policy only reports. Fails SEC-02. Session number changes at sign-in, as it should. |
| C-09 | 18:25:20 | account page, HSTEST-A | 200 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Headers correct. |
| C-10 | 18:31:07 | statement, HSTEST-A | 200 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | HSTEST-A statement built by the server in 5.9 s, then stored at the edge for 300 s. |
| C-11 | 18:32:50 | statement, HSTEST-B (own session, signed in 18:30) | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | HSTEST-B, signed in as itself, gets the stored HSTEST-A statement: same fingerprint (etag) and same 24,364 bytes, 97 s old. Fails SEC-04. |
| C-12 | 18:33:16 | HSTEST-A asks for an HSTEST-B appointment | 403 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Refused correctly. |
| C-13 | 18:33:41 | HSTEST-B asks for an HSTEST-A appointment | 403 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Refused correctly. |
| C-14 | 18:34:10 | sign out, HSTEST-A | 302 | hs-app-01 | Enforced, with frame-ancestors | Yes | Yes | Sign-out clears the cookie. |
| C-15 | 18:34:31 | old HSTEST-A cookie after sign out, statement | 200 | hs-app-01 (stored copy) | Enforced, with frame-ancestors | Yes | Yes | Stored copy served after sign-out. Same fault as C-11. No session was used: see C-16. |
| C-16 | 18:34:58 | old HSTEST-A cookie after sign out, who am I | 401 | hs-app-02 | Report-only | Missing | Yes | Server 2. No HSTS, and the policy only reports. Fails SEC-02. Session is dead after sign-out, as it should be. |
| C-17 | 18:38:30 | wrong password for HSTEST-B, 11 in a row | n/a | n/a | n/a | n/a | n/a | Attempts 1 to 10 refused, 11 locked. Right password also refused straight after, accepted at 18:54:10, about 15.5 minutes on. SEC-07 pass. |
| C-18 | 18:42:06 | application servers direct, from outside | n/a | n/a | n/a | n/a | n/a | Name does not resolve and the outside address does not answer. SEC-06 pass. |
| C-19 | 21:37:04 | booking as HSTEST-B, looked in during run 3 (signed in again 21:33) | 200 | edge | Enforced, with frame-ancestors | Yes | Yes | Waiting page in place of a booking, marked 200. Evidence for PERF-06. |
| SEC-02 by server |   |   |   |   |   |   |   |   |
| Server |   | Responses seen | Correct |   |   |   |   |   |
| hs-app-01 |   | 14 | 14 |   |   |   |   |   |
| hs-app-02 |   | 2 | 0 |   |   |   |   |   |
| SEC-05: was the scan signed in? |   |   |   |   |   |   |   |   |
| Stage |   | Requests to signed-in pages | Let in (200) | Sent to sign in (302) | Other refusals (400, 403) |   |   |   |
| 22:30:02 to 22:37:51 |   | 50 | 42 | 0 | 8 |   |   |   |
| 22:37:52 |   | Scan opens /logout and signs itself out |   |   |   |   |   |   |
| 22:37:53 to 00:54:40 |   | 1113 | 0 | 1113 | 0 |   |   |   |
| Source: webscan log. Signed-in pages are those under /account, /appointments and the API paths account, payments, appointments, me and holds. The scan was signed in for under 8 of its 144 minutes. |   |   |   |   |   |   |   |   |
| SEC-03: OWASP ASVS 4.0.3 chapter V3, level 1 |   |   |   |   |   |   |   |   |
| 3.1.1 |   | No session number in web addresses |   |   | None in the 1,959 scan addresses or the captures |   |   | Pass |
| 3.2.1 |   | New session number at sign-in |   |   | C-07 to C-08: changes |   |   | Pass |
| 3.2.2 |   | At least 64 bits of randomness |   |   | 32 hex characters seen; 128 bits from the system random source per release note 5 |   |   | Pass |
| 3.2.3 |   | Kept in a secured cookie |   |   | C-08 |   |   | Pass |
| 3.3.1 |   | Sign-out ends the session |   |   | C-16: refused with 401 after sign-out. The statement in C-15 came from the edge copy, not the session: SEC-04 |   |   | Pass |
| 3.3.2 |   | Sign in again at least every 30 days |   |   | 12-hour absolute limit per release note 5. Read, not tested |   |   | Pass on paper |
| 3.4.1 to 3.4.5 |   | Cookie marked Secure, HttpOnly, SameSite, \_\_Host- prefix, path / |   |   | C-07, C-08: all present |   |   | Pass |
| 3.7.1 |   | Full session needed for sensitive actions |   |   | C-16 for the profile call. Payments and account changes not tried after sign-out: add to the next pack H |   |   | Pass, to widen |

**Sheet: Working payments, UAT, cost**

| Working: payment sample size, UAT minutes and cost of waiting |   |   |   |
|---|---|---|---|
| Cells in blue type are inputs taken from the folder. Change them and the results follow. |   |   |   |
| INT-06: how many payments prove "fewer than 0.5% fail"? |   |   |   |
| Payments made on 14 April | 120 |   | Contractor's Payments tab. 120 receipts, 120 holds released. |
| Payments that failed | 0 |   |   |
| Highest failure rate those results still allow, 95% confidence | 0.0247 |   | Limit 0.5%. Zero failures in 120 still fits a true rate of about 1 in 40. |
| Payments needed with no failures | 598 |   |   |
| Payments needed if one fails | 947 |   | Smallest sample with one failure that stays under 0.5%. Tested in the next row. |
| Check of that figure: rate allowed at 947 and at 946 | 0.4999% and 0.5005% |   |   |
| Payments planned | 600 |   |   |
| Processor sandbox limit, payments a minute | 4 |   | Plan section 6. |
| Set-up, minutes | 10 |   | Plan section 6. |
| Time in UAT, minutes | 160 |   |   |
| Can everything be proved on Wednesday 22 April? |   |   |   |
| Minutes before TOS goes down (18:00 to 22:00) | 240 |   | UAT calendar. |
| Refresh before the load run (R) | 30 |   | Plan section 6. Needs TOS. |
| Load run (L) | 75 |   | Plan section 6. Needs TOS. |
| Link drill (D) | 45 |   | Plan section 6. Needs TOS. |
| Payments (P), full sample | 160 |   | Cannot share with L or D. |
| Total that needs TOS | 310 |   | Pack F can run beside payments, so it adds nothing. |
| Short by, minutes | 70 |   | Even with every fix perfect, 26 April cannot be reached. |
| Short by if the refresh were skipped | 40 |   | Still over. |
| Cost of waiting: card payments with no way through the portal |   |   |   |
| Card payments on a weekday | 310 |   | Monique's email, 15 April. |
| Card payments on a Saturday | 95 |   | Same. Sundays are next to nothing and are counted as zero. |
| Average payment, USD | 142 |   | Same. |
| Window payments a day before the portal took cards | 120 |   | Same. Both terminals together. What they handled, not a tested limit. |
| Cards off from 23:59 on Thursday 30 April | Cutover 3 May | Cutover 10 May |   |
| Weekdays without cards | 1 | 6 | Fri 1 May; then Mon 4 to Fri 8 May. |
| Saturdays without cards | 1 | 2 | Sat 2 May; then Sat 9 May. |
| Card payments displaced | 405 | 2050 |   |
| Value, USD | 57510 | 291100 | Moved to ACH or the cashier windows, or delayed. Not lost. |
| Friday 1 May: payments above the old window load | 190 |   | If none of them move to ACH. |

**Sheet: List 1 Missing in TOS**

| INT-01: confirmed in the portal, no visit in TOS |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 appointments. The customer saw a confirmation each time. Times are ET, bridge clock. |   |   |   |   |   |   |   |   |   |   |   |
| Appointment | Account | Carrier | Container | Move | Plate | Slot start | Confirmed | Sent to TOS | Bridge seq | TOS answered | TOS error |
| HS7-030588 | LB-12 | LCPT | MEDU9816298 | IMP-PU | 6BJ9883 | 2026-04-23 09:00 | 2026-04-14 21:05 | 2026-04-14 21:05 | 418461 | 2026-04-14 21:06 | E17 |
| HS7-030694 | LB-03 | SPWT | MEDU5382608 | IMP-PU | 1DA5592 | 2026-04-20 10:00 | 2026-04-14 21:09 | 2026-04-14 21:09 | 418567 | 2026-04-14 21:09 | E17 |
| HS7-030806 | LB-11 | CRTS | OOLU9973305 | MT-PU | 4CO1928 | 2026-04-23 10:00 | 2026-04-14 21:11 | 2026-04-14 21:11 | 418680 | 2026-04-14 21:12 | E17 |
| HS7-030895 | LB-02 | HVLX | TCNU3475330 | IMP-PU | 9FB4424 | 2026-04-24 11:00 | 2026-04-14 21:14 | 2026-04-14 21:14 | 418769 | 2026-04-14 21:14 | E17 |
| HS7-031151 | LB-03 | SPWT | TRHU4439285 | EXP-DO | 1AR3587 | 2026-04-21 15:00 | 2026-04-14 21:20 | 2026-04-14 21:20 | 419027 | 2026-04-14 21:21 | E17 |
| HS7-031188 | LB-18 | HVLX | MEDU9170762 | EXP-DO | 3AE3071 | 2026-04-23 15:00 | 2026-04-14 21:21 | 2026-04-14 21:21 | 419064 | 2026-04-14 21:22 | E17 |
| HS7-031564 | LB-12 | LCPT | CAIU9759480 | EXP-DO | 1EB3360 | 2026-04-22 08:00 | 2026-04-14 21:30 | 2026-04-14 21:30 | 419442 | 2026-04-14 21:31 | E17 |
| HS7-031599 | LB-16 | SPWT | TCNU7989825 | IMP-PU | 9CK5881 | 2026-04-21 12:00 | 2026-04-14 21:35 | 2026-04-14 21:35 | 419480 | 2026-04-14 21:36 | E17 |
| HS7-031824 | LB-18 | HVLX | TRHU4929024 | MT-RET | 5DI5810 | 2026-04-21 05:00 | 2026-04-14 21:41 | 2026-04-14 21:41 | 419704 | 2026-04-14 21:42 | E17 |
| HS7-031860 | LB-20 | SPWT | OOLU6427321 | IMP-PU | 1BE2829 | 2026-04-22 16:00 | 2026-04-14 21:42 | 2026-04-14 21:42 | 419740 | 2026-04-14 21:43 | E17 |
| HS7-032079 | LB-07 | OFTX | MEDU1313785 | MT-RET | 3FD8912 | 2026-04-22 07:00 | 2026-04-14 21:47 | 2026-04-14 21:47 | 419960 | 2026-04-14 21:48 | E17 |
| HS7-032249 | LB-10 | CNTD | TGHU6979383 | EXP-DO | 2BH7794 | 2026-04-21 06:00 | 2026-04-14 21:52 | 2026-04-14 21:52 | 420131 | 2026-04-14 21:52 | E17 |
| HS7-032321 | LB-10 | CNTD | TCNU6583678 | EXP-DO | 0EN2522 | 2026-04-23 16:00 | 2026-04-14 21:53 | 2026-04-14 21:53 | 420203 | 2026-04-14 21:54 | E17 |
| HS7-032325 | LB-12 | LCPT | CMAU2750185 | IMP-PU | 9BC8634 | 2026-04-21 10:00 | 2026-04-14 21:54 | 2026-04-14 21:54 | 420207 | 2026-04-14 21:54 | E17 |

**Sheet: List 2 Double in TOS**

| INT-01: one booking, two active visits in TOS |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 appointments. Posted times are on the TOS clock, about 19 s slow. All other times are ET, bridge clock. |   |   |   |   |   |   |   |   |   |   |   |   |
| Appointment | Account | Carrier | Container | Slot start | Bridge seq | First sent | Sent again | First visit | First visit posted (TOS clock) | Second visit | Second visit posted (TOS clock) | TOS answered |
| HS7-030797 | LB-19 | WGWY | MSKU3534345 | 2026-04-21 12:00 | 418671 | 2026-04-14 21:11 | 2026-04-14 21:13 | 7702485 | 2026-04-14 21:12 | 7702511 | 2026-04-14 21:13 | 2026-04-14 21:13 |
| HS7-030859 | LB-04 | WGWY | TCNU7802071 | 2026-04-20 07:00 | 418733 | 2026-04-14 21:13 | 2026-04-14 21:14 | 7702544 | 2026-04-14 21:13 | 7702605 | 2026-04-14 21:15 | 2026-04-14 21:15 |
| HS7-031323 | LB-19 | WGWY | TGHU9890854 | 2026-04-22 13:00 | 419199 | 2026-04-14 21:24 | 2026-04-14 21:26 | 7702994 | 2026-04-14 21:25 | 7703064 | 2026-04-14 21:26 | 2026-04-14 21:26 |
| HS7-031359 | LB-08 | OFTX | ONEU5258442 | 2026-04-23 08:00 | 419236 | 2026-04-14 21:25 | 2026-04-14 21:27 | 7703037 | 2026-04-14 21:26 | 7703093 | 2026-04-14 21:27 | 2026-04-14 21:27 |
| HS7-031579 | LB-24 | CNTD | MSKU6031241 | 2026-04-22 16:00 | 419457 | 2026-04-14 21:31 | 2026-04-14 21:32 | 7703238 | 2026-04-14 21:31 | 7703279 | 2026-04-14 21:33 | 2026-04-14 21:33 |
| HS7-031646 | LB-16 | SPWT | FSCU8112639 | 2026-04-24 13:00 | 419525 | 2026-04-14 21:37 | 2026-04-14 21:38 | 7703341 | 2026-04-14 21:37 | 7703393 | 2026-04-14 21:39 | 2026-04-14 21:39 |
| HS7-031691 | LB-22 | BKRT | MSKU5799220 | 2026-04-20 17:00 | 419570 | 2026-04-14 21:38 | 2026-04-14 21:39 | 7703388 | 2026-04-14 21:39 | 7703449 | 2026-04-14 21:40 | 2026-04-14 21:40 |
| HS7-031717 | LB-06 | MTCG | TRHU2617393 | 2026-04-22 15:00 | 419597 | 2026-04-14 21:38 | 2026-04-14 21:40 | 7703392 | 2026-04-14 21:39 | 7703495 | 2026-04-14 21:41 | 2026-04-14 21:41 |
| HS7-031751 | LB-08 | OFTX | ONEU4772349 | 2026-04-20 08:00 | 419632 | 2026-04-14 21:40 | 2026-04-14 21:41 | 7703453 | 2026-04-14 21:40 | 7703504 | 2026-04-14 21:42 | 2026-04-14 21:42 |
| HS7-031946 | LB-03 | SPWT | EGHU6850133 | 2026-04-23 07:00 | 419826 | 2026-04-14 21:44 | 2026-04-14 21:46 | 7703644 | 2026-04-14 21:45 | 7703722 | 2026-04-14 21:47 | 2026-04-14 21:47 |
| HS7-032030 | LB-21 | PBDR | TRHU5557030 | 2026-04-23 06:00 | 419911 | 2026-04-14 21:46 | 2026-04-14 21:48 | 7703702 | 2026-04-14 21:47 | 7703758 | 2026-04-14 21:48 | 2026-04-14 21:48 |

**Sheet: List 3 Wrong date in TOS**

| INT-02: slot date one day late in TOS |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 appointments, all with slots at 20:00 or later. The right date is the local date of the portal slot. |   |   |   |   |   |   |   |   |   |   |   |
| Appointment | Pack | Account | Carrier | Container | Plate | TOS visit | Portal status | Right date | Slot time | Date in TOS | Time in TOS |
| HS7-030457 | F | HSTEST-A | CNTD | MSKU8441630 | 1DJ1792 | 7702147 | CONFIRMED | 2026-04-23 | 21:00 | 2026-04-24 | 21:00 |
| HS7-030488 | D | HSTEST-D | MTCG | CAIU6071554 | 0FN4387 | 7702176 | CANCELLED | 2026-04-22 | 22:00 | 2026-04-23 | 22:00 |
| HS7-030539 | L | LB-02 | HVLX | MEDU1104189 | 9GN9302 | 7702231 | CONFIRMED | 2026-04-24 | 22:00 | 2026-04-25 | 22:00 |
| HS7-030586 | L | LB-09 | CNTD | OOLU8619046 | 1EY8583 | 7702288 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-030609 | L | LB-11 | CRTS | MSKU4854195 | 8BM7459 | 7702316 | CONFIRMED | 2026-04-23 | 20:00 | 2026-04-24 | 20:00 |
| HS7-030624 | L | LB-08 | OFTX | CMAU8929809 | 1EC5294 | 7702312 | CONFIRMED | 2026-04-24 | 22:00 | 2026-04-25 | 22:00 |
| HS7-030636 | L | LB-16 | SPWT | EGHU4022130 | 3AG6059 | 7702335 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-030640 | L | LB-12 | LCPT | TRHU6004893 | 7DE8891 | 7702338 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-030717 | L | LB-17 | OFTX | CAIU5708550 | 3BS2256 | 7702399 | CONFIRMED | 2026-04-20 | 20:00 | 2026-04-21 | 20:00 |
| HS7-030776 | L | LB-12 | LCPT | ONEU6869908 | 1BM4291 | 7702448 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-030782 | L | LB-18 | HVLX | TCNU5373363 | 8CH3186 | 7702451 | CONFIRMED | 2026-04-23 | 20:00 | 2026-04-24 | 20:00 |
| HS7-030817 | L | LB-13 | BKRT | MEDU5768252 | 6FD3962 | 7702503 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-030901 | L | LB-01 | WGWY | TCNU3496369 | 8DZ6468 | 7702551 | CONFIRMED | 2026-04-20 | 20:00 | 2026-04-21 | 20:00 |
| HS7-030982 | L | LB-20 | SPWT | TRHU5832430 | 9EE9156 | 7702665 | CONFIRMED | 2026-04-23 | 22:00 | 2026-04-24 | 22:00 |
| HS7-031038 | L | LB-02 | HVLX | TRHU5766404 | 2CB3711 | 7702727 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-031078 | L | LB-13 | BKRT | CAIU8882946 | 5CF5599 | 7702782 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-031079 | L | LB-20 | SPWT | TGHU8132103 | 3DN1413 | 7702787 | CONFIRMED | 2026-04-23 | 21:00 | 2026-04-24 | 21:00 |
| HS7-031113 | L | LB-05 | HVLX | CMAU5117822 | 9GH8750 | 7702822 | CONFIRMED | 2026-04-23 | 21:00 | 2026-04-24 | 21:00 |
| HS7-031121 | L | LB-14 | OFTX | FSCU3241166 | 3DC1826 | 7702809 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-031144 | L | LB-11 | CRTS | OOLU8824821 | 9DM6012 | 7702826 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-031195 | L | LB-04 | WGWY | MEDU8065762 | 4FT3956 | 7702880 | CONFIRMED | 2026-04-23 | 22:00 | 2026-04-24 | 22:00 |
| HS7-031204 | L | LB-06 | MTCG | TRHU2886427 | 2BM6717 | 7702897 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-031248 | L | LB-13 | BKRT | CMAU4815829 | 3GR3613 | 7702949 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-031262 | L | LB-21 | PBDR | MSKU5909501 | 5BR2284 | 7702947 | CONFIRMED | 2026-04-21 | 22:00 | 2026-04-22 | 22:00 |
| HS7-031272 | L | LB-13 | BKRT | MEDU6533777 | 1FP8993 | 7702971 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-031405 | L | LB-21 | PBDR | MSKU8036392 | 5CB7302 | 7703108 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-031459 | L | LB-24 | CNTD | TCNU6718794 | 0AD4067 | 7703116 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-031485 | L | LB-20 | SPWT | MSKU8476088 | 5FU7436 | 7703173 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-031581 | L | LB-20 | SPWT | MEDU6645801 | 2CG2401 | 7703252 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-031618 | L | LB-13 | BKRT | TGHU5186641 | 2DB1345 | 7703285 | CONFIRMED | 2026-04-22 | 22:00 | 2026-04-23 | 22:00 |
| HS7-031633 | L | LB-15 | MTCG | CAIU3683900 | 0CA2064 | 7703336 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-031637 | L | LB-06 | MTCG | MEDU1255570 | 7CL1612 | 7703340 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-031651 | L | LB-17 | OFTX | CAIU5179837 | 0EX5167 | 7703324 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-031686 | L | LB-02 | HVLX | CMAU7607480 | 6FH8239 | 7703403 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-031687 | L | LB-16 | SPWT | HLXU2569256 | 5CJ1345 | 7703394 | CONFIRMED | 2026-04-20 | 20:00 | 2026-04-21 | 20:00 |
| HS7-031713 | L | LB-23 | PBDR | OOLU5109706 | 8EP2919 | 7703375 | CONFIRMED | 2026-04-20 | 21:00 | 2026-04-21 | 21:00 |
| HS7-031729 | L | LB-13 | BKRT | OOLU5272185 | 0CI4815 | 7703434 | CONFIRMED | 2026-04-20 | 22:00 | 2026-04-21 | 22:00 |
| HS7-031744 | L | LB-07 | OFTX | MSKU5815700 | 2GN1348 | 7703412 | CONFIRMED | 2026-04-21 | 22:00 | 2026-04-22 | 22:00 |
| HS7-031779 | L | LB-24 | CNTD | ONEU1012419 | 8EM8467 | 7703460 | CONFIRMED | 2026-04-21 | 21:00 | 2026-04-22 | 21:00 |
| HS7-031788 | L | LB-21 | PBDR | CMAU6500902 | 0DD7170 | 7703485 | CONFIRMED | 2026-04-22 | 22:00 | 2026-04-23 | 22:00 |
| HS7-031880 | L | LB-23 | PBDR | CAIU7684890 | 6CR8390 | 7703547 | CONFIRMED | 2026-04-24 | 22:00 | 2026-04-25 | 22:00 |
| HS7-031913 | L | LB-09 | CNTD | MSKU9531873 | 1FT5964 | 7703598 | CONFIRMED | 2026-04-23 | 20:00 | 2026-04-24 | 20:00 |
| HS7-031916 | L | LB-12 | LCPT | CAIU1924361 | 7DC5365 | 7703587 | CONFIRMED | 2026-04-20 | 20:00 | 2026-04-21 | 20:00 |
| HS7-031919 | L | LB-08 | OFTX | EGHU9047104 | 0FN7763 | 7703585 | CONFIRMED | 2026-04-20 | 22:00 | 2026-04-21 | 22:00 |
| HS7-031929 | L | LB-14 | OFTX | OOLU8647520 | 0DN5443 | 7703613 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-031949 | L | LB-13 | BKRT | MSKU5393499 | 5FB6131 | 7703637 | CONFIRMED | 2026-04-20 | 22:00 | 2026-04-21 | 22:00 |
| HS7-031975 | L | LB-15 | MTCG | ONEU8906702 | 2BM1874 | 7703699 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-031977 | L | LB-20 | SPWT | EGHU9008216 | 5AH3476 | 7703684 | CONFIRMED | 2026-04-21 | 20:00 | 2026-04-22 | 20:00 |
| HS7-031987 | L | LB-05 | HVLX | EGHU5860076 | 9GR9576 | 7703676 | CONFIRMED | 2026-04-24 | 20:00 | 2026-04-25 | 20:00 |
| HS7-032017 | L | LB-08 | OFTX | OOLU9516090 | 6EA4678 | 7703715 | CONFIRMED | 2026-04-22 | 22:00 | 2026-04-23 | 22:00 |
| HS7-032021 | L | LB-03 | SPWT | EGHU1793581 | 2FF9083 | 7703724 | CONFIRMED | 2026-04-24 | 21:00 | 2026-04-25 | 21:00 |
| HS7-032070 | L | LB-14 | OFTX | MSKU9606191 | 7GG9269 | 7703755 | CONFIRMED | 2026-04-22 | 20:00 | 2026-04-23 | 20:00 |
| HS7-032095 | L | LB-06 | MTCG | CMAU6579738 | 1FL7479 | 7703798 | CONFIRMED | 2026-04-22 | 21:00 | 2026-04-23 | 21:00 |
| HS7-032117 | L | LB-14 | OFTX | MSKU1164724 | 1FB8287 | 7703804 | CONFIRMED | 2026-04-22 | 21:00 | 2026-04-23 | 21:00 |
| HS7-032120 | L | LB-13 | BKRT | TGHU3945250 | 7EK3108 | 7703796 | CONFIRMED | 2026-04-21 | 20:00 | 2026-04-22 | 20:00 |
| HS7-032135 | L | LB-08 | OFTX | EGHU8759064 | 5FV5110 | 7703848 | CONFIRMED | 2026-04-20 | 21:00 | 2026-04-21 | 21:00 |
| HS7-032142 | L | LB-16 | SPWT | TCNU7885749 | 5EP3764 | 7703862 | CONFIRMED | 2026-04-20 | 22:00 | 2026-04-21 | 22:00 |

… (3 more rows in the original file)

**Sheet: List 4 Not cancelled in TOS**

| INT-05: cancelled in the portal, still active in TOS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 appointments from the link drill. The cancellation was sent before the booking it cancels, by the other delivery worker. HS7-030488 is also on List 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Appointment | Carrier | Container | Slot start | Confirmed | Cancelled | Cancel seq | Cancel sent | Cancel worker | Cancel refused | TOS error | Booking seq | Booking sent | Booking worker | Visit left active | Visit accepted |
| HS7-030484 | MTCG | CMAU3760974 | 2026-04-20 14:00 | 2026-04-14 19:56 | 2026-04-14 19:57 | 418341 | 2026-04-14 20:05 | 2 | 2026-04-14 20:05 | E04 | 418337 | 2026-04-14 20:05 | 1 | 7702181 | 2026-04-14 20:05 |
| HS7-030487 | MTCG | ONEU6775687 | 2026-04-23 07:00 | 2026-04-14 19:58 | 2026-04-14 19:59 | 418348 | 2026-04-14 20:05 | 2 | 2026-04-14 20:05 | E04 | 418342 | 2026-04-14 20:05 | 1 | 7702180 | 2026-04-14 20:05 |
| HS7-030488 | MTCG | CAIU6071554 | 2026-04-22 22:00 | 2026-04-14 19:58 | 2026-04-14 19:59 | 418350 | 2026-04-14 20:05 | 2 | 2026-04-14 20:05 | E04 | 418344 | 2026-04-14 20:05 | 1 | 7702176 | 2026-04-14 20:05 |

**Sheet: List 5 Stalled bookings**

| PERF-03: bookings caught in the stall |   |   |   |
|---|---|---|---|
| 24 of 24 booking users, sent 21:31 to 21:32, all answered between 21:35:20 and 21:35:27. |   |   |   |
| Booking user | Sent (ET) | Answered (ET) | Wait (s) |
| 1-16 | 2026-04-14 21:31 | 2026-04-14 21:35 | 243.546 |
| 1-5 | 2026-04-14 21:31 | 2026-04-14 21:35 | 241.438 |
| 1-15 | 2026-04-14 21:31 | 2026-04-14 21:35 | 241.273 |
| 1-22 | 2026-04-14 21:31 | 2026-04-14 21:35 | 240.946 |
| 1-18 | 2026-04-14 21:31 | 2026-04-14 21:35 | 234.849 |
| 1-21 | 2026-04-14 21:31 | 2026-04-14 21:35 | 237.751 |
| 1-8 | 2026-04-14 21:31 | 2026-04-14 21:35 | 233.918 |
| 1-1 | 2026-04-14 21:31 | 2026-04-14 21:35 | 231.281 |
| 1-11 | 2026-04-14 21:31 | 2026-04-14 21:35 | 230.274 |
| 1-14 | 2026-04-14 21:31 | 2026-04-14 21:35 | 229.544 |
| 1-4 | 2026-04-14 21:31 | 2026-04-14 21:35 | 224.049 |
| 1-24 | 2026-04-14 21:31 | 2026-04-14 21:35 | 226.912 |
| 1-7 | 2026-04-14 21:31 | 2026-04-14 21:35 | 225.871 |
| 1-20 | 2026-04-14 21:31 | 2026-04-14 21:35 | 223.123 |
| 1-17 | 2026-04-14 21:31 | 2026-04-14 21:35 | 222.101 |
| 1-10 | 2026-04-14 21:31 | 2026-04-14 21:35 | 221.685 |
| 1-3 | 2026-04-14 21:31 | 2026-04-14 21:35 | 218.484 |
| 1-13 | 2026-04-14 21:31 | 2026-04-14 21:35 | 218.283 |
| 1-23 | 2026-04-14 21:31 | 2026-04-14 21:35 | 217.165 |
| 1-12 | 2026-04-14 21:31 | 2026-04-14 21:35 | 214.808 |
| 1-19 | 2026-04-14 21:31 | 2026-04-14 21:35 | 213.672 |
| 1-6 | 2026-04-14 21:31 | 2026-04-14 21:35 | 214.979 |
| 1-2 | 2026-04-14 21:31 | 2026-04-14 21:35 | 211.665 |
| 1-9 | 2026-04-14 21:31 | 2026-04-14 21:35 | 214.035 |

**Sheet: List 6 Waiting pages**

| PERF-06: bookings answered with the waiting page |   |   |   |
|---|---|---|---|
| 37 requests marked 200 (success) by the load tool. No booking was made for any of them. |   |   |   |
| Booking user | Sent (ET) | Response (ms) | Size (bytes) |
| 1-1 | 2026-04-14 21:35 | 37 | 4804 |
| 1-5 | 2026-04-14 21:35 | 53 | 4804 |
| 1-19 | 2026-04-14 21:35 | 36 | 4804 |
| 1-18 | 2026-04-14 21:35 | 57 | 4804 |
| 1-12 | 2026-04-14 21:35 | 39 | 4804 |
| 1-16 | 2026-04-14 21:35 | 52 | 4804 |
| 1-3 | 2026-04-14 21:35 | 42 | 4804 |
| 1-2 | 2026-04-14 21:35 | 48 | 4804 |
| 1-8 | 2026-04-14 21:35 | 57 | 4804 |
| 1-24 | 2026-04-14 21:35 | 40 | 4804 |
| 1-7 | 2026-04-14 21:35 | 40 | 4804 |
| 1-17 | 2026-04-14 21:35 | 31 | 4804 |
| 1-15 | 2026-04-14 21:35 | 33 | 4804 |
| 1-22 | 2026-04-14 21:36 | 41 | 4804 |
| 1-1 | 2026-04-14 21:36 | 41 | 4804 |
| 1-5 | 2026-04-14 21:36 | 53 | 4804 |
| 1-19 | 2026-04-14 21:36 | 40 | 4804 |
| 1-18 | 2026-04-14 21:36 | 51 | 4804 |
| 1-12 | 2026-04-14 21:36 | 35 | 4804 |
| 1-3 | 2026-04-14 21:36 | 43 | 4804 |
| 1-13 | 2026-04-14 21:36 | 36 | 4804 |
| 1-24 | 2026-04-14 21:36 | 55 | 4804 |
| 1-23 | 2026-04-14 21:36 | 39 | 4804 |
| 1-22 | 2026-04-14 21:36 | 37 | 4804 |
| 1-21 | 2026-04-14 21:36 | 38 | 4804 |
| 1-5 | 2026-04-14 21:37 | 38 | 4804 |
| 1-12 | 2026-04-14 21:37 | 51 | 4804 |
| 1-8 | 2026-04-14 21:37 | 35 | 4804 |
| 1-23 | 2026-04-14 21:37 | 32 | 4804 |
| 1-20 | 2026-04-14 21:37 | 53 | 4804 |
| 1-14 | 2026-04-14 21:37 | 51 | 4804 |
| 1-9 | 2026-04-14 21:37 | 32 | 4804 |
| 1-1 | 2026-04-14 21:37 | 41 | 4804 |
| 1-17 | 2026-04-14 21:37 | 42 | 4804 |
| 1-6 | 2026-04-14 21:37 | 34 | 4804 |
| 1-21 | 2026-04-14 21:37 | 31 | 4804 |
| 1-18 | 2026-04-14 21:38 | 43 | 4804 |

… (4 more sheets in the original file: List 7 Statements, Data appointments, Data load run, Data heartbeats)

## HarborSlot\_7.0\_UAT\_Test\_Report.docx

[Open the file](output/HarborSlot_7.0_UAT_Test_Report.docx) · Word document, 43 KB

For George Richardson and the change board, meeting of Thursday 23 April 2026. Report owner: Diana Li. Covers the tests run in UAT on Tuesday 14 April on release candidate 4.

#### Can we cut over on Sunday 26 April?

| **No. The earliest possible date is Sunday 3 May.** It depends on fixes being in UAT by 17:00 on Wednesday 22 April and on every gate check passing in the two test nights we have, 22 and 28 April. It leaves the portal unable to take cards on Friday 1 and Saturday 2 May: about 405 payments worth \$57,500. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

- **Eleven of the 14 gate checks are not passed.** Nine failed and two are not settled. A gate check cannot be waived. The contractor's sheet showed 19 passes out of 20 checks; our own reading of the raw files supports seven.

- **Perfect fixes would not rescue the 26th.** The data refresh, load run, link drill and payment test need 310 minutes with the terminal system (TOS) running. Wednesday gives us 240, because TOS goes down for its nightly batch at 22:00 and that cannot move.

- **3 May would be approved at the board's 30 April meeting**, on a second report after the 28 April test night.

##### What the delay costs

Tidewater switches off the card service our current portal (6.4) uses at 23:59 on Thursday 30 April and has refused an extension. The new service works only with 7.0. From then until cutover, the portal cannot take or refund card payments.

| **If we cut over on** | **No portal cards on**                           | **Card payments affected** | **Value** |
|-----------------------|--------------------------------------------------|----------------------------|-----------|
| **Sunday 3 May**      | Fri 1 and Sat 2 May                              | 405                        | \$57,510  |
| Sunday 10 May         | Fri 1 to Sat 9 May (six weekdays, two Saturdays) | 2,050                      | \$291,100 |

- This money is delayed or moved, not lost. Account customers can pay by ACH in the portal, and anyone can pay by card at the cashier windows.

- Friday 1 May is the pressure point: about 310 payments, where the windows used to handle about 120 a day. Saturday should be manageable.

- After 30 April, going back to 6.4 would mean a portal without cards. The board should weigh that before it approves 3 May.

##### What we need, and from whom

| **Who**       | **What**                                                                                                                                                                                                         | **By**              |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| George, board | Decline 26 April. Plan on 3 May, to be decided on 30 April.                                                                                                                                                      | Thu 23 April        |
| Diana         | Keep the 28 April test night. Name two people to run the tests, as the contractor has left. Ask Abebe for a reserve night in the week of 4 May; none is booked.                                                  | Wed 22 April        |
| Kevin         | Hold the 26 April trucker notices. Move the gate leads to 3 May, provisionally.                                                                                                                                  | Now                 |
| Piotr         | Fixes for the nine failed gate checks in UAT. Late fixes put 3 May at risk.                                                                                                                                      | Wed 22 April, 17:00 |
| Abebe         | Set the TOS test clock right (it runs 19 seconds slow). Explain TOS error E17. Work with Piotr on posting time: TOS collects bookings only once a minute, so this may not be fixable from the portal side alone. | Wed 22 April, 17:00 |
| Monique       | Send the card outage notice; the outage now happens whichever date is chosen. Plan extra cashier cover for Friday 1 May.                                                                                         | Tue 28 April        |

#### What failed or is not settled

| **Verdict**    | **Gate checks**                                                           | **Other checks**                 | **Total** |
|----------------|---------------------------------------------------------------------------|----------------------------------|-----------|
| **Pass**       | SEC-01, SEC-03, SEC-06                                                    | INT-04, PERF-02, PERF-05, SEC-07 | 7         |
| **Fail**       | INT-01, INT-02, INT-03, INT-05, PERF-01, PERF-03, PERF-06, SEC-02, SEC-04 | PERF-04                          | 10        |
| **Not proven** | INT-06, SEC-05                                                            | PERF-07                          | 3         |

Worst first. The results workbook has the working for each figure and lists every record that is wrong.

[TABLE]

#### Running order for the UAT time we have

Tests that need TOS come first each night. The load run leads on Wednesday because it settles the most checks and leaves longest to fix anything it finds. Code changes must be in by 17:00 on the day.

##### Wednesday 22 April, 18:00 to 02:00

[TABLE]

##### Tuesday 28 April, 18:00 to 04:00, if Wednesday was clean

| **Time**       | **Pack**                                                                               | **Settles**                       |
|----------------|----------------------------------------------------------------------------------------|-----------------------------------|
| 18:00 to 20:40 | P: 600 payments in one sitting. Beside it, F, H or T again if a small fix touched them | INT-06                            |
| 20:40 to 21:10 | R: data refresh                                                                        | Clean start for the endurance run |
| 21:10 to 03:10 | S: six-hour endurance run, alone                                                       | PERF-07                           |
| 03:10 to 03:40 | R: refresh and hand back                                                               | 20 minutes spare                  |

##### If Wednesday was not clean

Fix what failed by 17:00 on the 28th and run Wednesday's order again at the same times, with another 300 payments. The two sets make 600, but count together only if the fixes in between did not touch payments or the link to TOS. The endurance run drops out.

**The date becomes 10 May if** Wednesday is lost or the fixes miss it; a gate check is still failing after the 28th; any payment fails, since one failure raises the sample needed from 598 to 947; or a fix between the two nights touches payments. No test night is booked for that case, which is why we ask for a reserve.

##### What must be done differently from 14 April

- **Load run:** send bookings at 2,400 an hour even when earlier ones are unanswered, as real customers would. Count the waiting page as a failure. Check that each statement belongs to the account asking.

- **Comparing with TOS:** match every appointment by number, including evening slots. Do not compare totals. Use one clock.

- **Customer separation:** open statements as one company then the other within five minutes, then in reverse, then after signing out. Test payments too; they were not covered.

- **Headers and login:** repeat each page until both servers have answered. Use a spare account for the lock test.

- **Payments:** 600, not 120. **Web scan:** block the sign-out link and confirm throughout that the scan is still signed in.

##### What we would leave out, and why

- **The endurance run on Wednesday.** With its refreshes it takes seven of the eight hours and would push out gate checks. It is also the first thing to drop on the 28th; George would then need to waive PERF-07 in writing.

- **The full 600 payments on Wednesday.** They need 160 minutes before 22:00, which would push out the link drill.

- **A second load run on the 28th, if Wednesday's is clean** and nothing it covers has changed.

#### What we assumed

- Results belong to the build they came from. The fixes make a new build, so the passes from 14 April have to be shown again on Wednesday.

- Monique's usual volumes hold for 1 to 9 May, with Sundays at zero. The 120 a day is what the windows handled, not a tested limit. We have no figure for moving the gate roster, so it is not in the cost.

- The 108-second wait is an estimate: we spread customers evenly at the design rate across the freeze.

- Payment results come from the contractor's own list. There is no raw file to check it against.

- Three judgment calls. PERF-04 is a Fail because all nine real statements were over twice the limit. SEC-03 is a Pass: a statement still opened after sign-out, but it was the stored copy (SEC-04) and the sign-in itself had ended. SEC-06 is a Pass: the servers do answer inside our own network, but the check is about calls from the internet.
