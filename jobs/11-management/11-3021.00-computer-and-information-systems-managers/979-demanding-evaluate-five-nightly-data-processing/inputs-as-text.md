# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DP-26-014\_split\_nightly\_sales\_audit.docx

[Open the file](inputs/DP-26-014_split_nightly_sales_audit.docx) · Word document, 38 KB

| **Proposal**          | DP-26-014                                 |
|-----------------------|-------------------------------------------|
| **Sponsor**           | Doris Watson, Director, Retail Accounting |
| **Prepared by**       | Amber Perry, Night Operations             |
| **Submitted**         | June 22, 2026                             |
| **Requested go-live** | November 16, 2026                         |

#### What we want to do

SAU110 balances every store, register and tender for the day and builds the audited sales file that inventory, the ledger and the warehouse all read. It is a 1998 COBOL program that works through the stores one at a time. We want to run it as six copies side by side, each with its own range of stores, and merge the results.

#### How it works today

SAU110 runs about 66 minutes on an average night. Roughly 12 of those are one-time work that cannot be shared out: reading control records, building company totals and writing the balancing report. The other 54 are the store-by-store loop.

When it fails it is nearly always a bad tender or gift card record (S0C7). The on-call programmer fixes the record and the job starts again from the first store.

#### Proposed processing

Stores are assigned by store number, which is how the files are already keyed:

| **Copy** | **Stores** |
|----------|------------|
| 1        | 1 to 50    |
| 2        | 51 to 100  |
| 3        | 101 to 150 |
| 4        | 151 to 200 |
| 5        | 201 to 250 |
| 6        | 251 and up |

- Six new work tables, one for each copy, so they do not wait on each other.

- A merge step writes the same audited sales file and the same balancing report in the same layout. Nothing downstream changes.

- Uses six slots in place of one.

- If a copy fails, the set is restarted from the top, the same as now.

#### Effect on the night

54 minutes over six copies is 9 minutes. With the 12 minutes that cannot be shared, the job takes 21 minutes in place of 66. That takes 45 minutes off the night, so orders reach the distribution centers 45 minutes earlier.

#### Effort

| **Role**               | **Hours** |
|------------------------|-----------|
| Batch programmer       | 430       |
| Database administrator | 80        |
| QA analyst             | 130       |
| Scheduler / operations | 40        |

Of the batch programmer hours, 300 are build and 130 are test support and go-live.

#### Cost and benefit

| **Item**                    | **Amount** |
|-----------------------------|------------|
| Internal hours, 680 at \$95 | \$64,600   |
| Test storage                | \$9,400    |
| One-time total              | \$74,000   |
| Yearly running cost         | \$0        |
| Yearly benefit              | \$31,000   |

The benefit is night operations overtime. We have not put a value on anything else.

#### Schedule

| **Step**                     | **Dates**                |
|------------------------------|--------------------------|
| Design and build             | August 24 to October 9   |
| System test on copied nights | October 12 to November 6 |
| Go-live                      | Monday, November 16      |

## DP-26-017\_store\_level\_fresh\_forecasting.docx

[Open the file](inputs/DP-26-017_store_level_fresh_forecasting.docx) · Word document, 39 KB

| **Proposal**          | DP-26-017                                     |
|-----------------------|-----------------------------------------------|
| **Sponsor**           | Steven Wilson, VP, Fresh Merchandising        |
| **Prepared by**       | Fresh Merchandising with the forecasting team |
| **Submitted**         | June 29, 2026                                 |
| **Requested go-live** | November 2, 2026                              |

#### Summary

We throw away \$27.7 million of fresh product a year. Fresh orders still use the same average-of-the-last-four-weeks calculation as canned goods. This project gives every fresh item in every store its own demand forecast each night, and the order calculation uses it. In the pilot, shrink fell 22%. Across all stores that is \$6.1 million a year.

We want it live on November 2 so that the stores have it for Thanksgiving.

#### Proposed processing

Four new jobs run each night between the perpetual inventory update (INV310) and the order calculation (RPL420). RPL420 reads the result in place of the old average for items in the five fresh departments.

| **Job** | **Step**                                                           | **How it runs**                                                             |
|---------|--------------------------------------------------------------------|-----------------------------------------------------------------------------|
| FRS405  | Build features from today's sales, on-hand, weather and promotions | One stream. Reads ITEMLOC (S).                                              |
| FRS406  | Retrain the models                                                 | Splits evenly by item and store over the workers we give it. Eight planned. |
| FRS407  | Score the next 14 days                                             | Same as FRS406. Eight workers.                                              |
| FRS408  | Load the forecast table for RPL420                                 | One stream. One table.                                                      |

The servers are the same class as the pilot used. Eight workers means eight slots.

#### Effect on the night

The full 18-store pilot run took 20.4 minutes on a single worker. We have 212 stores, 11.8 times as many, so 240 minutes of work. Eight workers bring it to 30 minutes. It runs beside the center-store forecast (RPL400), which takes 18 minutes, so the order calculation starts about 12 minutes later than it does now. Orders leave by 03:30 on a normal night, an hour ahead of the cut-off.

#### Data

Training reads 104 weeks of daily sales and daily closing on-hand for every item and store. Sales come from the data warehouse. On-hand comes from the nightly snapshot table, ITEMLOC_DAILY. The on-hand matters because it tells the model whether a store sold none of an item or had none to sell. For the pilot stores we used an on-hand history that Sanjay Yoshida had set aside for the 2024 shrink study.

Weather is a purchased feed, already under contract. New stores are added as they open.

#### Effort

| **Role**               | **Hours** |
|------------------------|-----------|
| Batch programmer       | 110       |
| Data engineer          | 880       |
| Database administrator | 170       |
| QA analyst             | 240       |
| Scheduler / operations | 40        |

The batch programmer hours are for the change to RPL420. The database administrator hours are for the forecast tables, indexes and load tuning.

#### Cost and benefit

| **Item**                                        | **Amount**  |
|-------------------------------------------------|-------------|
| Internal hours, 1,440 at \$95                   | \$136,800   |
| Forecast engine license, three years, and setup | \$1,050,000 |
| One-time total                                  | \$1,186,800 |
| Yearly running cost                             | \$210,000   |
| Yearly benefit                                  | \$6,100,000 |

#### Schedule

| **Step**                             | **Dates**                 |
|--------------------------------------|---------------------------|
| Build for all stores and departments | August 10 to September 25 |
| Integration with RPL420              | September 14 to October 9 |
| Test                                 | October 5 to October 30   |
| Go-live, all stores                  | Monday, November 2        |

#### Appendix A. Pilot, February 8 to April 18, 2026

Eighteen stores: 5, 7, 9, 13, 27, 41, 64, 87, 92, 98, 114, 125, 128, 129, 144, 159, 200 and 250. Three departments: produce, meat and bakery. Deli and seafood were left for the full project. The three departments average 640 active items in a pilot store.

##### A.1 Run times, single worker, seconds

| **Stores** | **Item-store series** | **Build** | **Train** | **Score** | **Load** | **Total** |
|------------|-----------------------|-----------|-----------|-----------|----------|-----------|
| 6          | 3,840                 | 47        | 319       | 84        | 29       | 479       |
| 12         | 7,680                 | 54        | 605       | 153       | 38       | 850       |
| 18         | 11,520                | 61        | 894       | 222       | 48       | 1,225     |

##### A.2 Fresh shrink as a share of fresh sales

| **Group**              | **Ten weeks before** | **Ten weeks of pilot** | **Change** |
|------------------------|----------------------|------------------------|------------|
| Pilot stores (18)      | 5.90%                | 4.60%                  | -22.0%     |
| All other stores (194) | 5.40%                | 5.08%                  | -5.9%      |

##### A.3 Forecast error at item, store and day (weighted)

The current four-week average scores 33.6%. The pilot retrained every night, so its figure is for a model one day old trained on 104 weeks. We also tried:

| **Days since retraining** | **Error** |
|---------------------------|-----------|
| 1                         | 24.1%     |
| 3                         | 24.2%     |
| 7                         | 24.5%     |
| 14                        | 26.0%     |
| 28                        | 29.3%     |

| **Weeks of history used** | **Error** |
|---------------------------|-----------|
| 104                       | 24.1%     |
| 52                        | 24.8%     |
| 26                        | 26.3%     |
| 13                        | 30.9%     |
| 5                         | 36.2%     |

## DP-26-019\_nightly\_fresh\_markdown\_pricing.pdf

[Open the file](inputs/DP-26-019_nightly_fresh_markdown_pricing.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
Grandmont Foods  |  Data Processing Services  |  Project intake, 2026 second half
Nightly fresh markdown pricing
Proposal
DP-26-019
Sponsor
Alexis Campbell, Director, Pricing
Prepared by
Pricing Systems
Submitted
July 1, 2026
Requested go-live
January 18, 2027
What we want to do
Today a department manager walks the case in the afternoon and puts a 30% or 50% sticker on whatever looks 
old. We want to set the markdown overnight for every fresh item near its date, store by store, at the smallest 
discount that will clear it.
Proposed processing
One new job, MKD530. It needs tonight's on-hand from INV310 and tonight's price change file from PRC500. It 
picks the items close to date, works out the discount and writes the new price to ITEMLOC. PRC520 then 
carries the markdowns to the stores with the rest of the price file.

Holds ITEMLOC (X) from start to finish, so nobody changes a price or an on-hand under it.

Uses four slots.

Runs alongside the order calculation, RPL420.
Effect on the night
We ran it on May 12 on a copy of the production tables for the 64 stores with digital shelf labels. It took 17 
minutes: 12.4 to choose items and set prices and 4.4 to write them. It covered 99,100 fresh items. The time 
goes up in line with the number of items. Because it runs beside RPL420, which takes 36 minutes, it adds 
nothing to the night.
In the store
No store labor is needed. The digital label changes itself when the price file lands, and the register already has 
the same price.
Effort
Role
Hours
Batch programmer
150
Data engineer
280
Database administrator
130
QA analyst
180
Scheduler / operations
30
Batch programmer hours cover PRC510 and PRC520. Database administrator hours cover the new staging, 
index and lock work on ITEMLOC.
Cost and benefit
In an eight-week test in digital-label stores, better-timed markdowns cut fresh shrink by 12% against matched 
stores without it. Company fresh shrink is $27.7 million, so the benefit is $3,324,000 a year.

--- page 2 of 2 ---
Grandmont Foods  |  Data Processing Services  |  Project intake, 2026 second half
Item
Amount
Internal hours, 770 at $95
$73,150
Pricing engine license, three years, and setup
$540,000
One-time total
$613,150
Yearly running cost
$95,000
Yearly benefit
$3,324,000
Schedule
Step
Dates
Build
September 21 to November 20
Test
November 23 to January 8
Go-live, all stores
Monday, January 18, 2027
```

## DP-26-021\_personal\_offers\_from\_every\_basket.docx

[Open the file](inputs/DP-26-021_personal_offers_from_every_basket.docx) · Word document, 39 KB

| **Proposal**          | DP-26-021                                            |
|-----------------------|------------------------------------------------------|
| **Sponsor**           | Patrick Rodriguez, VP, Loyalty and Digital Marketing |
| **Prepared by**       | Loyalty Marketing                                    |
| **Submitted**         | July 6, 2026                                         |
| **Requested go-live** | October 19, 2026                                     |

#### What we want to do

We send the same digital coupons to everyone. We want to send each household offers picked from what it buys. The engine is Merrivane, a hosted service that three other grocers use. It needs our full basket history every day.

#### Who we can reach

Loyalty members identify themselves at the register, but a lot of good customers never do. We can recognize them by their payment card. When the same card shows up on several baskets we treat it as a household and print the offers at the register.

| **Audience**                                        | **Households** | **Margin from offers, per year** |
|-----------------------------------------------------|----------------|----------------------------------|
| Loyalty members, matched on loyalty ID              | 1,140,000      | \$2,350,000                      |
| Non-members, matched on payment card                | 905,000        | \$1,650,000                      |
| Pharmacy customers, offers linked to what they fill | 212,000        | \$400,000                        |
| Total                                               |                | \$4,400,000                      |

The pharmacy line is the extra margin from condition-related offers, for example sugar-free items for someone filling metformin. Suppliers pay us for those placements.

#### Proposed processing

One new job, LOY820, starts when SAU100 has validated the day's transaction log. It reads TLOGSTG (S), builds the household baskets, sends them to Merrivane and loads the offers that come back. It takes 195 minutes on eight slots at an average volume. Offers are good for seven days from issue.

#### Effect on the night

None. No other job waits for LOY820 and it finishes before the stores open.

#### Data sent to Merrivane

One record for each basket line. Fields 1 to 22 are store, register, date, item, quantity, price and promotion codes. The rest are:

| **Field** | **Name**    | **Content**                              |
|-----------|-------------|------------------------------------------|
| 23        | LOY_ID      | Loyalty number, blank if none            |
| 24        | TENDER_TYPE | Credit, debit, cash, EBT, check          |
| 25        | PAN_SHA256  | SHA-256 of the card number               |
| 26        | PAN_FIRST6  | First six digits of the card number      |
| 27        | PAN_LAST4   | Last four digits of the card number      |
| 28        | RX_NBR      | Prescription number, pharmacy lines only |
| 29        | RX_NDC      | Drug code, pharmacy lines only           |
| 30        | RX_QTY      | Quantity dispensed, pharmacy lines only  |

#### Privacy

The card number is hashed, so no card data leaves the building. Pharmacy purchases are our own customers' purchases from our own stores, and members agree to the loyalty terms when they join. The loyalty terms say we may use purchase history to send offers. Merrivane has signed our standard supplier agreement.

#### Effort

| **Role**               | **Hours** |
|------------------------|-----------|
| Data engineer          | 520       |
| Database administrator | 60        |
| QA analyst             | 140       |
| Scheduler / operations | 20        |
| Information security   | 40        |

#### Cost and benefit

| **Item**                    | **Amount**  |
|-----------------------------|-------------|
| Internal hours, 780 at \$95 | \$74,100    |
| Merrivane setup             | \$390,000   |
| One-time total              | \$464,100   |
| Yearly running cost         | \$240,000   |
| Yearly benefit              | \$4,400,000 |

#### Schedule

| **Step**          | **Dates**                  |
|-------------------|----------------------------|
| Build and connect | August 10 to September 25  |
| Test              | September 28 to October 16 |
| Go-live           | Monday, October 19         |

## DP-26-022\_stream\_sales\_from\_registers.pdf

[Open the file](inputs/DP-26-022_stream_sales_from_registers.pdf) · PDF, 56 KB

```
--- page 1 of 2 ---
Grandmont Foods  |  Data Processing Services  |  Project intake, 2026 second half
Stream sales from the registers all day
Proposal
DP-26-022
Sponsor
Ryan Espinoza, Manager, Store Systems
Prepared by
Store Systems
Submitted
July 8, 2026
Requested go-live
June 14, 2027 (all stores)
What we want to do
Every night we call each store and pull the whole day's transaction log in one go. It is how we did it on dial-up. 
We want each register to send its transactions as they happen, so that by closing time the data is already here.
Proposed processing

Register software 6.0 and later can publish each transaction as it closes.

A streaming platform at the data center collects them and writes TLOGSTG through the day.

Each store sends an end-of-day marker ten minutes after it closes, with its transaction count and total. 
When the counts agree the store is complete.

POL010 and POL020 are retired. SAU100 starts as soon as every store is complete.

Stores on older register software move to 6.x through the normal register refresh.
Effect on the night
POL010 takes 37 minutes and POL020 takes about 10. With nothing to poll, 47 minutes come off the front of 
the night and every job behind them moves up by the same amount. This gives the night stream the room it 
needs for the other projects on the list.
Effort
Role
Hours
Batch programmer
220
Data engineer
160
Database administrator
40
QA analyst
160
Scheduler / operations
40
Store systems technician
640
The technician hours are for turning on and checking each store. Upgrading register software is not in this 
estimate.
Cost and benefit
Item
Amount
Internal hours, 1,260 at $95
$119,700
Streaming platform, three years
$1,480,000
Store network changes
$340,000
One-time total
$1,939,700
Yearly running cost
$118,000
Yearly benefit
$412,000

--- page 2 of 2 ---
Grandmont Foods  |  Data Processing Services  |  Project intake, 2026 second half
The yearly benefit is the polling lines we stop paying for, 212 stores at about $1,943 each. We have not priced 
the 47 minutes.
Schedule
Step
Dates
Platform build
September 8 to January 15
First 20 stores
February 16 to March 12, 2027
All other stores
March 30 to June 11, 2027
Polling retired
Monday, June 14, 2027
```

## RE\_intake\_list\_before\_the\_board.eml

[Open the file](inputs/RE_intake_list_before_the_board.eml) · email, 3 KB

```
From: Brenda Dominguez <brenda.dominguez@grandmontfoods.com>
To: DPS Planning <dps-planning@grandmontfoods.com>
Date: Fri, 17 Jul 2026 15:52:10 -0400
Subject: FW: RE: Intake list before the board

Saving this with the intake papers so you have everybody's two cents.

Brenda

________________________________
From: Benjamin Drummond
Sent: Friday, July 17, 2026 2:37 PM
To: Steven Wilson; Brenda Dominguez
Cc: Doris Watson; Amber Perry; Alexis Campbell; Patrick Rodriguez; Ryan Espinoza; Sanjay Yoshida
Subject: RE: Intake list before the board

From my side it's simple. Orders at 4:30 or my first wave starts with nobody picking. On an ordinary night I can hold the wave about 15 minutes if somebody calls me by 3:00. We did that in March. It costs me around $11,000 in overtime and some stores get their truck after the morning rush. Thanksgiving week I can't hold at all, every dock door is booked.

Ben

________________________________
From: Steven Wilson
Sent: Friday, July 17, 2026 11:15 AM
To: Brenda Dominguez
Cc: Doris Watson; Amber Perry; Benjamin Drummond; Alexis Campbell; Patrick Rodriguez; Ryan Espinoza; Sanjay Yoshida
Subject: RE: Intake list before the board

Fresh forecasting is worth more than the rest of that list put together, and it loses most of its first-year value if it misses Thanksgiving. The pilot is done and it worked. I told the merchants November 2 and I'd like the board to hear that it goes first and gets the people it needs. If something has to wait, the sales audit thing is housekeeping.

Steven

________________________________
From: Doris Watson
Sent: Friday, July 17, 2026 9:48 AM
To: Brenda Dominguez
Cc: Amber Perry
Subject: RE: Intake list before the board

014 has my name on it but I'm not going to fight for it. $31,000 a year is $31,000 a year. After year-end is fine for Retail Accounting. The auditors do use the SAU110 balancing report, so I'd want to know before anybody touches it.

Doris

________________________________
From: Sanjay Yoshida
Sent: Thursday, July 16, 2026 4:20 PM
To: Brenda Dominguez
Cc: Amber Perry
Subject: RE: Intake list before the board

All five have database work in them that only I can do, and I'm out for three weeks in September. Happy to do any of them. Not all of them.

Sanjay

________________________________
From: Brenda Dominguez
Sent: Thursday, July 16, 2026 1:05 PM
To: Steven Wilson; Doris Watson; Alexis Campbell; Patrick Rodriguez; Ryan Espinoza; Benjamin Drummond; Amber Perry; Sanjay Yoshida
Subject: Intake list before the board

Hi all. Five proposals came in for the second half: 014, 017, 019, 021 and 022. They go to the Project Review Board on Thursday, July 30. If there's anything we should know that isn't in your write-up, now's the time.

Brenda
```

## business\_and\_change\_calendar\_FY26-FY27.pdf

[Open the file](inputs/business_and_change_calendar_FY26-FY27.pdf) · PDF, 62 KB

```
Grandmont Foods  |  Data Processing Services  |  Issued July 2, 2026
Business and change calendar, August 2026 to July 2027
Production freezes
No changes go into production during a freeze. Development and testing carry on.
Freeze
First day
Last day
Reason
Holiday
Mon, Nov 9, 2026
Sun, Jan 3, 2027
Thanksgiving through New Year
Year-end close
Mon, Jan 25, 2027
Sun, Feb 14, 2027
Fiscal year-end and audit
Easter
Mon, Mar 15, 2027
Mon, Mar 29, 2027
Easter week volume
Fiscal periods
Period
Starts (Sunday)
Ends (Saturday)
Weeks
FY26 P7
Aug 2, 2026
Aug 29, 2026
4
FY26 P8
Aug 30, 2026
Oct 3, 2026
5
FY26 P9
Oct 4, 2026
Oct 31, 2026
4
FY26 P10
Nov 1, 2026
Nov 28, 2026
4
FY26 P11
Nov 29, 2026
Jan 2, 2027
5
FY26 P12
Jan 3, 2027
Jan 30, 2027
4
FY27 P1
Jan 31, 2027
Feb 27, 2027
4
FY27 P2
Feb 28, 2027
Apr 3, 2027
5
FY27 P3
Apr 4, 2027
May 1, 2027
4
FY27 P4
May 2, 2027
May 29, 2027
4
FY27 P5
May 30, 2027
Jul 3, 2027
5
Retail Accounting closes each period on the Wednesday after it ends.
Events
Date
Event
Sun, Oct 4, 2026
19 Kubiak Finer Foods stores move to Grandmont registers and join the night stream. 
Store numbers 401 to 419.
Tue, Nov 24, 2026
Thanksgiving ad prices load.
Thu, Nov 26, 2026
Thanksgiving. Stores open 7:00 AM to 3:00 PM. Distribution centers run a short crew.
Fri, Dec 25, 2026
Christmas. All stores closed.
Sun, Mar 28, 2027
Easter.
Sat, Jul 3, 2027
Holiday weekend volume.
Standing items

Stores close to customers at 11:00 PM local time every other day.

Weekly ad prices take effect Wednesday morning and load on the Tuesday night stream.

The Digital Labels program has 64 stores live. The next wave is in the FY28 capital request.

The store register refresh has no funded stores in FY26 or FY27.
```

## daily\_volumes\_2025-07\_to\_2026-07.csv

[Open the file](inputs/daily_volumes_2025-07_to_2026-07.csv) · CSV table, 23 KB

| business\_date | day | stores\_reporting | transactions | pos\_lines\_eastern | pos\_lines\_central | pos\_lines\_total | dsd\_receipt\_lines | price\_changes |
|---|---|---|---|---|---|---|---|---|
| 2025-07-01 | Tue | 212 | 454079 | 6802425 | 382516 | 7184941 | 391184 | 174030 |
| 2025-07-02 | Wed | 212 | 454509 | 6960179 | 381928 | 7342107 | 341330 | 46944 |
| 2025-07-03 | Thu | 212 | 739484 | 11010551 | 593089 | 11603640 | 410038 | 56159 |
| 2025-07-04 | Fri | 212 | 558904 | 8629324 | 472262 | 9101586 | 90157 | 66832 |
| 2025-07-05 | Sat | 212 | 617532 | 9279936 | 500273 | 9780209 | 221740 | 38475 |
| 2025-07-06 | Sun | 212 | 496296 | 7604165 | 400322 | 8004487 | 117667 | 39420 |
| 2025-07-07 | Mon | 212 | 454061 | 6746658 | 364305 | 7110963 | 374952 | 50464 |
| 2025-07-08 | Tue | 212 | 447915 | 6704733 | 366897 | 7071630 | 388116 | 186902 |
| 2025-07-09 | Wed | 212 | 459422 | 6858507 | 375211 | 7233718 | 351675 | 70970 |
| 2025-07-10 | Thu | 212 | 470747 | 7216508 | 379726 | 7596234 | 373479 | 38453 |
| 2025-07-11 | Fri | 212 | 528894 | 8147671 | 431371 | 8579042 | 348920 | 50875 |
| 2025-07-12 | Sat | 212 | 611855 | 9155934 | 499689 | 9655623 | 230265 | 51599 |
| 2025-07-13 | Sun | 212 | 503900 | 7745453 | 419615 | 8165068 | 114607 | 57939 |
| 2025-07-14 | Mon | 212 | 443127 | 6818503 | 389325 | 7207828 | 377795 | 49267 |
| 2025-07-15 | Tue | 212 | 445851 | 6821324 | 370474 | 7191798 | 396904 | 183465 |
| 2025-07-16 | Wed | 212 | 469692 | 6963666 | 373489 | 7337155 | 341124 | 65416 |
| 2025-07-17 | Thu | 212 | 482824 | 7363979 | 397033 | 7761012 | 397809 | 54169 |
| 2025-07-18 | Fri | 212 | 533141 | 8199982 | 439802 | 8639784 | 364283 | 53524 |
| 2025-07-19 | Sat | 212 | 619218 | 9288085 | 494474 | 9782559 | 218593 | 33999 |
| 2025-07-20 | Sun | 212 | 523885 | 7896491 | 434812 | 8331303 | 110460 | 66061 |
| 2025-07-21 | Mon | 212 | 442067 | 6673256 | 365037 | 7038293 | 375671 | 47261 |
| 2025-07-22 | Tue | 212 | 470890 | 7121836 | 378400 | 7500236 | 391813 | 174781 |
| 2025-07-23 | Wed | 212 | 455706 | 6981114 | 360961 | 7342075 | 328452 | 35110 |
| 2025-07-24 | Thu | 212 | 490625 | 7276125 | 387159 | 7663284 | 367192 | 34588 |
| 2025-07-25 | Fri | 212 | 541513 | 8148481 | 441764 | 8590245 | 374122 | 38345 |
| 2025-07-26 | Sat | 212 | 599370 | 9193730 | 487597 | 9681327 | 234622 | 57578 |
| 2025-07-27 | Sun | 212 | 499943 | 7501342 | 394505 | 7895847 | 115599 | 52630 |
| 2025-07-28 | Mon | 212 | 449616 | 6906613 | 363148 | 7269761 | 380809 | 42129 |
| 2025-07-29 | Tue | 212 | 465213 | 6913266 | 369443 | 7282709 | 398060 | 166217 |
| 2025-07-30 | Wed | 212 | 458317 | 7042094 | 382899 | 7424993 | 327358 | 67073 |
| 2025-07-31 | Thu | 212 | 469704 | 7206726 | 386244 | 7592970 | 382008 | 47569 |
| 2025-08-01 | Fri | 212 | 544222 | 8239619 | 450160 | 8689779 | 346284 | 52557 |
| 2025-08-02 | Sat | 212 | 588365 | 9061780 | 496807 | 9558587 | 235528 | 66045 |
| 2025-08-03 | Sun | 212 | 501017 | 7593108 | 416921 | 8010029 | 116914 | 59993 |
| 2025-08-04 | Mon | 212 | 458249 | 7042777 | 379328 | 7422105 | 361624 | 37400 |
| 2025-08-05 | Tue | 212 | 430009 | 6550567 | 340511 | 6891078 | 380119 | 180919 |
| 2025-08-06 | Wed | 212 | 476863 | 7078204 | 377475 | 7455679 | 332419 | 61931 |
| 2025-08-07 | Thu | 212 | 469633 | 7164073 | 390123 | 7554196 | 387565 | 44685 |
| 2025-08-08 | Fri | 212 | 544646 | 8281389 | 445886 | 8727275 | 361411 | 63516 |
| 2025-08-09 | Sat | 212 | 625959 | 9293684 | 495507 | 9789191 | 215010 | 64529 |
| 2025-08-10 | Sun | 212 | 521723 | 7863689 | 422812 | 8286501 | 120955 | 44031 |
| 2025-08-11 | Mon | 212 | 468863 | 7065516 | 378713 | 7444229 | 370162 | 60246 |
| 2025-08-12 | Tue | 212 | 449578 | 6937833 | 373139 | 7310972 | 397638 | 169220 |
| 2025-08-13 | Wed | 212 | 459821 | 6994029 | 378662 | 7372691 | 315208 | 69306 |
| 2025-08-14 | Thu | 212 | 482011 | 7172443 | 386570 | 7559013 | 381975 | 60521 |
| 2025-08-15 | Fri | 212 | 557949 | 8401621 | 454024 | 8855645 | 347721 | 39898 |
| 2025-08-16 | Sat | 212 | 605406 | 8988639 | 495382 | 9484021 | 213098 | 64815 |
| 2025-08-17 | Sun | 212 | 528382 | 8004321 | 432014 | 8436335 | 119914 | 36252 |
| 2025-08-18 | Mon | 212 | 461541 | 6958035 | 376470 | 7334505 | 378385 | 52028 |
| 2025-08-19 | Tue | 212 | 438276 | 6733709 | 353187 | 7086896 | 399674 | 187023 |
| 2025-08-20 | Wed | 212 | 467276 | 7033775 | 377182 | 7410957 | 338897 | 48864 |
| 2025-08-21 | Thu | 212 | 492294 | 7525207 | 408443 | 7933650 | 382391 | 50991 |
| 2025-08-22 | Fri | 212 | 548419 | 8191292 | 439646 | 8630938 | 354574 | 67542 |
| 2025-08-23 | Sat | 212 | 608919 | 9059218 | 478915 | 9538133 | 226046 | 64129 |
| 2025-08-24 | Sun | 212 | 506242 | 7498420 | 402977 | 7901397 | 118664 | 68488 |
| 2025-08-25 | Mon | 212 | 449951 | 6905396 | 371257 | 7276653 | 383171 | 34936 |
| 2025-08-26 | Tue | 212 | 439254 | 6507201 | 351577 | 6858778 | 409836 | 187206 |
| 2025-08-27 | Wed | 212 | 480592 | 7110857 | 391130 | 7501987 | 356577 | 48491 |
| 2025-08-28 | Thu | 212 | 502938 | 7467356 | 400437 | 7867793 | 383005 | 41407 |

… (324 more rows in the original file)

## night\_stream\_NS01\_jobs\_and\_commitments.xlsx

[Open the file](inputs/night_stream_NS01_jobs_and_commitments.xlsx) · Excel workbook, 13 KB

**Sheet: Jobs**

| Night stream NS01 - job definitions, scheduler export 2026-07-17 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A job starts when everything in "Waits for" has ended, the not-before time has passed and its database resource is free. |   |   |   |   |   |   |   |   |   |
| Job | What it does | Application | Not before (ET) | Waits for | Database resource | Slots | Restart after failure | Runs | Due (ET) |
| POL010 | Poll TLOG, Eastern-time stores | POLLING | 23:10 |   |   | 2 | By store | Every night |   |
| POL020 | Poll TLOG, Central-time stores | POLLING | 00:10 |   |   | 1 | By store | Every night |   |
| POL030 | Missing-store list and re-poll report | POLLING |   | POL010, POL020 |   | 1 | From top | Every night |   |
| FUL050 | Fuel center pump totals | POLLING | 00:20 |   |   | 1 | From top | Every night |   |
| SAU100 | Merge and validate TLOG | SALES AUDIT |   | POL010, POL020 | TLOGSTG(X) | 1 | Checkpoint | Every night |   |
| SAU110 | Sales audit: balance store/register/tender, build audited sales | SALES AUDIT |   | SAU100 | TLOGSTG(S) | 1 | From top | Every night |   |
| SAU120 | Over/short report | SALES AUDIT |   | SAU110 |   | 1 | From top | Every night |   |
| SAU130 | Tender settlement extract to bank | SALES AUDIT |   | SAU110 |   | 1 | From top | Every night | 06:00 |
| SAU140 | Media reconciliation | SALES AUDIT |   | SAU130 |   | 1 | From top | Every night |   |
| SAU190 | Archive TLOG, clear staging | SALES AUDIT | 06:30 | SAU110, LOY810, DWH710 | TLOGSTG(X) | 1 | From top | Every night |   |
| DSD200 | Receive vendor invoices from EDI mailbox (mailbox closes 00:30) | DSD | 00:30 |   |   | 1 | From top | Every night |   |
| DSD210 | Load store receiving and vendor invoice lines | DSD |   | DSD200 |   | 1 | From top | Every night |   |
| DSD220 | Three-way match, receipt to invoice to cost | DSD |   | DSD210 |   | 1 | Checkpoint | Every night |   |
| DSD230 | Post matched receipts, write exceptions | DSD |   | DSD220 |   | 1 | From top | Every night |   |
| DSD240 | Vendor chargeback file | DSD |   | DSD230 |   | 1 | From top | Every night |   |
| WHS250 | Warehouse ship confirms from WMS | WAREHOUSE | 00:15 |   |   | 1 | From top | Every night |   |
| INV310 | Post sales and receipts to perpetual inventory | INVENTORY |   | SAU110, DSD230, WHS250 | ITEMLOC(X) | 1 | Checkpoint | Every night |   |
| INV320 | Write daily on-hand snapshot (ITEMLOC\_DAILY) | INVENTORY |   | INV310 | ITEMLOC(S) | 1 | From top | Every night |   |
| INV330 | Negative on-hand report | INVENTORY |   | INV320 |   | 1 | From top | Every night |   |
| INV390 | Purge ITEMLOC\_DAILY, keep 35 days | INVENTORY |   | INV330 |   | 1 | From top | Every night |   |
| ECM750 | On-hand feed to online ordering | ECOMMERCE |   | INV310 | ITEMLOC(S) | 1 | From top | Every night | 05:30 |
| RPL400 | Center-store demand forecast update | REPLENISHMENT |   | INV310 | ITEMLOC(S) | 1 | From top | Every night |   |
| RPL410 | Promotion lift merge | REPLENISHMENT |   | INV310 |   | 1 | From top | Every night |   |
| RPL420 | Order calculation, all item-locations | REPLENISHMENT |   | RPL400, RPL410 | ITEMLOC(S) | 8 | From top | Every night |   |
| RPL430 | Order exception report to buyers | REPLENISHMENT |   | RPL420 |   | 1 | From top | Every night | 07:00 |
| RPL440 | Truck build and allocation | REPLENISHMENT |   | RPL420 |   | 1 | From top | Every night |   |
| RPL450 | Release orders to the three DC warehouse systems | REPLENISHMENT |   | RPL440 |   | 1 | From top | Every night | 04:30 |
| RPL460 | Direct vendor purchase orders, EDI out | REPLENISHMENT |   | RPL450 |   | 1 | From top | Every night | 06:30 |
| PRC500 | Build price change file | PRICING | 00:30 |   |   | 1 | From top | Every night |   |
| PRC505 | Load weekly ad prices | PRICING | 00:30 |   |   | 1 | From top | Tuesday business date only |   |
| PRC510 | Apply price changes to ITEMLOC | PRICING |   | PRC500, PRC505, RPL420 | ITEMLOC(X) | 1 | From top | Every night |   |
| PRC520 | Send price file to stores (registers, scales, shelf labels) | PRICING |   | PRC510 |   | 2 | By store | Every night | 04:45 |
| PRC530 | Shelf tag print file | PRICING |   | PRC510 |   | 1 | From top | Every night | 05:30 |
| LOY810 | Post loyalty points | LOYALTY |   | SAU110 | TLOGSTG(S) | 1 | Checkpoint | Every night | 06:00 |
| LOY830 | Digital coupon redemption settle | LOYALTY |   | LOY810 |   | 1 | From top | Every night |   |
| RX710 | Pharmacy dispensing interface | PHARMACY | 23:30 |   |   | 1 | From top | Every night |   |
| RX720 | Pharmacy third-party claims batch | PHARMACY |   | RX710 |   | 1 | Checkpoint | Every night |   |
| GL610 | Sales journal to general ledger | FINANCE |   | SAU110, FUL050 |   | 1 | From top | Every night | 07:00 |
| GL620 | Inventory journal to general ledger | FINANCE |   | INV310, DSD240 |   | 1 | From top | Every night | 07:00 |
| GL640 | Weekly sales and margin close | FINANCE |   | GL610, GL620 |   | 1 | From top | Saturday business date only | 07:00 |
| LAB650 | Labor and time punch import | FINANCE | 00:45 |   |   | 1 | From top | Every night |   |
| DWH700 | Warehouse: load audited sales | REPORTING |   | SAU110 |   | 1 | Checkpoint | Every night |   |
| DWH710 | Warehouse: load basket detail | REPORTING |   | DWH700 | TLOGSTG(S) | 1 | Checkpoint | Every night |   |
| DWH720 | Warehouse: refresh morning dashboards | REPORTING |   | DWH710, INV320 |   | 2 | From top | Every night | 07:00 |
| BKP900 | Incremental database backup (online) | OPERATIONS |   | RPL450, PRC510 |   | 2 | From top | Sunday to Friday business dates |   |
| BKP910 | Full database backup (online) | OPERATIONS |   | RPL450, PRC510 |   | 3 | From top | Saturday business date only |   |

**Sheet: Commitments**

| Commitments the night stream runs to |   |   |   |   |
|---|---|---|---|---|
| Due (ET) | Job | Commitment | Owner | Notes |
| 04:30 | RPL450 | Store orders released to the Romulus, Grand Rapids and Toledo distribution centers | Benjamin Drummond, Distribution | Seven nights a week. First selection wave starts 04:45, first trailers leave 05:45. |
| 04:45 | PRC520 | Price file complete at every store | Alexis Campbell, Pricing | Registers, scales and digital labels take about an hour to apply it. Stores open at 06:00. |
| 05:30 | ECM750 | On-hand feed to online ordering | Digital | First pickup slots open 06:00. |
| 05:30 | PRC530 | Shelf tag print file | Store Operations |   |
| 06:00 | SAU130 | Tender settlement extract | Treasury | Bank cut-off. |
| 06:00 | LOY810 | Points balances current | Loyalty |   |
| 06:30 | RPL460 | Direct vendor purchase orders | Procurement | EDI mailbox sweep. |
| 07:00 | GL610, GL620, GL640 | Journals ready for the general ledger | Retail Accounting | GL640 on the Saturday business date only. |
| 07:00 | DWH720 | Morning dashboards | Reporting |   |
| 07:00 | RPL430 | Order exceptions to buyers | Procurement |   |

**Sheet: Pool and resources**

| Pool and shared resources |   |   |
|---|---|---|
| Item | Setting | Notes |
| NS01 batch pool | 18 slots | Used by the night stream from 23:00 to 07:00. Between 07:00 and 22:00 the same 18 slots are open for day work, typically 4 to 6 in use. |
| ITEMLOC | (X) one job at a time, (S) shared | Item-location table: on-hand, shelf price, order parameters for every active item in every store. An (X) job cannot run while any (X) or (S) job holds the table, and the other way round. |
| TLOGSTG | (X) / (S), same rule | Staging table for the day's transaction log. SAU190 clears it at 06:30. The archive copy stays online for 13 months. |
| On-call | One programmer | Average time from failure to restart this year: 9 minutes. |
| Elapsed times | See run log | The log shows the records read for each run. |

**Sheet: Late and close calls**

| Order release: late nights and watch nights since July 2025 |   |   |   |   |
|---|---|---|---|---|
| Kept by night operations (Amber Perry) |   |   |   |   |
| Business date | Day | RPL450 ended (ET) | Against 04:30 | Note from operations |
| 2025-08-30 | Sat | 04:43 | Late 13 min | SAU110 ended with a data error (S0C7) on a bad tender record. Patched and rerun from the top. |
| 2025-10-21 | Tue | 03:48 | 42 min to spare | RPL420 timed out, rerun from the top. |
| 2025-11-25 | Tue | 04:01 | 29 min to spare | No failures. Ad night plus holiday volume. On watch. |
| 2025-11-26 | Wed | 04:16 | 14 min to spare | No failures. Heaviest sales day of the year. On watch, every job ran back to back. |
| 2025-12-20 | Sat | 05:26 | Late 56 min | SAU110 S0C7, gift card record. Rerun from the top. Trailers left up to 50 minutes late, 43 stores got afternoon deliveries. |
| 2025-12-23 | Tue | 04:10 | 20 min to spare | No failures. On watch. |
| 2026-01-23 | Fri | 04:02 | 28 min to spare | No failures. Storm stock-up. |
| 2026-03-07 | Sat | 04:38 | Late 8 min | No failures and nothing unusual in the log. Distribution held the first wave. |
| 2026-04-04 | Sat | 03:58 | 32 min to spare | No failures. Easter Saturday. |
| 2026-05-02 | Sat | 04:36 | Late 6 min | SAU110 S0C7. Rerun from the top. |
| 2026-06-27 | Sat | 04:57 | Late 27 min | SAU110 S0C7 near the end of the step. Rerun from the top. |

## night\_stream\_run\_log\_2026-04-26\_to\_2026-07-18.csv

[Open the file](inputs/night_stream_run_log_2026-04-26_to_2026-07-18.csv) · CSV table, 295 KB

| BUS\_DATE | JOB | RUN\_NO | START\_ET | END\_ET | ELAPSED | RECS\_IN | SLOTS | CC |
|---|---|---|---|---|---|---|---|---|
| 2026-04-26 | POL010 | 1 | 2026-04-26 23:10:00 | 2026-04-26 23:47:18 | 00:37:18 | 7749471 | 2 | 0000 |
| 2026-04-26 | RX710 | 1 | 2026-04-26 23:30:00 | 2026-04-26 23:40:54 | 00:10:54 | 37510 | 1 | 0000 |
| 2026-04-26 | RX720 | 1 | 2026-04-26 23:41:01 | 2026-04-27 00:04:04 | 00:23:03 | 39415 | 1 | 0000 |
| 2026-04-26 | POL020 | 1 | 2026-04-27 00:10:00 | 2026-04-27 00:18:58 | 00:08:58 | 415778 | 1 | 0000 |
| 2026-04-26 | WHS250 | 1 | 2026-04-27 00:15:00 | 2026-04-27 00:29:20 | 00:14:20 | 63067 | 1 | 0000 |
| 2026-04-26 | POL030 | 1 | 2026-04-27 00:19:05 | 2026-04-27 00:21:38 | 00:02:33 | 218 | 1 | 0000 |
| 2026-04-26 | SAU100 | 1 | 2026-04-27 00:19:05 | 2026-04-27 00:38:02 | 00:18:57 | 8165248 | 1 | 0000 |
| 2026-04-26 | FUL050 | 1 | 2026-04-27 00:20:00 | 2026-04-27 00:25:04 | 00:05:04 | 9598 | 1 | 0000 |
| 2026-04-26 | DSD200 | 1 | 2026-04-27 00:30:00 | 2026-04-27 00:31:59 | 00:01:59 | 2888 | 1 | 0000 |
| 2026-04-26 | PRC500 | 1 | 2026-04-27 00:30:00 | 2026-04-27 00:42:25 | 00:12:25 | 65914 | 1 | 0000 |
| 2026-04-26 | DSD210 | 1 | 2026-04-27 00:32:06 | 2026-04-27 00:38:39 | 00:06:33 | 116914 | 1 | 0000 |
| 2026-04-26 | SAU110 | 1 | 2026-04-27 00:38:09 | 2026-04-27 01:45:21 | 01:07:12 | 8165248 | 1 | 0000 |
| 2026-04-26 | DSD220 | 1 | 2026-04-27 00:38:46 | 2026-04-27 00:52:41 | 00:13:55 | 116914 | 1 | 0000 |
| 2026-04-26 | LAB650 | 1 | 2026-04-27 00:45:00 | 2026-04-27 00:57:04 | 00:12:04 | 58171 | 1 | 0000 |
| 2026-04-26 | DSD230 | 1 | 2026-04-27 00:52:48 | 2026-04-27 00:57:06 | 00:04:18 | 116914 | 1 | 0000 |
| 2026-04-26 | DSD240 | 1 | 2026-04-27 00:57:13 | 2026-04-27 01:01:20 | 00:04:07 | 116914 | 1 | 0000 |
| 2026-04-26 | DWH700 | 1 | 2026-04-27 01:45:27 | 2026-04-27 02:08:19 | 00:22:52 | 8165248 | 1 | 0000 |
| 2026-04-26 | GL610 | 1 | 2026-04-27 01:45:27 | 2026-04-27 01:54:24 | 00:08:57 | 8165248 | 1 | 0000 |
| 2026-04-26 | INV310 | 1 | 2026-04-27 01:45:27 | 2026-04-27 02:05:24 | 00:19:57 | 8165248 | 1 | 0000 |
| 2026-04-26 | LOY810 | 1 | 2026-04-27 01:45:27 | 2026-04-27 02:02:55 | 00:17:28 | 8165248 | 1 | 0000 |
| 2026-04-26 | SAU120 | 1 | 2026-04-27 01:45:27 | 2026-04-27 01:49:29 | 00:04:02 | 8165248 | 1 | 0000 |
| 2026-04-26 | SAU130 | 1 | 2026-04-27 01:45:27 | 2026-04-27 01:52:23 | 00:06:56 | 8165248 | 1 | 0000 |
| 2026-04-26 | SAU140 | 1 | 2026-04-27 01:52:31 | 2026-04-27 01:58:50 | 00:06:19 | 8165248 | 1 | 0000 |
| 2026-04-26 | LOY830 | 1 | 2026-04-27 02:03:03 | 2026-04-27 02:09:16 | 00:06:13 | 8165248 | 1 | 0000 |
| 2026-04-26 | ECM750 | 1 | 2026-04-27 02:05:32 | 2026-04-27 02:17:03 | 00:11:31 | 6103276 | 1 | 0000 |
| 2026-04-26 | GL620 | 1 | 2026-04-27 02:05:32 | 2026-04-27 02:14:31 | 00:08:59 | 2187 | 1 | 0000 |
| 2026-04-26 | INV320 | 1 | 2026-04-27 02:05:32 | 2026-04-27 02:21:00 | 00:15:28 | 6086164 | 1 | 0000 |
| 2026-04-26 | RPL400 | 1 | 2026-04-27 02:05:32 | 2026-04-27 02:23:00 | 00:17:28 | 8165248 | 1 | 0000 |
| 2026-04-26 | RPL410 | 1 | 2026-04-27 02:05:32 | 2026-04-27 02:11:23 | 00:05:51 | 431412 | 1 | 0000 |
| 2026-04-26 | DWH710 | 1 | 2026-04-27 02:08:26 | 2026-04-27 02:35:57 | 00:27:31 | 8165248 | 1 | 0000 |
| 2026-04-26 | INV330 | 1 | 2026-04-27 02:21:07 | 2026-04-27 02:25:05 | 00:03:58 | 6353003 | 1 | 0000 |
| 2026-04-26 | RPL420 | 1 | 2026-04-27 02:23:07 | 2026-04-27 02:58:41 | 00:35:34 | 6100918 | 8 | 0000 |
| 2026-04-26 | INV390 | 1 | 2026-04-27 02:25:12 | 2026-04-27 02:31:23 | 00:06:11 | 5983373 | 1 | 0000 |
| 2026-04-26 | DWH720 | 1 | 2026-04-27 02:36:04 | 2026-04-27 02:49:57 | 00:13:53 | 8165248 | 2 | 0000 |
| 2026-04-26 | PRC510 | 1 | 2026-04-27 02:58:48 | 2026-04-27 03:07:40 | 00:08:52 | 65914 | 1 | 0000 |
| 2026-04-26 | RPL430 | 1 | 2026-04-27 02:58:48 | 2026-04-27 03:03:40 | 00:04:52 | 21207 | 1 | 0000 |
| 2026-04-26 | RPL440 | 1 | 2026-04-27 02:58:48 | 2026-04-27 03:06:58 | 00:08:10 | 6074147 | 1 | 0000 |
| 2026-04-26 | RPL450 | 1 | 2026-04-27 03:07:05 | 2026-04-27 03:16:23 | 00:09:18 | 6100316 | 1 | 0000 |
| 2026-04-26 | PRC520 | 1 | 2026-04-27 03:07:48 | 2026-04-27 03:27:12 | 00:19:24 | 65914 | 2 | 0000 |
| 2026-04-26 | PRC530 | 1 | 2026-04-27 03:07:48 | 2026-04-27 03:15:17 | 00:07:29 | 65914 | 1 | 0000 |
| 2026-04-26 | BKP900 | 1 | 2026-04-27 03:16:31 | 2026-04-27 03:51:02 | 00:34:31 | 0 | 2 | 0000 |
| 2026-04-26 | RPL460 | 1 | 2026-04-27 03:16:31 | 2026-04-27 03:25:36 | 00:09:05 | 16999 | 1 | 0000 |
| 2026-04-26 | SAU190 | 1 | 2026-04-27 06:30:00 | 2026-04-27 06:42:29 | 00:12:29 | 8165248 | 1 | 0000 |
| 2026-04-27 | POL010 | 1 | 2026-04-27 23:10:00 | 2026-04-27 23:44:01 | 00:34:01 | 6881542 | 2 | 0000 |
| 2026-04-27 | RX710 | 1 | 2026-04-27 23:30:00 | 2026-04-27 23:41:17 | 00:11:17 | 39642 | 1 | 0000 |
| 2026-04-27 | RX720 | 1 | 2026-04-27 23:41:25 | 2026-04-28 00:04:54 | 00:23:29 | 37003 | 1 | 0000 |
| 2026-04-27 | POL020 | 1 | 2026-04-28 00:10:00 | 2026-04-28 00:19:05 | 00:09:05 | 364505 | 1 | 0000 |
| 2026-04-27 | WHS250 | 1 | 2026-04-28 00:15:00 | 2026-04-28 00:29:31 | 00:14:31 | 61472 | 1 | 0000 |
| 2026-04-27 | POL030 | 1 | 2026-04-28 00:19:12 | 2026-04-28 00:21:36 | 00:02:24 | 208 | 1 | 0000 |
| 2026-04-27 | SAU100 | 1 | 2026-04-28 00:19:12 | 2026-04-28 00:36:34 | 00:17:22 | 7246047 | 1 | 0000 |
| 2026-04-27 | FUL050 | 1 | 2026-04-28 00:20:00 | 2026-04-28 00:25:06 | 00:05:06 | 9520 | 1 | 0000 |
| 2026-04-27 | DSD200 | 1 | 2026-04-28 00:30:00 | 2026-04-28 00:31:58 | 00:01:58 | 2979 | 1 | 0000 |
| 2026-04-27 | PRC500 | 1 | 2026-04-28 00:30:00 | 2026-04-28 00:41:13 | 00:11:13 | 55259 | 1 | 0000 |
| 2026-04-27 | DSD210 | 1 | 2026-04-28 00:32:05 | 2026-04-28 00:46:10 | 00:14:05 | 368846 | 1 | 0000 |
| 2026-04-27 | SAU110 | 1 | 2026-04-28 00:36:42 | 2026-04-28 01:36:56 | 01:00:14 | 7246047 | 1 | 0000 |
| 2026-04-27 | LAB650 | 1 | 2026-04-28 00:45:00 | 2026-04-28 00:56:46 | 00:11:46 | 57082 | 1 | 0000 |
| 2026-04-27 | DSD220 | 1 | 2026-04-28 00:46:18 | 2026-04-28 01:22:12 | 00:35:54 | 368846 | 1 | 0000 |
| 2026-04-27 | DSD230 | 1 | 2026-04-28 01:22:19 | 2026-04-28 01:31:58 | 00:09:39 | 368846 | 1 | 0000 |
| 2026-04-27 | DSD240 | 1 | 2026-04-28 01:32:05 | 2026-04-28 01:38:41 | 00:06:36 | 368846 | 1 | 0000 |

… (3,585 more rows in the original file)

## project\_capacity\_Aug26\_to\_Jun27.xlsx

[Open the file](inputs/project_capacity_Aug26_to_Jun27.xlsx) · Excel workbook, 10 KB

**Sheet: Available for projects**

| Hours available for new project work, August 2026 to June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| After support, on-call, leave, the Kubiak store conversion and other approved work. No contractors are approved for this period. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Role | People | Aug-26 | Sep-26 | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Feb-27 | Mar-27 | Apr-27 | May-27 | Jun-27 | Notes |
| Batch programmer | 2 | 175 | 165 | 190 | 150 | 130 | 140 | 120 | 170 | 180 | 180 | 170 | Both can work on the COBOL in sales audit, inventory and replenishment. Nobody else can. |
| Data engineer | 3 | 230 | 260 | 270 | 240 | 210 | 230 | 250 | 290 | 300 | 290 | 280 | Warehouse, forecasting and loyalty platforms. No COBOL. |
| Database administrator | 1 | 60 | 35 | 45 | 55 | 45 | 40 | 45 | 70 | 75 | 75 | 70 | Sanjay Yoshida. Out September 14 to October 2. Any new table, index, partition or lock change goes through him. |
| QA analyst | 2 | 150 | 110 | 140 | 120 | 110 | 120 | 110 | 150 | 160 | 160 | 150 | Kubiak conversion testing runs through October 4. |
| Scheduler / operations | 1 | 40 | 35 | 40 | 40 | 30 | 35 | 35 | 45 | 45 | 45 | 45 | Amber Perry's team. |
| Store systems technician | 6 | 120 | 90 | 110 | 260 | 180 | 320 | 340 | 380 | 380 | 380 | 360 | Field team. Kubiak register work through October. |
| Information security | 1 | 25 | 25 | 25 | 25 | 20 | 25 | 25 | 30 | 30 | 30 | 30 | Review time only. |

**Sheet: How it was built**

| Gross hours less what is already spoken for |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Role | Month | Gross hours | Support, on-call and other approved work | Kubiak conversion | Leave and training | Available |
| Batch programmer | Aug-26 | 336 | 91 | 48 | 22 | 175 |
| Batch programmer | Sep-26 | 336 | 90 | 58 | 23 | 165 |
| Batch programmer | Oct-26 | 352 | 121 | 19 | 22 | 190 |
| Batch programmer | Nov-26 | 320 | 147 | 0 | 23 | 150 |
| Batch programmer | Dec-26 | 352 | 191 | 0 | 31 | 130 |
| Batch programmer | Jan-27 | 320 | 155 | 0 | 25 | 140 |
| Batch programmer | Feb-27 | 320 | 172 | 0 | 28 | 120 |
| Batch programmer | Mar-27 | 368 | 171 | 0 | 27 | 170 |
| Batch programmer | Apr-27 | 352 | 148 | 0 | 24 | 180 |
| Batch programmer | May-27 | 320 | 121 | 0 | 19 | 180 |
| Batch programmer | Jun-27 | 352 | 157 | 0 | 25 | 170 |
| Data engineer | Aug-26 | 504 | 236 | 0 | 38 | 230 |
| Data engineer | Sep-26 | 504 | 210 | 0 | 34 | 260 |
| Data engineer | Oct-26 | 528 | 222 | 0 | 36 | 270 |
| Data engineer | Nov-26 | 480 | 207 | 0 | 33 | 240 |
| Data engineer | Dec-26 | 528 | 274 | 0 | 44 | 210 |
| Data engineer | Jan-27 | 480 | 215 | 0 | 35 | 230 |
| Data engineer | Feb-27 | 480 | 198 | 0 | 32 | 250 |
| Data engineer | Mar-27 | 552 | 226 | 0 | 36 | 290 |
| Data engineer | Apr-27 | 528 | 197 | 0 | 31 | 300 |
| Data engineer | May-27 | 480 | 164 | 0 | 26 | 290 |
| Data engineer | Jun-27 | 528 | 214 | 0 | 34 | 280 |
| Database administrator | Aug-26 | 168 | 64 | 32 | 12 | 60 |
| Database administrator | Sep-26 | 168 | 29 | 45 | 59 | 35 |
| Database administrator | Oct-26 | 176 | 101 | 15 | 15 | 45 |
| Database administrator | Nov-26 | 160 | 93 | 0 | 12 | 55 |
| Database administrator | Dec-26 | 176 | 116 | 0 | 15 | 45 |
| Database administrator | Jan-27 | 160 | 106 | 0 | 14 | 40 |
| Database administrator | Feb-27 | 160 | 102 | 0 | 13 | 45 |
| Database administrator | Mar-27 | 184 | 101 | 0 | 13 | 70 |
| Database administrator | Apr-27 | 176 | 89 | 0 | 12 | 75 |
| Database administrator | May-27 | 160 | 75 | 0 | 10 | 75 |
| Database administrator | Jun-27 | 176 | 94 | 0 | 12 | 70 |
| QA analyst | Aug-26 | 336 | 105 | 55 | 26 | 150 |
| QA analyst | Sep-26 | 336 | 119 | 76 | 31 | 110 |
| QA analyst | Oct-26 | 352 | 158 | 25 | 29 | 140 |
| QA analyst | Nov-26 | 320 | 172 | 0 | 28 | 120 |
| QA analyst | Dec-26 | 352 | 209 | 0 | 33 | 110 |
| QA analyst | Jan-27 | 320 | 172 | 0 | 28 | 120 |
| QA analyst | Feb-27 | 320 | 181 | 0 | 29 | 110 |
| QA analyst | Mar-27 | 368 | 188 | 0 | 30 | 150 |
| QA analyst | Apr-27 | 352 | 166 | 0 | 26 | 160 |
| QA analyst | May-27 | 320 | 138 | 0 | 22 | 160 |
| QA analyst | Jun-27 | 352 | 174 | 0 | 28 | 150 |
| Scheduler / operations | Aug-26 | 168 | 111 | 0 | 17 | 40 |
| Scheduler / operations | Sep-26 | 168 | 115 | 0 | 18 | 35 |
| Scheduler / operations | Oct-26 | 176 | 117 | 0 | 19 | 40 |
| Scheduler / operations | Nov-26 | 160 | 104 | 0 | 16 | 40 |
| Scheduler / operations | Dec-26 | 176 | 126 | 0 | 20 | 30 |
| Scheduler / operations | Jan-27 | 160 | 108 | 0 | 17 | 35 |
| Scheduler / operations | Feb-27 | 160 | 108 | 0 | 17 | 35 |
| Scheduler / operations | Mar-27 | 184 | 120 | 0 | 19 | 45 |
| Scheduler / operations | Apr-27 | 176 | 113 | 0 | 18 | 45 |
| Scheduler / operations | May-27 | 160 | 99 | 0 | 16 | 45 |
| Scheduler / operations | Jun-27 | 176 | 113 | 0 | 18 | 45 |
| Store systems technician | Aug-26 | 1008 | 498 | 266 | 124 | 120 |
| Store systems technician | Sep-26 | 1008 | 478 | 312 | 128 | 90 |
| Store systems technician | Oct-26 | 1056 | 701 | 113 | 132 | 110 |

… (19 more rows in the original file)

## store\_master\_extract\_2026-07-15.xlsx

[Open the file](inputs/store_master_extract_2026-07-15.xlsx) · Excel workbook, 23 KB

**Sheet: Stores**

| Store master extract, 2026-07-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every store closes to customers at 11:00 PM local time. Kubiak volumes are from the seller's registers, last 13 weeks. Kubiak shrink was not supplied. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Store | Banner | City | State | Time zone | Opened | Format | Register software | Shelf labels | Pharmacy | POS lines, average week | Active items | Fresh items (all 5 depts) | Fresh shrink, last 52 weeks (\$) | Status |
| 1 | Grandmont | Roseville | MI | Eastern | 1965 | Conventional | 6.2 | Paper | Y | 307400 | 26051 | 1454 | 146900 | Open |
| 2 | Grandmont | Southfield | MI | Eastern | 1963 | Conventional | 6.2 | Paper | Y | 280700 | 27701 | 1395 | 151600 | Open |
| 3 | Grandmont | Marquette | MI | Eastern | 1963 | Conventional | 6.2 | Paper | N | 218900 | 27354 | 1448 | 115900 | Open |
| 4 | Grandmont | Mount Pleasant | MI | Eastern | 1962 | Conventional | 6.2 | Digital | N | 203700 | 29487 | 1403 | 87800 | Open |
| 5 | Grandmont | Dearborn | MI | Eastern | 1962 | Conventional | 6.2 | Paper | N | 244400 | 27583 | 1422 | 119800 | Open |
| 6 | Grandmont | Ann Arbor | MI | Eastern | 1963 | Neighborhood | 5.1 | Paper | N | 194800 | 23678 | 1289 | 95300 | Open |
| 7 | Grandmont | Pontiac | MI | Eastern | 1966 | Conventional | 6.2 | Paper | N | 237600 | 26061 | 1470 | 136800 | Open |
| 8 | Grandmont | Alpena | MI | Eastern | 1962 | Conventional | 6.2 | Digital | Y | 258600 | 28205 | 1477 | 132000 | Open |
| 9 | Grandmont | Muskegon | MI | Eastern | 1965 | Conventional | 6.2 | Paper | Y | 315000 | 25763 | 1423 | 149400 | Open |
| 10 | Grandmont | Bay City | MI | Eastern | 1962 | Conventional | 6.2 | Paper | N | 221000 | 25132 | 1450 | 96500 | Open |
| 13 | Grandmont | East Lansing | MI | Eastern | 1967 | Conventional | 6.2 | Paper | Y | 320600 | 25879 | 1480 | 155000 | Open |
| 14 | Grandmont | South Bend | IN | Eastern | 1965 | Conventional | 5.1 | Paper | N | 221800 | 29503 | 1373 | 105000 | Open |
| 16 | Grandmont | Dearborn | MI | Eastern | 1963 | Conventional | 6.2 | Digital | N | 206800 | 27085 | 1373 | 109900 | Open |
| 17 | Grandmont | Toledo | OH | Eastern | 1963 | Conventional | 5.1 | Paper | Y | 263900 | 27104 | 1470 | 157700 | Open |
| 18 | Grandmont | Goshen | IN | Eastern | 1967 | Conventional | 6.2 | Digital | Y | 388600 | 28115 | 1444 | 189400 | Open |
| 19 | Grandmont | Jackson | MI | Eastern | 1968 | Conventional | 6.2 | Digital | Y | 259700 | 27887 | 1476 | 163200 | Open |
| 21 | Grandmont | Ann Arbor | MI | Eastern | 1968 | Neighborhood | 6.2 | Paper | N | 121400 | 24959 | 1255 | 43700 | Open |
| 22 | Grandmont | Livonia | MI | Eastern | 1968 | Conventional | 5.1 | Paper | Y | 294100 | 27302 | 1474 | 149700 | Open |
| 23 | Grandmont | Waterford | MI | Eastern | 1969 | Conventional | 6.2 | Digital | N | 220000 | 26663 | 1428 | 99800 | Open |
| 25 | Grandmont | Adrian | MI | Eastern | 1967 | Conventional | 6.2 | Digital | Y | 327500 | 26657 | 1430 | 153400 | Open |
| 27 | Grandmont | Farmington Hills | MI | Eastern | 1970 | Conventional | 6.2 | Paper | Y | 318300 | 25974 | 1384 | 142900 | Open |
| 28 | Grandmont | Rochester Hills | MI | Eastern | 1967 | Conventional | 6.2 | Paper | N | 225500 | 28824 | 1392 | 115200 | Open |
| 30 | Grandmont | Westland | MI | Eastern | 1967 | Conventional | 5.1 | Paper | N | 245700 | 28789 | 1448 | 116100 | Open |
| 31 | Grandmont | Taylor | MI | Eastern | 1970 | Conventional | 6.2 | Digital | Y | 282900 | 26771 | 1421 | 145700 | Open |
| 32 | Grandmont | Iron Mountain | MI | Central | 1966 | Conventional | 5.1 | Paper | Y | 278100 | 26945 | 1466 | 104300 | Open |
| 33 | Grandmont | Warsaw | IN | Eastern | 1967 | Neighborhood | 6.2 | Paper | N | 191700 | 23970 | 1308 | 96200 | Open |
| 35 | Grandmont | Troy | MI | Eastern | 1967 | Neighborhood | 6.2 | Paper | N | 171600 | 22871 | 1221 | 74600 | Open |
| 36 | Grandmont | Tiffin | OH | Eastern | 1970 | Conventional | 5.1 | Paper | Y | 289600 | 27638 | 1427 | 154300 | Open |
| 37 | Grandmont | Defiance | OH | Eastern | 1970 | Conventional | 5.1 | Paper | N | 240000 | 27015 | 1443 | 95500 | Open |
| 39 | Grandmont | Rochester Hills | MI | Eastern | 1969 | Neighborhood | 6.2 | Paper | N | 164800 | 21017 | 1307 | 72100 | Open |
| 41 | Grandmont | Roseville | MI | Eastern | 1971 | Conventional | 6.2 | Paper | Y | 288600 | 27732 | 1444 | 131600 | Open |
| 42 | Grandmont | Ferndale | MI | Eastern | 1971 | Conventional | 6.2 | Paper | N | 229000 | 27653 | 1443 | 101100 | Open |
| 43 | Grandmont | Traverse City | MI | Eastern | 1970 | Conventional | 5.1 | Paper | N | 240200 | 25725 | 1469 | 126200 | Open |
| 44 | Grandmont | Grand Rapids | MI | Eastern | 1972 | Neighborhood | 6.2 | Paper | N | 185300 | 23622 | 1300 | 71000 | Open |
| 45 | Grandmont | Royal Oak | MI | Eastern | 1971 | Conventional | 6.2 | Digital | N | 242700 | 25478 | 1390 | 122700 | Open |
| 46 | Grandmont | Howell | MI | Eastern | 1969 | Conventional | 6.2 | Digital | Y | 289400 | 27046 | 1482 | 161600 | Open |
| 47 | Grandmont | Lincoln Park | MI | Eastern | 1971 | Conventional | 5.1 | Paper | Y | 292000 | 27256 | 1442 | 151600 | Open |
| 48 | Grandmont | Westland | MI | Eastern | 1973 | Conventional | 5.1 | Paper | Y | 280000 | 26899 | 1418 | 102100 | Open |
| 49 | Grandmont | Saginaw | MI | Eastern | 1969 | Conventional | 6.2 | Digital | N | 266900 | 27492 | 1445 | 121000 | Open |
| 51 | Grandmont | Midland | MI | Eastern | 1970 | Conventional | 6.2 | Digital | N | 232800 | 25389 | 1421 | 104200 | Open |
| 52 | Grandmont | Novi | MI | Eastern | 1970 | Conventional | 6.2 | Digital | N | 196300 | 28243 | 1382 | 102800 | Open |
| 53 | Grandmont | Waterford | MI | Eastern | 1969 | Conventional | 6.2 | Digital | Y | 307900 | 27275 | 1394 | 125000 | Open |
| 54 | Grandmont | Shelby Township | MI | Eastern | 1975 | Conventional | 6.2 | Digital | Y | 286500 | 27832 | 1485 | 136100 | Open |
| 55 | Grandmont | Midland | MI | Eastern | 1972 | Conventional | 6.2 | Paper | N | 207700 | 26763 | 1368 | 110300 | Open |
| 56 | Grandmont | Livonia | MI | Eastern | 1970 | Conventional | 6.2 | Digital | Y | 322300 | 25994 | 1482 | 153400 | Open |
| 57 | Grandmont | Eastpointe | MI | Eastern | 1970 | Neighborhood | 5.1 | Paper | N | 183400 | 24837 | 1291 | 69300 | Open |
| 58 | Grandmont | Fremont | OH | Eastern | 1974 | Conventional | 5.1 | Paper | N | 204600 | 28803 | 1365 | 114000 | Open |
| 60 | Grandmont | Sterling Heights | MI | Eastern | 1975 | Conventional | 6.2 | Digital | N | 227300 | 27222 | 1430 | 110200 | Open |
| 61 | Grandmont | Sylvania | OH | Eastern | 1976 | Conventional | 6.2 | Paper | N | 234700 | 26552 | 1464 | 102300 | Open |
| 63 | Grandmont | Warsaw | IN | Eastern | 1971 | Conventional | 5.1 | Paper | Y | 346800 | 27666 | 1434 | 192200 | Open |
| 64 | Grandmont | Menominee | MI | Central | 1973 | Conventional | 6.2 | Paper | Y | 360800 | 27963 | 1420 | 183700 | Open |
| 65 | Grandmont | Detroit | MI | Eastern | 1974 | Neighborhood | 5.1 | Paper | N | 187800 | 23697 | 1247 | 95000 | Open |
| 66 | Grandmont | St. Clair Shores | MI | Eastern | 1974 | Conventional | 6.2 | Digital | N | 230700 | 28367 | 1458 | 108800 | Open |
| 67 | Grandmont | Trenton | MI | Eastern | 1972 | Conventional | 6.2 | Digital | Y | 282300 | 27485 | 1475 | 142900 | Open |
| 69 | Grandmont | Livonia | MI | Eastern | 1975 | Conventional | 6.2 | Digital | Y | 282200 | 26390 | 1465 | 136200 | Open |
| 70 | Grandmont | Ypsilanti | MI | Eastern | 1972 | Conventional | 6.2 | Digital | N | 221400 | 29137 | 1405 | 92700 | Open |
| 72 | Grandmont | Ironwood | MI | Central | 1975 | Conventional | 6.2 | Paper | N | 205900 | 28352 | 1455 | 88100 | Open |

… (174 more rows in the original file)
