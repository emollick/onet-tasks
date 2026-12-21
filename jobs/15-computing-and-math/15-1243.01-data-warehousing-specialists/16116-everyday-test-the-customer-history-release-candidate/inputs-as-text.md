# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-0417\_customer\_history.docx

[Open the file](inputs/CR-0417_customer_history.docx) · Word document, 39 KB

| **Title**                   | Keep price plan and route history on the customer table                                |
|-----------------------------|----------------------------------------------------------------------------------------|
| **Requested by**            | Dana Griffin, Pricing & Contracts                                                      |
| **Developer**               | Brian Silva                                                                            |
| **Approved by**             | Guadalupe Tran, Controller, 8 May 2026                                                 |
| **Target release**          | dwload 2.6.0, change board 18 June 2026, live before pre-buy sign-up opens 1 July 2026 |
| **Version of this request** | 3, 28 May 2026                                                                         |

#### Why we need it

The warehouse holds one row per customer. When a customer moves from market price to pre-buy, the nightly load overwrites the plan, and every gallon that customer ever bought then shows under pre-buy. Last July 1,900 customers changed plan in three weeks and the plan margin report for the winter before was useless to us by August. The same thing happens with routes whenever Operations rebalances them.

We want each delivery reported under the plan and route the customer was on the day of the delivery, and we want it to stay there.

#### Which fields keep history

| **Handling**                               | **Fields on dim_customer**                                                 |
|--------------------------------------------|----------------------------------------------------------------------------|
| Keep history                               | price_plan_cd, route_cd                                                    |
| Overwrite                                  | customer_name, address, city, zip, phone, tank_gal, status_cd, credit_hold |
| Set once, when the account is first loaded | customer_no, open_dt                                                       |

#### Requirements

"Business date" is the date given to the load, the same as extract_dt on the landing tables.

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                                               |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Upgrade. Existing customers keep their customer_key and all their values. Each existing row becomes the current version, effective 1900-01-01 to 9999-12-31. Running the upgrade a second time is refused and changes nothing.                                                                                                                |
| R2      | New customer. One row, current, effective 1900-01-01 to 9999-12-31.                                                                                                                                                                                                                                                                           |
| R3      | Plan or route change. The current version is closed with eff_to = the day before the business date and current_flag = N. A new version opens with a new customer_key, eff_from = the business date, eff_to = 9999-12-31, current_flag = Y. The closed version keeps its old plan and route.                                                   |
| R4      | Blanks count. Going from no route to a route, from a route to no route, or the same with the plan, is a change and is handled as in R3. A difference only in capitals or in leading or trailing spaces is not a change.                                                                                                                       |
| R5      | Overwrite fields. A change is written to every version of that customer, closed ones included, so that old deliveries show the present name and phone. It does not open a new version. If plan or route changes the same night, R3 and R5 both apply.                                                                                         |
| R6      | Every customer has exactly one current version. Versions of a customer do not overlap and leave no days uncovered.                                                                                                                                                                                                                            |
| R7      | Deliveries. A ticket is attached to the version in effect on its delivery date, counting both the eff_from day and the eff_to day, however late the ticket is keyed. Plants may key paper tickets up to ten days late.                                                                                                                        |
| R8      | A ticket whose account number is not on dim_customer is still loaded, under customer_key -1, as today.                                                                                                                                                                                                                                        |
| R9      | An account that appears twice in one extract is loaded from the row with the latest last_mod_ts, as today.                                                                                                                                                                                                                                    |
| R10     | An account missing from an extract is left as it is. No version is closed.                                                                                                                                                                                                                                                                    |
| R11     | Running the same extract for the same business date again changes nothing on dim_customer or fact_delivery. A date earlier than the last loaded date, or a date with no customer extract, is refused with a message and nothing is changed.                                                                                                   |
| R12     | load_audit gets one row per run. cust_read and tkt_read = rows in the extract. cust_new = new customers. cust_new_version = versions opened under R3. cust_updated = customers with a change in at least one overwrite field. tkt_loaded = tickets added. tkt_unknown = tickets added under key -1.                                           |
| R13     | Reports. v_customer_lookup, v_credit_hold and v_route_accounts show the present position only, and give the same result they would give under 2.5.3. v_sales_month_plan gives the same tickets, gallons, revenue and margin per month as 2.5.3. Its split by plan follows the version on each delivery, so that split will differ from 2.5.3. |

#### Example

Account 99001 is on MKT. The extract for Wednesday 10 June shows it on PB.

| **Version** | **price_plan_cd** | **eff_from** | **eff_to** | **current_flag** |
|-------------|-------------------|--------------|------------|------------------|
| 1           | MKT               | 1900-01-01   | 2026-06-09 | N                |
| 2           | PB                | 2026-06-10   | 9999-12-31 | Y                |

A ticket delivered 9 June and keyed on 12 June belongs to version 1. A ticket delivered 10 June belongs to version 2.

#### Not part of this change

- Rebuilding plan or route history from before go-live.

- An extract reissued with different content for a date already loaded. We restore the backup and load again, as today.

- Contract dates from the contracts system. The plan changes in the warehouse on the night we see it.

#### Revisions

| **Version** | **Date**    | **By**     | **Change**                                             |
|-------------|-------------|------------|--------------------------------------------------------|
| 1           | 22 Apr 2026 | D. Griffin | First draft, price plan only                           |
| 2           | 6 May 2026  | D. Griffin | Route added at the request of Andre Mason, Operations  |
| 3           | 28 May 2026 | B. Silva   | R7 wording on late tickets, R12 counts, worked example |

## QA-07\_release\_test\_record.xlsx

[Open the file](inputs/QA-07_release_test_record.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

- QA-07  Release test record
- Chisholm Plains Propane, LLC   Data Warehouse
- Release and build
- Change request
- Tester
- Test dates
- Test environment
- Scope tested
- Not tested, and why
- Cases planned
- Cases run
- Passed
- Failed
- Blocked / not run
- Defects open: severity 1
- Defects open: severity 2
- Defects open: severity 3
- Defects open: severity 4
- Recommendation to change board
- Reason for recommendation
- Needed before retest

**Sheet: Test Cases**

| Test cases |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Case ID | Requirement | What is tested | Type (new / regression / error) | Priority (A / B) | Set-up and test data | Steps | Expected result | Actual result | Status | Defect ID | Run date |

**Sheet: Defects**

| Defect log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Defect ID | Case ID | Requirement | Severity | Summary | Steps to repeat, from a clean copy | Expected | Actual | Extent in the test data | Effect on users | Status | Owner |

**Sheet: Coverage**

| Requirement coverage |   |   |   |   |
|---|---|---|---|---|
| Requirement | Short description | Case IDs | Result (met / not met / not tested) | Defect IDs |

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

## dw\_qa.db

[Open the file](inputs/dw_qa.db) · SQLite database, 1.8 MB

**Table: dim\_price\_plan** (7 rows)

| price\_plan\_cd | plan\_name |
|---|---|
| MKT | Market price, day of delivery |
| PB | Pre-buy gallons |
| CAP | Capped price |
| FIX | Fixed price contract |
| COM | Commercial / public account |
| AG | Agricultural bulk |
| EMP | Employee |

**Table: dim\_plant** (3 rows)

| plant\_cd | plant\_name |
|---|---|
| ENID | Enid |
| FAIR | Fairview |
| ALVA | Alva |

**Table: dim\_customer** (1,239 rows)

| customer\_key | customer\_no | customer\_name | address | city | zip | phone | price\_plan\_cd | route\_cd | tank\_gal | status\_cd | credit\_hold | open\_dt | updated\_dt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -1 | UNKNOWN | Unknown account |   |   |   |   |   |   |   | X | N |   | 2019-03-04 |
| 1001 | 20122 | Jantz Welding &amp; Repair | 9368 S County Road 876 | Alva | 73717 | 580-555-7934 | PB | A02 | 500 | A | N | 1989-06-12 | 2025-10-10 |
| 1002 | 20150 | Castillo, Justin &amp; Stan | 971 S Cherry Ave | Enid | 73701 | 580-555-8925 | CAP | E01 | 250 | A | N | 1989-06-27 | 2025-04-12 |
| 1003 | 20162 | Regier Farms | 2897 E Highway 64 | Dacoma | 73731 | 580-555-6034 | AG | A03 | 2000 | A | N | 1989-07-11 | 2025-05-01 |
| 1004 | 20166 | Tipton, Kayla &amp; Connie | 1843 W Broadway Dr | Enid | 73703 | 580-555-2708 | MKT | E01 | 500 | A | N | 1989-07-25 | 2026-05-05 |
| 1005 | 20179 | Meier, Norma &amp; Darrell | 2894 E Cedar St | Enid | 73701 | 580-555-3796 | CAP | E01 | 500 | A | N | 1989-08-08 | 2025-03-18 |
| 1006 | 20208 | Coffey, Larry | 6580 E County Road 1900 | Cleo Springs | 73729 | 580-555-3166 | PB | F01 | 120 | A | N | 1989-08-22 | 2025-10-25 |
| 1007 | 20235 | Lopez, Gary &amp; Donna | 1125 W Maple Ave | Waukomis | 73773 | 580-555-1143 | MKT | E02 | 500 | A | N | 1989-09-05 | 2025-09-22 |
| 1008 | 20257 | Torres, Rex &amp; Peggy | 8251 E Highway 64 | Helena | 73741 | 580-555-6153 | MKT |   | 120 | A | N | 1989-09-20 | 2025-08-09 |
| 1009 | 20288 | Ewbank Cattle Co | 70320 N 1570 Rd | Enid | 73701 | 580-555-3116 | MKT |   | 100 | A | N | 1989-10-04 | 2025-08-28 |
| 1010 | 20306 | Sacket, Shelly &amp; Tammy | 656 E Oak Ave | Alva | 73717 | 580-555-6646 | PB | A03 | 250 | A | N | 1989-10-18 | 2025-03-17 |
| 1011 | 20322 | Hiebert, Brandi | Rt 4 Box 263 | Covington | 73730 | 580-555-2312 | MKT |   | 100 | A | N | 1989-11-01 | 2025-04-21 |
| 1012 | 20356 | Lopez, Darla &amp; Tammy | 460 S Oak Ave | Enid | 73703 | 580-555-2417 | CAP | E05 | 500 | A | N | 1989-11-15 | 2025-05-28 |
| 1013 | 20389 | Stinnett, Dwight | 5164 E Highway 412 | Enid | 73703 | 580-555-6142 | MKT | E03 | 250 | A | N | 1989-11-29 | 2025-02-28 |
| 1014 | 20397 | Lopez Poultry | 9129 E County Road 2765 | Ringwood | 73768 | 580-555-3167 | COM | F03 | 1000 | A | N | 1989-12-13 | 2025-03-21 |

… (1,224 more rows in the original file)

**Table: fact\_delivery** (7,963 rows)

| ticket\_no | customer\_key | delivery\_dt | plant\_cd | truck\_no | gallons | price\_per\_gal | cost\_per\_gal | revenue\_amt | margin\_amt | load\_dt |
|---|---|---|---|---|---|---|---|---|---|---|
| 418208 | 1240 | 2025-06-02 | ENID | 117 | 536.8 | 1.931 | 0.9067 | 1036.56 | 549.84 | 2025-06-02 |
| 418210 | 1092 | 2025-06-02 | ALVA | 141 | 294.5 | 1.755 | 0.9448 | 516.85 | 238.6 | 2025-06-02 |
| 418211 | 1625 | 2025-06-02 | ENID | 117 | 243 | 1.732 | 0.9219 | 420.88 | 196.85 | 2025-06-02 |
| 418212 | 1391 | 2025-06-02 | ENID | 112 | 68.2 | 1.877 | 0.9263 | 128.01 | 64.84 | 2025-06-02 |
| 418213 | 1093 | 2025-06-02 | ALVA | 142 | 617 | 1.754 | 0.9343 | 1082.22 | 505.75 | 2025-06-02 |
| 418214 | 1268 | 2025-06-02 | ENID | 112 | 145.2 | 1.933 | 0.9029 | 280.67 | 149.57 | 2025-06-09 |
| 418215 | 1963 | 2025-06-02 | ENID | 114 | 460.5 | 1.713 | 0.9263 | 788.84 | 362.28 | 2025-06-02 |
| 418216 | 1368 | 2025-06-02 | ENID | 112 | 233.9 | 1.968 | 0.94 | 460.32 | 240.45 | 2025-06-06 |
| 418218 | 1904 | 2025-06-02 | ALVA | 142 | 233.6 | 1.733 | 0.9236 | 404.83 | 189.08 | 2025-06-02 |
| 418219 | 1462 | 2025-06-02 | FAIR | 131 | 128.3 | 1.751 | 0.929 | 224.65 | 105.46 | 2025-06-02 |
| 418220 | 1979 | 2025-06-03 | FAIR | 133 | 271 | 1.149 | 0.9415 | 311.38 | 56.23 | 2025-06-03 |
| 418221 | 1492 | 2025-06-03 | ALVA | 142 | 259.8 | 1.731 | 0.8977 | 449.71 | 216.49 | 2025-06-03 |
| 418223 | 2113 | 2025-06-03 | ENID | 112 | 170.2 | 1.928 | 0.8957 | 328.15 | 175.7 | 2025-06-03 |
| 418224 | 1688 | 2025-06-03 | ENID | 117 | 188.2 | 1.119 | 0.9283 | 210.6 | 35.89 | 2025-06-03 |
| 418226 | 1128 | 2025-06-03 | ENID | 117 | 57.9 | 1.769 | 0.9395 | 102.43 | 48.03 | 2025-06-03 |

… (7,948 more rows in the original file)

**Table: land\_customer** (6,231 rows)

| extract\_dt | customer\_no | customer\_name | address | city | zip | phone | price\_plan\_cd | route\_cd | tank\_gal | status\_cd | credit\_hold | open\_dt | last\_mod\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-08 | 20122 | Jantz Welding &amp; Repair | 9368 S County Road 876 | Alva | 73717 | 580-555-7934 | PB | A02 | 500 | A | N | 1989-06-12 | 2025-10-10 15:23:00 |
| 2026-06-08 | 20150 | Castillo, Justin &amp; Stan | 971 S Cherry Ave | Enid | 73701 | 580-555-8925 | CAP | E01 | 250 | A | N | 1989-06-27 | 2025-04-12 13:07:00 |
| 2026-06-08 | 20162 | Regier Farms | 2897 E Highway 64 | Dacoma | 73731 | 580-555-6034 | AG | A03 | 2000 | A | N | 1989-07-11 | 2025-05-01 11:40:00 |
| 2026-06-08 | 20166 | Tipton, Kayla &amp; Connie | 1843 W Broadway Dr | Enid | 73703 | 580-555-2708 | MKT | E01 | 500 | A | N | 1989-07-25 | 2026-05-05 08:15:00 |
| 2026-06-08 | 20179 | Meier, Norma &amp; Darrell | 2894 E Cedar St | Enid | 73701 | 580-555-3796 | CAP | E01 | 500 | A | N | 1989-08-08 | 2025-03-18 15:31:00 |
| 2026-06-08 | 20208 | Coffey, Larry | 6580 E County Road 1900 | Cleo Springs | 73729 | 580-555-3166 | PB | F01 | 120 | A | N | 1989-08-22 | 2025-10-25 08:29:00 |
| 2026-06-08 | 20235 | Lopez, Gary &amp; Donna | 1125 W Maple Ave | Waukomis | 73773 | 580-555-1143 | MKT | E02 | 500 | A | N | 1989-09-05 | 2025-09-22 09:26:00 |
| 2026-06-08 | 20257 | Torres, Rex &amp; Peggy | 8251 E Highway 64 | Helena | 73741 | 580-555-6153 | MKT |   | 120 | A | N | 1989-09-20 | 2025-08-09 08:15:00 |
| 2026-06-08 | 20288 | Ewbank Cattle Co | 70320 N 1570 Rd | Enid | 73701 | 580-555-3116 | MKT |   | 100 | A | N | 1989-10-04 | 2025-08-28 10:11:00 |
| 2026-06-08 | 20306 | Sacket, Shelly &amp; Tammy | 656 E Oak Ave | Alva | 73717 | 580-555-6646 | PB | A03 | 250 | A | N | 1989-10-18 | 2025-03-17 13:41:00 |
| 2026-06-08 | 20322 | Hiebert, Brandi | Rt 4 Box 263 | Covington | 73730 | 580-555-2312 | MKT |   | 100 | A | N | 1989-11-01 | 2025-04-21 12:06:00 |
| 2026-06-08 | 20356 | Lopez, Darla &amp; Tammy | 460 S Oak Ave | Enid | 73703 | 580-555-2417 | CAP | E05 | 250 | A | N | 1989-11-15 | 2026-06-08 15:56:19 |
| 2026-06-08 | 20389 | Stinnett, Dwight | 5164 E Highway 412 | Enid | 73703 | 580-555-6142 | MKT | E03 | 250 | A | N | 1989-11-29 | 2025-02-28 14:21:00 |
| 2026-06-08 | 20397 | Lopez Poultry | 9129 E County Road 2765 | Ringwood | 73768 | 580-555-3167 | COM | F03 | 1000 | A | N | 1989-12-13 | 2025-03-21 11:33:00 |
| 2026-06-08 | 20434 | Kruse, Clint &amp; Stan | Rt 4 Box 17 | Alva | 73717 | 580-555-5219 | MKT | A01 | 500 | A | N | 1989-12-28 | 2025-03-18 10:39:00 |

… (6,216 more rows in the original file)

**Table: land\_delivery** (184 rows)

| extract\_dt | ticket\_no | customer\_no | delivery\_dt | plant\_cd | truck\_no | gallons | price\_per\_gal | cost\_per\_gal |
|---|---|---|---|---|---|---|---|---|
| 2026-06-08 | 427753 | 24270 | 2026-06-06 | ENID | 117 | 599 | 1.531 | 0.9164 |
| 2026-06-08 | 427754 | 20897 | 2026-06-06 | FAIR | 133 | 293.9 | 1.748 | 0.9271 |
| 2026-06-08 | 427755 | 22724 | 2026-06-06 | ALVA | 141 | 763.2 | 1.537 | 0.9164 |
| 2026-06-08 | 427757 | 43733 | 2026-06-06 | ENID | 114 | 212.9 | 1.915 | 0.8982 |
| 2026-06-08 | 427758 | 32707 | 2026-06-08 | ENID | 117 | 95.4 | 1.954 | 0.9223 |
| 2026-06-08 | 427759 | 38319 | 2026-06-08 | FAIR | 131 | 111 | 1.811 | 0.94 |
| 2026-06-08 | 427760 | 33772 | 2026-06-08 | ENID | 121 | 78.2 | 1.929 | 0.8957 |
| 2026-06-08 | 427761 | 25551 | 2026-06-08 | ALVA | 141 | 157.7 | 1.756 | 0.9292 |
| 2026-06-08 | 427762 | 23973 | 2026-06-08 | ENID | 114 | 158.4 | 1.751 | 0.9381 |
| 2026-06-08 | 427763 | 25689 | 2026-06-08 | ENID | 117 | 220.8 | 1.951 | 0.9406 |
| 2026-06-08 | 427764 | 43770 | 2026-06-08 | ENID | 112 | 311.1 | 1.952 | 0.9393 |
| 2026-06-08 | 427765 | 22703 | 2026-06-08 | ALVA | 142 | 201.6 | 1.945 | 0.9291 |
| 2026-06-08 | 427766 | 30139 | 2026-06-08 | ENID | 114 | 125.5 | 1.729 | 0.9103 |
| 2026-06-08 | 427767 | 36564 | 2026-06-08 | ENID | 114 | 337.6 | 1.529 | 0.9117 |
| 2026-06-08 | 427768 | 21134 | 2026-06-08 | ENID | 112 | 159.2 | 1.858 | 0.9086 |

… (169 more rows in the original file)

**Table: load\_audit** (26 rows)

| run\_id | business\_dt | loader\_version | cust\_read | cust\_new | cust\_updated | tkt\_read | tkt\_loaded | tkt\_unknown |
|---|---|---|---|---|---|---|---|---|
| 1894 | 2026-05-01 | 2.5.3 | 1228 | 0 | 16 | 8 | 8 | 0 |
| 1895 | 2026-05-04 | 2.5.3 | 1229 | 1 | 6 | 21 | 21 | 0 |
| 1896 | 2026-05-05 | 2.5.3 | 1229 | 0 | 10 | 9 | 9 | 0 |
| 1897 | 2026-05-06 | 2.5.3 | 1229 | 0 | 13 | 14 | 14 | 0 |
| 1898 | 2026-05-07 | 2.5.3 | 1230 | 1 | 14 | 12 | 12 | 0 |
| 1899 | 2026-05-08 | 2.5.3 | 1230 | 0 | 15 | 12 | 12 | 0 |
| 1900 | 2026-05-11 | 2.5.3 | 1231 | 0 | 10 | 24 | 24 | 0 |
| 1901 | 2026-05-12 | 2.5.3 | 1231 | 0 | 14 | 11 | 11 | 0 |
| 1902 | 2026-05-13 | 2.5.3 | 1232 | 1 | 11 | 12 | 12 | 0 |
| 1903 | 2026-05-14 | 2.5.3 | 1232 | 0 | 11 | 7 | 7 | 0 |
| 1904 | 2026-05-15 | 2.5.3 | 1232 | 0 | 7 | 7 | 7 | 0 |
| 1905 | 2026-05-18 | 2.5.3 | 1233 | 0 | 6 | 16 | 16 | 0 |
| 1906 | 2026-05-19 | 2.5.3 | 1234 | 1 | 5 | 13 | 13 | 0 |
| 1907 | 2026-05-20 | 2.5.3 | 1234 | 0 | 7 | 9 | 9 | 0 |
| 1908 | 2026-05-21 | 2.5.3 | 1234 | 0 | 15 | 9 | 9 | 0 |

… (11 more rows in the original file)

## dwload\_2\_5\_3.py

[Open the file](inputs/dwload_2_5_3.py) · Python code, 7 KB

```
#!/usr/bin/env python3
"""
dwload - nightly customer and delivery load, Chisholm Plains Propane warehouse
Version 2.5.3   (in production since 2026-02-21)

usage:
    python dwload_2_5_3.py load   --db FILE --date YYYY-MM-DD
    python dwload_2_5_3.py status --db FILE

Change history
  2.4.0  2025-04-12  bsilva   credit_hold added to dim_customer
  2.5.0  2025-09-27  bsilva   landing tables replace flat files
  2.5.2  2025-12-06  bsilva   duplicate accounts in extract: latest last_mod_ts wins
  2.5.3  2026-02-21  bsilva   refuse dates earlier than last load (CR-0398)
"""
import argparse
import datetime as dt
import sqlite3
import sys

VERSION = "2.5.3"


class LoadError(Exception):
    pass


def connect(path):
    con = sqlite3.connect(f"file:{path}?mode=rw", uri=True)
    con.isolation_level = None          # we issue BEGIN / COMMIT ourselves
    return con


STAGE_CUSTOMER = """
CREATE TEMP TABLE stg_customer AS
SELECT customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt
FROM (
    SELECT TRIM(customer_no)                       AS customer_no,
           TRIM(customer_name)                     AS customer_name,
           NULLIF(TRIM(address), '')               AS address,
           NULLIF(TRIM(city), '')                  AS city,
           NULLIF(TRIM(zip), '')                   AS zip,
           NULLIF(TRIM(phone), '')                 AS phone,
           NULLIF(UPPER(TRIM(price_plan_cd)), '')  AS price_plan_cd,
           NULLIF(UPPER(TRIM(route_cd)), '')       AS route_cd,
           tank_gal,
           UPPER(TRIM(status_cd))                  AS status_cd,
           UPPER(TRIM(credit_hold))                AS credit_hold,
           open_dt,
           ROW_NUMBER() OVER (PARTITION BY TRIM(customer_no)
                              ORDER BY last_mod_ts DESC) AS rn
    FROM land_customer
    WHERE extract_dt = :d
) x
WHERE rn = 1
"""

UPDATE_CUSTOMER = """
UPDATE dim_customer
SET customer_name = s.customer_name,
    address       = s.address,
    city          = s.city,
    zip           = s.zip,
    phone         = s.phone,
    price_plan_cd = s.price_plan_cd,
    route_cd      = s.route_cd,
    tank_gal      = s.tank_gal,
    status_cd     = s.status_cd,
    credit_hold   = s.credit_hold,
    updated_dt    = :d
FROM stg_customer s
WHERE dim_customer.customer_no = s.customer_no
  AND (   dim_customer.customer_name <> s.customer_name
       OR COALESCE(dim_customer.address, '')       <> COALESCE(s.address, '')
       OR COALESCE(dim_customer.city, '')          <> COALESCE(s.city, '')
       OR COALESCE(dim_customer.zip, '')           <> COALESCE(s.zip, '')
       OR COALESCE(dim_customer.phone, '')         <> COALESCE(s.phone, '')
       OR COALESCE(dim_customer.price_plan_cd, '') <> COALESCE(s.price_plan_cd, '')
       OR COALESCE(dim_customer.route_cd, '')      <> COALESCE(s.route_cd, '')
       OR COALESCE(dim_customer.tank_gal, 0)       <> COALESCE(s.tank_gal, 0)
       OR dim_customer.status_cd   <> s.status_cd
       OR dim_customer.credit_hold <> s.credit_hold)
"""

INSERT_NEW_CUSTOMER = """
INSERT INTO dim_customer
      (customer_key, customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt, updated_dt)
SELECT (SELECT MAX(customer_key) FROM dim_customer)
           + ROW_NUMBER() OVER (ORDER BY s.customer_no),
       s.customer_no, s.customer_name, s.address, s.city, s.zip, s.phone,
       s.price_plan_cd, s.route_cd, s.tank_gal, s.status_cd, s.credit_hold, s.open_dt, :d
FROM stg_customer s
WHERE NOT EXISTS (SELECT 1 FROM dim_customer d WHERE d.customer_no = s.customer_no)
"""

INSERT_DELIVERY = """
INSERT INTO fact_delivery
      (ticket_no, customer_key, delivery_dt, plant_cd, truck_no, gallons,
       price_per_gal, cost_per_gal, revenue_amt, margin_amt, load_dt)
SELECT t.ticket_no,
       COALESCE(d.customer_key, -1),
       t.delivery_dt, t.plant_cd, t.truck_no, t.gallons,
       t.price_per_gal, t.cost_per_gal,
       ROUND(t.gallons * t.price_per_gal, 2),
       ROUND(t.gallons * (t.price_per_gal - t.cost_per_gal), 2),
       :d
FROM land_delivery t
LEFT JOIN dim_customer d
       ON d.customer_no = TRIM(t.customer_no)
WHERE t.extract_dt = :d
  AND NOT EXISTS (SELECT 1 FROM fact_delivery f WHERE f.ticket_no = t.ticket_no)
"""


def scalar(cur, sql, args=()):
    return cur.execute(sql, args).fetchone()[0]


def check_date(cur, d):
    try:
        dt.date.fromisoformat(d)
    except ValueError:
        raise LoadError(f"bad date {d!r}, expected YYYY-MM-DD")
    last = scalar(cur, "SELECT MAX(business_dt) FROM load_audit")
    if last and d < last:
        raise LoadError(f"{d} is earlier than last loaded date {last}")
    if scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,)) == 0:
        raise LoadError(f"no customer extract landed for {d}")


def load(con, d):
    cur = con.cursor()
    check_date(cur, d)
    p = {"d": d}
    cur.execute("BEGIN")
    try:
        cur.execute("DROP TABLE IF EXISTS temp.stg_customer")
        cur.execute(STAGE_CUSTOMER, p)
        cust_read = scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,))
        cust_updated = cur.execute(UPDATE_CUSTOMER, p).rowcount
        cust_new = cur.execute(INSERT_NEW_CUSTOMER, p).rowcount

        tkt_read = scalar(cur, "SELECT COUNT(*) FROM land_delivery WHERE extract_dt = ?", (d,))
        before = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1")
        tkt_loaded = cur.execute(INSERT_DELIVERY, p).rowcount
        tkt_unknown = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1") - before

        cur.execute("""INSERT INTO load_audit
            (business_dt, loader_version, cust_read, cust_new, cust_updated,
             tkt_read, tkt_loaded, tkt_unknown)
            VALUES (?,?,?,?,?,?,?,?)""",
            (d, VERSION, cust_read, cust_new, cust_updated, tkt_read, tkt_loaded, tkt_unknown))
        cur.execute("COMMIT")
    except Exception:
        cur.execute("ROLLBACK")
        raise
    print(f"dwload {VERSION}  {d}  customers read {cust_read}, new {cust_new}, updated {cust_updated}; "
          f"tickets read {tkt_read}, loaded {tkt_loaded}, unknown {tkt_unknown}")


def status(con):
    cur = con.cursor()
    print("last load     ", scalar(cur, "SELECT MAX(business_dt) FROM load_audit"))
    print("dim_customer  ", scalar(cur, "SELECT COUNT(*) FROM dim_customer"))
    print("fact_delivery ", scalar(cur, "SELECT COUNT(*) FROM fact_delivery"))


def main():
    ap = argparse.ArgumentParser(prog="dwload")
    ap.add_argument("command", choices=["load", "status"])
    ap.add_argument("--db", required=True)
    ap.add_argument("--date")
    a = ap.parse_args()
    con = connect(a.db)
    try:
        if a.command == "status":
            status(con)
        else:
            if not a.date:
                raise LoadError("--date is required for load")
            load(con, a.date)
    except LoadError as e:
        print(f"dwload: {e}", file=sys.stderr)
        return 2
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## dwload\_2\_6\_0\_rc1.py

[Open the file](inputs/dwload_2_6_0_rc1.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""
dwload - nightly customer and delivery load, Chisholm Plains Propane warehouse
Version 2.6.0-rc1   (CR-0417, customer price plan and route history)

usage:
    python dwload_2_6_0_rc1.py upgrade --db FILE
    python dwload_2_6_0_rc1.py load    --db FILE --date YYYY-MM-DD
    python dwload_2_6_0_rc1.py status  --db FILE

Change history
  2.4.0  2025-04-12  bsilva   credit_hold added to dim_customer
  2.5.0  2025-09-27  bsilva   landing tables replace flat files
  2.5.2  2025-12-06  bsilva   duplicate accounts in extract: latest last_mod_ts wins
  2.5.3  2026-02-21  bsilva   refuse dates earlier than last load (CR-0398)
  2.6.0  2026-06-12  bsilva   dim_customer keeps price plan / route history (CR-0417)
"""
import argparse
import datetime as dt
import sqlite3
import sys

VERSION = "2.6.0-rc1"
LOW_DATE = "1900-01-01"
HIGH_DATE = "9999-12-31"


class LoadError(Exception):
    pass


def connect(path):
    con = sqlite3.connect(f"file:{path}?mode=rw", uri=True)
    con.isolation_level = None          # we issue BEGIN / COMMIT ourselves
    return con


STAGE_CUSTOMER = """
CREATE TEMP TABLE stg_customer AS
SELECT customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt
FROM (
    SELECT TRIM(customer_no)                       AS customer_no,
           TRIM(customer_name)                     AS customer_name,
           NULLIF(TRIM(address), '')               AS address,
           NULLIF(TRIM(city), '')                  AS city,
           NULLIF(TRIM(zip), '')                   AS zip,
           NULLIF(TRIM(phone), '')                 AS phone,
           NULLIF(UPPER(TRIM(price_plan_cd)), '')  AS price_plan_cd,
           NULLIF(UPPER(TRIM(route_cd)), '')       AS route_cd,
           tank_gal,
           UPPER(TRIM(status_cd))                  AS status_cd,
           UPPER(TRIM(credit_hold))                AS credit_hold,
           open_dt,
           ROW_NUMBER() OVER (PARTITION BY TRIM(customer_no)
                              ORDER BY last_mod_ts DESC) AS rn
    FROM land_customer
    WHERE extract_dt = :d
) x
WHERE rn = 1
"""

UPGRADE = [
    "ALTER TABLE dim_customer ADD COLUMN eff_from TEXT",
    "ALTER TABLE dim_customer ADD COLUMN eff_to TEXT",
    "ALTER TABLE dim_customer ADD COLUMN current_flag TEXT",
    f"UPDATE dim_customer SET eff_from = '{LOW_DATE}', eff_to = '{HIGH_DATE}', current_flag = 'Y'",
    "DROP INDEX ux_dim_customer_no",
    "CREATE UNIQUE INDEX ux_dim_customer_no_eff ON dim_customer (customer_no, eff_from)",
    "ALTER TABLE load_audit ADD COLUMN cust_new_version INTEGER",
    "DROP VIEW v_customer_lookup",
    """CREATE VIEW v_customer_lookup AS
SELECT customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd
FROM dim_customer
WHERE customer_key > 0
  AND current_flag = 'Y'""",
    "DROP VIEW v_credit_hold",
    """CREATE VIEW v_credit_hold AS
SELECT customer_no, customer_name, city, phone, route_cd
FROM dim_customer
WHERE customer_key > 0
  AND credit_hold = 'Y'
  AND status_cd = 'A'
  AND current_flag = 'Y'""",
]

INSERT_NEW_CUSTOMER = """
INSERT INTO dim_customer
      (customer_key, customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt, updated_dt,
       eff_from, eff_to, current_flag)
SELECT (SELECT MAX(customer_key) FROM dim_customer)
           + ROW_NUMBER() OVER (ORDER BY s.customer_no),
       s.customer_no, s.customer_name, s.address, s.city, s.zip, s.phone,
       s.price_plan_cd, s.route_cd, s.tank_gal, s.status_cd, s.credit_hold, s.open_dt, :d,
       :low, :high, 'Y'
FROM stg_customer s
WHERE NOT EXISTS (SELECT 1 FROM dim_customer d WHERE d.customer_no = s.customer_no)
"""

# accounts whose price plan or route moved since the current version was opened
STAGE_CHANGED = """
CREATE TEMP TABLE stg_changed AS
SELECT s.*
FROM stg_customer s
JOIN dim_customer d
  ON d.customer_no = s.customer_no
 AND d.current_flag = 'Y'
WHERE d.price_plan_cd <> s.price_plan_cd
   OR d.route_cd      <> s.route_cd
"""

CLOSE_VERSION = """
UPDATE dim_customer
SET eff_to       = :prev,
    current_flag = 'N',
    updated_dt   = :d
WHERE current_flag = 'Y'
  AND customer_no IN (SELECT customer_no FROM stg_changed)
"""

OPEN_VERSION = """
INSERT INTO dim_customer
      (customer_key, customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt, updated_dt,
       eff_from, eff_to, current_flag)
SELECT (SELECT MAX(customer_key) FROM dim_customer)
           + ROW_NUMBER() OVER (ORDER BY s.customer_no),
       s.customer_no, s.customer_name, s.address, s.city, s.zip, s.phone,
       s.price_plan_cd, s.route_cd, s.tank_gal, s.status_cd, s.credit_hold, s.open_dt, :d,
       :d, :high, 'Y'
FROM stg_changed s
"""

# everything that is overwritten rather than versioned
UPDATE_CUSTOMER = """
UPDATE dim_customer
SET customer_name = s.customer_name,
    address       = s.address,
    city          = s.city,
    zip           = s.zip,
    phone         = s.phone,
    tank_gal      = s.tank_gal,
    status_cd     = s.status_cd,
    credit_hold   = s.credit_hold,
    updated_dt    = :d
FROM stg_customer s
WHERE dim_customer.customer_no = s.customer_no
  AND dim_customer.current_flag = 'Y'
"""

INSERT_DELIVERY = """
INSERT INTO fact_delivery
      (ticket_no, customer_key, delivery_dt, plant_cd, truck_no, gallons,
       price_per_gal, cost_per_gal, revenue_amt, margin_amt, load_dt)
SELECT t.ticket_no,
       COALESCE(d.customer_key, -1),
       t.delivery_dt, t.plant_cd, t.truck_no, t.gallons,
       t.price_per_gal, t.cost_per_gal,
       ROUND(t.gallons * t.price_per_gal, 2),
       ROUND(t.gallons * (t.price_per_gal - t.cost_per_gal), 2),
       :d
FROM land_delivery t
LEFT JOIN dim_customer d
       ON d.customer_no = TRIM(t.customer_no)
      AND t.delivery_dt >= d.eff_from
      AND t.delivery_dt <  d.eff_to
WHERE t.extract_dt = :d
  AND NOT EXISTS (SELECT 1 FROM fact_delivery f WHERE f.ticket_no = t.ticket_no)
"""


def scalar(cur, sql, args=()):
    return cur.execute(sql, args).fetchone()[0]


def check_date(cur, d):
    try:
        dt.date.fromisoformat(d)
    except ValueError:
        raise LoadError(f"bad date {d!r}, expected YYYY-MM-DD")
    last = scalar(cur, "SELECT MAX(business_dt) FROM load_audit")
    if last and d < last:
        raise LoadError(f"{d} is earlier than last loaded date {last}")
    if scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,)) == 0:
        raise LoadError(f"no customer extract landed for {d}")


def is_upgraded(cur):
    return any(r[1] == "current_flag" for r in cur.execute("PRAGMA table_info(dim_customer)"))


def upgrade(con):
    cur = con.cursor()
    if is_upgraded(cur):
        raise LoadError("warehouse is already at 2.6, nothing to do")
    cur.execute("BEGIN")
    try:
        for stmt in UPGRADE:
            cur.execute(stmt)
        cur.execute("COMMIT")
    except Exception:
        cur.execute("ROLLBACK")
        raise
    print(f"dwload {VERSION}  upgrade complete, "
          f"{scalar(cur, 'SELECT COUNT(*) FROM dim_customer')} customer rows converted")


def load(con, d):
    cur = con.cursor()
    if not is_upgraded(cur):
        raise LoadError("warehouse has not been upgraded, run 'upgrade' first")
    check_date(cur, d)
    prev = (dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()
    p = {"d": d, "prev": prev, "low": LOW_DATE, "high": HIGH_DATE}
    cur.execute("BEGIN")
    try:
        cur.execute("DROP TABLE IF EXISTS temp.stg_customer")
        cur.execute("DROP TABLE IF EXISTS temp.stg_changed")
        cur.execute(STAGE_CUSTOMER, p)
        cust_read = scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,))
        cust_new = cur.execute(INSERT_NEW_CUSTOMER, p).rowcount
        cur.execute(STAGE_CHANGED)
        cur.execute(CLOSE_VERSION, p)
        cust_new_version = cur.execute(OPEN_VERSION, p).rowcount
        cust_updated = cur.execute(UPDATE_CUSTOMER, p).rowcount

        tkt_read = scalar(cur, "SELECT COUNT(*) FROM land_delivery WHERE extract_dt = ?", (d,))
        before = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1")
        tkt_loaded = cur.execute(INSERT_DELIVERY, p).rowcount
        tkt_unknown = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1") - before

        cur.execute("""INSERT INTO load_audit
            (business_dt, loader_version, cust_read, cust_new, cust_new_version,
             cust_updated, tkt_read, tkt_loaded, tkt_unknown)
            VALUES (?,?,?,?,?,?,?,?,?)""",
            (d, VERSION, cust_read, cust_new, cust_new_version, cust_updated, tkt_read, tkt_loaded, tkt_unknown))
        cur.execute("COMMIT")
    except Exception:
        cur.execute("ROLLBACK")
        raise
    print(f"dwload {VERSION}  {d}  customers read {cust_read}, new {cust_new}, "
          f"new versions {cust_new_version}, updated {cust_updated}; tickets read {tkt_read}, loaded {tkt_loaded}, unknown {tkt_unknown}")


def status(con):
    cur = con.cursor()
    print("last load     ", scalar(cur, "SELECT MAX(business_dt) FROM load_audit"))
    print("dim_customer  ", scalar(cur, "SELECT COUNT(*) FROM dim_customer"))
    print("fact_delivery ", scalar(cur, "SELECT COUNT(*) FROM fact_delivery"))


def main():
    ap = argparse.ArgumentParser(prog="dwload")
    ap.add_argument("command", choices=["upgrade", "load", "status"])
    ap.add_argument("--db", required=True)
    ap.add_argument("--date")
    a = ap.parse_args()
    con = connect(a.db)
    try:
        if a.command == "status":
            status(con)
        elif a.command == "upgrade":
            upgrade(con)
        else:
            if not a.date:
                raise LoadError("--date is required for load")
            load(con, a.date)
    except LoadError as e:
        print(f"dwload: {e}", file=sys.stderr)
        return 2
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## release\_notes\_2.6.0-rc1.txt

[Open the file](inputs/release_notes_2.6.0-rc1.txt) · text, 2 KB

```
dwload 2.6.0-rc1                                   Brian Silva, 15 June 2026
CR-0417  Customer price plan and route history
============================================================================

WHAT IS IN THE PACKAGE
  dwload_2_6_0_rc1.py   release candidate
  dwload_2_5_3.py       current production version, for comparison
  dw_qa.db              QA copy of the warehouse, SQLite

WHAT CHANGED
  - New command "upgrade". Run once, before the first 2.6 load. Adds eff_from,
    eff_to and current_flag to dim_customer, replaces the unique index, adds
    cust_new_version to load_audit.
  - "load" closes and opens customer versions when price plan or route changes.
  - Delivery tickets pick the customer version by delivery date.
  - Views rebuilt for current rows only: v_customer_lookup, v_credit_hold.
  - Run line and load_audit now show new versions.

RUNNING IT  (Python 3.9 or later, nothing to install)
  python dwload_2_6_0_rc1.py upgrade --db FILE
  python dwload_2_6_0_rc1.py load    --db FILE --date YYYY-MM-DD
  python dwload_2_6_0_rc1.py status  --db FILE

  2.5.3 has the same load and status commands and needs no upgrade.
  Exit code 0 = done. Exit code 2 = refused, message on screen, nothing changed.
  Both versions write to the file you give them, so work on copies of dw_qa.db.

THE QA DATABASE
  Enid, Fairview and Alva plants only. Warehouse tables are as they stood
  after the 2.5.3 load of Friday 5 June 2026. The landing tables hold the real
  extracts for the five nights of 8 to 12 June, not yet loaded. Names,
  addresses and phone numbers are scrambled.

  land_customer    full customer extract, one set per extract_dt
  land_delivery    delivery tickets keyed that day, one set per extract_dt
  dim_customer     customers (key -1 = unknown account)
  fact_delivery    one row per delivery ticket
  load_audit       one row per run
  dim_price_plan, dim_plant
  v_customer_lookup, v_credit_hold, v_route_accounts, v_sales_month_plan
                   the four views the reports read

  To set up a case the week does not have, insert your own rows in
  land_customer / land_delivery under a later extract_dt and load that date.
  An extract with only a few customers in it is fine, the loader leaves
  everyone else alone.

NOT IN THIS BUILD
  Production runs the same SQL on PostgreSQL through our own driver module.
  Jerry checks that on the staging server on install night. Nothing to do here.

WHAT I HAVE RUN
  Upgrade and all five nights, start to finish, no errors.
```
