# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WAN\_review\_memo\_2026-04-16.docx

[Open the file](output/WAN_review_memo_2026-04-16.docx) · Word document, 39 KB

**To:** Patricia Alexander, CIO, and Graciela Knight, Grain Operations  
**From:** Information Technology  
**Date:** 16 April 2026

Five upgrades have to be in before harvest. One of them, Kearney, has to be signed by **Wednesday 22 April**, eight days before capital committee meets. The complaints from York and Fullerton and the late Dallas copy are our own settings. We will fix those without buying anything.

#### What we need you to decide

1.  **Patricia, by 22 April:** sign the Kearney order ahead of committee.

2.  **Both, at committee on 30 April:** approve the other four orders in the table. Keith is pricing them.

3.  **Graciela, by 30 April:** agree that the Ord cameras record on site, not to head office. Broken Bow and Loup City can go ahead as planned.

4.  **Graciela, by 22 June:** confirm that Shelton still closes on 15 August, so we can give 60 days' notice on its line.

#### What has to change before harvest

"How full" is how much of the line is used at busy times. Our standard says to act at 85%. For Kearney and the backup internet, it is how full the line would be if the other one failed.

| **Line**            | **Order**           | **Why**                                                                            | **Last harvest** | **This harvest** | **Sign by**  |
|---------------------|---------------------|------------------------------------------------------------------------------------|------------------|------------------|--------------|
| Kearney, both lines | Double both to 1 Gb | If one line fails, the other must carry Kearney and the elevators behind it        | 81%              | 90%              | **22 April** |
| Main internet       | Double to 1 Gb      | Grain accounting moves to the vendor on 11 July and will run over this line        | 66%              | 92%              | **13 May**   |
| Backup internet     | Raise to 600/75     | It must carry grain accounting if the main line fails. Today it cannot send enough | 21%              | 160%             | **28 May**   |
| Gibbon              | Double to 100 Mb    | Takes Shelton's staff and grain receipts from 15 August                            | 56%              | 102%             | **17 June**  |
| Aurora              | Double to 200 Mb    | Busiest elevator line, growing 12% a year                                          | 79%              | 88%              | **26 June**  |

**Why Kearney cannot wait.** Midplains needs 110 days, and our standard wants changes in two weeks before the freeze starts on 24 August. With both lines up, nobody will notice a problem this fall. If one is cut at a busy time, the other should just hold this harvest, with little to spare. In 2027 it would be 99% full. Calls and grain accounting go first, so files, images and web pages would slow down across the west. Signed on 30 April, the new speed arrives on 18 August, and you would both have to accept the shorter margin. Signed after 5 May, it lands in the freeze and waits until December.

We are raising this late because our monitoring was showing about half of the real traffic on one of the two lines. Midplains' own figures show the true amount.

#### What is wrong today that we are fixing ourselves

- **York phones** and **the Dallas copy:** see the answers below.

- **Fullerton has been slow since 11 February.** Midplains changed its equipment that morning, and our router and theirs have been on mismatched settings since. A settings change on our side puts it right. York and Fullerton are the only two sites where calls miss our quality standard, and both changes can be made now.

- **Our dashboard** compares most lines with the wrong size, so it hides busy ones. We are correcting it, along with the Kearney reading.

#### Answers to the questions people are asking

- **Walter: double the Dallas line to 400? No.** The nightly job uses less than half of the line it has. It runs as four streams, and each has a fixed top speed. On the two nights when some streams failed to start, it slowed in exact proportion. Walter's team can raise it to six streams now, which should finish by about 3:30 a.m., and to eight before harvest 2027.

- **Adam: cameras? Yes to Broken Bow and Loup City. No to Ord.** Ord's 18 cameras would need about 29 Mb and the line can send 20, which is the most the cable company sells there. Four would fit. A new fiber line takes 185 days, so it cannot arrive before this harvest. We recommend recording on site at Ord. If the video must come to head office, tell us by 29 May and we can have fiber in by 1 December.

- **York: a bigger line for the phones? No.** York's line is under half full at harvest. When we moved it to its own port on 20 January, a speed limit was left off. We now send faster than the line accepts, and Midplains throws away about 2% of what we send, including parts of calls. We are putting the limit back.

- **Shelton: why red since fall? It really was busy, at 82% last harvest.** It needs no upgrade because the site closes on 15 August. The load moves to Gibbon, which is why Gibbon is in the table. Shelton stood out because it is one of the few lines the dashboard measures correctly.

#### What runs short in 2027 and 2028

The five upgrades above all last through harvest 2028. Three elevator lines should go in next year's budget. **Lexington** passes the 85% limit at harvest 2028. **Minden** and **Loup City** (with its cameras) get into the 70s but stay under it. The Dallas line will be 84% full once the job runs eight streams, so we will look at it again next spring.

#### What we can leave alone

Thirteen of the 26 lines need nothing through 2028: both Columbus lines, Hastings, Holdrege, Central City, St. Paul, Doniphan, Ravenna, Albion, Genoa, Schuyler, Broken Bow and Ord (without cameras sending to head office). The overnight alerts at Hastings are the mill's own backup, which runs when nobody needs the line. Contracts for Ord, Central City and St. Paul run out during the freeze, so their renewals need settling before 24 August.

#### What we assumed

Each line keeps growing as it did between the last two harvests. That is one year of growth, so 2027 and 2028 are less certain than this fall. Grain accounting will use as much traffic at the vendor as it does here, which the vendor should confirm. The 2027 and 2028 freezes start on the same date as this year's. The workbook has every line and the working behind it.

## WAN\_review\_spring\_2026.xlsx

[Open the file](output/WAN_review_spring_2026.xlsx) · Excel workbook, 1.1 MB

**Sheet: Circuits**

| Spring 2026 WAN review: all 26 circuits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load is the 95th percentile of busy hours (06:00 to 21:00 Central), in the busier direction, against the contracted rate. 2026 to 2028 include work already planned and assume nothing is ordered. 2025 is measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Healthy: under 70%.  Plan: 70% to under 85%.  Act: 85% and over.  Hub pairs and the standby pass or fail at 85%. Down is away from HQ, up is toward HQ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Busier direction, Mbps on this circuit |   |   |   |   | % of contract, by the standard's test |   |   |   | Status at harvest |   |   |
| Circuit | Serves | Contract down / up, Mbps | Busier direction | 2025 carried | 2026 | 2027 | 2028 | How it is judged | 2025 | 2026 | 2027 | 2028 | 2025 | 2026 | 2027 |
| KRN-A | Kearney hub, 1 of 2 | 500 / 500 | Down | 208.1 | 229.982 | 254.165 | 280.89 | Pair on one line: 405, then 448, 495, 547 Mbps | 0.8101 | 0.8952 | 0.9894 | 1.0934 | Pass | Fail | Fail |
| KRN-B | Kearney hub, 2 of 2 | 500 / 500 | Down | 198.532 | 219.408 | 242.479 | 267.976 | Pair on one line: 405, then 448, 495, 547 Mbps | 0.8101 | 0.8952 | 0.9894 | 1.0934 | Pass | Fail | Fail |
| HQ-INET | All sites, main internet | 500 / 500 | Down | 330.045 | 459.403 | 497.272 | 538.262 | Own load | 0.6601 | 0.9188 | 0.9945 | 1.0765 | Healthy | Act | Act |
| HQ-INET2 | All sites, standby internet | 300 / 30 | Up | 0.2 | 0.2 | 0.2 | 0.2 | Essential traffic, up: 6, then 48, 52, 56 Mbps | 0.2052 | 1.597 | 1.7287 | 1.8712 | Pass | Fail | Fail |
| GIB | Gibbon elevator | 50 / 50 | Down | 28 | 50.9959 | 53.954 | 57.0838 | Own load | 0.56 | 1.0199 | 1.0791 | 1.1417 | Healthy | Act | Act |
| SHL | Shelton elevator | 25 / 25 | Down | 20.6 | 0 | 0 | 0 | Own load | 0.824 | closed | closed | closed | Plan | Closed | Closed |
| AUR | Aurora elevator | 100 / 100 | Down | 79 | 88.425 | 98.9745 | 110.783 | Own load | 0.79 | 0.8843 | 0.9897 | 1.1078 | Plan | Act | Act |
| YRK | York agronomy | 50 / 50 | Down | 23 | 24.8192 | 26.7823 | 28.9006 | Own load | 0.46 | 0.4964 | 0.5356 | 0.578 | Healthy | Healthy | Healthy |
| FUL | Fullerton elevator | 50 / 50 | Down | 26 | 27.3876 | 28.8493 | 30.389 | Own load | 0.52 | 0.5478 | 0.577 | 0.6078 | Healthy | Healthy | Healthy |
| HQ-DR | Dallas, nightly replication | 200 / 200 | Down | 83.6 | 125.4 | 167.2 | 167.2 | Own load | 0.418 | 0.627 | 0.836 | 0.836 | Healthy | Healthy | Plan |
| LEX | Lexington feed and grain | 100 / 100 | Down | 68 | 74.1915 | 80.9467 | 88.3171 | Own load | 0.68 | 0.7419 | 0.8095 | 0.8832 | Healthy | Plan | Plan |
| LPC | Loup City elevator | 50 / 50 | Down, then up | 20.5 | 37.4575 | 38.5577 | 39.7243 | Own load | 0.41 | 0.7492 | 0.7712 | 0.7945 | Healthy | Plan | Plan |
| MIN | Minden elevator | 50 / 50 | Down | 31 | 33.5064 | 36.2154 | 39.1434 | Own load | 0.62 | 0.6701 | 0.7243 | 0.7829 | Healthy | Healthy | Plan |
| BBW | Broken Bow elevator | 100 / 100 | Down, then up | 38 | 50.2501 | 52.2054 | 54.2981 | Own load | 0.38 | 0.5025 | 0.5221 | 0.543 | Healthy | Healthy | Healthy |
| ORD | Ord elevator | 300 / 20 | Up | 9.1 | 9.6815 | 10.3001 | 10.9582 | Own load | 0.455 | 0.4841 | 0.515 | 0.5479 | Healthy | Healthy | Healthy |
| CLB-A | Columbus hub, 1 of 2 | 300 / 300 | Down | 188.005 | 198.317 | 209.196 | 220.67 | Pair on one line: 197, then 208, 219, 231 Mbps | 0.657 | 0.693 | 0.7311 | 0.7712 | Pass | Pass | Pass |
| CLB-B | Columbus hub, 2 of 2 | 300 / 300 | Down | 111 | 116.799 | 122.901 | 129.322 | Pair on one line: 197, then 208, 219, 231 Mbps | 0.657 | 0.693 | 0.7311 | 0.7712 | Pass | Pass | Pass |
| HST | Hastings feed mill | 100 / 100 | Down | 41 | 43.0176 | 45.1345 | 47.3556 | Own load | 0.41 | 0.4302 | 0.4513 | 0.4736 | Healthy | Healthy | Healthy |
| HDR | Holdrege elevator | 100 / 100 | Up | 61.8 | 63.471 | 65.2616 | 67.1802 | Own load | 0.618 | 0.6347 | 0.6526 | 0.6718 | Healthy | Healthy | Healthy |
| CCY | Central City elevator | 50 / 50 | Down | 24 | 25.1083 | 26.2678 | 27.4809 | Own load | 0.48 | 0.5022 | 0.5254 | 0.5496 | Healthy | Healthy | Healthy |
| SPL | St. Paul elevator | 50 / 50 | Down | 27 | 28.4218 | 29.9184 | 31.4938 | Own load | 0.54 | 0.5684 | 0.5984 | 0.6299 | Healthy | Healthy | Healthy |
| DON | Doniphan seed plant | 100 / 100 | Down | 44 | 46.782 | 49.7399 | 52.8848 | Own load | 0.44 | 0.4678 | 0.4974 | 0.5288 | Healthy | Healthy | Healthy |
| RAV | Ravenna elevator | 50 / 50 | Down | 19 | 19.6326 | 20.2863 | 20.9617 | Own load | 0.38 | 0.3927 | 0.4057 | 0.4192 | Healthy | Healthy | Healthy |
| ALB | Albion elevator | 50 / 50 | Down | 28 | 29.0127 | 30.062 | 31.1493 | Own load | 0.56 | 0.5803 | 0.6012 | 0.623 | Healthy | Healthy | Healthy |
| GEN | Genoa elevator | 50 / 50 | Down | 21 | 22.0393 | 23.13 | 24.2747 | Own load | 0.42 | 0.4408 | 0.4626 | 0.4855 | Healthy | Healthy | Healthy |
| SCH | Schuyler feed mill | 100 / 100 | Down | 52 | 55.8544 | 59.9945 | 64.4414 | Own load | 0.52 | 0.5585 | 0.5999 | 0.6444 | Healthy | Healthy | Healthy |
| KRN and CLB rows: the Mbps columns are each circuit's own load. The percentages are the pair test, so they do not divide into each other. The loads the pair test uses are in How it is judged. The working is on Hub and standby tests. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HQ-INET2 carries almost nothing day to day. Its percentages are the essential traffic it would carry if HQ-INET failed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To follow a number back: Circuits, then Forecast, then 5-min Oct 2025 (load), Growth (rate) and Planned work (steps). Growth comes from Daily Sep-Nov. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Orders**

| Orders, disconnects and renewals |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For Keith to price. Dates are the last day a signed order can reach the carrier and still meet the standard (4.2). A date that falls on a weekend moves back to the Friday. |   |   |   |   |   |   |   |
| Orders for this harvest |   |   |   |   |   |   |   |
| Circuit | Carrier, reference | Change | Interval, days | In service by | Last day to sign | Needed for | What we change on our side, and notes |
| KRN-A and KRN-B | Midplains MFT-ELN-30240, 30241 | 500 Mb to 1 Gb, both under one order | 110 | 2026-08-10 | 2026-04-22 | Freeze | Price 1 Gb. About 645 Mb is the least that still passes in 2028. Raise our outbound limits at HQ and Kearney the same day, or we will not see the new speed (KRN-A is held to 490 Mb today). An order signed 30 April lands 18 August: before the freeze, but inside the 14 days, so it needs an exception. … |
| HQ-INET | Midplains MFT-DIA-30117 | 500 Mb to 1 Gb | 45 | 2026-06-27 | 2026-05-13 | Accounting move | Raise our outbound limit from 490 Mb the same day. If the accounting move slips, the fallback date is 26 June. |
| HQ-INET2 | CornerPost CPB-448120-7 | 300/30 to 600/75 | 30 | 2026-06-27 | 2026-05-28 | Accounting move | Add the accounting vendor to the essential traffic list (ACL 180) and test a failover before 11 July. Move this line to 64-bit counters, or above 114 Mbps it will misread as KRN-B does. Contract ends 31 December 2026, so price the renewal with it. |
| GIB | Midplains MFT-ELN-30514 | 50 Mb to 100 Mb | 45 | 2026-08-01 | 2026-06-17 | Shelton move | Raise the outbound limit at Kearney and at Gibbon. No carrier visit needed. |
| SHL | Midplains MFT-ELN-30515 | Disconnect | 60 | 2026-08-21 | 2026-06-22 | Shelton closure | Notice, not a purchase. The date in column E is the disconnect date. Contract ends 30 September, inside the freeze. If the closure slips: disconnect 1 December, notice by 2 October, and ask Midplains what applies after 30 September. |
| AUR | Midplains MFT-ELN-30412 | 100 Mb to 200 Mb | 45 | 2026-08-10 | 2026-06-26 | Freeze | Raise the outbound limit at HQ (98 Mb today) and at Aurora. 200 Mb lasts through 2028. No need for 300 or 500. |
| For next year's budget, nothing to sign now |   |   |   |   |   |   |   |
| Circuit | Carrier, reference | Change | Interval, days | In service by | Last day to sign | Needed for | What we change on our side, and notes |
| LEX | Midplains MFT-ELN-30519 | 100 Mb to 200 Mb | 45 | 2028-08-10 | 2028-06-26 | Harvest 2028 | Last possible date, assuming the 2028 freeze starts 24 August. Signing in 2027 is the safer plan. The current quote lapses 31 August 2026. |
| LPC | Loup Valley LVT-E-00763 | 50 Mb to 100 Mb | No quote | Next renewal | No deadline | Plan band | Contract ends 31 May 2027. Ask Loup Valley for a price and an interval with the renewal. Stays under 85% through 2028. |
| MIN | Midplains MFT-ELN-30512 | 50 Mb to 100 Mb | 45 | After 2027 | No deadline | Plan band | Plan band from harvest 2027. Stays under 85% through 2028. |
| Option, not in my call |   |   |   |   |   |   |   |
| Circuit | Carrier, reference | Change | Interval, days | In service by | Last day to sign | Needed for | What we change on our side, and notes |
| Ord fiber | Midplains, new line | New 100 Mb line | 185 | 2026-12-01 | 2026-05-29 | Only if Ord cameras must record at HQ | First date after the freeze. Nothing signed now can arrive before this harvest. The quote lapses 31 August 2026; an order on that day lands 4 March 2027, in time for harvest 2027. |
| Quoted by Midplains, not needed |   |   |   |   |   |   |   |
| HQ-DR to 400 Mb | The line is under half used while the job runs. See Dallas job. |   |   |   |   |   |   |
| YRK to 100 Mb | Line is 46% used at harvest. Our own setting is the fault. |   |   |   |   |   |   |
| FUL to 100 Mb | Line is 52% used at harvest. The port mismatch is the fault. |   |   |   |   |   |   |
| CLB-A and CLB-B to 500 Mb | Pair passes through 2028. |   |   |   |   |   |   |
| HDR and BBW to 200 Mb | Healthy through 2028, with the Broken Bow cameras included. |   |   |   |   |   |   |
| RAV and ALB to 100 Mb | Healthy through 2028. |   |   |   |   |   |   |
| Contracts that end before or during this freeze, or soon after |   |   |   |   |   |   |   |
| ORD, CornerPost | 31 August 2026. Keep the line. Settle the renewal before 24 August. |   |   |   |   |   |   |
| SHL, Midplains | 30 September 2026. Disconnecting, see above. |   |   |   |   |   |   |
| CCY and SPL, Midplains | 31 October 2026. Keep both. Settle the renewals before 24 August. |   |   |   |   |   |   |
| HQ-INET2, CornerPost | 31 December 2026. Renew with the speed change. |   |   |   |   |   |   |
| FUL, ALB, GEN, SCH, Midplains | 28 February 2027. Keep all four. |   |   |   |   |   |   |
| Notice terms are not in the folder. Keith should check each contract. |   |   |   |   |   |   |   |

**Sheet: Fix ourselves**

| What is wrong today that we can fix ourselves |   |   |   |   |   |
|---|---|---|---|---|---|
| No carrier order and no purchase. Owners are suggestions. |   |   |   |   |   |
| Item | What is wrong | How we know | What to change | Owner | How we know it worked |
| York phones | Calls drop words, desktops freeze for a second or two. Only traffic toward York is affected. | Midplains discarded 0.71%, 1.83% and 1.94% of what we sent in January, February and March. On every other line it was 0.01% or less. Loss on calls runs to 3.7% an hour, every weekday, 07:00 to 17:00. It began with the move to York's own port on 20 January (PW-26-02). The old shared port held each … | On HQ-WAN-RTR01, interface Gi0/0/3:<br>no service-policy output WAN-CHILD<br>service-policy output WAN-50M<br>The WAN-50M policy already exists. It keeps York under 49 Mbps and sends calls first. | Dakota | Loss toward York under 1% in every hour of the next working day. Midplains' next discard figure back to about 0%. |
| Fullerton line | Everything is slow. Speed test 6 Mbps, was 45 last fall. Calls garbled both ways. | Midplains swapped its box on 11 February and the port is now fixed at 100 full. Ours is on auto and has fallen back to half duplex. The router shows 36 million late collisions and 1.45 million CRC errors since that day. | On FUL-RTR01, interface Fa0/1:<br>speed 100<br>duplex full<br>Do it with someone on site or a timed reload set, as a mistake cuts the link. The other way is to ask Midplains to set their port to auto. | Dakota | Interface reads full duplex, late collisions stop, loss under 1% both ways. Speed test back near 45. |
| Dallas job | Finishes after 06:00. 79 of 133 nights late since 1 December, 21 of the last 30. | Each session runs at 2.5 MB/s and never more. With 4 the job ran at 10 MB/s, with 3 at 7.5 and with 2 at 5.0. The line has 200 Mbps and the job uses 84. Doubling the line would not change the finish time. | On the storage arrays, raise the job from 4 sessions to 6. Go to 8 before harvest 2027. If the arrays can use larger TCP windows, that also works and needs fewer sessions. Alarm on any night that starts short of sessions (26 February and 19 March did). | Walter | Job finishes by about 03:30. Line reads about 125 Mbps while it runs. |
| KRN-B reading | Our monitoring shows about half of what KRN-B carries. That hid the Kearney problem. It is also why KRN-A looks busier at midday (INC49217). Load balancing is fine. | October 2025: we logged 18.5 TB away from HQ, Midplains delivered 33.8. The poller still reads this router with the old 2019 template and its 32-bit counters, which roll over every 5 minutes at 114.5 Mbps. | In netpoll targets.yaml, move KRN-B to template router-std. Do the same for HQ-INET2, CCY, SHL, RAV, FUL and GEN. | Dakota | KRN-B reads within a few percent of KRN-A. |
| Dashboard colors | Most lines are measured against the size of the port, not the speed we buy, so the dashboard hides busy lines. Shelton is one of the few measured correctly, which is why it alone is red. | In targets.yaml, util\_base\_mbps is 1000 for most sites. Aurora ran at 79% of its contract last harvest and showed as 8%. | Set util\_base\_mbps to the contracted rate on all 26, per direction where the two differ (HQ-INET2, ORD). | Dakota | October 2025 replayed shows Aurora at 79% and Shelton at 82%. |
| Standby before 11 July | If the main internet line failed after the accounting move, the standby would block grain accounting unless the vendor is on its allowed list. | Register note: essential classes only, ACL 180. The vendor's addresses did not exist when it was written. | Add the vendor's addresses to ACL 180. Fail over once, out of hours, before 11 July and after the 600/75 change. | Dakota | Grain accounting works with HQ-INET pulled. |

**Sheet: Forecast**

| Forecast, both directions of every circuit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected load = (2025 load, less anything running at a fixed rate, plus load moving in or out) x (1 + growth) per year, plus fixed-rate load in that year. Load is the 95th percentile of busy hours (standard 2.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Down is away from HQ (on the internet lines, from the internet). Up is toward HQ. Nothing ordered is assumed; work already planned is included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Direction | Contract, Mbps | Harvest 2025, Mbps | of which fixed rate | Moves in or out, at 2025 level | Growth a year | Fixed 2026 | Fixed 2027 | Fixed 2028 | Harvest 2026, Mbps | Harvest 2027, Mbps | Harvest 2028, Mbps | 2025 % | 2026 % | 2027 % |
| HQ-INET | Down | 500 | 330.045 | 0 | 94.3733 | 0.0824 | 0 | 0 | 0 | 459.403 | 497.272 | 538.262 | 0.6601 | 0.9188 | 0.9945 |
| HQ-INET | Up | 500 | 92 | 0 | 38.1075 | 0.0824 | 0 | 0 | 0 | 140.832 | 152.441 | 165.007 | 0.184 | 0.2817 | 0.3049 |
| HQ-INET2 | Down | 300 | 0.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2 | 0.2 | 0.2 | 0.0007 | 0.0007 | 0.0007 |
| HQ-INET2 | Up | 30 | 0.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0.1 | 0.1 | 0.1 | 0.0033 | 0.0033 | 0.0033 |
| HQ-DR | Down | 200 | 83.6 | 83.6 | 0 | 0 | 125.4 | 167.2 | 167.2 | 125.4 | 167.2 | 167.2 | 0.418 | 0.627 | 0.836 |
| HQ-DR | Up | 200 | 2.3 | 0 | 0 | -0.0019 | 0 | 0 | 0 | 2.2956 | 2.2911 | 2.2867 | 0.0115 | 0.0115 | 0.0115 |
| KRN-A | Down | 500 | 208.1 | 0 | 0 | 0.1052 | 0 | 0 | 0 | 229.982 | 254.165 | 280.89 | 0.4162 | 0.46 | 0.5083 |
| KRN-A | Up | 500 | 100.2 | 19.4478 | 0 | 0.0835 | 30.6594 | 30.6594 | 30.6594 | 118.154 | 125.46 | 133.375 | 0.2004 | 0.2363 | 0.2509 |
| KRN-B | Down | 500 | 198.532 | 0 | 0 | 0.1052 | 0 | 0 | 0 | 219.408 | 242.479 | 267.976 | 0.3971 | 0.4388 | 0.485 |
| KRN-B | Up | 500 | 98 | 18.9921 | 0 | 0.0832 | 30.2037 | 30.2037 | 30.2037 | 115.786 | 122.908 | 130.622 | 0.196 | 0.2316 | 0.2458 |
| CLB-A | Down | 300 | 188.005 | 0 | 0 | 0.0549 | 0 | 0 | 0 | 198.317 | 209.196 | 220.67 | 0.6267 | 0.6611 | 0.6973 |
| CLB-A | Up | 300 | 71.4 | 0 | 0 | 0.0527 | 0 | 0 | 0 | 75.1621 | 79.1224 | 83.2913 | 0.238 | 0.2505 | 0.2637 |
| CLB-B | Down | 300 | 111 | 0 | 0 | 0.0522 | 0 | 0 | 0 | 116.799 | 122.901 | 129.322 | 0.37 | 0.3893 | 0.4097 |
| CLB-B | Up | 300 | 12 | 0 | 0 | 0.0543 | 0 | 0 | 0 | 12.6511 | 13.3375 | 14.0611 | 0.04 | 0.0422 | 0.0445 |
| AUR | Down | 100 | 79 | 0 | 0 | 0.1193 | 0 | 0 | 0 | 88.425 | 98.9745 | 110.783 | 0.79 | 0.8843 | 0.9897 |
| AUR | Up | 100 | 27 | 0 | 0 | 0.1215 | 0 | 0 | 0 | 30.2795 | 33.9572 | 38.0817 | 0.27 | 0.3028 | 0.3396 |
| YRK | Down | 50 | 23 | 0 | 0 | 0.0791 | 0 | 0 | 0 | 24.8192 | 26.7823 | 28.9006 | 0.46 | 0.4964 | 0.5356 |
| YRK | Up | 50 | 9 | 0 | 0 | 0.0682 | 0 | 0 | 0 | 9.6134 | 10.2685 | 10.9683 | 0.18 | 0.1923 | 0.2054 |
| HST | Down | 100 | 41 | 0 | 0 | 0.0492 | 0 | 0 | 0 | 43.0176 | 45.1345 | 47.3556 | 0.41 | 0.4302 | 0.4513 |
| HST | Up | 100 | 23 | 0 | 0 | 0.0572 | 0 | 0 | 0 | 24.3148 | 25.7048 | 27.1742 | 0.23 | 0.2431 | 0.257 |
| CCY | Down | 50 | 24 | 0 | 0 | 0.0462 | 0 | 0 | 0 | 25.1083 | 26.2678 | 27.4809 | 0.48 | 0.5022 | 0.5254 |
| CCY | Up | 50 | 9.5 | 0 | 0 | 0.0413 | 0 | 0 | 0 | 9.8922 | 10.3005 | 10.7257 | 0.19 | 0.1978 | 0.206 |
| SPL | Down | 50 | 27 | 0 | 0 | 0.0527 | 0 | 0 | 0 | 28.4218 | 29.9184 | 31.4938 | 0.54 | 0.5684 | 0.5984 |
| SPL | Up | 50 | 10 | 0 | 0 | 0.0485 | 0 | 0 | 0 | 10.4855 | 10.9945 | 11.5282 | 0.2 | 0.2097 | 0.2199 |
| ORD | Down | 300 | 63 | 0 | 0 | 0.0682 | 0 | 0 | 0 | 67.2978 | 71.8888 | 76.7931 | 0.21 | 0.2243 | 0.2396 |
| ORD | Up | 20 | 9.1 | 0 | 0 | 0.0639 | 0 | 0 | 0 | 9.6815 | 10.3001 | 10.9582 | 0.455 | 0.4841 | 0.515 |
| LPC | Down | 50 | 20.5 | 0 | 0 | 0.0605 | 0 | 0 | 0 | 21.7411 | 23.0573 | 24.4532 | 0.41 | 0.4348 | 0.4611 |
| LPC | Up | 50 | 17.2 | 0 | 0 | 0.0603 | 19.2199 | 19.2199 | 19.2199 | 37.4575 | 38.5577 | 39.7243 | 0.344 | 0.7492 | 0.7712 |
| DON | Down | 100 | 44 | 0 | 0 | 0.0632 | 0 | 0 | 0 | 46.782 | 49.7399 | 52.8848 | 0.44 | 0.4678 | 0.4974 |
| DON | Up | 100 | 16 | 0 | 0 | 0.061 | 0 | 0 | 0 | 16.9756 | 18.0108 | 19.109 | 0.16 | 0.1698 | 0.1801 |
| HDR | Down | 100 | 41 | 0 | 0 | 0.0548 | 0 | 0 | 0 | 43.2448 | 45.6126 | 48.11 | 0.41 | 0.4324 | 0.4561 |
| HDR | Up | 100 | 61.8 | 38.4398 | 0 | 0.0715 | 38.4398 | 38.4398 | 38.4398 | 63.471 | 65.2616 | 67.1802 | 0.618 | 0.6347 | 0.6526 |
| MIN | Down | 50 | 31 | 0 | 0 | 0.0809 | 0 | 0 | 0 | 33.5064 | 36.2154 | 39.1434 | 0.62 | 0.6701 | 0.7243 |
| MIN | Up | 50 | 11 | 0 | 0 | 0.082 | 0 | 0 | 0 | 11.9024 | 12.8789 | 13.9355 | 0.22 | 0.238 | 0.2576 |
| GIB | Down | 50 | 28 | 0 | 20.2 | 0.058 | 0 | 0 | 0 | 50.9959 | 53.954 | 57.0838 | 0.56 | 1.0199 | 1.0791 |
| GIB | Up | 50 | 10.5 | 0 | 7.2 | 0.0525 | 0 | 0 | 0 | 18.6287 | 19.606 | 20.6347 | 0.21 | 0.3726 | 0.3921 |
| SHL | Down | 25 | 20.6 | 0 | -20.6 | 0.053 | 0 | 0 | 0 | 0 | 0 | 0 | 0.824 | 0 | 0 |
| SHL | Up | 25 | 7.4 | 0 | -7.4 | 0.0465 | 0 | 0 | 0 | 0 | 0 | 0 | 0.296 | 0 | 0 |
| BBW | Down | 100 | 38 | 0 | 0 | 0.0697 | 0 | 0 | 0 | 40.6493 | 43.4833 | 46.5149 | 0.38 | 0.4065 | 0.4348 |
| BBW | Up | 100 | 26 | 0 | 0 | 0.0703 | 22.4232 | 22.4232 | 22.4232 | 50.2501 | 52.2054 | 54.2981 | 0.26 | 0.5025 | 0.5221 |
| LEX | Down | 100 | 68 | 0 | 0 | 0.0911 | 0 | 0 | 0 | 74.1915 | 80.9467 | 88.3171 | 0.68 | 0.7419 | 0.8095 |
| LEX | Up | 100 | 24 | 0 | 0 | 0.1017 | 0 | 0 | 0 | 26.4409 | 29.1301 | 32.0927 | 0.24 | 0.2644 | 0.2913 |
| RAV | Down | 50 | 19 | 0 | 0 | 0.0333 | 0 | 0 | 0 | 19.6326 | 20.2863 | 20.9617 | 0.38 | 0.3927 | 0.4057 |
| RAV | Up | 50 | 7 | 0 | 0 | 0.0265 | 0 | 0 | 0 | 7.1857 | 7.3763 | 7.572 | 0.14 | 0.1437 | 0.1475 |
| FUL | Down | 50 | 26 | 0 | 0 | 0.0534 | 0 | 0 | 0 | 27.3876 | 28.8493 | 30.389 | 0.52 | 0.5478 | 0.577 |
| FUL | Up | 50 | 9.4 | 0 | 0 | 0.0495 | 0 | 0 | 0 | 9.865 | 10.353 | 10.8651 | 0.188 | 0.1973 | 0.2071 |
| ALB | Down | 50 | 28 | 0 | 0 | 0.0362 | 0 | 0 | 0 | 29.0127 | 30.062 | 31.1493 | 0.56 | 0.5803 | 0.6012 |
| ALB | Up | 50 | 10.5 | 0 | 0 | 0.041 | 0 | 0 | 0 | 10.9304 | 11.3785 | 11.845 | 0.21 | 0.2186 | 0.2276 |
| GEN | Down | 50 | 21 | 0 | 0 | 0.0495 | 0 | 0 | 0 | 22.0393 | 23.13 | 24.2747 | 0.42 | 0.4408 | 0.4626 |
| GEN | Up | 50 | 7.6 | 0 | 0 | 0.0479 | 0 | 0 | 0 | 7.9637 | 8.3449 | 8.7443 | 0.152 | 0.1593 | 0.1669 |
| SCH | Down | 100 | 52 | 0 | 0 | 0.0741 | 0 | 0 | 0 | 55.8544 | 59.9945 | 64.4414 | 0.52 | 0.5585 | 0.5999 |
| SCH | Up | 100 | 19 | 0 | 0 | 0.0729 | 0 | 0 | 0 | 20.3849 | 21.8707 | 23.4648 | 0.19 | 0.2038 | 0.2187 |

… (more columns in the original file)

**Sheet: Hub and standby tests**

| Hub pairs and internet standby |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Standard 3.1 and 3.2. A pair is tested by adding both circuits' load in the same 5 minutes, then taking the 95th percentile. Adding the two separate percentiles overstates it. |   |   |   |   |   |   |   |   |
| Kearney: KRN-A and KRN-B |   |   |   |   |   |   |   |   |
|   | Contract, Mbps | Harvest 2025 | Growth a year | Fixed-rate load | Harvest 2026 | Harvest 2027 | Harvest 2028 | Note |
| Down, both loads on one line | 500 | 405.033 | 0.1052 | 0 | 447.622 | 494.69 | 546.707 | KRN-B corrected for counter wrap. As logged the pair would read 290 Mbps and pass easily. |
| Share of the surviving line |   | 0.8101 |   |   | 0.8952 | 0.9894 | 1.0934 | Fails for harvest 2026 at any growth above the figure below. |
| Up, both loads on one line | 500 | 197.1 | 0.0834 | 38.4398 | 232.749 | 247.077 | 262.599 | Holdrege cameras held flat, Broken Bow cameras added from 2026 |
| Share of the surviving line |   | 0.3942 |   |   | 0.4655 | 0.4942 | 0.5252 |   |
| Growth at which the pair fails for 2026 |   | 0.0493 |   |   |   |   |   |   |
| Smallest line that still passes in 2028, Mbps |   | 643.185 |   |   |   |   | 0.5467 | The percentage in this row is the 2028 share of a 1 Gb line. |
| Columbus: CLB-A and CLB-B |   |   |   |   |   |   |   |   |
|   | Contract, Mbps | Harvest 2025 | Growth a year | Fixed-rate load | Harvest 2026 | Harvest 2027 | Harvest 2028 | Note |
| Down, both loads on one line | 300 | 197.1 | 0.0549 | 0 | 207.911 | 219.316 | 231.346 | CLB-A peaks in the afternoon, CLB-B in the evening. Adding their separate figures (299) would look like a failure. It is not. |
| Share of the surviving line |   | 0.657 |   |   | 0.693 | 0.7311 | 0.7712 |   |
| Up, both loads on one line | 300 | 83 | 0.0527 | 0 | 87.3733 | 91.977 | 96.8233 |   |
| Share of the surviving line |   | 0.2767 |   |   | 0.2912 | 0.3066 | 0.3227 |   |
| Internet standby: HQ-INET2 carrying grain accounting, voice and card payments |   |   |   |   |   |   |   |   |
|   | Contract, Mbps | Harvest 2025 | Growth a year | Fixed-rate load | Harvest 2026 | Harvest 2027 | Harvest 2028 | Note |
| Down, essential traffic | 300 | 5.6183 | 0.0824 | 0 | 108.234 | 117.156 | 126.813 | 2025 is voice and cards only. Grain accounting does not use the internet until 11 July 2026. |
| Share of today's standby |   | 0.0187 |   |   | 0.3608 | 0.3905 | 0.4227 |   |
| Up, essential traffic | 30 | 6.1547 | 0.0824 | 0 | 47.9108 | 51.8602 | 56.1351 | This is the direction that fails. |
| Share of today's standby |   | 0.2052 |   |   | 1.597 | 1.7287 | 1.8712 |   |
| Share of 600/75, down | 600 |   |   |   | 0.1804 | 0.1953 | 0.2114 |   |
| Share of 600/75, up | 75 |   |   |   | 0.6388 | 0.6915 | 0.7485 | Passes through 2028 |

**Sheet: Planned work**

| What planned work does to the circuits |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each step is measured from our own data, then fed to the Forecast sheet. |   |   |   |   |   |   |   |   |
| 1. Cameras (PW-26-03, 04, 05) |   |   |   |   |   |   |   |   |
| Holdrege camera traffic toward HQ, GB, 6 to 19 Oct 2025 | 5812.1 |   |   |   |   |   |   | Flow data |
| Holdrege cameras | 24 |   |   |   |   |   |   | Register, PW-25-07 |
| Holdrege cameras, Mbps, all day | 38.4398 |   |   |   |   |   |   |   |
| Mbps per camera | 1.6017 |   |   |   |   |   |   | Same model and recording profile at all three sites |
| of which on KRN-A / KRN-B, Mbps | 19.4478 | 18.9921 |   |   |   |   |   | Holdrege's cameras already cross the Kearney pair |
| Site | Cameras | Camera load, Mbps | Line up, Mbps | Harvest 2026 up, without | Harvest 2026 up, with | % of contract with cameras | Most cameras that fit under 85% | Answer |
| Ord | 18 | 28.8299 | 20 | 9.6815 | 38.5113 | 1.9256 | 4 | No. The line sends 20 Mbps and that is the most CornerPost sells there. |
| Broken Bow | 14 | 22.4232 | 100 | 27.8269 | 50.2501 | 0.5025 | 35 | Yes. Fits with room to spare. Adds the same load to the Kearney pair, in the quiet direction. |
| Loup City | 12 | 19.2199 | 50 | 18.2376 | 37.4575 | 0.7492 | 15 | Yes. Fits, but takes the line into the Plan band. |
| 2. Grain accounting to vendor hosting (PW-26-08) |   |   |   |   |   |   |   |   |
| Where the traffic is measured | Down, Mbps | Up, Mbps |   |   |   |   |   | Weekday average, 14:00 to 15:00, Oct 2025. Flow data. |
| KRN-A | 16.46 | 6.56 |   |   |   |   |   | Includes every elevator behind Kearney, so they are not listed again |
| KRN-B | 15.86 | 6.33 |   |   |   |   |   |   |
| CLB-A | 14.88 | 5.75 |   |   |   |   |   | Includes every site behind Columbus |
| AUR | 6.73 | 2.32 |   |   |   |   |   |   |
| YRK | 2.12 | 0.84 |   |   |   |   |   |   |
| HST | 2.21 | 1.25 |   |   |   |   |   |   |
| CCY | 2.02 | 0.82 |   |   |   |   |   |   |
| SPL | 2.48 | 0.94 |   |   |   |   |   |   |
| ORD | 4.79 | 0.7 |   |   |   |   |   |   |
| LPC | 1.74 | 1.5 |   |   |   |   |   |   |
| DON | 2.7 | 0.99 |   |   |   |   |   |   |
| HQ-LAN | 20.06 | 8.84 |   |   |   |   |   | Head office users. On the local network today, on the internet line after the move |
| Total, hour average | 92.05 | 36.84 |   |   |   |   |   |   |
| All traffic on HQ-INET, same hour | 321.92 | 88.94 |   |   |   |   |   |   |
| HQ-INET load on the standard's measure | 330.045 | 92 |   |   |   |   |   |   |
| Scale from hour average to the standard's measure | 1.0252 | 1.0344 |   |   |   |   |   |   |
| Grain accounting added to HQ-INET, at 2025 level | 94.3733 | 38.1075 |   |   |   |   |   |   |
| Voice on the internet line, hour average | 4.35 | 4.35 |   |   |   |   |   |   |
| Card payments on the internet line, hour average | 1.13 | 1.6 |   |   |   |   |   |   |
| 3. Shelton into Gibbon (PW-26-11) |   |   |   |   |   |   |   |   |
|   | Down, Mbps | Up, Mbps |   |   |   |   |   |   |
| Gibbon alone, Oct 2025 | 28 | 10.5 |   |   |   |   |   |   |
| Gibbon and Shelton added in the same 5 minutes | 48.2 | 17.7 |   |   |   |   |   |   |
| Moves to Gibbon | 20.2 | 7.2 |   |   |   |   |   | Assumes all Shelton traffic follows the 11 staff and the receipts |
| 4. Dallas job: more sessions |   |   |   |   |   |   |   |   |
| Line load with 4 sessions running, Mbps | 83.6 |   |   |   |   |   |   | 20:00 to 21:00 counts as a busy hour, so the job sets this circuit's load |
| Per session, Mbps | 20.9 |   |   |   |   |   |   | A fixed 64 KB window over a 26 ms round trip gives about 20 Mbps per session |
| Sessions for harvest 2026 | 6 |   |   |   |   |   |   | Finishes in about 8.5 hours at the October volume |
| Sessions for harvest 2027 and 2028 | 8 |   |   |   |   |   |   | Needed when the nightly volume passes about 500 GB, expected in early 2027 |

**Sheet: Growth**

| Yearly growth by circuit |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Growth is the average daily busy-hours figure for Sep to Nov 2025 over the same 13 weeks of 2024 (Monday to Sunday weeks, so the mix of days matches). |   |   |   |   |   |   |   |   |   |
| Circuit | Direction | Average 2024, Mbps | Average 2025, Mbps | Fixed-rate load in 2025 | Growth a year | Growth used | Carrier volume growth, Oct to Oct | Gap to carrier, points | Note |
| HQ-INET | Down | 230.298 | 249.281 | 0 | 0.0824 | 0.0824 | 0.0825 | -0.0109 |   |
| HQ-INET | Up | 63.3626 | 68.5857 | 0 | 0.0824 | 0.0824 | 0.0894 | -0.6967 |   |
| HQ-INET2 | Down | 0.2 | 0.2 | 0 | 0 | 0 |   |   | Idle standby |
| HQ-INET2 | Up | 0.1 | 0.1 | 0 | 0 | 0 |   |   | Idle standby |
| HQ-DR | Down | 84.1253 | 83.9516 | 0 | -0.0021 | 0 | 0.4095 |   | The job runs at a fixed speed. More volume makes it longer, not faster. Carrier volume shows the job getting longer. |
| HQ-DR | Up | 2.2769 | 2.2725 | 0 | -0.0019 | -0.0019 | 0.1667 | -16.8597 | Return traffic from the job. Too small to matter |
| KRN-A | Down | 143.958 | 159.096 | 0 | 0.1052 | 0.1052 | 0.1096 | -0.4403 |   |
| KRN-A | Up | 57.6912 | 81.956 | 19.4478 | 0.0835 | 0.0835 | 0.6003 |   | Holdrege cameras, running since July 2025, taken out first. Carrier volume includes them, so not comparable. |
| KRN-B | Down | 95.4242 | 94.0462 | 0 |   | 0.1052 | 0.1056 | -0.0474 | Logged figures not usable (counter wrap). KRN-A's rate used: the two share traffic evenly. |
| KRN-B | Up | 56.5363 | 80.233 | 18.9921 | 0.0832 | 0.0832 | 0.5953 |   | Holdrege cameras, running since July 2025, taken out first. Carrier volume includes them, so not comparable. |
| CLB-A | Down | 137.874 | 145.436 | 0 | 0.0549 | 0.0549 | 0.0584 | -0.3509 |   |
| CLB-A | Up | 52.3901 | 55.1505 | 0 | 0.0527 | 0.0527 | 0.057 | -0.4354 |   |
| CLB-B | Down | 102.311 | 107.656 | 0 | 0.0522 | 0.0522 | 0.0546 | -0.2389 |   |
| CLB-B | Up | 8.9319 | 9.4165 | 0 | 0.0543 | 0.0543 | 0.0558 | -0.1581 |   |
| AUR | Down | 55.8549 | 62.5187 | 0 | 0.1193 | 0.1193 | 0.1218 | -0.2511 |   |
| AUR | Up | 19.0989 | 21.4187 | 0 | 0.1215 | 0.1215 | 0.1209 | 0.0531 |   |
| YRK | Down | 16.6582 | 17.9758 | 0 | 0.0791 | 0.0791 | 0.078 | 0.11 |   |
| YRK | Up | 6.5143 | 6.9582 | 0 | 0.0682 | 0.0682 | 0.0714 | -0.3277 |   |
| HST | Down | 29.856 | 31.3253 | 0 | 0.0492 | 0.0492 | 0.0509 | -0.1664 |   |
| HST | Up | 16.7626 | 17.7209 | 0 | 0.0572 | 0.0572 | 0.0153 | 4.1885 | Carrier volume is mostly the fixed nightly backup, so not comparable |
| CCY | Down | 18.0374 | 18.8703 | 0 | 0.0462 | 0.0462 | 0.0479 | -0.1679 |   |
| CCY | Up | 7.1077 | 7.4011 | 0 | 0.0413 | 0.0413 | 0.0449 | -0.3592 |   |
| SPL | Down | 19.9714 | 21.0231 | 0 | 0.0527 | 0.0527 | 0.0616 | -0.8986 |   |
| SPL | Up | 7.3341 | 7.6901 | 0 | 0.0485 | 0.0485 | 0.0556 | -0.7009 |   |
| ORD | Down | 45.7637 | 48.8857 | 0 | 0.0682 | 0.0682 |   |   |   |
| ORD | Up | 6.5868 | 7.0077 | 0 | 0.0639 | 0.0639 |   |   |   |
| LPC | Down | 14.7934 | 15.689 | 0 | 0.0605 | 0.0605 |   |   |   |
| LPC | Up | 12.733 | 13.5011 | 0 | 0.0603 | 0.0603 |   |   |   |
| DON | Down | 31.8231 | 33.8352 | 0 | 0.0632 | 0.0632 | 0.0687 | -0.5486 |   |
| DON | Up | 11.6418 | 12.3516 | 0 | 0.061 | 0.061 | 0.0598 | 0.1217 |   |
| HDR | Down | 30.5473 | 32.2198 | 0 | 0.0548 | 0.0548 | 0.0627 | -0.7934 |   |
| HDR | Up | 17.1253 | 56.7901 | 38.4398 | 0.0715 | 0.0715 | 3.504 |   | Cameras taken out first. Carrier volume includes them, so not comparable. |
| MIN | Down | 22.4264 | 24.2396 | 0 | 0.0809 | 0.0809 | 0.0789 | 0.1903 |   |
| MIN | Up | 7.8626 | 8.5077 | 0 | 0.082 | 0.082 | 0.0867 | -0.4665 |   |
| GIB | Down | 20.7 | 21.9769 | 0 | 0.0617 | 0.0617 | 0.0681 | -0.6445 |   |
| GIB | Up | 7.7978 | 8.2396 | 0 | 0.0567 | 0.0567 | 0.0643 | -0.7676 |   |
| SHL | Down | 15.2374 | 16.0451 | 0 | 0.053 | 0.053 | 0.0536 | -0.0564 |   |
| SHL | Up | 5.5022 | 5.7582 | 0 | 0.0465 | 0.0465 | 0.0496 | -0.3052 |   |
| BBW | Down | 27.8198 | 29.7593 | 0 | 0.0697 | 0.0697 | 0.0668 | 0.2944 |   |
| BBW | Up | 19.033 | 20.3703 | 0 | 0.0703 | 0.0703 | 0.074 | -0.372 |   |
| LEX | Down | 48.4088 | 52.8165 | 0 | 0.0911 | 0.0911 | 0.0939 | -0.2845 |   |
| LEX | Up | 17.0824 | 18.8198 | 0 | 0.1017 | 0.1017 | 0.1064 | -0.4678 |   |
| RAV | Down | 14.456 | 14.9374 | 0 | 0.0333 | 0.0333 | 0.0345 | -0.1187 |   |
| RAV | Up | 5.344 | 5.4857 | 0 | 0.0265 | 0.0265 | 0.0254 | 0.1103 |   |
| FUL | Down | 19.2725 | 20.3011 | 0 | 0.0534 | 0.0534 | 0.0565 | -0.3101 |   |
| FUL | Up | 6.9978 | 7.344 | 0 | 0.0495 | 0.0495 | 0.0519 | -0.2482 |   |
| ALB | Down | 21.2681 | 22.0374 | 0 | 0.0362 | 0.0362 | 0.0407 | -0.4517 |   |
| ALB | Up | 7.8275 | 8.1484 | 0 | 0.041 | 0.041 | 0.0405 | 0.0532 |   |
| GEN | Down | 15.5209 | 16.289 | 0 | 0.0495 | 0.0495 | 0.0556 | -0.6065 |   |
| GEN | Up | 5.6484 | 5.9187 | 0 | 0.0479 | 0.0479 | 0.048 | -0.014 |   |
| SCH | Down | 37.5527 | 40.3363 | 0 | 0.0741 | 0.0741 | 0.0771 | -0.2986 |   |
| SCH | Up | 13.8703 | 14.8813 | 0 | 0.0729 | 0.0729 | 0.0787 | -0.58 |   |
| Loads added together |   |   |   |   |   |   |   |   |   |
| KRN pair | Up | 114.228 | 162.189 | 38.4398 | 0.0834 | 0.0834 |   |   |   |
| GIB+SHL | Down | 35.9374 | 38.022 | 0 | 0.058 | 0.058 |   |   |   |
| GIB+SHL | Up | 13.3 | 13.9978 | 0 | 0.0525 | 0.0525 |   |   |   |

**Sheet: Dallas job**

| Dallas replication job, night by night |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Walter's export, 1 Dec 2025 to 13 Apr 2026. Per-session speed is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start | End | Hours | GB | Sessions | Late? | Speed, MB/s | MB/s per session | Summary | Value |   |   | Weeknight | GB |
| 2025-12-01 20:00 | 2025-12-02 05:55 | 9.9294 | 354.2 | 4 | OK | 9.9088 | 2.4772 | Nights logged | 133 |   |   | 2025-12-01 | 354.2 |
| 2025-12-02 20:00 | 2025-12-03 06:07 | 10.1217 | 366.4 | 4 | Late | 10.0554 | 2.5139 | Nights late | 79 |   |   | 2025-12-02 | 366.4 |
| 2025-12-03 20:00 | 2025-12-04 05:40 | 9.6744 | 346.2 | 4 | OK | 9.9403 | 2.4851 | Late in the last 30 | 21 |   |   | 2025-12-03 | 346.2 |
| 2025-12-04 20:00 | 2025-12-05 05:36 | 9.6072 | 345.3 | 4 | OK | 9.9838 | 2.496 | Lowest speed per session, MB/s | 2.4673 |   |   | 2025-12-04 | 345.3 |
| 2025-12-05 20:00 | 2025-12-06 05:51 | 9.8533 | 353 | 4 | OK | 9.9515 | 2.4879 | Highest speed per session, MB/s | 2.5437 |   |   | 2025-12-05 | 353 |
| 2025-12-06 20:00 | 2025-12-07 04:44 | 8.7339 | 317.2 | 4 | OK | 10.0884 | 2.5221 | Average speed per session, MB/s | 2.5037 |   |   | 2025-12-08 | 364 |
| 2025-12-07 20:00 | 2025-12-08 04:32 | 8.5447 | 307.4 | 4 | OK | 9.9932 | 2.4983 | Speed with 4 / 3 / 2 sessions, MB/s | 10.0147 | 7.4984 | 5.0154 | 2025-12-09 | 352.4 |
| 2025-12-08 20:00 | 2025-12-09 06:03 | 10.06 | 364 | 4 | Late | 10.0508 | 2.5127 |   |   |   |   | 2025-12-10 | 350.9 |
| 2025-12-09 20:00 | 2025-12-10 05:47 | 9.7889 | 352.4 | 4 | OK | 10 | 2.5 | Weeknight volume trend |   |   |   | 2025-12-11 | 353 |
| 2025-12-10 20:00 | 2025-12-11 05:40 | 9.6789 | 350.9 | 4 | OK | 10.0706 | 2.5177 | Growth, GB a month (straight line) | 9.2899 |   |   | 2025-12-12 | 360.8 |
| 2025-12-11 20:00 | 2025-12-12 05:52 | 9.8725 | 353 | 4 | OK | 9.9322 | 2.483 | Expected on a weeknight in mid-October | GB | Hours at 6 sessions | Hours at 8 sessions | 2025-12-15 | 370.3 |
| 2025-12-12 20:00 | 2025-12-13 05:59 | 9.9839 | 360.8 | 4 | OK | 10.0384 | 2.5096 | 2026 | 452.173 | 8.3613 | 6.271 | 2025-12-16 | 364.2 |
| 2025-12-13 20:00 | 2025-12-14 05:04 | 9.0694 | 326.6 | 4 | OK | 10.0031 | 2.5008 | 2027 | 563.652 | 10.4227 | 7.817 | 2025-12-17 | 361.3 |
| 2025-12-14 20:00 | 2025-12-15 04:38 | 8.6389 | 315.7 | 4 | OK | 10.1511 | 2.5378 | 2028 | 675.436 | 12.4897 | 9.3673 | 2025-12-18 | 366.6 |
| 2025-12-15 20:00 | 2025-12-16 06:15 | 10.2642 | 370.3 | 4 | Late | 10.0214 | 2.5053 | Over 10 hours means late. At 4 sessions the limit is about 360 GB, at 6 about 540, at 8 about 720. |   |   |   | 2025-12-19 | 359.2 |
| 2025-12-16 20:00 | 2025-12-17 06:08 | 10.1389 | 364.2 | 4 | Late | 9.9781 | 2.4945 | Volume growing by a steady percentage instead of a straight line would pass 8 sessions by harvest 2028. Review the line again in spring 2027. |   |   |   | 2025-12-22 | 364.8 |
| 2025-12-17 20:00 | 2025-12-18 05:54 | 9.905 | 361.3 | 4 | OK | 10.1324 | 2.5331 |   |   |   |   | 2025-12-23 | 370.3 |
| 2025-12-18 20:00 | 2025-12-19 06:04 | 10.0708 | 366.6 | 4 | Late | 10.1117 | 2.5279 |   |   |   |   | 2025-12-24 | 370.2 |
| 2025-12-19 20:00 | 2025-12-20 05:57 | 9.9528 | 359.2 | 4 | OK | 10.0251 | 2.5063 |   |   |   |   | 2025-12-25 | 364.8 |
| 2025-12-20 20:00 | 2025-12-21 05:18 | 9.3094 | 335.5 | 4 | OK | 10.0107 | 2.5027 |   |   |   |   | 2025-12-26 | 380.4 |
| 2025-12-21 20:00 | 2025-12-22 04:19 | 8.3208 | 302.2 | 4 | OK | 10.0885 | 2.5221 |   |   |   |   | 2025-12-29 | 366 |
| 2025-12-22 20:00 | 2025-12-23 06:08 | 10.1342 | 364.8 | 4 | Late | 9.9992 | 2.4998 |   |   |   |   | 2025-12-30 | 362.8 |
| 2025-12-23 20:00 | 2025-12-24 06:13 | 10.2189 | 370.3 | 4 | Late | 10.0658 | 2.5164 |   |   |   |   | 2025-12-31 | 378.5 |
| 2025-12-24 20:00 | 2025-12-25 06:15 | 10.2628 | 370.2 | 4 | Late | 10.02 | 2.505 |   |   |   |   | 2026-01-01 | 352.6 |
| 2025-12-25 20:00 | 2025-12-26 06:10 | 10.1733 | 364.8 | 4 | Late | 9.9607 | 2.4902 |   |   |   |   | 2026-01-02 | 357.2 |
| 2025-12-26 20:00 | 2025-12-27 06:32 | 10.5481 | 380.4 | 4 | Late | 10.0176 | 2.5044 |   |   |   |   | 2026-01-05 | 357.8 |
| 2025-12-27 20:00 | 2025-12-28 05:15 | 9.2656 | 331 | 4 | OK | 9.9233 | 2.4808 |   |   |   |   | 2026-01-06 | 362.5 |
| 2025-12-28 20:00 | 2025-12-29 04:51 | 8.8569 | 321.5 | 4 | OK | 10.0831 | 2.5208 |   |   |   |   | 2026-01-07 | 370.2 |
| 2025-12-29 20:00 | 2025-12-30 06:05 | 10.085 | 366 | 4 | Late | 10.081 | 2.5202 |   |   |   |   | 2026-01-08 | 359.7 |
| 2025-12-30 20:00 | 2025-12-31 06:04 | 10.0664 | 362.8 | 4 | Late | 10.0113 | 2.5028 |   |   |   |   | 2026-01-09 | 368.6 |
| 2025-12-31 20:00 | 2026-01-01 06:32 | 10.5417 | 378.5 | 4 | Late | 9.9736 | 2.4934 |   |   |   |   | 2026-01-12 | 373.4 |
| 2026-01-01 20:00 | 2026-01-02 05:53 | 9.8875 | 352.6 | 4 | OK | 9.9059 | 2.4765 |   |   |   |   | 2026-01-13 | 369.2 |
| 2026-01-02 20:00 | 2026-01-03 05:48 | 9.8081 | 357.2 | 4 | OK | 10.1164 | 2.5291 |   |   |   |   | 2026-01-14 | 363 |
| 2026-01-03 20:00 | 2026-01-04 05:24 | 9.41 | 342.8 | 4 | OK | 10.1193 | 2.5298 |   |   |   |   | 2026-01-15 | 369 |
| 2026-01-04 20:00 | 2026-01-05 04:31 | 8.5278 | 304.9 | 4 | OK | 9.9316 | 2.4829 |   |   |   |   | 2026-01-16 | 375.7 |
| 2026-01-05 20:00 | 2026-01-06 05:59 | 9.9894 | 357.8 | 4 | OK | 9.9494 | 2.4873 |   |   |   |   | 2026-01-19 | 354.3 |
| 2026-01-06 20:00 | 2026-01-07 06:08 | 10.1367 | 362.5 | 4 | Late | 9.9337 | 2.4834 |   |   |   |   | 2026-01-20 | 362.7 |
| 2026-01-07 20:00 | 2026-01-08 06:13 | 10.2308 | 370.2 | 4 | Late | 10.0513 | 2.5128 |   |   |   |   | 2026-01-21 | 360.2 |
| 2026-01-08 20:00 | 2026-01-09 05:55 | 9.9267 | 359.7 | 4 | OK | 10.0655 | 2.5164 |   |   |   |   | 2026-01-22 | 350.3 |
| 2026-01-09 20:00 | 2026-01-10 06:13 | 10.2231 | 368.6 | 4 | Late | 10.0155 | 2.5039 |   |   |   |   | 2026-01-23 | 378.6 |
| 2026-01-10 20:00 | 2026-01-11 05:30 | 9.5122 | 344.1 | 4 | OK | 10.0485 | 2.5121 |   |   |   |   | 2026-01-26 | 376.7 |
| 2026-01-11 20:00 | 2026-01-12 04:34 | 8.5703 | 306.3 | 4 | OK | 9.9277 | 2.4819 |   |   |   |   | 2026-01-27 | 364.5 |
| 2026-01-12 20:00 | 2026-01-13 06:21 | 10.3558 | 373.4 | 4 | Late | 10.0158 | 2.504 |   |   |   |   | 2026-01-28 | 364.1 |
| 2026-01-13 20:00 | 2026-01-14 06:14 | 10.2483 | 369.2 | 4 | Late | 10.007 | 2.5018 |   |   |   |   | 2026-01-29 | 381.5 |
| 2026-01-14 20:00 | 2026-01-15 05:55 | 9.9192 | 363 | 4 | OK | 10.1655 | 2.5414 |   |   |   |   | 2026-01-30 | 364.6 |
| 2026-01-15 20:00 | 2026-01-16 06:12 | 10.2136 | 369 | 4 | Late | 10.0356 | 2.5089 |   |   |   |   | 2026-02-02 | 380.3 |
| 2026-01-16 20:00 | 2026-01-17 06:22 | 10.3683 | 375.7 | 4 | Late | 10.0654 | 2.5163 |   |   |   |   | 2026-02-03 | 366.3 |
| 2026-01-17 20:00 | 2026-01-18 05:37 | 9.6317 | 347.7 | 4 | OK | 10.0277 | 2.5069 |   |   |   |   | 2026-02-04 | 371.5 |
| 2026-01-18 20:00 | 2026-01-19 05:00 | 8.9997 | 322.6 | 4 | OK | 9.9571 | 2.4893 |   |   |   |   | 2026-02-05 | 377.1 |
| 2026-01-19 20:00 | 2026-01-20 05:46 | 9.7669 | 354.3 | 4 | OK | 10.0765 | 2.5191 |   |   |   |   | 2026-02-06 | 382 |
| 2026-01-20 20:00 | 2026-01-21 05:59 | 9.9872 | 362.7 | 4 | OK | 10.0879 | 2.522 |   |   |   |   | 2026-02-09 | 374 |
| 2026-01-21 20:00 | 2026-01-22 06:01 | 10.0214 | 360.2 | 4 | Late | 9.9842 | 2.4961 |   |   |   |   | 2026-02-10 | 386.1 |
| 2026-01-22 20:00 | 2026-01-23 05:51 | 9.8531 | 350.3 | 4 | OK | 9.8757 | 2.4689 |   |   |   |   | 2026-02-11 | 375.3 |
| 2026-01-23 20:00 | 2026-01-24 06:20 | 10.3361 | 378.6 | 4 | Late | 10.1747 | 2.5437 |   |   |   |   | 2026-02-12 | 376.4 |
| 2026-01-24 20:00 | 2026-01-25 05:39 | 9.6514 | 345.5 | 4 | OK | 9.9439 | 2.486 |   |   |   |   | 2026-02-13 | 392.5 |
| 2026-01-25 20:00 | 2026-01-26 04:55 | 8.9319 | 324.3 | 4 | OK | 10.0855 | 2.5214 |   |   |   |   | 2026-02-16 | 361.7 |
| 2026-01-26 20:00 | 2026-01-27 06:23 | 10.3878 | 376.7 | 4 | Late | 10.0733 | 2.5183 |   |   |   |   | 2026-02-17 | 389.4 |

… (76 more rows in the original file)

**Sheet: Voice**

| Voice targets, 30 March to 12 April 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Standard 3.3: loss no more than 1%, jitter no more than 30 ms, round trip no more than 150 ms, in any working hour. Hours here are 06:00 to 21:00 Central, every day. |   |   |   |   |   |   |   |
| Circuit | Worst round trip, ms | Worst jitter, ms | Worst loss, away from HQ, % | Worst loss, toward HQ, % | Hours outside target, of 210 | Result | Note |
| HQ-INET | 6.3 | 0.8 | 0.2 | 0.2 | 0 | Meets |   |
| HQ-INET2 | 21.7 | 12 | 0.2 | 0.2 | 0 | Meets |   |
| HQ-DR | 26.7 | 0.6 | 0.2 | 0.2 | 0 | Meets |   |
| KRN-A | 2.5 | 0.7 | 0 | 0.2 | 0 | Meets |   |
| KRN-B | 2.6 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| CLB-A | 3.2 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| CLB-B | 3.3 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| AUR | 2.1 | 0.7 | 0 | 0.2 | 0 | Meets |   |
| YRK | 3.4 | 1.4 | 3.7 | 0.2 | 95 | Misses | Away from HQ only, weekdays 07:00 to 17:00. See Fix ourselves. |
| HST | 1.9 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| CCY | 2.1 | 0.8 | 0.2 | 0.2 | 0 | Meets |   |
| SPL | 2.3 | 0.8 | 0.1 | 0.2 | 0 | Meets |   |
| ORD | 25 | 18.9 | 0.2 | 0.2 | 0 | Meets | Cable line. Highest jitter of the site lines, still inside target. |
| LPC | 4.3 | 0.9 | 0.1 | 0.2 | 0 | Meets |   |
| DON | 1.8 | 0.8 | 0.2 | 0.2 | 0 | Meets |   |
| HDR | 4.2 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| MIN | 4 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| GIB | 3 | 0.8 | 0.2 | 0.2 | 0 | Meets |   |
| SHL | 3.2 | 0.8 | 0.2 | 0.2 | 0 | Meets |   |
| BBW | 5.4 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| LEX | 4.1 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| RAV | 3.7 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| FUL | 9.1 | 9 | 4.5 | 7.1 | 130 | Misses | Both directions. See Fix ourselves. |
| ALB | 5.1 | 0.7 | 0.2 | 0.1 | 0 | Meets |   |
| GEN | 4.2 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |
| SCH | 4.5 | 0.7 | 0.2 | 0.2 | 0 | Meets |   |

**Sheet: Checks**

| Checks on the numbers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1. Our volumes against Midplains' own counters, October 2025, TB |   |   |   |   |   |   |   |   |   |
| Circuit | Ours, down | Midplains, down | Difference | Ours, up | Midplains, up | Difference |   |   |   |
| HQ-INET | 49.6756 | 49.97 | -0.0059 | 13.6913 | 13.77 | -0.0057 |   |   |   |
| HQ-DR | 10.9135 | 10.98 | -0.0061 | 0.4265 | 0.42 | 0.0156 |   |   |   |
| KRN-A | 34.63 | 34.84 | -0.006 | 20.1365 | 20.26 | -0.0061 |   |   |   |
| KRN-B | 18.4649 | 33.81 | -0.4539 | 19.7144 | 19.83 | -0.0058 |   |   | Our counter misses rollovers. Corrected in this review. |
| CLB-A | 32.0879 | 32.28 | -0.006 | 12.1512 | 12.23 | -0.0064 |   |   |   |
| CLB-B | 4.4204 | 4.44 | -0.0044 | 2.065 | 2.08 | -0.0072 |   |   |   |
| AUR | 14.0131 | 14.09 | -0.0055 | 4.793 | 4.82 | -0.0056 |   |   |   |
| YRK | 3.8415 | 3.87 | -0.0074 | 1.4905 | 1.5 | -0.0063 |   |   |   |
| HST | 6.5761 | 6.61 | -0.0051 | 11.8821 | 11.96 | -0.0065 |   |   |   |
| CCY | 4.1311 | 4.16 | -0.0069 | 1.6244 | 1.63 | -0.0034 |   |   |   |
| SPL | 4.6182 | 4.65 | -0.0068 | 1.7011 | 1.71 | -0.0052 |   |   |   |
| DON | 7.2642 | 7.31 | -0.0063 | 2.6449 | 2.66 | -0.0057 |   |   |   |
| HDR | 7.0804 | 7.12 | -0.0056 | 16.8793 | 16.98 | -0.0059 |   |   |   |
| MIN | 5.2995 | 5.33 | -0.0057 | 1.8672 | 1.88 | -0.0068 |   |   |   |
| GIB | 4.8288 | 4.86 | -0.0064 | 1.8143 | 1.82 | -0.0031 |   |   |   |
| SHL | 3.5174 | 3.54 | -0.0064 | 1.2645 | 1.27 | -0.0043 |   |   |   |
| BBW | 6.5135 | 6.55 | -0.0056 | 4.4746 | 4.5 | -0.0056 |   |   |   |
| LEX | 11.5777 | 11.65 | -0.0062 | 4.1298 | 4.16 | -0.0073 |   |   |   |
| RAV | 3.279 | 3.3 | -0.0064 | 1.2063 | 1.21 | -0.0031 |   |   |   |
| FUL | 4.4669 | 4.49 | -0.0051 | 1.609 | 1.62 | -0.0068 |   |   |   |
| ALB | 4.8255 | 4.86 | -0.0071 | 1.7929 | 1.8 | -0.004 |   |   |   |
| GEN | 3.5834 | 3.61 | -0.0074 | 1.3037 | 1.31 | -0.0048 |   |   |   |
| SCH | 8.8819 | 8.94 | -0.0065 | 3.2767 | 3.29 | -0.004 |   |   |   |
| ORD, LPC and HQ-INET2 belong to other carriers, so there is no second source for them. |   |   |   |   |   |   |   |   |   |
| KRN-B down corrected, all hours of 6 to 19 October: 33.3 TB at a monthly rate, against 33.8 from Midplains. 1,565 of 4,023 samples had a missed rollover. |   |   |   |   |   |   |   |   |   |
| Flow data gives a third reading for KRN-B down, weekdays 14:00 to 15:00: 196 Mbps. The counter logged 81. |   |   |   |   |   |   |   |   |   |
| 2. Do the close calls hold if growth is 3 points a year slower or faster? |   |   |   |   |   |   |   |   |   |
| Circuit | 2026, slower | 2026, as forecast | 2026, faster | 2027, slower | 2027, as forecast | 2027, faster | 2028, slower | 2028, faster | What it means |
| KRN pair | 0.8709 | 0.8952 | 0.9195 | 0.9364 | 0.9894 | 1.0438 | 1.0068 | 1.1849 | Fails this harvest in all three cases |
| HQ-INET | 0.8933 | 0.9188 | 0.9443 | 0.9402 | 0.9945 | 1.0504 | 0.9895 | 1.1685 | Over 85% as soon as accounting moves |
| GIB | 0.991 | 1.0199 | 1.0488 | 1.0188 | 1.0791 | 1.1411 | 1.0473 | 1.2416 | Over 85% as soon as Shelton moves in |
| AUR | 0.8606 | 0.8843 | 0.908 | 0.9374 | 0.9897 | 1.0435 | 1.0211 | 1.1993 | Over 85% this harvest in all three cases |
| LEX | 0.7215 | 0.7419 | 0.7623 | 0.7656 | 0.8095 | 0.8546 | 0.8123 | 0.958 | Plan this harvest. Act in 2028 as forecast, or a year earlier if growth is faster |
| MIN | 0.6515 | 0.6701 | 0.6887 | 0.6847 | 0.7243 | 0.7651 | 0.7195 | 0.8499 | Plan in 2027 as forecast, 2028 if slower |
| LPC | 0.7388 | 0.7492 | 0.7595 | 0.7496 | 0.7712 | 0.7933 | 0.7607 | 0.8303 | Plan band in every case, because of the cameras |
| CLB pair | 0.6733 | 0.693 | 0.7127 | 0.6901 | 0.7311 | 0.7732 | 0.7072 | 0.8388 | Pair passes in every case |
| 3. Why Shelton alone is red on the dashboard: October 2025 |   |   |   |   |   |   |   |   |   |
| Circuit | Load, Mbps | Contract, Mbps | True % | Dashboard divides by | Dashboard % |   |   |   |   |
| SHL | 20.6 | 25 | 0.824 | 25 | 0.824 |   |   |   |   |
| AUR | 79 | 100 | 0.79 | 1000 | 0.079 |   |   |   |   |
| LEX | 68 | 100 | 0.68 | 1000 | 0.068 |   |   |   |   |
| MIN | 31 | 50 | 0.62 | 1000 | 0.031 |   |   |   |   |
| ALB | 28 | 50 | 0.56 | 1000 | 0.028 |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and settings |   |   |
|---|---|---|
| Blue cells are inputs. Change one and the other sheets follow. |   |   |
| Setting | Value | Source or reason |
| Standard |   |   |
| Plan starts at | 0.7 | NET-STD-014 section 3. |
| Act starts at | 0.85 | NET-STD-014 section 3. Also the pass line for hub pairs and the standby. |
| Harvest freeze 2026 starts | 2026-08-24 | NET-STD-014 4.3. Runs to 30 November. |
| Days a change must be in before the freeze or go-live | 14 | NET-STD-014 4.2. I applied the 14 days to go-lives as well as to the freeze. If it only means "before the go-live", the internet and Gibbon dates each move 14 days later. |
| Harvest freeze 2028 starts (assumed) | 2028-08-24 | Not set yet. Assumed to start on the same date as 2026. |
| Planned dates |   |   |
| Grain accounting moves to vendor hosting | 2026-07-11 | Register, PW-26-08. |
| Shelton staff and scales move to Gibbon | 2026-08-15 | Register, PW-26-11. |
| Shelton disconnect date (my choice) | 2026-08-21 | Friday after the move and before the freeze. If the closure slips, the next date is 1 December with notice by 2 October. |
| Carrier intervals, calendar days |   |   |
| Kearney pair above 500 Mb | 110 | Midplains report, section 3. One order for both circuits. |
| Midplains rate changes (internet, Aurora, Gibbon, Lexington) | 45 | Midplains report, section 3. Quotes stand until 31 August 2026. |
| Standby to 600/75 | 30 | Register note. CornerPost. |
| Shelton disconnect notice | 60 | Midplains report, section 3. |
| Ord fiber | 185 | Midplains report, section 3. A rail permit sets the pace. |
| Data corrections |   |   |
| Counter wrap, Mbps | 114.532 | KRN-B is read with a 32-bit counter that rolls over every 2^32 bytes. The poller cannot tell when the counter has gone right round and passed its old value, so it misses that much load. Away from HQ, KRN-B does this in most daytime samples. |
| KRN-B as a share of KRN-A | 0.97 | Midplains' own volumes for Oct 2025: 33.81 TB against 34.84 TB. Used only to decide whether a rollover was missed. The hidden step is far bigger than the normal difference between the two lines, so the answer is not sensitive to this. |
| Growth and scope |   |   |
| Growth method | see note | One harvest-on-harvest growth rate per circuit and direction, compounded. Two harvests give one growth reading, so 2027 and 2028 are less certain than 2026. The Checks sheet shows each close call at 3 points a year slower and faster. |
| Cameras | see note | Run at a fixed rate day and night, so they do not grow. Holdrege gives the rate per camera. |
| Grain accounting after the move | see note | Assumed to carry the same traffic as today, now through the internet line. It still crosses each site line, because sites keep going through HQ. The vendor should confirm the volume. Traffic between the accounting servers and other HQ servers is not visible in our data and is not counted. |
| Dallas volume | see note | Nightly volume keeps growing at the December to April pace. It may drop when the accounting servers leave on 11 July. I have not counted on that. |
| Fullerton load | see note | This spring is held down by the fault there, so the forecast uses October and the autumn growth rate, as for every other circuit. |
| Ord cameras | see note | Left out of the Ord forecast, because the answer is no on the present line. The test with cameras is on Planned work. |

**Sheet: Daily Sep-Nov**

| Daily busy-hours figures used for growth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the daily table. Mbps. Monday 2 Sep to Sunday 1 Dec 2024, and Monday 1 Sep to Sunday 30 Nov 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KRN-B Down is not usable: see Checks. It is shown as logged and is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Harvest | HQ-INET Down | HQ-INET Up | HQ-INET2 Down | HQ-INET2 Up | HQ-DR Down | HQ-DR Up | KRN-A Down | KRN-A Up | KRN-B Down | KRN-B Up | CLB-A Down | CLB-A Up | CLB-B Down | CLB-B Up |
| 2024-09-02 | 2024 | 207 | 55.3 | 0.2 | 0.1 | 84.5 | 2.4 | 120.7 | 49.1 | 113.6 | 49 | 115.7 | 44.1 | 96.6 | 7.3 |
| 2024-09-03 | 2024 | 216.4 | 59.2 | 0.2 | 0.1 | 85.4 | 2.3 | 132.1 | 52.5 | 112.7 | 51.2 | 124.6 | 48.3 | 96.1 | 8.1 |
| 2024-09-04 | 2024 | 215.6 | 60.1 | 0.2 | 0.1 | 84.4 | 2.3 | 126.9 | 51.6 | 111.7 | 51.1 | 125.6 | 47.5 | 96.7 | 7.9 |
| 2024-09-05 | 2024 | 215 | 60.2 | 0.2 | 0.1 | 84.6 | 2.4 | 131.9 | 54.3 | 110 | 51.7 | 130.3 | 48.4 | 96.7 | 8.2 |
| 2024-09-06 | 2024 | 204.6 | 62.3 | 0.2 | 0.1 | 83.6 | 2.3 | 130.7 | 51 | 112.3 | 49.8 | 122.3 | 46.7 | 96.4 | 7.8 |
| 2024-09-07 | 2024 | 79.3 | 22.5 | 0.2 | 0.1 | 84.1 | 2.3 | 49.3 | 20.4 | 50.5 | 20.3 | 50.4 | 18.9 | 92.9 | 3.4 |
| 2024-09-08 | 2024 | 51.6 | 14.7 | 0.2 | 0.1 | 84.8 | 2.2 | 36.2 | 14.5 | 34.5 | 14.1 | 34.8 | 13.4 | 96.1 | 2.2 |
| 2024-09-09 | 2024 | 238.9 | 66.1 | 0.2 | 0.1 | 83.3 | 2.3 | 137.6 | 57.4 | 103.3 | 55.1 | 136.2 | 49.9 | 97.6 | 8.6 |
| 2024-09-10 | 2024 | 233.6 | 65.6 | 0.2 | 0.1 | 84.7 | 2.3 | 142.3 | 57.6 | 99.2 | 56.3 | 135.3 | 52.8 | 96.5 | 8.8 |
| 2024-09-11 | 2024 | 243.2 | 65.4 | 0.2 | 0.1 | 84 | 2.2 | 149 | 61 | 98.4 | 59.7 | 141 | 54.8 | 98 | 8.8 |
| 2024-09-12 | 2024 | 244.4 | 65.7 | 0.2 | 0.1 | 83.9 | 2.3 | 155.5 | 59.4 | 97.7 | 60 | 146.5 | 56 | 99.6 | 9.4 |
| 2024-09-13 | 2024 | 240.6 | 65.5 | 0.2 | 0.1 | 84.3 | 2.2 | 147.7 | 61 | 99.4 | 58.2 | 143.7 | 53.2 | 98.3 | 9.1 |
| 2024-09-14 | 2024 | 119.1 | 33.3 | 0.2 | 0.1 | 83.8 | 2.2 | 82.5 | 33.8 | 80.4 | 33.9 | 81.7 | 31.6 | 100.9 | 5.5 |
| 2024-09-15 | 2024 | 86.5 | 22.4 | 0.2 | 0.1 | 84.6 | 2.3 | 63 | 24.8 | 61.6 | 25.1 | 61.2 | 23.5 | 100.9 | 4.2 |
| 2024-09-16 | 2024 | 272.3 | 77.8 | 0.2 | 0.1 | 84.1 | 2.3 | 173.8 | 69.1 | 96.8 | 65.6 | 162.7 | 63 | 101 | 10.4 |
| 2024-09-17 | 2024 | 270.4 | 74.9 | 0.2 | 0.1 | 83.7 | 2.3 | 162.6 | 66.4 | 102 | 64.7 | 159 | 60.2 | 101.3 | 10.2 |
| 2024-09-18 | 2024 | 300 | 83.9 | 0.2 | 0.1 | 84.2 | 2.2 | 178.5 | 71.5 | 99.3 | 71.6 | 170.3 | 67.8 | 105.4 | 11.1 |
| 2024-09-19 | 2024 | 277.7 | 75.6 | 0.2 | 0.1 | 83.1 | 2.2 | 165.1 | 66.4 | 102 | 64.4 | 156.6 | 59.4 | 103.4 | 10.5 |
| 2024-09-20 | 2024 | 289.8 | 81.3 | 0.2 | 0.1 | 83.1 | 2.3 | 181.7 | 72.2 | 99.1 | 69.9 | 175.6 | 65.6 | 105.1 | 11 |
| 2024-09-21 | 2024 | 165.6 | 46.2 | 0.2 | 0.1 | 84.1 | 2.3 | 118.2 | 48.9 | 113.9 | 47.3 | 117.2 | 43.3 | 106.2 | 7.9 |
| 2024-09-22 | 2024 | 124 | 33.8 | 0.2 | 0.1 | 83.4 | 2.3 | 92.2 | 38.2 | 91.7 | 37.5 | 92.6 | 35 | 103.4 | 6.1 |
| 2024-09-23 | 2024 | 318 | 88.5 | 0.2 | 0.1 | 84.6 | 2.3 | 184 | 76.5 | 96.8 | 73.8 | 184.9 | 68.8 | 105.1 | 11.9 |
| 2024-09-24 | 2024 | 298.2 | 83.7 | 0.2 | 0.1 | 84.4 | 2.3 | 185.2 | 71.8 | 98.5 | 70.4 | 177.2 | 66.3 | 105.8 | 11.1 |
| 2024-09-25 | 2024 | 302.8 | 78.2 | 0.2 | 0.1 | 83.9 | 2.2 | 177 | 69.5 | 100.4 | 67.3 | 166.8 | 62.3 | 103.4 | 10.4 |
| 2024-09-26 | 2024 | 289.6 | 79.9 | 0.2 | 0.1 | 84.3 | 2.3 | 175.4 | 70.5 | 95 | 66.9 | 169.1 | 63.6 | 102.8 | 11.1 |
| 2024-09-27 | 2024 | 305.9 | 87.1 | 0.2 | 0.1 | 83.1 | 2.2 | 187.9 | 74.8 | 99.8 | 72.1 | 173.7 | 66.6 | 107.8 | 11.6 |
| 2024-09-28 | 2024 | 172.1 | 46 | 0.2 | 0.1 | 83.6 | 2.3 | 126.4 | 50.4 | 113.9 | 49.3 | 120.2 | 44.8 | 105 | 8 |
| 2024-09-29 | 2024 | 123.3 | 33.8 | 0.2 | 0.1 | 84.1 | 2.3 | 92.8 | 38.1 | 91.6 | 37.3 | 91.2 | 33.8 | 108.4 | 6 |
| 2024-09-30 | 2024 | 309.8 | 79.5 | 0.2 | 0.1 | 84 | 2.2 | 183.6 | 74.5 | 99.8 | 70.4 | 172.8 | 64.7 | 104.6 | 11.3 |
| 2024-10-01 | 2024 | 298.6 | 82.6 | 0.2 | 0.1 | 84.2 | 2.2 | 183.3 | 73.5 | 100.6 | 73.5 | 176.2 | 68.8 | 102.3 | 11.9 |
| 2024-10-02 | 2024 | 297.9 | 81.3 | 0.2 | 0.1 | 83.6 | 2.3 | 180.1 | 71.6 | 99.7 | 70.8 | 171.2 | 65.3 | 106.7 | 11.2 |
| 2024-10-03 | 2024 | 297.3 | 77.1 | 0.2 | 0.1 | 84 | 2.3 | 183.4 | 70.6 | 97.2 | 72.4 | 172.8 | 65.1 | 105.8 | 11.1 |
| 2024-10-04 | 2024 | 318.8 | 85.1 | 0.2 | 0.1 | 83.7 | 2.3 | 190.8 | 73.9 | 97.9 | 75.4 | 181.1 | 69.9 | 103.7 | 11.6 |
| 2024-10-05 | 2024 | 164.9 | 47.2 | 0.2 | 0.1 | 84.1 | 2.3 | 129.7 | 52.1 | 111.1 | 51.4 | 126.5 | 48.1 | 107.2 | 8.3 |
| 2024-10-06 | 2024 | 118.7 | 33.2 | 0.2 | 0.1 | 84.2 | 2.3 | 92.8 | 38.3 | 92.6 | 36.7 | 92.2 | 34.7 | 107.7 | 6.2 |
| 2024-10-07 | 2024 | 301.9 | 83.2 | 0.2 | 0.1 | 83.9 | 2.3 | 183.7 | 71.5 | 100.6 | 73.3 | 175.9 | 66.8 | 105.7 | 11.2 |
| 2024-10-08 | 2024 | 313.6 | 84.1 | 0.2 | 0.1 | 84 | 2.3 | 188.9 | 76 | 101 | 74.2 | 179.2 | 68.6 | 106.3 | 11.5 |
| 2024-10-09 | 2024 | 313.5 | 85.2 | 0.2 | 0.1 | 83.9 | 2.3 | 188.3 | 74.6 | 103.5 | 73.1 | 177.1 | 67 | 104.5 | 11.7 |
| 2024-10-10 | 2024 | 292.8 | 81.7 | 0.2 | 0.1 | 84.3 | 2.3 | 177.5 | 72 | 99.5 | 71.2 | 173.2 | 65.4 | 106.1 | 11 |
| 2024-10-11 | 2024 | 313.6 | 85.4 | 0.2 | 0.1 | 84.9 | 2.3 | 187.1 | 75.9 | 102.6 | 73.7 | 181.9 | 67.8 | 102.5 | 11.8 |
| 2024-10-12 | 2024 | 171.8 | 47.5 | 0.2 | 0.1 | 84.8 | 2.2 | 127.9 | 50.8 | 114 | 50.3 | 123.3 | 46 | 104.3 | 8.4 |
| 2024-10-13 | 2024 | 114.8 | 32.4 | 0.2 | 0.1 | 84.4 | 2.2 | 90.8 | 36.6 | 88 | 37.2 | 88.5 | 34 | 103 | 6 |
| 2024-10-14 | 2024 | 312.9 | 83.8 | 0.2 | 0.1 | 83.9 | 2.2 | 187.3 | 75.6 | 95.2 | 73.5 | 177.3 | 69 | 104.8 | 11.7 |
| 2024-10-15 | 2024 | 294.7 | 82.5 | 0.2 | 0.1 | 83.3 | 2.3 | 179.3 | 74.7 | 103 | 72.9 | 175.7 | 67 | 102.9 | 11.4 |
| 2024-10-16 | 2024 | 305.1 | 90 | 0.2 | 0.1 | 83.5 | 2.3 | 188.3 | 75.1 | 97.8 | 73.5 | 178.5 | 68.6 | 104.4 | 11.2 |
| 2024-10-17 | 2024 | 321.3 | 86.2 | 0.2 | 0.1 | 83.9 | 2.3 | 192.4 | 75.8 | 98.9 | 73.9 | 182.2 | 69.5 | 107.4 | 11.5 |
| 2024-10-18 | 2024 | 297.7 | 81.4 | 0.2 | 0.1 | 84.5 | 2.2 | 181 | 69.6 | 99.2 | 71.7 | 168.9 | 66 | 106.4 | 10.9 |
| 2024-10-19 | 2024 | 169.3 | 48.5 | 0.2 | 0.1 | 83.4 | 2.3 | 125.7 | 51.2 | 111.8 | 49.4 | 121.7 | 46.6 | 103 | 8.3 |
| 2024-10-20 | 2024 | 121.8 | 32.9 | 0.2 | 0.1 | 83.5 | 2.3 | 96.2 | 38.5 | 90.1 | 36.8 | 90.7 | 34.8 | 103.5 | 6.2 |
| 2024-10-21 | 2024 | 297.5 | 80.4 | 0.2 | 0.1 | 84.7 | 2.3 | 176.6 | 71.3 | 100.8 | 70.3 | 169.5 | 63.2 | 104.9 | 11 |
| 2024-10-22 | 2024 | 289 | 78.1 | 0.2 | 0.1 | 83.7 | 2.3 | 177.7 | 71 | 98.5 | 67.7 | 168.7 | 65.1 | 106.3 | 10.7 |
| 2024-10-23 | 2024 | 316.5 | 84.7 | 0.2 | 0.1 | 84.5 | 2.3 | 187.3 | 74.4 | 101.4 | 73 | 178.6 | 67.6 | 106.5 | 11.5 |
| 2024-10-24 | 2024 | 308.7 | 83.9 | 0.2 | 0.1 | 84.2 | 2.3 | 183.9 | 74.6 | 99.6 | 71.5 | 177.1 | 67.3 | 107.4 | 11.2 |
| 2024-10-25 | 2024 | 311.5 | 83.3 | 0.2 | 0.1 | 84.7 | 2.3 | 185 | 74.1 | 98 | 73 | 177.6 | 66 | 105.2 | 11 |
| 2024-10-26 | 2024 | 178.3 | 49.7 | 0.2 | 0.1 | 84.5 | 2.2 | 128.4 | 51.8 | 109.2 | 52 | 124 | 46.9 | 105.8 | 8.4 |
| 2024-10-27 | 2024 | 117.9 | 32.8 | 0.2 | 0.1 | 83.9 | 2.2 | 92.5 | 38.5 | 89.8 | 37.3 | 91.1 | 33.7 | 107.2 | 6.1 |

… (126 more rows and more columns in the original file)

… (1 more sheets in the original file: 5-min Oct 2025)
