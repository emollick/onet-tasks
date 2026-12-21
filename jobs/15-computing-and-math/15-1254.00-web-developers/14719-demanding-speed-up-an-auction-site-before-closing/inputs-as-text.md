# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lockport-service-summary-2026-06.pdf

[Open the file](inputs/Lockport-service-summary-2026-06.pdf) · PDF, 3 KB

```
Lockport Data Services. Account 20-3318
Page 1
Lockport Data Services
Service summary: account 20-3318, Sauquoit Creek Auction
Co.
Issued June 1, 2026. Account contact: Kevin Peters. Contract term to December 31, 2026.
Services in use
Item
Plan
Monthly
web1 (application, database, photos)
VPS-2: 2 vCPU, 4 GB RAM, 400 GB network block storage
$118.00
Nightly snapshot, 7 kept
Standard
$22.00
Outbound mail relay
Up to 50,000 messages
$15.00
Edge Cache, Essential
Included with VPS plans. Not switched on.
$0.00
Storage
Network block storage is replicated to a second cabinet before a write is acknowledged. A flushed write normally
takes 5 to 10 ms. Local NVMe storage (VPS-4N and up) normally takes under 1 ms.
Edge Cache
Essential (included)
Business ($210 a month)
Cache key
Full address, including the query string
Full address; cookies and headers can be
added
Pages sent with no-store
or private
Not cached, unless a Cache Everything rule
covers the path. The rule overrides them
Same
Cookies
Ignored by a Cache Everything rule.
Set-Cookie is removed from the stored copy
Rules can bypass on a named cookie
Shortest edge lifetime
60 seconds
1 second
Purge
By address or everything, about 30 seconds
By address, tag or everything, about 5
seconds
Rules
3
50
Larger servers
Plan
vCPU / RAM / storage
Monthly
Lead time
VPS-4
4 / 8 GB / 400 GB network block
$214.00
3 business days
VPS-4N
4 / 16 GB / 480 GB local NVMe
$339.00
12 business days
VPS-8N
8 / 32 GB / 960 GB local NVMe
$655.00
12 business days
A move between plans is a new server. Allow two to four hours with the site closed for the final copy and the
change of address. Business days exclude Saturday, Sunday and New York State holidays.
```

## RE-Complaints-from-Thursday-night.eml

[Open the file](inputs/RE-Complaints-from-Thursday-night.eml) · email, 2 KB

```
From: Brittany Stephens <bstephens@sauquoitcreekauction.com>
To: Yolanda Meyer <ymeyer@sauquoitcreekauction.com>
Cc: Kevin Peters <kpeters@sauquoitcreekauction.com>, Stephanie Fields <sfields@sauquoitcreekauction.com>
Date: Mon, 01 Jun 2026 10:42:18 -0400
Subject: RE: Complaints from Thursday night

Yolanda,

List is done: complaints-20260528.csv, everything that came in by phone, text
or email from 4 PM Thursday to Friday noon. 34 in all. I took out names and
left paddles.

Three people want their lots reopened. Virginia has those.

One thing that did work, and I would not want to lose it. Before the 30 minute
rule came in I worried we would be signing people out while they sat waiting
on a lot. We don't. If you have a lot page open you stay signed in, however
long you sit there, and you can bid at the last second. The dealers count on
that. If you walk away from the site you are signed out in half an hour, which
is what Virginia wanted.

Brittany

-----Original Message-----
From: Kevin Peters
Sent: Friday, May 29, 2026 9:05 AM
To: Yolanda Meyer; Brittany Stephens
Subject: RE: Complaints from Thursday night

I was on web1 from about 8:05. It was answering but slowly. A little after ten
past eight I put gunicorn up from 4 workers to 8 and reloaded it. It settled
down around 8:35, so that may have done it, hard to say. I have set it back to
4 so that it matches the repository.

I have pulled the nginx log for 8:05 to 8:20, the application log for 8:00 to
8:30 and the per-minute numbers off the monitor. The server never ran out of
memory. Clock on web1 is right, I checked.

Nothing in the sale was lost that I can see. The settlement tied out.

Kevin

-----Original Message-----
From: Yolanda Meyer
Sent: Friday, May 29, 2026 8:20 AM
To: Brittany Stephens; Kevin Peters
Subject: Complaints from Thursday night

I have had Harold on the phone already. Brittany, I want every complaint in
one list with the time. Kevin, I want whatever the server recorded.

Yolanda Meyer
Director of Operations
Sauquoit Creek Auction Co.
```

## Ridgeline-speed-audit-2026-06-03.pdf

[Open the file](inputs/Ridgeline-speed-audit-2026-06-03.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Ridgeline Web Partners, Syracuse, NY. RWP-2026-118
Page 1
Ridgeline Web Partners
Website speed audit: sauquoitcreekauction.com
Prepared for Harold Smith, President, Sauquoit Creek Auction Co.
Abebe McDonald, Senior Consultant. June 3, 2026. Reference RWP-2026-118.
1. Summary
We tested the public site from our Syracuse office on June 1 and 2 and were shown the server settings by your
staff. The site is sound but it is heavy. Photographs make up 97% of what a visitor downloads, the web server is
running on its starting settings, and nothing is cached. Five changes will deal with this. None needs a rewrite,
and all five can be in place before your June 25 sale.
2. Test results
Lighthouse 12, median of five runs, signed out. No sale was open.
Page
Mobile score
Desktop score
LCP, mobile
(simulated)
Weight when scrolled to
the end
Home
97
100
1.4 s
0.1 MB
Sale 214 list, page 1
48
66
7.9 s
71.6 MB
Sale 214, lot 388
57
78
6.1 s
3.3 MB
Sign in
98
100
1.3 s
0.1 MB
Lighthouse flagged: properly size images; serve images in next-gen formats; serve static assets with an efficient
cache policy; image elements do not have explicit width and height; reduce initial server response time; page
prevented back/forward cache restoration.
3. Recommendations
No.
Recommendation
Why
Our estimate
R1
Recompress every lot photograph. Cap the stored
picture at 1,600 pixels and 60% quality, convert to
WebP, and discard the 4.5 MB camera files.
Photographs are 97% of page
weight.
Largest Contentful
Paint down 40 to 50%
R2
Switch on Edge Cache with a Cache Everything rule
for the whole site at the 60-second setting, leaving
out only /account and /signin.
It is already included in your
hosting. Pages would come from
the edge and not your server.
90% less load on web1
R3
Raise gunicorn from 4 workers to 12.
Four is below the usual starting
point of two per processor plus
one, and most of the memory is
free.
Three times the
capacity
R4
Have the lot page refresh the bid every 10 seconds,
not every 2.
Every open lot page asks the
server 30 times a minute.
80% fewer requests
R5
Send /static/ and /photos/ with a one-year,
immutable cache header.
Returning visitors download the
same files again.
Repeat visits about
60% lighter
4. Order of work
R2 and R3 are settings and can be done in an hour. R5 is one line each in the nginx file. R4 is one number in
lot.js. R1 is a batch job that will run overnight. We would be glad to carry out all five for a fixed fee of $6,800, with
a repeat test afterwards.

--- page 2 of 2 ---
Ridgeline Web Partners, Syracuse, NY. RWP-2026-118
Page 2
5. Limits of this audit
Tests were run from one office connection. We did not have server logs or visitor measurements, and did not
test while bidding was open. We have not reviewed the application code.
```

## Sale-215-operations-plan-v3.docx

[Open the file](inputs/Sale-215-operations-plan-v3.docx) · Word document, 38 KB

#### Sale 215: Summer Contractor and Dairy Dispersal

Operations plan, version 3. Steven Novak, yard and sale-day operations. June 5, 2026.

##### Dates

| When                       | What                                                           |
|----------------------------|----------------------------------------------------------------|
| Mon June 15                | Last consignments in. Catalog closed except for late additions |
| Thu June 18, 8:00 AM       | Bidding opens                                                  |
| Fri June 19                | Juneteenth. Office closed, yard closed                         |
| Sat June 20 to Wed June 24 | Preview, 9:00 AM to 4:00 PM, both yards                        |
| Thu June 25, 1:00 PM       | First lot closes, then one every 15 seconds in catalog order   |
| Thu June 25, about 9:30 PM | Last lot closes, more with extensions                          |
| Fri June 26                | Invoices out                                                   |
| Sat June 27 on             | Removal by appointment                                         |

##### Size

|                                    | Sale 214 (May 28) | Sale 215 (expected) |
|------------------------------------|-------------------|---------------------|
| Lots                               | 1,284             | 2,030               |
| Approved bidders                   | 1,320             | 2,310               |
| Absentee bids left with the office | About 280         | About 450           |
| Yard staff on the day              | 14                | 22                  |

The excavators, skid steers and trucks from the Canastota contractor are lots 1180 to 1420. Those close between about 6:00 and 7:00 PM and we expect the most people then. For planning, take watchers as rising in line with approved bidders.

##### Web site

- No changes to the site from the opening of bidding on June 18 until the day after the last lot closes. That covers code, settings and the server. Virginia Hall asked for this after October and it stands.

- Kevin Peters has Tuesday June 16, 6:00 to 8:00 PM, to put changes in. Wednesday June 17 is for putting things back if need be. Sale 214 is closed and settled, so the site can be down for up to 30 minutes that evening.

- Voids and absentee bids go through the office tools as usual, right up to closing. Late lots can be added until Wednesday June 24.

- Nothing new to be bought for the site before the July budget meeting.

##### Preview

- Four tablets at the Yard 1 counter for people to register, look up lots and leave bids. They are shared all day. Each goes back to the home page after two minutes untouched, and the screen can be used by anyone after that. People do forget to sign out.

- After BS-118 we agreed with counsel that once someone signs out on a tablet, the Back button must not bring up their account, their maximums or anything else of theirs.

- Stephanie Fields re-shoots lots during preview. Last sale it was 61 pictures over four days, mostly machines that had been washed or had a panel taken off. The new picture has to be what people see from then on. QR sheets on the lots and the consignor emails link straight to the picture files, so those addresses have to go on working.

##### Sale day

- Bidder services desk staffed 8:00 AM to 10:30 PM: Brittany Stephens and three others.

- The dealers keep eight or ten lots open in separate tabs with the sound on and work on something else. The chime is how they know they have been passed.

- Forklifts fueled by noon. Yard 2 gate stays locked after 5:00 PM.

- If the site is down more than ten minutes while lots are closing, call Steven, then Virginia (Terms 8.2).

## Terms-of-Sale-rev-2026-03.pdf

[Open the file](inputs/Terms-of-Sale-rev-2026-03.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SCAC Terms of Sale, rev. 2026-03. 2260 Oriskany Street, Utica, NY 13502
Page 1
Sauquoit Creek Auction Co.
Terms of Sale: Online Timed Auctions
Revision of March 2, 2026. Replaces the revision of August 2025.
1. Who may bid
1.1 Bidding is open to persons 18 or over who have registered, been approved and been issued a paddle number
for the sale.
1.2 Approval may be withheld or withdrawn. A deposit may be required on lots marked "D" in the catalog.
1.3 You are responsible for every bid placed under your paddle number until you sign out.
2. The lots
2.1 All lots are offered as is, where is. Hours, mileage, year and capacity are as given by the consignor and are
not warranted.
2.2 Lots may be withdrawn at any time before closing. A withdrawn lot stays in the catalog, marked as such.
2.3 Lots are numbered in catalog order. A lot added late takes the number before it and a letter (612, 612A,
612B, 613), and is offered in that place.
2.4 Yard 2 lots are numbered from 2001.
3. Voided bids
3.1 A bid may not be withdrawn by the bidder.
3.2 The Company may void a bid placed in error or under the wrong paddle. A voided bid is treated as though it
had never been made, and the current bid is worked out again from the bids that remain.
4. How bidding works
4.1 Every bid is a maximum. The site bids for you, one increment at a time, up to that maximum. The current
bid is one increment above the second-highest bidder's maximum, but never above the leader's own.
4.2 Where two bidders enter the same maximum, the bid received first leads.
4.3 What you see. The current bid, the number of bids and the closing time shown on a lot's page will not be
more than five seconds behind the Company's bid record during the last ten minutes before that lot closes,
including any extension under 4.4, and not more than thirty seconds behind at other times. Figures on sale lists
and search pages are those at the moment the list was loaded.
4.4 Extended closing. A bid received in the last three minutes moves that lot's close to three minutes after the
bid. This repeats until three minutes pass with no bid.
4.5 Confirmed bids. A bid is accepted when the site confirms it. A confirmed bid has been written to the
Company's bid record and will not be lost through a failure of the Company's equipment.
4.6 Your maximum is confidential. It is not shown to any other bidder, to the consignor or to the public. Nor is
the paddle number of the bidder in the lead.
4.7 Absentee bids left with the office are entered by staff and stand on the same footing as bids entered on the
site.
5. Photographs
5.1 Photographs form part of the description. Each lot's photographs are available at the size they were taken, so
that serial plates, welds and wear can be read.

--- page 2 of 2 ---
SCAC Terms of Sale, rev. 2026-03. 2260 Oriskany Street, Utica, NY 13502
Page 2
5.2 Where a lot has been photographed again, the newer photograph governs from the time it is posted.
6. Buyer's premium and tax
6.1 A buyer's premium of 10% applies to the first $25,000 of the hammer price of each lot and 5% above that.
Payments by card carry a further 3%.
6.2 New York sales tax is charged at the rate in force at the yard unless a valid resale or farm exemption
certificate is on file before the sale closes.
7. Payment and removal
7.1 Invoices are sent the morning after the sale. Payment is due in full by 5:00 PM on the second business day.
7.2 Removal is by appointment, Monday to Friday, 8:00 AM to 4:00 PM, within ten business days. Storage of
$35 per lot per day applies after that.
7.3 The Company will load with a forklift or loader where it can, at the buyer's risk. It does not crate, ship or
dismantle.
8. Disputes
8.1 The Company's bid record is final as to the amount, time and order of bids.
8.2 If the site is unavailable for more than ten minutes while lots are closing, the Company may extend or
reopen the lots affected.
8.3 These terms are governed by the law of the State of New York. Any action shall be brought in Oneida
County.
```

## access-20260528-2005-2020.log.gz

[Open the file](inputs/access-20260528-2005-2020.log.gz) · GZ file, 801 KB

GZ file (801 KB).

## complaints-20260528.csv

[Open the file](inputs/complaints-20260528.csv) · CSV table, 3 KB

| time | paddle | how | what they said | what we did |
|---|---|---|---|---|
| 16:48 | 2217 | phone | Pictures slow to come up on phone, in the barn. Lot 604 | Told to try wifi |
| 17:22 | 3391 | email | Page jumps as the pictures load, tapped the wrong lot | None |
| 17:55 | 1846 | phone | Typed "bobcat" in the narrow box and phone froze a few seconds | Told to use the search |
| 18:31 | 4020 | text | Goes back to the list and has to wait all over again, every lot | None |
| 19:12 | 2730 | phone | Bid on 803 said something went wrong. Pressed again and it took | Bid is on record |
| 19:40 | 1562 | phone | Same on 857. Took on second try | Bid is on record |
| 19:58 | 3108 | text | Something went wrong, please try again. Third time today | None |
| 20:04 | 2093 | phone | Cannot find lot 410, thought the list was in order | Explained closed lots go to the end |
| 20:07 | 1377 | phone | Bid button error twice on 959 | Got in third time |
| 20:10 | 2841 | phone | Price not moving on 988 | Told to reload |
| 20:11 | 4155 | phone | Reloaded and now page will not open | None |
| 20:12 | 1290 | phone | Price jumped \$1,500 all at once | Explained increments |
| 20:13 | 3377 | phone | Lot 1001 "placing your bid" for a quarter minute, then error | None |
| 20:13 | 2056 | text | is the site down | Replied no |
| 20:14 | 1733 | phone | Error on every bid since ten past. Dealer, 9 tabs open | Bid taken by phone, not entered in time |
| 20:14 | 2660 | phone | Clock said 40 seconds left, then Closed, then 2 minutes left | Explained extensions |
| 20:15 | 3914 | phone | Cannot bid on 1019 | Wants lot reopened |
| 20:15 | 1118 | email | Five tries, five errors. I had the cash for that machine | Wants lot reopened |
| 20:16 | 2482 | phone | List will not load at all | None |
| 20:16 | 3020 | text | chime went off after the lot had closed | None |
| 20:17 | 1951 | phone | Placed bid, got error, not sure if it counted | Checked, not on record |
| 20:18 | 4101 | phone | Same as above, lot 1030 | Checked, not on record |
| 20:18 | 2245 | phone | Says outbid but shows my number as the price | Explained tie |
| 20:20 | 3655 | phone | Lot page blank on phone | None |
| 20:22 | 1409 | phone | Error placing bid | Got in second time |
| 20:24 | 2888 | phone | Error placing bid, 4 times | Wants lot reopened |
| 20:27 | 3172 | text | still slow | None |
| 20:31 | 1645 | phone | Clock and price behind my brother's phone next to me | None |
| 20:36 | 2319 | phone | Better now | None |
| 21:05 | 3540 | phone | Error placing bid, then fine | Bid is on record |
| 21:40 | 1027 | email | Photo of 2044 is not the machine I saw at preview | Old picture, re-shot on 5/26. Cleared his browser |
| Fri 08:10 | 2712 | email | Invoice question | Passed to accounts |
| Fri 09:30 | 1733 | phone | Dealer again. Will not bid June 25 if it is like this | Yolanda to call |
| Fri 11:15 | 3806 | email | Would like the pictures bigger so he can read plates | Told to tap picture for full size |

## pagegauge-SCAC-0417-may21-28.csv

[Open the file](inputs/pagegauge-SCAC-0417-may21-28.csv) · CSV table, 757 KB

| visit\_time | path | device | nav\_type | ttfb\_ms | lcp\_request\_start\_ms | lcp\_response\_end\_ms | lcp\_ms | lcp\_element | inp\_ms | cls |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-21 08:01:18 | /lots/11267 | desktop | navigate | 974 | 1326 | 1414 | 1473 | IMG.lazy | 16 | 0.023 |
| 2026-05-21 08:03:39 | /sales/214 | desktop | navigate | 997 | 1467 | 1640 | 1831 | IMG.lazy | 96 | 0.132 |
| 2026-05-21 08:06:07 | /lots/10462 | mobile | reload | 2962 | 4086 | 4297 | 4352 | IMG.lazy | 40 | 0.302 |
| 2026-05-21 08:06:46 | /signin | mobile | navigate | 315 |   |   | 777 | H1. | 24 | 0.009 |
| 2026-05-21 08:07:05 | / | desktop | navigate | 164 |   |   | 305 | H1. | 32 | 0.008 |
| 2026-05-21 08:08:26 | /lots/10400 | desktop | navigate | 989 | 1327 | 1415 | 1577 | IMG.lazy | 80 | 0.115 |
| 2026-05-21 08:08:29 | /lots/10387 | desktop | navigate | 1137 | 1796 | 2228 | 2259 | IMG.lazy | 64 | 0.08 |
| 2026-05-21 08:08:49 | /lots/10752 | mobile | navigate | 1043 | 2109 | 2241 | 2305 | IMG.lazy | 72 | 0.082 |
| 2026-05-21 08:09:46 | /sales/214 | mobile | back\_forward | 1078 | 1899 | 2361 | 2454 | IMG.lazy | 176 | 0.134 |
| 2026-05-21 08:10:01 | /lots/11340 | mobile | reload | 1585 | 3065 | 3296 | 3365 | IMG.lazy | 64 | 0.118 |
| 2026-05-21 08:10:01 | /lots/11415 | mobile | navigate | 1367 | 2851 | 3162 | 3305 | IMG.lazy | 96 | 0.31 |
| 2026-05-21 08:12:25 | /sales/214 | mobile | back\_forward | 1419 | 2269 | 2400 | 2518 | IMG.lazy | 96 | 0.233 |
| 2026-05-21 08:13:52 | /lots/10803 | mobile | navigate | 1432 | 2812 | 3228 | 3264 | IMG.lazy | 48 | 0.063 |
| 2026-05-21 08:14:50 | /lots/10399 | mobile | navigate | 1428 | 2698 | 3302 | 3407 | IMG.lazy | 80 | 0.267 |
| 2026-05-21 08:15:04 | /sales/214 | mobile | reload | 1220 | 2166 | 2322 | 2408 | IMG.lazy | 128 | 0.204 |
| 2026-05-21 08:15:18 | /lots/11575 | mobile | navigate | 1168 | 2266 | 2880 | 2942 | IMG.lazy | 160 | 0.124 |
| 2026-05-21 08:16:30 | /sales/214 | mobile | navigate | 1442 | 2854 | 3165 | 3309 | IMG.lazy | 336 | 0.173 |
| 2026-05-21 08:16:45 | /lots/11532 | desktop | navigate | 1127 | 1500 | 1603 | 1704 | IMG.lazy | 64 | 0.156 |
| 2026-05-21 08:17:29 | /lots/11337 | desktop | navigate | 1142 | 1566 | 1663 | 1803 | IMG.lazy | 48 | 0.059 |
| 2026-05-21 08:18:15 | / | desktop | navigate | 157 |   |   | 439 | H1. | 40 | 0.009 |
| 2026-05-21 08:19:13 | /lots/10567 | mobile | navigate | 1368 | 2409 | 2674 | 2804 | IMG.lazy | 24 | 0.108 |
| 2026-05-21 08:19:30 | /lots/11298 | tablet | navigate | 1311 | 2439 | 2912 | 3037 | IMG.lazy | 64 | 0.165 |
| 2026-05-21 08:19:33 | /lots/11110 | mobile | navigate | 1223 | 2164 | 2632 | 2669 | IMG.lazy | 72 | 0.099 |
| 2026-05-21 08:20:30 | /lots/11039 | mobile | navigate | 1414 | 2332 | 2738 | 2781 | IMG.lazy | 112 | 0.119 |
| 2026-05-21 08:21:06 | /lots/11414 | mobile | navigate | 1002 | 2604 | 2694 | 2747 | IMG.lazy | 56 | 0.141 |
| 2026-05-21 08:21:16 | /sales/214 | mobile | reload | 1316 | 1893 | 2090 | 2212 | IMG.lazy |   | 0.537 |
| 2026-05-21 08:22:42 | /lots/11438 | mobile | navigate | 1124 | 2134 | 3346 | 3399 | IMG.lazy | 72 | 0.075 |
| 2026-05-21 08:23:38 | /lots/10544 | mobile | navigate | 1399 | 3423 | 4529 | 4598 | IMG.lazy | 88 | 0.119 |
| 2026-05-21 08:24:48 | /lots/11500 | mobile | navigate | 1117 | 2155 | 3041 | 3091 | IMG.lazy | 48 | 0.285 |
| 2026-05-21 08:25:10 | /lots/10785 | desktop | navigate | 1046 | 1546 | 1570 | 1637 | IMG.lazy | 24 | 0.262 |
| 2026-05-21 08:25:18 | /lots/11386 | desktop | navigate | 1056 | 1503 | 1593 | 1673 | IMG.lazy | 24 | 0.082 |
| 2026-05-21 08:25:43 | /signin | mobile | navigate | 369 |   |   | 790 | H1. | 24 | 0.033 |
| 2026-05-21 08:27:21 | /lots/11511 | mobile | navigate | 1206 | 3272 | 3800 | 3894 | IMG.lazy | 136 | 0.181 |
| 2026-05-21 08:28:12 | /lots/11052 | desktop | navigate | 955 | 1230 | 1285 | 1421 | IMG.lazy | 72 | 0.145 |
| 2026-05-21 08:30:36 | /lots/10803 | mobile | navigate | 1395 | 3279 | 3721 | 3792 | IMG.lazy | 72 | 0.107 |
| 2026-05-21 08:31:29 | /sales/214 | mobile | back\_forward | 1002 | 2406 | 2802 | 2882 | IMG.lazy | 344 | 0.1 |
| 2026-05-21 08:33:38 | /lots/10623 | tablet | navigate | 1127 | 2849 | 3304 | 3453 | IMG.lazy | 104 | 0.085 |
| 2026-05-21 08:34:14 | /lots/11029 | mobile | back\_forward | 1378 | 2159 | 2411 | 2460 | IMG.lazy | 120 | 0.14 |
| 2026-05-21 08:35:40 | /lots/10696 | mobile | navigate | 1144 | 1845 | 2318 | 2400 | IMG.lazy | 40 | 0.089 |
| 2026-05-21 08:36:20 | /lots/10846 | mobile | navigate | 1453 | 4088 | 4437 | 4472 | IMG.lazy | 104 | 0.048 |
| 2026-05-21 08:36:47 | /sales/214 | desktop | navigate | 1004 | 1545 | 1647 | 1692 | IMG.lazy | 40 | 0.123 |
| 2026-05-21 08:39:51 | /lots/10476 | desktop | reload | 1063 | 1491 | 1525 | 1615 | IMG.lazy | 24 | 0.19 |
| 2026-05-21 08:40:07 | /sales/214 | desktop | navigate | 1003 | 1627 | 1869 | 1969 | IMG.lazy | 160 | 0.267 |
| 2026-05-21 08:42:53 | /lots/11248 | mobile | navigate | 1361 | 3318 | 3617 | 3919 | IMG.lazy | 96 | 0.122 |
| 2026-05-21 08:43:37 | /lots/11403 | desktop | navigate | 979 | 1217 | 1267 | 1308 | IMG.lazy | 32 | 0.053 |
| 2026-05-21 08:43:46 | /account | mobile | reload | 433 |   |   | 1321 | H1. | 32 | 0.013 |
| 2026-05-21 08:46:27 | /lots/10909 | desktop | navigate | 1003 | 1393 | 1613 | 1718 | IMG.lazy | 40 | 0.146 |
| 2026-05-21 08:47:29 | /lots/10876 | mobile | reload | 1104 | 1950 | 2263 | 2432 | IMG.lazy | 48 | 0.225 |
| 2026-05-21 08:50:55 | /sales/214 | mobile | navigate | 1223 | 2564 | 2941 | 3016 | IMG.lazy | 272 | 0.118 |
| 2026-05-21 08:52:38 | /lots/11449 | desktop | reload | 809 | 1344 | 1374 | 1462 | IMG.lazy | 32 | 0.24 |
| 2026-05-21 08:52:50 | /lots/10774 | desktop | navigate | 1275 | 1861 | 2004 | 2054 | IMG.lazy | 40 | 0.055 |
| 2026-05-21 08:53:22 | /lots/10620 | mobile | navigate | 1353 | 3042 | 3708 | 3767 | IMG.lazy | 48 | 0.126 |
| 2026-05-21 08:53:58 | /sales/214 | mobile | navigate | 2158 | 3853 | 4832 | 4873 | IMG.lazy | 376 | 0.174 |
| 2026-05-21 08:54:29 | /lots/11208 | mobile | navigate | 1188 | 3743 | 3945 | 4197 | IMG.lazy | 24 | 0.075 |
| 2026-05-21 08:56:20 | /sales/214 | desktop | navigate | 1047 | 1785 | 2010 | 2218 | IMG.lazy | 88 | 0.088 |
| 2026-05-21 08:57:13 | /signin | mobile | navigate | 839 |   |   | 1609 | H1. | 16 | 0.018 |
| 2026-05-21 08:58:10 | / | mobile | navigate | 548 |   |   | 1217 | H1. | 24 | 0.007 |
| 2026-05-21 08:59:17 | /lots/10722 | mobile | navigate | 1518 | 3536 | 4038 | 4096 | IMG.lazy | 48 | 0.163 |
| 2026-05-21 08:59:24 | /lots/11120 | desktop | navigate | 1035 | 1509 | 1703 | 1753 | IMG.lazy | 48 | 0.042 |

… (9,081 more rows in the original file)

## svac-app-20260528.log

[Open the file](inputs/svac-app-20260528.log) · log, 170 KB

```
2026-05-28 20:00:01,425 [41209] INFO svac.bids: bid lot=11203 bidder=3835 max=290500 price=295500
2026-05-28 20:00:02,950 [41207] ERROR svac: POST /lots/10439/bid failed: OperationalError: database is locked
2026-05-28 20:00:07,471 [41207] INFO svac.bids: bid lot=10439 bidder=301 max=10500 price=11500
2026-05-28 20:00:07,810 [41207] ERROR svac: POST /lots/10439/bid failed: OperationalError: database is locked
2026-05-28 20:00:10,573 [41210] INFO svac.mail: mail to=joan.klock3758@example.com subject='Outbid: lot 915 - Exmark Lazer Z 60' 0.205s
2026-05-28 20:00:10,577 [41210] INFO svac.bids: bid lot=10439 bidder=301 max=14500 price=13500
2026-05-28 20:00:18,585 [41209] INFO svac.bids: bid lot=11203 bidder=2811 max=300500 price=305500
2026-05-28 20:00:22,699 [41209] INFO svac.mail: mail to=joan.hale1623@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.208s
2026-05-28 20:00:22,707 [41209] INFO svac.bids: bid lot=10776 bidder=2614 max=77500 price=77500
2026-05-28 20:00:24,491 [41210] INFO svac.mail: mail to=nora.dygert2614@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.213s
2026-05-28 20:00:24,501 [41210] INFO svac.bids: bid lot=10776 bidder=3220 max=80000 price=80000
2026-05-28 20:00:28,918 [41210] ERROR svac: POST /lots/10776/bid failed: OperationalError: database is locked
2026-05-28 20:00:31,259 [41207] INFO svac.mail: mail to=nora.abbott3220@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.137s
2026-05-28 20:00:31,267 [41207] INFO svac.bids: bid lot=10776 bidder=1776 max=82500 price=82500
2026-05-28 20:00:53,165 [41207] INFO svac.bids: bid lot=10950 bidder=78 max=52500 price=55000
2026-05-28 20:01:21,383 [41207] INFO svac.mail: mail to=beth.jaquish4036@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.162s
2026-05-28 20:01:21,390 [41207] INFO svac.bids: bid lot=11203 bidder=813 max=315500 price=310500
2026-05-28 20:01:21,969 [41208] INFO svac.mail: mail to=earl.hale2483@example.com subject='Outbid: lot 931 - Kobelco SK75' 0.139s
2026-05-28 20:01:21,980 [41208] INFO svac.bids: bid lot=11008 bidder=91 max=349500 price=344500
2026-05-28 20:01:27,545 [41208] INFO svac.bids: bid lot=11203 bidder=3863 max=315500 price=315500
2026-05-28 20:01:32,990 [41210] ERROR svac: POST /lots/10885/bid failed: OperationalError: database is locked
2026-05-28 20:01:36,287 [41210] INFO svac.bids: bid lot=10885 bidder=2066 max=498000 price=503000
2026-05-28 20:01:41,303 [41208] INFO svac.mail: mail to=carl.rathbun793@example.com subject='Outbid: lot 939 - New Holland L218' 0.187s
2026-05-28 20:01:41,308 [41208] INFO svac.bids: bid lot=10885 bidder=1741 max=553000 price=513000
2026-05-28 20:01:42,726 [41209] INFO svac.mail: mail to=hope.jaquish813@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.230s
2026-05-28 20:01:42,733 [41209] INFO svac.bids: bid lot=11203 bidder=4036 max=340500 price=320500
2026-05-28 20:01:54,853 [41209] INFO svac.mail: mail to=sara.jaquish2505@example.com subject='Outbid: lot 926 - Skid steer bucket, 72 in' 0.150s
2026-05-28 20:01:54,864 [41209] INFO svac.bids: bid lot=10950 bidder=78 max=62500 price=61500
2026-05-28 20:02:03,662 [41210] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:02:06,272 [41209] INFO svac.bids: bid lot=11253 bidder=3417 max=41000 price=42000
2026-05-28 20:02:06,660 [41210] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:02:08,101 [41208] INFO svac.mail: mail to=mark.eastman1150@example.com subject='Outbid: lot 949 - Parts washer' 0.284s
2026-05-28 20:02:08,104 [41208] INFO svac.bids: bid lot=11253 bidder=3417 max=45000 price=43000
2026-05-28 20:02:08,678 [41208] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:02:08,781 [41207] ERROR svac: POST /lots/10776/bid failed: OperationalError: database is locked
2026-05-28 20:02:12,735 [41210] INFO svac.bids: bid lot=11203 bidder=1284 max=325500 price=330500
2026-05-28 20:02:12,890 [41207] ERROR svac: POST /lots/10776/bid failed: OperationalError: database is locked
2026-05-28 20:02:13,120 [41210] INFO svac.bids: bid lot=11203 bidder=1658 max=335500 price=340500
2026-05-28 20:02:13,334 [41207] INFO svac.mail: mail to=ivan.colwell1776@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.126s
2026-05-28 20:02:13,348 [41207] INFO svac.bids: bid lot=10776 bidder=2614 max=85000 price=85000
2026-05-28 20:02:21,477 [41210] INFO svac.mail: mail to=lena.jaquish2984@example.com subject='Outbid: lot 944 - 2009 International 4300' 0.190s
2026-05-28 20:02:21,483 [41210] INFO svac.bids: bid lot=10650 bidder=2727 max=343000 price=333000
2026-05-28 20:02:27,908 [41210] ERROR svac: POST /lots/11008/bid failed: OperationalError: database is locked
2026-05-28 20:02:29,399 [41210] INFO svac.mail: mail to=beth.jaquish4036@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.183s
2026-05-28 20:02:29,404 [41210] INFO svac.bids: bid lot=11203 bidder=813 max=350500 price=345500
2026-05-28 20:02:33,173 [41209] ERROR svac: POST /lots/11008/bid failed: OperationalError: database is locked
2026-05-28 20:02:36,061 [41209] ERROR svac: POST /lots/10950/bid failed: OperationalError: database is locked
2026-05-28 20:02:36,111 [41207] INFO svac.bids: bid lot=11008 bidder=4150 max=349500 price=349500
2026-05-28 20:02:37,760 [41207] ERROR svac: POST /lots/11631/bid failed: OperationalError: database is locked
2026-05-28 20:02:37,876 [41207] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:02:38,090 [41210] INFO svac.bids: bid lot=10885 bidder=793 max=543000 price=553000
2026-05-28 20:02:39,044 [41208] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:02:39,893 [41209] ERROR svac: POST /lots/10950/bid failed: OperationalError: database is locked
2026-05-28 20:02:43,602 [41209] INFO svac.bids: bid lot=11203 bidder=184 max=350500 price=350500
2026-05-28 20:02:44,380 [41207] INFO svac.mail: mail to=hope.jaquish813@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.170s
2026-05-28 20:02:44,385 [41207] INFO svac.bids: bid lot=11203 bidder=4036 max=360500 price=355500
2026-05-28 20:02:50,904 [41210] ERROR svac: POST /lots/11211/bid failed: OperationalError: database is locked
2026-05-28 20:02:51,824 [41210] ERROR svac: POST /lots/10885/bid failed: OperationalError: database is locked
2026-05-28 20:02:53,305 [41210] INFO svac.mail: mail to=todd.staring257@example.com subject='Outbid: lot 959 - Grapple rake' 0.184s
2026-05-28 20:02:53,312 [41210] INFO svac.bids: bid lot=11211 bidder=857 max=6000 price=6000
2026-05-28 20:03:11,070 [41207] ERROR svac: POST /lots/10530/bid failed: OperationalError: database is locked
2026-05-28 20:03:12,426 [41207] INFO svac.mail: mail to=beth.jaquish4036@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.214s
2026-05-28 20:03:12,431 [41207] INFO svac.bids: bid lot=11203 bidder=2057 max=380500 price=365500
2026-05-28 20:03:13,515 [41210] INFO svac.mail: mail to=otto.rathbun2560@example.com subject='Outbid: lot 930 - Deere 50G' 0.132s
2026-05-28 20:03:13,523 [41210] INFO svac.bids: bid lot=10530 bidder=234 max=1405500 price=1380500
2026-05-28 20:03:16,878 [41208] ERROR svac: POST /lots/10820/bid failed: OperationalError: database is locked
2026-05-28 20:03:20,958 [41210] ERROR svac: POST /lots/10820/bid failed: OperationalError: database is locked
2026-05-28 20:03:26,370 [41210] INFO svac.bids: bid lot=10820 bidder=2504 max=928500 price=938500
2026-05-28 20:03:30,981 [41208] INFO svac.bids: bid lot=11379 bidder=2481 max=24500 price=25500
2026-05-28 20:03:50,340 [41208] INFO svac.bids: bid lot=10776 bidder=2614 max=90000 price=85000
2026-05-28 20:03:51,300 [41207] INFO svac.bids: bid lot=11203 bidder=4036 max=380500 price=380500
2026-05-28 20:04:03,700 [41207] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:04:06,383 [41209] INFO svac.mail: mail to=lena.windecker2057@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.103s
2026-05-28 20:04:06,388 [41209] INFO svac.bids: bid lot=11203 bidder=3835 max=395500 price=385500
2026-05-28 20:04:09,147 [41208] ERROR svac: POST /lots/11172/bid failed: OperationalError: database is locked
2026-05-28 20:04:12,733 [41207] ERROR svac: POST /lots/10776/bid failed: OperationalError: database is locked
2026-05-28 20:04:19,427 [41209] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:04:23,392 [41210] ERROR svac: POST /lots/11203/bid failed: OperationalError: database is locked
2026-05-28 20:04:24,038 [41209] INFO svac.bids: bid lot=10547 bidder=1803 max=3000 price=2500
2026-05-28 20:04:25,706 [41208] INFO svac.bids: bid lot=11203 bidder=3863 max=390500 price=395500
2026-05-28 20:04:32,697 [41210] INFO svac.mail: mail to=sara.abbott3835@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.131s
2026-05-28 20:04:32,705 [41210] INFO svac.bids: bid lot=11203 bidder=3863 max=405500 price=400500
2026-05-28 20:04:41,507 [41208] INFO svac.bids: bid lot=11203 bidder=3828 max=405500 price=405500
2026-05-28 20:04:41,815 [41210] INFO svac.mail: mail to=sara.jaquish3863@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.200s
2026-05-28 20:04:41,825 [41210] INFO svac.bids: bid lot=11203 bidder=1658 max=415500 price=410500
2026-05-28 20:04:43,450 [41209] INFO svac.mail: mail to=glen.jaquish1658@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.192s
2026-05-28 20:04:43,458 [41209] INFO svac.bids: bid lot=11203 bidder=813 max=435500 price=420500
2026-05-28 20:04:45,571 [41208] INFO svac.mail: mail to=earl.loomis1741@example.com subject='Outbid: lot 939 - New Holland L218' 0.230s
2026-05-28 20:04:45,577 [41208] INFO svac.bids: bid lot=10885 bidder=793 max=603000 price=563000
2026-05-28 20:04:53,346 [41210] INFO svac.bids: bid lot=11203 bidder=3828 max=425500 price=430500
2026-05-28 20:04:57,869 [41210] ERROR svac: POST /lots/10776/bid failed: OperationalError: database is locked
2026-05-28 20:04:58,034 [41207] ERROR svac: POST /lots/11379/bid failed: OperationalError: database is locked
2026-05-28 20:05:00,410 [41209] INFO svac.mail: mail to=nora.dygert1397@example.com subject='Outbid: lot 956 - Pallet of block' 0.206s
2026-05-28 20:05:00,417 [41209] INFO svac.bids: bid lot=11379 bidder=2481 max=26500 price=26500
2026-05-28 20:05:02,667 [41210] INFO svac.mail: mail to=nora.dygert2614@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.223s
2026-05-28 20:05:02,677 [41210] INFO svac.bids: bid lot=10776 bidder=1776 max=92500 price=92500
2026-05-28 20:05:14,417 [41210] INFO svac.bids: bid lot=11203 bidder=3828 max=435500 price=435500
2026-05-28 20:05:16,660 [41210] INFO svac.mail: mail to=hope.jaquish813@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.214s
2026-05-28 20:05:16,667 [41210] INFO svac.bids: bid lot=11203 bidder=3595 max=450500 price=440500
2026-05-28 20:05:16,757 [41207] INFO svac.bids: bid lot=11203 bidder=1284 max=445500 price=450500
2026-05-28 20:05:17,458 [41209] INFO svac.mail: mail to=ivan.colwell1776@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.195s
2026-05-28 20:05:17,465 [41209] INFO svac.bids: bid lot=10776 bidder=1623 max=100000 price=95000
2026-05-28 20:05:21,451 [41207] INFO svac.mail: mail to=earl.ives3595@example.com subject='Outbid: lot 880 - Hydraulic breaker' 0.214s
2026-05-28 20:05:21,457 [41207] INFO svac.bids: bid lot=11203 bidder=3828 max=475500 price=455500
2026-05-28 20:05:24,378 [41207] INFO svac.mail: mail to=joan.hale1623@example.com subject='Outbid: lot 888 - Tanker, 3,000 gal' 0.274s
2026-05-28 20:05:24,388 [41207] INFO svac.bids: bid lot=10776 bidder=2221 max=102500 price=102500
2026-05-28 20:05:24,477 [41209] INFO svac.bids: bid lot=10650 bidder=2727 max=348500 price=333000
2026-05-28 20:05:25,881 [41208] ERROR svac: POST /lots/10820/bid failed: OperationalError: database is locked

… (the rest is in the original file)
```

## svac-web-8e41c7a.zip

[Open the file](inputs/svac-web-8e41c7a.zip) · ZIP archive, 33 KB

```
svac-web/CHANGELOG.md  (535 bytes)
svac-web/README.md  (1,249 bytes)
svac-web/requirements.txt  (49 bytes)
svac-web/wsgi.py  (1,166 bytes)
svac-web/app/__init__.py  (104 bytes)
svac-web/app/admin.py  (1,958 bytes)
svac-web/app/bidding.py  (3,377 bytes)
svac-web/app/catalog.py  (4,133 bytes)
svac-web/app/clock.py  (490 bytes)
svac-web/app/config.py  (1,189 bytes)
svac-web/app/db.py  (692 bytes)
svac-web/app/kit.py  (3,147 bytes)
svac-web/app/main.py  (5,867 bytes)
svac-web/app/notify.py  (1,172 bytes)
svac-web/app/pricing.py  (1,880 bytes)
svac-web/app/sessions.py  (2,235 bytes)
svac-web/app/static/catalog.js  (1,045 bytes)
svac-web/app/static/fonts.css  (368 bytes)
svac-web/app/static/lazy.js  (490 bytes)
svac-web/app/static/lot.js  (2,763 bytes)
svac-web/app/static/metrics.js  (1,239 bytes)
svac-web/app/static/site.css  (2,013 bytes)
svac-web/app/templates/account.html  (551 bytes)
svac-web/app/templates/base.html  (1,041 bytes)
svac-web/app/templates/home.html  (281 bytes)
svac-web/app/templates/lot.html  (2,871 bytes)
svac-web/app/templates/sale.html  (2,337 bytes)
svac-web/app/templates/signin.html  (465 bytes)
svac-web/db/schema.sql  (2,462 bytes)
svac-web/db/migrations/0013_resale_cert.sql  (63 bytes)
svac-web/db/migrations/0014_photo_updated_at.sql  (157 bytes)
svac-web/deploy/gunicorn.conf.py  (126 bytes)
svac-web/deploy/nginx.conf  (1,534 bytes)
svac-web/deploy/svac-web.service  (336 bytes)
svac-web/tests/__init__.py  (0 bytes)
svac-web/tests/base.py  (2,843 bytes)
svac-web/tests/test_site.py  (2,066 bytes)
svac-web/tools/bench.py  (1,486 bytes)
svac-web/tools/load_staging.py  (10,092 bytes)
svac-web/tools/replace_photo.py  (1,184 bytes)
```

## web1-metrics-20260528.csv

[Open the file](inputs/web1-metrics-20260528.csv) · CSV table, 2 KB

| minute | cpu\_pct | load1 | mem\_used\_mb | gunicorn\_workers | gunicorn\_busy | disk\_commits\_per\_s | disk\_commit\_ms\_avg | disk\_read\_mb\_s | net\_out\_mbit\_s |
|---|---|---|---|---|---|---|---|---|---|
| 2026-05-28 19:55 | 19.4 | 0.68 | 1292 | 4 | 0.7 | 35.5 | 7.8 | 0.5 | 18.5 |
| 2026-05-28 19:56 | 25.3 | 1.04 | 1327 | 4 | 0.8 | 36.5 | 7.7 | 0.4 | 18.3 |
| 2026-05-28 19:57 | 17.3 | 0.91 | 1313 | 4 | 0.9 | 37.6 | 7.7 | 0.2 | 15.1 |
| 2026-05-28 19:58 | 22.8 | 0.82 | 1294 | 4 | 1.0 | 38.2 | 7.9 | 0.1 | 16.8 |
| 2026-05-28 19:59 | 19.4 | 0.99 | 1324 | 4 | 0.9 | 39.1 | 7.8 | 0.4 | 15.4 |
| 2026-05-28 20:00 | 24.9 | 1.15 | 1298 | 4 | 1.1 | 40.5 | 7.9 | 0.2 | 19.1 |
| 2026-05-28 20:01 | 29.5 | 1.3 | 1309 | 4 | 1.3 | 42.3 | 7.9 | 0.5 | 15.3 |
| 2026-05-28 20:02 | 23.3 | 1.24 | 1307 | 4 | 1.4 | 44.5 | 7.9 | 0.3 | 20.2 |
| 2026-05-28 20:03 | 25.6 | 1.23 | 1293 | 4 | 1.4 | 45.9 | 7.8 | 0.5 | 20.4 |
| 2026-05-28 20:04 | 24.3 | 1.26 | 1300 | 4 | 1.7 | 47.9 | 7.8 | 0.3 | 17.1 |
| 2026-05-28 20:05 | 34.9 | 1.67 | 1306 | 4 | 2.1 | 51.8 | 7.9 | 0.1 | 18.2 |
| 2026-05-28 20:06 | 34.1 | 1.82 | 1308 | 4 | 2.3 | 57.3 | 7.8 | 0.3 | 18.0 |
| 2026-05-28 20:07 | 36.4 | 1.91 | 1308 | 4 | 2.6 | 63.2 | 7.8 | 0.3 | 20.3 |
| 2026-05-28 20:08 | 46.3 | 2.26 | 1301 | 4 | 3.0 | 71.6 | 7.9 | 0.3 | 21.3 |
| 2026-05-28 20:09 | 51.6 | 2.25 | 1291 | 4 | 3.6 | 84.6 | 7.9 | 0.5 | 23.7 |
| 2026-05-28 20:10 | 58.4 | 2.56 | 1309 | 4 | 4.0 | 90.4 | 7.8 | 0.5 | 26.0 |
| 2026-05-28 20:11 | 60.0 | 2.64 | 1327 | 4 | 4.0 | 93.8 | 7.8 | 0.5 | 28.6 |
| 2026-05-28 20:12 | 87.7 | 4.79 | 1556 | 8 | 7.6 | 97.4 | 7.8 | 0.3 | 31.5 |
| 2026-05-28 20:13 | 96 | 4.77 | 1555 | 8 | 8.0 | 97.3 | 7.8 | 0.3 | 33.9 |
| 2026-05-28 20:14 | 93.7 | 4.8 | 1568 | 8 | 8.0 | 98.5 | 7.8 | 0.4 | 38.7 |
| 2026-05-28 20:15 | 74.6 | 4.38 | 1560 | 8 | 8.0 | 97.6 | 7.9 | 0.2 | 36.5 |
| 2026-05-28 20:16 | 68.7 | 4.23 | 1553 | 8 | 8.0 | 96.5 | 7.9 | 0.1 | 35.6 |
| 2026-05-28 20:17 | 60.2 | 4.33 | 1561 | 8 | 8.0 | 99.0 | 7.8 | 0.4 | 37.0 |
| 2026-05-28 20:18 | 68.8 | 4.4 | 1542 | 8 | 8.0 | 98.2 | 7.8 | 0.6 | 38.7 |
| 2026-05-28 20:19 | 47.8 | 3.74 | 1568 | 8 | 8.0 | 99.6 | 7.8 | 0.3 | 35.2 |
| 2026-05-28 20:20 | 44.4 | 4.0 | 1567 | 8 | 8.0 | 100.5 | 7.8 | 0.2 | 33.9 |
| 2026-05-28 20:21 | 39.1 | 3.57 | 1574 | 8 | 8.0 | 99.2 | 7.8 | 0.2 | 33.4 |
| 2026-05-28 20:22 | 36.7 | 3.74 | 1540 | 8 | 8.0 | 98.9 | 7.8 | 0.6 | 30.8 |
| 2026-05-28 20:23 | 45.0 | 4.02 | 1572 | 8 | 8.0 | 97.8 | 7.9 | 0.2 | 30.4 |
| 2026-05-28 20:24 | 39.7 | 3.91 | 1552 | 8 | 8.0 | 100.8 | 7.8 | 0.3 | 31.3 |
| 2026-05-28 20:25 | 36.8 | 3.85 | 1540 | 8 | 8.0 | 101.4 | 7.8 | 0.4 | 29.3 |
| 2026-05-28 20:26 | 42.1 | 3.64 | 1565 | 8 | 8.0 | 99.6 | 7.8 | 0.4 | 30.1 |
| 2026-05-28 20:27 | 35.8 | 3.53 | 1577 | 8 | 8.0 | 100.5 | 7.8 | 0.2 | 25.0 |
| 2026-05-28 20:28 | 43.7 | 3.75 | 1544 | 8 | 8.0 | 101.9 | 7.8 | 0.4 | 24.7 |
| 2026-05-28 20:29 | 36.4 | 3.86 | 1568 | 8 | 8.0 | 99.9 | 7.8 | 0.6 | 24.4 |
| 2026-05-28 20:30 | 34.9 | 3.75 | 1552 | 8 | 8.0 | 101.1 | 7.8 | 0.4 | 26.1 |
| 2026-05-28 20:31 | 32.2 | 3.72 | 1542 | 8 | 8.0 | 101.4 | 7.8 | 0.3 | 25.3 |
| 2026-05-28 20:32 | 36.3 | 3.32 | 1558 | 8 | 7.1 | 94.5 | 7.8 | 0.4 | 23.7 |
| 2026-05-28 20:33 | 19.8 | 1.53 | 1547 | 8 | 2.6 | 64.3 | 7.9 | 0.4 | 24.9 |
