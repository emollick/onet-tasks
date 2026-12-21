# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MarketHand\_renewal\_notice.pdf

[Open the file](inputs/MarketHand_renewal_notice.pdf) · PDF, 3 KB

```
Plains Barn Systems, Inc.
Makers of MarketHand
2200 E Kellogg Dr, Wichita, KS
May 11, 2026
Nicole Bishop
Osage Fork Livestock Auction, Inc.
Marshfield, MO
Renewal notice, license 0417-OFLA, MarketHand 4.6
Dear Nicole,
Your MarketHand license and support end on June 30, 2026. After that date the program opens for
lookup only. It will not take a new sale or print a check.
You can renew for either of these terms. We do not sell shorter ones.
Choice
Runs
Price
Three months
July 1 to September 30, 2026
$2,850.00
One year
July 1, 2026 to June 30, 2027
$9,400.00
We need a signed order and payment in our office by Friday, June 12, 2026 to cut the new key in
time. A license that has lapsed can be put back for the price above plus $1,500.00, and takes 15
business days.
Reminder: commission, yardage and other rates are set by our office from your schedule of
charges. Send us a copy whenever it changes and allow two business days. There is no fee. The last
schedule we have from you is dated January 1, 2024.
Thank you for 22 years with us.
Customer accounts
Plains Barn Systems, Inc.
```

## SOW\_KPS-2025-11\_Osage\_Fork.docx

[Open the file](inputs/SOW_KPS-2025-11_Osage_Fork.docx) · Word document, 39 KB

#### Statement of Work KPS-2025-11

Ringside sale management system  
Kickapoo Prairie Software LLC, 1430 N Boonville Ave, Springfield, MO ("KPS")  
Osage Fork Livestock Auction, Inc., Marshfield, MO (the "Market")  
October 6, 2025

##### 1. What this is

KPS will install its Ringside sale management system at the Market to replace MarketHand, set it up to the Market's rules, move the Market's records over, and train its people. The scope is in Exhibit A.

##### 2. Words used here

"Tariff" means the Market's posted schedule of charges in effect on the date of the sale.

"Regular Sale" means the Wednesday sale as shown on the Market's calendar, other than a special.

"First Live Sale" means the first sale settled from Ringside with MarketHand not in use.

"Release Candidate" means the build KPS offers for acceptance. A change to any code that figures, prints or posts money makes a new Release Candidate.

##### 3. Schedule

The First Live Sale Date is June 17, 2026. The First Live Sale must be a Regular Sale.

##### 4. Fees

Fixed fee of \$64,000, billed by milestone under Exhibit C. Invoices are due in 15 days.

##### 5. People

Nicole Bishop is the Client Representative. Josiah Stevens is the KPS project lead. Either side may change its person in writing.

##### 6. Changes

A change to scope, fee or the First Live Sale Date is made by a numbered change order signed by both sides. KPS may not charge for changed work without one. Bruce Rivera signs for the Market.

##### 7. Delay

7.1 If the Market is late with something Exhibit A puts on it, or asks for a change, and that holds up work needed for acceptance, the First Live Sale Date moves by the time actually lost. KPS must give written notice within 10 business days of the start of the delay, or the date does not move.

7.2 If the First Live Sale is later than the First Live Sale Date for any other reason, KPS will credit the Market \$600 for each Regular Sale held on or after that date and before the First Live Sale, up to \$6,000, and will pay the Market's actual cost of keeping MarketHand in service for that time.

##### 8. Acceptance

Ringside is accepted when the Client Representative, or someone Bruce Rivera names in writing, signs that every item in Exhibit B is met. Signing must be at least 3 business days before the First Live Sale.

##### 9. Reports

KPS will give the Market a written report each month. It will show where each Exhibit B item stands, any change in fees, and anything likely to move the First Live Sale Date, as soon as KPS knows of it.

##### 10. General

Each side keeps the other's records confidential. Missouri law applies. This document and its exhibits are the whole agreement.

Signed for KPS: Wanda Larson, 10/6/2025  
Signed for the Market: Bruce Rivera, 10/6/2025

#### Exhibit A. Scope

- Check-in: consignors, lots, back pens, vet work, EID tag files from the reader.

- Ring: entry at the ring by two clerks, weights from the scale indicator, passed out lots.

- Settlement: consignor settlements and checks, liens and two-party checks, voids and reissues, posting to the custodial account ledger.

- Buyers: invoices, receipts, credit limits, load-out lists.

- Day-end: sale recap, deposit report, bank export, checkoff report.

- Records: consignors, buyers, open balances, liens, and sale history from 2019 moved from MarketHand.

- Training for six office staff.

Charges will be set up from the Tariff. As of this date that is the schedule of January 1, 2024: commission 3% of a consignor's gross for the sale up to \$30,000 and 2.25% over that, \$20.00 minimum; yardage \$3.50 per head, a pair being two head, and \$1.75 for calves under 200 pounds; feed \$2.00 per head per night; insurance \$0.15 per \$100 of gross; beef checkoff \$1.00 per head; passed out cattle \$8.00 per head.

The Market will provide: a wired network at the barn with drops at the ring and back pens by April 15, 2026; a server; five stations; its staff for training; its calendar; and any new Tariff at least 10 days before it takes effect.

#### Exhibit B. Acceptance

| **Item**          | **What must be shown**                                                                                                                                                                                                                                                                                                                                             |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| B1 Test cases     | All 64 agreed test cases pass on the Release Candidate.                                                                                                                                                                                                                                                                                                            |
| B2 Parallel sales | Two Regular Sales in a row are run in both systems on the Release Candidate, and every Ringside settlement is right to the cent under the Tariff. A difference from MarketHand does not count against Ringside if MarketHand is shown to be wrong. A keying mistake, once corrected and re-run, does not count either. A week with no sale does not break the row. |
| B3 Defects        | No open Severity 1 or Severity 2 defect (Exhibit D).                                                                                                                                                                                                                                                                                                               |
| B4 Records        | Consignors, buyers, liens and open balances moved by the Release Candidate tie to MarketHand.                                                                                                                                                                                                                                                                      |
| B5 Speed          | With all five stations working at the barn, at least 95 of every 100 ticket saves finish in 1.5 seconds or less.                                                                                                                                                                                                                                                   |
| B6 Restore        | A nightly backup is restored on the barn server, and a sale opened from it, within 4 hours. Done no more than 30 days before the First Live Sale.                                                                                                                                                                                                                  |
| B7 Training       | All six office staff signed off.                                                                                                                                                                                                                                                                                                                                   |

#### Exhibit C. Milestones

| **Milestone** | **Due on**                                               | **Fee**  |
|---------------|----------------------------------------------------------|----------|
| 1             | Signing                                                  | \$12,800 |
| 2             | Setup and design approved                                | \$12,800 |
| 3             | Beta running at the Market                               | \$16,000 |
| 4             | Acceptance signed under section 8 (planned May 31, 2026) | \$12,800 |
| 5             | 30 days after First Live Sale                            | \$9,600  |
|               | Total                                                    | \$64,000 |

#### Exhibit D. Severity

| **Severity** | **Meaning**                                                                                                                                                                     |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1            | Any defect that puts a wrong amount or a wrong name on a settlement, invoice or check, or a wrong entry in the custodial account ledger. The size of the error does not matter. |
| 2            | Staff cannot finish a sale day task in Exhibit A and there is no way around it.                                                                                                 |
| 3            | Anything else.                                                                                                                                                                  |

## acceptance\_testing.xlsx

[Open the file](inputs/acceptance_testing.xlsx) · Excel workbook, 27 KB

**Sheet: Summary**

| Ringside acceptance testing - Osage Fork |   |   |
|---|---|---|
| Updated 5/27/2026 LK |   |   |
| Area | Cases | Passed |
| Check-in | 9 | 8 |
| Ring | 11 | 11 |
| Settlement | 14 | 12 |
| Buyer | 10 | 10 |
| Day-end | 8 | 7 |
| Office | 7 | 7 |
| System | 5 | 3 |
| Total | 64 | 58 |
| 58 of 64 passed, 91% |   |   |
| Not run yet: AT-61, AT-63 |   |   |

**Sheet: Cases**

| Case | Area | What is tested |
|---|---|---|
| AT-01 | Check-in | Check in one consignor, one lot |
| AT-02 | Check-in | Check in mixed lot with pairs |
| AT-03 | Check-in | Second check-in for same consignor |
| AT-04 | Check-in | Consignor with lien on file |
| AT-05 | Check-in | Non-producer form on file |
| AT-06 | Check-in | Print check-in slip |
| AT-07 | Check-in | Hold a lot in the back pens |
| AT-08 | Check-in | Vet work requested at check-in |
| AT-09 | Check-in | Load EID tag file from reader |
| AT-10 | Ring | Sell by weight |
| AT-11 | Ring | Sell by head |
| AT-12 | Ring | Sell pair |
| AT-13 | Ring | Pass out |
| AT-14 | Ring | Split a draft |
| AT-15 | Ring | Undo last ticket |
| AT-16 | Ring | Change buyer before next lot |
| AT-17 | Ring | Weight from scale indicator |
| AT-18 | Ring | Manual weight with reason |
| AT-19 | Ring | Network drop and recover |
| AT-20 | Ring | Two clerks on one ticket |
| AT-21 | Settlement | One lot, commission minimum |
| AT-22 | Settlement | Commission on gross over the break |
| AT-23 | Settlement | Yardage, calves under 200 lb |
| AT-24 | Settlement | Feed by night |
| AT-25 | Settlement | Insurance line |
| AT-26 | Settlement | Checkoff with non-producer form |
| AT-27 | Settlement | Vet charge carried |
| AT-28 | Settlement | Passed out lot |
| AT-29 | Settlement | Hold proceeds |
| AT-30 | Settlement | Two-party check, one lien |
| AT-31 | Settlement | Two-party check, two liens |
| AT-32 | Settlement | Void and reissue a check |
| AT-33 | Settlement | Split proceeds |
| AT-34 | Settlement | Reprint settlement |
| AT-35 | Buyer | Invoice one buyer |
| AT-36 | Buyer | Agent buying for three accounts |
| AT-37 | Buyer | Move lot between buyers |
| AT-38 | Buyer | Cash receipt |
| AT-39 | Buyer | Apply receipt to oldest |
| AT-40 | Buyer | Credit limit warning |
| AT-41 | Buyer | Void and reissue invoice |
| AT-42 | Buyer | Finance charge |
| AT-43 | Buyer | Load-out list |
| AT-44 | Buyer | Tax exempt buyer |
| AT-45 | Day-end | Close sale |
| AT-46 | Day-end | Sale recap |
| AT-47 | Day-end | Deposit report with prior unpaid invoice |
| AT-48 | Day-end | Ledger tie-out |
| AT-49 | Day-end | Bank export |
| AT-50 | Day-end | Positive pay file |
| AT-51 | Day-end | Checkoff report |
| AT-52 | Day-end | Market report |
| AT-53 | Office | Add a user |
| AT-54 | Office | Change a rate with effective date |
| AT-55 | Office | Audit log |
| AT-56 | Office | Merge consignors |
| AT-57 | Office | Month-end commission |
| AT-58 | Office | 1099 export |
| AT-59 | Office | Email a settlement |

… (5 more rows in the original file)

**Sheet: Runs**

| Date | Case | Build | Tester | Result | Issue |
|---|---|---|---|---|---|
| 2026-03-24 | AT-19 | 0.8.6 | Liam Knight | Fail |   |
| 2026-03-24 | AT-24 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-24 | AT-30 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-24 | AT-60 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-24 | AT-64 | 0.8.6 | Josiah Stevens | Pass |   |
| 2026-03-25 | AT-03 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-25 | AT-04 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-25 | AT-07 | 0.8.6 | Josiah Stevens | Pass |   |
| 2026-03-25 | AT-14 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-25 | AT-22 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-23 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-37 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-25 | AT-39 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-40 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-43 | 0.8.6 | Josiah Stevens | Pass |   |
| 2026-03-25 | AT-45 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-54 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-03-25 | AT-56 | 0.8.6 | Liam Knight | Pass |   |
| 2026-03-25 | AT-59 | 0.8.6 | Josiah Stevens | Fail |   |
| 2026-04-21 | AT-02 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-07 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-10 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-21 | AT-11 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-21 | AT-17 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-18 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-21 | AT-20 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-21 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-42 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-48 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-55 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-21 | AT-58 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-21 | AT-59 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-01 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-04 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-05 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-08 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-12 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-14 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-15 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-19 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-25 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-29 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-30 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-33 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-38 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-40 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-45 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-49 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-50 | 0.9.1 | Liam Knight | Pass |   |
| 2026-04-22 | AT-54 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-56 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-22 | AT-57 | 0.9.1 | Liam Knight | Fail |   |
| 2026-04-28 | AT-06 | 0.9.2 | Liam Knight | Fail |   |
| 2026-04-28 | AT-09 | 0.9.2 | Liam Knight | Pass |   |
| 2026-04-28 | AT-11 | 0.9.2 | Liam Knight | Fail |   |
| 2026-04-28 | AT-12 | 0.9.2 | Liam Knight | Pass |   |
| 2026-04-28 | AT-15 | 0.9.2 | Liam Knight | Pass |   |
| 2026-04-28 | AT-22 | 0.9.2 | Liam Knight | Pass |   |
| 2026-04-28 | AT-27 | 0.9.2 | Liam Knight | Fail |   |

… (84 more rows in the original file)

**Sheet: Parallel sales**

| Sale date | Build | Settlements | Did not match | Note |
|---|---|---|---|---|
| 2026-04-22 | 0.9.1 | 139 | 41 | first one. Most are checkoff on pairs and pennies |
| 2026-04-29 | 0.9.2 | 144 | 14 | 11 pennies, 3 keying |
| 2026-05-06 | 0.9.3 | 147 | 38 | new tariff week |
| 2026-05-13 | 0.9.4 | 150 | 33 | pennies down. Big consignors, see RS-191 |
| 2026-05-20 | 0.9.4 | 149 | 31 | same |
| 2026-05-27 | 0.9.5 | 152 | 28 | compared 5/28 a.m. |

**Sheet: Speed barn 5-20**

| Clock | Station | Save no. | Seconds | Build 0.9.4, after the sale, 5 stations, barn network |   |
|---|---|---|---|---|---|
| 16:10:20 | Station 4 | 1 | 0.37 | Average | 0.67 |
| 16:10:25 | Station 2 | 2 | 0.54 | Limit 1.5 s |   |
| 16:10:47 | Station 2 | 3 | 0.68 |   |   |
| 16:10:53 | Station 3 | 4 | 0.49 |   |   |
| 16:11:10 | Station 5 | 5 | 0.55 |   |   |
| 16:11:22 | Station 5 | 6 | 0.45 |   |   |
| 16:11:44 | Station 2 | 7 | 0.28 |   |   |
| 16:12:05 | Station 5 | 8 | 0.61 |   |   |
| 16:12:25 | Station 1 | 9 | 0.46 |   |   |
| 16:12:36 | Station 3 | 10 | 0.42 |   |   |
| 16:12:44 | Station 5 | 11 | 0.39 |   |   |
| 16:13:05 | Station 1 | 12 | 0.37 |   |   |
| 16:13:26 | Station 1 | 13 | 0.58 |   |   |
| 16:13:39 | Station 1 | 14 | 0.35 |   |   |
| 16:14:00 | Station 4 | 15 | 0.46 |   |   |
| 16:14:20 | Station 2 | 16 | 0.45 |   |   |
| 16:14:25 | Station 5 | 17 | 0.56 |   |   |
| 16:14:31 | Station 5 | 18 | 0.41 |   |   |
| 16:14:52 | Station 1 | 19 | 0.82 |   |   |
| 16:15:04 | Station 3 | 20 | 0.62 |   |   |
| 16:15:17 | Station 4 | 21 | 0.55 |   |   |
| 16:15:31 | Station 5 | 22 | 0.5 |   |   |
| 16:15:50 | Station 3 | 23 | 0.54 |   |   |
| 16:15:55 | Station 3 | 24 | 0.63 |   |   |
| 16:16:13 | Station 1 | 25 | 0.38 |   |   |
| 16:16:35 | Station 3 | 26 | 0.53 |   |   |
| 16:16:41 | Station 2 | 27 | 0.43 |   |   |
| 16:17:03 | Station 5 | 28 | 0.42 |   |   |
| 16:17:13 | Station 1 | 29 | 0.51 |   |   |
| 16:17:29 | Station 5 | 30 | 0.38 |   |   |
| 16:17:49 | Station 4 | 31 | 0.51 |   |   |
| 16:18:01 | Station 3 | 32 | 0.34 |   |   |
| 16:18:10 | Station 2 | 33 | 0.65 |   |   |
| 16:18:28 | Station 4 | 34 | 0.44 |   |   |
| 16:18:48 | Station 2 | 35 | 0.3 |   |   |
| 16:19:03 | Station 3 | 36 | 0.37 |   |   |
| 16:19:16 | Station 5 | 37 | 0.81 |   |   |
| 16:19:25 | Station 4 | 38 | 0.47 |   |   |
| 16:19:42 | Station 4 | 39 | 0.65 |   |   |
| 16:19:48 | Station 4 | 40 | 0.58 |   |   |
| 16:20:09 | Station 5 | 41 | 0.6 |   |   |
| 16:20:23 | Station 4 | 42 | 0.36 |   |   |
| 16:20:39 | Station 5 | 43 | 0.51 |   |   |
| 16:20:48 | Station 5 | 44 | 0.58 |   |   |
| 16:21:02 | Station 3 | 45 | 0.31 |   |   |
| 16:21:11 | Station 5 | 46 | 0.29 |   |   |
| 16:21:28 | Station 4 | 47 | 0.42 |   |   |
| 16:21:45 | Station 2 | 48 | 0.44 |   |   |
| 16:21:55 | Station 3 | 49 | 0.37 |   |   |
| 16:22:09 | Station 1 | 50 | 0.23 |   |   |
| 16:22:31 | Station 3 | 51 | 0.39 |   |   |
| 16:22:42 | Station 3 | 52 | 0.48 |   |   |
| 16:23:02 | Station 2 | 53 | 0.49 |   |   |
| 16:23:19 | Station 4 | 54 | 0.48 |   |   |
| 16:23:37 | Station 4 | 55 | 0.44 |   |   |
| 16:23:59 | Station 2 | 56 | 0.42 |   |   |
| 16:24:15 | Station 1 | 57 | 0.26 |   |   |
| 16:24:27 | Station 4 | 58 | 0.58 |   |   |
| 16:24:42 | Station 2 | 59 | 0.44 |   |   |

… (461 more rows in the original file)

**Sheet: Other checks**

| Date | Check | Build | Where | Result | By |
|---|---|---|---|---|---|
| 2026-04-09 | Restore from nightly backup | 0.8.9 | old barn server | Restored in 2 h 50 min, opened sale of 4/8, totals tie | Liam Knight |
| 2026-04-23 | Migration tie-out | 0.9.1 | office | 3,914 consignors, 611 buyers, 187 open buyer balances \$412,886.14, 96 liens. All tie to MarketHand | Lars Choi |
| 2026-04-28 | Ticket save time | 0.9.2 | office, 2 stations | 200 saves, average 0.41 s, slowest 0.93 s | Liam Knight |
| 2026-05-12 | Training: ring clerks (2), back office (2) | 0.9.4 | barn | 4 of 6 signed off | Liam Knight |
| 2026-05-20 | Ticket save time | 0.9.4 | barn, 5 stations | see Speed tab | Liam Knight |

## issue\_comments\_2026-05-28.json

[Open the file](inputs/issue_comments_2026-05-28.json) · JSON data, 6 KB

```
[
 {
  "issue": "RS-114",
  "author": "Josiah Stevens",
  "at": "2026-03-04T09:12",
  "body": "Portal work is CO-2, signed Feb 10. Delivery is 60 days after first live sale. It is not in Exhibit B."
 },
 {
  "issue": "RS-114",
  "author": "Nadia Edwards",
  "at": "2026-04-14T15:40",
  "body": "Bank wants a test file before they give us the draft format. Asked for it."
 },
 {
  "issue": "RS-119",
  "author": "Nadia Edwards",
  "at": "2026-04-16T10:22",
  "body": "Waiting on Nicole for who is allowed to release a load."
 },
 {
  "issue": "RS-158",
  "author": "Josiah Stevens",
  "at": "2026-04-24T14:31",
  "body": "Nicole sent the tariff for May 1. Commission break goes from $30,000 to $40,000. Writing it up as CO-4."
 },
 {
  "issue": "RS-158",
  "author": "Josiah Stevens",
  "at": "2026-04-27T08:20",
  "body": "Patrick, go ahead on this so we have it for the May 6 sale. Paper will follow."
 },
 {
  "issue": "RS-162",
  "author": "Liam Knight",
  "at": "2026-04-30T08:55",
  "body": "Apr 29 sale: 11 of the 14 are a penny off. MarketHand looks right on the ones I did by hand."
 },
 {
  "issue": "RS-158",
  "author": "Patrick Lee",
  "at": "2026-05-05T16:48",
  "body": "In 0.9.3. Break is a rate table row with an effective date now, so the next change is data, not code."
 },
 {
  "issue": "RS-184",
  "author": "Liam Knight",
  "at": "2026-05-11T11:10",
  "body": "Consignor with two banks on file. Check printed with the first bank only. Amount is right. Office would not see it unless they read the payee line."
 },
 {
  "issue": "RS-162",
  "author": "Patrick Lee",
  "at": "2026-05-11T14:05",
  "body": "Math.Round default. Fixed in TicketGross, half cents go up now. In 0.9.4."
 },
 {
  "issue": "RS-186",
  "author": "Lars Choi",
  "at": "2026-05-12T15:30",
  "body": "Lien table was split in migration 0047 (May 8). The April 23 run was against the old layout. Need to load again from MarketHand and tie out again."
 },
 {
  "issue": "RS-184",
  "author": "Patrick Lee",
  "at": "2026-05-13T10:02",
  "body": "Was one lien per consignor in the old table. Needs print and lookup both changed."
 },
 {
  "issue": "RS-189",
  "author": "Liam Knight",
  "at": "2026-05-13T13:20",
  "body": "Our town has an i and an e."
 },
 {
  "issue": "RS-162",
  "author": "Liam Knight",
  "at": "2026-05-14T09:30",
  "body": "Fewer pennies on the May 13 sale. Closing."
 },
 {
  "issue": "RS-190",
  "author": "Liam Knight",
  "at": "2026-05-14T10:15",
  "body": "Cattle came in on two trucks, two check-in slips, same consignor number. Ringside gives each slip its own $40,000."
 },
 {
  "issue": "RS-191",
  "author": "Liam Knight",
  "at": "2026-05-14T10:31",
  "body": "Every consignor over about $30,000 shows more commission in Ringside than in MarketHand. Up to $75. Started with the May 6 sale. Looks like a Ringside commission bug, setting P1."
 },
 {
  "issue": "RS-192",
  "author": "Liam Knight",
  "at": "2026-05-14T11:02",
  "body": "Nicole runs this every sale night for the bank. Stops with an error if any invoice from the week before is unpaid. There always is one. I did not find a way around it."
 },
 {
  "issue": "RS-194",
  "author": "Liam Knight",
  "at": "2026-05-15T13:25",
  "body": "Four of six done. Nicole is setting a date for the two part-timers after school is out."
 },
 {
  "issue": "RS-204",
  "author": "Liam Knight",
  "at": "2026-05-18T11:00",
  "body": "Only the stub. Check date is right."
 },
 {
  "issue": "RS-202",
  "author": "Liam Knight",
  "at": "2026-05-18T11:15",
  "body": "Looks odd, nothing missing."
 },
 {
  "issue": "RS-192",
  "author": "Nadia Edwards",
  "at": "2026-05-19T09:15",
  "body": "Divide by zero in the carry-forward. Will need a test with old balances."
 },
 {
  "issue": "RS-206",
  "author": "Liam Knight",
  "at": "2026-05-19T14:40",
  "body": "You can void the check-in and key it again. Takes a couple of minutes."
 },
 {
  "issue": "RS-190",
  "author": "Patrick Lee",
  "at": "2026-05-19T16:20",
  "body": "Yes. The rule runs on the check-in, has since day one. Has to move up to the consignor, which touches partial settlements too. Not started."
 },
 {
  "issue": "RS-191",
  "author": "Patrick Lee",
  "at": "2026-05-19T16:24",
  "body": "Not looked at yet. Putting 14 hours on it, same size as the other commission one."
 },
 {
  "issue": "RS-209",
  "author": "Liam Knight",
  "at": "2026-05-21T09:44",
  "body": "Void a check and reissue it: the custodial ledger gets the new check and keeps the old one. Ledger is short by the check amount until somebody fixes it by hand."
 },
 {
  "issue": "RS-208",
  "author": "Liam Knight",
  "at": "2026-05-21T10:20",
  "body": "Reader file from the barn had 612 tags. Will not load, no message. Cannot split the file either, it has a check total on the end. They need this on sale day for the vet."
 },
 {
  "issue": "RS-207",
  "author": "Liam Knight",
  "at": "2026-05-21T15:55",
  "body": "Barn test yesterday after the sale, five stations. Times are in the test workbook."
 },
 {
  "issue": "RS-212",
  "author": "Liam Knight",
  "at": "2026-05-22T09:05",
  "body": "April 9 drill was on the old server. New one went in with the network on May 6. Drill takes most of a morning."
 },
 {
  "issue": "RS-207",
  "author": "Lars Choi",
  "at": "2026-05-26T10:30",
  "body": "Saves do finish, they just drag as the sale gets longer. My guess is the recap total is re-added on every save. 20 hours with a retest at the barn."
 },
 {
  "issue": "RS-186",
  "author": "Lars Choi",
  "at": "2026-05-26T10:41",
  "body": "Not started. Want to do it on the build we are going to go live with."
 },
 {
  "issue": "RS-209",
  "author": "Patrick Lee",
  "at": "2026-05-26T15:12",
  "body": "Void never posts a reversal. Not started."
 },
 {
  "issue": "RS-191",
  "author": "Liam Knight",
  "at": "2026-05-28T08:05",
  "body": "Still there on 0.9.5."
 }
]
```

## osage\_fork\_mail\_apr-may\_2026.mbox

[Open the file](inputs/osage_fork_mail_apr-may_2026.mbox) · MBOX file, 10 KB

```
From josiah@kickapooprairie.com Mon Apr 13 09:14:00 2026
From: Josiah Stevens <josiah@kickapooprairie.com>
To: Nicole Bishop <nicole@osageforklivestock.com>
Date: Mon, 13 Apr 2026 09:14:00 -0500
Subject: Barn network
Message-ID: <3906074151bb5fcd@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Nicole,

Just checking the electrician is still set for Wednesday the 15th for the new switch and the cable runs to the ring and the back pens. Once that's in we can set all five stations and do a speed test at the barn.

Josiah

From josiah@kickapooprairie.com Mon Apr 20 10:02:00 2026
From: Josiah Stevens <josiah@kickapooprairie.com>
To: Bruce Rivera <bruce@osageforklivestock.com>, Nicole Bishop <nicole@osageforklivestock.com>
Cc: Wanda Larson <wanda@kickapooprairie.com>
Date: Mon, 20 Apr 2026 10:02:00 -0500
Subject: Barn network is late - notice under 7.1
Message-ID: <311bddb5540339a2@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Bruce, Nicole,

I'm required to put this in writing, so here it is. The barn network was due April 15 under Exhibit A and isn't in yet. This is our notice under section 7.1. It holds up the barn speed test and setting the last three stations. It does not stop the rest of the work, and I'll let you know if that changes.

Josiah Stevens
Kickapoo Prairie Software

From nicole@osageforklivestock.com Fri Apr 24 13:47:00 2026
From: Nicole Bishop <nicole@osageforklivestock.com>
To: Josiah Stevens <josiah@kickapooprairie.com>
Date: Fri, 24 Apr 2026 13:47:00 -0500
Subject: New tariff May 1
Message-ID: <1bc06aaab80d3b93@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Hi Josiah,

Board finished the new tariff last night, copy attached. It goes up on the wall May 1. The big one for you is commission, the break goes from 30 to 40 thousand.

Will Ringside have it for the May 6 sale?

Nicole

[attachment: tariff_effective_2026-05-01.pdf]

From josiah@kickapooprairie.com Mon Apr 27 08:41:00 2026
From: Josiah Stevens <josiah@kickapooprairie.com>
To: Nicole Bishop <nicole@osageforklivestock.com>
Cc: Bruce Rivera <bruce@osageforklivestock.com>
Date: Mon, 27 Apr 2026 08:41:00 -0500
Subject: CO-4, commission break
Message-ID: <b4eaebb8314a2811@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Nicole,

Yes, we can have it for May 6. This is change order 4: move the commission break from $30,000 to $40,000 for sales on and after May 1, with tests. $3,750 fixed. Form is attached for Bruce to sign. I've got Patrick starting today so we don't lose the week.

Josiah

[attachment: CO-4_commission_break.pdf]

From nicole@osageforklivestock.com Tue Apr 28 16:20:00 2026
From: Nicole Bishop <nicole@osageforklivestock.com>
To: Josiah Stevens <josiah@kickapooprairie.com>
Date: Tue, 28 Apr 2026 16:20:00 -0500
Subject: RE: CO-4, commission break
Message-ID: <80269a623bdaa56c@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Thanks! Bruce says anything over $2,500 goes to the board. I'll put it on the pile for June 2, we skipped the May meeting for hay.

Nicole

From nicole@osageforklivestock.com Wed May 06 07:55:00 2026
From: Nicole Bishop <nicole@osageforklivestock.com>
To: Josiah Stevens <josiah@kickapooprairie.com>
Cc: Liam Knight <liam@kickapooprairie.com>
Date: Wed, 06 May 2026 07:55:00 -0500
Subject: Network
Message-ID: <e679cf8f67d1ee47@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Network is finally in. New server is in the closet too, the old one is on the floor beside it. Everything lit up green this morning.

N

From josiah@kickapooprairie.com Mon May 11 17:22:00 2026
From: Josiah Stevens <josiah@kickapooprairie.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Date: Mon, 11 May 2026 17:22:00 -0500
Subject: Being out
Message-ID: <4ff83ff8b3836d72@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Wanda,

Surgery on my back is set for Monday the 18th. They say six weeks, so plan on me back June 29. Please keep the reason between us, I'd rather people just hear I'm out.

Osage Fork handoff: Nadia knows the reports and the portal, so she's the best one to pick up the client side. The settlement code is Patrick and me, nobody else has been in there. Anybody new would cost Patrick more hours than they'd save him for the first few weeks.

Josiah

From nicole@osageforklivestock.com Thu May 14 11:08:00 2026
From: Nicole Bishop <nicole@osageforklivestock.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Date: Thu, 14 May 2026 11:08:00 -0500
Subject: MarketHand renewal
Message-ID: <136059dbab944b8f@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Hi Wanda,

Josiah's auto reply isn't on yet but I figured you'd want this. MarketHand sent their renewal letter, copy attached. I'm assuming we let it lapse since we'll be on Ringside the 17th. I won't do anything with it unless you all tell me to.

Nicole

[attachment: MarketHand_renewal_notice.pdf]

From wanda@kickapooprairie.com Tue May 19 15:36:00 2026
From: Wanda Larson <wanda@kickapooprairie.com>
To: Bruce Rivera <bruce@osageforklivestock.com>
Date: Tue, 19 May 2026 15:36:00 -0500
Subject: Checking in
Message-ID: <3838fd97b1b8d9e1@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Bruce,

Good talking to you at the feeder sale. Josiah is out for a few weeks but the team has it. I'd say we're about ninety percent there and June 17 still looks good from here. Full report for the board by the end of next week.

Wanda

From nicole@osageforklivestock.com Wed May 20 08:30:00 2026
From: Nicole Bishop <nicole@osageforklivestock.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Cc: Liam Knight <liam@kickapooprairie.com>
Date: Wed, 20 May 2026 08:30:00 -0500
Subject: Summer dates
Message-ID: <064422e21aae1da4@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Wanda,

My summer: I'm gone July 11 through 19, Gulf Shores, no laptop, back at my desk Monday the 20th. I do the settlement checks every Wednesday and Thursday otherwise.

The two part-timers can train any day after June 5 when school's out.

Board packet goes out Friday the 29th in the afternoon.

Nicole

From liam@kickapooprairie.com Thu May 21 16:05:00 2026
From: Liam Knight <liam@kickapooprairie.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Cc: Patrick Lee <patrick@kickapooprairie.com>, Lars Choi <lars@kickapooprairie.com>, Nadia Edwards <nadia@kickapooprairie.com>
Date: Thu, 21 May 2026 16:05:00 -0500
Subject: Barn speed test
Message-ID: <25b86f55f44c80dd@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

All,

Ran the speed test at the barn after yesterday's sale, all five stations going. Average 0.67 seconds a save against a limit of 1.5, so I'd call it good, though the clerks did grumble about it late in the run. Put in RS-207 so Lars can have a look.

Liam

From patrick@kickapooprairie.com Fri May 22 14:50:00 2026
From: Patrick Lee <patrick@kickapooprairie.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Cc: Nadia Edwards <nadia@kickapooprairie.com>
Date: Fri, 22 May 2026 14:50:00 -0500
Subject: My next few weeks
Message-ID: <cec453acb67db37a@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Wanda,

Same split as it's been all year, Mon-Wed on Osage Fork and Thu-Fri on the Dade County mill job, through the end of June. Off Friday June 12 and Monday the 15th.

For Osage Fork I'll take RS-190 first, then RS-209, RS-184 and RS-191. The numbers in the tracker are mine.

Patrick

From julia@kickapooprairie.com Tue May 26 10:17:00 2026
From: Julia Sims <julia@kickapooprairie.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Date: Tue, 26 May 2026 10:17:00 -0500
Subject: Osage Fork invoice
Message-ID: <062b3b237f2b621c@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Wanda,

Josiah's schedule has Milestone 4 on May 31, so I have the $12,800 invoice ready to go out Friday with the report unless you say otherwise.

Osage Fork so far: contract $64,000, CO-1 $2,400, CO-2 $6,800. CO-3 was withdrawn. Billed and paid: milestones 1 to 3 $41,600, CO-1 $2,400, half of CO-2 $3,400. Nothing on CO-4 in my file.

Julia

From bruce@osageforklivestock.com Wed May 27 18:44:00 2026
From: Bruce Rivera <bruce@osageforklivestock.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Cc: Nicole Bishop <nicole@osageforklivestock.com>
Date: Wed, 27 May 2026 18:44:00 -0500
Subject: Report for the board
Message-ID: <6f60addff80f0bd2@osageforklivestock.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Wanda,

For the report. The board will want to know if we are live on the 17th, what it's costing, and if there is anything they have to vote on, because we don't meet again till July 7. Half of them will read the first page and no more. I don't mind bad news but I do not like getting it late.

Bruce

From liam@kickapooprairie.com Thu May 28 09:40:00 2026
From: Liam Knight <liam@kickapooprairie.com>
To: Wanda Larson <wanda@kickapooprairie.com>
Cc: Nadia Edwards <nadia@kickapooprairie.com>, Patrick Lee <patrick@kickapooprairie.com>
Date: Thu, 28 May 2026 09:40:00 -0500
Subject: Last night's parallel sale
Message-ID: <526d342cf6c79760@kickapooprairie.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Morning,

Compare is done on last night. 152 settlements, 28 didn't match, down from 31. 20 of them are the big consignor commission thing (RS-191 and RS-190), six are pennies, and two I haven't run down. Nothing wrong with the other 124. Once Patrick gets the commission bugs out we're close to clean.

Exports from both systems and the scale log are in the workbook.

Liam
```

## parallel\_sale\_2026-05-27.xlsx

[Open the file](inputs/parallel_sale_2026-05-27.xlsx) · Excel workbook, 92 KB

**Sheet: MH settlements**

| SETT | CONS | NAME | HD | GROSS | COMM | YDG | FEED | INS | BEEF | VET | PASSOUT | TOT DED | NET |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8412 | 1079 | WINDMILL FAMILY FARM | 1 | 2458.13 | 73.74 | 3.5 | 0 | 3.69 | 1 | 0 | 0 | 81.93 | 2376.2 |
| 8413 | 1103 | ROCK FENCE CATTLE | 12 | 29375.2 | 881.26 | 42 | 0 | 44.06 | 12 | 0 | 0 | 979.32 | 28395.9 |
| 8414 | 1116 | HICKORY FLAT FAMILY | 3 | 9814.03 | 294.42 | 10.5 | 0 | 14.72 | 3 | 6 | 0 | 328.64 | 9485.39 |
| 8415 | 1123 | ROCK FENCE BEEF | 3 | 5685.15 | 170.55 | 8.75 | 0 | 8.53 | 3 | 0 | 0 | 190.83 | 5494.32 |
| 8416 | 1135 | WINDMILL CATTLE | 1 | 3314.95 | 99.45 | 3.5 | 2 | 4.97 | 1 | 0 | 0 | 110.92 | 3204.03 |
| 8417 | 1136 | HIGH PRAIRIE CATTLE | 21 | 42963.9 | 1191.69 | 73.5 | 0 | 64.45 | 21 | 0 | 0 | 1350.64 | 41613.3 |
| 8418 | 1143 | MEADOWLARK CATTLE CO | 9 | 16906 | 507.18 | 31.5 | 0 | 25.36 | 7 | 0 | 16 | 587.04 | 16318.9 |
| 8419 | 1159 | OLD MILL FAMILY FARM | 25 | 57425.5 | 1517.07 | 87.5 | 50 | 86.14 | 25 | 6 | 0 | 1771.71 | 55653.8 |
| 8420 | 1160 | CROSS TIMBERS CATTLE | 3 | 9414.58 | 282.44 | 10.5 | 6 | 14.12 | 3 | 0 | 0 | 316.06 | 9098.52 |
| 8421 | 1194 | CEDAR GAP LIVESTOCK | 3 | 6186.68 | 185.6 | 8.75 | 0 | 9.28 | 3 | 6 | 0 | 212.63 | 5974.05 |
| 8422 | 1218 | FOX HOLLOW RANCH | 3 | 4537 | 136.11 | 8.75 | 0 | 6.81 | 3 | 0 | 0 | 154.67 | 4382.33 |
| 8423 | 1229 | SILVER MAPLE CATTLE | 5 | 14798.9 | 443.97 | 17.5 | 0 | 22.2 | 5 | 12 | 0 | 500.67 | 14298.2 |
| 8424 | 1251 | WALNUT BOTTOM FARM L | 24 | 49091.5 | 1329.56 | 84 | 96 | 73.64 | 24 | 0 | 0 | 1607.2 | 47484.3 |
| 8425 | 1328 | WALNUT BOTTOM FARMS | 13 | 28478.8 | 854.36 | 45.5 | 0 | 42.72 | 13 | 6 | 0 | 961.58 | 27517.2 |
| 8426 | 1368 | PERSIMMON FAMILY FAR | 8 | 16160.8 | 484.82 | 28 | 32 | 24.24 | 7 | 6 | 8 | 590.06 | 15570.7 |
| 8427 | 1385 | DOGWOOD RANCH | 22 | 55057.8 | 1463.8 | 77 | 44 | 82.59 | 22 | 0 | 0 | 1689.39 | 53368.4 |
| 8428 | 1386 | LIMESTONE CATTLE | 3 | 8804.01 | 264.12 | 10.5 | 0 | 13.21 | 3 | 6 | 0 | 296.83 | 8507.18 |
| 8429 | 1407 | LAZY NINE LIVESTOCK | 1 | 2363.9 | 70.92 | 3.5 | 0 | 3.55 | 1 | 6 | 0 | 84.97 | 2278.93 |
| 8430 | 1452 | ROCK FENCE CATTLE CO | 20 | 42405.6 | 1179.13 | 70 | 0 | 63.61 | 20 | 0 | 0 | 1332.74 | 41072.8 |
| 8431 | 1482 | WALNUT BOTTOM CATTLE | 2 | 3510.15 | 105.3 | 7 | 0 | 5.27 | 2 | 12 | 0 | 131.57 | 3378.58 |
| 8432 | 1492 | POMME CREEK BEEF | 5 | 12390.5 | 371.72 | 15.75 | 2 | 18.59 | 5 | 0 | 0 | 413.06 | 11977.5 |
| 8433 | 1515 | SAND SPRING FARM LLC | 1 | 610 | 20 | 1.75 | 0 | 0.92 | 1 | 0 | 0 | 23.67 | 586.33 |
| 8434 | 1635 | TURKEY CREEK LAND &amp; | 4 | 7427.53 | 222.83 | 12.25 | 0 | 11.14 | 4 | 0 | 0 | 250.22 | 7177.31 |
| 8435 | 1689 | GOOSE HOLLOW CATTLE | 11 | 28104.4 | 843.13 | 38.5 | 28 | 42.16 | 11 | 24 | 0 | 986.79 | 27117.6 |
| 8436 | 1702 | ROCKING K CATTLE CO. | 5 | 9730.93 | 291.93 | 15.75 | 8 | 14.6 | 5 | 0 | 0 | 335.28 | 9395.65 |
| 8437 | 1710 | ROCKING K LIVESTOCK | 1 | 3935.33 | 118.06 | 3.5 | 2 | 5.9 | 1 | 0 | 0 | 130.46 | 3804.87 |
| 8438 | 1747 | SAND SPRING RANCH | 10 | 23987 | 719.61 | 35 | 0 | 35.98 | 10 | 24 | 0 | 824.59 | 23162.5 |
| 8439 | 1754 | NORTHVIEW FARMS | 5 | 9323.25 | 279.7 | 14 | 0 | 13.98 | 5 | 0 | 0 | 312.68 | 9010.57 |
| 8440 | 1781 | BLUESTEM LIVESTOCK | 3 | 5777.8 | 173.33 | 8.75 | 4 | 8.67 | 3 | 0 | 0 | 197.75 | 5580.05 |
| 8441 | 1786 | PLEASANT HILL CATTLE | 9 | 19667.5 | 590.03 | 31.5 | 18 | 29.5 | 9 | 6 | 0 | 684.03 | 18983.5 |
| 8442 | 1808 | PERSIMMON FARM LLC | 6 | 14675 | 440.25 | 21 | 0 | 22.01 | 6 | 0 | 0 | 489.26 | 14185.7 |
| 8443 | 1857 | WHITE OAK LIVESTOCK | 2 | 800 | 24 | 3.5 | 0 | 1.2 | 1 | 0 | 8 | 37.7 | 762.3 |
| 8444 | 1886 | OLD MILL LIVESTOCK | 12 | 26849.9 | 805.5 | 42 | 24 | 40.27 | 12 | 6 | 0 | 929.77 | 25920.1 |
| 8445 | 1948 | GRASSY KNOB CATTLE | 2 | 3682.8 | 110.48 | 7 | 0 | 5.52 | 1 | 0 | 8 | 132 | 3550.8 |
| 8446 | 1952 | LIMESTONE FARM LLC | 1 | 4470.73 | 134.12 | 3.5 | 2 | 6.71 | 1 | 0 | 0 | 147.33 | 4323.4 |
| 8447 | 1958 | DOUBLE J LIVESTOCK | 9 | 21758.1 | 652.74 | 31.5 | 4 | 32.64 | 9 | 0 | 0 | 729.88 | 21028.2 |
| 8448 | 1970 | CEDAR GAP RANCH | 2 | 5220.06 | 156.6 | 7 | 4 | 7.83 | 2 | 0 | 0 | 177.43 | 5042.63 |
| 8449 | 1978 | HIGH PRAIRIE ANGUS | 4 | 9165.7 | 274.97 | 14 | 8 | 13.75 | 4 | 0 | 0 | 314.72 | 8850.98 |
| 8450 | 2018 | QUAIL RUN CATTLE | 1 | 2736.13 | 82.08 | 3.5 | 0 | 4.1 | 1 | 0 | 0 | 90.68 | 2645.45 |
| 8451 | 2026 | BLUESTEM ANGUS | 1 | 2458.38 | 73.75 | 3.5 | 0 | 3.69 | 1 | 0 | 0 | 81.94 | 2376.44 |
| 8452 | 2037 | ROCK FENCE FARM LLC | 4 | 4662.45 | 139.87 | 12.25 | 0 | 6.99 | 3 | 0 | 8 | 170.11 | 4492.34 |
| 8453 | 2057 | PLEASANT HILL FARMS | 1 | 3286.35 | 98.59 | 3.5 | 2 | 4.93 | 1 | 0 | 0 | 110.02 | 3176.33 |
| 8454 | 2092 | LAZY NINE FARMS | 3 | 5858.05 | 175.74 | 10.5 | 0 | 8.79 | 3 | 0 | 0 | 198.03 | 5660.02 |
| 8455 | 2150 | BAR SEVEN LIVESTOCK | 5 | 10524.5 | 315.74 | 17.5 | 0 | 15.79 | 5 | 6 | 0 | 360.03 | 10164.5 |
| 8456 | 2152 | HICKORY FLAT LAND &amp; | 22 | 51484.7 | 1383.41 | 77 | 44 | 77.23 | 22 | 0 | 0 | 1603.64 | 49881 |
| 8457 | 2160 | FOX HOLLOW LAND &amp; CA | 4 | 5142.53 | 154.28 | 12.25 | 12 | 7.71 | 3 | 0 | 8 | 197.24 | 4945.29 |
| 8458 | 2176 | FOX HOLLOW FARMS | 5 | 12227.4 | 366.82 | 17.5 | 0 | 18.34 | 5 | 6 | 0 | 413.66 | 11813.7 |
| 8459 | 2260 | SAND SPRING FARMS | 3 | 7000 | 210 | 10.5 | 0 | 10.5 | 2 | 0 | 8 | 241 | 6759 |
| 8460 | 2262 | HICKORY FLAT CATTLE | 3 | 7974.43 | 239.23 | 10.5 | 0 | 11.96 | 3 | 6 | 0 | 270.69 | 7703.74 |
| 8461 | 2295 | FLAT ROCK BEEF | 2 | 6033.8 | 181.01 | 7 | 8 | 9.05 | 2 | 6 | 0 | 213.06 | 5820.74 |
| 8462 | 2302 | CEDAR GAP FAMILY FAR | 4 | 7470 | 224.1 | 14 | 8 | 11.21 | 4 | 0 | 0 | 261.31 | 7208.69 |
| 8463 | 2364 | SAND SPRING CATTLE C | 2 | 885 | 26.55 | 3.5 | 0 | 1.33 | 1 | 0 | 8 | 40.38 | 844.62 |
| 8464 | 2369 | MEADOWLARK FARM LLC | 4 | 7864.53 | 235.94 | 14 | 16 | 11.8 | 4 | 0 | 0 | 281.74 | 7582.79 |
| 8465 | 2380 | PANTHER CREEK ANGUS | 3 | 6770.36 | 203.11 | 10.5 | 6 | 10.16 | 3 | 0 | 0 | 232.77 | 6537.59 |
| 8466 | 2450 | WINDMILL LIVESTOCK | 4 | 8455.23 | 253.66 | 14 | 8 | 12.68 | 4 | 6 | 0 | 298.34 | 8156.89 |
| 8467 | 2482 | WHITE OAK ANGUS | 20 | 46689.2 | 1275.51 | 70 | 0 | 70.03 | 20 | 0 | 0 | 1435.54 | 45253.7 |
| 8468 | 2499 | ELKHORN ANGUS | 7 | 13196.6 | 395.9 | 24.5 | 0 | 19.79 | 7 | 0 | 0 | 447.19 | 12749.5 |
| 8469 | 2510 | CEDAR GAP CATTLE CO. | 1 | 700 | 21 | 1.75 | 0 | 1.05 | 1 | 0 | 0 | 24.8 | 675.2 |
| 8470 | 2511 | LAZY NINE LAND &amp; CAT | 2 | 1350 | 40.5 | 3.5 | 0 | 2.03 | 2 | 0 | 0 | 48.03 | 1301.97 |

… (93 more rows in the original file)

**Sheet: RS settlements**

| Settlement | Consignor | Consignor name | Check-ins | Head | Gross | Commission | Yardage | Feed | Insurance | Checkoff | Vet | Pass-out | Deductions | Net proceeds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S0527-0027 | 3961 | Diamond Four Angus | 2 | 25 | 54671.6 | 1640.15 | 87.5 | 0 | 82.01 | 25 | 0 | 0 | 1834.66 | 52837 |
| S0527-0028 | 3628 | Blackjack Cattle Co. | 2 | 27 | 58598.8 | 1757.96 | 94.5 | 56 | 87.9 | 27 | 0 | 0 | 2023.36 | 56575.4 |
| S0527-0029 | 3415 | Persimmon Beef | 2 | 28 | 61009.8 | 1830.29 | 98 | 30 | 91.51 | 28 | 6 | 0 | 2083.8 | 58926 |
| S0527-0030 | 1159 | Old Mill Family Farm | 2 | 25 | 57425.5 | 1722.77 | 87.5 | 50 | 86.14 | 25 | 6 | 0 | 1977.41 | 55448.1 |
| S0527-0031 | 4859 | Persimmon Land &amp; Cattle | 2 | 30 | 70268.8 | 2108.06 | 105 | 34 | 105.4 | 30 | 0 | 0 | 2382.46 | 67886.4 |
| S0527-0032 | 4837 | Quail Run Ranch | 1 | 10 | 19520.4 | 585.61 | 35 | 0 | 29.28 | 10 | 0 | 0 | 659.89 | 18860.5 |
| S0527-0033 | 4830 | Double J Farms | 1 | 13 | 30262.8 | 907.88 | 45.5 | 0 | 45.39 | 13 | 0 | 0 | 1011.77 | 29251 |
| S0527-0034 | 2992 | Double J Beef | 1 | 18 | 38795.7 | 1163.87 | 63 | 0 | 58.19 | 18 | 0 | 0 | 1303.06 | 37492.7 |
| S0527-0035 | 1452 | Rock Fence Cattle Co. | 1 | 20 | 42405.6 | 1254.13 | 70 | 0 | 63.61 | 20 | 0 | 0 | 1407.74 | 40997.8 |
| S0527-0036 | 3516 | Turkey Creek Farm LLC | 1 | 18 | 44657.1 | 1304.78 | 63 | 36 | 66.99 | 18 | 0 | 0 | 1488.77 | 43168.3 |
| S0527-0037 | 2752 | Limestone Ranch | 1 | 17 | 40511 | 1211.5 | 59.5 | 68 | 60.77 | 17 | 0 | 0 | 1416.77 | 39094.3 |
| S0527-0038 | 4729 | Grassy Knob Farms | 1 | 20 | 43327.4 | 1274.87 | 70 | 0 | 64.99 | 20 | 0 | 0 | 1429.86 | 41897.6 |
| S0527-0039 | 1103 | Rock Fence Cattle | 1 | 12 | 29375.2 | 881.26 | 42 | 0 | 44.06 | 12 | 0 | 0 | 979.32 | 28395.9 |
| S0527-0040 | 1385 | Dogwood Ranch | 1 | 22 | 55057.8 | 1538.8 | 77 | 44 | 82.59 | 22 | 0 | 0 | 1764.39 | 53293.4 |
| S0527-0041 | 1136 | High Prairie Cattle | 1 | 21 | 42963.9 | 1266.69 | 73.5 | 0 | 64.45 | 21 | 0 | 0 | 1425.64 | 41538.3 |
| S0527-0042 | 1251 | Walnut Bottom Farm LLC | 1 | 24 | 49091.5 | 1404.56 | 84 | 96 | 73.64 | 24 | 0 | 0 | 1682.2 | 47409.3 |
| S0527-0043 | 3986 | Elkhorn Ranch | 1 | 32 | 77058.1 | 2033.81 | 112 | 64 | 115.59 | 32 | 0 | 0 | 2357.4 | 74700.7 |
| S0527-0044 | 2482 | White Oak Angus | 1 | 20 | 46689.2 | 1350.51 | 70 | 0 | 70.03 | 20 | 0 | 0 | 1510.54 | 45178.7 |
| S0527-0045 | 3007 | Rocking K Family Farm | 1 | 10 | 23634.5 | 709.04 | 35 | 0 | 35.45 | 10 | 0 | 0 | 789.49 | 22845 |
| S0527-0046 | 2929 | Turkey Creek Farms | 1 | 18 | 40743.7 | 1216.73 | 63 | 72 | 61.12 | 18 | 0 | 0 | 1430.85 | 39312.8 |
| S0527-0047 | 2152 | Hickory Flat Land &amp; Cattle | 1 | 22 | 51484.7 | 1458.41 | 77 | 44 | 77.23 | 22 | 0 | 0 | 1678.64 | 49806 |
| S0527-0048 | 2676 | Dogwood Cattle | 1 | 11 | 23889.4 | 716.68 | 38.5 | 0 | 35.83 | 11 | 6 | 0 | 808.01 | 23081.4 |
| S0527-0049 | 3216 | Goose Hollow Farms | 1 | 11 | 32275 | 968.25 | 38.5 | 0 | 48.41 | 11 | 0 | 0 | 1066.16 | 31208.8 |
| S0527-0050 | 1328 | Walnut Bottom Farms | 1 | 13 | 28478.8 | 854.36 | 45.5 | 0 | 42.72 | 13 | 6 | 0 | 961.58 | 27517.2 |
| S0527-0051 | 4581 | Bluestem Cattle | 1 | 3 | 8800 | 264 | 10.5 | 0 | 13.2 | 3 | 6 | 0 | 296.7 | 8503.3 |
| S0527-0052 | 1808 | Persimmon Farm LLC | 1 | 6 | 14675 | 440.25 | 21 | 0 | 22.01 | 6 | 0 | 0 | 489.26 | 14185.7 |
| S0527-0053 | 3101 | Walnut Bottom Beef | 1 | 16 | 36624.3 | 1098.73 | 56 | 0 | 54.94 | 16 | 6 | 0 | 1231.67 | 35392.7 |
| S0527-0054 | 2499 | Elkhorn Angus | 1 | 7 | 13196.6 | 395.9 | 24.5 | 0 | 19.79 | 7 | 0 | 0 | 447.19 | 12749.5 |
| S0527-0055 | 3137 | Grassy Knob Farm LLC | 1 | 4 | 8754 | 262.62 | 14 | 16 | 13.13 | 4 | 6 | 0 | 315.75 | 8438.25 |
| S0527-0056 | 1958 | Double J Livestock | 2 | 9 | 21758.1 | 652.74 | 31.5 | 4 | 32.64 | 9 | 0 | 0 | 729.88 | 21028.2 |
| S0527-0057 | 3407 | Northview Family Farm | 1 | 5 | 11886.1 | 356.58 | 17.5 | 20 | 17.83 | 5 | 0 | 0 | 416.91 | 11469.2 |
| S0527-0058 | 4620 | Elkhorn Cattle | 1 | 3 | 7469 | 224.07 | 10.5 | 0 | 11.2 | 3 | 12 | 0 | 260.77 | 7208.23 |
| S0527-0059 | 4592 | Old Mill Ranch | 1 | 10 | 28143.7 | 844.31 | 35 | 40 | 42.22 | 10 | 18 | 0 | 989.53 | 27154.2 |
| S0527-0060 | 3889 | Pomme Creek Angus | 1 | 5 | 14640.4 | 439.21 | 17.5 | 20 | 21.96 | 5 | 12 | 0 | 515.67 | 14124.7 |
| S0527-0061 | 1143 | Meadowlark Cattle Co. | 1 | 9 | 16906 | 507.18 | 31.5 | 0 | 25.36 | 7 | 0 | 16 | 587.04 | 16318.9 |
| S0527-0062 | 3728 | Silver Maple Family Farm | 1 | 2 | 4620.75 | 138.62 | 7 | 0 | 6.93 | 2 | 6 | 0 | 160.55 | 4460.2 |
| S0527-0063 | 3730 | Meadowlark Cattle | 1 | 6 | 11811.9 | 354.36 | 21 | 0 | 17.72 | 6 | 0 | 0 | 399.08 | 11412.9 |
| S0527-0064 | 4265 | Silver Maple Cattle Co. | 1 | 3 | 9257.85 | 277.74 | 10.5 | 6 | 13.89 | 3 | 12 | 0 | 323.13 | 8934.72 |
| S0527-0065 | 3374 | Old Mill Cattle | 1 | 7 | 11725.2 | 351.76 | 24.5 | 0 | 17.59 | 5 | 0 | 16 | 414.85 | 11310.4 |
| S0527-0066 | 3947 | Northview Cattle Co. | 1 | 5 | 15550 | 466.5 | 17.5 | 0 | 23.32 | 4 | 18 | 8 | 537.32 | 15012.7 |
| S0527-0067 | 3960 | Pleasant Hill Cattle | 1 | 7 | 20386.1 | 611.58 | 24.5 | 0 | 30.58 | 7 | 0 | 0 | 673.66 | 19712.5 |
| S0527-0068 | 1689 | Goose Hollow Cattle Co. | 2 | 11 | 28104.4 | 843.13 | 38.5 | 28 | 42.16 | 11 | 24 | 0 | 986.79 | 27117.6 |
| S0527-0069 | 1747 | Sand Spring Ranch | 1 | 10 | 23987 | 719.61 | 35 | 0 | 35.98 | 10 | 24 | 0 | 824.59 | 23162.5 |
| S0527-0070 | 4408 | Panther Creek Livestock | 1 | 9 | 21257 | 637.71 | 31.5 | 0 | 31.89 | 9 | 24 | 0 | 734.1 | 20522.9 |
| S0527-0071 | 3308 | Blackjack Livestock | 1 | 4 | 9591.28 | 287.74 | 14 | 8 | 14.39 | 4 | 0 | 0 | 328.13 | 9263.15 |
| S0527-0072 | 4264 | Honey Branch Farms | 1 | 8 | 27957.7 | 838.73 | 28 | 0 | 41.94 | 8 | 0 | 0 | 916.67 | 27041 |
| S0527-0073 | 1886 | Old Mill Livestock | 1 | 12 | 27959.6 | 838.79 | 42 | 24 | 41.94 | 12 | 6 | 0 | 964.73 | 26994.9 |
| S0527-0074 | 2150 | Bar Seven Livestock | 1 | 5 | 10524.5 | 315.74 | 17.5 | 0 | 15.79 | 5 | 6 | 0 | 360.03 | 10164.5 |
| S0527-0075 | 2450 | Windmill Livestock | 1 | 4 | 8455.23 | 253.66 | 14 | 8 | 12.68 | 4 | 6 | 0 | 298.34 | 8156.89 |
| S0527-0076 | 2260 | Sand Spring Farms | 1 | 3 | 7000 | 210 | 10.5 | 0 | 10.5 | 2 | 0 | 8 | 241 | 6759 |
| S0527-0077 | 1229 | Silver Maple Cattle | 1 | 5 | 14798.9 | 443.97 | 17.5 | 0 | 22.2 | 5 | 12 | 0 | 500.67 | 14298.2 |
| S0527-0078 | 4053 | Fox Hollow Cattle | 1 | 6 | 11668.3 | 350.05 | 21 | 24 | 17.5 | 6 | 0 | 0 | 418.55 | 11249.7 |
| S0527-0079 | 3247 | Northview Cattle | 1 | 6 | 4606.25 | 138.19 | 21 | 12 | 6.91 | 2 | 0 | 32 | 212.1 | 4394.15 |
| S0527-0080 | 3206 | Bar Seven Farms | 1 | 8 | 16823.2 | 504.69 | 28 | 16 | 25.23 | 7 | 0 | 8 | 588.92 | 16234.2 |
| S0527-0081 | 1368 | Persimmon Family Farm | 1 | 8 | 16160.8 | 484.82 | 28 | 32 | 24.24 | 7 | 6 | 8 | 590.06 | 15570.7 |
| S0527-0082 | 3151 | Rock Fence Farms | 1 | 4 | 8868.98 | 266.07 | 14 | 0 | 13.3 | 4 | 0 | 0 | 297.37 | 8571.61 |
| S0527-0083 | 1786 | Pleasant Hill Cattle Co. | 1 | 9 | 19667.5 | 590.02 | 31.5 | 18 | 29.5 | 9 | 6 | 0 | 684.02 | 18983.5 |
| S0527-0084 | 2513 | White Oak Farm LLC | 1 | 6 | 20052.3 | 601.57 | 21 | 0 | 30.08 | 6 | 24 | 0 | 682.65 | 19369.7 |
| S0527-0085 | 2857 | Sweet Spring Land &amp; Cattle | 1 | 2 | 6217.08 | 186.51 | 7 | 4 | 9.33 | 2 | 0 | 0 | 208.84 | 6008.24 |

… (93 more rows in the original file)

**Sheet: MH tickets**

| TKT | CONS | HD | UNITS | DESC | WEIGHT | PRICE | BY | AMOUNT | BUYER | ST |
|---|---|---|---|---|---|---|---|---|---|---|
| 61204 | 1754 | 1 | 1 | BABY CALF | 105 | 820 | HD | 820 | 12 | S |
| 61205 | 2364 | 1 | 1 | BABY CALF | 135 | 885 | HD | 885 | 44 | S |
| 61206 | 1857 | 1 | 1 | BABY CALF | 85 | 800 | HD | 800 | 118 | S |
| 61207 | 3295 | 1 | 1 | BABY CALF | 120 | 720 | HD | 720 | 140 | S |
| 61208 | 4013 | 1 | 1 | BABY CALF | 100 | 685 | HD | 685 | 140 | S |
| 61209 | 2511 | 1 | 1 | BABY CALF | 125 | 785 | HD | 785 | 52 | S |
| 61210 | 2511 | 1 | 1 | BABY CALF | 110 | 565 | HD | 565 | 52 | S |
| 61211 | 1515 | 1 | 1 | BABY CALF | 125 | 610 | HD | 610 | 122 | S |
| 61212 | 4288 | 1 | 1 | BABY CALF | 140 | 880 | HD | 880 | 27 | S |
| 61213 | 3663 | 1 | 1 | BABY CALF | 110 | 1110 | HD | 1110 | 81 | S |
| 61214 | 2037 | 1 | 1 | BABY CALF | 95 | 585 | HD | 585 | 166 | S |
| 61215 | 1492 | 1 | 1 | BABY CALF | 95 | 905 | HD | 905 | 140 | S |
| 61216 | 2689 | 1 | 1 | BABY CALF | 115 | 1020 | HD | 1020 | 60 | S |
| 61217 | 1702 | 1 | 1 | BABY CALF | 140 | 1070 | HD | 1070 | 60 | S |
| 61218 | 4004 | 1 | 1 | BABY CALF | 110 | 555 | HD | 555 | 140 | S |
| 61219 | 2510 | 1 | 1 | BABY CALF | 125 | 700 | HD | 700 | 118 | S |
| 61220 | 4357 | 1 | 1 | BABY CALF | 105 | 790 | HD | 790 | 27 | S |
| 61221 | 1857 | 1 | 1 | BABY CALF | 105 | 570 | HD |   |   | PO |
| 61222 | 2759 | 1 | 1 | BABY CALF | 130 | 905 | HD | 905 | 90 | S |
| 61223 | 3092 | 1 | 1 | BABY CALF | 110 | 650 | HD |   |   | PO |
| 61224 | 1123 | 1 | 1 | BABY CALF | 100 | 860 | HD | 860 | 18 | S |
| 61225 | 3097 | 1 | 1 | BABY CALF | 130 | 910 | HD | 910 | 27 | S |
| 61226 | 1218 | 1 | 1 | BABY CALF | 90 | 1035 | HD | 1035 | 122 | S |
| 61227 | 1781 | 1 | 1 | BABY CALF | 120 | 625 | HD | 625 | 63 | S |
| 61228 | 2977 | 1 | 1 | BABY CALF | 125 | 805 | HD | 805 | 140 | S |
| 61229 | 2160 | 1 | 1 | BABY CALF | 115 | 755 | HD | 755 | 12 | S |
| 61230 | 3449 | 1 | 1 | BABY CALF | 130 | 655 | HD | 655 | 63 | S |
| 61231 | 4545 | 1 | 1 | BABY CALF | 100 | 1010 | HD | 1010 | 140 | S |
| 61232 | 1635 | 1 | 1 | BABY CALF | 95 | 790 | HD | 790 | 81 | S |
| 61233 | 2528 | 1 | 1 | BABY CALF | 140 | 910 | HD | 910 | 52 | S |
| 61234 | 2364 | 1 | 1 | BABY CALF | 90 | 855 | HD |   |   | PO |
| 61235 | 1194 | 1 | 1 | BABY CALF | 105 | 1065 | HD | 1065 | 118 | S |
| 61236 | 2585 | 1 | 1 | BABY CALF | 115 | 640 | HD | 640 | 166 | S |
| 61237 | 1754 | 1 | 1 | BABY CALF | 115 | 860 | HD | 860 | 31 | S |
| 61238 | 4310 | 1 | 1 | BABY CALF | 100 | 850 | HD | 850 | 118 | S |
| 61239 | 3097 | 1 | 1 | BABY CALF | 100 | 1140 | HD | 1140 | 118 | S |
| 61240 | 4729 | 6 | 6 | HEIFER | 3840 | 349.5 | CWT | 13420.8 | 81 | S |
| 61241 | 1079 | 1 | 1 | BULL CALF | 690 | 356.25 | CWT | 2458.13 | 140 | S |
| 61242 | 4316 | 2 | 2 | STEER | 990 | 429.5 | CWT | 4252.05 | 151 | S |
| 61243 | 4592 | 4 | 4 | STEER | 2885 | 372.25 | CWT | 10739.4 | 122 | S |
| 61244 | 1886 | 4 | 4 | HEIFER | 1900 | 378.75 | CWT | 7196.25 | 104 | S |
| 61245 | 3730 | 2 | 2 | HEIFER | 985 | 382.5 | CWT | 3767.63 | 52 | S |
| 61246 | 3137 | 1 | 1 | HEIFER | 695 | 337 | CWT | 2342.15 | 140 | S |
| 61247 | 2906 | 1 | 1 | STEER | 750 | 366.75 | CWT | 2750.63 | 90 | S |
| 61248 | 2037 | 2 | 2 | HEIFER | 1105 | 369 | CWT | 4077.45 | 90 | S |
| 61249 | 3961 | 7 | 7 | STEER | 5130 | 372 | CWT | 19083.6 | 18 | S |
| 61250 | 2302 | 2 | 2 | HEIFER | 945 | 384 | CWT | 3628.8 | 81 | S |
| 61251 | 3247 | 4 | 4 | HEIFER | 1730 | 388 | CWT |   |   | PO |
| 61252 | 3961 | 7 | 7 | BULL CALF | 3050 | 401.5 | CWT | 12245.8 | 151 | S |
| 61253 | 1251 | 7 | 7 | STEER | 3310 | 415 | CWT | 13736.5 | 140 | S |
| 61254 | 2150 | 2 | 2 | STEER | 1000 | 409.5 | CWT | 4095 | 90 | S |
| 61255 | 4837 | 5 | 5 | BULL CALF | 2305 | 433.5 | CWT | 9992.18 | 90 | S |
| 61256 | 1103 | 8 | 8 | BULL CALF | 5990 | 375.5 | CWT | 22492.5 | 151 | S |
| 61257 | 2369 | 3 | 3 | BULL CALF | 1405 | 420.5 | CWT | 5908.03 | 77 | S |
| 61258 | 2482 | 7 | 7 | STEER | 3900 | 405 | CWT | 15795 | 151 | S |
| 61259 | 1136 | 9 | 9 | HEIFER | 4365 | 390 | CWT | 17023.5 | 81 | S |
| 61260 | 1123 | 2 | 2 | HEIFER | 1415 | 341 | CWT | 4825.15 | 63 | S |
| 61261 | 4041 | 1 | 1 | HEIFER | 710 | 330.5 | CWT | 2346.55 | 60 | S |
| 61262 | 1452 | 9 | 9 | STEER | 4525 | 427.5 | CWT | 19344.4 | 118 | S |

… (332 more rows in the original file)

**Sheet: RS tickets**

| Ticket | Time | Check-in | Consignor | Class | Head | Units | Weight | Price | Price basis | Gross | Buyer | Status | Nights on feed | Vet charge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61204 | 10:04:26 | 8951 | 1754 | Baby calf | 1 | 1 | 105 | 820 | per unit | 820 | 12 | Sold | 0 | 0 |
| 61205 | 10:05:31 | 8823 | 2364 | Baby calf | 1 | 1 | 135 | 885 | per unit | 885 | 44 | Sold | 0 | 0 |
| 61206 | 10:05:56 | 8839 | 1857 | Baby calf | 1 | 1 | 85 | 800 | per unit | 800 | 118 | Sold | 0 | 0 |
| 61207 | 10:06:45 | 8903 | 3295 | Baby calf | 1 | 1 | 120 | 720 | per unit | 720 | 140 | Sold | 0 | 0 |
| 61208 | 10:07:55 | 8956 | 4013 | Baby calf | 1 | 1 | 100 | 685 | per unit | 685 | 140 | Sold | 0 | 0 |
| 61209 | 10:08:37 | 8885 | 2511 | Baby calf | 1 | 1 | 125 | 785 | per unit | 785 | 52 | Sold | 0 | 0 |
| 61210 | 10:09:34 | 8885 | 2511 | Baby calf | 1 | 1 | 110 | 565 | per unit | 565 | 52 | Sold | 0 | 0 |
| 61211 | 10:10:07 | 8811 | 1515 | Baby calf | 1 | 1 | 125 | 610 | per unit | 610 | 122 | Sold | 0 | 0 |
| 61212 | 10:10:45 | 8930 | 4288 | Baby calf | 1 | 1 | 140 | 880 | per unit | 880 | 27 | Sold | 0 | 0 |
| 61213 | 10:11:38 | 8843 | 3663 | Baby calf | 1 | 1 | 110 | 1110 | per unit | 1110 | 81 | Sold | 0 | 0 |
| 61214 | 10:12:39 | 8920 | 2037 | Baby calf | 1 | 1 | 95 | 585 | per unit | 585 | 166 | Sold | 0 | 0 |
| 61215 | 10:13:42 | 8859 | 1492 | Baby calf | 1 | 1 | 95 | 905 | per unit | 905 | 140 | Sold | 0 | 0 |
| 61216 | 10:14:36 | 8837 | 2689 | Baby calf | 1 | 1 | 115 | 1020 | per unit | 1020 | 60 | Sold | 0 | 0 |
| 61217 | 10:15:30 | 8862 | 1702 | Baby calf | 1 | 1 | 140 | 1070 | per unit | 1070 | 60 | Sold | 0 | 0 |
| 61218 | 10:16:12 | 8825 | 4004 | Baby calf | 1 | 1 | 110 | 555 | per unit | 555 | 140 | Sold | 0 | 0 |
| 61219 | 10:16:55 | 8904 | 2510 | Baby calf | 1 | 1 | 125 | 700 | per unit | 700 | 118 | Sold | 0 | 0 |
| 61220 | 10:17:31 | 8967 | 4357 | Baby calf | 1 | 1 | 105 | 790 | per unit | 790 | 27 | Sold | 0 | 0 |
| 61221 | 10:18:06 | 8840 | 1857 | Baby calf | 1 | 1 | 105 | 570 | per unit | 0 |   | Passed out | 0 | 0 |
| 61222 | 10:18:35 | 8818 | 2759 | Baby calf | 1 | 1 | 130 | 905 | per unit | 905 | 90 | Sold | 0 | 0 |
| 61223 | 10:19:26 | 8932 | 3092 | Baby calf | 1 | 1 | 110 | 650 | per unit | 0 |   | Passed out | 0 | 0 |
| 61224 | 10:20:29 | 8896 | 1123 | Baby calf | 1 | 1 | 100 | 860 | per unit | 860 | 18 | Sold | 0 | 0 |
| 61225 | 10:21:15 | 8871 | 3097 | Baby calf | 1 | 1 | 130 | 910 | per unit | 910 | 27 | Sold | 0 | 0 |
| 61226 | 10:22:27 | 8831 | 1218 | Baby calf | 1 | 1 | 90 | 1035 | per unit | 1035 | 122 | Sold | 0 | 0 |
| 61227 | 10:23:13 | 8806 | 1781 | Baby calf | 1 | 1 | 120 | 625 | per unit | 625 | 63 | Sold | 0 | 0 |
| 61228 | 10:24:22 | 8929 | 2977 | Baby calf | 1 | 1 | 125 | 805 | per unit | 805 | 140 | Sold | 0 | 0 |
| 61229 | 10:25:18 | 8916 | 2160 | Baby calf | 1 | 1 | 115 | 755 | per unit | 755 | 12 | Sold | 0 | 0 |
| 61230 | 10:25:53 | 8919 | 3449 | Baby calf | 1 | 1 | 130 | 655 | per unit | 655 | 63 | Sold | 0 | 0 |
| 61231 | 10:26:24 | 8968 | 4545 | Baby calf | 1 | 1 | 100 | 1010 | per unit | 1010 | 140 | Sold | 0 | 0 |
| 61232 | 10:27:07 | 8875 | 1635 | Baby calf | 1 | 1 | 95 | 790 | per unit | 790 | 81 | Sold | 0 | 0 |
| 61233 | 10:27:43 | 8955 | 2528 | Baby calf | 1 | 1 | 140 | 910 | per unit | 910 | 52 | Sold | 0 | 0 |
| 61234 | 10:28:12 | 8823 | 2364 | Baby calf | 1 | 1 | 90 | 855 | per unit | 0 |   | Passed out | 0 | 0 |
| 61235 | 10:29:18 | 8894 | 1194 | Baby calf | 1 | 1 | 105 | 1065 | per unit | 1065 | 118 | Sold | 0 | 0 |
| 61236 | 10:30:13 | 8898 | 2585 | Baby calf | 1 | 1 | 115 | 640 | per unit | 640 | 166 | Sold | 0 | 0 |
| 61237 | 10:30:50 | 8951 | 1754 | Baby calf | 1 | 1 | 115 | 860 | per unit | 860 | 31 | Sold | 0 | 0 |
| 61238 | 10:31:17 | 8952 | 4310 | Baby calf | 1 | 1 | 100 | 850 | per unit | 850 | 118 | Sold | 0 | 0 |
| 61239 | 10:32:29 | 8871 | 3097 | Baby calf | 1 | 1 | 100 | 1140 | per unit | 1140 | 118 | Sold | 0 | 0 |
| 61240 | 10:33:07 | 8876 | 4729 | Heifer | 6 | 6 | 3840 | 349.5 | per cwt | 13420.8 | 81 | Sold | 0 | 0 |
| 61241 | 10:34:18 | 8847 | 1079 | Bull calf | 1 | 1 | 690 | 356.25 | per cwt | 2458.13 | 140 | Sold | 0 | 0 |
| 61242 | 10:35:24 | 8913 | 4316 | Steer | 2 | 2 | 990 | 429.5 | per cwt | 4252.05 | 151 | Sold | 0 | 0 |
| 61243 | 10:36:26 | 8849 | 4592 | Steer | 4 | 4 | 2885 | 372.25 | per cwt | 10739.4 | 122 | Sold | 2 | 0 |
| 61244 | 10:37:07 | 8960 | 1886 | Heifer | 4 | 4 | 1900 | 378.75 | per cwt | 7196.25 | 104 | Sold | 1 | 0 |
| 61245 | 10:38:19 | 8848 | 3730 | Heifer | 2 | 2 | 985 | 382.5 | per cwt | 3767.63 | 52 | Sold | 0 | 0 |
| 61246 | 10:39:30 | 8874 | 3137 | Heifer | 1 | 1 | 695 | 337 | per cwt | 2342.15 | 140 | Sold | 2 | 0 |
| 61247 | 10:40:33 | 8829 | 2906 | Steer | 1 | 1 | 750 | 366.75 | per cwt | 2750.63 | 90 | Sold | 0 | 0 |
| 61248 | 10:41:08 | 8920 | 2037 | Heifer | 2 | 2 | 1105 | 369 | per cwt | 4077.45 | 90 | Sold | 0 | 0 |
| 61249 | 10:41:51 | 8936 | 3961 | Steer | 7 | 7 | 5130 | 372 | per cwt | 19083.6 | 18 | Sold | 0 | 0 |
| 61250 | 10:42:16 | 8887 | 2302 | Heifer | 2 | 2 | 945 | 384 | per cwt | 3628.8 | 81 | Sold | 1 | 0 |
| 61251 | 10:43:00 | 8832 | 3247 | Heifer | 4 | 4 | 1730 | 388 | per cwt | 0 |   | Passed out | 1 | 0 |
| 61252 | 10:44:07 | 8935 | 3961 | Bull calf | 7 | 7 | 3050 | 401.5 | per cwt | 12245.8 | 151 | Sold | 0 | 0 |
| 61253 | 10:45:11 | 8908 | 1251 | Steer | 7 | 7 | 3310 | 415 | per cwt | 13736.5 | 140 | Sold | 2 | 0 |
| 61254 | 10:46:07 | 8846 | 2150 | Steer | 2 | 2 | 1000 | 409.5 | per cwt | 4095 | 90 | Sold | 0 | 0 |
| 61255 | 10:46:35 | 8817 | 4837 | Bull calf | 5 | 5 | 2305 | 433.5 | per cwt | 9992.18 | 90 | Sold | 0 | 0 |
| 61256 | 10:47:24 | 8866 | 1103 | Bull calf | 8 | 8 | 5990 | 375.5 | per cwt | 22492.5 | 151 | Sold | 0 | 0 |
| 61257 | 10:48:25 | 8836 | 2369 | Bull calf | 3 | 3 | 1405 | 420.5 | per cwt | 5908.03 | 77 | Sold | 2 | 0 |
| 61258 | 10:49:33 | 8888 | 2482 | Steer | 7 | 7 | 3900 | 405 | per cwt | 15795 | 151 | Sold | 0 | 0 |
| 61259 | 10:50:37 | 8892 | 1136 | Heifer | 9 | 9 | 4365 | 390 | per cwt | 17023.5 | 81 | Sold | 0 | 0 |
| 61260 | 10:51:23 | 8896 | 1123 | Heifer | 2 | 2 | 1415 | 341 | per cwt | 4825.15 | 63 | Sold | 0 | 0 |
| 61261 | 10:52:09 | 8940 | 4041 | Heifer | 1 | 1 | 710 | 330.5 | per cwt | 2346.55 | 60 | Sold | 0 | 0 |
| 61262 | 10:52:58 | 8841 | 1452 | Steer | 9 | 9 | 4525 | 427.5 | per cwt | 19344.4 | 118 | Sold | 0 | 0 |

… (332 more rows in the original file)

**Sheet: Scale log**

| TIME | TKT | LB | UNIT | ST |
|---|---|---|---|---|
| 10:04:26 | 61204 | 105 | lb | OK |
| 10:05:31 | 61205 | 135 | lb | OK |
| 10:05:56 | 61206 | 85 | lb | OK |
| 10:06:45 | 61207 | 120 | lb | OK |
| 10:07:55 | 61208 | 100 | lb | OK |
| 10:08:37 | 61209 | 125 | lb | OK |
| 10:09:34 | 61210 | 110 | lb | OK |
| 10:10:07 | 61211 | 125 | lb | OK |
| 10:10:45 | 61212 | 140 | lb | OK |
| 10:11:38 | 61213 | 110 | lb | OK |
| 10:12:39 | 61214 | 95 | lb | OK |
| 10:13:42 | 61215 | 95 | lb | OK |
| 10:14:36 | 61216 | 115 | lb | OK |
| 10:15:30 | 61217 | 140 | lb | OK |
| 10:16:12 | 61218 | 110 | lb | OK |
| 10:16:55 | 61219 | 125 | lb | OK |
| 10:17:31 | 61220 | 105 | lb | OK |
| 10:18:06 | 61221 | 105 | lb | OK |
| 10:18:35 | 61222 | 130 | lb | OK |
| 10:19:26 | 61223 | 110 | lb | OK |
| 10:20:29 | 61224 | 100 | lb | OK |
| 10:21:15 | 61225 | 130 | lb | OK |
| 10:22:27 | 61226 | 90 | lb | OK |
| 10:23:13 | 61227 | 120 | lb | OK |
| 10:24:22 | 61228 | 125 | lb | OK |
| 10:25:18 | 61229 | 115 | lb | OK |
| 10:25:53 | 61230 | 130 | lb | OK |
| 10:26:24 | 61231 | 100 | lb | OK |
| 10:27:07 | 61232 | 95 | lb | OK |
| 10:27:43 | 61233 | 140 | lb | OK |
| 10:28:12 | 61234 | 90 | lb | OK |
| 10:29:18 | 61235 | 105 | lb | OK |
| 10:30:13 | 61236 | 115 | lb | OK |
| 10:30:50 | 61237 | 115 | lb | OK |
| 10:31:17 | 61238 | 100 | lb | OK |
| 10:32:29 | 61239 | 100 | lb | OK |
| 10:33:07 | 61240 | 3840 | lb | OK |
| 10:34:18 | 61241 | 690 | lb | OK |
| 10:35:24 | 61242 | 990 | lb | OK |
| 10:36:26 | 61243 | 2885 | lb | OK |
| 10:37:07 | 61244 | 1900 | lb | OK |
| 10:38:19 | 61245 | 985 | lb | OK |
| 10:39:30 | 61246 | 695 | lb | OK |
| 10:40:33 | 61247 | 750 | lb | OK |
| 10:41:08 | 61248 | 1105 | lb | OK |
| 10:41:51 | 61249 | 5130 | lb | OK |
| 10:42:16 | 61250 | 945 | lb | OK |
| 10:43:00 | 61251 | 1730 | lb | OK |
| 10:44:07 | 61252 | 3050 | lb | OK |
| 10:45:11 | 61253 | 3310 | lb | OK |
| 10:46:07 | 61254 | 1000 | lb | OK |
| 10:46:35 | 61255 | 2305 | lb | OK |
| 10:47:24 | 61256 | 5990 | lb | OK |
| 10:48:25 | 61257 | 1405 | lb | OK |
| 10:49:33 | 61258 | 3900 | lb | OK |
| 10:50:37 | 61259 | 4365 | lb | OK |
| 10:51:23 | 61260 | 1415 | lb | OK |
| 10:52:09 | 61261 | 710 | lb | OK |
| 10:52:58 | 61262 | 4525 | lb | OK |

… (287 more rows in the original file)

## ringside\_git\_log\_since\_2026-04-16.txt

[Open the file](inputs/ringside_git_log_since_2026-04-16.txt) · text, 12 KB

```
$ git log --since=2026-04-16 --name-only --decorate

commit a7f9bb25379f47897fbff473ed7e363fd1d699f9
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Wed May 27 11:13:00 2026 -0500

    RS-215 Lot transfer after invoice printed

src/Printing/CheckPrinter.cs

commit f6ee297a085c3326f691a110c7bc08aa4dfe448e
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Wed May 27 10:57:00 2026 -0500

    RS-210 Help search

docs/help/index.md

commit 8915d887a6ca7cbeda82e8a8c3dd96e628c10151
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Wed May 27 09:04:00 2026 -0500

    RS-211 Cash receipt ticket for walk-in buyers

src/Invoicing/BuyerInvoice.cs

commit 20d220c7f97163e59fc8a22dcbb2d4b26ddbaa38 (tag: v0.9.5)
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Tue May 26 17:31:00 2026 -0500

    Build 0.9.5

Directory.Build.props

commit d03caa575b8cb401f81d7053432ed7d03ee514e6
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue May 26 14:36:00 2026 -0500

    RS-213 Load-out list sorts by pen

src/Reports/ReportRunner.cs

commit dfa6768753f6ee7869fd3e74468c37e3f56dae87
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Tue May 26 14:25:00 2026 -0500

    RS-203 Positive pay file format for bank

src/Ledger/CustodialPoster.cs

commit d409b850c5108ec12f78da1c483e7393ae438fa0
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue May 26 13:52:00 2026 -0500

    RS-199 Buyer list export

src/Reports/ReportRunner.cs

commit 8f4bb4e139c33650f8bc52b3a658279f083e663c
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Tue May 26 12:19:00 2026 -0500

    RS-205 Query plan for recap report

db/indexes.sql

commit 957efd8484e2115ece219243cac9e2271be55ce9
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Tue May 26 11:14:00 2026 -0500

    RS-214 Barn server disk alerts

db/indexes.sql

commit 8599538f189e781f67644aa35f3327f1dbe31439
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Thu May 21 16:38:00 2026 -0500

    RS-197 Check-in slip pen number size

src/CheckIn/CheckInSlip.cs

commit fc1a5042ae6efabe9804cc600545a6ac453dc787
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Thu May 21 12:56:00 2026 -0500

    RS-195 Deposit report cash subtotal

src/Reports/ReportRunner.cs

commit 5e17849cd9a1bca7db72badc89b14849b17121db
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Thu May 21 11:52:00 2026 -0500

    RS-178 Receivables import: credit memos

migrate/Loader.cs

commit 9726a35beb7aeced8054808f7a5bb9bd0bef0780
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Wed May 20 14:32:00 2026 -0500

    RS-193 Custodial account bank export

src/Ledger/CustodialPoster.cs

commit ab7de25762fe06de528e44961a53b1d1fe4a1ab2
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Tue May 19 16:11:00 2026 -0500

    RS-196 Invoice PDF for emailed buyers

src/Invoicing/BuyerInvoice.cs

commit e35160e17fa0575ba87cd16332950621fe6c1cd2
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue May 19 10:56:00 2026 -0500

    RS-188 Recap header logo

src/Reports/ReportRunner.cs

commit fac74fc5327ded2f055c201506836b2ea1b9096c
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Mon May 18 10:00:00 2026 -0500

    RS-200 Help page: buyer invoices

docs/help/index.md

commit 53029036024ff557a8dde363187584e824e663f7
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Mon May 18 09:10:00 2026 -0500

    RS-187 Custodial ledger daily tie-out

src/Settlement/SettlementBuilder.cs

commit c3ca060a0c7ab0eb4a371daa46458033baecec00
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Fri May 15 14:41:00 2026 -0500

    RS-183 Print server fallback

src/Core/SaleDay.cs

commit 5e650d1f632e35c489a056dbaa3cc8c9a55ef7bb
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Thu May 14 16:55:00 2026 -0500

    RS-185 Compare sheet drops pass-outs

tests/compare/Compare.cs

commit d848f9ff8a76a87abd7bcbdcc67f5c2799fd0699
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Thu May 14 16:44:00 2026 -0500

    RS-181 Lien import for new table

migrate/Loader.cs

commit 28a561ed056bd2995a612c467546a9c1552d4dcb
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Thu May 14 16:14:00 2026 -0500

    RS-177 Aging report column order

src/Reports/ReportRunner.cs

commit 912b16dd871e5c5c96aed63e69927681b8ca38f2
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Wed May 13 15:33:00 2026 -0500

    RS-175 Version number on login screen

docs/help/index.md

commit b3f214f46680dc5d6705492c48118788add64c80
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Wed May 13 15:04:00 2026 -0500

    RS-180 Post settlement to custodial ledger

src/Settlement/SettlementBuilder.cs

commit cf1a37def7a2d832b5a2cbf4fac0c6f00f125aa1
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Wed May 13 13:32:00 2026 -0500

    RS-176 Two ring clerks editing same ticket

src/Ring/RingEntry.razor

commit 48357a381a884c93d5c4f749df72aa8c95ca6853
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Wed May 13 10:20:00 2026 -0500

    RS-179 Help page: day-end

docs/help/index.md

commit 44096ebdad617d692492d4057ae9b0b7625179c7 (tag: v0.9.4)
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Tue May 12 17:02:00 2026 -0500

    Build 0.9.4

Directory.Build.props

commit fa365635e79104e7764291fed0863a9cb05caa44
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Tue May 12 14:33:00 2026 -0500

    RS-163 Migration re-run leaves orphans

migrate/Loader.cs

commit 85e427a88acba8e15856a89a1b0c48abfec1a01b
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Tue May 12 13:06:00 2026 -0500

    RS-174 Manual weight override with reason

src/Scale/IndicatorPort.cs

commit 0006320a8c119be300df77252c696c395d5ebe2e
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue May 12 12:42:00 2026 -0500

    RS-172 Report runs twice on double click

src/Reports/ReportRunner.cs

commit 66db304c8b98a07b3cf59cf4985446293d2f22e8
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Mon May 11 13:51:00 2026 -0500

    RS-162 Round ticket gross half cents up

    Math.Round(x, 2) was rounding to even. Use MidpointRounding.AwayFromZero.

src/Settlement/TicketGross.cs
tests/Settlement/TicketGrossTests.cs

commit cb6ea1da53e3b67b03d16c108ce864b2fe8b496d
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Mon May 11 11:46:00 2026 -0500

    RS-171 Settlement export for custodial ledger

src/Settlement/SettlementBuilder.cs

commit 76ecea8f4d385c11f72e3fef37542fa033281cd5
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Fri May 8 15:17:00 2026 -0500

    Migration 0047: split consignor_lien out of consignor

    One consignor can have several liens. Drops lien_* columns from consignor.

db/migrations/0047_split_consignor_lien.sql
src/Settlement/LienLookup.cs
migrate/ConsignorMap.cs

commit 43a2d50bda0b851ca892d1f8d344fad42524e47b
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Fri May 8 15:02:00 2026 -0500

    RS-169 Scale indicator drops first character

src/Scale/IndicatorPort.cs

commit 67a41cf05523ce38c9257ccf66cbf8714ad930e3
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Thu May 7 13:56:00 2026 -0500

    RS-170 Check-in slip extra blank page

src/CheckIn/CheckInSlip.cs

commit d3b439e67e465317549bc75b24598e216eb711c2
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Thu May 7 09:34:00 2026 -0500

    RS-168 Load-out signature line

src/Reports/ReportRunner.cs

commit 873c5b2be8449fe930ad5339d32c2fddc92e1796
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Wed May 6 14:36:00 2026 -0500

    RS-166 Weight capture from scale indicator

src/Scale/IndicatorPort.cs

commit b35ed91093420df480f154cdf76d28fbbc251f26 (tag: v0.9.3)
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Tue May 5 17:20:00 2026 -0500

    Build 0.9.3

Directory.Build.props

commit b0d67ea95e68fdac3e69e7e912a6a4b25e563b41
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Tue May 5 16:40:00 2026 -0500

    RS-158 Commission break $40,000 from 2026-05-01 (CO-4)

src/Settlement/CommissionRule.cs
db/seed/rate_table.sql
tests/Settlement/CommissionRuleTests.cs

commit 09a9f9df6009e7c37bb2f25d90ad67000afe2184
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Tue May 5 15:46:00 2026 -0500

    RS-164 Lien table split, move to own table

migrate/Loader.cs

commit 3f25e6cff7bae9605e363171e40129ddabad3339
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue May 5 12:49:00 2026 -0500

    RS-165 Load-out list

src/Reports/ReportRunner.cs

commit c76d2e12bb5742fcc9f9cf6285b771bfdd0f7299
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Mon May 4 11:48:00 2026 -0500

    RS-167 Help page: pass-outs

docs/help/index.md

commit 8fcd4f0dc4961836e9c1a75e3c252ace0e07954b
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Mon May 4 11:27:00 2026 -0500

    RS-161 Pass-out button

src/Ring/RingEntry.razor

commit 321360f2fd6077cb188b82435d9393e33084ff50
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Thu Apr 30 14:00:00 2026 -0500

    RS-160 Buyer contact fields

src/Reports/ReportRunner.cs

commit b32e3e5f65f75b48af20f9d4a134ce12c9df7f7e
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Thu Apr 30 12:41:00 2026 -0500

    RS-159 Test data set from March sale

tests/compare/Compare.cs

commit d4ae975a4bb812482e490e51eed48366c2ad996f
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Thu Apr 30 11:20:00 2026 -0500

    RS-158 Read commission break from rate table by effective date

src/Settlement/CommissionRule.cs
src/Core/RateTable.cs

commit 3814e2189642b8416de7a3cda9a263c116349df9
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Thu Apr 30 11:01:00 2026 -0500

    RS-152 Release packaging

src/Core/SaleDay.cs

commit 8e656fc64460499bc0049d5ab9df40dafa04c872
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Thu Apr 30 09:43:00 2026 -0500

    RS-157 Index on ticket table by sale

migrate/Loader.cs

commit 9c3eda042880dbfdbc85d620f3c0546727e56430
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Wed Apr 29 15:14:00 2026 -0500

    RS-150 Check-in slip shows wrong date after midnight

src/CheckIn/CheckInSlip.cs

commit 55a5f3dfed6dbe872f8f4f42fb748fcc292220e8 (tag: v0.9.2)
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Tue Apr 28 17:12:00 2026 -0500

    Build 0.9.2

Directory.Build.props

commit a9481b1bb7634230cc8a891b371b230620b57a0e
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue Apr 28 13:22:00 2026 -0500

    RS-153 Accounts receivable aging

src/Reports/ReportRunner.cs

commit 7365821321f4269aaf90658021066c3d207569c0
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Tue Apr 28 12:24:00 2026 -0500

    RS-154 Ticket number gaps report

src/Core/SaleDay.cs

commit a1b920e6cd78c457701c12ed545f018f8015a9bd
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Fri Apr 24 13:06:00 2026 -0500

    RS-156 Session timeout too short at ring

src/Ring/RingEntry.razor

commit 9e22576ec27dd5c852cc4b53645bcf540e78cb34
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Wed Apr 22 13:57:00 2026 -0500

    RS-151 Transfer deduction to buyer account

src/Settlement/SettlementBuilder.cs

commit 5113fd8acb7ec230950d726bcda0fb8e074a7915
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Tue Apr 21 14:07:00 2026 -0500

    RS-147 Migration log readable by office

migrate/Loader.cs

commit 4a0aa2e1d1fd8161345eb59b80f7c908153344f3
Author: Patrick Lee <patrick@kickapooprairie.com>
Date:   Tue Apr 21 12:10:00 2026 -0500

    RS-143 Settlement header shows sale number twice

src/Settlement/SettlementBuilder.cs
src/Settlement/Deductions.cs

commit 0e74bc8036a30d31996f5f6b3438d247ffb44591
Author: Nadia Edwards <nadia@kickapooprairie.com>
Date:   Tue Apr 21 10:28:00 2026 -0500

    RS-148 Vet work list for back pens

src/Reports/ReportRunner.cs

commit e1ddec08e0d3ee45511e5bd12d9e33a5d8ad3965 (tag: v0.9.1)
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Mon Apr 20 17:05:00 2026 -0500

    Build 0.9.1

Directory.Build.props

commit c7adedb23472c853cd30d283054906f64a945336
Author: Josiah Stevens <josiah@kickapooprairie.com>
Date:   Mon Apr 20 10:31:00 2026 -0500

    RS-137 Sale close locks rates

src/Settlement/SettlementBuilder.cs

commit ff8cfeae3fb0f28a9ffecf1b5f2c604880f199d9
Author: Liam Knight <liam@kickapooprairie.com>
Date:   Mon Apr 20 09:48:00 2026 -0500

    RS-149 Parallel sale keying checklist

tests/compare/Compare.cs

commit e57c71e487abec334c8bba5b4f56d45d1f38e7ab
Author: Lars Choi <lars@kickapooprairie.com>
Date:   Thu Apr 16 15:02:00 2026 -0500

    RS-134 Inactive consignor flag

migrate/Loader.cs
```

## status\_report\_2026-04-30.docx

[Open the file](inputs/status_report_2026-04-30.docx) · Word document, 37 KB

#### Ringside status report: April 2026

To: Bruce Rivera and the board, Osage Fork Livestock Auction  
From: Josiah Stevens, Kickapoo Prairie Software  
Date: April 30, 2026

##### Where we are

The project is on schedule for the first live sale on June 17, 2026. We have closed 149 of 162 items on our list, or 92 percent. The records have been moved and tie out, and the two parallel sales we have run so far show the gap closing quickly.

| **Work**                      | **Status** | **Notes**                                                                               |
|-------------------------------|------------|-----------------------------------------------------------------------------------------|
| First live sale June 17       | Green      | On schedule                                                                             |
| Records moved from MarketHand | Green      | Complete. Moved and tied out April 23, \$412,886.14 in open buyer balances to the penny |
| Parallel sales                | Green      | April 22: 41 settlements did not match. April 29: 14                                    |
| Speed                         | Green      | Complete. Average save 0.41 seconds in our office                                       |
| Backup and restore            | Green      | Complete. April 9, under three hours                                                    |
| Training                      | Green      | Starts in May                                                                           |
| Barn network                  | Yellow     | Due April 15, now expected the first week of May                                        |

##### Done in April

- Builds 0.9.1 and 0.9.2 installed at the barn

- First two parallel sales

- Records moved from MarketHand

- Buyer list and load-out list

- Portal login, sale list and invoice view (CO-2)

##### Next month

- Set the last three stations when the network is in

- Commission break for the May 1 tariff (CO-4)

- A parallel sale every Wednesday

- Training for ring clerks and back office

##### Fees

| **Item**                              | **Amount** | **Billed and paid** |
|---------------------------------------|------------|---------------------|
| Contract                              | \$64,000   | \$41,600            |
| CO-1 Scale indicator at back pens     | \$2,400    | \$2,400             |
| CO-2 Buyer portal                     | \$6,800    | \$3,400             |
| Total approved                        | \$73,200   | \$47,400            |
| CO-4 Commission break, not yet signed | \$3,750    |                     |

##### Decisions needed

None this month.

## summer\_calendar\_2026.xlsx

[Open the file](inputs/summer_calendar_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Barn sales**

| Date | Day | Sale | Note |
|---|---|---|---|
| 2026-05-27 | Wed | Regular |   |
| 2026-06-03 | Wed | Regular |   |
| 2026-06-10 | Wed | Regular |   |
| 2026-06-17 | Wed | Regular |   |
| 2026-06-24 | Wed | Regular |   |
| 2026-07-01 | Wed | No sale | Week of the Fourth |
| 2026-07-08 | Wed | Regular |   |
| 2026-07-15 | Wed | Regular |   |
| 2026-07-22 | Wed | Regular |   |
| 2026-07-29 | Wed | Regular |   |
| 2026-08-05 | Wed | Regular |   |
| 2026-08-12 | Wed | Special | Anniversary feeder special, 2,500 head consigned early |
| 2026-08-19 | Wed | Regular |   |
| 2026-08-26 | Wed | Regular |   |
| 2026-09-02 | Wed | Regular |   |
| 2026-09-09 | Wed | No sale | Week of Labor Day |
| 2026-09-16 | Wed | Regular |   |
| 2026-09-23 | Wed | Special | Fall cow and bull special |
| 2026-09-30 | Wed | Regular |   |

**Sheet: Barn dates**

| Date | What |
|---|---|
| 2026-06-02 | Board meeting, 7 pm, sale barn cafe |
| 2026-06-30 | End of fiscal year |
| 2026-07-07 | Board meeting |
| 2026-08-04 | Board meeting |
| 2026-09-01 | Board meeting |

**Sheet: KPS time off**

| Who | First day out | Back | Note |
|---|---|---|---|
| Josiah Stevens | 2026-05-18 | 2026-06-29 |   |
| Patrick Lee | 2026-06-12 | 2026-06-16 |   |
| Lars Choi |   |   | Tue and Thu only, as always |
| Julia Sims | 2026-06-22 | 2026-06-26 |   |
| Office closed | 2026-07-03 | 2026-07-06 |   |

## tariff\_effective\_2026-05-01.pdf

[Open the file](inputs/tariff_effective_2026-05-01.pdf) · PDF, 3 KB

```
OSAGE FORK LIVESTOCK AUCTION, INC.
Marshfield, Missouri
SCHEDULE OF CHARGES
Effective May 1, 2026
1
Commission
3.00% of a consignor's gross for the sale day up to $40,000, and 2.25% on
the part over $40,000. All cattle sold under one consignor number on one
sale day are added together. Minimum $20.00 per consignor with cattle
sold.
2
Yardage
$3.50 per head. Calves under 200 pounds, $1.75. A cow with calf at side is
one yardage charge of $3.50 for the pair.
3
Feed
$2.00 per head for each night on feed. A pair is fed as one.
4
Insurance
$0.15 per $100 of the consignor's gross.
5
Beef checkoff
$1.00 per head sold, as required by law. A pair is two head.
6
Vet work
Preg check $6.00 per head when ordered. Other work at the veterinarian's
charge.
7
Passed out cattle
$8.00 per head, plus yardage and feed. No commission, insurance or
checkoff on cattle passed out.
Each charge is figured on the settlement to the nearest cent. A half cent goes up.
Sale every Wednesday, 10:00 a.m. Cattle received from noon Monday.
This schedule replaces the schedule of January 1, 2024. Adopted by the board April 23, 2026.
Bruce Rivera, General Manager
```

## time\_entries\_2025-11\_to\_2026-05-27.csv

[Open the file](inputs/time_entries_2025-11_to_2026-05-27.csv) · CSV table, 49 KB

| Date | Person | Client | Issue | Hours | Note |
|---|---|---|---|---|---|
| 2025-11-03 | Josiah Stevens | OFLA | RS-1 | 2.75 |   |
| 2025-11-03 | Josiah Stevens | OFLA |   | 0.5 | Monday check-in |
| 2025-11-03 | Josiah Stevens | INTERNAL |   | 2.5 |   |
| 2025-11-03 | Liam Knight | OFLA | RS-6 | 2.25 |   |
| 2025-11-03 | Liam Knight | OFLA |   | 0.5 | Monday check-in |
| 2025-11-03 | Nadia Edwards | OFLA |   | 0.5 | Monday check-in |
| 2025-11-03 | Nadia Edwards | SUPPORT |   | 6 |   |
| 2025-11-03 | Patrick Lee | OFLA | RS-2 | 6.25 | code |
| 2025-11-03 | Patrick Lee | OFLA |   | 0.5 | Monday check-in |
| 2025-11-04 | Josiah Stevens | OFLA | RS-1 | 3.0 | code |
| 2025-11-04 | Josiah Stevens | OFLA |   | 1 | status |
| 2025-11-04 | Josiah Stevens | INTERNAL |   | 2 |   |
| 2025-11-04 | Lars Choi | OFLA | RS-10 | 4.5 | code |
| 2025-11-04 | Liam Knight | SUPPORT |   | 5 | phones |
| 2025-11-04 | Nadia Edwards | OFLA | RS-4 | 4.5 | fix from sale day |
| 2025-11-04 | Patrick Lee | OFLA | RS-2 | 5.75 | code |
| 2025-11-05 | Josiah Stevens | OFLA | RS-1 | 0.5 | testing |
| 2025-11-05 | Josiah Stevens | OFLA | RS-14 | 2.5 | fix from sale day |
| 2025-11-05 | Josiah Stevens | INTERNAL |   | 2 |   |
| 2025-11-05 | Liam Knight | OFLA | RS-6 | 2.0 | notes |
| 2025-11-05 | Nadia Edwards | DCFC |   | 5.5 |   |
| 2025-11-05 | Patrick Lee | OFLA | RS-2 | 7.25 | notes |
| 2025-11-06 | Josiah Stevens | OFLA | RS-14 | 2.75 |   |
| 2025-11-06 | Josiah Stevens | OFLA |   | 2 | planning |
| 2025-11-06 | Josiah Stevens | INTERNAL |   | 2.5 |   |
| 2025-11-06 | Lars Choi | OFLA | RS-10 | 4.75 | testing |
| 2025-11-06 | Lars Choi | OFLA | RS-3 | 0.25 | notes |
| 2025-11-06 | Liam Knight | OFLA | RS-6 | 1.75 | notes |
| 2025-11-06 | Liam Knight | OFLA | RS-7 | 0.5 | testing |
| 2025-11-06 | Nadia Edwards | OFLA | RS-4 | 5.0 | fix from sale day |
| 2025-11-06 | Patrick Lee | DCFC |   | 6.5 | feed mill scale job |
| 2025-11-07 | Josiah Stevens | OFLA | RS-14 | 2.25 | notes |
| 2025-11-07 | Josiah Stevens | OFLA | RS-18 | 0.5 |   |
| 2025-11-07 | Josiah Stevens | INTERNAL |   | 2 |   |
| 2025-11-07 | Liam Knight | SUPPORT |   | 7 | phones |
| 2025-11-07 | Nadia Edwards | SUPPORT |   | 6.5 |   |
| 2025-11-07 | Patrick Lee | DCFC |   | 7.25 |   |
| 2025-11-10 | Josiah Stevens | OFLA | RS-18 | 2.75 |   |
| 2025-11-10 | Josiah Stevens | OFLA |   | 0.5 | Monday check-in |
| 2025-11-10 | Josiah Stevens | INTERNAL |   | 2 |   |
| 2025-11-10 | Liam Knight | OFLA | RS-7 | 2.0 |   |
| 2025-11-10 | Liam Knight | OFLA |   | 0.5 | Monday check-in |
| 2025-11-10 | Nadia Edwards | OFLA |   | 0.5 | Monday check-in |
| 2025-11-10 | Nadia Edwards | SUPPORT |   | 5.5 |   |
| 2025-11-10 | Patrick Lee | OFLA | RS-2 | 4.5 |   |
| 2025-11-10 | Patrick Lee | OFLA | RS-13 | 3.25 | rework after review |
| 2025-11-10 | Patrick Lee | OFLA |   | 0.5 | Monday check-in |
| 2025-11-11 | Josiah Stevens | OFLA | RS-18 | 3.0 | testing |
| 2025-11-11 | Josiah Stevens | OFLA |   | 1.5 | planning |
| 2025-11-11 | Josiah Stevens | INTERNAL |   | 2.5 |   |
| 2025-11-11 | Lars Choi | OFLA | RS-3 | 5.0 | testing |
| 2025-11-11 | Liam Knight | SUPPORT |   | 7 | phones |
| 2025-11-11 | Nadia Edwards | OFLA | RS-4 | 0.5 |   |
| 2025-11-11 | Nadia Edwards | OFLA | RS-20 | 4.75 |   |
| 2025-11-11 | Patrick Lee | OFLA | RS-13 | 4.5 | testing |
| 2025-11-11 | Patrick Lee | OFLA | RS-12 | 2.25 |   |
| 2025-11-12 | Josiah Stevens | OFLA | RS-18 | 3.0 | code |
| 2025-11-12 | Josiah Stevens | INTERNAL |   | 2 |   |
| 2025-11-12 | Liam Knight | OFLA | RS-7 | 2.25 |   |

… (1,030 more rows in the original file)

## tracker\_export\_2026-05-28.csv

[Open the file](inputs/tracker_export_2026-05-28.csv) · CSV table, 23 KB

| ID | Title | Type | Component | Priority | Status | Resolution | Assignee | Estimate (h) | Created | Closed | Reopened | Fixed in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-1 | Sale recap header | Feature | Core | P4 | Closed | Done | Josiah Stevens | 5 | 2025-10-15 | 2025-11-05 | 0 | 0.5 |
| RS-2 | Checkoff waived for non-producer status forms | Feature | Settlement | P4 | Closed | Done | Patrick Lee | 12 | 2025-10-15 | 2025-11-10 | 0 | 0.5 |
| RS-3 | Migration count report | Feature | Migration | P1 | Closed | Done | Lars Choi | 12 | 2025-10-15 | 2025-11-18 | 0 | 0.5 |
| RS-4 | Checkoff remittance report | Feature | Reports | P1 | Closed | Done | Nadia Edwards | 8 | 2025-10-16 | 2025-11-11 | 0 | 0.5 |
| RS-5 | Resume sale after server restart | Feature | Core | P1 | Closed | Done | Josiah Stevens | 6 | 2025-10-22 | 2025-11-17 | 0 | 0.5 |
| RS-6 | Help page: opening a sale | Task | Support | P3 | Closed | Done | Liam Knight | 6 | 2025-10-24 | 2025-11-06 | 0 | 0.5 |
| RS-7 | Typos on check-in screen | Defect | Check-in | P3 | Closed | Fixed | Liam Knight | 8 | 2025-10-24 | 2025-11-17 | 0 | 0.5 |
| RS-8 | Import consignor liens | Feature | Migration | P3 | Closed | Done | Lars Choi | 6 | 2025-10-27 | 2025-11-20 | 0 | 0.5 |
| RS-9 | Map MarketHand buyer table | Task | Migration | P3 | Closed | Done | Lars Choi | 12 | 2025-10-28 | 2025-12-04 | 0 | 0.5 |
| RS-10 | Database backup job | Feature | Database | P3 | Closed | Done | Lars Choi | 8 | 2025-10-29 | 2025-11-06 | 0 | 0.5 |
| RS-11 | Help page: settlement reprints | Task | Support | P1 | Closed | Done | Liam Knight | 6 | 2025-10-29 | 2025-11-24 | 0 | 0.5 |
| RS-12 | Pass-out fee not charged when whole lot passes out | Defect | Settlement | P3 | Closed | Fixed | Patrick Lee | 6 | 2025-10-31 | 2025-11-17 | 0 | 0.5 |
| RS-13 | Hold proceeds flag blocks check | Feature | Settlement | P3 | Closed | Done | Patrick Lee | 5 | 2025-10-31 | 2025-11-11 | 0 | 0.5 |
| RS-14 | Average price by class | Feature | Core | P2 | Closed | Done | Josiah Stevens | 6 | 2025-11-04 | 2025-11-07 | 0 | 0.5 |
| RS-15 | Vet charges carried onto settlement | Feature | Settlement | P1 | Closed | Done | Patrick Lee | 10 | 2025-11-05 | 2025-11-25 | 0 | 0.5 |
| RS-16 | Reprint settlement without new check number | Feature | Settlement | P4 | Closed | Done | Patrick Lee | 8 | 2025-11-05 | 2025-12-02 | 0 | 0.5 |
| RS-17 | Undo last ticket | Feature | Ring entry | P1 | Closed | Done | Josiah Stevens | 4 | 2025-11-05 | 2025-11-19 | 0 | 0.5 |
| RS-18 | Install script for barn server | Task | Core | P4 | Closed | Done | Josiah Stevens | 8 | 2025-11-05 | 2025-11-13 | 0 | 0.5 |
| RS-19 | Void buyer invoice and reissue | Feature | Buyer invoice | P1 | Closed | Done | Patrick Lee | 12 | 2025-11-07 | 2025-11-19 | 0 | 0.5 |
| RS-20 | Aging report skips credits | Defect | Reports | P3 | Closed | Fixed | Nadia Edwards | 10 | 2025-11-10 | 2025-11-18 | 0 | 0.5 |
| RS-21 | Deposit report | Feature | Reports | P3 | Closed | Done | Nadia Edwards | 6 | 2025-11-11 | 2025-12-04 | 0 | 0.5 |
| RS-22 | Market report weights by class | Feature | Scale | P3 | Closed | Done | Josiah Stevens | 10 | 2025-11-14 | 2025-11-25 | 0 | 0.5 |
| RS-23 | Sale recap PDF | Feature | Reports | P4 | Closed | Done | Nadia Edwards | 12 | 2025-11-14 | 2025-12-02 | 0 | 0.5 |
| RS-24 | Report filter by date range | Feature | Reports | P1 | Closed | Done | Nadia Edwards | 10 | 2025-11-14 | 2025-12-16 | 0 | 0.5 |
| RS-25 | Buyer recap by order buyer | Feature | Buyer invoice | P3 | Closed | Done | Patrick Lee | 5 | 2025-11-17 | 2025-12-15 | 0 | 0.5 |
| RS-26 | Yardage and checkoff rules | Feature | Settlement | P3 | Closed | Done | Josiah Stevens | 12 | 2025-11-17 | 2025-12-05 | 0 | 0.5 |
| RS-27 | Check print alignment on the Okidata | Feature | Printing | P1 | Closed | Done | Patrick Lee | 12 | 2025-11-17 | 2025-12-10 | 0 | 0.5 |
| RS-28 | Check-in slip print | Feature | Check-in | P2 | Closed | Done | Liam Knight | 8 | 2025-11-17 | 2025-12-17 | 0 | 0.5 |
| RS-29 | Station setup checklist | Task | Support | P3 | Closed | Done | Liam Knight | 8 | 2025-11-20 | 2025-12-04 | 1 | 0.5 |
| RS-30 | Offline queue when network drops | Defect | Core | P3 | Closed | Fixed | Josiah Stevens | 8 | 2025-11-21 | 2025-12-10 | 0 | 0.5 |
| RS-31 | Yardage for calves under 200 lb | Feature | Settlement | P3 | Closed | Done | Patrick Lee | 12 | 2025-11-21 | 2025-12-22 | 0 | 0.5 |
| RS-32 | Backup copy to second drive | Feature | Database | P4 | Closed | Done | Lars Choi | 8 | 2025-11-24 | 2025-12-11 | 0 | 0.5 |
| RS-33 | Pen card print | Feature | Reports | P2 | Closed | Done | Nadia Edwards | 12 | 2025-11-24 | 2025-12-23 | 0 | 0.5 |
| RS-34 | Partial settlement before sale close | Feature | Settlement | P1 | Closed | Done | Patrick Lee | 8 | 2025-11-26 | 2025-12-08 | 0 | 0.5 |
| RS-35 | Tab order on check-in screen | Feature | Check-in | P1 | Closed | Done | Liam Knight | 4 | 2025-11-28 | 2025-12-22 | 0 | 0.5 |
| RS-36 | Address line 2 dropped | Defect | Migration | P2 | Closed | Fixed | Lars Choi | 12 | 2025-12-01 | 2026-01-08 | 0 | 0.5 |
| RS-37 | Service account permissions | Feature | Core | P3 | Closed | Done | Josiah Stevens | 8 | 2025-12-04 | 2025-12-22 | 0 | 0.5 |
| RS-38 | Trucking deduction line | Feature | Settlement | P3 | Closed | Done | Patrick Lee | 12 | 2025-12-05 | 2025-12-29 | 0 | 0.5 |
| RS-39 | Import sale history 2019 forward | Feature | Migration | P2 | Closed | Done | Lars Choi | 6 | 2025-12-05 | 2025-12-23 | 0 | 0.5 |
| RS-40 | Migration run time over 5 hours | Feature | Migration | P3 | Closed | Done | Lars Choi | 6 | 2025-12-08 | 2025-12-18 | 0 | 0.5 |
| RS-41 | Consignor lien lookup on check-in | Feature | Settlement | P3 | Closed | Done | Josiah Stevens | 10 | 2025-12-09 | 2025-12-18 | 0 | 0.5 |
| RS-42 | Text consignors when check is ready | Idea | Core | P4 | Open |   |   |   | 2025-12-09 |   | 0 |   |
| RS-43 | Settlement data model | Feature | Settlement | P1 | Closed | Done | Josiah Stevens | 10 | 2025-12-15 | 2026-01-13 | 0 | 0.7 |
| RS-44 | Buyer invoice: agent buying for several accounts | Feature | Buyer invoice | P3 | Closed | Done | Patrick Lee | 10 | 2025-12-15 | 2026-01-05 | 0 | 0.5 |
| RS-45 | Scripted test: buyer invoice | Task | Test | P2 | Closed | Done | Liam Knight | 6 | 2025-12-16 | 2026-01-15 | 0 | 0.7 |
| RS-46 | Ring clerk screen layout | Feature | Ring entry | P3 | Closed | Done | Josiah Stevens | 5 | 2025-12-17 | 2025-12-29 | 0 | 0.5 |
| RS-47 | Receipts applied to oldest invoice first | Feature | Buyer invoice | P2 | Closed | Done | Patrick Lee | 5 | 2025-12-18 | 2026-01-12 | 1 | 0.7 |
| RS-48 | Buyer history screen | Feature | Reports | P2 | Closed | Done | Nadia Edwards | 10 | 2025-12-19 | 2026-01-06 | 1 | 0.5 |
| RS-49 | Training handout: ring clerk | Task | Support | P3 | Closed | Done | Liam Knight | 8 | 2025-12-19 | 2026-01-08 | 0 | 0.5 |
| RS-50 | Settlement print template | Feature | Settlement | P3 | Closed | Done | Josiah Stevens | 12 | 2025-12-19 | 2026-01-23 | 0 | 0.7 |
| RS-51 | Consignor search by partial name | Feature | Core | P3 | Closed | Done | Josiah Stevens | 4 | 2025-12-19 | 2026-01-02 | 0 | 0.5 |
| RS-52 | Import open receivables | Feature | Migration | P3 | Closed | Done | Lars Choi | 6 | 2025-12-26 | 2026-01-15 | 0 | 0.7 |
| RS-53 | Consignor names truncated at 20 characters | Defect | Migration | P4 | Closed | Fixed | Lars Choi | 12 | 2025-12-26 | 2026-01-22 | 0 | 0.7 |
| RS-54 | Settlement recalculates after price correction | Feature | Settlement | P3 | Closed | Done | Patrick Lee | 8 | 2025-12-26 | 2026-01-07 | 0 | 0.5 |
| RS-55 | Buyer list screen | Feature | Reports | P4 | Closed | Done | Nadia Edwards | 12 | 2025-12-29 | 2026-01-22 | 1 | 0.7 |
| RS-56 | Consignor history screen | Feature | Reports | P4 | Closed | Done | Nadia Edwards | 8 | 2025-12-30 | 2026-01-13 | 0 | 0.7 |
| RS-57 | Invoice finance charge after 10 days | Feature | Buyer invoice | P2 | Closed | Done | Patrick Lee | 8 | 2025-12-31 | 2026-01-14 | 0 | 0.7 |
| RS-58 | Help page: voiding a ticket | Task | Support | P3 | Closed | Done | Liam Knight | 8 | 2026-01-02 | 2026-01-26 | 0 | 0.7 |
| RS-59 | Buyer invoice: move lot between buyers | Feature | Buyer invoice | P3 | Closed | Done | Patrick Lee | 8 | 2026-01-07 | 2026-01-13 | 0 | 0.7 |

… (156 more rows in the original file)
