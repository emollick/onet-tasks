# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NightlyClose\_Review\_Memo.docx

[Open the file](output/NightlyClose_Review_Memo.docx) · Word document, 40 KB

**Memo**

**To:** Betty Wright **Copy:** Nadia, Ashley Cook, Bruce Washington, Nancy Wong, Scott Sandoval, Frank Abebe  
**From:** DBA **Date:** June 17, 2026  
**Subject:** Nightly Close charts v0.4: can we build from them?

#### No. Build from v0.5 instead, starting Thursday as planned

If we built v0.4 as drawn, the first night would stop the dock and the counter at all three sites before dawn. Nothing from that night would be saved. I have redrawn the charts as v0.5. Scott and Frank can start coding from those on Thursday. Going live has to wait for the tests at the end of this memo.

##### What the first night would look like on v0.4

- **From 02:00.** The counter gets errors when it looks up or charges most customers who have gear out. On Thursday June 11 that was 229 of 256 customers.

- **About 03:40 to 03:50.** The database runs out of room to record changes. Every dock scan and every checkout fails until the job has undone its own work, which is 05:15 to 05:40 at the earliest. Then the job tries again, up to three more times, into the afternoon.

- **04:00.** No pick tickets. Trucks start loading at 04:30.

- **At the end.** No returns, no rental billed, no credit holds.

More room would not save it. The job needs 3 hours 14 minutes, so it would end at 05:14.

##### If it did finish, the numbers would be wrong

Ashley asked for Thursday June 11 worked through on real data, as if it ran with no errors:

|                                                   | **v0.4 as drawn** | **What we agreed (BR-0261)** |
|---------------------------------------------------|-------------------|------------------------------|
| Rental and loss charges                           | \$248,466.85      | \$216,867.40                 |
| Added to customer balances                        | \$496,933.70      | \$216,867.40                 |
| Rental lines billed wrong                         | 1,390             | 0                            |
| Customers put on credit hold by mistake           | 22                | 0                            |
| Holds taken off that only Accounting may take off | 9                 | 0                            |
| Friday pickups that get a pick ticket, of 79      | 60                | 70                           |

For Bruce: 16 of those 79 orders would have been refused by mistake, and 6 would have printed for customers who should be on hold. They are named on page 3. All 79 are in the workbook.

##### What I need

- **Betty:** a yes to coding from v0.5 on Thursday, and no go-live date until the tests pass.

- **Ashley:** tell Scott if you object to judgment call 1 below. It changes how we read "all or nothing".

- **Nancy and Ashley:** find out what the old 23:30 job prints. It failed on May 26 with "printer offline", and nobody wrote a printout into the requirements.

#### What has to change, worst first

Box numbers are v0.4. Dollar figures and counts are for Thursday June 11. All eight pages changed, so none went in as is, and I added a ninth, NC-08, for the database changes, the switch-over and the tests.

|     | **What is wrong in v0.4**                                                                             | **What it does**                                                                                                                                                                                                                                                  | **v0.5**                                                                                                                                 |
|-----|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **The whole night is one transaction** (0.2 to 0.10). The BEGIN and COMMIT on each page save nothing. | Needs about 14.6 GB of log. The file stops at 8 GB. Scott's 400 MB was one site and 30 days, 1/18 of the job, and left out the space SQL Server reserves for undo. Locks last the whole run.                                                                      | Work everything out first without locks. Post it in one short step (NC-05). Refresh availability after that, 37 types at a time (NC-06). |
| 2   | **The error page does not undo one page. It undoes the night** (7.2 to 7.6), then carries on.         | After a failed NC-02 it would bill gear that is back and throw the scans away. Starting again after a save bills everyone twice.                                                                                                                                  | The night is posted whole or not at all. Each date can be closed only once.                                                              |
| 3   | **Charges go into the balance twice** (5.4). A database trigger already adds them.                    | Balances \$248,466.85 too high. 22 customers held by mistake.                                                                                                                                                                                                     | 5.4 is gone. The trigger is rewritten, because today's only counts one charge when many arrive together.                                 |
| 4   | **Holds come off by themselves** (5.7).                                                               | 9 customers released: 5 expired insurance, 2 legal, 2 bad checks. 5 of them had Friday pickups.                                                                                                                                                                   | Nothing in the job removes a hold.                                                                                                       |
| 5   | **"Today" is the wrong day** (3.7, 4.2, 4.4). At 02:00 the clock already says tomorrow.               | The 03:30 accounting export misses every charge. 3 items, \$36,000.00, billed as lost a day early. 265 late notices sent too soon. Saturday would bill after the weekly count is cleared, so up to about \$107,000 of gear already at its weekly cap bills again. | The job carries the date it is closing. The weekly count is cleared inside the job.                                                      |
| 6   | **Pickup and return day rules are missing** (2.9, 3.2).                                               | 687 lines not billed on return day, \$60,825.85. 690 lines billed that left at 15:00 or later, or after midnight, \$56,129.55. The two nearly cancel, so the total looks right.                                                                                   | Both rules are in, judged on the dock scan time.                                                                                         |
| 7   | **Gear that goes straight out again** (2.3) is returned from the new order, not the old one.          | 37 items. The old customer keeps paying and is heading for a loss charge. The new one stops paying.                                                                                                                                                               | Matched to the order that left before the scan.                                                                                          |
| 8   | **Late items vanish** (4.9). Every other part of the system looks for status OUT, not LATE.           | 373 items stop billing, show as available on the web, and never reach a loss charge.                                                                                                                                                                              | Late items stay OUT. The LATE status is not used.                                                                                        |
| 9   | **Scans during the run are thrown away** (0.9).                                                       | 87 items that came in Friday from 02:00 to 05:14: back on the shelf but still out in the system and still billing. Replacement value \$749,050.00.                                                                                                                | Only scans the job has read are marked done.                                                                                             |

#### Judgment calls I made

1.  **"All or nothing" covers returns, charges, balances and holds. Availability is saved separately, afterwards.** It holds no money and can be rebuilt at any time. Keeping it in is what sinks v0.4.

2.  **If the close fails for good, pick tickets still print at 04:00, on the old holds.** The on-call DBA, Bruce and Accounting are told. 04:00 does not move.

3.  **A missed night is closed first on the next run**, before the new one.

4.  **One late notice per item, not one a night.**

5.  **A customer on hold for another reason keeps that reason** when they also go over limit.

6.  **A damaged item that has already gone out again stays out** and goes on the dock lead's list. There were 3.

7.  **I left the database's locking mode, log size and recovery model alone.** Changing them would not fix v0.4, and the recovery model backs our 15 minute promise to the insurer.

The full list is in the workbook, sheet "Judgment calls".

#### What is proved and what is not

**Amounts.** I ran the v0.5 steps against the Thursday data outside SQL Server. They matched a separate row-by-row calculation to the cent for every customer. I also failed the run on purpose and started it again. Nobody was billed twice.

**Speed is not proved.** Availability should take about 21 minutes, going by the Sunday job that does the same work. That puts the finish near 02:25, or 02:40 in August to October. The posting step has to hold the counter up for under 10 seconds. Screens give up at 30. The closest thing we run today, the weekly count reset, takes 19 to 35 seconds, so this is the number to watch.

**Before go-live, on TEST-SQL02:** Thursday matches the workbook to the cent. A killed run restarts cleanly. The posting step stays under 10 seconds at 1.6 times June volume with the counter and dock busy. A Saturday and a Sunday bill correctly. Pass marks are on chart NC-08. If the posting step cannot stay well under 30 seconds, we do not go live.

#### Friday June 12 pickups that would have gone wrong

**Refused by mistake, 16 orders.** Third Rail Content 119292 (04:30); Blue Door Films, Inc. 119285 (05:00); Candle Unit, LLC 119288 (05:00); Amber Films, Inc. 119284 (05:30); Iron Films, LLC 119296 (06:00); Paper Lantern Creative 119304 (06:00); Blue Door Films, Inc. 119303 (07:00); Two Dog Productions 119298 (09:00); Concrete Creative, Inc. 119300 (09:00); Feather Creative, LLC 119295 (10:00); Concrete Creative, Inc. 119282 (13:00); Half Moon Media Group, Inc. 119293 (13:00); Silver Ladder Productions, LLC 119290 (14:00); Paper Lantern Creative 119287 (15:00); Back Forty Motion, Inc. 119297 (16:00); Amber Films, Inc. 119302 (16:00).

**Printed by mistake, 6 orders.** Zinc Entertainment 119313 (05:00); Firebreak Pictures, Inc. 119311 (06:00); Fig Tree Pictures, LLC 119312 (08:00); Amber Creative, LLC 119315 (09:00); Amber Productions, LLC 119310 (13:00); Orchard Motion 119306 (16:00).

## NightlyClose\_Review\_Workbook.xlsx

[Open the file](output/NightlyClose_Review_Workbook.xlsx) · Excel workbook, 802 KB

**Sheet: Summary**

| Nightly Close v0.4: what it does to RentalDB |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet comes from the sheet named beside it. |   |   |   |   |
| Thursday June 11 | As drawn (v0.4) | Should be (BR-0261) | Difference | Sheet |
| DAY charges, \$ | 200842 | 205242 | -4400.55 | Thu totals |
| L&amp;D charges, \$ | 47625 | 11625 | 36000 | Thu totals |
| Added to customer balances, \$ | 496934 | 216867 | 280066 | Thu totals |
| Customers on hold after | 32 | 22 | 10 | Thu totals |
| Returns posted to the wrong order | 37 | 0 | 37 | Thu totals |
| Late notices | 373 | 111 | 262 | Thu totals |
| Order lines billed wrong | 1390 | 0 | 1390 | Thu totals |
| Customers held by mistake | 22 | 0 | 22 | Thu by customer |
| Holds taken off by mistake | 9 | 0 | 9 | Thu by customer |
| Friday pickups refused by mistake, of 79 | 16 | 0 | 16 | Fri pickups |
| Friday pickups printed by mistake, of 79 | 6 | 0 | 6 | Fri pickups |
| Any night | v0.4 | v0.5 | Limit | Sheet |
| Finishes at | 05:14 | 02:22 | 03:15 | Run time and log. Web feed 03:15, trucks 04:30 |
| Longest the counter is locked out, seconds | 11638 | 10 | 30 | Run time and log. v0.5 is a target, not measured |
| Log needed, MB | 14613.4 | Under 4,096, to be tested | 8192 | Run time and log |
| Log full at, earliest | 03:38 | Not expected |   | Run time and log |
| Log full at, latest | 03:49 | Not expected |   | Run time and log |
| So v0.4 does not reach its finish time. The log fills first. The Thursday figures assume it does, as Ashley asked. |   |   |   |   |
| Sheets |   |   |   |   |
| Boxes v0.4 | Every box: reads, writes, rows, time, what it holds up, what is wrong |   |   |   |
| Run time and log | The arithmetic, from Scott's timings |   |   |   |
| Who waits | Screens and jobs the close blocks |   |   |   |
| Boxes v0.5 | The same for the new charts |   |   |   |
| Thu totals | Ashley: totals |   |   |   |
| Thu by customer | Ashley: by customer |   |   |   |
| Fri pickups | Bruce: who gets a ticket |   |   |   |
| Thu by line | Detail behind the totals |   |   |   |
| Thu scans | Detail behind the returns |   |   |   |
| Rule check | BR-0261 rule by rule |   |   |   |
| Judgment calls | Calls, assumptions, open points |   |   |   |

**Sheet: Boxes v0.4**

| Box by box, charts v0.4 as drawn |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows: a normal June night. Scott's test of 06/03 is the base, split by the shares seen in Thursday's replay. Seconds per box are my split of his page timings. He timed pages, not boxes. |   |   |   |   |   |   |   |   |   |   |   |
| Box | What it does | Reads | Writes | Rows, normal night | Rows, Thu June 11 | Weight | Seconds (split) | Held from | What it holds up (until 0.10, 05:14) | What is wrong | v0.5 box |
| 0.1 | Start, 02:00 |   |   | 1 | 1 | 0 |   |   | Nothing by itself |   | 0.1 |
| 0.2 | BEGIN TRAN |   |   | 1 | 1 | 0 |   |   | Starts the one real transaction. Everything below is held until 0.10 | The COMMITs on pages 1 to 6 save nothing. Only 0.10 does | 5.1 |
| 1.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested. Only counts up | gone |
| 1.2 | Copy N scans to #Scan | ScanStaging | #Scan | 1388 | 1451 | 1 | 3.2194 |   | Nothing. Dock scans still go in | No 02:00 limit, so a late start or rerun takes the next night's scans (R-1) | 1.2 |
| 1.3 | Another row? | #Scan |   | 1388 | 1451 | 0 | 0 |   | Nothing by itself |   | gone |
| 1.4 | Look up item by barcode | Asset (UX\_Asset\_Barcode) |   | 1388 | 1451 | 1 | 3.2194 |   | Nothing by itself |   | 1.3 |
| 1.5 | Item found? |   |   | 1388 | 1451 | 0 | 0 |   | Nothing by itself |   | 1.4 |
| 1.6 | Reject: UNKNOWN BARCODE |   | ScanReject | 9 | 9 | 3 | 0.0626 | 02:00 | The reject list cannot be read |   | 1.5 |
| 1.7 | Keep AssetID |   | #Scan | 1379 | 1442 | 1 | 3.1985 |   | Nothing by itself |   | 1.6 |
| 1.8 | COMMIT TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Saves nothing | gone |
| 2.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested | gone |
| 2.2 | Another #Scan row? | #Scan |   | 1379 | 1442 | 0 | 0 |   | Nothing by itself |   | gone |
| 2.3 | Open line for the item, latest CheckedOutAt | OrderLine (IX\_OrderLine\_Open) |   | 1379 | 1442 | 1 | 2.7832 |   | Nothing by itself | An item that went straight out again has two open lines. This picks the new renter. 37 on Thursday (R-2) | 2.1 |
| 2.4 | Line found? |   |   | 1379 | 1442 | 0 | 0 |   | Nothing by itself |   | 2.2 |
| 2.5 | Reject: NO OPEN LINE |   | ScanReject | 62 | 65 | 3 | 0.3754 | 02:00 | The reject list cannot be read | From the second night, late items land here because 4.9 set them to LATE | 2.3, 2.5 |
| 2.6 | Condition OK? | #Scan |   | 1317 | 1377 | 0 | 0 |   | Nothing by itself |   | 2.8 |
| 2.7 | Asset: status IN |   | Asset + IX\_Asset\_TypeSite | 1262 | 1320 | 3 | 7.6413 | 02:00 | Checking out any item that came back tonight | Sets IN on items that already left with someone else (34 on Thursday) | 2.9, 5.4 |
| 2.8 | Asset: status QC |   | Asset + IX\_Asset\_TypeSite | 55 | 57 | 3 | 0.333 | 02:00 | Same | Same (3 on Thursday) | 2.10, 5.4 |
| 2.8a | Asset: site, current line, last move |   | Asset + index | 1317 | 1377 | 3 | 7.9743 | 02:00 | Same | Clears the current line on items that are out again. Last move is the run time, not the scan time | 5.4 |
| 2.9 | OrderLine: status RET, ReturnedAt = now |   | OrderLine + 4 indexes. OrderLineHist by trigger, 1 row each | 1317 | 1377 | 4 | 10.6324 | 02:00 | "What does this customer still have" for that customer | Stamps 02:00 instead of the scan time, so the 10:00 rule cannot be applied (B-3) | 2.6, 5.2 |
| 2.10 | Any line on the order still OUT? | OrderLine (IX\_OrderLine\_Order) |   | 1317 | 1377 | 1 | 2.6581 |   | Nothing by itself | From the second night it skips lines at LATE, so it closes orders with gear still out | 5.3 |
| 2.11 | RentalOrder: status CLS |   | RentalOrder + 2 indexes | 116 | 121 | 3 | 0.7024 | 02:00 | Counter screen for that customer, pick ticket job |   | 5.3 |
| 2.12 | COMMIT TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Saves nothing | gone |
| 3.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested | gone |
| 3.2 | Cursor: every line OUT, with its order | OrderLine, RentalOrder |   | 3512 | 3605 | 1 | 10.6889 |   | Nothing by itself | Leaves out items that came back at 10:00 or later (B-3). Takes in items that left at 15:00 or later (B-2) or after midnight | 3.1 |
| 3.3 | Another line? |   |   | 3512 | 3605 | 0 | 0 |   | Nothing by itself |   | gone |
| 3.4 | Week count less than DaysPerWeek? |   |   | 3512 | 3605 | 0 | 0 |   | Nothing by itself | WK\_RESET clears the count at Sunday 00:15, before Saturday is billed at 02:00 (B-4) | 3.2 to 3.6 |
| 3.5 | Week full, no charge |   |   | 1208 | 1240 | 0 | 0 |   | Nothing by itself |   | 3.7 |
| 3.6 | Amount |   |   | 2304 | 2365 | 0 | 0 |   | Nothing by itself |   | 3.8 |
| 3.7 | Insert Charge DAY, ChargeDate = today | FK checks: OrderLine, RentalOrder, Customer | Charge + 2 indexes. Customer.OpenBalance by trigger | 2304 | 2365 | 5 | 35.0617 | 02:00 | Counter charges for that customer (the trigger locks the customer row). Pick ticket job | Stamped with the run date, not the day being closed, so the 03:30 export misses all of it (B-7, O-6) | 3.9, 5.5 |
| 3.8 | OrderLine: add 1 to the week count |   | OrderLine + 2 indexes. OrderLineHist by trigger, 1 row each | 2304 | 2365 | 4 | 28.0494 | 02:00 | "What does this customer still have" for every customer billed |   | 3.10, 5.2 |
| 3.9 | COMMIT TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Saves nothing | gone |
| 4.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested | gone |
| 4.2 | Cursor: lines OUT and due before now | OrderLine |   | 352 | 379 | 1 | 0.6926 |   | Nothing by itself | "Now" is 02:00 the next day, so items due on the business date count as late a day early (L-1). 265 on Thursday | 4.1 |
| 4.3 | Another line? |   |   | 352 | 379 | 0 | 0 |   | Nothing by itself |   | gone |
| 4.4 | Days past due = today minus due date |   |   | 352 | 379 | 0 | 0 |   | Nothing by itself | One day too many (L-2) | 4.2 |
| 4.5 | 14 days or more? |   |   | 352 | 379 | 0 | 0 |   | Nothing by itself | Works out as 13 | 4.3 |
| 4.6 | Insert Charge LND | EquipType | Charge + 2 indexes. Customer.OpenBalance by trigger | 6 | 6 | 5 | 0.059 | 02:01 | Counter charges for that customer | 3 of the 6 on Thursday are a day early | 4.4, 5.5 |
| 4.7 | Asset: status LOST |   | Asset + index | 6 | 6 | 3 | 0.0354 | 02:01 | Nothing by itself |   | 4.5, 5.4 |
| 4.8 | OrderLine: status LND |   | OrderLine + 4 indexes. OrderLineHist | 6 | 6 | 4 | 0.0472 | 02:01 | Counter screen for that customer | Order stays OUT for good if this was its last line | 4.5, 5.2 |
| 4.9 | OrderLine: status LATE |   | OrderLine + 4 indexes. OrderLineHist | 346 | 373 | 4 | 2.7233 | 02:01 | Counter screen for that customer | Billing, returns, L&amp;D, availability, the weekly reset and the counter screen all look for OUT. A late item drops out of every one of them (B-6, L-2, L-3) | gone. Line stays OUT |
| 4.10 | Insert MailQueue |   | MailQueue | 346 | 373 | 3 | 2.0424 | 02:01 | All late notice mail. The mailer waits on the uncommitted rows |   | 4.7, 5.6 |
| 4.11 | COMMIT TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Saves nothing | gone |
| 5.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested | gone |
| 5.2 | Total tonight by customer | Charge (IX\_Charge\_Date) |   | 176 | 182 | 1 | 0.7857 |   | Nothing by itself |   | gone |
| 5.3 | Another customer? |   |   | 176 | 182 | 0 | 0 |   | Nothing by itself |   | gone |
| 5.4 | OpenBalance + tonight's total |   | Customer | 176 | 182 | 3 | 2.3571 | 02:02 | Counter charges, pick ticket job | trg\_Charge\_AI already added every charge. This adds them all again (C-1) | gone. The trigger does it |
| 5.5 | Over limit? | Customer |   | 176 | 182 | 0 | 0 |   | Nothing by itself | Tests the doubled balance | 5.9 |
| 5.6 | CreditHold = 1, OVER LIMIT |   | Customer | 26 | 27 | 3 | 0.3482 | 02:02 | Pick ticket job, counter | Writes over NSF CHECK, LEGAL or COI EXPIRED if the customer is also over limit | 5.9 |
| 5.7 | CreditHold = 0, reason blank |   | Customer | 150 | 155 | 3 | 2.0089 | 02:02 | Pick ticket job, counter | Takes off every hold, whatever the reason, for any customer charged tonight and under limit. 9 on Thursday (C-3) | gone |
| 5.8 | COMMIT TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Saves nothing | gone |
| 6.1 | BEGIN TRAN |   |   | 1 | 1 | 0 | 0 |   | Nothing by itself | Nested | gone |
| 6.2 | Another type? |   |   | 3480 | 3480 | 0 | 0 |   | Nothing by itself |   | 6.2 |
| 6.3 | Another site? |   |   | 10440 | 10440 | 0 | 0 |   | Nothing by itself |   | gone |
| 6.4 | Another day? |   |   | 1879200 | 1879200 | 0 | 0 |   | Nothing by itself | One row at a time, 1.9 million times | gone |
| 6.5 | Owned | Asset (IX\_Asset\_TypeSite) |   | 1879200 | 1879200 | 1 | 1280 |   | Nothing by itself | Same answer worked out 180 times | 6.4 |
| 6.6 | Out | OrderLine (IX\_OrderLine\_TypeDue), RentalOrder |   | 1879200 | 1879200 | 1 | 1280 |   | Nothing by itself | Looks for OUT only, so anything 4.9 set to LATE shows as available. 373 items on Thursday (L-3) | 6.5 |

… (17 more rows in the original file)

**Sheet: Run time and log**

| How long v0.4 runs and how much log it needs |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs from Scott's e-mail of 06/09 and the environment workbook. Everything else is a formula. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Time |   |   |   |   |   |   |   |   |   |   |   |   |
| Page | One pass is | Passes tested | Seconds tested | Log used MB | Log reserved MB | Seconds per pass | Passes, full night | Seconds, full night | Starts | Ends | Aug to Oct passes | Aug to Oct seconds |
| NC-01 Load return scans | scan row | 1388 | 9.7 | 0.6 | 0.4 | 0.007 | 1388 | 9.7 | 02:00 | 02:00 | 2220.8 | 15.52 |
| NC-02 Post returns | scan row with an item | 1379 | 33.1 | 4.8 | 3.9 | 0.024 | 1379 | 33.1 | 02:00 | 02:00 | 2206.4 | 52.96 |
| NC-03 Accrue rental | open order line | 3512 | 73.8 | 6.1 | 4.7 | 0.021 | 3512 | 73.8 | 02:00 | 02:01 | 5619.2 | 118.08 |
| NC-04 Late and loss | past due line | 352 | 5.6 | 1 | 0.8 | 0.0159 | 352 | 5.6 | 02:01 | 02:02 | 563.2 | 8.96 |
| NC-05 Balances and hold | customer | 176 | 5.5 | 0.2 | 0.1 | 0.0312 | 176 | 5.5 | 02:02 | 02:02 | 281.6 | 8.8 |
| NC-06 Rebuild availability | type / site / day | 104400 | 640 | 412.6 | 398 | 0.0061 | 1879200 | 11520 | 02:02 | 05:14 | 1879200 | 11520 |
| Whole job |   |   |   |   |   |   |   | 11647.7 | 02:00 | 05:14 |   | 11724.3 |
| First five pages only |   |   |   |   |   |   |   | 127.7 |   | 02:02 |   | 204.32 |
| Ends in Aug to Oct |   |   |   |   |   |   |   |   |   | 05:15 |   |   |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |
| Equipment types | 3480 | EquipType |   |   |   |   |   |   |   |   |   |   |
| Sites | 3 | Site |   |   |   |   |   |   |   |   |   |   |
| Days | 180 | BR-0261 section 8 |   |   |   |   |   |   |   |   |   |   |
| Aug to Oct volume against June | 1.6 | BR-0261 section 8. The calendar does not grow |   |   |   |   |   |   |   |   |   |   |
| Start time | 02:00 | O-1 |   |   |   |   |   |   |   |   |   |   |
| Log file max, MB | 8192 | L: volume is 10 GB, so it cannot be raised much |   |   |   |   |   |   |   |   |   |   |
| Log file now, MB | 4096 | Environment workbook |   |   |   |   |   |   |   |   |   |   |
| Other log use in 15 minutes, at most | 0.03 | "Under 3% between log backups" |   |   |   |   |   |   |   |   |   |   |
| Web feed | 03:15 | Job schedule |   |   |   |   |   |   |   |   |   |   |
| AR export | 03:30 | Job schedule |   |   |   |   |   |   |   |   |   |   |
| Pick tickets | 04:00 | Job schedule, O-5 |   |   |   |   |   |   |   |   |   |   |
| Trucks start loading | 04:30 | O-5 |   |   |   |   |   |   |   |   |   |   |
| 2. Log |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | MB | Note |   |   |   |   |   |   |   |   |   |   |
| NC-06 log used, full night | 7426.8 | Scott's 412.6 MB was for one site and 30 days: 1/18 of the job |   |   |   |   |   |   |   |   |   |   |
| NC-06 log reserved, full night | 7164 | SQL Server keeps this free so it can undo the work. It has to fit in the same file. His note leaves it out |   |   |   |   |   |   |   |   |   |   |
| Pages 1 to 5, used and reserved | 22.6 | All one transaction, so it stays until the end |   |   |   |   |   |   |   |   |   |   |
| Log needed by the close | 14613.4 |   |   |   |   |   |   |   |   |   |   |   |
| Log file max | 8192 |   |   |   |   |   |   |   |   |   |   |   |
| Short by | 6421.4 |   |   |   |   |   |   |   |   |   |   |   |
| Share of NC-06 done when the log is full | 0.5599 |   |   |   |   |   |   |   |   |   |   |   |
| Log full at, nothing else writing | 03:49 | Latest |   |   |   |   |   |   |   |   |   |   |
| Log full at, other work at 3% a quarter hour | 03:38 | Earliest |   |   |   |   |   |   |   |   |   |   |
| What happens then: error 9002. Every write in RentalDB fails until the close has undone its work and a log backup has run. That includes dock scans and checkouts. Undoing normally takes at least as long as the work did, so 05:15 to 05:40 at the earliest. |   |   |   |   |   |   |   |   |   |   |   |   |
| Then NC-07 sends NC-06 round again, up to three more times. Each one fills the log again, so this goes on into the afternoon. None of the night's returns, charges or holds come back, because the first undo took them too. |   |   |   |   |   |   |   |   |   |   |   |   |
| A bigger log file does not fix it. The job would still end after trucks start loading. SIMPLE recovery would break the 15 minute promise to the insurer. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. v0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Page | Seconds, June | Seconds, Aug to Oct | Basis |   |   |   |   |   |   |   |   |   |
| NC-01 to NC-04 | 60 | 96 | Estimate. Set-based reads, no locks kept. Not measured |   |   |   |   |   |   |   |   |   |
| NC-05, locks held | 10 | 10 | Target. Limit is 30 (counter and dock timeouts). Not measured |   |   |   |   |   |   |   |   |   |
| NC-06 | 1292 | 2067.2 | Slowest of 4 Sundays for usp\_AvailFullRebuild in production: 1,256 to 1,292 s, all 1,879,200 rows. v0.5 uses the same query. 1.6 is worst case |   |   |   |   |   |   |   |   |   |
| Finish | 02:22 | 02:36 | Web feed is at 03:15 |   |   |   |   |   |   |   |   |   |
| Watch this one: WK\_RESET updates about 3,200 order lines in one statement in production and takes 19 to 35 seconds. NC-05 updates about 3,000 lines and then charges and items as well. NC-05 works by key and WK\_RESET does not say where its time goes, so it may be much faster, but the 10 seconds has … |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Shares from Thursday's as-drawn replay, used to split the rows on Boxes v0.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Share | Rows | Out of | Share |   |   |   |   |   |   |   |   |   |
| Scans with an item and no open line | 65 | 1442 | 0.0451 |   |   |   |   |   |   |   |   |   |
| Posted returns marked DM | 57 | 1377 | 0.0414 |   |   |   |   |   |   |   |   |   |
| Posted returns that close an order | 121 | 1377 | 0.0879 |   |   |   |   |   |   |   |   |   |
| Open lines that bill | 2365 | 3605 | 0.656 |   |   |   |   |   |   |   |   |   |
| Past due lines that go to L&amp;D | 6 | 379 | 0.0158 |   |   |   |   |   |   |   |   |   |
| Charged customers over limit | 27 | 182 | 0.1484 |   |   |   |   |   |   |   |   |   |

**Sheet: Who waits**

| What v0.4 holds up, and when |   |   |   |   |   |
|---|---|---|---|---|---|
| READ COMMITTED with snapshot off: a reader waits for any row the close has changed and not committed. 0.2 to 0.10 is one transaction, so nothing is let go until 0.10. |   |   |   |   |   |
| 1. If the log were big enough, 02:00 to 05:14 |   |   |   |   |   |
| Who | What it runs | Waits from | Until | What they see | Why |
| Counter, "what does this customer still have" | usp\_CounterOpenItems | 02:00 | 05:14 | Times out at 30 seconds. On Thursday 229 of the 256 customers with gear out had at least one locked line | Every returned or billed OrderLine row is locked by 2.9 and 3.8 |
| Counter, charges for a customer | usp\_AddCounterCharge | 02:00 | 05:14 | Times out. The clerk keys it again and it times out again | trg\_Charge\_AI locks the Customer row on the first charge (3.7) |
| Counter, checking out an item that just came back | usp\_CheckoutLine | 02:00 | 05:14 | Times out. Items that were already on the shelf are fine | Asset row locked by 2.7 to 2.8a |
| Dock handhelds | usp\_DockScan |   |   | No wait. Scans go in, then 0.9 marks them done without posting them | The close only touches existing scan rows, and only at the end |
| Late notice mail | Mailer service, every 60 s | 02:01 | 05:14 | No mail goes out | MailQueue rows not committed |
| Web feed, 03:15 | usp\_WebAvailFeed | 03:15 | 05:14 | Waits, then sends at about 05:20. The portal shows yesterday until then (O-4) | AvailabilityCalendar locked by 6.8 and 6.9 |
| AR export, 03:30 | usp\_ARExport |   |   | Runs, but with none of the night's charges in it (O-6) | It asks for yesterday. The charts stamp the charges with today |
| Pick tickets, 04:00 | usp\_PickTickets | 04:00 | 05:14 | Nothing prints until about 05:15. Trucks start loading at 04:30 (O-5) | Customer, order and line rows locked by pages 2 to 5 |
| AVAIL\_FULL\_SUNDAY, Sundays 05:00 | usp\_AvailFullRebuild | 05:00 | 05:14 | Waits, then does all of it again | Same table |
| 2. With the log file as it is |   |   |   |   |   |
| The same waits, until the log fills between about 03:39 and 03:50. After that every write in the database fails, dock scans included, until the undo is finished. |   |   |   |   |   |
| Pick tickets, the web feed and the counter stay blocked during the undo. |   |   |   |   |   |
| 3. How much work that touches |   |   |   |   |   |
| Hour starting | Part of the hour inside the run | Scans in | Checkouts | Counter screens opened |   |
| 02:00 | 1 | 26 | 16 | 129 |   |
| 03:00 | 1 | 19 | 13 | 102 |   |
| 04:00 | 1 | 18 | 22 | 164 |   |
| 05:00 | 0.2355 | 24 | 71 | 390 |   |
| Inside the run |   | 68.6513 | 67.7185 | 486.834 |   |
| Average per hour over 28 days, all sites (Activity by hour). On Friday June 12 there were 87 scans between 02:00 and 05:14. |   |   |   |   |   |

**Sheet: Boxes v0.5**

| Box by box, charts v0.5 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rows: Thursday June 11 run through the v0.5 logic (a normal night: 1,451 scans against a 28-night average of about 1,410 for LEGACY\_CLOSE). Times are targets or estimates until tested. |   |   |   |   |   |   |
| Box | What it does | Reads | Writes | Rows, Thu June 11 | Time | What it holds up |
| 0.2 | Settings and application lock |   |   | 1 | Under 1 s | Nothing |
| 0.3 to 0.5 | Which date to close | BatchLog |   | 1 | Under 1 s | Nothing |
| 1.1 | Work tables |   | tempdb | 5 | NC-01 to NC-04 together: estimate 1 minute | Nothing |
| 1.2 | Scans before 02:00 | ScanStaging | #Scan | 1451 |   | Nothing |
| 1.3, 1.4, 1.6 | Item by barcode | Asset | #Scan | 1442 |   | Nothing |
| 1.5 | UNKNOWN BARCODE |   | #Reject | 9 |   | Nothing |
| 2.1, 2.2 | Line that left before the scan | OrderLine (IX\_OrderLine\_Open) | #Scan | 1442 |   | Nothing |
| 2.3 | NO OPEN LINE |   | #Reject | 13 |   | Nothing |
| 2.4, 2.5 | SECOND READ |   | #Reject | 58 |   | Nothing |
| 2.6 | Returned lines |   | #Line | 1371 |   | Nothing |
| 2.7 to 2.10 | Item status IN or QC | Asset | #Line | 1334 |   | Nothing |
| 2.11 to 2.13 | Out again: leave the item. 3 were damaged |   | #Line, #Reject | 37 |   | Nothing |
| 3.1 | All other open lines | OrderLine, RentalOrder | #Line | 3611 |   | Nothing |
| 3.2, 3.3 | Sunday: count back to 0 |   | #Line | 0 |   | Nothing |
| 3.4 | Left at 15:00 or later, or after midnight: no charge |   |   | 725 |   | Nothing |
| 3.5 | Back before 10:00: no charge |   |   | 457 |   | Nothing |
| 3.6 | Week full: no charge |   |   | 1441 |   | Nothing |
| 3.8 to 3.10 | Bill the day |   | #Bill, #Line | 2359 |   | Nothing |
| 4.1, 4.2 | Due before the business date, still out |   |   | 114 |   | Nothing |
| 4.3 to 4.5 | L&amp;D at 14 days | EquipType | #Bill, #Line | 3 |   | Nothing |
| 4.6, 4.7 | Late notice, once | MailQueue | #Late | 111 |   | Nothing |
| 5.1 | BEGIN TRAN |   |   | 1 | NC-05 together: target 10 s, limit 30 | Nothing |
| 5.2 | Order lines, one update each | #Line | OrderLine + indexes, OrderLineHist by trigger | 3033 |   | Counter screen for those customers, until 5.11 |
| 5.3 | Close orders | OrderLine | RentalOrder | 146 |   | Same |
| 5.4 | Items | #Line | Asset | 1337 |   | Checkout of those items, until 5.11 |
| 5.5 | Charges | #Bill | Charge + indexes. Customer by trigger, 170 customers | 2362 |   | Counter charges for those customers, until 5.11 |
| 5.6 | Rejects and notices | #Reject, #Late | ScanReject 83, MailQueue 111 | 194 |   | Mailer, until 5.11 |
| 5.7 | Flag the scans we used | #Scan | ScanStaging | 1451 |   | Nothing on the handhelds |
| 5.8 | Row counts agree? |   |   | 5 |   | Nothing |
| 5.9 | New holds | Customer, #Bill | Customer | 8 |   | Same customers as 5.5 |
| 5.10, 5.11 | OK row, COMMIT |   | BatchLog | 1 |   | Lets everything go |
| 6.1 to 6.7 | Availability, 95 passes | Asset, OrderLine, RentalOrder | #Avail | 1879200 | About 21 minutes for all passes (measured on Sundays) | Nothing |
| 6.8 to 6.10 | Write what changed | #Avail | AvailabilityCalendar | Not measured. At least 20,880: one day in, one day out | In the 21 minutes | Nothing at that hour. The web feed is kept clear by 6.3 |
| 6.11 | OK row |   | BatchLog | 1 | Under 1 s | Nothing |

**Sheet: Thu totals**

| Thursday June 11 close: as drawn and as it should be |   |   |   |   |
|---|---|---|---|---|
| Run assumed to go start to finish with no errors, at 02:00 Friday. "Should be" is BR-0261. |   |   |   |   |
|   | As drawn (v0.4) | BR-0261 | Difference | Note |
| Billing |   |   |   |   |
| DAY charges, number | 2365 | 2359 | 6 | The totals look close. The lines do not: see below |
| DAY charges, \$ | 200842 | 205242 | -4400.55 |   |
| L&amp;D charges, number | 6 | 3 | 3 | 3 are billed at 13 days instead of 14 |
| L&amp;D charges, \$ | 47625 | 11625 | 36000 |   |
| All charges, \$ | 248467 | 216867 | 31599.5 |   |
| Charges with the right date | 0 | 2362 | -2362 | As drawn they are dated 06/12. The 03:30 export asks for 06/11 and gets none of them |
| Customers charged | 182 | 170 | 12 |   |
| DAY lines billed wrong |   |   |   |   |
|   | Lines | \$ |   |   |
| Came back Thursday at 10:00 or later, not billed | 620 | 54215.9 | should have billed | B-3. Returns post first, then only lines still out are billed |
| Came back after midnight, not billed | 67 | 6609.95 | should have billed | On rent all day Thursday |
| Turnaround, right line not billed | 5 | 170.95 | should have billed | R-2 |
| Left at 15:00 or later, billed | 611 | 49947.2 | should not have billed | B-2 |
| Left after midnight, billed | 79 | 6182.35 | should not have billed | Friday's business |
| Turnaround, line that had come back was billed | 8 | 466.7 | should not have billed | R-2 |
| Should have billed and did not | 692 | 60996.8 |   |   |
| Billed and should not have | 698 | 56596.2 |   |   |
| Lines wrong in total | 1390 | -4400.55 |   | Net, equals the DAY difference above |
| Balances |   |   |   |   |
|   | As drawn (v0.4) | BR-0261 | Difference | Note |
| Open balances before, \$ | 13,307,632.69 | 13,307,632.69 | 0 | All 412 customers |
| Added by the close, \$ | 496934 | 216867 | 280066 | As drawn each charge goes in twice: once by the trigger, once by 5.4 |
| Open balances after, \$ | 13,804,566.39 | 13,524,500.09 | 280066 |   |
| Customers with a wrong balance | 200 |   |   |   |
| Holds |   |   |   |   |
|   | As drawn (v0.4) | BR-0261 | Difference | Note |
| On hold before | 14 | 14 | 0 |   |
| On hold after | 32 | 22 | 10 | The counts hide which customers: see the next four lines |
| Held by mistake | 22 |   |   | Doubled balance |
| Hold taken off by mistake | 9 |   |   | COI EXPIRED 5, LEGAL 2, NSF CHECK 2 |
| New hold missed | 3 |   |   | Under-billed, so the balance stayed under the limit |
| On hold, right in both | 10 |   |   |   |
| Returns and late items |   |   |   |   |
|   | As drawn (v0.4) | BR-0261 | Difference | Note |
| Scans taken in | 1451 | 1451 | 0 | 06/10 23:52 to 02:00 on 06/12 |
| Returns posted | 1377 | 1371 | 6 |   |
| Returns posted to the wrong order | 37 | 0 |   | Turnarounds. The new renter is marked as having returned it. The old one keeps being billed |
| Rejects: unknown barcode | 9 | 9 | 0 |   |
| Rejects: no open line, or second read | 65 | 71 | -6 | 6 second reads were used to post a turnaround. v0.5 also lists 3 damaged items that went out again |
| Late notices sent | 373 | 111 | 262 | 265 go out for items due Thursday, inside the grace period |
| Lines set to LATE, then missed by everything else | 373 | 0 | 373 |   |
| Orders closed | 121 | 144 | -23 | v0.5 closes 146: two more whose last items went to L&amp;D. BR-0261 does not say |
| Scans 02:00 to 05:14, marked done and never posted | 87 | 0 | 87 | Worth \$5,901.55 a day in rental and \$749,050.00 at replacement cost, all still showing as out |

**Sheet: Thu by customer**

| Thursday June 11 by customer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 412 customers, so the totals tie to the extract. Filter on "Hold result" for the ones that go wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | As drawn |   |   |   |   |   | BR-0261 |   |   |   |   |
| Customer | Name | Credit limit | Balance at 02:00 | Hold at 02:00 | DAY | L&amp;D | Billed | Added to balance | Balance | Hold | DAY | L&amp;D | Billed | Balance | Hold |
|   | All customers |   | 13,307,632.69 | 14 | 200842 | 47625 | 248467 | 496934 | 13,804,566.39 | 32 | 205242 | 11625 | 216867 | 13,524,500.09 | 22 |
| 2000 | Moth Creative, LLC | 40000 | 47280.8 | OVER LIMIT | 0 | 0 | 0 | 0 | 47280.8 | OVER LIMIT | 0 | 0 | 0 | 47280.8 | OVER LIMIT |
| 2004 | Glass Pictures, LLC | 100000 | 113061 | OVER LIMIT | 0 | 0 | 0 | 0 | 113061 | OVER LIMIT | 0 | 0 | 0 | 113061 | OVER LIMIT |
| 2007 | Orchard Entertainment | 250000 | 42192.9 |   | 0 | 0 | 0 | 0 | 42192.9 |   | 778 | 0 | 778 | 42970.9 |   |
| 2011 | Concrete Studio Co., LLC | 50000 | 56330.4 | OVER LIMIT | 0 | 0 | 0 | 0 | 56330.4 | OVER LIMIT | 0 | 0 | 0 | 56330.4 | OVER LIMIT |
| 2013 | Blue Door Entertainment, Inc. | 25000 | 7849.65 | COI EXPIRED | 0 | 0 | 0 | 0 | 7849.65 | COI EXPIRED | 0 | 0 | 0 | 7849.65 | COI EXPIRED |
| 2015 | Night Bus Content, Inc. | 50000 | 40774.7 | LEGAL | 0 | 0 | 0 | 0 | 40774.7 | LEGAL | 0 | 0 | 0 | 40774.7 | LEGAL |
| 2019 | Kite Studio Co., Inc. | 250000 | 200286 |   | 0 | 0 | 0 | 0 | 200286 |   | 733.5 | 0 | 733.5 | 201019 |   |
| 2023 | Fig Tree Media Group, LLC | 75000 | 42495.2 |   | 0 | 0 | 0 | 0 | 42495.2 |   | 0 | 0 | 0 | 42495.2 |   |
| 2025 | Glass Entertainment, LLC | 100000 | 44554 |   | 0 | 0 | 0 | 0 | 44554 |   | 0 | 0 | 0 | 44554 |   |
| 2027 | Jacaranda Motion, LLC | 100000 | 73783.8 |   | 0 | 0 | 0 | 0 | 73783.8 |   | 0 | 0 | 0 | 73783.8 |   |
| 2032 | Broken Compass Productions | 50000 | 40107.7 |   | 0 | 0 | 0 | 0 | 40107.7 |   | 0 | 0 | 0 | 40107.7 |   |
| 2034 | Cactus Wren Entertainment | 25000 | 2588.47 |   | 0 | 0 | 0 | 0 | 2588.47 |   | 0 | 0 | 0 | 2588.47 |   |
| 2037 | Marble Productions, LLC | 100000 | 45446.8 |   | 0 | 0 | 0 | 0 | 45446.8 |   | 0 | 0 | 0 | 45446.8 |   |
| 2039 | Long Shadow Motion, Inc. | 10000 | 2626.29 |   | 0 | 0 | 0 | 0 | 2626.29 |   | 0 | 0 | 0 | 2626.29 |   |
| 2042 | Marble Films, LLC | 50000 | 29249.3 |   | 0 | 0 | 0 | 0 | 29249.3 |   | 0 | 0 | 0 | 29249.3 |   |
| 2046 | Quiet Entertainment | 25000 | 20510.9 |   | 170 | 0 | 170 | 340 | 20850.9 |   | 450 | 0 | 450 | 20960.9 |   |
| 2049 | Yellow Line Productions | 75000 | 26797.2 |   | 1234.4 | 0 | 1234.4 | 2468.8 | 29266 |   | 1234.4 | 0 | 1234.4 | 28031.6 |   |
| 2053 | Orchard Unit | 75000 | 25983 |   | 0 | 0 | 0 | 0 | 25983 |   | 0 | 0 | 0 | 25983 |   |
| 2056 | Yellow Line Media Group, LLC | 100000 | 31614.8 |   | 0 | 0 | 0 | 0 | 31614.8 |   | 0 | 0 | 0 | 31614.8 |   |
| 2059 | Juniper Media Group, Inc. | 50000 | 7498.25 |   | 0 | 0 | 0 | 0 | 7498.25 |   | 0 | 0 | 0 | 7498.25 |   |
| 2060 | Red Awning Entertainment, Inc. | 75000 | 14002.4 |   | 988 | 0 | 988 | 1976 | 15978.4 |   | 0 | 0 | 0 | 14002.4 |   |
| 2063 | Second Story Productions, LLC | 40000 | 30795.5 |   | 16.2 | 0 | 16.2 | 32.4 | 30827.9 |   | 0 | 0 | 0 | 30795.5 |   |
| 2066 | Quiet Unit, LLC | 75000 | 18297.9 |   | 0 | 0 | 0 | 0 | 18297.9 |   | 0 | 0 | 0 | 18297.9 |   |
| 2069 | Velvet Media Group, LLC | 50000 | 12716.1 |   | 1612.9 | 0 | 1612.9 | 3225.8 | 15941.9 |   | 1612.9 | 0 | 1612.9 | 14329 |   |
| 2074 | Concrete Unit, Inc. | 75000 | 36746.8 |   | 0 | 3925 | 3925 | 7850 | 44596.8 |   | 0 | 3925 | 3925 | 40671.8 |   |
| 2077 | Blue Door Pictures, LLC | 25000 | 11344.7 |   | 0 | 0 | 0 | 0 | 11344.7 |   | 0 | 0 | 0 | 11344.7 |   |
| 2079 | Red Awning Pictures, Inc. | 40000 | 9288.53 |   | 366.4 | 0 | 366.4 | 732.8 | 10021.3 |   | 0 | 0 | 0 | 9288.53 |   |
| 2081 | Copper Entertainment, Inc. | 50000 | 38328.2 |   | 0 | 0 | 0 | 0 | 38328.2 |   | 0 | 0 | 0 | 38328.2 |   |
| 2086 | Salt Unit, Inc. | 40000 | 4320.2 |   | 0 | 0 | 0 | 0 | 4320.2 |   | 0 | 0 | 0 | 4320.2 |   |
| 2087 | Iron Studio Co. | 50000 | 15235 |   | 812.5 | 5400 | 6212.5 | 12425 | 27660 |   | 592 | 0 | 592 | 15827 |   |
| 2091 | Copper Studio Co., Inc. | 150000 | 21111.8 | NSF CHECK | 250.2 | 0 | 250.2 | 500.4 | 21612.2 |   | 250.2 | 0 | 250.2 | 21362 | NSF CHECK |
| 2093 | Silver Ladder Films, Inc. | 40000 | 23497.6 |   | 0 | 0 | 0 | 0 | 23497.6 |   | 0 | 0 | 0 | 23497.6 |   |
| 2097 | Zinc Unit | 40000 | 32949.1 |   | 0 | 0 | 0 | 0 | 32949.1 |   | 0 | 0 | 0 | 32949.1 |   |
| 2101 | Salt Pictures, Inc. | 100000 | 62108.1 |   | 704 | 0 | 704 | 1408 | 63516.1 |   | 1559 | 0 | 1559 | 63667.1 |   |
| 2103 | Marble Content, Inc. | 10000 | 9101.79 |   | 0 | 0 | 0 | 0 | 9101.79 |   | 0 | 0 | 0 | 9101.79 |   |
| 2106 | Tin Roof Studio Co. | 75000 | 62610.1 |   | 0 | 0 | 0 | 0 | 62610.1 |   | 0 | 0 | 0 | 62610.1 |   |
| 2109 | Juniper Entertainment, LLC | 50000 | 42976.4 |   | 1674.9 | 0 | 1674.9 | 3349.8 | 46326.2 |   | 1314.4 | 0 | 1314.4 | 44290.8 |   |
| 2113 | Quiet Media Group, Inc. | 25000 | 12550.6 |   | 0 | 0 | 0 | 0 | 12550.6 |   | 0 | 0 | 0 | 12550.6 |   |
| 2114 | Copper Productions, LLC | 10000 | 3707.28 |   | 733 | 0 | 733 | 1466 | 5173.28 |   | 0 | 0 | 0 | 3707.28 |   |
| 2118 | Amber Media Group, LLC | 50000 | 22189.1 |   | 0 | 0 | 0 | 0 | 22189.1 |   | 0 | 0 | 0 | 22189.1 |   |
| 2122 | East Third Creative, LLC | 100000 | 54560.1 |   | 642.6 | 0 | 642.6 | 1285.2 | 55845.3 |   | 642.6 | 0 | 642.6 | 55202.7 |   |
| 2123 | Candle Entertainment, LLC | 25000 | 23094.2 |   | 0 | 0 | 0 | 0 | 23094.2 |   | 0 | 0 | 0 | 23094.2 |   |
| 2127 | Cactus Wren Pictures, LLC | 10000 | 2224.38 |   | 0 | 0 | 0 | 0 | 2224.38 |   | 0 | 0 | 0 | 2224.38 |   |
| 2130 | Two Dog Media Group, LLC | 75000 | 41760.7 |   | 690 | 0 | 690 | 1380 | 43140.7 |   | 235 | 0 | 235 | 41995.7 |   |
| 2133 | Dry Creek Motion, LLC | 250000 | 72606 |   | 0 | 0 | 0 | 0 | 72606 |   | 0 | 0 | 0 | 72606 |   |
| 2135 | Copper Media Group, LLC | 25000 | 23912.5 |   | 700 | 0 | 700 | 1400 | 25312.5 | OVER LIMIT | 0 | 0 | 0 | 23912.5 |   |
| 2138 | Second Story Motion, LLC | 40000 | 16346 |   | 0 | 0 | 0 | 0 | 16346 |   | 0 | 0 | 0 | 16346 |   |
| 2142 | Fig Tree Productions | 25000 | 15790.6 |   | 782.25 | 0 | 782.25 | 1564.5 | 17355.1 |   | 782.25 | 0 | 782.25 | 16572.9 |   |
| 2144 | Night Bus Creative, Inc. | 100000 | 28102.4 |   | 0 | 0 | 0 | 0 | 28102.4 |   | 0 | 0 | 0 | 28102.4 |   |
| 2147 | Firebreak Studio Co., LLC | 25000 | 19362.4 |   | 0 | 0 | 0 | 0 | 19362.4 |   | 0 | 0 | 0 | 19362.4 |   |
| 2151 | Broken Compass Films, LLC | 50000 | 21767.4 |   | 0 | 0 | 0 | 0 | 21767.4 |   | 0 | 0 | 0 | 21767.4 |   |
| 2154 | Silver Ladder Unit, LLC | 50000 | 44652.8 |   | 0 | 0 | 0 | 0 | 44652.8 |   | 0 | 0 | 0 | 44652.8 |   |
| 2157 | Firebreak Films | 100000 | 91090 |   | 0 | 0 | 0 | 0 | 91090 |   | 0 | 0 | 0 | 91090 |   |
| 2159 | West Porch Pictures, LLC | 15000 | 8566.48 |   | 805.65 | 0 | 805.65 | 1611.3 | 10177.8 |   | 3421.15 | 0 | 3421.15 | 11987.6 |   |
| 2163 | Lemon Grove Entertainment | 40000 | 11217.4 |   | 1805.25 | 0 | 1805.25 | 3610.5 | 14827.9 |   | 0 | 0 | 0 | 11217.4 |   |

… (357 more rows and more columns in the original file)

**Sheet: Fri pickups**

| Friday June 12 pickups: who gets a pick ticket |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 79 orders still reserved at 02:00. A ticket prints only if the customer is not on hold. As drawn, nothing prints at 04:00 at all: the print job waits for the close. This list is what comes out when it ends. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Should print and would not |   |   |   | 16 |   |   |   |   |   |   |   |   |   |
| Should not print and would |   |   |   | 6 |   |   |   |   |   |   |   |   |   |
| Right: prints |   |   |   | 54 |   |   |   |   |   |   |   |   |   |
| Right: held |   |   |   | 3 |   |   |   |   |   |   |   |   |   |
| Order | Site | Pickup | Customer | Job | Credit limit | Hold at 02:00 | As drawn: balance | As drawn: hold | As drawn: ticket | BR-0261: balance | BR-0261: hold | BR-0261: ticket | Result |
| 119292 | SCV | 2026-06-12 04:30 | Third Rail Content | B-unit | 50000 |   | 50609.8 | OVER LIMIT | No | 48113.3 |   | Yes | Refused by mistake |
| 119285 | SCV | 2026-06-12 05:00 | Blue Door Films, Inc. | Commercial | 100000 |   | 100713 | OVER LIMIT | No | 99708.3 |   | Yes | Refused by mistake |
| 119288 | NHW | 2026-06-12 05:00 | Candle Unit, LLC | Music video | 250000 |   | 250377 | OVER LIMIT | No | 249720 |   | Yes | Refused by mistake |
| 119284 | SPD | 2026-06-12 05:30 | Amber Films, Inc. | Feature | 25000 |   | 26217.1 | OVER LIMIT | No | 21618.6 |   | Yes | Refused by mistake |
| 119296 | NHW | 2026-06-12 06:00 | Iron Films, LLC | Reshoots | 15000 |   | 15879 | OVER LIMIT | No | 14756.8 |   | Yes | Refused by mistake |
| 119304 | SCV | 2026-06-12 06:00 | Paper Lantern Creative | Pickups | 150000 |   | 150339 | OVER LIMIT | No | 149889 |   | Yes | Refused by mistake |
| 119303 | NHW | 2026-06-12 07:00 | Blue Door Films, Inc. | EP 108 | 100000 |   | 100713 | OVER LIMIT | No | 99708.3 |   | Yes | Refused by mistake |
| 119298 | NHW | 2026-06-12 09:00 | Two Dog Productions | Pilot | 100000 |   | 100999 | OVER LIMIT | No | 99361.1 |   | Yes | Refused by mistake |
| 119300 | NHW | 2026-06-12 09:00 | Concrete Creative, Inc. | Reshoots | 40000 |   | 40318.7 | OVER LIMIT | No | 39686.9 |   | Yes | Refused by mistake |
| 119295 | NHW | 2026-06-12 10:00 | Feather Creative, LLC | Branded | 75000 |   | 75650.4 | OVER LIMIT | No | 73720.4 |   | Yes | Refused by mistake |
| 119282 | SCV | 2026-06-12 13:00 | Concrete Creative, Inc. | Pilot | 40000 |   | 40318.7 | OVER LIMIT | No | 39686.9 |   | Yes | Refused by mistake |
| 119293 | NHW | 2026-06-12 13:00 | Half Moon Media Group, Inc. | Splinter unit | 25000 |   | 25248.9 | OVER LIMIT | No | 24477.6 |   | Yes | Refused by mistake |
| 119290 | SCV | 2026-06-12 14:00 | Silver Ladder Productions, LLC | Splinter unit | 250000 |   | 251634 | OVER LIMIT | No | 249175 |   | Yes | Refused by mistake |
| 119287 | SPD | 2026-06-12 15:00 | Paper Lantern Creative | Short | 150000 |   | 150339 | OVER LIMIT | No | 149889 |   | Yes | Refused by mistake |
| 119297 | NHW | 2026-06-12 16:00 | Back Forty Motion, Inc. | Spec spot | 10000 |   | 10299.3 | OVER LIMIT | No | 9273.34 |   | Yes | Refused by mistake |
| 119302 | SCV | 2026-06-12 16:00 | Amber Films, Inc. | EP 104 | 25000 |   | 26217.1 | OVER LIMIT | No | 21618.6 |   | Yes | Refused by mistake |
| 119313 | SCV | 2026-06-12 05:00 | Zinc Entertainment | Music video | 250000 | COI EXPIRED | 15012 |   | Yes | 14832 | COI EXPIRED | No | Printed by mistake |
| 119311 | NHW | 2026-06-12 06:00 | Firebreak Pictures, Inc. | Branded | 40000 | COI EXPIRED | 7010.86 |   | Yes | 6706.36 | COI EXPIRED | No | Printed by mistake |
| 119312 | NHW | 2026-06-12 08:00 | Fig Tree Pictures, LLC | EP 108 | 250000 | COI EXPIRED | 51760.9 |   | Yes | 51706.9 | COI EXPIRED | No | Printed by mistake |
| 119315 | NHW | 2026-06-12 09:00 | Amber Creative, LLC | Test shoot | 75000 | NSF CHECK | 35592.5 |   | Yes | 35337.5 | NSF CHECK | No | Printed by mistake |
| 119310 | SCV | 2026-06-12 13:00 | Amber Productions, LLC | Splinter unit | 75000 | COI EXPIRED | 36053.3 |   | Yes | 35855.2 | COI EXPIRED | No | Printed by mistake |
| 119306 | NHW | 2026-06-12 16:00 | Orchard Motion | Branded | 150000 |   | 149209 |   | Yes | 150791 | OVER LIMIT | No | Printed by mistake |
| 119308 | NHW | 2026-06-12 05:30 | Orchard Content, Inc. | Pilot | 150000 |   | 150537 | OVER LIMIT | No | 151724 | OVER LIMIT | No | Right, held |
| 119309 | NHW | 2026-06-12 05:30 | Paper Lantern Entertainment, LLC | Test shoot | 10000 |   | 10513 | OVER LIMIT | No | 10623.8 | OVER LIMIT | No | Right, held |
| 119317 | SCV | 2026-06-12 10:00 | Moth Creative, LLC | Spec spot | 40000 | OVER LIMIT | 47280.8 | OVER LIMIT | No | 47280.8 | OVER LIMIT | No | Right, held |
| 119323 | SCV | 2026-06-12 04:30 | Candle Films | Music video | 40000 |   | 30666.2 |   | Yes | 30666.2 |   | Yes | Right, prints |
| 119353 | SCV | 2026-06-12 04:30 | Candle Creative | Music video | 250000 |   | 211071 |   | Yes | 211071 |   | Yes | Right, prints |
| 119363 | SCV | 2026-06-12 04:30 | Yellow Line Media Group, LLC | Commercial | 100000 |   | 31614.8 |   | Yes | 31614.8 |   | Yes | Right, prints |
| 119379 | SCV | 2026-06-12 04:30 | Third Rail Films, Inc. | Branded | 10000 |   | 1410.42 |   | Yes | 1620.82 |   | Yes | Right, prints |
| 119321 | NHW | 2026-06-12 05:00 | Zinc Studio Co., LLC | Feature | 40000 |   | 12416.1 |   | Yes | 12416.1 |   | Yes | Right, prints |
| 119347 | NHW | 2026-06-12 05:00 | Low Tide Entertainment, LLC | Splinter unit | 100000 |   | 22681.3 |   | Yes | 22546.3 |   | Yes | Right, prints |
| 119372 | SCV | 2026-06-12 05:00 | Tin Roof Creative, LLC | Feature | 25000 |   | 10033.7 |   | Yes | 10870.9 |   | Yes | Right, prints |
| 119383 | NHW | 2026-06-12 05:00 | Half Moon Films, Inc. | Pilot | 25000 |   | 8110.82 |   | Yes | 8110.82 |   | Yes | Right, prints |
| 119385 | NHW | 2026-06-12 05:00 | Candle Motion, LLC | EP 104 | 250000 |   | 54423.2 |   | Yes | 54423.2 |   | Yes | Right, prints |
| 119393 | SPD | 2026-06-12 05:00 | Silver Ladder Media Group, Inc. | Pilot | 50000 |   | 6452.48 |   | Yes | 6151.68 |   | Yes | Right, prints |
| 119397 | NHW | 2026-06-12 05:00 | Firebreak Media Group, LLC | Promo | 25000 |   | 7665.83 |   | Yes | 7665.83 |   | Yes | Right, prints |
| 119325 | NHW | 2026-06-12 05:30 | Second Story Creative, LLC | EP 104 | 150000 |   | 15988.6 |   | Yes | 16436.6 |   | Yes | Right, prints |
| 119340 | SCV | 2026-06-12 05:30 | Back Forty Films | Reshoots | 10000 |   | 4355.77 |   | Yes | 4355.77 |   | Yes | Right, prints |
| 119349 | NHW | 2026-06-12 05:30 | Back Forty Entertainment | Branded | 10000 |   | 6822.37 |   | Yes | 6822.37 |   | Yes | Right, prints |
| 119375 | NHW | 2026-06-12 05:30 | Feather Pictures, Inc. | Short | 40000 |   | 8106.66 |   | Yes | 8106.66 |   | Yes | Right, prints |
| 119380 | SCV | 2026-06-12 05:30 | Old Mill Media Group, LLC | Pickups | 25000 |   | 13619.4 |   | Yes | 13619.4 |   | Yes | Right, prints |
| 119329 | NHW | 2026-06-12 06:00 | Tin Roof Pictures, Inc. | Test shoot | 50000 |   | 41872.2 |   | Yes | 41872.2 |   | Yes | Right, prints |
| 119331 | NHW | 2026-06-12 06:00 | Velvet Content, LLC | Short | 40000 |   | 12603.1 |   | Yes | 12603.1 |   | Yes | Right, prints |
| 119358 | NHW | 2026-06-12 06:00 | Feather Unit, Inc. | Music video | 25000 |   | 20570.1 |   | Yes | 20570.1 |   | Yes | Right, prints |
| 119362 | NHW | 2026-06-12 06:00 | Low Tide Films, LLC | Pilot | 10000 |   | 4640.12 |   | Yes | 4640.12 |   | Yes | Right, prints |
| 119391 | NHW | 2026-06-12 06:00 | Tin Roof Entertainment, LLC | Feature | 25000 |   | 2509.48 |   | Yes | 2509.48 |   | Yes | Right, prints |
| 119346 | SCV | 2026-06-12 06:30 | Broken Compass Studio Co., Inc. | Pickups | 50000 |   | 12404.3 |   | Yes | 12404.3 |   | Yes | Right, prints |
| 119398 | SCV | 2026-06-12 06:30 | East Third Entertainment | Commercial | 50000 |   | 31040.2 |   | Yes | 30809.2 |   | Yes | Right, prints |
| 119338 | NHW | 2026-06-12 07:00 | Kite Unit, Inc. | Music video | 50000 |   | 10070.2 |   | Yes | 10070.2 |   | Yes | Right, prints |
| 119322 | NHW | 2026-06-12 08:00 | Back Forty Productions, LLC | Feature | 25000 |   | 18922.6 |   | Yes | 18922.6 |   | Yes | Right, prints |
| 119336 | SCV | 2026-06-12 08:00 | Juniper Studio Co., LLC | Commercial | 150000 |   | 121486 |   | Yes | 121486 |   | Yes | Right, prints |
| 119387 | NHW | 2026-06-12 08:00 | Firebreak Creative, Inc. | Feature | 40000 |   | 34322 |   | Yes | 34322 |   | Yes | Right, prints |

… (27 more rows in the original file)

**Sheet: Thu by line**

| Thursday June 11 by order line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every line at OUT in the extract, 4,982 rows. Feeds the customer and total sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Order | Customer | Name | Barcode | Checked out | Due back | Day rate | Disc % | Day amount | Days billed before | Days per week | First dock scan | As drawn: line ends | As drawn: DAY | As drawn: L&amp;D |
| 2941004 | 118201 | 2619 | Orchard Motion | NHW057430J | 2026-05-30 05:59 | 2026-06-11 17:00 | 145 | 0 | 145 | 3 | 3 | 2026-06-11 15:10 | RET | 0 | 0 |
| 2941006 | 118201 | 2619 | Orchard Motion | NHW040503D | 2026-05-30 06:00 | 2026-06-11 17:00 | 35 | 0 | 35 | 3 | 3 | 2026-06-11 15:11 | RET | 0 | 0 |
| 2941007 | 118201 | 2619 | Orchard Motion | NHW058069G | 2026-05-30 06:00 | 2026-06-11 17:00 | 175 | 0 | 175 | 3 | 3 | 2026-06-11 15:11 | RET | 0 | 0 |
| 2941008 | 118201 | 2619 | Orchard Motion | NHW071081B | 2026-05-30 06:01 | 2026-06-11 17:00 | 18 | 0 | 18 | 3 | 3 | 2026-06-11 15:12 | RET | 0 | 0 |
| 2941009 | 118201 | 2619 | Orchard Motion | NHW061590D | 2026-05-30 06:01 | 2026-06-11 17:00 | 60 | 0 | 60 | 3 | 3 | 2026-06-11 15:12 | RET | 0 | 0 |
| 2941010 | 118201 | 2619 | Orchard Motion | NHW051247K | 2026-05-30 06:01 | 2026-06-11 17:00 | 95 | 0 | 95 | 3 | 3 | 2026-06-11 15:12 | RET | 0 | 0 |
| 2941011 | 118203 | 2603 | Second Story Content, LLC | NHW048169A | 2026-05-30 15:15 | 2026-06-11 18:00 | 210 | 20 | 168 | 4 | 7 | 2026-06-11 20:05 | RET | 0 | 0 |
| 2941012 | 118203 | 2603 | Second Story Content, LLC | NHW051876R | 2026-05-30 15:15 | 2026-06-11 18:00 | 35 | 20 | 28 | 4 | 7 | 2026-06-11 20:06 | RET | 0 | 0 |
| 2941016 | 118203 | 2603 | Second Story Content, LLC | NHW041133E | 2026-05-30 15:15 | 2026-06-11 18:00 | 12 | 20 | 9.6 | 4 | 7 | 2026-06-11 20:06 | RET | 0 | 0 |
| 2941017 | 118203 | 2603 | Second Story Content, LLC | NHW070445W | 2026-05-30 15:15 | 2026-06-11 18:00 | 120 | 20 | 96 | 4 | 7 | 2026-06-11 20:06 | RET | 0 | 0 |
| 2941019 | 118203 | 2603 | Second Story Content, LLC | NHW063138V | 2026-05-30 15:15 | 2026-06-11 18:00 | 100 | 20 | 80 | 4 | 7 | 2026-06-11 20:06 | RET | 0 | 0 |
| 2941020 | 118203 | 2603 | Second Story Content, LLC | NHW055228M | 2026-05-30 15:16 | 2026-06-11 18:00 | 25 | 20 | 20 | 4 | 7 | 2026-06-11 20:07 | RET | 0 | 0 |
| 2941021 | 118203 | 2603 | Second Story Content, LLC | NHW064890D | 2026-05-30 15:16 | 2026-06-11 18:00 | 75 | 20 | 60 | 4 | 7 | 2026-06-11 20:08 | RET | 0 | 0 |
| 2941022 | 118203 | 2603 | Second Story Content, LLC | NHW040644S | 2026-05-30 15:16 | 2026-06-11 18:00 | 35 | 20 | 28 | 4 | 7 | 2026-06-11 20:08 | RET | 0 | 0 |
| 2941023 | 118203 | 2603 | Second Story Content, LLC | NHW042631Y | 2026-05-30 15:17 | 2026-06-11 18:00 | 295 | 20 | 236 | 4 | 7 | 2026-06-11 20:09 | RET | 0 | 0 |
| 2941025 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV043212N | 2026-05-30 13:41 | 2026-06-13 12:00 | 12 | 35 | 7.8 | 3 | 3 |   | OUT | 0 | 0 |
| 2941029 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV070332Z | 2026-05-30 13:42 | 2026-06-13 12:00 | 15 | 35 | 9.75 | 3 | 3 |   | OUT | 0 | 0 |
| 2941030 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV068606M | 2026-05-30 13:42 | 2026-06-13 12:00 | 95 | 35 | 61.75 | 3 | 3 |   | OUT | 0 | 0 |
| 2941031 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV053603J | 2026-05-30 13:42 | 2026-06-13 12:00 | 70 | 35 | 45.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941032 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV042332N | 2026-05-30 13:43 | 2026-06-13 12:00 | 8 | 35 | 5.2 | 3 | 3 |   | OUT | 0 | 0 |
| 2941033 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV064831B | 2026-05-30 13:43 | 2026-06-13 12:00 | 425 | 35 | 276.25 | 3 | 3 |   | OUT | 0 | 0 |
| 2941034 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV069800X | 2026-05-30 13:44 | 2026-06-13 12:00 | 75 | 35 | 48.75 | 3 | 3 |   | OUT | 0 | 0 |
| 2941036 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV068848M | 2026-05-30 13:44 | 2026-06-13 12:00 | 15 | 35 | 9.75 | 3 | 3 |   | OUT | 0 | 0 |
| 2941037 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV050447A | 2026-05-30 13:44 | 2026-06-13 12:00 | 18 | 35 | 11.7 | 3 | 3 |   | OUT | 0 | 0 |
| 2941038 | 118204 | 2463 | Dry Creek Productions, Inc. | SCV043842W | 2026-05-30 13:45 | 2026-06-13 12:00 | 40 | 35 | 26 | 3 | 3 |   | OUT | 0 | 0 |
| 2941039 | 118207 | 3234 | Fig Tree Content, LLC | SPD051591Y | 2026-05-30 13:22 | 2026-06-16 10:00 | 185 | 10 | 166.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941040 | 118207 | 3234 | Fig Tree Content, LLC | SPD062410Y | 2026-05-30 13:22 | 2026-06-16 10:00 | 25 | 10 | 22.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941042 | 118207 | 3234 | Fig Tree Content, LLC | SPD043004H | 2026-05-30 13:22 | 2026-06-16 10:00 | 390 | 10 | 351 | 3 | 3 |   | OUT | 0 | 0 |
| 2941046 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW055546V | 2026-05-30 08:27 | 2026-06-23 12:00 | 35 | 10 | 31.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941047 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW056161Y | 2026-05-30 08:27 | 2026-06-23 12:00 | 12 | 10 | 10.8 | 3 | 3 |   | OUT | 0 | 0 |
| 2941048 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW051976Y | 2026-05-30 08:28 | 2026-06-23 12:00 | 35 | 10 | 31.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941052 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW062457E | 2026-05-30 08:28 | 2026-06-23 12:00 | 18 | 10 | 16.2 | 3 | 3 |   | OUT | 0 | 0 |
| 2941053 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW058915R | 2026-05-30 08:28 | 2026-06-23 12:00 | 425 | 10 | 382.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941057 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW040955E | 2026-05-30 08:29 | 2026-06-23 12:00 | 70 | 10 | 63 | 3 | 3 |   | OUT | 0 | 0 |
| 2941058 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW051549J | 2026-05-30 08:29 | 2026-06-23 12:00 | 65 | 10 | 58.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941060 | 118210 | 2721 | Lemon Grove Unit, Inc. | NHW061339Z | 2026-05-30 08:29 | 2026-06-23 12:00 | 55 | 10 | 49.5 | 3 | 3 |   | OUT | 0 | 0 |
| 2941061 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW065938F | 2026-05-30 18:45 | 2026-06-11 12:00 | 140 | 0 | 140 | 3 | 3 | 2026-06-11 05:41 | RET | 0 | 0 |
| 2941062 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW053844H | 2026-05-30 18:45 | 2026-06-11 12:00 | 18 | 0 | 18 | 3 | 3 | 2026-06-11 05:42 | RET | 0 | 0 |
| 2941063 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW051604G | 2026-05-30 18:46 | 2026-06-11 12:00 | 8 | 0 | 8 | 3 | 3 | 2026-06-11 05:42 | RET | 0 | 0 |
| 2941065 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW052110W | 2026-05-30 18:46 | 2026-06-11 12:00 | 25 | 0 | 25 | 3 | 3 | 2026-06-11 05:42 | RET | 0 | 0 |
| 2941069 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW054295A | 2026-05-30 18:46 | 2026-06-11 12:00 | 195 | 0 | 195 | 3 | 3 | 2026-06-11 05:43 | RET | 0 | 0 |
| 2941073 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW056411J | 2026-05-30 18:47 | 2026-06-11 12:00 | 85 | 0 | 85 | 3 | 3 | 2026-06-11 05:44 | RET | 0 | 0 |
| 2941074 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW052334E | 2026-05-30 18:47 | 2026-06-11 12:00 | 60 | 0 | 60 | 3 | 3 | 2026-06-11 05:44 | RET | 0 | 0 |
| 2941075 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW053773V | 2026-05-30 18:47 | 2026-06-11 12:00 | 165 | 0 | 165 | 3 | 3 | 2026-06-11 05:44 | RET | 0 | 0 |
| 2941076 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW051313Y | 2026-05-30 18:48 | 2026-06-11 12:00 | 275 | 0 | 275 | 3 | 3 | 2026-06-11 05:45 | RET | 0 | 0 |
| 2941078 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW052782T | 2026-05-30 18:48 | 2026-06-11 12:00 | 140 | 0 | 140 | 3 | 3 | 2026-06-11 05:45 | RET | 0 | 0 |
| 2941079 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW061644H | 2026-05-30 18:48 | 2026-06-11 12:00 | 145 | 0 | 145 | 3 | 3 | 2026-06-11 05:45 | RET | 0 | 0 |
| 2941080 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW051826B | 2026-05-30 18:49 | 2026-06-11 12:00 | 350 | 0 | 350 | 3 | 3 | 2026-06-11 05:46 | RET | 0 | 0 |
| 2941081 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW056249M | 2026-05-30 18:49 | 2026-06-11 12:00 | 60 | 0 | 60 | 3 | 3 | 2026-06-11 05:47 | RET | 0 | 0 |
| 2941082 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW068260A | 2026-05-30 18:49 | 2026-06-11 12:00 | 100 | 0 | 100 | 3 | 3 | 2026-06-11 05:47 | RET | 0 | 0 |
| 2941083 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW044413Z | 2026-05-30 18:50 | 2026-06-11 12:00 | 295 | 0 | 295 | 3 | 3 | 2026-06-11 05:48 | RET | 0 | 0 |
| 2941084 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW051049B | 2026-05-30 18:50 | 2026-06-11 12:00 | 12 | 0 | 12 | 3 | 3 | 2026-06-11 05:48 | RET | 0 | 0 |
| 2941085 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW045728C | 2026-05-30 18:50 | 2026-06-11 12:00 | 25 | 0 | 25 | 3 | 3 | 2026-06-11 05:49 | RET | 0 | 0 |
| 2941086 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW053456D | 2026-05-30 18:51 | 2026-06-11 12:00 | 70 | 0 | 70 | 3 | 3 | 2026-06-11 05:50 | RET | 0 | 0 |
| 2941087 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW050608W | 2026-05-30 18:51 | 2026-06-11 12:00 | 8 | 0 | 8 | 3 | 3 | 2026-06-11 05:50 | RET | 0 | 0 |
| 2941088 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW062398N | 2026-05-30 18:51 | 2026-06-11 12:00 | 90 | 0 | 90 | 3 | 3 | 2026-06-11 05:51 | RET | 0 | 0 |
| 2941089 | 118213 | 2301 | Paper Lantern Motion, LLC | NHW054029H | 2026-05-30 18:52 | 2026-06-11 12:00 | 210 | 0 | 210 | 3 | 3 | 2026-06-11 05:51 | RET | 0 | 0 |

… (4,925 more rows and more columns in the original file)

**Sheet: Thu scans**

| Every dock scan, 06/10 23:52 to 06/12 08:40 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Where each scan goes as drawn and under BR-0261. 1,624 rows. |   |   |   |   |   |   |   |   |   |
| Scan | Barcode | Site | Scanned | Cond. | As drawn | Order | Customer | Should be | Order |
| 7718341 | NHW043192B | NHW | 2026-06-10 23:52 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718342 | NHW061379Y | NHW | 2026-06-10 23:52 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718343 | NHW048235Y | NHW | 2026-06-10 23:52 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718344 | NHW044385C | NHW | 2026-06-10 23:53 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718345 | NHW060595S | NHW | 2026-06-10 23:53 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718346 | NHW042447Z | SPD | 2026-06-10 23:54 | DM | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718347 | NHW061214W | SCV | 2026-06-10 23:54 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718348 | NHW064561D | NHW | 2026-06-10 23:55 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718349 | NHW065045A | NHW | 2026-06-10 23:55 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718350 | NHW069674T | NHW | 2026-06-10 23:56 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718351 | NHW047763E | NHW | 2026-06-10 23:56 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718352 | NHW067482B | NHW | 2026-06-10 23:57 | OK | Posted | 118877 | Dry Creek Motion, LLC | Posted | 118877 |
| 7718353 | NHW061214W | SCV | 2026-06-11 00:09 | OK | Reject: NO OPEN LINE |   |   | Reject: SECOND READ |   |
| 7718354 | SPD065959W | SPD | 2026-06-11 00:20 | OK | Posted | 118746 | Moth Unit | Posted | 118746 |
| 7718355 | SPD043822G | SPD | 2026-06-11 00:20 | OK | Posted | 118746 | Moth Unit | Posted | 118746 |
| 7718356 | SPD057456W | SPD | 2026-06-11 00:21 | OK | Posted | 118746 | Moth Unit | Posted | 118746 |
| 7718357 | SPD058102B | SPD | 2026-06-11 00:22 | OK | Posted | 118746 | Moth Unit | Posted | 118746 |
| 7718358 | SPD053789P | SPD | 2026-06-11 00:22 | OK | Posted | 118746 | Moth Unit | Posted | 118746 |
| 7718359 | SPD047906W | SPD | 2026-06-11 00:26 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718360 | SPD053725E | SPD | 2026-06-11 00:26 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718361 | SPD070171A | SPD | 2026-06-11 00:27 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718362 | SPD069530W | SPD | 2026-06-11 00:27 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718363 | SPD048769C | SPD | 2026-06-11 00:28 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718364 | SPD049487A | SPD | 2026-06-11 00:28 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718365 | SPD057183X | SPD | 2026-06-11 00:29 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718366 | SPD046050M | SPD | 2026-06-11 00:30 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718367 | SPD069530W | SPD | 2026-06-11 00:30 | OK | Reject: NO OPEN LINE |   |   | Reject: SECOND READ |   |
| 7718368 | SPD042153W | SPD | 2026-06-11 00:30 | OK | Posted | 118324 | Juniper Motion, LLC | Posted | 118324 |
| 7718369 | NHW049238F | NHW | 2026-06-11 00:32 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718370 | NHW050209N | NHW | 2026-06-11 00:32 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718371 | NHW069654J | NHW | 2026-06-11 00:33 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718372 | NHW057062N | NHW | 2026-06-11 00:34 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718373 | NHW063442B | NHW | 2026-06-11 00:34 | DM | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718374 | NHW068956Y | NHW | 2026-06-11 00:34 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718375 | NHW050306C | NHW | 2026-06-11 00:35 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718376 | NHW043343A | NHW | 2026-06-11 00:36 | OK | Posted | 118490 | Kite Unit, Inc. | Posted | 118490 |
| 7718377 | SCV048229Y | SCV | 2026-06-11 00:42 | OK | Posted | 118630 | Red Awning Creative, Inc. | Posted | 118630 |
| 7718378 | SCV065288E | SCV | 2026-06-11 00:42 | OK | Posted | 118630 | Red Awning Creative, Inc. | Posted | 118630 |
| 7718379 | SCV064523V | SCV | 2026-06-11 00:42 | OK | Posted | 118630 | Red Awning Creative, Inc. | Posted | 118630 |
| 7718380 | SCV066388P | SCV | 2026-06-11 00:43 | OK | Posted | 118630 | Red Awning Creative, Inc. | Posted | 118630 |
| 7718381 | SCV062576W | SCV | 2026-06-11 00:43 | OK | Posted | 118630 | Red Awning Creative, Inc. | Posted | 118630 |
| 7718382 | NHW046769A | NHW | 2026-06-11 00:45 | OK | Posted | 118234 | Red Awning Unit, Inc. | Posted | 118234 |
| 7718383 | NHW056385B | NHW | 2026-06-11 00:45 | OK | Posted | 118234 | Red Awning Unit, Inc. | Posted | 118234 |
| 7718384 | NHW063255Z | NHW | 2026-06-11 00:45 | OK | Posted | 118234 | Red Awning Unit, Inc. | Posted | 118234 |
| 7718385 | NHW052030E | NHW | 2026-06-11 00:45 | OK | Posted | 118234 | Red Awning Unit, Inc. | Posted | 118234 |
| 7718386 | SPD051360R | SPD | 2026-06-11 00:46 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718387 | SPD071633Y | SPD | 2026-06-11 00:46 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718388 | SPD042362E | SPD | 2026-06-11 00:46 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718389 | SPD064609V | SPD | 2026-06-11 00:47 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718390 | SPD063268N | SPD | 2026-06-11 00:48 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718391 | SPD062024P | SPD | 2026-06-11 00:48 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718392 | SPD065628P | SPD | 2026-06-11 00:48 | OK | Posted | 118908 | Low Tide Media Group, LLC | Posted | 118908 |
| 7718393 | NHW048121T | NHW | 2026-06-11 01:30 | OK | Posted | 118317 | Third Rail Films, Inc. | Posted | 118317 |
| 7718394 | NHW058508A | NHW | 2026-06-11 01:31 | OK | Posted | 118317 | Third Rail Films, Inc. | Posted | 118317 |
| 7718395 | NHW049839G | NHW | 2026-06-11 01:31 | OK | Posted | 118317 | Third Rail Films, Inc. | Posted | 118317 |
| 7718396 | NHW050249C | NHW | 2026-06-11 01:31 | OK | Posted | 118317 | Third Rail Films, Inc. | Posted | 118317 |
| 7718397 | NHW054329W | NHW | 2026-06-11 01:32 | OK | Posted | 118317 | Third Rail Films, Inc. | Posted | 118317 |

… (1,567 more rows in the original file)

**Sheet: Rule check**

| BR-0261 rule by rule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Does v0.4 do it, and where v0.5 does. |   |   |   |   |   |   |
| Rule | What it asks | v0.4 | v0.4 box | What v0.4 does | v0.5 box | Thursday |
| B-1 | A day rate for every day on rent | No | 3.2 | Bills lines still out at 02:00, not lines on rent that day | 3.1 to 3.9 | 1,390 lines wrong |
| B-2 | Pickup day bills only if it left before 15:00 | No | 3.2 | No check | 3.4 | 611 lines billed, \$49,947.20 |
| B-3 | Return day bills if scanned at 10:00 or later | No | 3.2, 2.9 | Never bills a return day. The scan time is thrown away | 3.5, 2.6 | 687 lines not billed, \$60,825.85, and 5 turnarounds |
| B-4 | No more than DaysPerWeek in a rental week | No | 3.4 | WK\_RESET clears the count on Sunday at 00:15, before Saturday bills at 02:00 | 3.2, 3.3 | Does not show on a Thursday. 1,266 full lines due back Saturday or later, about \$106,900, would bill again that Saturday |
| B-5 | DayRate less DiscPct, to the cent | Yes | 3.6 |   | 3.8 |   |
| B-6 | A late item keeps billing | No | 4.9, 3.2 | Set to LATE, then not found by 3.2 the next night | 4.6 note, 3.1 | 373 lines go to LATE and stop billing. 108 of them are really late |
| B-7 | One DAY charge a day, with the business date | No | 3.7 | Dated with the run date | 3.9, C on NC-08 | All 2,365 dated 06/12 |
| R-1 | Scans before 02:00 tonight, later ones next night | No | 1.2, 0.9 | Scans during the run are flagged and lost | 1.2, 5.7 | 87 lost |
| R-2 | Post to the order it came back from | No | 2.3 | Picks the newest order | 2.1 | 37 wrong |
| R-3 | Reject list for the dock lead | Yes | 1.6, 2.5 | Works, but the second read of a turnaround closes a line | 1.5, 2.3, 2.5 | 6 |
| R-4 | DM goes to QC | Partly | 2.8 | Sends items to QC that are already out with someone else | 2.8 to 2.13 | 3 damaged items had gone out again |
| L-1 | Late from 10:00 the day after it was due | No | 4.2 | Uses 02:00 the next day, so items due today count | 4.1 | 265 early notices |
| L-2 | L&amp;D at 14 full days to the business date | No | 4.4, 4.9 | Bills at 13 days. Later, LATE lines never get here at all | 4.2 to 4.5 | 3 items, \$36,000.00, a day early |
| L-3 | Late counts as out everywhere | No | 4.9 | Shows as available on the portal and vanishes from the counter screen | No LATE status | 373 items |
| C-1 | Every charge in the balance once | No | 5.4 | Twice | 5.5 and the trigger | \$248,466.85 too much |
| C-2 | Over limit after tonight goes on hold | No | 5.5 | Tests the doubled balance | 5.9 | 22 held by mistake, 3 missed |
| C-3 | Only Accounting takes a hold off | No | 5.7 | Takes off every kind | No such box | 9 taken off |
| O-1 | 02:00, seven nights | Yes | 0.1 |   | 0.1 |   |
| O-2 | All or nothing | No | 7.2 to 7.6 | After one error each page saves by itself | 5.1 to 5.11, 7.2 | Not part of the Thursday replay |
| O-3 | Nothing times out | No | 0.2 | Locks from 02:00:43 to 05:14 | 5.1 to 5.11 | 229 of 256 customers with gear out |
| O-4 | Availability before 03:15 | No | NC-06 | 05:14 | NC-06, about 02:25 |   |
| O-5 | Pick tickets at 04:00 with tonight's holds | No | 0.2 | Wait until 05:14 | 5.9, done minutes after 02:00 | 22 of 79 wrong as well |
| O-6 | Charges in the 03:30 export | No | 3.7 | Wrong date, and not saved yet | 3.9 | All missed |
| O-7 | A rerun bills nobody twice | No | 7.6, 0.11 | Nothing checks | 0.4, B and C on NC-08 | v0.5 logic: failed on purpose, rerun, same totals |

**Sheet: Judgment calls**

| Calls I made, and what I could not check |   |   |   |
|---|---|---|---|
| Anything here can be changed. Box numbers are v0.5 unless it says v0.4. |   |   |   |
| Calls |   |   |   |
|   | Call | Why | Who may want to change it |
| 1 | All-or-nothing (O-2) covers returns, charges, balances, holds, notices and the scan flags. Availability is saved separately, after. | It holds no money and can be rebuilt any time. In the same transaction it is what fills the log and blocks the counter. | Ashley |
| 2 | Late items stay at status OUT. The LATE status is not used. | Every proc, two indexes and probably the counter program look for OUT. Nothing sets LATE today, so nothing has to change. | Bruce, Scott |
| 3 | One late notice per line per due date. | BR-0261 says the close queues a notice. It does not say every night. v0.4 also sent one. | Bruce |
| 4 | A customer already on hold for another reason keeps that reason when they go over limit. | Otherwise LEGAL or NSF CHECK would turn into OVER LIMIT and could be released by mistake. No customer on Thursday was in this position. | Ashley |
| 5 | The first dock read sets the return time. If any read is DM, the item goes to QC. | The 10:00 rule needs one time. A missed DM would put a damaged item on the shelf. | Nancy |
| 6 | A damaged item that has already gone out again stays out, and goes on the reject list. | It is not in the building. Three on Thursday. | Nancy |
| 7 | An item out before 15:00 and back before 10:00 the same day is free. | B-2 and B-3 each make a day free, so either one does. None on Thursday. | Ashley |
| 8 | The weekly count is cleared inside Sunday's close. WK\_RESET is retired. | At 00:15 it runs before Saturday is billed. | Ashley |
| 9 | An order closes when its last open line goes to L&amp;D. | Otherwise it stays open for good. BR-0261 does not say. Two on Thursday: 119276 and 119277. | Ashley |
| 10 | If the close fails for good, pick tickets still print at 04:00 on the old holds and the on-call DBA and Bruce are told. | 04:00 does not move (O-5). | Bruce |
| 11 | A missed night is closed first, on the next run. | Otherwise its charges are never billed. | Ashley |
| 12 | READ\_COMMITTED\_SNAPSHOT stays off. | It would stop screens waiting but not counter charges, and pick tickets could print on old holds without anyone knowing. With a short posting step it is not needed. | DBA |
| 13 | The log file and recovery model stay as they are. | v0.5 does not need more log. FULL recovery is what the insurer was promised. | DBA |
| 14 | "Normal night" is Scott's June 3 counts, 1,388 scans. | The 28-night LEGACY\_CLOSE average is about 1,410, so it is typical. |   |
| Not checked or not known |   |   |   |
|   | What | Why it matters | Who knows |
| 1 | v0.5 has not run on SQL Server. I ran its logic against the Thursday extract in SQLite, and it matched a separate row-by-row calculation to the cent: charges, balances, holds, lines and items. | Amounts are tested. Speed and locking are not. See the tests on NC-08. | Scott |
| 2 | NC-05 in under 10 seconds is a target. | If it cannot stay well under 30 on TEST-SQL02 at 1.6 times June, do not go live. | Scott |
| 3 | How long SQL Server takes to undo a close that filled the log. | I assumed at least as long as the work took. |   |
| 4 | What LEGACY\_CLOSE prints. | It failed on 05/26 with "printer offline". BR-0261 does not mention a printout, so someone may be about to lose one. | Nancy, Ashley |
| 5 | The counter program's own SQL. | I only have the procs in the script. Other screens may wait on the same rows. | Scott |
| 6 | Items in QC or repair count as owned, so they can show as available. | That is how the Sunday rebuild does it today. v0.5 does the same. Worth asking if it is right. | Bruce |
| 7 | Reserved lines are not in the extract. | Availability could not be replayed, only counted. |   |
| 8 | The clocks go forward on 03/14/2027. 02:00 does not exist that night. | The job will start late or not at all, and the web feed at 03:15 will be behind. Someone should be watching that night. | DBA |

## NightlyClose\_Workflow\_v0.5.pdf

[Open the file](output/NightlyClose_Workflow_v0.5.pdf) · PDF, 30 KB

```
--- page 1 of 9 ---
NC-00   Overview
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
1 of 9
Start: SQL Agent job
NIGHTLY_CLOSE, every
day 02:00
0.1
SET XACT_ABORT ON,
DEADLOCK_PRIORITY LOW,
LOCK_TIMEOUT 5000. Ask for application
lock NIGHTLY_CLOSE (sp_getapplock,
session, no wait)
0.2
Lock granted?
0.3
@BusinessDate = day after the last date with an OK
row for NC-05 in BatchLog. @CutOff = 02:00 on the
day after @BusinessDate
0.4
Now at or after @CutOff?
0.5
NC-01
Load return scans
0.6
NC-02
Match returns
0.7
NC-03
Work out rental
0.8
NC-04
Late and loss
0.9
NC-05
Post, balances and credit
hold
0.10
Insert BatchLog: ALREADY
RUNNING
0.13
NC-06
Refresh availability
0.11
End
0.12
Yes
Yes
No
No
SQL error in any box, on any page
NC-07
Error and restart
Runs unattended. Replaces the 23:30 LEGACY_CLOSE job. See NC-08 for the database and schedule changes that go in with it, and
the cut-over order.
NC-01 to NC-04 only read RentalDB and fill work tables. They hold nothing up. NC-05 is the only page that posts money or returns, in
one transaction: all of the night goes in or none of it. NC-06 runs after that is saved and commits a few types at a time.
@BusinessDate is the day being closed. No box on NC-01 to NC-05 uses GETDATE for a date.
0.4: a night that was missed is closed first, oldest first, then the job comes back for the next date. A date that is already closed goes to
0.11, so running the job again bills nobody twice.
Box numbers start fresh in 0.5. A box number does not mean the same box as in 0.4.
Key
Start / end
Step
Decision
See other sheet
Off-page connector
Transaction
statement

--- page 2 of 9 ---
NC-01   Load return scans
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
2 of 9
From NC-00
Drop if there, then create empty: #Scan,
#Line, #Bill, #Reject, #Late (columns on
NC-08)
1.1
Copy ScanStaging rows with ProcessedFlag =
N and ScannedAt before @CutOff into #Scan,
with ScanID
1.2
Look up every #Scan row in Asset by
barcode
1.3
Item found?
1.4
#Reject: UNKNOWN BARCODE
1.5
Keep AssetID on the #Scan row
1.6
To NC-02
No
Yes
On NC-01 to NC-05 a box is one SQL statement over the whole set, not a cursor. A diamond is the WHERE or CASE that splits the set, so
both ways out are taken on the same night by different rows.
1.2: scans taken at or after 02:00 stay at ProcessedFlag = N for the next night. A run started again at 09:00 still stops at 02:00.
Serialized items only. Bulk (cable, stands, expendables) stays in the counter module and is not part of this job.
The dock keeps scanning while we run. 5.7 flags the ScanIDs in #Scan and no others.

--- page 3 of 9 ---
NC-02   Match returns
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
3 of 9
From NC-01
For each #Scan row with an AssetID: the
OrderLine for this AssetID with status OUT and
CheckedOutAt before ScannedAt. If there is more
than one take the latest CheckedOutAt
2.1
Line found?
2.2
First read of this line? (lowest
ScanID)
2.4
Add the line to #Line: outcome RET,
ReturnedAt = ScannedAt, dock site.
Condition = DM if any read of this line is DM
2.6
#Reject: NO OPEN LINE
2.3
#Reject: SECOND READ
2.5
Item already out again? (Asset
CurrentOrderLineID is not this
line)
2.7
Condition OK?
2.8
#Line: item status IN
2.9
#Line: item status QC
2.10
#Line: item status blank. Asset row is left as
the counter set it
2.11
Condition DM?
2.12
#Reject: DAMAGED, OUT AGAIN
2.13
To NC-03
Yes
Yes
No
No
No
Yes
No
Yes
Yes
No
2.1: an item that came back and went straight out again has two lines at OUT. The scan
belongs to the line that left before the scan (R-2). IX_OrderLine_Open covers this
lookup.
2.4: the QC bench reads some items twice. The first read sets the return time, because
the 10:00 rule is judged on it.
2.13: the item went out again before anyone acted on the DM scan. The line still posts.
The reject row tells the dock lead.
Nothing on this page writes to RentalDB. Orders are closed in 5.3.

--- page 4 of 9 ---
NC-03   Work out rental
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
4 of 9
From NC-02
Add to #Line every other OrderLine with status OUT.
On every #Line row keep order, customer,
DaysPerWeek and week count = DaysBilledThisWk
3.1
Is @BusinessDate a Sunday?
3.2
Week count = 0 on every #Line row
3.3
CheckedOutAt before 15:00 on
@BusinessDate?
3.4
Still out, or ReturnedAt at or after 10:00 on
@BusinessDate?
3.5
Week count less than DaysPerWeek on the
order?
3.6
No charge. Week count stays as it is
3.7
Amount = DayRate less DiscPct,
rounded to cents
3.8
#Bill: type DAY, the line's order and customer,
ChargeDate = @BusinessDate, amount
3.9
#Line: add 1 to week count
3.10
To NC-04
Yes
No
Yes
Yes
No
No
No
Yes
3.4 also drops lines that left after midnight. They belong to the next business date.
3.5: a return scanned after midnight was on rent all of @BusinessDate, so it bills.
3.3 replaces the weekly job. WK_RESET at Sunday 00:15 would clear the count
before Saturday is billed.
Past-due lines are still OUT and bill here like any other (B-6).

--- page 5 of 9 ---
NC-04   Late and loss
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
5 of 9
From NC-03
#Line row still out and DueBackAt before
@BusinessDate?
4.1
Days past due = @BusinessDate
minus the due back date
4.2
14 days or more?
4.3
#Bill: type LND, amount = ReplacementCost
from EquipType, ChargeDate =
@BusinessDate
4.4
#Line: outcome LND, item status LOST
4.5
Late notice already queued for
this due date?
4.6
#Late: one row for the line
4.7
To NC-05
Yes
Yes
No
No
Yes
No
A late line keeps status OUT. The LATE status from CR-2217 is not used: billing, returns, availability, the web feed, the weekly count
and the counter screen all look for OUT, so a line at LATE would drop out of all of them (B-6, L-3).
4.6: MailQueue has a row for this line with Template = LATE NOTICE and QueuedAt on or after DueBackAt.
L&D = loss and damage. The day of rental from NC-03 still bills (L-2).

--- page 6 of 9 ---
NC-05   Post, balances and credit hold
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
6 of 9
From NC-04
BEGIN TRAN
5.1
OrderLine, every changed #Line row, one
update: status RET or LND, ReturnedAt,
DaysBilledThisWk = week count. Only where
status is still OUT
5.2
RentalOrder: status CLS on orders with a
line set to RET or LND in 5.2 and no line left
OUT
5.3
Asset, where #Line has an item status and
CurrentOrderLineID is still this line: new status. Returned
items also get site = dock site, current order line blank,
last move = scan time
5.4
Insert Charge from #Bill: type, the line's order and
customer, ChargeDate = @BusinessDate,
CreatedBy = NCLOSE. trg_Charge_AI adds it to
OpenBalance
5.5
Insert ScanReject from #Reject. Insert
MailQueue from #Late, Template = LATE
NOTICE
5.6
ScanStaging: ProcessedFlag = Y for the
ScanIDs in #Scan, no others
5.7
Rows touched in 5.2 and 5.4 to 5.7 the
same as the work tables?
5.8
To NC-07
Customer: CreditHold = 1, HoldReason = OVER
LIMIT, where the customer is in #Bill, CreditHold = 0
and OpenBalance is over CreditLimit
5.9
Insert BatchLog: NC-05,
@BusinessDate, OK, start and end
time
5.10
COMMIT TRAN
5.11
Back to NC-00
No
Yes
This page is the only one that holds up the counter, so it has to be short: target 10 seconds, limit 30 (O-3). Nothing is worked out here, only
written, by primary key.
5.2 and 5.5 go in slices of 2,000 rows, all inside this one transaction. A single statement over 5,000 rows would lock the whole table, and
August to October gets there.
5.5: trg_Charge_AI has to be the multi-row version on NC-08 first. No box adds to OpenBalance. The trigger does it, once, for this job and for
the counter.
5.9: no box takes a hold off or changes the reason on one (C-3).
5.8: No raises error 50001 and nothing is saved. 5.10 is inside the transaction, so charges and the OK row are saved together.

--- page 7 of 9 ---
NC-06   Refresh availability
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
7 of 9
From NC-00
@Today = today's date from the
clock (not @BusinessDate)
6.1
Another 37 equipment types?
6.2
Between 03:10 and 03:25?
6.3
Owned = count of Asset for type and site, status
not LOST
6.4
Out = count of OrderLine, status OUT, due back on
or after this day. Past-due lines count as out every
day
6.5
Reserved = count of OrderLine, status RES,
pickup and due dates cover this day
6.6
#Avail: Available = Owned less Out less Reserved,
37 types x 3 sites x 180 days from @Today
6.7
BEGIN TRAN
6.8
AvailabilityCalendar, these types: delete days
before @Today, update rows that differ from
#Avail, insert rows that are missing
6.9
COMMIT TRAN
6.10
To NC-07
Insert BatchLog: NC-06, @Today,
OK, start and end time
6.11
Back to NC-00
Yes
No
No
Yes
6.4 to 6.7 are one SELECT, the same one usp_AvailFullRebuild runs on Sundays, with today in place of its own date. It reads only. The
transaction is just 6.9.
3,480 types in 95 passes of up to 37 types, 19,980 rows a pass. Measured on Sundays: about 21 minutes for all of it, so done by about
02:25.
The web feed at 03:15 asks for today through today + 179, so this page uses the clock date. 6.3 keeps out of its way. Yes raises error
50002.
Kept apart from NC-05 on purpose. It holds no money and can be rebuilt any time. If it fails, the close stands.

--- page 8 of 9 ---
NC-07   Error and restart
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
8 of 9
Any box, any page
Catch the error: number, message,
page (NC-nn)
7.1
If a transaction is open:
ROLLBACK TRAN
7.2
Insert BatchLog: page,
@BusinessDate, FAIL, error number,
message
7.3
Deadlock, lock timeout or row count?
(1205, 1222, 50001)
7.4
Fewer than 3 retries so far in this
run?
7.5
Wait 30 seconds
7.6
Failed on NC-06?
7.7
Back to 6.2 on NC-06
Back to 0.4 on
NC-00
Page and e-mail the DBA on call. E-mail counter
lead and Accounting: which date is not closed, which
page failed
7.8
End, job reported as failed
7.9
Yes
Yes
No
Yes
No
No
A rollback undoes the whole of NC-05, never part of it, so after an error on NC-01 to NC-05 the night is as it was at 02:00 and the
job goes back to 0.4. It never goes on to the next page.
After an error on NC-06 the night is already closed. Only the type batch that failed is undone.
Any other error (log full, bad data, 50002) is not retried. It would fail the same way again.
ON CALL. Fix the cause and start the job again from the top. 0.4 finds the right date.
- Closed by 03:25: nothing else to do.
- Closed after 03:30: run usp_ARExport for that date. The schedule will not pick it up later.
- Closed after 04:00: pick tickets have printed on the old holds, because 04:00 does not move. Give the counter lead the
customers that went on hold and have pickups today.
- NC-06 not finished by 03:10: the feed sends what is in the table. After 03:25 run the job again, then WEB_AVAIL_FEED.
Server restart: SQL Server undoes an open NC-05 by itself. The job does not restart by itself. Start it by hand.

--- page 9 of 9 ---
NC-08   Work tables and changes that go in with the job
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval / DBA
Date
06/17/2026
Version
0.5
Sheet
9 of 9
Work tables (created in 1.1, tempdb, gone when the job ends)
Table
Columns
#Scan
ScanID (key), Barcode, SiteID, ScannedAt, ConditionCode, AssetID, OrderLineID
#Line
OrderLineID (key), AssetID, OrderID, CustomerID, outcome (OUT, RET, LND), CheckedOutAt, DueBackAt,
ReturnedAt, dock site, condition, item status (IN, QC, LOST or blank), DaysPerWeek, old week count, week count
#Bill
OrderLineID + ChargeType (key), OrderID, CustomerID, ChargeDate, Amount
#Reject
ScanID, Reason. One scan can have two rows
#Late
OrderLineID (key)
#Avail
TypeID + SiteID + CalDate (key), QtyOwned, QtyOut, QtyReserved, QtyAvail. Created in 6.7, emptied each pass
Cut-over, in this order
Step
What
1
Find out what LEGACY_CLOSE prints and who uses it. It failed on 05/26 with printer offline, so it prints something.
BR-0261 does not mention it.
2
Database changes B to F go in, after the tests pass on TEST-SQL02.
3
LEGACY_CLOSE runs at 23:30 for the last time. Call that day D.
4
Next morning: LEGACY_CLOSE and WK_RESET off the schedule. Change A goes in. We cannot see how
LEGACY_CLOSE inserts charges, so the trigger does not change under it.
5
Insert one BatchLog row: NC-05, BusinessDate = D, OK. This is what 0.4 counts from.
6
NIGHTLY_CLOSE on. Its first run is 02:00 on D + 2 and it closes D + 1.
Database changes
Change
A
trg_Charge_AI rewritten to total all inserted rows by customer:
UPDATE c SET OpenBalance = c.OpenBalance + i.Amt FROM dbo.Customer c JOIN (SELECT CustomerID, SUM(Amount) AS Amt
FROM inserted GROUP BY CustomerID) i ON i.CustomerID = c.CustomerID
The 2014 version adds one row and ignores the rest. Counter charges, one at a time, work the same as before.
B
BatchLog: add BusinessDate date NULL and RunStatus varchar(4) NULL. Unique index on JobName, BusinessDate where
PageCode = NC-05 and RunStatus = OK, so a date can only be closed once. JobName is NIGHTLY_CLOSE on every row.
C
Charge: unique index on OrderLineID, ChargeDate, ChargeType where CreatedBy = NCLOSE. Second guard for B-7 and O-7.
Before adding it check that usp_AddCounterCharge was created with QUOTED_IDENTIFIER ON (sys.sql_modules), or counter
charges will fail.
D
MailQueue: index on OrderLineID, Template. Used by 4.6.
E
usp_ARExport: optional @ChargeDate, default yesterday as now. Needed for a late close.
F
BatchLog: insert permission for the job account. NC-07 writes to it after the rollback.
Schedule
Job
Change
NIGHTLY_CLOSE
Daily 02:00. No retry attempts on the Agent step, NC-07 does that. Notify the DBA on call on failure.
LEGACY_CLOSE
Off at cut-over. Never both on the same business date.
WK_RESET
Off at cut-over. 3.2 and 3.3 do it.
AVAIL_FULL_SUNDAY
Stays. NC-06 is done hours before 05:00.
WEB_AVAIL_FEED,
AR_EXPORT, PICK_TICKETS
No change: 03:15, 03:30, 04:00.
Tests on TEST-SQL02 before cut-over
Test
Pass mark
1 Thursday
Thursday June 11 restored and closed. 2,359 DAY charges for $205,242.40, 3 LND for $11,625.00, 1,371 returns,
83 reject rows, 111 notices, 8 new holds. Every customer matches the workbook to the cent.
2 Kill it
Kill the session during NC-05, then start the job again. Same totals as test 1, nobody billed twice.
3 Busy night
1.6 times June, with counter screens, checkouts, counter charges and dock scans running against it. NC-05 holds
locks under 10 seconds and no call waits 30.
4 Weekend
Close a Saturday, then a Sunday. No line bills more than DaysPerWeek in either week.
5 Missed
night
Skip a night. The next run closes both dates, oldest first.
Tests, continued
Test
Pass mark
6 Availability
All 95 passes. Done within 45 minutes, log use stays under 4,096 MB, and the table matches
usp_AvailFullRebuild run straight after.
7 Log shipping
Log backups for the night reach BCR-SQLDR inside the 15 minute promise.
```
