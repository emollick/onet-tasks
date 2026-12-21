# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-26-041\_Retail\_Scan\_Data\_Proposal.docx

[Open the file](inputs/IT-26-041_Retail_Scan_Data_Proposal.docx) · Word document, 39 KB

| **Intake no.** | **IT-26-041**                                 |
|----------------|-----------------------------------------------|
| Submitted by   | David Vandenberg, Director of Retail Programs |
| Date           | May 4, 2026                                   |
| Asking for     | Steering committee approval to start in June  |
| Wanted live    | September 1, 2026                             |

#### What we want to do

Our convenience store customers ring up thousands of sales a day, and three manufacturers will pay to see them. They want item-level sales by store, every week, in their own file layouts. Chains with an IT department send this themselves. Our independents can't, and they have been asking us to do it for them.

We want IT to collect a daily sales file from every store, match the items to our item master, send the weekly files to the manufacturers, and give each store owner a one-page report every morning. Two of our competitors already offer this, and we have lost accounts over it.

#### How it would work

- Each store's register system sends yesterday's sales after midnight.

- The load runs on ERPPRD at the end of the nightly batch, so scan data sits with everything else and we don't pay for another system.

- Each store owner gets the daily report by email by 6:30 a.m.: sales by category, top 25 items, promotions that rang at the wrong price, and items they sell that we carry but they buy elsewhere.

- Manufacturer files cover Sunday through Saturday and are due the next Wednesday at noon. Corrections are accepted for 14 days after that.

- We keep 37 months of item-level data. The program agreements let the manufacturers audit back three years.

#### Size

There are 412 active convenience accounts. The store survey (attached as its own workbook) adds up to about 235,000 tickets a day, so we figure about 235,000 records a night. That is small next to what the ERP already handles.

The survey also shows what register system each store has. We have not sorted out which of them can send a file without help. That is one for IT.

#### The manufacturer programs

| **Program**                        | **File layout**                | **Pays us, per store per month** |
|------------------------------------|--------------------------------|----------------------------------|
| Carolina Leaf Brands, Scan Partner | Pipe-delimited text, 34 fields | \$18.00                          |
| Midland Snack Company, StoreView   | NAXML                          | \$9.00                           |
| Great Lakes Beverage, Retail Pulse | CSV, 21 fields                 | \$6.00                           |
| Store owner, daily report fee      | One-page PDF by email          | \$15.00                          |
| Total                              |                                | \$48.00                          |

Every store that signs up joins all three programs. We are paid only for a store whose file is accepted.

Dates for the 2027 program year are the same for all three. The store list closes November 13, 2026. The first weekly file is for the week ending January 2, 2027, due January 6. A store on the list has until January 29 to get its first file accepted, or it waits for 2028. Anything we send before January is paid under the 2026 terms, which are the same rates.

#### What it is worth

412 stores x \$48.00 x 12 months = \$237,312 a year. We put in \$45,000 for one-time IT work as a placeholder and nothing for running it, since the batch runs anyway.

#### Why September

We would like a few months of clean files behind us before the 2027 store list closes, and the sales meeting is September 10. The date that really matters to the manufacturers is November 13.

#### Alternative we looked at

ScanBridge Data Services in Kansas City does this as a hosted service. Vikram Collins there is working up a quote and I will add it to the folder when it comes. I would rather keep the data in house, but I am not set on it.

#### Attachment A: Daily sales file, fields requested

One row per item line. Register systems name these differently.

| **Field**                       | **Used for**                     | **Notes**                                                                              |
|---------------------------------|----------------------------------|----------------------------------------------------------------------------------------|
| Store number                    | All                              | Our customer number                                                                    |
| Business date                   | All                              |                                                                                        |
| Ticket number, line number      | All                              | Together with store and date, makes a row unique                                       |
| Date and time of sale           | Manufacturer files               | Local time. All our stores are on Central                                              |
| UPC                             | All                              | Some systems send 11 digits, some 12, some 14                                          |
| Item description                | Store report                     | As the store keyed it                                                                  |
| Quantity, unit of measure       | All                              | Single, pack, carton                                                                   |
| Unit price, extended price      | All                              |                                                                                        |
| Promotion code, discount amount | Manufacturer files, store report | Multi-pack discounts and coupons                                                       |
| Void / refund flag              | All                              |                                                                                        |
| Tender type                     | Not needed now                   | Comes in the file                                                                      |
| Register, cashier               | Not needed now                   | Comes in the file                                                                      |
| Loyalty ID                      | Not needed now                   | At most stores this is the shopper's phone number. Would be nice to have down the road |

## IT\_Project\_Evaluation\_Guide\_2026.pdf

[Open the file](inputs/IT_Project_Evaluation_Guide_2026.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
IT Project Evaluation Guide
Information Technology, rev. January 2026. Owner: Glenda McDonald, VP Information Technology
Any proposal that needs more than 80 IT hours gets an evaluation before the steering committee votes. The 
IT manager who would own the work writes it.
What goes to the committee
A written evaluation in Word, four to six pages, and an Excel workbook that shows where the numbers came 
from. The committee reads page one closely and the rest as needed. Cover these, in this order:
1.
Recommendation and rating, with any conditions
2.
What is being asked for, and what is in and out of scope
3.
Volume and sizing
4.
Technical feasibility: fit with current systems, batch windows and storage
5.
Requirements: what the system has to do, each one numbered and written so it can be tested, with must 
/ should and where it came from
6.
People and schedule
7.
Cost and benefit
8.
Options compared, including doing it as proposed
9.
Risks and open items, each with a name and a date
Ratings
Rating
Means
Proceed
Feasible as proposed
Proceed with conditions
Feasible if the listed changes are made
Return
Could work, but the proposal needs to be redone first
Decline
Not feasible, or not worth it
House numbers
Item
Use
Volume
Size for the peak day, not the average. Count every store, user or partner that is 
technically able to take part and has signed or shown interest.
ERPPRD overnight window
NIGHTQ has to be finished by 03:45. The DCs sync handhelds at 04:30 and we keep 
45 minutes in hand.
DWPRD morning window
DWQ has to be finished by 06:15. Dashboards open at 07:00 and we keep 45 
minutes in hand.
Judging a window
Take the latest clean finish in the last six weeks of the batch log for each kind of 
night: regular, Saturday (weekly jobs) and month-end. Leave out a night with an 
abend and rerun, and say which one.
Storage
Stay at or under 80% of the allocated data volume 36 months after go-live, with the 
project's full retention loaded. Carry the last 12 months' growth forward in a straight 
line.
Effort
Add 20% contingency to all build hours. Do not book anyone past their open hours.
Loaded rates, per hour
Integration $92, DBA $95, BI $88, BA / QA $74
IT Project Evaluation Guide, rev. January 2026  |  Dunbar Platte Wholesale Co.

--- page 2 of 2 ---
Item
Use
Counting benefits
Signed counts in full, interested counts at half, everyone else at zero. Only count 
those technically able to take part. Billable quantities on a vendor quote use the 
same count.
Cost and benefit period
36 months from go-live, flat dollars, full run rate from the start, no discounting. If 
you recommend phases, say in words what that does to the number.
Hurdle
Pays back within 24 months of go-live and is positive at 36 months
Change freeze
No production go-lives November 20, 2026 through January 3, 2027
Personal data
If the stated purpose does not need it, we do not store it
Outside hosting
We keep ownership of our data and our customers' data. Any other use by the 
vendor needs General Counsel sign-off.
IT Project Evaluation Guide, rev. January 2026  |  Dunbar Platte Wholesale Co.
```

## Load\_test\_results\_2026-05-12.eml

[Open the file](inputs/Load_test_results_2026-05-12.eml) · email, 2 KB

```
From: Anthony Tucker <atucker@dunbarplatte.com>
To: Rachel Herrera <rherrera@dunbarplatte.com>
Cc: Folake Carlson <fcarlson@dunbarplatte.com>
Date: Tue, 12 May 2026 15:47:00 -0500
Subject: Scan data load test, IT-26-041

Rachel,

David got us three weeks of real files from 12 stores, so Folake and I ran them through a rough load on both test boxes. Test boxes are the same spec as production. It stages, validates, matches UPCs to the item master, and builds the store summaries.

Rows        ERP test, min    DW test, min
 52,400         13.4             8.0
148,900         32.9            17.1
301,200         63.1            31.8

So it's a straight line: about 3 minutes to get going, then 5,000 rows a minute on ERP and 10,500 a minute on the DW. Time to email out the reports is in there.

Other things we saw:

- One row is one item line, not one ticket. Size it off lines.
- Fridays ran 1.3 times the average day across the 12 stores. I'd use that for peak.
- With indexes, a row takes 0.42 KB. The 301,200 rows came to 127 MB. I'm counting 37 months as 1,126 days, and average days are fine for storage.
- 91% of lines matched a UPC on the first pass. Most of the misses are things we don't sell: beer, bread, fountain drinks, store-made food. Some are just short UPCs with the check digit missing.
- 5 of the 252 files came in twice, and 1 store sent nothing on Sunday and then two days on Monday.
- CornerPro and PumpLine files have cashier names. Loyalty IDs are in all of them and they're mostly phone numbers.
- Files land between midnight and 2:30. After that it's stragglers.

Where it can run: NIGHTQ and DWQ each do one job at a time, and I don't want to change that. On ERPPRD it would go last, behind BKPERP, and DWREF would start on time as usual since it doesn't need the scan data. On DWPRD it would go behind DWREF. CPU and memory were fine on both, so it's the clock and the disk you need to look at.

ERPPRD disk can't be expanded in place. DWPRD has room.

The batch log for the last six weeks and the capacity sheet are in the folder. April 15 is the night EDIOUT died on a bad partner file and I had to rerun it.

Anthony
```

## ScanBridge\_Quote\_SB-Q-20617.pdf

[Open the file](inputs/ScanBridge_Quote_SB-Q-20617.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
ScanBridge Data Services
1840 Baltimore Avenue, Suite 310
Kansas City, MO 64108
Quote SB-Q-20617
Page 1
Quote SB-Q-20617
May 8, 2026. Good through June 30, 2026
For: David Vandenberg, Director of Retail Programs, Dunbar Platte Wholesale Co., Omaha, NE
From: Vikram Collins, Account Manager
Hosted scan data service
ScanBridge collects daily sales files from your stores, validates them, matches items, sends the weekly files to the
manufacturer programs you name, and emails a daily report to each store. You send us your item master and
store list each night.
Pricing
Item
Price
Basis
Setup and manufacturer certification
$28,500
One time, billed at signing. Covers the three programs
in your request
Monthly service
$21.50 per store
Billed on active stores or 200 stores, whichever is more
Data feed back to your warehouse
$400 per month
Daily item-level file by SFTP, optional
Additional register format
$9,500 each
Not included above. See the list below
Register systems we support today
System
Supported
Comment
Tidewell RPOS 8
Yes
CornerPro
Yes
PumpLine
Yes
Journal files, controller version 5 and later
Kestrel
No
Can be added as an additional format
Tidewell RPOS 6
No
No automatic export
Electronic cash registers
No
Timeline
Ten weeks from signature to first production file, given your item master and store list by the end of week three.
Stores are then added at up to 40 per week.
Service levels
Daily store reports by 6:00 a.m. Central for files received by 3:00 a.m. Manufacturer files by Tuesday 6:00 p.m.
Platform availability 99.5% a month. Support 7 a.m. to 7 p.m. Central, Monday through Saturday.
Terms
Term
Detail
Length
36 months from first production file. Early exit is billed at 50% of the remaining monthly minimum.
Price changes
Fixed for 36 months.
Item-level history
Kept 25 months. Older data is deleted. Customers on the data feed keep their own copy.

--- page 2 of 2 ---
ScanBridge Data Services
1840 Baltimore Avenue, Suite 310
Kansas City, MO 64108
Quote SB-Q-20617
Page 2
Term
Detail
Data use
Customer owns its data. ScanBridge may use and license combined data that does not name the
store or the customer.
Personal data
Loyalty IDs and cashier fields are dropped on receipt unless the customer asks for them.
Security
SOC 2 Type II, report dated November 2025, available under NDA. Encrypted in transit and at
rest.
Vikram Collins
Account Manager, ScanBridge Data Services
vcollins@scanbridgedata.com
```

## Server\_Capacity\_May2026.xlsx

[Open the file](inputs/Server_Capacity_May2026.xlsx) · Excel workbook, 7 KB

**Sheet: Servers**

| Production database servers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kept by A. Tucker. Updated May 11, 2026 |   |   |   |   |   |   |   |
| Server | Role | Cores | Memory GB | Data volume GB (allocated) | Batch queue | Who is on it, and when | Notes |
| ERPPRD | ERP database: orders, inventory, A/R, A/P, G/L, tax | 24 | 384 | 3000 | NIGHTQ (one job at a time) | Order desk and DCs, 04:30 to 22:30 | On 3-year lease to Feb 2029. Shelf is full, so the data volume cannot grow in place |
| DWPRD | Data warehouse: sales, margin and inventory reporting, dashboards | 32 | 512 | 8000 | DWQ (one job at a time) | Dashboards and scheduled reports, 07:00 to 19:00 | Refreshed nightly from ERPPRD by DWREF. Item master and customer master are both in the refresh |

**Sheet: Storage**

| Data volume used, GB, last day of month |   |   |   |
|---|---|---|---|
| Month end | ERPPRD used | DWPRD used | Comment |
| 2025-04-30 | 1624 | 3408 |   |
| 2025-05-31 | 1636 | 3452 |   |
| 2025-06-30 | 1651 | 3489 |   |
| 2025-07-31 | 1662 | 3533 |   |
| 2025-08-31 | 1677 | 3571 |   |
| 2025-09-30 | 1688 | 3617 |   |
| 2025-10-31 | 1703 | 3654 | Purged old EDI archives from DWPRD staging disk, no effect on this volume |
| 2025-11-30 | 1715 | 3698 |   |
| 2025-12-31 | 1727 | 3739 |   |
| 2026-01-31 | 1742 | 3774 |   |
| 2026-02-28 | 1755 | 3819 |   |
| 2026-03-31 | 1766 | 3860 |   |
| 2026-04-30 | 1780 | 3900 |   |

## Store\_POS\_Survey\_Apr2026.xlsx

[Open the file](inputs/Store_POS_Survey_Apr2026.xlsx) · Excel workbook, 35 KB

**Sheet: Stores**

| Store POS Survey - Retail Programs |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Active convenience accounts, all four DCs. Collected by the sales reps Mar 16 - Apr 24, 2026. Codes are on the Key tab. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cust No | Store | City | St | DC | POS System | Export Format | Export Method | Avg Tickets/Day | Avg Lines/Ticket | Source | Status | Notes |
| 10243 | Overpass Quick Shop | Norfolk | NE | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 486 | 2 | S | Interested |   |
| 10266 | Old Mill Gas &amp; Grocery | Glenwood | IA | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 391 | 2.4 | S | Interested | 24 hr store |
| 10357 | Four Rivers Oil #15 | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 669 | 2 | S | Signed LOI |   |
| 10384 | Bluestem Express #23 | North Platte | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 359 | 2.1 | S | Signed LOI |   |
| 10433 | Northside Convenience | Cherokee | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 606 | 2.1 | S | Signed LOI |   |
| 10502 | Four Rivers Oil #13 | Papillion | NE | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 600 | 2.7 | S | Signed LOI | Rep to follow up |
| 10549 | Main Street Corner Store | Topeka | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 720 | 2.5 | E | No response | Left voicemail 4/9 |
| 10590 | County Line Food Shop | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 946 | 2.2 | S | Interested | Owner wants to see a sample report first |
| 10593 | Overpass Food Shop | Atchison | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 445 | 2.1 | S | Signed LOI |   |
| 10673 | Courthouse Oil | Sioux City | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 686 | 1.7 | S | Signed LOI | Prefers email over portal |
| 10744 | Elm Street Convenience | Grand Island | NE | Grand Island | ECR | None | None - paper Z tape | 208 | 2.2 | E | Declined |   |
| 10746 | Bluestem Express #08 | St. Joseph | MO | Topeka | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 805 | 2.4 | S | Signed LOI |   |
| 10857 | Prairie Pantry #09 | Emporia | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 346 | 2 | S | Interested | Asked Tidewell for RPOS 8 upgrade price |
| 10862 | Hwy 275 Corner Store | Sioux City | IA | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 450 | 2.3 | S | Interested | Prefers email over portal |
| 10887 | River Road Market | Le Mars | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 625 | 2.1 | E | Declined |   |
| 10888 | Depot Quick Shop | South Sioux City | NE | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 489 | 1.6 | S | Signed LOI |   |
| 10911 | Fairgrounds C-Store | Columbus | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 637 | 2 | S | Interested |   |
| 10938 | Flint Hills Fuel #09 | Atchison | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 549 | 2.3 | S | Interested |   |
| 10957 | Four Rivers Oil #20 | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 343 | 2.7 | S | Signed LOI |   |
| 11013 | Flint Hills Fuel #10 | Marysville | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 525 | 2.2 | S | Interested |   |
| 11037 | Flint Hills Fuel #12 | Emporia | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 531 | 2 | S | Interested | Owner wants to see a sample report first |
| 11066 | Northside C-Store | Lexington | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 399 | 2.2 | E | Declined | Owner wants to see a sample report first |
| 11135 | Cottonwood Oil | Sioux City | IA | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 454 | 2.1 | S | Signed LOI | Prefers email over portal |
| 11224 | Tri-County Fuel &amp; Food | Wayne | NE | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 397 | 2.3 | E | Declined | Prefers email over portal |
| 11326 | Westgate Convenience | Ord | NE | Grand Island | Tidewell RPOS 6 | NAXML | Manual - USB at register | 419 | 2 | S | Signed LOI |   |
| 11435 | Four Rivers Oil #09 | Papillion | NE | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 692 | 2.3 | E | Signed LOI |   |
| 11443 | Mile 12 Convenience | Papillion | NE | Omaha | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 483 | 1.9 | S | Signed LOI |   |
| 11472 | Junction C-Store | Broken Bow | NE | Grand Island | Other | Unknown | None confirmed | 414 | 2.1 | E | Declined | Rep to follow up |
| 11489 | Mile 12 Fuel &amp; Food | Aurora | NE | Grand Island | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 614 | 2.3 | S | Interested |   |
| 11652 | Parkside Fuel &amp; Food | Marysville | KS | Topeka | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 471 | 1.7 | E | No response | Left voicemail 4/9 |
| 11675 | Lakeview Oil | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 546 | 1.9 | E | No response | No reply to 2 emails |
| 11747 | Westgate Quick Shop | Hiawatha | KS | Topeka | Other | Unknown | None confirmed | 379 | 1.9 | S | Interested |   |
| 11788 | Sandhill Stop #01 | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 663 | 2.1 | S | Interested |   |
| 11835 | Northside Oil | Aurora | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 728 | 2.1 | S | Signed LOI |   |
| 11843 | Bluestem Express #13 | Cherokee | IA | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 312 | 2.7 | S | Signed LOI |   |
| 11857 | Cedar Gas &amp; Grocery | Council Bluffs | IA | Omaha | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 361 | 1.9 | S | Interested |   |
| 11888 | Kolache Corner #07 | Bellevue | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 643 | 2.4 | S | Interested |   |
| 11912 | Depot Market | Norfolk | NE | Sioux City | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 587 | 1.8 | E | Signed LOI | Remodel in July, POS stays |
| 11921 | Sandhill Stop #04 | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 670 | 2.5 | S | Interested |   |
| 11942 | Windmill Corner Store | Nebraska City | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 686 | 2.3 | S | Interested | Remodel in July, POS stays |
| 12020 | Prairie Pantry #02 | Manhattan | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 377 | 2.2 | S | Interested | Asked Tidewell for RPOS 8 upgrade price |
| 12076 | Sandhill Stop #15 | Kearney | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 360 | 1.9 | S | Interested |   |
| 12100 | Four Rivers Oil #14 | Harlan | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 706 | 2.1 | S | Signed LOI | Rep to follow up |
| 12113 | Fairgrounds Market | Fremont | NE | Omaha | ECR | None | None - paper Z tape | 233 | 2.1 | E | Declined |   |
| 12131 | Northside Mini Mart | St. Joseph | MO | Topeka | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 775 | 1.9 | S | Interested | Owner wants to see a sample report first |
| 12157 | Stockyards Market | Glenwood | IA | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 151 | 2.1 | E | Signed LOI |   |
| 12311 | Hwy 30 Fuel &amp; Food | Lexington | NE | Grand Island | Tidewell RPOS 6 | NAXML | Manual - USB at register | 675 | 2.1 | E | Declined | Closes at 10 pm |
| 12354 | Sandhill Stop #19 | Broken Bow | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 627 | 2.6 | S | Interested | Remodel in July, POS stays |
| 12388 | Husk &amp; Go #12 | Glenwood | IA | Omaha | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 610 | 2.2 | S | Signed LOI |   |
| 12423 | Airport Oil | Council Bluffs | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 603 | 2.1 | S | Interested | Owner wants to see a sample report first |
| 12484 | Northside Fuel &amp; Food | North Platte | NE | Grand Island | ECR | None | None - paper Z tape | 216 | 2 | E | Declined | Prefers email over portal |
| 12493 | Elm Street Fuel &amp; Food | Le Mars | IA | Sioux City | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 721 | 1.9 | E | No response |   |
| 12535 | Tri-County Quick Shop | Aurora | NE | Grand Island | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 623 | 1.6 | S | Signed LOI | 24 hr store |
| 12561 | Kolache Corner #04 | Papillion | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 242 | 1.9 | E | Interested |   |
| 12603 | Southside Mini Mart | Norfolk | NE | Sioux City | Other | Unknown | None confirmed | 276 | 2.2 | E | Declined | Closes at 10 pm |
| 12641 | Junction Gas &amp; Grocery | York | NE | Grand Island | Other | Unknown | None confirmed | 451 | 2.4 | S | Interested |   |
| 12655 | College Mini Mart | Nebraska City | NE | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 350 | 1.9 | E | No response | No reply to 2 emails |

… (355 more rows in the original file)

**Sheet: Key**

| Field | Code | Meaning |
|---|---|---|
| Status | Signed LOI | Owner signed our letter of intent to send data and take the report |
| Status | Interested | Said yes to the rep, nothing signed |
| Status | Declined | Said no |
| Status | No response | No answer by Apr 24 |
| Source | S | Ticket and line averages came from the store (90-day average) |
| Source | E | Estimated by the rep from purchases |
| POS System | Tidewell RPOS 8 | Current Tidewell release. Posts a daily NAXML file by SFTP on its own |
| POS System | Tidewell RPOS 6 | Old Tidewell release. Export only to a USB stick, by hand, at the register. Tidewell wants an RPOS 8 upgrade before it will automate |
| POS System | CornerPro | Cloud POS. Standard daily CSV by SFTP |
| POS System | PumpLine | Pump controller and register in one. Sends a journal file in its own layout by SFTP |
| POS System | Kestrel | CSV by SFTP, Kestrel v3 layout |
| POS System | ECR | Plain electronic cash register, no item data leaves it |
| POS System | Other | Rep could not tell, or one-off system |
| Avg Tickets/Day |   | Customer transactions per day |
| Avg Lines/Ticket |   | Items rung per transaction |

## Team\_Hours\_and\_ROM\_May2026.xlsx

[Open the file](inputs/Team_Hours_and_ROM_May2026.xlsx) · Excel workbook, 12 KB

**Sheet: Open Hours**

| Business Systems team: open hours, Jun 2026 - Mar 2027 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open = work hours less PTO/holidays, support, and projects already approved. As of May 11, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Role | Line | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Dec 26 | Jan 27 | Feb 27 | Mar 27 |
| Folake Carlson | Integration developer | Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |
| Folake Carlson | Integration developer | PTO / holidays | 16 | 24 | 24 | 8 | 0 | 24 | 40 | 16 | 0 | 8 |
| Folake Carlson | Integration developer | Support | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| Folake Carlson | Integration developer | Approved projects | 112 | 104 | 72 | 24 | 16 | 24 | 48 | 40 | 32 | 48 |
| Folake Carlson | Integration developer | Open | 24 | 32 | 48 | 120 | 136 | 96 | 72 | 88 | 104 | 104 |
| Anthony Tucker | DBA | Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |
| Anthony Tucker | DBA | PTO / holidays | 8 | 32 | 8 | 8 | 8 | 16 | 40 | 16 | 8 | 8 |
| Anthony Tucker | DBA | Support | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 |
| Anthony Tucker | DBA | Approved projects | 92 | 76 | 76 | 76 | 72 | 56 | 56 | 60 | 56 | 80 |
| Anthony Tucker | DBA | Open | 12 | 12 | 20 | 28 | 32 | 32 | 24 | 28 | 32 | 32 |
| Andrea Marquez | BI developer | Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |
| Andrea Marquez | BI developer | PTO / holidays | 24 | 16 | 16 | 8 | 8 | 24 | 32 | 16 | 8 | 16 |
| Andrea Marquez | BI developer | Support | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 |
| Andrea Marquez | BI developer | Approved projects | 72 | 96 | 72 | 80 | 72 | 56 | 72 | 64 | 60 | 76 |
| Andrea Marquez | BI developer | Open | 24 | 16 | 24 | 32 | 40 | 32 | 24 | 32 | 36 | 36 |
| Laura Ortiz | BA / QA | Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |
| Laura Ortiz | BA / QA | PTO / holidays | 8 | 24 | 32 | 8 | 8 | 16 | 32 | 16 | 8 | 8 |
| Laura Ortiz | BA / QA | Support | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 |
| Laura Ortiz | BA / QA | Approved projects | 80 | 64 | 48 | 48 | 32 | 40 | 56 | 48 | 40 | 64 |
| Laura Ortiz | BA / QA | Open | 48 | 56 | 48 | 80 | 96 | 72 | 56 | 64 | 72 | 72 |

**Sheet: Approved Projects**

| Project | Sponsor | People | Key dates | Status |
|---|---|---|---|---|
| ERP 9.2 upgrade | Finance | Folake, Anthony, Laura | Cutover weekend Aug 29-30, 2026; stabilization through September | On track |
| EDI carrier change | Customer Service | Folake | Trading partners moved by Sep 30; tail work into the new year | On track |
| Margin dashboard rebuild | Purchasing | Andrea | Phased, through Mar 2027 | Started April |

**Sheet: Scan Data ROM**

| Rough hours: retail scan data (IT-26-041) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| F. Carlson, May 11, 2026. Bare hours, no contingency in here. Same hours whether it lands on ERPPRD or DWPRD. |   |   |   |   |   |   |
| Ref | Piece of work | Integration | DBA | BI | BA / QA | Comment |
| B1 | SFTP landing, store credentials, folder setup | 40 | 8 | 0 | 12 |   |
| B2 | Parser: Tidewell RPOS 8 (NAXML) | 44 | 0 | 0 | 16 |   |
| B3 | Parser: CornerPro CSV | 26 | 0 | 0 | 10 |   |
| B4 | Parser: PumpLine journal | 84 | 0 | 0 | 26 | Layout is ugly, voids and fuel are mixed in with item lines |
| B5 | Parser: Kestrel CSV v3 | 34 | 0 | 0 | 12 |   |
| B6 | Staging, validation, rejects, duplicate and late files | 52 | 28 | 0 | 22 |   |
| B7 | UPC match to item master, exceptions list | 44 | 22 | 10 | 30 |   |
| B8 | Weekly manufacturer files, three layouts | 32 | 0 | 12 | 28 | Includes passing each maker's test file |
| B9 | Daily store report and email | 0 | 0 | 60 | 16 |   |
| B10 | Scheduling, monitoring, alerts, runbook | 18 | 16 | 0 | 8 |   |
| B11 | Store onboarding, per store | 0.25 | 0 | 0 | 0.75 | Times however many stores we bring on |
| Running it, per month |   |   |   |   |   |   |
| R1 | Support, rejects, UPC exceptions, new stores | 20 | 0 | 0 | 14 | All four formats |
| If we go hosted instead (ScanBridge) |   |   |   |   |   |   |
| H1 | Outbound item master and store list to the vendor | 32 | 8 | 0 | 16 |   |
| H2 | Load vendor feed to DWPRD | 16 | 12 | 8 | 12 |   |
| H3 | Store onboarding, per store | 0 | 0 | 0 | 0.5 | Vendor does the technical side |
| H4 | Running it, per month | 4 | 0 | 0 | 10 |   |
| Outside cost if we build: SFTP gateway license, \$4,200 a year. The mail service we have covers the store reports. |   |   |   |   |   |   |

## batch\_log\_2026-03-29\_to\_2026-05-09.csv

[Open the file](inputs/batch_log_2026-03-29_to_2026-05-09.csv) · CSV table, 59 KB

| batch\_date | server | queue | job | description | start\_time | end\_time | elapsed\_min | records | status | rc |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-29 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-29 22:30:05 | 2026-03-29 22:51:52 | 21.8 | 2080 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-29 22:51:56 | 2026-03-29 23:09:46 | 17.8 | 59888 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-29 23:09:55 | 2026-03-29 23:23:49 | 13.9 | 2502 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-29 23:24:00 | 2026-03-29 23:32:40 | 8.7 | 398 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-29 23:32:49 | 2026-03-29 23:49:34 | 16.8 | 17808 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-29 23:49:41 | 2026-03-30 00:14:44 | 25.1 | 38496 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-03-30 00:14:51 | 2026-03-30 00:36:18 | 21.4 | 1294 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-03-30 00:36:23 | 2026-03-30 00:47:02 | 10.7 | 638 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-03-30 00:47:07 | 2026-03-30 01:21:33 | 34.4 | 52124 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-03-30 01:21:39 | 2026-03-30 01:36:27 | 14.8 | 1019 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-03-30 01:36:36 | 2026-03-30 01:47:29 | 10.9 | 7810 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-03-30 01:47:39 | 2026-03-30 02:13:55 | 26.3 |   | OK | 0 |
| 2026-03-29 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-03-30 02:14:05 | 2026-03-30 03:02:55 | 48.8 | 699541 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-30 22:30:06 | 2026-03-30 22:53:17 | 23.2 | 2049 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-30 22:53:28 | 2026-03-30 23:13:02 | 19.6 | 55116 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-30 23:13:16 | 2026-03-30 23:27:34 | 14.3 | 2291 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-30 23:27:48 | 2026-03-30 23:36:48 | 9.0 | 385 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-30 23:37:01 | 2026-03-30 23:54:30 | 17.5 | 19916 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-30 23:54:32 | 2026-03-31 00:21:16 | 26.7 | 42843 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-03-31 00:21:20 | 2026-03-31 00:42:25 | 21.1 | 1431 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-03-31 00:42:31 | 2026-03-31 00:53:07 | 10.6 | 585 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-03-31 00:53:18 | 2026-03-31 01:30:29 | 37.2 | 52890 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-03-31 01:30:42 | 2026-03-31 01:46:36 | 15.9 | 985 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-03-31 01:46:40 | 2026-03-31 01:58:35 | 11.9 | 8865 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-03-31 01:58:43 | 2026-03-31 02:23:31 | 24.8 |   | OK | 0 |
| 2026-03-30 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-03-31 02:23:34 | 2026-03-31 03:08:22 | 44.8 | 730172 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-31 22:30:07 | 2026-03-31 22:54:34 | 24.4 | 2250 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-31 22:54:48 | 2026-03-31 23:13:44 | 18.9 | 64974 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-31 23:13:52 | 2026-03-31 23:27:42 | 13.8 | 2426 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-31 23:27:53 | 2026-03-31 23:37:03 | 9.2 | 370 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-31 23:37:07 | 2026-03-31 23:53:25 | 16.3 | 17520 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-31 23:53:29 | 2026-04-01 00:20:26 | 26.9 | 38503 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-04-01 00:20:33 | 2026-04-01 00:43:10 | 22.6 | 1490 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-04-01 00:43:18 | 2026-04-01 00:54:12 | 10.9 | 613 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-04-01 00:54:14 | 2026-04-01 01:34:50 | 40.6 | 48369 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-04-01 01:35:03 | 2026-04-01 01:51:48 | 16.8 | 1060 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-04-01 01:51:59 | 2026-04-01 02:03:38 | 11.7 | 8496 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | MECLS | Month-end close | 2026-04-01 02:03:49 | 2026-04-01 03:04:29 | 60.7 | 87942 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | MESTMT | Customer statements | 2026-04-01 03:04:35 | 2026-04-01 03:36:24 | 31.8 | 1713 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-04-01 03:36:31 | 2026-04-01 04:05:58 | 29.4 |   | OK | 0 |
| 2026-03-31 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-04-01 04:06:01 | 2026-04-01 05:18:36 | 72.6 | 738930 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-04-01 22:30:09 | 2026-04-01 22:54:05 | 23.9 | 2084 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-04-01 22:54:17 | 2026-04-01 23:14:37 | 20.3 | 59119 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-04-01 23:14:44 | 2026-04-01 23:28:49 | 14.1 | 2356 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-04-01 23:28:56 | 2026-04-01 23:38:35 | 9.7 | 417 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-04-01 23:38:46 | 2026-04-01 23:54:55 | 16.1 | 17161 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-04-01 23:54:57 | 2026-04-02 00:20:24 | 25.4 | 41119 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-04-02 00:20:37 | 2026-04-02 00:42:33 | 21.9 | 1589 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-04-02 00:42:35 | 2026-04-02 00:53:32 | 10.9 | 607 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-04-02 00:53:46 | 2026-04-02 01:31:03 | 37.3 | 54019 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-04-02 01:31:05 | 2026-04-02 01:47:20 | 16.2 | 1083 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-04-02 01:47:26 | 2026-04-02 01:58:32 | 11.1 | 7783 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-04-02 01:58:35 | 2026-04-02 02:25:17 | 26.7 |   | OK | 0 |
| 2026-04-01 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-04-02 02:25:22 | 2026-04-02 03:10:21 | 45.0 | 755181 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-04-02 22:30:12 | 2026-04-02 22:52:15 | 22.1 | 2103 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-04-02 22:52:26 | 2026-04-02 23:11:42 | 19.3 | 58412 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-04-02 23:11:54 | 2026-04-02 23:26:14 | 14.3 | 2221 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-04-02 23:26:19 | 2026-04-02 23:35:53 | 9.6 | 376 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-04-02 23:36:02 | 2026-04-02 23:52:53 | 16.9 | 17224 | OK | 0 |

… (504 more rows in the original file)
