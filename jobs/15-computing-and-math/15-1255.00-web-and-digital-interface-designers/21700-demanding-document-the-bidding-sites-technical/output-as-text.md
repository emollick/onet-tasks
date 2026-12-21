# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Technical\_Baseline\_Sept\_2026.docx

[Open the file](output/Technical_Baseline_Sept_2026.docx) · Word document, 158 KB

September 2026. Prepared for Susan Phillips, October 15, 2026. Rev. 1.

#### 1. How to read this

This is the site as it ran in September 2026, before the rebuild. The new site will be measured against it.

- All times Pacific. The source files are kept in UTC; 7 hours were taken off.

- GB is 1,000,000,000 bytes, MB 1,000,000 and KB 1,000. Mbps is 1,000,000 bits per second.

- Peaks are the highest 5-minute average unless it says otherwise.

- “Month” is September 1 to 30, all traffic. “The close” is 10:00 AM to 2:00 PM on September 19, when sale 2614 closed: 640 lots, 1,012 registered online, at most 302 bidding pages open at once (S10, S11, S1).

- “Middle” is the median: half were less, half more. “95 in 100” is the 95th percentile.

- The Ref. beside a figure is its line on the Figures sheet of the workbook, which also names the source file.

- **Which figures are the “before.”** At 12:13 PM on September 19 the web server ran short of CPU and was held back for the rest of the close. Figures from before 12:13 show the site in working order under 300 open pages. The new site must match or beat those. Figures marked “held” show it failing; beating them proves nothing.

Table 1. September 2026 beside September 2025

| **Measure**                            | **Sept 2025**            | **Sept 2026**              | **Ref.** | **Can the two be compared?**    |
|----------------------------------------|--------------------------|----------------------------|----------|---------------------------------|
| **Busy-day sale**                      | 512 lots, 771 registered | 640 lots, 1,012 registered | S10      | A larger sale this year         |
| **Web server CPU, month average**      | 6%                       | 5.9%                       | S2       | Yes                             |
| **Web server CPU, peak in the close**  | 42% at 11:40 AM          | 54.0% at 12:10 PM          | S3       | Yes. Held to 30% soon after     |
| **Web server memory, highest**         | 55%                      | 59.8%                      | S9       | Yes                             |
| **Delivered to visitors, month**       | 934 GB                   | 1,160 GB                   | B1       | Yes                             |
| **Busiest hour**                       | 94 Mbps                  | 126 Mbps                   | B2       | Yes. Catalog email both years   |
| **Cache hit ratio**                    | 66% of requests          | 63.0% of requests          | B4       | Yes                             |
| **First page, typical**                | 6.1 MB                   | 7.3 MB                     | B6       | No. Last year was a single load |
| **Database CPU, peak**                 | 31%                      | 47.1% at 12:05 PM          | D2       | Yes                             |
| **Slowest query, hourly report**       | 6.1 seconds              | 8.4 seconds                | D4       | Yes                             |
| **Database connections, highest**      | 22                       | 33                         | D6       | Yes                             |
| **Devices: desktop / mobile / tablet** | 58 / 38 / 4%             | 30.5 / 55.1 / 14.4%        | U1       | No. See section 6               |

Sources: September 2025, last year’s baseline (Rev. 1). Lots and registrations, sale calendar. September 2026, the line given by each Ref.

#### 2. Server load

Table 2. Web server, web01 (CloudWatch rows are web01’s own readings)

[TABLE]

Figure 1. web01 on sale day: the night job spent the credit the sale needed

(picture: Two line charts for September 18 to 19. CPU runs near 100% during the photo job from 9:00 PM to 7:15 AM, climbs to 54% at 12:10 PM during the sale, then is held at 30% until 2:00 PM. CPU credit falls from 864 to 24 overnight and reaches zero at 12:15 PM.)

Source: CloudWatch, web01, 5-minute readings (Server 5-min sheet).

A t3.large may run at 30% CPU for as long as it likes. To go higher it spends saved credit, and when the credit is gone it is held to 30%. The weekly photo job ran all night before the sale and used nearly all of it. Bidding needed up to 54%. The credit ran out just after 12:10 PM, and web01 was held until the close ended.

#### 3. How fast the site answered

Every open bidding page asks for new prices every 5 seconds. The bidding terms require at least that from ten minutes before a lot closes until it closes (Form OB-7, 9.3), so today’s interval has nothing to spare. Each answer also carries the signed-in bidder’s own maximum, which the Company must keep confidential (7.2). An answer must never be shared between visitors or stored in the CDN.

Table 3. Time to answer, September 19, 12:00 to 12:30 PM

| **Ref.** | **Request**         | **Before 12:13: requests** | **Middle** | **95 in 100 within** | **Failed** | **Held: requests** | **Middle** | **95 in 100 within** | **Failed** |
|----------|---------------------|----------------------------|------------|----------------------|------------|--------------------|------------|----------------------|------------|
| **R1**   | Price refresh       | 46,869                     | 0.047 s    | 0.080 s              | 0.0%       | 60,990             | 6.3 s      | 10.0 s               | 44.0%      |
| **R2**   | Sale page           | 831                        | 0.162 s    | 0.270 s              | 0.0%       | 1,138              | 6.1 s      | 10.0 s               | 44.1%      |
| **R3**   | Lot page            | 439                        | 0.157 s    | 0.275 s              | 0.0%       | 546                | 7.9 s      | 10.0 s               | 49.3%      |
| **R4**   | Placing a bid       | 303                        | 0.088 s    | 0.153 s              | 0.0%       | 437                | 6.0 s      | 10.0 s               | 42.8%      |
| **R5**   | Home and sales list | 82                         | 0.162 s    | 0.287 s              | 0.0%       | 87                 | 5.2 s      | 10.0 s               | 37.9%      |

Source: web01 access log, all 111,760 lines (38 were scripts, styles and fonts, not shown: R10). Window: 12:00:00 to 12:12:59, then 12:13:00 to 12:29:59. Counted: the server’s own time for each request, failures included. Failed means web01 gave up at 10 seconds (504) or the visitor left first (499).

Table 4. What visitors saw

[TABLE]

#### 4. Bandwidth

Table 5. Bandwidth and caching

[TABLE]

The catalog email sets the bandwidth peak and the close sets the server peak. They fall on different days and need different fixes. The overall cache ratio drops whenever a sale is busy, because price refreshes cannot be cached. Judge caching by the photo ratio.

#### 5. Database performance

Table 6. Database, ring-prod (CloudWatch rows are ring-prod’s own readings)

[TABLE]

The slow query log misses the query that matters. It records only queries of 1 second or more, and all 26 entries around sale day (D4d) are the commission report or a back-office export. The high-bid lookup never takes that long, but it runs for every lot on every refresh and reads every bid in the sale each time. The more bids a sale has, the slower it gets.

#### 6. Browsers and devices

Phones visit; iPads and PCs bid. Tablets were 14.4% of sessions and 44.9% of bids.

Table 7. Devices and browsers

| **Ref.** | **Device** | **Share of sessions** | **Bidders signed in** | **Share of bids** |
|----------|------------|-----------------------|-----------------------|-------------------|
| **U1a**  | Desktop    | 30.5%                 | 484                   | 39.4%             |
| **U1b**  | Mobile     | 55.1%                 | 499                   | 15.7%             |
| **U1c**  | Tablet     | 14.4%                 | 311                   | 44.9%             |

| **Ref.** | **Browser**                 | **Share of sessions** | **Bidders signed in** | **Share of bids** |
|----------|-----------------------------|-----------------------|-----------------------|-------------------|
| **U2a**  | Chrome                      | 36.7%                 | 470                   | 28.5%             |
| **U2b**  | Safari                      | 43.7%                 | 609                   | 53.2%             |
| **U2c**  | Edge                        | 9.4%                  | 154                   | 14.2%             |
| **U2d**  | Firefox                     | 2.1%                  | 35                    | 3.5%              |
| **U2e**  | Facebook’s built-in browser | 5.6%                  | 5                     | 0.0%              |
| **U2f**  | Samsung Internet            | 2.5%                  | 21                    | 0.6%              |

Source: client_sessions. Window: month. Counted: one row per session start, 15,600 sessions, 1,294 bidders, 17,470 bids (U0). A session is counted only if its first page finished loading.

- **The uptime monitor is left out.** StatusHarbor loaded a page every 15 minutes, 2,880 times, and shows up as Chrome on Linux (U6). Left in, Chrome reads 46.5% and Safari 36.9%. Last year’s report had 47% and 37% and does not say whether the monitor was in. Do not read a drop in Chrome into this.

- **iPads are counted as tablets.** Safari on an iPad reports itself as a Mac. 1,846 “Mac” sessions had a screen size only iPads have (U3). Taken as recorded, tablets would be 2.5%. Last year’s 4% has most likely missed them the same way.

#### 7. What cannot be known from the records

- **Answer times outside noon to 12:30 PM on September 19.** The other web logs had rotated off. CloudWatch shows web01 held until 2:00 PM, but not how long visitors waited.

- **Bandwidth peaks shorter than an hour.** The CDN report is hourly, so B2 is not a 5-minute peak.

- **Livestock video bidders.** No video sale ran in September. 388 to 455 people registered for each one this year (U8, sale calendar), and whether they use other machines is not shown here.

- **People who never got in.** A session is recorded only after the first page loads. Very old devices and very slow connections are undercounted.

- **Whether bids that timed out were taken.** 179 bids got a 504 in the saved half hour (R11). The log does not say if the database kept them.

- **Exact systems.** Browsers no longer tell Windows 10 from 11, or give the true macOS, Android or recent iPhone version. The iPad model is never given.

- **Screen readers, enlarged text and keyboard-only use.** Nothing records them. The rebuild contract needs its own accessibility requirement.

#### 8. Browsers and devices the new site must support

**Support** means a person can browse the catalog, sign in, place a bid and a maximum, and watch a lot close with prices refreshing every 5 seconds. Each line is to be tested on the real device, on the oldest version named and the newest one out, before launch. Newer versions of every browser here are covered as they come out. The oldest engines the code must run on are Safari 15.6, Chrome 109 and Firefox 140.

The list covers every device seen in September. Last year’s rule (current and previous version, or 2% of sessions) would have left off 130 bidders who placed 4,010 bids, 23.0% of the total (U4). None of them was seen on a second device.

Table 8. Required browsers and devices

|        | **Device**                      | **Browser, oldest version** | **Sessions** | **Bidders** | **Bids**   | **Reason**                                                                                                                   |
|--------|---------------------------------|-----------------------------|--------------|-------------|------------|------------------------------------------------------------------------------------------------------------------------------|
| **1**  | **Windows 10 or 11 PC**         | Chrome 151                  | 2,031        | 227         | 3,250      | More bids than any other PC browser. Windows 10 and 11 report alike, so both must be tested.                                 |
| **2**  | **Windows 10 or 11 PC**         | Edge 150                    | 1,469        | 154         | 2,485      | Comes with Windows. One bid in seven. 15 bidders were two versions behind, on 150.                                           |
| **3**  | **Windows 10 or 11 PC**         | Firefox 140                 | 330          | 35          | 610        | Only 2% of visits, but 35 bidders, 11 of them on 140, the long-support release.                                              |
| **4**  | **Windows 7 PC**                | Chrome 109                  | 65           | 3           | 12         | 109 is the last Chrome that runs on Windows 7. These bidders cannot update.                                                  |
| **5**  | **Mac**                         | Safari 15.6                 | 501          | 40          | 336        | Older Macs cannot take the newest Safari. Bids came in on every version from 15.6 to 26.5.                                   |
| **6**  | **Mac**                         | Chrome 152                  | 297          | 22          | 165        | 22 bidders signed in.                                                                                                        |
| **7**  | **iPad, iPadOS 17 or newer**    | Safari 17.6                 | 1,580        | 225         | 4,409      | One bid in four. Safari here calls itself a Mac, so the site must go by touch and screen size.                               |
| **8**  | **Older iPad, iPadOS 15 or 16** | Safari 15.6 and 16.6        | 266          | 44          | 2,788      | One bid in six from under 2% of visits. None of these 44 bidders was seen on anything else.                                  |
| **9**  | **iPad**                        | Chrome, on iPadOS 16.7      | 227          | 27          | 466        | Runs on the iPad's own Safari engine. 7 bidders are on iPadOS 16.7 and placed 246 bids.                                      |
| **10** | **iPhone, iOS 18 or newer**     | Safari 18.6                 | 4,308        | 290         | 1,732      | The most visits of any line. Includes Safari 27, first seen September 15: no bids yet, but it is current.                    |
| **11** | **Older iPhone, iOS 15 or 16**  | Safari 15.6 and 16.6        | 157          | 10          | 37         | 7 people bid from these. Includes the smallest screen seen, 320 pixels wide.                                                 |
| **12** | **iPhone**                      | Chrome 151                  | 500          | 30          | 170        | 30 bidders. Runs on the iPhone's Safari engine, so test it on an iPhone.                                                     |
| **13** | **Android phone**               | Chrome 144                  | 2,364        | 143         | 715        | One visit in seven. 144 is the oldest version a bidder placed a bid from.                                                    |
| **14** | **Android phone**               | Samsung Internet 29         | 386          | 21          | 97         | 21 bidders. Comes on Samsung phones.                                                                                         |
| **15** | **iPhone or Android phone**     | Facebook's built-in browser | 881          | 5           | 0          | Opens when someone taps our link in Facebook. No bids, but 881 visits. Must also offer a way out to the phone's own browser. |
| **16** | **Android tablet**              | Chrome 152                  | 168          | 15          | 176        | 15 bidders. Not the iPad's engine.                                                                                           |
| **17** | **Chromebook**                  | Chrome 152                  | 70           | 3           | 22         | 3 bidders signed in and 2 bid.                                                                                               |
|        | **Total**                       |                             | **15,600**   | **1,294**   | **17,470** |                                                                                                                              |

Source: client_sessions. Window: month. Bidders are those who signed in. Monitor left out. Shaded: iPad Safari, 41% of all bids (U9).

Conditions that apply to every line

|        | **Condition**                                         | **Reason**                                                                                                                                     |
|--------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **18** | Works on a 3G connection                              | 16.1% of the 7,121 sessions that reported a speed were 3G or slower, and 1,155 bids came from them (U5). Safari and Firefox do not report one. |
| **19** | Works from 320 to 2560 pixels wide, by touch or mouse | The narrowest and widest screens seen (U7).                                                                                                    |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Susan Phillips Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

INTERNAL. NOT PART OF EXHIBIT C.

#### Does the site as it stands carry the November 14 close?

**No.** The web server, web01, gives out first, at about **160 bidding pages open**. We expect about **700** (627 to 776), from 2,350 registered. By September 19’s pattern it fails around 8:15 AM, before the first lot closes at 10:00. With the three changes below it should carry all 776.

It is the September 19 failure again, only sooner. The weekly photo job starts Friday night at 8:00 PM. With 25,560 photos it needs 22½ hours, so it spends web01’s saved CPU credit by about 6:30 AM Saturday and is still running when the sale is on. From then web01 is held to 30% CPU. Two more limits wait behind that one, so fixing the first alone is not enough.

| **What gives out, in order**                                             | **Pages open**                                                                 | **What 700 pages need** | **Ref.**   |
|--------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------|------------|
| **1. web01, CPU credit gone, held to 30%**                               | 160, or fewer with the photo job running                                       | 121% of the machine     | N13, N15   |
| **2. ring-prod, the database: each refresh reads every bid in the sale** | 425 at first close (20,400 bids), falling to 270 by the last lot (33,100 bids) | 163%, rising to 256%    | N32 to N35 |
| **3. web01 at full speed, credit or no credit**                          | 575                                                                            | 121%                    | N14, N15   |

##### What Marcus is to change

[TABLE]

**To undo:** put the old cron line back; DROP INDEX CONCURRENTLY bids_sale_lot_top_idx; put t3.large and its credit block back.

**If the rehearsal fails,** go to m6i.2xlarge and repeat it by **Tuesday, November 3**. That is ahead of the catalog email (November 4) and the freeze (Friday, November 6, 5:00 PM).

- **All three are needed.** Skip 1 and the photo job takes about half the new server through the sale; 700 pages need 61% of it. Skip 2 and the database fails at 270 to 425 pages. Skip 3 and web01 fails at 575 at best.

- **Do not** raise pm.max_children (the workers were full because the CPU was held), cache /api/state in the CDN (it would show one bidder’s maximum to another, OB-7 7.2), or slow the 5-second refresh (9.3).

- **The Yard** must have the last photos loaded by the end of Thursday, November 12. The job starts at 12:00 AM Friday.

- **October 17 needs nothing.** At 371 registered, about 110 pages, the site carries it. Change nothing before it.

- **How sure.** These are straight-line sums from September 19. After the changes they put web01 at 61% (67% at 776 pages) and ring-prod near 15%. The index was tested on a copy of the table’s layout with 33,112 made-up bids: 2.6 ms fell to 0.01. The rehearsal is the proof.

- **What is at stake.** If refreshes fail for more than ten minutes running, any lot that closed in that time must be reopened when its consignor asks in writing (OB-7 9.4). At 160 lots an hour, about 27 lots close every ten minutes.

- **What Gary has to accept.** A 15-minute outage at 5:00 AM on October 22 and a higher monthly charge for web01. The price is not in the records we have.

## Technical\_Baseline\_Sept\_2026\_Workbook.xlsx

[Open the file](output/Technical_Baseline_Sept_2026_Workbook.xlsx) · Excel workbook, 2.3 MB

**Sheet: Read me**

| Technical Baseline workbook: lahontanring.com, September 2026 |   |
|---|---|
| The figures behind Exhibit C, October 15, 2026, Rev. 1. |   |
| To find a figure | Read the Ref. beside it in the document (S3, B2, D5...). Go to the Figures sheet and find the same Ref. The Value cell is a formula; follow it to the data sheet. Lines of the support list are on the Support list sheet by line number. |
| Clock | Pacific. All of September was daylight time, UTC less 7 hours. Data sheets keep the original UTC column beside the Pacific one. |
| Units | GB is 1,000,000,000 bytes. MB is 1,000,000. KB is 1,000. Mbps is 1,000,000 bits per second. Same as September 2025. |
| Formulas and values | Black figures on Figures and the summary sheets are formulas. Three things are values worked out beforehand, and are marked so where they appear: the medians and percentiles on Response times, the time between refreshes, and the two bidder flag columns on Sessions. |
| Changed from the source files | Pacific times added. StatusHarbor sessions moved to the bottom of Sessions. Bidder numbers replaced with random keys. Two columns on Sessions give the real device where an iPad reports itself as a Mac. Nothing else was altered or dropped. |
| Not in here | The raw access log (111,760 lines) is counted by minute, not copied. Visitor addresses and cookies are left out. |
| Sheet | What it holds |
| Figures | Every figure printed in sections 1 to 7 |
| Server 5-min | web01 and ring-prod, every 5-minute reading |
| CDN hourly | CloudFront by hour and path |
| CDN hour totals | The same by hour, with Mbps |
| Access log by minute | The saved half hour of September 19 |
| Response times | Medians and failures from that half hour |
| Query stats | The two database snapshots and the difference |
| Slow query log | Queries over 1 second on September 19 |
| Sessions | Every client session |
| Browsers and devices | Shares of sessions and bids |
| Versions | Browser versions tested against last year's rule |
| Support list | Counts behind each line of the signed list |
| Photo job | The weekly photo job, September runs |
| Sept 2025 | Last year’s figures used in Table 1 |
| November sheets | NOV model, NOV index test and NOV sales (orange tabs, at the end) belong to the November 14 page, not to Exhibit C. If the workbook goes to the contractor, delete those three first. No other sheet refers to them. |

**Sheet: Figures**

| Every figure in the baseline |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Look up the Ref. printed beside the figure. "Value" is a live formula to the data sheet named in the last column. "Printed" is the same value as the document rounds it. |   |   |   |   |   |   |   |   |
| Ref. | Figure | Printed | Value | Unit | Source file | Window (Pacific) | How it was counted | Data sheet |
| S1 | Most bidding pages open at once | 302 pages | 302 | pages | sale\_calendar\_2026.xlsx | Sale 2614, September 19 | Sale calendar, kept by Sale Operations. The saved log agrees: 3,629 refreshes in the busiest minute, 12 a minute from each page, is 302 | Access log by minute |
| S10 | Lots in sale 2614 | 640 lots | 640 | lots | sale\_calendar\_2026.xlsx | September 19 | Sale calendar | (typed) |
| S11 | Registered online, sale 2614 | 1,012 bidders | 1012 | bidders | sale\_calendar\_2026.xlsx | September 19 | Sale calendar | (typed) |
| S12 | web01 machine | t3.large, 2 vCPU, 8 GB; nginx, PHP 8.3, 30 workers | t3.large, 2 vCPU, 8 GB; nginx, PHP 8.3, 30 workers |   | web01\_bundle\_20261012.txt | As of October 12, 2026 | instance\_type in web.tf; pm.max\_children in ring.conf. 2 vCPU and 8 GB are the AWS size for that type | (typed) |
| S2 | web01 CPU, month average | 5.9% | 5.9057 | % | cloudwatch\_web01\_202609.csv | September 1 to 30 | Mean of 8,640 five-minute averages | Server 5-min |
| S3 | web01 CPU, peak while bidding was open | 54.0% | 54 | % | cloudwatch\_web01\_202609.csv | September 19, 10:00 AM to 2:00 PM | Highest five-minute average | Server 5-min |
| S3t | Time of S3 | 12:10 PM | 2026-09-19 12:10 | time | cloudwatch\_web01\_202609.csv | September 19, 10:00 AM to 2:00 PM | Start of the five minutes | Server 5-min |
| S4 | web01 CPU, highest in the month | 99.8% | 99.8 | % | cloudwatch\_web01\_202609.csv | September 1 to 30 | Highest five-minute average. The weekly photo job was running | Server 5-min |
| S4t | Time of S4 | Sept 11, 10:05 PM | 2026-09-11 22:05 | time | cloudwatch\_web01\_202609.csv | September 1 to 30 | Start of the five minutes | Server 5-min |
| S5 | web01 CPU once the credit was gone | 30.0% | 30.01 | % | cloudwatch\_web01\_202609.csv | September 19, 12:20 to 2:00 PM | Mean of 20 five-minute averages. This is the limit, not the demand | Server 5-min |
| S6a | CPU credit when full | 864 credits | 864 | credits | cloudwatch\_web01\_202609.csv | September 1 to 30 | Highest reading. One credit is one vCPU at 100% for one minute | Server 5-min |
| S6b | CPU credit at first lot close | 53.4 credits | 53.4 | credits | cloudwatch\_web01\_202609.csv | September 19, 10:00 AM | One reading | Server 5-min |
| S6c | CPU credit first at zero | 12:15 PM | 2026-09-19 12:15 | time | cloudwatch\_web01\_202609.csv | September 1 to 30 | First five-minute reading of 0 | Server 5-min |
| S6d | CPU credit last at zero | 2:00 PM | 2026-09-19 14:00 | time | cloudwatch\_web01\_202609.csv | September 1 to 30 | Last five-minute reading of 0 | Server 5-min |
| S7 | Photo job before the sale | 10.3 hours | 10.2567 | hours | web01\_bundle\_20261012.txt | September 18, 9:00 PM to September 19, 7:15 AM | Start and done lines in photo-tiles.log | Photo job |
| S7c | CPU credit spent during the photo job | 840 credits | 839.8 | credits | cloudwatch\_web01\_202609.csv | September 18, 9:00 PM to September 19, 7:10 AM | Full balance less the 7:10 AM reading | Server 5-min |
| S8 | Processes running or waiting, highest (load average) | 31.6 | 31.6 |   | cloudwatch\_web01\_202609.csv | September 1 to 30 | Highest one-minute load average sampled every five minutes; 18 samples missing, September 23, 2:10 to 3:35 AM | Server 5-min |
| S8t | Time of S8 | 12:20 PM | 2026-09-19 12:20 | time | cloudwatch\_web01\_202609.csv | September 1 to 30 | Start of the five minutes | Server 5-min |
| S9 | web01 memory, highest | 59.8% | 59.8 | % | cloudwatch\_web01\_202609.csv | September 1 to 30 | Highest five-minute reading from the CloudWatch agent; same 18 samples missing | Server 5-min |
| S9t | Time of S9 | Sept 25, 9:00 PM | 2026-09-25 21:00 | time | cloudwatch\_web01\_202609.csv | September 1 to 30 | Start of the five minutes | Server 5-min |
| S9b | web01 memory, highest while bidding was open | 49.4% | 49.4 | % | cloudwatch\_web01\_202609.csv | September 19, 10:00 AM to 2:00 PM | Highest five-minute reading | Server 5-min |
| R1an | Price refresh: requests | 46,869 requests | 46869 | requests | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Log lines | Response times |
| R1am | Price refresh: median time to answer | 0.047 seconds | 0.047 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R1ap | Price refresh: 95th percentile time to answer | 0.080 seconds | 0.08 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | 19 in 20 were this fast or faster | Response times |
| R1af | Price refresh: failed | 0.0% | 0 | % | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R1bn | Price refresh: requests | 60,990 requests | 60990 | requests | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Log lines | Response times |
| R1bm | Price refresh: median time to answer | 6.3 seconds | 6.314 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R1bp | Price refresh: 95th percentile time to answer | 10.0 seconds | 10.005 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | 19 in 20 were this fast or faster | Response times |
| R1bf | Price refresh: failed | 44.0% | 43.9974 | % | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R2an | Sale page: requests | 831 requests | 831 | requests | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Log lines | Response times |
| R2am | Sale page: median time to answer | 0.162 seconds | 0.162 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R2ap | Sale page: 95th percentile time to answer | 0.270 seconds | 0.2695 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | 19 in 20 were this fast or faster | Response times |
| R2af | Sale page: failed | 0.0% | 0 | % | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R2bn | Sale page: requests | 1,138 requests | 1138 | requests | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Log lines | Response times |
| R2bm | Sale page: median time to answer | 6.1 seconds | 6.055 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R2bp | Sale page: 95th percentile time to answer | 10.0 seconds | 10.005 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | 19 in 20 were this fast or faster | Response times |
| R2bf | Sale page: failed | 44.1% | 44.1125 | % | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R3an | Lot page: requests | 439 requests | 439 | requests | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Log lines | Response times |
| R3am | Lot page: median time to answer | 0.157 seconds | 0.157 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R3ap | Lot page: 95th percentile time to answer | 0.275 seconds | 0.275 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | 19 in 20 were this fast or faster | Response times |
| R3af | Lot page: failed | 0.0% | 0 | % | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R3bn | Lot page: requests | 546 requests | 546 | requests | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Log lines | Response times |
| R3bm | Lot page: median time to answer | 7.9 seconds | 7.8975 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R3bp | Lot page: 95th percentile time to answer | 10.0 seconds | 10.005 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | 19 in 20 were this fast or faster | Response times |
| R3bf | Lot page: failed | 49.3% | 49.2674 | % | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R4an | Placing a bid: requests | 303 requests | 303 | requests | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Log lines | Response times |
| R4am | Placing a bid: median time to answer | 0.088 seconds | 0.088 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R4ap | Placing a bid: 95th percentile time to answer | 0.153 seconds | 0.1529 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | 19 in 20 were this fast or faster | Response times |
| R4af | Placing a bid: failed | 0.0% | 0 | % | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R4bn | Placing a bid: requests | 437 requests | 437 | requests | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Log lines | Response times |
| R4bm | Placing a bid: median time to answer | 6.0 seconds | 6.022 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R4bp | Placing a bid: 95th percentile time to answer | 10.0 seconds | 10.005 | seconds | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | 19 in 20 were this fast or faster | Response times |
| R4bf | Placing a bid: failed | 42.8% | 42.7918 | % | access.log-20260919T19.gz | September 19, 12:13 to 12:30 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |
| R5an | Home and sales list: requests | 82 requests | 82 | requests | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Log lines | Response times |
| R5am | Home and sales list: median time to answer | 0.162 seconds | 0.1615 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Middle value of \$request\_time, every request, failed ones included | Response times |
| R5ap | Home and sales list: 95th percentile time to answer | 0.287 seconds | 0.2869 | seconds | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | 19 in 20 were this fast or faster | Response times |
| R5af | Home and sales list: failed | 0.0% | 0 | % | access.log-20260919T19.gz | September 19, 12:00 to 12:13 PM | Status 504 (gave up at 10 seconds) or 499 (visitor left) over all requests | Response times |

… (93 more rows in the original file)

**Sheet: Server 5-min**

| web01 and ring-prod, 5-minute readings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CloudWatch exports as received, joined on time. 8,640 readings each. Pacific column added (UTC less 7 hours). Time is the start of the 5 minutes. Blank = agent sent nothing. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UTC | Pacific | web01 CPU % | web01 CPU credit | web01 load (1 min) | web01 memory % | web01 bytes in | web01 bytes out | ring-prod CPU % | Connections | Read IOPS | Write IOPS | Free memory MB | Read latency ms |
| 2026-09-01 07:00 | 2026-09-01 | 2.6 | 864 | 0.09 | 43.4 | 997405 | 728186 | 2.6 | 5 | 1.5 | 4.3 | 3042 | 0.63 |
| 2026-09-01 07:05 | 2026-09-01 00:05 | 2.7 | 864 | 0.09 | 44 | 960816 | 808133 | 3.9 | 5 | 0.9 | 7.5 | 3055 | 0.59 |
| 2026-09-01 07:10 | 2026-09-01 00:10 | 2.7 | 864 | 0.09 | 43.8 | 1004024 | 744119 | 2.5 | 4 | 1.3 | 6.6 | 3079 | 0.74 |
| 2026-09-01 07:15 | 2026-09-01 00:15 | 2.6 | 864 | 0.08 | 44.1 | 1045206 | 765517 | 2.6 | 5 | 0.8 | 5.6 | 3064 | 0.68 |
| 2026-09-01 07:20 | 2026-09-01 00:20 | 2.7 | 864 | 0.09 | 43.9 | 1011641 | 739079 | 2.5 | 4 | 0.5 | 7.5 | 3071 | 0.67 |
| 2026-09-01 07:25 | 2026-09-01 00:25 | 2.7 | 864 | 0.09 | 44.4 | 1056790 | 752522 | 2.5 | 5 | 2.2 | 5.3 | 3055 | 0.6 |
| 2026-09-01 07:30 | 2026-09-01 00:30 | 2.7 | 864 | 0.09 | 43.6 | 998980 | 890308 | 2.5 | 6 | 1 | 6.8 | 3062 | 0.57 |
| 2026-09-01 07:35 | 2026-09-01 00:35 | 2.6 | 864 | 0.1 | 44.4 | 1048568 | 829131 | 2.5 | 6 | 0.4 | 5.2 | 3053 | 0.56 |
| 2026-09-01 07:40 | 2026-09-01 00:40 | 2.6 | 864 | 0.08 | 44.4 | 982616 | 729774 | 2.6 | 4 | 2.8 | 5.6 | 3051 | 0.65 |
| 2026-09-01 07:45 | 2026-09-01 00:45 | 2.6 | 864 | 0.1 | 44.5 | 935221 | 744644 | 2.6 | 4 | 0.3 | 7.5 | 3084 | 0.62 |
| 2026-09-01 07:50 | 2026-09-01 00:50 | 2.6 | 864 | 0.09 | 44.2 | 1038015 | 748259 | 2.5 | 6 | 0.4 | 5.6 | 3062 | 0.6 |
| 2026-09-01 07:55 | 2026-09-01 00:55 | 2.7 | 864 | 0.08 | 44.8 | 988650 | 703086 | 2.5 | 6 | 0.5 | 5.6 | 3046 | 0.66 |
| 2026-09-01 08:00 | 2026-09-01 01:00 | 2.7 | 864 | 0.09 | 44.3 | 1027473 | 766160 | 2.5 | 5 | 0.2 | 7.1 | 3077 | 0.69 |
| 2026-09-01 08:05 | 2026-09-01 01:05 | 2.7 | 864 | 0.08 | 44.2 | 997959 | 745033 | 4 | 4 | 1.5 | 7.7 | 3081 | 0.62 |
| 2026-09-01 08:10 | 2026-09-01 01:10 | 2.6 | 864 | 0.09 | 43.5 | 1059875 | 760283 | 2.5 | 5 | 0.9 | 8.3 | 3064 | 0.5 |
| 2026-09-01 08:15 | 2026-09-01 01:15 | 2.6 | 864 | 0.1 | 44.9 | 1029417 | 717121 | 2.6 | 5 | 1.7 | 4.2 | 3051 | 0.59 |
| 2026-09-01 08:20 | 2026-09-01 01:20 | 2.6 | 864 | 0.08 | 43.7 | 1056987 | 784021 | 2.5 | 4 | 0.7 | 5.4 | 3046 | 0.65 |
| 2026-09-01 08:25 | 2026-09-01 01:25 | 2.6 | 864 | 0.08 | 44.1 | 1021075 | 742263 | 2.5 | 4 | 1.4 | 7.3 | 3053 | 0.57 |
| 2026-09-01 08:30 | 2026-09-01 01:30 | 2.7 | 864 | 0.09 | 44.1 | 1035357 | 830524 | 2.5 | 5 | 0.8 | 6.7 | 3056 | 0.66 |
| 2026-09-01 08:35 | 2026-09-01 01:35 | 2.7 | 864 | 0.08 | 44.6 | 1049402 | 748064 | 2.5 | 5 | 1.3 | 7.7 | 3068 | 0.55 |
| 2026-09-01 08:40 | 2026-09-01 01:40 | 2.7 | 864 | 0.09 | 43.9 | 1070648 | 794968 | 2.5 | 6 | 0.9 | 5.8 | 3049 | 0.64 |
| 2026-09-01 08:45 | 2026-09-01 01:45 | 2.7 | 864 | 0.1 | 44.1 | 969597 | 681335 | 2.5 | 5 | 0.8 | 5.3 | 3059 | 0.69 |
| 2026-09-01 08:50 | 2026-09-01 01:50 | 2.6 | 864 | 0.08 | 43.7 | 1014911 | 704489 | 2.5 | 4 | 2.1 | 7.3 | 3074 | 0.57 |
| 2026-09-01 08:55 | 2026-09-01 01:55 | 2.7 | 864 | 0.09 | 43.9 | 1029524 | 783837 | 2.6 | 5 | 0.4 | 8.4 | 3065 | 0.69 |
| 2026-09-01 09:00 | 2026-09-01 02:00 | 2.6 | 864 | 0.1 | 44.5 | 1070809 | 720102 | 2.5 | 5 | 3.8 | 7 | 3050 | 0.62 |
| 2026-09-01 09:05 | 2026-09-01 02:05 | 2.6 | 864 | 0.08 | 44.1 | 921719 | 747473 | 3.9 | 6 | 1.4 | 5.2 | 3047 | 0.72 |
| 2026-09-01 09:10 | 2026-09-01 02:10 | 2.7 | 864 | 0.1 | 43.4 | 935269 | 648883 | 2.5 | 4 | 2 | 7.1 | 3091 | 0.52 |
| 2026-09-01 09:15 | 2026-09-01 02:15 | 2.7 | 864 | 0.08 | 44.4 | 1012807 | 810311 | 2.6 | 5 | 0.4 | 5 | 3077 | 0.69 |
| 2026-09-01 09:20 | 2026-09-01 02:20 | 2.7 | 864 | 0.09 | 43.9 | 1046996 | 711171 | 2.6 | 4 | 0.4 | 6.1 | 3068 | 0.64 |
| 2026-09-01 09:25 | 2026-09-01 02:25 | 2.7 | 864 | 0.1 | 45.2 | 961608 | 677020 | 2.5 | 6 | 2.7 | 6.6 | 3056 | 0.68 |
| 2026-09-01 09:30 | 2026-09-01 02:30 | 2.6 | 864 | 0.08 | 43.5 | 1062296 | 676442 | 2.5 | 6 | 0.6 | 5.7 | 3035 | 0.66 |
| 2026-09-01 09:35 | 2026-09-01 02:35 | 2.6 | 864 | 0.1 | 44.1 | 959031 | 733735 | 2.5 | 5 | 2.8 | 5.9 | 3055 | 0.62 |
| 2026-09-01 09:40 | 2026-09-01 02:40 | 2.6 | 864 | 0.08 | 44.5 | 925185 | 690708 | 2.5 | 5 | 1.6 | 5.8 | 3084 | 0.63 |
| 2026-09-01 09:45 | 2026-09-01 02:45 | 2.6 | 864 | 0.09 | 43.8 | 1104941 | 709447 | 2.5 | 6 | 0.4 | 6.9 | 3047 | 0.62 |
| 2026-09-01 09:50 | 2026-09-01 02:50 | 2.7 | 864 | 0.09 | 44.6 | 1081889 | 750859 | 2.5 | 6 | 1 | 6.6 | 3053 | 0.56 |
| 2026-09-01 09:55 | 2026-09-01 02:55 | 2.7 | 864 | 0.09 | 44.2 | 1099031 | 718413 | 2.5 | 5 | 1.4 | 8 | 3077 | 0.56 |
| 2026-09-01 10:00 | 2026-09-01 03:00 | 2.7 | 864 | 0.08 | 44.9 | 858065 | 744982 | 20 | 5 | 411.5 | 7.5 | 3071 | 0.59 |
| 2026-09-01 10:05 | 2026-09-01 03:05 | 2.6 | 864 | 0.09 | 43.6 | 1035836 | 695771 | 21.1 | 6 | 411.1 | 6 | 3080 | 0.69 |
| 2026-09-01 10:10 | 2026-09-01 03:10 | 2.7 | 864 | 0.09 | 43.8 | 1109621 | 816838 | 20 | 5 | 410.4 | 7.1 | 3040 | 0.66 |
| 2026-09-01 10:15 | 2026-09-01 03:15 | 2.7 | 864 | 0.1 | 44 | 1027207 | 811332 | 20.2 | 5 | 411.3 | 5.7 | 3050 | 0.76 |
| 2026-09-01 10:20 | 2026-09-01 03:20 | 2.6 | 864 | 0.09 | 44.1 | 1031784 | 781427 | 20.3 | 5 | 410.3 | 7.6 | 3060 | 0.7 |
| 2026-09-01 10:25 | 2026-09-01 03:25 | 2.6 | 864 | 0.09 | 44.2 | 1011413 | 721284 | 2.5 | 5 | 0.7 | 8.2 | 3070 | 0.64 |
| 2026-09-01 10:30 | 2026-09-01 03:30 | 2.7 | 864 | 0.09 | 43.4 | 939214 | 761631 | 2.6 | 5 | 1.6 | 7.6 | 3074 | 0.64 |
| 2026-09-01 10:35 | 2026-09-01 03:35 | 2.7 | 864 | 0.09 | 44.1 | 1020786 | 793246 | 2.6 | 4 | 1.9 | 6.5 | 3082 | 0.63 |
| 2026-09-01 10:40 | 2026-09-01 03:40 | 2.7 | 864 | 0.09 | 44.4 | 958006 | 656641 | 2.6 | 5 | 3.4 | 7.1 | 3062 | 0.65 |
| 2026-09-01 10:45 | 2026-09-01 03:45 | 2.6 | 864 | 0.09 | 44.4 | 1088602 | 730245 | 2.6 | 5 | 0.4 | 6.6 | 3054 | 0.64 |
| 2026-09-01 10:50 | 2026-09-01 03:50 | 2.6 | 864 | 0.09 | 44.1 | 934489 | 758956 | 2.5 | 5 | 1.4 | 7.2 | 3053 | 0.64 |
| 2026-09-01 10:55 | 2026-09-01 03:55 | 2.6 | 864 | 0.09 | 44.7 | 1074857 | 688797 | 2.5 | 5 | 0.8 | 7 | 3075 | 0.66 |
| 2026-09-01 11:00 | 2026-09-01 04:00 | 2.7 | 864 | 0.09 | 45.3 | 1025552 | 706058 | 2.5 | 4 | 2.3 | 7.4 | 3063 | 0.65 |
| 2026-09-01 11:05 | 2026-09-01 04:05 | 2.6 | 864 | 0.09 | 45 | 1063637 | 739008 | 4 | 4 | 0.9 | 6.1 | 3064 | 0.53 |
| 2026-09-01 11:10 | 2026-09-01 04:10 | 2.7 | 864 | 0.1 | 44.3 | 970691 | 839025 | 2.6 | 5 | 1.4 | 7.6 | 3057 | 0.61 |
| 2026-09-01 11:15 | 2026-09-01 04:15 | 2.7 | 864 | 0.09 | 43.6 | 987199 | 710278 | 2.6 | 6 | 1.2 | 7 | 3046 | 0.64 |
| 2026-09-01 11:20 | 2026-09-01 04:20 | 2.7 | 864 | 0.1 | 45.6 | 1111160 | 853745 | 2.5 | 5 | 3.4 | 9.4 | 3065 | 0.56 |
| 2026-09-01 11:25 | 2026-09-01 04:25 | 2.7 | 864 | 0.1 | 44.8 | 1130158 | 797562 | 2.6 | 4 | 2.1 | 5.2 | 3075 | 0.6 |
| 2026-09-01 11:30 | 2026-09-01 04:30 | 2.7 | 864 | 0.1 | 43.6 | 1006808 | 770803 | 2.6 | 6 | 1.2 | 4.6 | 3066 | 0.68 |
| 2026-09-01 11:35 | 2026-09-01 04:35 | 2.6 | 864 | 0.09 | 44.7 | 1023971 | 691430 | 2.5 | 5 | 1.7 | 5.9 | 3067 | 0.56 |
| 2026-09-01 11:40 | 2026-09-01 04:40 | 2.7 | 864 | 0.1 | 44.2 | 1039488 | 751677 | 2.6 | 4 | 2.2 | 6.6 | 3076 | 0.63 |

… (8,583 more rows in the original file)

**Sheet: CDN hourly**

| CloudFront by hour and path |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Export as received. Pacific column added. 2,880 rows: 720 hours by 4 paths. |   |   |   |   |   |   |   |   |   |
| UTC | Pacific | Path | Requests | Hits | Misses | Bytes to viewers | Bytes from origin | 4xx | 5xx |
| 2026-09-01 07:00 | 2026-09-01 | /api/\* | 41 | 0 | 41 | 68031 | 68031 | 0 | 0 |
| 2026-09-01 07:00 | 2026-09-01 | /media/\* | 334 | 311 | 23 | 144021660 | 9851336 | 0 | 0 |
| 2026-09-01 07:00 | 2026-09-01 | /assets/\* | 240 | 237 | 3 | 27869167 | 348364 | 0 | 0 |
| 2026-09-01 07:00 | 2026-09-01 | default | 94 | 0 | 94 | 1864968 | 1864968 | 0 | 0 |
| 2026-09-01 08:00 | 2026-09-01 01:00 | /api/\* | 17 | 0 | 17 | 22785 | 22785 | 0 | 0 |
| 2026-09-01 08:00 | 2026-09-01 01:00 | /media/\* | 195 | 182 | 13 | 83265505 | 5274200 | 0 | 0 |
| 2026-09-01 08:00 | 2026-09-01 01:00 | /assets/\* | 191 | 189 | 2 | 22147261 | 231908 | 0 | 0 |
| 2026-09-01 08:00 | 2026-09-01 01:00 | default | 90 | 0 | 90 | 1790638 | 1790638 | 0 | 0 |
| 2026-09-01 09:00 | 2026-09-01 02:00 | /api/\* | 13 | 0 | 13 | 20802 | 20802 | 0 | 0 |
| 2026-09-01 09:00 | 2026-09-01 02:00 | /media/\* | 150 | 144 | 6 | 64935123 | 2390611 | 0 | 0 |
| 2026-09-01 09:00 | 2026-09-01 02:00 | /assets/\* | 172 | 169 | 3 | 20955105 | 365496 | 0 | 0 |
| 2026-09-01 09:00 | 2026-09-01 02:00 | default | 68 | 0 | 68 | 1333382 | 1333382 | 0 | 0 |
| 2026-09-01 10:00 | 2026-09-01 03:00 | /api/\* | 16 | 0 | 16 | 28148 | 28148 | 0 | 0 |
| 2026-09-01 10:00 | 2026-09-01 03:00 | /media/\* | 162 | 152 | 10 | 67379540 | 4009032 | 0 | 0 |
| 2026-09-01 10:00 | 2026-09-01 03:00 | /assets/\* | 205 | 204 | 1 | 24266488 | 118373 | 0 | 0 |
| 2026-09-01 10:00 | 2026-09-01 03:00 | default | 82 | 0 | 82 | 1627408 | 1627408 | 0 | 0 |
| 2026-09-01 11:00 | 2026-09-01 04:00 | /api/\* | 32 | 0 | 32 | 45312 | 45312 | 0 | 0 |
| 2026-09-01 11:00 | 2026-09-01 04:00 | /media/\* | 230 | 219 | 11 | 97502505 | 4542926 | 0 | 0 |
| 2026-09-01 11:00 | 2026-09-01 04:00 | /assets/\* | 197 | 195 | 2 | 23139882 | 234922 | 0 | 0 |
| 2026-09-01 11:00 | 2026-09-01 04:00 | default | 88 | 0 | 88 | 1743712 | 1743712 | 0 | 0 |
| 2026-09-01 12:00 | 2026-09-01 05:00 | /api/\* | 87 | 0 | 87 | 139945 | 139945 | 0 | 0 |
| 2026-09-01 12:00 | 2026-09-01 05:00 | /media/\* | 801 | 747 | 54 | 351136904 | 23975481 | 1 | 0 |
| 2026-09-01 12:00 | 2026-09-01 05:00 | /assets/\* | 269 | 266 | 3 | 32107627 | 358077 | 0 | 0 |
| 2026-09-01 12:00 | 2026-09-01 05:00 | default | 124 | 0 | 124 | 2444414 | 2444414 | 2 | 0 |
| 2026-09-01 13:00 | 2026-09-01 06:00 | /api/\* | 209 | 0 | 209 | 349442 | 349442 | 0 | 0 |
| 2026-09-01 13:00 | 2026-09-01 06:00 | /media/\* | 1766 | 1674 | 92 | 736190447 | 39518571 | 2 | 0 |
| 2026-09-01 13:00 | 2026-09-01 06:00 | /assets/\* | 414 | 411 | 3 | 47667426 | 345416 | 0 | 0 |
| 2026-09-01 13:00 | 2026-09-01 06:00 | default | 189 | 0 | 189 | 3737184 | 3737184 | 3 | 0 |
| 2026-09-01 14:00 | 2026-09-01 07:00 | /api/\* | 267 | 0 | 267 | 443469 | 443469 | 0 | 0 |
| 2026-09-01 14:00 | 2026-09-01 07:00 | /media/\* | 2666 | 2552 | 114 | 1127092319 | 48994357 | 1 | 0 |
| 2026-09-01 14:00 | 2026-09-01 07:00 | /assets/\* | 652 | 644 | 8 | 74966946 | 919839 | 0 | 0 |
| 2026-09-01 14:00 | 2026-09-01 07:00 | default | 253 | 0 | 253 | 4984138 | 4984138 | 5 | 0 |
| 2026-09-01 15:00 | 2026-09-01 08:00 | /api/\* | 322 | 0 | 322 | 532493 | 532493 | 1 | 0 |
| 2026-09-01 15:00 | 2026-09-01 08:00 | /media/\* | 2976 | 2866 | 110 | 1247374300 | 47573732 | 4 | 0 |
| 2026-09-01 15:00 | 2026-09-01 08:00 | /assets/\* | 662 | 659 | 3 | 80435207 | 364510 | 0 | 0 |
| 2026-09-01 15:00 | 2026-09-01 08:00 | default | 303 | 0 | 303 | 6014941 | 6014941 | 4 | 0 |
| 2026-09-01 16:00 | 2026-09-01 09:00 | /api/\* | 311 | 0 | 311 | 513906 | 513906 | 0 | 0 |
| 2026-09-01 16:00 | 2026-09-01 09:00 | /media/\* | 3257 | 3057 | 200 | 1347983666 | 83688323 | 0 | 0 |
| 2026-09-01 16:00 | 2026-09-01 09:00 | /assets/\* | 676 | 670 | 6 | 79497701 | 705600 | 0 | 0 |
| 2026-09-01 16:00 | 2026-09-01 09:00 | default | 316 | 0 | 316 | 6274369 | 6274369 | 0 | 0 |
| 2026-09-01 17:00 | 2026-09-01 10:00 | /api/\* | 295 | 0 | 295 | 478908 | 478908 | 0 | 0 |
| 2026-09-01 17:00 | 2026-09-01 10:00 | /media/\* | 3168 | 3028 | 140 | 1319089045 | 59396402 | 3 | 0 |
| 2026-09-01 17:00 | 2026-09-01 10:00 | /assets/\* | 700 | 695 | 5 | 90010462 | 642931 | 0 | 0 |
| 2026-09-01 17:00 | 2026-09-01 10:00 | default | 327 | 0 | 327 | 6455559 | 6455559 | 2 | 0 |
| 2026-09-01 18:00 | 2026-09-01 11:00 | /api/\* | 299 | 0 | 299 | 491018 | 491018 | 0 | 0 |
| 2026-09-01 18:00 | 2026-09-01 11:00 | /media/\* | 3041 | 2868 | 173 | 1230191168 | 69910482 | 3 | 0 |
| 2026-09-01 18:00 | 2026-09-01 11:00 | /assets/\* | 710 | 702 | 8 | 86576884 | 975514 | 0 | 0 |
| 2026-09-01 18:00 | 2026-09-01 11:00 | default | 307 | 0 | 307 | 6107735 | 6107735 | 4 | 0 |
| 2026-09-01 19:00 | 2026-09-01 12:00 | /api/\* | 301 | 0 | 301 | 494493 | 494493 | 1 | 0 |
| 2026-09-01 19:00 | 2026-09-01 12:00 | /media/\* | 3085 | 2938 | 147 | 1264274547 | 62844692 | 3 | 0 |
| 2026-09-01 19:00 | 2026-09-01 12:00 | /assets/\* | 737 | 730 | 7 | 88725501 | 842711 | 0 | 0 |
| 2026-09-01 19:00 | 2026-09-01 12:00 | default | 309 | 0 | 309 | 6091408 | 6091408 | 4 | 0 |
| 2026-09-01 20:00 | 2026-09-01 13:00 | /api/\* | 300 | 0 | 300 | 489065 | 489065 | 0 | 0 |
| 2026-09-01 20:00 | 2026-09-01 13:00 | /media/\* | 2901 | 2700 | 201 | 1267544512 | 89834995 | 6 | 0 |
| 2026-09-01 20:00 | 2026-09-01 13:00 | /assets/\* | 711 | 708 | 3 | 82063530 | 346259 | 0 | 0 |
| 2026-09-01 20:00 | 2026-09-01 13:00 | default | 278 | 0 | 278 | 5481107 | 5481107 | 4 | 0 |
| 2026-09-01 21:00 | 2026-09-01 14:00 | /api/\* | 266 | 0 | 266 | 439932 | 439932 | 0 | 0 |

… (2,823 more rows in the original file)

**Sheet: CDN hour totals**

| All paths added together, by hour |   |   |   |   |
|---|---|---|---|---|
| Formulas over CDN hourly. Mbps = bytes x 8 / 3,600 seconds / 1,000,000. |   |   |   |   |
| Pacific hour start | Requests | Bytes to viewers | Mbps, hour average | 5xx |
| 2026-09-01 | 709 | 173823826 | 0.3863 | 0 |
| 2026-09-01 01:00 | 493 | 107226189 | 0.2383 | 0 |
| 2026-09-01 02:00 | 403 | 87244412 | 0.1939 | 0 |
| 2026-09-01 03:00 | 465 | 93301584 | 0.2073 | 0 |
| 2026-09-01 04:00 | 547 | 122431411 | 0.2721 | 0 |
| 2026-09-01 05:00 | 1281 | 385828890 | 0.8574 | 0 |
| 2026-09-01 06:00 | 2578 | 787944499 | 1.751 | 0 |
| 2026-09-01 07:00 | 3838 | 1207486872 | 2.6833 | 0 |
| 2026-09-01 08:00 | 4263 | 1334356941 | 2.9652 | 0 |
| 2026-09-01 09:00 | 4560 | 1434269642 | 3.1873 | 0 |
| 2026-09-01 10:00 | 4490 | 1416033974 | 3.1467 | 0 |
| 2026-09-01 11:00 | 4357 | 1323366805 | 2.9408 | 0 |
| 2026-09-01 12:00 | 4432 | 1359585949 | 3.0213 | 0 |
| 2026-09-01 13:00 | 4190 | 1355578214 | 3.0124 | 0 |
| 2026-09-01 14:00 | 3867 | 1187348997 | 2.6386 | 0 |
| 2026-09-01 15:00 | 3887 | 1255201305 | 2.7893 | 0 |
| 2026-09-01 16:00 | 4231 | 1303754599 | 2.8972 | 0 |
| 2026-09-01 17:00 | 4472 | 1379769054 | 3.0662 | 0 |
| 2026-09-01 18:00 | 5196 | 1716731831 | 3.815 | 0 |
| 2026-09-01 19:00 | 5530 | 1775258665 | 3.945 | 0 |
| 2026-09-01 20:00 | 5366 | 1750662413 | 3.8904 | 0 |
| 2026-09-01 21:00 | 4379 | 1433965271 | 3.1866 | 0 |
| 2026-09-01 22:00 | 2619 | 791572139 | 1.759 | 0 |
| 2026-09-01 23:00 | 1425 | 430691291 | 0.9571 | 0 |
| 2026-09-02 | 702 | 176262938 | 0.3917 | 0 |
| 2026-09-02 01:00 | 527 | 111497824 | 0.2478 | 0 |
| 2026-09-02 02:00 | 451 | 81924501 | 0.1821 | 0 |
| 2026-09-02 03:00 | 428 | 74987131 | 0.1666 | 0 |
| 2026-09-02 04:00 | 581 | 145278092 | 0.3228 | 0 |
| 2026-09-02 05:00 | 1404 | 387956396 | 0.8621 | 0 |
| 2026-09-02 06:00 | 2840 | 865676250 | 1.9237 | 0 |
| 2026-09-02 07:00 | 4064 | 1213048913 | 2.6957 | 0 |
| 2026-09-02 08:00 | 4586 | 1497205937 | 3.3271 | 0 |
| 2026-09-02 09:00 | 4755 | 1513716056 | 3.3638 | 0 |
| 2026-09-02 10:00 | 5052 | 1591105593 | 3.5358 | 0 |
| 2026-09-02 11:00 | 4704 | 1495382972 | 3.3231 | 0 |
| 2026-09-02 12:00 | 4851 | 1530266073 | 3.4006 | 0 |
| 2026-09-02 13:00 | 4586 | 1408250817 | 3.1294 | 0 |
| 2026-09-02 14:00 | 4279 | 1373421527 | 3.052 | 0 |
| 2026-09-02 15:00 | 4317 | 1349096493 | 2.998 | 0 |
| 2026-09-02 16:00 | 4432 | 1451459029 | 3.2255 | 0 |
| 2026-09-02 17:00 | 5012 | 1564763053 | 3.4773 | 0 |
| 2026-09-02 18:00 | 5655 | 1804100344 | 4.0091 | 0 |
| 2026-09-02 19:00 | 6201 | 1890147470 | 4.2003 | 0 |
| 2026-09-02 20:00 | 5898 | 1915762317 | 4.2572 | 0 |
| 2026-09-02 21:00 | 4668 | 1484160092 | 3.2981 | 0 |
| 2026-09-02 22:00 | 2867 | 906006741 | 2.0133 | 0 |
| 2026-09-02 23:00 | 1528 | 419254160 | 0.9317 | 0 |
| 2026-09-03 | 798 | 204636555 | 0.4547 | 0 |
| 2026-09-03 01:00 | 551 | 122034719 | 0.2712 | 0 |
| 2026-09-03 02:00 | 475 | 94857694 | 0.2108 | 0 |
| 2026-09-03 03:00 | 424 | 83229078 | 0.185 | 0 |
| 2026-09-03 04:00 | 667 | 160528738 | 0.3567 | 0 |
| 2026-09-03 05:00 | 1468 | 425497328 | 0.9455 | 0 |
| 2026-09-03 06:00 | 2928 | 943919401 | 2.0976 | 0 |
| 2026-09-03 07:00 | 4121 | 1319337907 | 2.9319 | 0 |
| 2026-09-03 08:00 | 4736 | 1497033412 | 3.3267 | 0 |

… (663 more rows in the original file)

**Sheet: Access log by minute**

| web01 access log, September 19, 12:00 to 12:30 PM |   |   |   |   |
|---|---|---|---|---|
| Every one of the 111,760 lines in access.log-20260919T19.gz, counted by minute, kind of request and answer. 504 = web01 gave up after 10 seconds. 499 = the visitor left before the answer. |   |   |   |   |
| Minute (Pacific) | Request | Status | Requests | Total seconds |
| 2026-09-19 12:00 | Home and sales list | 200 | 8 | 1.586 |
| 2026-09-19 12:00 | Lot page | 200 | 37 | 6.057 |
| 2026-09-19 12:00 | Placing a bid | 200 | 15 | 1.299 |
| 2026-09-19 12:00 | Price refresh | 200 | 3594 | 177.157 |
| 2026-09-19 12:00 | Sale page | 200 | 5 | 1.037 |
| 2026-09-19 12:00 | Scripts, styles, fonts | 200 | 1 | 0.002 |
| 2026-09-19 12:01 | Home and sales list | 200 | 6 | 1.088 |
| 2026-09-19 12:01 | Lot page | 200 | 23 | 3.951 |
| 2026-09-19 12:01 | Placing a bid | 200 | 14 | 1.349 |
| 2026-09-19 12:01 | Price refresh | 200 | 3596 | 178.05 |
| 2026-09-19 12:01 | Sale page | 200 | 255 | 43.245 |
| 2026-09-19 12:01 | Scripts, styles, fonts | 200 | 1 | 0.002 |
| 2026-09-19 12:02 | Home and sales list | 200 | 8 | 1.264 |
| 2026-09-19 12:02 | Lot page | 200 | 26 | 4.361 |
| 2026-09-19 12:02 | Placing a bid | 200 | 34 | 3.126 |
| 2026-09-19 12:02 | Price refresh | 200 | 3589 | 177.563 |
| 2026-09-19 12:02 | Sale page | 200 | 8 | 1.445 |
| 2026-09-19 12:02 | Scripts, styles, fonts | 200 | 1 | 0.002 |
| 2026-09-19 12:03 | Home and sales list | 200 | 6 | 0.759 |
| 2026-09-19 12:03 | Lot page | 200 | 53 | 8.594 |
| 2026-09-19 12:03 | Placing a bid | 200 | 26 | 2.487 |
| 2026-09-19 12:03 | Price refresh | 200 | 3600 | 176.925 |
| 2026-09-19 12:03 | Sale page | 200 | 4 | 0.96 |
| 2026-09-19 12:04 | Home and sales list | 200 | 6 | 0.89 |
| 2026-09-19 12:04 | Lot page | 200 | 33 | 5.575 |
| 2026-09-19 12:04 | Placing a bid | 200 | 27 | 2.421 |
| 2026-09-19 12:04 | Price refresh | 200 | 3606 | 178.97 |
| 2026-09-19 12:04 | Sale page | 200 | 5 | 0.766 |
| 2026-09-19 12:04 | Scripts, styles, fonts | 200 | 2 | 0.004 |
| 2026-09-19 12:05 | Home and sales list | 200 | 9 | 1.533 |
| 2026-09-19 12:05 | Lot page | 200 | 28 | 4.361 |
| 2026-09-19 12:05 | Placing a bid | 200 | 22 | 2.12 |
| 2026-09-19 12:05 | Price refresh | 200 | 3608 | 178.04 |
| 2026-09-19 12:05 | Sale page | 200 | 11 | 1.582 |
| 2026-09-19 12:05 | Scripts, styles, fonts | 200 | 3 | 0.006 |
| 2026-09-19 12:06 | Home and sales list | 200 | 5 | 0.812 |
| 2026-09-19 12:06 | Lot page | 200 | 34 | 5.822 |
| 2026-09-19 12:06 | Placing a bid | 200 | 17 | 1.42 |
| 2026-09-19 12:06 | Price refresh | 200 | 3609 | 179.708 |
| 2026-09-19 12:06 | Sale page | 200 | 253 | 42.296 |
| 2026-09-19 12:07 | Home and sales list | 200 | 3 | 0.579 |
| 2026-09-19 12:07 | Lot page | 200 | 38 | 5.561 |
| 2026-09-19 12:07 | Placing a bid | 200 | 21 | 2.077 |
| 2026-09-19 12:07 | Price refresh | 200 | 3610 | 177.816 |
| 2026-09-19 12:07 | Sale page | 200 | 5 | 0.873 |
| 2026-09-19 12:07 | Scripts, styles, fonts | 200 | 3 | 0.006 |
| 2026-09-19 12:08 | Home and sales list | 200 | 6 | 1.175 |
| 2026-09-19 12:08 | Lot page | 200 | 31 | 5.675 |
| 2026-09-19 12:08 | Placing a bid | 200 | 19 | 1.715 |
| 2026-09-19 12:08 | Price refresh | 200 | 3609 | 179.61 |
| 2026-09-19 12:08 | Sale page | 200 | 4 | 0.565 |
| 2026-09-19 12:09 | Home and sales list | 200 | 5 | 1.029 |
| 2026-09-19 12:09 | Lot page | 200 | 39 | 6.076 |
| 2026-09-19 12:09 | Placing a bid | 200 | 24 | 2.261 |
| 2026-09-19 12:09 | Price refresh | 200 | 3607 | 178.801 |
| 2026-09-19 12:09 | Sale page | 200 | 5 | 0.8 |
| 2026-09-19 12:09 | Scripts, styles, fonts | 200 | 2 | 0.004 |

… (231 more rows in the original file)

**Sheet: Response times**

| How fast web01 answered, September 19 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Medians and 95th percentiles worked out from every line of the saved log (values, not formulas; the log has 111,760 lines). Counts and failures are formulas over Access log by minute. |   |   |   |   |   |   |   |   |   |   |
| Request | 12:00 to 12:13 requests | Median s | 95th percentile s | Failed | Failed % | 12:13 to 12:30 requests | Median s | 95th percentile s | Failed | Failed % |
| Price refresh | 46869 | 0.047 | 0.08 | 0 | 0 | 60990 | 6.314 | 10.005 | 26834 | 0.44 |
| Sale page | 831 | 0.162 | 0.2695 | 0 | 0 | 1138 | 6.055 | 10.005 | 502 | 0.4411 |
| Lot page | 439 | 0.157 | 0.275 | 0 | 0 | 546 | 7.8975 | 10.005 | 269 | 0.4927 |
| Placing a bid | 303 | 0.088 | 0.1529 | 0 | 0 | 437 | 6.022 | 10.005 | 187 | 0.4279 |
| Home and sales list | 82 | 0.1615 | 0.2869 | 0 | 0 | 87 | 5.176 | 10.0057 | 33 | 0.3793 |
| Scripts, styles, fonts | 18 | 0.002 | 0.002 | 0 | 0 | 20 | 0.002 | 0.002 | 0 | 0 |
| Seconds between successful refreshes on one open page |   |   |   |   |   |   |   |   |   |   |
| Values from the log: same visitor, same page of the sale, one 200 answer to the next. The log keeps whole seconds. |   |   |   |   |   |   |   |   |   |   |
| Window | Pairs | Median s | 95th percentile s | Longest s |   |   |   |   |   |   |
| 12:00 to 12:13 | 45739 | 5 | 5 | 6 |   |   |   |   |   |   |
| 12:20 to 12:30 | 16230 | 8 | 27 | 76 |   |   |   |   |   |   |
| Size of one refresh answer, median bytes (status 200) | 1889 |   |   |   |   |   |   |   |   |   |

**Sheet: Query stats**

| pg\_stat\_statements, before and after the September 19 close |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counters run from the last reset, August 30, 1:00 AM Pacific. The window figures are the 2:00 PM snapshot less the 10:00 AM snapshot (formulas). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Query | Calls at 10:00 AM | Total ms at 10:00 AM | Calls at 2:00 PM | Total ms at 2:00 PM | Longest ms since reset | Blocks hit at 10:00 AM | Blocks hit at 2:00 PM | Calls in window | ms in window | Mean ms in window | Share of database time | Blocks per call | Mean ms before 10:00 AM |
| SELECT amount, bidder\_id, placed\_at FROM bids WHERE sale\_id = \$1 AND lot\_id = \$2 AND voided\_at IS NULL ORDER BY amount DESC, placed\_at ASC LIMIT \$3 | 5807543 | 2,587,838.40 | 13609499 | 10790101 | 618.9 | 447412224 | 1955869032 | 7801956 | 8,202,262.60 | 1.0513 | 0.9751 | 193.343 | 0.4456 |
| SELECT id, lot\_no, title, closes\_at, extended\_until, status FROM lots WHERE sale\_id = \$1 ORDER BY lot\_no LIMIT \$2 OFFSET \$3 | 591334 | 66229.4 | 1246965 | 143594 | 141.3 | 18331354 | 38655915 | 655631 | 77364.5 | 0.118 | 0.0092 | 31 | 0.112 |
| SELECT s.sale\_no, c.name, count(\*) AS lots, sum(b.amount) AS hammer, sum(b.amount \* c.rate) AS commission FROM bids b JOIN lots l ON l.id = b.lot\_id JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE b.amount = (SELECT max(amount) FROM bids b2 WHERE b2.lot\_id = … | 486 | 3,354,566.40 | 490 | 3,387,424.80 | 11873.6 | 46709460 | 47183060 | 4 | 32858.4 | 8214.6 | 0.0039 | 118400 | 6902.4 |
| SELECT lot\_id, max\_amount FROM proxy\_bids WHERE bidder\_id = \$1 AND lot\_id = ANY(\$2) | 338773 | 17616.2 | 858898 | 49343.8 | 90.2 | 3048957 | 8770332 | 520125 | 31727.6 | 0.061 | 0.0038 | 11 | 0.052 |
| SELECT id, bidder\_id, expires\_at FROM web\_sessions WHERE token\_hash = \$1 | 662915 | 20550.4 | 1327920 | 42495.5 | 104.7 | 2651660 | 5311680 | 665005 | 21945.1 | 0.033 | 0.0026 | 4 | 0.031 |
| INSERT INTO bids (lot\_id, bidder\_id, amount, proxy, placed\_at) VALUES (\$1,\$2,\$3,\$4,now()) RETURNING id | 11106 | 21101.4 | 16830 | 34266.6 | 244.8 | 244332 | 370260 | 5724 | 13165.2 | 2.3 | 0.0016 | 22 | 1.9 |
| SELECT l.id, l.title, ts\_rank(l.search\_vec, q) AS r FROM lots l, plainto\_tsquery(\$1) q WHERE l.search\_vec @@ q AND l.sale\_id = ANY(\$2) ORDER BY r DESC LIMIT \$3 | 37580 | 556184 | 38310 | 567353 | 742 | 15407800 | 15707100 | 730 | 11169 | 15.3 | 0.0013 | 410 | 14.8 |
| SELECT key, value FROM settings | 662915 | 7955 | 1322196 | 15866.4 | 21 | 1325830 | 2644392 | 659281 | 7911.4 | 0.012 | 0.0009 | 2 | 0.012 |
| SELECT id, s3\_key, width, height, sort FROM lot\_photos WHERE lot\_id = \$1 ORDER BY sort | 1109513 | 94308.6 | 1156050 | 98357.3 | 97.3 | 8876104 | 9248400 | 46537 | 4048.7 | 0.087 | 0.0005 | 8 | 0.085 |
| SELECT count(\*) FROM web\_sessions WHERE last\_seen\_at &gt; now() - interval \$1 | 26900 | 69940 | 27380 | 72244 | 61.3 | 5702800 | 5890000 | 480 | 2304 | 4.8 | 0.0003 | 390 | 2.6 |
| SELECT r.bidder\_id, b.display\_no, r.approved\_at, r.credit\_limit FROM registrations r JOIN bidders b ON b.id = r.bidder\_id WHERE r.sale\_id = \$1 AND r.bidder\_id = \$2 | 16913 | 2706.1 | 28361 | 4652.2 | 20.1 | 152217 | 255249 | 11448 | 1946.1 | 0.17 | 0.0002 | 9 | 0.16 |
| SELECT l.\*, c.name AS consignor\_name, s.sale\_no FROM lots l JOIN consignors c ON c.id = l.consignor\_id JOIN sales s ON s.id = l.sale\_id WHERE l.id = \$1 | 98424 | 40353.8 | 102074 | 41959.8 | 131.7 | 1377936 | 1429036 | 3650 | 1606 | 0.44 | 0.0002 | 14 | 0.41 |
| UPDATE web\_sessions SET last\_seen\_at = now() WHERE id = \$1 | 178953 | 25053.4 | 188078 | 26422.2 | 71.4 | 1252671 | 1316546 | 9125 | 1368.8 | 0.15 | 0.0002 | 7 | 0.14 |
| INSERT INTO audit\_log (actor, action, entity, entity\_id, at) VALUES (\$1,\$2,\$3,\$4,now()) | 18830 | 2259.6 | 24874 | 3105.8 | 18.9 | 94150 | 124370 | 6044 | 846.2 | 0.14 | 0.0001 | 5 | 0.12 |
| SELECT id, sale\_no, title, starts\_at, status FROM sales WHERE starts\_at &gt; now() - interval \$1 ORDER BY starts\_at | 53686 | 10200.3 | 56423 | 10720.4 | 12.2 | 322116 | 338538 | 2737 | 520.1 | 0.19 | 0.0001 | 6 | 0.19 |
| UPDATE lots SET extended\_until = \$1 WHERE id = \$2 AND closes\_at &gt; now() | 37 | 40.7 | 168 | 224.1 | 31.6 | 333 | 1512 | 131 | 183.4 | 1.4 | 0 | 9 | 1.1 |
| INSERT INTO client\_sessions (session\_id, started\_at, ua, screen, net, landing) VALUES (\$1,\$2,\$3,\$4,\$5,\$6) | 11713 | 2459.7 | 12460 | 2639 | 22 | 70278 | 74760 | 747 | 179.3 | 0.24 | 0 | 6 | 0.21 |
| DELETE FROM web\_sessions WHERE expires\_at &lt; now() | 448 | 17113.6 | 452 | 17277.6 | 402.5 | 1299200 | 1310800 | 4 | 164 | 41 | 0 | 2900 | 38.2 |
| SELECT id, email, status, deposit\_hold FROM bidders WHERE email = \$1 | 2911 | 262 | 3099 | 280.8 | 8.8 | 11644 | 12396 | 188 | 18.8 | 0.1 | 0 | 4 | 0.09 |
| SELECT id, s3\_key FROM lot\_photos p JOIN lots l ON l.id = p.lot\_id WHERE l.sale\_id = \$1 ORDER BY p.id | 3 | 1237.8 | 3 | 1237.8 | 688.2 | 43200 | 43200 | 0 | 0 |   | 0 |   | 412.6 |
| UPDATE lot\_photos SET tiles\_at = now(), tile\_count = \$1 WHERE id = \$2 | 21667 | 7150.1 | 21667 | 7150.1 | 48 | 238337 | 238337 | 0 | 0 |   | 0 |   | 0.33 |

**Sheet: Slow query log**

| ring-prod log, queries over 1 second, September 19 |   |   |   |   |
|---|---|---|---|---|
| All "duration" lines in postgresql.log.2026-09-19.txt. The log covers the UTC day: Friday 5:00 PM to Saturday 5:00 PM Pacific. It only records queries of 1 second or more. |   |   |   |   |
| Logged (UTC) | Logged (Pacific) | Seconds | Who | What |
| 2026-09-19 00:05 | 2026-09-18 17:05 | 7.5055 | backoffice | Hourly commission report |
| 2026-09-19 01:05 | 2026-09-18 18:05 | 7.3519 | backoffice | Hourly commission report |
| 2026-09-19 02:05 | 2026-09-18 19:05 | 7.8558 | backoffice | Hourly commission report |
| 2026-09-19 03:05 | 2026-09-18 20:05 | 7.7275 | backoffice | Hourly commission report |
| 2026-09-19 04:05 | 2026-09-18 21:05 | 7.579 | backoffice | Hourly commission report |
| 2026-09-19 05:05 | 2026-09-18 22:05 | 7.2841 | backoffice | Hourly commission report |
| 2026-09-19 06:05 | 2026-09-18 23:05 | 7.6414 | backoffice | Hourly commission report |
| 2026-09-19 07:05 | 2026-09-19 00:05 | 7.7987 | backoffice | Hourly commission report |
| 2026-09-19 08:05 | 2026-09-19 01:05 | 7.5317 | backoffice | Hourly commission report |
| 2026-09-19 09:05 | 2026-09-19 02:05 | 7.5589 | backoffice | Hourly commission report |
| 2026-09-19 10:05 | 2026-09-19 03:05 | 7.5783 | backoffice | Hourly commission report |
| 2026-09-19 11:05 | 2026-09-19 04:05 | 7.3759 | backoffice | Hourly commission report |
| 2026-09-19 12:05 | 2026-09-19 05:05 | 7.6331 | backoffice | Hourly commission report |
| 2026-09-19 13:05 | 2026-09-19 06:05 | 7.796 | backoffice | Hourly commission report |
| 2026-09-19 14:05 | 2026-09-19 07:05 | 7.7882 | backoffice | Hourly commission report |
| 2026-09-19 15:05 | 2026-09-19 08:05 | 7.7481 | backoffice | Hourly commission report |
| 2026-09-19 15:22 | 2026-09-19 08:22 | 2.2814 | backoffice | Back-office export (COPY) |
| 2026-09-19 16:05 | 2026-09-19 09:05 | 7.3193 | backoffice | Hourly commission report |
| 2026-09-19 17:05 | 2026-09-19 10:05 | 8.1021 | backoffice | Hourly commission report |
| 2026-09-19 18:05 | 2026-09-19 11:05 | 8.1904 | backoffice | Hourly commission report |
| 2026-09-19 19:05 | 2026-09-19 12:05 | 8.372 | backoffice | Hourly commission report |
| 2026-09-19 20:05 | 2026-09-19 13:05 | 8.1939 | backoffice | Hourly commission report |
| 2026-09-19 21:05 | 2026-09-19 14:05 | 7.6664 | backoffice | Hourly commission report |
| 2026-09-19 21:16 | 2026-09-19 14:16 | 3.9141 | backoffice | Back-office export (COPY) |
| 2026-09-19 22:05 | 2026-09-19 15:05 | 7.6551 | backoffice | Hourly commission report |
| 2026-09-19 23:05 | 2026-09-19 16:05 | 7.617 | backoffice | Hourly commission report |

**Sheet: Sessions**

| Client sessions, September 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18,480 rows as received. The 2,880 StatusHarbor monitor rows are at the bottom (row 15605 on) and left out of every share. Bidder numbers are replaced with random keys. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session | Started (Pacific) | Device as recorded | System as recorded | System version | Browser | Version | Screen | Connection type | Downlink Mbps | First page KB | First page load ms | First byte ms | Bidder key | Bids placed | Real device |
| 884215 | 2026-09-01 00:18 | desktop | Windows | 10 | Edge | 152 | 1536x864 | 4g | 1.65 | 5973 | 5571 | 135 |   | 0 | desktop |
| 884221 | 2026-09-01 01:33 | mobile | iOS | 18.7 | Facebook in-app | 528 | 393x852 |   |   | 7620 | 6337 | 424 |   | 0 | mobile |
| 884223 | 2026-09-01 01:58 | mobile | iOS | 18.7 | Safari | 26.4 | 390x844 |   |   | 6999 | 5928 | 405 |   | 0 | mobile |
| 884225 | 2026-09-01 02:14 | desktop | macOS | 10.15.7 | Safari | 18.6 | 810x1080 |   |   | 7570 | 2379 | 298 | K0836 | 3 | tablet |
| 884228 | 2026-09-01 02:40 | mobile | iOS | 18.7 | Safari | 26.4 | 402x874 |   |   | 15420 | 6359 | 349 | K0319 | 3 | mobile |
| 884230 | 2026-09-01 02:48 | mobile | iOS | 18.7 | Safari | 26.4 | 440x956 |   |   | 8226 | 8125 | 351 | K1226 | 1 | mobile |
| 884232 | 2026-09-01 03:07 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 7525 | 6022 | 156 |   | 0 | mobile |
| 884238 | 2026-09-01 04:21 | mobile | iOS | 18.7 | Safari | 26.5 | 393x852 |   |   | 8521 | 4968 | 273 |   | 0 | mobile |
| 884240 | 2026-09-01 04:41 | desktop | Windows | 10 | Chrome | 152 | 1920x1080 | 4g | 9.7 | 10191 | 1911 | 377 | K0487 | 3 | desktop |
| 884242 | 2026-09-01 04:58 | tablet | iPadOS | 16.7 | Chrome | 147 | 820x1180 |   |   | 5997 | 15373 | 547 | K0891 | 1 | tablet |
| 884244 | 2026-09-01 05:13 | desktop | Windows | 10 | Chrome | 152 | 1536x864 | 4g | 8.75 | 4908 | 4950 | 271 |   | 0 | desktop |
| 884246 | 2026-09-01 05:26 | mobile | iOS | 18.7 | Safari | 26.4 | 390x844 |   |   | 7691 | 3115 | 178 |   | 0 | mobile |
| 884248 | 2026-09-01 05:33 | mobile | Android | 10 | Chrome | 152 | 412x915 | 3g | 0.65 | 5467 | 24032 | 549 |   | 0 | mobile |
| 884249 | 2026-09-01 05:43 | mobile | Android | 10 | Chrome | 153 | 384x832 | 4g | 5.35 | 8652 | 6223 | 491 |   | 0 | mobile |
| 884251 | 2026-09-01 05:52 | desktop | macOS | 10.15.7 | Safari | 18.6 | 810x1080 |   |   | 9839 | 5524 | 277 | K1286 | 8 | tablet |
| 884253 | 2026-09-01 06:02 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 9363 | 3414 | 310 |   | 0 | mobile |
| 884254 | 2026-09-01 06:04 | mobile | Android | 10 | Chrome | 152 | 360x800 | 4g | 8.25 | 11515 | 5544 | 320 |   | 0 | mobile |
| 884255 | 2026-09-01 06:09 | mobile | iOS | 18.7 | Safari | 26.4 | 375x812 |   |   | 5292 | 13356 | 410 |   | 0 | mobile |
| 884256 | 2026-09-01 06:10 | tablet | Android | 10 | Chrome | 153 | 800x1280 | 4g | 4.55 | 9937 | 17296 | 484 |   | 0 | tablet |
| 884259 | 2026-09-01 06:38 | desktop | macOS | 10.15.7 | Safari | 26.4 | 820x1180 |   |   | 8184 | 4700 | 389 | K0172 | 16 | tablet |
| 884260 | 2026-09-01 06:39 | desktop | Windows | 10 | Chrome | 152 | 1920x1080 | 4g | 2.3 | 8019 | 3343 | 525 | K0872 | 4 | desktop |
| 884262 | 2026-09-01 06:45 | mobile | Android | 14 | Facebook in-app | 528 | 384x832 | 4g | 10 | 7055 | 8576 | 364 |   | 0 | mobile |
| 884263 | 2026-09-01 06:47 | desktop | macOS | 10.15.7 | Safari | 26.5 | 1920x1080 |   |   | 6940 | 2891 | 441 |   | 0 | desktop |
| 884264 | 2026-09-01 06:53 | desktop | Windows | 10 | Edge | 152 | 1536x864 | 4g | 10 | 8260 | 2961 | 231 |   | 0 | desktop |
| 884265 | 2026-09-01 06:57 | desktop | Windows | 10 | Edge | 152 | 2560x1440 | 4g | 8.9 | 8186 | 4416 | 486 | K1134 | 0 | desktop |
| 884266 | 2026-09-01 06:58 | mobile | iOS | 18.7 | Safari | 26.5 | 430x932 |   |   | 11325 | 15164 | 192 | K0022 | 1 | mobile |
| 884268 | 2026-09-01 07:07 | desktop | macOS | 10.15.7 | Safari | 26.5 | 1512x982 |   |   | 7466 | 8757 | 901 | K0469 | 6 | desktop |
| 884270 | 2026-09-01 07:20 | desktop | Windows | 10 | Edge | 152 | 1280x720 | 3g | 0.55 | 12449 | 3995 | 421 | K0641 | 2 | desktop |
| 884271 | 2026-09-01 07:20 | mobile | iOS | 18.6 | Safari | 18.6 | 393x852 |   |   | 5584 | 16764 | 429 |   | 0 | mobile |
| 884272 | 2026-09-01 07:20 | mobile | Android | 10 | Samsung Internet | 29 | 412x892 | 4g | 3.3 | 9761 | 6291 | 190 |   | 0 | mobile |
| 884273 | 2026-09-01 07:26 | mobile | Android | 10 | Chrome | 153 | 412x915 | 4g | 10 | 4748 | 4232 | 109 |   | 0 | mobile |
| 884274 | 2026-09-01 07:26 | mobile | Android | 10 | Chrome | 153 | 360x800 | 4g | 3.15 | 5365 | 11419 | 334 |   | 0 | mobile |
| 884276 | 2026-09-01 07:34 | desktop | Windows | 10 | Chrome | 151 | 2560x1440 | 3g | 1.5 | 7113 | 7694 | 411 |   | 0 | desktop |
| 884277 | 2026-09-01 07:38 | mobile | iOS | 18.6 | Safari | 18.6 | 390x844 |   |   | 6736 | 9301 | 323 |   | 0 | mobile |
| 884278 | 2026-09-01 07:38 | desktop | Windows | 10 | Chrome | 153 | 1536x864 | 4g | 10 | 6380 | 2986 | 252 |   | 0 | desktop |
| 884279 | 2026-09-01 07:39 | mobile | iOS | 18.7 | Safari | 26.4 | 440x956 |   |   | 12362 | 7621 | 350 |   | 0 | mobile |
| 884280 | 2026-09-01 07:41 | mobile | iOS | 18.7 | Safari | 26.5 | 402x874 |   |   | 9375 | 3525 | 556 |   | 0 | mobile |
| 884281 | 2026-09-01 07:42 | desktop | Windows | 10 | Edge | 152 | 1600x900 | 3g | 0.7 | 7221 | 5610 | 280 | K0130 | 5 | desktop |
| 884282 | 2026-09-01 07:44 | mobile | Android | 10 | Chrome | 152 | 384x832 | 4g | 4.6 | 7465 | 18712 | 144 | K0074 | 0 | mobile |
| 884284 | 2026-09-01 07:46 | mobile | iOS | 18.7 | Chrome | 152 | 430x932 |   |   | 8747 | 6047 | 207 |   | 0 | mobile |
| 884285 | 2026-09-01 07:49 | mobile | iOS | 18.7 | Safari | 26.5 | 393x852 |   |   | 10748 | 4751 | 237 |   | 0 | mobile |
| 884286 | 2026-09-01 07:51 | mobile | Android | 10 | Chrome | 152 | 393x873 | 4g | 10 | 5550 | 8987 | 307 |   | 0 | mobile |
| 884288 | 2026-09-01 08:09 | desktop | Windows | 10 | Chrome | 152 | 1366x768 | 4g | 10 | 14825 | 3054 | 376 | K0662 | 2 | desktop |
| 884289 | 2026-09-01 08:13 | mobile | iOS | 18.7 | Facebook in-app | 528 | 393x852 |   |   | 7960 | 11878 | 335 |   | 0 | mobile |
| 884291 | 2026-09-01 08:16 | mobile | iOS | 18.7 | Facebook in-app | 528 | 390x844 |   |   | 6153 | 4795 | 194 |   | 0 | mobile |
| 884292 | 2026-09-01 08:17 | mobile | Android | 10 | Samsung Internet | 29 | 360x800 | 4g | 10 | 8050 | 10229 | 501 |   | 0 | mobile |
| 884293 | 2026-09-01 08:23 | mobile | iOS | 18.6 | Safari | 18.6 | 390x844 |   |   | 8600 | 9876 | 360 | K1154 | 5 | mobile |
| 884294 | 2026-09-01 08:24 | mobile | Android | 10 | Chrome | 153 | 393x873 | 3g | 1.45 | 6677 | 8922 | 307 |   | 0 | mobile |
| 884295 | 2026-09-01 08:26 | mobile | iOS | 18.7 | Chrome | 152 | 390x844 |   |   | 12792 | 4371 | 419 |   | 0 | mobile |
| 884297 | 2026-09-01 08:30 | mobile | iOS | 18.6 | Safari | 18.6 | 402x874 |   |   | 7292 | 3594 | 311 |   | 0 | mobile |
| 884298 | 2026-09-01 08:33 | mobile | iOS | 18.6 | Safari | 18.6 | 375x812 |   |   | 5359 | 7785 | 314 | K0001 | 0 | mobile |
| 884299 | 2026-09-01 08:35 | mobile | Android | 10 | Chrome | 152 | 360x800 | 2g | 0.25 | 6418 | 48477 | 123 |   | 0 | mobile |
| 884300 | 2026-09-01 08:35 | desktop | macOS | 10.15.7 | Chrome | 152 | 1470x956 | 4g | 10 | 8332 | 4358 | 287 |   | 0 | desktop |
| 884301 | 2026-09-01 08:36 | desktop | Windows | 10 | Edge | 152 | 1366x768 | 4g | 10 | 10703 | 3971 | 247 |   | 0 | desktop |
| 884302 | 2026-09-01 08:39 | desktop | Windows | 10 | Chrome | 152 | 2560x1440 | 4g | 10 | 10446 | 5892 | 128 |   | 0 | desktop |
| 884303 | 2026-09-01 08:40 | desktop | Windows | 10 | Chrome | 153 | 2560x1440 | 4g | 7.55 | 4995 | 2990 | 400 |   | 0 | desktop |
| 884304 | 2026-09-01 08:40 | desktop | macOS | 10.15.7 | Safari | 18.6 | 1024x1366 |   |   | 5358 | 4335 | 403 | K0673 | 12 | tablet |

… (18,423 more rows and more columns in the original file)

**Sheet: Browsers and devices**

| Shares of sessions and bids |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Formulas over Sessions, StatusHarbor left out. Each bidder was seen on one kind of device only, so bidder counts add up. |   |   |   |   |   |   |
| Group | Sessions | % of sessions | Bidders signed in | Bidders who placed a bid | Bids | % of bids |
| All |   |   |   |   |   |   |
| All visitors | 15600 | 1 | 1294 | 1029 | 17470 | 1 |
| Device (iPads that report as Macs counted as tablets) |   |   |   |   |   |   |
| desktop | 4763 | 0.3053 | 484 | 405 | 6880 | 0.3938 |
| mobile | 8596 | 0.551 | 499 | 364 | 2751 | 0.1575 |
| tablet | 2241 | 0.1437 | 311 | 260 | 7839 | 0.4487 |
| Browser |   |   |   |   |   |   |
| Chrome | 5722 | 0.3668 | 470 | 377 | 4976 | 0.2848 |
| Safari | 6812 | 0.4367 | 609 | 483 | 9302 | 0.5325 |
| Edge | 1469 | 0.0942 | 154 | 130 | 2485 | 0.1422 |
| Firefox | 330 | 0.0212 | 35 | 26 | 610 | 0.0349 |
| Facebook in-app | 881 | 0.0565 | 5 | 0 | 0 | 0 |
| Samsung Internet | 386 | 0.0247 | 21 | 13 | 97 | 0.0056 |
| System |   |   |   |   |   |   |
| Windows | 3895 | 0.2497 | 419 | 352 | 6357 | 0.3639 |
| Mac | 798 | 0.0512 | 62 | 51 | 501 | 0.0287 |
| iPad | 227 | 0.0146 | 27 | 23 | 466 | 0.0267 |
| iPad (reports as a Mac) | 1846 | 0.1183 | 269 | 226 | 7197 | 0.412 |
| iPhone | 5575 | 0.3574 | 333 | 246 | 1939 | 0.111 |
| Android | 3189 | 0.2044 | 181 | 129 | 988 | 0.0566 |
| ChromeOS | 70 | 0.0045 | 3 | 2 | 22 | 0.0013 |
| Connection type reported (Safari and Firefox never report one; bidder counts left out because one bidder can show several) |   |   |   |   |   |   |
| 4g | 5976 | 0.3831 |   |   | 5767 | 0.3301 |
| 3g | 910 | 0.0583 |   |   | 1002 | 0.0574 |
| 2g | 235 | 0.0151 |   |   | 153 | 0.0088 |
| As recorded, before correcting iPads |   |   |   |   |   |   |
| desktop as recorded | 6609 | 0.4237 |   |   |   |   |
| mobile as recorded | 8596 | 0.551 |   |   |   |   |
| tablet as recorded | 395 | 0.0253 |   |   |   |   |
| With StatusHarbor left in |   |   |   |   |   |   |
| Chrome incl. monitor | 8602 | 0.4655 |   |   |   |   |
| Safari incl. monitor | 6812 | 0.3686 |   |   |   |   |
| Edge incl. monitor | 1469 | 0.0795 |   |   |   |   |
| Firefox incl. monitor | 330 | 0.0179 |   |   |   |   |

**Sheet: Versions**

| Browser versions, and who last year's rule leaves off |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Last year's rule: current and previous version, or at least 2% of sessions. Current on September 30: Chrome 153, Edge 152, Firefox 155, Safari 27. Safari is judged by its whole number (26.4 and 26.5 are both 26). |   |   |   |   |   |   |   |   |
| Browser | Version | Sessions | % of sessions | Bidders signed in | Bidders who placed a bid | Bids | Current or previous? | Passes last year's rule? |
| Chrome | 153 | 2060 | 0.1321 | 171 | 135 | 1638 | Yes | Yes |
| Chrome | 152 | 3151 | 0.202 | 265 | 217 | 2922 | Yes | Yes |
| Chrome | 151 | 204 | 0.0131 | 14 | 11 | 132 | No | No |
| Chrome | 150 | 106 | 0.0068 | 8 | 4 | 17 | No | No |
| Chrome | 147 | 62 | 0.004 | 7 | 7 | 246 | No | No |
| Chrome | 144 | 74 | 0.0047 | 2 | 2 | 9 | No | No |
| Chrome | 109 | 65 | 0.0042 | 3 | 1 | 12 | No | No |
| Edge | 152 | 1311 | 0.084 | 139 | 120 | 2227 | Yes | Yes |
| Edge | 150 | 158 | 0.0101 | 15 | 10 | 258 | No | No |
| Facebook in-app | 528 | 881 | 0.0565 | 5 | 0 | 0 | No | Yes |
| Firefox | 155 | 146 | 0.0094 | 16 | 13 | 153 | Yes | Yes |
| Firefox | 154 | 94 | 0.006 | 8 | 6 | 192 | Yes | Yes |
| Firefox | 140 | 90 | 0.0058 | 11 | 7 | 265 | No | No |
| Safari | 27.0 | 74 | 0.0047 | 0 | 0 | 0 | Yes | Yes |
| Safari | 26.5 | 3583 | 0.2297 | 305 | 233 | 3451 | Yes | Yes |
| Safari | 26.4 | 1046 | 0.0671 | 103 | 78 | 946 | Yes | Yes |
| Safari | 18.6 | 1524 | 0.0977 | 131 | 114 | 1834 | No | Yes |
| Safari | 17.6 | 133 | 0.0085 | 14 | 13 | 232 | No | No |
| Safari | 16.6 | 262 | 0.0168 | 32 | 24 | 1299 | No | No |
| Safari | 15.6 | 190 | 0.0122 | 24 | 21 | 1540 | No | No |
| Samsung Internet | 29 | 386 | 0.0247 | 21 | 13 | 97 | No | Yes |
| Left off by last year's rule |   | 1344 |   | 130 | 100 | 4010 |   |   |

… (6 more sheets in the original file: Support list, Photo job, Sept 2025, NOV model, NOV index test, NOV sales)
