# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Web Report Oct 2026.xlsx

[Open the file](inputs/Web%20Report%20Oct%202026.xlsx) · Excel workbook, 6 KB

**Sheet: Oct 2026**

| Walnut Creek Mold Supply - Monthly Web Report |   |   |   |   |
|---|---|---|---|---|
| October 2026    Prepared 11/03/2026 by R. Dominguez |   |   |   |   |
|   | Aug\* | Sep | Oct | Change |
| Hits | 1391204 | 1521064 | 1638851 | 0.0774 |
| Page views | 26140 | 28973 | 32004 | 0.1046 |
| Visits | 8012 | 8911 | 9711 | 0.0898 |
| Pages per visit | 3.2626 | 3.2514 | 3.2956 | 0.0136 |
| GB transferred | 48.6 | 47.4 | 51.5 | 0.0865 |
| \* New site went live Aug 10. First nine days of August are from the old host's stats. |   |   |   |   |
| Top pages, October |   |   |   |   |
| /search |   |   | 5250 |   |
| / |   |   | 4069 |   |
| /ejector-pins |   |   | 1952 |   |
| /core-pins |   |   | 1344 |   |
| /request-a-quote |   |   | 1210 |   |
| /leader-pins-bushings |   |   | 928 |   |
| /ejector-pins/straight-h13 |   |   | 832 |   |
| /mold-bases |   |   | 672 |   |
| /contact |   |   | 576 |   |
| /ejector-sleeves |   |   | 512 |   |
| Notes: Visits up again. Ejector pins still the top category. |   |   |   |   |

## Website 2027 notes 2026-11-19.docx

[Open the file](inputs/Website%202027%20notes%202026-11-19.docx) · Word document, 38 KB

#### Website 2027: what we want to know

Thursday, November 19, 2026, 2:00 to 3:10 pm, upstairs conference room  
Denise Armstrong, Malia Bryant, Gerald Kim, Helen Estrada. Andre Ivanova out. Notes: Rachel Dominguez

##### Why

Lisa looks at the web report for thirty seconds and asks "so is it working?" Hits and page views can't answer that. The site is there so a shop can find a part, get a quote and place an order without calling us. Starting in January the monthly report should answer these questions, on one page:

1.  Is the site up when customers need it?

2.  Is it quick enough, especially on a phone out on the shop floor?

3.  Are we throwing errors at people?

4.  Can people find the part they searched for?

5.  Do people who start a quote request finish it?

6.  Do people who start checkout finish it?

7.  Are we getting more good quote requests from the web?

##### What was said

- Up or down. Malia: if the quote form is dead, the site is down, she doesn't care that the home page loads. Agreed: the site counts as down when any of the four monitored pages is down. Four pages down at once is one outage, not four.

- Hours. Most orders and quotes come in Monday to Friday, 7 am to 8 pm Eastern, which covers the West Coast accounts. Denise wants that looked at by itself as well as around the clock.

- Maintenance. The host patches on Sundays, 2 to 5 am Eastern. That window is announced on the site and doesn't count against us. If they run past 5, the extra does.

- Host contract is 99.9% a month. Gerald says we haven't been there since launch and some of that is our own code, not the host.

- Speed. Gerald: use Google's "good" lines for Core Web Vitals, no need to invent our own. Product pages on phones are the worst and matter the most.

- Search. Helen: too many searches come back with nothing, mostly old catalog numbers and competitor part numbers. She thinks she can get it to 10% or under by the end of June and keep it there.

- Quote form. Malia wants 60% of desktop starts and 40% of phone starts finished by the fourth quarter of 2027.

- Quotes. Lisa has asked for 140 good web quote requests a month by the fourth quarter. Good means a real shop asking for a real part: no spam, no duplicates, none of our tests.

- Checkout and errors. Nobody had a number. Andre to propose.

##### Work already on the 2027 calendar

| When            | What                                                                                             | Who           |
|-----------------|--------------------------------------------------------------------------------------------------|---------------|
| January         | Move the stock sync from the ERP out of business hours (it has been knocking over search)        | Gerald        |
| February        | Resize and convert product photos, sitewide                                                      | Gerald        |
| January to June | Old catalog numbers and competitor cross-references loaded into search, A to Z by product family | Helen         |
| April           | Shorter quote form, two steps instead of five, built for phones first                            | Andre, Malia  |
| May             | 3D CAD viewer on product pages loads only when clicked                                           | Gerald        |
| August          | Checkout: ship on customer's own UPS/FedEx account number, saved addresses                       | Andre, Gerald |

##### What we can pull on the first of every month

| Export                  | What it is (from Gerald)                                                                                                                                                                                                |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Uptime incidents        | Four monitors, checked every minute. One line per monitor per outage. Eastern time.                                                                                                                                     |
| RUM beacons             | Real visitors' page loads, 1 in 10 sampled. Bots and our office are filtered out. inp_ms is blank when the visitor never clicked or tapped. Phones are "mobile".                                                        |
| CDN status              | Every request by day, by response code. Includes bots.                                                                                                                                                                  |
| GA4 events              | By day and device. Sessions = sessions in which the event happened. search_zero_results fires on top of view_search_results, not instead of it. rfq_start fires on the first field touched. Our office is filtered out. |
| ERP web RFQs and orders | Janice runs it. Tests are on account 99999. Spam and duplicates get voided by the reps.                                                                                                                                 |

GA4 runs about 10% under the ERP on quotes and orders because of ad blockers. That's normal. Agreed that when we say how many quotes or orders, we mean the ERP number.

##### Who looks after what

Gerald: hosting, server and page speed. Helen: catalog data and search. Malia: quotes. Andre: the site itself, checkout, and the monthly scorecard. Denise takes it to Lisa each month.

## cdn\_status\_daily\_Sep-Nov2026.csv

[Open the file](inputs/cdn_status_daily_Sep-Nov2026.csv) · CSV table, 4 KB

| date | requests | status\_2xx | status\_3xx | status\_404 | status\_4xx\_other | status\_5xx | gb\_served |
|---|---|---|---|---|---|---|---|
| 2026-09-01 | 69814 | 64605 | 4232 | 807 | 139 | 31 | 2.25 |
| 2026-09-02 | 69656 | 64338 | 4311 | 834 | 133 | 40 | 2.16 |
| 2026-09-03 | 62474 | 57741 | 3777 | 735 | 114 | 107 | 1.97 |
| 2026-09-04 | 57596 | 53224 | 3536 | 693 | 117 | 26 | 1.84 |
| 2026-09-05 | 17569 | 16212 | 1077 | 227 | 42 | 11 | 0.57 |
| 2026-09-06 | 17571 | 16263 | 1068 | 201 | 28 | 11 | 0.53 |
| 2026-09-07 | 19790 | 18292 | 1218 | 231 | 34 | 15 | 0.64 |
| 2026-09-08 | 68734 | 63592 | 4115 | 841 | 144 | 42 | 2.13 |
| 2026-09-09 | 62753 | 58135 | 3695 | 745 | 138 | 40 | 1.97 |
| 2026-09-10 | 63856 | 59021 | 3909 | 760 | 124 | 42 | 2.03 |
| 2026-09-11 | 57147 | 52756 | 3567 | 672 | 117 | 35 | 1.83 |
| 2026-09-12 | 17785 | 16466 | 1063 | 202 | 41 | 13 | 0.58 |
| 2026-09-13 | 15821 | 14496 | 962 | 197 | 39 | 127 | 0.53 |
| 2026-09-14 | 62249 | 57666 | 3699 | 724 | 126 | 34 | 1.8 |
| 2026-09-15 | 67948 | 62904 | 4070 | 794 | 145 | 35 | 2.02 |
| 2026-09-16 | 65938 | 60202 | 4103 | 794 | 136 | 703 | 2.03 |
| 2026-09-17 | 63441 | 58638 | 3852 | 779 | 147 | 25 | 2.03 |
| 2026-09-18 | 64449 | 59615 | 3942 | 737 | 127 | 28 | 1.94 |
| 2026-09-19 | 16618 | 15397 | 989 | 190 | 34 | 8 | 0.53 |
| 2026-09-20 | 18932 | 17506 | 1154 | 214 | 46 | 12 | 0.59 |
| 2026-09-21 | 70433 | 65157 | 4269 | 807 | 146 | 54 | 2.24 |
| 2026-09-22 | 66780 | 61744 | 4087 | 766 | 151 | 32 | 2.09 |
| 2026-09-23 | 68050 | 62964 | 4119 | 751 | 180 | 36 | 2.1 |
| 2026-09-24 | 62976 | 58260 | 3816 | 747 | 122 | 31 | 1.96 |
| 2026-09-25 | 55413 | 51250 | 3394 | 631 | 108 | 30 | 1.76 |
| 2026-09-26 | 18960 | 17508 | 1139 | 222 | 39 | 52 | 0.59 |
| 2026-09-27 | 20079 | 18584 | 1211 | 240 | 33 | 11 | 0.57 |
| 2026-09-28 | 65510 | 60537 | 3981 | 796 | 151 | 45 | 1.96 |
| 2026-09-29 | 66013 | 61112 | 3942 | 781 | 148 | 30 | 2.15 |
| 2026-09-30 | 66709 | 61650 | 4056 | 784 | 176 | 43 | 2.0 |
| 2026-10-01 | 62070 | 57533 | 3810 | 566 | 120 | 41 | 2.02 |
| 2026-10-02 | 59441 | 55039 | 3675 | 584 | 117 | 26 | 1.82 |
| 2026-10-03 | 17862 | 16527 | 1136 | 146 | 42 | 11 | 0.54 |
| 2026-10-04 | 16201 | 15084 | 933 | 148 | 27 | 9 | 0.5 |
| 2026-10-05 | 64579 | 59871 | 3931 | 598 | 141 | 38 | 2.04 |
| 2026-10-06 | 70233 | 64851 | 4305 | 640 | 165 | 272 | 2.33 |
| 2026-10-07 | 70134 | 65024 | 4233 | 692 | 157 | 28 | 2.19 |
| 2026-10-08 | 67353 | 62453 | 4136 | 588 | 131 | 45 | 2.18 |
| 2026-10-09 | 66372 | 61474 | 4044 | 674 | 148 | 32 | 2.12 |
| 2026-10-10 | 16485 | 15290 | 1010 | 149 | 28 | 8 | 0.51 |
| 2026-10-11 | 15544 | 14232 | 931 | 155 | 43 | 183 | 0.5 |
| 2026-10-12 | 73491 | 68159 | 4426 | 703 | 167 | 36 | 2.26 |
| 2026-10-13 | 82118 | 76105 | 5004 | 777 | 175 | 57 | 2.51 |
| 2026-10-14 | 65328 | 60476 | 4074 | 596 | 149 | 33 | 2.11 |
| 2026-10-15 | 74664 | 69263 | 4525 | 700 | 136 | 40 | 2.42 |
| 2026-10-16 | 60543 | 56104 | 3723 | 566 | 110 | 40 | 1.9 |
| 2026-10-17 | 17805 | 16478 | 1134 | 167 | 18 | 8 | 0.54 |
| 2026-10-18 | 17652 | 16339 | 1096 | 161 | 43 | 13 | 0.54 |
| 2026-10-19 | 65553 | 60619 | 3936 | 637 | 128 | 233 | 1.93 |
| 2026-10-20 | 70504 | 65347 | 4351 | 619 | 152 | 35 | 2.23 |
| 2026-10-21 | 71857 | 66611 | 4376 | 684 | 156 | 30 | 2.29 |
| 2026-10-22 | 67574 | 62349 | 4091 | 608 | 153 | 373 | 2.2 |
| 2026-10-23 | 51965 | 48149 | 3185 | 493 | 108 | 30 | 1.66 |
| 2026-10-24 | 17336 | 16053 | 1101 | 142 | 33 | 7 | 0.53 |
| 2026-10-25 | 15574 | 14426 | 979 | 120 | 39 | 10 | 0.48 |
| 2026-10-26 | 70051 | 64809 | 4389 | 665 | 141 | 47 | 2.26 |
| 2026-10-27 | 71567 | 66334 | 4408 | 647 | 146 | 32 | 2.15 |
| 2026-10-28 | 70771 | 65503 | 4430 | 644 | 142 | 52 | 2.12 |
| 2026-10-29 | 71867 | 66551 | 4477 | 651 | 150 | 38 | 2.27 |

… (32 more rows in the original file)

## erp\_web\_rfqs\_orders\_Sep-Nov2026.xlsx

[Open the file](inputs/erp_web_rfqs_orders_Sep-Nov2026.xlsx) · Excel workbook, 62 KB

**Sheet: Web RFQs**

| RFQ No | Received (ET) | Acct | Company | ST | Product family | Lines | Drawing attached | Rep | Status | Quoted on | Quoted \$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WQ-26871 | 2026-09-01 08:34 | 10453 | Meadville Cavity &amp; Core | PA | Springs | 8 | N | J. Drummond | Quoted | 2026-09-03 | 437.94 |
| WQ-26872 | 2026-09-01 08:46 | 99999 | WCM WEB TEST | PA | Ejector pins | 1 | N |   | TEST |   |   |
| WQ-26873 | 2026-09-01 09:12 | 10729 | Cascade Mold Service | WA | Core pins | 3 | Y | F. Smith | Won | 2026-09-01 | 126.68 |
| WQ-26874 | 2026-09-01 09:20 | 10680 | Upstate Tooling Partners | SC | Mold base plates | 2 | N | F. Smith | Won | 2026-09-02 | 459.3 |
| WQ-26875 | 2026-09-01 12:00 | 10435 | Titus Mold Repair | PA | Cooling fittings | 1 | N | J. Drummond | Won | 2026-09-03 | 690.48 |
| WQ-26876 | 2026-09-01 12:32 | 10527 | Tallmadge Mold Components | OH | Nozzles &amp; tips | 8 | Y | F. Smith | Lost | 2026-09-03 | 338.99 |
| WQ-26877 | 2026-09-01 13:15 | 10606 | Wabash Mold Service | IN | Ejector pins | 1 | Y | J. Drummond | Quoted | 2026-09-02 | 350.98 |
| WQ-26878 | 2026-09-01 13:58 | 10435 | Titus Mold Repair | PA | Core pins | 3 | N | M. Bryant | Won | 2026-09-04 | 1503.99 |
| WQ-26879 | 2026-09-01 15:52 | 10606 | Wabash Mold Service | IN | Mold base plates | 3 | Y | J. Drummond | Won | 2026-09-01 | 197.48 |
| WQ-26880 | 2026-09-01 17:13 | 10587 | Saginaw Tool Partners | MI | Springs | 2 | Y | F. Smith | Quoted | 2026-09-02 | 1151.98 |
| WQ-26881 | 2026-09-01 17:31 | 10432 | French Creek Tool Works | PA | Parting line locks | 3 | Y | J. Drummond | Quoted | 2026-09-03 | 633.19 |
| WQ-26882 | 2026-09-02 11:11 | 10517 | Chagrin Polymer Works | OH | Ejector sleeves | 1 | Y | M. Bryant | Quoted | 2026-09-03 | 904.31 |
| WQ-26883 | 2026-09-02 12:44 | 10705 | Trinity Mold Repair | TX | Slides &amp; lifters | 2 | Y | F. Smith | Won | 2026-09-08 | 443.08 |
| WQ-26884 | 2026-09-02 13:33 | 10520 | Wooster Diemakers | OH | Slides &amp; lifters | 1 | Y | M. Bryant | Quoted | 2026-09-03 | 372 |
| WQ-26885 | 2026-09-02 14:55 | 10435 | Titus Mold Repair | PA | Mold base plates | 2 | Y | F. Smith | Won | 2026-09-03 | 813.45 |
| WQ-26886 | 2026-09-03 09:02 | 10527 | Tallmadge Mold Components | OH | Mold base plates | 3 | N | F. Smith | Lost | 2026-09-08 | 386.56 |
| WQ-26887 | 2026-09-03 13:45 | 99999 | WCM WEB TEST | PA | Ejector pins | 1 | N |   | TEST |   |   |
| WQ-26888 | 2026-09-04 08:10 | 10527 | Tallmadge Mold Components | OH | Slides &amp; lifters | 5 | N | J. Drummond | Won | 2026-09-08 | 135.26 |
| WQ-26889 | 2026-09-04 08:18 | 10527 | Tallmadge Mold Components | OH | Slides &amp; lifters | 5 | N | J. Drummond | Void-dup |   |   |
| WQ-26890 | 2026-09-04 10:11 | 10762 | Susquehanna Plastics | PA | Date inserts | 1 | N | F. Smith | Quoted | 2026-09-04 | 661.75 |
| WQ-26891 | 2026-09-04 11:42 | 10556 | Batavia Precision Cavities | NY | Mold base plates | 3 | Y | J. Drummond | Quoted | 2026-09-08 | 541.5 |
| WQ-26892 | 2026-09-04 13:03 | 10484 | Twelve Mile Plastics | PA | Springs | 2 | N | M. Bryant | Quoted | 2026-09-08 | 375.21 |
| WQ-26893 | 2026-09-04 13:21 | 10624 | Kishwaukee Tool | IL | Core pins | 3 | N | F. Smith | Lost | 2026-09-08 | 329.63 |
| WQ-26894 | 2026-09-04 15:31 | 10415 | Edinboro Plastics Tooling | PA | Cartridge heaters | 3 | Y | F. Smith | Quoted | 2026-09-04 | 263.86 |
| WQ-26895 | 2026-09-05 08:41 | 10423 | Conneaut Lake Molding | PA | Leader pins/bushings | 3 | N | J. Drummond | Quoted | 2026-09-08 | 1397.83 |
| WQ-26896 | 2026-09-05 11:41 |   | N/A |   | Core pins | 1 | N |   | Void-spam |   |   |
| WQ-26897 | 2026-09-06 01:23 |   | Global Leads Team |   | Leader pins/bushings | 1 | N |   | Void-spam |   |   |
| WQ-26898 | 2026-09-06 17:07 | 10676 | Catawba Injection | NC | Ejector sleeves | 4 | Y | F. Smith | Lost | 2026-09-08 | 556.87 |
| WQ-26899 | 2026-09-08 09:56 | 10716 | San Gabriel Tool &amp; Mold | CA | Ejector sleeves | 5 | Y | M. Bryant | Lost | 2026-09-08 | 566.22 |
| WQ-26900 | 2026-09-08 12:22 | 10495 | Ashtabula Custom Molders | OH | Leader pins/bushings | 1 | N | J. Drummond | Lost | 2026-09-09 | 1116.34 |
| WQ-26901 | 2026-09-08 16:59 | 10517 | Chagrin Polymer Works | OH | Cooling fittings | 2 | N | M. Bryant | Quoted | 2026-09-09 | 133.24 |
| WQ-26902 | 2026-09-08 18:21 | 10785 | Allegheny Cavity Repair | PA | Cooling fittings | 3 | N | F. Smith | Lost | 2026-09-09 | 273.63 |
| WQ-26903 | 2026-09-09 09:34 | 10716 | San Gabriel Tool &amp; Mold | CA | Date inserts | 5 | N | J. Drummond | Won | 2026-09-11 | 539.54 |
| WQ-26904 | 2026-09-09 10:57 | 10435 | Titus Mold Repair | PA | Core pins | 1 | N | M. Bryant | Lost | 2026-09-14 | 2933.21 |
| WQ-26905 | 2026-09-09 15:07 | 10743 | Naugatuck Precision Mold | CT | Cooling fittings | 6 | N | F. Smith | Quoted | 2026-09-11 | 1234.31 |
| WQ-26906 | 2026-09-09 15:20 | 10475 | Harborcreek Mold Tech | PA | Ejector sleeves | 10 | N | J. Drummond | Quoted | 2026-09-10 | 196.19 |
| WQ-26907 | 2026-09-09 20:14 | 10716 | San Gabriel Tool &amp; Mold | CA | Nozzles &amp; tips | 1 | N | F. Smith | Won | 2026-09-14 | 148.92 |
| WQ-26908 | 2026-09-10 02:25 |   | asdf |   | Nozzles &amp; tips | 1 | N |   | Void-spam |   |   |
| WQ-26909 | 2026-09-10 12:19 | 10495 | Ashtabula Custom Molders | OH | Parting line locks | 1 | N | F. Smith | Won | 2026-09-11 | 477.44 |
| WQ-26910 | 2026-09-11 05:37 |   | N/A |   | Springs | 1 | N |   | Void-spam |   |   |
| WQ-26911 | 2026-09-11 06:27 | 10520 | Wooster Diemakers | OH | Ejector pins | 2 | Y | M. Bryant | Quoted | 2026-09-14 | 451.73 |
| WQ-26912 | 2026-09-11 09:07 | 10495 | Ashtabula Custom Molders | OH | Return pins | 2 | N | F. Smith | Quoted | 2026-09-11 | 387.6 |
| WQ-26913 | 2026-09-11 10:53 | 10478 | Union City Toolroom | PA | Springs | 6 | Y | J. Drummond | Lost | 2026-09-14 | 326.64 |
| WQ-26914 | 2026-09-11 11:12 | 10640 | Sheboygan Plastic Tool | WI | Slides &amp; lifters | 1 | N | M. Bryant | Quoted | 2026-09-11 | 524.34 |
| WQ-26915 | 2026-09-11 14:08 | 10708 | Inland Empire Molders | CA | Mold base plates | 1 | Y | F. Smith | Lost | 2026-09-14 | 1273.43 |
| WQ-26916 | 2026-09-11 19:46 |   | Global Leads Team |   | Core pins | 1 | N |   | Void-spam |   |   |
| WQ-26917 | 2026-09-12 18:06 | 10729 | Cascade Mold Service | WA | Date inserts | 8 | Y | F. Smith | Quoted | 2026-09-14 | 493.27 |
| WQ-26918 | 2026-09-13 12:07 | 10556 | Batavia Precision Cavities | NY | Slides &amp; lifters | 2 | N | M. Bryant | Lost | 2026-09-14 | 800.16 |
| WQ-26919 | 2026-09-14 06:44 | 10606 | Wabash Mold Service | IN | Mold base plates | 2 | N | M. Bryant | Quoted | 2026-09-17 | 112.15 |
| WQ-26920 | 2026-09-14 09:36 | 10729 | Cascade Mold Service | WA | Cartridge heaters | 4 | Y | J. Drummond | Won | 2026-09-14 | 428.68 |
| WQ-26921 | 2026-09-14 15:52 | 10640 | Sheboygan Plastic Tool | WI | Core pins | 5 | Y | F. Smith | Quoted | 2026-09-15 | 2507.04 |
| WQ-26922 | 2026-09-14 16:54 | 10705 | Trinity Mold Repair | TX | Nozzles &amp; tips | 2 | Y | M. Bryant | Quoted | 2026-09-15 | 210.17 |
| WQ-26923 | 2026-09-15 06:50 | 10456 | Saegertown EDM Services | PA | Leader pins/bushings | 3 | N | F. Smith | Lost | 2026-09-16 | 346.31 |
| WQ-26924 | 2026-09-15 08:41 | 10774 | Walnut Bottom Molding | PA | Date inserts | 5 | N | M. Bryant | Lost | 2026-09-17 | 1107.23 |
| WQ-26925 | 2026-09-15 12:10 | 10453 | Meadville Cavity &amp; Core | PA | Nozzles &amp; tips | 2 | Y | F. Smith | Quoted | 2026-09-18 | 2387.71 |
| WQ-26926 | 2026-09-15 12:21 | 10527 | Tallmadge Mold Components | OH | Ejector sleeves | 2 | Y | F. Smith | Quoted | 2026-09-17 | 563.48 |
| WQ-26927 | 2026-09-15 12:46 | 10484 | Twelve Mile Plastics | PA | Ejector pins | 3 | N | F. Smith | Quoted | 2026-09-16 | 942.69 |
| WQ-26928 | 2026-09-15 15:09 | 10527 | Tallmadge Mold Components | OH | Springs | 6 | N | F. Smith | Won | 2026-09-16 | 391.66 |
| WQ-26929 | 2026-09-16 06:44 | 10599 | Elkhart Plastics Repair | IN | Ejector sleeves | 2 | Y | M. Bryant | Won | 2026-09-16 | 1745.8 |

… (323 more rows in the original file)

**Sheet: Web orders**

| Web order | Placed (ET) | Acct | Company | ST | Lines | Order \$ | Ship via | Status |
|---|---|---|---|---|---|---|---|---|
| W41806 | 2026-09-01 08:19 | 99999 | WCM WEB TEST | PA | 1 | 1 | Will call | TEST |
| W41807 | 2026-09-01 08:21 | 10774 | Walnut Bottom Molding | PA | 3 | 107.5 | UPS Ground | Invoiced |
| W41808 | 2026-09-01 10:19 | 10527 | Tallmadge Mold Components | OH | 4 | 505.52 | UPS 2nd Day | Invoiced |
| W41809 | 2026-09-01 11:16 | 10517 | Chagrin Polymer Works | OH | 5 | 130.44 | UPS Ground | Invoiced |
| W41810 | 2026-09-01 11:48 | 10556 | Batavia Precision Cavities | NY | 1 | 67.13 | UPS Ground | Invoiced |
| W41811 | 2026-09-01 12:30 | 10670 | Piedmont Mold &amp; Tool | NC | 3 | 66.61 | FedEx Ground | Invoiced |
| W41812 | 2026-09-01 13:50 | 10640 | Sheboygan Plastic Tool | WI | 6 | 103.49 | UPS 2nd Day | Invoiced |
| W41813 | 2026-09-01 16:43 | 10484 | Twelve Mile Plastics | PA | 3 | 345.99 | Will call | Invoiced |
| W41814 | 2026-09-02 05:58 | 10624 | Kishwaukee Tool | IL | 2 | 129.21 | UPS Ground | Invoiced |
| W41815 | 2026-09-02 08:41 | 10443 | Corry Injection Products | PA | 3 | 99.61 | Will call | Invoiced |
| W41816 | 2026-09-02 08:50 | 10774 | Walnut Bottom Molding | PA | 1 | 1715.85 | UPS Ground | Invoiced |
| W41817 | 2026-09-02 13:08 | 10652 | St. Croix Mold Builders | MN | 5 | 112.42 | FedEx Ground | Invoiced |
| W41818 | 2026-09-02 13:22 | 10423 | Conneaut Lake Molding | PA | 1 | 324.67 | FedEx Ground | Invoiced |
| W41819 | 2026-09-02 16:30 | 10410 | Girard Tool &amp; Die | PA | 1 | 210.11 | FedEx Ground | Invoiced |
| W41820 | 2026-09-02 17:36 | 10716 | San Gabriel Tool &amp; Mold | CA | 3 | 68.63 | UPS Ground | Invoiced |
| W41821 | 2026-09-03 06:07 | 10764 | Brokenstraw Tool | PA | 5 | 64.02 | UPS 2nd Day | Invoiced |
| W41822 | 2026-09-03 09:03 | 10697 | Brazos Plastics Tooling | TX | 1 | 238.39 | UPS 2nd Day | Invoiced |
| W41823 | 2026-09-03 09:22 | 10527 | Tallmadge Mold Components | OH | 2 | 529.7 | UPS Ground | Invoiced |
| W41824 | 2026-09-03 09:46 | 10636 | Fox Valley Mold Repair | WI | 1 | 25.17 | UPS Ground | Cancelled |
| W41825 | 2026-09-03 10:06 | 10484 | Twelve Mile Plastics | PA | 2 | 70.6 | FedEx Ground | Invoiced |
| W41826 | 2026-09-03 10:21 | 10495 | Ashtabula Custom Molders | OH | 4 | 579.13 | UPS 2nd Day | Invoiced |
| W41827 | 2026-09-04 06:56 | 10415 | Edinboro Plastics Tooling | PA | 3 | 240.12 | UPS Ground | Invoiced |
| W41828 | 2026-09-04 07:27 | 10540 | Chautauqua Moldworks | NY | 2 | 139.41 | Will call | Invoiced |
| W41829 | 2026-09-04 10:45 | 10762 | Susquehanna Plastics | PA | 5 | 124.35 | Will call | Invoiced |
| W41830 | 2026-09-04 12:07 | 10576 | Macomb Core &amp; Cavity | MI | 6 | 251.69 | UPS Ground | Invoiced |
| W41831 | 2026-09-04 12:12 | 10676 | Catawba Injection | NC | 8 | 685.85 | UPS Ground | Invoiced |
| W41832 | 2026-09-04 12:20 | 10716 | San Gabriel Tool &amp; Mold | CA | 6 | 215.31 | UPS 2nd Day | Invoiced |
| W41833 | 2026-09-04 13:23 | 10619 | Rock River Molders | IL | 5 | 95.63 | UPS 2nd Day | Invoiced |
| W41834 | 2026-09-04 13:25 | 10645 | Oshkosh Cavity Works | WI | 6 | 129.53 | UPS 2nd Day | Invoiced |
| W41835 | 2026-09-04 16:03 | 10676 | Catawba Injection | NC | 14 | 529.31 | UPS Ground | Invoiced |
| W41836 | 2026-09-05 09:53 | 10484 | Twelve Mile Plastics | PA | 1 | 1129.59 | UPS Ground | Invoiced |
| W41837 | 2026-09-06 13:42 | 10550 | Dunkirk Tool Grinding | NY | 3 | 104.8 | UPS Ground | Invoiced |
| W41838 | 2026-09-06 18:07 | 10550 | Dunkirk Tool Grinding | NY | 11 | 393.51 | Will call | Invoiced |
| W41839 | 2026-09-06 18:48 | 10599 | Elkhart Plastics Repair | IN | 2 | 349.64 | UPS 2nd Day | Invoiced |
| W41840 | 2026-09-07 08:54 | 10536 | Jamestown Plastic Tooling | NY | 1 | 430.83 | FedEx Ground | Invoiced |
| W41841 | 2026-09-07 10:43 | 10716 | San Gabriel Tool &amp; Mold | CA | 6 | 1318.85 | UPS 2nd Day | Invoiced |
| W41842 | 2026-09-07 12:00 | 10550 | Dunkirk Tool Grinding | NY | 1 | 175.44 | FedEx Ground | Invoiced |
| W41843 | 2026-09-08 11:18 | 10527 | Tallmadge Mold Components | OH | 4 | 976.67 | FedEx Ground | Invoiced |
| W41844 | 2026-09-08 11:50 | 10606 | Wabash Mold Service | IN | 1 | 721.73 | FedEx Ground | Invoiced |
| W41845 | 2026-09-08 12:03 | 10435 | Titus Mold Repair | PA | 1 | 157.78 | UPS Ground | Invoiced |
| W41846 | 2026-09-08 12:42 | 10594 | Zeeland Injection Tooling | MI | 2 | 247.97 | UPS Ground | Invoiced |
| W41847 | 2026-09-08 13:31 | 10520 | Wooster Diemakers | OH | 2 | 74.36 | UPS 2nd Day | Invoiced |
| W41848 | 2026-09-08 14:07 | 10415 | Edinboro Plastics Tooling | PA | 1 | 240.74 | UPS Ground | Invoiced |
| W41849 | 2026-09-08 15:21 | 10509 | Mentor Mold &amp; Machine | OH | 4 | 434.63 | UPS 2nd Day | Invoiced |
| W41850 | 2026-09-08 16:05 | 10456 | Saegertown EDM Services | PA | 1 | 329.12 | Will call | Invoiced |
| W41851 | 2026-09-09 10:17 | 10645 | Oshkosh Cavity Works | WI | 5 | 287.08 | UPS Ground | Invoiced |
| W41852 | 2026-09-09 10:58 | 10576 | Macomb Core &amp; Cavity | MI | 1 | 106.22 | UPS 2nd Day | Invoiced |
| W41853 | 2026-09-09 11:16 | 10716 | San Gabriel Tool &amp; Mold | CA | 2 | 107.67 | UPS Ground | Invoiced |
| W41854 | 2026-09-09 11:39 | 10661 | Anoka Precision Plastics | MN | 5 | 354.17 | UPS Ground | Invoiced |
| W41855 | 2026-09-09 12:38 | 10443 | Corry Injection Products | PA | 1 | 62.48 | UPS Ground | Invoiced |
| W41856 | 2026-09-09 13:04 | 10619 | Rock River Molders | IL | 1 | 249.92 | FedEx Ground | Invoiced |
| W41857 | 2026-09-09 13:54 | 10716 | San Gabriel Tool &amp; Mold | CA | 2 | 419.11 | UPS 2nd Day | Invoiced |
| W41858 | 2026-09-10 08:13 | 10785 | Allegheny Cavity Repair | PA | 6 | 182.58 | UPS 2nd Day | Invoiced |
| W41859 | 2026-09-10 10:41 | 10453 | Meadville Cavity &amp; Core | PA | 3 | 71.98 | Will call | Invoiced |
| W41860 | 2026-09-10 11:14 | 10782 | Kinzua Tool &amp; Mold | PA | 3 | 120.88 | UPS Ground | Invoiced |
| W41861 | 2026-09-10 12:55 | 10475 | Harborcreek Mold Tech | PA | 2 | 157.47 | UPS Ground | Invoiced |
| W41862 | 2026-09-10 15:07 | 10716 | San Gabriel Tool &amp; Mold | CA | 6 | 155.12 | UPS 2nd Day | Invoiced |
| W41863 | 2026-09-10 15:51 | 10435 | Titus Mold Repair | PA | 1 | 37.67 | Will call | Invoiced |
| W41864 | 2026-09-11 12:33 | 10691 | Cumberland Moldmakers | TN | 1 | 160.01 | UPS Ground | Invoiced |

… (448 more rows in the original file)

## ga4\_events\_Sep-Nov2026.csv

[Open the file](inputs/ga4_events_Sep-Nov2026.csv) · CSV table, 68 KB

| # ---------------------------------------- |   |   |   |   |
|---|---|---|---|---|
| # Walnut Creek Mold Supply - GA4 (web) |   |   |   |   |
| # Free form: events by day and device |   |   |   |   |
| # 20260901-20261130 |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |
| Date | Device category | Event name | Event count | Sessions |
| 20260901 | desktop | session\_start | 274 | 274 |
| 20260901 | desktop | view\_search\_results | 260 | 149 |
| 20260901 | desktop | search\_zero\_results | 45 | 34 |
| 20260901 | desktop | view\_item | 388 | 166 |
| 20260901 | desktop | add\_to\_cart | 29 | 19 |
| 20260901 | desktop | begin\_checkout | 11 | 8 |
| 20260901 | desktop | purchase | 7 | 7 |
| 20260901 | desktop | rfq\_start | 13 | 12 |
| 20260901 | desktop | rfq\_submit | 9 | 9 |
| 20260901 | desktop | cad\_download | 51 | 28 |
| 20260901 | mobile | session\_start | 142 | 142 |
| 20260901 | mobile | view\_search\_results | 93 | 54 |
| 20260901 | mobile | search\_zero\_results | 26 | 20 |
| 20260901 | mobile | view\_item | 184 | 72 |
| 20260901 | mobile | add\_to\_cart | 5 | 3 |
| 20260901 | mobile | begin\_checkout | 5 | 5 |
| 20260901 | mobile | rfq\_start | 8 | 8 |
| 20260901 | mobile | rfq\_submit | 1 | 1 |
| 20260901 | tablet | session\_start | 11 | 11 |
| 20260901 | tablet | view\_search\_results | 7 | 4 |
| 20260901 | tablet | search\_zero\_results | 2 | 1 |
| 20260901 | tablet | view\_item | 10 | 5 |
| 20260901 | tablet | cad\_download | 2 | 1 |
| 20260902 | desktop | session\_start | 273 | 273 |
| 20260902 | desktop | view\_search\_results | 273 | 144 |
| 20260902 | desktop | search\_zero\_results | 59 | 47 |
| 20260902 | desktop | view\_item | 407 | 175 |
| 20260902 | desktop | add\_to\_cart | 41 | 22 |
| 20260902 | desktop | begin\_checkout | 10 | 10 |
| 20260902 | desktop | purchase | 6 | 6 |
| 20260902 | desktop | rfq\_start | 6 | 6 |
| 20260902 | desktop | rfq\_submit | 3 | 3 |
| 20260902 | desktop | cad\_download | 42 | 22 |
| 20260902 | mobile | session\_start | 112 | 112 |
| 20260902 | mobile | view\_search\_results | 68 | 39 |
| 20260902 | mobile | search\_zero\_results | 8 | 7 |
| 20260902 | mobile | view\_item | 118 | 56 |
| 20260902 | mobile | add\_to\_cart | 8 | 4 |
| 20260902 | mobile | begin\_checkout | 1 | 1 |
| 20260902 | mobile | rfq\_start | 7 | 6 |
| 20260902 | tablet | session\_start | 9 | 9 |
| 20260902 | tablet | view\_search\_results | 10 | 5 |
| 20260902 | tablet | search\_zero\_results | 2 | 2 |
| 20260902 | tablet | view\_item | 9 | 3 |
| 20260902 | tablet | add\_to\_cart | 2 | 1 |
| 20260903 | desktop | session\_start | 281 | 281 |
| 20260903 | desktop | view\_search\_results | 266 | 144 |
| 20260903 | desktop | search\_zero\_results | 51 | 42 |
| 20260903 | desktop | view\_item | 421 | 175 |
| 20260903 | desktop | add\_to\_cart | 34 | 17 |
| 20260903 | desktop | begin\_checkout | 7 | 7 |
| 20260903 | desktop | purchase | 5 | 5 |
| 20260903 | desktop | rfq\_start | 4 | 3 |
| 20260903 | desktop | cad\_download | 53 | 22 |

… (1,898 more rows in the original file)

## rum\_beacons\_Sep-Nov2026.csv

[Open the file](inputs/rum_beacons_Sep-Nov2026.csv) · CSV table, 493 KB

| timestamp\_et | page\_type | device | effective\_conn | ttfb\_ms | lcp\_ms | inp\_ms | cls |
|---|---|---|---|---|---|---|---|
| 2026-09-01 05:50:45 | product | desktop | 4g | 860 | 2814 | 88 | 0.060 |
| 2026-09-01 06:32:09 | search | desktop | 4g | 143 | 972 | 112 | 0.026 |
| 2026-09-01 06:35:34 | cart | mobile | 4g | 230 | 1179 |   | 0.099 |
| 2026-09-01 06:49:29 | product | desktop | 4g | 317 | 1728 |   | 0.096 |
| 2026-09-01 06:55:08 | product | desktop | 4g | 530 | 1693 | 64 | 0.031 |
| 2026-09-01 07:04:18 | home | desktop | 4g | 440 | 1405 | 56 | 0.045 |
| 2026-09-01 07:25:50 | product | mobile | 3g | 1807 | 7415 | 160 | 0.040 |
| 2026-09-01 07:54:03 | product | desktop | 4g | 127 | 584 | 48 | 0.032 |
| 2026-09-01 08:02:14 | category | desktop | 4g | 395 | 1861 | 144 | 0.018 |
| 2026-09-01 08:07:03 | checkout | desktop | 4g | 227 | 723 | 112 | 0.031 |
| 2026-09-01 08:08:38 | product | desktop | 4g | 370 | 2170 | 88 | 0.068 |
| 2026-09-01 08:12:02 | content | desktop | 4g | 226 | 868 |   | 0.013 |
| 2026-09-01 08:20:55 | home | desktop | 4g | 140 | 685 | 40 | 0.011 |
| 2026-09-01 08:38:56 | category | mobile | 4g | 141 | 1724 | 104 | 0.029 |
| 2026-09-01 08:40:25 | product | desktop | 4g | 472 | 1862 | 112 | 0.011 |
| 2026-09-01 08:42:16 | category | desktop | 4g | 986 | 3297 | 72 | 0.010 |
| 2026-09-01 08:47:35 | product | mobile | 4g | 643 | 3255 | 288 | 0.277 |
| 2026-09-01 08:48:07 | search | desktop | 4g | 144 | 793 | 208 | 0.015 |
| 2026-09-01 08:48:36 | search | desktop | 4g | 304 | 1061 | 72 | 0.009 |
| 2026-09-01 08:50:20 | category | tablet | 4g | 216 | 1306 | 96 | 0.035 |
| 2026-09-01 08:51:11 | product | mobile | 4g | 738 | 3749 | 232 | 0.076 |
| 2026-09-01 08:54:01 | category | mobile | 4g | 910 | 3386 | 56 | 0.012 |
| 2026-09-01 09:07:16 | home | mobile | 4g | 638 |   | 40 | 0.037 |
| 2026-09-01 09:12:35 | home | desktop | 4g | 669 | 2046 |   | 0.002 |
| 2026-09-01 09:14:56 | category | desktop | 4g | 267 | 1056 | 48 | 0.018 |
| 2026-09-01 09:22:38 | category | desktop | 4g | 239 | 897 | 56 | 0.017 |
| 2026-09-01 09:22:48 | home | mobile | 4g | 719 | 2581 |   | 0.099 |
| 2026-09-01 09:36:28 | product | mobile | 3g | 501 | 2652 | 432 | 0.042 |
| 2026-09-01 09:40:48 | search | desktop | 4g | 410 | 1900 | 72 | 0.012 |
| 2026-09-01 09:45:56 | category | desktop | 4g | 626 | 2392 | 80 | 0.063 |
| 2026-09-01 09:50:44 | category | desktop | 4g | 232 | 1009 | 56 | 0.082 |
| 2026-09-01 10:09:43 | product | desktop | 4g | 475 | 1795 |   | 0.029 |
| 2026-09-01 10:17:01 | home | desktop | 4g | 245 | 873 | 32 | 0.001 |
| 2026-09-01 10:22:41 | cart | desktop | 4g | 635 |   | 32 | 0.001 |
| 2026-09-01 10:27:34 | search | desktop | 4g | 252 | 1591 |   | 0.002 |
| 2026-09-01 10:28:05 | product | desktop | 4g | 539 | 2155 | 248 | 0.018 |
| 2026-09-01 10:31:46 | product | desktop | 4g | 658 | 1676 | 144 | 0.058 |
| 2026-09-01 10:33:07 | product | desktop | 4g | 747 | 1981 | 40 | 0.059 |
| 2026-09-01 10:34:27 | search | desktop | 4g | 485 | 2195 | 40 | 0.015 |
| 2026-09-01 10:55:40 | quote\_form | mobile | 4g | 131 | 1007 | 184 | 0.052 |
| 2026-09-01 10:59:39 | category | desktop | 4g | 301 | 1054 | 104 | 0.015 |
| 2026-09-01 11:07:37 | search | mobile | 3g | 871 | 3761 | 136 | 0.026 |
| 2026-09-01 11:08:59 | content | desktop | 4g | 155 | 728 |   | 0.012 |
| 2026-09-01 11:14:09 | search | desktop | 4g | 345 | 1254 | 48 | 0.006 |
| 2026-09-01 11:26:05 | category | desktop | 4g | 225 | 787 | 56 | 0.002 |
| 2026-09-01 11:26:22 | home | desktop | 4g | 507 | 1648 | 56 | 0.098 |
| 2026-09-01 11:33:51 | checkout | mobile | 4g | 294 | 1326 | 120 | 0.064 |
| 2026-09-01 11:35:52 | home | desktop | 4g | 1121 | 3457 | 16 | 0.044 |
| 2026-09-01 11:41:43 | home | mobile | 3g | 376 | 2078 | 216 | 0.056 |
| 2026-09-01 11:43:10 | home | desktop | 4g | 72 | 1035 | 96 | 0.005 |
| 2026-09-01 11:43:27 | home | mobile | 4g | 606 | 2580 | 56 | 0.055 |
| 2026-09-01 11:46:34 | home | desktop | 4g | 217 |   |   | 0.007 |
| 2026-09-01 11:47:32 | category | desktop | 4g | 240 | 1010 | 40 | 0.027 |
| 2026-09-01 11:51:30 | search | desktop | 4g | 178 | 638 | 248 | 0.000 |
| 2026-09-01 11:57:29 | home | desktop | 4g | 190 | 847 | 40 | 0.013 |
| 2026-09-01 11:58:46 | product | mobile | 4g | 1292 | 4188 | 296 | 0.054 |
| 2026-09-01 11:59:20 | category | desktop | 4g | 388 | 1483 |   | 0.032 |
| 2026-09-01 12:00:06 | category | mobile | 4g | 155 | 512 | 272 | 0.017 |
| 2026-09-01 12:02:54 | product | desktop | 4g | 406 | 1526 | 112 | 0.040 |

… (8,970 more rows in the original file)

## uptime\_incidents\_Sep-Nov2026.csv

[Open the file](inputs/uptime_incidents_Sep-Nov2026.csv) · CSV table, 4 KB

| Monitor | URL | Check interval | Down at (America/New\_York) | Up at (America/New\_York) | Duration (mins) | Reason |
|---|---|---|---|---|---|---|
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-09-03 10:12 | 2026-09-03 10:30 | 18 | HTTP 500 |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-09-13 02:05 | 2026-09-13 02:51 | 46 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-09-13 02:05 | 2026-09-13 02:51 | 46 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-09-13 02:05 | 2026-09-13 02:51 | 46 | HTTP 503 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-09-13 02:05 | 2026-09-13 02:51 | 46 | HTTP 503 |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-09-16 14:31 | 2026-09-16 15:08 | 37 | Connection timeout |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-09-16 14:32 | 2026-09-16 15:08 | 36 | Connection timeout |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-09-16 14:31 | 2026-09-16 15:09 | 38 | Connection timeout |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-09-16 14:32 | 2026-09-16 15:09 | 37 | Connection timeout |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-09-26 22:06 | 2026-09-26 23:18 | 72 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-10-06 09:05 | 2026-10-06 09:46 | 41 | HTTP 500 |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-10-11 02:02 | 2026-10-11 03:20 | 78 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-10-11 02:02 | 2026-10-11 03:20 | 78 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-10-11 02:02 | 2026-10-11 03:20 | 78 | HTTP 503 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-10-11 02:02 | 2026-10-11 03:20 | 78 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-10-19 19:40 | 2026-10-19 20:26 | 46 | HTTP 504 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-10-22 11:15 | 2026-10-22 12:19 | 64 | HTTP 500 |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-10-30 03:30 | 2026-10-30 03:42 | 12 | Connection timeout |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-10-30 03:30 | 2026-10-30 03:42 | 12 | Connection timeout |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-10-30 03:30 | 2026-10-30 03:42 | 12 | Connection timeout |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-10-30 03:30 | 2026-10-30 03:42 | 12 | Connection timeout |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-11-08 02:04 | 2026-11-08 04:38 | 154 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-11-08 02:04 | 2026-11-08 04:38 | 154 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-11-08 02:04 | 2026-11-08 04:38 | 154 | HTTP 503 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-11-08 02:04 | 2026-11-08 04:38 | 154 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-11-10 13:20 | 2026-11-10 13:49 | 29 | HTTP 500 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-11-10 13:27 | 2026-11-10 14:05 | 38 | HTTP 500 |
| WCM - Home | https://www.walnutcreekmold.com/ | 1 min | 2026-11-15 04:48 | 2026-11-15 05:21 | 33 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-11-15 04:48 | 2026-11-15 05:21 | 33 | HTTP 503 |
| WCM - Checkout | https://www.walnutcreekmold.com/checkout | 1 min | 2026-11-15 04:48 | 2026-11-15 05:21 | 33 | HTTP 503 |
| WCM - Quote form | https://www.walnutcreekmold.com/request-a-quote | 1 min | 2026-11-15 04:48 | 2026-11-15 05:21 | 33 | HTTP 503 |
| WCM - Part search | https://www.walnutcreekmold.com/search?q=ejector+pin | 1 min | 2026-11-23 08:02 | 2026-11-23 08:28 | 26 | HTTP 504 |
