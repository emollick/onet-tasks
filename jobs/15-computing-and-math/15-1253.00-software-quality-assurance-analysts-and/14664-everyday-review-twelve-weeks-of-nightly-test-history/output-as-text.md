# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Nightly\_history\_review\_2026-09-14\_to\_12-04.xlsx

[Open the file](output/Nightly_history_review_2026-09-14_to_12-04.xlsx) · Excel workbook, 98 KB

**Sheet: Summary**

| Nightly history review, Sep 14 to Dec 4, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Headwater CIS regression (hcis-nightly) on QA2. Counted by the rules on the QA wiki page. Failures that were still open are as of Dec 4. |   |   |   |   |   |   |
| • Of 56 valid nights, 47 were red. With every flaky test taken out, 38 would still have been red. |   |   |   |   |   |   |
| • Something we broke was in 32 of the 47, flaky tests in 22, QA2 in 13. Some nights had more than one reason. |   |   |   |   |   |   |
| • Every valid night since Nov 4 has been red (21 in a row). The billing journal bug alone has kept it red since Nov 10. |   |   |   |   |   |   |
| • The autopay enrolment bug (PORT-627, since Nov 19) has no ticket. It looks like the old portal flake but is not. |   |   |   |   |   |   |
| • Flaky tests at 5% or more went from 10 to 16. Six of the 16 started with one portal change on Oct 13. One (MTR-112) is already fixed, which leaves 15 to fix. |   |   |   |   |   |   |
| Against earlier quarters (wiki columns, plus % red) |   |   |   |   |   |   |
| Period | Scheduled nights | Invalid | Red nights | % red | First-try pass rate | Flaky tests at 5% or more |
| Dec 15, 2025 to Mar 20, 2026 | 66 | 1 | 19 of 65 | 0.2923 | 0.992 | 6 |
| Mar 23 to Jun 12, 2026 | 59 | 1 | 21 of 58 | 0.3621 | 0.989 | 7 |
| Jun 15 to Sep 11, 2026 | 63 | 2 | 27 of 61 | 0.4426 | 0.986 | 10 |
| Sep 14 to Dec 4, 2026 | 58 | 2 | 47 of 56 | 0.8393 | 0.9723 | 16 |
| Why the red nights were red |   |   |   |   |   |   |
| Reason | Red nights it was in | Only reason | Share of red nights |   |   |   |
| We broke something | 32 | 15 | 0.6809 |   |   |   |
| product bug | 27 | 13 | 0.5745 |   |   |   |
| test not updated after a change | 5 | 2 | 0.1064 |   |   |   |
| Environment (QA2, Jenkins, schedule) | 13 | 5 | 0.2766 |   |   |   |
| Flaky tests | 22 | 9 | 0.4681 |   |   |   |
| More than one of the three |   | 18 |   |   |   |   |
| Where to look |   |   |   |   |   |   |
| Tests | Every test that failed: how often, when, why, what to do. Filter by Lead or Act?. |   |   |   |   |   |
| Nights | Night by night: red or green, what was behind it, the tests still failing. |   |   |   |   |   |
| Grid | The same on one picture: tests down, nights across. |   |   |   |   |   |
| Actions | What to fix, in order, with the gain from each. Quarantine proposals. |   |   |   |   |   |
| Tickets | Tickets to raise, change or reopen, with draft text. |   |   |   |   |   |
| Trend | Week by week and four weeks at a time. |   |   |   |   |   |
| Failure log | Each first-try failure with its error and cause. The counts are built from this. |   |   |   |   |   |
| How counted | Rules used, and the judgment calls to check. |   |   |   |   |   |

**Sheet: Tests**

| Every test that failed on a valid night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per test and problem. Filter by Lead for your own tests, or by Act? for what still needs work. Invalid nights and manual runs are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Former ID | Title | Suite | Lead | Cause | Problem | Act? | Nights failed | Still failing after second try | Passed on second try | Valid nights it ran | % of nights | First failure | Last failure | Nights run from first failure to fix or Dec 4 |
| GL-803 |   | Billing journal by fund | GL Export | Liam Ivanova | Product | Billing journal out of balance | Yes | 17 | 17 | 0 | 56 | 0.3036 | 2026-11-10 | 2026-12-04 | 17 |
| GL-805 |   | Billing journal, multi-fund account | GL Export | Liam Ivanova | Product | Billing journal out of balance | Yes | 17 | 17 | 0 | 56 | 0.3036 | 2026-11-10 | 2026-12-04 | 17 |
| PORT-627 |   | Enrol in autopay | Customer Portal | Martha Baker | Product | Autopay enrolment stays PENDING | Yes | 10 | 10 | 0 | 55 | 0.1818 | 2026-11-19 | 2026-12-04 | 10 |
| BILL-204 |   | Full cycle billing run, 12k accounts | Billing | Liam Ivanova | Environment | Friday database backup collides with the nightly | Yes | 9 | 7 | 2 | 56 | 0.1607 | 2026-10-02 | 2026-12-04 | 43 |
| BILL-209 |   | Multi-cycle billing run, 3 cycles | Billing | Liam Ivanova | Environment | Friday database backup collides with the nightly | Yes | 8 | 6 | 2 | 56 | 0.1429 | 2026-10-09 | 2026-12-04 | 38 |
| COLL-530 |   | Delinquency ageing run, all cycles | Collections | Liam Ivanova | Environment | Friday database backup collides with the nightly | Yes | 6 | 3 | 3 | 56 | 0.1071 | 2026-10-02 | 2026-12-04 | 43 |
| RPT-872 |   | Rate revenue proof | Reports | Liam Ivanova | Environment | Friday database backup collides with the nightly | Yes | 5 | 2 | 3 | 56 | 0.0893 | 2026-10-02 | 2026-11-06 | 43 |
| BILL-231 |   | Service period assigned from read date | Billing | Liam Ivanova | Environment | Wrong service period on the last day of the month | Yes | 2 | 2 | 0 | 56 | 0.0357 | 2026-09-30 | 2026-11-30 | 45 |
| PORT-611 |   | Save payment method | Customer Portal | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 9 | 3 | 6 | 55 | 0.1636 | 2026-10-13 | 2026-12-02 | 35 |
| PORT-614 |   | Pay bill with saved card | Customer Portal | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 8 | 1 | 7 | 55 | 0.1455 | 2026-10-13 | 2026-12-01 | 35 |
| PORT-627 |   | Enrol in autopay | Customer Portal | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 7 | 2 | 5 | 55 | 0.1273 | 2026-10-13 | 2026-11-18 | 35 |
| PORT-630 |   | High-usage alert set up | Customer Portal | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 6 | 0 | 6 | 55 | 0.1091 | 2026-10-16 | 2026-12-02 | 32 |
| ACCT-709 | PORT-649 | Change email with confirmation | Portal Account | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 5 | 0 | 5 | 55 | 0.0909 | 2026-10-13 | 2026-12-03 | 35 |
| PORT-619 |   | Enrol in e-bill | Customer Portal | Martha Baker | Flaky | Portal save confirmation slower than the test waits | Yes | 5 | 2 | 3 | 55 | 0.0909 | 2026-10-20 | 2026-11-20 | 30 |
| SVC-409 |   | Turn-on order, new customer | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Yes | 11 | 3 | 8 | 56 | 0.1964 | 2026-09-16 | 2026-12-03 | 54 |
| SVC-422 |   | Re-read order updates account | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Yes | 8 | 3 | 5 | 56 | 0.1429 | 2026-09-14 | 2026-11-25 | 56 |
| SVC-415 |   | Reschedule order | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Yes | 6 | 2 | 4 | 17 | 0.3529 | 2026-09-21 | 2026-10-07 | 12 |
| PAY-301 |   | Card payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Yes | 8 | 2 | 6 | 56 | 0.1429 | 2026-09-15 | 2026-11-12 | 55 |
| PAY-305 |   | Card refund to original card | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Yes | 6 | 1 | 5 | 56 | 0.1071 | 2026-09-18 | 2026-11-24 | 52 |
| PAY-303 |   | ACH payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Yes | 5 | 2 | 3 | 56 | 0.0893 | 2026-09-17 | 2026-11-19 | 53 |
| ACCT-712 | PORT-651 | Change mailing address, suggested address | Portal Account | Martha Baker | Flaky | Suggested-address list redraws before the click | Yes | 7 | 2 | 5 | 55 | 0.1273 | 2026-09-17 | 2026-12-04 | 52 |
| ADM-921 |   | Idle session ends after 15 min | Admin &amp; Security | Jerry Weaver | Flaky | Idle session ends a few minutes late | Yes | 4 | 2 | 2 | 56 | 0.0714 | 2026-09-29 | 2026-11-30 | 46 |
| RPT-858 |   | Bill PDF layout compare, residential | Reports | Liam Ivanova | Flaky | Bill layout compare just over its limit | Yes | 5 | 0 | 5 | 56 | 0.0893 | 2026-09-28 | 2026-11-19 | 47 |
| MTR-112 |   | Drop-folder watcher picks up new read file | Meter Reads | Jerry Weaver | Flaky | Drop-folder test waited 10 s, folder is polled every 15 s | No | 9 | 1 | 8 | 55 | 0.1636 | 2026-09-14 | 2026-10-28 | 31 |
| PAY-315 |   | Late fee after grace period | Payments | Martha Baker | Product | Late fee posted inside the grace period | No | 3 | 3 | 0 | 56 | 0.0536 | 2026-09-21 | 2026-09-23 | 3 |
| RATE-153 |   | Residential tiers 1-2 split | Rate Engine | Liam Ivanova | Product | Tiered bills off by 1 to 3 cents | No | 7 | 7 | 0 | 56 | 0.125 | 2026-10-06 | 2026-10-14 | 7 |
| RATE-154 |   | Residential tiers 1-3 split | Rate Engine | Liam Ivanova | Product | Tiered bills off by 1 to 3 cents | No | 7 | 7 | 0 | 56 | 0.125 | 2026-10-06 | 2026-10-14 | 7 |
| RATE-158 |   | Multi-family per-unit tier allowance | Rate Engine | Liam Ivanova | Product | Tiered bills off by 1 to 3 cents | No | 7 | 7 | 0 | 56 | 0.125 | 2026-10-06 | 2026-10-14 | 7 |
| RATE-165 |   | Outside-city 25% surcharge | Rate Engine | Liam Ivanova | Product | Tiered bills off by 1 to 3 cents | No | 7 | 7 | 0 | 56 | 0.125 | 2026-10-06 | 2026-10-14 | 7 |
| ADM-901 |   | Staff sign-in | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-903 |   | Staff sign-in, bad password lockout | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-905 |   | Role: cashier cannot adjust bills | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-907 |   | Role: billing clerk menu | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-915 |   | Staff password reset | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-923 |   | Role: read-only auditor | Admin &amp; Security | Jerry Weaver | Test out of date | Sign-in tests not updated for the new staff page | No | 5 | 5 | 0 | 56 | 0.0893 | 2026-10-26 | 2026-10-30 | 5 |
| ADM-909 |   | Staff sign-in by SSO | Admin &amp; Security | Jerry Weaver | Flaky | One-off connection or page-load error | Watch | 2 | 0 | 2 | 56 | 0.0357 | 2026-09-25 | 2026-10-26 |   |
| PORT-608 |   | Usage chart, 13 months | Customer Portal | Martha Baker | Flaky | One-off connection or page-load error | Watch | 2 | 0 | 2 | 55 | 0.0364 | 2026-09-18 | 2026-10-09 |   |
| RPT-874 |   | Custom report builder, save and run | Reports | Liam Ivanova | Flaky | One-off connection or page-load error | Watch | 2 | 0 | 2 | 56 | 0.0357 | 2026-11-05 | 2026-11-09 |   |
| SVC-417 |   | Order photos attached | Service Orders | Jerry Weaver | Flaky | One-off connection or page-load error | Watch | 2 | 0 | 2 | 56 | 0.0357 | 2026-10-06 | 2026-10-13 |   |
| ACCT-704 | PORT-645 | Unlink account | Portal Account | Martha Baker | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 55 | 0.0182 | 2026-10-12 | 2026-10-12 |   |
| ADM-927 |   | City logo and address on documents | Admin &amp; Security | Jerry Weaver | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-10-02 | 2026-10-02 |   |
| BILL-221 |   | Bill print file (PDF) generated | Billing | Liam Ivanova | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-10-05 | 2026-10-05 |   |
| COLL-503 |   | Shutoff list by cycle | Collections | Liam Ivanova | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-10-07 | 2026-10-07 |   |
| MTR-133 |   | Leak flag from AMI interval data | Meter Reads | Jerry Weaver | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-11-23 | 2026-11-23 |   |
| PAY-319 |   | Cash drawer open and close | Payments | Martha Baker | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-10-21 | 2026-10-21 |   |
| PORT-607 |   | View bill PDF | Customer Portal | Martha Baker | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 55 | 0.0182 | 2026-11-20 | 2026-11-20 |   |
| PORT-634 |   | Start service request | Customer Portal | Martha Baker | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 55 | 0.0182 | 2026-11-30 | 2026-11-30 |   |
| RPT-866 |   | Scheduled report emailed | Reports | Liam Ivanova | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-12-04 | 2026-12-04 |   |
| SVC-404 |   | Complete order from mobile | Service Orders | Jerry Weaver | Flaky | One-off connection or page-load error | Watch | 1 | 0 | 1 | 56 | 0.0179 | 2026-10-30 | 2026-10-30 |   |
| COLL-521 |   | Send to collection agency file | Collections | Liam Ivanova | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| GL-809 |   | Export to Tyler Munis format | GL Export | Liam Ivanova | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| GL-811 |   | Export to Central Square format | GL Export | Liam Ivanova | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| MTR-101 |   | Import Neptune N\_SIGHT read file, clean | Meter Reads | Jerry Weaver | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| MTR-102 |   | Import Itron FCS read file, clean | Meter Reads | Jerry Weaver | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| MTR-104 |   | Import Badger CSV read file, clean | Meter Reads | Jerry Weaver | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| MTR-105 |   | Reject read file with bad header | Meter Reads | Jerry Weaver | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |
| MTR-107 |   | Reject duplicate read file | Meter Reads | Jerry Weaver | Environment | Outage: sftp-stub down 10/21 | No | 1 | 1 | 0 | 55 |   | 2026-10-21 | 2026-10-21 |   |

… (36 more rows and more columns in the original file)

**Sheet: Nights**

| Night by night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 58 scheduled nights, the 4 manual reruns and the 2 nights the timer was off. Numbers in columns I to P count from the Failure log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | Day | Run | Trigger | Build | Same build as run before? | Counted? | Red or green | Failed first try | Still failing: product | Still failing: test out of date | Still failing: environment | Still failing: flaky | Still failing: total | Passed on second try | Left out of rates (outage) |
| 2026-09-14 | Mon | 1388 | Timer | 8.4.0.2138 |   | Valid | Red | 2 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 2026-09-15 | Tue | 1389 | Timer | 8.4.0.2139 |   | Valid | Green | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-09-16 | Wed | 1390 | Timer | 8.4.0.2140 |   | Valid | Red | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| 2026-09-17 | Thu | 1391 | Timer | 8.4.0.2141 |   | Valid | Red | 3 | 0 | 0 | 0 | 1 | 1 | 2 | 0 |
| 2026-09-18 | Fri | 1392 | Timer | 8.4.0.2142 |   | Valid | Green | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| 2026-09-21 | Mon | 1393 | Timer | 8.4.0.2143 |   | Valid | Red | 3 | 1 | 0 | 0 | 0 | 1 | 2 | 0 |
| 2026-09-22 | Tue | 1394 | Timer | 8.4.0.2144 |   | Valid | Red | 4 | 1 | 0 | 0 | 1 | 2 | 2 | 0 |
| 2026-09-23 | Wed | 1395 | Timer | 8.4.0.2145 |   | Valid | Red | 5 | 1 | 0 | 0 | 0 | 1 | 4 | 0 |
| 2026-09-24 | Thu | 1396 | Timer | 8.4.0.2146 |   | Invalid | - | 157 | 0 | 0 | 157 | 0 | 157 | 0 | 157 |
| 2026-09-25 | Fri | 1397 | Manual | 8.4.0.2146 | Yes | Manual | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-25 | Fri | 1398 | Timer | 8.4.0.2147 |   | Valid | Green | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-09-28 | Mon | 1399 | Timer | 8.4.0.2148 |   | Valid | Red | 4 | 0 | 0 | 0 | 1 | 1 | 3 | 0 |
| 2026-09-29 | Tue | 1400 | Timer | 8.4.0.2148 | Yes | Valid | Red | 3 | 0 | 0 | 0 | 2 | 2 | 1 | 0 |
| 2026-09-30 | Wed | 1401 | Timer | 8.4.0.2149 |   | Valid | Red | 4 | 0 | 0 | 1 | 0 | 1 | 3 | 0 |
| 2026-10-01 | Thu | 1402 | Timer | 8.4.0.2150 |   | Valid | Red | 5 | 0 | 0 | 0 | 2 | 2 | 3 | 0 |
| 2026-10-02 | Fri | 1403 | Timer | 8.4.0.2151 |   | Valid | Red | 4 | 0 | 0 | 2 | 0 | 2 | 2 | 0 |
| 2026-10-05 | Mon | 1404 | Timer | 8.4.0.2152 |   | Valid | Green | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| 2026-10-06 | Tue | 1405 | Timer | 8.4.0.2153 |   | Valid | Red | 6 | 4 | 0 | 0 | 1 | 5 | 1 | 0 |
| 2026-10-07 | Wed | 1406 | Timer | 8.4.0.2154 |   | Valid | Red | 8 | 4 | 0 | 0 | 1 | 5 | 3 | 0 |
| 2026-10-08 | Thu | 1407 | Timer | 8.4.0.2155 |   | Valid | Red | 6 | 4 | 0 | 0 | 0 | 4 | 2 | 0 |
| 2026-10-09 | Fri | 1408 | Timer | 8.4.0.2156 |   | Valid | Red | 9 | 4 | 0 | 3 | 0 | 7 | 2 | 0 |
| 2026-10-12 | Mon | 1409 | Timer | 8.4.0.2157 |   | Valid | Red | 6 | 4 | 0 | 0 | 0 | 4 | 2 | 0 |
| 2026-10-13 | Tue | 1410 | Timer | 8.4.0.2158 |   | Valid | Red | 9 | 4 | 0 | 0 | 2 | 6 | 3 | 0 |
| 2026-10-14 | Wed | 1411 | Timer | 8.4.0.2159 |   | Valid | Red | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 |
| 2026-10-15 | Thu | 1412 | Timer | 8.4.0.2160 |   | Valid | Green | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-10-16 | Fri | 1413 | Timer | 8.4.0.2161 |   | Valid | Red | 5 | 0 | 0 | 2 | 0 | 2 | 3 | 0 |
| 2026-10-19 | Mon | 1414 | Timer | 8.4.0.2162 |   | Valid | Green | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| 2026-10-20 | Tue | 1415 | Timer | 8.4.0.2163 |   | Valid | Green | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-10-21 | Wed | 1416 | Timer | 8.4.0.2164 |   | Valid | Red | 18 | 0 | 0 | 15 | 0 | 15 | 3 | 15 |
| 2026-10-22 | Thu | 1417 | Manual | 8.4.0.2164 | Yes | Manual | - | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-10-22 | Thu | 1418 | Timer | 8.4.0.2165 |   | Valid | Green | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| 2026-10-23 | Fri | 1419 | Timer | 8.4.0.2166 |   | Valid | Red | 7 | 0 | 0 | 2 | 1 | 3 | 4 | 0 |
| 2026-10-26 | Mon | 1420 | Timer | 8.5.0.2167 |   | Valid | Red | 8 | 0 | 6 | 0 | 1 | 7 | 1 | 0 |
| 2026-10-27 | Tue | 1421 | Timer | 8.5.0.2168 |   | Valid | Red | 6 | 0 | 6 | 0 | 0 | 6 | 0 | 0 |
| 2026-10-28 | Wed | 1422 | Timer | 8.5.0.2169 |   | Valid | Red | 9 | 0 | 6 | 0 | 1 | 7 | 2 | 0 |
| 2026-10-29 | Thu | 1423 | Timer | 8.5.0.2170 |   | Valid | Red | 9 | 0 | 6 | 0 | 0 | 6 | 3 | 0 |
| 2026-10-30 | Fri | 1424 | Timer | 8.5.0.2171 |   | Valid | Red | 15 | 0 | 6 | 1 | 2 | 9 | 6 | 0 |
| 2026-11-02 | Mon | 1425 | Timer | 8.5.0.2172 |   | Valid | Green | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| 2026-11-03 | Tue | 1426 | Timer | 8.5.0.2173 |   | Invalid | - | 2 | 0 | 0 | 2 | 0 | 2 | 0 | 2 |
| 2026-11-04 | Wed | 1427 | Manual | 8.5.0.2173 | Yes | Manual | - | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-11-04 | Wed | 1428 | Timer | 8.5.0.2174 |   | Valid | Red | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| 2026-11-05 | Thu | 1429 | Timer | 8.5.0.2175 |   | Valid | Red | 3 | 0 | 0 | 0 | 1 | 1 | 2 | 0 |
| 2026-11-06 | Fri | 1430 | Timer | 8.5.0.2176 |   | Valid | Red | 6 | 0 | 0 | 2 | 0 | 2 | 4 | 0 |
| 2026-11-09 | Mon | 1431 | Timer | 8.5.0.2177 |   | Valid | Red | 4 | 0 | 0 | 0 | 1 | 1 | 3 | 0 |
| 2026-11-10 | Tue | 1432 | Timer | 8.5.0.2178 |   | Valid | Red | 3 | 2 | 0 | 0 | 1 | 3 | 0 | 0 |
| 2026-11-11 | Wed | 1433 | Timer | 8.5.0.2179 |   | Valid | Red | 3 | 2 | 0 | 0 | 1 | 3 | 0 | 0 |
| 2026-11-12 | Thu | 1434 | Timer | 8.5.0.2179 | Yes | Valid | Red | 5 | 2 | 0 | 0 | 1 | 3 | 2 | 0 |
| 2026-11-13 | Fri | 1435 | Timer | 8.5.0.2180 |   | Valid | Red | 5 | 2 | 0 | 2 | 0 | 4 | 1 | 0 |
| 2026-11-16 | Mon | 1436 | Timer | 8.5.0.2181 |   | Valid | Red | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-11-17 | Tue | 1437 | Timer | 8.5.0.2182 |   | Valid | Red | 32 | 2 | 0 | 29 | 0 | 31 | 1 | 29 |
| 2026-11-18 | Wed | 1438 | Manual | 8.5.0.2182 | Yes | Manual | - | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2026-11-18 | Wed | 1439 | Timer | 8.5.0.2183 |   | Valid | Red | 3 | 2 | 0 | 0 | 0 | 2 | 1 | 0 |
| 2026-11-19 | Thu | 1440 | Timer | 8.5.0.2184 |   | Valid | Red | 6 | 3 | 0 | 0 | 0 | 3 | 3 | 0 |
| 2026-11-20 | Fri | 1441 | Timer | 8.5.0.2185 |   | Valid | Red | 7 | 3 | 0 | 2 | 0 | 5 | 2 | 0 |
| 2026-11-23 | Mon | 1442 | Timer | 8.5.0.2186 |   | Valid | Red | 4 | 3 | 0 | 0 | 0 | 3 | 1 | 0 |
| 2026-11-24 | Tue | 1443 | Timer | 8.5.0.2187 |   | Valid | Red | 6 | 3 | 0 | 0 | 0 | 3 | 3 | 0 |
| 2026-11-25 | Wed | 1444 | Timer | 8.5.0.2187 | Yes | Valid | Red | 6 | 3 | 0 | 0 | 0 | 3 | 3 | 0 |

… (7 more rows and more columns in the original file)

**Sheet: Grid**

| Test by night grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X = still failing after the second try. o = failed, then passed on the second try. Color is the cause. Dot = passed. Blank = did not run. Grey columns are invalid nights. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | M | T | W | T | F | M | T | W | T | F | M | T | W |
| Test ID | Lead | Title | Sep 14 | Sep 15 | Sep 16 | Sep 17 | Sep 18 | Sep 21 | Sep 22 | Sep 23 | Sep 24 | Sep 25 | Sep 28 | Sep 29 | Sep 30 |
| GL-803 | Liam Ivanova | Billing journal by fund | · | · | · | · | · | · | · | · |   | · | · | · | · |
| GL-805 | Liam Ivanova | Billing journal, multi-fund account | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-627 | Martha Baker | Enrol in autopay | · | · | · | · | · | · | · | · |   | · | · | · | · |
| BILL-204 | Liam Ivanova | Full cycle billing run, 12k accounts | · | · | · | · | · | · | · | · |   | · | · | · | · |
| BILL-209 | Liam Ivanova | Multi-cycle billing run, 3 cycles | · | · | · | · | · | · | · | · |   | · | · | · | · |
| COLL-530 | Liam Ivanova | Delinquency ageing run, all cycles | · | · | · | · | · | · | · | · |   | · | · | · | · |
| RPT-872 | Liam Ivanova | Rate revenue proof | · | · | · | · | · | · | · | · |   | · | · | · | · |
| BILL-231 | Liam Ivanova | Service period assigned from read date | · | · | · | · | · | · | · | · |   | · | · | · | X |
| PORT-611 | Martha Baker | Save payment method | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-614 | Martha Baker | Pay bill with saved card | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-630 | Martha Baker | High-usage alert set up | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ACCT-709 | Martha Baker | Change email with confirmation | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-619 | Martha Baker | Enrol in e-bill | · | · | · | · | · | · | · | · |   | · | · | · | · |
| SVC-409 | Jerry Weaver | Turn-on order, new customer | · | · | X | o | · | o | o | · |   | · | · | X | o |
| SVC-422 | Jerry Weaver | Re-read order updates account | X | · | · | · | · | · | · | o |   | · | · | · | · |
| SVC-415 | Jerry Weaver | Reschedule order | · | · | · | · | · | o | · | o |   | · | X | o | · |
| PAY-301 | Martha Baker | Card payment, one-time | · | o | · | · | · | · | · | o |   | · | o | · | · |
| PAY-305 | Martha Baker | Card refund to original card | · | · | · | · | o | · | o | · |   | · | · | · | · |
| PAY-303 | Martha Baker | ACH payment, one-time | · | · | · | X | · | · | · | o |   | · | · | · | o |
| ACCT-712 | Martha Baker | Change mailing address, suggested address | · | · | · | o | · | · | X | · |   | · | · | · | · |
| ADM-921 | Jerry Weaver | Idle session ends after 15 min | · | · | · | · | · | · | · | · |   | · | · | X | · |
| RPT-858 | Liam Ivanova | Bill PDF layout compare, residential | · | · | · | · | · | · | · | · |   | · | o | · | · |
| MTR-112 | Jerry Weaver | Drop-folder watcher picks up new read file | o | · | · | · | · | · | · | · |   | · | o | · | o |
| PAY-315 | Martha Baker | Late fee after grace period | · | · | · | · | · | X | X | X |   | · | · | · | · |
| RATE-153 | Liam Ivanova | Residential tiers 1-2 split | · | · | · | · | · | · | · | · |   | · | · | · | · |
| RATE-154 | Liam Ivanova | Residential tiers 1-3 split | · | · | · | · | · | · | · | · |   | · | · | · | · |
| RATE-158 | Liam Ivanova | Multi-family per-unit tier allowance | · | · | · | · | · | · | · | · |   | · | · | · | · |
| RATE-165 | Liam Ivanova | Outside-city 25% surcharge | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-901 | Jerry Weaver | Staff sign-in | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-903 | Jerry Weaver | Staff sign-in, bad password lockout | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-905 | Jerry Weaver | Role: cashier cannot adjust bills | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-907 | Jerry Weaver | Role: billing clerk menu | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-915 | Jerry Weaver | Staff password reset | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-923 | Jerry Weaver | Role: read-only auditor | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-909 | Jerry Weaver | Staff sign-in by SSO | · | · | · | · | · | · | · | · |   | o | · | · | · |
| PORT-608 | Martha Baker | Usage chart, 13 months | · | · | · | · | o | · | · | · |   | · | · | · | · |
| RPT-874 | Liam Ivanova | Custom report builder, save and run | · | · | · | · | · | · | · | · |   | · | · | · | · |
| SVC-417 | Jerry Weaver | Order photos attached | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ACCT-704 | Martha Baker | Unlink account | · | · | · | · | · | · | · | · |   | · | · | · | · |
| ADM-927 | Jerry Weaver | City logo and address on documents | · | · | · | · | · | · | · | · |   | · | · | · | · |
| BILL-221 | Liam Ivanova | Bill print file (PDF) generated | · | · | · | · | · | · | · | · |   | · | · | · | · |
| COLL-503 | Liam Ivanova | Shutoff list by cycle | · | · | · | · | · | · | · | · |   | · | · | · | · |
| MTR-133 | Jerry Weaver | Leak flag from AMI interval data | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PAY-319 | Martha Baker | Cash drawer open and close | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-607 | Martha Baker | View bill PDF | · | · | · | · | · | · | · | · |   | · | · | · | · |
| PORT-634 | Martha Baker | Start service request | · | · | · | · | · | · | · | · |   | · | · | · | · |
| RPT-866 | Liam Ivanova | Scheduled report emailed | · | · | · | · | · | · | · | · |   | · | · | · | · |
| SVC-404 | Jerry Weaver | Complete order from mobile | · | · | · | · | · | · | · | · |   | · | · | · | · |
|   | Product |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Test out of date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Environment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Flaky |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 32 tests that failed only because of the 10/21 or 11/17 outage are on the Tests sheet, not here. PORT-627 is two problems: flaky to 11/18, product bug from 11/19. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Actions**

| What to do, in order |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "Red nights left" replays the last 21 valid nights (Nov 4 to Dec 4, all red) as if this fix and every one above it had been in place. |   |   |   |   |   |   |   |   |   |   |   |
| Order | When | What to fix | Cause | Tests | Lead for the tests | What to do | Who acts | Red nights it was in, whole period | First-try failures, whole period | Red nights left of the last 21 | Ticket |
| Now 1 | Before Jan 4 | Billing journal out of balance | Product | GL-803, GL-805 | Liam Ivanova | Fix now. Give HCIS-4527 an assignee and a date before Jan 4. It alone keeps the nightly red. | Liam Ivanova to name an owner | 17 | 34 | 19 | HCIS-4527 (open, unassigned) |
| Now 2 | Ticket by Tue Dec 15, fix before Jan 4 | Autopay enrolment stays PENDING | Product | PORT-627 | Martha Baker | Raise a ticket and fix now. Do not treat it as a flake and do not quarantine it. | QA to raise the ticket, Martha Baker to name an owner | 10 | 10 | 13 | None. Needs one |
| Now 3 | Before Fri Dec 18 | Friday database backup collides with the nightly | Environment | BILL-204, BILL-209, COLL-530, RPT-872 | Liam Ivanova | Start the Friday backup after the nightly ends (it has never run past 22:46 on a Friday), checking first that it still makes the Saturday offsite copy. Do not raise the 600 s limit. | Shirley Flores | 9 | 28 | 10 | None. Needs one |
| Now 4 | Before Thu Dec 31 | Wrong service period on the last day of the month | Environment | BILL-231 | Liam Ivanova | Check what time zone production uses. If UTC: raise it as a product bug. If Eastern: fix the date handling in the test or on QA2. Expect it to fail again Thu Dec 31. | Liam Ivanova (check), Shirley Flores (QA2 clock) | 2 | 2 | 9 | None. Needs one |
| January list 1 | Jan 4 to 15 | Portal save confirmation slower than the test waits | Flaky | ACCT-709, PORT-611, PORT-614, PORT-619, PORT-627, PORT-630 | Martha Baker | Fix all six together: wait for the save to complete, not a fixed 5 s. First measure how long saves really take. The queue went out in 8.4, so customers may be waiting too. | January engineers, with Martha Baker | 6 | 40 | 5 | HCIS-4498 for PORT-611 only (closed, cannot reproduce). Reopen and widen to all six |
| January list 2 | Jan 4 to 15 | Three service order tests share account 100482 | Flaky | SVC-409, SVC-415, SVC-422 | Jerry Weaver | Give each test its own account. Then take SVC-415 out of quarantine. | January engineers, with Jerry Weaver | 7 | 25 | 4 | HCIS-4452 for SVC-415 only (open, "cause not looked at yet"). Widen to all three |
| January list 3 | Jan 4 to 15 | Payment gateway sandbox does not answer in 30 s | Flaky | PAY-301, PAY-303, PAY-305 | Martha Baker | Use a stub for the gateway in the nightly, or wait and retry. Keep one separate check against the real sandbox. | January engineers, with Martha Baker | 5 | 19 | 3 | None. Needs one |
| January list 4 | Jan 4 to 15 | Suggested-address list redraws before the click | Flaky | ACCT-712 | Martha Baker | Wait for the list to settle before clicking. | January engineers, with Martha Baker | 2 | 7 | 2 | None. Needs one |
| January list 5 | Jan 4 to 15 | Idle session ends a few minutes late | Flaky | ADM-921 | Jerry Weaver | Decide how late is acceptable for a security timeout, then set the test to that. If 3 to 4 minutes is too late, it is a product bug. | January engineers, with Jerry Weaver | 2 | 4 | 1 | None. Needs one |
| January list 6 | Jan 4 to 15 | Bill layout compare just over its limit | Flaky | RPT-858 | Liam Ivanova | Mask the parts that move or take a new baseline. Do RPT-860 (commercial, quarantined since 8/20) at the same time. | January engineers, with Liam Ivanova | 0 | 5 | 1 | None for RPT-858. RPT-860 is HCIS-4361 |
| What the replay says |   |   |   |   |   |   |   |   |   |   |   |
| • | The 1 red night left is Nov 17, when the portal certificate expired. |   |   |   |   |   |   |   |   |   |   |
| • | If only the January list were done, 18 of the 21 nights would still have been red. The four "Now" fixes have to come first. |   |   |   |   |   |   |   |   |   |   |
| • | It is history replayed, not a forecast. It assumes nothing new breaks, and the flaky counts over 21 nights are small. |   |   |   |   |   |   |   |   |   |   |
| • | No effort figures were in the source files. The leads need to size each item. The order still holds if time runs short: the most useful come first. |   |   |   |   |   |   |   |   |   |   |
| Quarantine: needs the owning lead to agree |   |   |   |   |   |   |   |   |   |   |   |
| • | PORT-611 (Save payment method), Martha Baker: flaked on 4 of its last 20 valid nights (11/10, 11/24, 11/25, 12/2). |   |   |   |   |   |   |   |   |   |   |
| • | PORT-614 (Pay bill with saved card), Martha Baker: flaked on 4 of its last 20 valid nights (11/4, 11/19, 11/25, 12/1). This takes the 11/17 outage night out of its 20, as the wiki says. With it in, the count would be 3. |   |   |   |   |   |   |   |   |   |   |
| • | SVC-409 (Turn-on order, new customer), Jerry Weaver: flaked on 4 of its last 20 valid nights (11/9, 11/17, 11/24, 12/3). |   |   |   |   |   |   |   |   |   |   |
| • | Do not quarantine PORT-627. It is now failing for a real bug. |   |   |   |   |   |   |   |   |   |   |
| • | A quarantined test checks nothing. SVC-415 has been out since 10/8 and its ticket still says the cause has not been looked at, so give each quarantine a fix date. |   |   |   |   |   |   |   |   |   |   |
| Already in quarantine |   |   |   |   |   |   |   |   |   |   |   |
| • | SVC-415 (Jerry Weaver), since 10/8. Comes back when the shared account is fixed (January list 2). |   |   |   |   |   |   |   |   |   |   |
| • | RPT-860 (Liam Ivanova), since 8/20. It did not run once in the period, so the commercial bill layout has had no nightly check since then. Needs a new baseline once the commercial layout is final (January list 6). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tickets**

| Tickets to raise, change or leave |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing has been changed in the tracker. Draft text is ready to paste. |   |   |   |   |   |
| Action | Ticket | Summary | Lead or assignee | What the history shows | What to do or draft text |
| Raise | New | Autopay enrolment stays PENDING | Martha Baker | 10 nights of 10 since build 2184. No ticket in the export. | Type: Bug. Suggested priority: High. Found in: 8.5.0.2184.<br>Steps: run PORT-627 (Enrol in autopay) on QA2.<br>Expected: autopay status is ACTIVE after enrolment. Actual: status is PENDING.<br>Fails every run, both tries, from 2026-11-19 (build 8.5.0.2184) to 2026-12-04 (8.5.0.2192), 10 nights of … |
| Raise | New | QA2 Friday backup overlaps the nightly, batch tests time out | Shirley Flores | 9 Fridays of 9. No ticket in the export. | Type: Environment. Suggested priority: High.<br>BILL-204, BILL-209, COLL-530 and RPT-872 run past their 600 s limit on Fridays.<br>Every Friday since 2026-10-02 (9 of 9), no other day. The QA2 full backup moved to Friday 21:45 on 9/28 and takes about 2 h; the nightly starts at 22:00.<br>The two … |
| Raise | New | BILL-231 wrong service period at month end | Liam Ivanova | 2 month-ends of 2. No ticket in the export. | Type: Bug or Environment, depends on the first check. Suggested priority: High until checked.<br>BILL-231: a read dated 2026-09-30 was put in service period 2026-10. Same on 2026-11-30 (got 2026-12). Both tries, both month-ends that had a nightly.<br>QA2 servers are on UTC. At 22:00 Eastern it is … |
| Change | HCIS-4527 | Billing journal out of balance when account has stormwater | Unassigned | GL-803 and GL-805 failed every valid night from 11/10 to 12/4 (17 of 17) and in the 11/18 manual rerun. | Assign it, raise the priority from Medium and set a date before Jan 4. Add: started with build 8.5.0.2178 (HCIS-4509). Off by \$0.75 on GL-803 and \$0.37 on GL-805, the same every night, so it should reproduce at will. Note of 11/13 says it will wait for the stormwater work. |
| Reopen | HCIS-4498 | PORT-611 fails on and off | Alexis Payne | PORT-611 flaked on 5 valid nights up to 11/2 and on 4 more since the ticket was closed on 11/6. Local runs do not show it, and the pattern began when saves moved to a queue. | Reopen and widen to PORT-611, 614, 619, 627, 630 and ACCT-709. Cause: 5 s wait for a banner that now shows when the queued save completes (HCIS-4447, build 8.4.0.2158, 10/13). Reproduce on QA2, not locally. |
| Change | HCIS-4452 | SVC-415 fails on locked account, quarantine | Alexis Payne | Cause is known now: SVC-409, SVC-415 and SVC-422 share account 100482. Since SVC-415 was quarantined the other two flake less (10 of 34 before, 9 of 78 after) but have not stopped. | Widen to all three tests. Give each its own account, then take SVC-415 out of quarantine. |
| Raise | New | Payment sandbox time-outs: PAY-301, PAY-303, PAY-305 | Martha Baker | 19 flakes, 5 red nights. | Test task for January. Stub the gateway in the nightly, or wait and retry. |
| Raise | New | ACCT-712 suggested-address list redraws before the click | Martha Baker | 7 flakes, 2 red nights, including 12/4. | Test task for January. Note the old ID, PORT-651. |
| Raise | New | ADM-921 idle session still active at 15:03 | Jerry Weaver | 4 flakes, 2 red nights. | Decide first how late is acceptable. Then it is either a test task or a product bug. |
| Raise | New | RPT-858 layout compare just over the 0.50% limit | Liam Ivanova | 5 flakes, no red nights. 0.52% to 0.61%. | Test task for January, together with HCIS-4361. |
| Keep | HCIS-4361 | RPT-860 quarantine | Alexis Payne | Skipped on every night it was scheduled in the period. | Ask whether the commercial layout is final. If so, take the new baseline. |
| Leave closed | HCIS-4402 | Late fee inside grace period | Martha Baker | PAY-315 has not failed since the fix (build 2146). | - |
| Leave closed | HCIS-4438 | Tiered bills off by 1 to 3 cents | Liam Ivanova | None of the four tests has failed since the fix (build 2160). | - |
| Leave closed | HCIS-4486 | MTR-112 wait | Alexis Payne | No flakes in 24 valid nights since 10/29. | - |
| Leave closed | HCIS-4493 | Sign-in locators | Alexis Payne | No failures since 11/2. | - |
| Leave closed | HCIS-4470 | sftp-stub down 10/21 | Shirley Flores | 15 tests were hit, not only the ones listed. | Optional: add COLL-521, GL-809 and GL-811 to the list. Only 10 of the 20 meter read tests failed, not the whole suite. |
| Leave closed | HCIS-4406, 4505, 4528 | Outages of 9/24, 11/3 and 11/17 | Shirley Flores | Match the run log and the QA2 change list. | - |

**Sheet: Trend**

| Is it getting worse? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts come from the Nights sheet and the Failure log. Valid nights only. |   |   |   |   |   |   |   |   |   |   |   |
| Four weeks at a time | From | To | Valid nights | Red nights | % red | Red: we broke something | Red: environment | Red: flaky | Flaky failures (first try) | Flaky failures a night | First-try pass rate |
| Weeks 1 to 4 | 2026-09-14 | 2026-10-09 | 19 | 15 | 0.7895 | 7 | 3 | 9 | 48 | 2.5263 | 0.9771 |
| Weeks 5 to 8 | 2026-10-12 | 2026-11-06 | 19 | 14 | 0.7368 | 8 | 5 | 7 | 45 | 2.3684 | 0.9679 |
| Weeks 9 to 12 | 2026-11-09 | 2026-12-04 | 18 | 18 | 1 | 17 | 5 | 6 | 34 | 1.8889 | 0.9718 |
| • Red is up because of what we broke: in 17 of the last 18 nights, against 7 of the first 19. |   |   |   |   |   |   |   |   |   |   |   |
| • Flaky failures a night are down, not up. |   |   |   |   |   |   |   |   |   |   |   |
| • A night can be red for more than one reason, so the three reason columns add up to more than the red nights. |   |   |   |   |   |   |   |   |   |   |   |
| Week by week | From | To | Valid nights | Red nights | % red | Red: we broke something | Red: environment | Red: flaky | Flaky failures (first try) | Flaky failures a night | First-try pass rate |
| Week 1 | 2026-09-14 | 2026-09-18 | 5 | 3 | 0.6 | 0 | 0 | 3 | 9 | 1.8 | 0.9895 |
| Week 2 | 2026-09-21 | 2026-09-25 | 4 | 3 | 0.75 | 3 | 0 | 1 | 10 | 2.5 | 0.981 |
| Week 3 | 2026-09-28 | 2026-10-02 | 5 | 5 | 1 | 0 | 2 | 3 | 16 | 3.2 | 0.9766 |
| Week 4 | 2026-10-05 | 2026-10-09 | 5 | 4 | 0.8 | 4 | 1 | 2 | 13 | 2.6 | 0.962 |
| Week 5 | 2026-10-12 | 2026-10-16 | 5 | 4 | 0.8 | 3 | 1 | 1 | 10 | 2 | 0.9702 |
| Week 6 | 2026-10-19 | 2026-10-23 | 5 | 2 | 0.4 | 0 | 2 | 1 | 12 | 2.4 | 0.9806 |
| Week 7 | 2026-10-26 | 2026-10-30 | 5 | 5 | 1 | 5 | 1 | 3 | 13 | 2.6 | 0.944 |
| Week 8 | 2026-11-02 | 2026-11-06 | 4 | 3 | 0.75 | 0 | 1 | 2 | 10 | 2.5 | 0.9792 |
| Week 9 | 2026-11-09 | 2026-11-13 | 5 | 5 | 1 | 4 | 1 | 4 | 10 | 2 | 0.9762 |
| Week 10 | 2026-11-16 | 2026-11-20 | 5 | 5 | 1 | 5 | 2 | 0 | 7 | 1.4 | 0.9747 |
| Week 11 | 2026-11-23 | 2026-11-27 | 3 | 3 | 1 | 3 | 0 | 0 | 7 | 2.3333 | 0.969 |
| Week 12 | 2026-11-30 | 2026-12-04 | 5 | 5 | 1 | 5 | 2 | 2 | 10 | 2 | 0.9663 |

(1 chart on this sheet)

**Sheet: Failure log**

| Failure log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for every test that failed its first try, on every run. Only rows marked Yes are in the counts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | Run | Counted? | Build | Test ID | ID that night | Title | Suite | Lead | Cause | Problem | After second try | Error |
| 2026-09-14 | 1388 | Yes | 8.4.0.2138 | MTR-112 | MTR-112 | Drop-folder watcher picks up new read file | Meter Reads | Jerry Weaver | Flaky | Drop-folder test waited 10 s, folder is polled every 15 s | Passed | AssertionError: read file not picked up within 10 s (polls every 15 s) |
| 2026-09-14 | 1388 | Yes | 8.4.0.2138 | SVC-422 | SVC-422 | Re-read order updates account | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Still failing | LockError: account 100482 locked by session svc-409 |
| 2026-09-15 | 1389 | Yes | 8.4.0.2139 | PAY-301 | PAY-301 | Card payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Passed | ReadTimeout: POST https://sandbox.paygate.example/v2/charges no response after 30 s |
| 2026-09-16 | 1390 | Yes | 8.4.0.2140 | SVC-409 | SVC-409 | Turn-on order, new customer | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Still failing | LockError: account 100482 locked by session svc-422 |
| 2026-09-17 | 1391 | Yes | 8.4.0.2141 | ACCT-712 | PORT-651 | Change mailing address, suggested address | Portal Account | Martha Baker | Flaky | Suggested-address list redraws before the click | Passed | StaleElementError: suggested-address list re-rendered before click |
| 2026-09-17 | 1391 | Yes | 8.4.0.2141 | PAY-303 | PAY-303 | ACH payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Still failing | ReadTimeout: POST https://sandbox.paygate.example/v2/ach no response after 30 s |
| 2026-09-17 | 1391 | Yes | 8.4.0.2141 | SVC-409 | SVC-409 | Turn-on order, new customer | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-415 |
| 2026-09-18 | 1392 | Yes | 8.4.0.2142 | PAY-305 | PAY-305 | Card refund to original card | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Passed | ReadTimeout: POST https://sandbox.paygate.example/v2/refunds no response after 30 s |
| 2026-09-18 | 1392 | Yes | 8.4.0.2142 | PORT-608 | PORT-608 | Usage chart, 13 months | Customer Portal | Martha Baker | Flaky | One-off connection or page-load error | Passed | TimeoutError: waiting for networkidle exceeded 30000 ms |
| 2026-09-21 | 1393 | Yes | 8.4.0.2143 | PAY-315 | PAY-315 | Late fee after grace period | Payments | Martha Baker | Product | Late fee posted inside the grace period | Still failing | AssertionError: late fee posted 2026-09-14, expected none before 2026-09-19 |
| 2026-09-21 | 1393 | Yes | 8.4.0.2143 | SVC-409 | SVC-409 | Turn-on order, new customer | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-422 |
| 2026-09-21 | 1393 | Yes | 8.4.0.2143 | SVC-415 | SVC-415 | Reschedule order | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-422 |
| 2026-09-22 | 1394 | Yes | 8.4.0.2144 | ACCT-712 | PORT-651 | Change mailing address, suggested address | Portal Account | Martha Baker | Flaky | Suggested-address list redraws before the click | Still failing | StaleElementError: suggested-address list re-rendered before click |
| 2026-09-22 | 1394 | Yes | 8.4.0.2144 | PAY-305 | PAY-305 | Card refund to original card | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Passed | ReadTimeout: POST https://sandbox.paygate.example/v2/refunds no response after 30 s |
| 2026-09-22 | 1394 | Yes | 8.4.0.2144 | PAY-315 | PAY-315 | Late fee after grace period | Payments | Martha Baker | Product | Late fee posted inside the grace period | Still failing | AssertionError: late fee posted 2026-09-14, expected none before 2026-09-19 |
| 2026-09-22 | 1394 | Yes | 8.4.0.2144 | SVC-409 | SVC-409 | Turn-on order, new customer | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-422 |
| 2026-09-23 | 1395 | Yes | 8.4.0.2145 | PAY-301 | PAY-301 | Card payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Passed | ReadTimeout: POST https://sandbox.paygate.example/v2/charges no response after 30 s |
| 2026-09-23 | 1395 | Yes | 8.4.0.2145 | PAY-303 | PAY-303 | ACH payment, one-time | Payments | Martha Baker | Flaky | Payment gateway sandbox does not answer in 30 s | Passed | ReadTimeout: POST https://sandbox.paygate.example/v2/ach no response after 30 s |
| 2026-09-23 | 1395 | Yes | 8.4.0.2145 | PAY-315 | PAY-315 | Late fee after grace period | Payments | Martha Baker | Product | Late fee posted inside the grace period | Still failing | AssertionError: late fee posted 2026-09-14, expected none before 2026-09-19 |
| 2026-09-23 | 1395 | Yes | 8.4.0.2145 | SVC-415 | SVC-415 | Reschedule order | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-422 |
| 2026-09-23 | 1395 | Yes | 8.4.0.2145 | SVC-422 | SVC-422 | Re-read order updates account | Service Orders | Jerry Weaver | Flaky | Three service order tests share account 100482 | Passed | LockError: account 100482 locked by session svc-409 |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-701 | PORT-643 | Link second account to login | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-704 | PORT-645 | Unlink account | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-706 | PORT-647 | Change contact phone | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-709 | PORT-649 | Change email with confirmation | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-712 | PORT-651 | Change mailing address, suggested address | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-715 | PORT-653 | Add authorised user | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ACCT-718 | PORT-655 | Paperless preference by account | Portal Account | Martha Baker | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-901 | ADM-901 | Staff sign-in | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-903 | ADM-903 | Staff sign-in, bad password lockout | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-905 | ADM-905 | Role: cashier cannot adjust bills | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-907 | ADM-907 | Role: billing clerk menu | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-909 | ADM-909 | Staff sign-in by SSO | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-911 | ADM-911 | Create staff user | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-913 | ADM-913 | Deactivate staff user | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-915 | ADM-915 | Staff password reset | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-917 | ADM-917 | Audit log records rate edit | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-919 | ADM-919 | Audit log records bill cancel | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-921 | ADM-921 | Idle session ends after 15 min | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-923 | ADM-923 | Role: read-only auditor | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | ADM-925 | ADM-925 | Holiday calendar edit | Admin &amp; Security | Jerry Weaver | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-201 | BILL-201 | Create billing cycle | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-202 | BILL-202 | Pre-bill edit list | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-204 | BILL-204 | Full cycle billing run, 12k accounts | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-205 | BILL-205 | Bill single account | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-207 | BILL-207 | Cancel and rebill | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-209 | BILL-209 | Multi-cycle billing run, 3 cycles | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-210 | BILL-210 | Final bill on move-out | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-212 | BILL-212 | First bill on move-in | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-213 | BILL-213 | Prorate short period | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-215 | BILL-215 | Prorate long period | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-216 | BILL-216 | Budget billing true-up | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-218 | BILL-218 | Balance forward | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-221 | BILL-221 | Bill print file (PDF) generated | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-223 | BILL-223 | E-bill only account not in print file | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-224 | BILL-224 | Master/sub account summary bill | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |
| 2026-09-24 | 1396 | No - invalid night | 8.4.0.2146 | BILL-226 | BILL-226 | Deposit applied to final bill | Billing | Liam Ivanova | Environment | Outage: QA2 database refresh failed 9/24 | Still failing | OperationalError: connection to qa2-db:5432 refused |

… (412 more rows in the original file)

**Sheet: How counted**

| How it was counted |   |
|---|---|
| Wiki rules as applied, then the calls that needed judgment. |   |
| Wiki rules as applied |   |
| Scheduled nights | 58. The 4 manual reruns (9/25, 10/22, 11/4, 11/18 mornings) are used as evidence only. No run on 11/26 and 11/27. |
| Invalid nights | 2. 9/24: 157 of 171 tests failed. 11/3: aborted. 11/17 stays valid: 31 of 172 still failing is 18%, under the 25% line. |
| Partial outages | 10/21 (15 tests) and 11/17 (29 tests). Both nights stay red. Those results are taken out of the rates for the tests they hit. On 11/17 the two billing journal tests were also failing, so that night has two reasons. |
| Renamed tests | The seven account tests moved from PORT to ACCT on 10/5 are one history each. Only ACCT-712 (was PORT-651) flaked under both IDs. |
| Flake rate | Nights flaked divided by valid nights run, with the rate since it began next to it. |
| Check on the data | Passed, failed and skipped counts rebuilt from the results file match the run log on all 62 runs. |
| Judgment calls |   |
| First-try pass rate | 97.2% (9,199 of 9,461) leaves out the 44 outage results, following the partial outage rule. Without that step it is 96.8% (9,199 of 9,505). The wiki does not say which way the earlier quarters did it. It is the lowest of the four quarters either way. |
| BILL-231 as Environment | It follows the calendar and the QA2 clock, not a build. It becomes a product bug if production runs on UTC. That would move 9/30 and 11/30: product bugs would be in 28 red nights, not 27 ("we broke something" in 33, not 32), and environment in 11, not 13 (11/30 already has product bugs). |
| Portal saves as Flaky | The six tests pass and fail on the same build, which is the wiki's test for flaky. But a deliberate change on 10/13 set them off, so "test out of date" could be argued. |
| Payment sandbox as Flaky | It belongs to an outside company, is not part of QA2 and usually answers on the second try. |
| PORT-627 split in two | Flaky up to 11/18, product bug from 11/19 (different error, both tries, every night). Its 12.7% flake rate uses all 55 nights. On the last 10 the bug would have hidden any flake, so the true rate is probably higher. |
| Friday backup | No one has confirmed it. The evidence is the timing: 9 of 9 Fridays after the move, 0 of 2 before, 0 of 45 other nights. The 21:45 in the change list is read as Eastern. |
| MTR-112 | Counts toward the 16 at 5% or more, so the figure compares with earlier quarters. Not on the fix list because it is fixed. |
| Two causes on one night | Each reason is counted once for that night. "Only reason" means nothing else was still failing. |
| First and last failure | Within this period. For flaky tests "already there" means it began too early in the period to tie to a build. Last quarter's results were not in the files. |
| After Dec 4 | The results stop at Dec 4. Check the nights since then before quoting anything as still failing. |

## Nightly\_readout\_for\_Lawrence\_2026-12-15.docx

[Open the file](output/Nightly_readout_for_Lawrence_2026-12-15.docx) · Word document, 127 KB

For Lawrence Reid. Leads’ meeting, Tuesday, December 15, 10 AM. Covers September 14 to December 4.

**Flaky tests are part of it, but the bigger part is us breaking things.** The nightly was red on 47 of 56 nights. Without a single flaky test, 38 of those would still have been red.

It was red every night from November 4 to December 4, where our results end. **Two bugs in 8.5 were still failing then, and neither should wait for January:** the billing journal does not balance, and autopay enrolment does not finish. The first has no one assigned. The second has no ticket.

#### How much of the red is what

| **Reason**             | **Red nights it was in** | **Only reason** |
|------------------------|--------------------------|-----------------|
| **We broke something** | 32                       | 15              |
| **Flaky tests**        | 22                       | 9               |
| **QA2 problems**       | 13                       | 5               |

The other 18 nights had more than one reason. “We broke something” is 27 nights of product bugs, plus 5 when the sign-in page changed and our tests had not been updated. Nine of the 13 QA2 nights are one problem, the Friday backup.

(picture: Calendar of 12 weeks of nights coloured by reason. From November 10 on, every night counted was red with something we broke.)

#### Is it getting worse?

**Yes, but not because of flaky tests.** 84% of nights were red, up from 44% last quarter. What we broke was behind 7 of the first 19 nights and 17 of the last 18. Flaky failures eased from 2.5 a night to 1.9.

More tests now count as flaky, 16 against 10 last quarter. Six of them started together on October 13, when portal saves moved to a queue. That queue went out in 8.4, so customers may be seeing slow saves too.

#### Don’t wait for January

1.  **Billing journal out of balance, since November 10.** Two tests fail every night, off by 75 and 37 cents. HCIS-4527 is unassigned, and Liam’s note on it says it will follow the stormwater work. This bug alone keeps the nightly red. It needs an owner now and a fix before January 4.

2.  **Autopay enrolment stuck on “pending,” since November 19.** It has failed every night since a code cleanup that was meant to change nothing. The same test was flaky before that, so the bug is easy to miss. It needs a ticket now and a fix before January 4. The test is in Martha’s area.

3.  **Friday backup on QA2.** It moved to 9:45 PM on Fridays, 15 minutes before the nightly. Every Friday since has been red, with billing runs timing out. No one has confirmed the link, but the timing fits exactly. We need Shirley to start it after the nightly from Friday, December 18, as long as it still makes the Saturday offsite copy.

4.  **Wrong billing month on the last day of the month.** A read on September 30 was put in October, and November 30 in December. The likely reason is that QA2 runs on UTC, where it is already the next day. We need Liam to check before December 31 that production does not do the same. If it does, real reads may be landing in the wrong month now.

The first two came in after 8.4 was cut, so they are in 8.5 only.

#### January 4 to 15: your two engineers

In this order. The right column replays the last 21 nights, all of them red, with each fix added to the ones above it.

| **Fix**                                                                                                 | **Lead** | **Red nights left of 21** |
|---------------------------------------------------------------------------------------------------------|----------|---------------------------|
| The four items above, done first                                                                        |          | 9                         |
| **1. Portal save tests** (6). Wait for the save to finish, not just 5 seconds.                          | Martha   | 5                         |
| **2. Service order tests** (3). Give each its own account. They lock each other out.                    | Jerry    | 4                         |
| **3. Payment tests** (3). Stop relying on the outside payment sandbox, which is slow to answer.         | Martha   | 3                         |
| **4. Mailing address test** (1). Wait for the page to settle before clicking.                           | Martha   | 2                         |
| **5. Idle sign-out test** (1). Sign-out can run 3 to 4 minutes late. Decide if that is acceptable.      | Jerry    | 1                         |
| **6. Bill layout tests** (2). Reset one that is just over its limit, and one switched off since August. | Liam     | 1                         |

**What you get:** a nightly that is green most mornings, so a red one means something. The one night left is an expired certificate. This is history, not a promise; new bugs will still turn it red.

**The order matters.** With the January work alone, 18 of those 21 nights would still have been red. The leads still need to size the six items. If time runs short, the first two bring the most.

#### To settle on Tuesday

- Who owns the billing journal bug, and the date it will be fixed.

- Who owns the autopay bug, and the date it will be fixed.

- Whether to switch off three of the flakiest tests until they are fixed. Martha has two (save payment method, pay with saved card) and Jerry has one (turn-on order). They have to agree.
