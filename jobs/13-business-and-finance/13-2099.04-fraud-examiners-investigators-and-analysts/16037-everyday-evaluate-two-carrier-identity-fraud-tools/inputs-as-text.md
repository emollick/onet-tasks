# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Pellam\_results\_email\_2026-08-06.eml

[Open the file](inputs/Pellam_results_email_2026-08-06.eml) · email, 2 KB

```
From: Douglas Yazzie <dyazzie@pellamdata.com>
To: Malia Medina <mmedina@willoughbyfreight.com>
Cc: Sara Nguyen <snguyen@willoughbyfreight.com>
Date: Thu, 06 Aug 2026 16:22:00 -0400
Subject: Willoughby back-test results, 1,909 loads

Hi Malia,

Results are attached (pellam_results.csv), one row for each of the 1,909 loads.

You asked for scores as of the tender date. Authority, insurance, inspections, fleet size, contacts and the rebrokering pattern are all rolled back to that day. The one piece we can't roll back is the customer report flag. Our system holds it as a current value, so a carrier somebody reported in May will show the points on a February load.

To get you around that I added two columns:

  NetworkPts          points the report added to Score (0 if there is no report)
  NetworkReportDate   date the report was filed

Points are straight addition, so Score minus NetworkPts is what the score would have been without the report. If the report was filed on or before the tender date, we would have had it live and the points belong there. The Band column is based on Score as sent.

THIN FILE means we didn't have enough history to score the carrier. New authorities and one- or two-truck outfits get it more than others.

The bank change question on your list: we match contact changes, not bank details. I answered it that way on the requirements sheet.

Quote to follow after Labor Day, or a little before if I can get it signed off.

Doug

Douglas Yazzie
Solutions Consultant, Pellam Carrier Data
513-555-0177
```

## backtest\_loads\_H1\_2026.xlsx

[Open the file](inputs/backtest_loads_H1_2026.xlsx) · Excel workbook, 163 KB

**Sheet: Loads**

| load\_no | tender\_date | carrier\_ref | origin | dest | equip | commodity | linehaul\_usd | cargo\_value\_usd | auth\_age\_days | power\_units | first\_load | cklist\_hold | hold\_reason | outcome | fraud\_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF26-100418 | 2026-01-02 | C21774 | Portsmouth, VA (PMT) | Chicago, IL | R | Frozen poultry | 2300 | 78200 | 1386 | 15 | N | N |   | CLEAN |   |
| WF26-100423 | 2026-01-02 | C83274 | Norfolk, VA (NIT) | Roanoke, VA | V | Peanuts | 625 | 39000 | 956 | 49 | N | N |   | CLEAN |   |
| WF26-100425 | 2026-01-02 | C49415 | Portsmouth, VA (PMT) | Laredo, TX | V | Peanuts | 4725 | 24300 | 2540 | 9 | N | N |   | CLEAN |   |
| WF26-100426 | 2026-01-02 | C73023 | Petersburg, VA | Harrisburg, PA | R | Produce | 1075 | 17800 | 1806 | 6 | Y | N |   | CLEAN |   |
| WF26-100427 | 2026-01-02 | C96397 | Greensboro, NC | Harrisburg, PA | FB | Machinery | 1025 | 199100 | 2976 | 6 | N | N |   | CLEAN |   |
| WF26-100428 | 2026-01-02 | C10777 | Chesapeake, VA | Chicago, IL | V | Consumer electronics | 1900 | 166100 | 2500 | 9 | Y | N |   | CLEAN |   |
| WF26-100429 | 2026-01-02 | C77566 | Chesapeake, VA | Pittsburgh, PA | FB | Lumber | 1275 | 18900 | 197 | 2 | Y | N |   | CLEAN |   |
| WF26-100430 | 2026-01-02 | C53331 | Petersburg, VA | Columbus, OH | R | Seafood | 1750 | 108400 | 3235 | 2 | N | N |   | CLEAN |   |
| WF26-100431 | 2026-01-02 | C24765 | Norfolk, VA (NIT) | Baltimore, MD | R | Seafood | 775 | 77700 | 3707 | 24 | Y | N |   | CLEAN |   |
| WF26-100432 | 2026-01-02 | C44861 | Portsmouth, VA (PMT) | Atlanta, GA | V | Household goods, retail | 1550 | 63200 | 2128 | 12 | N | N |   | CLEAN |   |
| WF26-100433 | 2026-01-02 | C94144 | Petersburg, VA | Louisville, KY | V | Auto parts | 1700 | 76300 | 1985 | 7 | N | N |   | CLEAN |   |
| WF26-100596 | 2026-01-05 | C59918 | Suffolk, VA | Chicago, IL | V | Furniture | 2400 | 24200 | 2247 | 5 | N | Y | INS | CLEAN |   |
| WF26-100597 | 2026-01-05 | C90725 | Norfolk, VA (NIT) | Petersburg, VA | DRAY | Auto parts | 350 | 69200 | 352 | 1 | N | N |   | CLEAN |   |
| WF26-100598 | 2026-01-05 | C77832 | Chesapeake, VA | Edison, NJ | R | Dairy | 1275 | 75200 | 2387 | 4 | N | N |   | CLEAN |   |
| WF26-100600 | 2026-01-05 | C18995 | Newport News, VA | Chicago, IL | V | Furniture | 2000 | 35800 | 722 | 7 | N | N |   | CLEAN |   |
| WF26-100601 | 2026-01-05 | C90942 | Portsmouth, VA (VIG) | Atlanta, GA | FB | Copper/nonferrous | 1400 | 106300 | 3093 | 27 | Y | N |   | CLEAN |   |
| WF26-100602 | 2026-01-05 | C73737 | Richmond, VA | Memphis, TN | V | Furniture | 1775 | 44100 | 3110 | 11 | N | N |   | CLEAN |   |
| WF26-100603 | 2026-01-05 | C95881 | Norfolk, VA (NIT) | Chesapeake, VA | DRAY | Consumer electronics | 350 | 238700 | 942 | 1 | N | N |   | CLEAN |   |
| WF26-100604 | 2026-01-05 | C52098 | Norfolk, VA (NIT) | Richmond, VA | DRAY | Plastic resin | 350 | 37500 | 2726 | 33 | N | N |   | CLEAN |   |
| WF26-100605 | 2026-01-05 | C57502 | Suffolk, VA | Savannah, GA | V | Furniture | 1575 | 43900 | 3872 | 6 | N | N |   | CLEAN |   |
| WF26-100606 | 2026-01-05 | C23892 | Norfolk, VA (NIT) | Memphis, TN | V | Beverages | 1950 | 26000 | 97 | 2 | N | N |   | CLEAN |   |
| WF26-100607 | 2026-01-05 | C42748 | Norfolk, VA (NIT) | Louisville, KY | V | Tires | 1575 | 104400 | 1550 | 8 | Y | N |   | CLEAN |   |
| WF26-100608 | 2026-01-05 | C61336 | Smithfield, VA | Indianapolis, IN | V | Consumer electronics | 1850 | 271100 | 2476 | 4 | N | N |   | CLEAN |   |
| WF26-100609 | 2026-01-05 | C93075 | Chesapeake, VA | Louisville, KY | V | Plastic resin | 1500 | 27800 | 1924 | 40 | N | N |   | CLEAN |   |
| WF26-100610 | 2026-01-05 | C47732 | Suffolk, VA | Chicago, IL | V | Tires | 2275 | 48600 | 3131 | 3 | N | N |   | CLEAN |   |
| WF26-100611 | 2026-01-05 | C99654 | Richmond, VA | Laredo, TX | V | Furniture | 4525 | 42500 | 3871 | 3 | N | N |   | CLEAN |   |
| WF26-100612 | 2026-01-05 | C97275 | Suffolk, VA | Pittsburgh, PA | V | Plastic resin | 1250 | 28300 | 1269 | 82 | Y | N |   | CLEAN |   |
| WF26-100613 | 2026-01-05 | C91116 | Norfolk, VA (NIT) | Raleigh, NC | R | Frozen poultry | 725 | 81200 | 1757 | 3 | N | N |   | CLEAN |   |
| WF26-100614 | 2026-01-05 | C89024 | Chesapeake, VA | Pittsburgh, PA | V | Auto parts | 1025 | 52700 | 330 | 1 | Y | N |   | CLEAN |   |
| WF26-100615 | 2026-01-05 | C15001 | Norfolk, VA (NIT) | Laredo, TX | R | Frozen poultry | 4050 | 37800 | 2799 | 5 | N | N |   | CLEAN |   |
| WF26-100776 | 2026-01-06 | C95881 | Chesapeake, VA | Chicago, IL | FB | Lumber | 2525 | 22400 | 943 | 1 | N | N |   | CLEAN |   |
| WF26-100777 | 2026-01-06 | C39805 | Richmond, VA | Dallas, TX | V | Household goods, retail | 2900 | 34000 | 2687 | 4 | N | N |   | CLEAN |   |
| WF26-100778 | 2026-01-06 | C61826 | Smithfield, VA | Edison, NJ | V | Tires | 975 | 59100 | 1082 | 8 | Y | N |   | CLEAN |   |
| WF26-100779 | 2026-01-06 | C87584 | Norfolk, VA (NIT) | Suffolk, VA | DRAY | Beverages | 475 | 28400 | 210 | 1 | N | N |   | CLEAN |   |
| WF26-100780 | 2026-01-06 | C56850 | Suffolk, VA | Indianapolis, IN | R | Dairy | 2250 | 50300 | 2674 | 8 | N | N |   | CLEAN |   |
| WF26-100781 | 2026-01-06 | C18403 | Portsmouth, VA (VIG) | Suffolk, VA | DRAY | Beverages | 350 | 32900 | 912 | 9 | N | N |   | CLEAN |   |
| WF26-100782 | 2026-01-06 | C94144 | Suffolk, VA | Dallas, TX | FB | Steel coil | 2625 | 46800 | 1989 | 7 | N | N |   | CLEAN |   |
| WF26-100783 | 2026-01-06 | C86100 | Franklin, VA | Louisville, KY | R | Pork, fresh | 1675 | 58400 | 1027 | 7 | N | N |   | CLEAN |   |
| WF26-100784 | 2026-01-06 | C35270 | Richmond, VA | Charlotte, NC | R | Seafood | 1075 | 98800 | 125 | 1 | N | N |   | CLEAN |   |
| WF26-100785 | 2026-01-06 | C28725 | Portsmouth, VA (VIG) | Franklin, VA | DRAY | Peanuts | 350 | 24500 | 2660 | 13 | N | N |   | CLEAN |   |
| WF26-100786 | 2026-01-06 | C84481 | Richmond, VA | Roanoke, VA | V | Household goods, retail | 950 | 35900 | 1494 | 31 | N | N |   | CLEAN |   |
| WF26-100787 | 2026-01-06 | C14674 | Chesapeake, VA | Nashville, TN | V | Plastic resin | 2000 | 22000 | 3220 | 6 | N | N |   | CLEAN |   |
| WF26-100788 | 2026-01-06 | C17363 | Richmond, VA | Nashville, TN | V | Plastic resin | 1750 | 35800 | 2408 | 5 | N | N |   | CLEAN |   |
| WF26-100789 | 2026-01-06 | C62570 | Petersburg, VA | Roanoke, VA | V | Tires | 875 | 53000 | 131 | 1 | N | N |   | CLEAN |   |
| WF26-100941 | 2026-01-07 | C22428 | Portsmouth, VA (VIG) | Petersburg, VA | DRAY | Plastic resin | 350 | 37000 | 1862 | 27 | N | N |   | CLEAN |   |
| WF26-100943 | 2026-01-07 | C59918 | Chesapeake, VA | Jacksonville, FL | FB | Copper/nonferrous | 1600 | 243200 | 2249 | 5 | N | N |   | CLEAN |   |
| WF26-100944 | 2026-01-07 | C56499 | Portsmouth, VA (VIG) | Dallas, TX | V | Household goods, retail | 2925 | 52600 | 358 | 2 | N | N |   | CLEAN |   |
| WF26-100945 | 2026-01-07 | C20083 | Portsmouth, VA (VIG) | Laredo, TX | V | Household goods, retail | 4725 | 57200 | 1429 | 34 | N | N |   | CLEAN |   |
| WF26-100946 | 2026-01-07 | C59490 | Suffolk, VA | Raleigh, NC | V | Household goods, retail | 700 | 60900 | 921 | 4 | N | N |   | CLEAN |   |
| WF26-100947 | 2026-01-07 | C37523 | Portsmouth, VA (VIG) | Jacksonville, FL | FB | Pipe | 1475 | 29600 | 2728 | 1 | N | N |   | CLEAN |   |
| WF26-100948 | 2026-01-07 | C95856 | Rocky Mount, NC | Atlanta, GA | V | Consumer electronics | 1725 | 207500 | 3202 | 15 | N | N |   | CLEAN |   |
| WF26-100950 | 2026-01-07 | C72900 | Smithfield, VA | Harrisburg, PA | R | Seafood | 1125 | 67100 | 2623 | 5 | N | N |   | CLEAN |   |
| WF26-100951 | 2026-01-07 | C91384 | Portsmouth, VA (VIG) | Suffolk, VA | DRAY | Coffee | 375 | 97400 | 2465 | 9 | N | N |   | CLEAN |   |
| WF26-100952 | 2026-01-07 | C69928 | Portsmouth, VA (VIG) | Suffolk, VA | DRAY | Tires | 350 | 72800 | 2060 | 37 | N | N |   | CLEAN |   |
| WF26-100953 | 2026-01-07 | C77350 | Norfolk, VA (NIT) | Richmond, VA | DRAY | Coffee | 375 | 87000 | 2161 | 1 | N | Y | INS | CLEAN |   |
| WF26-100954 | 2026-01-07 | C47732 | Portsmouth, VA (VIG) | Franklin, VA | DRAY | Paper/packaging | 425 | 30400 | 3133 | 3 | N | N |   | CLEAN |   |
| WF26-100955 | 2026-01-07 | C20527 | Portsmouth, VA (VIG) | Atlanta, GA | R | Pork, fresh | 1675 | 88800 | 763 | 11 | N | N |   | CLEAN |   |
| WF26-100956 | 2026-01-07 | C22368 | Norfolk, VA (NIT) | Chesapeake, VA | DRAY | Consumer electronics | 350 | 122100 | 2018 | 3 | N | N |   | CLEAN |   |
| WF26-100957 | 2026-01-07 | C28161 | Portsmouth, VA (PMT) | Atlanta, GA | V | Auto parts | 1500 | 88100 | 257 | 1 | N | N |   | CLEAN |   |

… (1,850 more rows and more columns in the original file)

**Sheet: Field notes**

| Field | What it is |
|---|---|
| LOADS TAB |   |
| load\_no | Our load number. Same number on both vendor files. |
| tender\_date | Day we tendered to the carrier. This is the "as of" day for both vendors. |
| carrier\_ref | Masked. Vendors got the real MC/DOT and contact details, this file does not have them. |
| equip | V = van, R = reefer, FB = flatbed, DRAY = container drayage |
| linehaul\_usd | Rate to carrier on the rate con |
| auth\_age\_days | Days since operating authority was granted, at tender |
| power\_units | Trucks on the carrier's registration at tender |
| first\_load | Y = first load this carrier ran for us |
| cklist\_hold | Y = our current onboarding/tender checklist put it on hold for a person to look at |
| hold\_reason | NEW AUTH = authority under 180 days and first load for us; INS = insurance; CALLBACK = phone callback; REMIT = remit-to vs W-9; COMPLAINT = prior complaint |
| outcome | FRAUD = confirmed by Carrier Risk; CLEAN = delivered and paid, nothing since; OPEN = still being worked as of 8/31 |
| net\_loss\_usd | What it cost us after insurance, salvage and recoveries. 0 = stopped or no loss. |
| pull\_group | CASE = every FRAUD and OPEN in the half. SAMPLE = random 1 in 12 of everything else. |
| DOCKMARK FILE |   |
| attempt | 1 = first call. 2 = we re-sent after a timeout. |
| status | OK, TIMEOUT, or UNSCORABLE (no score returned) |
| risk\_score | 0-100, higher is worse. Dockmark suggests holding at 75 and up. |
| reason\_1..3 | D-VOIP internet phone; D-EMAILDOM new or lookalike email domain; D-CONTACTCHG registration contact changed in last 30 days; D-GEO login/phone location doesn't fit; D-COI insurance cert mismatch; D-REMIT bank/remit change; D-NEWAUTH new authority |
| PELLAM FILE |   |
| Score | 0-1000, higher is worse. Pellam suggests holding at 650 and up. Includes NetworkPts. |
| Result | SCORED or THIN FILE (not enough history, no score) |
| NetworkPts / NetworkReportDate | Points added because another Pellam customer reported the carrier, and the date of that report. See Douglas Yazzie's email. |
| Reasons | P-NETWORK customer report; P-REBROKER rebrokering pattern; P-INSPECT inspections don't fit miles; P-FLEET loads vs trucks; P-CONTACT contact mismatch; P-INS insurance; P-LANE unusual lane; P-COMPLAINT public complaints |

## backtest\_plan\_v2.docx

[Open the file](inputs/backtest_plan_v2.docx) · Word document, 38 KB

Willoughby Freight Partners, Carrier Risk  
Version 2, September 1, 2026. Malia Medina  
Pass marks agreed with Sara Nguyen, Latoya Goldberg, Terry Brown and Lawrence Davis on July 14 and not changed since. This version adds the final outcome counts and the note on Pellam customer reports.

#### 1. What we are testing

Two products that score a carrier when we tender a load: Dockmark Verify and Pellam CarrierScore. Whichever we buy, if we buy one, runs on top of the checklist the carrier desk uses today. It does not replace it. A load at or above the cut-off goes on hold until somebody on the desk clears it.

Both vendors scored the same first-half 2026 loads, as of the day we tendered. They did not see outcomes.

#### 2. The load file

| **First half 2026 (Jan 1 to Jun 30)** | **Tenders** | **In the test file**   |
|---------------------------------------|-------------|------------------------|
| Confirmed fraud                       | 64          | 64 (all)               |
| Open, still being worked              | 9           | 9 (all)                |
| Everything else                       | 22,032      | 1,836 (random 1 in 12) |
| Total                                 | 22,105      | 1,909                  |

The half had 127 business days. Use twice the first half for a year, so 44,210 tenders.

#### 3. How we count

- One tender is one case. If a call was re-sent, use the last response.

- Each clean load in the file stands for 12. Fraud and open loads stand for 1.

- Open loads stay out of catch rates, false alarm rates and hold counts. List them separately so we can come back to them.

- No score means not flagged. Report how often it happens.

- A "new hold" is a load the tool flags that the checklist did not already hold. A "new catch" is a new hold that turned out to be fraud.

- Only what was knowable on the tender date counts. Pellam could not roll back its customer reports, so where the report is dated after the tender date, take those points off the score.

- Test each vendor's suggested cut-off and the ones around it. We can set our own with either product.

- Show false alarms separately for authority under 365 days against older, and for 1 to 5 trucks against 6 or more. No pass mark on this, but Latoya wants to see it.

#### 4. What a tool has to do

| **\#** | **Pass mark**                                                                                                |
|--------|--------------------------------------------------------------------------------------------------------------|
| 1      | Meets every Must on the requirements list (Must items that need a paid add-on are fine, price the add-on in) |
| 2      | New catches are at least half of the 42 frauds the checklist did not hold                                    |
| 3      | No more than 12 new holds per business day on average. That is what the desk can clear without another hire  |
| 4      | Returns a score on at least 95% of tenders, and 95% of responses come back within 5 seconds                  |
| 5      | Pays for itself in year one on the assumptions below                                                         |

Marks 2, 3 and 5 have to be met at the same cut-off.

#### 5. Dollar assumptions

| **Item**                                     | **Use**              | **Where it comes from**                        |
|----------------------------------------------|----------------------|------------------------------------------------|
| Share of flagged fraud we actually stop      | 90%                  | Checklist held 22 in the half, 20 were stopped |
| Desk time per new hold                       | 15 minutes           | Kelly Rahman's desk, May time study            |
| Desk cost                                    | \$38 an hour, loaded | Finance                                        |
| Good carriers who walk when held             | 8%                   | Checklist holds, first half                    |
| Extra cost to re-cover a load when one walks | \$185                | Average, first half                            |

Loss avoided is net_loss_usd on new catches, times 90%, times two for a year. Net loss is already after insurance and recoveries.

#### 6. Timing

Files went to the vendors July 24. Results were back by August 7. Outcomes were refreshed August 31. Decision meeting September 24.

## dockmark\_quote\_Q-20418.pdf

[Open the file](inputs/dockmark_quote_Q-20418.pdf) · PDF, 3 KB

```
Dockmark, Inc.
1180 Millrace Street, Suite 400, Durham, NC  |  919-555-0142
Quote for
Willoughby Freight Partners
Attn: Sara Nguyen, Director of Carrier Risk
Norfolk, VA
Quote no. Q-20418
Date September 4, 2026
Good through October 30, 2026
Contact Ruth Phillips, ruth.phillips@dockmark.com
Item
Detail
Price
Dockmark Verify platform
Per year. Includes the first 15,000 checks each
contract year
$21,600.00 / year
Checks 15,001 to 40,000
Per check
$0.85
Checks over 40,000
Per check
$0.70
Single sign-on add-on
SAML 2.0, per year
$2,400.00 / year
BrokerDeck connector
Setup and go-live support, one time
$8,500.00
One check is one scored tender. Calls that time out or return UNSCORABLE are not billed. Checks over 15,000 are
billed monthly as used.
Terms
• Term: 12 months from go-live. Renews for 12 months unless either side gives 60 days' written notice.
• All recurring and per-check prices rise 4% at each renewal.
• Platform and setup fees are invoiced at signing, net 30.
• Prices do not include tax.
```

## dockmark\_results.csv

[Open the file](inputs/dockmark_results.csv) · CSV table, 153 KB

| request\_id | load\_no | as\_of\_date | attempt | called\_at\_utc | status | response\_ms | risk\_score | suggested\_action | reason\_1 | reason\_2 | reason\_3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DM-7714023 | WF26-100418 | 2026-01-02 | 1 | 2026-08-03T13:00:11Z | OK | 1935 | 4 | CLEAR |   |   |   |
| DM-7714025 | WF26-100423 | 2026-01-02 | 1 | 2026-08-03T13:00:17Z | OK | 1191 | 69 | CAUTION | D-GEO | D-EMAILDOM |   |
| DM-7714028 | WF26-100425 | 2026-01-02 | 1 | 2026-08-03T13:00:22Z | OK | 1810 | 13 | CLEAR |   |   |   |
| DM-7714032 | WF26-100426 | 2026-01-02 | 1 | 2026-08-03T13:00:27Z | OK | 1237 | 31 | CLEAR |   |   |   |
| DM-7714036 | WF26-100427 | 2026-01-02 | 1 | 2026-08-03T13:00:33Z | OK | 957 | 11 | CLEAR |   |   |   |
| DM-7714037 | WF26-100428 | 2026-01-02 | 1 | 2026-08-03T13:00:40Z | OK | 3079 | 18 | CLEAR |   |   |   |
| DM-7714039 | WF26-100429 | 2026-01-02 | 1 | 2026-08-03T13:00:44Z | OK | 1119 | 14 | CLEAR |   |   |   |
| DM-7714041 | WF26-100430 | 2026-01-02 | 1 | 2026-08-03T13:00:49Z | OK | 887 | 41 | CLEAR | D-EMAILDOM |   |   |
| DM-7714043 | WF26-100431 | 2026-01-02 | 1 | 2026-08-03T13:00:56Z | OK | 1936 | 10 | CLEAR |   |   |   |
| DM-7714045 | WF26-100432 | 2026-01-02 | 1 | 2026-08-03T13:01:02Z | OK | 1381 | 30 | CLEAR |   |   |   |
| DM-7714048 | WF26-100433 | 2026-01-02 | 1 | 2026-08-03T13:01:08Z | OK | 4006 | 5 | CLEAR |   |   |   |
| DM-7714052 | WF26-100596 | 2026-01-05 | 1 | 2026-08-03T13:01:12Z | OK | 1396 | 62 | CAUTION | D-COI | D-EMAILDOM |   |
| DM-7714056 | WF26-100597 | 2026-01-05 | 1 | 2026-08-03T13:01:18Z | OK | 1508 | 79 | HOLD | D-NEWAUTH | D-EMAILDOM |   |
| DM-7714058 | WF26-100598 | 2026-01-05 | 1 | 2026-08-03T13:01:24Z | OK | 2291 | 33 | CLEAR |   |   |   |
| DM-7714060 | WF26-100600 | 2026-01-05 | 1 | 2026-08-03T13:01:27Z | OK | 2668 | 7 | CLEAR |   |   |   |
| DM-7714062 | WF26-100601 | 2026-01-05 | 1 | 2026-08-03T13:01:30Z | OK | 1097 | 15 | CLEAR |   |   |   |
| DM-7714066 | WF26-100602 | 2026-01-05 | 1 | 2026-08-03T13:01:35Z | OK | 3394 | 34 | CLEAR |   |   |   |
| DM-7714068 | WF26-100603 | 2026-01-05 | 1 | 2026-08-03T13:01:40Z | OK | 1049 | 13 | CLEAR |   |   |   |
| DM-7714070 | WF26-100604 | 2026-01-05 | 1 | 2026-08-03T13:01:44Z | OK | 1545 | 9 | CLEAR |   |   |   |
| DM-7714071 | WF26-100605 | 2026-01-05 | 1 | 2026-08-03T13:01:47Z | OK | 1077 | 4 | CLEAR |   |   |   |
| DM-7714074 | WF26-100606 | 2026-01-05 | 1 | 2026-08-03T13:01:54Z | OK | 1780 | 40 | CLEAR | D-NEWAUTH |   |   |
| DM-7714076 | WF26-100607 | 2026-01-05 | 1 | 2026-08-03T13:01:59Z | OK | 2556 | 2 | CLEAR |   |   |   |
| DM-7714078 | WF26-100608 | 2026-01-05 | 1 | 2026-08-03T13:02:04Z | OK | 1189 | 31 | CLEAR |   |   |   |
| DM-7714082 | WF26-100609 | 2026-01-05 | 1 | 2026-08-03T13:02:11Z | OK | 2817 | 12 | CLEAR |   |   |   |
| DM-7714086 | WF26-100610 | 2026-01-05 | 1 | 2026-08-03T13:02:14Z | OK | 1862 | 27 | CLEAR |   |   |   |
| DM-7714088 | WF26-100611 | 2026-01-05 | 1 | 2026-08-03T13:02:17Z | OK | 947 | 37 | CLEAR |   |   |   |
| DM-7714091 | WF26-100612 | 2026-01-05 | 1 | 2026-08-03T13:02:24Z | OK | 2448 | 13 | CLEAR |   |   |   |
| DM-7714095 | WF26-100613 | 2026-01-05 | 1 | 2026-08-03T13:02:30Z | OK | 1435 | 12 | CLEAR |   |   |   |
| DM-7714099 | WF26-100614 | 2026-01-05 | 1 | 2026-08-03T13:02:33Z | OK | 2029 | 23 | CLEAR |   |   |   |
| DM-7714103 | WF26-100615 | 2026-01-05 | 1 | 2026-08-03T13:02:39Z | OK | 1415 | 17 | CLEAR |   |   |   |
| DM-7714104 | WF26-100776 | 2026-01-06 | 1 | 2026-08-03T13:02:45Z | OK | 1016 | 22 | CLEAR |   |   |   |
| DM-7714105 | WF26-100777 | 2026-01-06 | 1 | 2026-08-03T13:02:51Z | OK | 720 | 38 | CLEAR |   |   |   |
| DM-7714108 | WF26-100778 | 2026-01-06 | 1 | 2026-08-03T13:02:56Z | OK | 1576 | 72 | CAUTION | D-CONTACTCHG | D-VOIP |   |
| DM-7714110 | WF26-100779 | 2026-01-06 | 1 | 2026-08-03T13:02:59Z | OK | 1350 | 16 | CLEAR |   |   |   |
| DM-7714114 | WF26-100780 | 2026-01-06 | 1 | 2026-08-03T13:03:04Z | OK | 987 | 22 | CLEAR |   |   |   |
| DM-7714118 | WF26-100781 | 2026-01-06 | 1 | 2026-08-03T13:03:11Z | OK | 2328 | 13 | CLEAR |   |   |   |
| DM-7714119 | WF26-100782 | 2026-01-06 | 1 | 2026-08-03T13:03:17Z | OK | 3430 | 5 | CLEAR |   |   |   |
| DM-7714121 | WF26-100783 | 2026-01-06 | 1 | 2026-08-03T13:03:22Z | OK | 3575 | 19 | CLEAR |   |   |   |
| DM-7714125 | WF26-100784 | 2026-01-06 | 1 | 2026-08-03T13:03:27Z | OK | 3341 | 38 | CLEAR |   |   |   |
| DM-7714127 | WF26-100785 | 2026-01-06 | 1 | 2026-08-03T13:03:33Z | OK | 4629 | 22 | CLEAR |   |   |   |
| DM-7714130 | WF26-100786 | 2026-01-06 | 1 | 2026-08-03T13:03:38Z | OK | 1360 | 79 | HOLD | D-REMIT | D-GEO |   |
| DM-7714131 | WF26-100787 | 2026-01-06 | 1 | 2026-08-03T13:03:43Z | OK | 1573 | 21 | CLEAR |   |   |   |
| DM-7714133 | WF26-100788 | 2026-01-06 | 1 | 2026-08-03T13:03:48Z | OK | 4349 | 34 | CLEAR |   |   |   |
| DM-7714136 | WF26-100789 | 2026-01-06 | 1 | 2026-08-03T13:03:52Z | OK | 3255 | 40 | CLEAR | D-NEWAUTH |   |   |
| DM-7714137 | WF26-100941 | 2026-01-07 | 1 | 2026-08-03T13:03:58Z | OK | 3295 | 27 | CLEAR |   |   |   |
| DM-7714140 | WF26-100943 | 2026-01-07 | 1 | 2026-08-03T13:04:04Z | OK | 1930 | 30 | CLEAR |   |   |   |
| DM-7714144 | WF26-100944 | 2026-01-07 | 1 | 2026-08-03T13:04:11Z | OK | 1811 | 69 | CAUTION | D-NEWAUTH | D-REMIT |   |
| DM-7714146 | WF26-100945 | 2026-01-07 | 1 | 2026-08-03T13:04:14Z | OK | 2454 | 22 | CLEAR |   |   |   |
| DM-7714148 | WF26-100946 | 2026-01-07 | 1 | 2026-08-03T13:04:20Z | OK | 1269 | 18 | CLEAR |   |   |   |
| DM-7714151 | WF26-100947 | 2026-01-07 | 1 | 2026-08-03T13:04:26Z | OK | 1489 | 73 | CAUTION | D-VOIP | D-EMAILDOM |   |
| DM-7714152 | WF26-100948 | 2026-01-07 | 1 | 2026-08-03T13:04:32Z | OK | 1010 | 31 | CLEAR |   |   |   |
| DM-7714155 | WF26-100950 | 2026-01-07 | 1 | 2026-08-03T13:04:37Z | OK | 1148 | 10 | CLEAR |   |   |   |
| DM-7714158 | WF26-100951 | 2026-01-07 | 1 | 2026-08-03T13:04:40Z | OK | 2254 | 13 | CLEAR |   |   |   |
| DM-7714162 | WF26-100952 | 2026-01-07 | 1 | 2026-08-03T13:04:45Z | OK | 2376 | 12 | CLEAR |   |   |   |
| DM-7714164 | WF26-100953 | 2026-01-07 | 1 | 2026-08-03T13:04:51Z | OK | 2555 | 51 | CAUTION | D-REMIT |   |   |
| DM-7714167 | WF26-100954 | 2026-01-07 | 1 | 2026-08-03T13:04:54Z | OK | 930 | 28 | CLEAR |   |   |   |
| DM-7714168 | WF26-100955 | 2026-01-07 | 1 | 2026-08-03T13:04:59Z | OK | 2269 | 13 | CLEAR |   |   |   |
| DM-7714171 | WF26-100956 | 2026-01-07 | 1 | 2026-08-03T13:05:06Z | OK | 5369 | 20 | CLEAR |   |   |   |
| DM-7714175 | WF26-100957 | 2026-01-07 | 1 | 2026-08-03T13:05:10Z | OK | 1633 | 6 | CLEAR |   |   |   |

… (1,876 more rows in the original file)

## pellam\_quote\_PC-2026-0873.pdf

[Open the file](inputs/pellam_quote_PC-2026-0873.pdf) · PDF, 3 KB

```
Pellam Carrier Data
75 Foundry Row, Cincinnati, OH  |  513-555-0177
Quote for
Willoughby Freight Partners
Attn: Sara Nguyen, Director of Carrier Risk
Norfolk, VA
Quote no. PC-2026-0873
Date September 2, 2026
Good through October 31, 2026
Contact Douglas Yazzie, dyazzie@pellamdata.com
Item
Detail
Price
CarrierScore, Tier 3
Up to 50,000 loads a year. Unlimited users. Single
sign-on included
$38,400.00 / year
CarrierScore, Tier 4
50,001 to 100,000 loads a year (for reference)
$61,000.00 / year
Private Data option
Customer load data is kept out of the Pellam
network. 12% of the annual tier price
$4,608.00 / year
Implementation
BrokerDeck setup and training, one time
$3,000.00
Private Data is optional and is priced on Tier 3 above.
Terms
• Term: 36 months. No early termination except for uncured breach.
• Annual prices rise 3% at each anniversary.
• Annual fee invoiced in advance, net 30. Implementation invoiced at kickoff.
• If loads pass the tier limit, the account moves to the next tier at the following anniversary.
• Prices do not include tax.
```

## pellam\_results.csv

[Open the file](inputs/pellam_results.csv) · CSV table, 102 KB

| LoadRef | AsOf | Result | Score | Band | NetworkPts | NetworkReportDate | Reasons | ResponseMs |
|---|---|---|---|---|---|---|---|---|
| WF26-100433 | 01/02/2026 | SCORED | 266 | LOW | 0 |   |   | 478 |
| WF26-100428 | 01/02/2026 | SCORED | 389 | LOW | 0 |   | P-INSPECT | 723 |
| WF26-100425 | 01/02/2026 | SCORED | 308 | LOW | 110 | 11/22/2025 | P-NETWORK | 411 |
| WF26-100427 | 01/02/2026 | SCORED | 642 | ELEVATED | 0 |   | P-FLEET; P-INS | 639 |
| WF26-100431 | 01/02/2026 | SCORED | 169 | LOW | 0 |   |   | 922 |
| WF26-100430 | 01/02/2026 | SCORED | 352 | LOW | 0 |   | P-LANE | 716 |
| WF26-100426 | 01/02/2026 | SCORED | 425 | LOW | 0 |   | P-COMPLAINT | 658 |
| WF26-100429 | 01/02/2026 | SCORED | 416 | LOW | 0 |   | P-INS | 508 |
| WF26-100423 | 01/02/2026 | THIN FILE |   |   |   |   |   | 356 |
| WF26-100418 | 01/02/2026 | THIN FILE |   |   |   |   |   | 375 |
| WF26-100432 | 01/02/2026 | SCORED | 46 | LOW | 0 |   |   | 360 |
| WF26-100596 | 01/05/2026 | SCORED | 880 | HIGH | 0 |   | P-FLEET; P-INS; P-CONTACT | 474 |
| WF26-100612 | 01/05/2026 | SCORED | 560 | ELEVATED | 160 | 06/09/2026 | P-NETWORK; P-FLEET; P-INS | 841 |
| WF26-100615 | 01/05/2026 | SCORED | 284 | LOW | 0 |   |   | 808 |
| WF26-100598 | 01/05/2026 | SCORED | 391 | LOW | 0 |   | P-REBROKER | 457 |
| WF26-100601 | 01/05/2026 | SCORED | 329 | LOW | 0 |   | P-CONTACT | 1071 |
| WF26-100605 | 01/05/2026 | SCORED | 546 | ELEVATED | 0 |   | P-FLEET; P-INS | 404 |
| WF26-100606 | 01/05/2026 | SCORED | 403 | LOW | 0 |   | P-FLEET | 395 |
| WF26-100607 | 01/05/2026 | SCORED | 270 | LOW | 0 |   |   | 301 |
| WF26-100603 | 01/05/2026 | SCORED | 308 | LOW | 0 |   | P-CONTACT | 371 |
| WF26-100611 | 01/05/2026 | SCORED | 208 | LOW | 0 |   |   | 546 |
| WF26-100604 | 01/05/2026 | SCORED | 86 | LOW | 0 |   |   | 406 |
| WF26-100600 | 01/05/2026 | SCORED | 78 | LOW | 0 |   |   | 436 |
| WF26-100610 | 01/05/2026 | SCORED | 769 | HIGH | 200 | 03/19/2026 | P-NETWORK; P-REBROKER; P-CONTACT; P-FLEET | 265 |
| WF26-100608 | 01/05/2026 | SCORED | 182 | LOW | 0 |   |   | 920 |
| WF26-100602 | 01/05/2026 | SCORED | 46 | LOW | 0 |   |   | 494 |
| WF26-100614 | 01/05/2026 | THIN FILE |   |   |   |   |   | 528 |
| WF26-100597 | 01/05/2026 | SCORED | 575 | ELEVATED | 0 |   | P-FLEET; P-LANE | 871 |
| WF26-100609 | 01/05/2026 | SCORED | 66 | LOW | 0 |   |   | 341 |
| WF26-100613 | 01/05/2026 | SCORED | 378 | LOW | 0 |   | P-FLEET | 731 |
| WF26-100777 | 01/06/2026 | SCORED | 328 | LOW | 0 |   | P-INSPECT | 345 |
| WF26-100787 | 01/06/2026 | SCORED | 182 | LOW | 0 |   |   | 790 |
| WF26-100780 | 01/06/2026 | SCORED | 459 | ELEVATED | 0 |   | P-REBROKER | 827 |
| WF26-100786 | 01/06/2026 | SCORED | 227 | LOW | 0 |   |   | 534 |
| WF26-100779 | 01/06/2026 | SCORED | 196 | LOW | 0 |   |   | 365 |
| WF26-100781 | 01/06/2026 | SCORED | 267 | LOW | 0 |   |   | 1034 |
| WF26-100784 | 01/06/2026 | SCORED | 891 | HIGH | 0 |   | P-COMPLAINT; P-REBROKER; P-INSPECT | 638 |
| WF26-100788 | 01/06/2026 | SCORED | 578 | ELEVATED | 0 |   | P-INS; P-LANE | 469 |
| WF26-100776 | 01/06/2026 | SCORED | 337 | LOW | 0 |   | P-INSPECT | 533 |
| WF26-100782 | 01/06/2026 | SCORED | 242 | LOW | 0 |   |   | 730 |
| WF26-100785 | 01/06/2026 | THIN FILE |   |   |   |   |   | 456 |
| WF26-100778 | 01/06/2026 | SCORED | 87 | LOW | 0 |   |   | 396 |
| WF26-100789 | 01/06/2026 | THIN FILE |   |   |   |   |   | 318 |
| WF26-100783 | 01/06/2026 | SCORED | 268 | LOW | 130 | 10/28/2025 | P-NETWORK | 1141 |
| WF26-100957 | 01/07/2026 | THIN FILE |   |   |   |   |   | 323 |
| WF26-100947 | 01/07/2026 | SCORED | 644 | ELEVATED | 0 |   | P-COMPLAINT; P-INSPECT | 814 |
| WF26-100952 | 01/07/2026 | SCORED | 225 | LOW | 0 |   |   | 520 |
| WF26-100963 | 01/07/2026 | SCORED | 248 | LOW | 0 |   |   | 997 |
| WF26-100956 | 01/07/2026 | SCORED | 291 | LOW | 0 |   |   | 678 |
| WF26-100965 | 01/07/2026 | SCORED | 715 | HIGH | 205 | 02/22/2026 | P-NETWORK; P-CONTACT; P-INSPECT | 874 |
| WF26-100964 | 01/07/2026 | SCORED | 115 | LOW | 0 |   |   | 621 |
| WF26-100945 | 01/07/2026 | SCORED | 382 | LOW | 0 |   | P-CONTACT | 470 |
| WF26-100954 | 01/07/2026 | SCORED | 604 | ELEVATED | 200 | 03/19/2026 | P-NETWORK; P-REBROKER; P-INS | 692 |
| WF26-100962 | 01/07/2026 | SCORED | 735 | HIGH | 0 |   | P-REBROKER; P-LANE; P-INS | 778 |
| WF26-100941 | 01/07/2026 | SCORED | 301 | LOW | 0 |   | P-INSPECT | 416 |
| WF26-100958 | 01/07/2026 | SCORED | 268 | LOW | 0 |   |   | 1096 |
| WF26-100943 | 01/07/2026 | SCORED | 799 | HIGH | 0 |   | P-CONTACT; P-INSPECT; P-FLEET | 594 |
| WF26-100948 | 01/07/2026 | SCORED | 148 | LOW | 0 |   |   | 568 |
| WF26-100944 | 01/07/2026 | THIN FILE |   |   |   |   |   | 714 |

… (1,850 more rows in the original file)

## requirements\_and\_vendor\_answers.xlsx

[Open the file](inputs/requirements_and_vendor_answers.xlsx) · Excel workbook, 8 KB

**Sheet: Requirements**

| Willoughby Freight Partners: carrier identity tool requirements and vendor answers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Answers as received: Dockmark July 29, 2026 (Ruth Phillips). Pellam July 31, 2026 (Douglas Yazzie). |   |   |   |   |   |   |
| ID | Area | Requirement | Priority | Asked for by | Dockmark Verify | Pellam CarrierScore |
| R01 | Connection | Called from BrokerDeck at tender through an API, no re-keying | Must | Terry Brown | Yes. REST API and a packaged BrokerDeck connector (one-time fee, see quote). | Yes. REST API. We have 11 customers live on BrokerDeck. Implementation fee covers setup. |
| R02 | Connection | Holds and reasons write back to the load in BrokerDeck | Must | Terry Brown | Yes, through the connector. | Yes. |
| R03 | Connection | Defined behavior if the call times out or is down | Must | Terry Brown | Returns TIMEOUT at 10 seconds. Customer sets whether the load passes or holds. 99.9% monthly uptime commitment. | Last known score is returned with a STALE marker. 99.5% monthly uptime commitment. |
| R04 | Connection | Single sign-on (SAML) for desk users | Must | Terry Brown | Yes, as an add-on. Listed on the quote. | Yes, included. |
| R05 | Connection | Test environment we can use before go-live | Should | Terry Brown | Yes, included. | Yes, for 60 days from contract start. |
| R06 | Scoring | We can set and change the hold cut-off ourselves | Must | Sara Nguyen | Yes. Admin screen, takes effect right away, change is logged. | Yes. Admin screen, takes effect overnight. |
| R07 | Scoring | Different cut-offs by lane, commodity or cargo value | Should | Sara Nguyen | Yes, up to 10 rule sets. | One cut-off per account. Commodity rules are planned for 2027. |
| R08 | Scoring | Every flag comes with reasons a desk rep can act on | Must | Kelly Rahman | Yes. Up to three reason codes plus the detail behind each one. | Yes. Reason codes with a link to the carrier page. |
| R09 | Scoring | Checks identity of the person we are dealing with (phone, email, login, location) | Must | Sara Nguyen | Yes. This is the core of the product. | Yes. Phone and email are matched to registration and to our network. No device or location check. |
| R10 | Scoring | Spots rebrokering patterns across loads | Should | Sara Nguyen | Not today. On the roadmap for Q2 2027. | Yes. Uses load, inspection and fleet data from the network. |
| R11 | Scoring | Checks remit-to and bank changes after tender | Should | Sara Nguyen | Yes, when BrokerDeck sends a remit change. Counts as a check. | Contact changes only. Bank details are not checked. |
| R12 | Scoring | Explains how the score is built and tells us before it changes | Should | Sara Nguyen | Factor list supplied. 30 days' notice of model changes. | Factor list supplied. Release notes are posted after changes. |
| R13 | Carriers | A carrier who disputes a result gets a review by the vendor within 2 business days | Must | Latoya Goldberg | Yes. Disputes go to a staffed queue, 1 business day target, 2 business day commitment. | Disputes go to our network integrity team. Standard turnaround is 7 business days. We do not offer an expedited queue at this time. |
| R14 | Carriers | No fee to the carrier | Must | Latoya Goldberg | Yes, no fee. | Yes, no fee. |
| R15 | Carriers | Works for carriers without a smartphone app | Should | Latoya Goldberg | Text message link, or a call with our support line. No app. | Nothing is asked of the carrier. |
| R16 | Data | Our load and rate data is not shared with other customers | Must | Lawrence Davis | Yes. Customer data is not pooled. | Available with the Private Data option. On the standard plan, load data is contributed to the network. |
| R17 | Data | SOC 2 Type II report with a period ending in the last 12 months | Must | Terry Brown | Yes. Period April 1, 2025 to March 31, 2026, no exceptions noted. | Yes. Period July 1, 2025 to June 30, 2026, one exception (late access review, corrected). |
| R18 | Data | Data stored in the United States | Must | Terry Brown | Yes. | Yes. |
| R19 | Data | Full history of scores, holds and overrides kept 24 months and exportable | Must | Sara Nguyen | Yes. 36 months, CSV export. | Yes. 24 months, CSV export. |
| R20 | Data | Our data returned and deleted when we leave | Should | Terry Brown | Yes, within 30 days. | Yes, within 90 days. With the Private Data option nothing is left in the network. |
| R21 | Commercial | Term of 12 months or less to start | Should | Lawrence Davis | 12 months. | 36 months. |
| R22 | Commercial | Named support contact during our desk hours (6 am to 7 pm Eastern) | Should | Kelly Rahman | Named contact 8 am to 6 pm Eastern, phone line outside that. | Named contact 7 am to 7 pm Central. Email outside that. |
