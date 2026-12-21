# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QA-07\_release\_test\_record\_2.6.0-rc1.xlsx

[Open the file](output/QA-07_release_test_record_2.6.0-rc1.xlsx) · Excel workbook, 28 KB

**Sheet: Summary**

| QA-07  Release test record |   |
|---|---|
| Chisholm Plains Propane, LLC   Data Warehouse |   |
| Release and build | dwload 2.6.0-rc1, Brian Silva, 15 June 2026 (dwload\_2\_6\_0\_rc1.py) |
| Change request | CR-0417 version 3, customer price plan and route history |
| Tester | Samir Khoury |
| Test dates | 15 June 2026 |
| Test environment | Copies of dw\_qa.db (SQLite; Enid, Fairview and Alva; warehouse as of 5 June 2026). Every run started from an untouched copy. Python 3.13. |
| Scope tested | All 13 requirements and the field table in CR-0417. The upgrade, the five real nights of 8 to 12 June, and own rows for cases the week does not have. The same nights were loaded with 2.5.3 and compared.<br>Differences from 2.5.3 that the change intends: extra rows and three new columns on … |
| Not tested, and why | PostgreSQL: Jerry Chavez checks it on the staging server on install night.<br>The other plants and production size: not in the QA copy. The largest night tested had 605 plan changes.<br>Going back to 2.5.3 after the upgrade: the release notes give no steps for it.<br>The items listed in the CR as … |
| Cases planned | 57 |
| Cases run | 57 |
| Passed | 36 |
| Failed | 21 |
| Blocked / not run | 0 |
| Defects open: severity 1 | 0 |
| Defects open: severity 2 | 3 |
| Defects open: severity 3 | 3 |
| Defects open: severity 4 | 0 |
| Recommendation to change board | Return to development |
| Reason for recommendation | Three severity 2 defects are open. Under the QA-07 rules one is enough to send the build back. Every load finished without an error, so nothing on screen shows these faults.<br>D-01: a change to or from a blank plan or route is missed. 13 accounts in the test week show the wrong plan or route. … |
| Needed before retest | 1. A new build with D-01, D-02 and D-05 fixed.<br>2. D-03, D-04 and D-06 fixed in the same build. Any left open needs an owner, and the most the board could then give is Promote with conditions.<br>3. All 57 cases run again on the new build from a clean copy, with the same script.<br>4. A board … |

**Sheet: Test Cases**

| Test cases |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Case ID | Requirement | What is tested | Type (new / regression / error) | Priority (A / B) | Set-up and test data | Steps | Expected result | Actual result | Status | Defect ID | Run date |
| TC-01 | R1 | Upgrade keeps every customer\_key and every value | new | A | Clean copy, not yet upgraded. | 1. Copy dim\_customer<br>2. upgrade<br>3. Compare all rows and all 14 old columns, and fact\_delivery | Exit code 0. All 1,239 rows (1,238 customers and key -1) keep their key and values. fact\_delivery unchanged. | Exit code 0, "dwload 2.6.0-rc1  upgrade complete, 1239 customer rows converted". Rows 1,239 before, 1,239 after, 0 with a changed key or value. fact\_delivery unchanged. | Pass |   | 2026-06-15 |
| TC-02 | R1 | Each existing row becomes the current version, open-ended both ways | new | A | Clean copy, upgraded. | 1. upgrade<br>2. Count dim\_customer by eff\_from, eff\_to, current\_flag | One group only: 1900-01-01, 9999-12-31, Y, 1,239 rows. | 1900-01-01, 9999-12-31, Y: 1,239 rows | Pass |   | 2026-06-15 |
| TC-03 | R1 | Second upgrade, straight after the first, is refused | error | A | Clean copy, upgraded once. | 1. upgrade<br>2. upgrade again<br>3. Compare the whole database before and after step 2 | Exit code 2 and a message. Nothing changed. | Exit code 2, "dwload: warehouse is already at 2.6, nothing to do". Counts 1,239 / 7,963 / 26 before, 1,239 / 7,963 / 26 after. Full content identical. | Pass |   | 2026-06-15 |
| TC-04 | R1 | Second upgrade after a night with version changes is refused and does not reset history | error | B | Clean copy, upgraded, 8 June loaded. | 1. upgrade<br>2. load 2026-06-08<br>3. upgrade again<br>4. Compare the whole database before and after step 3 | Exit code 2 and a message. Nothing changed, closed versions still closed. | Exit code 2, "dwload: warehouse is already at 2.6, nothing to do". Counts 1,251 / 8,000 / 27 before, 1,251 / 8,000 / 27 after. Full content identical. | Pass |   | 2026-06-15 |
| TC-05 | R1 | Load before the upgrade is refused | error | B | Clean copy, not upgraded. | 1. load 2026-06-08<br>2. Compare the whole database before and after | Exit code 2 and a message. Nothing changed. | Exit code 2, "dwload: warehouse has not been upgraded, run 'upgrade' first". Counts 1,239 / 7,963 / 26, full content identical. | Pass |   | 2026-06-15 |
| TC-06 | R2 | New accounts in the real week | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. List accounts that were not on the clean copy | 13 new accounts, one row each, current, 1900-01-01 to 9999-12-31, values as in the extract. | 13 of 13 accounts as expected: 43848, 43862, 43874, 43897, 43923, 43926, 43937, 43964, 43985, 44012, 44015, 44028, 44046. Wrong: 0. Not in any extract: 0. | Pass |   | 2026-06-15 |
| TC-07 | R2 | New account with no plan and no route yet | new | A | Clean copy, upgraded. Own row: new account 99002 in extract 2026-06-15, plan and route blank. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List versions of 99002 | One row, blank/blank, 1900-01-01 to 9999-12-31, Y. | key 2239 blank/blank 1900-01-01 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-08 | R3 | The worked example in the CR: 99001 goes from MKT to PB on 10 June | new | A | Clean copy, upgraded. Own rows: account 99001 added to the five real extracts, MKT on 8 and 9 June, PB from 10 June. Tickets 990001 (delivered 9 June) and 990002 (delivered 10 June), both keyed 12 June. | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. List versions of 99001 | Two versions with different keys: MKT 1900-01-01 to 2026-06-09 N, PB 2026-06-10 to 9999-12-31 Y. | key 2242 MKT/E01 1900-01-01 to 2026-06-09 N; key 2283 PB/E01 2026-06-10 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-09 | R3 | Every change in the real week from one plan or route to another | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare dates, flags, keys, plan and route of all versions of these accounts with the extracts | 51 changes on 50 accounts. Old version closed the day before the business date with its old key, plan and route. New key for the new version. | 51 changes on 50 accounts, 0 wrong. Three versions on 28297: key 1415 PB/E01 1900-01-01 to 2026-06-08 N; key 2254 CAP/E01 2026-06-09 to 2026-06-09 N; key 2270 FIX/E01 2026-06-10 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-10 | R3 | Plan and route change on the same night | new | A | Clean copy, upgraded. Own row: 20166 (MKT/E01) becomes PB/E02 in extract 2026-06-15. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List versions of 20166 | One new version only: MKT/E01 to 2026-06-14 N, PB/E02 from 2026-06-15 Y. | key 1004 MKT/E01 1900-01-01 to 2026-06-14 N; key 2239 PB/E02 2026-06-15 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-11 | R3 | A change on three nights running, ending on the first plan | new | A | Clean copy, upgraded. Own rows: 20166 (MKT) is CAP on 2026-06-15, FIX on 2026-06-16 and MKT again on 2026-06-17. Ticket 990003 delivered 2026-06-15, keyed 2026-06-17. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15, 16, 17<br>4. List versions of 20166 | Four versions: MKT to 06-14, CAP 06-15 to 06-15, FIX 06-16 to 06-16, MKT from 06-17. Only the last is Y. | key 1004 MKT/E01 1900-01-01 to 2026-06-14 N; key 2239 CAP/E01 2026-06-15 to 2026-06-15 N; key 2240 FIX/E01 2026-06-16 to 2026-06-16 N; key 2241 MKT/E01 2026-06-17 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-12 | R3 | Pre-buy sign-up on 1 July, change across a month end | new | A | Clean copy, upgraded. Own row: 20166 (MKT) becomes PB in extract 2026-07-01. | 1. upgrade<br>2. Insert the row<br>3. load 2026-07-01<br>4. List versions of 20166 | MKT to 2026-06-30 N, PB from 2026-07-01 Y. | key 1004 MKT/E01 1900-01-01 to 2026-06-30 N; key 2239 PB/E01 2026-07-01 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-13 | R3 | Many accounts change on one night | new | B | Clean copy, upgraded. Own rows: all 605 MKT accounts become PB in extract 2026-07-01. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-07-01<br>4. Count versions and keys | 605 versions closed and 605 opened, all keys different, one current version per customer. | Closed 605, opened 605. 1,844 rows, 1,844 different keys. 0 customers without exactly one current version. | Pass |   | 2026-06-15 |
| TC-14 | Field table | open\_dt is set once and stays the same when a new version opens | new | A | Clean copy, upgraded. Own row: 20166 (open\_dt 1989-07-25) becomes PB in extract 2026-06-15, and that extract carries open\_dt 2026-06-15. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List open\_dt on both versions of 20166 | open\_dt 1989-07-25 on both versions (CR field table: open\_dt is set once, when the account is first loaded). | key 1004 MKT open\_dt 1989-07-25; key 2239 PB open\_dt 2026-06-15 | Fail | D-06 | 2026-06-15 |
| TC-15 | R4 | No route to a route | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. List versions of the 6 accounts whose route went from blank to a value | A closed version with blank route and a new version with the route, 6 accounts. | 0 of 6 opened a new version. Still one version with the old value: 24845 (06-12, MKT/blank should be MKT/E06), 26521 (06-12, MKT/blank should be MKT/E01), 28671 (06-09, MKT/blank should be MKT/F02), 30380 (06-09, MKT/blank should be MKT/E02), 38149 (06-10, MKT/blank should be MKT/E05), 42668 … | Fail | D-01 | 2026-06-15 |
| TC-16 | R4 | A route to no route | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. List versions of the 2 accounts whose route went to blank | A closed version with the old route and a new version with blank route, 2 accounts. | 0 of 2 opened a new version. Still one version with the old value: 26361 (06-11, MKT/E01 should be MKT/blank), 32033 (06-09, MKT/E06 should be MKT/blank). | Fail | D-01 | 2026-06-15 |
| TC-17 | R4 | No plan to a plan | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. List versions of the 5 accounts whose plan went from blank to a value | A closed version with blank plan and a new version with the plan, 5 accounts. | 0 of 5 opened a new version. Still one version with the old value: 43727 (06-12, blank/A02 should be CAP/A02), 43733 (06-11, blank/E03 should be CAP/E03), 43770 (06-11, blank/E01 should be CAP/E01), 43806 (06-10, blank/E03 should be PB/E03), 43830 (06-08, blank/E01 should be MKT/E01). | Fail | D-01 | 2026-06-15 |
| TC-18 | R4 | A plan to no plan | new | A | Clean copy, upgraded. Own row: 20179 (CAP/E01) has a blank plan in extract 2026-06-15. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List versions of 20179 | CAP/E01 to 2026-06-14 N, blank/E01 from 2026-06-15 Y. | key 1005 CAP/E01 1900-01-01 to 9999-12-31 Y | Fail | D-01 | 2026-06-15 |
| TC-19 | R4 | A difference only in capitals or spaces is not a change | new | A | Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 plan 'mkt', route ' e01 '; 20179 plan ' CAP', route 'e01'; 20257 (no route) route of three spaces. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15<br>4. List versions of the 3 accounts | One version each, 1900-01-01 to 9999-12-31, values stored clean. cust\_new\_version 0. | key 1004 MKT/E01 1900-01-01 to 9999-12-31 Y; key 1005 CAP/E01 1900-01-01 to 9999-12-31 Y; key 1008 MKT/blank 1900-01-01 to 9999-12-31 Y. cust\_new\_version 0. | Pass |   | 2026-06-15 |
| TC-20 | R4 | Plan changes and route goes from blank to a value on the same night | new | B | Clean copy, upgraded. Own row: 20257 (MKT/blank) becomes PB/A02 in extract 2026-06-15. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List versions of 20257 | One new version: MKT/blank to 2026-06-14 N, PB/A02 from 2026-06-15 Y. | key 1008 MKT/blank 1900-01-01 to 2026-06-14 N; key 2239 PB/A02 2026-06-15 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-21 | R5 | Overwrite field changes on a later night than the plan or route | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare the 8 overwrite fields on all versions of 24744, 25988, 30861, 33361, 40321 | The new phone, name or credit hold is on every version, closed ones included. | 6 values out of date on closed versions: 24744 key 1228 phone still 580-555-3968, should be 580-555-1893; 25988 key 1296 customer\_name still Holt, Darla &amp; Roger, should be Holt, Gary; 25988 key 1296 credit\_hold still N, should be Y; 30861 key 1548 phone still 580-555-7166, should be … | Fail | D-03 | 2026-06-15 |
| TC-22 | R5 | Overwrite field changes on the same night as the plan | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare the 8 overwrite fields on all versions of 32972 and 33927 | The version closed that night also gets the new name or phone. | 2 values out of date on closed versions: 32972 key 1657 customer\_name still Meier, Darla, should be Meier, Monte; 33927 key 1704 phone still 580-555-2456, should be 580-555-4879 | Fail | D-03 | 2026-06-15 |
| TC-23 | R5 | All 8 overwrite fields change, plan and route do not | new | A | Clean copy, upgraded. Own row: 20166 in extract 2026-06-15 with new name, address, city, zip, tank 1000, status C, credit hold Y, phone blank. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15<br>4. List 20166 | Still one version with the same key 1004. All 8 fields have the new value. | 1 version, key 1004, 8 of 8 fields updated: customer\_name Tipton, Kayla, address 12 QA St, city Garber, zip 73738, phone blank, tank\_gal 1000, status\_cd C, credit\_hold Y | Pass |   | 2026-06-15 |
| TC-24 | R6 | Exactly one current version per customer after the real week | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Count current versions per customer\_no | 1,251 customers and the unknown row, one current version each. | 1,252 account numbers including UNKNOWN. 0 without exactly one current version. | Pass |   | 2026-06-15 |
| TC-25 | R6 | No overlap and no uncovered day between versions | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Also 20166 from TC-11, with three changes on three nights. | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. For each customer check first eff\_from, last eff\_to, and that each version starts the day after the one before | Every customer covered from 1900-01-01 to 9999-12-31 without overlap or gap. | 51 customers with more than one version checked, 0 with an overlap or a gap. | Pass |   | 2026-06-15 |
| TC-26 | R6 | A load that breaks off part way leaves no half-closed versions | error | B | Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 becomes PB, and ticket 990004 is in the extract twice, which stops the load after the versions are written. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15<br>4. Compare the whole database before and after | Load stops with an error, as 2.5.3 does. Nothing changed, 20166 still has one current version. | Exit code 1 (2.5.3: 1), "sqlite3.IntegrityError: UNIQUE constraint failed: fact\_delivery.ticket\_no". Full content identical. 20166: key 1004 MKT/E01 1900-01-01 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-27 | R7 | Delivered on the first day of a version (worked example) | new | A | Clean copy, upgraded. Own rows: account 99001 added to the five real extracts, MKT on 8 and 9 June, PB from 10 June. Tickets 990001 (delivered 9 June) and 990002 (delivered 10 June), both keyed 12 June. | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Show the version ticket 990002 is on | 990002 is on the PB version, from 2026-06-10. | 990002 on key 2283 (PB/E01, 2026-06-10 to 9999-12-31) | Pass |   | 2026-06-15 |
| TC-28 | R7 | Delivered on the last day of a version, keyed later (worked example) | new | A | Clean copy, upgraded. Own rows: account 99001 added to the five real extracts, MKT on 8 and 9 June, PB from 10 June. Tickets 990001 (delivered 9 June) and 990002 (delivered 10 June), both keyed 12 June. | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Show the version ticket 990001 is on | 990001 is on the MKT version, to 2026-06-09. | 990001 on key -1 (unknown account) | Fail | D-02 | 2026-06-15 |
| TC-29 | R7 | Keyed ten days late, two versions back | new | A | Clean copy, upgraded. Own rows: 20166 (MKT) becomes CAP on 2026-06-17 and PB on 2026-06-22. Ticket 990005 delivered 2026-06-15, keyed 2026-06-25. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-17, 22, 25<br>4. Show the version ticket 990005 is on | 990005 is on the first version, MKT, to 2026-06-16. | 990005 on key 1004 (MKT/E01, 1900-01-01 to 2026-06-16) | Pass |   | 2026-06-15 |
| TC-30 | R7 | Delivered on the only day a version was in effect | new | A | Clean copy, upgraded. Own rows: 20166 (MKT) is CAP on 2026-06-15, FIX on 2026-06-16 and MKT again on 2026-06-17. Ticket 990003 delivered 2026-06-15, keyed 2026-06-17. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15, 16, 17<br>4. Show the version ticket 990003 is on | 990003 is on the CAP version, 2026-06-15 to 2026-06-15. | 990003 on key -1 (unknown account) | Fail | D-02 | 2026-06-15 |
| TC-31 | R7 | Delivered before the new account was first loaded | new | A | Clean copy, upgraded. Own rows, extract 2026-06-15: new account 99003, ticket 990006 delivered 2026-06-12. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15<br>4. Show the version ticket 990006 is on | 990006 is on the only version of 99003. | 990006 on key 2239 (MKT/E01, 1900-01-01 to 9999-12-31) | Pass |   | 2026-06-15 |
| TC-32 | R7 | Every ticket in the real week is on the right version | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare the version of all 184 tickets with account and delivery date in the landing rows | All 184 as expected: 182 on the version in effect on the delivery date, 2 unknown accounts on key -1. | 179 of 184 as expected, 5 wrong. 427838 (account 32438, delivered 06-08) on key -1; 427880 (account 32067, delivered 06-09) on key -1; 427881 (account 25232, delivered 06-09) on key -1; 427922 (account 42298, delivered 06-10) on key -1; 427965 (account 31555, delivered 06-11) on key -1. | Fail | D-02 | 2026-06-15 |
| TC-33 | R8 | Tickets in the real week for accounts not on dim\_customer | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Show tickets 427798 (account 32093) and 427888 (account 23141) in both databases | Both loaded under key -1 with gallons and amounts, the same as 2.5.3. | 427798 key -1, 70.3 gal, 121.13; 427888 key -1, 167.7 gal, 323.16. Same as 2.5.3. | Pass |   | 2026-06-15 |
| TC-34 | R8 | Ticket with no account number | regression | B | Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 unchanged, ticket 990007 with a blank account number. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15 with both versions<br>4. Show ticket 990007 | Loaded under key -1, as 2.5.3 does. | 990007 on key -1, 2.5.3: -1. | Pass |   | 2026-06-15 |
| TC-35 | R9 | Accounts that appear twice in a real extract | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare 33361 (8 June), 32067 (10 June), 31555 (12 June) with the later row and with 2.5.3 | Plan from the later row: MKT, PB, PB. One new version each. Present values same as 2.5.3. | 33361 2 versions, MKT from 2026-06-08, 2.5.3: MKT; 32067 2 versions, PB from 2026-06-10, 2.5.3: PB; 31555 2 versions, PB from 2026-06-12, 2.5.3: PB | Pass |   | 2026-06-15 |
| TC-36 | R9 | The older of two rows comes last in the extract and has a different plan | new | A | Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 as PB stamped 15:00, then 20166 as CAP stamped 08:00. | 1. upgrade<br>2. Insert the rows in that order<br>3. load 2026-06-15<br>4. List versions of 20166 | One new version, PB. CAP is never stored. | key 1004 MKT/E01 1900-01-01 to 2026-06-14 N; key 2239 PB/E01 2026-06-15 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-37 | R10 | Accounts missing from an extract are left alone | new | A | Clean copy, upgraded, 8 June loaded. Own row: extract 2026-06-15 holds only 20166, as PB. | 1. upgrade<br>2. load 2026-06-08<br>3. Insert the row<br>4. load 2026-06-15<br>5. Compare every other customer before and after step 4 | No row of any other customer is changed, and no version is closed. | 1,250 rows of other customers compared, 0 changed. 20166: key 1004 MKT/E01 1900-01-01 to 2026-06-14 N; key 2251 PB/E01 2026-06-15 to 9999-12-31 Y | Pass |   | 2026-06-15 |
| TC-38 | R11 | Same extract loaded twice for the same date | regression | A | Clean copy, upgraded, 8, 9 and 10 June loaded. 10 June is the night with most changes. | 1. upgrade<br>2. load 2026-06-08, 09, 10<br>3. load 2026-06-10 again<br>4. Compare dim\_customer and fact\_delivery before and after step 3 | Exit code 0. No row added or changed in either table. | Exit code 0. Counts dim / fact / audit 1,282 / 8,076 / 29 before, 1,282 / 8,076 / 30 after. All rows identical. Rerun shows new 0, new versions 0, tickets loaded 0. | Pass |   | 2026-06-15 |
| TC-39 | R11 | Date earlier than the last load is refused | error | A | Clean copy, upgraded, 8 and 9 June loaded. | 1. upgrade<br>2. load 2026-06-08, 09<br>3. load 2026-06-08<br>4. Compare the whole database before and after step 3 | Exit code 2 and a message. Nothing changed. | Exit code 2, "dwload: 2026-06-08 is earlier than last loaded date 2026-06-09". Counts 1,258 / 8,041 / 28 before, 1,258 / 8,041 / 28 after. Full content identical. | Pass |   | 2026-06-15 |
| TC-40 | R11 | Date with no customer extract is refused, even when tickets have landed | error | A | Clean copy, upgraded. Own row: ticket 990008 in extract 2026-06-15, no customer rows for that date. | 1. upgrade<br>2. Insert the ticket<br>3. load 2026-06-15<br>4. Compare the whole database before and after step 3 | Exit code 2 and a message. Nothing changed, ticket not loaded. | Exit code 2, "dwload: no customer extract landed for 2026-06-15". Counts 1,239 / 7,963 / 26 before, 1,239 / 7,963 / 26 after. Full content identical. | Pass |   | 2026-06-15 |
| TC-41 | R11 | Date that does not exist is refused | error | B | Clean copy, upgraded. | 1. upgrade<br>2. load 2026-06-31<br>3. Compare the whole database before and after step 2 | Exit code 2 and a message. Nothing changed. | Exit code 2, "dwload: bad date '2026-06-31', expected YYYY-MM-DD". Counts 1,239 / 7,963 / 26 before, 1,239 / 7,963 / 26 after. Full content identical. | Pass |   | 2026-06-15 |
| TC-42 | R12 | One row per run; cust\_read, cust\_new, tkt\_read, tkt\_loaded | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare load\_audit with counts taken from the landing rows | Five rows. cust\_read 1,242, 1,242, 1,248, 1,247, 1,252; cust\_new 3, 2, 4, 1, 3; tkt\_read 37, 41, 35, 37, 34; tkt\_loaded 37, 41, 35, 37, 34. | 5 rows. cust\_read 1,242, 1,242, 1,248, 1,247, 1,252; cust\_new 3, 2, 4, 1, 3; tkt\_read 37, 41, 35, 37, 34; tkt\_loaded 37, 41, 35, 37, 34. | Pass |   | 2026-06-15 |
| TC-43 | R12 | cust\_new\_version | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare load\_audit with counts taken from the landing rows | Five rows. cust\_new\_version 11, 8, 22, 10, 13. | 5 rows. cust\_new\_version 9, 5, 20, 7, 10. | Fail | D-01 | 2026-06-15 |
| TC-44 | R12 | cust\_updated, real week | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare load\_audit with counts taken from the landing rows | Five rows. cust\_updated 9, 12, 9, 11, 12. | 5 rows. cust\_updated 1,241, 1,242, 1,247, 1,247, 1,251. | Fail | D-04 | 2026-06-15 |
| TC-45 | R12 | cust\_updated counts customers, not versions, and leaves out plan-only changes | new | A | Clean copy, upgraded. Own rows. 2026-06-15: 20166 becomes PB. 2026-06-16: 20166 (two versions) new phone; 21455 phone from blank to a number; 20179 becomes PB and new name; 20208 becomes MKT, nothing else; 20235 no change. | 1. upgrade<br>2. Insert the rows<br>3. load 2026-06-15, 16<br>4. Read load\_audit for both dates | 2026-06-15: cust\_updated 0, cust\_new\_version 1. 2026-06-16: cust\_updated 3 (20166, 21455, 20179), cust\_new\_version 2 (20179, 20208). | 2026-06-15: cust\_updated 1, cust\_new\_version 1; 2026-06-16: cust\_updated 5, cust\_new\_version 2 | Fail | D-04 | 2026-06-15 |
| TC-46 | R12 | tkt\_unknown | new | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Compare load\_audit with counts taken from the landing rows | Five rows. tkt\_unknown 0, 1, 0, 1, 0. | 5 rows. tkt\_unknown 0, 2, 2, 2, 1. | Fail | D-02 | 2026-06-15 |
| TC-47 | R12 | Accounts with no change are not stamped as updated | regression | B | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. List accounts with updated\_dt = 2026-06-12 | Only the 28 accounts 2.5.3 stamps, out of 1,251. | 1,251 accounts stamped 2026-06-12, 2.5.3 stamps 28. 1,223 of them had no change that night. | Fail | D-04 | 2026-06-15 |
| TC-48 | R13 | v\_customer\_lookup against 2.5.3 | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. Compare v\_customer\_lookup row by row | Same 1,251 rows. | 1,251 rows, 2.5.3: 1,251. 13 accounts show a different plan or route: 24845, 26361, 26521, 28671, 30380, 32033, 38149, 42668, 43727, 43733, 43770, 43806, 43830. | Fail | D-01 | 2026-06-15 |
| TC-49 | R13 | v\_credit\_hold against 2.5.3 | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. Compare v\_credit\_hold row by row | Same 49 rows. | 49 rows, 2.5.3: 49. 0 different. | Pass |   | 2026-06-15 |
| TC-50 | R13 | v\_credit\_hold when an account on hold gets its first route | regression | A | Clean copy, upgraded. Own row: 25035 (on credit hold, no route) gets route E03 in extract 2026-06-15. Same row in a 2.5.3 copy. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15 with both versions<br>4. Read 25035 in v\_credit\_hold | Route E03, the same as 2.5.3. | 25035 shows route blank; 2.5.3: E03. | Fail | D-01 | 2026-06-15 |
| TC-51 | R13 | v\_route\_accounts when one account changes route | regression | A | Clean copy, upgraded. Own row: 20166 (E01, 500 gal tank) moves to E02 in extract 2026-06-15. Same row in a 2.5.3 copy. | 1. upgrade<br>2. Insert the row<br>3. load 2026-06-15 with both versions<br>4. Read E01 and E02 in v\_route\_accounts | E01 loses one account and 500 gal, E02 gains them, the same as 2.5.3. | E01 103 accounts 57,545 gal, E02 111 accounts 66,240 gal. 2.5.3: E01 102 accounts 57,045 gal, E02 111 accounts 66,240 gal. | Fail | D-05 | 2026-06-15 |
| TC-52 | R13 | v\_route\_accounts against 2.5.3, real week | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. Compare v\_route\_accounts route by route | Same 13 rows, 1,201 active accounts and 661,290 gal in total. | 12 of 13 routes differ. Total 1,252 accounts, 687,930 gal; 2.5.3: 1,201 and 661,290. Accounts, 2.5.3 in brackets: (none) 76 (72), A02 86 (81), A03 64 (61), E01 105 (103), E02 120 (114), E03 109 (104), E04 123 (111), E05 121 (117), E06 118 (114), F01 79 (78), F02 95 (94), F03 86 (82). | Fail | D-01, D-05 | 2026-06-15 |
| TC-53 | R13 | v\_sales\_month\_plan totals per month against 2.5.3 | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. Add up tickets, gallons, revenue and margin per month | All 13 months the same. | 13 months, 0 different. 2026-06: 228 tickets, 61,579.3 gal, revenue 110,578.76, margin 53,884.29 in both. | Pass |   | 2026-06-15 |
| TC-54 | R13 | v\_sales\_month\_plan split by plan follows the version on each delivery | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Work out the plan for all 8,147 tickets: first version for those loaded before the upgrade, version on the delivery date for the rest<br>4. Compare with v\_sales\_month\_plan | Every month and plan line equals that figure. Lines that differ from 2.5.3 for this reason are intended (R13). | 98 month and plan lines, 4 wrong. Tickets and revenue, correct figure in brackets: 2026-06 (none) 11, 4,684.99 (6, 2,087.67); 2026-06 CAP 28, 12,810.33 (29, 13,425.70); 2026-06 MKT 100, 47,727.21 (102, 49,012.11); 2026-06 PB 51, 20,707.96 (53, 21,405.01). Intended differences from 2.5.3: 53 lines. | Fail | D-02 | 2026-06-15 |
| TC-55 | R13 | Plan on deliveries made after an account gets its first plan | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). Own row in both copies: ticket 990009 for 43806 (no plan until 10 June, then PB), delivered and keyed 12 June. | 1. upgrade<br>2. Insert the ticket<br>3. load 2026-06-08 to 12 with both versions<br>4. Show the plan ticket 990009 reports under | PB in both. | 990009 reports under (none); 2.5.3: PB. | Fail | D-01 | 2026-06-15 |
| TC-56 | R13 | All four views straight after the upgrade, before any load | regression | A | Clean copy, upgraded. Clean copy, untouched. | 1. Read the four views on the clean copy<br>2. upgrade<br>3. Read them again | Same rows in all four. | v\_customer\_lookup 1,238 rows, same; v\_credit\_hold 35 rows, same; v\_route\_accounts 13 rows, same; v\_sales\_month\_plan 96 rows, same | Pass |   | 2026-06-15 |
| TC-57 | R13 | fact\_delivery against 2.5.3, all columns except customer\_key | regression | A | Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db). Second clean copy with the same five nights loaded by 2.5.3 (base.db). | 1. upgrade<br>2. load 2026-06-08, 09, 10, 11, 12<br>3. Same five nights with 2.5.3<br>4. Compare fact\_delivery row by row | Same 8,147 tickets, dates, gallons, prices, revenue and margin. customer\_key may differ, that is intended. | 8,147 tickets, 2.5.3: 8,147. 0 different. | Pass |   | 2026-06-15 |

**Sheet: Defects**

| Defect log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Defect ID | Case ID | Requirement | Severity | Summary | Steps to repeat, from a clean copy | Expected | Actual | Extent in the test data | Effect on users | Status | Owner |
| D-01 | TC-15<br>TC-16<br>TC-17<br>TC-18<br>TC-43<br>TC-48<br>TC-50<br>TC-52<br>TC-55 | R4, R12, R13 | 2 | A change to or from a blank plan or route is missed. No new version opens and the current row keeps the old value. (STAGE\_CHANGED compares with &lt;&gt;, which is never true when one side is blank.) | 1. Copy dw\_qa.db to d01.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d01.db<br>3. python dwload\_2\_6\_0\_rc1.py load --db d01.db --date 2026-06-08<br>4. python dwload\_2\_6\_0\_rc1.py load --db d01.db --date 2026-06-09<br>5. SELECT customer\_no, customer\_key, price\_plan\_cd, route\_cd, eff\_from, eff\_to, … | Two versions each. Current version:<br>42668 MKT/E06 from 2026-06-08<br>43830 MKT/E01 from 2026-06-08<br>32033 MKT/blank from 2026-06-09 | One version each, 1900-01-01 to 9999-12-31:<br>42668 key 2172 MKT/blank<br>43830 key 2238 blank/E01<br>32033 key 1606 MKT/E06 | All 13 such changes in the week, out of 64 plan and route changes.<br>First route: 24845, 26521, 28671, 30380, 38149, 42668.<br>Route removed: 26361, 32033.<br>First plan: 43727, 43733, 43770, 43806, 43830.<br>Plan removed: own row for 20179.<br>The 8 June changes were still missed after the 12 … | v\_customer\_lookup shows the old plan or route, and v\_credit\_hold and v\_route\_accounts the old route. 2.5.3 gets all 13 right. An account loaded without a plan and then signed up for pre-buy (43806) stays without a plan, and its later deliveries report under (none). On the clean copy 8 customers … | Open | Brian Silva |
| D-02 | TC-28<br>TC-30<br>TC-32<br>TC-46<br>TC-54 | R7, R12, R13 | 2 | A ticket delivered on the last day of a version and keyed after the change goes to the unknown account, key -1. (INSERT\_DELIVERY tests delivery\_dt &lt; eff\_to, so the eff\_to day is left out.) | 1. Copy dw\_qa.db to d02.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d02.db<br>3. python dwload\_2\_6\_0\_rc1.py load --db d02.db --date 2026-06-08<br>4. python dwload\_2\_6\_0\_rc1.py load --db d02.db --date 2026-06-09<br>5. SELECT customer\_key, delivery\_dt, gallons, revenue\_amt FROM fact\_delivery … | Ticket 427838 (account 32438, delivered 2026-06-08) on key 1629, plan PB, in effect 1900-01-01 to 2026-06-08 | Ticket 427838 on key -1. 252.0 gal, revenue 441.76. | 5 tickets, 1,387.3 gal, revenue 2,597.32, margin 1,317.25:<br>427838 (account 32438, delivered 06-08, belongs on key 1629)<br>427880 (account 32067, delivered 06-09, belongs on key 1608)<br>427881 (account 25232, delivered 06-09, belongs on key 1258)<br>427922 (account 42298, delivered 06-10, … | Sales to a known customer show under the unknown account and plan (none) in v\_sales\_month\_plan. Monthly totals still hold. tkt\_unknown is too high, so Operations would chase accounts that exist. A later load does not put it right, because a ticket already loaded is skipped. The account can be found … | Open | Brian Silva |
| D-03 | TC-21<br>TC-22 | R5 | 3 | A change to an overwrite field is written to the current version only. Closed versions keep the old name, phone or credit hold. (UPDATE\_CUSTOMER is limited to current\_flag = 'Y'.) | 1. Copy dw\_qa.db to d03.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d03.db<br>3. python dwload\_2\_6\_0\_rc1.py load --db d03.db --date 2026-06-08<br>4. python dwload\_2\_6\_0\_rc1.py load --db d03.db --date 2026-06-09<br>5. python dwload\_2\_6\_0\_rc1.py load --db d03.db --date 2026-06-10<br>6. SELECT … | Both versions of 32972 show Meier, Monte (name changed the same night as the plan).<br>Both versions of 30861 show phone 580-555-8856 (changed two nights after the plan). | 32972: key 1657 (closed) Meier, Darla; key 2248 Meier, Monte.<br>30861: key 1548 (closed) 580-555-7166; key 2247 580-555-8856. | Every case in the week: 8 values on 7 closed versions. Accounts 24744, 25988 (name and credit hold), 30861, 32972, 33361, 33927, 40321. | Anyone listing old deliveries with the customer's name or phone gets the old one. None of the four report views shows these fields from closed versions, so no report total is off. | Open | Brian Silva |
| D-04 | TC-44<br>TC-45<br>TC-47 | R12 | 3 | cust\_updated counts every customer in the extract, and updated\_dt is stamped on all of them, changed or not. (UPDATE\_CUSTOMER no longer has the test for a difference that 2.5.3 had.) | 1. Copy dw\_qa.db to d04.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d04.db<br>3. python dwload\_2\_6\_0\_rc1.py load --db d04.db --date 2026-06-08<br>4. SELECT cust\_read, cust\_new, cust\_new\_version, cust\_updated FROM load\_audit WHERE business\_dt = '2026-06-08';<br>5. SELECT COUNT(\*) FROM … | cust\_updated 9 | cust\_updated 1,241. 1,250 rows carry updated\_dt 2026-06-08. | Every run. 8 to 12 June: 1,241, 1,242, 1,247, 1,247, 1,251. Should be 9, 12, 9, 11, 12.<br>A fix for D-03 that counts updated rows will count a customer once per version. TC-45 checks for that. | The run line and load\_audit no longer show how many customers changed, and updated\_dt no longer shows when a customer last changed. | Open | Brian Silva |
| D-05 | TC-51<br>TC-52 | R13 | 2 | v\_route\_accounts counts closed versions as accounts. (The upgrade rebuilds v\_customer\_lookup and v\_credit\_hold, but not this view.) | 1. Copy dw\_qa.db to d05.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d05.db<br>3. python dwload\_2\_6\_0\_rc1.py load --db d05.db --date 2026-06-08<br>4. SELECT \* FROM v\_route\_accounts WHERE route\_cd IN ('E02','E03');<br>5. SELECT SUM(accounts), SUM(tank\_gal) FROM v\_route\_accounts;<br>6. Load the … | As 2.5.3: E02 110 accounts, 65,740 gal. E03 105 accounts, 65,475 gal. Total 1,196 accounts, 658,530 gal. | E02 112 accounts, 66,740 gal. E03 106 accounts, 65,975 gal. Total 1,205 accounts, 663,030 gal. Account 40677 moved from E02 to E03 and is counted on both (keys 2063 and 2250). | After five nights, 12 of 13 routes are off. 1,252 active accounts against 1,201 (51 too many) and 687,930 gal of tank capacity against 661,290. Part of the difference on single routes comes from D-01. | Operations plans routes on wrong account and tank figures. The error grows with every plan or route change, so it would grow fastest in July. Right after the upgrade, before any change, the view is still correct (TC-56). | Open | Brian Silva |
| D-06 | TC-14 | Field table | 3 | A new version takes open\_dt from tonight's extract instead of keeping the date set at first load. (OPEN\_VERSION inserts s.open\_dt.) | 1. Copy dw\_qa.db to d06.db<br>2. python dwload\_2\_6\_0\_rc1.py upgrade --db d06.db<br>3. INSERT INTO land\_customer SELECT '2026-06-15', customer\_no, customer\_name, address, city, zip, phone, 'PB', route\_cd, tank\_gal, status\_cd, credit\_hold, '2026-06-15', '2026-06-15 12:00:00' FROM dim\_customer WHERE … | open\_dt 1989-07-25 on both versions. The CR field table says open\_dt is set once, when the account is first loaded. | Key 1004 open\_dt 1989-07-25. Key 2239 open\_dt 2026-06-15. | None in the real week, where no extract changed an open\_dt. Found with an own row. It needs a plan or route change on an account whose open\_dt has changed in the source. | The same customer shows two opening dates. No report view uses open\_dt. 2.5.3 never changes it. | Open | Brian Silva |

**Sheet: Coverage**

| Requirement coverage |   |   |   |   |
|---|---|---|---|---|
| Requirement | Short description | Case IDs | Result (met / not met / not tested) | Defect IDs |
| R1 | Upgrade keeps keys and values; second upgrade refused | TC-01, TC-02, TC-03, TC-04, TC-05 | met |   |
| R2 | New customer gets one open-ended current row | TC-06, TC-07 | met |   |
| R3 | Plan or route change closes the old version and opens a new one | TC-08, TC-09, TC-10, TC-11, TC-12, TC-13 | met |   |
| R4 | Blanks count as a change; capitals and spaces do not | TC-15, TC-16, TC-17, TC-18, TC-19, TC-20 | not met | D-01 |
| R5 | Overwrite fields are written to every version | TC-21, TC-22, TC-23 | not met | D-03 |
| R6 | One current version per customer, no overlaps, no gaps | TC-24, TC-25, TC-26 | met |   |
| R7 | Ticket goes to the version in effect on the delivery date | TC-27, TC-28, TC-29, TC-30, TC-31, TC-32 | not met | D-02 |
| R8 | Unknown account goes to key -1 | TC-33, TC-34 | met |   |
| R9 | Account twice in an extract: latest last\_mod\_ts is used | TC-35, TC-36 | met |   |
| R10 | Account missing from an extract is left alone | TC-37 | met |   |
| R11 | Rerun changes nothing; bad dates are refused | TC-38, TC-39, TC-40, TC-41 | met |   |
| R12 | load\_audit has one row per run with the right counts | TC-42, TC-43, TC-44, TC-45, TC-46, TC-47 | not met | D-01, D-02, D-04 |
| R13 | Reports give the same result as 2.5.3, apart from the plan split | TC-48, TC-49, TC-50, TC-51, TC-52, TC-53, TC-54, TC-55, TC-56, TC-57 | not met | D-01, D-02, D-05 |
| Field table | Fields set once, when the account is first loaded: open\_dt | TC-14 | not met | D-06 |

**Sheet: Rules**

| Rules for this form |   |
|---|---|
| QA-07 rev 4, J. Chavez, January 2026 |   |
| Severity |   |
| 1 | Upgrade or load fails, or data is lost or damaged and cannot be rebuilt. |
| 2 | The load runs, but the warehouse or a report gives wrong figures in ordinary use. |
| 3 | Wrong but limited: a descriptive field or a log count is off, and no report total is affected. |
| 4 | Cosmetic: wording, spacing, spelling. |
| Priority |   |
| A | Must be run before the release goes to the change board. |
| B | Run if time allows. If not run, say so on the Summary. |
| Recommendation |   |
| Promote | All A cases run, every requirement covered, and no severity 1, 2 or 3 defect is open. |
| Promote with conditions | As above, but severity 3 defects are open and each has an owner. |
| Return to development | Any severity 1 or 2 defect is open. |
| Filling it in |   |
| Test cases | One check per case. Each requirement needs at least one case, and the change itself needs both normal and edge conditions. |
| Actual result | Give what was seen: counts, keys, dates or messages. "OK" is not a result. |
| Failed cases | Each failed case points to a defect. One defect per cause, even if several cases hit it. |
| Regression | Compare with the version now in production on the same data. Say which differences are intended by the change. |
| Clean start | Start each run from an untouched copy of the QA database. |
| Who fixes | The tester reports. The developer fixes and issues a new build, and the failed cases are run again. |

**Sheet: Example cases**

| Example test cases, from the 2.5.3-rc1 test (CR-0398), B. Gordon, February 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Case ID | Requirement | What is tested | Type (new / regression / error) | Priority (A / B) | Set-up and test data | Steps | Expected result | Actual result | Status | Defect ID | Run date |
| TC-03 | R2 | Date earlier than last load is refused | error | A | Clean QA copy, last load 2026-02-06. Extract for 2026-02-04 present in landing. | 1. load --date 2026-02-04<br>2. Count dim\_customer, fact\_delivery, load\_audit | Exit code 2 and a message naming the last loaded date. Counts unchanged. | Exit code 2, "2026-02-04 is earlier than last loaded date 2026-02-06". Counts 1,208 / 5,589 / 1,834 before and after. | Pass |   | 2026-02-10 |
| TC-05 | R3 | Same date can be loaded twice | regression | A | Clean QA copy, load 2026-02-09 once. | 1. load --date 2026-02-09 again<br>2. Compare fact\_delivery before and after | Exit code 0, no tickets added. | Exit code 2, "2026-02-09 is earlier than last loaded date 2026-02-09". Rerun not possible. | Fail | D-01 | 2026-02-10 |

**Sheet: Example defect**

| Example defect, from the 2.5.3-rc1 test (CR-0398), B. Gordon, February 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Defect ID | Case ID | Requirement | Severity | Summary | Steps to repeat, from a clean copy | Expected | Actual | Extent in the test data | Effect on users | Status | Owner |
| D-01 | TC-05 | R3 | 2 | Rerun of the last loaded date is refused | 1. Copy QA database<br>2. load --date 2026-02-09<br>3. load --date 2026-02-09 | Second run completes and adds nothing | Second run stops with exit code 2 | Every rerun of the latest date | Operations cannot restart a failed night without a restore | Closed | Brian Silva |

## test\_cr0417.py

[Open the file](output/test_cr0417.py) · Python code, 60 KB

```
#!/usr/bin/env python3
"""
test_cr0417.py - release test for dwload 2.6.0 (CR-0417, price plan and route history)

Sets up and runs every case on the Test Cases tab of the QA-07 record. The build is
a parameter, so the same cases run on rc1, rc2 and later. Python 3.9+, nothing to install.

    python test_cr0417.py --build dwload_2_6_0_rc1.py --baseline dwload_2_5_3.py
                          --db dw_qa.db --work qa_run_rc1

  --build     loader under test
  --baseline  loader now in production, for the regression cases
  --db        clean QA database. It is only ever copied, never written to.
  --work      folder for the working copies and results. Must be new or empty.
  --only      run some cases only, for example --only TC-15,TC-28
  --run-date  date to put in the Run date column (default: today)

What you get in the --work folder
  results.csv   one row per case, same columns in the same order as the Test Cases tab
  TC-nn.db      the database each case left behind, for looking into a failure
  week.db       clean copy, upgraded, nights of 8 to 12 June loaded with --build
  base.db       clean copy, the same five nights loaded with --baseline

Exit code 0 = all cases passed, 1 = at least one case failed.

How expected results are worked out
  They do not come from the build. class Expected below applies CR-0417 version 3 to the
  landing rows in plain Python. It is itself checked against the baseline loader before
  any case runs: both must agree on every customer's present values and on every count
  that the CR does not change. If they disagree the script stops.

Defect ID column
  A failed case shows the defect it was logged under for rc1. If a case that passed on
  rc1 fails on a later build it shows "new": log it as a new defect. Likewise, check that
  a case still failing is failing for the same reason before reusing the old number.

Rows made up for a case use real account numbers from dim_customer, except new accounts,
which are 990xx. Made-up tickets are 99xxxx. Nothing here changes the loader.
"""
import argparse
import csv
import datetime as dt
import hashlib
import shutil
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

LOW, HIGH = "1900-01-01", "9999-12-31"
WEEK = ["2026-06-08", "2026-06-09", "2026-06-10", "2026-06-11", "2026-06-12"]
OVERWRITE = ["customer_name", "address", "city", "zip", "phone", "tank_gal", "status_cd", "credit_hold"]
HISTORY = ["price_plan_cd", "route_cd"]
LAND = ["customer_no", "customer_name", "address", "city", "zip", "phone", "price_plan_cd",
        "route_cd", "tank_gal", "status_cd", "credit_hold", "open_dt"]
A = None          # command line arguments, set in main()


# ------------------------------------------------------------------ helpers

def day_before(d):
    return (dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()


def ro(path):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def shown(v):
    return "blank" if v is None else str(v)


def some(items, n=6):
    """Short list for the Actual column: the first n items, then how many more."""
    items = [str(i) for i in items]
    return ", ".join(items[:n]) + (f" and {len(items) - n} more" if len(items) > n else "")


class Box:
    """A working copy of the clean QA database, plus the commands a case needs."""

    def __init__(self, name, upgrade=True, build=None):
        self.path = A.work / f"{name}.db"
        shutil.copyfile(A.db, self.path)
        self.build = build or A.build
        if upgrade:
            self.must("upgrade")

    def run(self, *args):
        r = subprocess.run([sys.executable, str(self.build), args[0], "--db", str(self.path), *args[1:]],
                           capture_output=True, text=True)
        text = (r.stdout + r.stderr).strip()
        return r.returncode, text.splitlines()[-1] if text else ""

    def must(self, *args):
        rc, msg = self.run(*args)
        if rc != 0:
            raise RuntimeError(f"{' '.join(args)} gave exit code {rc}: {msg}")
        return msg

    def load(self, *dates):
        for d in dates:
            self.must("load", "--date", d)

    def q(self, sql, args=()):
        con = ro(self.path)
        try:
            return [dict(r) for r in con.execute(sql, args)]
        finally:
            con.close()

    def write(self, sql, args=()):
        con = sqlite3.connect(self.path)
        con.execute(sql, args)
        con.commit()
        con.close()

    def customer(self, extract_dt, customer_no, ts=None, like="20166", **changes):
        """Landing row for an account: its values on the clean database, with changes.
        A new account takes its other values from account `like`."""
        known = clean().present(customer_no)
        row = {f: (known or clean().present(like))[f] for f in LAND}
        row["customer_no"] = customer_no
        if not known:
            row.update(customer_name="QA Test Account", open_dt=extract_dt)
        row.update(changes)
        cols = ["extract_dt"] + LAND + ["last_mod_ts"]
        vals = [extract_dt] + ["" if row[f] is None and f != "tank_gal" else row[f] for f in LAND]
        vals.append(ts or f"{extract_dt} 12:00:00")
        self.write(f"INSERT INTO land_customer ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})", vals)

    def ticket(self, extract_dt, ticket_no, customer_no, delivery_dt, gallons=200.0):
        self.write("INSERT INTO land_delivery VALUES (?,?,?,?,'ENID','117',?,1.9,0.9)",
                   (extract_dt, ticket_no, customer_no, delivery_dt, gallons))

    def versions(self, customer_no):
        return self.q("SELECT * FROM dim_customer WHERE customer_no = ? ORDER BY eff_from", (customer_no,))

    def attached(self, ticket_no):
        """Version a ticket sits on, as (customer_key, text)."""
        r = self.q("""SELECT f.customer_key k, d.customer_no n, d.price_plan_cd p, d.route_cd r, d.eff_from a, d.eff_to b
                      FROM fact_delivery f LEFT JOIN dim_customer d ON d.customer_key = f.customer_key
                      WHERE f.ticket_no = ?""", (ticket_no,))
        if not r:
            return None, f"{ticket_no} not loaded"
        r = r[0]
        if r["k"] == -1:
            return -1, f"{ticket_no} on key -1 (unknown account)"
        return r["k"], f"{ticket_no} on key {r['k']} ({shown(r['p'])}/{shown(r['r'])}, {r['a']} to {r['b']})"

    def dump(self, *tables):
        con = ro(self.path)
        try:
            return {t: sorted(map(tuple, con.execute(f"SELECT * FROM {t}")), key=repr) for t in tables}
        finally:
            con.close()

    def fingerprint(self):
        """Hash of everything in the file: structure and all rows."""
        con = ro(self.path)
        try:
            return hashlib.sha256("\n".join(con.iterdump()).encode()).hexdigest()
        finally:
            con.close()

    def counts(self):
        return " / ".join(f"{self.q(f'SELECT COUNT(*) n FROM {t}')[0]['n']:,}"
                          for t in ("dim_customer", "fact_delivery", "load_audit"))

    def last_audit(self):
        return self.q("SELECT * FROM load_audit ORDER BY run_id DESC LIMIT 1")[0]


def ver_text(rows):
    return "; ".join(f"key {r['customer_key']} {shown(r['price_plan_cd'])}/{shown(r['route_cd'])} "
                     f"{r['eff_from']} to {r['eff_to']} {r['current_flag']}" for r in rows)


def shape(rows):
    return [(r["price_plan_cd"], r["route_cd"], r["eff_from"], r["eff_to"], r["current_flag"]) for r in rows]


# ------------------------------------------------------------------ expected results, from the CR

class Expected:
    """CR-0417 R2 to R12 worked out from the landing rows without using the loader's SQL."""

    def __init__(self, path):
        con = ro(path)
        self.cust = {}                      # customer_no -> list of versions, oldest first
        for r in con.execute("SELECT * FROM dim_customer ORDER BY customer_key"):
            self.cust[r["customer_no"]] = [dict({f: r[f] for f in LAND}, key=r["customer_key"],
                                                eff_from=LOW, eff_to=HIGH)]
        self.fact = {}                      # ticket_no -> (customer_no, eff_from)
        self.seen = {r[0] for r in con.execute("SELECT ticket_no FROM fact_delivery")}
        self.audit, self.changed, self.updated = {}, {}, {}
        con.close()

    def present(self, customer_no):
        v = self.cust.get(customer_no)
        return v[-1] if v else None

    @staticmethod
    def tidy(r):
        out = {}
        for f in LAND:
            v = r[f]
            if isinstance(v, str):
                v = v.strip()
                if f in ("price_plan_cd", "route_cd", "status_cd", "credit_hold"):
                    v = v.upper()
                v = v or None
            out[f] = v
        return out

    def load(self, path, d):
        con = ro(path)
        land = con.execute("SELECT * FROM land_customer WHERE extract_dt = ? ORDER BY last_mod_ts", (d,)).fetchall()
        tickets = con.execute("SELECT * FROM land_delivery WHERE extract_dt = ?", (d,)).fetchall()
        con.close()
        latest = {}
        for r in land:                      # R9: later last_mod_ts replaces earlier
            latest[r["customer_no"].strip()] = self.tidy(r)
        new, changed, updated = [], [], []
        for no, row in latest.items():
            vs = self.cust.get(no)
            if vs is None:                  # R2
                self.cust[no] = [dict(row, key=None, eff_from=LOW, eff_to=HIGH)]
                new.append(no)
                continue
            cur = vs[-1]
            if any(cur[f] != row[f] for f in OVERWRITE):        # R5, R12
                updated.append(no)
                for v in vs:
                    v.update({f: row[f] for f in OVERWRITE})
            if any(cur[f] != row[f] for f in HISTORY):          # R3, R4
                changed.append(no)
                cur["eff_to"] = day_before(d)
                vs.append(dict(cur, key=None, eff_from=d, eff_to=HIGH, **{f: row[f] for f in HISTORY}))
        loaded = unknown = 0
        for t in tickets:                   # R7, R8
            if t["ticket_no"] in self.seen:
                continue
            self.seen.add(t["ticket_no"])
            loaded += 1
            no = (t["customer_no"] or "").strip()
            hit = [v for v in self.cust.get(no, []) if v["eff_from"] <= t["delivery_dt"] <= v["eff_to"]]
            self.fact[t["ticket_no"]] = (no, hit[0]["eff_from"]) if hit else None
            unknown += not hit
        self.changed[d], self.updated[d] = changed, updated
        self.audit[d] = dict(cust_read=len(land), cust_new=len(new), cust_new_version=len(changed),
                             cust_updated=len(updated), tkt_read=len(tickets), tkt_loaded=loaded, tkt_unknown=unknown)


_shared = {}      # things worked out or loaded once and then only read


def clean():
    """Customers as they stand on the clean database."""
    if "clean" not in _shared:
        _shared["clean"] = Expected(A.db)
    return _shared["clean"]


def expected_week():
    """Expected position after the five nights."""
    if "expected" not in _shared:
        e = Expected(A.db)
        for d in WEEK:
            e.load(A.db, d)
        _shared["expected"] = e
    return _shared["expected"]


def week():
    if "week" not in _shared:
        b = Box("week")
        b.load(*WEEK)
        _shared["week"] = b
    return _shared["week"]


def base():
    if "base" not in _shared:
        b = Box("base", upgrade=False, build=A.baseline)
        b.load(*WEEK)
        _shared["base"] = b
    return _shared["base"]


def check_expected():
    """Stop if the expected-result code and the production loader disagree where they must not."""
    e, b = expected_week(), base()
    have = {r["customer_no"]: {f: r[f] for f in LAND} for r in b.q("SELECT * FROM dim_customer")}
    want = {no: {f: vs[-1][f] for f in LAND} for no, vs in e.cust.items()}
    bad = [no for no in want if want[no] != have.get(no)] + [no for no in have if no not in want]
    for a in b.q("SELECT * FROM load_audit WHERE business_dt >= ?", (WEEK[0],)):
        x = e.audit[a["business_dt"]]
        bad += [f"{a['business_dt']} {c}" for c in ("cust_read", "cust_new", "tkt_read", "tkt_loaded", "tkt_unknown")
                if a[c] != x[c]]
        # 2.5.3 counts plan and route changes as updates, so compare the two groups together
        both = len(set(e.changed[a["business_dt"]]) | set(e.updated[a["business_dt"]]))
        if a["cust_updated"] != both:
            bad.append(f"{a['business_dt']} cust_updated")
    if bad:
        sys.exit(f"Expected results do not agree with {A.baseline.name}: {some(bad)}. Nothing was tested.")
    print(f"Expected results agree with {A.baseline.name} on {len(want):,} account numbers and five nights of counts.\n")


def week_report(view):
    key = lambda r: tuple(r.values())
    new, old = {key(r) for r in week().q(f"SELECT * FROM {view}")}, {key(r) for r in base().q(f"SELECT * FROM {view}")}
    return new, old


# ------------------------------------------------------------------ the cases

CASES = []


def case(tc, req, what, kind, prio, setup, steps, expect, defect=""):
    """Register a case. The function returns (passed, actual) or (passed, actual, expected, defect)."""
    def wrap(fn):
        CASES.append(dict(id=tc, req=req, what=what, kind=kind, prio=prio, setup=setup,
                          steps=steps, expect=expect, defect=defect, fn=fn))
        return fn
    return wrap


WK_SET = "Clean copy, upgraded, then the real extracts of 8 to 12 June loaded in order (week.db)."
WK_BASE = WK_SET + " Second clean copy with the same five nights loaded by 2.5.3 (base.db)."
WK_STEPS = "1. upgrade\n2. load 2026-06-08, 09, 10, 11, 12\n"


# ---- R1 upgrade

@case("TC-01", "R1", "Upgrade keeps every customer_key and every value", "new", "A", "Clean copy, not yet upgraded.",
      "1. Copy dim_customer\n2. upgrade\n3. Compare all rows and all 14 old columns, and fact_delivery",
      "Exit code 0. All 1,239 rows (1,238 customers and key -1) keep their key and values. fact_delivery unchanged.")
def _(n):
    b = Box(n, upgrade=False)
    old, facts = b.q("SELECT * FROM dim_customer"), b.dump("fact_delivery")
    rc, msg = b.run("upgrade")
    new = {r["customer_key"]: r for r in b.q("SELECT * FROM dim_customer")}
    diff = [r["customer_key"] for r in old if {k: new.get(r["customer_key"], {}).get(k) for k in r} != r]
    same = facts == b.dump("fact_delivery")
    return (rc == 0 and not diff and len(new) == len(old) and same,
            f"Exit code {rc}, \"{msg}\". Rows {len(old):,} before, {len(new):,} after, {len(diff)} with a changed key or value. "
            f"fact_delivery {'unchanged' if same else 'CHANGED'}.")


@case("TC-02", "R1", "Each existing row becomes the current version, open-ended both ways", "new", "A",
      "Clean copy, upgraded.", "1. upgrade\n2. Count dim_customer by eff_from, eff_to, current_flag",
      "One group only: 1900-01-01, 9999-12-31, Y, 1,239 rows.")
def _(n):
    g = Box(n).q("SELECT eff_from, eff_to, current_flag, COUNT(*) n FROM dim_customer GROUP BY 1,2,3")
    return (len(g) == 1 and tuple(g[0].values()) == (LOW, HIGH, "Y", 1239),
            "; ".join(f"{r['eff_from']}, {r['eff_to']}, {r['current_flag']}: {r['n']:,} rows" for r in g))


def second_upgrade(b):
    before, c = b.fingerprint(), b.counts()
    rc, msg = b.run("upgrade")
    same = before == b.fingerprint()
    return (rc == 2 and bool(msg) and same,
            f"Exit code {rc}, \"{msg}\". Counts {c} before, {b.counts()} after. Full content {'identical' if same else 'CHANGED'}.")


@case("TC-03", "R1", "Second upgrade, straight after the first, is refused", "error", "A", "Clean copy, upgraded once.",
      "1. upgrade\n2. upgrade again\n3. Compare the whole database before and after step 2",
      "Exit code 2 and a message. Nothing changed.")
def _(n):
    return second_upgrade(Box(n))


@case("TC-04", "R1", "Second upgrade after a night with version changes is refused and does not reset history", "error", "B",
      "Clean copy, upgraded, 8 June loaded.",
      "1. upgrade\n2. load 2026-06-08\n3. upgrade again\n4. Compare the whole database before and after step 3",
      "Exit code 2 and a message. Nothing changed, closed versions still closed.")
def _(n):
    b = Box(n)
    b.load(WEEK[0])
    return second_upgrade(b)


@case("TC-05", "R1", "Load before the upgrade is refused", "error", "B", "Clean copy, not upgraded.",
      "1. load 2026-06-08\n2. Compare the whole database before and after", "Exit code 2 and a message. Nothing changed.")
def _(n):
    b = Box(n, upgrade=False)
    before = b.fingerprint()
    rc, msg = b.run("load", "--date", WEEK[0])
    same = before == b.fingerprint()
    return rc == 2 and same, f"Exit code {rc}, \"{msg}\". Counts {b.counts()}, full content {'identical' if same else 'CHANGED'}."


# ---- R2 new customers

@case("TC-06", "R2", "New accounts in the real week", "new", "A", WK_SET,
      WK_STEPS + "3. List accounts that were not on the clean copy",
      "13 new accounts, one row each, current, 1900-01-01 to 9999-12-31, values as in the extract.")
def _(n):
    e = expected_week()
    new = [no for no in e.cust if not clean().present(no)]
    good, bad = [], []
    for no in new:
        v = week().versions(no)
        ok = len(v) == 1 and shape(v)[0][2:] == (LOW, HIGH, "Y") and all(v[0][f] == e.cust[no][0][f] for f in LAND)
        (good if ok else bad).append(no)
    extra = {r["customer_no"] for r in week().q("SELECT customer_no FROM dim_customer")} - set(e.cust)
    return (len(new) == 13 and not bad and not extra,
            f"{len(good)} of {len(new)} accounts as expected: {some(sorted(good), 13)}. Wrong: {len(bad)}. Not in any extract: {len(extra)}.")


@case("TC-07", "R2", "New account with no plan and no route yet", "new", "A",
      "Clean copy, upgraded. Own row: new account 99002 in extract 2026-06-15, plan and route blank.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 99002",
      "One row, blank/blank, 1900-01-01 to 9999-12-31, Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "99002", price_plan_cd=None, route_cd=None)
    b.load("2026-06-15")
    v = b.versions("99002")
    return shape(v) == [(None, None, LOW, HIGH, "Y")], ver_text(v)


# ---- R3 plan or route change

def example(n):
    b = Box(n)
    for d in WEEK:
        b.customer(d, "99001", price_plan_cd="MKT" if d < "2026-06-10" else "PB", open_dt="2026-06-08")
    b.ticket("2026-06-12", "990001", "99001", "2026-06-09")
    b.ticket("2026-06-12", "990002", "99001", "2026-06-10")
    b.load(*WEEK)
    return b


EX_SET = ("Clean copy, upgraded. Own rows: account 99001 added to the five real extracts, MKT on 8 and 9 June, "
          "PB from 10 June. Tickets 990001 (delivered 9 June) and 990002 (delivered 10 June), both keyed 12 June.")


@case("TC-08", "R3", "The worked example in the CR: 99001 goes from MKT to PB on 10 June", "new", "A", EX_SET,
      WK_STEPS + "3. List versions of 99001",
      "Two versions with different keys: MKT 1900-01-01 to 2026-06-09 N, PB 2026-06-10 to 9999-12-31 Y.")
def _(n):
    v = example(n).versions("99001")
    return (shape(v) == [("MKT", "E01", LOW, "2026-06-09", "N"), ("PB", "E01", "2026-06-10", HIGH, "Y")]
            and len({r["customer_key"] for r in v}) == 2, ver_text(v))


@case("TC-09", "R3", "Every change in the real week from one plan or route to another", "new", "A", WK_SET,
      WK_STEPS + "3. Compare dates, flags, keys, plan and route of all versions of these accounts with the extracts",
      "51 changes on 50 accounts. Old version closed the day before the business date with its old key, plan and route. "
      "New key for the new version.")
def _(n):
    e = expected_week()
    blank = {no for no, vs in e.cust.items() if len(vs) > 1 and any(v[f] is None for v in vs for f in HISTORY)}
    nos = [no for no, vs in e.cust.items() if len(vs) > 1 and no not in blank]
    changes = sum(len(e.cust[no]) - 1 for no in nos)
    bad = []
    for no in nos:
        v = week().versions(no)
        want = [(x["price_plan_cd"], x["route_cd"], x["eff_from"], x["eff_to"], "Y" if x["eff_to"] == HIGH else "N")
                for x in e.cust[no]]
        key = e.cust[no][0]["key"]
        if shape(v) != want or (key and v[0]["customer_key"] != key) or len({r["customer_key"] for r in v}) != len(v):
            bad.append(no)
    return (changes == 51 and not bad,
            f"{changes} changes on {len(nos)} accounts, {len(bad)} wrong{': ' + some(bad) if bad else ''}. "
            f"Three versions on 28297: {ver_text(week().versions('28297'))}")


@case("TC-10", "R3", "Plan and route change on the same night", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (MKT/E01) becomes PB/E02 in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20166",
      "One new version only: MKT/E01 to 2026-06-14 N, PB/E02 from 2026-06-15 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="PB", route_cd="E02")
    b.load("2026-06-15")
    v = b.versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-14", "N"), ("PB", "E02", "2026-06-15", HIGH, "Y")], ver_text(v)


def three_nights(n):
    b = Box(n)
    for d, plan in (("2026-06-15", "CAP"), ("2026-06-16", "FIX"), ("2026-06-17", "MKT")):
        b.customer(d, "20166", price_plan_cd=plan)
    b.ticket("2026-06-17", "990003", "20166", "2026-06-15")
    b.load("2026-06-15", "2026-06-16", "2026-06-17")
    return b


N3_SET = ("Clean copy, upgraded. Own rows: 20166 (MKT) is CAP on 2026-06-15, FIX on 2026-06-16 and MKT again on 2026-06-17. "
          "Ticket 990003 delivered 2026-06-15, keyed 2026-06-17.")


@case("TC-11", "R3", "A change on three nights running, ending on the first plan", "new", "A", N3_SET,
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15, 16, 17\n4. List versions of 20166",
      "Four versions: MKT to 06-14, CAP 06-15 to 06-15, FIX 06-16 to 06-16, MKT from 06-17. Only the last is Y.")
def _(n):
    v = three_nights(n).versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-14", "N"), ("CAP", "E01", "2026-06-15", "2026-06-15", "N"),
                        ("FIX", "E01", "2026-06-16", "2026-06-16", "N"), ("MKT", "E01", "2026-06-17", HIGH, "Y")], ver_text(v)


@case("TC-12", "R3", "Pre-buy sign-up on 1 July, change across a month end", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (MKT) becomes PB in extract 2026-07-01.",
      "1. upgrade\n2. Insert the row\n3. load 2026-07-01\n4. List versions of 20166",
      "MKT to 2026-06-30 N, PB from 2026-07-01 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-07-01", "20166", price_plan_cd="PB")
    b.load("2026-07-01")
    v = b.versions("20166")
    return shape(v) == [("MKT", "E01", LOW, "2026-06-30", "N"), ("PB", "E01", "2026-07-01", HIGH, "Y")], ver_text(v)


@case("TC-13", "R3", "Many accounts change on one night", "new", "B",
      "Clean copy, upgraded. Own rows: all 605 MKT accounts become PB in extract 2026-07-01.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-07-01\n4. Count versions and keys",
      "605 versions closed and 605 opened, all keys different, one current version per customer.")
def _(n):
    b = Box(n)
    b.write(f"""INSERT INTO land_customer SELECT '2026-07-01', {','.join(LAND).replace('price_plan_cd', "'PB'")},
                '2026-07-01 12:00:00' FROM dim_customer WHERE price_plan_cd = 'MKT'""")
    b.load("2026-07-01")
    r = b.q("""SELECT SUM(eff_to = '2026-06-30' AND current_flag = 'N' AND price_plan_cd = 'MKT') closed,
                      SUM(eff_from = '2026-07-01' AND current_flag = 'Y' AND price_plan_cd = 'PB') opened,
                      COUNT(*) total, COUNT(DISTINCT customer_key) keys FROM dim_customer""")[0]
    multi = b.q("SELECT customer_no FROM dim_customer GROUP BY 1 HAVING SUM(current_flag = 'Y') <> 1")
    return (r["closed"] == r["opened"] == 605 and r["total"] == r["keys"] == 1844 and not multi,
            f"Closed {r['closed']}, opened {r['opened']}. {r['total']:,} rows, {r['keys']:,} different keys. "
            f"{len(multi)} customers without exactly one current version.")


@case("TC-14", "Field table", "open_dt is set once and stays the same when a new version opens", "new", "A",
      "Clean copy, upgraded. Own row: 20166 (open_dt 1989-07-25) becomes PB in extract 2026-06-15, and that extract carries open_dt 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List open_dt on both versions of 20166",
      "open_dt 1989-07-25 on both versions (CR field table: open_dt is set once, when the account is first loaded).", "D-06")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="PB", open_dt="2026-06-15")
    b.load("2026-06-15")
    v = b.versions("20166")
    return ([r["open_dt"] for r in v] == ["1989-07-25"] * 2,
            "; ".join(f"key {r['customer_key']} {r['price_plan_cd']} open_dt {r['open_dt']}" for r in v))


# ---- R4 blanks, capitals, spaces

def blank_week(pick, count):
    """Real-week changes to or from blank. pick(old, new) selects the kind."""
    e, good, bad = expected_week(), [], []
    for no, vs in sorted(e.cust.items()):
        for old, new in zip(vs, vs[1:]):
            if pick(old, new):
                v = week().versions(no)
                ok = shape(v) == [(x["price_plan_cd"], x["route_cd"], x["eff_from"], x["eff_to"],
                                   "Y" if x["eff_to"] == HIGH else "N") for x in vs]
                (good if ok else bad).append((no, new["eff_from"], old, new, v))
    txt = f"{len(good)} of {len(good) + len(bad)} opened a new version."
    if bad:
        txt += " Still one version with the old value: " + ", ".join(
            f"{no} ({a[5:]}, {shown(o['price_plan_cd'])}/{shown(o['route_cd'])} should be "
            f"{shown(w['price_plan_cd'])}/{shown(w['route_cd'])})" for no, a, o, w, _ in bad)
    return not bad and len(good) == count, txt + ("." if bad else "")


@case("TC-15", "R4", "No route to a route", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 6 accounts whose route went from blank to a value",
      "A closed version with blank route and a new version with the route, 6 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["route_cd"] is None and w["route_cd"] is not None, 6)


@case("TC-16", "R4", "A route to no route", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 2 accounts whose route went to blank",
      "A closed version with the old route and a new version with blank route, 2 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["route_cd"] is not None and w["route_cd"] is None, 2)


@case("TC-17", "R4", "No plan to a plan", "new", "A", WK_SET,
      WK_STEPS + "3. List versions of the 5 accounts whose plan went from blank to a value",
      "A closed version with blank plan and a new version with the plan, 5 accounts.", "D-01")
def _(n):
    return blank_week(lambda o, w: o["price_plan_cd"] is None and w["price_plan_cd"] is not None, 5)


@case("TC-18", "R4", "A plan to no plan", "new", "A",
      "Clean copy, upgraded. Own row: 20179 (CAP/E01) has a blank plan in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20179",
      "CAP/E01 to 2026-06-14 N, blank/E01 from 2026-06-15 Y.", "D-01")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20179", price_plan_cd=None)
    b.load("2026-06-15")
    v = b.versions("20179")
    return shape(v) == [("CAP", "E01", LOW, "2026-06-14", "N"), (None, "E01", "2026-06-15", HIGH, "Y")], ver_text(v)


@case("TC-19", "R4", "A difference only in capitals or spaces is not a change", "new", "A",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 plan 'mkt', route ' e01 '; 20179 plan ' CAP', route 'e01'; "
      "20257 (no route) route of three spaces.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. List versions of the 3 accounts",
      "One version each, 1900-01-01 to 9999-12-31, values stored clean. cust_new_version 0.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20166", price_plan_cd="mkt", route_cd=" e01 ")
    b.customer("2026-06-15", "20179", price_plan_cd=" CAP", route_cd="e01")
    b.customer("2026-06-15", "20257", route_cd="   ")
    b.load("2026-06-15")
    v = [b.versions(x) for x in ("20166", "20179", "20257")]
    nv = b.last_audit()["cust_new_version"]
    return ([shape(x) for x in v] == [[("MKT", "E01", LOW, HIGH, "Y")], [("CAP", "E01", LOW, HIGH, "Y")], [("MKT", None, LOW, HIGH, "Y")]]
            and nv == 0, "; ".join(ver_text(x) for x in v) + f". cust_new_version {nv}.")


@case("TC-20", "R4", "Plan changes and route goes from blank to a value on the same night", "new", "B",
      "Clean copy, upgraded. Own row: 20257 (MKT/blank) becomes PB/A02 in extract 2026-06-15.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List versions of 20257",
      "One new version: MKT/blank to 2026-06-14 N, PB/A02 from 2026-06-15 Y.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "20257", price_plan_cd="PB", route_cd="A02")
    b.load("2026-06-15")
    v = b.versions("20257")
    return shape(v) == [("MKT", None, LOW, "2026-06-14", "N"), ("PB", "A02", "2026-06-15", HIGH, "Y")], ver_text(v)


# ---- R5 overwrite fields

def stale(nos):
    """Closed versions whose overwrite fields differ from the expected present values."""
    e, out = expected_week(), []
    for no in nos:
        for r in week().versions(no):
            for f in OVERWRITE:
                if r[f] != e.cust[no][0][f]:
                    out.append(f"{no} key {r['customer_key']} {f} still {shown(r[f])}, should be {shown(e.cust[no][0][f])}")
    return out


@case("TC-21", "R5", "Overwrite field changes on a later night than the plan or route", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the 8 overwrite fields on all versions of 24744, 25988, 30861, 33361, 40321",
      "The new phone, name or credit hold is on every version, closed ones included.", "D-03")
def _(n):
    bad = stale(["24744", "25988", "30861", "33361", "40321"])
    return not bad, f"{len(bad)} values out of date on closed versions: " + "; ".join(bad) if bad else "All versions carry the present values."


@case("TC-22", "R5", "Overwrite field changes on the same night as the plan", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the 8 overwrite fields on all versions of 32972 and 33927",
      "The version closed that night also gets the new name or phone.", "D-03")
def _(n):
    bad = stale(["32972", "33927"])
    return not bad, f"{len(bad)} values out of date on closed versions: " + "; ".join(bad) if bad else "All versions carry the present values."


@case("TC-23", "R5", "All 8 overwrite fields change, plan and route do not", "new", "A",
      "Clean copy, upgraded. Own row: 20166 in extract 2026-06-15 with new name, address, city, zip, tank 1000, status C, credit hold Y, phone blank.",
      "1. upgrade\n2. Insert the row\n3. load 2026-06-15\n4. List 20166",
      "Still one version with the same key 1004. All 8 fields have the new value.")
def _(n):
    b = Box(n)
    new = dict(customer_name="Tipton, Kayla", address="12 QA St", city="Garber", zip="73738", phone=None,
               tank_gal=1000, status_cd="C", credit_hold="Y")
    b.customer("2026-06-15", "20166", **new)
    b.load("2026-06-15")
    v = b.versions("20166")
    ok = [f for f in OVERWRITE if v[0][f] == new[f]]
    return (len(v) == 1 and v[0]["customer_key"] == 1004 and len(ok) == 8 and shape(v) == [("MKT", "E01", LOW, HIGH, "Y")],
            f"{len(v)} version, key {v[0]['customer_key']}, {len(ok)} of 8 fields updated: " +
            ", ".join(f"{f} {shown(v[0][f])}" for f in OVERWRITE))


# ---- R6 one current version, no overlaps, no gaps

@case("TC-24", "R6", "Exactly one current version per customer after the real week", "new", "A", WK_SET,
      WK_STEPS + "3. Count current versions per customer_no", "1,251 customers and the unknown row, one current version each.")
def _(n):
    r = week().q("SELECT customer_no, SUM(current_flag = 'Y') c, SUM(current_flag = 'Y' AND eff_to <> ?) w "
                 "FROM dim_customer GROUP BY 1", (HIGH,))
    bad = [x["customer_no"] for x in r if x["c"] != 1 or x["w"]]
    return len(r) == 1252 and not bad, f"{len(r):,} account numbers including UNKNOWN. {len(bad)} without exactly one current version."


@case("TC-25", "R6", "No overlap and no uncovered day between versions", "new", "A",
      WK_SET + " Also 20166 from TC-11, with three changes on three nights.",
      WK_STEPS + "3. For each customer check first eff_from, last eff_to, and that each version starts the day after the one before",
      "Every customer covered from 1900-01-01 to 9999-12-31 without overlap or gap.")
def _(n):
    bad, multi = [], 0
    for b in (week(), three_nights(n)):
        per = defaultdict(list)
        for r in b.q("SELECT customer_no, eff_from, eff_to FROM dim_customer ORDER BY customer_no, eff_from"):
            per[r["customer_no"]].append((r["eff_from"], r["eff_to"]))
        for no, vs in per.items():
            multi += len(vs) > 1
            if vs[0][0] != LOW or vs[-1][1] != HIGH or any(x[1] != day_before(y[0]) for x, y in zip(vs, vs[1:])):
                bad.append(no)
    return not bad, f"{multi} customers with more than one version checked, {len(bad)} with an overlap or a gap{': ' + some(bad) if bad else ''}."


@case("TC-26", "R6", "A load that breaks off part way leaves no half-closed versions", "error", "B",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 becomes PB, and ticket 990004 is in the extract twice, which stops the load after the versions are written.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. Compare the whole database before and after",
      "Load stops with an error, as 2.5.3 does. Nothing changed, 20166 still has one current version.")
def _(n):
    out = []
    for nm, b in ((n, Box(n)), (n + "_base", Box(n + "_base", upgrade=False, build=A.baseline))):
        b.customer("2026-06-15", "20166", price_plan_cd="PB")
        b.ticket("2026-06-15", "990004", "20166", "2026-06-15")
        b.ticket("2026-06-15", "990004", "20166", "2026-06-15")
        before = b.fingerprint()
        rc, msg = b.run("load", "--date", "2026-06-15")
        out.append((rc, msg, before == b.fingerprint(), b))
    (rc, msg, same, b), (rc0, _m, _s, _b) = out
    return (rc != 0 and rc == rc0 and same and len(b.versions("20166")) == 1,
            f"Exit code {rc} (2.5.3: {rc0}), \"{msg}\". Full content {'identical' if same else 'CHANGED'}. 20166: {ver_text(b.versions('20166'))}")


# ---- R7 tickets

@case("TC-27", "R7", "Delivered on the first day of a version (worked example)", "new", "A", EX_SET,
      WK_STEPS + "3. Show the version ticket 990002 is on", "990002 is on the PB version, from 2026-06-10.")
def _(n):
    b = example(n)
    k, t = b.attached("990002")
    return k == b.versions("99001")[1]["customer_key"], t


@case("TC-28", "R7", "Delivered on the last day of a version, keyed later (worked example)", "new", "A", EX_SET,
      WK_STEPS + "3. Show the version ticket 990001 is on", "990001 is on the MKT version, to 2026-06-09.", "D-02")
def _(n):
    b = example(n)
    k, t = b.attached("990001")
    return k == b.versions("99001")[0]["customer_key"], t


@case("TC-29", "R7", "Keyed ten days late, two versions back", "new", "A",
      "Clean copy, upgraded. Own rows: 20166 (MKT) becomes CAP on 2026-06-17 and PB on 2026-06-22. Ticket 990005 delivered 2026-06-15, keyed 2026-06-25.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-17, 22, 25\n4. Show the version ticket 990005 is on",
      "990005 is on the first version, MKT, to 2026-06-16.")
def _(n):
    b = Box(n)
    b.customer("2026-06-17", "20166", price_plan_cd="CAP")
    b.customer("2026-06-22", "20166", price_plan_cd="PB")
    b.customer("2026-06-25", "20166", price_plan_cd="PB")
    b.ticket("2026-06-25", "990005", "20166", "2026-06-15")
    b.load("2026-06-17", "2026-06-22", "2026-06-25")
    k, t = b.attached("990005")
    return k == 1004, t


@case("TC-30", "R7", "Delivered on the only day a version was in effect", "new", "A", N3_SET,
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15, 16, 17\n4. Show the version ticket 990003 is on",
      "990003 is on the CAP version, 2026-06-15 to 2026-06-15.", "D-02")
def _(n):
    b = three_nights(n)
    k, t = b.attached("990003")
    return k == b.versions("20166")[1]["customer_key"], t


@case("TC-31", "R7", "Delivered before the new account was first loaded", "new", "A",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: new account 99003, ticket 990006 delivered 2026-06-12.",
      "1. upgrade\n2. Insert the rows\n3. load 2026-06-15\n4. Show the version ticket 990006 is on",
      "990006 is on the only version of 99003.")
def _(n):
    b = Box(n)
    b.customer("2026-06-15", "99003")
    b.ticket("2026-06-15", "990006", "99003", "2026-06-12")
    b.load("2026-06-15")
    k, t = b.attached("990006")
    return k == b.versions("99003")[0]["customer_key"], t


def week_misplaced():
    """Real-week tickets not on the expected version: [(ticket, account, delivery date, gallons, revenue, margin, expected plan)]"""
    e, out = expected_week(), []
    have = {r["ticket_no"]: r for r in week().q(
        """SELECT f.*, d.customer_no, d.eff_from FROM fact_delivery f
           LEFT JOIN dim_customer d ON d.customer_key = f.customer_key WHERE f.load_dt >= ?""", (WEEK[0],))}
    for t, want in e.fact.items():
        r = have.get(t)
        got = None if r is None or r["customer_key"] == -1 else (r["customer_no"], r["eff_from"])
        if r is None or got != want:
            plan = next(v["price_plan_cd"] for v in e.cust[want[0]] if v["eff_from"] == want[1]) if want else None
            out.append((t, want[0] if want else None, r and r["delivery_dt"], r and r["gallons"], r and r["revenue_amt"],
                        r and r["margin_amt"], plan, r and r["customer_key"]))
    return len(e.fact), out


@case("TC-32", "R7", "Every ticket in the real week is on the right version", "new", "A", WK_SET,
      WK_STEPS + "3. Compare the version of all 184 tickets with account and delivery date in the landing rows",
      "All 184 as expected: 182 on the version in effect on the delivery date, 2 unknown accounts on key -1.", "D-02")
def _(n):
    total, bad = week_misplaced()
    txt = f"{total - len(bad)} of {total} as expected, {len(bad)} wrong."
    if bad:
        txt += " " + "; ".join(f"{t} (account {c}, delivered {d[5:]}) on key {k}" for t, c, d, _g, _r, _m, _p, k in bad) + "."
    return total == 184 and not bad, txt


# ---- R8 unknown accounts

@case("TC-33", "R8", "Tickets in the real week for accounts not on dim_customer", "regression", "A", WK_BASE,
      WK_STEPS + "3. Show tickets 427798 (account 32093) and 427888 (account 23141) in both databases",
      "Both loaded under key -1 with gallons and amounts, the same as 2.5.3.")
def _(n):
    sql = "SELECT * FROM fact_delivery WHERE ticket_no IN ('427798','427888') ORDER BY 1"
    r, o = week().q(sql), base().q(sql)
    return (len(r) == 2 and r == o and all(x["customer_key"] == -1 for x in r),
            "; ".join(f"{x['ticket_no']} key {x['customer_key']}, {x['gallons']} gal, {x['revenue_amt']}" for x in r) +
            f". {'Same as' if r == o else 'DIFFERENT from'} 2.5.3.")


@case("TC-34", "R8", "Ticket with no account number", "regression", "B",
      "Clean copy, upgraded. Own rows, extract 2026-06-15: 20166 unchanged, ticket 990007 with a blank account number.",

… (the rest is in the original file)
```
