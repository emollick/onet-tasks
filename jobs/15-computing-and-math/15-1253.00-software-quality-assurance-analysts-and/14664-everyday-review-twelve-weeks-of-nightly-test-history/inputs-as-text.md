# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HCIS\_tickets\_export.csv

[Open the file](inputs/HCIS_tickets_export.csv) · CSV table, 3 KB

| Key | Type | Summary | Status | Resolution | Priority | Assignee | Created | Resolved | Fix version | Tests | Last comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HCIS-4361 | Test task | RPT-860 commercial bill layout compare fails 1 in 3, quarantine | Open |   | Low | Alexis Payne | 2026-08-20 |   |   | RPT-860 | 8/20 quarantined. Needs new baseline once commercial layout is final |
| HCIS-4387 | Bug | Usage chart blank for accounts with 2 meters | Closed | Fixed | Medium | Martha Baker | 2026-09-15 | 2026-09-22 | 8.4.0 |   |   |
| HCIS-4402 | Bug | Late fee posts inside grace period for residential | Closed | Fixed | High | Martha Baker | 2026-09-22 | 2026-09-24 | 8.4.0 | PAY-315 | 9/24 merged |
| HCIS-4406 | Environment | QA2 db refresh failed 9/24, whole nightly lost | Closed | Done | High | Shirley Flores | 2026-09-25 | 2026-09-25 |   |   |   |
| HCIS-4419 | Bug | Crew name cut off at 20 characters on printed order | Closed | Fixed | Low | Jerry Weaver | 2026-10-02 | 2026-10-19 | 8.4.0 |   |   |
| HCIS-4438 | Bug | Tiered bills off by 1 to 3 cents after rounding change | Closed | Fixed | High | Liam Ivanova | 2026-10-07 | 2026-10-15 | 8.4.0 | RATE-153, RATE-154, RATE-158, RATE-165 | 10/14 going back to per-line rounding, city ordinances are written that way |
| HCIS-4442 | Bug | Aged receivables totals row missing on page break | Closed | Fixed | Medium | Liam Ivanova | 2026-10-09 | 2026-10-16 | 8.4.0 |   |   |
| HCIS-4452 | Test task | SVC-415 fails on locked account, quarantine | Open |   | Medium | Alexis Payne | 2026-10-08 |   |   | SVC-415 | 10/8 quarantined so the nightly settles down. Cause not looked at yet |
| HCIS-4466 | Bug | Lockbox import accepts file with zero records | Closed | Fixed | Medium | Martha Baker | 2026-10-20 | 2026-11-03 | 8.5.0 |   |   |
| HCIS-4470 | Environment | sftp-stub down 10/21 | Closed | Done | Medium | Shirley Flores | 2026-10-22 | 2026-10-22 |   | MTR suite, PAY-310, PAY-311 |   |
| HCIS-4477 | Bug | Budget billing review letter prints twice | Closed | Fixed | Medium | Liam Ivanova | 2026-10-26 | 2026-11-04 | 8.5.0 |   |   |
| HCIS-4486 | Test task | MTR-112 waits 10 s but the watcher polls every 15 s | Closed | Done | Medium | Alexis Payne | 2026-10-28 | 2026-10-29 |   | MTR-112 | Wait is 45 s now |
| HCIS-4493 | Test task | Update sign-in locators for new staff page | Closed | Done | High | Alexis Payne | 2026-10-27 | 2026-11-02 |   | ADM-901, ADM-903, ADM-905, ADM-907, ADM-915, ADM-923 |   |
| HCIS-4498 | Test task | PORT-611 fails on and off | Closed | Cannot reproduce | Low | Alexis Payne | 2026-11-02 | 2026-11-06 |   | PORT-611 | 11/6 ran it 10 times on my machine, all green |
| HCIS-4505 | Environment | Nightly aborted 11/3, controller patch | Closed | Done | Medium | Shirley Flores | 2026-11-04 | 2026-11-04 |   |   |   |
| HCIS-4515 | Bug | Order backlog report counts cancelled orders | Open |   | Medium | Jerry Weaver | 2026-11-12 |   |   |   |   |
| HCIS-4527 | Bug | Billing journal out of balance when account has stormwater | Open |   | Medium | Unassigned | 2026-11-12 |   |   | GL-803, GL-805 | 11/13 Liam: cents only, will look after the stormwater work |
| HCIS-4528 | Environment | portal.qa2 certificate expired | Closed | Done | High | Shirley Flores | 2026-11-18 | 2026-11-18 |   | PORT suite, ACCT suite |   |
| HCIS-4534 | Bug | Shutoff fee by meter size ignores 5/8 inch | Closed | Fixed | Medium | Liam Ivanova | 2026-11-20 | 2026-12-01 | 8.5.0 |   |   |
| HCIS-4542 | Bug | Link second account: wrong message when last bill is zero | Open |   | Low | Martha Baker | 2026-12-01 |   |   |   |   |
| HCIS-4551 | Bug | Usage chart last-year line shifted one month | Open |   | Medium | Martha Baker | 2026-12-07 |   |   |   |   |

## builds\_and\_qa2\_changes.xlsx

[Open the file](inputs/builds_and_qa2_changes.xlsx) · Excel workbook, 10 KB

**Sheet: Build contents**

| Build | First nightly | Repo | Ticket | Change |
|---|---|---|---|---|
| 8.4.0.2138 | 2026-09-14 | cis-app | HCIS-4379 | Bill message editor: allow 4 lines |
| 8.4.0.2138 | 2026-09-14 | cis-portal | HCIS-4381 | Usage chart tooltip shows gallons and kgal |
| 8.4.0.2139 | 2026-09-15 | cis-app | HCIS-4384 | Service order list: filter by crew |
| 8.4.0.2140 | 2026-09-16 | cis-app | HCIS-4370 | Deposit interest rate table by effective date |
| 8.4.0.2140 | 2026-09-16 | cis-e2e | HCIS-4386 | Seed data: add 3 reclaimed-water accounts |
| 8.4.0.2141 | 2026-09-17 | cis-portal | HCIS-4388 | Spanish strings for stop-service form |
| 8.4.0.2142 | 2026-09-18 | cis-app | HCIS-4390 | Cash drawer report totals by tender type |
| 8.4.0.2142 | 2026-09-18 | cis-app | HCIS-4391 | Badger import: accept 10-digit meter IDs |
| 8.4.0.2143 | 2026-09-21 | cis-app | HCIS-4395 | Late fee grace days by customer class |
| 8.4.0.2143 | 2026-09-21 | cis-app | HCIS-4393 | Order photo upload limit raised to 15 MB |
| 8.4.0.2144 | 2026-09-22 | cis-portal | HCIS-4398 | Outage banner: start and end times |
| 8.4.0.2145 | 2026-09-23 | cis-app | HCIS-4399 | Write-off reason codes |
| 8.4.0.2146 | 2026-09-24 | cis-app | HCIS-4402 | Fix: grace days not applied to residential class |
| 8.4.0.2146 | 2026-09-24 | cis-app | HCIS-4400 | Audit log: include terminal name |
| 8.4.0.2147 | 2026-09-25 | cis-app | HCIS-4405 | Payment plan: allow biweekly instalments |
| 8.4.0.2148 | 2026-09-28 | cis-app | HCIS-4407 | Munis export: 2026 fund code list |
| 8.4.0.2148 | 2026-09-28 | cis-portal | HCIS-4410 | Bill PDF opens in new tab |
| 8.4.0.2149 | 2026-09-30 | cis-app | HCIS-4413 | Read exceptions: bulk accept |
| 8.4.0.2150 | 2026-10-01 | cis-app | HCIS-4415 | Collection agency file: add service address |
| 8.4.0.2151 | 2026-10-02 | cis-app | HCIS-4416 | Unbilled accounts report: speed up query |
| 8.4.0.2151 | 2026-10-02 | cis-portal | HCIS-4418 | Saved card shows expiry |
| 8.4.0.2152 | 2026-10-05 | cis-e2e | HCIS-4420 | Account tests moved out of PORT to new ACCT suite, new IDs. No change to steps |
| 8.4.0.2152 | 2026-10-05 | cis-e2e | HCIS-4421 | Retire MTR-134 and PAY-331 |
| 8.4.0.2152 | 2026-10-05 | cis-app | HCIS-4417 | Deactivated users hidden in pick lists |
| 8.4.0.2153 | 2026-10-06 | cis-app | HCIS-4429 | Bill calculation: round at total instead of per tier line |
| 8.4.0.2153 | 2026-10-06 | cis-app | HCIS-4425 | Holiday calendar: copy from prior year |
| 8.4.0.2154 | 2026-10-07 | cis-portal | HCIS-4431 | Usage alert: text message option |
| 8.4.0.2155 | 2026-10-08 | cis-e2e | HCIS-4452 | Quarantine SVC-415 |
| 8.4.0.2155 | 2026-10-08 | cis-app | HCIS-4433 | Crew list sorts by zone |
| 8.4.0.2156 | 2026-10-09 | cis-app | HCIS-4436 | Shutoff list: show last payment date |
| 8.4.0.2157 | 2026-10-12 | cis-app | HCIS-4440 | Stormwater credit: expiry date |
| 8.4.0.2158 | 2026-10-13 | cis-portal | HCIS-4447 | Portal save actions go through queue; confirmation banner shown when the save completes |
| 8.4.0.2158 | 2026-10-13 | cis-app | HCIS-4443 | Cancel bill: require reason |
| 8.4.0.2159 | 2026-10-14 | cis-app | HCIS-4445 | Aged receivables: 120+ day bucket |
| 8.4.0.2160 | 2026-10-15 | cis-app | HCIS-4438 | Fix: restore per-line rounding on tiered rates |
| 8.4.0.2160 | 2026-10-15 | cis-portal | HCIS-4449 | Remove old password rules text |
| 8.4.0.2161 | 2026-10-16 | cis-app | HCIS-4454 | Dirty-water order: required lab fields |
| 8.4.0.2162 | 2026-10-19 | cis-app | HCIS-4456 | Consumption by class: export columns |
| 8.4.0.2162 | 2026-10-19 | cis-app | HCIS-4457 | Itron import: log skipped rows |
| 8.4.0.2163 | 2026-10-20 | cis-portal | HCIS-4460 | Payment history: 24 months |
| 8.4.0.2164 | 2026-10-21 | cis-app | HCIS-4462 | Meter change-out: second read required |
| 8.4.0.2165 | 2026-10-22 | cis-app | HCIS-4465 | 8.4 release notes link in Help |
| 8.4.0.2166 | 2026-10-23 | cis-app | HCIS-4467 | 8.4 branch cut after this build; main moves to 8.5.0 |
| 8.5.0.2167 | 2026-10-26 | cis-app | HCIS-4490 | Staff sign-in page redesign (8.5) |
| 8.5.0.2167 | 2026-10-26 | cis-app | HCIS-4471 | Scheduled reports: send as link |
| 8.5.0.2168 | 2026-10-27 | cis-portal | HCIS-4474 | Autopay: show next draft date |
| 8.5.0.2169 | 2026-10-28 | cis-app | HCIS-4478 | Budget billing: review month by cycle |
| 8.5.0.2170 | 2026-10-29 | cis-e2e | HCIS-4486 | MTR-112: wait up to 45 s for drop-folder poll |
| 8.5.0.2170 | 2026-10-29 | cis-app | HCIS-4483 | Bankruptcy flag: chapter and case no. |
| 8.5.0.2171 | 2026-10-30 | cis-app | HCIS-4487 | Adjustments report by supervisor |
| 8.5.0.2172 | 2026-11-02 | cis-e2e | HCIS-4493 | Sign-in locators updated for redesigned page (ADM-901, 903, 905, 907, 915, 923) |
| 8.5.0.2172 | 2026-11-02 | cis-app | HCIS-4495 | Role editor: copy role |
| 8.5.0.2173 | 2026-11-03 | cis-app | HCIS-4499 | Lockbox: accept second file same day |
| 8.5.0.2174 | 2026-11-04 | cis-portal | HCIS-4501 | Footer: city contact block |
| 8.5.0.2175 | 2026-11-05 | cis-app | HCIS-4504 | Water loss summary: exclude hydrant meters |
| 8.5.0.2176 | 2026-11-06 | cis-app | HCIS-4506 | Order backlog: age in business days |
| 8.5.0.2177 | 2026-11-09 | cis-app | HCIS-4507 | Stormwater: department field on rate codes |
| 8.5.0.2178 | 2026-11-10 | cis-app | HCIS-4509 | GL billing journal: split stormwater revenue by department |
| 8.5.0.2178 | 2026-11-10 | cis-portal | HCIS-4511 | Print button on bill view |

… (17 more rows in the original file)

**Sheet: QA2 changes**

| When | What | Change |
|---|---|---|
| 2026-09-14 09:00 | qa2-app-01, qa2-app-02 | September OS patches |
| 2026-09-25 07:40 | qa2-db | Refresh rerun from 9/23 masked copy after the failed one on 9/24. Disk was full, old dumps deleted |
| 2026-09-28 14:00 | qa2-db | Full database backup moved from Sunday 02:00 to Friday 21:45 so it makes the Saturday offsite copy. Takes about 2 h |
| 2026-10-12 10:30 | qa2-app-01, qa2-app-02 | October OS patches |
| 2026-10-22 08:15 | sftp-stub | Container had stopped, restarted. Added to restart-on-boot list |
| 2026-11-03 22:23 | Jenkins controller | Auto-patch restarted the controller during the nightly. Patch window moved to Sunday |
| 2026-11-09 11:00 | qa2-app-01, qa2-app-02 | November OS patches |
| 2026-11-18 08:00 | portal.qa2 | Certificate expired 11/17, renewed for 12 months |
| 2026-11-25 16:00 | Jenkins | Timer off for Thu 11/26 and Fri 11/27 |
| 2026-11-30 08:00 | Jenkins | Timer back on |

## nightly\_results\_0914-1204.csv

[Open the file](inputs/nightly_results_0914-1204.csv) · CSV table, 338 KB

| run\_no | test\_id | attempt | status | duration\_s | error |
|---|---|---|---|---|---|
| 1388 | MTR-101 | 1 | PASS | 9.4 |   |
| 1388 | MTR-102 | 1 | PASS | 15.2 |   |
| 1388 | MTR-104 | 1 | PASS | 10.1 |   |
| 1388 | MTR-105 | 1 | PASS | 20.0 |   |
| 1388 | MTR-107 | 1 | PASS | 4.8 |   |
| 1388 | MTR-108 | 1 | PASS | 6.7 |   |
| 1388 | MTR-110 | 1 | PASS | 16.6 |   |
| 1388 | MTR-112 | 1 | FAIL | 4.7 | AssertionError: read file not picked up within 10 s (polls every 15 s) |
| 1388 | MTR-112 | 2 | PASS | 5.9 |   |
| 1388 | MTR-113 | 1 | PASS | 15.7 |   |
| 1388 | MTR-115 | 1 | PASS | 19.6 |   |
| 1388 | MTR-116 | 1 | PASS | 5.8 |   |
| 1388 | MTR-118 | 1 | PASS | 10.3 |   |
| 1388 | MTR-119 | 1 | PASS | 11.0 |   |
| 1388 | MTR-121 | 1 | PASS | 22.7 |   |
| 1388 | MTR-123 | 1 | PASS | 14.8 |   |
| 1388 | MTR-124 | 1 | PASS | 5.3 |   |
| 1388 | MTR-126 | 1 | PASS | 220.4 |   |
| 1388 | MTR-128 | 1 | PASS | 3.4 |   |
| 1388 | MTR-131 | 1 | PASS | 14.3 |   |
| 1388 | MTR-133 | 1 | PASS | 9.3 |   |
| 1388 | MTR-134 | 1 | PASS | 14.8 |   |
| 1388 | RATE-151 | 1 | PASS | 14.3 |   |
| 1388 | RATE-152 | 1 | PASS | 3.1 |   |
| 1388 | RATE-153 | 1 | PASS | 4.5 |   |
| 1388 | RATE-154 | 1 | PASS | 20.5 |   |
| 1388 | RATE-155 | 1 | PASS | 20.5 |   |
| 1388 | RATE-157 | 1 | PASS | 18.0 |   |
| 1388 | RATE-158 | 1 | PASS | 12.4 |   |
| 1388 | RATE-160 | 1 | PASS | 11.0 |   |
| 1388 | RATE-161 | 1 | PASS | 15.9 |   |
| 1388 | RATE-162 | 1 | PASS | 9.2 |   |
| 1388 | RATE-164 | 1 | PASS | 15.6 |   |
| 1388 | RATE-165 | 1 | PASS | 7.5 |   |
| 1388 | RATE-167 | 1 | PASS | 13.4 |   |
| 1388 | RATE-168 | 1 | PASS | 5.1 |   |
| 1388 | RATE-170 | 1 | PASS | 13.6 |   |
| 1388 | RATE-172 | 1 | PASS | 10.7 |   |
| 1388 | RATE-173 | 1 | PASS | 12.6 |   |
| 1388 | RATE-175 | 1 | PASS | 8.4 |   |
| 1388 | RATE-177 | 1 | PASS | 9.8 |   |
| 1388 | RATE-178 | 1 | PASS | 9.6 |   |
| 1388 | BILL-201 | 1 | PASS | 211.0 |   |
| 1388 | BILL-202 | 1 | PASS | 18.6 |   |
| 1388 | BILL-204 | 1 | PASS | 384.2 |   |
| 1388 | BILL-205 | 1 | PASS | 21.8 |   |
| 1388 | BILL-207 | 1 | PASS | 3.2 |   |
| 1388 | BILL-209 | 1 | PASS | 400.1 |   |
| 1388 | BILL-210 | 1 | PASS | 9.7 |   |
| 1388 | BILL-212 | 1 | PASS | 18.5 |   |
| 1388 | BILL-213 | 1 | PASS | 8.0 |   |
| 1388 | BILL-215 | 1 | PASS | 21.1 |   |
| 1388 | BILL-216 | 1 | PASS | 11.8 |   |
| 1388 | BILL-218 | 1 | PASS | 3.8 |   |
| 1388 | BILL-220 | 1 | PASS | 5.6 |   |
| 1388 | BILL-221 | 1 | PASS | 3.4 |   |
| 1388 | BILL-223 | 1 | PASS | 7.7 |   |
| 1388 | BILL-224 | 1 | PASS | 23.3 |   |
| 1388 | BILL-226 | 1 | PASS | 16.8 |   |

… (10,927 more rows in the original file)

## nightly\_run\_log.csv

[Open the file](inputs/nightly_run_log.csv) · CSV table, 5 KB

| run\_no | trigger | build | started | ended | result | passed | failed\_after\_retry | skipped | notes |
|---|---|---|---|---|---|---|---|---|---|
| 1388 | Timer | 8.4.0.2138 | 2026-09-14 22:00 | 2026-09-14 22:32 | UNSTABLE | 170 | 1 | 1 |   |
| 1389 | Timer | 8.4.0.2139 | 2026-09-15 22:00 | 2026-09-15 22:33 | SUCCESS | 171 | 0 | 1 |   |
| 1390 | Timer | 8.4.0.2140 | 2026-09-16 22:00 | 2026-09-16 22:34 | UNSTABLE | 170 | 1 | 1 |   |
| 1391 | Timer | 8.4.0.2141 | 2026-09-17 22:00 | 2026-09-17 22:33 | UNSTABLE | 170 | 1 | 1 |   |
| 1392 | Timer | 8.4.0.2142 | 2026-09-18 22:00 | 2026-09-18 22:34 | SUCCESS | 171 | 0 | 1 |   |
| 1393 | Timer | 8.4.0.2143 | 2026-09-21 22:00 | 2026-09-21 22:35 | UNSTABLE | 170 | 1 | 1 |   |
| 1394 | Timer | 8.4.0.2144 | 2026-09-22 22:00 | 2026-09-22 22:33 | UNSTABLE | 169 | 2 | 1 |   |
| 1395 | Timer | 8.4.0.2145 | 2026-09-23 22:00 | 2026-09-23 22:35 | UNSTABLE | 170 | 1 | 1 |   |
| 1396 | Timer | 8.4.0.2146 | 2026-09-24 22:00 | 2026-09-24 22:08 | UNSTABLE | 14 | 157 | 1 | QA2 db refresh died, everything refused. reran in the morning - SF |
| 1397 | Manual | 8.4.0.2146 | 2026-09-25 08:35 | 2026-09-25 09:08 | SUCCESS | 171 | 0 | 1 |   |
| 1398 | Timer | 8.4.0.2147 | 2026-09-25 22:00 | 2026-09-25 22:34 | SUCCESS | 171 | 0 | 1 |   |
| 1399 | Timer | 8.4.0.2148 | 2026-09-28 22:00 | 2026-09-28 22:33 | UNSTABLE | 170 | 1 | 1 |   |
| 1400 | Timer | 8.4.0.2148 | 2026-09-29 22:00 | 2026-09-29 22:33 | UNSTABLE | 169 | 2 | 1 |   |
| 1401 | Timer | 8.4.0.2149 | 2026-09-30 22:00 | 2026-09-30 22:34 | UNSTABLE | 170 | 1 | 1 |   |
| 1402 | Timer | 8.4.0.2150 | 2026-10-01 22:00 | 2026-10-01 22:35 | UNSTABLE | 169 | 2 | 1 |   |
| 1403 | Timer | 8.4.0.2151 | 2026-10-02 22:00 | 2026-10-02 22:43 | UNSTABLE | 169 | 2 | 1 |   |
| 1404 | Timer | 8.4.0.2152 | 2026-10-05 22:00 | 2026-10-05 22:32 | SUCCESS | 169 | 0 | 1 |   |
| 1405 | Timer | 8.4.0.2153 | 2026-10-06 22:00 | 2026-10-06 22:32 | UNSTABLE | 164 | 5 | 1 |   |
| 1406 | Timer | 8.4.0.2154 | 2026-10-07 22:00 | 2026-10-07 22:36 | UNSTABLE | 164 | 5 | 1 | rate stuff, Liam knows |
| 1407 | Timer | 8.4.0.2155 | 2026-10-08 22:00 | 2026-10-08 22:33 | UNSTABLE | 164 | 4 | 2 |   |
| 1408 | Timer | 8.4.0.2156 | 2026-10-09 22:00 | 2026-10-09 22:44 | UNSTABLE | 161 | 7 | 2 |   |
| 1409 | Timer | 8.4.0.2157 | 2026-10-12 22:00 | 2026-10-12 22:32 | UNSTABLE | 164 | 4 | 2 |   |
| 1410 | Timer | 8.4.0.2158 | 2026-10-13 22:00 | 2026-10-13 22:33 | UNSTABLE | 162 | 6 | 2 |   |
| 1411 | Timer | 8.4.0.2159 | 2026-10-14 22:00 | 2026-10-14 22:32 | UNSTABLE | 164 | 4 | 2 |   |
| 1412 | Timer | 8.4.0.2160 | 2026-10-15 22:00 | 2026-10-15 22:32 | SUCCESS | 168 | 0 | 2 |   |
| 1413 | Timer | 8.4.0.2161 | 2026-10-16 22:00 | 2026-10-16 22:41 | UNSTABLE | 166 | 2 | 2 |   |
| 1414 | Timer | 8.4.0.2162 | 2026-10-19 22:00 | 2026-10-19 22:34 | SUCCESS | 168 | 0 | 2 |   |
| 1415 | Timer | 8.4.0.2163 | 2026-10-20 22:00 | 2026-10-20 22:32 | SUCCESS | 168 | 0 | 2 |   |
| 1416 | Timer | 8.4.0.2164 | 2026-10-21 22:00 | 2026-10-21 22:33 | UNSTABLE | 153 | 15 | 2 | sftp stub down |
| 1417 | Manual | 8.4.0.2164 | 2026-10-22 08:50 | 2026-10-22 09:23 | SUCCESS | 168 | 0 | 2 |   |
| 1418 | Timer | 8.4.0.2165 | 2026-10-22 22:00 | 2026-10-22 22:33 | SUCCESS | 168 | 0 | 2 |   |
| 1419 | Timer | 8.4.0.2166 | 2026-10-23 22:00 | 2026-10-23 22:46 | UNSTABLE | 165 | 3 | 2 |   |
| 1420 | Timer | 8.5.0.2167 | 2026-10-26 22:00 | 2026-10-26 22:34 | UNSTABLE | 161 | 7 | 2 | sign-in page changed |
| 1421 | Timer | 8.5.0.2168 | 2026-10-27 22:00 | 2026-10-27 22:34 | UNSTABLE | 162 | 6 | 2 |   |
| 1422 | Timer | 8.5.0.2169 | 2026-10-28 22:00 | 2026-10-28 22:35 | UNSTABLE | 161 | 7 | 2 |   |
| 1423 | Timer | 8.5.0.2170 | 2026-10-29 22:00 | 2026-10-29 22:34 | UNSTABLE | 162 | 6 | 2 |   |
| 1424 | Timer | 8.5.0.2171 | 2026-10-30 22:00 | 2026-10-30 22:45 | UNSTABLE | 159 | 9 | 2 |   |
| 1425 | Timer | 8.5.0.2172 | 2026-11-02 22:00 | 2026-11-02 22:33 | SUCCESS | 168 | 0 | 2 |   |
| 1426 | Timer | 8.5.0.2173 | 2026-11-03 22:00 | 2026-11-03 22:23 | ABORTED | 59 | 2 | 0 | Jenkins restarted itself for a patch mid run. reran a.m. - SF |
| 1427 | Manual | 8.5.0.2173 | 2026-11-04 07:55 | 2026-11-04 08:27 | SUCCESS | 168 | 0 | 2 |   |
| 1428 | Timer | 8.5.0.2174 | 2026-11-04 22:00 | 2026-11-04 22:34 | UNSTABLE | 167 | 1 | 2 |   |
| 1429 | Timer | 8.5.0.2175 | 2026-11-05 22:00 | 2026-11-05 22:34 | UNSTABLE | 167 | 1 | 2 |   |
| 1430 | Timer | 8.5.0.2176 | 2026-11-06 22:00 | 2026-11-06 22:46 | UNSTABLE | 166 | 2 | 2 |   |
| 1431 | Timer | 8.5.0.2177 | 2026-11-09 22:00 | 2026-11-09 22:33 | UNSTABLE | 167 | 1 | 2 |   |
| 1432 | Timer | 8.5.0.2178 | 2026-11-10 22:00 | 2026-11-10 22:32 | UNSTABLE | 165 | 3 | 2 |   |
| 1433 | Timer | 8.5.0.2179 | 2026-11-11 22:00 | 2026-11-11 22:33 | UNSTABLE | 165 | 3 | 2 |   |
| 1434 | Timer | 8.5.0.2179 | 2026-11-12 22:00 | 2026-11-12 22:34 | UNSTABLE | 165 | 3 | 2 | GL, ticket in |
| 1435 | Timer | 8.5.0.2180 | 2026-11-13 22:00 | 2026-11-13 22:41 | UNSTABLE | 164 | 4 | 2 |   |
| 1436 | Timer | 8.5.0.2181 | 2026-11-16 22:00 | 2026-11-16 22:32 | UNSTABLE | 170 | 2 | 2 | GL again |
| 1437 | Timer | 8.5.0.2182 | 2026-11-17 22:00 | 2026-11-17 22:29 | UNSTABLE | 141 | 31 | 2 | qa2 portal cert expired, renewed 8 am - SF |
| 1438 | Manual | 8.5.0.2182 | 2026-11-18 09:10 | 2026-11-18 09:43 | UNSTABLE | 170 | 2 | 2 |   |
| 1439 | Timer | 8.5.0.2183 | 2026-11-18 22:00 | 2026-11-18 22:33 | UNSTABLE | 170 | 2 | 2 |   |
| 1440 | Timer | 8.5.0.2184 | 2026-11-19 22:00 | 2026-11-19 22:34 | UNSTABLE | 169 | 3 | 2 |   |
| 1441 | Timer | 8.5.0.2185 | 2026-11-20 22:00 | 2026-11-20 22:41 | UNSTABLE | 167 | 5 | 2 | GL + usual |
| 1442 | Timer | 8.5.0.2186 | 2026-11-23 22:00 | 2026-11-23 22:33 | UNSTABLE | 169 | 3 | 2 |   |
| 1443 | Timer | 8.5.0.2187 | 2026-11-24 22:00 | 2026-11-24 22:33 | UNSTABLE | 169 | 3 | 2 | usual suspects |
| 1444 | Timer | 8.5.0.2187 | 2026-11-25 22:00 | 2026-11-25 22:33 | UNSTABLE | 169 | 3 | 2 |   |
| 1445 | Timer | 8.5.0.2188 | 2026-11-30 22:00 | 2026-11-30 22:34 | UNSTABLE | 168 | 4 | 2 |   |
| 1446 | Timer | 8.5.0.2189 | 2026-12-01 22:00 | 2026-12-01 22:34 | UNSTABLE | 169 | 3 | 2 |   |

… (3 more rows in the original file)

## test\_catalog.xlsx

[Open the file](inputs/test_catalog.xlsx) · Excel workbook, 16 KB

**Sheet: Catalog**

| Test ID | Former ID | Title | Suite | Type | Owning lead | Added | Status | Status since | Note |
|---|---|---|---|---|---|---|---|---|---|
| MTR-101 |   | Import Neptune N\_SIGHT read file, clean | Meter Reads | API | Jerry Weaver | 2024-08-12 | Active |   |   |
| MTR-102 |   | Import Itron FCS read file, clean | Meter Reads | API | Jerry Weaver | 2023-07-25 | Active |   |   |
| MTR-104 |   | Import Badger CSV read file, clean | Meter Reads | API | Jerry Weaver | 2023-07-02 | Active |   |   |
| MTR-105 |   | Reject read file with bad header | Meter Reads | API | Jerry Weaver | 2023-08-23 | Active |   |   |
| MTR-107 |   | Reject duplicate read file | Meter Reads | API | Jerry Weaver | 2023-03-08 | Active |   |   |
| MTR-108 |   | Read file with unknown meter IDs goes to exceptions | Meter Reads | API | Jerry Weaver | 2024-11-24 | Active |   |   |
| MTR-110 |   | High/low read check flags exceptions | Meter Reads | API | Jerry Weaver | 2023-09-19 | Active |   |   |
| MTR-112 |   | Drop-folder watcher picks up new read file | Meter Reads | API | Jerry Weaver | 2023-12-18 | Active |   |   |
| MTR-113 |   | Read rollover on 6-digit register | Meter Reads | API | Jerry Weaver | 2023-08-14 | Active |   |   |
| MTR-115 |   | Zero consumption flagged after 2 periods | Meter Reads | API | Jerry Weaver | 2024-01-17 | Active |   |   |
| MTR-116 |   | Estimated read when no actual | Meter Reads | API | Jerry Weaver | 2022-12-13 | Active |   |   |
| MTR-118 |   | Back-out of estimated read | Meter Reads | API | Jerry Weaver | 2022-11-02 | Active |   |   |
| MTR-119 |   | Manual read entry and edit | Meter Reads | API | Jerry Weaver | 2023-03-18 | Active |   |   |
| MTR-121 |   | Meter change-out mid-period, two reads | Meter Reads | API | Jerry Weaver | 2025-08-26 | Active |   |   |
| MTR-123 |   | Compound meter high/low registers sum | Meter Reads | API | Jerry Weaver | 2022-05-23 | Active |   |   |
| MTR-124 |   | Reclaimed water meter read import | Meter Reads | API | Jerry Weaver | 2025-01-15 | Active |   |   |
| MTR-126 |   | Read import of 12k meters (batch) | Meter Reads | Batch | Jerry Weaver | 2023-04-25 | Active |   |   |
| MTR-128 |   | Export read route to handheld | Meter Reads | API | Jerry Weaver | 2023-05-15 | Active |   |   |
| MTR-131 |   | Negative consumption goes to review | Meter Reads | API | Jerry Weaver | 2023-11-14 | Active |   |   |
| MTR-133 |   | Leak flag from AMI interval data | Meter Reads | API | Jerry Weaver | 2025-12-04 | Active |   |   |
| MTR-134 |   | Import Sensus legacy read file | Meter Reads | API | Jerry Weaver | 2022-06-25 | Retired | 2026-10-05 | Last Sensus legacy customer converted |
| RATE-151 |   | Residential base charge by meter size | Rate Engine | API | Liam Ivanova | 2024-01-21 | Active |   |   |
| RATE-152 |   | Residential tier 1 only | Rate Engine | API | Liam Ivanova | 2024-04-08 | Active |   |   |
| RATE-153 |   | Residential tiers 1-2 split | Rate Engine | API | Liam Ivanova | 2023-12-23 | Active |   |   |
| RATE-154 |   | Residential tiers 1-3 split | Rate Engine | API | Liam Ivanova | 2023-10-24 | Active |   |   |
| RATE-155 |   | Residential tier 4 conservation rate | Rate Engine | API | Liam Ivanova | 2022-07-24 | Active |   |   |
| RATE-157 |   | Commercial uniform rate | Rate Engine | API | Liam Ivanova | 2024-05-14 | Active |   |   |
| RATE-158 |   | Multi-family per-unit tier allowance | Rate Engine | API | Liam Ivanova | 2023-05-08 | Active |   |   |
| RATE-160 |   | Irrigation-only meter tiers | Rate Engine | API | Liam Ivanova | 2022-11-01 | Active |   |   |
| RATE-161 |   | Sewer capped at 8 kgal | Rate Engine | API | Liam Ivanova | 2025-04-14 | Active |   |   |
| RATE-162 |   | Sewer winter average | Rate Engine | API | Liam Ivanova | 2023-03-24 | Active |   |   |
| RATE-164 |   | Reclaimed flat rate | Rate Engine | API | Liam Ivanova | 2023-12-01 | Active |   |   |
| RATE-165 |   | Outside-city 25% surcharge | Rate Engine | API | Liam Ivanova | 2024-03-15 | Active |   |   |
| RATE-167 |   | Rate change mid-period proration | Rate Engine | API | Liam Ivanova | 2023-08-10 | Active |   |   |
| RATE-168 |   | Utility tax on water only | Rate Engine | API | Liam Ivanova | 2025-09-26 | Active |   |   |
| RATE-170 |   | Tax-exempt account | Rate Engine | API | Liam Ivanova | 2022-06-06 | Active |   |   |
| RATE-172 |   | Fuel/pass-through adjustment | Rate Engine | API | Liam Ivanova | 2024-04-26 | Active |   |   |
| RATE-173 |   | Leak adjustment recalculation | Rate Engine | API | Liam Ivanova | 2025-07-03 | Active |   |   |
| RATE-175 |   | Senior discount | Rate Engine | API | Liam Ivanova | 2022-10-16 | Active |   |   |
| RATE-177 |   | Stormwater ERU charge | Rate Engine | API | Liam Ivanova | 2023-05-17 | Active |   |   |
| RATE-178 |   | Stormwater ERU credit for on-site retention | Rate Engine | API | Liam Ivanova | 2022-05-03 | Active |   |   |
| RATE-180 |   | Stormwater tier by impervious area | Rate Engine | API | Liam Ivanova | 2026-11-16 | Active |   |   |
| RATE-181 |   | Stormwater rate change mid-period | Rate Engine | API | Liam Ivanova | 2026-11-16 | Active |   |   |
| BILL-201 |   | Create billing cycle | Billing | Batch | Liam Ivanova | 2025-02-01 | Active |   |   |
| BILL-202 |   | Pre-bill edit list | Billing | API | Liam Ivanova | 2022-11-10 | Active |   |   |
| BILL-204 |   | Full cycle billing run, 12k accounts | Billing | Batch | Liam Ivanova | 2022-11-09 | Active |   |   |
| BILL-205 |   | Bill single account | Billing | API | Liam Ivanova | 2025-01-23 | Active |   |   |
| BILL-207 |   | Cancel and rebill | Billing | API | Liam Ivanova | 2024-01-02 | Active |   |   |
| BILL-209 |   | Multi-cycle billing run, 3 cycles | Billing | Batch | Liam Ivanova | 2025-01-15 | Active |   |   |
| BILL-210 |   | Final bill on move-out | Billing | API | Liam Ivanova | 2023-04-17 | Active |   |   |
| BILL-212 |   | First bill on move-in | Billing | API | Liam Ivanova | 2022-05-13 | Active |   |   |
| BILL-213 |   | Prorate short period | Billing | API | Liam Ivanova | 2022-03-20 | Active |   |   |
| BILL-215 |   | Prorate long period | Billing | API | Liam Ivanova | 2023-06-27 | Active |   |   |
| BILL-216 |   | Budget billing true-up | Billing | API | Liam Ivanova | 2022-02-06 | Active |   |   |
| BILL-218 |   | Balance forward | Billing | API | Liam Ivanova | 2022-04-12 | Active |   |   |
| BILL-220 |   | Bill message by cycle | Billing | API | Liam Ivanova | 2024-02-07 | Active |   |   |
| BILL-221 |   | Bill print file (PDF) generated | Billing | API | Liam Ivanova | 2024-01-08 | Active |   |   |
| BILL-223 |   | E-bill only account not in print file | Billing | API | Liam Ivanova | 2023-11-10 | Active |   |   |
| BILL-224 |   | Master/sub account summary bill | Billing | API | Liam Ivanova | 2024-06-25 | Active |   |   |

… (117 more rows in the original file)

## wiki\_history\_review.docx

[Open the file](inputs/wiki_history_review.docx) · Word document, 38 KB

QA wiki. Owner: Christine Soto. Last edited 2026-09-16 by Alexis Payne.

#### What we run

Headwater CIS regression, Jenkins job hcis-nightly, against main on QA2. Starts at 22:00 Eastern, Monday to Friday. Four workers in parallel. A test that fails is run again once, straight away, in the same run; attempt 2 in the results is that second try. A night is red (UNSTABLE in Jenkins) if any test is still failing after the second try. All QA2 servers are set to UTC.

When a night is lost, Shirley or whoever is in first starts the job by hand the next morning on the same build. Those show as Manual in the run log.

#### When we review

Once a quarter, about 12 weeks of nights at a time. The review sorts out why tests failed and settles what gets fixed, what gets a ticket and what gets quarantined.

#### How we count

- **Scheduled nights only.** Manual runs are left out of every count. Use them as evidence: same build, different night.

- **Invalid nights.** A night that was aborted, or where 25% or more of the tests that ran were still failing after the second try, is invalid. List it, then leave it out of all rates and red-night counts.

- **Partial outages.** If something shared goes down and takes a group of tests with it, the night still counts. Take that night out for the tests it hit. If it made the night red, the night stays red, with environment as the reason.

- **First-try pass rate.** Attempt 1 passes divided by attempt 1 results, skips left out, over valid nights.

- **Flake rate.** Nights the test flaked divided by valid nights it ran. If the trouble began partway through the period, show the rate since it began as well.

- **Renamed tests.** Same steps under a new ID is one test with one history.

#### Why a test failed

| Cause            | What it looks like                                                                                                                                                                                                             |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Product          | The application is wrong. Fails on both tries, night after night, starting from a build.                                                                                                                                       |
| Test out of date | The application changed on purpose and the test did not keep up.                                                                                                                                                               |
| Environment      | The failure follows QA2, Jenkins or the schedule, whatever the build or the test.                                                                                                                                              |
| Flaky            | Passes and fails on the same build with nothing changed. It usually passes on the second try. A flaky test will sometimes fail both; if it is the same error as its other flakes and it clears by itself, it is still a flake. |

#### What we do about it

- **5% or more.** A flaky test at 5% or over for the period goes on the fix list, unless it has already been fixed. Under 5% we watch it.

- **Quarantine.** Flaked on 4 or more of its last 20 valid nights: propose it for quarantine. The owning lead has to agree. A quarantined test stays on the fix list.

- **Product failures.** Every one needs a ticket.

#### Past reviews

| Period                       | Scheduled nights | Invalid | Red nights | First-try pass rate | Flaky tests at 5% or more |
|------------------------------|------------------|---------|------------|---------------------|---------------------------|
| Dec 15, 2025 to Mar 20, 2026 | 66               | 1       | 19 of 65   | 99.2%               | 6                         |
| Mar 23 to Jun 12, 2026       | 59               | 1       | 21 of 58   | 98.9%               | 7                         |
| Jun 15 to Sep 11, 2026       | 63               | 2       | 27 of 61   | 98.6%               | 10                        |

#### Dates

8.4: branch cut Oct 23, general release Nov 5. 8.5: code freeze Jan 15, general release Feb 4. The nightly always follows main.
