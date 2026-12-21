# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Online\_Bidding\_Terms\_OB-7.pdf

[Open the file](inputs/Online_Bidding_Terms_OB-7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Form OB-7, rev. 2/2026
Page 1
Online Bidding Terms
Lahontan Ring Auction Company  |  Form OB-7  |  In force for sales closing on or after March 1, 2026
1. Who these terms bind
1.1 These terms apply to every person who registers to bid online in a sale conducted by Lahontan Ring
Auction Company, 2240 Glendale Avenue, Sparks, Nevada ("the Company"). Registering is acceptance.
1.2 Sale-day announcements by the auctioneer take precedence over printed matter, except section 9.
2. Registration and deposit
2.1 Bidders must be 18 or older and must supply a government photo ID, a working telephone number and a
mailing address.
2.2 A refundable hold of $500 is placed on a payment card for sales classed as Equipment. The hold is released
within five business days after the sale if no lot is purchased.
2.3 The Company may decline or limit any registration.
3. Bidder numbers
3.1 A bidder number is personal. The registered bidder is responsible for every bid placed under it.
4. Inspection; as is, where is
4.1 Every lot is sold as is, where is, with all faults. Hours, weights, head counts and serial numbers are given as
supplied by the consignor.
4.2 Photographs are for identification. Bidders are expected to inspect at the yard on the posted preview days.
5. Reserves
5.1 Lots are unreserved unless marked R in the catalog.
6. Bid increments
6.1 Increments are: to $500, $10; to $2,500, $50; to $10,000, $100; to $50,000, $250; above $50,000, $500.
7. Maximum bids
7.1 A bidder may leave a maximum. The system bids for the bidder up to that amount in the increments of
section 6.
7.2 A bidder's maximum is confidential. The Company will not show or disclose it to any other bidder, to the
consignor or to the floor before the lot is sold.
8. Tie bids
8.1 Between equal bids, the earlier received by the server prevails.
9. Closing of online lots
9.1 Lots close in catalog order at the times shown on the sale page.
9.2 A bid received in the last three minutes before a lot closes extends that lot by three minutes from the time
of the bid. Extensions repeat until three minutes pass without a bid.

--- page 2 of 2 ---
Form OB-7, rev. 2/2026
Page 2
9.3 From ten minutes before a lot's scheduled close until it closes, including any extension, the sale page will
refresh the high bid and time remaining for that lot at least once every five seconds.
9.4 If the Company's systems fail to meet 9.3 for longer than ten consecutive minutes, the Company may
reopen any lot that closed in that time, and will do so at the written request of the consignor made within two
business days.
9.5 The Company is not answerable for failures of a bidder's own equipment or connection.
10. Buyer's premium and tax
10.1 A buyer's premium of 10 percent applies to the first $10,000 of each lot and 3 percent above that.
10.2 Nevada sales tax is charged at the rate for the place of delivery unless a resale or farm exemption is on
file before removal.
11. Payment
11.1 Payment is due by 5:00 PM on the second business day after the sale, by wire, cashier's check or ACH.
Cards are accepted to $2,500.
12. Removal
12.1 Lots must be removed within ten calendar days. Storage after that is $25 per lot per day. Livestock must
be removed or placed on feed on the day of sale.
13. Titles
13.1 Titles are mailed within 21 days after payment clears.
14. Default
14.1 If a buyer defaults the Company may resell the lot and recover the deficiency, the costs of resale and the
premium.
15. Disputes
15.1 These terms are governed by the laws of Nevada. Venue is Washoe County.
```

## Technical\_Baseline\_Sept\_2025.docx

[Open the file](inputs/Technical_Baseline_Sept_2025.docx) · Word document, 35 KB

September 2025. Prepared by Tunde Edwards for Susan Phillips, October 9, 2025. Rev. 1.

#### 1. How to read this

- All times Pacific.

- GB is 1,000,000,000 bytes. Mbps is 1,000,000 bits per second.

- Peaks are the highest 5-minute average unless it says otherwise.

- Figures are for the calendar month, all traffic, with the sale of September 20, 2025 (No. 2514: 512 lots, 771 registered online) as the busy day.

#### 2. Server load

| Measure            | Figure              | Source           |
|--------------------|---------------------|------------------|
| Web server         | web01, 2 vCPU, 8 GB | AWS console      |
| Average CPU, month | 6%                  | CloudWatch       |
| Peak CPU, sale day | 42% at 11:40 AM     | CloudWatch       |
| Memory, highest    | 55%                 | CloudWatch agent |

The server ran at less than half of capacity on the busiest day. No change needed.

#### 3. Bandwidth

| Measure                      | Figure                         | Source                  |
|------------------------------|--------------------------------|-------------------------|
| Delivered to visitors, month | 934 GB                         | CDN report              |
| Busiest hour                 | 94 Mbps, catalog email evening | CDN report              |
| Cache hit ratio              | 66% of requests                | CDN report              |
| First page, typical          | 6.1 MB                         | Browser tools, one load |

#### 4. Database performance

| Measure              | Figure                                | Source         |
|----------------------|---------------------------------------|----------------|
| Instance             | ring-prod, 2 vCPU, 8 GB               | AWS console    |
| Peak CPU, sale day   | 31%                                   | CloudWatch     |
| Slowest query        | Hourly commission report, 6.1 seconds | Slow query log |
| Connections, highest | 22                                    | CloudWatch     |

Every entry in the slow query log is the commission report or a back-office export.

#### 5. Browsers and devices

| Device  | Share of sessions |
|---------|-------------------|
| Desktop | 58%               |
| Mobile  | 38%               |
| Tablet  | 4%                |

| Browser | Share of sessions |
|---------|-------------------|
| Chrome  | 47%               |
| Safari  | 37%               |
| Edge    | 9%                |
| Firefox | 3%                |
| Other   | 4%                |

#### 6. Supported browsers

We support the current and previous major version of Chrome, Safari, Edge and Firefox, and any other browser version with at least 2% of sessions in the month. Anything else gets no testing. Tablets are tested on one iPad.

## access.log-20260919T19.gz

[Open the file](inputs/access.log-20260919T19.gz) · GZ file, 1.9 MB

GZ file (1,991 KB).

## cdn\_hourly\_by\_behavior\_202609.csv

[Open the file](inputs/cdn_hourly_by_behavior_202609.csv) · CSV table, 163 KB

| hour\_utc | behavior | requests | hits | misses | bytes\_to\_viewers | bytes\_from\_origin | status\_4xx | status\_5xx |
|---|---|---|---|---|---|---|---|---|
| 2026-09-01T07:00Z | /api/\* | 41 | 0 | 41 | 68031 | 68031 | 0 | 0 |
| 2026-09-01T07:00Z | /media/\* | 334 | 311 | 23 | 144021660 | 9851336 | 0 | 0 |
| 2026-09-01T07:00Z | /assets/\* | 240 | 237 | 3 | 27869167 | 348364 | 0 | 0 |
| 2026-09-01T07:00Z | default | 94 | 0 | 94 | 1864968 | 1864968 | 0 | 0 |
| 2026-09-01T08:00Z | /api/\* | 17 | 0 | 17 | 22785 | 22785 | 0 | 0 |
| 2026-09-01T08:00Z | /media/\* | 195 | 182 | 13 | 83265505 | 5274200 | 0 | 0 |
| 2026-09-01T08:00Z | /assets/\* | 191 | 189 | 2 | 22147261 | 231908 | 0 | 0 |
| 2026-09-01T08:00Z | default | 90 | 0 | 90 | 1790638 | 1790638 | 0 | 0 |
| 2026-09-01T09:00Z | /api/\* | 13 | 0 | 13 | 20802 | 20802 | 0 | 0 |
| 2026-09-01T09:00Z | /media/\* | 150 | 144 | 6 | 64935123 | 2390611 | 0 | 0 |
| 2026-09-01T09:00Z | /assets/\* | 172 | 169 | 3 | 20955105 | 365496 | 0 | 0 |
| 2026-09-01T09:00Z | default | 68 | 0 | 68 | 1333382 | 1333382 | 0 | 0 |
| 2026-09-01T10:00Z | /api/\* | 16 | 0 | 16 | 28148 | 28148 | 0 | 0 |
| 2026-09-01T10:00Z | /media/\* | 162 | 152 | 10 | 67379540 | 4009032 | 0 | 0 |
| 2026-09-01T10:00Z | /assets/\* | 205 | 204 | 1 | 24266488 | 118373 | 0 | 0 |
| 2026-09-01T10:00Z | default | 82 | 0 | 82 | 1627408 | 1627408 | 0 | 0 |
| 2026-09-01T11:00Z | /api/\* | 32 | 0 | 32 | 45312 | 45312 | 0 | 0 |
| 2026-09-01T11:00Z | /media/\* | 230 | 219 | 11 | 97502505 | 4542926 | 0 | 0 |
| 2026-09-01T11:00Z | /assets/\* | 197 | 195 | 2 | 23139882 | 234922 | 0 | 0 |
| 2026-09-01T11:00Z | default | 88 | 0 | 88 | 1743712 | 1743712 | 0 | 0 |
| 2026-09-01T12:00Z | /api/\* | 87 | 0 | 87 | 139945 | 139945 | 0 | 0 |
| 2026-09-01T12:00Z | /media/\* | 801 | 747 | 54 | 351136904 | 23975481 | 1 | 0 |
| 2026-09-01T12:00Z | /assets/\* | 269 | 266 | 3 | 32107627 | 358077 | 0 | 0 |
| 2026-09-01T12:00Z | default | 124 | 0 | 124 | 2444414 | 2444414 | 2 | 0 |
| 2026-09-01T13:00Z | /api/\* | 209 | 0 | 209 | 349442 | 349442 | 0 | 0 |
| 2026-09-01T13:00Z | /media/\* | 1766 | 1674 | 92 | 736190447 | 39518571 | 2 | 0 |
| 2026-09-01T13:00Z | /assets/\* | 414 | 411 | 3 | 47667426 | 345416 | 0 | 0 |
| 2026-09-01T13:00Z | default | 189 | 0 | 189 | 3737184 | 3737184 | 3 | 0 |
| 2026-09-01T14:00Z | /api/\* | 267 | 0 | 267 | 443469 | 443469 | 0 | 0 |
| 2026-09-01T14:00Z | /media/\* | 2666 | 2552 | 114 | 1127092319 | 48994357 | 1 | 0 |
| 2026-09-01T14:00Z | /assets/\* | 652 | 644 | 8 | 74966946 | 919839 | 0 | 0 |
| 2026-09-01T14:00Z | default | 253 | 0 | 253 | 4984138 | 4984138 | 5 | 0 |
| 2026-09-01T15:00Z | /api/\* | 322 | 0 | 322 | 532493 | 532493 | 1 | 0 |
| 2026-09-01T15:00Z | /media/\* | 2976 | 2866 | 110 | 1247374300 | 47573732 | 4 | 0 |
| 2026-09-01T15:00Z | /assets/\* | 662 | 659 | 3 | 80435207 | 364510 | 0 | 0 |
| 2026-09-01T15:00Z | default | 303 | 0 | 303 | 6014941 | 6014941 | 4 | 0 |
| 2026-09-01T16:00Z | /api/\* | 311 | 0 | 311 | 513906 | 513906 | 0 | 0 |
| 2026-09-01T16:00Z | /media/\* | 3257 | 3057 | 200 | 1347983666 | 83688323 | 0 | 0 |
| 2026-09-01T16:00Z | /assets/\* | 676 | 670 | 6 | 79497701 | 705600 | 0 | 0 |
| 2026-09-01T16:00Z | default | 316 | 0 | 316 | 6274369 | 6274369 | 0 | 0 |
| 2026-09-01T17:00Z | /api/\* | 295 | 0 | 295 | 478908 | 478908 | 0 | 0 |
| 2026-09-01T17:00Z | /media/\* | 3168 | 3028 | 140 | 1319089045 | 59396402 | 3 | 0 |
| 2026-09-01T17:00Z | /assets/\* | 700 | 695 | 5 | 90010462 | 642931 | 0 | 0 |
| 2026-09-01T17:00Z | default | 327 | 0 | 327 | 6455559 | 6455559 | 2 | 0 |
| 2026-09-01T18:00Z | /api/\* | 299 | 0 | 299 | 491018 | 491018 | 0 | 0 |
| 2026-09-01T18:00Z | /media/\* | 3041 | 2868 | 173 | 1230191168 | 69910482 | 3 | 0 |
| 2026-09-01T18:00Z | /assets/\* | 710 | 702 | 8 | 86576884 | 975514 | 0 | 0 |
| 2026-09-01T18:00Z | default | 307 | 0 | 307 | 6107735 | 6107735 | 4 | 0 |
| 2026-09-01T19:00Z | /api/\* | 301 | 0 | 301 | 494493 | 494493 | 1 | 0 |
| 2026-09-01T19:00Z | /media/\* | 3085 | 2938 | 147 | 1264274547 | 62844692 | 3 | 0 |
| 2026-09-01T19:00Z | /assets/\* | 737 | 730 | 7 | 88725501 | 842711 | 0 | 0 |
| 2026-09-01T19:00Z | default | 309 | 0 | 309 | 6091408 | 6091408 | 4 | 0 |
| 2026-09-01T20:00Z | /api/\* | 300 | 0 | 300 | 489065 | 489065 | 0 | 0 |
| 2026-09-01T20:00Z | /media/\* | 2901 | 2700 | 201 | 1267544512 | 89834995 | 6 | 0 |
| 2026-09-01T20:00Z | /assets/\* | 711 | 708 | 3 | 82063530 | 346259 | 0 | 0 |
| 2026-09-01T20:00Z | default | 278 | 0 | 278 | 5481107 | 5481107 | 4 | 0 |
| 2026-09-01T21:00Z | /api/\* | 266 | 0 | 266 | 439932 | 439932 | 0 | 0 |
| 2026-09-01T21:00Z | /media/\* | 2709 | 2504 | 205 | 1107319261 | 87562084 | 3 | 0 |
| 2026-09-01T21:00Z | /assets/\* | 632 | 627 | 5 | 74425695 | 588810 | 0 | 0 |

… (2,821 more rows in the original file)

## client\_sessions\_202609.xlsx

[Open the file](inputs/client_sessions_202609.xlsx) · Excel workbook, 1.2 MB

**Sheet: About**

| Client sessions, lahontanring.com, September 2026 |   |
|---|---|
| Pulled from ring-prod.client\_sessions by M. Hudson, 10/12/2026. One row per session start; the page script writes the row after the landing page finishes loading. |   |
| Field | Meaning |
| session\_id | Sequential |
| started\_at\_pt | Pacific time |
| device\_type, os, os\_version, browser, browser\_version | Parsed from the user-agent string when the row is written (ua-parser). Browser versions: major only, except Safari. |
| screen | screen.width x screen.height, CSS pixels |
| effective\_type, downlink\_mbps | navigator.connection.effectiveType and .downlink at load. Blank = nothing returned. |
| landing\_kb | Bytes transferred for the first page, images included, /1000 |
| landing\_load\_ms | navigationStart to load event |
| ttfb\_ms | Time to first byte, first page |
| bidder\_ref | Bidder number if signed in during the session; blank = guest |
| bids\_placed | Bids accepted in the session |

**Sheet: sessions**

| session\_id | started\_at\_pt | device\_type | os | os\_version | browser | browser\_version | screen | effective\_type | downlink\_mbps | landing\_kb | landing\_load\_ms | ttfb\_ms | bidder\_ref | bids\_placed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 884213 | 2026-09-01 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7228 | 1409 | 138 |   | 0 |
| 884214 | 2026-09-01 00:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7460 | 1354 | 148 |   | 0 |
| 884215 | 2026-09-01 00:18 | desktop | Windows | 10 | Edge | 152 | 1536x864 | 4g | 1.65 | 5973 | 5571 | 135 |   | 0 |
| 884216 | 2026-09-01 00:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7339 | 1500 | 164 |   | 0 |
| 884217 | 2026-09-01 00:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7338 | 1547 | 112 |   | 0 |
| 884218 | 2026-09-01 01:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7312 | 1424 | 145 |   | 0 |
| 884219 | 2026-09-01 01:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7316 | 1459 | 152 |   | 0 |
| 884220 | 2026-09-01 01:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7313 | 1587 | 151 |   | 0 |
| 884221 | 2026-09-01 01:33 | mobile | iOS | 18.7 | Facebook in-app | 528 | 393x852 |   |   | 7620 | 6337 | 424 |   | 0 |
| 884222 | 2026-09-01 01:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7320 | 1552 | 166 |   | 0 |
| 884223 | 2026-09-01 01:58 | mobile | iOS | 18.7 | Safari | 26.4 | 390x844 |   |   | 6999 | 5928 | 405 |   | 0 |
| 884224 | 2026-09-01 02:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7298 | 1671 | 116 |   | 0 |
| 884225 | 2026-09-01 02:14 | desktop | macOS | 10.15.7 | Safari | 18.6 | 810x1080 |   |   | 7570 | 2379 | 298 | B-10841 | 3 |
| 884226 | 2026-09-01 02:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7259 | 1371 | 166 |   | 0 |
| 884227 | 2026-09-01 02:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7230 | 1571 | 112 |   | 0 |
| 884228 | 2026-09-01 02:40 | mobile | iOS | 18.7 | Safari | 26.4 | 402x874 |   |   | 15420 | 6359 | 349 | B-10223 | 3 |
| 884229 | 2026-09-01 02:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7327 | 1420 | 123 |   | 0 |
| 884230 | 2026-09-01 02:48 | mobile | iOS | 18.7 | Safari | 26.4 | 440x956 |   |   | 8226 | 8125 | 351 | B-12724 | 1 |
| 884231 | 2026-09-01 03:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7295 | 1476 | 144 |   | 0 |
| 884232 | 2026-09-01 03:07 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 7525 | 6022 | 156 |   | 0 |
| 884233 | 2026-09-01 03:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7444 | 1536 | 192 |   | 0 |
| 884234 | 2026-09-01 03:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7366 | 1276 | 151 |   | 0 |
| 884235 | 2026-09-01 03:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7345 | 1482 | 171 |   | 0 |
| 884236 | 2026-09-01 04:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7374 | 1529 | 170 |   | 0 |
| 884237 | 2026-09-01 04:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7378 | 1585 | 182 |   | 0 |
| 884238 | 2026-09-01 04:21 | mobile | iOS | 18.7 | Safari | 26.5 | 393x852 |   |   | 8521 | 4968 | 273 |   | 0 |
| 884239 | 2026-09-01 04:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7368 | 1575 | 127 |   | 0 |
| 884240 | 2026-09-01 04:41 | desktop | Windows | 10 | Chrome | 152 | 1920x1080 | 4g | 9.7 | 10191 | 1911 | 377 | B-12299 | 3 |
| 884241 | 2026-09-01 04:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7392 | 1504 | 138 |   | 0 |
| 884242 | 2026-09-01 04:58 | tablet | iPadOS | 16.7 | Chrome | 147 | 820x1180 |   |   | 5997 | 15373 | 547 | B-11924 | 1 |
| 884243 | 2026-09-01 05:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7452 | 1468 | 144 |   | 0 |
| 884244 | 2026-09-01 05:13 | desktop | Windows | 10 | Chrome | 152 | 1536x864 | 4g | 8.75 | 4908 | 4950 | 271 |   | 0 |
| 884245 | 2026-09-01 05:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7328 | 1525 | 159 |   | 0 |
| 884246 | 2026-09-01 05:26 | mobile | iOS | 18.7 | Safari | 26.4 | 390x844 |   |   | 7691 | 3115 | 178 |   | 0 |
| 884247 | 2026-09-01 05:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7309 | 1384 | 122 |   | 0 |
| 884248 | 2026-09-01 05:33 | mobile | Android | 10 | Chrome | 152 | 412x915 | 3g | 0.65 | 5467 | 24032 | 549 |   | 0 |
| 884249 | 2026-09-01 05:43 | mobile | Android | 10 | Chrome | 153 | 384x832 | 4g | 5.35 | 8652 | 6223 | 491 |   | 0 |
| 884250 | 2026-09-01 05:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7254 | 1486 | 137 |   | 0 |
| 884251 | 2026-09-01 05:52 | desktop | macOS | 10.15.7 | Safari | 18.6 | 810x1080 |   |   | 9839 | 5524 | 277 | B-10835 | 8 |
| 884252 | 2026-09-01 06:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7413 | 1326 | 138 |   | 0 |
| 884253 | 2026-09-01 06:02 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 9363 | 3414 | 310 |   | 0 |
| 884254 | 2026-09-01 06:04 | mobile | Android | 10 | Chrome | 152 | 360x800 | 4g | 8.25 | 11515 | 5544 | 320 |   | 0 |
| 884255 | 2026-09-01 06:09 | mobile | iOS | 18.7 | Safari | 26.4 | 375x812 |   |   | 5292 | 13356 | 410 |   | 0 |
| 884256 | 2026-09-01 06:10 | tablet | Android | 10 | Chrome | 153 | 800x1280 | 4g | 4.55 | 9937 | 17296 | 484 |   | 0 |
| 884257 | 2026-09-01 06:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7483 | 1607 | 153 |   | 0 |
| 884258 | 2026-09-01 06:30 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7227 | 1460 | 187 |   | 0 |
| 884259 | 2026-09-01 06:38 | desktop | macOS | 10.15.7 | Safari | 26.4 | 820x1180 |   |   | 8184 | 4700 | 389 | B-12006 | 16 |
| 884260 | 2026-09-01 06:39 | desktop | Windows | 10 | Chrome | 152 | 1920x1080 | 4g | 2.3 | 8019 | 3343 | 525 | B-12410 | 4 |
| 884261 | 2026-09-01 06:45 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7349 | 1448 | 147 |   | 0 |
| 884262 | 2026-09-01 06:45 | mobile | Android | 14 | Facebook in-app | 528 | 384x832 | 4g | 10 | 7055 | 8576 | 364 |   | 0 |
| 884263 | 2026-09-01 06:47 | desktop | macOS | 10.15.7 | Safari | 26.5 | 1920x1080 |   |   | 6940 | 2891 | 441 |   | 0 |
| 884264 | 2026-09-01 06:53 | desktop | Windows | 10 | Edge | 152 | 1536x864 | 4g | 10 | 8260 | 2961 | 231 |   | 0 |
| 884265 | 2026-09-01 06:57 | desktop | Windows | 10 | Edge | 152 | 2560x1440 | 4g | 8.9 | 8186 | 4416 | 486 | B-12947 | 0 |
| 884266 | 2026-09-01 06:58 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 11325 | 15164 | 192 | B-12047 | 1 |
| 884267 | 2026-09-01 07:00 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7214 | 1348 | 128 |   | 0 |
| 884268 | 2026-09-01 07:07 | desktop | macOS | 10.15.7 | Safari | 26.5 | 1512x982 |   |   | 7466 | 8757 | 901 | B-13086 | 6 |
| 884269 | 2026-09-01 07:15 | desktop | Linux |   | Chrome | 151 | 800x600 | 4g | 10 | 7180 | 1342 | 160 |   | 0 |
| 884270 | 2026-09-01 07:20 | desktop | Windows | 10 | Edge | 152 | 1280x720 | 3g | 0.55 | 12449 | 3995 | 421 | B-13581 | 2 |
| 884271 | 2026-09-01 07:20 | mobile | iOS | 18.6 | Safari | 18.6 | 393x852 |   |   | 5584 | 16764 | 429 |   | 0 |

… (18,421 more rows in the original file)

## cloudwatch\_rds\_ring-prod\_202609.csv

[Open the file](inputs/cloudwatch_rds_ring-prod_202609.csv) · CSV table, 382 KB

| timestamp\_utc | CPUUtilization\_avg\_pct | DatabaseConnections | ReadIOPS | WriteIOPS | FreeableMemory\_MB | ReadLatency\_ms |
|---|---|---|---|---|---|---|
| 2026-09-01T07:00:00Z | 2.6 | 5 | 1.5 | 4.3 | 3042 | 0.63 |
| 2026-09-01T07:05:00Z | 3.9 | 5 | 0.9 | 7.5 | 3055 | 0.59 |
| 2026-09-01T07:10:00Z | 2.5 | 4 | 1.3 | 6.6 | 3079 | 0.74 |
| 2026-09-01T07:15:00Z | 2.6 | 5 | 0.8 | 5.6 | 3064 | 0.68 |
| 2026-09-01T07:20:00Z | 2.5 | 4 | 0.5 | 7.5 | 3071 | 0.67 |
| 2026-09-01T07:25:00Z | 2.5 | 5 | 2.2 | 5.3 | 3055 | 0.6 |
| 2026-09-01T07:30:00Z | 2.5 | 6 | 1.0 | 6.8 | 3062 | 0.57 |
| 2026-09-01T07:35:00Z | 2.5 | 6 | 0.4 | 5.2 | 3053 | 0.56 |
| 2026-09-01T07:40:00Z | 2.6 | 4 | 2.8 | 5.6 | 3051 | 0.65 |
| 2026-09-01T07:45:00Z | 2.6 | 4 | 0.3 | 7.5 | 3084 | 0.62 |
| 2026-09-01T07:50:00Z | 2.5 | 6 | 0.4 | 5.6 | 3062 | 0.6 |
| 2026-09-01T07:55:00Z | 2.5 | 6 | 0.5 | 5.6 | 3046 | 0.66 |
| 2026-09-01T08:00:00Z | 2.5 | 5 | 0.2 | 7.1 | 3077 | 0.69 |
| 2026-09-01T08:05:00Z | 4.0 | 4 | 1.5 | 7.7 | 3081 | 0.62 |
| 2026-09-01T08:10:00Z | 2.5 | 5 | 0.9 | 8.3 | 3064 | 0.5 |
| 2026-09-01T08:15:00Z | 2.6 | 5 | 1.7 | 4.2 | 3051 | 0.59 |
| 2026-09-01T08:20:00Z | 2.5 | 4 | 0.7 | 5.4 | 3046 | 0.65 |
| 2026-09-01T08:25:00Z | 2.5 | 4 | 1.4 | 7.3 | 3053 | 0.57 |
| 2026-09-01T08:30:00Z | 2.5 | 5 | 0.8 | 6.7 | 3056 | 0.66 |
| 2026-09-01T08:35:00Z | 2.5 | 5 | 1.3 | 7.7 | 3068 | 0.55 |
| 2026-09-01T08:40:00Z | 2.5 | 6 | 0.9 | 5.8 | 3049 | 0.64 |
| 2026-09-01T08:45:00Z | 2.5 | 5 | 0.8 | 5.3 | 3059 | 0.69 |
| 2026-09-01T08:50:00Z | 2.5 | 4 | 2.1 | 7.3 | 3074 | 0.57 |
| 2026-09-01T08:55:00Z | 2.6 | 5 | 0.4 | 8.4 | 3065 | 0.69 |
| 2026-09-01T09:00:00Z | 2.5 | 5 | 3.8 | 7.0 | 3050 | 0.62 |
| 2026-09-01T09:05:00Z | 3.9 | 6 | 1.4 | 5.2 | 3047 | 0.72 |
| 2026-09-01T09:10:00Z | 2.5 | 4 | 2.0 | 7.1 | 3091 | 0.52 |
| 2026-09-01T09:15:00Z | 2.6 | 5 | 0.4 | 5.0 | 3077 | 0.69 |
| 2026-09-01T09:20:00Z | 2.6 | 4 | 0.4 | 6.1 | 3068 | 0.64 |
| 2026-09-01T09:25:00Z | 2.5 | 6 | 2.7 | 6.6 | 3056 | 0.68 |
| 2026-09-01T09:30:00Z | 2.5 | 6 | 0.6 | 5.7 | 3035 | 0.66 |
| 2026-09-01T09:35:00Z | 2.5 | 5 | 2.8 | 5.9 | 3055 | 0.62 |
| 2026-09-01T09:40:00Z | 2.5 | 5 | 1.6 | 5.8 | 3084 | 0.63 |
| 2026-09-01T09:45:00Z | 2.5 | 6 | 0.4 | 6.9 | 3047 | 0.62 |
| 2026-09-01T09:50:00Z | 2.5 | 6 | 1.0 | 6.6 | 3053 | 0.56 |
| 2026-09-01T09:55:00Z | 2.5 | 5 | 1.4 | 8.0 | 3077 | 0.56 |
| 2026-09-01T10:00:00Z | 20.0 | 5 | 411.5 | 7.5 | 3071 | 0.59 |
| 2026-09-01T10:05:00Z | 21.1 | 6 | 411.1 | 6.0 | 3080 | 0.69 |
| 2026-09-01T10:10:00Z | 20.0 | 5 | 410.4 | 7.1 | 3040 | 0.66 |
| 2026-09-01T10:15:00Z | 20.2 | 5 | 411.3 | 5.7 | 3050 | 0.76 |
| 2026-09-01T10:20:00Z | 20.3 | 5 | 410.3 | 7.6 | 3060 | 0.7 |
| 2026-09-01T10:25:00Z | 2.5 | 5 | 0.7 | 8.2 | 3070 | 0.64 |
| 2026-09-01T10:30:00Z | 2.6 | 5 | 1.6 | 7.6 | 3074 | 0.64 |
| 2026-09-01T10:35:00Z | 2.6 | 4 | 1.9 | 6.5 | 3082 | 0.63 |
| 2026-09-01T10:40:00Z | 2.6 | 5 | 3.4 | 7.1 | 3062 | 0.65 |
| 2026-09-01T10:45:00Z | 2.6 | 5 | 0.4 | 6.6 | 3054 | 0.64 |
| 2026-09-01T10:50:00Z | 2.5 | 5 | 1.4 | 7.2 | 3053 | 0.64 |
| 2026-09-01T10:55:00Z | 2.5 | 5 | 0.8 | 7.0 | 3075 | 0.66 |
| 2026-09-01T11:00:00Z | 2.5 | 4 | 2.3 | 7.4 | 3063 | 0.65 |
| 2026-09-01T11:05:00Z | 4.0 | 4 | 0.9 | 6.1 | 3064 | 0.53 |
| 2026-09-01T11:10:00Z | 2.6 | 5 | 1.4 | 7.6 | 3057 | 0.61 |
| 2026-09-01T11:15:00Z | 2.6 | 6 | 1.2 | 7.0 | 3046 | 0.64 |
| 2026-09-01T11:20:00Z | 2.5 | 5 | 3.4 | 9.4 | 3065 | 0.56 |
| 2026-09-01T11:25:00Z | 2.6 | 4 | 2.1 | 5.2 | 3075 | 0.6 |
| 2026-09-01T11:30:00Z | 2.6 | 6 | 1.2 | 4.6 | 3066 | 0.68 |
| 2026-09-01T11:35:00Z | 2.5 | 5 | 1.7 | 5.9 | 3067 | 0.56 |
| 2026-09-01T11:40:00Z | 2.6 | 4 | 2.2 | 6.6 | 3076 | 0.63 |
| 2026-09-01T11:45:00Z | 2.5 | 6 | 0.7 | 4.6 | 3081 | 0.61 |
| 2026-09-01T11:50:00Z | 2.5 | 5 | 0.8 | 6.6 | 3060 | 0.64 |

… (8,581 more rows in the original file)

## cloudwatch\_web01\_202609.csv

[Open the file](inputs/cloudwatch_web01_202609.csv) · CSV table, 474 KB

| timestamp\_utc | CPUUtilization\_avg\_pct | CPUCreditBalance | load1 | mem\_used\_pct | NetworkIn\_bytes | NetworkOut\_bytes |
|---|---|---|---|---|---|---|
| 2026-09-01T07:00:00Z | 2.6 | 864.0 | 0.09 | 43.4 | 997405 | 728186 |
| 2026-09-01T07:05:00Z | 2.7 | 864.0 | 0.09 | 44.0 | 960816 | 808133 |
| 2026-09-01T07:10:00Z | 2.7 | 864.0 | 0.09 | 43.8 | 1004024 | 744119 |
| 2026-09-01T07:15:00Z | 2.6 | 864.0 | 0.08 | 44.1 | 1045206 | 765517 |
| 2026-09-01T07:20:00Z | 2.7 | 864.0 | 0.09 | 43.9 | 1011641 | 739079 |
| 2026-09-01T07:25:00Z | 2.7 | 864.0 | 0.09 | 44.4 | 1056790 | 752522 |
| 2026-09-01T07:30:00Z | 2.7 | 864.0 | 0.09 | 43.6 | 998980 | 890308 |
| 2026-09-01T07:35:00Z | 2.6 | 864.0 | 0.1 | 44.4 | 1048568 | 829131 |
| 2026-09-01T07:40:00Z | 2.6 | 864.0 | 0.08 | 44.4 | 982616 | 729774 |
| 2026-09-01T07:45:00Z | 2.6 | 864.0 | 0.1 | 44.5 | 935221 | 744644 |
| 2026-09-01T07:50:00Z | 2.6 | 864.0 | 0.09 | 44.2 | 1038015 | 748259 |
| 2026-09-01T07:55:00Z | 2.7 | 864.0 | 0.08 | 44.8 | 988650 | 703086 |
| 2026-09-01T08:00:00Z | 2.7 | 864.0 | 0.09 | 44.3 | 1027473 | 766160 |
| 2026-09-01T08:05:00Z | 2.7 | 864.0 | 0.08 | 44.2 | 997959 | 745033 |
| 2026-09-01T08:10:00Z | 2.6 | 864.0 | 0.09 | 43.5 | 1059875 | 760283 |
| 2026-09-01T08:15:00Z | 2.6 | 864.0 | 0.1 | 44.9 | 1029417 | 717121 |
| 2026-09-01T08:20:00Z | 2.6 | 864.0 | 0.08 | 43.7 | 1056987 | 784021 |
| 2026-09-01T08:25:00Z | 2.6 | 864.0 | 0.08 | 44.1 | 1021075 | 742263 |
| 2026-09-01T08:30:00Z | 2.7 | 864.0 | 0.09 | 44.1 | 1035357 | 830524 |
| 2026-09-01T08:35:00Z | 2.7 | 864.0 | 0.08 | 44.6 | 1049402 | 748064 |
| 2026-09-01T08:40:00Z | 2.7 | 864.0 | 0.09 | 43.9 | 1070648 | 794968 |
| 2026-09-01T08:45:00Z | 2.7 | 864.0 | 0.1 | 44.1 | 969597 | 681335 |
| 2026-09-01T08:50:00Z | 2.6 | 864.0 | 0.08 | 43.7 | 1014911 | 704489 |
| 2026-09-01T08:55:00Z | 2.7 | 864.0 | 0.09 | 43.9 | 1029524 | 783837 |
| 2026-09-01T09:00:00Z | 2.6 | 864.0 | 0.1 | 44.5 | 1070809 | 720102 |
| 2026-09-01T09:05:00Z | 2.6 | 864.0 | 0.08 | 44.1 | 921719 | 747473 |
| 2026-09-01T09:10:00Z | 2.7 | 864.0 | 0.1 | 43.4 | 935269 | 648883 |
| 2026-09-01T09:15:00Z | 2.7 | 864.0 | 0.08 | 44.4 | 1012807 | 810311 |
| 2026-09-01T09:20:00Z | 2.7 | 864.0 | 0.09 | 43.9 | 1046996 | 711171 |
| 2026-09-01T09:25:00Z | 2.7 | 864.0 | 0.1 | 45.2 | 961608 | 677020 |
| 2026-09-01T09:30:00Z | 2.6 | 864.0 | 0.08 | 43.5 | 1062296 | 676442 |
| 2026-09-01T09:35:00Z | 2.6 | 864.0 | 0.1 | 44.1 | 959031 | 733735 |
| 2026-09-01T09:40:00Z | 2.6 | 864.0 | 0.08 | 44.5 | 925185 | 690708 |
| 2026-09-01T09:45:00Z | 2.6 | 864.0 | 0.09 | 43.8 | 1104941 | 709447 |
| 2026-09-01T09:50:00Z | 2.7 | 864.0 | 0.09 | 44.6 | 1081889 | 750859 |
| 2026-09-01T09:55:00Z | 2.7 | 864.0 | 0.09 | 44.2 | 1099031 | 718413 |
| 2026-09-01T10:00:00Z | 2.7 | 864.0 | 0.08 | 44.9 | 858065 | 744982 |
| 2026-09-01T10:05:00Z | 2.6 | 864.0 | 0.09 | 43.6 | 1035836 | 695771 |
| 2026-09-01T10:10:00Z | 2.7 | 864.0 | 0.09 | 43.8 | 1109621 | 816838 |
| 2026-09-01T10:15:00Z | 2.7 | 864.0 | 0.1 | 44.0 | 1027207 | 811332 |
| 2026-09-01T10:20:00Z | 2.6 | 864.0 | 0.09 | 44.1 | 1031784 | 781427 |
| 2026-09-01T10:25:00Z | 2.6 | 864.0 | 0.09 | 44.2 | 1011413 | 721284 |
| 2026-09-01T10:30:00Z | 2.7 | 864.0 | 0.09 | 43.4 | 939214 | 761631 |
| 2026-09-01T10:35:00Z | 2.7 | 864.0 | 0.09 | 44.1 | 1020786 | 793246 |
| 2026-09-01T10:40:00Z | 2.7 | 864.0 | 0.09 | 44.4 | 958006 | 656641 |
| 2026-09-01T10:45:00Z | 2.6 | 864.0 | 0.09 | 44.4 | 1088602 | 730245 |
| 2026-09-01T10:50:00Z | 2.6 | 864.0 | 0.09 | 44.1 | 934489 | 758956 |
| 2026-09-01T10:55:00Z | 2.6 | 864.0 | 0.09 | 44.7 | 1074857 | 688797 |
| 2026-09-01T11:00:00Z | 2.7 | 864.0 | 0.09 | 45.3 | 1025552 | 706058 |
| 2026-09-01T11:05:00Z | 2.6 | 864.0 | 0.09 | 45.0 | 1063637 | 739008 |
| 2026-09-01T11:10:00Z | 2.7 | 864.0 | 0.1 | 44.3 | 970691 | 839025 |
| 2026-09-01T11:15:00Z | 2.7 | 864.0 | 0.09 | 43.6 | 987199 | 710278 |
| 2026-09-01T11:20:00Z | 2.7 | 864.0 | 0.1 | 45.6 | 1111160 | 853745 |
| 2026-09-01T11:25:00Z | 2.7 | 864.0 | 0.1 | 44.8 | 1130158 | 797562 |
| 2026-09-01T11:30:00Z | 2.7 | 864.0 | 0.1 | 43.6 | 1006808 | 770803 |
| 2026-09-01T11:35:00Z | 2.6 | 864.0 | 0.09 | 44.7 | 1023971 | 691430 |
| 2026-09-01T11:40:00Z | 2.7 | 864.0 | 0.1 | 44.2 | 1039488 | 751677 |
| 2026-09-01T11:45:00Z | 2.6 | 864.0 | 0.1 | 43.9 | 1027525 | 668478 |
| 2026-09-01T11:50:00Z | 2.6 | 864.0 | 0.09 | 44.2 | 1009783 | 750508 |

… (8,581 more rows in the original file)

## pg\_stat\_statements\_snapshots\_20260919.csv

[Open the file](inputs/pg_stat_statements_snapshots_20260919.csv) · CSV table, 8 KB

| captured\_at | queryid | query | calls | total\_exec\_time\_ms | mean\_exec\_time\_ms | max\_exec\_time\_ms | rows | shared\_blks\_hit | shared\_blks\_read |
|---|---|---|---|---|---|---|---|---|---|
| 2026-09-19 17:00:04+00 | 8120447310926635581 | SELECT s.sale\_no, c.name, count(\*) AS lots, sum(b.amount) AS hammer, sum(b.amount \* c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot\_id JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot\_id = … | 486 | 3354566.4 | 6902.4 | 11873.6 | 103032 | 46709460 | 2002320 |
| 2026-09-19 17:00:04+00 | -4180733920185526137 | SELECT amount, bidder\_id, placed\_at FROM bids WHERE sale\_id = \$1 AND lot\_id = \$2 AND voided\_at IS NULL ORDER BY amount DESC, placed\_at ASC LIMIT \$3 | 5807543 | 2587838.4 | 0.4456 | 212.4 | 5401014 | 447412224 | 116150 |
| 2026-09-19 17:00:04+00 | -915528370044172663 | SELECT l.id, l.title, ts\_rank(l.search\_vec, q) AS r FROM lots l, plainto\_tsquery(\$1) q WHERE l.search\_vec @@ q AND l.sale\_id = ANY(\$2) ORDER BY r DESC LIMIT \$3 | 37580 | 556184.0 | 14.8 | 742.0 | 901920 | 15407800 | 112740 |
| 2026-09-19 17:00:04+00 | -8017264411950032718 | SELECT id, s3\_key, width, height, sort FROM lot\_photos WHERE lot\_id = \$1 ORDER BY sort | 1109513 | 94308.6 | 0.085 | 97.3 | 19083623 | 8876104 | 110951 |
| 2026-09-19 17:00:04+00 | 997213345510248861 | SELECT count(\*) FROM web\_sessions WHERE last\_seen\_at &gt; now() - interval \$1 | 26900 | 69940.0 | 2.6 | 44.9 | 26900 | 5702800 | 0 |
| 2026-09-19 17:00:04+00 | 1093345571290088416 | SELECT id, lot\_no, title, closes\_at, extended\_until, status FROM lots WHERE sale\_id = \$1 ORDER BY lot\_no LIMIT \$2 OFFSET \$3 | 591334 | 66229.4 | 0.112 | 96.0 | 7096008 | 18331354 | 5913 |
| 2026-09-19 17:00:04+00 | 5526120093847710295 | SELECT l.\*, c.name AS consignor\_name, s.sale\_no FROM lots l JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE l.id = \$1 | 98424 | 40353.8 | 0.41 | 131.7 | 98424 | 1377936 | 19684 |
| 2026-09-19 17:00:04+00 | 6670019283345718824 | UPDATE web\_sessions SET last\_seen\_at = now() WHERE id = \$1 | 178953 | 25053.4 | 0.14 | 55.8 | 178953 | 1252671 | 0 |
| 2026-09-19 17:00:04+00 | 3361907724480151166 | INSERT INTO bids (lot\_id, bidder\_id, amount, proxy, placed\_at) VALUES (\$1,\$2,\$3,\$4,now()) RETURNING id | 11106 | 21101.4 | 1.9 | 61.0 | 11106 | 244332 | 1110 |
| 2026-09-19 17:00:04+00 | 7715502846611903342 | SELECT id, bidder\_id, expires\_at FROM web\_sessions WHERE token\_hash = \$1 | 662915 | 20550.4 | 0.031 | 88.1 | 643027 | 2651660 | 0 |
| 2026-09-19 17:00:04+00 | -2290817745520614073 | SELECT lot\_id, max\_amount FROM proxy\_bids WHERE bidder\_id = \$1 AND lot\_id = ANY(\$2) | 338773 | 17616.2 | 0.052 | 71.5 | 474282 | 3048957 | 0 |
| 2026-09-19 17:00:04+00 | -5049913377260088231 | DELETE FROM web\_sessions WHERE expires\_at &lt; now() | 448 | 17113.6 | 38.2 | 402.5 | 138880 | 1299200 | 4480 |
| 2026-09-19 17:00:04+00 | -3487760921155400871 | SELECT id, sale\_no, title, starts\_at, status FROM sales WHERE starts\_at &gt; now() - interval \$1 ORDER BY starts\_at | 53686 | 10200.3 | 0.19 | 12.2 | 483174 | 322116 | 0 |
| 2026-09-19 17:00:04+00 | 3905571482200641987 | SELECT key, value FROM settings | 662915 | 7955.0 | 0.012 | 21.0 | 27179515 | 1325830 | 0 |
| 2026-09-19 17:00:04+00 | 4402199587163300209 | UPDATE lot\_photos SET tiles\_at = now(), tile\_count = \$1 WHERE id = \$2 | 21667 | 7150.1 | 0.33 | 48.0 | 21667 | 238337 | 2166 |
| 2026-09-19 17:00:04+00 | 1830774625509913302 | SELECT r.bidder\_id, b.display\_no, r.approved\_at, r.credit\_limit FROM registrations r JOIN bidders b ON b.id = r.bidder\_id WHERE r.sale\_id = \$1 AND r.bidder\_id = \$2 | 16913 | 2706.1 | 0.16 | 17.7 | 16913 | 152217 | 0 |
| 2026-09-19 17:00:04+00 | 2048871155603927410 | INSERT INTO client\_sessions (session\_id, started\_at, ua, screen, net, landing) VALUES (\$1,\$2,\$3,\$4,\$5,\$6) | 11713 | 2459.7 | 0.21 | 19.4 | 11713 | 70278 | 0 |
| 2026-09-19 17:00:04+00 | -260094418733915520 | INSERT INTO audit\_log (actor, action, entity, entity\_id, at) VALUES (\$1,\$2,\$3,\$4,now()) | 18830 | 2259.6 | 0.12 | 14.4 | 18830 | 94150 | 0 |
| 2026-09-19 17:00:04+00 | -1270088451936620447 | SELECT id, s3\_key FROM lot\_photos p JOIN lots l ON l.id = p.lot\_id WHERE l.sale\_id = \$1 ORDER BY p.id | 3 | 1237.8 | 412.6 | 688.2 | 21666 | 43200 | 1800 |
| 2026-09-19 17:00:04+00 | -7756109928341105526 | SELECT id, email, status, deposit\_hold FROM bidders WHERE email = \$1 | 2911 | 262.0 | 0.09 | 8.8 | 2911 | 11644 | 0 |
| 2026-09-19 17:00:04+00 | -6653318820974410052 | UPDATE lots SET extended\_until = \$1 WHERE id = \$2 AND closes\_at &gt; now() | 37 | 40.7 | 1.1 | 9.2 | 37 | 333 | 0 |
| 2026-09-19 21:00:05+00 | -4180733920185526137 | SELECT amount, bidder\_id, placed\_at FROM bids WHERE sale\_id = \$1 AND lot\_id = \$2 AND voided\_at IS NULL ORDER BY amount DESC, placed\_at ASC LIMIT \$3 | 13609499 | 10790101.0 | 0.7928 | 618.9 | 12656834 | 1955869032 | 131754 |
| 2026-09-19 21:00:05+00 | 8120447310926635581 | SELECT s.sale\_no, c.name, count(\*) AS lots, sum(b.amount) AS hammer, sum(b.amount \* c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot\_id JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot\_id = … | 490 | 3387424.8 | 6913.1118 | 11873.6 | 103880 | 47183060 | 2003968 |
| 2026-09-19 21:00:05+00 | -915528370044172663 | SELECT l.id, l.title, ts\_rank(l.search\_vec, q) AS r FROM lots l, plainto\_tsquery(\$1) q WHERE l.search\_vec @@ q AND l.sale\_id = ANY(\$2) ORDER BY r DESC LIMIT \$3 | 38310 | 567353.0 | 14.8095 | 742.0 | 919440 | 15707100 | 112959 |
| 2026-09-19 21:00:05+00 | 1093345571290088416 | SELECT id, lot\_no, title, closes\_at, extended\_until, status FROM lots WHERE sale\_id = \$1 ORDER BY lot\_no LIMIT \$2 OFFSET \$3 | 1246965 | 143593.9 | 0.1152 | 141.3 | 14963580 | 38655915 | 6568 |
| 2026-09-19 21:00:05+00 | -8017264411950032718 | SELECT id, s3\_key, width, height, sort FROM lot\_photos WHERE lot\_id = \$1 ORDER BY sort | 1156050 | 98357.3 | 0.0851 | 97.3 | 19884060 | 9248400 | 111416 |
| 2026-09-19 21:00:05+00 | 997213345510248861 | SELECT count(\*) FROM web\_sessions WHERE last\_seen\_at &gt; now() - interval \$1 | 27380 | 72244.0 | 2.6386 | 61.3 | 27380 | 5890000 | 0 |
| 2026-09-19 21:00:05+00 | -2290817745520614073 | SELECT lot\_id, max\_amount FROM proxy\_bids WHERE bidder\_id = \$1 AND lot\_id = ANY(\$2) | 858898 | 49343.8 | 0.0575 | 90.2 | 1202457 | 8770332 | 0 |
| 2026-09-19 21:00:05+00 | 7715502846611903342 | SELECT id, bidder\_id, expires\_at FROM web\_sessions WHERE token\_hash = \$1 | 1327920 | 42495.5 | 0.032 | 104.7 | 1288082 | 5311680 | 0 |
| 2026-09-19 21:00:05+00 | 5526120093847710295 | SELECT l.\*, c.name AS consignor\_name, s.sale\_no FROM lots l JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE l.id = \$1 | 102074 | 41959.8 | 0.4111 | 131.7 | 102074 | 1429036 | 19757 |
| 2026-09-19 21:00:05+00 | 3361907724480151166 | INSERT INTO bids (lot\_id, bidder\_id, amount, proxy, placed\_at) VALUES (\$1,\$2,\$3,\$4,now()) RETURNING id | 16830 | 34266.6 | 2.036 | 244.8 | 16830 | 370260 | 1167 |
| 2026-09-19 21:00:05+00 | 6670019283345718824 | UPDATE web\_sessions SET last\_seen\_at = now() WHERE id = \$1 | 188078 | 26422.2 | 0.1405 | 71.4 | 188078 | 1316546 | 0 |
| 2026-09-19 21:00:05+00 | -5049913377260088231 | DELETE FROM web\_sessions WHERE expires\_at &lt; now() | 452 | 17277.6 | 38.2248 | 402.5 | 140120 | 1310800 | 4484 |
| 2026-09-19 21:00:05+00 | 3905571482200641987 | SELECT key, value FROM settings | 1322196 | 15866.4 | 0.012 | 21.0 | 54210036 | 2644392 | 0 |
| 2026-09-19 21:00:05+00 | -3487760921155400871 | SELECT id, sale\_no, title, starts\_at, status FROM sales WHERE starts\_at &gt; now() - interval \$1 ORDER BY starts\_at | 56423 | 10720.4 | 0.19 | 12.2 | 507807 | 338538 | 0 |
| 2026-09-19 21:00:05+00 | 4402199587163300209 | UPDATE lot\_photos SET tiles\_at = now(), tile\_count = \$1 WHERE id = \$2 | 21667 | 7150.1 | 0.33 | 48.0 | 21667 | 238337 | 2166 |
| 2026-09-19 21:00:05+00 | 1830774625509913302 | SELECT r.bidder\_id, b.display\_no, r.approved\_at, r.credit\_limit FROM registrations r JOIN bidders b ON b.id = r.bidder\_id WHERE r.sale\_id = \$1 AND r.bidder\_id = \$2 | 28361 | 4652.2 | 0.164 | 20.1 | 28361 | 255249 | 0 |
| 2026-09-19 21:00:05+00 | -260094418733915520 | INSERT INTO audit\_log (actor, action, entity, entity\_id, at) VALUES (\$1,\$2,\$3,\$4,now()) | 24874 | 3105.8 | 0.1249 | 18.9 | 24874 | 124370 | 0 |
| 2026-09-19 21:00:05+00 | 2048871155603927410 | INSERT INTO client\_sessions (session\_id, started\_at, ua, screen, net, landing) VALUES (\$1,\$2,\$3,\$4,\$5,\$6) | 12460 | 2639.0 | 0.2118 | 22.0 | 12460 | 74760 | 0 |
| 2026-09-19 21:00:05+00 | -1270088451936620447 | SELECT id, s3\_key FROM lot\_photos p JOIN lots l ON l.id = p.lot\_id WHERE l.sale\_id = \$1 ORDER BY p.id | 3 | 1237.8 | 412.6 | 688.2 | 21666 | 43200 | 1800 |
| 2026-09-19 21:00:05+00 | -7756109928341105526 | SELECT id, email, status, deposit\_hold FROM bidders WHERE email = \$1 | 3099 | 280.8 | 0.0906 | 8.8 | 3099 | 12396 | 0 |
| 2026-09-19 21:00:05+00 | -6653318820974410052 | UPDATE lots SET extended\_until = \$1 WHERE id = \$2 AND closes\_at &gt; now() | 168 | 224.1 | 1.3339 | 31.6 | 168 | 1512 | 0 |

## postgresql.log.2026-09-19.txt

[Open the file](inputs/postgresql.log.2026-09-19.txt) · text, 20 KB

```
2026-09-19 00:00:00 UTC::@:[401]:LOG:  log_min_duration_statement = 1000; log_lock_waits = on; deadlock_timeout = 1s
2026-09-19 00:05:08 UTC:10.0.2.31(59220):backoffice@ring:[15023]:LOG:  duration: 7505.489 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 00:07:46 UTC::@:[402]:LOG:  checkpoint complete: wrote 138 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=13.939 s, sync=0.007 s
2026-09-19 00:37:16 UTC::@:[402]:LOG:  checkpoint complete: wrote 750 buffers (0.5%); 0 WAL file(s) added, 0 removed, 1 recycled; write=75.758 s, sync=0.003 s
2026-09-19 01:05:08 UTC:10.0.2.31(53350):backoffice@ring:[25328]:LOG:  duration: 7351.858 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 01:07:29 UTC::@:[402]:LOG:  checkpoint complete: wrote 91 buffers (0.1%); 0 WAL file(s) added, 0 removed, 0 recycled; write=9.192 s, sync=0.006 s
2026-09-19 01:37:13 UTC::@:[402]:LOG:  checkpoint complete: wrote 812 buffers (0.5%); 0 WAL file(s) added, 0 removed, 0 recycled; write=82.020 s, sync=0.003 s
2026-09-19 02:05:08 UTC:10.0.2.31(58305):backoffice@ring:[28222]:LOG:  duration: 7855.822 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 02:07:38 UTC::@:[402]:LOG:  checkpoint complete: wrote 358 buffers (0.2%); 0 WAL file(s) added, 0 removed, 1 recycled; write=36.162 s, sync=0.006 s
2026-09-19 02:37:40 UTC::@:[402]:LOG:  checkpoint complete: wrote 123 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=12.424 s, sync=0.003 s
2026-09-19 03:05:08 UTC:10.0.2.31(54420):backoffice@ring:[28282]:LOG:  duration: 7727.487 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 03:07:36 UTC::@:[402]:LOG:  checkpoint complete: wrote 573 buffers (0.3%); 0 WAL file(s) added, 0 removed, 0 recycled; write=57.879 s, sync=0.002 s
2026-09-19 03:37:00 UTC::@:[402]:LOG:  checkpoint complete: wrote 269 buffers (0.2%); 0 WAL file(s) added, 0 removed, 1 recycled; write=27.172 s, sync=0.003 s
2026-09-19 04:05:08 UTC:10.0.2.31(55952):backoffice@ring:[18182]:LOG:  duration: 7579.017 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 04:07:39 UTC::@:[402]:LOG:  checkpoint complete: wrote 557 buffers (0.3%); 0 WAL file(s) added, 0 removed, 0 recycled; write=56.263 s, sync=0.005 s
2026-09-19 04:37:30 UTC::@:[402]:LOG:  checkpoint complete: wrote 609 buffers (0.4%); 0 WAL file(s) added, 0 removed, 0 recycled; write=61.515 s, sync=0.006 s
2026-09-19 05:05:08 UTC:10.0.2.31(58034):backoffice@ring:[10368]:LOG:  duration: 7284.141 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 05:07:31 UTC::@:[402]:LOG:  checkpoint complete: wrote 276 buffers (0.2%); 0 WAL file(s) added, 0 removed, 0 recycled; write=27.879 s, sync=0.004 s
2026-09-19 05:37:36 UTC::@:[402]:LOG:  checkpoint complete: wrote 864 buffers (0.5%); 0 WAL file(s) added, 0 removed, 0 recycled; write=87.273 s, sync=0.002 s
2026-09-19 06:05:08 UTC:10.0.2.31(42961):backoffice@ring:[26443]:LOG:  duration: 7641.426 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 06:07:18 UTC::@:[402]:LOG:  checkpoint complete: wrote 166 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=16.768 s, sync=0.002 s
2026-09-19 06:37:06 UTC::@:[402]:LOG:  checkpoint complete: wrote 182 buffers (0.1%); 0 WAL file(s) added, 0 removed, 0 recycled; write=18.384 s, sync=0.008 s
2026-09-19 07:05:08 UTC:10.0.2.31(46970):backoffice@ring:[25476]:LOG:  duration: 7798.719 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 07:07:30 UTC::@:[402]:LOG:  checkpoint complete: wrote 345 buffers (0.2%); 0 WAL file(s) added, 0 removed, 0 recycled; write=34.848 s, sync=0.007 s
2026-09-19 07:37:30 UTC::@:[402]:LOG:  checkpoint complete: wrote 542 buffers (0.3%); 0 WAL file(s) added, 0 removed, 2 recycled; write=54.747 s, sync=0.006 s
2026-09-19 08:05:08 UTC:10.0.2.31(59564):backoffice@ring:[23812]:LOG:  duration: 7531.662 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 08:07:39 UTC::@:[402]:LOG:  checkpoint complete: wrote 148 buffers (0.1%); 0 WAL file(s) added, 0 removed, 1 recycled; write=14.949 s, sync=0.006 s
2026-09-19 08:37:25 UTC::@:[402]:LOG:  checkpoint complete: wrote 126 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=12.727 s, sync=0.005 s
2026-09-19 09:05:08 UTC:10.0.2.31(50259):backoffice@ring:[24555]:LOG:  duration: 7558.868 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 09:07:28 UTC::@:[402]:LOG:  checkpoint complete: wrote 425 buffers (0.3%); 0 WAL file(s) added, 0 removed, 0 recycled; write=42.929 s, sync=0.004 s
2026-09-19 09:37:33 UTC::@:[402]:LOG:  checkpoint complete: wrote 782 buffers (0.5%); 0 WAL file(s) added, 0 removed, 0 recycled; write=78.990 s, sync=0.004 s
2026-09-19 10:05:08 UTC:10.0.2.31(49620):backoffice@ring:[25434]:LOG:  duration: 7578.295 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 10:07:32 UTC::@:[402]:LOG:  checkpoint complete: wrote 144 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=14.545 s, sync=0.005 s
2026-09-19 10:37:37 UTC::@:[402]:LOG:  checkpoint complete: wrote 602 buffers (0.4%); 0 WAL file(s) added, 0 removed, 2 recycled; write=60.808 s, sync=0.006 s
2026-09-19 11:05:08 UTC:10.0.2.31(44262):backoffice@ring:[29711]:LOG:  duration: 7375.919 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 11:07:01 UTC::@:[402]:LOG:  checkpoint complete: wrote 655 buffers (0.4%); 0 WAL file(s) added, 0 removed, 0 recycled; write=66.162 s, sync=0.007 s
2026-09-19 11:14:22 UTC::@:[18233]:LOG:  automatic vacuum of table "ring.public.web_sessions": index scans: 1, tuples: 7411 removed, 2209 remain
2026-09-19 11:37:44 UTC::@:[402]:LOG:  checkpoint complete: wrote 722 buffers (0.4%); 0 WAL file(s) added, 0 removed, 0 recycled; write=72.929 s, sync=0.004 s
2026-09-19 12:05:08 UTC:10.0.2.31(57439):backoffice@ring:[28169]:LOG:  duration: 7633.075 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 12:07:36 UTC::@:[402]:LOG:  checkpoint complete: wrote 877 buffers (0.5%); 0 WAL file(s) added, 0 removed, 0 recycled; write=88.586 s, sync=0.007 s
2026-09-19 12:37:24 UTC::@:[402]:LOG:  checkpoint complete: wrote 346 buffers (0.2%); 0 WAL file(s) added, 0 removed, 2 recycled; write=34.949 s, sync=0.002 s
2026-09-19 13:05:08 UTC:10.0.2.31(51617):backoffice@ring:[20644]:LOG:  duration: 7795.953 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 13:07:36 UTC::@:[402]:LOG:  checkpoint complete: wrote 614 buffers (0.4%); 0 WAL file(s) added, 0 removed, 1 recycled; write=62.020 s, sync=0.007 s
2026-09-19 13:37:15 UTC::@:[402]:LOG:  checkpoint complete: wrote 888 buffers (0.5%); 0 WAL file(s) added, 0 removed, 0 recycled; write=89.697 s, sync=0.003 s
2026-09-19 14:05:08 UTC:10.0.2.31(58376):backoffice@ring:[10884]:LOG:  duration: 7788.169 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 14:07:38 UTC::@:[402]:LOG:  checkpoint complete: wrote 485 buffers (0.3%); 0 WAL file(s) added, 0 removed, 1 recycled; write=48.990 s, sync=0.005 s
2026-09-19 14:37:00 UTC::@:[402]:LOG:  checkpoint complete: wrote 814 buffers (0.5%); 0 WAL file(s) added, 0 removed, 2 recycled; write=82.222 s, sync=0.003 s
2026-09-19 15:05:08 UTC:10.0.2.31(54901):backoffice@ring:[21724]:LOG:  duration: 7748.144 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 15:07:10 UTC::@:[402]:LOG:  checkpoint complete: wrote 777 buffers (0.5%); 0 WAL file(s) added, 0 removed, 2 recycled; write=78.485 s, sync=0.006 s
2026-09-19 15:22:51 UTC:10.0.2.31(50114):backoffice@ring:[21977]:LOG:  duration: 2281.447 ms  statement: COPY (SELECT * FROM registrations WHERE sale_id = 2614) TO STDOUT WITH CSV HEADER
2026-09-19 15:37:27 UTC::@:[402]:LOG:  checkpoint complete: wrote 497 buffers (0.3%); 0 WAL file(s) added, 0 removed, 2 recycled; write=50.202 s, sync=0.005 s
2026-09-19 16:05:08 UTC:10.0.2.31(42229):backoffice@ring:[25650]:LOG:  duration: 7319.328 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 16:07:17 UTC::@:[402]:LOG:  checkpoint complete: wrote 94 buffers (0.1%); 0 WAL file(s) added, 0 removed, 1 recycled; write=9.495 s, sync=0.004 s
2026-09-19 16:37:25 UTC::@:[402]:LOG:  checkpoint complete: wrote 176 buffers (0.1%); 0 WAL file(s) added, 0 removed, 0 recycled; write=17.778 s, sync=0.005 s
2026-09-19 17:05:09 UTC:10.0.2.31(57741):backoffice@ring:[13096]:LOG:  duration: 8102.113 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 17:07:28 UTC::@:[402]:LOG:  checkpoint complete: wrote 3288 buffers (2.0%); 0 WAL file(s) added, 0 removed, 2 recycled; write=332.121 s, sync=0.007 s
2026-09-19 17:37:49 UTC::@:[402]:LOG:  checkpoint complete: wrote 3318 buffers (2.0%); 0 WAL file(s) added, 0 removed, 2 recycled; write=335.152 s, sync=0.007 s
2026-09-19 18:05:09 UTC:10.0.2.31(49323):backoffice@ring:[10307]:LOG:  duration: 8190.402 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 18:07:24 UTC::@:[402]:LOG:  checkpoint complete: wrote 3096 buffers (1.9%); 0 WAL file(s) added, 0 removed, 2 recycled; write=312.727 s, sync=0.008 s
2026-09-19 18:37:06 UTC::@:[402]:LOG:  checkpoint complete: wrote 3840 buffers (2.3%); 0 WAL file(s) added, 0 removed, 2 recycled; write=387.879 s, sync=0.008 s
2026-09-19 18:41:09 UTC::@:[26107]:LOG:  automatic analyze of table "ring.public.bids" avg read rate: 0.112 MB/s, system usage: CPU: user: 0.31 s, system: 0.01 s, elapsed: 1.06 s
2026-09-19 19:05:09 UTC:10.0.2.31(48749):backoffice@ring:[11656]:LOG:  duration: 8371.996 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 19:07:25 UTC::@:[402]:LOG:  checkpoint complete: wrote 2022 buffers (1.2%); 0 WAL file(s) added, 0 removed, 2 recycled; write=204.242 s, sync=0.005 s
2026-09-19 19:21:08 UTC:10.0.1.20(55274):ring_app@ring:[24740]:LOG:  could not send data to client: Broken pipe
2026-09-19 19:27:26 UTC:10.0.1.20(45646):ring_app@ring:[25802]:LOG:  could not send data to client: Broken pipe
2026-09-19 19:36:23 UTC:10.0.1.20(45241):ring_app@ring:[24271]:LOG:  could not send data to client: Broken pipe
2026-09-19 19:37:12 UTC:10.0.1.20(59071):ring_app@ring:[25379]:LOG:  could not send data to client: Broken pipe
2026-09-19 19:37:42 UTC::@:[402]:LOG:  checkpoint complete: wrote 1620 buffers (1.0%); 0 WAL file(s) added, 0 removed, 0 recycled; write=163.636 s, sync=0.006 s
2026-09-19 19:54:24 UTC:10.0.1.20(52954):ring_app@ring:[24742]:LOG:  could not send data to client: Broken pipe
2026-09-19 20:05:09 UTC:10.0.2.31(48205):backoffice@ring:[29218]:LOG:  duration: 8193.889 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 20:07:41 UTC::@:[402]:LOG:  checkpoint complete: wrote 2772 buffers (1.7%); 0 WAL file(s) added, 0 removed, 0 recycled; write=280.000 s, sync=0.004 s
2026-09-19 20:37:27 UTC::@:[402]:LOG:  checkpoint complete: wrote 3684 buffers (2.2%); 0 WAL file(s) added, 0 removed, 2 recycled; write=372.121 s, sync=0.006 s
2026-09-19 20:41:24 UTC:10.0.1.20(44269):ring_app@ring:[25892]:LOG:  could not send data to client: Broken pipe
2026-09-19 20:47:24 UTC:10.0.1.20(44978):ring_app@ring:[25308]:LOG:  could not send data to client: Broken pipe
2026-09-19 20:48:21 UTC:10.0.1.20(49460):ring_app@ring:[25745]:LOG:  could not send data to client: Broken pipe
2026-09-19 20:48:33 UTC:10.0.1.20(43273):ring_app@ring:[24249]:LOG:  could not send data to client: Broken pipe
2026-09-19 21:05:08 UTC:10.0.2.31(54102):backoffice@ring:[13748]:LOG:  duration: 7666.435 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 21:07:11 UTC::@:[402]:LOG:  checkpoint complete: wrote 523 buffers (0.3%); 0 WAL file(s) added, 0 removed, 2 recycled; write=52.828 s, sync=0.007 s
2026-09-19 21:16:40 UTC:10.0.2.31(50871):backoffice@ring:[27402]:LOG:  duration: 3914.080 ms  statement: COPY (SELECT l.lot_no, b.bidder_id, b.amount, b.placed_at FROM bids b JOIN lots l ON l.id = b.lot_id WHERE l.sale_id = 2614) TO STDOUT WITH CSV HEADER
2026-09-19 21:37:07 UTC::@:[402]:LOG:  checkpoint complete: wrote 608 buffers (0.4%); 0 WAL file(s) added, 0 removed, 1 recycled; write=61.414 s, sync=0.002 s
2026-09-19 22:05:08 UTC:10.0.2.31(43547):backoffice@ring:[22091]:LOG:  duration: 7655.063 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 22:07:13 UTC::@:[402]:LOG:  checkpoint complete: wrote 796 buffers (0.5%); 0 WAL file(s) added, 0 removed, 1 recycled; write=80.404 s, sync=0.007 s
2026-09-19 22:37:23 UTC::@:[402]:LOG:  checkpoint complete: wrote 214 buffers (0.1%); 0 WAL file(s) added, 0 removed, 2 recycled; write=21.616 s, sync=0.002 s
2026-09-19 23:05:08 UTC:10.0.2.31(52112):backoffice@ring:[10651]:LOG:  duration: 7617.036 ms  execute <unnamed>: SELECT s.sale_no, c.name, count(*) AS lots, sum(b.amount) AS hammer, sum(b.amount * c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot_id JOIN consignors c ON c.id = l.consignor_id JOIN sales s ON s.id = l.sale_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot_id = b.lot_id) GROUP BY 1,2 ORDER BY 1,2
2026-09-19 23:07:09 UTC::@:[402]:LOG:  checkpoint complete: wrote 844 buffers (0.5%); 0 WAL file(s) added, 0 removed, 1 recycled; write=85.253 s, sync=0.005 s

… (the rest is in the original file)
```

## sale\_calendar\_2026.xlsx

[Open the file](inputs/sale_calendar_2026.xlsx) · Excel workbook, 8 KB

**Sheet: 2026 sales**

| Lahontan Ring Auction Company - online sale calendar 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Keeper: Kelly Rogers, Sale Operations. Updated 10/9/2026. Times Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sale | Date | Title | Type | Lots | First lot closes | Lots closed per hour | Registered online | Online bids in hand at first close | Online bids, total | Most bidding pages open at once | Catalog email | Notes |
| 2601 | 2026-01-24 | Winter Equipment | Equipment | 410 | 10:00 | 160 | 641 | 5870 | 9520 | 186 | 2026-01-14 18:00 |   |
| 2602 | 2026-02-12 | Replacement Heifers, video | Livestock video | 64 | 13:00 | 40 | 388 | 212 | 1904 | 181 | 2026-02-03 12:00 | One pen at a time, everybody on for the whole thing |
| 2603 | 2026-02-28 | Elko Contractor Retirement | Equipment | 355 | 10:00 | 160 | 560 | 4990 | 8110 | 164 | 2026-02-18 18:00 |   |
| 2604 | 2026-03-28 | Spring Ranch &amp; Farm | Equipment | 525 | 10:00 | 160 | 842 | 7420 | 12230 | 247 | 2026-03-18 18:00 |   |
| 2605 | 2026-04-16 | Tools &amp; Small Consignments | Consignment | 188 | 17:00 | 160 | 290 | 790 | 1690 | 88 | 2026-04-08 18:00 |   |
| 2606 | 2026-04-30 | Spring Pairs, video | Livestock video | 71 | 13:00 | 40 | 402 | 240 | 2116 | 196 | 2026-04-21 12:00 |   |
| 2607 | 2026-05-16 | Mine Surplus - Lovelock | Equipment | 468 | 10:00 | 160 | 733 | 6630 | 10740 | 221 | 2026-05-06 18:00 | Buyer preview day rained out, rescheduled |
| 2608 | 2026-06-06 | Summer Equipment | Equipment | 502 | 10:00 | 160 | 790 | 7090 | 11640 | 229 | 2026-05-27 18:00 |   |
| 2609 | 2026-06-27 | Fleet &amp; Utility | Equipment | 298 | 10:00 | 160 | 471 | 4170 | 6810 | 143 | 2026-06-17 18:00 |   |
| 2610 | 2026-07-18 | Hay &amp; Irrigation | Equipment | 244 | 10:00 | 160 | 366 | 3300 | 5490 | 107 | 2026-07-08 18:00 |   |
| 2611 | 2026-08-08 | High Desert Equipment | Equipment | 486 | 10:00 | 160 | 768 | 6880 | 11260 | 233 | 2026-07-29 18:00 |   |
| 2612 | 2026-08-20 | Yearlings, video | Livestock video | 82 | 13:00 | 40 | 455 | 301 | 2544 | 219 | 2026-08-11 12:00 |   |
| 2613 | 2026-09-03 | Tools &amp; Small Consignments | Consignment | 210 | 17:00 | 160 | 318 | 900 | 1906 | 96 | 2026-08-26 18:00 |   |
| 2614 | 2026-09-19 | Fall Equipment &amp; Estate | Equipment | 640 | 10:00 | 160 | 1012 | 9200 | 14924 | 302 | 2026-09-09 18:00 | Phones busy from a little after noon to the end, "page stopped moving." 14 lots reopened on the phone, two consignors upset. Cause not written up. |
| 2615 | 2026-10-17 | Fleet &amp; Utility | Equipment | 240 | 10:00 | 160 |   |   |   |   | 2026-10-07 18:00 | 371 registered as of 10/9 |
| 2616 | 2026-11-14 | Fall Ranch &amp; Mine Dispersal | Equipment | 1420 | 10:00 | 160 |   |   |   |   | 2026-11-04 18:00 | See Nov 14 plan |
| 2617 | 2026-12-05 | Year-End Equipment | Equipment | 450 | 10:00 | 160 |   |   |   |   | 2026-11-25 12:00 | Lot count is a guess |

**Sheet: Nov 14 plan**

| Sale 2616, Fall Ranch &amp; Mine Dispersal, Saturday 11/14/2026 |   |   |
|---|---|---|
| Item | Plan | Who |
| Lots | 1,420 (four consignors, one mine) | Kelly Rogers |
| Closing | First lot 10:00 AM, 160 lots an hour, in catalog order, same as 2614. Soft close per terms. | Kelly Rogers |
| Registered online, forecast | 2,350. Low 2,100, high 2,600. | Kelly Rogers |
| Online bids, forecast | 33,000, at 2614's bids per lot | Kelly Rogers |
| Photos | About 18 a lot, same as 2614. Last lots shot Thu 11/12. | Yard |
| Catalog email | Wed 11/4, 6:00 PM | Janet Espinoza |
| Online bidding opens | Sat 11/7, 8:00 AM | Kelly Rogers |
| Web freeze | No changes to the site, server or database from Fri 11/6, 5:00 PM until Mon 11/16, 8:00 AM. Gary signs any exception. | Marcus Hudson |
| Phone bid desk | 6 lines (2614 had 4) | Janet Espinoza |
| Split into two days? | No. Consignor contracts say one day. | Gary Ramos |

## web01\_bundle\_20261012.txt

[Open the file](inputs/web01_bundle_20261012.txt) · text, 6 KB

```
# web01 / ring-prod - config and tails
# collected 2026-10-12 23:20 UTC, M. Hudson
# secrets removed

=== infra/prod/web.tf (excerpt) =========================================
resource "aws_instance" "web01" {
  ami                    = "ami-0c3e1f7d2b9a4480e"   # Ubuntu 24.04
  instance_type          = "t3.large"
  availability_zone      = "us-west-2b"
  vpc_security_group_ids = [aws_security_group.web.id]
  credit_specification {
    cpu_credits = "standard"
  }
  root_block_device {
    volume_type = "gp3"
    volume_size = 80
  }
  tags = { Name = "web01", app = "ring", owner = "mhudson" }
}

resource "aws_db_instance" "ring_prod" {
  identifier                   = "ring-prod"
  engine                       = "postgres"
  engine_version               = "16.4"
  instance_class               = "db.m6g.large"
  allocated_storage            = 200
  storage_type                 = "gp3"
  multi_az                     = false
  backup_window                = "10:00-10:30"
}

=== cloudfront behaviors (E2RINGLAHONTAN, from console) =================
 order  path        origin                 cache policy          forwards
 0      /api/*      web01                  CachingDisabled       all viewer headers, cookies
 1      /media/*    s3 ring-media          CachingOptimized      none
 2      /assets/*   web01                  CachingOptimized      none
 3      default *   web01                  CachingDisabled       all viewer headers, cookies

=== /etc/nginx/sites-enabled/ring.conf (excerpt) ========================
log_format ring '$ip_masked $sid [$time_local] "$request" $status $body_bytes_sent $request_time "$http_user_agent"';
#  $sid = first 6 of sha1(session cookie), "-" if none. last octet of IP zeroed.
#  logrotate: every 30 min on sale days, 14 days kept. only the 19:00 file for 9/19 was saved off.

server {
    listen 443 ssl http2;
    server_name lahontanring.com www.lahontanring.com;
    access_log /var/log/nginx/access.log ring;

    location /api/state {
        # response carries the signed-in bidder's own max for each lot
        add_header Cache-Control "private, no-store";
        include ring_php.conf;
        fastcgi_read_timeout 10s;
    }
    location /sale/next {
        # StatusHarbor browser check loads this page every 15 min from 44.228.11.0/24
        include ring_php.conf;
        fastcgi_read_timeout 10s;
    }
    location /assets/ { expires 1y; add_header Cache-Control "public, immutable"; }
    location / { include ring_php.conf; fastcgi_read_timeout 10s; }
}

=== /etc/php/8.3/fpm/pool.d/ring.conf ===================================
[ring]
user = ring
listen = /run/php/ring.sock
listen.backlog = 511
pm = dynamic
pm.max_children = 30
pm.start_servers = 8
pm.min_spare_servers = 4
pm.max_spare_servers = 12
pm.max_requests = 20000

=== /srv/ring/app.env (non-secret) ======================================
APP_ENV=production
APP_TZ=America/Los_Angeles
DB_PERSISTENT=1
LOTS_PER_PAGE=12
POLL_MS_LIVE=5000
POLL_MS_PREVIEW=60000
MEDIA_BASE=https://lahontanring.com/media
PHOTO_VARIANTS=original

=== /etc/cron.d/ring (box runs on UTC) ==================================
5 * * * *   backoffice  /opt/ring/bin/commission-report.sh
*/15 * * * * ring       /opt/ring/bin/expire-sessions.sh
0 4 * * 6   ring        /opt/ring/bin/photo-tiles.sh --sale next --rebuild-all
30 11 * * * root        /opt/ring/bin/logs-to-s3.sh

=== /var/log/ring/photo-tiles.log (Sept) ================================
2026-09-05T04:00:02Z start sale=2614 lots=132 photos=2405
2026-09-05T06:07:11Z done  sale=2614 tiles=122655
2026-09-12T04:00:02Z start sale=2614 lots=418 photos=7614
2026-09-12T10:42:09Z done  sale=2614 tiles=388314
2026-09-19T04:00:02Z start sale=2614 lots=640 photos=11648
2026-09-19T14:15:26Z done  sale=2614 tiles=594048
2026-09-26T04:00:02Z start sale=2615 lots=81 photos=1477
2026-09-26T05:18:40Z done  sale=2615 tiles=75327

=== /var/log/php8.3-fpm.log (9/19) ======================================
[19-Sep-2026 15:02:11] NOTICE: [pool ring] child 20418 exited with code 0 after 41022.118 seconds from start
[19-Sep-2026 19:13:58] WARNING: [pool ring] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 14 total children
[19-Sep-2026 19:14:07] WARNING: [pool ring] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 16 children, there are 0 idle, and 22 total children
[19-Sep-2026 19:14:31] WARNING: [pool ring] server reached pm.max_children setting (30), consider raising it
[19-Sep-2026 19:41:20] WARNING: [pool ring] server reached pm.max_children setting (30), consider raising it
[19-Sep-2026 20:03:46] WARNING: [pool ring] server reached pm.max_children setting (30), consider raising it
[19-Sep-2026 20:29:02] WARNING: [pool ring] server reached pm.max_children setting (30), consider raising it

=== psql ring-prod: \d bids =============================================
                                  Table "public.bids"
   Column   |           Type           | Nullable |             Default
------------+--------------------------+----------+----------------------------------
 id         | bigint                   | not null | nextval('bids_id_seq'::regclass)
 sale_id    | integer                  | not null |
 lot_id     | bigint                   | not null |
 bidder_id  | integer                  | not null |
 amount     | numeric(12,2)            | not null |
 proxy      | boolean                  | not null | false
 placed_at  | timestamp with time zone | not null | now()
 voided_at  | timestamp with time zone |          |
 void_note  | text                     |          |
Indexes:
    "bids_pkey" PRIMARY KEY, btree (id)
    "bids_bidder_id_idx" btree (bidder_id)
    "bids_sale_id_idx" btree (sale_id)

ring=> select reltuples::bigint from pg_class where relname = 'bids';
 reltuples
-----------
    418620

ring=> select stats_reset from pg_stat_statements_info;
          stats_reset
-------------------------------
 2026-08-30 08:00:12.40911+00

ring=> show max_connections;
 max_connections
-----------------
 861
```
